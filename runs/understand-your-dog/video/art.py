"""Topic drawings for 'What If You Could Understand Your Dog?' (atlas style: glowing teal line art, warm rim light)."""
import math

import skia

from krwi.lib import *  # noqa: F401,F403
from krwi.lib import text as _text

TEAL, ICE, GOLD, CORAL, CREAM = "teal", "#BFEAF2", "gold", "coral", "cream"
FUR = "#B8743F"          # an Indian street dog's brown
FUR_D = "#8A5229"


def text(c, s, x, y, f, p=1.0, align="center", spacing=0.0, color="cream"):
    if isinstance(p, (int, float)):
        p = paint(color, p)
    _text(c, s, x, y, f, p, align, spacing)


def dim(c, a=0.45):
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", a))


def soft(color, a, blur=18):
    p = paint(color, a)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


# ---------------------------------------------------------------- the dog
def _dog_parts(look_up=0.0):
    """Sitting dog in profile facing right, origin at the paws; returns (body path, head path, head centre)."""
    body = skia.Path()
    body.addOval(skia.Rect(-230, -260, -20, 10))                          # haunch
    chest = skia.Path(); chest.moveTo(-170, -230); chest.cubicTo(-110, -380, 40, -420, 110, -360)
    chest.cubicTo(150, -300, 140, -200, 120, -120); chest.lineTo(-60, -60); chest.close()
    body.addPath(chest)
    body.addRRect(skia.RRect.MakeRectXY(skia.Rect(60, -220, 118, 0), 28, 28))     # front leg
    body.addRRect(skia.RRect.MakeRectXY(skia.Rect(0, -200, 54, 0), 26, 26))       # far front leg
    body.addRRect(skia.RRect.MakeRectXY(skia.Rect(-110, -30, 30, 8), 20, 20))      # back paw
    body.addRRect(skia.RRect.MakeRectXY(skia.Rect(40, -24, 150, 8), 18, 18))       # front paws
    hx, hy = 80, -450 - look_up * 30
    head = skia.Path()
    head.addCircle(hx, hy, 98)
    sn = skia.Path(); sn.addRRect(skia.RRect.MakeRectXY(skia.Rect(hx + 20, hy - 10 - look_up * 30, hx + 200, hy + 64 - look_up * 30), 40, 40))
    m = skia.Matrix(); m.setRotate(-18 * look_up, hx + 20, hy); sn.transform(m)
    head.addPath(sn)
    ear = skia.Path(); ear.moveTo(hx - 70, hy - 50); ear.cubicTo(hx - 90, hy - 140, hx - 60, hy - 200, hx - 30, hy - 210)
    ear.cubicTo(hx - 10, hy - 170, hx + 10, hy - 120, hx + 10, hy - 80); ear.close()
    head.addPath(ear)
    neck = skia.Path(); neck.moveTo(hx - 80, hy + 20); neck.lineTo(hx + 60, hy + 40); neck.lineTo(110, -330); neck.lineTo(-60, -340); neck.close()
    head.addPath(neck)
    return body, head, (hx, hy)


def dog(c, x, y, s, a=1.0, look_up=0.0, fill=FUR, line=None, glow_a=0.0, tail=0.0, t=0.0, flip=False, brow=0.0, muscle=0.0, brow_col=None, patch="#E8B583"):
    """A sitting brown dog (Indian street-dog build). tail: wag amount 0..1; brow: inner-eyebrow lift 0..1."""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    w = math.sin(t * 14) * 30 * tail
    tp = skia.Path(); tp.moveTo(-200, -60)
    tp.cubicTo(-300, -70 + w, -330, -170 + w, -280 + w * 0.6, -240 + w)
    body, head, (hx, hy) = _dog_parts(look_up)
    if glow_a > 0:
        for pth in (body, head):
            c.drawPath(pth, soft(TEAL, glow_a * a, 34))
        c.drawPath(tp, soft(TEAL, glow_a * a, 20))
    c.drawPath(tp, paint(FUR_D, a, stroke=36))
    c.drawPath(body, paint(fill, a))
    c.drawPath(head, paint(fill, a))
    c.drawOval(skia.Rect(-210, -230, -60, -30), paint(FUR_D, 0.45 * a))           # haunch shade
    c.drawOval(skia.Rect(20, -360, 120, -200), paint(patch, 0.55 * a))        # chest patch
    ear = skia.Path(); ear.moveTo(hx - 62, hy - 56); ear.cubicTo(hx - 78, hy - 130, hx - 56, hy - 180, hx - 34, hy - 186)
    ear.cubicTo(hx - 20, hy - 150, hx - 4, hy - 112, hx - 6, hy - 84); ear.close()
    c.drawPath(ear, paint(FUR_D, 0.8 * a))
    ex, ey = hx + 40, hy - 18 - look_up * 8
    c.drawCircle(ex, ey, 17 + 4 * brow, paint("space", a)); c.drawCircle(ex + 5, ey - 6, 6, paint("cream", a))
    bp = skia.Path(); bp.moveTo(ex - 22, ey - 26 - 18 * brow); bp.cubicTo(ex - 6, ey - 42 - 24 * brow, ex + 16, ey - 38 - 8 * brow, ex + 26, ey - 26)
    c.drawPath(bp, paint(brow_col or FUR_D, a, stroke=9))
    if muscle > 0:
        mp = skia.Path(); mp.addOval(skia.Rect(ex - 34, ey - 74 - 20 * brow, ex + 18, ey - 26))
        c.drawPath(mp, soft(TEAL, 0.9 * muscle * a, 14))
        c.drawPath(mp, paint(ICE, 0.95 * muscle * a, stroke=4))
    nx = hx + 196 * math.cos(math.radians(-18 * look_up)); ny = hy + 10 - look_up * 30 + 196 * math.sin(math.radians(-18 * look_up))
    c.drawOval(skia.Rect(nx - 30, ny - 20, nx + 6, ny + 14), paint("space", a))   # nose
    if line:
        c.drawPath(body, paint(line, a, stroke=5)); c.drawPath(head, paint(line, a, stroke=5))
    c.restore()


def bubble(c, x, y, w, h, label, p, color="cream", tail=(-1, 1), size=44, blur=0.0, t=0.0, txt="ink"):
    """Speech bubble. blur 0..1 turns the words into soft dashes."""
    if p <= 0:
        return
    k = back_out(min(1.0, p))
    c.save(); c.translate(x, y); c.scale(k, k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2 - 14, -h / 2 - 14, w / 2 + 14, h / 2 + 14), 54, 54),
                soft(TEAL, 0.55, 26))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 44, 44), paint(color, 0.96))
    tx, ty = tail
    tri = skia.Path(); tri.moveTo(tx * w * 0.22 - 30, ty * h / 2 - ty * 4); tri.lineTo(tx * w * 0.22 + 30, ty * h / 2 - ty * 4)
    tri.lineTo(tx * w * 0.36, ty * (h / 2 + 60)); tri.close()
    c.drawPath(tri, paint(color, 0.96))
    if blur <= 0:
        text(c, label, 0, size * 0.36, font("extrabold", size), 1.0, color=txt)
    else:
        n = 6
        for i in range(n):
            ww = 30 + 60 * rng(i + 3)
            xx = -w / 2 + 50 + i * (w - 100) / n
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(xx, -9, xx + ww, 9), 9, 9),
                        paint("ink", 0.35 + 0.3 * math.sin(t * 3 + i)))
    c.restore()


def person(c, x, y, s, color="#3B2C5C", a=1.0, rim=GOLD, hair="#1B1030", skin="#C98B5E", arm=0.0, slump=0.0):
    """Standing person, feet at (x, y), ~600 units tall: face, hair, kurta-like top, rim light. slump 0..1 = tired."""
    if a <= 0 or s <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    hy = -540 + 30 * slump
    body = skia.Path(); body.moveTo(-100, -455 + 20 * slump); body.cubicTo(-125, -300, -115, -200, -88, -10)
    body.lineTo(88, -10); body.cubicTo(115, -200, 125, -300, 100, -455 + 20 * slump)
    body.cubicTo(40, -480 + 20 * slump, -40, -480 + 20 * slump, -100, -455 + 20 * slump); body.close()
    c.drawPath(body, soft(rim, 0.35 * a, 16))
    c.drawPath(body, paint(color, a))
    c.drawPath(body, paint(rim, 0.5 * a, stroke=4))
    for sx in (-1, 1):                                              # arms
        ap = skia.Path(); ap.moveTo(sx * 98, -430 + 20 * slump)
        ap.cubicTo(sx * 130, -330, sx * (125 - 40 * arm), -250 - 120 * arm * (sx > 0), sx * (110 - 30 * arm), -200 - 140 * arm * (sx > 0))
        c.drawPath(ap, paint(color, a, stroke=46))
        c.drawCircle(sx * (110 - 30 * arm), -200 - 140 * arm * (sx > 0), 24, paint(skin, a))
    c.drawRect(skia.Rect(-80, -14, -10, 0), paint("ink", a)); c.drawRect(skia.Rect(10, -14, 80, 0), paint("ink", a))
    c.drawCircle(0, hy, 66, soft(rim, 0.4 * a, 12))
    c.drawCircle(0, hy, 62, paint(skin, a))
    hp = skia.Path(); hp.addArc(skia.Rect(-66, hy - 72, 66, hy + 50), 180, 180); c.drawPath(hp, paint(hair, a))
    c.drawCircle(-22, hy + 4, 6, paint("ink", a)); c.drawCircle(22, hy + 4, 6, paint("ink", a))
    m = skia.Path(); m.moveTo(-20, hy + 32 + 6 * slump); m.quadTo(0, hy + 42 - 16 * slump, 20, hy + 32 + 6 * slump)
    c.drawPath(m, paint("ink", a, stroke=4))
    c.restore()


SKY = {  # hour -> (top, middle, bottom)
    7: ("#2B4C7E", "#E9A15C", "#F6D59A"), 8: ("#3D6FA8", "#9CC3E0", "#F4E2B8"), 13: ("#2F7FC1", "#8EC8EA", "#DDEFF7"),
    17: ("#3A2F6B", "#D9734B", "#F2B44C"), 20: ("#0A0716", "#2A1450", "#4E1C5E"), 23: ("#05030C", "#0F0A24", "#1A1036"),
}


def sky(c, hour):
    top, mid, bot = SKY.get(hour, SKY[20])
    lin(c, 0, 0, 0, H, [top, mid, bot], [0.0, 0.62, 1.0])


def skyline(c, hour, t=0.0, base=880):
    """Rooftops of an Indian city block: water tanks, a dish, a few lit windows after dark."""
    dark = hour >= 17 or hour <= 6
    col_b = "#1A1230" if dark else "#3A3550"
    xs = [0, 140, 300, 430, 610, 760, 900, 1080, 1230, 1400, 1540, 1720, 1920]
    for i in range(len(xs) - 1):
        h = 180 + 160 * rng(i + 2)
        c.drawRect(skia.Rect(xs[i], base - h, xs[i + 1] - 8, H), paint(col_b, 0.96))
        if rng(i + 40) > 0.4:                                       # water tank
            tx = xs[i] + 30
            c.drawRect(skia.Rect(tx, base - h - 60, tx + 70, base - h), paint("#0E0A1E" if dark else "#2A2540", 1.0))
        for k in range(6):
            wx = xs[i] + 18 + (k % 3) * 40; wy = base - h + 40 + (k // 3) * 60
            lit = dark and rng(i * 9 + k) > 0.45
            c.drawRect(skia.Rect(wx, wy, wx + 22, wy + 30), paint("amber" if lit else "#000000", 0.85 if lit else 0.18))


def daycard(value, name, hour):
    """Chapter card as a day-arc scene: the sky of that hour, the sun or moon on its arc, rooftops, the time big."""
    def f(c, t, t0):
        p = span(t, t0, t0 + 1.4)
        sky(c, hour)
        q = (hour - 6) / 18.0
        ang = math.pi * (1 - q)
        sx, sy = W / 2 + math.cos(ang) * 760, 820 - math.sin(ang) * 560
        if hour < 19:
            glow(c, sx, sy, 160, "gold", 0.7); c.drawCircle(sx, sy, 60, paint("#FFF3C4", 1.0))
        else:
            c.drawCircle(sx, sy, 54, paint("#F4F1E8", 0.95)); c.drawCircle(sx + 22, sy - 12, 50, paint(SKY[hour if hour in SKY else 20][0], 1.0))
        skyline(c, hour, t)
        person(c, 1380, 1000, 0.32, rim="gold")
        dog(c, 1480, 1000, 0.18)
        k = ease_out(span(p, 0.05, 0.5))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - 330, 360, W / 2 + 330, 640), 36, 36), paint("space", 0.55 * k))
        big_text(c, value, W / 2, 520, 150, k, "gold")
        big_text(c, name, W / 2, 610, 50, span(p, 0.35, 0.8), "cream")
    f.kind = "card"
    f.__name__ = "card"
    return f


def wolf_head(c, x, y, s, a=1.0, dark_spot=True):
    """Grey wolf head in profile facing right (for the eyebrow comparison)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path()
    p.moveTo(-160, 120); p.cubicTo(-190, 20, -170, -90, -110, -140)
    p.lineTo(-120, -260); p.lineTo(-40, -170)
    p.cubicTo(20, -180, 80, -150, 130, -110)
    p.cubicTo(200, -80, 260, -60, 280, -40)
    p.cubicTo(290, -20, 270, 0, 240, 5)
    p.cubicTo(160, 20, 80, 50, 40, 120); p.close()
    c.drawPath(p, paint("#8C8C94", a))
    c.drawPath(p, paint("#D9DCE4", 0.6 * a, stroke=4))
    c.drawCircle(40, -100, 12, paint("#F2B44C", a)); c.drawCircle(42, -100, 5, paint("space", a))
    c.drawCircle(270, -35, 14, paint("space", a))
    c.restore()


def dog_head(c, x, y, s, a=1.0, lift=0.0, muscle=0.0, t=0.0):
    """Big dog head in profile facing right; `lift` raises the inner brow, `muscle` lights the LAOM muscle."""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path()
    p.moveTo(-170, 140); p.cubicTo(-200, 30, -180, -90, -110, -150)
    p.lineTo(-150, -300); p.lineTo(-30, -190)
    p.cubicTo(30, -200, 90, -170, 140, -110)
    p.cubicTo(210, -80, 250, -60, 262, -40)
    p.cubicTo(272, -18, 250, 5, 222, 8)
    p.cubicTo(150, 25, 80, 60, 40, 140); p.close()
    c.drawPath(p, paint(FUR, a))
    c.drawPath(p, paint("#F2C48D", 0.5 * a, stroke=4))
    ey = -95
    # eye, bigger when the brow lifts
    r = 14 + 5 * lift
    c.drawCircle(40, ey, r, paint("space", a)); c.drawCircle(44, ey - 4, r * 0.35, paint("cream", a))
    # inner brow (the 'puppy eyes' arch)
    bp = skia.Path(); bp.moveTo(10, ey - 32 - 30 * lift); bp.cubicTo(30, ey - 52 - 34 * lift, 60, ey - 50 - 10 * lift, 80, ey - 34)
    c.drawPath(bp, paint(FUR_D, a, stroke=10))
    if muscle > 0:
        mp = skia.Path(); mp.addOval(skia.Rect(-10, ey - 80 - 20 * lift, 40, ey - 30))
        c.drawPath(mp, soft(TEAL, 0.8 * muscle * a, 16))
        c.drawPath(mp, paint(ICE, 0.9 * muscle * a, stroke=4))
    c.drawCircle(256, -30, 16, paint("space", a))
    c.restore()


def dog_top(c, x, y, s, swing, a=1.0, t=0.0, color=FUR):
    """Dog seen from above, head up; swing -1 (tail to the dog's left) .. +1 (to its right)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect(-70, -160, 70, 160), paint(color, a))
    c.drawCircle(0, -200, 62, paint(color, a))
    for sx in (-1, 1):
        e = skia.Path(); e.moveTo(sx * 30, -240); e.lineTo(sx * 70, -280); e.lineTo(sx * 60, -200); e.close()
        c.drawPath(e, paint(FUR_D, a))
    c.drawOval(skia.Rect(-24, -290, 24, -240), paint(FUR_D, a))
    wob = math.sin(t * 12) * 0.25
    ang = (swing * 0.6 + wob) * 50          # dog's right = screen right when seen from above, head up
    c.save(); c.translate(0, 150); c.rotate(ang)
    tp = skia.Path(); tp.moveTo(0, 0); tp.cubicTo(0, 60, 10, 120, 0, 180)
    c.drawPath(tp, paint(color, a, stroke=30))
    c.restore()
    c.restore()


def wag_arc(c, x, y, r, side, p, color):
    """The arc a tail sweeps, drawn heavier on one side (side -1 left, +1 right)."""
    if p <= 0:
        return
    rect = skia.Rect(x - r, y - r, x + r, y + r)
    start = 90 - 10 if side > 0 else 90 + 10
    sweep = -70 * p if side > 0 else 70 * p
    pa = skia.Path(); pa.addArc(rect, start, sweep)
    c.drawPath(pa, soft(color, 0.6, 14)); c.drawPath(pa, paint(color, 1.0, stroke=14))


# ---------------------------------------------------------------- sound, scent, objects
def wave(c, x0, y, w, h, t, a=1.0, color=ICE, seed=1, burst=1.0):
    n = 90
    for i in range(n):
        x = x0 + i * w / n
        env = math.exp(-((i / n - 0.5) ** 2) / 0.05) * burst + 0.08
        v = (0.3 + 0.7 * rng(i + seed + int(t * 12) * 13)) * h * env
        c.drawLine(x, y - v, x, y + v, paint(color, a, stroke=w / n * 0.55))


def scent(c, cx, cy, t, a=1.0, n=9, r=420, color=TEAL):
    """Drifting scent trails around a point."""
    for i in range(n):
        ang = i / n * math.tau + t * 0.15
        p = skia.Path()
        for k in range(30):
            q = k / 29
            rr = 80 + r * q
            aa = ang + math.sin(t * 0.8 + i + q * 4) * 0.35
            x, y = cx + math.cos(aa) * rr, cy + math.sin(aa) * rr * 0.7
            p.moveTo(x, y) if k == 0 else p.lineTo(x, y)
        c.drawPath(p, soft(color, 0.35 * a, 6) if False else paint(color, 0.35 * a, stroke=10))
        c.drawPath(p, paint(ICE, 0.55 * a, stroke=3))


def dashed_ring(c, cx, cy, rx, ry, t, a=1.0, color=TEAL):
    p = skia.Path(); p.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry))
    pt = paint(color, a, stroke=6)
    pt.setPathEffect(skia.DashPathEffect.Make([28, 22], t * 40))
    c.drawPath(p, paint(color, 0.08 * a)); c.drawPath(p, pt)


def word_card(c, x, y, label, p, color="cream", size=46, rot=0.0):
    if p <= 0:
        return
    k = back_out(min(1.0, p))
    f = font("extrabold", size); w = text_w(label, f) + 70
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -size, w / 2, size * 0.7), 20, 20), paint("deep", 0.92))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -size, w / 2, size * 0.7), 20, 20), paint(TEAL, 1.0, stroke=4))
    text(c, label, 0, size * 0.18, f, 1.0, color=color)
    c.restore()


def floor_button(c, x, y, label, pressed=0.0, a=1.0, color="amber"):
    c.save(); c.translate(x, y)
    c.drawOval(skia.Rect(-130, -40, 130, 60), paint("space", 0.5 * a))
    dy = 18 * pressed
    c.drawOval(skia.Rect(-120, -60 + dy, 120, 40 + dy), paint(color, a))
    c.drawOval(skia.Rect(-120, -60 + dy, 120, 40 + dy), paint("cream", 0.6 * a, stroke=4))
    text(c, label, 0, -0 + dy, font("extrabold", 40), a, color="ink")
    if pressed > 0.3:
        for i in range(3):
            r = 140 + i * 40 + 60 * pressed
            c.drawOval(skia.Rect(-r, -r * 0.4 - 10, r, r * 0.4 - 10), paint(ICE, 0.3 * (1 - i / 3) * a, stroke=3))
    c.restore()


def hand(c, x, y, s, a=1.0, color="#C98B5E"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-60, -40, 60, 80), 40, 40), paint(color, a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-22, -150, 22, -20), 22, 22), paint(color, a))
    c.drawRect(skia.Rect(-60, 70, 60, 260), paint("#3B2C5C", a))
    c.restore()


def jar(c, x, y, label, hl=0.0, a=1.0):
    c.save(); c.translate(x, y)
    if hl > 0:
        c.drawCircle(0, -20, 150, soft(GOLD, 0.6 * hl * a, 30))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-80, -120, 80, 100), 30, 30), paint(ICE, 0.25 * a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-80, -120, 80, 100), 30, 30), paint(ICE, 0.9 * a, stroke=5))
    c.drawRect(skia.Rect(-60, -150, 60, -120), paint("sand", a))
    text(c, label, 0, 170, font("bold", 34), a, color="gold" if hl > 0.5 else "cream")
    c.restore()


def trophy(c, x, y, s, a=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, -160, 260, soft(GOLD, 0.35 * a, 60))
    cup = skia.Path(); cup.moveTo(-150, -320); cup.lineTo(150, -320); cup.cubicTo(150, -150, 80, -90, 0, -80)
    cup.cubicTo(-80, -90, -150, -150, -150, -320); cup.close()
    c.drawPath(cup, paint("amber", a)); c.drawPath(cup, paint(GOLD, a, stroke=6))
    for sx in (-1, 1):
        h = skia.Path(); h.addArc(skia.Rect(sx * 150 - 60, -300, sx * 150 + 60, -180), -90 if sx > 0 else 90, 180)
        c.drawPath(h, paint(GOLD, a, stroke=16))
    c.drawRect(skia.Rect(-25, -80, 25, 0), paint("amber", a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-120, 0, 120, 60), 10, 10), paint("amber", a))
    c.restore()


def server_wall(c, x, y, w, h, t, a=1.0):
    cols, rows = 6, 8
    for i in range(cols):
        for j in range(rows):
            xx = x + i * w / cols; yy = y + j * h / rows
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(xx + 6, yy + 6, xx + w / cols - 6, yy + h / rows - 6), 6, 6),
                        paint("deep", 0.9 * a))
            on = rng(i * 31 + j * 7 + int(t * 6)) > 0.5
            c.drawCircle(xx + 24, yy + h / rows / 2, 6, paint(TEAL if on else "plum", a))


def meter(c, x, y, w, frac, p, label, color=GOLD):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y - 26, x + w, y + 26), 26, 26), paint("deep", 0.9))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y - 26, x + w * frac * ease(p), y + 26), 26, 26), paint(color, 0.95))
    big_text(c, label, x + w / 2, y + 110, 64, span(p, 0.6, 1.0), color)
