"""Thumbnail (rules: brand/thumbnail_rules.md): text = the title. Hero = one last drop on a steel tap, all of India
inside it, over empty buckets on cracked ground. Cool drop against a hot, dry background."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
os.environ["KR_RUN"] = os.path.abspath(os.path.join(HERE, ".."))
from krwi import ctx  # noqa: E402,F401
from art import *  # noqa: E402,F401,F403
from krwi.art import india_map, text_w  # noqa: E402
from krwi.thumb import canvas, save, compare  # noqa: E402


def blur(col_, a, r):
    p = paint(col_, a); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)); return p


def otext(c, s, x, y, size, color="#FFFFFF", stroke=24):
    f = font("extrabold", size)
    c.drawString(s, x + 6, y + 12, f, blur("#000000", 0.6, 14)); c.drawString(s, x, y, f, paint("#1A0905", stroke=stroke)); c.drawString(s, x, y, f, paint(color))


def drop_path(cx, top, bot, w):
    p = skia.Path(); h = bot - top; p.moveTo(cx, top)
    p.cubicTo(cx + w * .16, top + h * .24, cx + w, top + h * .42, cx + w, top + h * .66)
    p.cubicTo(cx + w, top + h * .87, cx + w * .55, bot, cx, bot); p.cubicTo(cx - w * .55, bot, cx - w, top + h * .87, cx - w, top + h * .66)
    p.cubicTo(cx - w, top + h * .42, cx - w * .16, top + h * .24, cx, top); p.close(); return p


def tap(c, cx, y):
    """A chrome tap from the right edge; the mouth is centred on cx, its lip at y."""
    st = ["#4B545D", "#C9D1D9", "#FFFFFF", "#AEB8C2", "#5D6770", "#DDE4EA", "#3E464E"]
    body = skia.Path(); body.moveTo(cx - 78, y); body.lineTo(cx - 78, y - 80); body.cubicTo(cx - 78, y - 215, cx + 10, y - 245, cx + 130, y - 245)
    body.lineTo(2000, y - 245); body.lineTo(2000, y - 95); body.lineTo(cx + 165, y - 95); body.quadTo(cx + 78, y - 95, cx + 78, y - 40); body.lineTo(cx + 78, y); body.close()
    c.drawPath(body, paint(WHITE, stroke=26)); c.drawPath(body, vgrad(y - 245, y - 40, st))
    c.save(); c.clipPath(body, doAntiAlias=True); c.drawRect(skia.Rect(cx - 80, y - 150, cx + 80, y), hgrad(cx - 78, cx + 78, st)); c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 92, y - 34, cx + 92, y + 8), 12, 12), hgrad(cx - 92, cx + 92, st))
    c.drawRect(skia.Rect(cx + 235, y - 330, cx + 305, y - 240), hgrad(cx + 235, cx + 305, st))


def thumb(c):
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, H, ["#7A1208", "#D8431A", "#FF9A1F", "#FFC04A"], [0, .4, .78, 1]))
    cx, cy = 1385, 560
    for i in range(22):
        a = i / 22 * 2 * math.pi; p = skia.Path(); p.moveTo(cx, cy)
        for s in (-.07, .07):
            p.lineTo(cx + math.cos(a + s) * 1900, cy + math.sin(a + s) * 1900)
        p.close(); c.drawPath(p, paint("#FFE27A", 0.22))
    glow(c, cx, cy, 760, "#FFF0B0", 1.0)
    c.drawRect(skia.Rect(0, 930, W, H), vgrad(930, H, ["#8A4A22", "#4A2210"]))                       # cracked ground
    for i in range(70):
        x, y = rng(i, 2) * W, 940 + rng(i, 3) * 140; q = skia.Path(); q.moveTo(x, y)
        for k in range(3):
            x += 60 * (rng(i * 3 + k, 5) - .4); y += 34 * (rng(i * 3 + k, 6) - .3); q.lineTo(x, y)
        c.drawPath(q, paint("#241006", 0.8, stroke=6))
    for x, s, k in ((150, 1.1, 0), (395, 1.15, 1), (640, 1.1, 3), (875, 1.05, 2)):                    # empty buckets
        bucket(c, x, 1050, s, COLORS[k], 0.0)
    tap(c, cx, 178); d = drop_path(cx, 168, 1010, 330)
    c.save(); c.translate(10, 18); c.drawPath(d, blur("#3A0A00", 0.55, 26)); c.restore()
    c.drawPath(d, paint(WHITE, stroke=26))
    c.drawPath(d, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(cx - 90, 560), 560, [col("#BFF0FF"), col("#35B4F0"), col("#0B5FB0"), col("#063A78")], [0, .4, .8, 1])))
    c.saveLayer(None, None); india_map(c, cx - 22, 690, 14.8); c.restore()
    c.drawPath(d, paint("#FFFFFF", 0.10)); hl = skia.Path(); hl.moveTo(cx - 262, 770); hl.cubicTo(cx - 290, 620, cx - 215, 500, cx - 135, 405); c.drawPath(hl, paint(WHITE, 0.9, stroke=30))
    x = 56
    otext(c, "WHAT IF INDIA", x, 190, 124); otext(c, "RAN OUT OF", x, 335, 124)
    f = font("extrabold", 118); w = text_w("GROUNDWATER?", f)
    c.save(); c.translate(x + w / 2, 455); c.rotate(-1.5); c.drawRect(skia.Rect(-w / 2 - 22, -70, w / 2 + 30, 92), blur("#000000", 0.5, 14)); c.drawRect(skia.Rect(-w / 2 - 30, -84, w / 2 + 24, 78), paint("#FFD21F")); c.drawString("GROUNDWATER?", -w / 2 - 4, 40, f, paint("#1A0905")); c.restore()


if __name__ == "__main__":
    s, c = canvas(); thumb(c); compare([save(s)])
