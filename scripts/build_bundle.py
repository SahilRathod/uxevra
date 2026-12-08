"""Build a portable UXEVRA skill bundle without third-party tooling."""

from __future__ import annotations

import argparse
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
INCLUDE = ("SKILL.md", "README.md", "VERSION", "core", "modules", "references", "templates", "adapters", "docs/INSTALL.md", "docs/SMOKE-TESTS.md")


def build(output: Path) -> Path:
    output.mkdir(parents=True, exist_ok=True)
    bundle = output / f"uxevra-{VERSION}-skill.zip"
    with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for item in INCLUDE:
            path = ROOT / item
            paths = (path,) if path.is_file() else sorted(candidate for candidate in path.rglob("*") if candidate.is_file())
            for candidate in paths:
                archive.write(candidate, Path("uxevra") / candidate.relative_to(ROOT))
    return bundle


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    print(build(parser.parse_args().output))
