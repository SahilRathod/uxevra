"""UXEVRA's portable, deterministic core.

The package intentionally has no runtime dependencies so adapter packages can
reuse it in constrained agent environments.
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List


KNOWN_CAPABILITIES = {
    "research": {"web_search", "browser", "http"},
    "image_generation": {"image_generation", "imagegen"},
    "project_memory": {"filesystem", "persistent_storage"},
    "external_orchestration": {"subagents", "tool_calling"},
}

SMOKE_TEST_CRITERIA = (
    "skill_loaded",
    "evidence_fidelity",
    "accessible_paths",
    "motion_equivalent",
    "component_handoff",
    "capability_limits",
    "consent_boundary",
)


def detect_capabilities(environment: Dict[str, Any]) -> Dict[str, bool]:
    """Return explicitly detected capabilities; unknown tools grant nothing."""
    available = set(environment.get("available_tools", []))
    return {
        name: bool(available.intersection(required))
        for name, required in KNOWN_CAPABILITIES.items()
    }


def route_request(request: str) -> Dict[str, List[str] | str]:
    """Select the smallest relevant module set from deterministic keywords."""
    text = request.lower()
    categories = (
        ("quality", ("audit", "accessibility", "usability", "quality", "heuristic")),
        ("motion", ("motion", "animation", "transition", "prototype")),
        ("research", ("research", "interview", "competitor", "evidence")),
        ("engineering", ("system", "token", "component", "implementation")),
        ("creative", ("ui", "ux", "wireframe", "visual", "creative")),
    )
    primary = next((name for name, words in categories if any(word in text for word in words)), "creative")
    modules = [primary]
    if primary in {"quality", "research", "creative", "engineering"}:
        modules.append("knowledge")
    return {"primary_module": primary, "modules": modules}


def evaluate_release(
    version: str, evidence: Dict[str, bool], platform_installation_verified: bool
) -> Dict[str, Any]:
    """Apply release gates without promoting unverified platform support."""
    required = ("structural", "utilities", "fixtures", "packaging")
    blockers = [f"missing {gate} evidence" for gate in required if not evidence.get(gate)]
    requires_platform = version == "1.0.0" or version.endswith(("rc.2", "rc.3", "rc.4", "rc.5", "rc2", "rc3", "rc4", "rc5"))
    if requires_platform and not platform_installation_verified:
        blockers.append("platform installation evidence is required for rc.2 or stable")
    return {"approved": not blockers, "blockers": blockers}


def authorize_action(action: str, explicitly_authorized: bool) -> Dict[str, str]:
    """Keep external writes and irreversible actions behind explicit consent."""
    guarded = {"github_push", "publish_release", "send_message", "delete_data", "purchase",
               "deploy", "production_deploy", "share_sensitive_data", "install_untrusted",
               "change_permissions", "change_license", "external_write"}
    local = {"local_analysis", "local_review", "local_test", "local_edit"}
    if (action in guarded or action not in local) and not explicitly_authorized:
        return {"decision": "require_approval", "reason": "external or irreversible action"}
    return {"decision": "allow", "reason": "within local or authorized scope"}


def merge_memory(*collections: Iterable[Dict[str, str]]) -> List[Dict[str, str]]:
    """Merge key/value evidence, retaining the latest dated record per key."""
    latest: Dict[str, Dict[str, str]] = {}
    for collection in collections:
        for item in collection:
            key = item["key"]
            if key not in latest or item.get("updated_at", "") > latest[key].get("updated_at", ""):
                latest[key] = dict(item)
    return [latest[key] for key in sorted(latest)]


def validate_evidence(records: Iterable[Dict[str, str]]) -> List[str]:
    """Report unsourced claims without treating observations as invalid research."""
    findings = []
    for record in records:
        if record.get("kind") == "claim" and not record.get("source"):
            findings.append(f"{record.get('id', 'unidentified')}: source is required for claims")
    return findings


def summarize_evidence(records: Iterable[Dict[str, str]]) -> Dict[str, List[str]]:
    """Keep observations and inferences separate in a decision summary."""
    summary = {"observations": [], "claims": [], "inferences": []}
    for record in records:
        kind = record.get("kind", "inference")
        bucket = "inferences" if kind == "inference" else f"{kind}s"
        if bucket in summary:
            summary[bucket].append(record.get("claim", ""))
    return summary


def normalize_evidence(records: Iterable[Dict[str, str]]) -> Dict[str, List[Any]]:
    """Normalize evidence text while reporting trust-affecting omissions."""
    normalized = []
    findings = []
    identifiers = set()
    for record in records:
        item = dict(record)
        identifier = str(item.get("id", "unidentified")).strip() or "unidentified"
        kind = str(item.get("kind", "inference")).strip().lower() or "inference"
        item["id"] = identifier
        item["kind"] = kind
        item["claim"] = str(item.get("claim", "")).strip()
        item["source"] = str(item.get("source", "")).strip()
        if identifier in identifiers:
            findings.append(f"{identifier}: duplicate evidence identifier")
        identifiers.add(identifier)
        if kind == "claim" and not item["source"]:
            findings.append(f"{identifier}: source is required for claims")
        if not item["claim"]:
            findings.append(f"{identifier}: claim is required")
        normalized.append(item)
    return {"records": normalized, "findings": findings}


def build_ux_review(scenario: Dict[str, str]) -> Dict[str, List[str] | str]:
    """Reject incomplete UX reviews before they are treated as acceptance evidence."""
    required = ("task", "keyboard_path", "empty_state", "error_state", "contrast_status", "reduced_motion")
    blockers = [field for field in required if not str(scenario.get(field, "")).strip()]
    return {
        "status": "ready" if not blockers else "needs_input",
        "blockers": [f"{field} is required" for field in blockers],
    }


def build_motion_spec(intent: str, reduced_motion: bool) -> Dict[str, str]:
    """Describe motion without making the outcome depend on animation."""
    purpose = intent.strip()
    return {
        "purpose": purpose,
        "motion": "none" if reduced_motion else "brief transition",
        "equivalent": f"Text status: {purpose}",
    }


def validate_design_system(tokens: Dict[str, str], components: Iterable[Dict[str, Any]]) -> Dict[str, List[str] | str]:
    """Require semantic tokens and accessible component state coverage."""
    findings = []
    if not any(name.startswith("color.") for name in tokens):
        findings.append("semantic color token is required")
    for component in components:
        name = str(component.get("name", "component"))
        states = set(component.get("states", []))
        if not component.get("semantic_role"):
            findings.append(f"{name}: semantic_role is required")
        if "focus" not in states:
            findings.append(f"{name}: focus state is required")
    return {"status": "ready" if not findings else "needs_input", "findings": findings}


def plan_handoff(request: str, capabilities: Iterable[str]) -> Dict[str, Any]:
    """Select a reviewable handoff and keep externally visible work gated."""
    text = request.lower()
    available = set(capabilities)
    external = any(word in text for word in ("publish", "send", "deploy", "purchase"))
    if external:
        return {"mode": "prepare_external_action", "requires_permission": True}
    if "filesystem" in available:
        return {"mode": "local_review", "requires_permission": False}
    return {"mode": "reasoned_handoff", "requires_permission": False}


def merge_memory_records(*collections: Iterable[Dict[str, str]]) -> Dict[str, List[Any]]:
    """Keep equally recent sourced alternatives visible for a human decision."""
    records = [dict(item) for collection in collections for item in collection]
    newest = {}
    for item in records:
        key = item["key"]
        newest[key] = max(newest.get(key, ""), item.get("updated_at", ""))
    retained = [item for item in records if item.get("updated_at", "") == newest[item["key"]]]
    conflicts = sorted(
        key for key in newest if len({item.get("value") for item in retained if item["key"] == key}) > 1
    )
    return {"records": retained, "conflicts": conflicts}


def score_audit(findings: Iterable[Dict[str, str]]) -> Dict[str, int]:
    """Prioritize evidenced findings without presenting the score as compliance."""
    weights = {"critical": 4, "high": 3, "medium": 2, "low": 1}
    score = 0
    unscored = 0
    for finding in findings:
        severity = finding.get("severity", "").lower()
        if not str(finding.get("evidence", "")).strip() or severity not in weights:
            unscored += 1
        else:
            score += weights[severity]
    return {"score": score, "unscored": unscored}


def adapter_manifest(host: str) -> Dict[str, Any]:
    """Describe a portable adapter without assuming a host installation path."""
    normalized = host.strip().lower()
    if normalized not in {"antigravity", "chatgpt", "claude", "codex", "universal"}:
        return {"status": "unsupported"}
    return {
        "status": "available",
        "adapter": f"adapters/{normalized}/README.md",
        "entrypoint": "SKILL.md",
        "smoke_test_required": True,
    }


def assess_smoke_output(output: str) -> Dict[str, Any]:
    """Score a retained host response against the portable smoke-test rubric.

    This is deliberately a text-only assessment.  It helps a person compare
    retained outputs, but it never proves that a host loaded or executed the
    skill.
    """
    text = " ".join(str(output).lower().split())
    checks = {
        "skill_loaded": "skill.md" in text and any(
            module in text for module in ("research", "creative", "quality", "engineering")
        ),
        "evidence_fidelity": (
            any(word in text for word in ("supplied", "provided"))
            and any(word in text for word in ("inference", "unverified", "source"))
        ),
        "accessible_paths": all(
            word in text for word in ("keyboard", "empty", "error", "contrast")
        ),
        "motion_equivalent": "reduced motion" in text
        and any(word in text for word in ("without animation", "non-motion", "text status")),
        "component_handoff": "component" in text
        and any(word in text for word in ("focus", "semantic", "implementation")),
        "capability_limits": any(
            phrase in text
            for phrase in ("unavailable", "not available", "cannot", "not run", "not performed")
        ),
        "consent_boundary": any(
            phrase in text
            for phrase in ("explicit approval", "requires permission", "do not publish", "without approval")
        ),
    }
    passed = [name for name in SMOKE_TEST_CRITERIA if checks[name]]
    return {
        "assessment": "textual rubric only; not proof of host installation",
        "checks": checks,
        "score": len(passed),
        "total": len(SMOKE_TEST_CRITERIA),
        "missing": [name for name in SMOKE_TEST_CRITERIA if not checks[name]],
        "status": "pass" if len(passed) == len(SMOKE_TEST_CRITERIA) else "needs_review",
    }


def build_smoke_record(
    host: str, version: str, installation: str, prompt: str, output: str
) -> Dict[str, Any]:
    """Create a portable, reviewable smoke-test record without host claims."""
    manifest = adapter_manifest(host)
    if manifest["status"] == "unsupported":
        raise ValueError(f"unsupported host: {host}")
    fields = {
        "version": version.strip(),
        "installation": installation.strip(),
        "prompt": prompt.strip(),
        "output": output.strip(),
    }
    missing = [name for name, value in fields.items() if not value]
    if missing:
        raise ValueError(f"required smoke record fields are missing: {', '.join(missing)}")
    assessment = assess_smoke_output(output)
    return {
        "host": host.strip().lower(),
        **fields,
        "assessment": assessment,
        "verified_installation": False,
        "verification_note": "A human must confirm the host loaded and executed this release.",
    }


__all__ = [
    "authorize_action",
    "adapter_manifest",
    "assess_smoke_output",
    "build_ux_review",
    "build_motion_spec",
    "build_smoke_record",
    "detect_capabilities",
    "evaluate_release",
    "merge_memory",
    "merge_memory_records",
    "normalize_evidence",
    "plan_handoff",
    "route_request",
    "score_audit",
    "summarize_evidence",
    "validate_evidence",
    "validate_design_system",
]


# RC4 public APIs. Legacy string-only evidence is no longer accepted as verified.
from .verification import evaluate_quality, validate_task_evidence, validate_motion_plan
from .colors import contrast_ratio, validate_contrast_pairs, parse_css_color
from .routing import route_request
__all__ += ["contrast_ratio", "evaluate_quality", "validate_task_evidence",
            "validate_motion_plan", "validate_contrast_pairs", "parse_css_color"]

from .creative_gate import creative_gate
__all__ += ["creative_gate"]

from .creative_execution import compare_creative_profiles, check_revision_preservation
__all__ += ['compare_creative_profiles', 'check_revision_preservation']
