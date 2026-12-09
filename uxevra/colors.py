"""Dependency-free subset of CSS colors and WCAG contrast on resolved sRGB."""
import colorsys
import math
import re

NAMED = dict(zip(
    "black silver gray white maroon red purple fuchsia green lime olive yellow navy blue teal aqua orange rebeccapurple grey transparent".split(),
    "#000 #c0c0c0 #808080 #fff #800000 #f00 #800080 #f0f #008000 #0f0 #808000 #ff0 #000080 #00f #008080 #0ff #ffa500 #663399 #808080 #0000".split()))


def _number(value):
    x = float(value)
    if not math.isfinite(x):
        raise ValueError("nonfinite CSS color")
    return x


def _bounded(x, maximum=1):
    if not 0 <= x <= maximum:
        raise ValueError("CSS channel outside supported range")
    return x / maximum


def _alpha(value):
    return _bounded(_number(value[:-1]), 100) if value.endswith("%") else _bounded(_number(value))


def _hue(value):
    for unit, multiplier in (("turn", 360), ("grad", .9), ("rad", 180 / math.pi), ("deg", 1)):
        if value.endswith(unit):
            return (_number(value[:-len(unit)]) * multiplier) % 360
    return _number(value) % 360


def _parse_parts(body):
    if "," in body:
        if "/" in body:
            raise ValueError("mixed CSS separators")
        values = [v.strip() for v in body.split(",")]
        return values[:3], values[3] if len(values) == 4 else None, len(values)
    sides = body.split("/")
    if len(sides) > 2:
        raise ValueError("invalid alpha")
    values = sides[0].split()
    return values, sides[1].strip() if len(sides) == 2 else None, len(values)


def parse_css_color(value):
    """Return RGBA in sRGB. Reject unsupported/dynamic/out-of-gamut inputs."""
    if not isinstance(value, str):
        raise ValueError("CSS color string required")
    value = value.strip().lower()
    value = NAMED.get(value, value)
    if re.fullmatch(r"#[0-9a-f]{3,4}|#[0-9a-f]{6}|#[0-9a-f]{8}", value):
        digits = value[1:]
        if len(digits) in (3, 4):
            digits = "".join(c * 2 for c in digits)
        rgb = tuple(int(digits[i:i+2], 16) / 255 for i in range(0, len(digits), 2))
        return rgb if len(rgb) == 4 else (*rgb, 1.0)
    match = re.fullmatch(r"(rgba?|hsla?|oklch)\(([^()]+)\)", value)
    if not match:
        raise ValueError("unsupported CSS color; supply resolved sRGB or supported literal")
    name, body = match.groups()
    parts, alpha, count = _parse_parts(body)
    if len(parts) != 3 or count not in (3, 4):
        raise ValueError("three color channels required")
    a = _alpha(alpha) if alpha is not None else 1.0
    if name.startswith("rgb"):
        return (*(_bounded(_number(p[:-1]), 100) if p.endswith("%") else _bounded(_number(p), 255) for p in parts), a)
    if name.startswith("hsl"):
        h, s, l = parts
        if not s.endswith("%") or not l.endswith("%"):
            raise ValueError("HSL saturation and lightness require percentages")
        return (*colorsys.hls_to_rgb(_hue(h) / 360, _bounded(_number(l[:-1]), 100), _bounded(_number(s[:-1]), 100)), a)
    l, c, h = parts
    L = _bounded(_number(l[:-1]), 100) if l.endswith("%") else _bounded(_number(l))
    C = _bounded(_number(c[:-1]), 100) * .4 if c.endswith("%") else _number(c)
    if C < 0:
        raise ValueError("negative OKLCH chroma")
    angle = math.radians(_hue(h))
    aa, bb = C * math.cos(angle), C * math.sin(angle)
    lp = (L + .3963377774*aa + .2158037573*bb)**3
    mp = (L - .1055613458*aa - .0638541728*bb)**3
    sp = (L - .0894841775*aa - 1.2914855480*bb)**3
    linear = (4.0767416621*lp - 3.3077115913*mp + .2309699292*sp,
              -1.2684380046*lp + 2.6097574011*mp - .3413193965*sp,
              -.0041960863*lp - .7034186147*mp + 1.7076147010*sp)
    if any(not math.isfinite(v) or v < -1e-6 or v > 1+1e-6 for v in linear):
        raise ValueError("out-of-sRGB OKLCH; obtain browser-resolved gamut-mapped color")
    def encode(v):
        v = min(1, max(0, v))
        return 12.92*v if v <= .0031308 else 1.055*v**(1/2.4)-.055
    return (*map(encode, linear), a)


def _over(fg, bg):
    return tuple(fg[i]*fg[3] + bg[i]*(1-fg[3]) for i in range(3)) + (1.0,)


def contrast_ratio(foreground, background, *, canvas=None):
    fg, bg = parse_css_color(foreground), parse_css_color(background)
    if bg[3] < 1:
        if canvas is None:
            raise ValueError("translucent background requires opaque canvas")
        base = parse_css_color(canvas)
        if base[3] != 1:
            raise ValueError("canvas must be opaque")
        bg = _over(bg, base)
    fg = _over(fg, bg)
    def luminance(rgb):
        linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb[:3]]
        return sum(v*w for v, w in zip(linear, (.2126,.7152,.0722)))
    lo, hi = sorted((luminance(fg), luminance(bg)))
    return (hi+.05)/(lo+.05)


def validate_contrast_pairs(pairs):
    results = []
    for pair in pairs:
        kind = pair.get("kind")
        if kind not in {"normal_text", "large_text", "essential_ui"}:
            raise ValueError("unknown contrast category")
        threshold = 4.5 if kind == "normal_text" else 3.0
        ratio = contrast_ratio(pair["foreground"], pair["background"], canvas=pair.get("canvas"))
        results.append({"id": pair.get("id"), "ratio": round(ratio,4), "threshold": threshold, "passed": ratio >= threshold})
    return results
