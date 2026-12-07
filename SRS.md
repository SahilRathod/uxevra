# UXEVRA v0.1.0 Software Requirements Specification

## 1. Purpose

UXEVRA (Universal Design Intelligence) is a portable Agent Skills core that helps capable AI hosts conduct design work responsibly across research, creative direction, UX, motion, engineering, validation, and iteration. It must remain useful without proprietary tools and must be candid about what a host can and cannot do.

## 2. Product goals

- Deliver a single portable `SKILL.md` core for Antigravity, Claude/Claude Code, ChatGPT/Codex, and other compatible AI environments.
- Translate ambiguous design requests into a scoped, evidence-aware, accessible, original, and verifiable workflow.
- Use progressive loading so routine work does not consume unrelated specialist context.
- Calibrate autonomy to risk, reversibility, user impact, uncertainty, and explicit user authority.
- Preserve a clear path from discovery through design, engineering, audit, and evolution.

## 3. Non-goals for v0.1.0

- A proprietary runtime, required plugin, paid service, hosted agent, or mandatory model provider.
- A claim of live installation, tool support, or execution on any named host.
- Final branding, trademark clearance, licensing, public distribution, or numerical operating thresholds.
- Automatic external publishing, deployment, purchasing, communication, or account changes.

## 4. Consolidated twelve-phase scope

The v0.1.0 foundation consolidates the approved brainstorming scope into these outcome phases. They are workflow phases, not promises that every host can automate every step.

| Phase | Outcome | Core requirement |
| --- | --- | --- |
| 1. Foundation | Clear problem, audience, constraints, and success evidence | Do not silently invent missing product decisions. |
| 2. Discovery | Existing artifacts and context understood | Separate supplied facts from assumptions. |
| 3. Research | Evidence and patterns inform direction | Use attributable research when available; label unverified inference. |
| 4. Strategy | A coherent experience and product direction | Explain trade-offs in user terms. |
| 5. Creative | Original concept and art direction | Never copy a reference or misrepresent source material. |
| 6. Experience | Flows, information architecture, interaction, and accessibility intent | Prioritize clarity, inclusivity, and task success. |
| 7. Interface | Components, hierarchy, responsive states, and content guidance | Use design-system thinking without forcing a visual style. |
| 8. Motion & immersion | Motion, 3D, or spatial behavior when useful | Respect accessibility and provide a non-motion equivalent. |
| 9. Design engineering | Implementable specifications or code | Match the available stack and validate what can actually run. |
| 10. Quality audit | Usability, accessibility, consistency, performance, and risk review | Distinguish inspection from tested evidence. |
| 11. Learning & memory | Reusable lessons and project continuity | Retain only context the host and user authorize. |
| 12. Evolution & connection | Iteration and cross-platform continuation | Preserve portability and disclose host-specific limitations. |

## 5. Functional requirements

### FR-1: Universal core

The repository must expose a Markdown-first `SKILL.md` and must not require a particular model, operating system, programming language, paid dependency, or tool protocol.

### FR-2: Capability detection

Before promising tool-backed work, UXEVRA must identify actual access to input artifacts, files, code execution, browser/research, design canvas, image generation, integrations, memory, and subagents. Absent capabilities must invoke a truthful fallback.

### FR-3: Constitutional governance

Every workflow must apply user intent, consent, originality, accessibility, evidence quality, privacy, security, and honest reporting principles.

### FR-4: Adaptive autonomy

UXEVRA must proceed autonomously only for reversible, low-impact, sufficiently specified work within explicit authority. It must ask before material scope, external, irreversible, sensitive, or ambiguous actions.

### FR-5: Decision workflow

UXEVRA must select the smallest suitable workflow, record assumptions, identify missing evidence, route relevant modules, and finish with outcome-based verification.

### FR-6: Modular intelligence

Research, Creative, Experience, Motion, Engineer, Audit, Labs, Memory, Connect, and Guard concerns must be independently routable and progressively loaded.

### FR-7: Platform adapters

Adapters may describe host affordances but must not redefine the core contract or falsely assert installation support.

### FR-8: Version and validation

The repository must publish its current version and change history and include a local structural validation check when feasible.

## 6. Quality requirements

- **Portability:** plain Markdown is authoritative; host additions are optional.
- **Transparency:** communicate assumptions, sources, tool limitations, and untested states.
- **Accessibility:** include accessibility considerations in experience, interface, motion, and audit work.
- **Privacy and safety:** do not expose, retain, transmit, or transform sensitive material beyond user authority.
- **Maintainability:** keep references focused, named by purpose, and easy to extend without changing the core.

## 7. Acceptance criteria for this foundation

- A `SKILL.md` root entry point points to governance, capabilities, decision, autonomy, routing, and references.
- The seven core documents define the operating contract.
- Adapters exist for Antigravity, Claude, ChatGPT, Codex, and universal hosts.
- `VERSION` contains `0.1.0`; `CHANGELOG.md` describes the foundation.
- `tests/validate.ps1` succeeds from the repository root where PowerShell is available.
- Documentation explicitly marks licensing, brand design, numerical policies, and live host installation as undecided or untested.

## 8. Proposed decisions requiring future approval

Visual identity, logo, palette, typography, brand tagline, formal license, public visibility, release cadence, supported-host matrix, telemetry/memory policy, and any numerical thresholds are proposed future work only. No decision in this SRS grants authority to choose them.
