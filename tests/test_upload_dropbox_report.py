import importlib.util
import os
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
            module.build_dest("/AIO Digital Office/", "registros/relatorio.md"),
            "/AIO Digital Office/registros/relatorio.md",
        )

    def test_build_dest_with_app_root(self):
        self.assertEqual(module.build_dest("/", "relatorio.md"), "/relatorio.md")
        self.assertEqual(module.build_dest("", "relatorio.md"), "/relatorio.md")

    def test_build_dest_rejects_traversal_and_empty(self):
        with self.assertRaises(ValueError):
            module.build_dest("/", "../escape.md")
        with self.assertRaises(ValueError):
            module.build_dest("/", "  ")

    def test_require_env_names_missing_variable(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(SystemExit) as ctx:
                module.require_env("DROPBOX_APP_KEY")
        self.assertIn("DROPBOX_APP_KEY", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
