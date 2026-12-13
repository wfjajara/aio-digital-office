import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]

# Living docs guarded against mojibake (same set as scripts/verify.ps1).
# Snapshots under docs/sources are excluded on purpose: they are external
# artifacts, not curated docs.
LIVING_DOCS = [
    "README.md",
    "AGENTS.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "docs/README.md",
    "docs/README-ADDENDUM-SOURCE-RECONCILIATION-v1.0.md",
    "docs/governance/documentation-status.md",
    "docs/operations/backlog.md",
    "docs/operations/verification.md",
    "docs/operations/env-baseline.md",
    "docs/operations/maintenance-routine.md",
    "docs/operations/aiox-runtime.md",
    "docs/operations/publication-security-gate.md",
    ".agents/skills/repo-maintainer/SKILL.md",
    ".agents/skills/repo-maintainer/references/mandato.md",
    ".agents/skills/repo-maintainer/references/checklist.md",
]

LINK_SOURCES = [
    "README.md",
    "docs/README.md",
    "docs/README-ADDENDUM-SOURCE-RECONCILIATION-v1.0.md",
    "docs/governance/documentation-status.md",
]

# '?' left where an accented letter was lost: '??', letter+'?', or '?'+letter.
# Legitimate question punctuation is preceded by a space, so it is not matched.
MOJIBAKE_PATTERN = re.compile(r"(\?\?|[A-Za-z]\?|\?[A-Za-z]|�)")


def strip_urls(text: str) -> str:
    return re.sub(r"https?://\S+", "", text)


class RepoHygieneTests(unittest.TestCase):
    def test_living_docs_have_no_mojibake(self):
        offenders = []
        for rel in LIVING_DOCS:
            path = ROOT / rel
            self.assertTrue(path.exists(), f"living doc missing: {rel}")
            text = strip_urls(path.read_text(encoding="utf-8"))
            if MOJIBAKE_PATTERN.search(text):
                offenders.append(rel)
        self.assertEqual(offenders, [], f"mojibake '?' patterns in: {offenders}")

    def test_index_docs_local_links_resolve(self):
        broken = []
        for rel in LINK_SOURCES:
            path = ROOT / rel
            text = path.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
                target = target.strip()
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                local = target.split("#")[0]
                if local and not (path.parent / local).exists():
                    broken.append(f"{rel} -> {target}")
        self.assertEqual(broken, [], "broken local links: " + "; ".join(broken))


if __name__ == "__main__":
    unittest.main()
