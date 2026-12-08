import unittest
from pathlib import Path
from uxevra import (contrast_ratio, validate_contrast_pairs, evaluate_quality,
                    validate_task_evidence, validate_motion_plan, evaluate_release, authorize_action)

class RC3Tests(unittest.TestCase):
    def gates(self):
        return [{"id": key, "status": "verified_pass", "evidence": "fixture: observed test"}
                for key in ("critical_task", "accessibility", "security_privacy", "data_integrity", "regression")]

    def test_contrast(self):
        self.assertAlmostEqual(contrast_ratio("#000", "#fff"), 21)
        self.assertFalse(validate_contrast_pairs([{"id": "danger", "kind": "normal_text",
            "foreground": "#FFFFFF", "background": "#F87171"}])[0]["passed"])
        self.assertTrue(validate_contrast_pairs([{"id": "danger", "kind": "normal_text",
            "foreground": "#0C0D10", "background": "#F87171"}])[0]["passed"])
        with self.assertRaises(ValueError):
            contrast_ratio("#ggg", "#fff")

    def test_unknown_does_not_inflate_coverage(self):
        result = evaluate_quality([
            {"id": "visual", "weight": 40, "rating": 4, "status": "observed", "evidence": "snapshot"},
            {"id": "performance", "weight": 60, "rating": 4, "status": "estimated", "evidence": "guess"}
        ], self.gates())
        self.assertEqual(result["assessed_score"], 100)
        self.assertEqual(result["coverage"], 40)
        self.assertFalse(result["gates_eligible"])

    def test_weighted_assessment_and_critical_gate(self):
        dimensions = [{"id": "ux", "weight": 3, "rating": 3, "status": "verified", "evidence": "task"},
                      {"id": "visual", "weight": 1, "rating": 1, "status": "observed", "evidence": "screen"}]
        result = evaluate_quality(dimensions, self.gates(), [{"id": "focus", "severity": "critical", "status": "fixed"}])
        self.assertEqual(result["assessed_score"], 62.5)
        self.assertFalse(result["gates_eligible"])
        self.assertFalse(evaluate_quality(dimensions, [])["gates_eligible"])
        self.assertTrue(evaluate_quality(dimensions, self.gates())["gates_eligible"])

    def test_no_evidence_is_unknown(self):
        result = evaluate_quality([{"id": "ux", "weight": 1, "rating": None, "status": "not_evaluated"}], [])
        self.assertIsNone(result["assessed_score"])
        self.assertEqual(result["coverage"], 0)

    def test_dom_does_not_prove_browser(self):
        result = validate_task_evidence([{"id": "viewport", "task": "390px layout",
            "expected": "no overflow", "observed": "static layout checked", "method": "dom",
            "required_method": "browser", "result": "pass", "evidence": "test output"}])
        self.assertEqual(result["not_tested"], ["viewport"])
        self.assertFalse(result["complete"])

    def test_motion_plan_does_not_measure_fps(self):
        result = validate_motion_plan({"purpose": "feedback", "trigger": "save", "start_state": "idle",
            "end_state": "saved", "duration_ms": 140, "easing": "ease-out", "interrupt": "cancel",
            "reduced_motion": "text status", "test": "verify in browser"})
        self.assertTrue(result["complete"])
        self.assertFalse(result["performance_verified"])

    def test_rc3_requires_host_evidence(self):
        local = dict.fromkeys(("structural", "utilities", "fixtures", "packaging"), True)
        self.assertFalse(evaluate_release("1.0.0rc3", local, False)["approved"])

    def test_unknown_external_action_is_gated(self):
        self.assertEqual(authorize_action("unknown_action", False)["decision"], "require_approval")
        self.assertEqual(authorize_action("local_test", False)["decision"], "allow")

    def test_pillar_and_agency_assets(self):
        root = Path(__file__).resolve().parents[1]
        for file in ("core/agency.md", "core/intelligence-pillars.md", "templates/quality-assessment.json"):
            self.assertTrue((root / file).is_file())
