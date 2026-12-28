"""Shot list for 'What If You Couldn't Feel Pain?' (collage, Krishna 28 Dec 2026: the mother-strike look).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E.
No gore: injuries stay stylised paper pieces."""
from art import *  # noqa: F401,F403
from people import *  # noqa: F401,F403

HK, TOE, TEA, D3, M6, TW, EN = ("hook", "one_second_in", "minute_ten", "day_three", "month_six", "the_twist", "the_ending")
IRON, IRON_HI, FLAME, FLAME2 = "#2B2622", "#4A403A", "#F28C28", "#FFD23F"
GOLD, ACHE = "#F2B44C", "#4F9DDE"


def L(name, *fns, start=0.0, d=0.0, **kw):
    """Real footage with collage pieces on top."""
    parts = [clip(name, start=start, **kw)] + ([dim(d)] if d else []) + list(fns)
    return layer(*parts)


def ask(q, when):
    def f(c, t, t0):
        comment_card(c, W / 2, H / 2, 1.2, q, span(t, when, when + 0.6), t)
    return f


def smoke(c, x, y, t, n=4, h=520, a=0.55, key="sm"):
    for i in range(n):
        ph = (t * 0.35 + i / n) % 1.0
        yy = y - ph * h
        xx = x + math.sin(ph * 5 + i * 1.7) * 60 + (i - n / 2) * 40
        r = 40 + ph * 90
        c.drawCircle(xx, yy, r, paint("#E9E4DA", a * (1 - ph) * 0.8))


def flames(c, x, y, w, t, key="fl"):
    for i in range(9):
        fx = x - w / 2 + (i + 0.5) * w / 9
        hh = 150 + 50 * math.sin(t * 9 + i * 1.9)
        p = path(("M", fx - 44, y), ("Q", fx - 30, y - hh * 0.6, fx, y - hh), ("Q", fx + 40, y - hh * 0.6, fx + 44, y), ("Z",))
        cutout(c, lambda k, p=p, i=i: k.drawPath(p, paint(FLAME if i % 2 else FLAME2)), border=4, shadow=(3, 5))


def tawa(c, x, y, r, t, key="tw"):
    dx, dy, _ = jit(key, t, 1.5)
    flames(c, x + dx, y + r * 0.42 + dy, r * 1.7, t)

    def d(k):
        k.drawOval(skia.Rect(x + dx - r, y + dy - r * 0.42, x + dx + r, y + dy + r * 0.42), paint(IRON))
        k.drawOval(skia.Rect(x + dx - r * 0.86, y + dy - r * 0.34, x + dx + r * 0.86, y + dy + r * 0.34), paint(IRON_HI))
        k.drawRRect(rr(x + dx + r * 0.95, y + dy - 22, x + dx + r * 1.65, y + dy + 22, 18), paint("#5A3A22"))
    cutout(c, d, border=8, shadow=(8, 12))
    for k_, a_ in ((0.75, 0.22), (0.5, 0.3), (0.28, 0.4)):
        c.drawOval(skia.Rect(x + dx - r * k_, y + dy - r * 0.42 * k_, x + dx + r * k_, y + dy + r * 0.42 * k_), paint("#E2572B", a_ + 0.08 * math.sin(t * 3)))


def flat_hand(c, x, y, s, t, key="fh", color=MK, shade=MKD, ang=-8):
    dx, dy, _ = jit(key, t, 1.5)

    def d(k):
        limb(k, ((x + dx + 520 * s, y + dy + 260 * s), (x + dx + 300 * s, y + dy + 120 * s), (x + dx + 60 * s, y + dy + 20 * s)), 150 * s, 120 * s, color, shade)
        hand(k, x + dx, y + dy, 95 * s, ang - 90, color, shade, spread=0.8)
    cutout(c, d, border=7, shadow=(6, 10))


def head_calm(c, x, y, r, t, look=(0.2, 0.6), mouth="shut", key="hc"):
    dx, dy, _ = jit(key, t, 1.2)
    cutout(c, lambda k: son_head(k, x + dx, y + dy, r, t, mouth=mouth, look=look, foamy=False, wide=0.95), border=8, shadow=(8, 12))


# ---------------------------------------------------------------- HOOK
def s_frame0(c, t, t0):
    """Frame 0: a relaxed hand flat on a red-hot tawa, smoke rising. YOUR HAND IS ON FIRE."""
    collage_bg(c, t)
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, H)), "#5B3A1A", 0.10, step=26)
    tawa(c, 860, 700, 560, t)
    for sx in (-1, 1):                       # flames licking up both sides of the pan
        for i in range(4):
            fx = 860 + sx * (470 + i * 40); hh = 210 + 60 * math.sin(t * 8 + i * 2.1 + sx)
            p = path(("M", fx - 46, 900), ("Q", fx - 40, 900 - hh * 0.6, fx + sx * 20, 900 - hh), ("Q", fx + 40, 900 - hh * 0.6, fx + 46, 900), ("Z",))
            cutout(c, lambda k, p=p, i=i: k.drawPath(p, paint(FLAME if i % 2 else FLAME2)), border=4, shadow=(3, 5))
    flat_hand(c, 800, 660, 1.7, t)
    c.drawOval(skia.Rect(640, 560, 900, 740), paint("#FF5A1F", 0.28 + 0.1 * math.sin(t * 6)))
    smoke(c, 760, 620, t, n=9, h=640, a=0.85)
    for i in range(6):
        a_ = math.radians(200 + i * 28)
        c.drawLine(780 + math.cos(a_) * 250, 650 + math.sin(a_) * 160, 780 + math.cos(a_) * 330, 650 + math.sin(a_) * 210, paint("#FFFFFF", 0.85, stroke=8))
    type_text(c, "TSSSSS", 420, 430, 64, 1.0, color=RED_INK)
    headline(c, "YOUR HAND IS ON FIRE", W / 2, 120, 80, 1.0, seed=4)
    head_calm(c, 1560, 470, 165, t, look=(-0.7, 0.4), mouth="smile", key="f0h")
    headline(c, "PAIN: 0", 1500, 860, 120, 1.0, seed=6, rot=-4, ink=RED_INK)


def s_face(c, t, t0):
    """Your calm face, sniffing. Smoke drifts past. You can't feel a thing."""
    collage_bg(c, t, )
    c.drawRect(skia.Rect(0, 0, W, H), paint("#2F6B66")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, H)), "#123A38", 0.25, step=26)
    head_calm(c, 960, 560, 330, t, look=(0.0, 0.7) if t < T(HK, "feel") else (0.0, 0.0))
    smoke(c, 520, 1050, t, n=5, h=900, a=0.5)
    bubble(c, "...IS THAT BURNING?", 1440, 190, 54, span(t, t0 + 0.1, t0 + 0.4), tail=(-260, 150))
    headline(c, "NO PAIN. AT ALL.", W / 2, 960, 70, span(t, T(HK, "cant") - 0.1, T(HK, "pain") + 0.2), seed=8, ink=RED_INK)


def s_super(c, t, t0):
    """Superpower? A paper cape on you... and every alarm in your body switching off."""
    collage_bg(c, t)
    tw = T(HK, "nothing")
    cx, cy = 760, 610
    person(c, cx, 1050, 2.6, t, key="you", i=1)
    if t < tw - 0.2:
        cutout(c, lambda k: k.drawPath(path(("M", cx - 110, 380), ("L", cx - 330, 1040), ("L", cx + 330, 1040), ("L", cx + 110, 380), ("Z",)), paint("#C0392B", 0.9)), border=6)
        headline(c, "SUPERPOWER?", 1420, 260, 84, span(t, T(HK, "superpower") - 0.1, T(HK, "superpower") + 0.4), seed=12)
    else:
        pts = [(cx, 230), (cx - 100, 470), (cx + 100, 500), (cx, 640), (cx - 34, 860), (cx + 34, 960)]
        for i, (x, y) in enumerate(pts):
            off = span(t, tw + 0.25 + i * 0.6, tw + 0.5 + i * 0.6)
            r = 34
            cutout(c, lambda k, x=x, y=y, off=off: (k.drawCircle(x, y, r, paint("#E63946" if off < 1 else "#6F675C")), k.drawRect(skia.Rect(x - 8, y + r - 4, x + 8, y + r + 10), paint("#4A4A55"))), border=4, shadow=(3, 5))
            if off >= 1:
                xmark(c, x, y, 0.55, 1.0)
        headline(c, "NO ALARMS LEFT", 1420, 260, 70, span(t, tw, tw + 0.4), seed=13, ink=RED_INK)
        headline(c, "YOUR BODY IS BREAKING", 1420, 880, 56, span(t, T(HK, "breaking") - 0.2, T(HK, "breaking") + 0.3), seed=14, rot=2)


# ---------------------------------------------------------------- THE TOE
LEG = [(250, 980), (430, 900), (700, 760), (980, 610), (1240, 470), (1420, 380), (1560, 330)]


def _along(pts, u):
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    d = max(0.0, min(1.0, u)) * sum(seg)
    for i, s_ in enumerate(seg):
        if d <= s_:
            a = d / s_ if s_ else 0
            return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * a, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * a
        d -= s_
    return pts[-1]


def leg_scene(c, t, key="leg", brain=True):
    collage_bg(c, t)
    dx, dy, _ = jit(key, t, 1.2)

    def d(k):
        limb(k, ((1560 + dx, 330 + dy), (900 + dx, 620 + dy), (330 + dx, 930 + dy)), 330, 170, SK, SKD)
        k.drawOval(skia.Rect(120 + dx, 900 + dy, 430 + dx, 1030 + dy), paint(SK))
        for i in range(5):
            k.drawOval(skia.Rect(100 + dx + i * 4, 905 + dy + i * 24, 150 + dx + i * 4, 935 + dy + i * 24), paint(SKL))
    cutout(c, d, border=8, shadow=(8, 12))
    c.drawPath(_poly(LEG, dx, dy), paint("#FFFFFF", 0.55, stroke=10))
    if brain:
        cutout(c, lambda k: (k.drawCircle(1640 + dx, 300 + dy, 105, paint("#E7A7B4")), [k.drawArc(skia.Rect(1570 + dx + i * 30, 240 + dy, 1640 + dx + i * 30, 340 + dy), 200, 140, False, paint("#B5647A", stroke=7)) for i in range(3)]), border=6, shadow=(5, 8))
        type_text(c, "BRAIN", 1640 + dx, 440 + dy, 38, 1.0)


def _poly(pts, dx=0, dy=0):
    p = skia.Path(); p.moveTo(pts[0][0] + dx, pts[0][1] + dy)
    for x, y in pts[1:]:
        p.lineTo(x + dx, y + dy)
    return p


def spark(c, x, y, color, r=34, glow_=1.0):
    c.drawCircle(x, y, r * 2.2, paint(color, 0.25 * glow_))
    cutout(c, lambda k: k.drawPath(paper_circle(x, y, r, seed=3), paint(color)), border=5, shadow=(3, 5))


def side_foot(k, x, y, s, color=SK, shade=SKD, light=SKL):
    """A bare foot seen from the side: shin coming down, heel at left, toes pointing right. (x, y) = ball of the foot on the floor."""
    limb(k, ((x - 170 * s, y - 760 * s), (x - 170 * s, y - 420 * s), (x - 150 * s, y - 140 * s)), 150 * s, 130 * s, color, shade)
    k.drawPath(path(("M", x - 260 * s, y - 40 * s), ("C", x - 270 * s, y - 200 * s, x - 90 * s, y - 230 * s, x - 40 * s, y - 150 * s),
                    ("C", x + 40 * s, y - 120 * s, x + 170 * s, y - 100 * s, x + 220 * s, y - 50 * s), ("C", x + 240 * s, y - 20 * s, x + 220 * s, y, x + 190 * s, y),
                    ("L", x - 220 * s, y), ("C", x - 250 * s, y, x - 262 * s, y - 20 * s, x - 260 * s, y - 40 * s), ("Z",)), paint(color))
    for i in range(4):
        k.drawOval(skia.Rect(x + (150 - i * 38) * s, y - (62 - i * 6) * s, x + (215 - i * 38) * s, y - (8 + i * 2) * s), paint(light))
    k.drawOval(skia.Rect(x + 168 * s, y - 60 * s, x + 206 * s, y - 36 * s), paint("#F1D3BC"))


def s_toe(c, t, t0):
    """Side view: a bare foot swings into the wooden bed leg. BANG."""
    collage_bg(c, t)
    th = T(TOE, "toe")
    hit = ease(span(t, t0, th))
    cutout(c, lambda k: (k.drawRect(skia.Rect(0, 900, W, H + 20), paint("#8B6B3A")), k.drawRect(skia.Rect(0, 890, W, 910), paint("#6B3F1D"))), border=4, shadow=(0, -6))
    cutout(c, lambda k: (k.drawRect(skia.Rect(1180, 300, 1300, 900), paint("#7A4A2A")), k.drawRect(skia.Rect(1150, 240, 1920, 420), paint("#9B6A3F")), k.drawRect(skia.Rect(1300, 160, 1920, 250), paint("#F4EFE3"))), border=8)
    fx = 420 + 520 * hit
    shake = 10 * math.sin(t * 60) * span(t, th, th + 0.2) * (1 - span(t, th + 0.2, th + 0.5))
    cutout(c, lambda k: side_foot(k, fx + shake, 900, 1.0), border=7, shadow=(6, 10))
    if t > th - 0.05:
        bubble(c, "BANG!", 1040, 560, 110, span(t, th - 0.05, th + 0.15), tail=(130, 180), ink=RED_INK)
        marker_circle(c, fx + 190, 860, 90, 70, span(t, th, th + 0.4), width=12)
    headline(c, "ONE SECOND IN", 420, 120, 60, 1.0, seed=21)


def s_twice(c, t, t0):
    """Two waves: the sharp flash races to the brain, the slow ache follows."""
    leg_scene(c, t)
    tf, ta = T(TOE, "flash"), T(TOE, "ache")
    u1 = span(t, tf, tf + 0.7)
    if 0 < u1:
        x, y = _along(LEG, u1); spark(c, x, y, GOLD)
        if u1 >= 1:
            bubble(c, "OW!", 1320, 160, 80, span(t, tf + 0.7, tf + 0.9), tail=(220, 110), ink=RED_INK)
    u2 = span(t, ta, ta + 9.0)
    if 0 < u2:
        x, y = _along(LEG, u2 * 0.55); spark(c, x, y, ACHE, r=40)
    headline(c, "IT HURTS TWICE", 520, 120, 66, span(t, T(TOE, "twice") - 0.2, T(TOE, "twice") + 0.3), seed=22)
    if t > tf:
        tag("1. SHARP FLASH", 420, 380, 44, rot=-4, when=tf)(c, t, t0)
    if t > ta:
        tag("2. SLOW ACHE", 760, 1010, 44, rot=3, when=ta)(c, t, t0)
    if t > T(TOE, "wires") - 0.3:
        headline(c, "TWO DIFFERENT WIRES", 1180, 980, 56, span(t, T(TOE, "wires") - 0.3, T(TOE, "wires") + 0.2), seed=23, rot=2)


def s_race(c, t, t0):
    """Lane race: the flash at car speed, the ache at walking speed."""
    collage_bg(c, t)
    tc, tw_ = T(TOE, "car"), T(TOE, "walking")
    for i, (y, colr, label, sub, when, speed) in enumerate([(380, GOLD, "SHARP FLASH", "ABOUT 72 KM/H", tc, 1.0), (790, ACHE, "SLOW ACHE", "UNDER 7 KM/H", tw_, 0.1)]):
        torn_strip(c, W / 2, y, 1840, 330, seed=31 + i, color="#EFE6D2", rot=0)
        c.drawLine(80, y + 80, 1840, y + 80, paint(INK, 0.25, stroke=6))
        u = ((t - t0) * 0.32 * speed) % 1.0 if i == 0 else min(1.0, (t - t0) * 0.32 * speed)
        x = 160 + 1600 * u
        if i == 0:
            cutout(c, lambda k, x=x, y=y: (k.drawRRect(rr(x - 110, y - 40, x + 110, y + 40, 20), paint("#C0392B")), k.drawRRect(rr(x - 60, y - 80, x + 50, y - 30, 14), paint("#E9DFC9")), k.drawCircle(x - 60, y + 45, 26, paint(INK)), k.drawCircle(x + 60, y + 45, 26, paint(INK))), border=5)
        else:
            person(c, x, y + 80, 0.55, t, key="walker", i=2)
        spark(c, x - (150 if i == 0 else 90), y, colr, r=26)
        type_text(c, label, 360, y - 150, 46, 1.0, align="center")
        if t > when - 0.4:
            tag(sub, 1500, y - 60, 52, rot=(-3 if i == 0 else 3), when=when - 0.4)(c, t, t0)
    src("Purves, Neuroscience: ~20 m/s vs < 2 m/s", t0 + 1.0)(c, t, t0)


def s_neither(c, t, t0):
    """Today? Nothing arrives. The brain waits. A red mark on the toe: injury number one."""
    leg_scene(c, t)
    bubble(c, "...?", 1330, 160, 90, span(t, t0 + 0.4, t0 + 0.8), tail=(220, 110))
    ti = T(TOE, "injury")
    marker_circle(c, 280, 960, 150, 110, span(t, ti - 0.2, ti + 0.4), width=14)
    if t > ti - 0.2:
        tag("INJURY #1", 470, 700, 54, rot=-5, when=ti - 0.2)(c, t, t0)
    headline(c, "NEITHER ONE SHOWS UP", 620, 120, 62, span(t, T(TOE, "neither") - 0.2, T(TOE, "neither") + 0.3), seed=24)


def rat(k, x, y, s, flip=1):
    k.save(); k.translate(x, y); k.scale(s * flip, s)
    k.drawOval(skia.Rect(-110, -48, 70, 48), paint("#5C5A60"))
    k.drawPath(path(("M", 50, -40), ("L", 140, 0), ("L", 50, 40), ("Z",)), paint("#5C5A60"))
    k.drawCircle(20, -50, 22, paint("#77737A")); k.drawCircle(112, -6, 6, paint("#111111"))
    k.drawPath(path(("M", -105, 10), ("Q", -200, 30, -250, -20)), paint("#8E8A90", stroke=7))
    k.restore()


def night_hand(c, t, t0, when, label=None, w=W, h=H):
    """Moonlit blanket, a sleeping hand, a paper rat creeping to the fingers."""
    c.drawRect(skia.Rect(0, 0, w, h), paint("#142033"))
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, w, h)), "#06101E", 0.35, step=26)
    cutout(c, lambda k: k.drawPath(paper_circle(w - 260, 190, 95, seed=5), paint("#F4EFE3")), border=6)
    cutout(c, lambda k: k.drawPath(path(("M", 0, h * 0.62), ("C", w * 0.3, h * 0.55, w * 0.6, h * 0.7, w, h * 0.6), ("L", w, h), ("L", 0, h), ("Z",)), paint("#3D5A80")), border=6)
    flat_hand(c, w * 0.42, h * 0.66, 1.0, t, key="nh", color="#8E6448", shade="#6E4A33", ang=10)
    u = ease(span(t, when - 1.2, when + 0.8))
    x = w * 1.05 - (w * 0.47) * u
    cutout(c, lambda k: rat(k, x, h * 0.64, 1.0, flip=-1), border=5, shadow=(5, 8))
    for i in range(3):
        type_text(c, "Z", w * 0.25 + i * 60, h * 0.35 - i * 70 - ((t * 30) % 40), 60 + i * 16, 1.0, color="#F4EFE3")
    if label:
        headline(c, label, w / 2, 120, 60, span(t, t0 + 0.3, t0 + 0.8), seed=26)


# ---------------------------------------------------------------- THE TEA / SCOTLAND
def clipping(c, x, y, w, h, title, lines, times, t, rot=-2, seed=41, key="clp", body=()):
    dx, dy, _ = jit(key, t, 1.2)
    c.save(); c.translate(x + dx, y + dy); c.rotate(rot)
    cutout(c, lambda k: k.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), paint("#FBF7EC")), border=4, shadow=(8, 12))
    c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, -h / 2 + 110), paint("#2A2420"))
    type_text(c, title, 0, -h / 2 + 55, 40, 1.0, color="#FBF7EC")
    for i, ln in enumerate(body):
        type_text(c, ln, -w / 2 + 60, -h / 2 + 175 + i * 52, 32, 1.0, color="#4A4038", align="left")
    for i, (ln, tm) in enumerate(zip(lines, times)):
        p = span(t, tm - 0.2, tm + 0.6)
        if p > 0:
            c.drawRect(skia.Rect(-w / 2 + 40, h / 2 - 260 + i * 110 - 40, w / 2 - 40, h / 2 - 260 + i * 110 + 40), paint("#FFE36E", 0.8 * p))
            type_text(c, ln, 0, h / 2 - 260 + i * 110, 40, p)
    tape(c, -w / 2 + 40, -h / 2, 140, 44, rot=-20); tape(c, w / 2 - 40, -h / 2, 140, 44, rot=18)
    c.restore()


def s_scotland(c, t, t0):
    collage_bg(c, t)
    clipping(c, 1080, 560, 1100, 860, "BRITISH JOURNAL OF ANAESTHESIA · 2019",
             ["\"often smelling her burning flesh", "before noticing any injury\""], [T(TEA, "smell", 2), T(TEA, "noticed")], t,
             body=("Microdeletion in a FAAH pseudogene", "identified in a patient with", "pain insensitivity.", "Raigmore Hospital, Inverness."))
    tag("SCOTLAND", 300, 260, 64, rot=-6, when=T(TEA, "scotland") - 0.2)(c, t, t0)
    headline(c, "THIS IS REAL", 330, 900, 66, span(t, T(TEA, "real") - 0.3, T(TEA, "real") + 0.2), seed=42, ink=RED_INK)


def s_hip(c, t, t0):
    """X-ray: a pelvis, two hip joints; the right one is worn flat. Age 65. Pain 0/10."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("#12161C"))
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, H)), "#000000", 0.3, step=26)
    dx, dy, _ = jit("xr", t, 1.0)
    bone = "#DDE6EE"

    def d(k):
        k.drawRect(skia.Rect(460 + dx, 100 + dy, 1460 + dx, 1000 + dy), paint("#1E2A38"))
        for sg in (-1, 1):
            cx = 960 + dx + sg * 230
            k.drawPath(path(("M", 960 + dx, 300 + dy), ("C", 960 + dx + sg * 120, 160 + dy, cx + sg * 220, 170 + dy, cx + sg * 200, 360 + dy),
                            ("C", cx + sg * 180, 470 + dy, cx + sg * 40, 470 + dy, cx, 440 + dy), ("C", 960 + dx + sg * 60, 520 + dy, 960 + dx + sg * 20, 560 + dy, 960 + dx, 560 + dy), ("Z",)), paint(bone, 0.8))
            worn = sg > 0
            k.drawOval(skia.Rect(cx - 75, 440 + dy - (40 if worn else 75), cx + 75, 440 + dy + 75), paint(bone, 0.95))
            k.drawPath(path(("M", cx - 40, 500 + dy), ("L", cx + 40, 500 + dy), ("L", cx + sg * 70 + 40, 960 + dy), ("L", cx + sg * 70 - 40, 960 + dy), ("Z",)), paint(bone, 0.85))
    cutout(c, d, border=8, shadow=(8, 12))
    tw = T(TEA, "worn")
    marker_circle(c, 1190 + dx, 450 + dy, 130, 110, span(t, tw - 0.2, tw + 0.5), width=14)
    tag("AGE 65", 300, 260, 64, rot=-5, when=T(TEA, "sixtyfive") - 0.2)(c, t, t0)
    if t > tw - 0.2:
        tag("WORN OUT", 1640, 300, 54, rot=4, when=tw - 0.2)(c, t, t0)
    if t > T(TEA, "never") - 0.2:
        stamp(c, 1620, 780, "PAIN 0/10", span(t, T(TEA, "never") - 0.2, T(TEA, "never") + 0.2), color="coral", rot=-10)

# ---------------------------------------------------------------- DAY THREE
def s_onein(c, t, t0):
    clip("kids_run", start=1.0)(c, t, t0)
    dim(0.25)(c, t, t0)
    tm = T(D3, "million")
    marker_circle(c, 1330, 470, 150, 190, span(t, tm - 0.3, tm + 0.3), width=14)
    headline(c, "IMAGINE BEING BORN THIS WAY", W / 2, 120, 58, span(t, T(D3, "imagine") - 0.2, T(D3, "imagine") + 0.3), seed=51)
    numcard("1 IN 1,000,000", "thought to be about one in a million", tm, x=520, y=760, w=760, h=330, big_size=96)(c, t, t0)



def s_knives(c, t, t0):
    """Stylised: an arm, three blade silhouettes. HE FELT NOTHING."""
    collage_bg(c, t)
    c.drawRect(skia.Rect(0, 0, W, H), paint("#3A2A3E", 0.55))
    dx, dy, _ = jit("arm", t, 1.0)
    cutout(c, lambda k: (limb(k, ((120 + dx, 760 + dy), (800 + dx, 640 + dy), (1420 + dx, 700 + dy)), 190, 140, MK, MKD), hand(k, 1520 + dx, 700 + dy, 110, 95, MK, MKD, spread=0.7)), border=8, shadow=(8, 12))
    tk = T(D3, "knives")
    for i, x in enumerate((650, 900, 1150)):
        q = ease_out(span(t, tk - 0.3 + i * 0.25, tk + i * 0.25))
        if q > 0:
            yy = 300 + (1 - q) * -300
            cutout(c, lambda k, x=x, yy=yy: (k.drawPath(path(("M", x - 22, yy), ("L", x, yy + 330), ("L", x + 22, yy), ("Z",)), paint("#C9D2DA")), k.drawRRect(rr(x - 34, yy - 150, x + 34, yy, 14), paint("#4A2E1E"))), border=5, shadow=(5, 8))
    tc = T(D3, "crowd")
    for i in range(9):
        q = span(t, tc - 0.3, tc + 0.2)
        if q > 0:
            c.drawCircle(120 + i * 210, 1040 - 40 * q, 70, paint("#1B1420", 0.8))
            c.drawRect(skia.Rect(60 + i * 210, 1060 - 40 * q, 180 + i * 210, 1120), paint("#1B1420", 0.8))
    if t > T(D3, "felt") - 0.2:
        stamp(c, 1400, 300, "HE FELT NOTHING", span(t, T(D3, "felt") - 0.2, T(D3, "felt") + 0.2), color="coral", rot=-8)


def s_roof(c, t, t0):
    """Dusk. An empty rooftop edge. Quiet."""
    lin(c, 0, 0, 0, H, ["#3B2A4F", "#B5533C", "#E9A86A"])
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, H)), "#1E1426", 0.18, step=26)
    cutout(c, lambda k: (k.drawRect(skia.Rect(0, 700, 1180, H + 20), paint("#5E4A40")), k.drawRect(skia.Rect(0, 660, 1200, 720), paint("#8A7262"))), border=8, shadow=(8, 12))
    for i in range(6):
        house(c, 1300 + i * 110, 1080, 1.4, lit=i % 2 == 0, col="#6F675C")
    p = span(t, T(D3, "fourteenth") - 0.3, T(D3, "birthday") + 0.3)
    if p > 0:
        type_text(c, "AROUND HIS 14TH BIRTHDAY", 600, 300, 54, p, color="#F4EFE3")


def s_nature(c, t, t0):
    collage_bg(c, t)
    clipping(c, 1000, 560, 1120, 860, "NATURE · 2006 · SCN9A",
             ["bit their own lips and tongues", "broke bones without noticing"], [T(D3, "bitten"), T(D3, "broken")], t, rot=2, seed=44, key="nat",
             body=("An SCN9A channelopathy causes", "congenital inability to", "experience pain.", "Three families, northern Pakistan."))
    tag("HIS RELATIVES", 300, 240, 56, rot=-5, when=T(D3, "relatives") - 0.3)(c, t, t0)


def s_fingers(c, t, t0):
    """A small child's hand, fingertips circled in red marker. Nothing tells them to stop."""
    collage_bg(c, t)
    dx, dy, _ = jit("kh", t, 1.2)
    cutout(c, lambda k: (limb(k, ((960 + dx, 1180 + dy), (960 + dx, 1000 + dy), (960 + dx, 900 + dy)), 230, 200, "#C68C62", "#96593A"), hand(k, 960 + dx, 740 + dy, 200, 0, "#C68C62", "#96593A", spread=1.0)), border=8, shadow=(8, 12))
    tf = T(D3, "fingers")
    for i, a in enumerate((-26, -9, 8, 25)):
        L_ = (1.75, 1.95, 1.9, 1.6)[i] * 200
        x = 960 + dx + math.sin(math.radians(a)) * L_
        y = 740 + dy - math.cos(math.radians(a)) * L_
        marker_circle(c, x, y + 30, 62, 62, span(t, tf - 0.6 + i * 0.15, tf - 0.2 + i * 0.15), width=10)
    headline(c, "LITTLE CHILDREN", 400, 140, 60, span(t, T(D3, "little") - 0.2, T(D3, "little") + 0.3), seed=55)
    headline(c, "NOTHING TELLS THEM TO STOP", W / 2, 990, 58, span(t, T(D3, "nothing", 2) - 0.2, T(D3, "nothing", 2) + 0.3), seed=56, ink=RED_INK)




# ---------------------------------------------------------------- MONTH SIX
def plaster(k, x, y, rot):
    k.save(); k.translate(x, y); k.rotate(rot)
    k.drawRRect(rr(-70, -24, 70, 24, 22), paint("#E8C39E")); k.drawRect(skia.Rect(-22, -20, 22, 20), paint("#F4DCC0"))
    k.restore()


def s_cuts(c, t, t0):
    collage_bg(c, t)
    dx, dy, _ = jit("cut", t, 1.2)

    def d(k):
        limb(k, ((960 + dx, 1180 + dy), (960 + dx, 1000 + dy), (960 + dx, 860 + dy)), 220, 180, MK, MKD)
        hand(k, 960 + dx, 700 + dy, 165, 0, MK, MKD, spread=1.0)
    cutout(c, d, border=8, shadow=(8, 12))
    tc = T(M6, "cuts")
    for i, (x, y, r) in enumerate([(890, 440, 30), (1060, 400, -25), (1150, 520, 60), (930, 760, 10)]):
        if t > tc - 0.6 + i * 0.2:
            cutout(c, lambda k, x=x, y=y, r=r: plaster(k, x + dx, y + dy, r), border=3, shadow=(3, 5))
    headline(c, "CUTS YOU DON'T REMEMBER", W / 2, 120, 60, span(t, tc - 0.3, tc + 0.3), seed=61)


def s_myth(c, t, t0):
    """The myth: fingertips 'rotting off'. MYTH stamp. Then the whole hand, with its pain nerves gone dark."""
    collage_bg(c, t)
    tm = T(M6, "myth")
    dx, dy, _ = jit("my", t, 1.2)
    whole = t > tm + 0.4

    def d(k):
        limb(k, ((960 + dx, 1180 + dy), (960 + dx, 1000 + dy), (960 + dx, 860 + dy)), 220, 180, MK, MKD)
        k.save(); k.translate(960 + dx, 700 + dy)
        for i, a in enumerate((-26, -9, 8, 25)):
            k.save(); k.rotate(a); L_ = (1.75, 1.95, 1.9, 1.6)[i] * 165 * (1.0 if whole else 0.55)
            k.drawRRect(rr(-33, -L_, 33, 0, 33), paint(MK)); k.restore()
        k.save(); k.rotate(-68); k.drawRRect(rr(-36, -1.35 * 165, 36, 0, 36), paint(MK)); k.restore()
        k.drawOval(skia.Rect(-129, -132, 129, 140), paint(MK))
        k.restore()
    cutout(c, d, border=8, shadow=(8, 12))
    if not whole:
        for i in range(4):
            c.drawLine(890 + i * 50, 450, 870 + i * 50 + (i % 2) * 20, 430, paint("#5A2A1A", 0.7, stroke=6))
    headline(c, "\"LEPROSY ROTS FINGERS\"", W / 2, 120, 70, span(t, T(M6, "leprosy") - 0.3, T(M6, "leprosy") + 0.4), seed=62)
    if t > tm - 0.3:
        stamp(c, 960, 560, "MYTH", span(t, tm - 0.3, tm), color="coral", rot=-14)


def s_nerves(c, t, t0):
    """A hand with gold nerve lines. They go dark, fingertip by fingertip."""
    collage_bg(c, t)
    dx, dy, _ = jit("nv", t, 1.2)
    cutout(c, lambda k: (limb(k, ((960 + dx, 1180 + dy), (960 + dx, 1000 + dy), (960 + dx, 860 + dy)), 220, 180, MK, MKD), hand(k, 960 + dx, 700 + dy, 165, 0, MK, MKD, spread=1.0)), border=8, shadow=(8, 12))
    tk = T(M6, "killing")
    for i, a in enumerate((-68, -26, -9, 8, 25)):
        L_ = (1.35, 1.75, 1.95, 1.9, 1.6)[i] * 165
        x = 960 + dx + math.sin(math.radians(a)) * L_ * 0.92
        y = 700 + dy - math.cos(math.radians(a)) * L_ * 0.92
        off = span(t, tk - 0.2 + i * 0.3, tk + 0.1 + i * 0.3)
        colr = GOLD if off < 1 else "#3A3540"
        c.drawPath(_poly([(960 + dx, 1080 + dy), (960 + dx, 760 + dy), (x, y)]), paint(colr, 0.9, stroke=9))
        c.drawCircle(x, y, 12, paint(colr))
    headline(c, "NOT EATEN. NUMB.", W / 2, 120, 64, span(t, T(M6, "eating") - 0.3, T(M6, "eating") + 0.3), seed=63)
    if t > tk:
        headline(c, "THE NERVES THAT FEEL PAIN", W / 2, 990, 56, span(t, T(M6, "nerves") - 0.2, T(M6, "nerves") + 0.3), seed=64, ink=RED_INK)


def s_shoe(c, t, t0):
    collage_bg(c, t)
    dx, dy, _ = jit("sh", t, 1.2)
    def shoe(k):
        k.drawPath(path(("M", 520 + dx, 800 + dy), ("L", 520 + dx, 470 + dy), ("C", 620 + dx, 430 + dy, 760 + dx, 430 + dy, 820 + dx, 480 + dy),
                        ("C", 900 + dx, 560 + dy, 1100 + dx, 600 + dy, 1300 + dx, 640 + dy), ("C", 1440 + dx, 670 + dy, 1500 + dx, 730 + dy, 1500 + dx, 800 + dy), ("Z",)), paint("#7A4A2A"))
        k.drawRect(skia.Rect(500 + dx, 800 + dy, 1520 + dx, 860 + dy), paint("#2A1A10"))
        k.drawPath(path(("M", 520 + dx, 470 + dy), ("C", 620 + dx, 430 + dy, 760 + dx, 430 + dy, 820 + dx, 480 + dy), ("L", 800 + dx, 520 + dy), ("C", 740 + dx, 480 + dy, 620 + dx, 480 + dy, 540 + dx, 510 + dy), ("Z",)), paint("#2A1A10"))
        for i in range(5):
            x0 = 860 + dx + i * 70
            k.drawLine(x0, 540 + dy + i * 16, x0 + 60, 590 + dy + i * 16, paint("#F4EFE3", stroke=9))
        k.drawCircle(1180 + dx, 700 + dy, 10, paint("#C9D2DA"))
    cutout(c, shoe, border=8, shadow=(8, 12))
    marker_circle(c, 1200 + dx, 700 + dy, 170, 100, span(t, T(M6, "cut") - 0.2, T(M6, "cut") + 0.4), width=13)
    headline(c, "A SHOE THAT CUTS ALL DAY", W / 2, 140, 62, span(t, T(M6, "shoe") - 0.2, T(M6, "shoe") + 0.3), seed=65)


def s_rats(c, t, t0):
    night_hand(c, t, t0, T(M6, "bit"), label="AT NIGHT")
    if t > T(M6, "slept") - 0.2:
        headline(c, "THEY SLEPT RIGHT THROUGH IT", W / 2, 990, 58, span(t, T(M6, "slept") - 0.2, T(M6, "slept") + 0.4), seed=66, ink=RED_INK)


def s_book(c, t, t0):
    collage_bg(c, t)
    dx, dy, _ = jit("bk", t, 1.2)
    c.save(); c.translate(960 + dx, 560 + dy); c.rotate(-4)
    cutout(c, lambda k: (k.drawRect(skia.Rect(-300, -400, 300, 400), paint("#2F5D8A")), k.drawRect(skia.Rect(-300, -400, -250, 400), paint("#1E3D5C"))), border=6, shadow=(9, 13))
    type_text(c, "PAIN", 20, -200, 120, 1.0, color="#FBF7EC")
    type_text(c, "THE GIFT", 20, -40, 66, 1.0, color="#FFD23F")
    type_text(c, "NOBODY WANTS", 20, 40, 60, 1.0, color="#FFD23F")
    type_text(c, "PAUL BRAND · 1993", 20, 300, 34, 1.0, color="#FBF7EC")
    c.restore()
    headline(c, "\"THE GIFT NOBODY WANTS\"", W / 2, 1000, 54, span(t, T(M6, "gift") - 0.3, T(M6, "gift") + 0.3), seed=67, ink=RED_INK)


# ---------------------------------------------------------------- THE TWIST
def s_foot(c, t, t0, w=W, h=H, ox=0):
    """A foot: nerve lines dim from the toes up."""
    collage_bg(c, t, W=w, H=h)
    dx, dy, _ = jit("ft", t, 1.2)
    cx = w / 2 + ox
    cutout(c, lambda k: (limb(k, ((cx - 120 + dx, -40 + dy), (cx - 100 + dx, 300 + dy), (cx - 60 + dx, 560 + dy)), 230, 200, "#9A6A48", "#7A4E33"),
                         k.drawOval(skia.Rect(cx - 260 + dx, 520 + dy, cx + 420 + dx, 820 + dy), paint("#9A6A48")),
                         [k.drawOval(skia.Rect(cx + 330 + dx, 540 + dy + i * 52, cx + 420 + dx, 590 + dy + i * 52), paint("#B98460")) for i in range(5)]), border=8, shadow=(8, 12))
    tk = T(TW, "kill")
    for i in range(5):
        off = span(t, tk - 0.3 + (4 - i) * 0.25, tk + (4 - i) * 0.25)
        colr = GOLD if off < 1 else "#3A3540"
        c.drawPath(_poly([(cx - 90 + dx, 80 + dy), (cx - 40 + dx, 560 + dy), (cx + 360 + dx, 565 + dy + i * 52)]), paint(colr, 0.85, stroke=8))


def s_twistfoot(c, t, t0):
    s_foot(c, t, t0)
    headline(c, "IT KILLS THE NERVES IN THE FEET", W / 2, 990, 56, span(t, T(TW, "nerves") - 0.3, T(TW, "nerves") + 0.3), seed=71)
    tag("HIGH SUGAR", 340, 200, 56, rot=-5, when=T(TW, "sugar") - 0.3)(c, t, t0)


def s_stone(c, t, t0):
    """Three quiet dangers pop in: a stone in the shoe, a cracked heel, a cut."""
    collage_bg(c, t)
    items = [("A STONE IN THE SHOE", T(TW, "stone"), 380), ("A CRACK IN THE HEEL", T(TW, "crack"), 960), ("A CUT THAT NEVER HURTS", T(TW, "cut"), 1540)]
    for i, (s, when, x) in enumerate(items):
        q = back_out(span(t, when - 0.3, when + 0.1))
        if q <= 0:
            continue
        c.save(); c.translate(x, 520); c.scale(q, q)
        index_card(c, 0, 0, 500, 560, rot=(-3, 2, -2)[i], seed=70 + i)
        if i == 0:
            cutout(c, lambda k: (k.drawPath(path(("M", -200, 90), ("C", -180, -60, 60, -90, 200, 40), ("L", 200, 90), ("Z",)), paint("#6B3F1D")), k.drawPath(paper_circle(-40, 30, 34, seed=9), paint("#9C9488"))), border=4)
        elif i == 1:
            cutout(c, lambda k: k.drawOval(skia.Rect(-170, -110, 170, 110), paint("#9A6A48")), border=4)
            marker_line(c, [(-60, -80), (-20, -10), (-50, 40), (0, 100)], 1.0, color="#5A2A1A", width=8)
        else:
            cutout(c, lambda k: hand(k, 0, 60, 90, 0, "#9A6A48", "#7A4E33"), border=4)
            marker_line(c, [(-40, -40), (40, -10)], 1.0, color="#C0392B", width=8)
        type_text(c, s, 0, 220, 34, 1.0)
        c.restore()


def s_clock30(c, t, t0):
    """A 30-second paper clock ring sweeps once; a leg outline fades."""
    collage_bg(c, t)
    t30 = T(TW, "thirty")
    u = span(t, t30 - 0.3, t30 + 5.0)
    cx, cy, r = 700, 560, 300
    cutout(c, lambda k: k.drawPath(paper_circle(cx, cy, r, seed=2), paint("#FBF7EC")), border=8, shadow=(8, 12))
    if u > 0:
        p = skia.Path(); p.moveTo(cx, cy); p.arcTo(skia.Rect(cx - r + 20, cy - r + 20, cx + r - 20, cy + r - 20), -90, 360 * u, False); p.close()
        c.drawPath(p, paint("#E63946", 0.8))
    type_text(c, "30 s", cx, cy, 110, 1.0)
    gone = span(t, T(TW, "loses") - 0.2, T(TW, "leg") + 0.4)
    if gone < 1:
        c.saveLayer(skia.Rect(0, 0, W, H), paint("#000000", 1 - gone))
        cutout(c, lambda k: side_foot(k, 1470, 960, 1.0, color="#9A6A48", shade="#7A4E33", light="#B98460"), border=6)
        c.restore()
    if gone > 0.3:
        for i in range(24):
            y0 = 200 + i * 32
            c.drawLine(1300, y0, 1300, y0 + 16, paint(INK, 0.6 * gone, stroke=6)); c.drawLine(1450, y0, 1450, y0 + 16, paint(INK, 0.6 * gone, stroke=6))
    headline(c, "EVERY 30 SECONDS: A LEG", 1250, 140, 58, span(t, T(TW, "loses") - 0.3, T(TW, "leg") + 0.2), seed=72, ink=RED_INK)
    src("WHO / The Lancet, 2005 (world)", T(TW, "w") - 0.2)(c, t, t0)


# ---------------------------------------------------------------- ENDING
def s_dna(c, t, t0):
    collage_bg(c, t)
    for i in range(16):
        y = 140 + i * 52
        ph = t * 1.5 + i * 0.5
        x1, x2 = 960 + 260 * math.sin(ph), 960 - 260 * math.sin(ph)
        c.drawLine(x1, y, x2, y, paint("#6F675C", 0.6, stroke=6))
        cutout(c, lambda k, x1=x1, y=y, i=i: k.drawCircle(x1, y, 20, paint("#C0392B" if i % 2 else "#2F5D8A")), border=3, shadow=(2, 3))
        cutout(c, lambda k, x2=x2, y=y, i=i: k.drawCircle(x2, y, 20, paint("#2E8B57" if i % 2 else "#E8B13A")), border=3, shadow=(2, 3))
    tag("HER GENES", 380, 260, 58, rot=-5, when=T(EN, "genes") - 0.3)(c, t, t0)
    headline(c, "BETTER PAINKILLERS?", 1460, 900, 62, span(t, T(EN, "painkillers") - 0.3, T(EN, "painkillers") + 0.3), seed=81)


def s_gotyou(c, t, t0):
    """The toe again: the slow ache climbs, and this time it glows warm."""
    leg_scene(c, t, key="leg2")
    ta = T(EN, "ache")
    u = span(t, ta - 0.8, ta + 4.5)
    if u > 0:
        x, y = _along(LEG, u); spark(c, x, y, "#F2B44C", r=44, glow_=1.8)
    if t > T(EN, "ive") - 0.3:
        headline(c, "\"I'VE GOT YOU.\"", 1300, 900, 86, span(t, T(EN, "ive") - 0.3, T(EN, "ive") + 0.2), seed=82, ink=RED_INK)


def tease_bg(c, t):
    collage_bg(c, t)
    cutout(c, lambda k: k.drawRect(skia.Rect(560, 380, 1360, 900), paint("#FDFCF7")), border=6)
    type_text(c, "BATTERY", 960, 470, 62, 1.0)
    cutout(c, lambda k: (k.drawRRect(rr(700, 560, 1180, 780, 30), paint("#2A2420")), k.drawRect(skia.Rect(1180, 620, 1220, 720), paint("#2A2420")), k.drawRRect(rr(720, 580, 1160, 760, 22), paint("#2E8B57"))), border=4)
    stamp(c, 1000, 820, "NEVER EMPTY", 1.0, color="coral", rot=-10)


# ---------------------------------------------------------------- round-2 drawings (quality-gate fixes)
def s_teaglass(c, t, t0):
    """A steaming glass of tea straight off the stove; the thermometer is in the red, the tag says WARM."""
    collage_bg(c, t)
    flames(c, 760, 1000, 420, t)
    dx, dy, _ = jit("tg", t, 1.2)
    cutout(c, lambda k: (k.drawPath(path(("M", 600 + dx, 420 + dy), ("L", 920 + dx, 420 + dy), ("L", 880 + dx, 900 + dy), ("L", 640 + dx, 900 + dy), ("Z",)), paint("#E9F2F5", 0.9)),
                         k.drawPath(path(("M", 612 + dx, 520 + dy), ("L", 908 + dx, 520 + dy), ("L", 880 + dx, 890 + dy), ("L", 640 + dx, 890 + dy), ("Z",)), paint("#B5702E"))), border=7, shadow=(8, 12))
    smoke(c, 760, 400, t, n=6, h=360, a=0.8)
    cutout(c, lambda k: (k.drawRRect(rr(1300 + dx, 260 + dy, 1380 + dx, 860 + dy, 40), paint("#FBF7EC")), k.drawCircle(1340 + dx, 900 + dy, 70, paint("#E63946")),
                         k.drawRRect(rr(1322 + dx, 300 + dy, 1358 + dx, 880 + dy, 18), paint("#E63946"))), border=6, shadow=(6, 10))
    head_calm(c, 1640, 560, 170, t, look=(-0.6, 0.2), mouth="smile", key="tgh")
    if t > T(TEA, "warm") - 0.6:
        bubble(c, "...JUST WARM.", 1600, 220, 54, span(t, T(TEA, "warm") - 0.6, T(TEA, "warm") - 0.3), tail=(0, 140))
    headline(c, "STRAIGHT OFF THE STOVE", W / 2, 120, 60, span(t, T(TEA, "straight") - 0.2, T(TEA, "straight") + 0.4), seed=91)
    if t > T(TEA, "blisters") - 0.3:
        tag("TONGUE: BLISTERED", 380, 330, 46, rot=-5, when=T(TEA, "blisters") - 0.3)(c, t, t0)


def s_street(c, t, t0):
    """Northern Pakistan: a street show. A ring of crowd, a boy on burning coals. PAIN: 0."""
    lin(c, 0, 0, 0, H, ["#2B2030", "#5A3A3A", "#7A4A2E"])
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, H)), "#120A10", 0.3, step=26)
    tc = T(D3, "coals")
    cutout(c, lambda k: k.drawOval(skia.Rect(360, 760, 1560, 1000), paint("#2B1A12")), border=6)
    for i in range(30):
        x = 430 + (i % 10) * 110; y = 800 + (i // 10) * 60
        g = 0.55 + 0.45 * math.sin(t * 5 + i * 1.3)
        c.drawCircle(x, y, 30, paint("#F25C1E", g)); c.drawCircle(x, y, 15, paint("#FFD23F", g))
    u = span(t, tc - 0.4, tc + 3.0)
    person(c, 600 + 700 * u, 900, 2.0, t, key="boy", child=True, i=3)
    for i in range(11):
        x = 80 + i * 180; y = 1080 + (i % 2) * 20
        c.drawCircle(x, y - 210, 62, paint("#140C12", 0.9)); c.drawRRect(rr(x - 80, y - 150, x + 80, y + 40, 40), paint("#140C12", 0.9))
    tag("NORTHERN PAKISTAN", 380, 150, 54, rot=-4, when=T(D3, "pakistan") - 0.3)(c, t, t0)
    if t > T(D3, "street") - 0.3:
        headline(c, "THE STREET SHOW", 1450, 150, 60, span(t, T(D3, "street") - 0.3, T(D3, "street") + 0.2), seed=52)
    if t > tc:
        stamp(c, 1500, 520, "PAIN: 0", span(t, tc, tc + 0.3), color="coral", rot=-8)


def s_stopstove(c, t, t0):
    """Pain is what stops you: a hand reaches for the flame, a red STOP yanks it back."""
    collage_bg(c, t)
    flames(c, 1450, 1000, 520, t)
    cutout(c, lambda k: k.drawRect(skia.Rect(1120, 1000, 1780, 1060), paint("#3A3540")), border=5)
    a, b = T(D3, "isnt"), T(D3, "stops")
    reach = ease(span(t, t0, a + 0.6)) * (1 - ease(span(t, b - 0.1, b + 0.25)))
    hx = 420 + 620 * reach
    cutout(c, lambda k: (limb(k, ((hx - 700, 860), (hx - 350, 820), (hx - 90, 790)), 170, 140, MK, MKD), hand(k, hx, 780, 105, 90, MK, MKD, spread=0.8)), border=7, shadow=(6, 10))
    headline(c, "PAIN ISN'T WHAT HURTS YOU.", W / 2, 150, 70, span(t, a - 0.6, a + 0.2), seed=57)
    if t > b - 0.15:
        q = back_out(span(t, b - 0.15, b + 0.15))
        c.save(); c.translate(1180, 470); c.scale(q, q)
        p = skia.Path()
        for i in range(8):
            ang = math.radians(22.5 + i * 45); (p.moveTo if i == 0 else p.lineTo)(math.cos(ang) * 190, math.sin(ang) * 190)
        p.close()
        cutout(c, lambda k: k.drawPath(p, paint("#E63946")), border=8, shadow=(6, 10))
        type_text(c, "STOP", 0, 0, 110, 1.0, color="#FFFFFF")
        c.restore()
        headline(c, "PAIN IS WHAT STOPS YOU.", W / 2, 990, 84, span(t, b - 0.2, b + 0.3), seed=58, ink=RED_INK)


def s_people(c, t, t0):
    """101 million: a crowd of paper people, about one in nine marked red (11.4%)."""
    collage_bg(c, t)
    tm = T(TW, "million")
    n = 0
    for r_ in range(5):
        for q_ in range(18):
            x = 110 + q_ * 100; y = 330 + r_ * 150
            red = (r_ * 18 + q_) % 9 == 4
            on = red and t > tm - 0.6 + n * 0.05
            n += red
            cutout(c, lambda k, x=x, y=y, on=on: (k.drawCircle(x, y - 40, 22, paint("#C0392B" if on else "#6F675C")), k.drawRRect(rr(x - 26, y - 14, x + 26, y + 60, 18), paint("#C0392B" if on else "#8A8174"))), border=3, shadow=(2, 3))
    numcard("101 MILLION", "Indians with diabetes · about 1 in 9 (ICMR-INDIAB, 2023)", tm, x=W / 2, y=900, w=1100, h=300, big_size=110, rot=-2)(c, t, t0)


def s_doctor(c, t, t0):
    """The cut never hurts, so the doctor's door stays shut."""
    collage_bg(c, t)
    cutout(c, lambda k: (k.drawRect(skia.Rect(1120, 160, 1620, 1000), paint("#6B3F1D")), k.drawRect(skia.Rect(1160, 200, 1580, 1000), paint("#8B5A32")), k.drawCircle(1520, 620, 18, paint("#E8B13A"))), border=8, shadow=(8, 12))
    index_card(c, 1370, 330, 300, 110, rot=2, seed=12); type_text(c, "DOCTOR", 1370, 330, 46, 1.0)
    side_foot_draw = lambda k: side_foot(k, 560, 900, 1.0, color="#9A6A48", shade="#7A4E33", light="#B98460")
    cutout(c, side_foot_draw, border=7, shadow=(6, 10))
    marker_circle(c, 420, 870, 110, 60, span(t, t0 + 0.3, t0 + 0.9), width=12)
    if t > T(TW, "doctor") - 0.3:
        stamp(c, 1370, 640, "NEVER SHOWN", span(t, T(TW, "doctor") - 0.3, T(TW, "doctor")), color="coral", rot=-12)


def s_checkfeet(c, t, t0):
    """Two hands hold an older foot; a magnifying glass finds the small cut."""
    collage_bg(c, t)
    dx, dy, _ = jit("cf", t, 1.2)
    cutout(c, lambda k: side_foot(k, 1000 + dx, 820 + dy, 1.3, color="#9A6A48", shade="#7A4E33", light="#B98460"), border=8, shadow=(8, 12))
    cutout(c, lambda k: (hand(k, 760 + dx, 760 + dy, 110, 60, MK, MKD, grip=True), hand(k, 1290 + dx, 690 + dy, 110, -60, MK, MKD, grip=True)), border=6, shadow=(5, 8))
    u = ease(span(t, t0 + 0.2, T(EN, "check") + 0.2))
    mx, my = 1500 - 420 * u, 300 + 440 * u
    cutout(c, lambda k: (k.drawCircle(mx, my, 120, paint("#CFE6EE", 0.55)), k.drawCircle(mx, my, 120, paint("#2A2420", stroke=18)), k.drawLine(mx + 85, my - 85, mx + 220, my - 220, paint("#2A2420", stroke=30))), border=6)
    if u >= 1:
        marker_circle(c, mx, my, 60, 40, span(t, T(EN, "check") + 0.2, T(EN, "check") + 0.6), width=10)
    headline(c, "CHECK THEIR FEET TONIGHT", W / 2, 130, 64, span(t, T(EN, "check") - 0.2, T(EN, "check") + 0.4), seed=93)


def s_switch(c, t, t0):
    """A big paper switch: PAIN ON / OFF, for the comment question."""
    collage_bg(c, t)
    dx, dy, _ = jit("sw", t, 1.2)
    cutout(c, lambda k: (k.drawRRect(rr(760 + dx, 380 + dy, 1160 + dx, 720 + dy, 40), paint("#FBF7EC")), k.drawRRect(rr(880 + dx, 420 + dy, 1040 + dx, 680 + dy, 30), paint("#3A3540"))), border=8, shadow=(8, 12))
    flip = ease(span(t, T(D3, "switch") - 0.1, T(D3, "switch") + 0.4))
    ky = 450 + 140 * flip
    cutout(c, lambda k: k.drawRRect(rr(890 + dx, ky + dy, 1030 + dx, ky + 90 + dy, 22), paint("#E63946" if flip < 0.5 else "#6F675C")), border=4)
    type_text(c, "PAIN ON", 960, 330, 52, 1.0); type_text(c, "OFF", 960, 780, 52, 1.0)
    comment_card(c, W / 2, 940, 0.9, "WOULD YOU SWITCH OFF YOUR PAIN FOR A DAY?", span(t, T(D3, "would"), T(D3, "would") + 0.6), t)


def s_scale(c, t, t0):
    """A pain scale from 1 to 10 on a torn strip, for the second comment question."""
    collage_bg(c, t)
    torn_strip(c, W / 2, 460, 1600, 220, seed=95, color="#EFE6D2")
    cols = ["#2E8B57", "#5FA84A", "#94B83C", "#C9C232", "#E8B13A", "#E8962E", "#E07A1F", "#D9573D", "#C0392B", "#8E2A20"]
    for i in range(10):
        q = back_out(span(t, t0 + 0.2 + i * 0.12, t0 + 0.5 + i * 0.12))
        if q > 0:
            x = 280 + i * 150
            cutout(c, lambda k, x=x, i=i, q=q: k.drawPath(paper_circle(x, 460, 60 * q, seed=i), paint(cols[i])), border=4, shadow=(3, 5))
            type_text(c, str(i + 1), x, 460, 54, 1.0, color="#FFFFFF")
    comment_card(c, W / 2, 860, 0.95, "WHAT'S THE WORST PAIN YOU'VE EVER FELT?", span(t, T(EN, "whats"), T(EN, "whats") + 0.6), t)


def s_ratstease(c, t, t0):
    night_hand(c, t, t0, T(TOE, "rats"), label="MONTH 6: RATS")
    if t > T(TOE, "wake") - 0.3:
        headline(c, "YOU WOULDN'T WAKE UP", W / 2, 990, 58, span(t, T(TOE, "wake") - 0.3, T(TOE, "wake") + 0.3), seed=11, rot=2, ink=RED_INK)


def SHOTS():
    return [
        # HOOK
        (0.0, s_frame0, "cut"),
        (at(HK, "its", -0.2), s_face, "cut"),
        (at(HK, "sounds", -0.2), s_super, "cut"),
        (at(HK, "and", -0.2), L("elder1", hl("SOMEONE IN YOUR HOME?", T(HK, "someone"), y=980, size=62), start=18.0), "cut"),
        # ONE SECOND IN
        (B(TOE) - 0.6, card("ONE SECOND IN", "The toe"), "fade"),
        (at(TOE, "you", -0.3), s_toe, "cut"),
        (at(TOE, "normally", -0.2), s_twice, "cut"),
        (at(TOE, "the", -0.2, 3), s_race, "cut"),
        (at(TOE, "today", -0.2), s_neither, "cut"),
        (at(TOE, "by", -0.3), s_ratstease, "cut"),
        # MINUTE TEN
        (B(TEA) - 0.6, card("MINUTE 10", "The tea"), "fade"),
        (at(TEA, "you", -0.2), s_teaglass, "cut"),
        (at(TEA, "you", -0.2, 2), L("mother_cook", hl("THE TAWA HEATS UP", T(TEA, "tawa"), y=140, size=60), start=6.0), "cut"),
        (at(TEA, "and", -0.2), L("pan_smoke", hl("THAT SMELL AGAIN...", T(TEA, "smell"), y=140, size=62), start=8.0), "cut"),
        (at(TEA, "this", -0.3), s_scotland, "cut"),
        (at(TEA, "at", -0.2), s_hip, "cut"),
        (at(TEA, "so", -0.3), L("child_sleep", hl("AND A CHILD?", T(TEA, "child"), y=980, size=66), start=4.0), "cut"),
        # DAY THREE
        (B(D3) - 0.6, card("DAY 3", "The street show"), "fade"),
        (at(D3, "now", -0.2), s_onein, "cut"),
        (at(D3, "in", -0.2, 2), s_street, "cut"),
        (at(D3, "he", -0.2, 2), s_knives, "cut"),
        (at(D3, "around", -0.3), s_roof, "fade"),
        (at(D3, "his", -0.3, 3), s_nature, "cut"),
        (at(D3, "little", -0.3), s_fingers, "cut"),
        (at(D3, "pain", -0.2), s_stopstove, "cut"),
        (at(D3, "if", -0.2), L("kids_run", hl("HIT LIKE, SO IT REACHES SOMEONE ELSE", T(D3, "like"), y=980, size=54), kr("happy"), start=6.0, d=0.15), "cut"),
        (at(D3, "would", -0.2), s_switch, "cut"),
        # MONTH SIX
        (B(M6) - 0.6, card("MONTH 6", "The rats"), "fade"),
        (at(M6, "your", -0.2), s_cuts, "cut"),
        (at(M6, "youve", -0.2), s_myth, "cut"),
        (at(M6, "nineteen", -0.6), india_pin("VELLORE · 1946", 79.13, 12.92, pin_at=T(M6, "vellore")), "cut"),
        (at(M6, "he", -0.2), s_nerves, "cut"),
        (at(M6, "so", -0.2), L("burner", hl("A HOT STOVE", T(M6, "stove"), y=140, size=62), start=4.0), "cut"),
        (at(M6, "or", -0.2), s_shoe, "cut"),
        (at(M6, "and", -0.3), s_rats, "cut"),
        (at(M6, "he", -0.2, 2), s_book, "cut"),
        # THE TWIST (after the hard silence)
        (B(TW) - 0.4, L("elder2", hl("YOU DON'T HAVE TO BE BORN LIKE THIS", T(TW, "you", 2), y=980, size=54), start=3.0, d=0.15), "fade"),
        (at(TW, "it", -0.2), L("india_homes_night", hl("SOMEONE IN YOUR HOME", T(TW, "someone"), y=980, size=62), start=0.0, rate=0.6), "cut"),
        (at(TW, "one", -0.3), L("city_crowd", hl("INDIANS WITH DIABETES", T(TW, "indians"), y=980, size=60), start=2.0, d=0.1), "cut"),
        (at(TW, "diabetes", -0.6), s_people, "cut"),
        (at(TW, "over", -0.2), s_twistfoot, "cut"),
        (at(TW, "a", -0.3), s_stone, "cut"),
        (at(TW, "so", -0.2), s_doctor, "cut"),
        (at(TW, "w", -0.5), s_clock30, "cut"),
        (at(TW, "not", -0.3), L("elder2", hl("BECAUSE IT DIDN'T HURT AT ALL", T(TW, "because", 2), y=980, size=58), start=12.0, d=0.2), "cut"),
        # ENDING
        (B(EN) - 0.4, s_dna, "fade"),
        (at(EN, "so", -0.2), s_gotyou, "cut"),
        (at(EN, "if", -0.2), L("hand_hold_v", hl("SOMEONE AT HOME WITH DIABETES?", T(EN, "diabetes"), y=140, size=56), start=1.0, focus=0.5), "cut"),
        (at(EN, "and", -0.3, 3), s_checkfeet, "cut"),
        (at(EN, "whats", -0.2), s_scale, "cut"),
        (at(EN, "and", -0.2, 4), L("india_homes_night", hl("SUBSCRIBE FOR THE NEXT WHAT IF", T(EN, "subscribe"), y=980, size=56), start=0.0, rate=0.6), "cut"),
        (at(EN, "next", -0.2, 2), tease("NEXT: WHAT IF YOU NEVER FELT TIRED?", bg=tease_bg), "cut"),
        (E(EN) + 0.3, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
