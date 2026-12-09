"""Build a self-contained portable skill bundle with a source manifest."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
INCLUDE = ("SKILL.md", "README.md", "VERSION", "SRS.md", "ROADMAP.md", "CHANGELOG.md",
           "pyproject.toml", "core", "modules", "references", "templates", "adapters",
           "uxevra", "scripts", "tests", "examples", "docs/INSTALL.md", "docs/SMOKE-TESTS.md",
           "docs/verification", "docs/EVIDENCE.md")


def source_files():
    for item in INCLUDE:
        path = ROOT / item
        candidates = (path,) if path.is_file() else sorted(path.rglob("*"))
        for candidate in candidates:
            rel = candidate.relative_to(ROOT)
            if (candidate.is_file() and not candidate.is_symlink() and "__pycache__" not in rel.parts
                    and candidate.suffix.lower() not in {".pyc", ".pyo", ".zip", ".whl"}):
                yield candidate


def identity():
    try:
        git = lambda *args: subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        # A nested skill folder must not inherit the parent application's git identity.
        if Path(git("rev-parse", "--show-toplevel")).resolve() == ROOT:
            return {"commit": git("rev-parse", "HEAD"), "dirty": bool(git("status", "--porcelain", "--untracked-files=all"))}
    except (OSError, subprocess.SubprocessError):
        pass
    return {"commit": None, "dirty": None}


def build(output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    bundle = output / f"uxevra-{VERSION}-skill.zip"
    manifest = {"version": VERSION, **identity(), "sha256": {}}
    with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for candidate in source_files():
            rel = candidate.relative_to(ROOT).as_posix()
            data = candidate.read_bytes()
            manifest["sha256"][rel] = hashlib.sha256(data).hexdigest()
            archive.writestr("uxevra/" + rel, data)
        archive.writestr("uxevra/SOURCE-MANIFEST.json", json.dumps(manifest, indent=2, sort_keys=True))
    return bundle


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    print(build(parser.parse_args().output))
