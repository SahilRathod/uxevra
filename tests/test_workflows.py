import unittest


class HandoffTests(unittest.TestCase):
    def test_selects_least_privileged_available_handoff(self):
        from uxevra import plan_handoff

        result = plan_handoff("Compare two supplied screens", {"filesystem", "subagents"})

        self.assertEqual(result["mode"], "local_review")
        self.assertEqual(result["requires_permission"], False)

    def test_marks_external_write_as_permission_gated(self):
        from uxevra import plan_handoff

        result = plan_handoff("Publish the new design", {"browser", "tool_calling"})

        self.assertEqual(result["mode"], "prepare_external_action")
        self.assertEqual(result["requires_permission"], True)
