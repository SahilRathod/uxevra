import unittest


class CapabilityDetectionTests(unittest.TestCase):
    def test_detects_declared_capabilities_without_assuming_tools(self):
        from uxevra import detect_capabilities

        capabilities = detect_capabilities({"available_tools": ["web_search", "filesystem"]})

        self.assertTrue(capabilities["research"])
        self.assertTrue(capabilities["project_memory"])
        self.assertFalse(capabilities["image_generation"])


class RoutingTests(unittest.TestCase):
    def test_routes_audit_to_quality_with_only_needed_modules(self):
        from uxevra import route_request

        plan = route_request("Audit this checkout flow for accessibility and usability.")

        self.assertEqual(plan["primary_module"], "quality")
        self.assertIn("knowledge", plan["modules"])
        self.assertNotIn("motion", plan["modules"])


class EvidenceGateTests(unittest.TestCase):
    def test_stable_release_requires_all_required_evidence(self):
        from uxevra import evaluate_release

        result = evaluate_release(
            "1.0.0",
            {"structural": True, "utilities": True, "fixtures": True, "packaging": True},
            platform_installation_verified=False,
        )

        self.assertFalse(result["approved"])
        self.assertIn("platform installation", result["blockers"][0])


class AutonomyBoundaryTests(unittest.TestCase):
    def test_external_write_needs_explicit_authorization(self):
        from uxevra import authorize_action

        self.assertEqual(authorize_action("github_push", False)["decision"], "require_approval")
        self.assertEqual(authorize_action("local_analysis", False)["decision"], "allow")


class MemoryTests(unittest.TestCase):
    def test_memory_deduplicates_and_keeps_newest_evidence(self):
        from uxevra import merge_memory

        result = merge_memory(
            [{"key": "persona", "value": "new users", "updated_at": "2026-01-02"}],
            [{"key": "persona", "value": "admins", "updated_at": "2026-01-01"}],
        )

        self.assertEqual(result, [{"key": "persona", "value": "new users", "updated_at": "2026-01-02"}])
