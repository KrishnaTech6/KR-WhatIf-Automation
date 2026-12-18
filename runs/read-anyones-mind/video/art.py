"""Topic drawings for 'What If You Could Read Anyone's Mind?' (style: atlas)."""
import math

import skia

from krwi.lib import *  # noqa: F401,F403

TEAL, GOLD, CORAL, CREAM, SAND, PLUM = "teal", "gold", "coral", "cream", "sand", "plum"
ICE = "#7FE3FF"

from krwi.lib import text as _text


def text(c, s, x, y, f, p=1.0, align="center", spacing=0.0, color="cream"):
    """text() that also takes an opacity number instead of a paint."""
    if isinstance(p, (int, float)):
        if p <= 0:
            return
        p = paint(color, min(1.0, p))
    _text(c, s, x, y, f, p, align=align, spacing=spacing)

MACHINE = "#5BC8FF"


def dim(a=0.45):
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, W, H), paint("space", a))
    return f


# ---------------------------------------------------------------- the mind-reader head
def head_path(x, y, s):
    """Faceless head + shoulders in profile facing right; (x, y) = centre of the skull."""
    p = skia.Path()
    p.moveTo(x - 150 * s, y + 380 * s)                       # back shoulder
    p.cubicTo(x - 160 * s, y + 250 * s, x - 120 * s, y + 200 * s, x - 70 * s, y + 175 * s)
    p.cubicTo(x - 150 * s, y + 120 * s, x - 175 * s, y - 20 * s, x - 150 * s, y - 100 * s)   # back of head
    p.cubicTo(x - 115 * s, y - 210 * s, x + 20 * s, y - 250 * s, x + 110 * s, y - 170 * s)    # crown
    p.cubicTo(x + 160 * s, y - 120 * s, x + 165 * s, y - 50 * s, x + 158 * s, y - 10 * s)     # forehead
    p.lineTo(x + 190 * s, y + 55 * s)                                                        # nose
    p.lineTo(x + 160 * s, y + 70 * s)
    p.cubicTo(x + 170 * s, y + 100 * s, x + 150 * s, y + 120 * s, x + 158 * s, y + 135 * s)  # lips
    p.cubicTo(x + 150 * s, y + 175 * s, x + 90 * s, y + 185 * s, x + 50 * s, y + 175 * s)    # chin
    p.lineTo(x + 40 * s, y + 220 * s)
    p.cubicTo(x + 120 * s, y + 250 * s, x + 200 * s, y + 280 * s, x + 230 * s, y + 380 * s)  # front shoulder
    p.close()
    return p


def mind_head(c, x, y, s, t, glow_a=1.0, ring=1.0, color=TEAL, read=False):
    """The premise symbol: a dark faceless head whose skull is see-through and glowing."""
    glow(c, x, y - 40 * s, 360 * s, color, 0.35 * glow_a)
    p = head_path(x, y, s)
    c.drawPath(p, paint("#120A26"))
    c.drawPath(p, paint(color, 0.55 * glow_a, stroke=5 * s))
    c.save()
    c.clipPath(p, doAntiAlias=True)
    # brain glow inside the skull
    for i in range(9):
        a = t * 0.6 + i * 0.7
        bx = x - 20 * s + math.cos(a) * 70 * s
        by = y - 60 * s + math.sin(a * 1.3) * 45 * s
        glow(c, bx, by, 110 * s, ICE if not read else MACHINE, 0.22 * glow_a)
    for k in range(6):                                       # neural squiggles
        q = skia.Path()
        y0 = y - 140 * s + k * 34 * s
        q.moveTo(x - 120 * s, y0)
        for j in range(1, 9):
            q.lineTo(x - 120 * s + j * 30 * s, y0 + math.sin(t * 2 + j + k) * 12 * s)
        c.drawPath(q, paint(ICE, 0.35 * glow_a, stroke=3 * s))
    c.restore()
    if ring > 0:
        r = 270 * s * (1 + 0.03 * math.sin(t * 3))
        pa = paint(color, 0.6 * ring, stroke=3 * s)
        pa.setPathEffect(skia.DashPathEffect.Make([18 * s, 14 * s], t * 30))
        c.drawCircle(x, y - 40 * s, r, pa)


def ribbon(c, x, y, t, seed, length=420, s=1.0, a=1.0, color=ICE, rise=1.0, letters=True, bold=False):
    """A glowing thought ribbon rising from (x, y): a wavy line made of tiny letter-like dashes."""
    n = int(28 * rise)
    if n < 2:
        return
    pts = []
    for i in range(n):
        u = i / 27
        px = x + math.sin(u * 5 + t * 1.6 + seed) * 40 * s * u + u * 60 * s * math.sin(seed)
        py = y - u * length * s
        pts.append((px, py))
    for i in range(n - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        fade = a * (1 - i / 28) * 0.9
        if bold:
            c.drawLine(x0, y0, x1, y1, paint("#0A1830", 0.35 * fade, stroke=26 * s))
        c.drawLine(x0, y0, x1, y1, paint(color, (0.55 if bold else 0.3) * fade, stroke=12 * s))
        if letters and i % 2 == 0:
            w = (6 + 10 * rng(seed * 31 + i)) * s
            c.drawRect(skia.Rect(x0 - w / 2, y0 - 2.5 * s, x0 + w / 2, y0 + 2.5 * s), paint(CREAM, 0.8 * fade))
    glow(c, x, y - 10 * s, 50 * s, color, 0.35 * a)


def bubble(c, x, y, w, h, label, p, color="cream", tail=(0, 1), size=40, scramble=0.0, t=0.0):
    """Speech/thought bubble with text. scramble 0..1 turns the letters into dashes."""
    if p <= 0:
        return
    s = back_out(min(1.0, p))
    c.save(); c.translate(x, y); c.scale(s, s)
    r = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 40, 40)
    c.drawRRect(r, paint(color, 0.95))
    tx, ty = tail
    c.drawCircle(tx * w * 0.3, h / 2 + 22, 14, paint(color, 0.95))
    c.drawCircle(tx * w * 0.35, h / 2 + 48, 8, paint(color, 0.95))
    if scramble <= 0:
        text(c, label, 0, size * 0.35, font("extrabold", size), 1.0, color="ink")
    else:
        n = 7
        for i in range(n):
            ww = 30 + 50 * rng(i + int(t * 8) * 7)
            xx = -w / 2 + 40 + i * (w - 80) / n
            c.drawRect(skia.Rect(xx, -8, xx + ww * 0.6, 8), paint("ink", 0.8))
    c.restore()


# ---------------------------------------------------------------- the packed train
def carriage(c, t, quiet=0.0, roar=0.0, n=15, glow_heads=True, seed=0):
    """Inside a packed train at dusk: windows, poles, rows of head-and-shoulder silhouettes, each with a ribbon."""
    lin(c, 0, 0, 0, H, ["#1B1236", "#2A1450", "#0E0820"])
    for i in range(5):                                         # windows with dusk light
        x0 = 80 + i * 370
        r = skia.RRect.MakeRectXY(skia.Rect(x0, 150, x0 + 300, 470), 30, 30)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 150), skia.Point(0, 470)], [col("#2A1E5C"), col("#8A2A5C"), col("#E76F51")], [0, 0.6, 1])
        pp = skia.Paint(AntiAlias=True); pp.setShader(sh); pp.setAlphaf(0.75)
        c.drawRRect(r, pp)
        c.drawRRect(r, paint("#8C7AA8", 0.6, stroke=6))
        sx = (t * 160 + i * 90) % 400
        c.drawRect(skia.Rect(x0 + sx * 0.6, 160, x0 + sx * 0.6 + 14, 460), paint("cream", 0.08))
    for x in (380, 960, 1540):                                  # poles
        c.drawRect(skia.Rect(x - 7, 0, x + 7, H), paint("#8C7AA8", 0.55))
    c.drawRect(skia.Rect(0, 90, W, 104), paint("#8C7AA8", 0.5))
    for row in range(2):
        for i in range(n):
            k = row * n + i
            x = 60 + i * (W - 120) / (n - 1) + (40 if row else 0) + rng(k, 3) * 30
            y = 720 + row * 150 + rng(k, 5) * 30
            s = 0.32 + row * 0.08
            hp = head_path(x, y, s)
            c.drawPath(hp, paint("#07040F", 0.95))
            if glow_heads and quiet < 1:
                ribbon(c, x + 40 * s, y - 230 * s, t, k + seed, length=260 + 180 * roar, s=0.9,
                       a=(1 - quiet) * (0.7 + 0.3 * roar), rise=1.0, bold=True)
    if roar > 0:
        c.drawRect(skia.Rect(0, 0, W, H), paint("cream", 0.18 * roar * (0.7 + 0.3 * math.sin(t * 20))))


# ---------------------------------------------------------------- the machine
def machine_eye(c, x, y, r, open_, t, look=0.0):
    """Cold blue camera-like eye. open_ 0..1, look -1..1 turns the iris."""
    if open_ <= 0:
        return
    glow(c, x, y, r * 2.2, MACHINE, 0.35 * open_)
    h = r * 0.62 * ease(open_)
    p = skia.Path()
    p.moveTo(x - r, y)
    p.quadTo(x, y - 2 * h, x + r, y)
    p.quadTo(x, y + 2 * h, x - r, y)
    c.drawPath(p, paint("#0A1830"))
    c.drawPath(p, paint(MACHINE, 0.9, stroke=4))
    c.save(); c.clipPath(p, doAntiAlias=True)
    ix = x + look * r * 0.35
    c.drawCircle(ix, y, r * 0.42, paint(MACHINE, 0.85))
    c.drawCircle(ix, y, r * 0.2, paint("#02060C"))
    c.drawCircle(ix - r * 0.1, y - r * 0.1, r * 0.06, paint("white", 0.9))
    for i in range(12):
        a = i / 12 * math.tau + t * 0.4
        c.drawLine(ix + math.cos(a) * r * 0.24, y + math.sin(a) * r * 0.24, ix + math.cos(a) * r * 0.4,
                   y + math.sin(a) * r * 0.4, paint("#02060C", 0.5, stroke=2))
    c.restore()


def scanner(c, x, y, s, t, a=1.0):
    """Brain-scanner ring (front view) with a glowing bore."""
    c.drawCircle(x, y, 300 * s, paint("#D8DCE6", a))
    c.drawCircle(x, y, 300 * s, paint("#9AA3B5", a, stroke=10 * s))
    c.drawCircle(x, y, 170 * s, paint("#0E1424", a))
    glow(c, x, y, 160 * s, MACHINE, 0.5 * a * (0.8 + 0.2 * math.sin(t * 4)))
    c.drawRect(skia.Rect(x - 380 * s, y + 140 * s, x + 380 * s, y + 175 * s), paint("#BFC6D3", a))


# ---------------------------------------------------------------- small props
def scorecard(c, x, y, title, big, sub, p, color=TEAL, w=520, h=360):
    if p <= 0:
        return
    s = 0.7 + 0.3 * back_out(min(1, p))
    c.save(); c.translate(x, y); c.scale(s, s)
    r = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 28, 28)
    c.drawRRect(r, paint("#170E33", 0.92))
    c.drawRRect(r, paint(color, 0.9, stroke=5))
    text(c, title, 0, -h / 2 + 64, font("bold", 34), 1.0)
    big_text(c, big, 0, 40, 130, 1.0, color)
    text(c, sub, 0, h / 2 - 36, font("regular", 28), 1.0)
    c.restore()


def coin(c, x, y, r, t, spin=True):
    sx = abs(math.cos(t * 9)) if spin else 1.0
    c.save(); c.translate(x, y); c.scale(max(0.08, sx), 1)
    c.drawCircle(0, 0, r, paint("#C9922E"))
    c.drawCircle(0, 0, r * 0.82, paint("gold"))
    c.drawCircle(0, 0, r * 0.82, paint("#C9922E", stroke=5))
    text(c, "50%", 0, r * 0.18, font("extrabold", r * 0.5), 1.0)
    c.restore()


def detective(c, x, y, s, a=1.0):
    """Film-noir detective silhouette: hat, coat, pointing arm."""
    col_ = paint("#07040F", a)
    c.drawRect(skia.Rect(x - 110 * s, y - 60 * s, x + 110 * s, y + 420 * s), col_)        # coat
    c.drawCircle(x, y - 130 * s, 80 * s, col_)                                          # head
    c.drawRect(skia.Rect(x - 150 * s, y - 185 * s, x + 150 * s, y - 165 * s), col_)       # hat brim
    c.drawRect(skia.Rect(x - 85 * s, y - 280 * s, x + 85 * s, y - 175 * s), col_)        # hat crown
    p = skia.Path(); p.moveTo(x + 90 * s, y + 10 * s); p.lineTo(x + 330 * s, y - 60 * s)
    c.drawPath(p, paint("#07040F", a, stroke=44 * s))


def lamp_cone(c, x, y, w, h, a=0.5):
    p = skia.Path(); p.moveTo(x - 30, y); p.lineTo(x + 30, y); p.lineTo(x + w / 2, y + h); p.lineTo(x - w / 2, y + h); p.close()
    c.drawPath(p, paint("amber", 0.18 * a))
    c.drawRect(skia.Rect(x - 70, y - 30, x + 70, y), paint("#3A2A4A"))


def figure(c, x, y, s, color, a=1.0):
    """Simple standing person icon."""
    c.drawCircle(x, y - 70 * s, 26 * s, paint(color, a))
    r = skia.RRect.MakeRectXY(skia.Rect(x - 34 * s, y - 38 * s, x + 34 * s, y + 70 * s), 26 * s, 26 * s)
    c.drawRRect(r, paint(color, a))


def padlock(c, x, y, s, open_, t, color=GOLD):
    sh = 60 * s * ease(open_)
    p = skia.Path()
    p.moveTo(x - 70 * s, y - 40 * s)
    p.lineTo(x - 70 * s, y - 110 * s - sh)
    p.arcTo(skia.Rect(x - 70 * s, y - 180 * s - sh, x + 70 * s, y - 40 * s - sh), 180, 180, False)
    p.lineTo(x + 70 * s, y - 40 * s - sh * (1 - ease(open_)))
    c.drawPath(p, paint("#B8C0CC", stroke=26 * s))
    r = skia.RRect.MakeRectXY(skia.Rect(x - 120 * s, y - 50 * s, x + 120 * s, y + 140 * s), 24 * s, 24 * s)
    glow(c, x, y + 40 * s, 260 * s, color, 0.35)
    c.drawRRect(r, paint(color))
    c.drawCircle(x, y + 30 * s, 22 * s, paint("ink"))
    c.drawRect(skia.Rect(x - 8 * s, y + 30 * s, x + 8 * s, y + 90 * s), paint("ink"))


def animal(c, kind, x, y, s, a=1.0):
    pa = paint(SAND, a)
    if kind == "cat":
        c.drawCircle(x, y, 70 * s, pa)
        for d in (-1, 1):
            p = skia.Path(); p.moveTo(x + d * 30 * s, y - 55 * s); p.lineTo(x + d * 70 * s, y - 120 * s); p.lineTo(x + d * 68 * s, y - 30 * s); p.close()
            c.drawPath(p, pa)
        c.drawCircle(x - 25 * s, y - 5 * s, 9 * s, paint("ink", a)); c.drawCircle(x + 25 * s, y - 5 * s, 9 * s, paint("ink", a))
    elif kind == "fish":
        c.drawOval(skia.Rect(x - 90 * s, y - 45 * s, x + 60 * s, y + 45 * s), paint(TEAL, a))
        p = skia.Path(); p.moveTo(x + 50 * s, y); p.lineTo(x + 120 * s, y - 50 * s); p.lineTo(x + 120 * s, y + 50 * s); p.close()
        c.drawPath(p, paint(TEAL, a))
        c.drawCircle(x - 50 * s, y - 10 * s, 8 * s, paint("ink", a))
    else:                                                     # elephant
        c.drawOval(skia.Rect(x - 120 * s, y - 70 * s, x + 80 * s, y + 70 * s), paint("#9AA3B5", a))
        c.drawCircle(x + 90 * s, y - 40 * s, 60 * s, paint("#9AA3B5", a))
        tr = skia.Path(); tr.moveTo(x + 140 * s, y - 20 * s); tr.quadTo(x + 170 * s, y + 60 * s, x + 140 * s, y + 110 * s)
        c.drawPath(tr, paint("#9AA3B5", a, stroke=26 * s))
        for lx in (-90, -30, 20, 60):
            c.drawRect(skia.Rect(x + lx * s, y + 40 * s, x + (lx + 30) * s, y + 120 * s), paint("#9AA3B5", a))
        c.drawCircle(x + 105 * s, y - 55 * s, 7 * s, paint("ink", a))


def brain_side(c, x, y, s, a=1.0, color="#E7A1B0"):
    c.drawOval(skia.Rect(x - 240 * s, y - 150 * s, x + 240 * s, y + 150 * s), paint(color, a))
    for k in range(7):
        q = skia.Path(); q.moveTo(x - 200 * s, y - 110 * s + k * 36 * s)
        for j in range(1, 11):
            q.lineTo(x - 200 * s + j * 40 * s, y - 110 * s + k * 36 * s + math.sin(j * 1.7 + k) * 14 * s)
        c.drawPath(q, paint("#B76A7E", a * 0.8, stroke=4 * s))


def implant(c, x, y, s, t, a=1.0):
    r = skia.Rect(x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s)
    c.drawRect(r, paint("#C8CDD6", a))
    for i in range(5):
        for j in range(5):
            c.drawCircle(x - 32 * s + i * 16 * s, y - 32 * s + j * 16 * s, 2.5 * s, paint("#3A4458", a))
    glow(c, x, y, 90 * s, MACHINE, 0.5 * a * (0.7 + 0.3 * math.sin(t * 6)))


US = [(-124.7, 48.4), (-123.0, 46.2), (-124.4, 42.0), (-120.6, 34.6), (-117.1, 32.5), (-114.7, 32.7), (-111.0, 31.3),
      (-108.2, 31.3), (-106.5, 31.8), (-104.0, 29.3), (-101.0, 29.8), (-97.4, 25.9), (-97.2, 28.0), (-93.8, 29.7),
      (-89.6, 29.3), (-85.0, 29.7), (-82.8, 27.9), (-81.0, 25.2), (-80.1, 26.8), (-81.4, 30.7), (-79.0, 33.5),
      (-75.6, 35.3), (-76.0, 37.0), (-74.0, 40.5), (-70.0, 41.7), (-70.7, 43.1), (-67.0, 44.8), (-69.2, 47.4),
      (-71.5, 45.0), (-75.0, 45.0), (-79.2, 43.3), (-82.6, 41.7), (-82.4, 43.0), (-84.8, 46.5), (-89.6, 48.0),
      (-95.2, 49.0), (-123.0, 49.0)]


def us_map(c, cx, cy, k, hl=0.0, t=0.0):
    """Contiguous US outline with Colorado (a near-rectangle) lighting up."""
    def pt(lon, lat):
        return cx + (lon + 96) * k, cy - (lat - 38) * k * 1.25
    p = skia.Path()
    x0, y0 = pt(*US[0]); p.moveTo(x0, y0)
    for lon, lat in US[1:]:
        p.lineTo(*pt(lon, lat))
    p.close()
    c.drawPath(p, paint("#2A1450", 0.9))
    c.drawPath(p, paint(TEAL, 0.8, stroke=4))
    a, b = pt(-109.05, 41.0), pt(-102.05, 37.0)
    r = skia.Rect(a[0], a[1], b[0], b[1])
    if hl > 0:
        glow(c, r.centerX(), r.centerY(), 180, GOLD, 0.6 * hl)
    c.drawRect(r, paint(GOLD, 0.25 + 0.75 * hl))
    c.drawRect(r, paint("cream", 0.9, stroke=3))
    return r


def data_file(c, x, y, s, p_read, t, label="YOUR BRAIN WAVES"):
    w, h = 520 * s, 640 * s
    r = skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 18 * s, 18 * s)
    c.drawRRect(r, paint("#E9E3F4"))
    c.drawRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 90 * s), paint(TEAL))
    text(c, label, x, y - h / 2 + 58 * s, font("extrabold", 34 * s), 1.0)
    for i in range(9):                                        # squiggly brain-wave lines -> readable words
        yy = y - h / 2 + 150 * s + i * 52 * s
        q = skia.Path(); q.moveTo(x - w / 2 + 40 * s, yy)
        for j in range(1, 30):
            q.lineTo(x - w / 2 + 40 * s + j * 15 * s, yy + math.sin(j * 1.9 + i + t * 3) * 12 * s * (1 - p_read))
        c.drawPath(q, paint("#4E1C5E", 0.7 * (1 - p_read), stroke=3 * s))
        if p_read > 0:
            ww = (180 + 220 * rng(i, 9)) * s
            c.drawRect(skia.Rect(x - w / 2 + 40 * s, yy - 6 * s, x - w / 2 + 40 * s + ww * p_read, yy + 6 * s),
                       paint("ink", 0.85 * p_read))


def poker_table(c, x, y, s, t):
    c.drawOval(skia.Rect(x - 520 * s, y - 220 * s, x + 520 * s, y + 220 * s), paint("#5A3A1E"))
    c.drawOval(skia.Rect(x - 480 * s, y - 190 * s, x + 480 * s, y + 190 * s), paint("#1F6B4A"))
    for i in range(7):
        cx_ = x - 200 * s + i * 60 * s
        for j in range(3 + i % 3):
            c.drawOval(skia.Rect(cx_ - 26 * s, y - j * 10 * s - 8 * s, cx_ + 26 * s, y - j * 10 * s + 8 * s),
                       paint(["coral", "cream", TEAL][i % 3]))
    for i in range(5):                                        # cards
        c.drawRect(skia.Rect(x + 180 * s + i * 40 * s, y - 60 * s, x + 215 * s + i * 40 * s, y - 10 * s), paint("cream"))
    for k, (ax, ay) in enumerate(((-560, 0), (560, 0), (0, -280))):     # empty chairs
        c.drawRect(skia.Rect(x + ax * s - 60 * s, y + ay * s - 60 * s, x + ax * s + 60 * s, y + ay * s + 60 * s),
                   paint("#2A1A3A"))
