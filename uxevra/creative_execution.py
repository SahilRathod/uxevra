"""RC6 review signals; never an aesthetic score or proof of rendering."""
from collections.abc import Mapping
import re

AXES = ("typography", "composition", "navigation", "motion", "interaction", "art_direction")
STRUCTURAL = {"typography", "composition", "navigation", "motion", "interaction"}

def _token(value):
    return " ".join(re.findall(r"[a-z0-9]+", value.casefold())) if isinstance(value, str) else ""

def _profile(item):
    if not isinstance(item, Mapping):
        return None
    values = {axis: _token(item.get(axis)) for axis in AXES}
    return values if all(values.values()) else None

def compare_creative_profiles(candidate, previous, *, preserve=()):
    """Compare explicitly annotated visual fingerprints, not screenshots.

    Profiles use controlled, project-independent descriptors per axis.
    A new subject or palette is not structural novelty. Preservation must
    be supplied from real user feedback; it is not permission to copy.
    """
    current = _profile(candidate)
    if current is None or not isinstance(previous, (list, tuple)):
        raise ValueError("complete candidate and prior profiles required")
    if not isinstance(preserve, (list, tuple, set, frozenset)) or any(
        not isinstance(axis, str) or axis not in AXES for axis in preserve
    ):
        raise ValueError("invalid preservation axes")
    retained = set(preserve)
    comparisons = []
    for index, item in enumerate(previous):
        old = _profile(item)
        if old is None:
            raise ValueError("incomplete prior profile")
        shared = [axis for axis in AXES if current[axis] == old[axis]]
        mutable = STRUCTURAL - retained
        repeated = sorted(mutable.intersection(shared))
        comparisons.append({"index": index, "shared": shared,
                            "repeated_structural": repeated,
                            "review_required": len(repeated) >= 2})
    return {"comparisons": comparisons,
            "review_required": any(x["review_required"] for x in comparisons),
            "history_available": bool(previous),
            "note": "Annotation-based heuristic; synonyms and omitted history can evade detection. Inspect rendered comparisons."}

def check_revision_preservation(baseline, candidate, approved_axes):
    """Flag changed approved descriptors; visual and behavioral retests still required."""
    old, new = _profile(baseline), _profile(candidate)
    if old is None or new is None or not isinstance(approved_axes, (list, tuple, set, frozenset)):
        raise ValueError("complete profiles and explicit approval axes required")
    if any(not isinstance(axis, str) or axis not in AXES for axis in approved_axes):
        raise ValueError("invalid approval axes")
    changed = sorted({axis for axis in approved_axes if old[axis] != new[axis]})
    return {"changed_approved_axes": changed, "review_required": bool(changed),
            "note": "Descriptor continuity only; re-render and retest approved behavior."}
