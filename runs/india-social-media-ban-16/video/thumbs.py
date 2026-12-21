"""Thumbnail for 'What If India Banned Social Media for Under-16s?' (rules: brand/thumbnail_rules.md).
One thumbnail; text = the title; hero = a big phone with a photo feed, a red UNDER 16 tape slapped across it,
a faceless teen hand reaching in from the edge. Run: KR_RUN=runs/<slug> python3 runs/<slug>/video/thumbs.py"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
os.environ.setdefault("KR_RUN", os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from krwi import ctx  # noqa: E402,F401
import skia  # noqa: E402
from art import *  # noqa: E402,F401,F403
from krwi.thumb import canvas, save, compare  # noqa: E402


def outline_text(c, s, x, y, size, color="cream", stroke=18, kind="extrabold"):
    f = font(kind, size)
    sh = paint("#000000", 0.55); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12))
    c.drawString(s, x + 6, y + 10, f, sh)
    c.drawString(s, x, y, f, paint("#120A24", stroke=stroke))
    c.drawString(s, x, y, f, paint(color))


def hero_phone(c, cx, cy, s):
    w, h = 420 * s, 820 * s
    sh = paint("#000000", 0.5); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 28))
    c.save(); c.translate(cx, cy); c.rotate(8)
    c.drawRRect(rr(-w / 2 + 20, -h / 2 + 30, w / 2 + 20, h / 2 + 30, 60 * s), sh)
    c.drawRRect(rr(-w / 2 - 16, -h / 2 - 16, w / 2 + 16, h / 2 + 16, 70 * s), paint("#FFFFFF"))
    c.drawRRect(rr(-w / 2, -h / 2, w / 2, h / 2, 56 * s), paint("#15151C"))
    c.drawRRect(rr(-w / 2 + 22 * s, -h / 2 + 26 * s, w / 2 - 22 * s, h / 2 - 26 * s, 36 * s), paint("#F7F3EA"))
    cols = ["#E07A5F", "#3D5A80", "#81B29A", "#F2CC8F", "#C0392B", "#6C3483", "#2E8B57", "#D4A017", "#98C1D9",
            "#E9C46A", "#264653", "#F4A261"]
    g = 112 * s
    for i in range(12):
        x = -g + (i % 3) * g
        y = -230 * s + (i // 3) * g
        c.drawRect(skia.Rect(x - g / 2 + 5, y - g / 2 + 5, x + g / 2 - 5, y + g / 2 - 5), paint(cols[i]))
    c.drawCircle(-120 * s, -330 * s, 30 * s, paint("#E07A5F"))
    c.drawRect(skia.Rect(-70 * s, -344 * s, 130 * s, -318 * s), paint(INK, 0.5))
    for i in range(2):
        c.drawCircle(-110 * s + i * 60 * s, 330 * s, 18 * s, paint(INK, 0.35))
    # glow from the screen
    c.restore()
    # the red tape across the phone
    c.save(); c.translate(cx, cy + 20 * s); c.rotate(-14)
    tw, th = 760 * s, 150 * s
    c.drawRect(skia.Rect(-tw / 2 + 10, -th / 2 + 14, tw / 2 + 10, th / 2 + 14), sh)
    c.drawRect(skia.Rect(-tw / 2, -th / 2, tw / 2, th / 2), paint("#D32F2F"))
    halftone(c, skia.Path().addRect(skia.Rect(-tw / 2, -th / 2, tw / 2, th / 2)), "#000000", 0.15)
    outline_text(c, "UNDER 16", -text_w("UNDER 16", font("extrabold", 108 * s)) / 2, 38 * s, 108 * s, "cream", stroke=10)
    c.restore()


def thumb(c):
    lin(c, 0, 0, W, H, ["#0E2A5C", "#2B1460", "#7A1E5A"], [0, 0.55, 1])
    cx, cy = 1500, 520
    for i in range(18):
        a = i / 18 * 2 * math.pi
        p = skia.Path(); p.moveTo(cx, cy)
        p.lineTo(cx + math.cos(a - 0.08) * 1400, cy + math.sin(a - 0.08) * 1400)
        p.lineTo(cx + math.cos(a + 0.08) * 1400, cy + math.sin(a + 0.08) * 1400); p.close()
        c.drawPath(p, paint("#FFB347", 0.16))
    glow(c, cx, cy, 650, "#FF8A3D", 0.9)
    glow(c, cx, cy, 280, "#BFF4FF", 0.55)
    hero_phone(c, cx, cy + 10, 1.0)
    x = 60
    outline_text(c, "WHAT IF INDIA", x, 210, 112)
    outline_text(c, "BANNED", x, 370, 150)
    outline_text(c, "SOCIAL MEDIA", x, 520, 126)
    outline_text(c, "FOR", x, 700, 120)
    outline_text(c, "UNDER-16s?", x + text_w("FOR ", font("extrabold", 120)), 700, 120, "gold")


if __name__ == "__main__":
    s, c = canvas()
    thumb(c)
    p = save(s, "THUMB.jpg")
    compare([p])
    print(p)
