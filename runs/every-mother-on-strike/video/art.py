"""Topic art for 'What If Every Mother in India Went on Strike?' (collage). People, court and overlay helpers reused from earlier runs."""
import json
import math
import os
import skia
from krwi.lib import *  # noqa: F401,F403
from krwi.art import *  # noqa: F401,F403

SKIN = ["#8D5A3B", "#A8704A", "#7A4A2E", "#B07D52"]
CLOTH = ["#2F5D8A", "#C0392B", "#2E8B57", "#E07A1F", "#6C3483", "#D4A017", "#3D5A80", "#A33B2B"]
GREY_HAIR = "#D9D4CC"
KRAFT = "#CDB68C"


def rr(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)


def _j(key, t, x, y, amt=3.0):
    dx, dy, a = jit(key, t, amt)
    return x + dx, y + dy, a


def headline(c, s, x, y, size, p, seed=2, rot=-2, color="#F4EFE3", ink=INK):
    f = font("extrabold", size)
    w = text_w(s, f)
    torn_strip(c, x, y, w + size * 1.6, size * 1.9, seed=seed, color=color, rot=rot)
    type_text(c, s, x, y, size, p, color=ink)


def CamC(c, zoom=1.0, cx=W / 2, cy=H / 2, t=0.0):
    """Cam that never shows past the frame edge: the centre is clamped for the current zoom."""
    mx, my = (W / 2) * (1 - 1 / max(zoom, 1.0)), (H / 2) * (1 - 1 / max(zoom, 1.0))
    return Cam(c, zoom, clamp(cx, W / 2 - mx, W / 2 + mx), clamp(cy, H / 2 - my, H / 2 + my), t=t)


# ---------------------------------------------------------------- people
def figure(k, x, y, s, i=0, old=False, child=False, female=False, cloth=None, mono=None):
    """One faceless paper person drawn on k (feet at x, y). mono = a single colour for sepia / silhouettes."""
    if child:
        s = s * 0.62
    skin = ("#8C6E50" if mono else SKIN[i % len(SKIN)])
    cl = (["#4E3B28", "#6A503A", "#5C452F"][i % 3] if mono else (cloth or CLOTH[i % len(CLOTH)]))
    hair = mono or (GREY_HAIR if old else "#1B1030")
    leg = paint(mono or "#2A2A33", stroke=24 * s)
    k.drawLine(x - 13 * s, y - 115 * s, x - 13 * s, y, leg)
    k.drawLine(x + 13 * s, y - 115 * s, x + 13 * s, y, leg)
    if female:
        body = skia.Path(); body.moveTo(x - 44 * s, y - 275 * s); body.lineTo(x + 44 * s, y - 275 * s)
        body.lineTo(x + 74 * s, y - 95 * s); body.lineTo(x - 74 * s, y - 95 * s); body.close()
        k.drawRRect(rr(x - 44 * s, y - 350 * s, x + 44 * s, y - 250 * s, 30 * s), paint(hair))
        k.drawPath(body, paint(cl))
        if not mono:
            halftone(k, body, "#000000", 0.22, step=14)
    else:
        k.drawRRect(rr(x - 46 * s, y - 275 * s, x + 46 * s, y - 108 * s, 28 * s), paint(cl))
        if not mono:
            halftone(k, skia.Path().addRRect(rr(x - 46 * s, y - 275 * s, x + 46 * s, y - 108 * s, 28 * s)), "#000000", 0.22, step=14)
    k.drawCircle(x, y - 314 * s, 38 * s, paint(skin))
    k.drawCircle(x, y - 332 * s, 37 * s, paint(hair))
    k.drawCircle(x, y - 310 * s, 33 * s, paint(skin))
    if old and not mono:
        k.drawCircle(x, y - 352 * s, 17 * s, paint(hair)) if female else None
        # spectacles
        k.drawCircle(x - 13 * s, y - 310 * s, 9 * s, paint("#2A2A33", stroke=3 * s))
        k.drawCircle(x + 13 * s, y - 310 * s, 9 * s, paint("#2A2A33", stroke=3 * s))
    if old:
        k.drawLine(x + 52 * s, y - 180 * s, x + 62 * s, y, paint(mono or "#6B3F1D", stroke=9 * s))   # walking stick


def person(c, x, y, s, t, key="p", **kw):
    x, y, a = _j(key, t, x, y, 2.0)
    cutout(c, lambda k: figure(k, x, y, s, **kw), border=7, shadow=(5, 8))



OUT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "outlines.json")))
SARI, SARI2, STEEL = "#C0392B", "#8E2A20", "#B9BEC4"


def seen(t, when, d=0.35):
    return ease_out(span(t, when - 0.1, when - 0.1 + d))


# ---------------------------------------------------------------- the mother, the newspaper, the board
def board(k, x, y, s, text="ON STRIKE"):
    k.drawRect(skia.Rect(x - 9 * s, y, x + 9 * s, y + 330 * s), paint("#8B6B3A"))
    k.drawRect(skia.Rect(x - 235 * s, y - 95 * s, x + 235 * s, y + 95 * s), paint("#F7F3EA"))
    k.drawRect(skia.Rect(x - 222 * s, y - 82 * s, x + 222 * s, y + 82 * s), paint(RED_INK, stroke=8 * s))
    type_text(k, text, x, y, 72 * s, 1.0, color=RED_INK)


def mother_sofa(c, x, y, s, t, key="ms", lower=0.0, sign=True, text="ON STRIKE", sofa="#3C6E71"):
    """The mother: on the sofa, feet up on a stool, newspaper up. (x, y) = floor under the sofa's middle."""
    x, y, a = _j(key, t, x, y, 1.5)

    def back(k):
        if sign:
            board(k, x + 330 * s, y - 560 * s, s, text)
        k.drawRRect(rr(x - 330 * s, y - 430 * s, x + 330 * s, y - 60 * s, 60 * s), paint(sofa))
        halftone(k, skia.Path().addRRect(rr(x - 330 * s, y - 430 * s, x + 330 * s, y - 60 * s, 60 * s)), "#000000", 0.2)
        k.drawRRect(rr(x - 390 * s, y - 280 * s, x - 270 * s, y - 40 * s, 46 * s), paint("#2F585A"))
        k.drawRRect(rr(x + 270 * s, y - 280 * s, x + 390 * s, y - 40 * s, 46 * s), paint("#2F585A"))
        k.drawRRect(rr(x - 280 * s, y - 210 * s, x + 280 * s, y - 60 * s, 30 * s), paint("#4A8285"))
    cutout(c, back, border=8, shadow=(6, 10))

    def mum(k):
        # legs out to the stool
        k.drawRRect(rr(x - 560 * s, y - 130 * s, x - 420 * s, y - 100 * s, 10 * s), paint("#8B6B3A"))
        k.drawLine(x - 545 * s, y - 100 * s, x - 555 * s, y, paint("#6B3F1D", stroke=14 * s))
        k.drawLine(x - 435 * s, y - 100 * s, x - 425 * s, y, paint("#6B3F1D", stroke=14 * s))
        leg = skia.Path(); leg.moveTo(x - 40 * s, y - 250 * s); leg.lineTo(x - 470 * s, y - 200 * s)
        leg.lineTo(x - 470 * s, y - 132 * s); leg.lineTo(x + 40 * s, y - 130 * s); leg.close()
        k.drawPath(leg, paint(SARI)); halftone(k, leg, "#000000", 0.22, step=14)
        k.drawLine(x - 468 * s, y - 198 * s, x - 468 * s, y - 134 * s, paint("#D4A017", stroke=14 * s))
        k.drawOval(skia.Rect(x - 530 * s, y - 200 * s, x - 462 * s, y - 136 * s), paint(SKIN[1]))
        body = skia.Path(); body.moveTo(x - 70 * s, y - 390 * s); body.lineTo(x + 90 * s, y - 390 * s)
        body.lineTo(x + 120 * s, y - 130 * s); body.lineTo(x - 90 * s, y - 130 * s); body.close()
        k.drawPath(body, paint(SARI)); halftone(k, body, "#000000", 0.22, step=14)
        # head: grey-streaked bun, bindi, glasses
        k.drawCircle(x + 74 * s, y - 520 * s, 40 * s, paint("#5B5660"))
        k.drawCircle(x + 14 * s, y - 478 * s, 76 * s, paint("#3A3540"))
        k.drawCircle(x + 6 * s, y - 456 * s, 64 * s, paint(SKIN[1]))
        k.drawCircle(x + 4 * s, y - 494 * s, 8 * s, paint(RED_INK))
        for sx in (-26, 28):
            k.drawCircle(x + sx * s, y - 462 * s, 20 * s, paint("#2A2A33", stroke=5 * s))
        k.drawLine(x - 6 * s, y - 462 * s, x + 8 * s, y - 462 * s, paint("#2A2A33", stroke=5 * s))
        # newspaper in front
        ny = y - 330 * s + lower * 60 * s
        for sg in (-1, 1):
            p = skia.Path(); p.moveTo(x, ny - 95 * s); p.lineTo(x + sg * 190 * s, ny - 122 * s)
            p.lineTo(x + sg * 190 * s, ny + 118 * s); p.lineTo(x, ny + 140 * s); p.close()
            k.drawPath(p, paint("#EFE9DA" if sg < 0 else "#E3DCCA"))
            for i in range(5):
                yy = ny - 40 * s + i * 34 * s
                k.drawLine(x + sg * 24 * s, yy + 6 * s, x + sg * 168 * s, yy - 14 * s, paint(INK, 0.35, stroke=7 * s))
            k.drawLine(x + sg * 24 * s, ny - 72 * s, x + sg * 168 * s, ny - 92 * s, paint(INK, 0.75, stroke=20 * s))
            k.drawCircle(x + sg * 186 * s, ny + 20 * s, 24 * s, paint(SKIN[1]))
    cutout(c, mum, border=6, shadow=(5, 8))


def bubble(c, text, x, y, size, p, tail=(0, 1), seed=5, color=PAPER, ink=INK):
    """A cut-paper speech bubble. tail = where it points, in pixels from the centre."""
    if p <= 0:
        return
    lines = text.split("|")
    f = font("extrabold", size)
    w = max(text_w(l, f) for l in lines) * 1.12 + size * 1.5
    h = len(lines) * size * 1.25 + size * 0.9
    q = back_out(clamp(p))
    c.save(); c.translate(x, y); c.scale(q, q)

    def d(k):
        tl = skia.Path(); nx, ny = -tail[1], tail[0]
        L = math.hypot(*tail) or 1
        nx, ny = nx / L * 30, ny / L * 30
        tl.moveTo(nx, ny); tl.lineTo(tail[0], tail[1]); tl.lineTo(-nx, -ny); tl.close()
        k.drawPath(tl, paint(color))
        k.drawRRect(rr(-w / 2, -h / 2, w / 2, h / 2, 44), paint(color))
    cutout(c, d, border=5, shadow=(5, 8), border_color="#2A2420")
    for i, l in enumerate(lines):
        type_text(c, l, 0, (i - (len(lines) - 1) / 2) * size * 1.25, size, 1.0, color=ink)
    c.restore()


def wet_man(c, x, y, s, t, key="wet", out=1.0):
    """Leaning out of the bathroom door, dripping, no towel. (x, y) = floor at the door frame's left edge."""
    x0, y0, a = _j(key, t, x, y, 1.5)

    def room(k):
        k.drawRect(skia.Rect(x - 330 * s, y - 820 * s, x + 20 * s, y), paint("#8FC1CC"))
        for i in range(1, 9):
            k.drawLine(x - 330 * s, y - i * 95 * s, x + 20 * s, y - i * 95 * s, paint("#FFFFFF", 0.55, stroke=5 * s))
        for i in range(1, 4):
            k.drawLine(x - 330 * s + i * 90 * s, y - 820 * s, x - 330 * s + i * 90 * s, y, paint("#FFFFFF", 0.55, stroke=5 * s))
        k.drawRect(skia.Rect(x - 350 * s, y - 850 * s, x + 40 * s, y - 815 * s), paint("#6B3F1D"))
        k.drawRect(skia.Rect(x - 350 * s, y - 850 * s, x - 322 * s, y), paint("#6B3F1D"))
        # an empty hook where the towel should be
        k.drawCircle(x - 235 * s, y - 640 * s, 12 * s, paint("#4A4A55")); k.drawLine(x - 235 * s, y - 640 * s, x - 235 * s, y - 600 * s, paint("#4A4A55", stroke=9 * s))
    cutout(c, room, border=6, shadow=(5, 8))

    def man(k):
        mx = x0 - 60 * s + 60 * s * out
        k.save(); k.rotate(9 * out, mx, y0)
        k.drawRRect(rr(mx - 95 * s, y0 - 470 * s, mx + 95 * s, y0 - 40 * s, 60 * s), paint(SKIN[3]))
        halftone(k, skia.Path().addRRect(rr(mx - 95 * s, y0 - 470 * s, mx + 95 * s, y0 - 40 * s, 60 * s)), "#000000", 0.18, step=14)
        k.drawLine(mx + 80 * s, y0 - 420 * s, mx + 170 * s, y0 - 560 * s, paint(SKIN[3], stroke=46 * s))
        k.drawCircle(mx + 172 * s, y0 - 566 * s, 30 * s, paint(SKIN[3]))
        k.drawCircle(mx, y0 - 560 * s, 92 * s, paint(SKIN[3]))
        hair = skia.Path(); hair.addArc(skia.Rect(mx - 98 * s, y0 - 668 * s, mx + 98 * s, y0 - 468 * s), 180, 180); hair.close()
        k.drawPath(hair, paint("#1B1030"))
        for i in range(5):   # wet fringe
            hx = mx - 70 * s + i * 35 * s
            k.drawLine(hx, y0 - 575 * s, hx + 6 * s, y0 - 530 * s, paint("#1B1030", stroke=20 * s))
        for sx in (-34, 34):
            k.drawCircle(mx + sx * s, y0 - 520 * s, 17 * s, paint("#FFFFFF")); k.drawCircle(mx + (sx + 5) * s, y0 - 520 * s, 8 * s, paint("#1B1030"))
        k.drawOval(skia.Rect(mx - 26 * s, y0 - 500 * s, mx + 30 * s, y0 - 462 * s), paint("#5A1F1A"))
        k.restore()
    cutout(c, man, border=6, shadow=(5, 8))

    def door(k):
        p = skia.Path(); p.moveTo(x - 322 * s, y - 815 * s); p.lineTo(x - 150 * s, y - 770 * s); p.lineTo(x - 150 * s, y + 20 * s); p.lineTo(x - 322 * s, y); p.close()
        k.drawPath(p, paint("#A9743F")); halftone(k, p, "#000000", 0.2, step=14)
        k.drawCircle(x - 178 * s, y - 380 * s, 13 * s, paint("#E8C468"))
    cutout(c, door, border=5, shadow=(5, 8))
    for i in range(9):   # drops
        ph = (t * 0.9 + i * 0.37) % 1.0
        dx_ = x + (-90 + i * 32) * s + 40 * s; dy_ = y - 430 * s + ph * 430 * s
        d = skia.Path(); d.moveTo(dx_, dy_ - 22 * s); d.quadTo(dx_ + 18 * s, dy_ + 6 * s, dx_, dy_ + 12 * s); d.quadTo(dx_ - 18 * s, dy_ + 6 * s, dx_, dy_ - 22 * s)
        c.drawPath(d, paint("#2E86AB", 0.9))
    c.drawOval(skia.Rect(x - 60 * s, y - 14 * s, x + 270 * s, y + 26 * s), paint("#5FB3CE", 0.65))


# ---------------------------------------------------------------- kitchen
def cooker(c, x, y, s, t, steam=0.0, key="ck", burnt=0.0):
    x, y, a = _j(key, t, x, y, 1.5 + 5 * steam)

    def d(k):
        k.drawRRect(rr(x - 210 * s, y - 230 * s, x + 210 * s, y, 40 * s), paint(STEEL))
        halftone(k, skia.Path().addRRect(rr(x - 210 * s, y - 230 * s, x + 210 * s, y, 40 * s)), "#000000", 0.25)
        k.drawRRect(rr(x - 232 * s, y - 262 * s, x + 232 * s, y - 214 * s, 18 * s), paint("#8F959C"))
        lid = skia.Path(); lid.addArc(skia.Rect(x - 215 * s, y - 370 * s, x + 215 * s, y - 150 * s), 180, 180); lid.close()
        k.drawPath(lid, paint("#CDD2D7"))
        k.drawRRect(rr(x + 200 * s, y - 254 * s, x + 480 * s, y - 200 * s, 24 * s), paint("#22222A"))
        k.drawRRect(rr(x - 270 * s, y - 180 * s, x - 200 * s, y - 130 * s, 16 * s), paint("#22222A"))
        k.drawRRect(rr(x - 18 * s, y - 420 * s, x + 18 * s, y - 366 * s, 8 * s), paint("#4A4A55"))
        k.drawRRect(rr(x - 34 * s, y - 462 * s, x + 34 * s, y - 414 * s, 12 * s), paint("#22222A"))
        if burnt > 0:
            k.drawRRect(rr(x - 210 * s, y - 120 * s, x + 210 * s, y, 40 * s), paint("#1A1410", 0.75 * burnt))
    cutout(c, d, border=7, shadow=(6, 10))
    if steam > 0:
        for i in range(6):
            ph = (t * 1.6 + i / 6) % 1.0
            c.drawCircle(x + math.sin(i * 2 + t * 5) * 40 * s, y - 470 * s - ph * 300 * s, (26 + 60 * ph) * s, paint("#5A4632" if burnt else "#FFFFFF", 0.7 * steam * (1 - ph)))


def packet(c, x, y, s, t, key="pk", rot=-6):
    x, y, a = _j(key, t, x, y, 2.0)
    c.save(); c.rotate(rot, x, y)

    def d(k):
        k.drawRect(skia.Rect(x - 150 * s, y - 210 * s, x + 150 * s, y + 210 * s), paint("#E8B13A"))
        halftone(k, skia.Path().addRect(skia.Rect(x - 150 * s, y - 210 * s, x + 150 * s, y + 210 * s)), "#7A4A00", 0.25)
        k.drawRect(skia.Rect(x - 120 * s, y - 60 * s, x + 120 * s, y + 170 * s), paint("#FDFCF7"))
    cutout(c, d, border=6, shadow=(6, 10))
    type_text(c, "TOOR DAL", x, y - 135 * s, 50 * s, 1.0, color="#6B1D12")
    for i, l in enumerate(["HOW TO COOK:", "1. ask mummy", "2. -", "3. -"]):
        type_text(c, l, x - 100 * s, y - 25 * s + i * 48 * s, 28 * s, 1.0, color=RED_INK if i == 0 else INK, align="left")
    c.restore()


def roti(c, x, y, r, t, shape="round", key="rt"):
    x, y, a = _j(key, t, x, y, 1.5)
    if shape == "aus":
        p = skia.Path()
        for ring in OUT["AUS"]:
            for i, (lo, la) in enumerate(ring):
                px, py = x + (lo - 134) / 20.5 * r, y - (la + 26.5) / 20.5 * r * 1.12
                (p.moveTo if i == 0 else p.lineTo)(px, py)
            p.close()
    else:
        p = paper_circle(x, y, r, seed=4, amp=0.012)
    cutout(c, lambda k: (k.drawPath(p, paint("#E5C48F")), halftone(k, p, "#8A5A22", 0.25, step=20)), border=4, shadow=(8, 12))
    c.save(); c.clipPath(p, doAntiAlias=True)
    for i in range(16):
        c.drawCircle(x + (rng(i, 3) - 0.5) * 1.7 * r, y + (rng(i, 5) - 0.5) * 1.5 * r, (8 + rng(i, 7) * 22) * r / 230, paint("#7A4A1E", 0.45))
    c.restore()


def sausage(k, x, y, s, rot=0):
    k.save(); k.translate(x, y); k.rotate(rot)
    k.drawRRect(rr(-80 * s, -24 * s, 80 * s, 24 * s, 24 * s), paint("#A8452E"))
    k.drawRRect(rr(-62 * s, -14 * s, 40 * s, -5 * s, 5 * s), paint("#E08A6A", 0.7))
    k.drawCircle(-88 * s, 0, 8 * s, paint("#7A2E1C")); k.drawCircle(88 * s, 0, 8 * s, paint("#7A2E1C"))
    k.restore()


def envelope(c, x, y, s, t, label="ICELAND · 1975", key="env"):
    x, y, a = _j(key, t, x, y, 1.5)

    def d(k):
        k.drawRect(skia.Rect(x - 300 * s, y - 190 * s, x + 300 * s, y + 190 * s), paint("#CDB68C"))
        halftone(k, skia.Path().addRect(skia.Rect(x - 300 * s, y - 190 * s, x + 300 * s, y + 190 * s)), "#000000", 0.15)
        fl = skia.Path(); fl.moveTo(x - 300 * s, y - 190 * s); fl.lineTo(x + 300 * s, y - 190 * s); fl.lineTo(x, y + 20 * s); fl.close()
        k.drawPath(fl, paint("#B89A6A"))
    cutout(c, d, border=6, shadow=(6, 10))
    type_text(c, label, x, y + 105 * s, 48 * s, 1.0, color=RED_INK)
    cutout(c, lambda k: sausage(k, x + 180 * s, y - 180 * s, 1.1 * s, -20), border=5, shadow=(4, 7))


def house(k, x, y, s, lit=False, col="#D9A066"):
    k.drawRect(skia.Rect(x - 40 * s, y - 60 * s, x + 40 * s, y), paint(col))
    r = skia.Path(); r.moveTo(x - 52 * s, y - 58 * s); r.lineTo(x, y - 104 * s); r.lineTo(x + 52 * s, y - 58 * s); r.close()
    k.drawPath(r, paint("#A9442E" if col != "#6F675C" else "#544D44"))
    k.drawRect(skia.Rect(x - 16 * s, y - 44 * s, x + 16 * s, y - 12 * s), paint("#FFD54A" if lit else "#3A3540"))


def outline_map(c, code, x, y, k_, color, t, key):
    x, y, a = _j(key, t, x, y, 1.5)
    ring = max(OUT[code], key=len)
    lo0 = sum(p[0] for p in ring) / len(ring); la0 = sum(p[1] for p in ring) / len(ring)
    f = 1 / math.cos(math.radians(la0))
    p = skia.Path()
    for i, (lo, la) in enumerate(ring):
        (p.moveTo if i == 0 else p.lineTo)(x + (lo - lo0) * k_, y - (la - la0) * k_ * f)
    p.close()
    cutout(c, lambda k: (k.drawPath(p, paint(color)), halftone(k, p, "#000000", 0.2)), border=9, shadow=(8, 12))


def court(c, x, y, s, t, key="crt"):
    """A paper court building: steps, columns, pediment."""
    dx, dy, a = jit(key, t, 1.5)
    x, y = x + dx, y + dy

    def d(k):
        k.drawRect(skia.Rect(x - 300 * s, y - 40 * s, x + 300 * s, y), paint("#E9DFC9"))
        k.drawRect(skia.Rect(x - 270 * s, y - 70 * s, x + 270 * s, y - 40 * s), paint("#DCCFB2"))
        for i in range(6):
            cx = x - 225 * s + i * 90 * s
            k.drawRect(skia.Rect(cx - 22 * s, y - 380 * s, cx + 22 * s, y - 70 * s), paint("#F4EFE3"))
            k.drawLine(cx, y - 370 * s, cx, y - 80 * s, paint("#000000", 0.12, stroke=6 * s))
        k.drawRect(skia.Rect(x - 285 * s, y - 420 * s, x + 285 * s, y - 380 * s), paint("#DCCFB2"))
        p = skia.Path(); p.moveTo(x - 310 * s, y - 420 * s); p.lineTo(x, y - 560 * s); p.lineTo(x + 310 * s, y - 420 * s); p.close()
        k.drawPath(p, paint("#C9B48E"))
        halftone(k, p, "#000000", 0.18)
    cutout(c, d, border=8, shadow=(6, 10))
    type_text(c, "SUPREME COURT", x, y - 455 * s, 34 * s, 1.0)


def hl(text, when, x=W / 2, y=130, size=56, seed=3, rot=-2):
    def f(c, t, t0):
        p = span(t, when, when + 0.6)
        if p > 0:
            dx, dy, a = jit("hl" + text[:6], t)
            headline(c, text, x + dx, y + dy, size, p, seed=seed, rot=rot)
    return f


def numcard(big, sub, when, x=W / 2, y=560, w=700, h=380, rot=3, seed=21, big_size=160):
    def f(c, t, t0):
        q = ease_out(span(t, when - 0.1, when + 0.3))
        if q <= 0:
            return
        dx, dy, a = jit("nc" + big, t)
        c.save(); c.translate(x + dx, y + dy); c.scale(0.6 + 0.4 * q, 0.6 + 0.4 * q)
        index_card(c, 0, 0, w, h, rot=rot, seed=seed)
        type_text(c, big, 0, -30, big_size, 1.0, color=RED_INK)
        type_text(c, sub, 0, h / 2 - 60, 34, span(t, when + 0.2, when + 0.8))
        c.restore()
    return f


def src(text, when=0.0, x=None, y=H - 60):
    """Typed source tag, bottom right, readable on a phone."""
    def f(c, t, t0):
        p = span(t, max(when, t0), max(when, t0) + 0.4)
        if p > 0:
            w = len(text) * 20 + 70
            xx = x if x is not None else W - w / 2 - 30
            torn_strip(c, xx, y, w, 70, seed=77, color="#EFE6D2", rot=0)
            type_text(c, text, xx, y, 34, p)
    return f


def dim(a=0.4):
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, W, H), paint("#000000", a))
    return f


def kr(expr, x=1660, y=1010, s=0.7):
    def f(c, t, t0):
        kr_cutout(c, lambda k: draw_kr(k, x, y, s, expr, t))
    return f


def tag(text, x=300, y=110, size=48, rot=-3, when=0.0):
    """A taped paper tag (clock / label)."""
    def f(c, t, t0):
        p = span(t, max(when, t0), max(when, t0) + 0.3)
        if p > 0:
            dx, dy, a = jit("tag" + text, t)
            index_card(c, x + dx, y + dy, len(text) * size * 0.62 + 80, size * 2.0, rot=rot, seed=9)
            tape(c, x + dx, y + dy - size, 120, 38, rot=-6)
            type_text(c, text, x + dx, y + dy, size, p, color=RED_INK)
    return f


def bgd(c, t, t0, name, start=0.0, a=0.55):
    """Real footage, dimmed, under a collage drawing."""
    clip(name, start=start)(c, t, t0)
    dim(a)(c, t, t0)


def salary_slip(c, x, y, s, t, p=1.0, key="slip"):
    x, y, a = _j(key, t, x, y)

    def d(k):
        k.drawRect(skia.Rect(x - 180 * s, y - 120 * s, x + 180 * s, y + 120 * s), paint("#FBF8F0"))
        type_text(k, "SALARY SLIP", x, y - 80 * s, 34 * s, 1.0)
        for i in range(3):
            k.drawLine(x - 140 * s, y - 20 * s + i * 40 * s, x + 140 * s, y - 20 * s + i * 40 * s, paint(INK, 0.3, stroke=4 * s))
    cutout(c, d, border=6, shadow=(4, 8))
    stamp(c, x + 40 * s, y + 30 * s, "SAME", p, color="teal", rot=-10)




def mum_stand(c, x, y, s, t, key="mumk"):
    """The same mother, standing: sari, grey-streaked bun, bindi, glasses."""
    x, y, a = _j(key, t, x, y, 2.0)

    def d(k):
        figure(k, x, y, s, i=1, female=True, cloth=SARI)
        sk = skia.Path(); sk.moveTo(x - 66 * s, y - 130 * s); sk.lineTo(x + 66 * s, y - 130 * s); sk.lineTo(x + 84 * s, y - 6 * s); sk.lineTo(x - 84 * s, y - 6 * s); sk.close()
        k.drawPath(sk, paint(SARI)); halftone(k, sk, "#000000", 0.22, step=14)
        k.drawLine(x - 82 * s, y - 14 * s, x + 82 * s, y - 14 * s, paint("#D4A017", stroke=12 * s))
        k.drawRRect(rr(x - 46 * s, y - 352 * s, x + 46 * s, y - 274 * s, 30 * s), paint(SARI))
        k.drawCircle(x + 34 * s, y - 356 * s, 22 * s, paint("#5B5660"))
        k.drawCircle(x, y - 330 * s, 40 * s, paint("#3A3540")); k.drawCircle(x - 2 * s, y - 312 * s, 34 * s, paint(SKIN[1]))
        k.drawCircle(x - 2 * s, y - 334 * s, 4.5 * s, paint(RED_INK))
        for sx in (-15, 13):
            k.drawCircle(x + sx * s, y - 314 * s, 10 * s, paint("#2A2A33", stroke=3 * s))
        p = skia.Path(); p.moveTo(x - 44 * s, y - 275 * s); p.lineTo(x - 20 * s, y - 275 * s); p.lineTo(x + 74 * s, y - 110 * s); p.lineTo(x + 74 * s, y - 95 * s); p.lineTo(x + 40 * s, y - 95 * s); p.close()
        k.drawPath(p, paint("#D4A017"))
    cutout(c, d, border=7, shadow=(5, 8))


def sc_india(c, x, y, s, t, key="sci"):
    """The Supreme Court of India: long red-and-cream colonnade, central dome, flag. (x, y) = ground, centre."""
    x, y, a = _j(key, t, x, y, 1.5)

    def d(k):
        k.drawRect(skia.Rect(x - 470 * s, y - 40 * s, x + 470 * s, y), paint("#C9B48E"))
        for sg in (-1, 1):
            k.drawRect(skia.Rect(x + sg * 450 * s if sg < 0 else x + 130 * s, y - 230 * s, x - 130 * s if sg < 0 else x + 450 * s, y - 40 * s), paint("#B5533C"))
            for i in range(6):
                cx = x + sg * (165 + i * 52) * s
                k.drawRect(skia.Rect(cx - 9 * s, y - 215 * s, cx + 9 * s, y - 40 * s), paint("#F4EFE3"))
            k.drawRect(skia.Rect(x + (-465 if sg < 0 else 120) * s, y - 250 * s, x + (-120 if sg < 0 else 465) * s, y - 222 * s), paint("#F4EFE3"))
        k.drawRect(skia.Rect(x - 150 * s, y - 300 * s, x + 150 * s, y - 40 * s), paint("#B5533C"))
        for i in range(5):
            cx = x + (i - 2) * 58 * s
            k.drawRect(skia.Rect(cx - 12 * s, y - 285 * s, cx + 12 * s, y - 40 * s), paint("#F4EFE3"))
        k.drawRect(skia.Rect(x - 165 * s, y - 325 * s, x + 165 * s, y - 295 * s), paint("#F4EFE3"))
        k.drawRect(skia.Rect(x - 105 * s, y - 375 * s, x + 105 * s, y - 322 * s), paint("#E9DFC9"))
        dm = skia.Path(); dm.addArc(skia.Rect(x - 115 * s, y - 490 * s, x + 115 * s, y - 260 * s), 180, 180); dm.close()
        k.drawPath(dm, paint("#E9DFC9")); halftone(k, dm, "#6B4A2A", 0.25)
        k.drawLine(x, y - 490 * s, x, y - 610 * s, paint("#4A4A55", stroke=7 * s))
        for i, col_ in enumerate(["#E07A1F", "#FFFFFF", "#2E8B57"]):
            k.drawRect(skia.Rect(x + 3 * s, y - (610 - i * 18) * s, x + 85 * s, y - (592 - i * 18) * s), paint(col_))
    cutout(c, d, border=7, shadow=(6, 10))
    torn_strip(c, x, y + 55 * s, 560 * s, 78 * s, seed=12); type_text(c, "SUPREME COURT", x, y + 55 * s, 46 * s, 1.0)


def fever_scene(c, t, x, y, s, w=W, h=H):
    """3 AM: a child in bed, the mother beside him with a wet cloth."""
    c.drawRect(skia.Rect(0, 0, w, h), paint("#27304A"))
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, w, h)), "#0E1424", 0.3, step=28)
    c.drawCircle(x + 330 * s, y - 560 * s, 210 * s, paint("#FFD54A", 0.18))
    cutout(c, lambda k: (k.drawRRect(rr(x + 280 * s, y - 640 * s, x + 380 * s, y - 540 * s, 20), paint("#F2CC8F")), k.drawLine(x + 330 * s, y - 540 * s, x + 330 * s, y - 330 * s, paint("#6B3F1D", stroke=12 * s))), border=4)
    mum_stand(c, x + 120 * s, y + 20 * s, 1.75 * s, t, key="fvm")
    dx, dy, _ = jit("fv", t, 1.5)

    def bed(k):
        k.drawRRect(rr(x - 560 * s, y - 330 * s, x - 510 * s, y + 60 * s, 12), paint("#6B3F1D"))
        k.drawRRect(rr(x - 530 * s, y - 130 * s, x + 90 * s, y + 20 * s, 24), paint("#EFE6D2"))
        k.drawRRect(rr(x - 510 * s, y - 200 * s, x - 330 * s, y - 110 * s, 36), paint("#FFFFFF"))
        k.drawCircle(x - 400 * s, y - 190 * s, 62 * s, paint("#1B1030")); k.drawCircle(x - 394 * s, y - 180 * s, 55 * s, paint("#C2714F"))
        k.drawRect(skia.Rect(x - 446 * s, y - 226 * s, x - 342 * s, y - 196 * s), paint("#BFE3EC"))
        k.drawRRect(rr(x - 330 * s, y - 190 * s, x + 80 * s, y - 20 * s, 50), paint("#3D5A80"))
    cutout(c, bed, border=6, shadow=(5, 8))
    cutout(c, lambda k: (k.drawCircle(x - 200 * s, y - 640 * s, 84 * s, paint("#F4EFE3")), k.drawLine(x - 200 * s, y - 640 * s, x - 146 * s, y - 640 * s, paint(INK, stroke=9)), k.drawLine(x - 200 * s, y - 640 * s, x - 200 * s, y - 706 * s, paint(INK, stroke=6))), border=5)
    type_text(c, "3 AM", x - 200 * s, y - 520 * s, 48 * s, 1.0, color="#F4EFE3")
