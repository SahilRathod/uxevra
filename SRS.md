# UXEVRA Software Requirements Specification

## Purpose

UXEVRA is a portable Agent Skill that improves design work while remaining
honest about host capabilities, evidence, and autonomy limits.

## Functional requirements

1. Route requests to the smallest relevant module set.
2. Detect capabilities from explicit host declarations; never assume an
   unavailable browser, filesystem, subagent, or image tool exists.
3. Provide modules for research/knowledge, UI/UX, motion/R&D, design
   engineering/systems, tool orchestration, workflow/memory, and quality.
4. Persist project facts as dated, sourceable records and resolve duplicates
   deterministically.
5. Gate release status on recorded structural, utility, fixture, packaging,
   and where required platform-installation evidence.
6. Require authorization for external, paid, destructive, or publishing work.

## Non-functional requirements

- Python 3.9+ core, standard library only.
- All decisions testable without a network or proprietary runtime.
- Agent instructions remain readable when the core cannot be installed.
- Claims distinguish implemented, verified, inferred, and planned work.

## Acceptance evidence

| Gate | Evidence |
| --- | --- |
| Structural | Required files and adapter manifests exist. |
| Utility | Deterministic core tests pass. |
| Behavioral | Fixture scenarios demonstrate routing, safety, and quality outcomes. |
| Packaging | Clean no-dependency install succeeds. |
| Platform | Each supported host installs and executes a smoke scenario. |

Stable 1.0.0 requires every gate. A missing host environment is an explicit
blocker, never a waived pass.
