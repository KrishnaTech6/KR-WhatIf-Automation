"""Thumbnail for 'What If You Never Felt Tired Again?' (rules: brand/thumbnail_rules.md): text = the title; hero = a man in
bed at 4 AM, eyes hugely, happily wide open, while everything about the scene says 'sleep'."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
os.environ.setdefault("KR_RUN", os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from krwi import ctx  # noqa: E402,F401
from art import *  # noqa: E402,F401,F403
from krwi.thumb import canvas, save, compare  # noqa: E402

P = skia.Path


def otext(c, s, x, y, size, color="#FFFFFF", stroke=26):
    f = font("extrabold", size)
    c.drawString(s, x + 6, y + 12, f, soft("#000000", 0.6, 14)); c.drawString(s, x, y, f, paint("#120A2E", stroke=stroke)); c.drawString(s, x, y, f, paint(color))


def swipe(c, x, y, w, h, color):
    c.save(); c.translate(x + w / 2, y); c.rotate(-1.6)
    p = P(); p.moveTo(-w / 2 - 24, -h / 2 + 14); p.quadTo(0, -h / 2 - 16, w / 2 + 30, -h / 2 + 4); p.lineTo(w / 2 + 6, -h / 6); p.lineTo(w / 2 + 34, h / 8); p.lineTo(w / 2 + 10, h / 2 - 6)
    p.quadTo(0, h / 2 + 18, -w / 2 - 30, h / 2 - 2); p.lineTo(-w / 2 - 6, h / 6); p.close()
    c.save(); c.translate(6, 12); c.drawPath(p, soft("#000000", 0.5, 14)); c.restore(); c.drawPath(p, paint(color)); c.restore()


def outlined(c, path, fill, w=16):
    """White sticker edge + soft shadow behind a shape."""
    c.save(); c.translate(10, 16); c.drawPath(path, soft("#05020F", 0.55, 18)); c.restore()
    c.drawPath(path, paint("#FFFFFF", stroke=w * 2)); c.drawPath(path, paint(fill))


def eye(c, x, y, r, lx, ly):
    c.drawOval(skia.Rect(x - r * 1.16, y - r * 0.6, x + r * 1.16, y + r * 1.42), paint("#7C4A5E", 0.60))           # the bags of eleven nights
    c.drawOval(skia.Rect(x - r * 1.08, y - r * 0.6, x + r * 1.08, y + r * 1.24), paint("#A8664F", 0.8))
    c.drawCircle(x, y, r, paint("#FFFFFF")); c.drawCircle(x, y, r, paint("#2A1438", stroke=9))
    for k in range(9):                                                                                                 # red veins
        a = k * math.tau / 9 + 0.35
        q = P(); q.moveTo(x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95); q.quadTo(x + math.cos(a + 0.22) * r * 0.8, y + math.sin(a + 0.22) * r * 0.8, x + math.cos(a + 0.04) * r * 0.62, y + math.sin(a + 0.04) * r * 0.62)
        c.drawPath(q, paint("#E0453A", 0.75, stroke=5))
    px, py = x + lx * r, y + ly * r
    c.drawCircle(px, py, r * 0.44, paint("#5B3216")); c.drawCircle(px, py, r * 0.25, paint("#0E0716")); c.drawCircle(px + r * 0.15, py - r * 0.17, r * 0.12, paint("#FFFFFF"))


def thumb(c):
    lin(c, 0, 0, W, H, ["#1A0B5E", "#4A1FA8", "#8E2FC0"], [0, 0.55, 1])
    cx, cy = 1370, 470
    for i in range(20):
        a = i / 20 * math.tau + 0.06
        p = P(); p.moveTo(cx, cy); p.lineTo(cx + math.cos(a - .075) * 1900, cy + math.sin(a - .075) * 1900); p.lineTo(cx + math.cos(a + .075) * 1900, cy + math.sin(a + .075) * 1900); p.close()
        c.drawPath(p, paint("#FFFFFF", 0.09))
    glow(c, cx, cy, 860, "#FFB52E", 0.95); glow(c, cx, cy - 20, 520, "#FFF0A8", 0.8)
    # pillow
    q = P(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(930, 330, 1850, 860), 150, 150)); outlined(c, q, "#DDE6FF")
    c.save(); c.clipPath(q, doAntiAlias=True); c.drawOval(skia.Rect(1010, 420, 1760, 1000), soft("#8FA2DE", 0.75, 60)); c.restore()
    # head
    hx, hy, R = 1375, 490, 312
    for sx in (-1, 1):
        e = P(); e.addOval(skia.Rect(hx + sx * R * 0.98 - 62, hy - 40, hx + sx * R * 0.98 + 62, hy + 118)); outlined(c, e, SKIN)
        c.drawOval(skia.Rect(hx + sx * R * 0.98 - 30, hy - 4, hx + sx * R * 0.98 + 30, hy + 84), paint("#A8664F"))
    hd = P(); hd.moveTo(hx - R, hy - 60); hd.cubicTo(hx - R, hy - 390, hx + R, hy - 390, hx + R, hy - 60); hd.cubicTo(hx + R, hy + 230, hx + 170, hy + 372, hx, hy + 372); hd.cubicTo(hx - 170, hy + 372, hx - R, hy + 230, hx - R, hy - 60); hd.close()
    outlined(c, hd, SKIN)
    c.save(); c.clipPath(hd, doAntiAlias=True)
    c.drawOval(skia.Rect(hx + 40, hy - 330, hx + 520, hy + 420), soft("#FFE2A0", 0.32, 50)); c.drawOval(skia.Rect(hx - 620, hy - 300, hx - 170, hy + 460), soft("#6A2F6B", 0.42, 60)); c.restore()
    hair = P(); hair.moveTo(hx - R - 14, hy - 60); hair.cubicTo(hx - R - 30, hy - 440, hx + R + 30, hy - 440, hx + R + 14, hy - 60); hair.cubicTo(hx + R - 30, hy - 190, hx + 210, hy - 236, hx + 130, hy - 214)
    hair.cubicTo(hx + 60, hy - 250, hx - 60, hy - 200, hx - 140, hy - 226); hair.cubicTo(hx - 220, hy - 230, hx - R + 26, hy - 180, hx - R - 14, hy - 60); hair.close(); c.drawPath(hair, paint("#1C1030"))
    for dx, h_, r_ in ((-170, 96, -18), (-60, 128, -4), (60, 118, 14), (170, 84, 30)):                                  # bed hair
        c.save(); c.translate(hx + dx, hy - 296 + abs(dx) * 0.22); c.rotate(r_); s_ = P(); s_.moveTo(-46, 24); s_.quadTo(-10, -h_ * 0.6, 14, -h_); s_.quadTo(30, -h_ * 0.4, 50, 24); s_.close(); c.drawPath(s_, paint("#1C1030")); c.restore()
    for sx in (-1, 1):                                                                                                 # raised brows
        b = P(); b.moveTo(hx + sx * 62, hy - 172); b.quadTo(hx + sx * 142, hy - 226, hx + sx * 236, hy - 164); c.drawPath(b, paint("#1C1030", stroke=30))
    eye(c, hx - 134, hy - 14, 124, -0.12, 0.02); eye(c, hx + 134, hy - 14, 124, -0.12, 0.02)
    n = P(); n.moveTo(hx - 10, hy + 90); n.quadTo(hx - 52, hy + 158, hx + 6, hy + 160); c.drawPath(n, paint("#8F5236", stroke=13))
    m = P(); m.moveTo(hx - 142, hy + 196); m.quadTo(hx, hy + 246, hx + 142, hy + 196); m.quadTo(hx + 118, hy + 330, hx, hy + 332); m.quadTo(hx - 118, hy + 330, hx - 142, hy + 196); m.close()
    c.drawPath(m, paint("#5E1220")); c.save(); c.clipPath(m, doAntiAlias=True); c.drawRect(skia.Rect(hx - 160, hy + 180, hx + 160, hy + 256), paint("#FFFFFF")); c.drawOval(skia.Rect(hx - 70, hy + 288, hx + 70, hy + 370), paint("#E8707A")); c.restore(); c.drawPath(m, paint("#3A0A18", stroke=8))
    # blanket pulled up to the chin, two hands holding it
    bl = P(); bl.moveTo(560, 1180); bl.cubicTo(640, 940, 860, 856, 1100, 868); bl.cubicTo(1260, 906, 1500, 906, 1650, 866); bl.cubicTo(1800, 850, 1920, 880, 2060, 930); bl.lineTo(2060, 1200); bl.close(); outlined(c, bl, "#17A7A0")
    c.save(); c.clipPath(bl, doAntiAlias=True)
    fold = P(); fold.moveTo(560, 1180); fold.cubicTo(640, 940, 860, 856, 1100, 868); fold.cubicTo(1260, 906, 1500, 906, 1650, 866); fold.cubicTo(1800, 850, 1920, 880, 2060, 930); c.drawPath(fold, paint("#E8FBF7", stroke=100))
    for k in range(5):
        w_ = P(); w_.moveTo(760 + k * 270, 990); w_.quadTo(800 + k * 270, 1040, 770 + k * 270, 1110); c.drawPath(w_, paint("#0E7E7A", 0.7, stroke=16))
    c.restore()
    for sx in (-1, 1):
        for k in range(4):
            xx = hx + sx * 250 - 66 + k * 44
            c.drawLine(xx, 872, xx, 940, paint("#FFFFFF", stroke=62))
        for k in range(4):
            xx = hx + sx * 250 - 66 + k * 44
            c.drawLine(xx, 872, xx, 940, paint("#8F5236", stroke=44)); c.drawLine(xx, 872, xx, 938, paint(SKIN, stroke=36))
    # alarm clock: 4 AM
    ax, ay, ar = 800, 800, 142
    for sx in (-1, 1):
        c.drawCircle(ax + sx * 92, ay - 122, 66, paint("#FFFFFF")); c.drawCircle(ax + sx * 92, ay - 122, 50, paint("#FFC52E")); c.drawLine(ax + sx * 70, ay + 104, ax + sx * 108, ay + 158, paint("#FFFFFF", stroke=52)); c.drawLine(ax + sx * 70, ay + 104, ax + sx * 108, ay + 158, paint("#B3121B", stroke=28))
    c.drawCircle(ax + 8, ay + 14, ar + 20, soft("#05020F", 0.5, 16)); c.drawCircle(ax, ay, ar + 18, paint("#FFFFFF")); c.drawCircle(ax, ay, ar, paint("#E0231F")); c.drawCircle(ax, ay, ar * 0.78, paint("#FFFDF2"))
    text(c, "4 AM", ax, ay + 24, font("extrabold", 74), 1.0, color="#1A0C28")
    # title
    X = 56
    otext(c, "WHAT IF YOU", X, 150, 118)
    f = font("extrabold", 146); w = text_w("NEVER FELT", f)
    otext(c, "NEVER FELT", X, 302, 124)
    f = font("extrabold", 196); w = text_w("TIRED", f); swipe(c, X, 432, w, 196, "#FFD21F"); c.drawString("TIRED", X, 504, f, paint("#1A0C28"))
    otext(c, "AGAIN?", X, 672, 138)


if __name__ == "__main__":
    s, c = canvas(); thumb(c); p = save(s, "THUMB.jpg"); compare([p])
