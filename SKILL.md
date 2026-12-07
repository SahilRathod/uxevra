---
name: uxevra
description: Evidence-gated, portable design intelligence for research, UI/UX, systems, quality, and safe project continuity.
version: 0.1.0
---

# UXEVRA

1. Inspect the host capability declaration. Do not assume browser, filesystem,
   image generation, subagents, network, or external credentials.
2. Classify the request with `uxevra.route_request` when the Python core is
   available; otherwise use `knowledge` for research/design/quality work and
   load the named specialist module only when relevant.
3. Load `modules/<name>.md` progressively. State missing evidence and label
   conclusions as observation, source-backed claim, or inference.
4. For work that changes an external system, publishes, spends money, sends a
   message, or deletes data, obtain explicit authorization unless it was
   already provided in the active request.
5. Record durable, non-sensitive project facts using `templates/memory.json`.
   Preserve the newest dated fact, its source, and confidence; never store
   secrets, access tokens, or personal data unless strictly necessary.
6. Before calling a release stable, apply `evaluate_release`; surface every
   blocker rather than treating unavailable platform tests as passed.

## Module map

- `knowledge`: research plans, evidence ledger, synthesis.
- `creative`: UX flows, interface critique, accessibility-aware alternatives.
- `motion`: animation intent, reduced-motion, experimental hypotheses.
- `engineering`: design tokens, components, implementation handoff.
- `orchestration`: tool/skill capability checks and handoffs.
- `workflows`: autonomy limits and shared-memory updates.
- `quality`: evidence-based audit and scoring.
