"""Thumbnail for 'What If You Could Understand Your Dog?' (rules: brand/thumbnail_rules.md).
One thumbnail; text = the title; hero = a brown dog looking up at you, inner eyebrows raised, a glowing speech
bubble bursting from its mouth; warm light burst behind, cool teal glow on the hero."""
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


def thumb(c):
    lin(c, 0, 0, W, H, ["#1E3A6E", "#6A2A6E", "#F2934C"], [0, 0.55, 1])
    cx, cy = 1330, 420
    for i in range(18):
        a = i / 18 * 2 * math.pi
        p = skia.Path(); p.moveTo(cx, cy)
        p.lineTo(cx + math.cos(a - 0.08) * 1600, cy + math.sin(a - 0.08) * 1600)
        p.lineTo(cx + math.cos(a + 0.08) * 1600, cy + math.sin(a + 0.08) * 1600); p.close()
        c.drawPath(p, paint("#FFD27A", 0.13))
    glow(c, cx, cy, 760, "#FFB347", 0.85)
    # the hero dog, sticker outline
    import art as A
    body, head, _ = A._dog_parts(1.0)
    c.save(); c.translate(1440, 1180); c.scale(1.4, 1.4)
    tp = skia.Path(); tp.moveTo(-200, -60); tp.cubicTo(-300, -70, -330, -170, -280, -240)
    for pth in (body, head):
        c.drawPath(pth, paint("#FFFFFF", stroke=26))
    c.drawPath(tp, paint("#FFFFFF", stroke=60))
    c.restore()
    dog(c, 1440, 1180, 1.4, look_up=1.0, glow_a=0.9, brow=1.0, t=0.0)
    # speech bubble bursting from the mouth
    bx, by = 1430, 170
    glow(c, bx, by, 260, "#7FE3FF", 0.7)
    bubble(c, bx, by, 660, 170, "I UNDERSTAND YOU", 1.0, tail=(1, 1), size=56)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx - 344, by - 99, bx + 344, by + 99), 52, 52), paint("#FFFFFF", stroke=10))
    outline_text(c, "WHAT IF YOU", 60, 250, 120)
    outline_text(c, "COULD", 60, 400, 130)
    outline_text(c, "UNDERSTAND", 60, 560, 140)
    outline_text(c, "YOUR DOG?", 60, 780, 190, "gold")


if __name__ == "__main__":
    s, c = canvas()
    thumb(c)
    p = save(s, "THUMB.jpg")
    compare([p])
