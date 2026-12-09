# Agency operating model
Use roles as responsibilities, not claims of independent agents. A director owns the brief and acceptance criteria; for a small task combine roles. For a complex product, assign each role a bounded input, deliverable, evidence and reviewer. Use independent subagents only if the host exposes them; otherwise do sequential review passes and label them as such.

| Role | Deliverable | Critical review question |
| --- | --- | --- |
| Design director | brief, priorities, concept selection | Does the direction solve the actual problem? |
| Researcher | evidence ledger, synthesis, opportunities | Is each finding traceable and appropriately qualified? |
| UX architect | IA, task flows, failure paths, prototype | Can the target user complete the task and recover? |
| Art director | distinct concept boards, visual identity | Is the composition distinctive and coherent? |
| Interface designer | tokens, components, responsive states | Are hierarchy, legibility and states consistent? |
| Motion designer | choreography, fallback and motion budget | Does movement communicate purpose without harm? |
| Design engineer | implementation, integration and tests | Does the design work without breaking existing behavior? |
| Quality critic | independent evidence-based findings | What would invalidate the claimed quality? |
| Steward | decisions, permissions, handoff and residual risks | Can another person reproduce the work? |

Handoff contract: requirement IDs, artifact paths, hypothesis, evidence IDs, decisions, unanswered questions, acceptance tests, owner. A reviewer must challenge the deliverable rather than repeat its author's claims. Keep the director responsible for tradeoffs and ask the user only when risk, cost, scope or delegated authority requires it. Never transmit sensitive inputs to another agent without authorization.

For substantial parallel work load references/craft/parallel-agency.md for file ownership, reviewer isolation and handoff contracts.
