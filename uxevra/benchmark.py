"""Portable matched-condition benchmark records, not a remote host runner."""
import hashlib
from pathlib import Path

CONDITIONS = ("brief_sha256", "asset_manifest_sha256", "model", "tool_manifest_sha256", "budget")
ARMS = ("no_skill", "rc5", "rc6")

def compare_benchmark(records, *, evidence_root):
    """Verify comparable conditions per host and pinned output artifacts.

    Host and human attribution cannot be authenticated by this function.
    """
    if not isinstance(records,list):
        raise ValueError("records must be a list")
    root = Path(evidence_root).resolve(strict=True)
    groups = {}
    for r in records:
        if not isinstance(r,dict) or not isinstance(r.get("host"),str) or not r["host"].strip() or r.get("arm") not in ARMS:
            raise ValueError("host and arm required")
        host = r["host"].strip().lower()
        group = groups.setdefault(host,{})
        if r["arm"] in group:
            raise ValueError("duplicate benchmark arm")
        group[r["arm"]]=r
    results = {}
    for host,group in groups.items():
        blockers=[]
        if set(group)!=set(ARMS):
            blockers.append("missing matched arms")
        for key in CONDITIONS:
            values=[r.get(key) for r in group.values()]
            if not values or any(not isinstance(v,str) or not v.strip() for v in values) or len(set(values))!=1:
                blockers.append("unmatched "+key)
            elif key.endswith("sha256") and any(len(v)!=64 or any(c not in "0123456789abcdef" for c in v) for v in values):
                blockers.append("invalid "+key)
        digests=set()
        for arm,r in group.items():
            artifact=r.get("artifact")
            try:
                if not isinstance(artifact,dict) or not isinstance(artifact.get("path"),str):
                    raise ValueError("missing artifact")
                raw=artifact["path"]
                if "\\" in raw or ":" in raw or any(x in ("",".","..") for x in raw.split("/")):
                    raise ValueError("unsafe artifact path")
                p=(root/raw).resolve(strict=True)
                p.relative_to(root)
                if not p.is_file() or p.stat().st_size>100_000_000:
                    raise ValueError("invalid file")
                digest=hashlib.sha256(p.read_bytes()).hexdigest()
                if digest!=artifact.get("sha256") or digest in digests:
                    raise ValueError("invalid or duplicate output digest")
                digests.add(digest)
            except (OSError,ValueError,RuntimeError):
                blockers.append(arm+": invalid evidence")
        results[host]={"record_consistent":not blockers,"blockers":blockers}
    return {"hosts":results,"required_hosts_present":set(("chatgpt","claude","antigravity"))<=set(results),
            "live_validation":"not authenticated",
            "note":"Matched record integrity only. Actual host execution and blinded human assessment remain necessary."}
