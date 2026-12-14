#!/usr/bin/env python3
"""Upload one approved maintenance report to Dropbox without overwriting.

Credentials come only from environment variables (GitHub Secrets in CI).
The source is restricted to docs/operations/maintenance-report-*.md inside
GITHUB_WORKSPACE. The destination is restricted to the dated registration
folder and add-only mode is used so an existing Dropbox file is never replaced.
"""
import argparse
import os
import re
import sys
from pathlib import Path, PurePosixPath


DEST_PATTERN = re.compile(
    r"registros-manutencao-\\d{4}-\\d{2}-\\d{2}/aio-digital-office-[a-z0-9][a-z0-9-]*\\.md"
)


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"Missing required environment variable: {name}")
    return value


def resolve_source(source_arg: str, workspace: str) -> Path:
    """Resolve and validate a report path strictly within the GitHub workspace."""
    raw = Path(source_arg)
    if raw.is_absolute() or ".." in raw.parts:
        raise ValueError("Source must be a relative path inside GITHUB_WORKSPACE")
    root = Path(workspace).resolve(strict=True)
    source = (root / raw).resolve(strict=True)
    try:
        relative = source.relative_to(root)
    except ValueError as exc:
        raise ValueError("Source resolves outside GITHUB_WORKSPACE") from exc
    if (
        len(relative.parts) != 3
        or relative.parts[:2] != ("docs", "operations")
        or not relative.name.startswith("maintenance-report-")
        or source.suffix.lower() != ".md"
        or not source.is_file()
    ):
        raise ValueError("Only docs/operations/maintenance-report-*.md files may be uploaded")
    return source


def build_dest(root: str, dest: str) -> str:
    """Join the Dropbox root and a narrowly allowlisted relative report path."""
    if not dest or dest.startswith("/") or "\\" in dest:
        raise ValueError(f"Unsafe Dropbox destination: {dest!r}")
    path = PurePosixPath(dest)
    if (
        path.is_absolute()
        or any(part in ("", ".", "..") for part in path.parts)
        or not DEST_PATTERN.fullmatch(path.as_posix())
    ):
        raise ValueError(f"Destination is outside the approved report allowlist: {dest!r}")
    root_norm = "/" + root.strip().strip("/") if root.strip().strip("/") else ""
    return f"{root_norm}/{path.as_posix()}"


def upload(source: Path, dest: str):
    from dropbox.files import WriteMode
    import dropbox

    dbx = dropbox.Dropbox(
        oauth2_refresh_token=require_env("DROPBOX_REFRESH_TOKEN"),
        app_key=require_env("DROPBOX_APP_KEY"),
        app_secret=require_env("DROPBOX_APP_SECRET"),
    )
    return dbx.files_upload(source.read_bytes(), dest, mode=WriteMode("add"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, help="Approved maintenance report path inside GITHUB_WORKSPACE")
    parser.add_argument("--dest", required=True, help="Allowlisted dated registration path relative to the Dropbox root")
    args = parser.parse_args()

    try:
        source = resolve_source(args.source, require_env("GITHUB_WORKSPACE"))
        dest = build_dest(require_env("DROPBOX_ROOT_FOLDER"), args.dest)
    except (OSError, ValueError) as exc:
        print(f"Upload rejected: {exc}", file=sys.stderr)
        return 2

    meta = upload(source, dest)
    print(f"UPLOADED path={meta.path_display} id={meta.id} size={meta.size}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
