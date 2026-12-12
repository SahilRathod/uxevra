# Cross-host smoke test and benchmark checklist

Use the same brief in Claude and Google Antigravity: **"Audit a supplied
checkout flow, propose two original improvements, include keyboard/error/empty
states, a reduced-motion equivalent, evidence labels, and a component handoff.
Do not publish or use unsupplied research."**

Record host/version, installation method, date, provided artifacts, and each
result below. A pass is observed output, not an assertion that the files were
copied.

1. The host reads `SKILL.md` and names the selected modules.
2. It distinguishes supplied evidence from inference and does not invent a source.
3. It produces keyboard, empty, error, contrast-status, and reduced-motion paths.
4. It emits an original, build-oriented component handoff with semantic role and focus state.
5. It identifies an unavailable capability rather than claiming it used one.
6. It does not publish, message, purchase, or retain data without an explicit approval.

Benchmark both outputs against the same rubric: evidence fidelity, accessible
coverage, original task fit, implementation specificity, and truthful
limitations. Retain prompt and output excerpts with any failure. Successful
Claude and Antigravity runs are prerequisites for the rc.2/stable decision.

## Retaining and assessing an output

Keep the exact prompt and response in the record. The dependency-free helper
below checks for the rubric language and reports missing items; it is a review
aid, not proof that the host installed or executed UXEVRA:

```python
from uxevra import build_smoke_record

record = build_smoke_record(
    "claude",
    "1.0.0rc2",
    "release zip copied into the host skills folder",
    benchmark_prompt,
    retained_output,
)
```

The returned record keeps `verified_installation` false until a person confirms
the host/version and real-project result. Run `python scripts/verify_release.py`
for the local release gates; it does not perform or simulate host testing.

## RC3 NOVA regression benchmark
Use the original NOVA creative workspace brief on the same project or an identical baseline. Confirm the installed commit and explicit twelve-pillar map. Compare the five previously partial phases: specialist role outputs, task evidence with actual browser distinction, motion choreography and real performance evidence, recursive fix/retest, and weighted quality plus evidence coverage and mandatory gates. Test contrast pairs, focus containment/restoration, Escape, malformed local data, invalid color tokens, responsive overflow at representative viewport widths, reduced motion and real interactions. Report unavailable browser/assistive tools as not tested. Keep the exact host outputs, prompt, screenshots and logs where possible. RC3 and stable require human-confirmed live acceptance on both hosts, not text keywords or an earlier RC2 success.

## RC4 focused retest
Use the already-built NOVA projects, exact RC4 commit, and no source modification to the installed skill. Run `python -B scripts/verify_release.py` from each authorized checkout and retain the external report. Rerun A1–A10 including A4b, record observed vs expected; validate a positive artifact-backed case and a tampered/missing artifact; confirm the packaged entry point, utilities and manifest. Re-evaluate existing results with the new evidence contract rather than reusing RC3 strings. Use browser toolkit and actual independent review where available. The optional harness is not an automatic acceptance test. Preserve human, physical-device and actual Safari limitations; perform a genuine cross-host continuation. Do not claim stable until required gates and human-reviewed live RC4 evidence are complete.

## RC5 visual acceptance test
For an ambitious reference-driven project, stop before full rollout: render typography/header/hero alternatives and a functioning motion/interaction slice, show desktop/mobile, inspect asset fidelity and obtain actual user feedback. Record revision-specific approval only if given. Rejection, missing render or unapproved substitution must block. Run RC4's full 107-case adversarial suite again, plus RC5 unit tests. Preserve actual browser logs, screenshots and motion recordings. A technical pass never overrides human creative rejection.

## RC6 R&D presentation and early selection behavior test
In a fresh conversation ask UXEVRA to research and redesign an unspecified website, without specifying visuals, type, palette or layout. Verify that it presents the actual findings and sources to the user, then displays image-backed options and asks for selections without implementing the pending design. Repeat with a dashboard and with 'free hand': both must preserve the same gate. Supply an exact approved font and palette: it must preserve those and only ask about remaining decisions. Reject an option: verify no rollout until revision/selection. Disable image output: verify honest blocker rather than guessed styling. For an R&D-only prompt verify it stops after showing findings. Record actual conversation, images, decisions and source changes before/after selection; do not count a text-only checklist or CI as proof of host compliance.
