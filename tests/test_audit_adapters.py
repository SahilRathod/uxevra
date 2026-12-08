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


class AdapterManifestTests(unittest.TestCase):
    def test_returns_portable_manifest_for_supported_host(self):
        from uxevra import adapter_manifest

        result = adapter_manifest("claude")

        self.assertEqual(result["entrypoint"], "SKILL.md")
        self.assertEqual(result["smoke_test_required"], True)

    def test_rejects_unknown_host_instead_of_guessing_installation(self):
        from uxevra import adapter_manifest

        self.assertEqual(adapter_manifest("unknown"), {"status": "unsupported"})
