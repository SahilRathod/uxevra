from pathlib import Path
import subprocess
import sys
import unittest
import zipfile
import tempfile


ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()


class ReleaseGateTests(unittest.TestCase):
    def test_local_release_candidate_does_not_claim_host_evidence(self):
        from uxevra import evaluate_release

        result = evaluate_release(
            "1.0.0-rc.1",
            {"structural": True, "utilities": True, "fixtures": True, "packaging": True},
            platform_installation_verified=False,
        )

        self.assertTrue(result["approved"])

    def test_cross_host_candidate_requires_actual_host_evidence(self):
        from uxevra import evaluate_release

        result = evaluate_release(
            "1.0.0-rc.2",
            {"structural": True, "utilities": True, "fixtures": True, "packaging": True},
            platform_installation_verified=False,
        )

        self.assertFalse(result["approved"])
        self.assertEqual(result["blockers"], ["platform installation evidence is required for rc.2 or stable"])


class PortableBundleTests(unittest.TestCase):
    def test_offline_builder_creates_portable_skill_bundle(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        output = Path(temp.name)
        subprocess.run(
            [sys.executable, "scripts/build_bundle.py", "--output", str(output)],
            cwd=ROOT,
            check=True,
        )
        bundle = output / f"uxevra-{VERSION}-skill.zip"
        self.assertTrue(bundle.is_file())
        with zipfile.ZipFile(bundle) as archive:
            self.assertIn("uxevra/SKILL.md", archive.namelist())
            self.assertIn("uxevra/uxevra/verification.py", archive.namelist())
            self.assertIn("uxevra/scripts/verify_release.py", archive.namelist())
            self.assertIn("uxevra/tests/test_rc4.py", archive.namelist())
            self.assertIn("uxevra/SOURCE-MANIFEST.json", archive.namelist())
            self.assertIn("uxevra/docs/EVIDENCE.md", archive.namelist())
            self.assertIn("uxevra/references/craft/typography.md", archive.namelist())
            self.assertIn("uxevra/scripts/browser_audit.mjs", archive.namelist())
            self.assertIn("uxevra/docs/SMOKE-TESTS.md", archive.namelist())
            self.assertIn("uxevra/adapters/claude/README.md", archive.namelist())
