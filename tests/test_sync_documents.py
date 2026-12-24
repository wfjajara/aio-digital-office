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

    def test_prune_stale_files_dry_run_preserves_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "notion").mkdir()
            (root / "notion" / "Gone.md").write_bytes(b"x")
            stale = {"notion": ["notion/Gone.md"]}
            result = module.prune_stale_files(root, stale, dry_run=True)
            self.assertTrue((root / "notion" / "Gone.md").exists())
            self.assertEqual(result["removed"], ["notion/Gone.md (dry_run)"])
            self.assertEqual(result["skipped"], [])

    def test_prune_stale_files_removes_only_stale_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "notion").mkdir()
            (root / "notion" / "Gone.md").write_bytes(b"x")
            (root / "notion" / "Kept.md").write_bytes(b"y")
            stale = {"notion": ["notion/Gone.md"]}
            result = module.prune_stale_files(root, stale, dry_run=False)
            self.assertFalse((root / "notion" / "Gone.md").exists())
            self.assertTrue((root / "notion" / "Kept.md").exists())
            self.assertEqual(result["removed"], ["notion/Gone.md"])
            self.assertEqual(result["skipped"], [])

    def test_prune_stale_files_skips_missing_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            stale = {"dropbox": ["dropbox/missing.md"]}
            result = module.prune_stale_files(root, stale, dry_run=False)
            self.assertEqual(result["removed"], [])
            self.assertEqual(result["skipped"], ["dropbox:dropbox/missing.md"])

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


    def test_dropbox_paginates_with_cursor(self):
        import sys
        import types

        class FileMetadata:
            pass

        class FolderMetadata:
            pass

        class ApiError(Exception):
            def __init__(self, message="api error"):
                super().__init__(message)
                self.error = types.SimpleNamespace(is_folder=lambda: False)

        def make_file(name, size):
            entry = FileMetadata()
            entry.name = name
            entry.path_lower = f"/{name.lower()}"
            entry.id = f"id-{name}"
            entry.size = size
            entry.server_modified = "2026-12-01T00:00:00Z"
            return entry

        class Page:
            def __init__(self, entries, has_more, cursor=None):
                self.entries = entries
                self.has_more = has_more
                self.cursor = cursor

        download_calls = []
        continue_calls = []
        pages = {
            "first": Page([make_file("A.md", 12)], True, "cursor-2"),
            "second": Page([make_file("B.md", 12)], False),
        }

        class FakeClient:
            def __init__(self, **kwargs):
                pass

            def files_list_folder(self, path):
                return pages["first"]

            def files_list_folder_continue(self, cursor):
                continue_calls.append(cursor)
                return pages["second"]

            def files_download(self, path_lower):
                download_calls.append(path_lower)
                return None, types.SimpleNamespace(content=f"content:{path_lower}".encode())

        fake = types.ModuleType("dropbox")
        fake.Dropbox = FakeClient
        fake.files = types.SimpleNamespace(FileMetadata=FileMetadata, FolderMetadata=FolderMetadata)
        fake.exceptions = types.SimpleNamespace(ApiError=ApiError)

        provider = {
            "app_key_env": "DROPBOX_APP_KEY",
            "app_secret_env": "DROPBOX_APP_SECRET",
            "refresh_token_env": "DROPBOX_REFRESH_TOKEN",
            "root_folder_env": "DROPBOX_ROOT_FOLDER",
        }
        env = {
            "DROPBOX_APP_KEY": "k",
            "DROPBOX_APP_SECRET": "s",
            "DROPBOX_REFRESH_TOKEN": "r",
            "DROPBOX_ROOT_FOLDER": "/",
        }
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with mock.patch.dict(os.environ, env):
                with mock.patch.dict(sys.modules, {"dropbox": fake}):
                    result = module.sync_dropbox(root, provider, False, cache=None)
            self.assertEqual(result["documents"], 2)
            self.assertEqual(continue_calls, ["cursor-2"])
            self.assertEqual(download_calls, ["/a.md", "/b.md"])
            self.assertEqual((root / "dropbox" / "A.md").read_bytes(), b"content:/a.md")
            self.assertEqual((root / "dropbox" / "B.md").read_bytes(), b"content:/b.md")
            self.assertIn("dropbox/B.md", result["files"])

    def test_box_paginates_with_offset(self):
        import sys
        import types

        seen_offsets = []

        class FakeEntry:
            def __init__(self, item):
                self.id = item["id"]
                self.name = item["name"]
                self.size = item.get("size")
                self.modified_at = item.get("modified_at")
                self.type = types.SimpleNamespace(value=item["type"])

        class FakeEntriesPage:
            def __init__(self, entries):
                self.entries = [FakeEntry(e) for e in entries]

        class FakeDownloads:
            def __init__(self, payload_by_id):
                self._payload_by_id = payload_by_id

            def download_file_to_stream(self, file_id, stream):
                stream.write(self._payload_by_id[file_id])

        class FakeFolders:
            def __init__(self, items_by_folder):
                self._items_by_folder = items_by_folder

            def get_folder_items(self, folder_id=None, limit=None, offset=0):
                seen_offsets.append(offset)
                items = self._items_by_folder.get(folder_id, [])
                page = items[offset:offset + 1]
                return FakeEntriesPage(page)

        class FakeClient:
            def __init__(self, auth):
                self.folders = FakeFolders(items_by_folder)
                self.downloads = FakeDownloads(payload_by_id)

        class FakeCCGAuth:
            def __init__(self, config=None):
                self.config = config

        class FakeCCGConfig:
            def __init__(self, **kwargs):
                self.kwargs = kwargs

        items_by_folder = {
            "root1": [
                {"id": "1", "name": "a.txt", "type": "file", "size": 3, "modified_at": "2026-12-01T00:00:00Z"},
                {"id": "2", "name": "b.txt", "type": "file", "size": 3, "modified_at": "2026-12-01T00:00:00Z"},
            ],
        }
        payload_by_id = {
            "1": b"data:1",
            "2": b"data:2",
        }

        fake_box_sdk_gen = types.ModuleType("box_sdk_gen")
        fake_box_sdk_gen.BoxCCGAuth = FakeCCGAuth
        fake_box_sdk_gen.CCGConfig = FakeCCGConfig
        fake_box_sdk_gen.BoxClient = FakeClient

        provider = {
            "client_id_env": "BOX_CLIENT_ID",
            "client_secret_env": "BOX_CLIENT_SECRET",
            "enterprise_id_env": "BOX_ENTERPRISE_ID",
            "root_folder_id_env": "BOX_ROOT_FOLDER_ID",
        }
        env = {
            "BOX_CLIENT_ID": "cid",
            "BOX_CLIENT_SECRET": "csecret",
            "BOX_ENTERPRISE_ID": "eid",
            "BOX_ROOT_FOLDER_ID": "root1",
        }
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with mock.patch.dict(os.environ, env):
                with mock.patch.dict(sys.modules, {"box_sdk_gen": fake_box_sdk_gen}):
                    result = module.sync_box(root, provider, False, cache=None)
            self.assertEqual(result["documents"], 2)
            self.assertEqual(seen_offsets, [0, 1, 2])
            self.assertEqual((root / "box" / "a.txt").read_bytes(), b"data:1")
            self.assertEqual((root / "box" / "b.txt").read_bytes(), b"data:2")
            self.assertIn("box/a.txt", result["files"])
            self.assertIn("box/b.txt", result["files"])

    def test_workflows_have_no_duplicate_keys_at_any_level(self):
        import yaml

        def collect_dupes(node, path, dupes):
            if isinstance(node, yaml.MappingNode):
                keys = [key.value for key, _value in node.value]
                if len(keys) != len(set(keys)):
                    dupes.append(f"{path}: {keys}")
                for key, value in node.value:
                    collect_dupes(value, f"{path}.{key.value}", dupes)
            elif isinstance(node, yaml.SequenceNode):
                for i, item in enumerate(node.value):
                    collect_dupes(item, f"{path}[{i}]", dupes)

        workflows_dir = Path(__file__).parents[1] / ".github" / "workflows"
        for name in ("document-sync.yml", "test-sync.yml", "upload-dropbox-report.yml"):
            with self.subTest(workflow=name):
                node = yaml.compose((workflows_dir / name).read_text(encoding="utf-8"))
                dupes = []
                collect_dupes(node, name, dupes)
                self.assertEqual(dupes, [])


class StreamingHelpersTests(unittest.TestCase):
    def test_hash_file_sha256_matches_bytes_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / "a.bin"
            data = b"hello world" * 1000
            p.write_bytes(data)
            self.assertEqual(module.hash_file_sha256(p, chunk_size=7), hashlib.sha256(data).hexdigest())

    def test_stream_bytes_to_tempfile_writes_outside_output_root(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "sources"
            root.mkdir()
            chunks = [b"abc", b"", b"def"]
            tmp = module.stream_bytes_to_tempfile(chunks)
            try:
                self.assertTrue(tmp.exists())
                self.assertEqual(tmp.read_bytes(), b"abcdef")
                self.assertNotIn(root.resolve(), tmp.resolve().parents)
            finally:
                tmp.unlink(missing_ok=True)

    def test_download_temp_path_is_exclusive_and_outside_tree(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "sources"
            root.mkdir()
            a = module._download_temp_path(".dl-test-")
            b = module._download_temp_path(".dl-test-")
            try:
                self.assertNotEqual(a, b)
                self.assertTrue(a.exists() and b.exists())
                self.assertNotIn(root.resolve(), a.resolve().parents)
                self.assertNotIn(root.resolve(), b.resolve().parents)
            finally:
                a.unlink(missing_ok=True)
                b.unlink(missing_ok=True)

    def test_write_file_from_path_respects_approval_gate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            src = root / "src.bin"
            src.write_bytes(b"content")
            module.PUBLICATION_POLICY = {"mode": "sha256_allowlist", "approved_sha256": {}}
            try:
                result = module.write_file_from_path(root, "dropbox/x.bin", src, False)
                self.assertEqual(result, "blocked_unapproved")
                self.assertFalse((root / "dropbox/x.bin").exists())
            finally:
                module.PUBLICATION_POLICY = None

    def test_write_file_from_path_writes_approved_content(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            src = root / "src.bin"
            content = b"approved"
            src.write_bytes(content)
            digest = hashlib.sha256(content).hexdigest()
            module.PUBLICATION_POLICY = {"mode": "sha256_allowlist", "approved_sha256": {"dropbox/x.bin": digest}}
            try:
                result = module.write_file_from_path(root, "dropbox/x.bin", src, False)
                self.assertEqual(result, "created")
                self.assertEqual((root / "dropbox/x.bin").read_bytes(), content)
            finally:
                module.PUBLICATION_POLICY = None

    def test_write_file_from_path_does_not_clobber_sibling_temp_name(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            src = root / "src.bin"
            content = b"approved-v2"
            src.write_bytes(content)
            digest = hashlib.sha256(content).hexdigest()
            sibling = root / "dropbox" / "x.bin.tmp-sync"
            sibling.parent.mkdir(parents=True, exist_ok=True)
            sibling.write_bytes(b"unrelated-snapshot")
            module.PUBLICATION_POLICY = {"mode": "sha256_allowlist", "approved_sha256": {"dropbox/x.bin": digest}}
            try:
                result = module.write_file_from_path(root, "dropbox/x.bin", src, False)
                self.assertEqual(result, "created")
                self.assertEqual(sibling.read_bytes(), b"unrelated-snapshot")
                self.assertEqual((root / "dropbox/x.bin").read_bytes(), content)
                leftovers = [p for p in (root / "dropbox").iterdir() if p.name.startswith(".pub-")]
                self.assertEqual(leftovers, [])
            finally:
                module.PUBLICATION_POLICY = None

    def test_write_file_from_path_long_destination_name(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            src = root / "src.bin"
            content = b"approved-long"
            src.write_bytes(content)
            digest = hashlib.sha256(content).hexdigest()
            long_name = "d" * 240 + ".bin"
            rel = f"dropbox/{long_name}"
            module.PUBLICATION_POLICY = {"mode": "sha256_allowlist", "approved_sha256": {rel: digest}}
            try:
                result = module.write_file_from_path(root, rel, src, False)
                self.assertEqual(result, "created")
                self.assertEqual((root / "dropbox" / long_name).read_bytes(), content)
            finally:
                module.PUBLICATION_POLICY = None


if __name__ == "__main__":
    unittest.main()
