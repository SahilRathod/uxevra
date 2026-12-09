"""Build UXEVRA's pure-Python wheel without third-party build tooling."""

from __future__ import annotations

import argparse
import base64
import hashlib
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
NAME = "uxevra"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
DIST_INFO = f"{NAME}-{VERSION}.dist-info"


def record_line(path: str, content: bytes) -> str:
    digest = base64.urlsafe_b64encode(hashlib.sha256(content).digest()).rstrip(b"=").decode("ascii")
    return f"{path},sha256={digest},{len(content)}"


def build(output: Path) -> Path:
    output.mkdir(parents=True, exist_ok=True)
    wheel = output / f"{NAME}-{VERSION}-py3-none-any.whl"
    files = {
        **{f"{NAME}/{p.name}": p.read_bytes() for p in sorted((ROOT / NAME).glob("*.py"))},
        f"{DIST_INFO}/METADATA": (
            "Metadata-Version: 2.1\n"
            f"Name: {NAME}\n"
            f"Version: {VERSION}\n"
            "Summary: Portable, evidence-gated design intelligence skill core\n"
        ).encode(),
        f"{DIST_INFO}/WHEEL": (
            "Wheel-Version: 1.0\n"
            "Generator: uxevra offline builder\n"
            "Root-Is-Purelib: true\n"
            "Tag: py3-none-any\n"
        ).encode(),
    }
    records = [record_line(path, content) for path, content in sorted(files.items())]
    files[f"{DIST_INFO}/RECORD"] = ("\n".join(records + [f"{DIST_INFO}/RECORD,,"]) + "\n").encode()
    with zipfile.ZipFile(wheel, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path, content in sorted(files.items()):
            archive.writestr(path, content)
    return wheel


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    print(build(parser.parse_args().output))
