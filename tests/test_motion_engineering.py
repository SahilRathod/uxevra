import unittest


class MotionSpecificationTests(unittest.TestCase):
    def test_reduced_motion_replaces_animation_with_explicit_status(self):
        from uxevra import build_motion_spec

        result = build_motion_spec("Confirm that payment was accepted", reduced_motion=True)

        self.assertEqual(result["motion"], "none")
        self.assertEqual(result["equivalent"], "Text status: Confirm that payment was accepted")

    def test_standard_motion_still_has_a_non_motion_equivalent(self):
        from uxevra import build_motion_spec

        result = build_motion_spec("Orient people after navigation", reduced_motion=False)

        self.assertEqual(result["motion"], "brief transition")
        self.assertEqual(result["equivalent"], "Text status: Orient people after navigation")


class DesignSystemTests(unittest.TestCase):
    def test_accepts_semantic_tokens_and_components_with_required_states(self):
        from uxevra import validate_design_system

        result = validate_design_system(
            {"color.action.primary": "#0055cc", "space.200": "8px"},
            [{"name": "Button", "semantic_role": "button", "states": ["default", "focus", "disabled"]}],
        )

        self.assertEqual(result["status"], "ready")
        self.assertEqual(result["findings"], [])

    def test_rejects_component_without_focus_state(self):
        from uxevra import validate_design_system

        result = validate_design_system(
            {"color.action.primary": "#0055cc"},
            [{"name": "Button", "semantic_role": "button", "states": ["default"]}],
        )

        self.assertEqual(result["status"], "needs_input")
        self.assertEqual(result["findings"], ["Button: focus state is required"])
