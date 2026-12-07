import unittest


class ResearchEvidenceTests(unittest.TestCase):
    def test_flags_decision_relevant_claim_without_source(self):
        from uxevra import validate_evidence

        findings = validate_evidence(
            [
                {"id": "E-1", "kind": "observation", "claim": "Button is hidden", "source": "screen-1"},
                {"id": "E-2", "kind": "claim", "claim": "Users prefer X", "source": ""},
            ]
        )

        self.assertEqual(findings, ["E-2: source is required for claims"])

    def test_summarizes_evidence_without_promoting_inference_to_fact(self):
        from uxevra import summarize_evidence

        summary = summarize_evidence(
            [
                {"kind": "observation", "claim": "Three users stopped at address entry"},
                {"kind": "inference", "claim": "Autocomplete may reduce friction"},
            ]
        )

        self.assertEqual(summary["observations"], ["Three users stopped at address entry"])
        self.assertEqual(summary["inferences"], ["Autocomplete may reduce friction"])
