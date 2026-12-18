"""Thumbnail for 'What If You Could Read Anyone's Mind?' (rules: brand/thumbnail_rules.md).
One thumbnail; text = the title; hero = a faceless head in profile, skull see-through and glowing, a bright ribbon of
thought-text streaming out of it; warm light burst behind, cool hero."""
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
    lin(c, 0, 0, W, H, ["#2A0E4A", "#7A1F5C", "#E76F51"], [0, 0.55, 1])
    cx, cy = 1250, 640
    for i in range(18):
        a = i / 18 * 2 * math.pi
        p = skia.Path(); p.moveTo(cx, cy - 200)
        p.lineTo(cx + math.cos(a - 0.08) * 1500, cy - 200 + math.sin(a - 0.08) * 1500)
        p.lineTo(cx + math.cos(a + 0.08) * 1500, cy - 200 + math.sin(a + 0.08) * 1500); p.close()
        c.drawPath(p, paint("#FFD27A", 0.12))
    glow(c, cx, cy - 200, 760, "#FFB347", 0.8)
    for i in range(4):
        x = 820 + i * 150
        c.drawPath(head_path(x, 1000, 0.28), paint("#1A0A2A", 0.8))
    hp = head_path(cx, cy, 1.25)
    c.drawPath(hp, paint("#FFFFFF", stroke=24))
    mind_head(c, cx, cy, 1.25, 1.2, glow_a=1.0, ring=0.0)
    # one thought ribbon curving up and right into the words
    q = skia.Path(); q.moveTo(cx + 10, cy - 230)
    q.cubicTo(cx + 40, cy - 420, cx + 200, cy - 430, cx + 330, cy - 470)
    c.drawPath(q, paint("#0A1830", 0.4, stroke=46))
    c.drawPath(q, paint("#7FE3FF", 0.95, stroke=22))
    glow(c, cx + 10, cy - 240, 120, "#7FE3FF", 0.7)
    for i, w in enumerate(["I know", "what you're", "thinking..."]):
        x, y = 1480 + i * 20, 150 + i * 92
        tw = len(w) * 33
        r = skia.RRect.MakeRectXY(skia.Rect(x - 18, y - 58, x + tw + 18, y + 18), 18, 18)
        c.drawRRect(r, paint("#FFFFFF", stroke=8))
        c.drawRRect(r, paint("#BFEAF2"))
        c.drawString(w, x, y, font("extrabold", 58), paint("ink"))
    outline_text(c, "WHAT IF YOU", 60, 260, 118)
    outline_text(c, "COULD READ", 60, 410, 128)
    outline_text(c, "ANYONE'S", 60, 580, 150)
    outline_text(c, "MIND?", 60, 800, 230, "gold")


if __name__ == "__main__":
    s, c = canvas()
    thumb(c)
    p = save(s, "THUMB.jpg")
    compare([p])
