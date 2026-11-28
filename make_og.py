#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Favor and Flavors Bistro (St. Louis MO).
Warm biscuit gradient field with a honey radial glow under the wordmark line, the
cloche line mark (dome + knob + twin steam curls + honey spark — same motifs as the
on-site SVG) above, a small-caps subline, and steam hairlines along the bottom.
Shop identity only — no builder tokens. Hard fit assertions."""
import os, math
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
BISCUIT = (247, 239, 225)
BISCUIT2 = (240, 224, 200)
INK = (43, 28, 20)
HONEY = (185, 123, 22)
HONEY2 = (143, 92, 14)
HONEY3 = (232, 176, 74)
PEPPER = (168, 68, 44)

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def SANS(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), BISCUIT)
dr = ImageDraw.Draw(img)

# vertical biscuit gradient
for y in range(H):
    t = y / max(1, H - 1)
    r = int(BISCUIT[0] + (BISCUIT2[0] - BISCUIT[0]) * t)
    g = int(BISCUIT[1] + (BISCUIT2[1] - BISCUIT[1]) * t)
    b = int(BISCUIT[2] + (BISCUIT2[2] - BISCUIT[2]) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# honey radial glow centered under the wordmark line
GX, GY, GR = W // 2, 430, 560
for y in range(H):
    dy = y - GY
    if abs(dy) > GR:
        continue
    rowfall = (1 - (dy / GR) ** 2) ** 1.4
    span = int(GR * 1.55 * rowfall)
    xa, xb = max(0, GX - span), min(W, GX + span)
    for x in range(xa, xb):
        dx = (x - GX) / span if span else 1
        f = rowfall * (1 - dx * dx) ** 1.6
        if f <= 0.01:
            continue
        base = img.getpixel((x, y))
        nr = int(max(0, base[0] + (HONEY3[0] - 255) * f * 0.32))
        ng = int(max(0, base[1] + (HONEY3[1] - 255) * f * 0.28))
        nb = int(max(0, base[2] + (HONEY3[2] - 255) * f * 0.30))
        img.putpixel((x, y), (nr, ng, nb))

def catmull_dense(pts, steps=12):
    p = [(float(x), float(y)) for x, y in pts]
    out = []
    for i in range(len(p) - 1):
        p0 = p[i - 1] if i > 0 else p[i]
        p1, p2 = p[i], p[i + 1]
        p3 = p[i + 2] if i + 2 < len(p) else p2
        for j in range(steps + 1):
            t = j / steps
            tt, ttt = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * tt + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * ttt)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * tt + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * ttt)
            out.append((x, y))
    return out

def cloche(cx_unit, cy_base, s):
    """Draw the cloche in the 48-unit mark grid mapped so unit (24, 33) — the
    plate line midpoint — lands at (cx_unit, cy_base); s = px per unit."""
    col = HONEY2
    lw = max(3, int(2.2 * s))
    def m(x, y):
        return (cx_unit + (x - 24) * s, cy_base + (y - 33) * s)
    # dome: arc over bbox units (9,20)-(39,46), upper half only (180->360)
    x0, y0 = m(9, 20); x1, y1 = m(39, 46)
    dr.arc([x0, y0, x1, y1], 180, 360, fill=col, width=lw)
    # plate line
    a = m(4.5, 33); b = m(43.5, 33)
    dr.line([a, b], fill=col, width=lw)
    # knob on the apex
    kx, ky = m(24, 16.6); kr = 2.4 * s
    dr.ellipse([(kx - kr, ky - kr), (kx + kr, ky + kr)], outline=col, width=max(2, int(2 * s)))
    # twin steam curls (same control points as the SVG mark's quadratic chains)
    for pts, c in [
        ([(17.5, 12.2), (14.3, 8.8), (16.9, 5.6), (19.1, 2.8), (16.5, 0)], PEPPER),
        ([(30.5, 12.2), (33.7, 8.8), (31.1, 5.6), (28.9, 2.8), (31.5, 0)], HONEY),
    ]:
        curl = [m(x, y) for x, y in catmull_dense(pts)]
        dr.line(curl, fill=c, width=max(2, int(1.8 * s)), joint="curve")
    # honey spark to the right (4-point star, same coords as the SVG, shifted -2)
    star = [m(x, y) for x, y in [
        (40, 22.5), (41.3, 25.7), (44.5, 27), (41.3, 28.3),
        (40, 31.5), (38.7, 28.3), (35.5, 27), (38.7, 25.7)]]
    star.append(star[0])
    dr.polygon(star, fill=HONEY)

cloche(W // 2, 200, 4.6)

# wordmark — hard fit
WORD = "Favor and Flavors Bistro"
size = 150
while size > 60:
    f = SERIF(size)
    bb = dr.textbbox((0, 0), WORD, font=f)
    tw = bb[2] - bb[0]
    if tw <= W - 160:
        break
    size -= 6
assert tw <= W - 160, f"wordmark {tw}px does not fit"
dr.text(((W - tw) // 2 - bb[0], 320), WORD, font=f, fill=INK)

# subline — hard fit shrink
SUB = "IT\u2019S A FAVORABLE VIBE \u00b7 BREAKFAST \u00b7 BRUNCH \u00b7 DINNER \u00b7 ST. LOUIS, MO"
ss = 34
while ss > 18:
    fs = SANS(ss)
    bb2 = dr.textbbox((0, 0), SUB, font=fs)
    sw = bb2[2] - bb2[0]
    if sw <= W - 200:
        break
    ss -= 2
assert sw <= W - 200, f"subline {sw}px does not fit"
dr.text(((W - sw) // 2 - bb2[0], 320 + (bb[3] - bb[1]) + 44), SUB, font=fs, fill=HONEY2)

# steam hairlines along the bottom (echoes the on-site steam band).
# Period 200px sampled every 8px — no aliasing, two clean distinct strokes.
for base_y, wid, col in [(549, 3, HONEY2), (561, 2, HONEY)]:
    pts = []
    x = 130.0
    while x <= W - 130.0:
        pts.append((x, base_y - 5.5 * math.sin(2 * math.pi * (x - 130.0) / 200.0)))
        x += 8.0
    dr.line(pts, fill=col, width=wid, joint="curve")
# three steam curls rising off the hairlines at center (pepper/honey/pepper)
for cx0, amp, col in [(W // 2 - 42, -1, PEPPER), (W // 2, 1, HONEY2), (W // 2 + 42, -1, PEPPER)]:
    curl = []
    for i in range(25):
        t = i / 24.0
        yy = 520 - 46 * t
        xx = cx0 + amp * 9.0 * math.sin(3.6 * math.pi * t) * (1 - 0.45 * t)
        curl.append((xx, yy))
    dr.line(curl, fill=col, width=3, joint="curve")

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
