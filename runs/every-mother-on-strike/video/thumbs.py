"""Thumbnail for 'What If Every Mother in India Went on Strike?' (rules: brand/thumbnail_rules.md): text = the title;
hero = the mother, feet up behind her newspaper, beside a leaning tower of dirty steel plates."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
os.environ.setdefault("KR_RUN", os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from krwi import ctx  # noqa: E402,F401
from people import *  # noqa: E402,F401,F403
from krwi.thumb import canvas, save, compare  # noqa: E402


def otext(c, s, x, y, size, color="#FFFFFF", stroke=22):
    f = font("extrabold", size)
    sh = paint("#000000", 0.6); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.drawString(s, x + 6, y + 12, f, sh); c.drawString(s, x, y, f, paint("#160A08", stroke=stroke)); c.drawString(s, x, y, f, paint(color))


def swipe(c, x, y, w, h, color, seed=3):
    c.save(); c.translate(x + w / 2, y); c.rotate(-1.6)
    p = path(("M", -w / 2 - 24, -h / 2 + 14), ("Q", 0, -h / 2 - 16, w / 2 + 30, -h / 2 + 4), ("L", w / 2 + 6, -h / 6), ("L", w / 2 + 34, h / 8), ("L", w / 2 + 10, h / 2 - 6), ("Q", 0, h / 2 + 18, -w / 2 - 30, h / 2 - 2), ("L", -w / 2 - 6, h / 6), ("Z",))
    sh = paint("#000000", 0.5); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.save(); c.translate(6, 12); c.drawPath(p, sh); c.restore(); c.drawPath(p, paint(color)); c.restore()


def plates(c, x, y, n):
    """A leaning tower of dirty steel plates."""
    def d(k):
        for i in range(n):
            px, py, w = x + math.sin(i * 0.8) * 20 + i * i * 0.55, y - i * 33, 190 - (i % 3) * 22
            if i % 4 == 3:
                k.drawPath(path(("M", px - 80, py - 52), ("L", px + 80, py - 52), ("Q", px + 66, py + 12, 0 + px, py + 14), ("Q", px - 66, py + 12, px - 80, py - 52), ("Z",)), paint("#9BA3AB")); k.drawOval(skia.Rect(px - 82, py - 66, px + 82, py - 40), paint("#D98B2B"))
            else:
                k.drawOval(skia.Rect(px - w, py - 30, px + w, py + 30), paint("#8D959D")); k.drawOval(skia.Rect(px - w, py - 40, px + w, py + 18), paint("#CDD3D9")); k.drawOval(skia.Rect(px - w * .8, py - 32, px + w * .8, py + 8), paint("#B4BBC2"))
                k.drawOval(skia.Rect(px - w * .5, py - 24, px + w * .25, py), paint(["#C77A25", "#8E3B1E", "#7C8B2F"][i % 3]))
    cutout(c, d, border=9, shadow=(10, 14))
    for i in range(3):
        c.drawCircle(x + 90 + i * 34, y - n * 33 - 70 - (i % 2) * 34, 8, paint("#20140E"))


def thumb(c):
    lin(c, 0, 0, W, H, ["#5A0F12", "#C4321F", "#F28A1E"], [0, 0.5, 1])
    cx, cy = 1420, 470
    for i in range(20):
        a = i / 20 * 2 * math.pi
        c.drawPath(path(("M", cx, cy), ("L", cx + math.cos(a - .075) * 1900, cy + math.sin(a - .075) * 1900), ("L", cx + math.cos(a + .075) * 1900, cy + math.sin(a + .075) * 1900), ("Z",)), paint("#FFD25A", 0.2))
    glow(c, cx, cy, 720, "#FFE08A", 0.95)
    c.drawOval(skia.Rect(560, 1010, 1980, 1130), paint("#3A0A0A", 0.45))
    plates(c, 235, 1040, 11)
    mum_seated(c, 0.6, x=1370, y=1050, s=1.42, sign=False, look=(-0.7, 0.0), lid=0.3, brow=0.04, mouth="smirk", lower=0.18)
    x = 56
    otext(c, "WHAT IF EVERY", x, 168, 116)
    f = font("extrabold", 176); w = text_w("MOTHER", f)
    swipe(c, x, 278, w, 176, "#FFD21F"); c.drawString("MOTHER", x, 340, f, paint("#1A0C08"))
    otext(c, "IN INDIA WENT", x, 480, 104)
    f2 = font("extrabold", 128); w2 = text_w("ON STRIKE?", f2)
    swipe(c, x, 578, w2, 136, "#B3121B"); c.drawString("ON STRIKE?", x, 624, f2, paint("#FFFFFF"))


if __name__ == "__main__":
    s, c = canvas(); thumb(c); p = save(s, "THUMB.jpg"); compare([p])
