import unittest


class ResearchNormalizationTests(unittest.TestCase):
    def test_normalizes_evidence_without_promoting_an_inference(self):
        from uxevra import normalize_evidence

        result = normalize_evidence(
            [
                {
                    "id": " E-2 ",
                    "kind": "inference",
                    "claim": "  Address autocomplete may reduce friction.  ",
                    "source": "session-notes",
                }
            ]
        )

        self.assertEqual(result["records"][0]["id"], "E-2")
        self.assertEqual(result["records"][0]["kind"], "inference")
        self.assertEqual(result["records"][0]["claim"], "Address autocomplete may reduce friction.")
        self.assertEqual(result["findings"], [])

    def test_reports_duplicate_identifier_and_unsourced_claim(self):
        from uxevra import normalize_evidence

        result = normalize_evidence(
            [
                {"id": "E-1", "kind": "claim", "claim": "People prefer express checkout", "source": ""},
                {"id": "E-1", "kind": "observation", "claim": "The express button exists", "source": "screen"},
            ]
        )

        self.assertEqual(
            result["findings"],
            ["E-1: source is required for claims", "E-1: duplicate evidence identifier"],
        )


class UXReviewTests(unittest.TestCase):
    def test_accepts_review_with_keyboard_and_non_motion_paths(self):
        from uxevra import build_ux_review

        result = build_ux_review(
            {
                "task": "Complete a purchase",
                "keyboard_path": "Tab reaches cart, address, payment, and confirmation in order.",
                "empty_state": "An empty cart explains how to add an item.",
                "error_state": "Invalid card details receive an inline text error.",
                "contrast_status": "measured",
                "reduced_motion": "The confirmation is understandable without animation.",
            }
        )

        self.assertEqual(result["status"], "ready")
        self.assertEqual(result["blockers"], [])

    def test_blocks_review_missing_an_accessible_error_state(self):
        from uxevra import build_ux_review

        result = build_ux_review(
            {
                "task": "Complete a purchase",
                "keyboard_path": "Tab reaches the checkout control.",
                "empty_state": "An empty cart explains how to add an item.",
                "contrast_status": "measured",
                "reduced_motion": "The result is understandable without animation.",
            }
        )

        self.assertEqual(result["status"], "needs_input")
        self.assertEqual(result["blockers"], ["error_state is required"])


