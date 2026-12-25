"""What If India Ran Out of Groundwater? Documentary look: real clips + bucket animation. Every number is shown in buckets."""
import math

import skia
from krwi.lib import *  # noqa: F401,F403
from krwi.doc import *  # noqa: F401,F403
from krwi.doc import shadow, low_shade, draw_headline, draw_tag, anton, backdrop, light_bg, YELLOW, RED, INK, WHITE
from krwi.broll import _draw as draw_clip
from art import *  # noqa: F401,F403
from people import mum_half

HK, D1, D3, W2, M3, TW, RN = "hook", "day_one", "day_three", "week_two", "month_three", "the_twist", "the_rain"


def doc(fn, name=None):
    fn.kind = "doc"
    if name:
        fn.__name__ = name
    return fn


# the crowd of buckets under the tap: (x, base y, scale, colour index)
CROWD = [(150, 905, .92, 5), (400, 890, .88, 3), (1330, 890, .88, 0), (1560, 900, .9, 6), (1790, 895, .92, 2),
         (270, 1010, 1.18, 0), (560, 1020, 1.2, 1), (1390, 1015, 1.18, 3), (1690, 1020, 1.22, 7),
         (60, 1110, 1.3, 2), (400, 1120, 1.35, 4), (1210, 1115, 1.25, 1), (1530, 1125, 1.35, 5), (1840, 1115, 1.3, 0)]


def crowd(c, t, fill=0.0, cook=0.0):
    for i, (x, y, s, k) in enumerate(CROWD):
        bucket(c, x, y, s, COLORS[k], fill * (0.75 + 0.35 * rng(i, 3)), t)
    cooker(c, 900, 1055, 1.15, t, fill=cook)


def crop(name, start, k, cx, cy):
    """A clip zoomed in on one part of the frame."""
    base = clip(name, start=start)
    def f(c, t, t0):
        c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy); base(c, t, t0); c.restore()
    f.kind, f.clip, f.__name__ = "broll", name, "crop:" + name
    return f


def s_open(c, t, t0):
    """Frame 0: one drop left on the tap, and every bucket in the house under it."""
    draw_clip(c, "tap_drop", t, 0, W, H, 20.0, 1.0, (1.0, 1.05), 0.5, True, 6.0)
    low_shade(c, 1.0, top=0.45, k=0.55)
    crowd(c, t)
    q = (t * 0.9) % 1.0
    drop(c, 930, 628 + 210 * q * q, 1.25, 1 - q * 0.4)


def _wash_area(c, t):
    """The tap corner of an Indian home: tiles, a pipe, a wet floor."""
    c.drawRect(skia.Rect(0, 0, W, 800), vgrad(0, 800, ["#F6E3BF", "#EFCF9B"])); c.drawRect(skia.Rect(0, 380, W, 800), paint("#BFE0E2"))
    for i in range(17):
        c.drawLine(i * 120, 380, i * 120, 800, paint("#8FBEC2", 0.9, stroke=4))
    for j in range(4):
        c.drawLine(0, 380 + j * 120, W, 380 + j * 120, paint("#8FBEC2", 0.9, stroke=4))
    c.drawRect(skia.Rect(0, 366, W, 384), paint("#4E8F95")); c.drawRect(skia.Rect(0, 800, W, H), vgrad(800, H, ["#A9B7B9", "#7C8B8E"]))
    for x, y, r in ((500, 905, 190), (1250, 960, 260), (1700, 890, 170)):
        c.drawOval(skia.Rect(x - r, y - r * .13, x + r, y + r * .13), paint("#D5F0FA", 0.4))


def _tap_stream(c, x, y, t, flow, floor):
    """Wall tap at (x, y) = its mouth; `flow` 1 = full, near 0 = a thread."""
    st = ["#7B858F", "#F2F6F9", "#C2CBD3", "#6A747D"]
    c.drawRect(skia.Rect(x + 60, y - 88, W, y - 44), vgrad(y - 88, y - 44, st)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 30, y - 92, x + 90, y - 36), 24, 24), vgrad(y - 92, y - 36, st))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 30, y - 70, x + 28, y), 14, 14), hgrad(x - 30, x + 28, st)); c.drawRect(skia.Rect(x + 34, y - 130, x + 52, y - 90), paint("#8D98A3")); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 8, y - 152, x + 94, y - 124), 13, 13), vgrad(y - 152, y - 124, st))
    w = 4 + 34 * flow; wob = 3 * math.sin(t * 23)
    p = skia.Path(); p.moveTo(x - w / 2, y); p.quadTo(x - w / 2 + wob, (y + floor) / 2, x - w * .42, floor); p.lineTo(x + w * .42, floor); p.quadTo(x + w / 2 + wob, (y + floor) / 2, x + w / 2, y); p.close()
    c.drawPath(p, hgrad(x - w / 2, x + w / 2, ["#58BDE8", "#E9F9FF", "#7FD0F2"]))
    for i in range(int(8 * flow) + 2):
        r = (t * 2.6 + rng(i, 3)) % 1; c.drawCircle(x + (rng(i, 5) - .5) * 190 * r, floor - 80 * math.sin(math.pi * r) * flow, 7 * flow + 2, paint("#BFEAFB", 0.9 * (1 - r)))


def s_shout(c, t, t0):
    """Frame 0: water's still coming, but it's going thin, and she's shouting for every bucket in the house."""
    k = 1 + 0.045 * ease(span(t, 0, 3.0)); c.save(); c.translate(500, 420); c.scale(k, k); c.translate(-500, -420)
    _wash_area(c, t); fl = 0.8 - 0.35 * span(t, 0, 3.0)
    for x, y, s_, i in ((1130, 860, .95, 3), (1800, 870, .95, 2)):
        bucket(c, x, y, s_, COLORS[i], 0.0, t)
    _tap_stream(c, 1490, 440, t, fl, 740); bucket(c, 1490, 930, 1.35, COLORS[1], 0.45 + 0.15 * t, t)
    cooker(c, 1665, 1060, 0.72, t); bucket(c, 1190, 1050, 1.3, COLORS[0], 0.0, t)
    mum_half(c, 470, 1085, 1.36, t, "shout", (0.85, 0.25), 0.0, 0.12, "cup", "point", -4)
    for i in range(5):                                                     # the shout
        a = math.radians(-34 + i * 15); r = 215 + 26 * abs(math.sin(t * 9)); x, y = 545 + r * math.cos(a), 400 + r * math.sin(a)
        c.drawLine(x, y, x + 74 * math.cos(a), y + 74 * math.sin(a), paint(RED, 0.95, stroke=15))
    c.restore()
    draw_headline(c, ["FILL EVERY", "*BUCKET!"], 1.0, 860, 330, 150)
    if t > T(HK, "waters") - 0.1:
        draw_tag(c, "THE WATER'S GOING!", span(t, T(HK, "waters") - 0.1, T(HK, "waters") + 0.2), 1390, 330, 46, RED)


def s_fill(c, t, t0):
    """You know that shout: she swaps one bucket after another under a tap that's running thinner."""
    _wash_area(c, t); n = 5; step = (T(HK, "even") - 0.1 - t0) / n; j = min(n - 1, int((t - t0) / step)); q = span(t, t0 + j * step, t0 + (j + 1) * step)
    mum_half(c, 330, 1085, 1.12, t, "talk", (0.9, 0.5), 0.1, 0.08, "hip", "point", 3)
    slots = [1770, 1530, 1130, 905, 700]
    for i in range(j):                                                     # done: full and parked
        bucket(c, slots[i], 1050 if i % 2 == 0 else 1010, 1.08, COLORS[(0, 3, 2, 4, 5)[i]], 1.0, t)
    fl = 0.45 - 0.3 * span(t, t0, T(HK, "even")); _tap_stream(c, 1340, 380, t, fl, 700)
    sl = ease_out(span(q, 0, 0.25)); bucket(c, 1340 - 260 * (1 - sl), 880, 1.22, COLORS[(0, 3, 2, 4, 5)[j]], 0.15 + 0.85 * span(q, .2, .95), t)
    draw_headline(c, ["YOU KNOW", "*THAT SHOUT."], span(t, T(HK, "know") - 0.1, T(HK, "know") + 0.4), 620, 330, 130)


def s_rules(c, t, t0):
    """Her new rules, on paper, on the wall."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, H, ["#F6E3BF", "#E9BE84"])); c.drawRect(skia.Rect(0, 900, W, H), vgrad(900, H, ["#9A6238", "#6B3F1F"]))
    mum_half(c, 450, 1085, 1.32, t, "talk", (0.8, 0.0), 0.1, 0.1, "hip", "point", 3)
    c.save(); c.translate(1370, 500); c.rotate(1.2); c.drawRect(skia.Rect(-430, -390, 450, 420), skia.Paint(Color=skia.Color(0, 0, 0, 70), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
    c.drawRect(skia.Rect(-440, -410, 440, 400), paint("#FFFBEF"))
    for i in range(9):
        c.drawLine(-440, -190 + i * 68, 440, -190 + i * 68, paint("#A9C7E8", 0.55, stroke=3))
    c.drawRect(skia.Rect(-90, -440, 90, -385), paint("#F2D36B", 0.85)); text(c, "MUM'S RULES", 0, -245, anton(118), paint(RED))
    for i, (s_, w) in enumerate((("1. NO BATHS", T(D1, "baths") - 0.25), ("2. NO EXTRA PLATES", T(D1, "washing") - 0.1))):
        p = span(t, w, w + 0.45)
        if p > 0:
            f = anton(96); c.save(); c.clipRect(skia.Rect(-400, -140 + i * 190, -400 + 820 * p, 60 + i * 190)); text(c, s_, -380, -10 + i * 190, f, paint(INK), "left"); c.restore()
    c.restore()


def s_rotis(c, t, t0):
    """She used to count buckets. Now it's three rotis for four plates."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 760, ["#F2D19A", "#E3B06E"])); c.drawRect(skia.Rect(1180, 90, 1760, 420), paint("#7A4C2A")); c.drawRect(skia.Rect(1200, 110, 1740, 400), vgrad(110, 400, ["#26364F", "#4B5F7D"]))
    c.drawRect(skia.Rect(1462, 110, 1478, 400), paint("#7A4C2A"))
    a, b = T(M3, "counting"), T(M3, "shes"); cs = [b, T(M3, "counting", 2), T(M3, "rotis")]
    now = sum(t > w - 0.05 for w in cs)
    mum_half(c, 420, 900, 1.2, t, "sad", (0.8, 0.8), 0.25, 0.05, "rest", "point" if t > b - 0.2 else "rest", 5)
    c.drawRect(skia.Rect(0, 800, W, H), vgrad(800, H, ["#9A6238", "#5E3719"])); c.drawRect(skia.Rect(0, 790, W, 812), paint("#C08552"))
    out = ease(span(t, a + 0.1, b - 0.1))
    if out < 1:
        for i in range(5):
            bucket(c, 860 + i * 215, 960 + 260 * ease(span(out, i * .1, .6 + i * .1)), 0.95, COLORS[i], 0.0, t, shadow=False)
    p = ease_out(span(t, b - 0.45, b))
    if p > 0:
        for i, x in enumerate((800, 1100, 1400, 1700)):
            y = 945 + 260 * (1 - p); soft_shadow(c, x, y + 20, 135, 20, .4); c.drawOval(skia.Rect(x - 135, y - 42, x + 135, y + 42), hgrad(x - 135, x + 135, ["#8D959D", "#F4F7FA", "#A7B0B8"])); c.drawOval(skia.Rect(x - 108, y - 31, x + 108, y + 29), paint("#C6CDD4"))
            if i < 3:
                w = cs[i]; e = back_out(span(t, w - 0.1, w + 0.2))
                if e > 0:
                    c.drawOval(skia.Rect(x - 92 * e, y - 32 * e, x + 92 * e, y + 22 * e), paint("#B9843F")); c.drawOval(skia.Rect(x - 90 * e, y - 36 * e, x + 90 * e, y + 16 * e), paint("#EBC98E"))
                    for k_ in range(6):
                        c.drawOval(skia.Rect(x + (rng(k_, i + 2) - .5) * 110 * e - 9, y - 10 + (rng(k_, i + 7) - .5) * 28 - 4, x + (rng(k_, i + 2) - .5) * 110 * e + 9, y - 10 + (rng(k_, i + 7) - .5) * 28 + 4), paint("#9C6428", 0.75))
                    text(c, str(i + 1), x, y - 80, anton(120), shadow(.5)); text(c, str(i + 1), x, y - 84, anton(120), paint(YELLOW))
            elif now == 3:
                text(c, "?", x, y - 84, anton(140), paint(RED, span(t, cs[2] + .15, cs[2] + .4)))
    draw_headline(c, ["3 ROTIS.", "*4 PEOPLE."], span(t, cs[2] - 0.05, cs[2] + 0.4), 960, 600, 165)


def s_mother(c, t, t0):
    """Your mother, and one bucket after another."""
    draw_clip(c, "mother_cook", t, t0, W, H, 12.0, 1.0, (1.0, 1.05), None, True, 5.0); low_shade(c, 1.0)
    for i, x in enumerate((250, 560, 1360, 1670)):
        bucket(c, x, 1050, 1.35, COLORS[(0, 3, 2, 1)[i]], ease(span(t, t0 + 0.1 + i * 0.45, t0 + 0.9 + i * 0.45)), t)


def s_cooker(c, t, t0):
    _wash_area(c, t); c.drawRect(skia.Rect(0, 0, W, H), paint("#0B2A33", 0.18))
    a = T(HK, "pressure")
    for i, x in enumerate((330, 1590)):
        bucket(c, x, 1000, 1.75, COLORS[(1, 0)[i]], 0.95, t)
    f = span(t, a - 0.3, a + 1.0)
    c.drawRect(skia.Rect(944, 0, 976, 640), hgrad(944, 976, ["#5CC8F5", "#E3F7FF", "#5CC8F5"]))
    cooker(c, 960, 960, 2.0, t, fill=f)
    draw_headline(c, ["EVEN THE COOKER"], span(t, a, a + 0.5), W / 2, 210, 130, "center")


def s_ground(c, t, t0):
    """Cut down through the building into the ground; the water layer empties."""
    a = T(HK, "india"); g = span(t, a - 0.2, a + 1.7)
    cam = 130 * ease(span(t, t0, t0 + 1.6))
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 520, ["#F0A35E", "#F7D9A8", "#FBEBCB"]))
    c.save(); c.translate(0, -cam)
    for i, (x, w, h, k) in enumerate([(120, 210, 250, "#C97B4A"), (370, 170, 330, "#8AA0A8"), (1290, 200, 300, "#D0A35B"), (1530, 240, 240, "#A8655A")]):
        flat_block(c, x, 480, w, h, k, i + 2)
    flat_block(c, 800, 480, 300, 370, "#E3C08A", 9, .8, 5, 6)
    soil(c, W, 480, 1230, 1 - ease(g), t, 860)
    for x in (225, 460, 950, 1390, 1650):
        pipe(c, x, 470, 1110, 20)
    c.restore()
    draw_headline(c, ["INDIA JUST RAN OUT", "*OF GROUNDWATER"], span(t, a, a + 0.6), 70, 940, 150)


def s_eight(c, t, t0):
    """8 buckets in the house, then the 27 a family needs."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, H, ["#1B4B66", "#0C2A3D"]))
    c.drawRect(skia.Rect(0, 930, W, H), vgrad(930, H, ["#2E2620", "#1B1613"]))
    a, b = T(D1, "eight"), T(D1, "family"); q = ease(span(t, b - 0.4, b + 0.4))
    A = grid(8, 8, 295, 800, 190, 0); BB = grid(27, 9, 220, 430, 185, 235)
    for i in range(27):
        if i < 8:
            p = back_out(span(t, a - 0.1 + i * 0.09, a + 0.25 + i * 0.09)) if t < a + 1.2 else 1.0
            x = A[i][0] + (BB[i][0] - A[i][0]) * q; y = A[i][1] + (BB[i][1] - A[i][1]) * q
            if p > 0:
                bucket(c, x, y, (1.0 - 0.18 * q) * p, COLORS[i], 0.95, t)
        else:
            p = span(t, b + 0.3 + (i - 8) * 0.045, b + 0.55 + (i - 8) * 0.045)
            if p > 0:
                bucket(c, BB[i][0], BB[i][1], 0.82 * back_out(p), ghost=True)
    if q < 0.5:
        draw_headline(c, ["YOU HAVE 8"], span(t, a, a + 0.5) * (1 - 2 * q), 70, 260, 170)
    lq = T(D1, "how"); draw_headline(c, ["*HOW LONG CAN THAT LAST?"], span(t, lq - 0.1, lq + 0.4) * (1 - q), W / 2, 1035, 104, "center")
    n = T(D1, "twentyseven")
    draw_headline(c, ["*YOU NEED 27. EVERY DAY."], span(t, n, n + 0.5), W / 2, 1035, 104, "center")
    draw_tag(c, "FAMILY OF FOUR, CITY · 135 LITRES EACH", span(t, n + 0.4, n + 0.8), 70, 92, 34)


def s_flush(c, t, t0):
    draw_clip(c, "flush", t, t0, W, H, 1.0, 1.0, (1.0, 1.06), None, True, 5.0)
    a = T(D1, "third"); q = ease(span(t, a - 0.1, a + 0.9))
    low_shade(c, 1.0)
    bucket(c, 1610, 800, 2.2, "#7FB4EE", 0.99 - 0.33 * q, t, glass=True)
    draw_headline(c, ["1 FLUSH", "*1/3 OF A BUCKET"], span(t, a - 0.3, a + 0.3), 70, 940, 130)


def s_three(c, t, t0):
    """Night: eight become three."""
    a = T(D1, "three"); q = span(t, a - 0.5, a + 0.4)
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, H, ["#0B1430", "#1B2A4A"])); c.drawRect(skia.Rect(0, 860, W, H), vgrad(860, H, ["#2A2320", "#151110"]))
    glow(c, 1560, 210, 260, "#FFE9B0", 0.5); c.drawCircle(1560, 210, 70, paint("#FFF3D0"))
    for i in range(8):
        x = 250 + i * 200
        if i < 3:
            bucket(c, x, 900, 1.05, COLORS[i], 0.95, t)
        else:
            bucket(c, x, 900, 1.05, COLORS[i], 0.0, t, a=1 - 0.72 * ease(span(q, (i - 3) * .12, .5 + (i - 3) * .1)))
    draw_headline(c, ["*3 LEFT"], span(t, a, a + 0.5), 70, 420, 230)


def s_tanker(c, t, t0):
    """The tanker man's answer: the same borewell, the same empty ground."""
    b = T(D1, "borewell"); k = ease(span(t, b - 0.9, b + 0.2)); drive = ease_out(span(t, t0, t0 + 1.4))
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 760, ["#5DB3DC", "#BFE4F2", "#F4E9CF"]))
    c.save(); c.translate(0, -410 * k)
    for i, (x, w, h, col_) in enumerate([(60, 230, 330, "#C97B4A"), (1560, 260, 420, "#E3C08A")]):
        flat_block(c, x, 760, w, h, col_, i + 4, .25, 4, 6)
    soil(c, W, 760, 1560, 0.0, t, 1300)
    pipe(c, 1690, 750, 1500, 24); pipe(c, 640, 750, 1500, 24)
    c.drawRect(skia.Rect(600, 700, 680, 760), paint("#394049")); c.drawLine(640, 700, 640, 660, paint("#8D98A3", stroke=14))
    tanker(c, 330 + 660 * drive - 0, 760, 1.12, drive * 14)
    draw_tag(c, "HIS BOREWELL", span(t, b, b + 0.35), 700, 960, 40); draw_tag(c, "YOURS", span(t, b + 0.9, b + 1.25), 1490, 960, 40)
    draw_headline(c, ["*SAME GROUND. SAME ZERO."], span(t, b + 1.0, b + 1.5), W / 2, 1440, 110, "center")
    a = T(D1, "where"); bubble(c, 1230, 400, ["WHERE DO YOU THINK", "I FILL IT FROM?"], span(t, a - 0.1, a + 0.25) * (1 - span(t, b - 0.7, b - 0.4)), 68, 1)
    if t >= T(D1, "laughs") - 0.2 and t < a - 0.1:
        bubble(c, 1230, 400, ["HA HA HA"], span(t, T(D1, "laughs") - 0.2, T(D1, "laughs") + 0.15), 90, 1)
    c.restore()


def s_msg(c, t, t0):
    draw_clip(c, "india_homes_night", min(t, t0 + 2.4), t0, W, H, 0.0, 1.0, (1.0, 1.05), None, True, 4.0)
    a = T(D3, "somebody"); q = T(D3, "trains") - 0.1
    for i, (s, w) in enumerate([("Any water anywhere??", a), ("TRAIN COMING. FULL OF WATER.", q)]):
        p = back_out(span(t, w, w + 0.3))
        if p > 0:
            f = font("bold", 46 if i == 0 else 56); ww = text_w(s, f) + 90; y = 420 + i * 190
            c.save(); c.translate(120, y); c.scale(p, p)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(0, -80, ww, 60), 30, 30), paint("#FFFFFF" if i == 0 else YELLOW))
            text(c, s, 45, 8, f, paint(INK), "left"); c.restore()


def s_wagons(c, t, t0):
    """A whole train of water rolling in."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 800, ["#E9875B", "#F6C58B", "#FBE8C6"]))
    glow(c, 1450, 560, 420, "#FFF0C0", 0.8)
    for i in range(14):
        x = (i * 190 - (t - t0) * 60) % (W + 400) - 200; h = 90 + 90 * rng(i, 4)
        c.drawOval(skia.Rect(x - 130, 780 - h, x + 130, 840), paint("#7A5B4A", 0.55))
    c.drawRect(skia.Rect(0, 800, W, H), vgrad(800, H, ["#6B5140", "#3B2C24"]))
    for i in range(26):
        x = (i * 90 - (t - t0) * 0) % (W + 90); c.drawRect(skia.Rect(x, 868, x + 44, 884), paint("#2C211B"))
    c.drawRect(skia.Rect(0, 850, W, 866), paint("#B9C0C8"))
    off = (t - t0) * 430
    for i in range(-6, 8):
        x = i * 520 + off - 200
        if -300 < x < W + 300:
            wagon(c, x, 852, 1.15, -off / 30)
    draw_headline(c, ["A TRAIN FULL OF WATER"], span(t, T(D3, "full") - 0.2, T(D3, "full") + 0.35), 70, 250, 140)


def s_chennai(c, t, t0):
    light_bg(c)
    k, cx, cy = 29.5, 1370, 540                             # always the complete map (brand rule)
    P = india_map(c, cx, cy, k)
    a = T(D3, "trains"); a = T(D3, "trains", 2) if a < t0 else a
    x0, y0 = P(78.57, 12.57); x1, y1 = P(80.27, 13.08); q = ease(span(t, a, a + 1.2))
    if q > 0:
        c.drawLine(x0, y0, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q, paint("#1F6FB0", stroke=11)); c.drawCircle(x0, y0, 10, paint("#1F6FB0"))
    pp = back_out(span(t, T(D3, "chennais") - 0.1, T(D3, "chennais") + 0.3))
    if pp > 0:
        r = (t * 0.8) % 1; c.drawCircle(x1, y1, 20 + 70 * r, paint(RED, 0.7 * (1 - r), stroke=7)); c.drawCircle(x1, y1, 20 * pp, paint(RED)); c.drawCircle(x1, y1, 8 * pp, paint(WHITE))
        text(c, "CHENNAI", x1 + 44, y1 + 24, anton(74), paint(WHITE), "left")
    draw_tag(c, "THIS REALLY HAPPENED · JULY 2019", span(t, T(D3, "happened") - 0.2, T(D3, "happened") + 0.2), 70, 130, 44)
    draw_headline(c, ["THE LAKES DRIED UP"], span(t, T(D3, "dried") - 0.1, T(D3, "dried") + 0.45), 70, 820, 116)
    draw_headline(c, ["*25 LAKH LITRES A TRAIN"], span(t, T(D3, "bring") - 0.1, T(D3, "bring") + 0.45), 70, 960, 116)


def s_station(c, t, t0):
    draw_clip(c, "station2", t, t0, W, H, 2.0, 1.0, (1.0, 1.05), None, True, 5.0); low_shade(c, 1.0, top=0.55)
    for i, (x, y, s_, k) in enumerate([(130, 1010, 1.0, 1), (330, 1075, 1.25, 0), (560, 1020, .95, 3), (760, 1085, 1.2, 2), (1130, 1070, 1.15, 5), (1360, 1015, .95, 6), (1580, 1080, 1.25, 7), (1800, 1020, 1.0, 4)]):
        w = T(D3, "station") - 0.3 + i * 0.09; p = back_out(span(t, w, w + 0.3))
        if p > 0:
            bucket(c, x, y, s_ * p, COLORS[k], 0.0, t)


def bright(name, start, k):
    """A dark clip lifted by k."""
    base = clip(name, start=start); m = [k, 0, 0, 0, .02, 0, k, 0, 0, .02, 0, 0, k, 0, .02, 0, 0, 0, 1, 0]
    def f(c, t, t0):
        c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))); base(c, t, t0); c.restore()
    f.kind, f.clip, f.__name__ = "broll", name, "bright:" + name
    return f


def s_silence(c, t, t0):
    """The silence before the twist: one last drop, in the dark."""
    draw_clip(c, "tap_drop2", t, t0, W, H, 8.6, 1.0, (1.1, 1.16), None, True, 4.0); c.drawRect(skia.Rect(0, 0, W, H), paint("#000000", 0.45))


def s_home(c, t, t0):
    """Home again: lights come on, then the first rain, then the whole building hears it."""
    a = T(RN, "evening"); draw_tag(c, "HOME AGAIN", span(t, T(RN, "home") - 0.1, T(RN, "home") + 0.25), 70, 130, 60)
    for i in range(34):
        w = T(RN, "back") + 0.2 + i * 0.1; q = span(t, w, w + 0.3)
        if q > 0:
            x = 420 + 1050 * rng(i, 3); y = 330 + 330 * rng(i, 5); glow(c, x, y, 46, "#FFC766", 0.55 * q); c.drawRect(skia.Rect(x - 8, y - 11, x + 8, y + 11), paint("#FFE3A0", 0.95 * q))
    rain(c, t, a=0.75 * span(t, a - 0.2, a + 0.8)); low_shade(c, span(t, a, a + .5))
    draw_headline(c, ["WAIT.", "*IS THAT RAIN?"], span(t, T(RN, "hear") - 0.1, T(RN, "hear") + 0.4), 70, 940, 170)


def s_salary(c, t, t0):
    a = T(RN, "stopped"); p = back_out(span(t, a - 0.1, a + 0.3))
    if p > 0:
        c.save(); c.translate(W / 2, 800); c.scale(p, p); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-430, -105, 430, 95), 36, 36), paint(WHITE)); c.drawCircle(-345, -5, 46, paint(RED)); text(c, "!", -345, 24, font("extrabold", 78), paint(WHITE))
        text(c, "SALARY CREDITED: ₹0", -270, 16, font("bold", 58), paint(INK), "left"); c.restore()


def s_330(c, t, t0):
    """One train, then the wall of 330."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, H, ["#123A55", "#071E33"]))
    a, b = t0 + 0.15, T(D3, "thirty") + 0.2; n = int(1 + 329 * ease_out(span(t, a, b)))
    cols, dx, dy = 22, 86, 47
    for i in range(n):
        x = 57 + (i % cols) * dx; y = 330 + (i // cols) * dy
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 32, y - 24, x + 32, y), 11, 11), paint("#4FB4E8" if i else YELLOW))
        c.drawRect(skia.Rect(x - 24, y - 20, x + 16, y - 17), paint(WHITE, 0.45)); c.drawCircle(x - 18, y + 5, 6, paint("#0B0D12")); c.drawCircle(x + 18, y + 5, 6, paint("#0B0D12"))
    q = span(t, t0, t0 + 0.4)
    draw_headline(c, [f"*{n} TRAIN{'S' if n > 1 else ''}"], q, 70, 245, 190)
    z = T(D3, "every"); draw_headline(c, ["EVERY SINGLE DAY"], span(t, z - 0.1, z + 0.4), W - 70, 230, 110, "right")


def s_back(c, t, t0):
    draw_clip(c, "station1", t, t0, W, H, 1.0, 1.0, (1.0, 1.05), None, True, 5.0)
    a = T(D3, "near"); q = back_out(span(t, a - 0.1, a + 0.3))
    if q > 0:
        y = 330 + 14 * math.sin(t * 5)
        c.save(); c.translate(1500, y); c.scale(q, q)
        p = skia.Path(); p.moveTo(0, 120); p.lineTo(-62, 40); p.lineTo(62, 40); p.close()
        c.drawRect(skia.Rect(-105, -80, 105, 44), paint(YELLOW)); c.drawPath(p, paint(YELLOW)); text(c, "YOU", 0, 22, anton(100), paint(INK)); c.restore()


def s_laundry(c, t, t0):
    """The whole family, and one very big bag of laundry."""
    draw_clip(c, "family_bags", t, t0, W, H, 0.5, 1.0, (1.0, 1.05), 0.7, True, 5.0); low_shade(c, 1.0)
    a = T(W2, "big"); p = back_out(span(t, a - 0.25, a + 0.2)); y = 1040
    if p > 0:
        c.save(); c.translate(1500, y); c.scale(p * 0.82, p * 0.82 * (1 + 0.02 * math.sin(t * 5))); soft_shadow(c, 0, 0, 330, 34)
        b = skia.Path(); b.moveTo(-90, -560); b.cubicTo(-420, -470, -430, -60, -270, 0); b.quadTo(0, 30, 270, 0); b.cubicTo(430, -60, 420, -470, 90, -560); b.close()
        c.drawPath(b, hgrad(-380, 380, ["#8FA7C4", "#E9F0F8", "#FFFFFF", "#D5E0EC", "#8299B6"]))
        for dx in (-170, -60, 70, 190):
            f = skia.Path(); f.moveTo(dx * 0.35, -545); f.quadTo(dx * 1.6, -300, dx * 1.25, -30); c.drawPath(f, paint("#7D93AE", 0.45, stroke=6))
        for col_, an, L in (("#E23D3D", -38, 200), ("#F2B705", 6, 230), ("#26A65B", 42, 190)):              # sleeves sticking out
            c.save(); c.translate(0, -560); c.rotate(an); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-42, -L, 42, 20), 30, 30), hgrad(-42, 42, [shade(col_, .7), col_, shade(col_, .75)])); c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-110, -592, 110, -536), 26, 26), hgrad(-110, 110, ["#8A6B3E", "#D9B277", "#8A6B3E"]))
        c.restore()
    draw_headline(c, ["THE WHOLE FAMILY", "*AND THE LAUNDRY"], span(t, T(W2, "whole") - 0.1, T(W2, "whole") + 0.5), 70, 940, 130)


def s_pump_stops(c, t, t0):
    """Her handpump: the handle moves, then it stops and the colour goes."""
    a = T(W2, "stopped"); q = ease_out(span(t, a, a + 0.5))
    m = [0.33 * q + (1 - q), 0.59 * q, 0.11 * q, 0, 0, 0.33 * q, 0.59 * q + (1 - q), 0.11 * q, 0, 0, 0.33 * q, 0.59 * q, 0.11 * q + (1 - q), 0, 0, 0, 0, 0, 1, 0]
    c.save(); c.translate(1200, 150); c.scale(1.5, 1.5); c.translate(-1200, -150)
    c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))); draw_clip(c, "handpump", min(t, a), t0, W, H, 3.0, 1.0, (1.0, 1.0), None, True, 8.0); c.restore(); c.restore()
    c.drawRect(skia.Rect(0, 0, W, H), paint("#05070C", 0.25 * q)); low_shade(c, q)
    draw_headline(c, ["*NO WATER."], span(t, a, a + 0.45), 70, 940, 210)


def standing(c, x, y, h, color, sari=False, hold="bag", t=0.0, i=0, a=1.0):
    """A faceless figure waiting in a line, facing right, feet on y; holds a shopping bag or a bucket."""
    c.save(); c.translate(x, y); c.scale(h, h)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    sway = 2.5 * math.sin(t * 2 + i * 1.7); soft_shadow(c, 0, 0, 62, 11, 0.4); skin, dark = "#8A5A3C", shade(color, .55)
    if sari:
        p = skia.Path(); p.moveTo(-34, -250); p.cubicTo(-62, -160, -58, -60, -62, 0); p.lineTo(60, 0); p.cubicTo(56, -70, 58, -160, 34, -250); p.close()
        c.drawPath(p, hgrad(-62, 62, [shade(color, .6), color, shade(color, 1.2), shade(color, .65)])); d = skia.Path(); d.moveTo(-30, -255); d.quadTo(30, -190, 52, -90); c.drawPath(d, paint(shade(color, 1.5), 0.8, stroke=9))
    else:
        for dx in (-19, 19):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(dx - 16, -130, dx + 16, 0), 9, 9), paint("#2A3440"))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-46, -262, 46, -112), 26, 26), hgrad(-46, 46, [shade(color, .6), color, shade(color, 1.18), shade(color, .7)]))
    c.save(); c.translate(sway * .4, 0); c.drawRect(skia.Rect(-10, -276, 12, -250), paint(skin)); c.drawCircle(3, -300, 33, paint(skin))
    hr = skia.Path(); hr.addArc(skia.Rect(-34, -338, 38, -266), 150, 205); c.drawPath(hr, paint("#17121C"))
    if sari:
        c.drawCircle(-31, -296, 15, paint("#17121C"))
    c.restore()
    arm = skia.Path(); arm.moveTo(26, -238); arm.quadTo(58, -190, 52, -128); c.drawPath(arm, paint(dark if not sari else skin, stroke=21)); c.drawCircle(52, -124, 12, paint(skin))
    if hold == "bucket":
        bucket(c, 54, -46, 0.36, color, 0.0, t, shadow=False)
    else:
        c.drawLine(52, -122, 40, -84, paint("#6B4A35", stroke=5)); c.drawLine(52, -122, 66, -84, paint("#6B4A35", stroke=5)); c.drawRect(skia.Rect(26, -88, 82, -18), hgrad(26, 82, ["#CBB894", "#FFF6E0", "#BBA782"]))
    if a < 1:
        c.restore()
    c.restore()


def s_empty_tanker(c, t, t0):
    """The street, and the same tanker with nothing in it."""
    draw_clip(c, "delhi_st", t, t0, W, H, 1.0, 1.0, (1.04, 1.08), None, True, 5.0); c.drawRect(skia.Rect(0, 0, W, H), paint("#0B1016", 0.35)); low_shade(c, 1.0)
    m = [0.3, 0.45, 0.15, 0, 0.02] * 3 + [0, 0, 0, 1, 0]
    c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))); tanker(c, 1330 + 300 * (1 - ease_out(span(t, t0, t0 + .8))), 900, 1.3, 0, "WATER" if t < T(D1, "empty") - 0.05 else "EMPTY"); c.restore()
    draw_headline(c, ["WHO STILL", "*HAS WATER?"], span(t, T(D1, "who") - 0.1, T(D1, "who") + 0.45), 70, 940, 170)


def s_dry(c, t, t0):
    """It coughs, and stops: the water line drops under the end of the pipe, and the spout dies."""
    a, b = T(TW, "coughs"), T(TW, "stops"); q = ease(span(t, a - 0.3, b))
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 430, ["#E8A06A", "#F6D3A4", "#FBEBCB"])); soil(c, W, 420, 1080, 0, t, 1075)
    lvl = 760 + 210 * q; p = skia.Path(); p.moveTo(0, H); p.lineTo(0, lvl)
    for x in range(0, W + 20, 20):
        p.lineTo(x, lvl + 5 * math.sin(x / 70 + t * 3))
    p.lineTo(W, H); p.close(); c.drawPath(p, vgrad(lvl, H, ["#5CC8F5", "#1F8FD0", "#0C5A96"]))
    pipe(c, 1000, 400, 880, 42); sh = 5 * math.sin(t * 60) * (1 - span(t, b - .1, b)) if t > a - .3 else 1.2 * math.sin(t * 50)
    c.save(); c.translate(1000 + sh, 0)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-150, 255, 170, 400), 26, 26), vgrad(255, 400, ["#4F9BE8", "#1F62B0", "#123F78"])); c.drawRect(skia.Rect(-170, 395, 190, 424), paint("#2A313A"))
    for k in range(6):
        c.drawRect(skia.Rect(20 + k * 23, 272, 30 + k * 23, 382), paint("#0E3566", 0.7))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-330, 285, -140, 335), 12, 12), vgrad(285, 335, ["#E4EAF0", "#77828D"])); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-346, 275, -312, 345), 8, 8), paint("#5B6670")); c.restore()
    flow = 1.0 if t < a - .1 else max(0.0, (1 - span(t, a - .1, b)) * (0.35 + 0.65 * (int(t * 9) % 2)))     # sputter
    if flow > 0:
        w = skia.Path(); w.moveTo(660, 310); w.quadTo(520, 320, 470, 432); c.drawPath(w, paint("#5CC8F5", 0.95, stroke=44 * flow + 4)); c.drawPath(w, paint("#D8F4FF", 0.8, stroke=12 * flow + 1))
        for k in range(9):
            r_ = (t * 2.4 + rng(k, 3)) % 1; c.drawCircle(470 + (rng(k, 4) - .5) * 150 * r_ - 20, 430 - 60 * math.sin(math.pi * r_), 7, paint("#9BE1FF", flow))
    elif t < b + 1.2:
        drop(c, 652, 360 + 60 * span(t, b, b + 1.2) ** 2, 0.9)
    draw_headline(c, ["*AND STOPS."], span(t, b - 0.05, b + 0.35), 70, 960, 210)


def s_sub(c, t, t0):
    s_terrace(c, t, t0 - 3, None); a = T(RN, "subscribe"); p = back_out(span(t, a - 0.1, a + 0.3))
    if p > 0:
        c.save(); c.translate(W / 2, 170); c.scale(p, p); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-330, -95, 330, 85), 26, 26), paint(RED)); text(c, "SUBSCRIBE", 0, 48, anton(128), paint(WHITE)); c.restore()


def s_flour(c, t, t0):
    """One bag of flour left in the shop, and a very long line of shopping bags."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 800, ["#F3C98B", "#F9E3BE"])); c.drawRect(skia.Rect(0, 800, W, H), vgrad(800, H, ["#A98C6B", "#7A6248"]))
    c.drawRect(skia.Rect(1330, 190, W, 850), hgrad(1330, W, ["#B9573C", "#D2714F"])); c.drawRect(skia.Rect(1390, 400, 1890, 850), paint("#2B1D17"))
    for i in range(8):
        c.drawRect(skia.Rect(1310 + i * 80, 330, 1390 + i * 80, 420), paint(RED if i % 2 else WHITE))
    text(c, "SHOP", 1640, 300, anton(110), paint(WHITE)); c.drawRect(skia.Rect(1360, 660, W, 850), hgrad(1360, W, ["#8A5A3E", "#B07A55"]))
    for y in (480, 570):
        c.drawRect(skia.Rect(1410, y, 1880, y + 9), paint("#6B4A35"))
    b = skia.Path(); b.addRoundRect(skia.Rect(1545, 450, 1735, 662), 28, 28); c.drawPath(b, hgrad(1545, 1735, ["#CBB894", "#FFF6E0", "#CBB894"])); text(c, "FLOUR", 1640, 575, anton(66), paint("#8A5A1E")); text(c, "1 LEFT", 1640, 630, anton(44), paint(RED))
    for i in range(9, -1, -1):                                              # the line, going back into the distance
        w = t0 + 0.05 + i * 0.09; e = ease_out(span(t, w, w + 0.35))
        if e > 0:
            k = 0.94 ** i; standing(c, 1195 - (1 - k) / 0.06 * 128 - 60 * (1 - e), 1000 - (1 - k) * 330, 1.12 * k, COLORS[(i * 3) % 8], i % 3 == 0, "bag", t, i, e)
    draw_headline(c, ["ONE BAG OF FLOUR"], span(t, T(M3, "one") - 0.5, T(M3, "one")), 70, 250, 140)


def person(c, x, y, h, color, sari=False, kid=False, t=0.0, i=0):
    """A faceless figure behind the wall, both arms up, holding a bucket to the rain."""
    up = 6 * math.sin(t * 6 + i); c.save(); c.translate(x, y + up); c.scale(h, h); body = "#1D2733"
    if sari:
        p = skia.Path(); p.moveTo(-62, 0); p.lineTo(-50, -150); p.quadTo(0, -190, 50, -150); p.lineTo(66, 0); p.close(); c.drawPath(p, hgrad(-66, 66, [shade(color, .45), shade(color, .75), shade(color, .4)]))
    else:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-52, -175, 52, 20), 36, 36), hgrad(-52, 52, [shade(color, .4), shade(color, .7), shade(color, .38)]))
    for d in (-1, 1):
        a = skia.Path(); a.moveTo(d * 44, -145); a.quadTo(d * 88, -215, d * 62, -300); c.drawPath(a, paint("#6B4630", stroke=24))
    c.drawCircle(0, -215, 36, paint("#7A5038")); hr = skia.Path(); hr.addArc(skia.Rect(-39, -256, 39, -178), 170, 200); c.drawPath(hr, paint("#15101A"))
    if sari:
        c.drawCircle(26, -238, 15, paint("#15101A"))
    c.restore(); bucket(c, x, y + up - 285 * h, 0.78 * h, color, 0.95, t, shadow=False)


def s_queue(c, t, t0):
    """One flat, one bathroom: the queue, held by buckets."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 860, ["#E9D9BC", "#D9BF97"])); c.drawRect(skia.Rect(0, 860, W, H), vgrad(860, H, ["#8A5C3E", "#5F3D29"]))
    for i in range(12):
        c.drawLine(i * 180, 860, i * 180 - 160, H, paint("#4B2F20", 0.4, stroke=4))
    c.drawRect(skia.Rect(1530, 190, 1890, 866), paint("#5B3A28")); c.drawRect(skia.Rect(1556, 216, 1864, 866), hgrad(1556, 1864, ["#2B7F86", "#3AA3A8", "#256E74"]))
    for y in (260, 560):
        c.drawRect(skia.Rect(1600, y, 1820, y + 240), paint("#1E5D63", 0.6, stroke=7))
    c.drawCircle(1590, 560, 17, paint("#E8C15A"))
    c.drawRect(skia.Rect(1570, 92, 1850, 176), paint(WHITE)); text(c, "BATHROOM", 1710, 156, anton(62), paint(INK))
    who = [("YOU", 0, 1.0, False), ("MUM", 1, .97, True), ("DAD", 2, 1.06, False), ("COUSIN", 3, 1.02, False), ("AUNTY", 4, .95, True), ("UNCLE", 6, 1.04, False)]
    for i, (n, k, h_, sr) in enumerate(who):
        w = t0 + 0.15 + i * 0.42; e = ease_out(span(t, w, w + 0.4))
        if e > 0:
            x = 1165 - i * 205; standing(c, x - 50 * (1 - e), 945, 1.2 * h_, COLORS[k], sr, "bucket", t, i, e); text(c, n, x, 1035, anton(64), paint(WHITE, e))
    g = T(W2, "grandmother", 2); e = ease_out(span(t, g - 0.1, g + 0.35))
    if e > 0:                                                # grandmother walks straight to the front
        standing(c, 1385 - 60 * (1 - e), 965, 1.12, COLORS[7], True, "bucket", t, 9, e); text(c, "GRANDMA", 1385, 1055, anton(72), paint(YELLOW, e))
    f = T(W2, "flat"); draw_headline(c, ["ONE FLAT."], span(t, f - 0.1, f + 0.35), 70, 300, 150)
    draw_headline(c, ["*ONE BATHROOM."], span(t, T(W2, "bathroom") - 0.1, T(W2, "bathroom") + 0.35), 70, 480, 150)


HUND = grid(100, 20, 98, 380, 90.7, 128)


def s_hundred(c, t, t0):
    """100 buckets out of the ground: 11 homes, 2 factories, 87 fields."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, H, ["#1B4B66", "#0C2A3D"]))
    h, f, r = T(M3, "eleven"), T(M3, "two"), T(M3, "eightyseven")
    for i, (x, y) in enumerate(HUND):
        p = back_out(span(t, t0 + 0.2 + i * 0.012, t0 + 0.45 + i * 0.012))
        if p <= 0:
            continue
        k, hit = "#B9C7D1", 0
        if i < 11 and t > h - 0.9 + i * 0.08:
            k, hit = COLORS[1], h - 0.9 + i * 0.08
        elif 11 <= i < 13 and t > f - 0.2:
            k, hit = "#8E44AD", f - 0.2
        elif i >= 13 and t > r - 0.1 + (i - 13) * 0.012:
            k, hit = "#E0A100", r - 0.1 + (i - 13) * 0.012
        b = 1 + 0.25 * (1 - span(t, hit, hit + 0.3)) if hit else 1
        bucket(c, x, y, 0.4 * p * b, k, 0.95, t, shadow=False)
    draw_headline(c, ["100 BUCKETS FROM UNDER INDIA"], span(t, t0 + 0.1, t0 + 0.6), W / 2, 200, 110, "center")
    L = [("*HOMES 11", 400, h - 0.2), ("*FACTORIES 2", 930, f - 0.2), ("*FARMS 87", 1500, r)]
    for s, x, w in L:
        draw_headline(c, [s], span(t, w, w + 0.45), x, 1035, 110, "center")


def s_fadeout(c, t, t0):
    """The buckets she used to count, going away."""
    a = T(M3, "counting"); low_shade(c, 1.0)
    for i in range(8):
        w = a + i * 0.12; al = 1 - 0.92 * ease(span(t, w, w + 0.3)); bucket(c, 165 + i * 227, 1050, 0.8, COLORS[i], 0.0, t, a=al)


def s_sixty(c, t, t0):
    """What is safe to take in a year: 100. India takes about 60."""
    backdrop("rain_umbrella", 3, 20, 0.55)(c, t, t0)
    a = T(TW, "sixty")
    for i, (x, y) in enumerate(HUND):
        p = back_out(span(t, t0 + 0.1 + i * 0.006, t0 + 0.35 + i * 0.006))
        on = i < 60 and t > a - 1.0 + i * 0.016
        if p > 0:
            if on:
                bucket(c, x, y, 0.4 * p, COLORS[2], 0.95, t, shadow=False)
            else:
                bucket(c, x, y, 0.4 * p, ghost=True)
    draw_headline(c, ["SAFE TO TAKE EACH YEAR: 100"], span(t, t0 + 0.1, t0 + 0.6), W / 2, 200, 110, "center")
    draw_headline(c, ["*INDIA TAKES ABOUT 60"], span(t, a - 0.2, a + 0.3), W / 2, 1035, 120, "center")


def s_156(c, t, t0):
    """Punjab: the hundred run out and it keeps going."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, H, ["#2A1518", "#0F0708"]))
    a, b = T(TW, "hundred", 3), T(TW, "fiftysix") + 0.5; s0 = T(TW, "take", 2)
    n = 100 * ease(span(t, s0 - 0.2, a - 0.1)) + 56 * ease(span(t, a + 0.1, b))
    for i in range(156):
        x = 98 + (i % 20) * 90.7; y = 345 + (i // 20) * 78
        if i < 100:
            (bucket(c, x, y, 0.3, "#E0A100", 0.95, t, shadow=False) if i < n else bucket(c, x, y, 0.3, ghost=True))
        elif i < n:
            bucket(c, x, y, 0.3, RED, 0.95, t, shadow=False)
    y = 345 + 4 * 78 + 16; c.drawLine(50, y, W - 50, y, paint(WHITE, 0.9 * span(t, t0, t0 + .4), stroke=5))
    draw_tag(c, "ABOVE THE LINE: SAFE", span(t, t0 + 0.2, t0 + 0.5), 1520, 905, 32); draw_tag(c, "BELOW IT: NOT", span(t, a, a + 0.3), 1520, 970, 32, RED)
    draw_headline(c, ["PUNJAB"], span(t, t0, t0 + 0.4), 70, 215, 170)
    draw_headline(c, [f"*{int(round(n))}"], span(t, t0 + 0.1, t0 + 0.5), 960, 225, 200, "right")
    draw_headline(c, ["BUCKETS FOR EVERY 100"], span(t, t0 + 0.3, t0 + 0.8), 1000, 205, 90)


def s_depth(c, t, t0):
    """Ten years ago 30 feet; now 80, sometimes 200. Drawn to scale."""
    a, b, d = T(TW, "thirty"), T(TW, "eighty"), T(TW, "two")
    ft = lambda v: 210 + v * 4.05
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 230, ["#F0A35E", "#FBE3B8"])); soil(c, W, 210, 1080, 0, t, 1070)
    v = 30 * ease(span(t, a - 0.6, a + 0.1)) + 50 * ease(span(t, b - 0.6, b + 0.2)) + 120 * ease(span(t, d - 0.5, d + 0.5))
    pipe(c, 960, 190, ft(v), 40); c.drawPath(_bit(960, ft(v)), paint("#D7DEE6"))
    c.drawRect(skia.Rect(900, 150, 1020, 212), paint("#394049")); c.drawLine(960, 150, 960, 110, paint("#8D98A3", stroke=18))
    wl = 30 + 50 * ease(span(t, b - 0.9, b - 0.2)) + 120 * ease(span(t, d - 0.8, d))
    c.drawRect(skia.Rect(0, ft(wl) - 4, 900, ft(wl) + 4), paint("#5CC8F5", 0.9)); drop(c, 820, ft(wl) - 40, 1.0)
    for v_ in range(0, 211, 10):
        c.drawLine(70, ft(v_), 70 + (70 if v_ % 50 == 0 else 34), ft(v_), paint(WHITE, 0.85, stroke=5))
        if v_ % 50 == 0 and v_:
            text(c, f"{v_} ft", 160, ft(v_) + 15, font("bold", 42), paint(WHITE), "left")
    for val, lab, w in ((30, "10 YEARS AGO: 30 FT", a), (80, "*NOW: 80 FT", b), (200, "*SOMETIMES 200 FT", d)):
        draw_headline(c, [lab], span(t, w - 0.1, w + 0.35), 1080, ft(val) + 36, 92)


def _bit(x, y):
    p = skia.Path(); p.moveTo(x - 30, y); p.lineTo(x + 30, y); p.lineTo(x, y + 34); p.close(); return p


def s_catch(c, t, t0):
    """The opening picture again, but now it's raining and every bucket fills."""
    backdrop("rain_market", 0, 12, 0.35)(c, t, t0)
    q = span(t, t0, t0 + 2.6); crowd(c, t, 0.15 + 0.85 * ease(q), span(t, t0 + 1.0, t0 + 1.4)); rain(c, t)
    draw_headline(c, ["*FILL EVERY BUCKET!"], span(t, t0, t0 + 0.4), W / 2, 300, 170, "center")
    z = T(RN, "raining"); draw_headline(c, ["IT'S RAINING!"], span(t, z - 0.15, z + 0.3), W / 2, 500, 170, "center")


def s_terrace(c, t, t0, line="*EVERYBODY'S UP HERE"):
    """The whole building on the terrace in the rain, holding out anything that catches water."""
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, H, ["#31485E", "#5E7F93", "#9DB4B8"]))
    for i in range(9):
        flat_block(c, i * 235 - 90, 800, 180, 230 + 190 * rng(i, 2), ["#6E7F8C", "#7F7468", "#64758A"][i % 3], i, .45, 4, 6)
    c.drawRect(skia.Rect(0, 770, W, H), vgrad(770, H, ["#B9A58A", "#8D7A62"]))
    for i in range(16):
        c.drawLine(i * 130 - 30, 830, i * 170 - 340, H, paint("#6E5E4A", 0.35, stroke=4))
    for i, (x, h_, k, sr) in enumerate([(150, 1.0, 0, True), (400, 1.12, 1, False), (620, .78, 3, False), (830, 1.05, 2, True), (1080, 1.15, 6, False), (1310, .8, 7, False), (1530, 1.03, 4, True), (1780, 1.1, 5, False)]):
        e = back_out(span(t, t0 + 0.05 + i * 0.1, t0 + 0.4 + i * 0.1)); person(c, x, 800 + 420 * (1 - e), h_, COLORS[k], sr, False, t, i)
    c.drawRect(skia.Rect(0, 690, W, 800), hgrad(0, W, ["#C9836A", "#E0A184", "#C9836A"])); c.drawRect(skia.Rect(0, 672, W, 700), paint("#8E523E"))
    b = T(RN, "terrace")
    spots = [(170, 960, 1.0, 0), (420, 1040, 1.25, 3), (700, 940, .95, 2), (1230, 950, .95, 6), (1500, 1040, 1.25, 7), (1760, 960, 1.0, 4)]
    for i, (x, y, s_, k) in enumerate(spots):
        w = t0 + 0.1 + i * 0.22; p = back_out(span(t, w, w + 0.3))
        if p > 0:
            bucket(c, x, y - 10 * abs(math.sin(t * 6 + i)), s_ * p, COLORS[k], span(t, w, w + 2.4), t)
    draw_kr(c, 965, 1010, 1.15, "happy", t); rain(c, t, a=0.6)
    if line:
        draw_headline(c, [line], span(t, b - 0.1, b + 0.4), W / 2, 165, 120, "center")


def s_gran_cooker(c, t, t0):
    backdrop("rain_umbrella", 3, 16, 0.4)(c, t, t0)
    cooker(c, 960, 930 + 8 * math.sin(t * 5), 2.5, t, fill=span(t, t0, t0 + 1.2)); rain(c, t, a=0.6)
    draw_tag(c, "PROPERTY OF GRANDMA", span(t, T(RN, "pressure") - 0.1, T(RN, "pressure") + 0.3), 625, 780, 56)


def s_ponds(c, t, t0):
    """Rain held in a pond sinks into the ground, and the dry well next to it fills."""
    a, b = T(RN, "dug"), T(RN, "started")
    c.drawRect(skia.Rect(0, 0, W, H), vgrad(0, 480, ["#5D7C8F", "#9DB6BF", "#D9D2BD"]))
    for i in range(5):
        x = i * 470 - 100; p = skia.Path(); p.moveTo(x, 480); p.lineTo(x + 280, 250 + 60 * rng(i, 5)); p.lineTo(x + 600, 480); p.close(); c.drawPath(p, paint("#A98A66", 0.75))
    lvl = ease(span(t, b - 0.8, b + 1.3)); soil(c, W, 470, 1080, 0.12 + 0.88 * lvl, t, 780)
    d = ease(span(t, a - 0.2, a + 0.7)); f = ease(span(t, a + 0.6, a + 2.0))
    pond = skia.Path(); pond.moveTo(230, 462); pond.quadTo(560, 462 + 330 * d, 890, 462); pond.close(); c.drawPath(pond, paint("#3A2A20"))
    if f > 0:
        c.save(); c.clipPath(pond, doAntiAlias=True); y = 640 - 160 * f; c.drawRect(skia.Rect(200, y, 900, 700), vgrad(y, 640, ["#6BD0F7", "#1F8FD0"])); c.restore()
    for i in range(16):                                      # water sinking in
        q = (t * 0.55 + rng(i, 3)) % 1
        if f > 0.5:
            drop(c, 330 + 460 * rng(i, 5) + 60 * q, 620 + 190 * q, 0.42, 1 - q)
    c.drawRect(skia.Rect(1330, 470, 1530, 1010), paint("#120D0B")); c.save(); c.clipRect(skia.Rect(1330, 470, 1530, 1010))
    y = 1000 - 330 * lvl; c.drawRect(skia.Rect(1330, y, 1530, 1010), vgrad(y, 1010, ["#6BD0F7", "#1F8FD0"])); c.restore()
    for y in range(470, 1010, 45):
        for x in (1305, 1530):
            c.drawRect(skia.Rect(x, y, x + 25, y + 41), paint("#B07A55" if (y // 45) % 2 else "#9A6646"))
    c.drawRect(skia.Rect(1290, 390, 1570, 474), hgrad(1290, 1570, ["#8A5A3E", "#C58B62", "#7A4C34"]))
    rain(c, t, n=110, a=0.45)
    draw_tag(c, "ALWAR, RAJASTHAN", span(t, t0 + 0.2, t0 + 0.6), 70, 120, 44)
    draw_headline(c, ["KEEP THE RAIN."], span(t, T(RN, "keep") - 0.1, T(RN, "keep") + 0.4), 70, 330, 130)
    draw_headline(c, ["*THE WELL FILLS."], span(t, b, b + 0.5), W - 70, 330, 130, "right")


def SHOTS():
    clp = lambda n, *o, **k: layer(clip(n, **k), *o)
    return [
        (0.0, doc(s_shout), "cut"),
        (at(HK, "you", -0.1), doc(s_fill), "cut"),
        (at(HK, "even", -0.1), doc(s_cooker), "cut"),
        (at(HK, "then", -0.2), clp("tap_drop2", headline("*AND STOPS.", T(HK, "stops") - 0.05, 70, 940, 190), start=9.0), "cut"),
        (at(HK, "wont", -0.5), doc(s_ground), "cut"),
        (E(HK) + 0.0, doc_card("DAY 1", "EIGHT BUCKETS", "tap_drop"), "fade"),
        (at(D1, "eight", -0.12), doc(s_eight), "cut"),
        (at(D1, "so", -0.15, 2), doc(s_rules), "cut"),
        (at(D1, "and", -0.1), s_flush, "cut"),
        (at(D1, "so", -0.1, 3), clp("family_eat", headline("*EVERYONE KNOWS.", T(D1, "knows"), 70, 940, 150), start=2.0), "cut"),
        (at(D1, "by", -0.15), doc(s_three), "cut"),
        (at(D1, "smart", -0.3), clp("phone_hand", news_tag("CALLING: WATER TANKER", T(D1, "call") - 0.2, 70, 130, 56), start=1.0), "cut"),
        (at(D1, "the", -0.15, 3), doc(s_tanker), "cut"),
        (at(D1, "if", -0.3), s_empty_tanker, "cut"),
        (E(D1) + 0.1, doc_card("DAY 3", "THE TRAIN", "station2"), "fade"),
        (at(D3, "somebody", -0.2), s_msg, "cut"),
        (at(D3, "whole", -0.25), clp("freight2", start=6.0), "cut"),
        (at(D3, "full", -0.15), doc(s_wagons), "cut"),
        (at(D3, "but", -0.2), doc(s_chennai), "cut"),
        (at(D3, "so", -0.15), s_station, "cut"),
        (at(D3, "and", -0.1, 2), s_back, "cut"),
        (at(D3, "heres", -0.2), clp("freight2", news_tag("NOW THE BAD NEWS", T(D3, "bad") - 0.1, 70, 130, 56, RED), headline(["ONE TRAIN ISN'T", "*ANYWHERE NEAR ENOUGH"], T(D3, "give"), 70, 940, 130), start=40.0), "cut"),
        (at(D3, "youd", -0.5), doc(s_330), "cut"),
        (E(D3) + 0.2, doc_card("WEEK 2", "THE COUSIN", "lake_dam"), "fade"),
        (at(W2, "you", -0.1), clp("city_crowd", news_tag("MUMBAI", T(W2, "mumbai") - 0.2, 70, 130, 60), start=0.3), "cut"),
        (at(W2, "mumbai", -0.15, 2), layer(bright("lake_dam", 3.0, 1.75), headline(["MUMBAI DRINKS", "*FROM LAKES"], T(W2, "drinks"), 70, 940, 150)), "cut"),
        (at(W2, "so", -0.15), clp("tap_open", start=9.0), "cut"),
        (at(W2, "you", -0.2, 2), s_laundry, "cut"),
        (at(W2, "you", -0.2, 3), clp("doorbell", start=2.0), "cut"),
        (at(W2, "opens", -0.35), clp("gran", headline("*HELLO, BETA.", T(W2, "door") + 0.4, 70, 940, 150), start=2.4), "cut"),
        (at(W2, "in", -0.15, 2), s_pump_stops, "cut"),
        (at(W2, "most", -0.2), clp("handpump", headline(["*85% OF VILLAGE WATER", "COMES FROM UNDER THE GROUND"], T(W2, "indias"), 70, 940, 110), start=12.0), "cut"),
        (at(W2, "so", -0.15, 2), doc(s_queue), "cut"),
        (E(W2) + 0.3, doc_card("MONTH 3", "THE ROTIS", "rotis"), "fade"),
        (at(M3, "your", -0.15), doc(s_rotis), "cut"),
        (at(M3, "all", -0.15), clp("flush", headline("*NOT THIS.", T(M3, "flush") + 0.1, 70, 940, 180), start=8.0), "cut"),
        (at(M3, "but", -0.15), doc(s_hundred), "cut"),
        (at(M3, "that", -0.3), clp("farm_india", headline("YOUR WHEAT", T(M3, "wheat") - 0.15, 70, 940, 150), start=30.0), "cut"),
        (at(M3, "that", -0.15, 2), clp("pump_paddy", headline("YOUR RICE", T(M3, "rice") - 0.15, 70, 940, 150), start=1.0), "cut"),
        (at(M3, "and", -0.15), layer(crop("dry_land", 5.0, 1.75, 960, 1080), headline("*DRY TOO.", T(M3, "dry") - 0.05, 70, 940, 180)), "cut"),
        (at(M3, "and", -0.15, 2), doc(s_flour), "cut"),
        (at(M3, "so", -0.15), clp("shower_bucket_v", headline("*IT WASN'T YOU.", T(M3, "wasnt") - 0.1, 70, 940, 180), start=3.0), "cut"),
        (at(M3, "and", -0.15, 3), doc_prompt("WHAT COMES TO YOUR HOUSE?", ["BOREWELL", "TANKER", "RIVER"], "tap_open", T(M3, "comes") - 0.2, 5.0), "fade"),
        (E(M3) + 0.35, doc(s_silence), "fade"),
        (B(TW) - 0.12, clp("rain_umbrella", news_tag("REAL LIFE", T(TW, "real") - 0.1, 70, 130, 56), headline(["RAIN FILLS THE GROUND", "*EVERY YEAR"], T(TW, "rain") - 0.1, 70, 940, 130), start=1.0), "fade"),
        (at(TW, "say", -0.2), doc(s_sixty), "cut"),
        (at(TW, "then", -0.3), clp("farmers_punjab", headline("*PUNJAB", T(TW, "punjab") - 0.1, 70, 940, 210), start=0.2, rate=0.9), "cut"),
        (at(TW, "where", -0.15, 2), doc(s_156), "cut"),
        (at(TW, "ten", -0.25), doc(s_depth), "cut"),
        (at(TW, "and", -0.15, 2), clp("farm_india", headline("DEEPER EVERY YEAR", T(TW, "deeper") - 0.2, 70, 940, 130), start=7.0), "cut"),
        (at(TW, "until", -0.15), clp("pump_out", start=0.5), "cut"),
        (at(TW, "it", -0.2), doc(s_dry), "cut"),
        (at(TW, "and", -0.2, 5), clp("farm_india", start=10.5, push=(1.06, 1.14)), "fade"),
        (E(TW) + 0.3, layer(clip("india_homes_night", start=0.0, rate=0.45), s_home), "fade"),
        (at(RN, "fill", -0.15), doc(s_catch), "cut"),
        (at(RN, "the", -0.1), doc(s_terrace), "cut"),
        (at(RN, "your", -0.15), doc(s_gran_cooker), "cut"),
        (at(RN, "and", -0.15, 2), clp("roof_gutter", start=2.0), "cut"),
        (at(RN, "all", -0.2), clp("downspout", headline(["STRAIGHT", "*INTO THE DRAIN"], T(RN, "straight") - 0.1, W - 70, 940, 150, "right"), news_tag("EVERY YEAR OF YOUR LIFE", T(RN, "every", 2) - 0.1, 70, 130, 52), start=2.0), "cut"),
        (at(RN, "in", -0.25), doc(s_ponds), "fade"),
        (at(RN, "so", -0.15), doc_prompt("YOUR BUILDING'S RAIN?", ["KEEP IT", "DRAIN IT"], "roof_gutter", T(RN, "keep", 2) - 0.6, 2.0), "fade"),
        (at(RN, "and", -0.1, 4), doc(s_sub), "fade"),
        (at(RN, "next", -0.2, 2), layer(doc(backdrop("city_crowd", 0.5, 16, 0.5), "tease"), headline(["NEXT: WHAT IF YOUR", "*SALARY STOPPED?"], T(RN, "salary") - 0.8, W / 2, 480, 170, "center"), s_salary), "fade"),
        (at(RN, "but", -0.15), end_screen(), "fade"),
    ]


for _f in (s_open, s_mother, s_flush, s_msg, s_back, s_station, s_laundry, s_pump_stops, s_empty_tanker):       # full-frame real footage with drawings on top
    _f.kind = "broll"

LAST_BEAT = BEAT_KEYS[-1]
