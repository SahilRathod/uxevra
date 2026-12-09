"""Conservative multi-intent keyword routing; host still interprets context."""
import re

RULES = (
    ("research", r"\b(research|interview|competitor|evidence|benchmark)\w*\b"),
    ("creative", r"\b(ui|ux|design|wireframe|visual|creative|redesign|branding)\b"),
    ("experience", r"\b(journey|flow|onboarding|navigation|usability|interaction|user experience)\w*\b"),
    ("engineering", r"\b(build|implement|system|token|component|code|frontend|refactor)\w*\b"),
    ("motion", r"\b(motion|animation|transition|prototype|scroll)\w*\b"),
    ("quality", r"\b(audit|accessibility|usability|quality|heuristic|test|verify|review)\w*\b"),
    ("orchestration", r"\b(integration|handoff|subagent|plugin|mcp)\w*\b"),
    ("workflows", r"\b(continue|memory|regression|refine|iterate)\w*\b"),
)


def route_request(request):
    text = request.lower()
    hits = [name for name, pattern in RULES if re.search(pattern, text)]
    if not hits:
        hits = ["creative"]
    # An audit-first task is still an audit; ordering is the execution sequence.
    primary = "quality" if "quality" in hits and re.match(r"\s*(audit|review|verify|test)\b", text) else hits[0]
    modules = (["knowledge"] if any(n in hits for n in ("research","creative","experience","engineering","quality")) else []) + hits
    return {"primary_module": primary, "modules": modules}
