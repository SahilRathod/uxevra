from pathlib import Path
import subprocess
import sys
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()


class PackagingTests(unittest.TestCase):
    def test_offline_builder_creates_importable_pure_python_wheel(self):
        output = ROOT / "work" / "dist"
        subprocess.run(
            [sys.executable, "scripts/build_wheel.py", "--output", str(output)],
            cwd=ROOT,
            check=True,
        )
        wheel = output / f"uxevra-{VERSION}-py3-none-any.whl"
        self.assertTrue(wheel.is_file())
        with zipfile.ZipFile(wheel) as archive:
            self.assertIn("uxevra/__init__.py", archive.namelist())
            self.assertIn(f"uxevra-{VERSION}.dist-info/METADATA", archive.namelist())
