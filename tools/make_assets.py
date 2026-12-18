#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif with PIL (deterministic).

Mirrors the real dark premium UI of this agent: glass panels, neon accent,
big numbers and the hero object. Fixed fictional demo values, no randomness.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
KIND = "spectrum"
TITLE = "ARA 1498 · Search for Life Lab"
SUB = "Spectrum fingerprint · biosignature evidence"
ACCENT = (74, 222, 128)
BG = (4, 21, 10)
PANEL = (8, 40, 22)
TEXT = (241, 245, 249)
MUTED = (148, 163, 184)
CARDS = [('EARTH-TWIN DEMO', 'P=0.998'), ('LOG10 ODDS', '+2.68'), ('GASES', '10'), ('PRIOR', '1%')]

def font(size, bold=False):
    names = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]
    for nm in names:
        if Path(nm).exists():
            return ImageFont.truetype(nm, size)
    return ImageFont.load_default()

def hero(d, box, t):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if KIND == "ice":
        r = min(x1 - x0, y1 - y0) // 2 - 10
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(8, 47, 58), outline=ACCENT, width=3)
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(224, 247, 255))
        d.pieslice([cx - r + 14, cy - r + 26, cx + r - 14, cy + r - 6], 0, 180, fill=ACCENT)
        d.pieslice([cx - r // 2, cy + 6, cx + r // 2, cy + r - 12], 0, 180, fill=(14, 116, 144))
        depth = int((r * 1.15) * (0.25 + 0.7 * t))
        d.line([cx, cy - r - 26, cx, cy - r + depth], fill=(248, 250, 252), width=5)
        d.ellipse([cx - 9, cy - r + depth - 9, cx + 9, cy - r + depth + 9], fill=(250, 204, 21))
        for i, lab in enumerate(["ICE", "OCEAN", "ROCK"]):
            d.text((x0 + 14, cy - r + 18 + i * (r // 2)), lab, font=font(17, True), fill=TEXT)
    elif KIND == "spectrum":
        base = y1 - 46
        heights = [70, 120, 210, 95, 260, 150, 80, 185, 110, 230]
        bw = (x1 - x0 - 60) // len(heights)
        for i, h in enumerate(heights):
            bx = x0 + 30 + i * bw
            glow = 0.45 + 0.55 * max(0.0, 1 - abs(i / (len(heights) - 1) - t) * 2.4)
            col = tuple(int(c * glow) for c in ACCENT)
            d.rounded_rectangle([bx, base - h, bx + bw - 12, base], radius=8, fill=col)
        d.line([x0 + 18, base, x1 - 18, base], fill=TEXT, width=4)
        sx = x0 + 30 + int((x1 - x0 - 60) * t)
        d.line([sx, y0 + 16, sx, base], fill=(250, 204, 21), width=4)
        for i, lab in enumerate(["O2", "CH4", "H2O", "CO2", "PH3"]):
            d.text((x0 + 34 + i * bw * 2, base + 12), lab, font=font(18, True), fill=MUTED)
    else:  # ring
        r = min(x1 - x0, y1 - y0) // 2 - 26
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ACCENT, width=3)
        d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], outline=(224, 242, 254), width=2)
        for i in range(99):
            a = 2 * math.pi * i / 99 + t * 0.9
            px, py = cx + r * math.cos(a), cy + r * math.sin(a)
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=ACCENT)
        d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(240, 249, 255))
        d.text((cx - 24, cy - 15), "99", font=font(30, True), fill=(8, 47, 73))

def frame(w, h, t):
    img = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(img)
    for i in range(46):
        x = (i * 173) % w; y = (i * 97) % (h // 2)
        d.ellipse([x, y, x + 3, y + 3], fill=(100, 116, 139))
    d.text((44, 34), TITLE, font=font(40, True), fill=TEXT)
    d.text((46, 88), SUB, font=font(21), fill=MUTED)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        bx = w - 250 + i * 72
        d.rounded_rectangle([bx, 38, bx + 60, 78], radius=20,
                            fill=ACCENT if i == 0 else PANEL, outline=ACCENT, width=2)
        d.text((bx + 15, 47), lab, font=font(20, True), fill=(8, 20, 30) if i == 0 else TEXT)
    d.rounded_rectangle([44, 132, w // 2 + 60, h - 44], radius=26, fill=PANEL, outline=ACCENT, width=2)
    hero(d, (64, 152, w // 2 + 40, h - 64), t)
    cw = (w - (w // 2 + 100) - 44 - 18) // 2
    for i, (lab, val) in enumerate(CARDS):
        cx0 = w // 2 + 100 + (i % 2) * (cw + 18)
        cy0 = 132 + (i // 2) * ((h - 176) // 2 + 9)
        ch = (h - 176) // 2 - 9
        d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], radius=22, fill=PANEL, outline=(51, 65, 85), width=2)
        d.text((cx0 + 22, cy0 + 18), lab, font=font(18, True), fill=MUTED)
        d.text((cx0 + 22, cy0 + 52), val, font=font(44, True), fill=ACCENT)
    return img

def main():
    ASSETS.mkdir(exist_ok=True)
    frame(1200, 675, 0.55).save(ASSETS / "print.png")
    frames = [frame(800, 450, i / 23) for i in range(24)]
    frames[0].save(ASSETS / "demo.gif", save_all=True, append_images=frames[1:],
                   duration=90, loop=0)
    print("assets/print.png assets/demo.gif")

if __name__ == "__main__":
    main()
