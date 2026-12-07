#!/usr/bin/env python3

import argparse
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

import requests
import yaml


TEXT_SUFFIXES = {
    ".md", ".markdown", ".txt", ".csv", ".json", ".xml", ".html",
    ".htm", ".yaml", ".yml", ".py", ".js", ".ts", ".sh", ".css",
}


class SyncError(RuntimeError):
    pass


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


def write_file(output_root: Path, relative_path: str, content: bytes, dry_run: bool) -> str:
    """
    Write a new snapshot, leave identical snapshots untouched, and preserve
    changed content as a hash-addressed candidate instead of replacing it.
    Candidate promotion is deliberately a separate reviewed operation.
    """
    destination = output_root / relative_path
    if dry_run:
        return "dry_run"

    destination.parent.mkdir(parents=True, exist_ok=True)
    if not destination.exists():
        destination.write_bytes(content)
        return "created"

    existing = destination.read_bytes()
    if existing == content:
        return "unchanged"

    digest = hashlib.sha256(content).hexdigest()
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


def sync_notion(output_root: Path, provider: dict, dry_run: bool) -> dict:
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

    def render_page(page_id: str) -> str:
        nonlocal candidate_count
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
                child_content = f"# {child_title}\n\n" + render_page(block["id"])
                write_result = write_file(
                    output_root,
                    f"notion/{safe_name(child_title)}.md",
                    child_content.encode("utf-8"),
                    dry_run,
                )
                if write_result in {"candidate_created", "candidate_exists"}:
                    candidate_count += 1
                continue
            if block_type == "child_database":
                continue
            parts.append(notion_markdown(block, headers))
            if block.get("has_children"):
                parts.append(render_page(block["id"]))
        return "".join(parts)

    content = f"# {title}\n\n" + render_page(root_id)
    write_result = write_file(
        output_root, f"notion/{safe_name(title)}.md", content.encode("utf-8"), dry_run
    )
    if write_result in {"candidate_created", "candidate_exists"}:
        candidate_count += 1

    status = sync_status(candidate_count)
    return {
        "status": status,
        "root": root_id,
        "documents": 1,
        "candidate_documents": candidate_count,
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


def sync_dropbox(output_root: Path, provider: dict, dry_run: bool) -> dict:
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

    def walk(folder_path: str, relative_prefix: str) -> None:
        nonlocal count, candidate_count, skipped_unsupported
        entries = client.files_list_folder(folder_path)
        while True:
            for entry in entries.entries:
                if isinstance(entry, dropbox.files.FileMetadata):
                    relative = "/".join(
                        safe_name(part)
                        for part in f"{relative_prefix}/{entry.name}".strip("/").split("/")
                    )
                    try:
                        _, response = client.files_download(entry.path_lower)
                    except dropbox.exceptions.ApiError as exc:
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
                            raise SyncError(
                                "Dropbox entry disappeared or moved after listing "
                                f"({context}): {exc}"
                            ) from exc
                        raise SyncError(
                            f"Dropbox download failed ({context}): {exc}"
                        ) from exc
                    write_result = write_file(
                        output_root, f"dropbox/{relative}", response.content, dry_run
                    )
                    if write_result in {"candidate_created", "candidate_exists"}:
                        candidate_count += 1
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

    status = sync_status(candidate_count, skipped_unsupported)
    return {
        "status": status,
        "root": root_folder,
        "documents": count,
        "candidate_documents": candidate_count,
        "skipped_unsupported": skipped_unsupported,
    }


def sync_box(output_root: Path, provider: dict, dry_run: bool) -> dict:
    import json as json_module
    import requests as http
    from boxsdk import JWTAuth, Client

    jwt_json = env_value({}, provider, "jwt_config_env")
    root_id = env_value({}, provider, "root_folder_id_env")
    jwt_auth = JWTAuth.from_settings_dictionary(json_module.loads(jwt_json))
    client = Client(jwt_auth)
    folder = client.folder(folder_id=root_id)

    count = 0
    candidate_count = 0

    def walk(current_folder, relative_prefix: str) -> None:
        nonlocal count, candidate_count
        offset = 0
        while True:
            items = current_folder.get_items(limit=100, offset=offset)
            if not items:
                break
            for item in items:
                if item.type == "file":
                    relative = "/".join(
                        safe_name(part)
                        for part in f"{relative_prefix}/{item.name}".strip("/").split("/")
                    )
                    download_url = client.file(file_id=item.id).get_download_url()
                    response = http.get(
                        download_url,
                        headers={"Authorization": f"Bearer {jwt_auth.access_token}"},
                        timeout=60,
                    )
                    response.raise_for_status()
                    write_result = write_file(
                        output_root, f"box/{relative}", response.content, dry_run
                    )
                    if write_result in {"candidate_created", "candidate_exists"}:
                        candidate_count += 1
                    count += 1
                elif item.type == "folder":
                    nested = client.folder(folder_id=item.id)
                    walk(
                        nested,
                        f"{relative_prefix}/{safe_name(item.name)}".strip("/"),
                    )
            offset += len(items)

    walk(folder, "")

    status = "synced_with_candidates" if candidate_count else "synced"
    return {
        "status": status,
        "root": root_id,
        "documents": count,
        "candidate_documents": candidate_count,
    }


def google_export_mime(suffix: str) -> tuple[str, str]:
    if suffix in {".doc", ".docx"}:
        return "application/vnd.google-apps.document", ".md"
    if suffix in {".xls", ".xlsx"}:
        return "application/vnd.google-apps.spreadsheet", ".csv"
    if suffix in {".ppt", ".pptx"}:
        return "application/vnd.google-apps.presentation", ".txt"
    return "", suffix


def sync_google_drive(output_root: Path, provider: dict, dry_run: bool) -> dict:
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

    def walk(folder_id: str, relative_prefix: str) -> None:
        nonlocal count, candidate_count
        page_token = None
        while True:
            query = f"'{folder_id}' in parents and trashed=false"
            response = drive.files().list(
                q=query,
                pageSize=100,
                pageToken=page_token,
                fields="nextPageToken,files(id,name,mimeType)",
            ).execute()
            for file in response.get("files", []):
                name = safe_name(file["name"])
                if file["mimeType"] == "application/vnd.google-apps.folder":
                    walk(
                        file["id"],
                        f"{relative_prefix}/{name}".strip("/"),
                    )
                    continue
                if file["mimeType"] == "application/vnd.google-apps.document":
                    content = drive.files().export_media(
                        fileId=file["id"], mimeType="text/markdown"
                    ).execute()
                    relative = str(Path(name).with_suffix(".md"))
                elif file["mimeType"] == "application/vnd.google-apps.spreadsheet":
                    content = drive.files().export_media(
                        fileId=file["id"], mimeType="text/csv"
                    ).execute()
                    relative = str(Path(name).with_suffix(".csv"))
                elif file["mimeType"] == "application/vnd.google-apps.presentation":
                    content = drive.files().export_media(
                        fileId=file["id"], mimeType="text/plain"
                    ).execute()
                    relative = str(Path(name).with_suffix(".txt"))
                else:
                    request = drive.files().get_media(fileId=file["id"])
                    buffer = io.BytesIO()
                    downloader = MediaIoBaseDownload(buffer, request)
                    done = False
                    while not done:
                        _, done = downloader.next_chunk()
                    content = buffer.getvalue()
                    relative = name
                relative = "/".join(
                    safe_name(part)
                    for part in f"{relative_prefix}/{relative}".strip("/").split("/")
                )
                write_result = write_file(
                    output_root, f"google-drive/{relative}", content, dry_run
                )
                if write_result in {"candidate_created", "candidate_exists"}:
                    candidate_count += 1
                count += 1
            page_token = response.get("nextPageToken")
            if not page_token:
                break

    walk(root_id, "")

    status = "synced_with_candidates" if candidate_count else "synced"
    return {
        "status": status,
        "root": root_id,
        "documents": count,
        "candidate_documents": candidate_count,
    }


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle)
    if not isinstance(config, dict) or "sources" not in config:
        raise SyncError("Invalid sync configuration")
    return config


def main() -> int:
    parser = argparse.ArgumentParser(description="Synchronize external project documentation")
    parser.add_argument("--config", default="config/document-sync.yaml")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    config = load_config(Path(args.config))
    sync_config = config.get("sync", {})
    output_root = Path(sync_config.get("output_root", "docs/sources"))

    providers = {
        "notion": sync_notion,
        "dropbox": sync_dropbox,
        "box": sync_box,
        "google_drive": sync_google_drive,
    }

    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dry_run": args.dry_run,
        "sources": {},
    }
    failures = []

    for name, runner in providers.items():
        provider = config["sources"].get(name)
        if not provider or not provider.get("enabled"):
            manifest["sources"][name] = {"status": "disabled"}
            continue
        try:
            manifest["sources"][name] = runner(output_root, provider, args.dry_run)
        except Exception as exc:
            failures.append(name)
            manifest["sources"][name] = {"status": "failed", "error": str(exc)}
            print(f"{name}: failed: {exc}", file=sys.stderr)

    if not args.dry_run:
        manifest_bytes = json.dumps(manifest, indent=2, sort_keys=True).encode("utf-8")
        write_file(output_root, "manifest.json", manifest_bytes, False)

    if failures:
        print(f"Synchronization completed with failures: {', '.join(failures)}", file=sys.stderr)
        return 1

    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
