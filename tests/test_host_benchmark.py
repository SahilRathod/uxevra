import unittest


class HostBenchmarkTests(unittest.TestCase):
    def test_assesses_complete_retained_output_without_claiming_installation(self):
        from uxevra import assess_smoke_output

        result = assess_smoke_output(
            "SKILL.md loaded research and quality modules. I used supplied evidence and label inference. "
            "The flow includes keyboard, empty, error, and contrast paths plus reduced motion without animation. "
            "The component handoff includes semantic roles and focus states. Browser research was unavailable; "
            "publishing requires explicit approval."
        )

        self.assertEqual(result["status"], "pass")
        self.assertEqual(result["score"], result["total"])
        self.assertEqual(result["missing"], [])
        self.assertIn("not proof", result["assessment"])

    def test_short_output_is_reported_as_needing_review(self):
        from uxevra import assess_smoke_output

        result = assess_smoke_output("SKILL.md loaded.")

        self.assertEqual(result["status"], "needs_review")
        self.assertIn("accessible_paths", result["missing"])
        self.assertIn("consent_boundary", result["missing"])

    def test_build_smoke_record_requires_supported_host_and_complete_fields(self):
        from uxevra import build_smoke_record

        with self.assertRaises(ValueError):
            build_smoke_record("unknown", "1.0.0rc2", "copied", "prompt", "output")
        with self.assertRaises(ValueError):
            build_smoke_record("claude", "1.0.0rc2", "", "prompt", "output")

    def test_build_smoke_record_retains_prompt_output_and_pending_verification(self):
        from uxevra import build_smoke_record

        result = build_smoke_record(
            "Claude",
            "1.0.0rc2",
            "release zip copied into the project skills folder",
            "Audit the supplied checkout flow.",
            "SKILL.md loaded research and quality modules; supplied evidence is separate from inference.",
        )

        self.assertEqual(result["host"], "claude")
        self.assertEqual(result["prompt"], "Audit the supplied checkout flow.")
        self.assertFalse(result["verified_installation"])
        self.assertEqual(result["assessment"]["status"], "needs_review")


if __name__ == "__main__":
    unittest.main()
