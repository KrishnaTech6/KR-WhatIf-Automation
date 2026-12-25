"""Topic drawings: buckets, pressure cooker, the ground cut open, tanker, tank wagons, borewell depth."""
import math

import skia
from krwi.art import *  # noqa: F401,F403
from krwi.art import W, H, paint, span, ease, ease_out, back_out, rng, text, font, col, glow
from krwi.doc import anton, YELLOW, RED, INK, WHITE

COLORS = ["#E23D3D", "#2F7DE1", "#26A65B", "#F2B705", "#E8661B", "#8E44AD", "#13A5B7", "#E0457B"]
WATER, WATER_L = "#2EA7E0", "#9BE1FF"
GHOST = "#FFFFFF"


def shade(h, k):
    h = h.lstrip("#"); v = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    v = [max(0, min(255, int(x * k if k <= 1 else x + (255 - x) * (k - 1)))) for x in v]
    return "#%02X%02X%02X" % tuple(v)


def hgrad(x0, x1, cols, stops=None):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(x0, 0), skia.Point(x1, 0)], [col(k) for k in cols], stops))


def vgrad(y0, y1, cols, stops=None):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(0, y0), skia.Point(0, y1)], [col(k) for k in cols], stops))


def soft_shadow(c, x, y, rx, ry, a=0.45):
    c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry),
               skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(255 * a)),
                          MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(1, ry * 0.7))))


def bucket(c, x, y, s=1.0, color="#2F7DE1", fill=0.0, t=0.0, a=1.0, ghost=False, handle=True, shadow=True, glass=False):
    """A plastic bucket standing on y (base). 200 wide at the rim, ~210 tall at s=1. fill 0..1 = water level."""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    body = skia.Path(); body.moveTo(-100, -200); body.lineTo(-72, -8)
    body.quadTo(-70, 6, -55, 8); body.quadTo(0, 20, 55, 8); body.quadTo(70, 6, 72, -8); body.lineTo(100, -200)
    body.quadTo(0, -176, -100, -200); body.close()
    if ghost:
        c.drawPath(body, paint(GHOST, 0.10)); c.drawPath(body, paint(GHOST, 0.55, stroke=4))
        c.drawOval(skia.Rect(-100, -222, 100, -178), paint(GHOST, 0.55, stroke=4))
    else:
        if shadow:
            soft_shadow(c, 0, 10, 95, 16)
        if handle:
            hp = skia.Path(); hp.moveTo(-96, -198); hp.cubicTo(-120, -110, 120, -110, 96, -198)
        c.drawPath(body, hgrad(-100, 100, [shade(color, 0.55), color, shade(color, 1.35), color, shade(color, 0.5)], [0, 0.22, 0.36, 0.62, 1]))
        if fill > 0 and glass:
            c.save(); c.clipPath(body, doAntiAlias=True)
            top = -8 - 180 * min(1, fill)
            w = skia.Path(); w.moveTo(-120, 30); w.lineTo(-120, top)
            for i in range(25):
                xx = -120 + i * 10; w.lineTo(xx, top + 4 * math.sin(xx / 22 + t * 4))
            w.lineTo(120, 30); w.close(); c.drawPath(w, paint(WATER, 0.55)); c.restore()
        for yy in (-150, -60):
            r = skia.Path(); k = 72 + (-yy) / 200 * 28
            r.moveTo(-k, yy); r.quadTo(0, yy + 22, k, yy); c.drawPath(r, paint(shade(color, 0.6), 0.5, stroke=4))
        c.drawOval(skia.Rect(-106, -226, 106, -174), hgrad(-106, 106, [shade(color, 0.7), shade(color, 1.5), shade(color, 0.7)]))
        c.drawOval(skia.Rect(-94, -219, 94, -181), paint(shade(color, 0.32)))
        if fill > 0.25 and not (glass and fill < 0.9):       # the water surface, rising towards the rim
            c.save(); e = skia.Path(); e.addOval(skia.Rect(-94, -219, 94, -181)); c.clipPath(e, doAntiAlias=True)
            dy = 26 * (1 - min(1, fill / 0.9)); c.drawOval(skia.Rect(-92, -216 + dy, 92, -183 + dy), hgrad(-92, 92, [WATER, WATER_L, WATER])); c.restore()
        if handle:
            c.drawPath(hp, paint("#D9DEE5", 0.95, stroke=6)); c.drawCircle(-96, -196, 8, paint("#9AA3AE")); c.drawCircle(96, -196, 8, paint("#9AA3AE"))
    if a < 1:
        c.restore()
    c.restore()


def cooker(c, x, y, s=1.0, t=0.0, open_=True, fill=0.0):
    """A steel pressure cooker without its lid (used as one more bucket)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    soft_shadow(c, 0, 8, 170, 20)
    steel = ["#6E7781", "#C9D1D9", "#F7FAFC", "#B8C1CB", "#7B858F", "#DDE3E9", "#5F6872"]
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(140, -165, 330, -125), 16, 16), vgrad(-165, -125, ["#3A3F47", "#15181D"]))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-190, -165, -140, -125), 12, 12), vgrad(-165, -125, ["#3A3F47", "#15181D"]))
    p = skia.Path(); p.addRoundRect(skia.Rect(-150, -185, 150, 8), 34, 34); c.drawPath(p, hgrad(-150, 150, steel))
    c.drawRect(skia.Rect(-150, -40, 150, -34), paint("#7B858F", 0.5))
    c.drawOval(skia.Rect(-160, -212, 160, -158), hgrad(-160, 160, steel)); c.drawOval(skia.Rect(-142, -204, 142, -166), paint("#2B3036"))
    if fill > 0:
        c.drawOval(skia.Rect(-138, -200, 138, -168), hgrad(-138, 138, [WATER, WATER_L, WATER]))
    c.restore()


def rain(c, t, w=W, h=H, n=170, a=0.5, slant=0.12):
    for i in range(n):
        sp = 1500 + 900 * rng(i, 3); L = 34 + 50 * rng(i, 5)
        y = (rng(i, 7) * h * 1.3 + t * sp) % (h * 1.25) - 100; x = rng(i, 9) * (w + 200) - y * slant
        c.drawLine(x, y, x - L * slant, y + L, paint("#CFEAFF", a * (0.35 + 0.65 * rng(i, 11)), stroke=1.6 + 1.6 * rng(i, 5)))


def drop(c, x, y, s=1.0, a=1.0):
    p = skia.Path(); p.moveTo(0, -30); p.cubicTo(8, -12, 20, 0, 20, 14); p.cubicTo(20, 28, 9, 34, 0, 34)
    p.cubicTo(-9, 34, -20, 28, -20, 14); p.cubicTo(-20, 0, -8, -12, 0, -30); p.close()
    c.save(); c.translate(x, y); c.scale(s, s); c.drawPath(p, vgrad(-30, 34, ["#E9F8FF", WATER])); c.drawCircle(-7, 14, 5, paint(WHITE, 0.8 * a)); c.restore()


def flat_block(c, x, y, w, h, color, seed=1, lit=0.6, cols=4, rows=6):
    """An apartment block standing on y."""
    c.drawRect(skia.Rect(x, y - h, x + w, y), hgrad(x, x + w, [shade(color, 1.12), color, shade(color, 0.72)]))
    c.drawRect(skia.Rect(x - 8, y - h - 14, x + w + 8, y - h), paint(shade(color, 0.6)))
    cw, rh = w / cols, h / rows
    for i in range(cols):
        for j in range(rows):
            xx, yy = x + i * cw + cw * 0.2, y - h + j * rh + rh * 0.22
            on = rng(i * 7 + j * 13 + seed, 3) < lit
            c.drawRect(skia.Rect(xx, yy, xx + cw * 0.6, yy + rh * 0.5), paint("#FFD98A" if on else "#2A3645"))
            c.drawRect(skia.Rect(xx - 4, yy + rh * 0.5, xx + cw * 0.6 + 4, yy + rh * 0.56), paint(shade(color, 0.6)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x + w * 0.62, y - h - 74, x + w * 0.88, y - h - 14), 8, 8), paint("#1B1E24"))   # roof tank


_SOIL = {}


def soil(c, w, y0, y1, water=1.0, t=0.0, wl0=None):
    """The ground cut open from y0 to y1: topsoil, clay, rock, then the water layer (0..1 full) in the lowest third."""
    key = (w, y0, y1)
    if key not in _SOIL:
        hh = int(y1 - y0); s = skia.Surface(int(w), hh); k = s.getCanvas()
        k.drawRect(skia.Rect(0, 0, w, hh), vgrad(0, hh, ["#8A5A33", "#7A4C2A", "#6A4226", "#4F3A2C", "#3E322B"], [0, .18, .4, .7, 1]))
        for f, am in ((0.012, .35), (0.09, .25)):
            k.drawRect(skia.Rect(0, 0, w, hh), skia.Paint(Shader=skia.PerlinNoiseShader.MakeFractalNoise(f * 0.35, f, 3, 5), Alphaf=am, BlendMode=skia.BlendMode.kOverlay))
        for i in range(int(w * hh / 9000)):
            x, y, r = rng(i, 2) * w, 30 + rng(i, 4) * (hh - 40), 4 + 15 * rng(i, 6) ** 2
            k.drawOval(skia.Rect(x - r * 1.4, y - r, x + r * 1.4, y + r), paint("#C9A47C" if rng(i, 8) > .5 else "#2E241E", 0.35))
        _SOIL[key] = s.makeImageSnapshot()
    c.drawImage(_SOIL[key], 0, y0)
    top = wl0 if wl0 is not None else y0 + (y1 - y0) * 0.62
    c.drawRect(skia.Rect(0, top, w, y1), paint("#1D1613", 0.72))                 # the space where the water sits
    for i in range(60):                                                         # cracked, dry bed
        x = rng(i, 21) * w; c.drawLine(x, y1, x + 40 * (rng(i, 22) - .5), y1 - 20 - 50 * rng(i, 23), paint("#8B6B52", 0.35, stroke=3))
    if water > 0:
        lvl = y1 - (y1 - top) * water
        p = skia.Path(); p.moveTo(0, y1); p.lineTo(0, lvl)
        for i in range(0, int(w) + 20, 20):
            p.lineTo(i, lvl + 6 * math.sin(i / 70 + t * 2.4) + 3 * math.sin(i / 31 - t * 3))
        p.lineTo(w, y1); p.close()
        c.drawPath(p, vgrad(lvl, y1, ["#5CC8F5", "#1F8FD0", "#0C5A96"]))
        for i in range(9):
            x = (rng(i, 31) * w + t * 20 * (1 + i % 3)) % w
            c.drawLine(x, lvl + 26 + 9 * i, x + 120, lvl + 26 + 9 * i, paint("#D8F4FF", 0.25, stroke=3))
    c.drawRect(skia.Rect(0, y0 - 10, w, y0 + 12), vgrad(y0 - 10, y0 + 12, ["#6B8F3A", "#4C6B28"]))


def pipe(c, x, y0, y1, w=22):
    c.drawRect(skia.Rect(x - w / 2, y0, x + w / 2, y1), hgrad(x - w / 2, x + w / 2, ["#5B6670", "#E4EAF0", "#8D98A3", "#454E57"]))
    for i in range(int((y1 - y0) // 150)):
        yy = y0 + 150 * (i + 1); c.drawRect(skia.Rect(x - w * 0.72, yy - 7, x + w * 0.72, yy + 7), paint("#3A424A"))


def wheel(c, x, y, r, rot):
    c.drawCircle(x, y, r, paint("#14161A")); c.drawCircle(x, y, r * 0.58, paint("#9BA4AE")); c.drawCircle(x, y, r * 0.2, paint("#3A424A"))
    for i in range(5):
        an = rot + i * 2 * math.pi / 5; c.drawCircle(x + math.cos(an) * r * .4, y + math.sin(an) * r * .4, r * .07, paint("#3A424A"))


def tanker(c, x, y, s=1.0, roll=0.0, label="WATER", lcol=WHITE):
    """An Indian water tanker, side on, standing on y; cab to the right."""
    c.save(); c.translate(x, y); c.scale(s, s)
    soft_shadow(c, 60, 4, 430, 22)
    c.drawRect(skia.Rect(-360, -96, 420, -70), paint("#23272E"))
    tank = skia.Path(); tank.addRoundRect(skia.Rect(-370, -300, 180, -92), 90, 90)
    c.drawPath(tank, vgrad(-300, -92, ["#BFE3F7", "#4FA8DE", "#1F6FB0", "#124A7E"], [0, .25, .7, 1]))
    c.drawRect(skia.Rect(-300, -286, 110, -276), paint(WHITE, 0.55))
    for xx in (-230, -90, 50):
        c.drawRect(skia.Rect(xx - 5, -300, xx + 5, -92), paint("#0E3C66", 0.6))
    text(c, label, -92, -166, anton(92), paint(lcol), "center")
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-140, -326, -60, -298), 6, 6), paint("#23272E"))
    cab = skia.Path(); cab.moveTo(200, -80); cab.lineTo(200, -290); cab.quadTo(202, -306, 220, -306); cab.lineTo(350, -306)
    cab.quadTo(384, -300, 396, -262); cab.lineTo(424, -170); cab.lineTo(424, -80); cab.close()
    c.drawPath(cab, hgrad(200, 424, ["#D65A12", "#FF8A2B", "#E06A17"]))
    win = skia.Path(); win.moveTo(272, -272); win.lineTo(348, -272); win.lineTo(382, -184); win.lineTo(272, -184); win.close()
    c.drawPath(win, vgrad(-272, -184, ["#1B2A38", "#3F627D"]))
    c.drawRect(skia.Rect(200, -132, 424, -120), paint(YELLOW)); c.drawCircle(410, -104, 12, paint("#FFF3B8"))
    for xx in (-270, -170, 310):
        wheel(c, xx, -44, 46, roll)
    c.restore()


def wagon(c, x, y, s=1.0, roll=0.0, color="#1F6FB0"):
    """One railway tank wagon full of water, standing on the rail y."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect(-215, -74, 215, -54), paint("#1B1F26"))
    p = skia.Path(); p.addRoundRect(skia.Rect(-200, -232, 200, -72), 76, 76)
    c.drawPath(p, vgrad(-232, -72, [shade(color, 1.75), shade(color, 1.2), color, shade(color, 0.55)], [0, .25, .65, 1]))
    c.drawRect(skia.Rect(-150, -222, 150, -214), paint(WHITE, 0.5)); c.drawRect(skia.Rect(-32, -254, 32, -228), paint("#1B1F26"))
    for xx in (-130, 0, 130):
        c.drawRect(skia.Rect(xx - 4, -232, xx + 4, -72), paint(shade(color, 0.45), 0.7))
    drop(c, 0, -150, 1.0)
    for xx in (-150, -96, 96, 150):
        wheel(c, xx, -26, 26, roll)
    c.drawLine(215, -62, 236, -62, paint("#1B1F26", stroke=10)); c.restore()


def grid(n, cols, x0, y0, dx, dy):
    return [(x0 + (i % cols) * dx, y0 + (i // cols) * dy) for i in range(n)]


def bubble(c, x, y, lines, p, size=62, tail=1):
    if p <= 0:
        return
    f = anton(size); w = max(f.measureText(s) for s in lines) + 80; h = len(lines) * size * 1.2 + 44; k = back_out(p)
    c.save(); c.translate(x, y); c.scale(k, k)
    b = skia.Path(); b.addRoundRect(skia.Rect(-w / 2, -h - 40, w / 2, -40), 26, 26)
    q = skia.Path(); q.moveTo(tail * 30, -44); q.lineTo(tail * 90, -44); q.lineTo(tail * 110, 6); q.close()
    c.drawPath(b, paint(WHITE)); c.drawPath(q, paint(WHITE))
    for i, s in enumerate(lines):
        text(c, s, 0, -h - 40 + 22 + size * (0.98 + i * 1.2), f, paint(INK), "center")
    c.restore()
