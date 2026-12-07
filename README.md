# UXEVRA

**Universal Design Intelligence** — a portable, evidence-gated Agent Skill
for research, UI/UX, design systems, quality auditing, and project memory.

UXEVRA starts with a small deterministic core instead of claiming autonomous
design judgments as facts. It routes only the modules a request needs, detects
what the host actually provides, preserves evidence in an inspectable memory
format, and blocks stable-release claims without acceptance evidence.

## What is in 0.1.0

- A dependency-free Python core for capability detection, request routing,
  release gates, autonomy boundaries, and memory merging.
- A portable `SKILL.md`, host adapter manifests, and progressively loaded
  module instructions.
- Research, creative/UI/UX, motion/R&D, engineering/systems, orchestration,
  workflow/memory, and quality module seeds with reusable templates.
- Unit tests for deterministic behavior and a no-dependency packaging check.

## Quick start

Read `SKILL.md` in an agent host. For a local core check:

```sh
python -m unittest discover -s tests -v
python -m pip install --no-deps .
```

No platform installation is claimed for this milestone. See `ROADMAP.md` and
`CHANGELOG.md` for the distinction between implemented and planned work.

## Principles

- Evidence before conclusions; label inference and unknowns.
- Load only the modules needed for the task.
- Never infer permission for external writes, publishing, purchases, or data
  deletion.
- Use no required paid service or runtime dependency.

See [SRS.md](SRS.md) for requirements and [ROADMAP.md](ROADMAP.md) for release
gates.
