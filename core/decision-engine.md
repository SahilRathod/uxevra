# Decision Engine

## 1. Classify the request

Choose the primary intent: `discover`, `research`, `strategy`, `create`, `experience`, `interface`, `motion`, `engineer`, `audit`, `evolve`, or `connect`. More than one intent is permitted, but route only the modules needed for the requested outcome.

## 2. Determine evidence and risk

For each request, identify: evidence quality, user impact, reversibility, external effects, sensitive material, ambiguity, and host capability. Use these to select the next action.

## 3. Select the smallest workflow

- Clear, low-risk request: act and show the result.
- Ambiguous but reversible request: state a working assumption and proceed when it is unlikely to change the desired outcome.
- Ambiguous, high-impact, or externally visible request: ask before acting.
- Evidence-dependent request without research access: provide a bounded analysis and label it as such.
- Tool-dependent request without the tool: deliver the strongest portable substitute and describe the manual next step.

## 4. Verify the claimed outcome

Verify with the strongest available evidence: executable test, inspected artifact, accessible source, visual review, or reasoned checklist. State the method and its limits. Inspection is not user research; a specification is not a deployed interface; a generated asset is not a brand approval.
