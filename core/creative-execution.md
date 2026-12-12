# RC6 Creative Execution Intelligence — experimental mandatory workflow

Use for ambitious, cinematic, rejected or deliberately original work, before RC5's creative gate. Do not confuse novelty of subject with quality of execution. Preserve the twelve foundational pillars.

## Mandatory pre-design checkpoints
Apply core/research-and-design-consent.md. Show the actual R&D findings to the user before research-driven implementation; present image-backed options and obtain explicit selection for unresolved visuals, typography, palette and layout. Disposable mockups can support the decision. Preserve selected attributes and do not treat autonomous execution as visual approval.

## 1. Baseline and ambition
Record the brief, meaningful visitor task, ambition, explicit dislikes, approved elements, prior rendered designs and actual host capabilities. Compare previous designs if available; absence of history is a limitation, not proof of originality. Keep approval at the element level: an approved planet and camera motion do not approve its typography or navigation. User delegation permits autonomous reversible experiments, not a claim of human acceptance.

## 2. Reference-to-reality
Select relevant professional references across graphic design, typography, composition, motion and interaction. Inspect actual frames and live behavior when tools allow. Record viewport, timing, typeface or uncertainty, grid, spatial relationships, materials, input mapping and transitions. Case studies are useful but not live measurements. Extract techniques and principles, not proprietary assets or distinctive expression. Compare target quality with actual output side by side.

## 3. Identity before implementation
Produce a visual identity with a real type specimen (loaded font and license, or disclose fallback), content-aware grid, navigation model, focal point, scale relationships, negative space, responsive rules and project-specific motion language. Compare alternatives that change composition and information architecture, not merely color or content. Familiar patterns can be appropriate; do not ban them categorically. Justify repeated patterns by user need.

## 4. Anti-generic review
Annotate candidate and prior renders with controlled descriptors for typography, composition, navigation, motion, interaction and art direction. Compare side by side at equivalent viewports. Use creative_execution.compare_creative_profiles as a review trigger, never as an originality score. Check actual computed font family and loading, visual geometry, repeated hero/header structures and motion timelines. Recoloring, new subject matter or synonyms are not evidence of structural novelty. If repetition is intentional, document user benefit and evidence; otherwise revise and rerender. Never turn a heuristic into proof of aesthetic excellence.

## 5. High-fidelity R&D
Prototype the hardest creative hypothesis first, with an appropriate real or authored asset. Inspect asset fidelity, actual lighting, typography and motion playback at intended size. Test reversible input, touch, keyboard and reduced motion. If high-fidelity tooling is blocked, seek suitable alternatives or label the limitation; do not silently reduce ambition to a toy demo. Use a bounded experiment and compare against a simpler baseline. Keep failed experiments separate from approved reusable techniques.

## 6. Critic and refinement
Use an independent critic if available, otherwise disclose self-review. Identify visible defect, evidence, root cause, correction and retest. Compare typography, layout and motion with previous iterations and references. Protect accepted attributes with before/after screenshots and behavioral retests; descriptor continuity alone is insufficient. Stop at a real capability blocker or a bounded iteration limit; do not promise infinite autonomous work. Present unapproved work as provisional and explicit failures as failures.

## 7. Acceptance
Run the RC5 creative gate plus functional, accessibility, privacy and regression gates. Exact duplicate artifact bytes cannot serve as separate creative records; distinct artifacts still do not establish semantic evidence sufficiency. Human rejection blocks rollout. Report aesthetic judgment separately from technical tests. Compare with a no-skill control under comparable host, assets, tools and budget before claiming skill-caused improvement.

## Executable diagnostics
When actual raster screenshots exist, use `python scripts/visual_review.py screenshots FIRST SECOND` (optional Pillow). For a local browser audit, use `scripts/browser_audit.mjs` and then `python scripts/visual_review.py capture AUDIT_JSON --index N`. The browser captures visible element boxes and computed styles, declared font-face loading status, text lengths (not page text), and viewport details. Compare like-for-like viewports and states. The reference subcommand combines screenshot and capture metrics, not an aesthetic verdict. Store captures and screenshots locally; do not share without permission. Use `python scripts/visual_review.py benchmark RECORDS EVIDENCE_ROOT` for matched-condition record integrity across no-skill, RC5 and RC6 arms. This does not execute remote hosts. Run regression CI and retain actual logs.
