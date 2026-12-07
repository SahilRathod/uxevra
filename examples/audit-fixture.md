# Checkout accessibility audit fixture

**Observation:** The checkout's primary action has no visible keyboard focus
in the supplied fixture.

**Finding:** High severity for keyboard users. The action can be reached but
cannot be reliably located.

**Recommendation:** Provide a persistent focus indicator with verified color
contrast and a non-color cue.

**Verification:** Keyboard-only traversal captures focus at the action and a
contrast measurement is recorded. This fixture does not claim live-product
conformance.
