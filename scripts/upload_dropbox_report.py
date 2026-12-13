#!/usr/bin/env python3
"""Upload a single report file to Dropbox (registration channel).

Credentials come only from environment variables (GitHub Secrets in CI).
Values are never printed; only the uploaded path/id/size are emitted.
Used by .github/workflows/upload-dropbox-report.yml (workflow_dispatch).
"""
import argparse
import os
import sys
from pathlib import Path


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"Missing required environment variable: {name}")
    return value


def build_dest(root: str, dest: str) -> str:
    """Join the Dropbox root folder and a relative destination path."""
    dest_norm = dest.strip().lstrip("/")
    if not dest_norm or ".." in Path(dest_norm).parts:
        raise ValueError(f"Unsafe Dropbox destination: {dest!r}")
    root_norm = "/" + root.strip().strip("/") if root.strip().strip("/") else ""
    return f"{root_norm}/{dest_norm}"


def upload(source: Path, dest: str):
    from dropbox.files import WriteMode
    import dropbox

    dbx = dropbox.Dropbox(
        oauth2_refresh_token=require_env("DROPBOX_REFRESH_TOKEN"),
        app_key=require_env("DROPBOX_APP_KEY"),
        app_secret=require_env("DROPBOX_APP_SECRET"),
    )
    return dbx.files_upload(source.read_bytes(), dest, mode=WriteMode("overwrite"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, help="Local report file to upload")
    parser.add_argument("--dest", required=True, help="Destination path relative to the Dropbox root folder")
    args = parser.parse_args()

    source = Path(args.source)
    if not source.is_file():
        print(f"Source file not found: {source}", file=sys.stderr)
        return 2
    dest = build_dest(require_env("DROPBOX_ROOT_FOLDER"), args.dest)
    meta = upload(source, dest)
    print(f"UPLOADED path={meta.path_display} id={meta.id} size={meta.size}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
