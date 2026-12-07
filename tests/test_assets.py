from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class StructuralAssetTests(unittest.TestCase):
    def test_progressive_modules_and_host_adapters_are_present(self):
        modules = {
            "knowledge",
            "creative",
            "motion",
            "engineering",
            "orchestration",
            "workflows",
            "quality",
        }
        adapters = {"antigravity", "claude", "chatgpt", "codex", "universal"}

        self.assertEqual({path.stem for path in (ROOT / "modules").glob("*.md")}, modules)
        self.assertEqual({path.name for path in (ROOT / "adapters").iterdir()}, adapters)
        self.assertTrue((ROOT / "templates" / "evidence-ledger.md").is_file())
        self.assertTrue((ROOT / "examples" / "audit-fixture.md").is_file())
