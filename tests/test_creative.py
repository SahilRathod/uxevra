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


