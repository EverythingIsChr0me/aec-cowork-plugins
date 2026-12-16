"""Generate the plugin icons with Pillow.

color.png   192x192, black line art on a white background
outline.png  32x32, white glyph on a transparent background (Teams/M365 rule:
             only white and transparent pixels; antialiased edges use white
             with partial alpha)

The glyph is an outline-only crossed claw hammer and open-end wrench, the familiar mark for
architecture, engineering and construction. It is drawn on a 1024 px canvas,
the wrench outline hides the hammer outline where they cross, and the
result is downsampled so it stays readable at 32 px.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

WHITE = (255, 255, 255, 255)
S = 1024  # working canvas
C = S // 2


def _hex(color: str) -> tuple[int, int, int, int]:
    c = color.lstrip("#")
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), 255)


def _wrench() -> Image.Image:
    """Vertical open-end wrench: jaw at the top, box end at the bottom."""
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([C - 66, 260, C + 66, 860], radius=66, fill=255)   # handle
    d.ellipse([C - 150, 70, C + 150, 370], fill=255)                       # jaw head
    d.rectangle([C - 58, 30, C + 58, 215], fill=0)                         # jaw opening
    d.ellipse([C - 58, 157, C + 58, 273], fill=0)                          # rounded throat
    d.ellipse([C - 120, 740, C + 120, 980], fill=255)                      # box end
    d.ellipse([C - 48, 812, C + 48, 908], fill=0)                          # box end hole
    return m


def _hammer() -> Image.Image:
    """Vertical claw hammer: head at the top, striking face to the right."""
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([C - 62, 200, C + 62, 950], radius=62, fill=255)   # handle
    d.rounded_rectangle([C - 70, 120, C + 150, 260], radius=18, fill=255)  # head body
    d.rounded_rectangle([C + 120, 95, C + 215, 285], radius=24, fill=255)  # striking face
    d.polygon([(C - 60, 122), (C - 140, 132), (C - 205, 162), (C - 250, 212),
               (C - 272, 278), (C - 232, 262), (C - 190, 222), (C - 135, 200),
               (C - 60, 215)], fill=255)                                   # curved claw
    return m


def _erode(m: Image.Image, px: int) -> Image.Image:
    for _ in range(px):
        m = m.filter(ImageFilter.MinFilter(3))
    return m


def _dilate(m: Image.Image, px: int) -> Image.Image:
    for _ in range(px):
        m = m.filter(ImageFilter.MaxFilter(3))
    return m


def _tools() -> tuple[Image.Image, Image.Image]:
    hammer = _hammer().rotate(-45, resample=Image.BICUBIC, center=(C, C))
    wrench = _wrench().rotate(45, resample=Image.BICUBIC, center=(C, C))
    return hammer, wrench


def _line_art(stroke: int) -> Image.Image:
    """Outline-only glyph: the wrench sits on top and hides the hammer where they cross."""
    hammer, wrench = _tools()
    w_line = ImageChops.subtract(wrench, _erode(wrench, stroke))
    h_line = ImageChops.subtract(hammer, _erode(hammer, stroke))
    h_line = ImageChops.subtract(h_line, _dilate(wrench, stroke))
    return ImageChops.lighter(h_line, w_line)


def _place(mask: Image.Image, box: tuple[int, int, int, int], size: int, pad: float) -> Image.Image:
    """Crop to the glyph box, scale into the padded square and centre it."""
    mask = mask.crop(box)
    inner = round(size * (1 - 2 * pad))
    w, h = mask.size
    k = inner / max(w, h)
    nw, nh = max(1, round(w * k)), max(1, round(h * k))
    small = mask.resize((nw, nh), Image.LANCZOS)
    out = Image.new("L", (size, size), 0)
    out.paste(small, ((size - nw) // 2, (size - nh) // 2))
    return out


def _render(size: int, pad: float, stroke_px: float) -> Image.Image:
    hammer, wrench = _tools()
    box = ImageChops.lighter(hammer, wrench).getbbox()
    scale = round(size * (1 - 2 * pad)) / max(box[2] - box[0], box[3] - box[1])
    return _place(_line_art(max(1, round(stroke_px / scale))), box, size, pad)


def make_icons(out_dir: Path, accent: str) -> None:
    """Black-and-white line art. `accent` is kept for the manifest only."""
    out_dir.mkdir(parents=True, exist_ok=True)

    glyph = _render(192, pad=0.14, stroke_px=3.5)
    color = Image.new("L", (192, 192), 255)
    color.paste(0, mask=glyph)
    color.convert("RGB").save(out_dir / "color.png", "PNG")

    outline = Image.new("RGBA", (32, 32), (255, 255, 255, 0))
    outline.putalpha(_render(32, pad=0.0, stroke_px=1.0))
    outline.save(out_dir / "outline.png", "PNG")


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "appPackage"
    make_icons(target, sys.argv[2] if len(sys.argv) > 2 else "#1F4E79")
    print(f"icons written to {target}")