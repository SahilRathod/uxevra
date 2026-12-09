import hashlib
import tempfile
import unittest
from pathlib import Path
from uxevra import creative_gate, validate_motion_plan, route_request, evaluate_release
import test_rc4

class CreativeAcceptanceTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
    def fixture(self):
        keys=("typography","navigation","hero","asset_quality","motion","interaction","responsive")
        artifacts=[]
        for key in keys:
            # Synthetic bytes test workflow integrity only, not actual render quality.
            data=("synthetic fixture "+key).encode()
            path=key+".txt"
            (self.root/path).write_bytes(data)
            artifacts.append({"id":key,"kind":key,"revision":"v1","rendered":True,"path":path,"sha256":hashlib.sha256(data).hexdigest()})
        return {"revision":"v1","collaboration":"required","artifacts":artifacts,
                "criteria":{k:{"status":"reviewed_pass","artifact_ids":[k]} for k in keys},"decisions":[]}
    def check(self,review):
        return creative_gate(review,evidence_root=self.root)
    def test_requires_user_decision_and_rejects_revision(self):
        review=self.fixture()
        self.assertFalse(self.check(review)["rollout_eligible"])
        review["decisions"]=[{"revision":"v1","actor":"user","decision":"approved","scope":"creative_prototype",
                              "artifact_digests":{a["id"]:a["sha256"] for a in review["artifacts"]},"feedback":"Approved prototype"}]
        self.assertTrue(self.check(review)["rollout_eligible"])
        review["decisions"].append({"revision":"v1","actor":"user","decision":"rejected"})
        self.assertFalse(self.check(review)["rollout_eligible"])
    def test_missing_render_or_tampered_artifact(self):
        review=self.fixture()
        review["collaboration"]="delegated"
        self.assertTrue(self.check(review)["rollout_eligible"])
        self.assertEqual(self.check(review)["human_creative_acceptance"],"pending")
        (self.root/"hero.txt").write_text("tampered")
        self.assertFalse(self.check(review)["rollout_eligible"])
    def test_motion_bypasses(self):
        base={"purpose":"Reveal product identity","trigger":"scroll","start_state":"Opacity 0","end_state":"Opacity 1",
              "easing":"ease-out","interrupt":"cancel","reduced_motion":"Show final content","test":"Verify reveal in browser","duration_ms":250}
        self.assertTrue(validate_motion_plan(base)["complete"])
        for bad in ("None.","n/a.","TBD!","--","same as above","no change","xx","  ok  "):
            self.assertFalse(validate_motion_plan({**base,"reduced_motion":bad})["complete"],bad)
        self.assertFalse(validate_motion_plan({**base,"duration_ms":10**12})["complete"])
        self.assertFalse(validate_motion_plan({**base,"end_state":"opacity 0"})["complete"])
    def test_routing_bypasses(self):
        for request,module in [("Create a pricing page","engineering"),("Make the checkout faster and smoother","engineering"),
                               ("Ship a landing page with parallax","motion"),("Is this accessible?","quality"),
                               ("Build an animated pricing page","motion"),("Make it interactive","experience")]:
            self.assertIn(module,route_request(request)["modules"],request)
    def test_rc5_requires_hosts(self):
        self.assertFalse(evaluate_release("1.0.0rc5",dict.fromkeys(("structural","utilities","fixtures","packaging"),True),False)["approved"])

class RC5EvidenceRegression(test_rc4.EvidenceRegression):
    def test_contradiction(self):
        from uxevra import evaluate_quality
        d,g,t=self.fixture()
        t[0]["observed"]="The expected result failed"
        t[0]["evidence"]=self.store("contradiction.json",{"kind":"task",**t[0],"gate_ids":[g[0]["id"]]})
        self.assertFalse(evaluate_quality(d,g,tasks=t,evidence_root=self.root)["gates_eligible"])
    def test_normalized_critical_severity(self):
        from uxevra import evaluate_quality
        d,g,t=self.fixture()
        for severity in ("Critical ","blocker","P0","SEV1"):
            self.assertFalse(evaluate_quality(d,g,[{"id":"F1","severity":severity,"status":"open"}],tasks=t,evidence_root=self.root)["gates_eligible"])
    def test_single_task_all_gates(self):
        from uxevra import evaluate_quality
        d,g,t=self.fixture()
        t=t[:1]
        t[0]["evidence"]=self.store("single.json",{"kind":"task",**t[0],"gate_ids":[x["id"] for x in g]})
        for gate in g:
            gate["task_ids"]=[t[0]["id"]]
            gate["evidence"]=self.store(gate["id"]+".json",{"kind":"gate",**gate})
        self.assertFalse(evaluate_quality(d,g,tasks=t,evidence_root=self.root)["gates_eligible"])
