"""Lift decorative pieces from Judy's 2027 'Wedding Dream' flyers so the packages
section on the site matches her print style: the three brush strokes behind the
tier names and the rose corners. Text on the strokes is removed; the site sets
its own type on top.

Run from the project root:  python -I tools/build_flyer_assets.py
"""
import os
from PIL import Image, ImageFilter, ImageChops, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "2027 Pricing")
OUT = os.path.join(ROOT, "assets", "img", "flyer")
os.makedirs(OUT, exist_ok=True)

CREAM = (244, 236, 224)


def dist_mask(im, lo, hi):
    """Alpha from colour distance to the flyer's cream paper."""
    r, g, b = [ch.point(lambda v, c=c: abs(v - c)) for ch, c in zip(im.split(), CREAM)]
    d = ImageChops.add(ImageChops.add(r, g), b)  # 0..765, clipped to 255
    return d.point(lambda v: 0 if v <= lo else 255 if v >= hi else int((v - lo) * 255 / (hi - lo)))


# ---- Brush strokes (40-guest flyer has the cleanest strokes)
fl = Image.open(os.path.join(SRC, "WhatsApp Image 2026-11-16 at 18.09.05 (2).jpeg")).convert("RGB")
STROKES = {
    "silwer":   ((44, 756, 334, 852), (102, 118, 79)),
    "goud":     ((368, 756, 656, 852), (150, 114, 49)),
    "platinum": ((688, 756, 986, 852), (164, 88, 108)),
}
for name, (box, colour) in STROKES.items():
    crop = fl.crop(box)
    a = dist_mask(crop, 60, 120)
    # The white script lettering reads as "paper" too: close those holes.
    filled = a.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.MinFilter(11))
    # Keep the dry-brush edge texture from the original, but solid inside.
    inner = filled.filter(ImageFilter.MinFilter(9))
    alpha = ImageChops.lighter(ImageChops.multiply(filled, a.point(lambda v: min(255, v * 2))), inner)
    # keep only the main stroke: flood-fill from the centre on a binary copy
    from PIL import ImageDraw
    binm = alpha.point(lambda v: 255 if v > 60 else 0).convert("L")
    seed = (binm.width // 2, binm.height // 2)
    ImageDraw.floodfill(binm, seed, 128)
    comp = binm.point(lambda v: 255 if v == 128 else 0)
    # trim thin tabs (photo-frame edge above, hairline below): drop rows far
    # narrower than the stroke body
    px = comp.load()
    widths = [sum(1 for x in range(comp.width) if px[x, y]) for y in range(comp.height)]
    wmax = max(widths)
    for y, w in enumerate(widths):
        if w < 0.62 * wmax:
            for x in range(comp.width):
                px[x, y] = 0
    comp = comp.filter(ImageFilter.MaxFilter(5))
    alpha = ImageChops.multiply(alpha, comp).filter(ImageFilter.GaussianBlur(0.6))
    bbox = alpha.point(lambda v: 255 if v > 24 else 0).getbbox()
    out = Image.new("RGBA", crop.size, colour + (0,))
    out.putalpha(alpha)
    out = out.crop(bbox)
    out = out.resize((out.width * 2, out.height * 2), Image.LANCZOS)  # crisp on retina
    out.save(os.path.join(OUT, f"brush-{name}.png"), optimize=True)

# ---- Rose corners (60-guest flyer, bottom corners sit on plain paper)
fc = Image.open(os.path.join(SRC, "WhatsApp Image 2026-11-16 at 18.09.05 (3).jpeg")).convert("RGB")
W, H = fc.size
corners = {
    "corner-bl": (0, 1368, 262, H),
    "corner-br": (W - 262, 1368, W, H),
}
for name, box in corners.items():
    crop = fc.crop(box)
    a = dist_mask(crop, 22, 70)
    # drop small specks (stray print marks) that aren't part of the bouquet
    px = a.load()
    w, h = a.size
    seen = bytearray(w * h)
    for sy in range(h):
        for sx in range(w):
            if seen[sy * w + sx] or px[sx, sy] <= 40:
                continue
            stack, comp = [(sx, sy)], []
            seen[sy * w + sx] = 1
            while stack:
                x, y = stack.pop()
                comp.append((x, y))
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx] and px[nx, ny] > 40:
                        seen[ny * w + nx] = 1
                        stack.append((nx, ny))
            if len(comp) < 120:
                for x, y in comp:
                    px[x, y] = 0
    a = a.filter(ImageFilter.GaussianBlur(0.8))
    rgba = crop.convert("RGBA")
    rgba.putalpha(a)
    bbox = a.point(lambda v: 255 if v > 30 else 0).getbbox()
    rgba = rgba.crop(bbox)
    rgba.save(os.path.join(OUT, f"{name}.png"), optimize=True)
    rgba.save(os.path.join(OUT, f"{name}.webp"), "WEBP", quality=86)

print("flyer assets done")
