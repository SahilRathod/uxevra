# Browser verification toolkit
First discover available local browser tools. When a DevTools connection fails (e.g. DevToolsActivePort), record the actual error. Try an isolated Playwright browser context using already available binaries; do not alter a personal browser profile, disable sandbox/security or expose remote debugging publicly. No dependency installation or downloads without permission. WebKit is not actual Safari; emulated devices are not physical devices.
 
The optional scripts/browser_audit.mjs provides a read-only baseline for a running local HTTP(S) server and locally installed Playwright. It probes declared paths at 390, 768 and 1440 pixels across available requested engines, captures screenshot, navigation status, overflow, console/page/request failures, and basic document signals. It blocks cross-origin requests and reports them separately; a resulting missing asset is an environmental limitation. It does not verify task completion, accessibility conformance, contrast, actual touch devices, screen readers or motion performance. Extend project-specific suites for these checks.
 
## Task cases
- Focus trap and return: open dialog via keyboard, cycle Tab/Shift+Tab, press Escape, verify focus returns to opener. Assert actual activeElement in browser.
- CRUD/persistence: create, edit, filter, delete and undo as supported; reload and verify state; malformed stored data must recover without corrupting unrelated values.
- Navigation: direct routes, back/forward, reload, unsaved changes and error recovery.
- Responsive: test each key path at 320, 390, 768, 1024, 1440 and 1920 CSS px where practical; record viewport, scroll dimensions, screenshots and content clipping. Zoom and forced colors are separate tests.
- Contrast: sample actual computed foreground/background and composition, document the element and state; gradients/images require appropriate visual measurement.
- Motion: use references/craft/motion-measurement.md. Prefer actual browser observations to DOM mocks.
 
Each result records case ID, expected and observed outcome, method, exact browser/version, viewport/theme/motion preference, artifact location and pass/fail/blocked. Turn relevant raw output into docs/EVIDENCE.md records. Do not classify a skipped browser test as passed.
