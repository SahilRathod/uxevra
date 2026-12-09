"""Run local verification in a scratch copy; never write into installed source."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def outside_source(path):
    path = Path(path).resolve()
    if path == ROOT or ROOT in path.parents:
        raise ValueError("verification output must be outside the skill root")
    return path


def run(command, cwd):
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True,
                            env={**os.environ, "PYTHONDONTWRITEBYTECODE":"1"})
    return {"passed": result.returncode == 0, "returncode":result.returncode,
            "command":command,"stdout":result.stdout[-16000:],"stderr":result.stderr[-16000:]}


def snapshot(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file() and not p.is_symlink() and ".git" not in p.relative_to(root).parts}


def verify(output):
    output = outside_source(output)
    output.mkdir(parents=True, exist_ok=True)
    before = snapshot(ROOT)
    version = (ROOT/"VERSION").read_text().strip()
    checks = {}
    with tempfile.TemporaryDirectory(prefix="uxevra-verification-") as td:
        scratch = Path(td)/"source"
        shutil.copytree(ROOT, scratch, ignore=shutil.ignore_patterns(".git","__pycache__","*.pyc","work","dist",".venv","node_modules"), symlinks=True)
        py = [sys.executable, "-B"]
        checks["unit_tests"] = run(py+["-m","unittest","discover","-s","tests","-v"], scratch)
        checks["compile"] = run(py+["-c","from pathlib import Path; [compile(p.read_bytes(), str(p), 'exec') for root in ('uxevra','scripts','tests') for p in Path(root).rglob('*.py')]"], scratch)
        required = ("SKILL.md","README.md","SRS.md","core/agency.md","core/intelligence-pillars.md","uxevra/verification.py","uxevra/colors.py","tests/test_rc4.py")
        checks["structural"] = {"passed": all((scratch/p).is_file() for p in required), "missing":[p for p in required if not (scratch/p).is_file()]}
        shell = shutil.which("pwsh") or shutil.which("powershell")
        if shell:
            checks["powershell"] = run([shell,"-NoProfile","-File",str(scratch/"tests/validate.ps1")], scratch)
        else:
            checks["powershell"] = {"skipped":True,"reason":"PowerShell unavailable; Python structure check and unit tests ran separately."}
        checks["wheel_build"] = run(py+["scripts/build_wheel.py","--output",str(output/"dist")], scratch)
        # Build from the original read-only tree to capture actual repository identity.
        checks["bundle_build"] = run(py+["scripts/build_bundle.py","--output",str(output/"bundles")], ROOT)
        wheel = output/"dist"/f"uxevra-{version}-py3-none-any.whl"
        bundle = output/"bundles"/f"uxevra-{version}-skill.zip"
        if wheel.is_file():
            clean = Path(td)/"wheel"
            with zipfile.ZipFile(wheel) as archive:
                names = set(archive.namelist())
                checks["wheel_contents"] = {"passed":{"uxevra/__init__.py","uxevra/verification.py","uxevra/colors.py","uxevra/routing.py"} <= names}
                archive.extractall(clean)
            checks["wheel_import"] = run(py+["-I","-c","import sys; sys.path.insert(0,sys.argv[1]); from uxevra import evaluate_quality, contrast_ratio; assert contrast_ratio('#000','#fff') == 21",str(clean)], Path(td))
        else:
            checks["wheel_import"] = {"passed":False,"reason":"wheel missing"}
        if bundle.is_file():
            with zipfile.ZipFile(bundle) as archive:
                names = set(archive.namelist())
                needed = {"uxevra/SKILL.md","uxevra/uxevra/verification.py","uxevra/scripts/verify_release.py","uxevra/tests/test_rc4.py","uxevra/SOURCE-MANIFEST.json"}
                manifest = json.loads(archive.read("uxevra/SOURCE-MANIFEST.json")) if "uxevra/SOURCE-MANIFEST.json" in names else {}
                hashes = manifest.get("sha256",{})
                listed = {"uxevra/"+p for p in hashes}
                checks["bundle_contents"] = {"passed":bool(needed <= names and listed == names-{"uxevra/SOURCE-MANIFEST.json"} and all(hashlib.sha256(archive.read("uxevra/"+p)).hexdigest()==h for p,h in hashes.items()))}
        else:
            checks["bundle_contents"] = {"passed":False,"reason":"bundle missing"}
    checks["source_unchanged"] = {"passed":before == snapshot(ROOT)}
    local = all(v.get("passed") is True for v in checks.values() if not v.get("skipped"))
    return {"version":version,"checks":checks,"all_local_checks_passed":local,"stable_release":False,
            "release_gate":{"approved":False,"blockers":["live RC4 Claude and Antigravity acceptance evidence required"]},
            "note":"Local checks cannot validate live hosts or human usability."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    out = outside_source(args.output) if args.output is not None else Path(tempfile.mkdtemp(prefix="uxevra-results-"))
    report_path = outside_source(args.json) if args.json else out/"release-report.json"
    report = verify(out)
    report_path.parent.mkdir(parents=True,exist_ok=True)
    report_path.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
    raise SystemExit(0 if report["all_local_checks_passed"] else 1)
