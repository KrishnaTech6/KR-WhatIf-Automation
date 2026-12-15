"""Thumbnail for 'What If Gold Became Worthless Overnight?' (rules: brand/thumbnail_rules.md).
One thumbnail; text = the title; hero = a stack of gold bangles, the right half turned dull grey and crumbling, with a ₹0 tag."""
import math
import skia
from art import *  # noqa: F401,F403
from krwi.thumb import canvas, save, compare


def outline_text(c, s, x, y, size, color="cream", stroke=18, kind="extrabold"):
    f = font(kind, size)
    sh = paint("#000000", 0.55); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12))
    c.drawString(s, x + 6, y + 10, f, sh)
    c.drawString(s, x, y, f, paint("#120A24", stroke=stroke))
    c.drawString(s, x, y, f, paint(color))


def hero(c, cx, cy, s):
    sh = paint("#000000", 0.5); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26))
    c.drawOval(skia.Rect(cx - 560 * s, cy + 140 * s, cx + 560 * s, cy + 260 * s), sh)
    for i in range(6):
        x = cx - 330 * s + i * 132 * s
        # white sticker outline
        c.drawOval(skia.Rect(x - 208 * s, cy - 208 * s, x + 208 * s, cy + 208 * s), paint("#FFFFFF", stroke=14 * s))
    for i in range(6):
        x = cx - 330 * s + i * 132 * s
        bangle(c, x, cy, 200 * s, 200 * s, 30 * s, grey=0.62, t=0.0, seed=i)
    # crumbs falling from the grey half
    for i in range(70):
        r = rng(i, 3.3)
        fx = cx + 60 * s + rng(i, 1.7) * 360 * s
        fy = cy + 120 * s + r * 260 * s
        c.drawCircle(fx, fy, (4 + 9 * rng(i, 2.2)) * s, paint("#8E8A84" if i % 3 else "#E9B949", 0.9))


def thumb(c):
    lin(c, 0, 0, W, H, ["#3A0D1E", "#6E1630", "#0E3B4A"], [0, 0.55, 1])
    cx, cy = 1330, 520
    for i in range(18):
        a = i / 18 * 2 * math.pi
        p = skia.Path(); p.moveTo(cx, cy)
        p.lineTo(cx + math.cos(a - 0.08) * 1500, cy + math.sin(a - 0.08) * 1500)
        p.lineTo(cx + math.cos(a + 0.08) * 1500, cy + math.sin(a + 0.08) * 1500); p.close()
        c.drawPath(p, paint("#FFD27A", 0.14))
    glow(c, cx, cy, 760, "#FFB347", 0.9)
    glow(c, cx, cy, 320, "#FFF1C4", 0.55)
    hero(c, cx, cy, 1.05)
    c.save(); c.translate(1600, 200); c.scale(1.8, 1.8)
    price_tag(c, 0, 0, "₹0", 1.0, strike=1.0, rot=12)
    c.restore()
    outline_text(c, "WHAT IF", 60, 250, 120)
    outline_text(c, "GOLD", 60, 460, 230, "gold")
    outline_text(c, "BECAME", 60, 610, 120)
    outline_text(c, "WORTHLESS", 60, 780, 150, "#FF5A4E")
    outline_text(c, "OVERNIGHT?", 60, 930, 120)


if __name__ == "__main__":
    s, c = canvas()
    thumb(c)
    p = save(s, "THUMB.jpg")
    compare([p])
