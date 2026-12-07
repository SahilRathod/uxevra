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
