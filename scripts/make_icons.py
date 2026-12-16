"""Deterministic black-and-white family icons (PLAN.md section 6), rendered with Pillow.

color.png   192 x 192, black line art on an opaque white background (RGB)
outline.png  32 x 32, white glyph on a transparent background (white wherever alpha > 0)

Civil reuses its existing hard hat and drafting triangle source artwork (assets/icons/civil/source.png).
Project Delivery reuses the existing crossed hammer and wrench geometry
(assets/icons/project-delivery/legacy_make_icons.py, imported from the AEC project).
The other eight motifs are drawn here from simple geometry on a 1024 px canvas; the drawing code is the
editable source artwork. Stroke widths are recomputed per output size so 32 px glyphs stay legible.

Usage: python scripts/make_icons.py [--sheet]   (writes assets/icons/<family>/ and optionally a contact sheet)
"""
from __future__ import annotations

import argparse
import importlib.util
import math
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ICONS = ROOT / "assets" / "icons"
S = 1024
FAMILIES = ["civil", "structural", "geotechnical", "environmental", "building-systems", "architecture",
            "design-production", "planning-geospatial", "project-delivery", "construction-controls"]
COLOR_PAD, OUTLINE_PAD = 0.15, 0.02
COLOR_STROKE, OUTLINE_STROKE = 4.2, 1.45     # target stroke in output pixels


def _canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    m = Image.new("L", (S, S), 0)
    return m, ImageDraw.Draw(m)


def _outline(mask: Image.Image, w: int) -> Image.Image:
    """Ring of width ~w inside a filled mask."""
    e = mask
    for _ in range(max(1, w // 2)):
        e = e.filter(ImageFilter.MinFilter(5))
    return ImageChops.subtract(mask, e)


def _dilate(mask: Image.Image, w: int) -> Image.Image:
    for _ in range(max(1, w // 2)):
        mask = mask.filter(ImageFilter.MaxFilter(5))
    return mask


def _poly(d: ImageDraw.ImageDraw, pts, w: int, closed: bool = True) -> None:
    pts = list(pts) + ([pts[0], pts[1]] if closed else [])
    d.line(pts, fill=255, width=w, joint="curve")
    for x, y in (pts if not closed else []):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=255)


# ----------------------------------------------------------------- motifs ---
# Each motif takes the stroke width in canvas pixels and returns an L mask (255 = ink).

def structural(w: int) -> Image.Image:
    m, d = _canvas()
    _poly(d, [(190, 210), (834, 210), (834, 340), (575, 340), (575, 684), (834, 684), (834, 814),
              (190, 814), (190, 684), (449, 684), (449, 340), (190, 340)], w)
    return m


def geotechnical(w: int) -> Image.Image:
    m, d = _canvas()
    d.rounded_rectangle([170, 330, 854, 860], radius=40, outline=255, width=w)
    for y in (505, 680):
        d.line([(170, y), (854, y)], fill=255, width=w)
    bx0, bx1 = 452, 572
    d.rectangle([bx0, 150, bx1, 760], fill=0)
    d.rectangle([bx0, 150, bx1, 760], outline=255, width=w)
    d.line([(bx0 - 70, 150), (bx1 + 70, 150)], fill=255, width=w)
    return m


def environmental(w: int) -> Image.Image:
    leaf, dl = _canvas()
    r = 520
    a = Image.new("L", (S, S), 0)
    ImageDraw.Draw(a).ellipse([512 - r + 190, 512 - r + 190 - 190, 512 + r + 190, 512 + r + 190 - 190], fill=255)
    b = Image.new("L", (S, S), 0)
    ImageDraw.Draw(b).ellipse([512 - r - 190, 512 - r - 190 + 190, 512 + r - 190, 512 + r - 190 + 190], fill=255)
    lens = ImageChops.multiply(a, b).rotate(0)
    ring = _outline(lens, w)
    drop, dd = _canvas()
    cx, cy, rr = 512, 590, 120
    dd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=255)
    dd.polygon([(cx - rr * 0.94, cy - rr * 0.34), (cx, cy - 2.55 * rr), (cx + rr * 0.94, cy - rr * 0.34)], fill=255)
    out = ImageChops.lighter(ring, _outline(drop, w))
    stem, ds = _canvas()
    ds.line([(150, 874), (300, 724)], fill=255, width=w)
    return ImageChops.lighter(out, stem)


def building_systems(w: int) -> Image.Image:
    band, d = _canvas()
    cx, cy, ro, ri = 250, 774, 520, 330
    d.pieslice([cx - ro, cy - ro, cx + ro, cy + ro], 270, 360, fill=255)
    d.pieslice([cx - ri, cy - ri, cx + ri, cy + ri], 270, 360, fill=0)
    d.rectangle([cx - 40, cy - ro - 30, cx + 50, cy - ri + 30], fill=255)       # top flange
    d.rectangle([cx + ri - 30, cy - 50, cx + ro + 30, cy + 40], fill=255)       # right flange
    out = _outline(band, w)
    bolt, db = _canvas()
    db.polygon([(330, 600), (430, 430), (390, 430), (450, 300), (330, 470), (380, 470)], fill=255)
    bolt = bolt.resize((S, S))
    big = bolt.transform((S, S), Image.AFFINE, (0.62, 0, 115, 0, 0.62, 270), resample=Image.BICUBIC)
    clear = _dilate(big, w)
    out = ImageChops.subtract(out, clear)
    return ImageChops.lighter(out, ImageChops.lighter(_outline(big, max(1, int(w * 0.85))), big.point(lambda v: 0)))


def architecture(w: int) -> Image.Image:
    m, d = _canvas()
    _poly(d, [(512, 150), (860, 430), (790, 430), (790, 860), (234, 860), (234, 430), (164, 430)], w)
    d.rectangle([447, 640, 577, 860], outline=255, width=w)
    d.line([(234, 430), (790, 430)], fill=255, width=w)
    return m


def design_production(w: int) -> Image.Image:
    m, d = _canvas()
    f = [(200, 360), (620, 360), (620, 780), (200, 780)]
    o = (210, -170)
    b = [(x + o[0], y + o[1]) for x, y in f]
    _poly(d, f, w)
    _poly(d, b, w)
    for p, q in zip(f, b):
        d.line([p, q], fill=255, width=w)
    for x, y in f + b:
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=255)
    return m


def planning_geospatial(w: int) -> Image.Image:
    m, d = _canvas()
    top = [(150, 270), (380, 190), (644, 270), (874, 190)]
    bot = [(150, 834), (380, 754), (644, 834), (874, 754)]
    _poly(d, top + bot[::-1], w)
    d.line([top[1], bot[1]], fill=255, width=w)
    d.line([top[2], bot[2]], fill=255, width=w)
    cx, cy, r = 512, 512, 105
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=255, width=w)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        d.line([(cx + dx * r * 0.45, cy + dy * r * 0.45), (cx + dx * r * 1.55, cy + dy * r * 1.55)], fill=255, width=w)
    return m


def construction_controls(w: int) -> Image.Image:
    m, d = _canvas()
    d.rounded_rectangle([230, 200, 794, 880], radius=50, outline=255, width=w)
    d.rectangle([392, 150, 632, 270], fill=0)
    d.rounded_rectangle([392, 150, 632, 270], radius=30, outline=255, width=w)
    _poly(d, [(355, 560), (470, 680), (680, 430)], int(w * 1.25), closed=False)
    return m


DRAWN = {"structural": structural, "geotechnical": geotechnical, "environmental": environmental,
         "building-systems": building_systems, "architecture": architecture,
         "design-production": design_production, "planning-geospatial": planning_geospatial,
         "construction-controls": construction_controls}


# --------------------------------------------------------------- placement ---

def _place(mask: Image.Image, size: int, pad: float) -> Image.Image:
    box = mask.getbbox()
    mask = mask.crop(box)
    inner = round(size * (1 - 2 * pad))
    w, h = mask.size
    k = inner / max(w, h)
    nw, nh = max(1, round(w * k)), max(1, round(h * k))
    small = mask.resize((nw, nh), Image.LANCZOS)
    out = Image.new("L", (size, size), 0)
    out.paste(small, ((size - nw) // 2, (size - nh) // 2))
    return out


def _drawn(fn, size: int, pad: float, stroke_px: float) -> Image.Image:
    probe = fn(30)
    box = probe.getbbox()
    scale = round(size * (1 - 2 * pad)) / max(box[2] - box[0], box[3] - box[1])
    return _place(fn(max(2, round(stroke_px / scale))), size, pad)


def _civil(size: int, pad: float) -> Image.Image:
    with Image.open(ICONS / "civil" / "source.png") as im:
        mask = ImageOps.invert(im.convert("L"))
    mask = mask.point(lambda v: 0 if v < 40 else (255 if v > 215 else v))
    return _place(mask, size, pad)


def _legacy_pd():
    spec = importlib.util.spec_from_file_location("legacy_pd", ICONS / "project-delivery" / "legacy_make_icons.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def glyph(family: str, size: int, pad: float, stroke_px: float) -> Image.Image:
    if family == "civil":
        return _civil(size, pad)
    if family == "project-delivery":
        return _legacy_pd()._render(size, pad=pad, stroke_px=stroke_px)
    return _drawn(DRAWN[family], size, pad, stroke_px)


def make_icons(family: str, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    g = glyph(family, 192, COLOR_PAD, COLOR_STROKE)
    color = Image.new("L", (192, 192), 255)
    color.paste(0, mask=g)
    color.convert("RGB").save(out_dir / "color.png", "PNG", optimize=False)
    outline = Image.new("RGBA", (32, 32), (255, 255, 255, 0))
    outline.putalpha(glyph(family, 32, OUTLINE_PAD, OUTLINE_STROKE))
    outline.save(out_dir / "outline.png", "PNG", optimize=False)


def contact_sheet(path: Path) -> None:
    """All ten at 192 px, at 32 px on white, and outlines at 32 px (x3 zoom) on black."""
    n = len(FAMILIES)
    sheet = Image.new("RGB", (n * 200, 200 + 48 + 104), (128, 128, 128))
    for i, f in enumerate(FAMILIES):
        c = Image.open(ICONS / f / "color.png").convert("RGB")
        o = Image.open(ICONS / f / "outline.png").convert("RGBA")
        sheet.paste(c, (i * 200 + 4, 4))
        sheet.paste(c.resize((32, 32), Image.LANCZOS), (i * 200 + 84, 208))
        dark = Image.new("RGBA", (96, 96), (0, 0, 0, 255))
        dark.alpha_composite(o.resize((96, 96), Image.NEAREST))
        sheet.paste(dark.convert("RGB"), (i * 200 + 52, 250))
    sheet.save(path)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", action="store_true")
    a = ap.parse_args()
    for f in FAMILIES:
        make_icons(f, ICONS / f)
    if a.sheet:
        contact_sheet(ICONS / "contact-sheet.png")
    print(f"icons written for {len(FAMILIES)} families")
    return 0


if __name__ == "__main__":
    sys.exit(main())
