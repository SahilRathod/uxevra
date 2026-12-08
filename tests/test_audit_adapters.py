import unittest


class AuditScoringTests(unittest.TestCase):
    def test_scores_only_findings_with_observable_evidence(self):
        from uxevra import score_audit

        result = score_audit(
            [
                {"severity": "high", "evidence": "Keyboard focus is absent in supplied capture."},
                {"severity": "high", "evidence": ""},
            ]
        )

        self.assertEqual(result["score"], 3)
        self.assertEqual(result["unscored"], 1)

    def test_rejects_unknown_severity_from_score(self):
        from uxevra import score_audit

        result = score_audit([{"severity": "urgent", "evidence": "A note"}])

        self.assertEqual(result, {"score": 0, "unscored": 1})
