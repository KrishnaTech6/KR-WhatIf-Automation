"""Thumbnail (rules: brand/thumbnail_rules.md): text = the title; hero = a jet coming straight at you, and everyone it brought home."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
os.environ.setdefault("KR_RUN", os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from krwi import ctx  # noqa: E402,F401
from gulf import *  # noqa: E402,F401,F403
from krwi.thumb import canvas, save, compare  # noqa: E402


def blur(p, r):
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)); return p


def gp(cols, x0, y0, x1, y1, stops=None):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [paint(q).getColor() for q in cols], stops))


def otext(c, s, x, y, size, color="#FFFFFF", stroke=24):
    f = font("extrabold", size)
    c.drawString(s, x + 6, y + 12, f, blur(paint("#000000", 0.6), 14)); c.drawString(s, x, y, f, paint("#0B1330", stroke=stroke)); c.drawString(s, x, y, f, paint(color))


def swipe(c, x, y, w, h, color):
    c.save(); c.translate(x + w / 2, y); c.rotate(-1.6)
    p = path(("M", -w / 2 - 24, -h / 2 + 14), ("Q", 0, -h / 2 - 16, w / 2 + 30, -h / 2 + 4), ("L", w / 2 + 6, -h / 6), ("L", w / 2 + 34, h / 8), ("L", w / 2 + 10, h / 2 - 6), ("Q", 0, h / 2 + 18, -w / 2 - 30, h / 2 - 2), ("L", -w / 2 - 6, h / 6), ("Z",))
    c.save(); c.translate(6, 12); c.drawPath(p, blur(paint("#000000", 0.5), 14)); c.restore(); c.drawPath(p, paint(color)); c.restore()


def jet_front(c, x, y, s):
    """An airliner head-on, gear down, landing lights on."""
    def d(k):
        k.save(); k.translate(x, y); k.scale(s, s)
        k.drawPath(path(("M", -14, -120), ("L", -9, -430), ("L", 9, -430), ("L", 14, -120), ("Z",)), gp(["#7E1016", "#E2362F"], -14, 0, 14, 0))
        for sg in (-1, 1):
            k.drawPath(path(("M", sg * 90, -95), ("L", sg * 330, -150), ("L", sg * 332, -138), ("L", sg * 90, -62), ("Z",)), paint("#AEB9C9"))
            k.drawPath(path(("M", sg * 110, 45), ("L", sg * 900, -78), ("L", sg * 925, -150), ("L", sg * 938, -148), ("L", sg * 915, -58), ("L", sg * 120, 118), ("Z",)), gp(["#F4F7FB", "#8796AD"], 0, -100, 0, 120))
            ex = sg * 355
            k.drawCircle(ex, 92, 92, gp(["#FFFFFF", "#8493A9"], 0, 0, 0, 184)); k.drawCircle(ex, 92, 74, paint("#141B2E"))
            for a in range(18):
                an = a / 18 * 2 * math.pi; k.drawLine(ex, 92, ex + 70 * math.cos(an), 92 + 70 * math.sin(an), paint("#55637C", stroke=5))
            k.drawCircle(ex, 92, 20, paint("#D7DEE8"))
            k.drawLine(sg * 175, 80, sg * 175, 235, paint("#3A4458", stroke=18)); k.drawRRect(rr(sg * 175 - 46, 205, sg * 175 - 6, 285, 14), paint("#161A24")); k.drawRRect(rr(sg * 175 + 6, 205, sg * 175 + 46, 285, 14), paint("#161A24"))
        k.drawCircle(0, 0, 178, gp(["#FFFFFF", "#F2F5FA", "#7C8BA3"], 0, -178, 0, 178, [0, 0.5, 1]))
        k.drawCircle(-50, -128, 26, blur(paint("#FFFFFF", 0.9), 12))
        k.drawPath(path(("M", -112, -48), ("Q", -98, -100, -8, -106), ("L", -8, -58), ("Z",)), gp(["#0E1830", "#3F6FA8"], 0, -110, 0, -40)); k.drawPath(path(("M", 112, -48), ("Q", 98, -100, 8, -106), ("L", 8, -58), ("Z",)), gp(["#0E1830", "#3F6FA8"], 0, -110, 0, -40))
        k.drawLine(0, 165, 0, 255, paint("#3A4458", stroke=15)); k.drawRRect(rr(-30, 230, -4, 292, 10), paint("#161A24")); k.drawRRect(rr(4, 230, 30, 292, 10), paint("#161A24"))
        k.restore()
    cutout(c, d, border=11, shadow=(12, 20))
    for lx in (-150, 150, 0):
        glow(c, x + lx * s, y + (40 if lx else 120) * s, 74 * s, "#FFD56A", 1.0); c.drawCircle(x + lx * s, y + (40 if lx else 120) * s, 15 * s, paint("#FFFFFF"))


def thumb(c):
    lin(c, 0, 0, W, H, ["#0B2A6B", "#1C6FC4", "#F6A623"], [0, 0.45, 1])
    cx, cy = 1330, 400
    for i in range(20):
        a = i / 20 * 2 * math.pi
        c.drawPath(path(("M", cx, cy), ("L", cx + math.cos(a - .075) * 1900, cy + math.sin(a - .075) * 1900), ("L", cx + math.cos(a + .075) * 1900, cy + math.sin(a + .075) * 1900), ("Z",)), paint("#FFE08A", 0.17))
    glow(c, cx, cy, 760, "#FFE7A0", 0.95)
    c.drawRect(skia.Rect(0, 905, W, H), gp(["#E98A1F", "#8E3B12"], 0, 905, 0, H))
    for (y, s, n, x0, x1) in ((905, 0.46, 20, 800, 1960), (975, 0.68, 13, 800, 1960), (1065, 0.62, 10, 20, 760), (1085, 1.0, 8, 790, 1690)):
        for i in range(n):
            x = x0 + (i + 0.5 * rng(i, 4)) * (x1 - x0) / n
            traveller(c, x, y, s, 0.6, int(y) + i * 5 + i // 3)
    jet_front(c, 1360, 420, 0.92)
    x = 56
    otext(c, "WHAT IF EVERY", x, 170, 102)
    f = font("extrabold", 178); w = text_w("INDIAN", f)
    swipe(c, x, 278, w, 176, "#FFD21F"); c.drawString("INDIAN", x, 340, f, paint("#10204A"))
    otext(c, "IN THE GULF", x, 482, 112)
    f2 = font("extrabold", 124); w2 = text_w("CAME HOME", f2)
    swipe(c, x, 588, w2, 138, "#C4161C"); c.drawString("CAME HOME", x, 632, f2, paint("#FFFFFF"))
    otext(c, "TOMORROW?", x, 778, 116, color="#FFD21F")


if __name__ == "__main__":
    s, c = canvas(); thumb(c); p = save(s, "THUMB.jpg"); compare([p])
