import copy
import unittest
from uxevra import compare_creative_profiles, check_revision_preservation
from test_rc5 import CreativeAcceptanceTests

def profile(**changes):
    return {**dict(typography="editorial serif", composition="split hero",
                   navigation="horizontal bar", motion="masked reveal",
                   interaction="hotspot inspection", art_direction="luxury watch"), **changes}

class CreativeExecutionTests(unittest.TestCase):
    def test_new_subject_does_not_hide_repetition(self):
        result = compare_creative_profiles(profile(art_direction="space exploration"), [profile()])
        self.assertTrue(result["review_required"])
        self.assertEqual(len(result["comparisons"][0]["repeated_structural"]), 5)

    def test_normalization(self):
        self.assertTrue(compare_creative_profiles(
            profile(typography="EDITORIAL-SERIF", composition="SPLIT HERO"), [profile()])["review_required"])

    def test_preservation_not_penalized(self):
        new = profile(typography="humanist sans", composition="full scene",
                      navigation="flight path", interaction="free orbit")
        self.assertFalse(compare_creative_profiles(new, [profile()], preserve=["motion"])["review_required"])

    def test_approved_change_flagged(self):
        result = check_revision_preservation(profile(), profile(motion="static"), ["motion"])
        self.assertEqual(result["changed_approved_axes"], ["motion"])

    def test_empty_history_not_proof(self):
        self.assertFalse(compare_creative_profiles(profile(), [])["history_available"])

    def test_invalid_profile(self):
        with self.assertRaises(ValueError):
            compare_creative_profiles({}, [profile()])

    def test_invalid_prior(self):
        with self.assertRaises(ValueError):
            compare_creative_profiles(profile(), [None])

    def test_invalid_preserve(self):
        with self.assertRaises(ValueError):
            compare_creative_profiles(profile(), [], preserve=["colour"])

class CreativeGateHardeningTests(CreativeAcceptanceTests):
    def test_malformed_collections(self):
        for field in ("artifacts", "criteria", "decisions"):
            review = self.fixture()
            review["collaboration"] = "delegated"
            review[field] = None
            self.assertFalse(self.check(review)["rollout_eligible"], field)

    def test_invalid_artifact_types(self):
        for bad in (None, "artifact", {"id":"bad","kind":[]}):
            review = self.fixture()
            review["collaboration"] = "delegated"
            review["artifacts"].append(bad)
            self.assertFalse(self.check(review)["rollout_eligible"])

    def test_duplicate_artifact_bytes(self):
        review = self.fixture()
        review["collaboration"] = "delegated"
        first, second = review["artifacts"][:2]
        second["sha256"] = first["sha256"].upper()
        (self.root / second["path"]).write_bytes((self.root / first["path"]).read_bytes())
        self.assertFalse(self.check(review)["rollout_eligible"])

    def test_invalid_decision_record(self):
        review = self.fixture()
        review["collaboration"] = "delegated"
        review["decisions"] = [None]
        self.assertFalse(self.check(review)["rollout_eligible"])
