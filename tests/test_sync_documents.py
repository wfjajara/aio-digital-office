import hashlib
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock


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


    def test_write_file_preserves_canonical_and_saves_changed_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            original = b"approved source snapshot"
            changed = b"new source content"
            module.write_file(root, "dropbox/report.md", original, False)

            result = module.write_file(root, "dropbox/report.md", changed, False)

            digest = hashlib.sha256(changed).hexdigest()
            candidate = (
                root / ".candidates" / "dropbox" /
                f"report.md.sha256-{digest}.candidate"
            )
            self.assertEqual(result, "candidate_created")
            self.assertEqual((root / "dropbox/report.md").read_bytes(), original)
            self.assertEqual(candidate.read_bytes(), changed)

    def test_write_manifest_overwrites_canonical_without_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "manifest.json").write_bytes(b"old manifest")

            module.write_manifest(root, b"new manifest")

            self.assertEqual((root / "manifest.json").read_bytes(), b"new manifest")
            self.assertFalse((root / ".candidates").exists())

    def test_is_oversized_uses_github_safe_margin(self):
        self.assertFalse(module.is_oversized(None))
        self.assertFalse(module.is_oversized(module.MAX_SYNC_FILE_BYTES))
        self.assertTrue(module.is_oversized(module.MAX_SYNC_FILE_BYTES + 1))
        self.assertLess(module.MAX_SYNC_FILE_BYTES, 100 * 1024 * 1024)

    def test_write_file_does_not_overwrite_existing_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            original = b"canonical"
            changed = b"candidate"
            module.write_file(root, "notion/page.md", original, False)

            first = module.write_file(root, "notion/page.md", changed, False)
            second = module.write_file(root, "notion/page.md", changed, False)

            self.assertEqual(first, "candidate_created")
            self.assertEqual(second, "candidate_exists")
            self.assertEqual((root / "notion/page.md").read_bytes(), original)

    def test_write_file_dry_run_does_not_create_canonical_or_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            result = module.write_file(root, "box/report.md", b"content", True)
            self.assertEqual(result, "dry_run")
            self.assertFalse((root / "box/report.md").exists())
            self.assertFalse((root / ".candidates").exists())

    def test_sync_status_reports_candidates_and_skips(self):
        cases = [
            ((0, 0), "synced"),
            ((2, 0), "synced_with_candidates"),
            ((0, 3), "synced_with_skips"),
            ((2, 3), "synced_with_candidates_and_skips"),
        ]
        for args, expected in cases:
            with self.subTest(args=args):
                self.assertEqual(module.sync_status(*args), expected)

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


    def test_promote_candidates_moves_verified_candidate_to_canonical(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module.write_file(root, "notion/page.md", b"old", False)
            self.assertEqual(module.write_file(root, "notion/page.md", b"new-content", False), "candidate_created")
            summary = module.promote_candidates(root, False)
            self.assertEqual(summary["promoted"], 1)
            self.assertEqual(summary["skipped"], 0)
            self.assertEqual((root / "notion" / "page.md").read_bytes(), b"new-content")
            self.assertEqual(list((root / ".candidates").rglob("*.candidate")), [])

    def test_promote_candidates_skips_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module.write_file(root, "notion/page.md", b"old", False)
            module.write_file(root, "notion/page.md", b"new", False)
            candidate = next((root / ".candidates").rglob("*.candidate"))
            candidate.write_bytes(b"tampered")
            summary = module.promote_candidates(root, False)
            self.assertEqual(summary["promoted"], 0)
            self.assertEqual(summary["skipped"], 1)
            self.assertEqual((root / "notion" / "page.md").read_bytes(), b"old")

    def test_notion_incremental_skips_unchanged_subtree(self):
        class Resp:
            def __init__(self, payload):
                self._payload = payload

            def json(self):
                return self._payload

        calls = []

        def fake_request(method, url, headers=None, params=None, **_kwargs):
            calls.append(url)
            if url.endswith("/pages/root1"):
                return Resp({
                    "id": "root1",
                    "last_edited_time": "2026-12-01T00:00:00Z",
                    "properties": {"title": {"type": "title", "title": [{"plain_text": "Root"}]}},
                })
            if url.endswith("/pages/child1"):
                return Resp({
                    "id": "child1",
                    "last_edited_time": "2026-12-01T00:00:00Z",
                    "properties": {"title": {"type": "title", "title": [{"plain_text": "Child"}]}},
                })
            if url.endswith("/blocks/root1/children"):
                return Resp({"results": [{"id": "child1", "type": "child_page", "child_page": {"title": "Child"}}], "has_more": False})
            if url.endswith("/blocks/child1/children"):
                return Resp({"results": [{"id": "b2", "type": "paragraph", "paragraph": {"rich_text": [{"plain_text": "hello", "annotations": {}}]}, "has_children": False}], "has_more": False})
            raise AssertionError(f"unexpected url {url}")

        provider = {"token_env": "NOTION_TOKEN", "root_page_id": "root1"}
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with mock.patch.dict(os.environ, {"NOTION_TOKEN": "test-token"}):
                with mock.patch.object(module, "notion_request", fake_request):
                    first = module.sync_notion(root, provider, False, cache=None)
                    self.assertTrue((root / "notion" / "Child.md").exists())
                    self.assertEqual(sum(1 for u in calls if "blocks/child1/children" in u), 1)
                    calls.clear()
                    second = module.sync_notion(root, provider, False, cache={"pages": first["pages"]})
                    self.assertEqual([u for u in calls if "blocks/child1/children" in u], [])
                    self.assertGreaterEqual(second["skipped_documents"], 1)


if __name__ == "__main__":
    unittest.main()
