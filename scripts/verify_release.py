"""Run UXEVRA's dependency-free local release checks and emit a JSON report."""

from __future__ import annotations

import argparse
import compileall
import json
import shutil
import subprocess
import sys
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def _command_result(command: list[str], cwd: Path = ROOT) -> dict[str, object]:
    completed = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    return {
        "command": command,
        "returncode": completed.returncode,
        "stdout": completed.stdout[-4000:],
        "stderr": completed.stderr[-4000:],
        "passed": completed.returncode == 0,
    }


def _normalise_release(version: str) -> str:
    if version.endswith("rc1"):
        return version[:-3] + "-rc.1"
    if version.endswith("rc2"):
        return version[:-3] + "-rc.2"
    if version.endswith("rc3"):
        return version[:-3] + "-rc.3"
    return version


def verify(output: Path) -> dict[str, object]:
    output.mkdir(parents=True, exist_ok=True)
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    checks: dict[str, object] = {}

    checks["unit_tests"] = _command_result([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"])
    checks["bytecode"] = {"passed": compileall.compile_dir(str(ROOT / "uxevra"), quiet=1)}

    shell = shutil.which("pwsh") or shutil.which("powershell")
    if shell:
        checks["structural_validation"] = _command_result(
            [shell, "-NoProfile", "-File", str(ROOT / "tests" / "validate.ps1")]
        )
    else:
        checks["structural_validation"] = {
            "passed": False,
            "skipped": True,
            "reason": "PowerShell was not available",
        }

    wheel_dir = output / "dist"
    bundle_dir = output / "bundles"
    checks["wheel_build"] = _command_result(
        [sys.executable, "scripts/build_wheel.py", "--output", str(wheel_dir)]
    )
    checks["bundle_build"] = _command_result(
        [sys.executable, "scripts/build_bundle.py", "--output", str(bundle_dir)]
    )

    wheel = wheel_dir / f"uxevra-{version}-py3-none-any.whl"
    bundle = bundle_dir / f"uxevra-{version}-skill.zip"
    clean_install = output / "clean-install"
    if clean_install.exists():
        shutil.rmtree(clean_install)
    clean_install.mkdir(parents=True, exist_ok=True)
    if wheel.is_file():
        with zipfile.ZipFile(wheel) as archive:
            archive.extractall(clean_install)
        checks["wheel_import"] = _command_result(
            [
                sys.executable,
                "-c",
                "import sys; sys.path.insert(0, sys.argv[1]); import uxevra; print(uxevra.__name__)",
                str(clean_install),
            ]
        )
    else:
        checks["wheel_import"] = {"passed": False, "reason": "wheel was not built"}
    checks["wheel_archive"] = {
        "passed": wheel.is_file()
        and "uxevra/__init__.py" in zipfile.ZipFile(wheel).namelist(),
        "path": str(wheel),
    }
    checks["bundle_archive"] = {
        "passed": bundle.is_file()
        and "uxevra/SKILL.md" in zipfile.ZipFile(bundle).namelist()
        and "uxevra/docs/SMOKE-TESTS.md" in zipfile.ZipFile(bundle).namelist()
        if bundle.is_file()
        else False,
        "path": str(bundle),
    }

    local_evidence = {
        "structural": bool(checks["structural_validation"].get("passed")),
        "utilities": bool(checks["unit_tests"].get("passed")),
        "fixtures": bool(checks["bundle_archive"].get("passed")),
        "packaging": bool(checks["wheel_archive"].get("passed")),
    }
    from uxevra import evaluate_release

    checks["release_gate"] = evaluate_release(
        _normalise_release(version), local_evidence, platform_installation_verified=False
    )
    checks["release_gate"]["local_evidence"] = local_evidence
    checks["release_gate"]["platform_evidence_pending"] = True

    report = {
        "version": version,
        "repository": "private; no publication performed",
        "checks": checks,
        "all_local_checks_passed": all(
            bool(item.get("passed"))
            for name, item in checks.items()
            if name != "release_gate" and "passed" in item
        ),
        "stable_release": False,
        "note": "rc.2, rc.3 and stable require retained live Claude and Antigravity evidence.",
    }
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "work" / "verification")
    parser.add_argument("--json", type=Path, help="also write the report to this path")
    args = parser.parse_args()
    report = verify(args.output)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["all_local_checks_passed"] else 1)
