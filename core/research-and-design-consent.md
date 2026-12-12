# Mandatory R&D presentation and visual selection gates

This policy applies to every UXEVRA project where research is performed or a new visual decision is needed, not only ambitious websites. It takes precedence over generic autonomous execution, creative delegation and assumptions in other UXEVRA modules. Do not treat "build it", "continue", "free hand" or silence as selection of a visual direction.

## R1 — Show the findings after R&D
Before selecting a direction or implementing research-driven changes, present the actual findings to the user in the conversation or a user-accessible review artifact. Do not hide the results in internal notes or a generated report that the user has not been shown.

Include the research objective, relevant sources/links, what was actually observed, useful examples, implications for the user's project, viable alternatives, trade-offs, recommendations and unresolved limitations. Include actual reference images, screenshots or observed frames when the research concerns visual design; distinguish observed references from AI-generated concepts, estimates and unverified claims. Never invent a screenshot or imply live inspection from a thumbnail. Respect licensing and privacy.

For a research-only request, deliver the findings and stop; do not begin implementation. For a design/build request, present the findings before the visual selection gate, which may be in the same response. Research need not be repeated when the user has already accepted an unchanged research basis.

## V1 — Ask with images before choosing new visual attributes
Identify each unresolved visual decision: visual/art direction (including imagery, illustration, iconography, 3D and graphic treatments), font style/typography, color palette/theme, and design layout (including header, navigation, hero, page/component composition). Include other consequential aesthetic decisions such as motion style when applicable.

Show two or three materially distinct image-backed options per applicable decision where feasible, labeled A/B/C. Do not ask the user to choose from names, hex codes, links or text descriptions alone. Use actual reference screenshots, font specimens, rendered swatches applied to UI, annotated layouts, wireframes or original visual mockups. Render options with equivalent realistic content and viewport where useful; font choices must show the actual specimen or clearly disclose fallback. For motion include representative frames and a live preview/clip when available. Explain the differences, fit, trade-offs, and recommendation without making the decision for the user. Group related selections into one compact visual review when useful.

Ask the user explicitly which option(s) they want, or whether to revise or combine alternatives. A user-visible image is required for unresolved visual choices; a link to an unshown example, raw code or text-only moodboard is not enough. If the host cannot display or attach images, say so, ask for an accessible visual reference or a supported review surface, and stop the affected visual implementation. Do not silently fall back to a guessed style.

## V2 — Wait and preserve choices
Pause implementation of the affected design until the user explicitly selects the option(s) or confirms a supplied visual direction. Research, disposable comparison mockups and isolated experiments necessary to present options are allowed before approval, but do not commit a visual choice into the production deliverable or expand it into other screens. Unrelated authorized non-visual work may proceed only if it does not lock in the pending choices.

Record the decision category, revision, displayed example IDs, user-selected option and actual feedback. Preserve previously selected elements. If the user has already explicitly specified or approved an applicable exact font/palette/layout/visual direction, reuse it without asking again. Still ask for any remaining unresolved category. Material revisions, new categories or rejected options need a new image-backed decision. Do not infer acceptance of one attribute from acceptance of another. A recommendation is not approval.

Only an explicit, task-specific instruction from the user to waive this particular image-backed selection checkpoint can change this workflow; general autonomy or permission to implement cannot. Never claim waived or provisional decisions are human-approved. No separate research sign-off is required unless requested, but the findings must be presented before implementation.

After selection, follow existing creative prototype, accessibility, technical and final acceptance gates. The visual choice gate is earlier than RC5's rendered prototype acceptance. It does not replace that later gate.

Use templates/design-selection-review.md for the user-facing review and recorded choices. Retain actual messages/visual artifacts with consent. Host behavior must be verified from the real conversation; a completed template alone is not proof.
