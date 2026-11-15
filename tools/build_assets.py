"""Build web assets for Stofpad Skuur from the raw Facebook photos in _source/.

Run from the project root:  python -I tools/build_assets.py
Outputs WebP images, favicons, OG share image and the icon sprite.
"""
import os, re, glob
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_source", "fb")
OUT = os.path.join(ROOT, "assets", "img")
os.makedirs(OUT, exist_ok=True)

# name: (source file, crop box or None, widths)
PHOTOS = {
    "hero-wide":   ("fb03.jpg", (0, 0, 1600, 820), [1600, 1100, 760]),
    "hero-tall":   ("fb19.jpg", None, [900, 620]),
    "couple":      ("fb44.jpg", None, [1100, 700]),
    "barn":        ("fb07.jpg", (0, 0, 1400, 820), [1400, 800]),
    "hall":        ("fb21.jpg", None, [1600, 900]),
    "hall-long":   ("fb04.jpg", None, [1280, 800]),
    "hall-table":  ("fb20.jpg", None, [1200, 700]),
    "hall-chairs": ("fb46.jpg", None, [1200, 700]),
    "arch":        ("fb48.jpg", None, [1200, 700]),
    "arch-path":   ("fb12.jpg", None, [864, 600]),
    "ceremony":    ("fb58.jpg", None, [960]),
    "drape":       ("fb49.jpg", None, [1200, 700]),
    "candles":     ("fb50.jpg", None, [1200, 700]),
    "neon":        ("fb51.jpg", None, [1200, 700]),
    "headtable":   ("fb52.jpg", None, [1200, 700]),
    "cake-drip":   ("fb47.jpg", None, [1200, 700]),
    "cake-mrs":    ("fb05.jpg", None, [960, 640]),
    "cake-naked":  ("fb57.jpg", None, [1200, 700]),
    "treats":      ("fb45.jpg", None, [1200, 700]),
    "baby-arch":   ("fb37.jpg", None, [1600, 900]),
    "baby-sign":   ("fb34.jpg", None, [1200, 700]),
    "baby-cake":   ("fb31.jpg", None, [1200, 700]),
    "golden":      ("fb54.jpg", None, [1062, 700]),
    "blue-candle": ("fb55.jpg", None, [1200, 700]),
    "place":       ("fb22.jpg", None, [1200, 700]),
    "flowers":     ("fb28.jpg", None, [1600, 900]),
    "table-hall":  ("fb10.jpg", None, [1296, 800]),
    "kids-table":  ("fb56.jpg", None, [1200, 700]),
    "lanterns":    ("fb02.jpg", (0, 0, 900, 1500), [900, 600]),
}


def grade(im, hero=False):
    """Gentle, consistent grade: a touch warmer and deeper, never heavy."""
    im = ImageEnhance.Color(im).enhance(0.92)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    if hero:
        im = ImageEnhance.Brightness(im).enhance(0.94)
    return im


sizes = {}
for name, (fn, box, widths) in PHOTOS.items():
    im = Image.open(os.path.join(SRC, fn)).convert("RGB")
    if box:
        im = im.crop(box)
    im = grade(im, hero=name.startswith("hero"))
    sizes[name] = im.size
    for w in widths:
        w = min(w, im.width)
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(
            os.path.join(OUT, f"{name}-{w}.webp"), "WEBP", quality=78, method=6)

with open(os.path.join(OUT, "_sizes.txt"), "w") as f:
    for k, (w, h) in sizes.items():
        f.write(f"{k} {w} {h}\n")

# ---- Logo: circular badge with alpha, for header/footer
logo = Image.open(os.path.join(ROOT, "_source", "logo.jpg")).convert("RGB")
# Mask = gold ring circle + the ribbon banner that sticks out past the ring
big = 4
W, H = logo.size
mask = Image.new("L", (W * big, H * big), 0)
md = ImageDraw.Draw(mask)
cx, cy, r = 515, 482, 424
md.ellipse(((cx - r) * big, (cy - r) * big, (cx + r) * big, (cy + r) * big), fill=255)
rib = [(50, 568), (978, 568), (950, 652), (978, 738), (50, 738), (78, 652)]
md.polygon([(x * big, y * big) for x, y in rib], fill=255)
mask = mask.resize((W, H), Image.LANCZOS)
full = logo.copy(); full.putalpha(mask)
box = (40, 50, 990, 1000)
badge_rgba = full.crop(box)
for s in (480, 240, 120):
    badge_rgba.resize((s, s), Image.LANCZOS).save(os.path.join(OUT, f"logo-{s}.png"), optimize=True)
badge_rgba.resize((240, 240), Image.LANCZOS).save(os.path.join(OUT, "logo-240.webp"), "WEBP", quality=88)

# ---- Favicons: square crop on the charcoal background reads well at small sizes
sq = logo.crop((60, 40, 964, 944))
for s in (16, 32, 48, 96, 180, 192, 512):
    im = sq.resize((s, s), Image.LANCZOS)
    if s == 180:
        im.save(os.path.join(ROOT, "apple-touch-icon.png"), optimize=True)
    elif s in (192, 512):
        im.save(os.path.join(ROOT, f"icon-{s}.png"), optimize=True)
    else:
        im.save(os.path.join(ROOT, f"favicon-{s}.png"), optimize=True)
sq.resize((256, 256), Image.LANCZOS).save(
    os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
# maskable: logo at 80% inside the safe zone
mk = Image.new("RGB", (512, 512), (33, 34, 38))
mk.paste(sq.resize((410, 410), Image.LANCZOS), (51, 51))
mk.save(os.path.join(ROOT, "icon-maskable-512.png"), optimize=True)

# ---- OG / WhatsApp share image 1200x630
bg = Image.open(os.path.join(SRC, "fb03.jpg")).convert("RGB").crop((20, 0, 1580, 819))
bg = bg.resize((1200, 630), Image.LANCZOS)
bg = ImageEnhance.Brightness(bg).enhance(0.62)
bg = ImageEnhance.Color(bg).enhance(0.85)
shade = Image.new("L", (1200, 630), 0)
d = ImageDraw.Draw(shade)
for x in range(1200):
    d.line([(x, 0), (x, 630)], fill=int(190 * max(0, 1 - x / 760)))
dark = Image.new("RGB", (1200, 630), (18, 22, 17))
bg = Image.composite(dark, bg, shade)
b = badge_rgba.resize((460, 460), Image.LANCZOS)
glow = Image.new("RGBA", (1200, 630), (0, 0, 0, 0))
gm = Image.new("L", (1200, 630), 0)
ImageDraw.Draw(gm).ellipse((60, 60, 570, 570), fill=150)
gm = gm.filter(ImageFilter.GaussianBlur(40))
bg.paste((0, 0, 0), (0, 0), gm)
bg.paste(b, (78, 70), b)
bg.save(os.path.join(OUT, "og-share.jpg"), "JPEG", quality=86, optimize=True, progressive=True)

# ---- Icon sprite from Phosphor (light) SVGs
ICONS = os.path.join(ROOT, "assets", "icons")
parts = []
for p in sorted(glob.glob(os.path.join(ICONS, "*.svg"))):
    name = os.path.splitext(os.path.basename(p))[0]
    svg = open(p, encoding="utf-8").read()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    parts.append(f'<symbol id="i-{name}" viewBox="0 0 256 256">{inner}</symbol>')
with open(os.path.join(ROOT, "assets", "icons.svg"), "w", encoding="utf-8") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" fill="currentColor">' + "".join(parts) + "</svg>")

print("done", len(PHOTOS), "photos")
