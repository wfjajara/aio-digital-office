import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock


spec = importlib.util.spec_from_file_location(
    "upload_dropbox_report",
    Path(__file__).parents[1] / "scripts" / "upload_dropbox_report.py",
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class UploadDropboxReportTests(unittest.TestCase):
    def test_build_dest_with_root_folder(self):
        self.assertEqual(
            module.build_dest(
                "/AIO Digital Office/",
                "registros-manutencao-2026-12-13/aio-digital-office-continuacao.md",
            ),
            "/AIO Digital Office/registros-manutencao-2026-12-13/aio-digital-office-continuacao.md",
        )

    def test_build_dest_with_app_root(self):
        self.assertEqual(
            module.build_dest(
                "/",
                "registros-manutencao-2026-12-13/aio-digital-office-relatorio.md",
            ),
            "/registros-manutencao-2026-12-13/aio-digital-office-relatorio.md",
        )

    def test_build_dest_rejects_traversal_and_empty(self):
        for value in ("../escape.md", " ", "/registros-manutencao-2026-12-13/aio-digital-office-x.md"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                module.build_dest("/", value)

    def test_build_dest_rejects_unapproved_destinations(self):
        for value in (
            "private/secret.md",
            "registros-manutencao-2026-12-13/other-file.md",
            "registros-manutencao-2026-12-13/aio-digital-office-x.txt",
            "registros-manutencao-2026-12-13\\\\aio-digital-office-x.md",
        ):
            with self.subTest(value=value), self.assertRaises(ValueError):
                module.build_dest("/", value)

    def test_resolve_source_accepts_only_approved_report_in_workspace(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            report = root / "docs" / "operations" / "maintenance-report-2026-12-13.md"
            report.parent.mkdir(parents=True)
            report.write_text("report", encoding="utf-8")
            self.assertEqual(
                module.resolve_source("docs/operations/maintenance-report-2026-12-13.md", temp),
                report.resolve(),
            )

    def test_resolve_source_rejects_paths_outside_allowlist(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            private = root / "secrets.md"
            private.write_text("secret", encoding="utf-8")
            for value in ("secrets.md", "../secrets.md", str(private)):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    module.resolve_source(value, temp)

    def test_resolve_source_rejects_symlink_escape(self):
        with tempfile.TemporaryDirectory() as temp, tempfile.TemporaryDirectory() as outside:
            root = Path(temp)
            secret = Path(outside) / "maintenance-report-leak.md"
            secret.write_text("secret", encoding="utf-8")
            docs = root / "docs" / "operations"
            docs.mkdir(parents=True)
            link = docs / "maintenance-report-link.md"
            try:
                link.symlink_to(secret)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks unavailable in this environment")
            with self.assertRaises(ValueError):
                module.resolve_source("docs/operations/maintenance-report-link.md", temp)

    def test_require_env_names_missing_variable(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(SystemExit) as ctx:
                module.require_env("DROPBOX_APP_KEY")
        self.assertIn("DROPBOX_APP_KEY", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
