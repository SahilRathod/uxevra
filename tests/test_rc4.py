import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from uxevra import (evaluate_quality, validate_task_evidence, validate_motion_plan,
                    route_request, contrast_ratio, evaluate_release)

GATES = ("critical_task","accessibility","security_privacy","data_integrity","regression")


class EvidenceRegression(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def store(self, name, record):
        data = json.dumps(record).encode()
        (self.root/name).write_bytes(data)
        return {"path":name,"sha256":hashlib.sha256(data).hexdigest()}

    def fixture(self, assessor="independent_ai"):
        dim = {"id":"visual","rating":4,"status":"observed","assessor":assessor}
        locator = self.store("dimension.json",{"kind":"dimension",**dim,"rationale":"independent artifact review"})
        dimensions = [{**dim,"weight":100,"evidence":locator}]
        gates, cases = [], []
        for index,key in enumerate(GATES):
            case = {"id":f"T{index}","method":"browser","result":"pass","task":f"Verify {key} in browser",
                    "expected":"Expected outcome observed","observed":"Expected outcome observed"}
            case["evidence"] = self.store(f"task{index}.json",{"kind":"task",**case,"gate_ids":[key]})
            gate = {"id":key,"status":"verified_pass","task_ids":[case["id"]]}
            gates.append({**gate,"evidence":self.store(key+".json",{"kind":"gate",**gate})})
            cases.append(case)
        return dimensions,gates,cases

    def test_A1_fabricated_text_rejected(self):
        result=evaluate_quality([{"id":"visual","weight":1,"rating":4,"status":"verified","evidence":"trust me"}],
          [{"id":k,"status":"verified_pass","evidence":"trust me"} for k in GATES], evidence_root=self.root)
        self.assertIsNone(result["assessed_score"])
        self.assertFalse(result["gates_eligible"])

    def test_A2_missing_and_tampered_files(self):
        d,g,t=self.fixture()
        (self.root/"dimension.json").unlink()
        self.assertEqual(evaluate_quality(d,g,tasks=t,evidence_root=self.root)["coverage"],0)
        d,g,t=self.fixture()
        (self.root/"task0.json").write_text("{}")
        self.assertFalse(evaluate_quality(d,g,tasks=t,evidence_root=self.root)["gates_eligible"])

    def test_A3_dom_cannot_satisfy_focus(self):
        c={"id":"focus-trap","method":"dom","result":"pass","task":"Open dialog","expected":"focus stays","observed":"focus stays"}
        c["evidence"]=self.store("dom.json",{"kind":"task",**c,"gate_ids":["accessibility"]})
        self.assertEqual(validate_task_evidence([c],evidence_root=self.root)["not_tested"],["focus-trap"])

    def test_A4_A4b_reject_placeholder(self):
        fields=("purpose","trigger","start_state","end_state","easing","interrupt","reduced_motion","test")
        for placeholder in ("n/a","none","TODO","-","same","x"):
            self.assertFalse(validate_motion_plan({**dict.fromkeys(fields,"x"),"duration_ms":0,"reduced_motion":placeholder})["complete"])

    def test_A5_failed_task_blocks_gate(self):
        d,g,t=self.fixture()
        t[0]["result"]="fail"
        self.assertFalse(evaluate_quality(d,g,tasks=t,evidence_root=self.root)["gates_eligible"])

    def test_A6_self_weight_and_cap(self):
        d,g,t=self.fixture("self")
        r=evaluate_quality(d,g,tasks=t,evidence_root=self.root)
        self.assertEqual(r["assessor_weight_pct"]["self"],100)
        self.assertEqual(r["assessed_score"],75)

    def test_valid_evidence_and_path_escape(self):
        d,g,t=self.fixture()
        self.assertTrue(evaluate_quality(d,g,tasks=t,evidence_root=self.root)["gates_eligible"])
        d[0]["evidence"]["path"]="../dimension.json"
        self.assertFalse(evaluate_quality(d,g,tasks=t,evidence_root=self.root)["gates_eligible"])

    def test_A7_multi_intent(self):
        modules=route_request("Research competitors, then design the UI, build the token system, add motion and audit accessibility")["modules"]
        self.assertEqual([x for x in modules if x!="knowledge"],["research","creative","engineering","motion","quality"])
        self.assertIn("engineering",route_request("Build a pricing page")["modules"])

    def test_A10_css_color_inputs(self):
        for c in ("black","rgb(0,0,0)","hsl(0 0% 0%)","#000000ff"):
            self.assertAlmostEqual(contrast_ratio(c,"white"),21)
        self.assertGreater(contrast_ratio("oklch(0.2 0 0)","#fff"),10)
        self.assertLess(contrast_ratio("#00000080","#fff"),4.5)
        with self.assertRaises(ValueError): contrast_ratio("white","rgba(0,0,0,.5)")
        self.assertGreater(contrast_ratio("black","rgba(255,255,255,.5)",canvas="white"),20)

    def test_rc4_not_stable_without_host_evidence(self):
        self.assertFalse(evaluate_release("1.0.0rc4",dict.fromkeys(("structural","utilities","fixtures","packaging"),True),False)["approved"])
