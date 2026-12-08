# UXEVRA — Universal Design Intelligence

> **Status:** v1.0.0-rc.2 candidate with local checks automated; live Claude and Google Antigravity evidence is still required. Private-by-default repository. Brand identity, visual design, licensing, and any unapproved numerical policy are proposed, not decided.

UXEVRA is a portable Agent Skills core for research-led, original, accessible, and build-aware design work. It is designed to run where a host can load `SKILL.md`, including Antigravity, Claude/Claude Code, ChatGPT/Codex, and other capable AI environments.

## What is included

- A platform-neutral `SKILL.md` entry point with progressive references.
- Constitutional guardrails for originality, accessibility, user intent, evidence, and honest limitations.
- A capability-aware autonomy and decision model.
- Module routing for Research, Creative, Experience, Motion, Engineer, Audit, Labs, Memory, Connect, and Guard work.
- Host adapters that add instructions only when their platform capabilities exist.
- A self-contained validation script that checks the v0.1.0 structure.
- Deterministic evidence normalization plus research brief and fixture assets.
- An accessibility-aware UX review gate covering keyboard, empty, error,
  contrast, and reduced-motion paths.
- A motion specification helper that preserves text-based outcomes when motion
  is reduced or unavailable.
- Design-system validation for semantic colors, semantic roles, and focus states.
- Evidence-aware research, creative UX, motion, engineering, orchestration,
  memory, audit, and host-adapter utilities in one portable bundle.
- A deterministic smoke-output assessor and release verification command that
  retain evidence without claiming host installation.

## Start here

1. Let your host discover `SKILL.md`.
2. State the design outcome, available artifacts, delivery format, and constraints.
3. UXEVRA detects available capabilities, chooses the least-invasive useful workflow, and reports any fallback before claiming it performed an unavailable action.

## Repository map

```text
SKILL.md                 portable entry point
SRS.md                   consolidated requirements and twelve-phase roadmap
core/                    governance, autonomy, decisions, routing, capabilities
adapters/                optional host guidance; no proprietary runtime required
references/              progressively loaded module guidance
tests/validate.ps1       structural validation
```

## Compatibility contract

The core uses Markdown and plain-language behavioral contracts only. It does not assume a browser, filesystem, terminal, image generation, Figma, web search, plugins, memory, or subagents. When a requested capability is absent, it supplies the strongest truthful fallback: reasoning from provided context, a manual procedure, or a clearly labeled limitation.

## Installation note

Each host has its own installation/discovery mechanism. Copying this repository into a host-specific skills location is an integration step, not evidence that the host loaded or executed it. Live host installation is pending for rc.2; see `docs/INSTALL.md` and `docs/SMOKE-TESTS.md`.

## License and branding

No license has been selected. No logo, color system, trademark status, or public distribution decision is implied by this repository.

## Versioning

`VERSION` is the current release line. Changes are recorded in `CHANGELOG.md`.
