"""Validate creative-review records, not aesthetic merit or actual user identity."""
import hashlib
import re
from pathlib import Path

REQUIRED = {"typography", "navigation", "hero", "asset_quality", "motion", "interaction", "responsive"}


def _artifact(root, entry):
    path, digest = entry.get("path"), entry.get("sha256")
    if root is None or not isinstance(path, str) or not isinstance(digest, str):
        return False
    if not re.fullmatch(r"[0-9a-fA-F]{64}", digest) or "\\" in path or ":" in path or any(p in ("", ".", "..") for p in path.split("/")):
        return False
    try:
        base = Path(root).resolve(strict=True)
        file = (base / path).resolve(strict=True)
        file.relative_to(base)
        if not file.is_file() or file.stat().st_size > 100_000_000:
            return False
        with file.open("rb") as stream:
            hash_ = hashlib.sha256()
            for chunk in iter(lambda: stream.read(65536), b""):
                hash_.update(chunk)
        return hash_.hexdigest() == digest.lower()
    except (OSError, ValueError, RuntimeError):
        return False


def creative_gate(review, *, evidence_root=None):
    """Validate revision-bound review and a provisional rollout decision.

    The caller must independently authenticate decisions and inspect actual renders.
    A digest cannot prove an asset was rendered or a human gave approval.
    """
    from .verification import substantive
    if not isinstance(review, dict):
        raise ValueError("review must be an object")
    revision, mode = review.get("revision"), review.get("collaboration")
    blockers = []
    if not substantive(revision):
        blockers.append("revision required")
    if mode not in {"required", "delegated"}:
        blockers.append("explicit collaboration mode required")
    artifacts = {}
    digests = set()
    entries = review.get("artifacts", [])
    if not isinstance(entries, list):
        blockers.append("artifact collection must be a list")
        entries = []
    for item in entries:
        if not isinstance(item, dict):
            blockers.append("invalid rendered artifact record")
            continue
        key = item.get("id")
        if (substantive(key) and key not in artifacts and item.get("revision") == revision
                and isinstance(item.get("kind"), str) and item.get("kind") in REQUIRED and item.get("rendered") is True
                and _artifact(evidence_root, item)):
            digest = item["sha256"].lower()
            if digest in digests:
                blockers.append("duplicate artifact bytes: distinct creative evidence required")
                continue
            digests.add(digest)
            artifacts[key] = item
        else:
            blockers.append("invalid, duplicate, stale or missing rendered artifact")
    criteria = review.get("criteria", {})
    if not isinstance(criteria, dict):
        blockers.append("criteria must be an object")
        criteria = {}
    for key in sorted(REQUIRED):
        item = criteria.get(key)
        if not isinstance(item, dict) or item.get("status") != "reviewed_pass":
            blockers.append(f"{key}: rendered review required")
            continue
        ids = item.get("artifact_ids")
        if not isinstance(ids, list) or not ids or not all(isinstance(i, str) and i in artifacts and artifacts[i]["kind"] == key for i in ids):
            blockers.append(f"{key}: matching rendered artifact required")
    decision_entries = review.get("decisions", [])
    if not isinstance(decision_entries, list):
        blockers.append("decisions must be a list")
        decision_entries = []
    if any(not isinstance(d, dict) for d in decision_entries):
        blockers.append("invalid decision record")
    decisions = [d for d in decision_entries if isinstance(d, dict) and d.get("revision") == revision]
    rejected = any(d.get("actor") == "user" and d.get("decision") == "rejected" for d in decisions)
    approved = any(d.get("actor") == "user" and d.get("decision") == "approved"
                   and d.get("scope") == "creative_prototype"
                   and d.get("artifact_digests") == {k: v["sha256"] for k, v in artifacts.items()}
                   and bool(artifacts) and substantive(d.get("feedback")) for d in decisions)
    if rejected:
        blockers.append("user rejection: revise and obtain new review")
    prototype_ready = not blockers
    if mode == "required" and not approved:
        blockers.append("explicit user prototype approval required")
    return {"prototype_record_ready": prototype_ready, "rollout_eligible": not blockers,
            "human_creative_acceptance": "rejected" if rejected else "reported_approved" if approved else "pending",
            "blockers": blockers,
            "note": "Record eligibility only. Independently inspect actual renders and authenticate the user decision; delegation is not approval."}
