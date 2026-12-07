import importlib.util
import tempfile
import unittest
from pathlib import Path


spec = importlib.util.spec_from_file_location(
    "sync_documents",
    Path(__file__).parents[1] / "scripts" / "sync_documents.py",
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class SyncDocumentsTests(unittest.TestCase):
    def test_safe_name_removes_unsafe_characters(self):
        self.assertEqual(module.safe_name("A/B: Q&A"), "A_B_Q_A")

    def test_safe_name_has_fallback(self):
        self.assertEqual(module.safe_name(""), "untitled")

    def test_notion_rich_text_applies_bold(self):
        rich_text = [{
            "plain_text": "Important",
            "annotations": {"bold": True},
        }]
        self.assertEqual(module.notion_rich_text(rich_text), "**Important**")

    def test_write_file_does_not_duplicate_identical_content(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module.write_file(root, "source/example.md", b"same", False)
            first = (root / "source/example.md").stat().st_mtime_ns
            module.write_file(root, "source/example.md", b"same", False)
            second = (root / "source/example.md").stat().st_mtime_ns
            self.assertEqual(first, second)


    def test_dropbox_error_classifier_distinguishes_unsupported(self):
        entry = object()
        self.assertEqual(
            module.classify_dropbox_download_error(entry, RuntimeError("unsupported_file")),
            "unsupported_file",
        )

    def test_dropbox_error_classifier_distinguishes_not_found(self):
        entry = object()
        self.assertEqual(
            module.classify_dropbox_download_error(entry, RuntimeError("path not_found")),
            "not_found",
        )

    def test_dropbox_error_classifier_preserves_unknown_errors(self):
        entry = object()
        self.assertEqual(
            module.classify_dropbox_download_error(entry, RuntimeError("rate limited")),
            "error",
        )

    def test_dropbox_entry_context_includes_name_path_and_id(self):
        class Entry:
            name = "report.paper"
            path_lower = "/reports/report.paper"
            id = "id:123"

        context = module.dropbox_entry_context(Entry())
        self.assertIn("report.paper", context)
        self.assertIn("/reports/report.paper", context)
        self.assertIn("id:123", context)

    def test_config_loader_accepts_sources(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sync.yaml"
            path.write_text("sources:\n  notion:\n    enabled: false\n", encoding="utf-8")
            config = module.load_config(path)
            self.assertFalse(config["sources"]["notion"]["enabled"])


if __name__ == "__main__":
    unittest.main()
