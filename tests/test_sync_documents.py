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
    def setUp(self):
        # Legacy candidate-flow tests exercise the ungated path explicitly;
        # production default (ALLOW_UNGATED_WRITES=False) is covered by dedicated tests.
        module.ALLOW_UNGATED_WRITES = True

    def tearDown(self):
        module.ALLOW_UNGATED_WRITES = False
        module.BLOCKED_PUBLICATIONS.clear()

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


    def test_cache_hit_requires_size_modified_and_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            dest = root / "box/report.md"
            dest.parent.mkdir(parents=True)
            dest.write_bytes(b"content")
            digest = hashlib.sha256(b"content").hexdigest()
            cached = {"size": 7, "modified": "2026-12-01T00:00:00Z", "sha256": digest}
            self.assertTrue(module.cache_hit(root, "box/report.md", cached, 7, "2026-12-01T00:00:00Z"))
            self.assertFalse(module.cache_hit(root, "box/report.md", cached, 8, "2026-12-01T00:00:00Z"))
            self.assertFalse(module.cache_hit(root, "box/report.md", cached, 7, "2026-12-02T00:00:00Z"))
            self.assertFalse(module.cache_hit(root, "box/report.md", cached, 7, None))
            self.assertFalse(module.cache_hit(root, "box/report.md", None, 7, "2026-12-01T00:00:00Z"))
            self.assertFalse(module.cache_hit(root, "box/missing.md", cached, 7, "2026-12-01T00:00:00Z"))
            dest.write_bytes(b"tampered")
            self.assertFalse(module.cache_hit(root, "box/report.md", cached, 7, "2026-12-01T00:00:00Z"))

    def test_detect_stale_files_is_report_only_and_skips_failed_providers(self):
        previous = {
            "notion": {"pages": {"id1": {"path": "notion/Gone.md"}, "id2": {"path": "notion/Kept.md"}}},
            "dropbox": {"files": {"dropbox/a.md": {}, "dropbox/b.md": {}}},
            "box": {"files": {"box/old.md": {}}},
        }
        current = {
            "notion": {"status": "synced", "pages": {"id2": {"path": "notion/Kept.md"}}},
            "dropbox": {"status": "synced", "files": {"dropbox/a.md": {}}},
            "box": {"status": "failed", "error": "boom"},
        }
        stale = module.detect_stale_files(previous, current)
        self.assertEqual(stale["notion"], ["notion/Gone.md"])
        self.assertEqual(stale["dropbox"], ["dropbox/b.md"])
        self.assertNotIn("box", stale)

    def test_inventory_candidates_reports_pending_candidates_with_age(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module.write_file(root, "notion/page.md", b"old", False)
            module.write_file(root, "notion/page.md", b"new", False)
            inventory = module.inventory_candidates(root)
            self.assertEqual(len(inventory), 1)
            self.assertTrue(inventory[0]["path"].endswith(".candidate"))
            self.assertGreaterEqual(inventory[0]["age_days"], 0)

    def test_inventory_candidates_empty_without_candidates_dir(self):
        with tempfile.TemporaryDirectory() as temp:
            self.assertEqual(module.inventory_candidates(Path(temp)), [])

    def test_config_loader_rejects_invalid_shapes(self):
        cases = [
            "sources: []\n",
            "sources:\n  notion: not-a-mapping\n",
            "sync: not-a-mapping\nsources:\n  notion:\n    enabled: true\n",
            "just_a_string\n",
        ]
        for text in cases:
            with self.subTest(text=text):
                with tempfile.TemporaryDirectory() as temp:
                    path = Path(temp) / "sync.yaml"
                    path.write_text(text, encoding="utf-8")
                    with self.assertRaises(module.SyncError):
                        module.load_config(path)

    def test_workflows_have_no_duplicate_top_level_keys(self):
        # Regression guard (2026-12-13): a duplicated top-level `permissions:`
        # key in document-sync.yml caused GitHub Actions startup failure
        # ("workflow file issue") while YAML parsers silently keep the last.
        import yaml

        workflows_dir = Path(__file__).parents[1] / ".github" / "workflows"
        for name in ("document-sync.yml", "test-sync.yml"):
            with self.subTest(workflow=name):
                node = yaml.compose((workflows_dir / name).read_text(encoding="utf-8"))
                keys = [key.value for key, _value in node.value]
                self.assertEqual(len(keys), len(set(keys)), f"duplicate top-level keys in {name}: {keys}")

    def test_google_drive_incremental_skips_unchanged_file(self):
        import sys
        import types

        export_calls = []

        class FakeCredentials:
            @staticmethod
            def from_service_account_info(info, scopes=None):
                return object()

        class FakeExecute:
            def __init__(self, payload):
                self._payload = payload

            def execute(self):
                return self._payload

        class FakeFiles:
            def list(self, q=None, pageSize=None, pageToken=None, fields=None):
                self._fields = fields
                return FakeExecute({
                    "files": [{
                        "id": "file1", "name": "Report",
                        "mimeType": "application/vnd.google-apps.document",
                        "modifiedTime": "2026-12-01T00:00:00Z",
                    }],
                })

            def export_media(self, fileId=None, mimeType=None):
                export_calls.append(fileId)
                return FakeExecute(b"# Report\n")

        class FakeDrive:
            def files(self):
                return FakeFiles()

        google_mod = types.ModuleType("google")
        oauth2_mod = types.ModuleType("google.oauth2")
        sa_mod = types.ModuleType("google.oauth2.service_account")
        sa_mod.Credentials = FakeCredentials
        discovery_mod = types.ModuleType("googleapiclient.discovery")
        discovery_mod.build = lambda *a, **k: FakeDrive()
        http_mod = types.ModuleType("googleapiclient.http")
        http_mod.MediaIoBaseDownload = object
        gapi_mod = types.ModuleType("googleapiclient")

        fake_modules = {
            "google": google_mod,
            "google.oauth2": oauth2_mod,
            "google.oauth2.service_account": sa_mod,
            "googleapiclient": gapi_mod,
            "googleapiclient.discovery": discovery_mod,
            "googleapiclient.http": http_mod,
        }
        provider = {
            "service_account_json_env": "GOOGLE_SERVICE_ACCOUNT_JSON",
            "root_folder_id_env": "GOOGLE_DRIVE_ROOT_FOLDER_ID",
        }
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            env = {
                "GOOGLE_SERVICE_ACCOUNT_JSON": "{}",
                "GOOGLE_DRIVE_ROOT_FOLDER_ID": "root1",
            }
            with mock.patch.dict(os.environ, env):
                with mock.patch.dict(sys.modules, fake_modules):
                    first = module.sync_google_drive(root, provider, False, cache=None)
                    self.assertEqual(len(export_calls), 1)
                    self.assertIn("google-drive/Report.md", first["files"])
                    second = module.sync_google_drive(root, provider, False, cache={"files": first["files"]})
                    self.assertEqual(len(export_calls), 1)
                    self.assertGreaterEqual(second["skipped_documents"], 1)
                    self.assertIn("google-drive/Report.md", second["files"])



    def test_publication_gate_denies_unapproved_content_without_writing_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            content = b"private source material"
            with mock.patch.object(module, "PUBLICATION_POLICY", {"mode": "sha256_allowlist", "approved_sha256": {}}):
                module.BLOCKED_PUBLICATIONS.clear()
                result = module.write_file(root, "dropbox/private.md", content, False)
            self.assertEqual(result, "blocked_unapproved")
            self.assertFalse((root / "dropbox/private.md").exists())
            self.assertFalse((root / ".candidates").exists())
            self.assertEqual(module.BLOCKED_PUBLICATIONS[0]["path"], "dropbox/private.md")
            self.assertEqual(module.BLOCKED_PUBLICATIONS[0]["sha256"], hashlib.sha256(content).hexdigest())

    def test_publication_gate_requires_exact_path_and_sha256(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            content = b"approved public snapshot"
            digest = hashlib.sha256(content).hexdigest()
            policy = {"mode": "sha256_allowlist", "approved_sha256": {"dropbox/approved.md": digest}}
            with mock.patch.object(module, "PUBLICATION_POLICY", policy):
                module.BLOCKED_PUBLICATIONS.clear()
                result = module.write_file(root, "dropbox/approved.md", content, False)
                denied = module.write_file(root, "dropbox/other.md", content, False)
            self.assertEqual(result, "created")
            self.assertEqual(denied, "blocked_unapproved")
            self.assertEqual((root / "dropbox/approved.md").read_bytes(), content)
            self.assertFalse((root / "dropbox/other.md").exists())

    def test_publication_gate_rejects_changed_hash_without_overwriting_canonical(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            original = b"approved version"
            changed = b"unapproved changed version"
            (root / "dropbox").mkdir()
            (root / "dropbox/report.md").write_bytes(original)
            policy = {"mode": "sha256_allowlist", "approved_sha256": {"dropbox/report.md": hashlib.sha256(original).hexdigest()}}
            with mock.patch.object(module, "PUBLICATION_POLICY", policy):
                module.BLOCKED_PUBLICATIONS.clear()
                result = module.write_file(root, "dropbox/report.md", changed, False)
            self.assertEqual(result, "blocked_unapproved")
            self.assertEqual((root / "dropbox/report.md").read_bytes(), original)

    def test_promote_candidates_requires_exact_hash_approval(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module.write_file(root, "notion/page.md", b"old", False)
            module.write_file(root, "notion/page.md", b"new", False)
            policy = {"mode": "sha256_allowlist", "approved_sha256": {}}
            with mock.patch.object(module, "PUBLICATION_POLICY", policy):
                summary = module.promote_candidates(root, False)
            self.assertEqual(summary["promoted"], 0)
            self.assertEqual(summary["skipped"], 1)
            self.assertEqual((root / "notion/page.md").read_bytes(), b"old")

    def test_write_file_denies_by_default_without_policy(self):
        # Library-level fail-closed: no policy configured and no explicit
        # ungated opt-in must deny and record metadata, writing nothing.
        module.ALLOW_UNGATED_WRITES = False
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            result = module.write_file(root, "dropbox/x.md", b"data", False)
            self.assertEqual(result, "blocked_unapproved")
            self.assertFalse((root / "dropbox/x.md").exists())
            self.assertFalse((root / ".candidates").exists())
            self.assertEqual(module.BLOCKED_PUBLICATIONS[0]["path"], "dropbox/x.md")

    def test_promote_candidates_denies_by_default_without_policy(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            module.write_file(root, "notion/page.md", b"old", False)
            module.write_file(root, "notion/page.md", b"new", False)
            module.ALLOW_UNGATED_WRITES = False
            summary = module.promote_candidates(root, False)
            self.assertEqual(summary["promoted"], 0)
            self.assertEqual(summary["skipped"], 1)
            self.assertEqual((root / "notion/page.md").read_bytes(), b"old")

    def test_provider_has_approved_paths_accepts_google_drive_hyphen_variant(self):
        policy = {"mode": "sha256_allowlist", "approved_sha256": {"google-drive/Report.md": "a" * 64}}
        with mock.patch.object(module, "PUBLICATION_POLICY", policy):
            self.assertTrue(module.provider_has_approved_paths("google_drive"))
            self.assertTrue(module.provider_has_approved_paths("google-drive"))
            self.assertFalse(module.provider_has_approved_paths("box"))

    def test_configure_publication_policy_rejects_review_sentinel(self):
        config = {"publication": {"mode": "sha256_allowlist", "approved_sha256": {"google-drive/x.md": "REVIEW"}}}
        with self.assertRaises(module.SyncError):
            module.configure_publication_policy(config)

    def test_notion_children_paginates_with_cursor(self):
        seen_params = []

        class FakeResponse:
            def __init__(self, payload):
                self._payload = payload

            def json(self):
                return self._payload

        def fake_request(method, url, headers=None, params=None):
            seen_params.append(dict(params or {}))
            if (params or {}).get("start_cursor") == "cursor-2":
                return FakeResponse({"results": [{"id": "b2"}], "has_more": False})
            return FakeResponse({"results": [{"id": "b1"}], "has_more": True, "next_cursor": "cursor-2"})

        with mock.patch.object(module, "notion_request", fake_request):
            blocks = list(module.notion_children("page1", {"Authorization": "x"}))
        self.assertEqual([b["id"] for b in blocks], ["b1", "b2"])
        self.assertEqual(seen_params[1].get("start_cursor"), "cursor-2")

    def test_google_drive_paginates_next_page_token(self):
        import sys
        import types

        export_calls = []

        class FakeCredentials:
            @staticmethod
            def from_service_account_info(info, scopes=None):
                return object()

        class FakeExecute:
            def __init__(self, payload):
                self._payload = payload

            def execute(self):
                return self._payload

        def doc(file_id, name):
            return {"id": file_id, "name": name, "mimeType": "application/vnd.google-apps.document", "modifiedTime": "2026-12-01T00:00:00Z"}

        class FakeFiles:
            def list(self, q=None, pageSize=None, pageToken=None, fields=None):
                if pageToken == "tok2":
                    return FakeExecute({"files": [doc("file2", "Second")]})
                return FakeExecute({"files": [doc("file1", "First")], "nextPageToken": "tok2"})

            def export_media(self, fileId=None, mimeType=None):
                export_calls.append(fileId)
                return FakeExecute(f"# {fileId}\n".encode())

        class FakeDrive:
            def files(self):
                return FakeFiles()

        sa_mod = types.ModuleType("google.oauth2.service_account")
        sa_mod.Credentials = FakeCredentials
        discovery_mod = types.ModuleType("googleapiclient.discovery")
        discovery_mod.build = lambda *a, **k: FakeDrive()
        http_mod = types.ModuleType("googleapiclient.http")
        http_mod.MediaIoBaseDownload = object
        fake_modules = {
            "google": types.ModuleType("google"),
            "google.oauth2": types.ModuleType("google.oauth2"),
            "google.oauth2.service_account": sa_mod,
            "googleapiclient": types.ModuleType("googleapiclient"),
            "googleapiclient.discovery": discovery_mod,
            "googleapiclient.http": http_mod,
        }
        provider = {
            "service_account_json_env": "GOOGLE_SERVICE_ACCOUNT_JSON",
            "root_folder_id_env": "GOOGLE_DRIVE_ROOT_FOLDER_ID",
        }
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            env = {"GOOGLE_SERVICE_ACCOUNT_JSON": "{}", "GOOGLE_DRIVE_ROOT_FOLDER_ID": "root1"}
            with mock.patch.dict(os.environ, env):
                with mock.patch.dict(sys.modules, fake_modules):
                    result = module.sync_google_drive(root, provider, False, cache=None)
            self.assertEqual(result["documents"], 2)
            self.assertEqual(export_calls, ["file1", "file2"])
            self.assertIn("google-drive/First.md", result["files"])
            self.assertIn("google-drive/Second.md", result["files"])


if __name__ == "__main__":
    unittest.main()
