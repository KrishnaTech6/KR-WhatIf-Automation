"""Thumbnail for 'What If You Couldn't Feel Pain?' (rules: brand/thumbnail_rules.md): text = the title; hero = a bare
hand resting on a red-hot tawa, smoke pouring up, and a man smiling as if nothing is happening."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
os.environ.setdefault("KR_RUN", os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from krwi import ctx  # noqa: E402,F401
from sets import *  # noqa: E402,F401,F403
from krwi.thumb import canvas, save, compare  # noqa: E402


def otext(c, s, x, y, size, color="#FFFFFF", stroke=24):
    f = font("extrabold", size)
    sh = paint("#000000", 0.6); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.drawString(s, x + 6, y + 12, f, sh); c.drawString(s, x, y, f, paint("#160A08", stroke=stroke)); c.drawString(s, x, y, f, paint(color))


def swipe(c, x, y, w, h, color):
    c.save(); c.translate(x + w / 2, y); c.rotate(-1.6)
    p = path(("M", -w / 2 - 24, -h / 2 + 14), ("Q", 0, -h / 2 - 16, w / 2 + 30, -h / 2 + 4), ("L", w / 2 + 6, -h / 6), ("L", w / 2 + 34, h / 8), ("L", w / 2 + 10, h / 2 - 6), ("Q", 0, h / 2 + 18, -w / 2 - 30, h / 2 - 2), ("L", -w / 2 - 6, h / 6), ("Z",))
    sh = paint("#000000", 0.5); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.save(); c.translate(6, 12); c.drawPath(p, sh); c.restore(); c.drawPath(p, paint(color)); c.restore()


def thumb(c):
    t = 0.62
    lin(c, 0, 0, W, H, ["#062B45", "#0E6E86", "#39B6B0"], [0, 0.5, 1])
    cx, cy = 1330, 640
    for i in range(20):
        a = i / 20 * 2 * math.pi
        c.drawPath(path(("M", cx, cy), ("L", cx + math.cos(a - .075) * 1900, cy + math.sin(a - .075) * 1900), ("L", cx + math.cos(a + .075) * 1900, cy + math.sin(a + .075) * 1900), ("Z",)), paint("#FFFFFF", 0.10))
    glow(c, cx, cy + 60, 820, "#FFB54A", 0.95); glow(c, cx, cy + 120, 460, "#FF5A1F", 0.75)
    you(c, 1640, 455, 1.52, t, look=(-.75, .35), mouth="smile", tilt=-5)
    x, ty, rx, ry = 1240, 850, 640, 176
    fires(c, [(598, 1040, .9), (520, 1064, .62), (1846, 1010, 1.25)], t, h=330)
    cutout(c, lambda k: (k.drawPath(path(("M", x - rx, ty), ("C", x - rx, ty + ry * 1.5, x + rx, ty + ry * 1.5, x + rx, ty), ("Z",)), paint("#1E1B1A")), k.drawOval(rect(x - rx, ty - ry, x + rx, ty + ry), paint("#35302E"))), border=12, shadow=(10, 16))
    for z, col_ in ((.94, "#7E1F18"), (.80, "#C4321F"), (.60, "#F0701E"), (.40, "#FFB02E"), (.22, "#FFE27A")):
        c.drawOval(rect(x - rx * z, ty - ry * z, x + rx * z, ty + ry * z), paint(col_))
    puffs(c, 960, 760, t, n=9, rise=560, r=74, a=1.0, drift=60, seed=2); puffs(c, 1160, 740, t + 1.1, n=6, rise=420, r=54, a=.95, seed=5)
    hx, hy = 1040, ty - 6

    def d(k):
        s_, w_ = (1424, 580), (hx + 262, hy + 6); e = elbow(s_, w_, 250, 170, 1)
        taper(k, e, w_, 150, 118, SK); taper(k, s_, e, 176, 154, SK); m = (s_[0] + (e[0] - s_[0]) * .62, s_[1] + (e[1] - s_[1]) * .62); taper(k, s_, m, 206, 188, SHIRT)
        st(k, "back", hx + 290, hy + 6, 620, rot=-88, kx=.80, ay=.95, border=0)
    cutout(c, d, border=13, shadow=(10, 18))
    p = skia.Path(); p.addOval(rect(hx - 110, hy - 118, hx + 160, hy + 46)); c.drawPath(p, paint("#FF4B1F", .5)); halftone(c, p, "#8E1B14", .55, step=20)
    X = 52
    otext(c, "WHAT IF YOU", X, 176, 128)
    f = font("extrabold", 150); w = text_w("COULDN'T", f); swipe(c, X, 300, w, 156, "#B3121B"); c.drawString("COULDN'T", X, 354, f, paint("#FFFFFF"))
    otext(c, "FEEL", X, 520, 150)
    f = font("extrabold", 212); w = text_w("PAIN?", f); swipe(c, X, 672, w, 210, "#FFD21F"); c.drawString("PAIN?", X, 748, f, paint("#1A0C08"))


if __name__ == "__main__":
    s, c = canvas(); thumb(c); p = save(s, "THUMB.jpg"); compare([p])
