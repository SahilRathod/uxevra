import hashlib
import tempfile
import unittest
from pathlib import Path
from uxevra.visual_analysis import analyze_capture, compare_screenshots, compare_reference
from uxevra.benchmark import compare_benchmark

def capture():
    return {"width":390,"height":844,"fontFaces":[{"family":"Example","status":"loaded"}],
            "elements":[{"id":"h","role":"h1","x":12,"y":30,"width":340,"height":45,
                         "textLength":12,"fontFamily":"Example, sans-serif","fontSize":32,
                         "fontWeight":"700","lineHeight":40},
                        {"id":"b","role":"p","x":10,"y":80,"width":400,"height":30,
                         "textLength":90,"fontFamily":"Arial","fontSize":10,"lineHeight":10}]}

class VisualAnalysisTests(unittest.TestCase):
    def test_geometry_and_fonts(self):
        a=analyze_capture(capture())
        self.assertEqual(a["typography"]["small_text_review"],["b"])
        self.assertEqual(a["typography"]["tight_line_height_review"],["b"])
        self.assertEqual(a["layout"]["horizontal_overflow_review"],["b"])
        self.assertEqual(a["typography"]["heading_styles"][0]["size_px"],32)
        self.assertGreater(a["layout"]["content_grid_occupancy"],0)

    def test_invalid_geometry(self):
        c=capture()
        c["elements"][0]["width"]=float("nan")
        with self.assertRaises(ValueError):
            analyze_capture(c)

    def test_duplicate_elements(self):
        c=capture()
        c["elements"].append(c["elements"][0])
        with self.assertRaises(ValueError):
            analyze_capture(c)

    def test_pixel_comparison(self):
        try:
            from PIL import Image, ImageDraw
        except ImportError:
            self.skipTest("Optional Pillow unavailable")
        with tempfile.TemporaryDirectory() as tmp:
            a,b=Path(tmp)/"a.png",Path(tmp)/"b.png"
            image=Image.new("RGB",(120,80),"white")
            ImageDraw.Draw(image).rectangle((0,0,40,79),fill="black")
            image.save(a)
            image.transpose(Image.Transpose.FLIP_LEFT_RIGHT).save(b)
            same=compare_screenshots(a,a)
            different=compare_screenshots(a,b)
            self.assertEqual(same["dhash_distance"],0)
            self.assertEqual(same["luminance_similarity"],1)
            self.assertLess(different["luminance_similarity"],1)
            self.assertGreater(different["dhash_distance"],0)
            self.assertEqual(compare_reference(a,b,capture(),capture())["acceptance"],"not evaluated")

class BenchmarkTests(unittest.TestCase):
    def test_matched_and_unmatched(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows=[]
            for arm in ("no_skill","rc5","rc6"):
                p=Path(tmp)/(arm+".html")
                p.write_text(arm,encoding="utf-8")
                rows.append({"host":"chatgpt","arm":arm,"brief_sha256":"a"*64,
                             "asset_manifest_sha256":"b"*64,"tool_manifest_sha256":"c"*64,
                             "model":"example","budget":"same","artifact":{"path":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}})
            result=compare_benchmark(rows,evidence_root=tmp)
            self.assertTrue(result["hosts"]["chatgpt"]["record_consistent"])
            self.assertFalse(result["required_hosts_present"])
            self.assertEqual(result["live_validation"],"not authenticated")
            rows[1]["budget"]="different"
            self.assertFalse(compare_benchmark(rows,evidence_root=tmp)["hosts"]["chatgpt"]["record_consistent"])

    def test_missing_arms(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=compare_benchmark([{"host":"claude","arm":"rc6"}],evidence_root=tmp)
            self.assertFalse(result["hosts"]["claude"]["record_consistent"])
