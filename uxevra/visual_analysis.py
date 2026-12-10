"""Measured visual comparison signals. Optional Pillow; no network or model downloads."""
import math
from pathlib import Path

def compare_screenshots(first, second):
    """Compare local raster files at normalized scale; not an aesthetic rating."""
    from PIL import Image, ImageOps
    def sample(path):
        p = Path(path)
        if p.stat().st_size > 32_000_000:
            raise ValueError("image exceeds size limit")
        with Image.open(p) as im:
            if im.width * im.height > 24_000_000:
                raise ValueError("image exceeds pixel limit")
            im = ImageOps.exif_transpose(im).convert("RGBA")
            dims = im.size
            bg = Image.new("RGBA", dims, "white")
            bg.alpha_composite(im)
            gray = bg.convert("L")
            pixels = list(gray.resize((64,64), Image.Resampling.LANCZOS).getdata())
            small = list(gray.resize((9,8), Image.Resampling.LANCZOS).getdata())
            bits = [small[y*9+x] > small[y*9+x+1] for y in range(8) for x in range(8)]
            edges = [abs(pixels[y*64+x]-pixels[y*64+x+1]) for y in range(64) for x in range(63)]
            return dims, pixels, bits, edges
    a, b = sample(first), sample(second)
    def similarity(x,y):
        return round(1-sum(abs(i-j) for i,j in zip(x,y))/(255*len(x)), 6)
    return {"dimensions":[a[0],b[0]], "same_dimensions":a[0]==b[0],
            "aspect_ratio_delta":round(abs(a[0][0]/a[0][1]-b[0][0]/b[0][1]),6),
            "dhash_distance":sum(i!=j for i,j in zip(a[2],b[2])),
            "luminance_similarity":similarity(a[1],b[1]),
            "horizontal_edge_similarity":similarity(a[3],b[3]),
            "note":"Grayscale, scale-normalized signals only. Compare equivalent viewport/state; high similarity is not proof of repetition or quality."}

def _number(value):
    return isinstance(value,(int,float)) and not isinstance(value,bool) and math.isfinite(value)

def analyze_capture(capture):
    """Summarize browser-measured text styles and geometry; not a WCAG audit."""
    if not isinstance(capture,dict) or not isinstance(capture.get("elements"),list):
        raise ValueError("capture requires elements list")
    width,height = capture.get("width"),capture.get("height")
    if not all(_number(v) and v>0 for v in (width,height)):
        raise ValueError("positive viewport dimensions required")
    elements = capture["elements"]
    if len(elements)>2000:
        raise ValueError("capture exceeds element limit")
    fonts, sizes, aligned, roles, weights = {},{}, {},{},{}
    overflow, narrow, tiny, tight = [],[],[],[]
    seen, occupied, spacing, headings = set(), set(), {}, []
    for e in elements:
        if not isinstance(e,dict):
            raise ValueError("invalid element")
        key = e.get("id")
        if not isinstance(key,str) or not key:
            raise ValueError("element ID required")
        if key in seen:
            raise ValueError("duplicate element ID")
        seen.add(key)
        x,y,w,h = (e.get(k) for k in ("x","y","width","height"))
        if not all(_number(v) for v in (x,y,w,h)) or w<0 or h<0:
            raise ValueError("invalid geometry")
        if not w or not h:
            continue
        role = e.get("role","other")
        if not isinstance(role,str):
            raise ValueError("invalid role")
        roles[role]=roles.get(role,0)+1
        if x < -1 or x+w > width+1:
            overflow.append(key)
        anchor = str(round(x/width*20)/20)
        aligned[anchor]=aligned.get(anchor,0)+1
        # Approximate content occupancy (not pixel-level whitespace).
        if role in {"img","canvas","video","svg","button","input","select"} or e.get("textLength",0):
            for gy in range(max(0,int(y/height*32)), min(32,math.ceil((y+h)/height*32))):
                for gx in range(max(0,int(x/width*32)), min(32,math.ceil((x+w)/width*32))):
                    occupied.add((gx,gy))
        if not e.get("textLength",0):
            continue
        font, size = e.get("fontFamily"),e.get("fontSize")
        if not isinstance(font,str) or not font or not _number(size) or size<=0:
            raise ValueError("invalid text style")
        fonts[font]=fonts.get(font,0)+1
        sizes[str(round(size,1))]=sizes.get(str(round(size,1)),0)+1
        weight=str(e.get("fontWeight","unknown"))
        weights[weight]=weights.get(weight,0)+1
        if size<12:
            tiny.append(key)
        line=e.get("lineHeight")
        if _number(line) and line/size<1.05:
            tight.append(key)
        letter=str(e.get("letterSpacing","normal"))
        spacing[letter]=spacing.get(letter,0)+1
        if role in {"h1","h2","h3","h4","h5","h6"}:
            headings.append({"role":role,"size_px":size,"font":font,"weight":weight})
        if e["textLength"]>80 and w/size<12:
            narrow.append(key)
    return {"typography":{"declared_font_stacks":fonts,"size_histogram_px":sizes,
                          "weights":weights,"letter_spacing_histogram":spacing,"heading_styles":headings,"small_text_review":tiny,
                          "tight_line_height_review":tight,"narrow_text_review":narrow,
                          "font_faces":capture.get("fontFaces",[])},
            "layout":{"role_counts":roles,"left_anchor_histogram":aligned,
                      "horizontal_overflow_review":overflow,"content_grid_occupancy":round(len(occupied)/1024,4),
                      "capture_truncated":bool(capture.get("truncated"))},
            "note":"Computed stacks are not proof of glyph-level font choice. Geometry may include intentional offscreen content. Findings require visual review."}

def compare_reference(candidate, reference, candidate_capture, reference_capture):
    """Pair measured image differences with typography/layout summaries."""
    return {"image":compare_screenshots(candidate,reference),
            "candidate":analyze_capture(candidate_capture),
            "reference":analyze_capture(reference_capture),
            "acceptance":"not evaluated",
            "note":"No aesthetic score. Human or independent visual review must judge hierarchy, fidelity, motion and task fit."}
