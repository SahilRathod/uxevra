"""Local CLI for measured visual and benchmark diagnostics."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from uxevra.visual_analysis import analyze_capture, compare_screenshots, compare_reference
from uxevra.benchmark import compare_benchmark

def load(path):
    p=Path(path)
    if p.stat().st_size>20_000_000:
        raise ValueError("JSON exceeds size limit")
    return json.loads(p.read_text(encoding="utf-8"))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    c=sub.add_parser("screenshots")
    c.add_argument("first")
    c.add_argument("second")
    c=sub.add_parser("capture")
    c.add_argument("audit")
    c.add_argument("--index",type=int,default=0)
    c=sub.add_parser("reference")
    c.add_argument("candidate")
    c.add_argument("reference")
    c.add_argument("candidate_capture")
    c.add_argument("reference_capture")
    c=sub.add_parser("benchmark")
    c.add_argument("records")
    c.add_argument("evidence_root")
    a=p.parse_args()
    if a.command=="screenshots":
        result=compare_screenshots(a.first,a.second)
    elif a.command=="capture":
        data=load(a.audit)
        if "results" in data:
            data=data["results"][a.index]["visualCapture"]
        result=analyze_capture(data)
    elif a.command=="reference":
        result=compare_reference(a.candidate,a.reference,load(a.candidate_capture),load(a.reference_capture))
    else:
        result=compare_benchmark(load(a.records),evidence_root=a.evidence_root)
    print(json.dumps(result,indent=2,allow_nan=False))

if __name__=="__main__":
    main()
