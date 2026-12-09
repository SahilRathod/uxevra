"""RC4 structured evidence checks. Integrity is not independent attestation."""
from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path

REQUIRED_GATES = {"critical_task", "accessibility", "security_privacy", "data_integrity", "regression"}
METHODS = {"browser", "human", "assistive_technology", "physical_device", "dom", "unit", "static"}
ASSESSORS = {"self", "independent_ai", "human", "automated", "unknown"}
PLACEHOLDERS = {"n/a", "na", "none", "todo", "-", "same", "tbd", "unknown", "placeholder", "trust me", "not applicable"}


def substantive(value):
    if not isinstance(value,str):
        return False
    normalized = " ".join(value.strip().lower().split()).strip(" .!?:;,-_")
    return (len(normalized) >= 2 and bool(re.search(r"[a-z0-9]", normalized))
            and normalized not in PLACEHOLDERS | {"same as above","no change","xx","ok","n/a","na","not needed"})


def _finite(value):
    return isinstance(value, (float, int)) and not isinstance(value, bool) and math.isfinite(value)


def _artifact(root, locator):
    """Resolve a SHA-256 pinned JSON record under an explicitly authorized root."""
    if root is None or not isinstance(locator, dict):
        return None
    path, digest = locator.get("path"), locator.get("sha256")
    if not isinstance(path, str) or not path or not isinstance(digest, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", digest):
        return None
    if "\\" in path or ":" in path or any(part in ("", ".", "..") for part in path.split("/")):
        return None
    try:
        base = Path(root).resolve(strict=True)
        target = (base / path).resolve(strict=True)
        target.relative_to(base)
        if not target.is_file() or target.suffix.lower() != ".json" or target.stat().st_size > 4_000_000:
            return None
        data = target.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest.lower():
            return None
        record = json.loads(data)
        return record if isinstance(record, dict) else None
    except (OSError, ValueError, RuntimeError):
        return None


def _method(case):
    explicit = case.get("required_method")
    if explicit is not None and explicit not in METHODS:
        raise ValueError("unknown required_method")
    # UI behavior is browser-dependent by default. Explicit unit/static
    # classification is allowed for non-UI checks, not for browser-only cases.
    category = case.get("category", "")
    text = " ".join(str(case.get(k, "")) for k in ("id", "task")).lower()
    if category in {"human", "assistive_technology", "physical_device"}:
        return category
    if category in {"browser","visual","contrast","layout","motion","interaction","accessibility"} or re.search(r"focus|viewport|scroll|responsive|keyboard|rendered|overflow|dialog|animation|browser|navigation|legib|contrast|visible|tap|hover|click|font", text):
        return "browser"
    return explicit if explicit and category in {"logic","unit","static","security","data","regression"} else "browser"


def validate_task_evidence(cases, *, evidence_root=None):
    passed, failed, pending, records = [], [], [], {}
    seen = set()
    for case in cases:
        key = case.get("id")
        if not substantive(key) or key in seen:
            raise ValueError("task IDs must be unique nonempty strings")
        seen.add(key)
        required = _method(case)
        result = case.get("result")
        locator = case.get("evidence")
        artifact = _artifact(evidence_root, locator)
        fields = ("task", "expected", "observed")
        matching = bool(artifact and artifact.get("kind") == "task" and artifact.get("id") == key
                        and artifact.get("method") == case.get("method") == required
                        and artifact.get("result") == result
                        and all(substantive(case.get(field)) and artifact.get(field) == case[field] for field in fields)
                        and isinstance(artifact.get("gate_ids"), list)
                        and all(isinstance(g, str) and g.strip() for g in artifact["gate_ids"]))
        assertion = case.get("assertion")
        if assertion is not None:
            consistent = (isinstance(assertion,dict) and artifact is not None
                          and artifact.get("assertion")==assertion and assertion.get("operator")=="eq"
                          and "expected" in assertion and "actual" in assertion
                          and type(assertion["expected"]) is type(assertion["actual"])
                          and assertion["expected"]==assertion["actual"]
                          and assertion["expected"] is not None
                          and (not isinstance(assertion["expected"],str) or substantive(assertion["expected"])))
        else:
            consistent = all(substantive(case.get(f)) for f in ("expected","observed")) and " ".join(case["expected"].casefold().split())==" ".join(case["observed"].casefold().split())
        matching = matching and consistent
        if result == "fail":
            failed.append(key)
        elif result == "pass" and matching:
            passed.append(key)
            records[key] = artifact
        else:
            pending.append(key)
    return {"passed": passed, "failed": failed, "not_tested": pending,
            "complete": bool(seen) and not failed and not pending, "records": records}


def evaluate_quality(dimensions, gates, findings=(), *, minimum_coverage=100,
                     evidence_root=None, tasks=()):
    """Validate artifact-backed ratings and task-linked gates; never attest provenance."""
    if not _finite(minimum_coverage) or not 0 <= minimum_coverage <= 100:
        raise ValueError("minimum_coverage must be between 0 and 100")
    total = covered = points = 0.0
    unknown, rejected, blockers = [], [], []
    seen = set()
    assessor_weight = dict.fromkeys(sorted(ASSESSORS), 0.0)
    for item in dimensions:
        key, weight = item.get("id"), item.get("weight")
        if not substantive(key) or key in seen:
            raise ValueError("dimension IDs must be unique nonempty strings")
        seen.add(key)
        if not _finite(weight) or weight <= 0:
            raise ValueError("dimension weights must be finite and positive")
        total += weight
        rating, status = item.get("rating"), item.get("status")
        if status not in {"verified", "observed", "estimated", "not_evaluated"}:
            raise ValueError("invalid evidence status")
        if rating is not None and (not _finite(rating) or not 0 <= rating <= 4):
            raise ValueError("rating must be between 0 and 4")
        assessor = item.get("assessor", "unknown")
        if assessor not in ASSESSORS:
            raise ValueError("invalid assessor")
        artifact = _artifact(evidence_root, item.get("evidence"))
        if (status in {"verified", "observed"} and rating is not None and artifact
                and artifact.get("kind") == "dimension" and artifact.get("id") == key
                and _finite(artifact.get("rating")) and artifact["rating"] == rating
                and artifact.get("status") == status and artifact.get("assessor") == assessor
                and assessor != "unknown" and substantive(artifact.get("rationale"))):
            covered += weight
            # A producing agent's own opinion cannot establish "exceeds" quality.
            points += weight * min(rating, 3 if assessor == "self" else 4) / 4
            assessor_weight[assessor] += weight
        else:
            unknown.append(key)
            if status in {"verified", "observed"}:
                rejected.append(key)
    if not total or not math.isfinite(total):
        raise ValueError("at least one finite positive total dimension weight is required")
    task_report = validate_task_evidence(tasks, evidence_root=evidence_root)
    for key in task_report["failed"]:
        blockers.append(f"task {key}: failed")
    for key in task_report["not_tested"]:
        blockers.append(f"task {key}: missing or incompatible evidence")
    if not task_report["complete"] and not (task_report["failed"] or task_report["not_tested"]):
        blockers.append("task ledger required")
    gate_methods = {"critical_task":{"browser","human"}, "accessibility":{"browser","assistive_technology"},
                    "security_privacy":{"unit","static","browser"}, "data_integrity":{"unit","browser"},
                    "regression":{"unit","browser"}}
    used = set()
    supplied = set()
    for gate in gates:
        key = gate.get("id")
        if not substantive(key) or key in supplied:
            raise ValueError("gate IDs must be unique nonempty strings")
        supplied.add(key)
        ids = gate.get("task_ids")
        artifact = _artifact(evidence_root, gate.get("evidence"))
        if (gate.get("status") != "verified_pass" or not artifact or artifact.get("kind") != "gate"
                or artifact.get("id") != key or artifact.get("status") != "verified_pass"
                or not isinstance(ids, list) or not ids or not all(isinstance(i, str) for i in ids)
                or len(set(ids)) != len(ids) or artifact.get("task_ids") != ids
                or any(i not in task_report["records"] or key not in task_report["records"][i]["gate_ids"] for i in ids)):
            blockers.append(f"gate {key}: verified, matching passed task evidence required")
        elif key in gate_methods:
            if any(i in used for i in ids) or not any(task_report["records"][i]["method"] in gate_methods[key] for i in ids):
                blockers.append(f"gate {key}: distinct domain-specific task and method required")
            used.update(ids)
    blockers.extend(f"gate {key}: missing" for key in sorted(REQUIRED_GATES - supplied))
    for finding in findings:
        if str(finding.get("severity", "")).strip().casefold() in {"critical","blocker","p0","sev1","sev 1"}:
            retest = finding.get("retest_task_id")
            if finding.get("status") != "verified_resolved" or retest not in task_report["records"]:
                blockers.append(f"critical finding {finding.get('id', 'unidentified')} unresolved")
    coverage = 100 * covered / total
    if coverage + 1e-9 < minimum_coverage:
        blockers.append("evidence coverage below declared minimum")
    if rejected:
        blockers.append("unsubstantiated dimension ratings")
    return {"assessed_score": round(100 * points / covered, 2) if covered else None,
            "coverage": round(coverage, 2), "unknown_dimensions": unknown,
            "rejected_dimensions": rejected, "blockers": blockers, "gates_eligible": not blockers,
            "assessor_weight_pct": {k: round(v / total * 100, 2) for k, v in assessor_weight.items()},
            "self_assessment_capped": True,
            "note": "File integrity and record consistency only; human review and authentic test provenance remain required."}


def validate_motion_plan(plan):
    fields = ("purpose", "trigger", "start_state", "end_state", "easing", "interrupt", "reduced_motion", "test")
    missing = [field for field in fields if not substantive(plan.get(field))]
    duration = plan.get("duration_ms")
    if not _finite(duration) or duration < 0 or duration > 60000:
        missing.append("duration_ms")
    if substantive(plan.get("start_state")) and " ".join(plan["start_state"].casefold().split()) == " ".join(str(plan.get("end_state","")).casefold().split()):
        missing.append("distinct_end_state")
    return {"complete": not missing, "missing": missing, "performance_verified": False}
