"""Topic drawings for 'What If You Never Felt Tired Again?' (style: atlas). Every drawing takes a centre and a scale, so the
main video (1920x1080) and the native verticals (1080x1920) share them."""
import math

import skia

from krwi.lib import *  # noqa: F401,F403
from krwi.lib import text as _text
from krwi.stickers import st

ICE = "#7FE3FF"
SKIN = "#C98B5E"
INK = "#120A26"


def text(c, s, x, y, f, p=1.0, align="center", spacing=0.0, color="cream"):
    if isinstance(p, (int, float)):
        if p <= 0:
            return
        p = paint(color, min(1.0, p))
    _text(c, s, x, y, f, p, align=align, spacing=spacing)


def soft(color, a, blur=18):
    p = paint(color, a)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def rr(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)


def dim(a=0.45):
    def f(c, t, t0):
        c.drawRect(skia.Rect(-10, -10, 2000, 2000), paint("space", a))
    return f


# ---------------------------------------------------------------- overlays
def label(s, when, x=W / 2, y=130, size=64, color="cream", until=None):
    def f(c, t, t0):
        p = span(t, when, when + 0.45)
        if until is not None:
            p *= 1 - span(t, until - 0.3, until)
        if p > 0:
            w = text_w(s, font("extrabold", size)) + 80
            c.drawRRect(rr(x - w / 2, y - size * 0.98, x + w / 2, y + size * 0.42, 22), paint("space", 0.68 * p))
            big_text(c, s, x, y, size, p, color)
    return f


def src(s, x=60):
    """Small source strip bottom-left (the proof on screen)."""
    def f(c, t, t0):
        p = span(t, t0 + 0.3, t0 + 0.8)
        if p > 0:
            w = text_w(s, font("bold", 31))
            c.drawRRect(rr(x, 990, x + 54 + w, 1050, 16), paint("space", 0.78 * p))
            text(c, s, x + 27, 1031, font("bold", 31), p, align="left")
    return f


def kr(expr, x=1700, y=1040, s=0.6, flip=False, when=None):
    def f(c, t, t0):
        k = 1.0 if when is None else back_out(span(t, when, when + 0.35))
        if k > 0:
            c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
            draw_kr(c, x, y, s, expr, t, flip=flip); c.restore()
    return f


# ---------------------------------------------------------------- the fridge at 4 AM (hook), seen from inside it
def clock(c, x, y, r, hh, mm, a=1.0):
    c.drawCircle(x, y, r * 1.12, paint("#3A2A5E", a))
    c.drawCircle(x, y, r, paint("cream", a))
    for i in range(12):
        an = i * math.tau / 12
        c.drawLine(x + math.sin(an) * r * 0.8, y - math.cos(an) * r * 0.8, x + math.sin(an) * r * 0.92, y - math.cos(an) * r * 0.92, paint(INK, a, stroke=r * 0.05))
    ah, am = (hh % 12 + mm / 60) * math.tau / 12, mm * math.tau / 60
    c.drawLine(x, y, x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5, paint(INK, a, stroke=r * 0.1))
    c.drawLine(x, y, x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75, paint("coral", a, stroke=r * 0.06))


def phone(c, x, y, h, t, a=1.0, rot=0.0, buzz=0.0, line="4:07"):
    w = h * 0.5
    c.save(); c.translate(x + math.sin(t * 70) * 3 * buzz, y); c.rotate(rot)
    c.drawRRect(rr(-w / 2 - 14, -h - 14, w / 2 + 14, 14, h * 0.12), soft(ICE, 0.75 * a, 26))
    c.drawRRect(rr(-w / 2, -h, w / 2, 0, h * 0.09), paint("#0B0B12", a))
    sc = rr(-w / 2 + h * 0.035, -h * 0.965, w / 2 - h * 0.035, -h * 0.035, h * 0.06)
    c.save(); c.clipRRect(sc, doAntiAlias=True)
    lin(c, 0, -h, 0, 0, ["#5BC8FF", "#2A6FB0", "#4E1C5E"], None, skia.Rect(-w, -h, w, 0))
    c.restore()
    text(c, line, 0, -h * 0.66, font("extrabold", h * 0.15), a)
    c.drawRRect(rr(-w * 0.38, -h * 0.5, w * 0.38, -h * 0.34, h * 0.03), paint("cream", 0.85 * a))
    text(c, "ALARM: OFF", 0, -h * 0.395, font("bold", h * 0.052), a, color=INK)
    c.restore()


def milk(c, x, y, h):
    w = h * 0.46
    p = skia.Path(); p.moveTo(x - w / 2, y - h * 0.74); p.lineTo(x - w * 0.3, y - h); p.lineTo(x + w * 0.3, y - h); p.lineTo(x + w / 2, y - h * 0.74); p.close()
    c.drawPath(p, paint("#D9E6F2"))
    c.drawRect(skia.Rect(x - w / 2, y - h * 0.74, x + w / 2, y), paint("#F7FAFF"))
    c.drawRect(skia.Rect(x + w * 0.28, y - h * 0.74, x + w / 2, y), paint("#C7D6E8"))
    c.drawRect(skia.Rect(x - w / 2, y - h * 0.52, x + w / 2, y - h * 0.2), paint("#2F7DC1"))
    text(c, "MILK", x, y - h * 0.3, font("extrabold", h * 0.15))


def jar(c, x, y, h, col, lid="#C9A24A"):
    w = h * 0.7
    c.drawRRect(rr(x - w / 2, y - h * 0.84, x + w / 2, y, h * 0.12), paint(col))
    c.drawRRect(rr(x - w * 0.36, y - h * 0.78, x - w * 0.22, y - h * 0.1, h * 0.05), paint("cream", 0.3))
    c.drawRRect(rr(x - w * 0.42, y - h, x + w * 0.42, y - h * 0.82, h * 0.04), paint(lid))


def tomato(c, x, y, r):
    c.drawCircle(x, y - r, r, paint("#D9402F")); c.drawCircle(x - r * 0.35, y - r * 1.35, r * 0.22, paint("cream", 0.45))
    for i in range(5):
        an = -math.pi / 2 + (i - 2) * 0.55
        c.drawLine(x, y - 1.85 * r, x + math.cos(an) * r * 0.55, y - 1.85 * r + math.sin(an) * r * 0.3 + r * 0.1, paint("#3F8F4B", stroke=r * 0.16))


def bowl(c, x, y, w, col="#E07A3F"):
    p = skia.Path(); p.moveTo(x - w / 2, y - w * 0.38); p.cubicTo(x - w * 0.42, y, x + w * 0.42, y, x + w / 2, y - w * 0.38); p.close()
    c.drawOval(skia.Rect(x - w * 0.46, y - w * 0.5, x + w * 0.46, y - w * 0.26), paint("#F0D9A0"))
    c.drawPath(p, paint(col)); c.drawRect(skia.Rect(x - w * 0.18, y - w * 0.12, x + w * 0.18, y), paint(col))


def fridge_inside(c, w, h, t, reach=1.0, clock_hm=(4, 7), who="happy", vertical=False):
    """From inside the fridge, looking out: shelf with food and a glowing phone in front, KR at the open door behind it."""
    lin(c, 0, 0, 0, h, ["#0D0820", "#1D1140", "#120A28"], None, skia.Rect(0, 0, w, h))                    # dark kitchen
    glow(c, w / 2, h * 0.62, h * 0.7, "#9FD8FF", 0.30)
    cabinet = paint("#241650")
    for i in range(5):                                                                                       # wall cabinets
        x0 = w * (0.12 + i * 0.16)
        c.drawRRect(rr(x0, h * 0.02, x0 + w * 0.15, h * (0.2 if vertical else 0.24), 10), cabinet)
        c.drawCircle(x0 + w * 0.13, h * 0.17, 6, paint("#4A3488"))
    cx, cy, cr = (w * 0.74, h * 0.27, w * 0.095) if vertical else (w * 0.80, h * 0.24, h * 0.10)
    glow(c, cx, cy, cr * 2.2, "gold", 0.25)
    clock(c, cx, cy, cr, *clock_hm)
    shelf = h * (0.70 if vertical else 0.80)
    kx, ks = (w * 0.44, 2.05) if vertical else (w * 0.47, 2.0)
    draw_kr(c, kx, shelf + (150 if vertical else 110), ks, who, t + 1.4)          # +1.4: no blink on frame 0
    c.drawRect(skia.Rect(0, 0, w, h), soft("#BFE9FF", 0.05, 1))
    # fridge walls (perspective frame), cold light
    m = w * (0.07 if vertical else 0.085)
    for sgn, x0, x1 in ((1, 0, m), (-1, w, w - m)):
        p = skia.Path(); p.moveTo(x0, 0); p.lineTo(x1, h * 0.05); p.lineTo(x1, h); p.lineTo(x0, h); p.close()
        c.save(); c.clipPath(p, doAntiAlias=True)
        lin(c, x0, 0, x1, 0, ["#F3FAFF", "#A9CFE8"], None, skia.Rect(0, 0, w, h)); c.restore()
    p = skia.Path(); p.moveTo(0, 0); p.lineTo(w, 0); p.lineTo(w - m, h * 0.05); p.lineTo(m, h * 0.05); p.close()
    c.drawPath(p, paint("#E4F4FF"))
    # light bulb + a wire shelf just overhead, so it reads as "inside the fridge"
    glow(c, w * 0.5, h * 0.03, w * 0.22, "#FFFFFF", 0.7); c.drawRRect(rr(w * 0.44, h * 0.028, w * 0.56, h * 0.05, 10), paint("#FFFDF0"))
    for k in range(7):                                                                                       # rails on the side walls
        yy = h * (0.13 + k * 0.095)
        c.drawLine(0, yy + 14, m, yy, paint("#FFFFFF", 0.75, stroke=9)); c.drawLine(w, yy + 14, w - m, yy, paint("#FFFFFF", 0.75, stroke=9))
    # the open door on the left, its racks full of bottles
    dw = w * (0.17 if vertical else 0.13); dx = m
    p = skia.Path(); p.moveTo(dx, h * 0.05); p.lineTo(dx + dw, h * 0.10); p.lineTo(dx + dw, shelf); p.lineTo(dx, shelf); p.close()
    c.save(); c.clipPath(p, doAntiAlias=True); lin(c, dx, 0, dx + dw, 0, ["#CFE8F7", "#8DB7D4"], None, skia.Rect(0, 0, w, h)); c.restore()
    for k, yy in enumerate((0.27, 0.50) if not vertical else (0.24, 0.40, 0.56)):
        y1 = h * yy
        for j, cc in enumerate(("#3F8F4B", "#D9402F", "#E9A13B")):
            bx = dx + dw * (0.2 + j * 0.29); bh = h * (0.115 if vertical is False else 0.075)
            c.drawRRect(rr(bx - dw * 0.1, y1 - bh, bx + dw * 0.1, y1, 8), paint(cc)); c.drawRRect(rr(bx - dw * 0.05, y1 - bh * 1.28, bx + dw * 0.05, y1 - bh * 0.95, 4), paint(cc)); c.drawRect(skia.Rect(bx - dw * 0.05, y1 - bh * 1.36, bx + dw * 0.05, y1 - bh * 1.24), paint("cream"))
        c.drawRRect(rr(dx + 4, y1 - 34, dx + dw, y1 + 12, 8), paint("#F3FAFF", 0.92))
    c.drawRect(skia.Rect(0, shelf, w, h), paint("#8FBBD8"))                                                   # shelf
    lin(c, 0, shelf, 0, h, ["#DDF2FF", "#6F9FC0"], None, skia.Rect(0, shelf + 14, w, h))
    c.drawRect(skia.Rect(0, shelf, w, shelf + 14), paint("#FFFFFF"))
    c.drawOval(skia.Rect(w * 0.05, shelf + 14, w * 0.95, shelf + 90), paint("#FFFFFF", 0.35))
    for i in range(24):                                                                                      # wires of the shelf
        c.drawLine(w * i / 23, shelf + 100, w / 2 + (w * i / 23 - w / 2) * 1.25, h, paint("#FFFFFF", 0.45, stroke=6))
    for i in range(7):                                                                                       # cold mist rolling over it
        q = (t * 0.05 + rng(i, 9)) % 1
        c.drawOval(skia.Rect(w * (q * 1.4 - 0.4), shelf + 30 + 40 * rng(i, 3), w * (q * 1.4 - 0.4) + w * 0.4, shelf + 130 + 50 * rng(i, 5)), soft("#FFFFFF", 0.30 * math.sin(math.pi * q), 34))
    return shelf


def kr_arm(c, sx, sy, x, y, a=1.0, w=78):
    """KR's sleeve reaching to the phone's side at (x, y)."""
    p = skia.Path().moveTo(sx, sy).quadTo(sx + (x - sx) * 0.55, max(sy, y) + 20, x - 60, y - 40)
    c.drawPath(p, paint("#1F7F74", a, stroke=w + 10)); c.drawPath(p, paint("teal", a, stroke=w))


def kr_fingers(c, x, y, a=1.0, k=1.0):
    c.drawCircle(x - 78 * k, y - 60 * k, 46 * k, paint(SKIN, a))
    for j in range(3):
        c.drawLine(x - 74 * k, y - (86 - j * 34) * k, x - 8 * k, y - (92 - j * 34) * k, paint(SKIN, a, stroke=28 * k))


def fridge_scene(c, w, h, t, vertical=False, buzz=0.0, who="curious", clock_hm=(4, 7)):
    s = fridge_inside(c, w, h, t, vertical=vertical, who=who, clock_hm=clock_hm)
    base = s + (70 if vertical else 60)
    if vertical:
        milk(c, w * 0.84, base, 400); bowl(c, w * 0.2, base + 150, 250)
        tomato(c, w * 0.80, base + 120, 52); tomato(c, w * 0.9, base + 140, 46)
        px, ph = w * 0.55, 430
    else:
        milk(c, w * 0.80, base, 420); jar(c, w * 0.275, base, 200, "#C0563B")
        bowl(c, w * 0.9, base + 30, 200); tomato(c, w * 0.355, base + 46, 48); tomato(c, w * 0.40, base + 60, 40)
        px, ph = w * 0.665, 400
    # his hand is still on it for the first second, then it pulls away
    away = ease(span(t, 1.0, 1.8)); hx, hy = px - (190 if not vertical else 170) * away, base - 30 + 60 * away
    k0 = (w * 0.47 + 205, s - 40) if not vertical else (w * 0.44 + 200, s - 10)
    if away < 1:
        kr_arm(c, k0[0], k0[1], hx, hy, 1 - span(away, 0.7, 1))
    phone(c, px, base + 6, ph, t, rot=-4, buzz=buzz)
    if away < 1:
        kr_fingers(c, hx, hy, 1 - span(away, 0.7, 1))
    c.drawOval(skia.Rect(px - 150, base - 4, px + 150, base + 26), paint(ICE, 0.35))
    return px, base, ph


# ---------------------------------------------------------------- head, brain
def head_path(x, y, s):
    """Faceless head + shoulders in profile facing right; (x, y) = centre of the skull."""
    p = skia.Path()
    p.moveTo(x - 150 * s, y + 380 * s)
    p.cubicTo(x - 160 * s, y + 250 * s, x - 120 * s, y + 200 * s, x - 70 * s, y + 175 * s)
    p.cubicTo(x - 150 * s, y + 120 * s, x - 175 * s, y - 20 * s, x - 150 * s, y - 100 * s)
    p.cubicTo(x - 115 * s, y - 210 * s, x + 20 * s, y - 250 * s, x + 110 * s, y - 170 * s)
    p.cubicTo(x + 160 * s, y - 120 * s, x + 165 * s, y - 50 * s, x + 158 * s, y - 10 * s)
    p.lineTo(x + 190 * s, y + 55 * s)
    p.lineTo(x + 160 * s, y + 70 * s)
    p.cubicTo(x + 170 * s, y + 100 * s, x + 150 * s, y + 120 * s, x + 158 * s, y + 135 * s)
    p.cubicTo(x + 150 * s, y + 175 * s, x + 90 * s, y + 185 * s, x + 50 * s, y + 175 * s)
    p.lineTo(x + 40 * s, y + 220 * s)
    p.cubicTo(x + 120 * s, y + 250 * s, x + 200 * s, y + 280 * s, x + 230 * s, y + 380 * s)
    p.close()
    return p


# lights inside the brain sticker, in units of its height, from its centre
CELLS = [(-0.42, -0.10), (-0.25, -0.28), (-0.05, -0.36), (0.18, -0.34), (0.38, -0.20), (0.48, 0.02), (0.30, 0.10), (0.10, -0.08),
         (-0.12, -0.06), (-0.32, 0.12), (-0.08, 0.18), (0.14, 0.24), (0.26, -0.10), (-0.18, 0.02), (0.02, 0.06), (0.40, 0.22)]


def brain(c, x, y, h, t, off=(), p=0.0, night=0.0, a=1.0, zz=True, flip=False):
    """The brain with little lights on it. `off` = indices whose light goes out as p -> 1 (a patch dozing off)."""
    glow(c, x, y, h * 0.95, ICE, 0.28 * a * (1 - 0.6 * night))
    st(c, "brain", x, y, h, border=0, a=a, flip=flip)                      # the picture has the cerebellum on the right; flip = facing right
    f = -1 if flip else 1
    for i, (u, v) in enumerate(CELLS):
        cx, cy = x + f * u * h, y + v * h
        on = 1.0 - (p if i in off else 0.0)
        on *= 1 - night
        if on < 0.98:
            c.drawCircle(cx, cy, h * 0.115, soft("#1A0F3A", 0.85 * a * (1 - on), h * 0.035))
        if on > 0.02:
            tw = 0.75 + 0.25 * math.sin(t * 4 + i * 1.7)
            c.drawCircle(cx, cy, h * 0.05, soft("#FFE9A8", on * tw * a, h * 0.03))
            c.drawCircle(cx, cy, h * 0.022, paint("#FFF8DC", on * a))
    if zz and off and p > 0.5:
        ox = x + f * sum(CELLS[i][0] for i in off) / len(off) * h
        oy = y + sum(CELLS[i][1] for i in off) / len(off) * h
        for k in range(3):
            q = (t * 0.45 + k / 3) % 1
            text(c, "z", ox + h * (0.06 + 0.22 * q), oy - h * 0.45 * q, font("extrabold", h * (0.15 + 0.10 * q)), (p - 0.5) * 2 * math.sin(math.pi * q) * a, color=ICE)


def awake_head(c, x, y, s, t, off=(), p=0.0, night=0.0, eye=1.0):
    """See-through head, eye wide open, the brain working inside."""
    pth = head_path(x, y, s)
    glow(c, x, y, 420 * s, "teal", 0.35)
    c.drawPath(pth, paint("#1C1140"))
    c.drawPath(pth, paint("teal", 0.8, stroke=6 * s))
    brain(c, x - 4 * s, y - 78 * s, 190 * s, t, off, p, night, flip=True)
    ex, ey = x + 118 * s, y + 18 * s                                    # the open eye
    blink = 1.0 if ((t + 1.4) % 3.7) > 0.12 else 0.15
    c.drawOval(skia.Rect(ex - 30 * s, ey - 24 * s * eye * blink, ex + 30 * s, ey + 24 * s * eye * blink), paint("cream"))
    if eye * blink > 0.4:
        c.drawCircle(ex + 9 * s, ey, 13 * s, paint(INK)); c.drawCircle(ex + 13 * s, ey - 5 * s, 4 * s, paint("cream"))


def sand_brain(c, x, y, h, t, fill, hide=0.0):
    """Adenosine piling up: violet grains rain into the brain and fill it from the bottom. `hide` lowers the volume (coffee)."""
    glow(c, x, y, h * 0.9, "magenta", 0.3)
    st(c, "brain", x, y, h, border=0, a=1.0)
    w = h * 1.27
    c.save()
    c.clipRect(skia.Rect(x - w / 2, y + h * 0.5 - h * fill, x + w / 2, y + h / 2))
    st(c, "brain", x, y, h, border=0, a=0.82 * (1 - 0.75 * hide), tint="#5B2A9A")
    c.restore()
    n = 46
    for i in range(n):
        q = (rng(i, 3) + t * (0.25 + 0.2 * rng(i, 5))) % 1
        gx = x + (rng(i, 1) - 0.5) * w * 0.7
        y1 = y + h * 0.42 - h * fill
        gy = y - h * 0.70 + q * (y1 - (y - h * 0.70) + h * 0.1)
        c.drawCircle(gx, gy, h * 0.016, paint("#C79BFF", (1 - hide) * min(1, q * 6) * min(1, (1 - q) * 6)))


# ---------------------------------------------------------------- cyclists
def cyclist(c, x, y, s, t, jersey="teal", speed=1.0, slump=0.0, gate=None, signal=0.0, flow=1.0, a=1.0, rim=True, rider=True):
    """Road cyclist facing right; (x, y) = ground under the bike's middle. signal 0..1 shows the 'tired' signals climbing
    from the leg up the back to the head; gate 0..1 is the block in the lower back that stops them."""
    c.save(); c.translate(x, y); c.scale(s, s)
    ph = t * 6.5 * speed
    R = 105
    for wx in (-165, 175):
        c.drawCircle(wx, -R, R, paint("#0B0718", 0.35 * a))
        c.drawCircle(wx, -R, R, paint("#E9E3F4", a, stroke=9))
        for k in range(10):
            an = ph * 0.9 + k * math.tau / 10
            c.drawLine(wx, -R, wx + math.cos(an) * R * 0.95, -R + math.sin(an) * R * 0.95, paint("#E9E3F4", 0.35 * a, stroke=2))
        c.drawCircle(wx, -R, 9, paint("#E9E3F4", a))
    bb, seat, bar = (-10, -118), (-62, -290), (135, -300)
    fr = paint("coral", a, stroke=13)
    for p0, p1 in (((-165, -R), bb), (bb, bar), (bb, seat), (seat, (125, -270)), ((-165, -R), (-50, -250)), (bar, (175, -R))):
        c.drawLine(*p0, *p1, fr)
    c.drawLine(seat[0] - 32, seat[1] - 6, seat[0] + 34, seat[1] - 6, paint(INK, a, stroke=16))
    c.drawPath(skia.Path().moveTo(bar[0], bar[1]).cubicTo(185, -330, 200, -270, 160, -255), paint(INK, a, stroke=11))
    if not rider:
        c.restore(); return
    hip = (-55, -315 + 14 * slump)
    sh = (75 + 10 * slump, -425 + 70 * slump)
    hd = (128 + 14 * slump, -478 + 110 * slump)

    def leg(phase, shade):
        fx, fy = bb[0] + math.cos(ph + phase) * 42, bb[1] + math.sin(ph + phase) * 42
        dx, dy = fx - hip[0], fy - hip[1]
        L = 128
        d = min(2 * L - 1, math.hypot(dx, dy))
        an = math.atan2(dy, dx) - math.acos(d / (2 * L))
        kx, ky = hip[0] + math.cos(an) * L, hip[1] + math.sin(an) * L
        c.drawLine(*hip, kx, ky, paint(shade[0], a, stroke=44)); c.drawLine(kx, ky, fx, fy, paint(shade[1], a, stroke=30))
        c.drawLine(fx - 12, fy + 6, fx + 30, fy + 6, paint("cream", a, stroke=17))
        return kx, ky, fx, fy
    leg(math.pi, ("#17102E", "#8F5F3E"))
    c.drawLine(*bb, bb[0] + math.cos(ph) * 42, bb[1] + math.sin(ph) * 42, paint("#E9E3F4", a, stroke=9))
    kx, ky, fx, fy = leg(0.0, ("#241A48", SKIN))
    body = skia.Path(); body.moveTo(hip[0] - 26, hip[1] + 14)
    body.cubicTo(hip[0] - 40, hip[1] - 60, sh[0] - 60, sh[1] - 48, sh[0] + 6, sh[1] - 30)
    body.lineTo(sh[0] + 28, sh[1] + 28); body.cubicTo(sh[0] - 20, sh[1] + 50, hip[0] + 50, hip[1] - 14, hip[0] + 30, hip[1] + 20); body.close()
    c.drawPath(body, paint(jersey, a))
    if rim:
        c.drawPath(skia.Path().moveTo(hip[0] - 34, hip[1] - 10).cubicTo(hip[0] - 40, hip[1] - 66, sh[0] - 60, sh[1] - 50, sh[0] + 4, sh[1] - 32), paint("gold", 0.8 * a, stroke=6))
    c.drawPath(skia.Path().moveTo(sh[0] + 8, sh[1] + 6).quadTo(sh[0] + 50, sh[1] + 90, 168, -318), paint(SKIN, a, stroke=27))
    c.drawCircle(*hd, 41, paint(SKIN, a))
    c.save(); c.translate(*hd); c.rotate(14 * slump)
    hel = skia.Path(); hel.moveTo(-52, -4); hel.cubicTo(-52, -66, 34, -70, 50, -14); hel.close()
    c.drawPath(hel, paint("gold", a)); c.drawLine(-26, -34, 26, -40, paint(INK, 0.5 * a, stroke=6)); c.restore()
    if signal > 0:
        pts = [(fx, fy), (kx, ky), hip, ((hip[0] + sh[0]) / 2 - 22, (hip[1] + sh[1]) / 2 - 28), sh, hd]
        path = skia.Path(); path.moveTo(*pts[0])
        for q in pts[1:]:
            path.lineTo(*q)
        c.drawPath(path, paint(INK, 0.55 * signal * a, stroke=17)); c.drawPath(path, paint("gold", 0.35 * signal * a, stroke=8))
        me = skia.PathMeasure(path, False); L = me.getLength()
        stop = 1.0 if gate is None else 1.0 - (1.0 - 0.52) * gate
        for k in range(9):
            q = (t * 0.55 + k / 9) % 1
            if q <= stop:
                pos = me.getPosTan(q * L)[0]
                c.drawCircle(pos.x(), pos.y(), 17, soft("#FFB03A", 0.9 * signal * a, 9)); c.drawCircle(pos.x(), pos.y(), 9, paint("#FFF3C4", signal * a))
        if gate:
            gx, gy = hip[0] - 6, hip[1] - 26
            c.drawCircle(gx, gy, 62 * gate, soft("coral", 0.6 * a, 16))
            c.save(); c.translate(gx, gy); c.rotate(-38)
            c.drawRRect(rr(-56 * gate, -13, 56 * gate, 13, 8), paint("coral", a)); c.drawRRect(rr(-56 * gate, -13, 56 * gate, 13, 8), paint("cream", a, stroke=5)); c.restore()
    c.restore()


def road(c, y, t, speed=1.0, w=W, h=H, col="#241842"):
    c.drawRect(skia.Rect(0, y, w, h), paint(col))
    c.drawRect(skia.Rect(0, y, w, y + 6), paint("gold", 0.5))
    for i in range(-1, 9):
        x = (i * 300 - (t * 520 * speed) % 300)
        c.drawRRect(rr(x, y + 64, x + 150, y + 76, 6), paint("cream", 0.45))


def hills(c, t, base, w=W, col="#2B1753", seed=1, amp=90, drift=20):
    p = skia.Path(); p.moveTo(0, base + 400)
    for i in range(0, 41):
        x = i * w / 40
        p.lineTo(x, base - amp * (0.5 + 0.5 * math.sin(x * 0.0042 + seed + t * drift * 0.002)) - amp * 0.4 * math.sin(x * 0.011 + seed * 3))
    p.lineTo(w, base + 400); p.close(); c.drawPath(p, paint(col))


def sunset(c, w=W, h=H):
    lin(c, 0, 0, 0, h, ["#170E33", "#4E1C5E", "#8A2A5C", "#D9573D"], [0, 0.45, 0.72, 1.0], skia.Rect(0, 0, w, h))


def helper(c, x, y, s, a=1.0, flip=False, col="#5A3FA0"):
    """Person standing firm, an arm round the rider's back."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    c.drawLine(-12, -126, -30, -8, paint("#8E7CC2", a, stroke=34)); c.drawLine(8, -126, 22, -8, paint("#A493D6", a, stroke=34))
    c.drawLine(-40, -4, -18, -4, paint("cream", a, stroke=16)); c.drawLine(14, -4, 40, -4, paint("cream", a, stroke=16))
    c.drawLine(-4, -240, 0, -126, paint(col, a, stroke=74))
    c.drawCircle(8, -312, 35, paint(SKIN, a)); c.drawArc(skia.Rect(-31, -352, 45, -276), 170, 190, True, paint("#8A5A34", a))
    c.drawCircle(18, -308, 5, paint(INK, a)); c.drawCircle(34, -308, 5, paint(INK, a)); c.drawLine(18, -291, 32, -291, paint(INK, a, stroke=4))
    c.restore()


def held_rider(c, x, y, s, t, a=1.0, sag=1.0, jersey="teal"):
    """A cyclist whose legs have gone, hanging between two people; (x, y) = ground."""
    c.save(); c.translate(x, y); c.scale(s, s)
    wob = math.sin(t * 1.8) * 4
    helper(c, -132, 0, 1.0, a); helper(c, 132, 0, 1.0, a, flip=True, col="#7A3B78")
    hx, hy = wob, -118                                                    # hips almost on the ground
    for sg, kx, fx in ((-1, -58, -14), (1, 62, 92)):                       # knees folded, feet dragging
        c.drawPath(skia.Path().moveTo(hx + sg * 14, hy).lineTo(hx + kx, hy + 62), paint("#241A48", a, stroke=42)); c.drawPath(skia.Path().moveTo(hx + kx, hy + 62).lineTo(hx + fx, -14), paint(SKIN, a, stroke=28)); c.drawLine(hx + fx - 6, -10, hx + fx + 28, -4, paint("cream", a, stroke=17))
    sy = hy - 108
    for sg in (-1, 1):                                                    # arms hung over their shoulders
        c.drawPath(skia.Path().moveTo(hx + sg * 26, sy + 6).lineTo(sg * 132, -262), paint(SKIN, a, stroke=27)); c.drawLine(hx + sg * 22, sy + 8, hx + sg * 76, sy - 14, paint(jersey, a, stroke=40)); c.drawPath(skia.Path().moveTo(sg * 132, -262).lineTo(sg * 162, -206), paint(SKIN, a, stroke=24)); c.drawCircle(sg * 164, -200, 16, paint(SKIN, a))
    c.drawLine(hx, sy + 8, hx, hy - 4, paint(jersey, a, stroke=80))
    c.save(); c.translate(hx + 14, sy - 36); c.rotate(38 + 3 * math.sin(t * 2))
    c.drawCircle(0, 0, 38, paint(SKIN, a))
    hel = skia.Path(); hel.moveTo(-48, -6); hel.cubicTo(-48, -62, 42, -66, 48, -10); hel.close(); c.drawPath(hel, paint("gold", a)); [c.drawLine(-34 + k * 6, -14 - k * 13, 32 - k * 4, -18 - k * 13, paint(INK, 0.6 * a, stroke=6)) for k in range(3)]; c.drawLine(-20, -4, -6, 32, paint(INK, a, stroke=4))
    for q in (4, 24):
        c.drawArc(skia.Rect(q - 8, 0, q + 8, 13), 10, 160, False, paint(INK, a, stroke=4))                  # eyes shut, worn out
    c.drawOval(skia.Rect(8, 20, 23, 31), paint(INK, a)); c.restore()
    for k in range(3):                                                    # sweat
        q = (t * 0.7 + k / 3) % 1; c.drawCircle(hx + 66 + 16 * k, sy - 70 + 60 * q, 6, paint(ICE, a * math.sin(math.pi * q)))
    c.restore()


def tank(c, x, y, w, h, level, t, reserve=0.0, a=1.0):
    """Energy tank; reserve 0..1 lights up the bottom part that is kept for getting home."""
    c.drawRRect(rr(x - w * 0.18, y - h / 2 - 34, x + w * 0.18, y - h / 2 + 8, 12), paint("#E9E3F4", a))
    box = rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 40)
    c.drawRRect(box, paint("#140B2C", 0.95 * a))
    c.save(); c.clipRRect(box, doAntiAlias=True)
    top = y + h / 2 - h * level
    p = skia.Path(); p.moveTo(x - w, y + h); p.lineTo(x - w, top)
    for i in range(21):
        xx = x - w / 2 + i * w / 20
        p.lineTo(xx, top + math.sin(xx * 0.03 + t * 3) * 9)
    p.lineTo(x + w, y + h); p.close()
    c.drawPath(p, paint("gold", 0.95 * a))
    if reserve > 0:
        ry = y + h / 2 - h * 0.26
        c.drawRect(skia.Rect(x - w, ry, x + w, y + h), paint("teal", 0.95 * reserve * a))
        pa = paint("cream", reserve * a, stroke=5); pa.setPathEffect(skia.DashPathEffect.Make([20, 14], t * 20)); c.drawLine(x - w / 2, ry, x + w / 2, ry, pa)
    c.restore()
    c.drawRRect(box, paint("#E9E3F4", a, stroke=10))


def house(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -80, 260, "gold", 0.35 * a)
    c.drawRect(skia.Rect(-110, -130, 110, 0), paint("#3A2368", a))
    r = skia.Path(); r.moveTo(-140, -130); r.lineTo(0, -235); r.lineTo(140, -130); r.close(); c.drawPath(r, paint("coral", a))
    c.drawRect(skia.Rect(-84, -96, -24, -40), paint("gold", a)); c.drawRect(skia.Rect(20, -92, 76, 0), paint("#1B1036", a)); c.drawCircle(64, -44, 5, paint("gold", a))
    c.restore()


# ---------------------------------------------------------------- the rat
def rat_reach(c, w, h, t, off, reach, miss, vertical=False, s=1.0):
    """A wide-awake rat behind a slot, paw going for a pellet. off 0..1: the patch in its brain goes dark; miss 0..1: the paw lands short."""
    cx, cy = (w * 0.435, h * 0.47) if vertical else (w * 0.33, h * 0.62)
    rh = 620 * s if vertical else 620 * s
    gy = cy + rh * 0.42
    c.drawRect(skia.Rect(0, gy, w, h), paint("#221346")); c.drawRect(skia.Rect(0, gy, w, gy + 6), paint("teal", 0.7))
    glow(c, cx, cy, rh * 0.95, "teal", 0.3)
    # paw (behind the body, so it grows out of the chest) and pellet
    px, py = cx + rh * (0.62 if vertical else 0.74), gy - 30
    sx, sy = cx + rh * 0.22, cy + rh * 0.12
    tx, ty = sx + (px + rh * (0.17 if not vertical else 0.12) * miss - sx) * reach, sy + (py - sy - miss * rh * 0.05) * reach
    if reach > 0.02:
        ex, ey = (sx + tx) / 2 - 6, (sy + ty) / 2 + rh * 0.075 * min(1, reach * 2)          # elbow
        for col_, wd in (("#5E8C8C", 62 * s), ("#B4BBB6", 48 * s)):
            c.drawPath(skia.Path().moveTo(sx, sy).lineTo(ex, ey), paint(col_, stroke=wd)); c.drawPath(skia.Path().moveTo(ex, ey).lineTo(tx, ty), paint(col_, stroke=wd * 0.66))
        for k in (-1.2, -0.4, 0.4, 1.2):
            c.drawLine(tx, ty, tx + 34 * s, ty + k * 15 * s + 6, paint("#F2BE98", stroke=13 * s))
    st(c, "rat", cx, cy, int(rh), border=0, flip=True)
    hx, hy = cx + rh * 0.245, cy - rh * 0.235                             # top of the skull, behind the eye
    # lens: its brain, magnified
    lx, ly, lr = (w * 0.68, h * 0.185, 215) if vertical else (w * 0.66, h * 0.29, 235)
    c.drawLine(hx, hy, lx - lr * 0.6, ly + lr * 0.7, paint("cream", 0.6, stroke=5)); c.drawCircle(hx, hy, 12, paint("cream"))
    c.drawCircle(lx, ly, lr + 12, soft("space", 0.6, 20)); c.drawCircle(lx, ly, lr, paint("#1A1038"))
    c.save(); c.clipPath(skia.Path().addCircle(lx, ly, lr), doAntiAlias=True)
    brain(c, lx, ly + 6, lr * 1.18, t, off=(1, 2, 8), p=off, flip=True); c.restore()
    c.drawCircle(lx, ly, lr, paint("cream", stroke=9))
    # pellet
    c.drawOval(skia.Rect(px - 104, gy - 14, px + 104, gy + 24), paint("#3A2368")); c.drawCircle(px, py - 20, 60, soft("gold", 0.45, 24))
    ch = skia.Path(); ch.moveTo(px - 62, gy - 4); ch.lineTo(px + 62, gy - 4); ch.lineTo(px + 62, gy - 44); ch.lineTo(px - 62, gy - 30); ch.close(); c.drawPath(ch, paint("#F2B632"))
    tp = skia.Path(); tp.moveTo(px - 62, gy - 30); tp.lineTo(px + 62, gy - 44); tp.lineTo(px + 30, gy - 84); tp.close(); c.drawPath(tp, paint("#FFD766"))
    for q, r_ in ((-26, 7), (12, 9), (42, 6)):
        c.drawCircle(px + q, gy - 18, r_, paint("#C98A1E"))
    return px, py, gy


# ---------------------------------------------------------------- sleep test, survey, bird, bedroom
def driver_icon(c, x, y, s, on, t, i=0):
    """A driver behind a steering wheel; on = drives sleepy (coral, drooping), off = teal."""
    c.save(); c.translate(x, y); c.scale(s, s)
    colr = "coral" if on > 0.5 else "#7C6BA8"
    c.drawRRect(rr(-52, -8, 52, 96, 34), paint(colr)); dr = 6 * on * (0.6 + 0.4 * math.sin(t * 1.6 + i))
    c.save(); c.rotate(dr * 1.6, 0, 0); c.drawCircle(0, -52, 38, paint(SKIN)); c.drawArc(skia.Rect(-42, -98, 42, -20), 180, 180, True, paint('#8A5A34'))
    if on > 0.5:
        [(c.drawCircle(q, -36, 8, paint('cream')), c.drawCircle(q, -34, 4.5, paint(INK)), c.drawArc(skia.Rect(q - 9, -46, q + 9, -27), 180, 180, True, paint('#A8714A'))) for q in (-14, 14)]
    else:
        [(c.drawCircle(q, -36, 8, paint('cream')), c.drawCircle(q, -36, 4.5, paint(INK))) for q in (-14, 14)]
    c.restore()
    c.drawCircle(0, 74, 44, paint("#0E0820", stroke=12)); c.drawLine(-42, 74, 42, 74, paint("#0E0820", stroke=9)); c.restore()


def gauge(c, x, y, r, v, label_l, label_r, p=1.0, needle=1.0):
    """Half-circle dial, v 0..1."""
    rect = skia.Rect(x - r, y - r, x + r, y + r)
    for k, colr in enumerate(("teal", "#6FA05A", "gold", "#E58A3A", "coral")):
        c.drawArc(rect, 180 + k * 36 + 1.5, 33, False, paint(colr, p, stroke=r * 0.2, cap=skia.Paint.kButt_Cap))
    an = math.pi * (1 - v)
    if needle > 0:
        c.drawLine(x, y, x + math.cos(an) * r * 0.8, y - math.sin(an) * r * 0.8, paint("cream", p * needle, stroke=r * 0.05))
        c.drawCircle(x, y, r * 0.09, paint("cream", p * needle))
    text(c, label_l, x - r, y + r * 0.26, font("bold", r * 0.125), p); text(c, label_r, x + r, y + r * 0.26, font("bold", r * 0.125), p)


def day_ring(c, x, y, r, mins, p, colr, t, big, sub, a=1.0):
    """24 hours as a ring; the asleep part lit."""
    c.drawCircle(x, y, r, paint("#120A28", 0.8 * a)); c.drawCircle(x, y, r, paint("#6B5A9C", 0.9 * a, stroke=r * 0.17))
    sw = 360 * mins / 1440 * p
    c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), -90, max(0.01, sw), False, paint(colr, a, stroke=r * 0.17, cap=skia.Paint.kButt_Cap))
    text(c, big, x, y + r * 0.08, font("extrabold", min(r * 0.36, r * 1.55 / text_w(big, font("extrabold", 1000)) * 1000)), a * min(1, p * 3), color=colr); text(c, sub, x, y + r * 0.34, font("bold", r * 0.145), a * min(1, p * 3))


def frigatebird(c, x, y, s, t, a=1.0, flap=1.0):
    """Frigatebird seen from slightly above, flying right: very long, sharply bent wings and a deep forked tail."""
    c.save(); c.translate(x, y + math.sin(t * 1.2) * 14 * flap); c.rotate(-10 + 3 * math.sin(t * 0.8)); c.scale(s, s)
    f = 1 + 0.05 * math.sin(t * 1.5) * flap
    for sgn, k in ((-1, 0.98 * f), (1, 0.66 * f)):                          # far wing longer on screen, near wing foreshortened
        w = skia.Path(); w.moveTo(78, sgn * 14)
        w.cubicTo(96, sgn * 90 * k, 150, sgn * 150 * k, 128, sgn * 215 * k)      # leading edge out to the bent wrist
        w.cubicTo(100, sgn * 300 * k, -30, sgn * 400 * k, -190, sgn * 470 * k)    # long hand to the pointed tip
        w.cubicTo(-90, sgn * 370 * k, -20, sgn * 290 * k, 10, sgn * 205 * k)      # trailing edge back
        w.cubicTo(24, sgn * 140 * k, -20, sgn * 80 * k, -52, sgn * 14); w.close()
        c.drawPath(w, paint("#0D0A1C" if sgn < 0 else "#1C1638", a)); c.drawPath(w, paint("gold", 0.6 * a, stroke=4))
    b = skia.Path(); b.moveTo(170, 0); b.cubicTo(130, -34, 20, -36, -90, -14); b.lineTo(-300, -74); b.lineTo(-196, 0); b.lineTo(-300, 74); b.lineTo(-90, 14)
    b.cubicTo(20, 36, 130, 34, 170, 0); b.close()
    c.drawPath(b, paint("#0D0A1C", a)); c.drawPath(b, paint("gold", 0.5 * a, stroke=4))
    c.drawPath(skia.Path().moveTo(160, -11).lineTo(246, -4).quadTo(256, 4, 244, 12).lineTo(160, 11).close(), paint("#C9CDD8", a))
    c.drawCircle(138, -11, 6, paint("cream", a)); c.restore()


def bedroom(c, w, h, t, lit=1.0, sleep=0.0, vertical=False):
    """Night bedroom: window with the moon, a lamp that can go off, someone asleep under a blanket."""
    lin(c, 0, 0, 0, h, ["#17103A", "#24164F"], None, skia.Rect(0, 0, w, h))
    fl = h * (0.70 if vertical else 0.80)
    c.drawRect(skia.Rect(0, fl, w, h), paint("#120A28"))
    wx, wy, ww, wh = (w * 0.10, h * 0.16, w * 0.42, h * 0.22) if vertical else (w * 0.11, h * 0.12, w * 0.24, h * 0.42)
    c.drawRect(skia.Rect(wx - 14, wy - 14, wx + ww + 14, wy + wh + 14), paint("#4A3488"))
    c.save(); c.clipRect(skia.Rect(wx, wy, wx + ww, wy + wh)); lin(c, 0, wy, 0, wy + wh, ["#0A0716", "#3A1D5E"], None, skia.Rect(wx, wy, wx + ww, wy + wh))
    for i in range(24):
        c.drawCircle(wx + rng(i, 1) * ww, wy + rng(i, 2) * wh * 0.8, 1.5 + 2 * rng(i, 3), paint("cream", 0.5 + 0.4 * math.sin(t * 2 + i)))
    c.restore(); glow(c, wx + ww * 0.68, wy + wh * 0.34, ww * 0.5, "cream", 0.3); st(c, "moon", wx + ww * 0.68, wy + wh * 0.34, int(ww * 0.3), border=0)
    c.drawLine(wx + ww / 2, wy, wx + ww / 2, wy + wh, paint("#4A3488", stroke=10))
    bx, bw = (w * 0.10, w * 0.80) if vertical else (w * 0.36, w * 0.50)
    top = fl - h * (0.09 if vertical else 0.13)
    c.drawRRect(rr(bx - 26, top - h * 0.17, bx + 20, fl + 26, 16), paint("#5B3A2A"))
    c.drawRRect(rr(bx, top, bx + bw, fl, 18), paint("#E9E3F4"))
    c.drawRRect(rr(bx + 24, top - 62, bx + 24 + bw * 0.25, top + 16, 30), paint("cream"))
    hx = bx + 24 + bw * 0.15
    c.drawCircle(hx, top - 72, 56, paint(SKIN)); c.drawArc(skia.Rect(hx - 60, top - 132, hx + 56, top - 16), 150, 170, True, paint(INK))
    c.drawArc(skia.Rect(hx + 4, top - 80, hx + 30, top - 62), 0, 180, False, paint(INK, stroke=5))
    br = 1 + 0.02 * math.sin(t * 1.4)
    p = skia.Path(); p.moveTo(bx + bw * 0.25, fl); p.lineTo(bx + bw * 0.25, top - 24)
    p.cubicTo(bx + bw * 0.35, top - 122 * br, bx + bw * 0.62, top - 104 * br, bx + bw * 0.78, top - 72 * br); p.cubicTo(bx + bw * 0.9, top - 90 * br, bx + bw, top - 40, bx + bw, fl); p.close()
    c.drawPath(p, paint("#2A7F9D")); c.drawPath(p, paint("gold", 0.25 + 0.4 * lit, stroke=5))
    lx, ly = (w * 0.80, h * 0.44) if vertical else (w * 0.93, h * 0.55)                        # lamp
    c.drawRect(skia.Rect(lx - 60, fl - 150, lx + 60, fl), paint("#3A2368")); c.drawLine(lx, ly + 40, lx, fl - 150, paint("#C9A24A", stroke=12))
    if lit > 0:
        glow(c, lx, ly + 30, h * 0.55, "gold", 0.5 * lit)
    sd = skia.Path(); sd.moveTo(lx - 44, ly - 60); sd.lineTo(lx + 44, ly - 60); sd.lineTo(lx + 86, ly + 46); sd.lineTo(lx - 86, ly + 46); sd.close()
    c.drawPath(sd, paint("gold" if lit > 0.5 else "#6E5A8E"))
    c.drawRect(skia.Rect(0, 0, w, h), paint("space", 0.42 * (1 - lit)))
    for k in range(3):
        q = (t * 0.28 + k / 3) % 1
        text(c, "z", hx + 70 + 120 * q, top - 130 - 210 * q, font("extrabold", 50 + 60 * q), sleep * math.sin(math.pi * q), color=ICE)
    return hx, top


def plectrum_guitar(c, x, y, s):
    c.save(); c.translate(x, y); c.rotate(-38); c.scale(s, s)
    c.drawLine(40, 0, 230, 0, paint("#5B3A2A", stroke=24)); c.drawRRect(rr(222, -22, 282, 22, 8), paint("#8A5A34"))
    c.drawCircle(-44, 0, 74, paint("#D98B3A")); c.drawCircle(46, 0, 56, paint("#D98B3A")); c.drawCircle(18, 0, 26, paint(INK)); c.drawRect(skia.Rect(-84, -20, -70, 20), paint("#5B3A2A"))
    for k in (-8, 0, 8):
        c.drawLine(-76, k, 276, k * 0.7, paint("cream", 0.8, stroke=2.5))
    c.restore()


def thought(c, x, y, r, p, draw):
    if p <= 0:
        return
    c.save(); c.translate(x, y); c.scale(p, p); c.drawCircle(0, 0, r + 8, soft("space", 0.5, 14)); c.drawCircle(0, 0, r, paint("cream")); draw(c); c.restore()


def car_key(c, x, y, s, t, a=1.0):
    """A car key with its fob on a ring, swinging."""
    c.save(); c.translate(x, y); c.rotate(7 * math.sin(t * 3)); c.scale(s, s)
    c.drawCircle(0, 0, 34, paint("#E9E3F4", a, stroke=9))
    c.save(); c.rotate(14); c.drawRRect(rr(-17, 26, 17, 96, 8), paint("#20242E", a)); c.drawRect(skia.Rect(-10, 92, 10, 232), paint("#C9CDD8", a))
    for k in range(5):
        c.drawRect(skia.Rect(10, 120 + k * 22, 20 - (k % 2) * 6, 132 + k * 22), paint("#C9CDD8", a))
    c.restore()
    c.save(); c.rotate(-24); c.drawRRect(rr(-46, 34, 46, 186, 30), paint("#20242E", a)); c.drawRRect(rr(-46, 34, 46, 186, 30), paint("cream", 0.5 * a, stroke=4))
    for k, cc in enumerate(("#3F8F4B", "#D9402F")):
        c.drawCircle(0, 76 + k * 48, 17, paint(cc, a))
    c.restore(); c.restore()
