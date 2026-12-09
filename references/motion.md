# Motion and experimental intelligence
Use movement to explain hierarchy, spatial continuity, status or expressive brand storytelling; never make the essential outcome depend on animation.
## Motion language
Build semantic durations (instant, fast feedback, standard transition, deliberate reveal) and easing tokens. Typical starting points: feedback 100–180ms, panels 180–300ms, editorial reveals 400–800ms, adjusted to context rather than enforced as universal limits. Choose deceleration for entering elements, acceleration for exits, and continuous easing or damped springs for direct manipulation. Stagger only when reading order matters. Interrupt and reverse transitions cleanly; avoid blocking controls.
## Choreography
For each effect specify trigger, start/end states, affected properties, duration, easing, dependencies, interruption, fallback and acceptance test. Separate cinematic marketing sequences from fast workspace feedback. For scroll choreography use normalized progress, keep the content readable without the effect, avoid trapping scroll, and test on touch and keyboard. For 3D/shader experiments use progressive enhancement, resolution/device budgets and static alternatives; do not claim support without probing.
## Performance and inclusion
Prefer transform/opacity where practical; measure real frame timing and layout work rather than assuming GPU acceleration. Use a project-specific budget (e.g. 16.7ms per frame at 60Hz is a target, not evidence). Inspect long tasks, dropped frames, input delay and reduced-motion behavior on representative devices. Pause offscreen loops; avoid unnecessary preloading. Support prefers-reduced-motion and app preference, eliminate parallax and nonessential movement when requested, preserve text/status and functional controls.
## Experiment protocol
Document hypothesis, alternatives, prototype, acceptance criteria, risk, fallback and observed metrics. If browser access fails, report performance as not tested; static CSS or DOM tests can verify fallback but cannot prove frame smoothness.

For measured animation experiments load craft/motion-measurement.md. Pin motion preferences explicitly, compare baseline and active motion, record refresh/device limits and distinguish lab proxy from field metrics.

For cinematic work use craft/cinematic-engineering.md. Demonstrate an actual continuous narrative transition and meaningful visitor-controlled interaction. Review actual motion rather than claiming sophistication from code.
