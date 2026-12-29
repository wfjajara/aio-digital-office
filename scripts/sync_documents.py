#!/usr/bin/env python3

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

import requests
import yaml


# GitHub rejects any file over 100 MiB (GH001). Keep a safety margin so one
# oversized Dropbox/Box/Drive binary can never reject the whole sync push.
MAX_SYNC_FILE_BYTES = 90 * 1024 * 1024


def is_oversized(size: object) -> bool:
    return isinstance(size, (int, float)) and size > MAX_SYNC_FILE_BYTES


def sha256_bytes(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def hash_file_sha256(path: Path, chunk_size: int = 1024 * 1024) -> str:
    """Incremental (chunked) file hashing to avoid loading whole files in memory."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def stream_bytes_to_tempfile(chunks: Iterable[bytes]) -> Path:
    """Stream iterable bytes to an exclusive temp file outside the publication tree."""
    fd, tmp_name = tempfile.mkstemp(prefix="aio-sync-")
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            for chunk in chunks:
                if chunk:
                    handle.write(chunk)
    except Exception:
        try:
            tmp_path.unlink(missing_ok=True)
        except Exception:
            pass
        raise
    return tmp_path


def _download_temp_path(prefix: str) -> Path:
    """Exclusive temp path for provider downloads, outside the published tree."""
    fd, tmp_name = tempfile.mkstemp(prefix=prefix)
    os.close(fd)
    return Path(tmp_name)


class SyncError(RuntimeError):
    pass

# Publication is deny-by-default. A path is publishable only when its exact
# SHA-256 is explicitly approved in config/document-sync.yaml.
PUBLICATION_POLICY: dict | None = None
BLOCKED_PUBLICATIONS: list[dict] = []
# Fail-closed at library level: without a configured publication policy,
# write_file/promote_candidates deny by default. Only tests of the legacy
# candidate flow may opt in explicitly by setting this to True.
ALLOW_UNGATED_WRITES = False


def configure_publication_policy(config: dict) -> None:
    global PUBLICATION_POLICY
    policy = config.get("publication")
    if not isinstance(policy, dict) or policy.get("mode") != "sha256_allowlist":
        raise SyncError("Missing fail-closed publication policy (mode: sha256_allowlist)")
    approved = policy.get("approved_sha256")
    if not isinstance(approved, dict):
        raise SyncError("publication.approved_sha256 must be a mapping")
    for path, digest in approved.items():
        if not isinstance(path, str) or not path or Path(path).is_absolute() or ".." in Path(path).parts:
            raise SyncError(f"Invalid publication path: {path!r}")
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise SyncError(f"Invalid SHA-256 approval for {path!r}")
    PUBLICATION_POLICY = policy


def provider_has_approved_paths(provider_name: str) -> bool:
    if PUBLICATION_POLICY is None:
        return False
    # Provider config keys use underscores (google_drive) while destination
    # paths use hyphens (google-drive/...). Accept both spellings or the
    # Google provider would never be recognized as partly approved.
    prefixes = {
        f"{provider_name}/",
        f"{provider_name.replace('_', '-')}/",
        f"{provider_name.replace('-', '_')}/",
    }
    return any(
        isinstance(path, str) and path.startswith(tuple(prefixes))
        for path in PUBLICATION_POLICY.get("approved_sha256", {})
    )


def env_value(config: dict, provider: dict, key: str) -> str:
    env_name = provider.get(key)
    if not env_name:
        raise SyncError(f"Missing environment variable name for {key}")
    value = os.getenv(env_name)
    if not value:
        raise SyncError(f"Missing required environment variable: {env_name}")
    return value


def safe_name(name: str) -> str:
    name = re.sub(r"[^A-Za-z0-9._ -]", "_", name).strip()
    name = re.sub(r"\s+", "_", name)
    name = re.sub(r"_+", "_", name)
    name = name.strip("_")
    return name or "untitled"


def _resolve_publication(relative: Path, digest: str, size: int) -> str | None:
    """Return 'blocked_unapproved' when content must not be written, else None."""
    if PUBLICATION_POLICY is not None:
        approved = PUBLICATION_POLICY.get("approved_sha256", {})
        expected = approved.get(relative.as_posix())
        if expected != digest:
            record = {"path": relative.as_posix(), "sha256": digest, "size": size}
            if record not in BLOCKED_PUBLICATIONS:
                BLOCKED_PUBLICATIONS.append(record)
            return "blocked_unapproved"
        return None
    if not ALLOW_UNGATED_WRITES:
        record = {"path": relative.as_posix(), "sha256": digest, "size": size}
        if record not in BLOCKED_PUBLICATIONS:
            BLOCKED_PUBLICATIONS.append(record)
        return "blocked_unapproved"
    return None


def write_file_from_path(output_root: Path, relative_path: str, source_path: Path, dry_run: bool) -> str:
    """
    Write only when the exact path AND content SHA-256 are approved.
    Uses chunked hashing and file copy/move to avoid loading large files fully in memory.
    """
    relative = Path(relative_path)
    if relative.is_absolute() or ".." in relative.parts:
        raise SyncError(f"Unsafe publication path: {relative_path!r}")
    destination = output_root / relative
    digest = hash_file_sha256(source_path)
    size = source_path.stat().st_size

    blocked = _resolve_publication(relative, digest, size)
    if blocked:
        return blocked

    if PUBLICATION_POLICY is not None:
        if dry_run:
            return "dry_run"
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists() and hash_file_sha256(destination) == digest:
            return "unchanged"
        existed = destination.exists()
        fd, tmp_name = tempfile.mkstemp(prefix=".pub-", dir=str(destination.parent))
        os.close(fd)
        tmp_dest = Path(tmp_name)
        try:
            shutil.copy2(source_path, tmp_dest)
            os.replace(tmp_dest, destination)
        finally:
            tmp_dest.unlink(missing_ok=True)
        return "updated_approved" if existed else "created"

    if dry_run:
        return "dry_run"

    destination.parent.mkdir(parents=True, exist_ok=True)
    if not destination.exists():
        shutil.copy2(source_path, destination)
        return "created"

    if hash_file_sha256(destination) == digest:
        return "unchanged"

    candidate_name = f"{destination.name}.sha256-{digest}.candidate"
    candidate = output_root / ".candidates" / Path(relative_path).parent / candidate_name
    candidate.parent.mkdir(parents=True, exist_ok=True)

    if candidate.exists():
        if hash_file_sha256(candidate) != digest:
            raise SyncError(
                f"Candidate hash-path collision for {relative_path}: {candidate}"
            )
        return "candidate_exists"

    shutil.copy2(source_path, candidate)
    print(
        "Snapshot changed; canonical file preserved and candidate saved: "
        f"path={relative_path!r}, candidate={candidate.relative_to(output_root)!s}, "
        f"sha256={digest}",
        file=sys.stderr,
    )
    return "candidate_created"


def write_file(output_root: Path, relative_path: str, content: bytes, dry_run: bool) -> str:
    """
    Write only when the exact path AND content SHA-256 are approved.
    In strict mode, unapproved content is never written to canonical paths
    or candidate files; only path/hash/size metadata is recorded.
    """
    relative = Path(relative_path)
    if relative.is_absolute() or ".." in relative.parts:
        raise SyncError(f"Unsafe publication path: {relative_path!r}")
    destination = output_root / relative
    digest = hashlib.sha256(content).hexdigest()

    if PUBLICATION_POLICY is not None:
        approved = PUBLICATION_POLICY.get("approved_sha256", {})
        expected = approved.get(relative.as_posix())
        if expected != digest:
            record = {"path": relative.as_posix(), "sha256": digest, "size": len(content)}
            if record not in BLOCKED_PUBLICATIONS:
                BLOCKED_PUBLICATIONS.append(record)
            return "blocked_unapproved"
        if dry_run:
            return "dry_run"
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists() and destination.read_bytes() == content:
            return "unchanged"
        existed = destination.exists()
        destination.write_bytes(content)
        return "updated_approved" if existed else "created"

    if not ALLOW_UNGATED_WRITES:
        # No publication policy configured: deny by default (library-level
        # fail-closed). The CLI always configures a policy in main(); this
        # branch only matters for direct library callers.
        record = {"path": relative.as_posix(), "sha256": digest, "size": len(content)}
        if record not in BLOCKED_PUBLICATIONS:
            BLOCKED_PUBLICATIONS.append(record)
        return "blocked_unapproved"

    if dry_run:
        return "dry_run"

    destination.parent.mkdir(parents=True, exist_ok=True)
    if not destination.exists():
        destination.write_bytes(content)
        return "created"

    existing = destination.read_bytes()
    if existing == content:
        return "unchanged"

    candidate_name = f"{destination.name}.sha256-{digest}.candidate"
    candidate = output_root / ".candidates" / Path(relative_path).parent / candidate_name
    candidate.parent.mkdir(parents=True, exist_ok=True)

    if candidate.exists():
        if candidate.read_bytes() != content:
            raise SyncError(
                f"Candidate hash-path collision for {relative_path}: {candidate}"
            )
        return "candidate_exists"

    candidate.write_bytes(content)
    print(
        "Snapshot changed; canonical file preserved and candidate saved: "
        f"path={relative_path!r}, candidate={candidate.relative_to(output_root)!s}, "
        f"sha256={digest}",
        file=sys.stderr,
    )
    return "candidate_created"


def load_existing_manifest(output_root: Path) -> dict:
    """Best-effort read of the previous run's manifest (incremental cache)."""
    path = output_root / "manifest.json"
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def write_manifest(output_root: Path, manifest_bytes: bytes) -> None:
    """Write the sync manifest directly to its canonical path.

    The manifest is machine-generated run state (incremental cache), not a
    curated snapshot. Routing it through write_file's candidate flow would
    leave the canonical manifest stale forever (scheduled runs never
    promote), forcing a full download on every run and defeating the
    incremental cache. Content snapshots keep candidate/promote governance.
    """
    output_root.mkdir(parents=True, exist_ok=True)
    (output_root / "manifest.json").write_bytes(manifest_bytes)


def cache_hit(output_root: Path, dest_rel: str, cached: dict | None, size: object, modified: str | None) -> bool:
    """True only when size+modified match the cache AND the local file hash matches.

    Fail-safe incremental check shared by the file providers: any doubt
    (missing cache entry, missing modified stamp, missing file, hash drift)
    means "download again", never "skip on a guess".
    """
    if not isinstance(cached, dict) or modified is None:
        return False
    if cached.get("size") != size or cached.get("modified") != modified:
        return False
    dest = output_root / dest_rel
    if not dest.exists():
        return False
    return hash_file_sha256(dest) == cached.get("sha256")


def detect_stale_files(previous_sources: dict, current_sources: dict) -> dict:
    """Report-only stale detection (DO-5 step 1): canonical paths present in
    the previous manifest but absent from a successfully completed current
    provider run. Providers that failed or were disabled are omitted --
    their absence proves nothing. This never deletes anything; pruning
    remains a separate, explicitly approved operation.
    """
    stale: dict[str, list[str]] = {}
    for name, previous in previous_sources.items():
        current = current_sources.get(name)
        if not isinstance(previous, dict) or not isinstance(current, dict):
            continue
        if current.get("status") in {None, "failed", "disabled"}:
            continue
        if name == "notion":
            before = {v.get("path") for v in (previous.get("pages") or {}).values() if isinstance(v, dict)}
            after = {v.get("path") for v in (current.get("pages") or {}).values() if isinstance(v, dict)}
        elif name in {"dropbox", "box", "google_drive"}:
            before = set((previous.get("files") or {}).keys())
            after = set((current.get("files") or {}).keys())
        else:
            continue
        stale[name] = sorted(p for p in (before - after) if p)
    return stale


def prune_stale_files(output_root: Path, stale_paths: dict[str, list[str]], dry_run: bool = True) -> dict:
    """DO-5 step 2: remove files that are confirmed complete but missing from current run.

    Args:
      output_root: root of docs/sources where candidate snapshots live.
      stale_paths: mapping source_name -> list of relative paths that existed in previous
                    manifest but are absent or changed now (produced by detect_stale_files).
      dry_run: if True, only report what would be removed without touching disk.

    Returns:
      A dict with keys 'removed' (list of str), 'skipped' (list of str), 'blocked' (list of str).
    """
    removed: list[str] = []
    skipped: list[str] = []
    for source, paths in stale_paths.items():
        for rel_path in sorted(paths):
            # rel_path shape: "notion/Gone.md" or "dropbox/a.md" etc.
            parts = rel_path.split("/")
            prefix = parts[0]  # e.g. "notion", "dropbox", "box", "google-drive"
            file_name = parts[-1]  # e.g. "Gone.md", "a.md"
            dest = output_root / prefix / file_name
            if not dest.is_file():
                skipped.append(f"{source}:{rel_path}")
                continue
            if dry_run:
                removed.append(f"{rel_path} (dry_run)")
                continue
            try:
                dest.unlink()
                removed.append(f"{rel_path}")
            except Exception as exc:
                skipped.append(f"{source}:{rel_path} (error: {exc})")
    return {"removed": removed, "skipped": skipped, "blocked": []}


def inventory_candidates(output_root: Path) -> list[dict]:
    """Report-only inventory of pending .candidates snapshots with age (DO-5)."""
    candidates_root = output_root / ".candidates"
    if not candidates_root.exists():
        return []
    now = time.time()
    inventory = []
    for candidate in sorted(candidates_root.rglob("*.candidate")):
        age_days = round(max(0.0, now - candidate.stat().st_mtime) / 86400, 2)
        inventory.append({
            "path": str(candidate.relative_to(output_root)),
            "age_days": age_days,
        })
    return inventory


def promote_candidates(output_root: Path, dry_run: bool) -> dict:
    """
    Promote hash-verified .candidates files to their canonical snapshot paths.

    This is the deliberate, separately-invoked second half of the candidate
    flow: sync never overwrites a canonical snapshot with changed content;
    a human (or a workflow_dispatch with promote enabled) reviews and runs
    this to land the candidate. Hash mismatch = skip, never promote.
    """
    candidates_root = output_root / ".candidates"
    promoted: list[str] = []
    skipped: list[str] = []
    if not candidates_root.exists():
        return {"promoted": 0, "skipped": 0, "files": promoted}
    for candidate in sorted(candidates_root.rglob("*.candidate")):
        rel_str = str(candidate.relative_to(output_root))
        match = re.search(r"\.sha256-([0-9a-f]{64})\.candidate$", candidate.name)
        if not match:
            skipped.append(rel_str)
            continue
        content = candidate.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        if digest != match.group(1):
            skipped.append(rel_str)
            continue
        canonical_rel = candidate.relative_to(candidates_root).with_name(candidate.name[: match.start()])
        if PUBLICATION_POLICY is None and not ALLOW_UNGATED_WRITES:
            # Library-level fail-closed (see write_file): never promote
            # without an explicit publication policy.
            skipped.append(rel_str)
            continue
        if PUBLICATION_POLICY is not None:
            approved = PUBLICATION_POLICY.get("approved_sha256", {})
            if approved.get(canonical_rel.as_posix()) != digest:
                skipped.append(rel_str)
                continue
        if not dry_run:
            destination = output_root / canonical_rel
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(content)
            candidate.unlink()
        promoted.append(str(canonical_rel))
    return {"promoted": len(promoted), "skipped": len(skipped), "files": promoted}


def notion_rich_text(rich_text: Iterable[dict]) -> str:
    output = []
    for item in rich_text:
        text = item.get("plain_text", "")
        annotations = item.get("annotations") or {}
        if annotations.get("code"):
            text = f"`{text}`"
        elif annotations.get("bold"):
            text = f"**{text}**"
        elif annotations.get("italic"):
            text = f"*{text}*"
        output.append(text)
    return "".join(output)


def notion_headers(token: str) -> dict:
    return {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28",
    }


def notion_request(method: str, url: str, headers: dict, **kwargs):
    max_attempts = 6
    for attempt in range(max_attempts):
        response = requests.request(method, url, headers=headers, timeout=30, **kwargs)
        if response.status_code != 429:
            response.raise_for_status()
            return response

        if attempt == max_attempts - 1:
            response.raise_for_status()

        retry_after = response.headers.get("Retry-After")
        try:
            delay = float(retry_after) if retry_after else 2 ** attempt
        except ValueError:
            delay = 2 ** attempt
        time.sleep(delay)

    raise SyncError("Notion request retry limit reached")


def notion_page_title(page: dict) -> str:
    for prop in page.get("properties", {}).values():
        if prop.get("type") == "title":
            return notion_rich_text(prop.get("title", [])) or "Untitled"
    return "Untitled"


def notion_children(block_id: str, headers: dict) -> Iterable[dict]:
    cursor = None
    while True:
        params = {"page_size": 100}
        if cursor:
            params["start_cursor"] = cursor
        response = notion_request(
            "GET",
            f"https://api.notion.com/v1/blocks/{block_id}/children",
            headers=headers,
            params=params,
        )
        payload = response.json()
        yield from payload.get("results", [])
        if not payload.get("has_more"):
            break
        cursor = payload.get("next_cursor")


def notion_markdown(block: dict, headers: dict) -> str:
    block_type = block.get("type")
    data = block.get(block_type) or {}
    rich_text = notion_rich_text(data.get("rich_text", []))
    if block_type == "paragraph":
        return rich_text + "\n\n"
    if block_type.startswith("heading_"):
        level = block_type.rsplit("_", 1)[-1]
        return "#" * int(level) + " " + rich_text + "\n\n"
    if block_type == "bulleted_list_item":
        return "- " + rich_text + "\n"
    if block_type == "numbered_list_item":
        return "1. " + rich_text + "\n"
    if block_type == "to_do":
        checkbox = "x" if data.get("checked") else " "
        return f"- [{checkbox}] {rich_text}\n"
    if block_type == "quote":
        return "> " + rich_text + "\n\n"
    if block_type == "divider":
        return "---\n\n"
    if block_type == "code":
        language = data.get("language") or ""
        return f"```{language}\n{rich_text}\n```\n\n"
    return ""


def sync_status(candidate_count: int, skipped_unsupported: int = 0) -> str:
    if candidate_count and skipped_unsupported:
        return "synced_with_candidates_and_skips"
    if candidate_count:
        return "synced_with_candidates"
    if skipped_unsupported:
        return "synced_with_skips"
    return "synced"


def sync_notion(output_root: Path, provider: dict, dry_run: bool, cache: dict | None = None) -> dict:
    token = env_value({}, provider, "token_env")
    root_id = provider.get("root_page_id")
    if not root_id:
        root_id = env_value({}, provider, "root_page_id_env")
    headers = notion_headers(token)

    response = notion_request(
        "GET",
        f"https://api.notion.com/v1/pages/{root_id}",
        headers=headers,
    )
    root = response.json()
    title = notion_page_title(root)

    candidate_count = 0
    skipped = 0
    cached_pages = cache.get("pages") if isinstance(cache, dict) and isinstance(cache.get("pages"), dict) else {}
    pages_cache: dict = {}

    def _record_page(page_id: str, relative_path: str, last_edited: str | None, write_result: str) -> None:
        # Only advance the cache when the canonical file holds the rendered
        # content (created/unchanged). Candidate-pending pages keep the old
        # cache entry so the next run re-renders until promotion lands.
        if write_result in {"created", "unchanged"}:
            dest = output_root / relative_path
            if dest.exists():
                pages_cache[page_id] = {
                    "path": relative_path,
                    "last_edited_time": last_edited,
                    "sha256": hash_file_sha256(dest),
                }
                return
        if page_id in cached_pages:
            pages_cache[page_id] = cached_pages[page_id]

    def render_page(page_id: str) -> str:
        nonlocal candidate_count, skipped
        parts = []
        for block in notion_children(page_id, headers):
            block_type = block.get("type")
            if block_type == "child_page":
                page_response = notion_request(
                    "GET",
                    f"https://api.notion.com/v1/pages/{block['id']}",
                    headers=headers,
                )
                child_page = page_response.json()
                child_title = notion_page_title(child_page)
                child_rel = f"notion/{safe_name(child_title)}.md"
                cached = cached_pages.get(block["id"])
                if (
                    cached
                    and cached.get("last_edited_time") == child_page.get("last_edited_time")
                    and cached.get("path") == child_rel
                ):
                    dest = output_root / child_rel
                    if dest.exists() and hash_file_sha256(dest) == cached.get("sha256"):
                        skipped += 1
                        pages_cache[block["id"]] = cached
                        continue
                child_content = f"# {child_title}\n\n" + render_page(block["id"])
                write_result = write_file(
                    output_root,
                    child_rel,
                    child_content.encode("utf-8"),
                    dry_run,
                )
                if write_result in {"candidate_created", "candidate_exists"}:
                    candidate_count += 1
                _record_page(block["id"], child_rel, child_page.get("last_edited_time"), write_result)
                continue
            if block_type == "child_database":
                continue
            parts.append(notion_markdown(block, headers))
            if block.get("has_children"):
                parts.append(render_page(block["id"]))
        return "".join(parts)

    content = f"# {title}\n\n" + render_page(root_id)
    root_rel = f"notion/{safe_name(title)}.md"
    write_result = write_file(
        output_root, root_rel, content.encode("utf-8"), dry_run
    )
    if write_result in {"candidate_created", "candidate_exists"}:
        candidate_count += 1
    _record_page(root_id, root_rel, root.get("last_edited_time"), write_result)

    status = sync_status(candidate_count)
    return {
        "status": status,
        "root": root_id,
        "documents": 1,
        "candidate_documents": candidate_count,
        "skipped_documents": skipped,
        "pages": pages_cache,
    }


def classify_dropbox_download_error(entry: object, exc: Exception) -> str:
    """Classify download errors without silently losing the source entry."""
    message = str(exc)
    if "unsupported_file" in message:
        return "unsupported_file"
    if "not_found" in message:
        return "not_found"
    return "error"


def dropbox_entry_context(entry: object) -> str:
    name = getattr(entry, "name", "unknown")
    path = getattr(entry, "path_lower", "unknown")
    file_id = getattr(entry, "id", "unknown")
    return f"name={name!r}, path_lower={path!r}, file_id={file_id!r}"


def sync_dropbox(output_root: Path, provider: dict, dry_run: bool, cache: dict | None = None) -> dict:
    import dropbox

    app_key = env_value({}, provider, "app_key_env")
    app_secret = env_value({}, provider, "app_secret_env")
    refresh_token = env_value({}, provider, "refresh_token_env")
    root_folder = os.getenv(provider.get("root_folder_env", ""))
    if not root_folder or root_folder == "/":
        root_folder = ""
    client = dropbox.Dropbox(
        oauth2_refresh_token=refresh_token,
        app_key=app_key,
        app_secret=app_secret,
    )

    count = 0
    candidate_count = 0
    skipped_unsupported = 0
    skipped_missing = 0
    skipped_incremental = 0
    skipped_oversized = 0
    oversized_files: list[dict] = []
    cached_files = cache.get("files") if isinstance(cache, dict) and isinstance(cache.get("files"), dict) else {}
    files_cache: dict = {}

    def walk(folder_path: str, relative_prefix: str) -> None:
        nonlocal count, candidate_count, skipped_unsupported, skipped_missing, skipped_incremental, skipped_oversized
        entries = client.files_list_folder(folder_path)
        while True:
            for entry in entries.entries:
                if isinstance(entry, dropbox.files.FileMetadata):
                    relative = "/".join(
                        safe_name(part)
                        for part in f"{relative_prefix}/{entry.name}".strip("/").split("/")
                    )
                    dest_rel = f"dropbox/{relative}"
                    sm_value = getattr(entry, "server_modified", None)
                    server_modified = sm_value.isoformat() if hasattr(sm_value, "isoformat") else (str(sm_value) if sm_value else None)
                    cached = cached_files.get(dest_rel)
                    if cached and cached.get("size") == getattr(entry, "size", None) and cached.get("server_modified") == server_modified:
                        dest = output_root / dest_rel
                        if dest.exists() and hash_file_sha256(dest) == cached.get("sha256"):
                            skipped_incremental += 1
                            files_cache[dest_rel] = cached
                            count += 1
                            continue
                    entry_size = getattr(entry, "size", None)
                    if is_oversized(entry_size):
                        skipped_oversized += 1
                        oversized_files.append({"path": dest_rel, "size": entry_size})
                        print(
                            f"Dropbox skipped oversized entry (>{MAX_SYNC_FILE_BYTES} bytes; GitHub limit) ({dropbox_entry_context(entry)})",
                            file=sys.stderr,
                        )
                        continue
                    tmp_download = None
                    try:
                        tmp_download = _download_temp_path(".dl-dropbox-")
                        if hasattr(client, "files_download_to_file"):
                            client.files_download_to_file(str(tmp_download), entry.path_lower)
                        else:
                            _, response = client.files_download(entry.path_lower)
                            tmp_download.write_bytes(response.content)
                    except dropbox.exceptions.ApiError as exc:
                        if tmp_download is not None:
                            try:
                                tmp_download.unlink(missing_ok=True)
                            except Exception:
                                pass
                        classification = classify_dropbox_download_error(entry, exc)
                        context = dropbox_entry_context(entry)
                        if (
                            getattr(exc.error, "is_folder", lambda: False)()
                            or classification == "unsupported_file"
                        ):
                            skipped_unsupported += 1
                            print(
                                f"Dropbox skipped unsupported entry ({context}): {exc}",
                                file=sys.stderr,
                            )
                            continue
                        if classification == "not_found":
                            # Entry vanished between listing and download (TOCTOU):
                            # the next listing is the truth, so skip instead of
                            # failing the whole provider (and the whole job).
                            skipped_missing += 1
                            print(
                                f"Dropbox skipped vanished entry ({context}): {exc}",
                                file=sys.stderr,
                            )
                            continue
                        raise SyncError(
                            f"Dropbox download failed ({context}): {exc}"
                        ) from exc
                    except Exception:
                        if tmp_download is not None:
                            try:
                                tmp_download.unlink(missing_ok=True)
                            except Exception:
                                pass
                        raise
                    try:
                        write_result = write_file_from_path(
                            output_root, dest_rel, tmp_download, dry_run
                        )
                    finally:
                        try:
                            if tmp_download is not None:
                                tmp_download.unlink(missing_ok=True)
                        except Exception:
                            pass
                    if write_result in {"candidate_created", "candidate_exists"}:
                        candidate_count += 1
                    if write_result in {"created", "unchanged"}:
                        dest = output_root / dest_rel
                        if dest.exists():
                            files_cache[dest_rel] = {
                                "size": getattr(entry, "size", None),
                                "server_modified": server_modified,
                                "sha256": hash_file_sha256(dest),
                            }
                    elif dest_rel in cached_files:
                        files_cache[dest_rel] = cached_files[dest_rel]
                    count += 1
                elif isinstance(entry, dropbox.files.FolderMetadata):
                    walk(
                        entry.path_lower,
                        f"{relative_prefix}/{safe_name(entry.name)}".strip("/"),
                    )
            if not entries.has_more:
                break
            entries = client.files_list_folder_continue(entries.cursor)

    walk(root_folder, "")

    status = sync_status(candidate_count, skipped_unsupported + skipped_missing + skipped_oversized)
    return {
        "status": status,
        "root": root_folder,
        "documents": count,
        "candidate_documents": candidate_count,
        "skipped_unsupported": skipped_unsupported,
        "skipped_missing": skipped_missing,
        "skipped_documents": skipped_incremental,
        "skipped_oversized": skipped_oversized,
        "oversized_files": oversized_files,
        "files": files_cache,
    }


def sync_box(output_root: Path, provider: dict, dry_run: bool, cache: dict | None = None) -> dict:
    from box_sdk_gen import BoxClient, BoxCCGAuth, CCGConfig

    root_id = env_value({}, provider, "root_folder_id_env")

    # Suporte a dois modos de autenticação Box:
    #   Opção A: JWT Server Authentication via BOX_JWT_CONFIG (JSON com private_key, etc.)
    #   Opção B: Client Credentials Grant via BOX_CLIENT_ID / BOX_CLIENT_SECRET / BOX_ENTERPRISE_ID
    jwt_config_env = provider.get("jwt_config_env")
    if jwt_config_env:
        jwt_config_value = os.getenv(jwt_config_env)
        if jwt_config_value:
            import base64

            raw = jwt_config_value
            try:
                account = json.loads(raw)
            except json.JSONDecodeError:
                try:
                    account = json.loads(base64.b64decode(raw).decode("utf-8"))
                except Exception:
                    raise SyncError(f"Invalid BOX_JWT_CONFIG: not valid JSON or base64 JSON")

            private_key = account.get("privateKey")
            private_key_password = account.get("privateKeyPassword", "")
            box_client_id = account.get("clientID")
            box_client_secret = account.get("clientSecret")
            box_enterprise_id = account.get("enterpriseID")

            if not all([private_key, box_client_id, box_client_secret]):
                raise SyncError(
                    "BOX_JWT_CONFIG missing required fields: privateKey, clientID, clientSecret"
                )

            ccg_config = CCGConfig(
                client_id=box_client_id,
                client_secret=box_client_secret,
                enterprise_id=box_enterprise_id,
                box_settings={
                    "appAuth": {
                        "privateKey": private_key,
                        "privateKeyPassword": private_key_password,
                        "publicKeyID": account.get("publicKeyID", ""),
                    }
                },
            )
            auth = BoxCCGAuth(config=ccg_config)
            client = BoxClient(auth=auth)
        else:
            # JWT env var name existe mas valor ausente → fallback para CCG
            client_id = env_value({}, provider, "client_id_env")
            client_secret = env_value({}, provider, "client_secret_env")
            enterprise_id = env_value({}, provider, "enterprise_id_env")

            ccg_config = CCGConfig(
                client_id=client_id,
                client_secret=client_secret,
                enterprise_id=enterprise_id,
            )
            auth = BoxCCGAuth(config=ccg_config)
            client = BoxClient(auth=auth)
    else:
        client_id = env_value({}, provider, "client_id_env")
        client_secret = env_value({}, provider, "client_secret_env")
        enterprise_id = env_value({}, provider, "enterprise_id_env")

        ccg_config = CCGConfig(
            client_id=client_id,
            client_secret=client_secret,
            enterprise_id=enterprise_id,
        )
        auth = BoxCCGAuth(config=ccg_config)
        client = BoxClient(auth=auth)

    count = 0
    candidate_count = 0
    skipped_oversized = 0
    skipped_incremental = 0
    oversized_files: list[dict] = []
    cached_files = cache.get("files") if isinstance(cache, dict) and isinstance(cache.get("files"), dict) else {}
    files_cache: dict = {}

    def walk(folder_id: str, relative_prefix: str) -> None:
        nonlocal count, candidate_count, skipped_oversized, skipped_incremental
        offset = 0
        while True:
            items_page = client.folders.get_folder_items(folder_id=folder_id, limit=100, offset=offset)
            entries = items_page.entries or []
            if not entries:
                break
            for entry in entries:
                item_type = entry.type.value if hasattr(entry.type, "value") else str(entry.type)
                if item_type == "file":
                    relative = "/".join(
                        safe_name(part)
                        for part in f"{relative_prefix}/{entry.name}".strip("/").split("/")
                    )
                    dest_rel = f"box/{relative}"
                    item_size = getattr(entry, "size", None)
                    modified_value = getattr(entry, "modified_at", None)
                    modified = modified_value.isoformat() if hasattr(modified_value, "isoformat") else (str(modified_value) if modified_value else None)
                    cached = cached_files.get(dest_rel)
                    if cache_hit(output_root, dest_rel, cached, item_size, modified):
                        skipped_incremental += 1
                        files_cache[dest_rel] = cached
                        count += 1
                        continue
                    if is_oversized(item_size):
                        skipped_oversized += 1
                        oversized_files.append({"path": dest_rel, "size": item_size})
                        print(
                            f"Box skipped oversized entry (>{MAX_SYNC_FILE_BYTES} bytes; GitHub limit) name={entry.name!r}",
                            file=sys.stderr,
                        )
                        continue
                    tmp_download = _download_temp_path(".dl-box-")
                    try:
                        with tmp_download.open("wb") as handle:
                            client.downloads.download_file_to_stream(
                                file_id=entry.id,
                                stream=handle,
                            )
                        write_result = write_file_from_path(
                            output_root, dest_rel, tmp_download, dry_run
                        )
                    finally:
                        try:
                            tmp_download.unlink(missing_ok=True)
                        except Exception:
                            pass
                    if write_result in {"candidate_created", "candidate_exists"}:
                        candidate_count += 1
                    if write_result in {"created", "unchanged"}:
                        dest = output_root / dest_rel
                        if dest.exists():
                            files_cache[dest_rel] = {
                                "size": item_size,
                                "modified": modified,
                                "sha256": hash_file_sha256(dest),
                            }
                    elif dest_rel in cached_files:
                        files_cache[dest_rel] = cached_files[dest_rel]
                    count += 1
                elif item_type == "folder":
                    nested_id = entry.id
                    walk(
                        nested_id,
                        f"{relative_prefix}/{safe_name(entry.name)}".strip("/"),
                    )
            offset += len(entries)

    walk(root_id, "")

    status = sync_status(candidate_count, skipped_oversized)
    return {
        "status": status,
        "root": root_id,
        "documents": count,
        "candidate_documents": candidate_count,
        "skipped_documents": skipped_incremental,
        "skipped_oversized": skipped_oversized,
        "oversized_files": oversized_files,
        "files": files_cache,
    }


def sync_google_drive(output_root: Path, provider: dict, dry_run: bool, cache: dict | None = None) -> dict:
    import base64
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaIoBaseDownload
    import io

    raw_json = env_value({}, provider, "service_account_json_env")
    try:
        account = json.loads(raw_json)
    except json.JSONDecodeError:
        account = json.loads(base64.b64decode(raw_json).decode("utf-8"))

    root_id = env_value({}, provider, "root_folder_id_env")
    credentials = service_account.Credentials.from_service_account_info(
        account,
        scopes=["https://www.googleapis.com/auth/drive.readonly"],
    )
    drive = build("drive", "v3", credentials=credentials, cache_discovery=False)

    count = 0
    candidate_count = 0
    skipped_oversized = 0
    skipped_incremental = 0
    oversized_files: list[dict] = []
    cached_files = cache.get("files") if isinstance(cache, dict) and isinstance(cache.get("files"), dict) else {}
    files_cache: dict = {}

    def walk(folder_id: str, relative_prefix: str) -> None:
        nonlocal count, candidate_count, skipped_oversized, skipped_incremental
        page_token = None
        while True:
            query = f"'{folder_id}' in parents and trashed=false"
            response = drive.files().list(
                q=query,
                pageSize=100,
                pageToken=page_token,
                fields="nextPageToken,files(id,name,mimeType,size,modifiedTime)",
            ).execute()
            for file in response.get("files", []):
                name = safe_name(file["name"])
                if file["mimeType"] == "application/vnd.google-apps.folder":
                    walk(
                        file["id"],
                        f"{relative_prefix}/{name}".strip("/"),
                    )
                    continue
                # Destination is derived from the MIME type before any download
                # so the incremental cache can skip unchanged files (DO-3).
                if file["mimeType"] == "application/vnd.google-apps.document":
                    relative = str(Path(name).with_suffix(".md"))
                elif file["mimeType"] == "application/vnd.google-apps.spreadsheet":
                    relative = str(Path(name).with_suffix(".csv"))
                elif file["mimeType"] == "application/vnd.google-apps.presentation":
                    relative = str(Path(name).with_suffix(".txt"))
                else:
                    relative = name
                relative = "/".join(
                    safe_name(part)
                    for part in f"{relative_prefix}/{relative}".strip("/").split("/")
                )
                dest_rel = f"google-drive/{relative}"
                raw_size = file.get("size")
                # Drive API reports size as a string; normalize so the
                # oversized guard and cache compare real integers.
                file_size = int(raw_size) if isinstance(raw_size, str) and raw_size.isdigit() else raw_size
                modified = file.get("modifiedTime")
                cached = cached_files.get(dest_rel)
                if file["mimeType"] != "application/vnd.google-apps.folder" and cache_hit(output_root, dest_rel, cached, file_size, modified):
                    skipped_incremental += 1
                    files_cache[dest_rel] = cached
                    count += 1
                    continue
                tmp_download = None
                try:
                    if file["mimeType"] == "application/vnd.google-apps.document":
                        content = drive.files().export_media(
                            fileId=file["id"], mimeType="text/markdown"
                        ).execute()
                        write_result = write_file(output_root, dest_rel, content, dry_run)
                    elif file["mimeType"] == "application/vnd.google-apps.spreadsheet":
                        content = drive.files().export_media(
                            fileId=file["id"], mimeType="text/csv"
                        ).execute()
                        write_result = write_file(output_root, dest_rel, content, dry_run)
                    elif file["mimeType"] == "application/vnd.google-apps.presentation":
                        content = drive.files().export_media(
                            fileId=file["id"], mimeType="text/plain"
                        ).execute()
                        write_result = write_file(output_root, dest_rel, content, dry_run)
                    else:
                        if is_oversized(file_size):
                            skipped_oversized += 1
                            oversized_files.append({"path": dest_rel, "size": file_size})
                            print(
                                f"Google Drive skipped oversized entry (>{MAX_SYNC_FILE_BYTES} bytes; GitHub limit) name={file['name']!r}",
                                file=sys.stderr,
                            )
                            continue
                        request = drive.files().get_media(fileId=file["id"])
                        tmp_download = _download_temp_path(".dl-gdrive-")
                        with tmp_download.open("wb") as handle:
                            downloader = MediaIoBaseDownload(handle, request, chunksize=1024 * 1024)
                            done = False
                            while not done:
                                _, done = downloader.next_chunk()
                        write_result = write_file_from_path(output_root, dest_rel, tmp_download, dry_run)
                finally:
                    if tmp_download is not None:
                        try:
                            tmp_download.unlink(missing_ok=True)
                        except Exception:
                            pass
                if write_result in {"candidate_created", "candidate_exists"}:
                    candidate_count += 1
                if write_result in {"created", "unchanged"}:
                    dest = output_root / dest_rel
                    if dest.exists():
                        files_cache[dest_rel] = {
                            "size": file_size,
                            "modified": modified,
                            "sha256": hash_file_sha256(dest),
                        }
                elif dest_rel in cached_files:
                    files_cache[dest_rel] = cached_files[dest_rel]
                count += 1
            page_token = response.get("nextPageToken")
            if not page_token:
                break

    walk(root_id, "")

    status = sync_status(candidate_count, skipped_oversized)
    return {
        "status": status,
        "root": root_id,
        "documents": count,
        "candidate_documents": candidate_count,
        "skipped_documents": skipped_incremental,
        "skipped_oversized": skipped_oversized,
        "oversized_files": oversized_files,
        "files": files_cache,
    }


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle)
    if not isinstance(config, dict):
        raise SyncError("Invalid sync configuration: top level must be a mapping")
    sources = config.get("sources")
    if not isinstance(sources, dict) or not sources:
        raise SyncError("Invalid sync configuration: 'sources' must be a non-empty mapping")
    for name, provider in sources.items():
        if not isinstance(provider, dict):
            raise SyncError(f"Invalid sync configuration: source {name!r} must be a mapping")
    sync_section = config.get("sync", {})
    if not isinstance(sync_section, dict):
        raise SyncError("Invalid sync configuration: 'sync' must be a mapping")
    return config


def main() -> int:
    parser = argparse.ArgumentParser(description="Synchronize external project documentation")
    parser.add_argument("--config", default="config/document-sync.yaml")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--promote-candidates",
        action="store_true",
        help="Promote hash-verified .candidates snapshots to their canonical paths instead of syncing",
    )
    parser.add_argument(
        "--prune-stale",
        action="store_true",
        help="Prune stale snapshot files listed by detect_stale_files (DO-5 step 2); without --dry-run it deletes them",
    )
    args = parser.parse_args()

    config = load_config(Path(args.config))
    try:
        configure_publication_policy(config)
    except SyncError as exc:
        print(f"Publication policy error: {exc}", file=sys.stderr)
        return 2
    BLOCKED_PUBLICATIONS.clear()
    sync_config = config.get("sync", {})
    output_root = Path(sync_config.get("output_root", "docs/sources"))

    if args.promote_candidates:
        result = promote_candidates(output_root, args.dry_run)
        print(json.dumps({"promote_candidates": result}, indent=2, sort_keys=True))
        return 0 if result["skipped"] == 0 else 1

    existing_manifest = load_existing_manifest(output_root)
    existing_sources = existing_manifest.get("sources") if isinstance(existing_manifest.get("sources"), dict) else {}

    providers = {
        "notion": sync_notion,
        "dropbox": sync_dropbox,
        "box": sync_box,
        "google_drive": sync_google_drive,
    }

    manifest = {
        "dry_run": args.dry_run,
        "sources": {},
    }
    failures = []

    for name, runner in providers.items():
        provider = config["sources"].get(name)
        if not provider or not provider.get("enabled"):
            manifest["sources"][name] = {"status": "disabled"}
            continue
        if not provider_has_approved_paths(name):
            manifest["sources"][name] = {"status": "blocked_no_approved_paths"}
            continue
        try:
            blocked_before = len(BLOCKED_PUBLICATIONS)
            # All four providers accept the previous manifest entry as an
            # incremental cache (DO-3); runners that cannot prove a hit
            # fall back to a full download (fail-safe).
            result = runner(output_root, provider, args.dry_run, existing_sources.get(name))
            if len(BLOCKED_PUBLICATIONS) > blocked_before:
                result["status"] = "blocked_unapproved_content"
            manifest["sources"][name] = result
        except Exception as exc:
            failures.append(name)
            manifest["sources"][name] = {"status": "failed", "error": str(exc)}
            print(f"{name}: failed: {exc}", file=sys.stderr)

    # Report-only lifecycle visibility (DO-5 step 1): stale paths and pending
    # candidates are recorded in the manifest, never deleted automatically.
    manifest["stale_files"] = detect_stale_files(existing_sources, manifest["sources"])
    manifest["candidate_files"] = inventory_candidates(output_root)
    manifest["blocked_publications"] = BLOCKED_PUBLICATIONS

    # DO-5 step 2: prune stale snapshot files (approved removal, gated by flag).
    if args.prune_stale:
        prune_result = prune_stale_files(output_root, manifest["stale_files"], dry_run=args.dry_run)
        if prune_result["removed"]:
            print(f"Pruned {len(prune_result['removed'])} stale files:", file=sys.stderr)
            for r in prune_result["removed"]:
                print(f"  - {r}", file=sys.stderr)
        if prune_result["skipped"]:
            print(f"Skipped {len(prune_result['skipped'])} files:", file=sys.stderr)
            for s in prune_result["skipped"]:
                print(f"  - {s}", file=sys.stderr)

    if not args.dry_run:
        manifest_bytes = json.dumps(manifest, indent=2, sort_keys=True).encode("utf-8")
        write_manifest(output_root, manifest_bytes)

    if failures:
        print(f"Synchronization completed with failures: {', '.join(failures)}", file=sys.stderr)
        return 1

    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
