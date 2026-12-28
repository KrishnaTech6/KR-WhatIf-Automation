"""Shot list for 'What If You Couldn't Feel Pain?' (paper collage, smooth 30 fps motion).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E.
Redrawn 28 Dec 2026 (Krishna: better animation, no roti clip): real sets, one 'you' character, printed paper
stickers for hands / feet / objects, staged motion. No gore: injuries stay stylised paper pieces."""
from sets import *  # noqa: F401,F403
from sets import _room
from krwi.style import type_font

HK, TOE, TEA, D3, M6, TW, EN = ("hook", "one_second_in", "minute_ten", "day_three", "month_six", "the_twist", "the_ending")
GB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gb.json")))


def L(name, *fns, start=0.0, d=0.0, **kw):
    return layer(clip(name, start=start, **kw), *([dim(d)] if d else []), *fns)


def strip(c, s, x, y, size, when, t, seed=3, rot=-2, ink=INK, d=0.4):
    """Headline strip: slaps in with a small overshoot, then types."""
    q = settle(t, when - 0.12, 0.45)
    if q > 0:
        c.save(); c.translate(x, y); c.scale(0.82 + 0.18 * q, 0.82 + 0.18 * q); c.rotate((1 - q) * 5)
        headline(c, s, 0, 0, size, max(0.05, span(t, when - 0.05, when + d)), seed=seed, rot=rot, ink=ink); c.restore()


def label(c, s, x, y, size, when, t, rot=-3, color=RED_INK, seed=9):
    """Small taped card that drops in."""
    f = fall(t, when - 0.3, 260, 0.6)
    if f is not None:
        w = text_w(s, type_font(s, size)) + size * 1.5
        c.save(); c.translate(x, y + f); c.rotate(rot); index_card(c, 0, 0, w, size * 2.1, rot=0, seed=seed)
        type_text(c, s, 0, size * .12, size, 1.0, color=color); c.restore()


def slam(c, s, x, y, when, t, rot=-10, k=1.0, card=False):
    """Rubber stamp: comes down big, hits, shakes a hair."""
    if t < when - 0.12:
        return
    u = ease_out(span(t, when - 0.12, when + 0.06)); sh = 7 * (1 - span(t, when + .06, when + .3)) * (t > when + .05)
    c.save(); c.translate(x + sh * math.sin(t * 70), y); c.scale(k * (2.2 - 1.2 * u), k * (2.2 - 1.2 * u))
    if card:                                       # on dark scenes: stamped on a torn paper scrap
        torn_strip(c, 0, 0, text_w(s, type_font(s, 72)) + 150, 170, seed=len(s), rot=rot)
    stamp(c, 0, 0, s, 1.0, color="coral", rot=rot); c.restore()


# ================================================================ HOOK
def s_frame0(c, t, t0):
    """Frame 0: you, smiling, your bare hand flat on a red-hot tawa. PAIN: 0."""
    kitchen(c)
    bx, by = 1310, 565
    you(c, bx, by, 1.22, t, look=(-0.75, 0.55) if (t % 2.6) < 1.7 else (0.1, 0.0), mouth="smile", tilt=-3 + 2 * math.sin(t * 1.4),
        arms=[dict(s=(128, 70), h=(196, 236), bend=-1, l1=130, l2=120, sticker="", size=100)])
    counter(c)
    x, ty, ry = stove(c, 640, t, 1.0, rx=430)
    fires(c, [(238, 792, .95), (330, 838, .7), (1000, 800, .9), (905, 842, .66), (178, 830, .62)], t, h=250)
    hx, hy = 660, ty + 6
    c.drawOval(rect(hx - 250, hy - 62, hx + 130, hy + 78), paint("#1A0D08", .45))

    def d(k):
        s_, w_ = (bx - 150, by + 80), (hx + 128, hy + 8)
        e = elbow(s_, w_, 225, 250, -1)
        taper(k, e, w_, 92, 74, SK); taper(k, s_, e, 118, 96, SK)
        m = (s_[0] + (e[0] - s_[0]) * .7, s_[1] + (e[1] - s_[1]) * .7); taper(k, s_, m, 136, 122, SHIRT)
        st(k, "back", hx + 150, hy + 6, 400, rot=-90, kx=.70, ay=.93, border=0)
    cutout(c, d, border=7, shadow=(5, 10))
    pl = .5 + .5 * math.sin(t * 7)                                         # heat glowing up through the hand
    p = skia.Path(); p.addOval(rect(hx - 130, hy - 60, hx + 90, hy + 62))
    c.drawPath(p, paint("#FF4B1F", .24 + .12 * pl)); halftone(c, p, "#B3261E", .5, step=14)
    puffs(c, hx - 60, hy - 50, t, n=8, rise=500, r=54, a=.95, seed=2)
    puffs(c, hx + 90, hy - 40, t + 1.3, n=5, rise=360, r=36, a=.8, seed=5)
    for i, (sx, sy) in enumerate(((930, 430), (1010, 360))):
        q = .5 + .5 * math.sin(t * 11 + i * 2); type_text(c, "tsss", sx, sy - 6 * q, 62 + 8 * q, 1.0, color=RED_INK)
    headline(c, "YOUR HAND IS ON FIRE", W / 2, 118, 80, 1.0, seed=4)
    c.save(); c.translate(1560, 905); c.rotate(-4); k_ = 1 + .02 * math.sin(t * 3); c.scale(k_, k_)
    torn_strip(c, 0, 0, 560, 210, seed=6); type_text(c, "PAIN: 0", 0, 4, 128, 1.0, color=RED_INK); c.restore()


def s_face(c, t, t0):
    """He lifts the smoking hand, looks at it, pokes it. Nothing."""
    kitchen(c)
    th, tn = T(HK, "hand"), T(HK, "not")
    up = settle(t, t0 + .05, .8)
    poke = max(0, math.sin((t - T(HK, "cant")) * 7.5)) * span(t, T(HK, "cant") - .1, T(HK, "cant")) * (1 - span(t, tn + .7, tn + .9))
    hx, hy = 505, 1250 - 390 * up
    looking = t > t0 + .35 and t < tn + .2
    you(c, 1030, 720, 1.75, t, look=(-.9, .45) if looking else (0, 0), mouth="shut" if t < tn else "smile", tilt=-7 * up if looking else 2)
    puffs(c, hx + 10, hy - 330, t, n=7, rise=520, r=48, a=.95)

    def d(k):
        taper(k, (hx + 250, hy + 330), (hx + 12, hy + 20), 190, 150, SK); st(k, "palm", hx, hy + 60, 560, rot=-6, ay=.96, border=0)
    cutout(c, d, border=8, shadow=(8, 12))
    p = paper_circle(hx - 26, hy - 165, 104, seed=4, amp=.10)
    c.drawPath(p, paint("#D9442A", .62)); halftone(c, p, "#6B1410", .55, step=13)
    if t > T(HK, "cant") - .2:                                             # the other hand pokes the burn
        q = settle(t, T(HK, "cant") - .2, .4)
        px = 1000 - 330 * q - 60 * poke
        cutout(c, lambda k: (taper(k, (px + 560, 1180), (px + 250, hy + 10), 170, 130, SK), st(k, "hand_r", px + 40, hy - 130, 250, flip=True, rot=24, border=0)), border=7, shadow=(7, 11))
        burst(c, hx + 60, hy - 170, (poke > .92) * .5, 40, 80, 7)
    strip(c, "NO PAIN. AT ALL.", 1330, 985, 78, T(HK, "not") - .1, t, seed=8, ink=RED_INK)
    if th - .1 < t < T(HK, "cant") + .1:
        bubble(c, "...THAT'S ME?", 1560, 190, 58, span(t, th - .1, th + .15), tail=(-230, 150))


def rays(c, cx, cy, t, a="#E8B13A", b="#F2C95C"):
    c.drawRect(rect(0, 0, W, H), paint(b))
    for i in range(16):
        an = i / 16 * 2 * math.pi + t * .12
        c.drawPath(path(("M", cx, cy), ("L", cx + 1700 * math.cos(an), cy + 1700 * math.sin(an)), ("L", cx + 1700 * math.cos(an + .2), cy + 1700 * math.sin(an + .2)), ("Z",)), paint(a))
    halftone(c, skia.Path().addRect(rect(0, 0, W, H)), "#8A4A10", .16, step=24)


def s_cape(c, t, t0):
    """Superpower: fists on hips, a paper cape snapping in the wind."""
    rays(c, 960, 620, t)
    q = settle(t, t0, .6); y = 625 + (1 - q) * 500

    def cape(k):
        w = lambda u, v: (960 + 90 * (1 - u) + 900 * u, y + 30 + 520 * v * (.55 + .45 * u) + (18 + 70 * u) * math.sin(u * 7 - t * 10 + v * 1.2) - 60 * u)
        pts = [w(i / 16, 0) for i in range(17)] + [w(1, i / 8) for i in range(1, 9)] + [w(1 - i / 16, 1) for i in range(1, 17)]
        p = _poly(pts); p.close(); k.drawPath(p, paint("#C0392B"))
        for v in (.22, .45, .68, .88):
            k.drawPath(_poly([w(i / 16, v) for i in range(1, 17)]), paint("#7E1F18", .5, stroke=10))
        halftone(k, p, "#4A0D0A", .28, step=15)
    cutout(c, cape, border=8, shadow=(8, 14))
    you(c, 960, y, 1.35, t, mouth="smile", look=(.1, -.3), tilt=2 * math.sin(t * 2),
        arms=[dict(s=(-128, 74), h=(-150, 330), bend=1, l1=170, l2=170, sticker="hand_r", size=70, rot=10), dict(s=(128, 74), h=(150, 330), bend=-1, l1=170, l2=170, sticker="hand_r", size=70, rot=-10, flip=True)])
    strip(c, "A SUPERPOWER?", W / 2, 118, 92, T(HK, "superpower") - .1, t, seed=12)


def s_alarms(c, t, t0):
    """Hand, foot, tongue, bone: each has an alarm bell. One by one the bells die. Then the damage starts, silently."""
    collage_bg(c, t)
    tn, tw, tb = T(HK, "nothing"), T(HK, "warn"), T(HK, "breaking")
    items = (("splay", 300, "HAND"), ("foot", 260, "FOOT"), ("tongue", 230, "TONGUE"), ("bone", 270, "BONE"))
    for i, (n, h, nm) in enumerate(items):
        x = 270 + i * 460
        q = settle(t, t0 + i * .13, .55)
        if q <= 0:
            continue
        off = tn + .15 + i * .55
        c.save(); c.translate(x, 700); c.scale(q, q); c.rotate((-2, 1.5, -1, 2)[i])
        index_card(c, 0, 0, 390, 520, rot=0, seed=30 + i)
        shake = 0
        crack = span(t, tb - .35 + i * .12, tb + .05 + i * .12)
        st(c, n, 0, -20, h, rot=shake)
        if crack > 0:
            marker_line(c, [(-60, -130), (-14, -74), (-46, -22), (18, 40), (-8, 104)], crack, color="#8E1B14", width=11)
        type_text(c, nm, 0, 205, 46, 1.0); c.restore()
        ring = t < off
        f = fall(t, off, 1, .01)
        dy = 0 if ring else 900 * span(t, off + .3, off + .95) ** 2
        rot = (15 * math.sin(t * 34 + i) if ring else 12 + 160 * span(t, off + .3, off + .95))
        if dy < 880:
            c.drawLine(x, 180, x, 250, paint("#4A4A55", stroke=7)) if ring else None
            st(c, "bell", x, 250 + dy, 175, rot=rot * q, ay=.1, k=q)
            if ring:
                for sg in (-1, 1):
                    for j in range(2):
                        r_ = 120 + j * 34; c.drawArc(skia.Rect(x - r_, 330 - r_, x + r_, 330 + r_), -28 if sg > 0 else 152, 56, False, paint(RED_INK, .5 + .5 * math.sin(t * 20 + j), stroke=9))
        if not ring:
            xmark(c, x, 300, 1.15, span(t, off, off + .2))
    strip(c, "NO ALARMS", W / 2, 92, 74, tw - .1, t, seed=13, ink=RED_INK) if t < tb - .4 else strip(c, "YOUR BODY IS BREAKING", W / 2, 92, 70, tb - .35, t, seed=14, ink=RED_INK)


# ================================================================ THE TOE
def s_toe(c, t, t0):
    """Bedroom. A bare foot swings into the bed leg: anticipation, hit, squash, everything rattles."""
    th = T(TOE, "toe") + .12
    k_ = 1 - span(t, th, th + .55); hit = t >= th
    c.save(); c.translate(9 * k_ * hit * math.sin(t * 75), 5 * k_ * hit * math.cos(t * 60))
    bedroom(c)
    bed_side(c, 1120, 760)
    back = ease(span(t, t0, t0 + .45)); go = span(t, t0 + .45, th) ** 2.4
    x = 420 - 150 * back + 560 * go; rot = 12 * back - 12 * go
    if hit:
        x -= 26 * ease_out(span(t, th, th + .25)); rot = -5 * k_ * math.sin((t - th) * 30)
    sq = 1 - .16 * (hit and max(0, 1 - (t - th) / .16))

    def leg(k):
        st(k, "foot", x + 90, 972, 480, rot=rot, flip=True, kx=sq, ax=.5, ay=1, border=0)
        pipe(k, (x - 120, -220), (x - 82 + rot * 2, 590), 250, 236, "#4B4F63", "#34384A")
    cutout(c, leg, border=8, shadow=(9, 12))
    c.restore()
    if hit:
        burst(c, 1130, 900, span(t, th, th + .5), 60, 210, 12, w=16)
        q = settle(t, th, .5); c.save(); c.translate(880, 330); c.scale(q, q); c.rotate(-7)
        pts = [(math.cos(i * math.pi / 12) * (330 if i % 2 else 235), math.sin(i * math.pi / 12) * (205 if i % 2 else 140)) for i in range(24)]
        p = _poly(pts); p.close(); cutout(c, lambda k: k.drawPath(p, paint("#FFD23F")), border=8); type_text(c, "THUD!", 0, 4, 120, 1.0, color=RED_INK); c.restore()
        for i in range(3):
            a = t * 5 + i * 2.1
            c.drawPath(paper_circle(1080 + 70 * math.cos(a), 760 + 24 * math.sin(a), 12, seed=i), paint("#E8A92E", 1 - span(t, th + .8, th + 1.1)))


def _poly(pts, dx=0, dy=0):
    p = skia.Path(); p.moveTo(pts[0][0] + dx, pts[0][1] + dy)
    for x, y in pts[1:]:
        p.lineTo(x + dx, y + dy)
    return p


def s_twice(c, t, t0):
    """The board: one toe, one brain, two wires. The bolt is there at once. The ache sets off like a snail."""
    tf, ta, tw = T(TOE, "flash"), T(TOE, "ache"), T(TOE, "wires")
    arr = tf + .34
    wk = max(0, 1 - (t - arr) / .8) if t > arr else 0
    w1, w2 = nerveboard(c, t, wake=wk, shake=max(0, 1 - (t - t0 - .3) / .4) if t > t0 + .3 else 0)
    burst(c, 118, 965, span(t, t0 + .25, t0 + .8), 40, 120, 9, color=RED_INK, w=10)
    u = span(t, tf - .05, arr)
    if 0 < u < 1:
        for j in range(5):
            x, y = bez(w1, max(0, u - j * .05)); c.drawCircle(x, y, 20 - j * 3, paint("#FFD23F", .5 - j * .09))
        x, y = bez(w1, u); bolt(c, x, y, 1.15, t)
    burst(c, *BRAIN_XY, span(t, arr, arr + .5), 170, 300, 14)
    if t > arr:
        bubble(c, "OW!", 1290, 130, 92, span(t, arr, arr + .15), tail=(180, 90), ink=RED_INK)
    if t > ta - .4:
        x, y = bez(w2, .02 + .072 * (t - ta + .4)); slowblob(c, x, y - 26, t)
    if t < tw - .5:
        strip(c, "IT HURTS TWICE", 520, 110, 72, T(TOE, "twice") - .1, t, seed=22)
    else:
        strip(c, "TWO DIFFERENT WIRES", 560, 110, 66, tw - .35, t, seed=23)
    label(c, "1. THE FLASH", 800, 440, 46, tf, t, rot=-5); label(c, "2. THE ACHE", 900, 1010, 46, ta, t, rot=3)


def s_race(c, t, t0):
    """Same distance, two speeds: the car does lap after lap while the walker is still on his way."""
    tc, tw_ = T(TOE, "car"), T(TOE, "walking")
    c.drawRect(rect(0, 0, W, H), paint("#BFD9DE")); ht(c, rect(0, 0, W, 560), "#4F7F8A", .16, 22)
    for i in range(12):
        x = (i * 190 - (t * 14) % 190) - 60; h = 120 + (i * 53) % 130
        house(c, x + 60, 330, 1.2 + (i % 3) * .25, lit=i % 4 == 0, col=["#C9B48E", "#D9A066", "#B98A6E"][i % 3])
    for y, h, col_ in ((330, 270, "#4A4A55"), (640, 330, "#C9A77C")):
        cutout(c, lambda k: (k.drawRect(rect(-20, y, W + 20, y + h), paint(col_)), ht(k, rect(-20, y, W + 20, y + h), "#1C1A17", .16, 20)), border=5, shadow=(0, 6))
    for i in range(14):
        c.drawRect(rect(i * 150 + 10, 458, i * 150 + 90, 470), paint("#F4EFE3", .85))
    for i in range(20):
        c.drawLine(i * 104, 640, i * 104 - 30, 970, paint("#8A6A3A", .35, stroke=5))
    X0, X1, lap = 200, 1560, 1.05
    n = (t - t0 - .25) / lap; u = max(0, n % 1.0) if n > 0 else 0
    x = X0 + (X1 - X0) * u; bump = 3 * math.sin(t * 40)
    for j in range(5):
        c.drawLine(x - 190 - j * 26, 420 + j * 26, x - 330 - j * 40 - 60 * u, 420 + j * 26, paint("#F4EFE3", .7, stroke=6))
    st(c, "car", x, 470 + bump, 180, flip=True, rot=-1.5); bolt(c, x + 6, 360 + bump, .62, t)
    v = max(0, n / 10.3); wx = X0 + (X1 - X0) * v; st_ = math.sin(t * 6.2)
    st(c, "walker", wx, 950 - 8 * abs(st_), 290, flip=False, rot=3 * st_, ay=1, kx=.93 + .09 * st_)
    slowblob(c, wx + 4, 612 - 6 * abs(st_), t, r=30)
    for y in (470, 800):
        st(c, "brain", 1745, y, 200, k=1 + (.12 * max(0, 1 - (n % 1.0) * 4) if y == 470 and n > 1 else 0))
    if n > 1:
        strip(c, f"ARRIVED x{int(n)}", 1390, 392 - 40, 44, t0 + .25 + lap, t, seed=33, ink=RED_INK, d=.05)
    label(c, "THE FLASH: ABOUT 72 KM/H", 470, 300, 46, tc, t, rot=-2); label(c, "THE ACHE: WALKING SPEED", 430, 880, 46, tw_, t, rot=2)
    src("Purves, Neuroscience: ~20 m/s vs under 2 m/s", t0 + .6)(c, t, t0)


def s_neither(c, t, t0):
    """Today the wires hang dead. The brain hears nothing. Injury number one."""
    tn, ti = T(TOE, "neither"), T(TOE, "injury")
    sag = settle(t, tn - .3, 1.1)
    nerveboard(c, t, on=0 if t > tn - .1 else 1, sag=.75 * sag)
    q = span(t, tn + .1, tn + .4)
    if q > 0:
        bubble(c, "ALL GOOD?", 1330, 520, 66, q, tail=(120, -110))
    strip(c, "NEITHER ONE SHOWS UP", 600, 110, 64, tn, t, seed=24)
    marker_circle(c, 150, 950, 130, 90, span(t, ti - .3, ti + .3), width=15)
    label(c, "INJURY #1", 720, 830, 60, ti, t, rot=-4)
    if t > T(TOE, "notice") - .1:
        type_text(c, "(unnoticed)", 720, 930, 44, span(t, T(TOE, "notice") - .1, T(TOE, "notice") + .4), color=INK)


def s_shadowrat(c, t, t0):
    """Month six, seen early: a hand hanging out of bed, and a huge rat shadow sliding along the wall towards it."""
    tr, tb, tw = T(TOE, "rats"), T(TOE, "bite"), T(TOE, "wake")
    night(c)
    u = ease(span(t, t0, tb + .9)); hop = abs(math.sin(t * 8)) * 16
    st(c, "rat", 100 + 620 * u, 560 - hop, 520, flip=True, tint="#0A1322", a=.62, border=0, k=1.12 - .3 * u)
    bed_side(c, 1120, 790, "#3D5A80", dark=True)
    sw = 2.5 * math.sin(t * 1.5)
    def man(k):
        k.save(); k.translate(1290, 392); k.rotate(-80); son_head(k, 0, 0, 112, 1.815, mouth="shut", foamy=False, wide=.95); k.restore()
    cutout(c, man, border=5, shadow=(5, 8))
    cutout(c, lambda k: (taper(k, (1240, 590), (1130, 660), 118, 98, "#8E6448"), pipe(k, (1580, 566), (1236, 592), 160, 146, "#C9D2E4", "#8FA0BC", 30), st(k, "palm", 1118, 632, 300, rot=188 + sw, ay=.95, border=0, tint=None)), border=6, shadow=(7, 11))
    c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply)); c.drawRect(rect(900, 480, 1500, 960), paint("#AFC0E0", .35)); c.restore()
    rx = -160 + 1010 * ease(span(t, tr - .5, tb + .5)); rh = abs(math.sin(t * 9)) * 13 * (t < tb + .5)
    st(c, "rat", rx, 968 - rh, 210, flip=True, rot=2 * math.sin(t * 9), ay=1)
    strip(c, "MONTH 6...", 960, 100, 66, t0 + .25, t, seed=26)
    strip(c, "YOU WOULDN'T WAKE UP", W / 2 - 180, 1000, 62, tw - .2, t, seed=11, ink=RED_INK)


# ================================================================ THE TEA / SCOTLAND
def tumbler(k, x, y, s, tilt=0):
    k.save(); k.translate(x, y); k.rotate(tilt); k.scale(s, s)
    k.drawPath(path(("M", -62, -90), ("L", 62, -90), ("L", 48, 90), ("L", -48, 90), ("Z",)), paint("#B9BEC4")); k.drawPath(path(("M", -40, -90), ("L", -14, -90), ("L", -12, 90), ("L", -32, 90), ("Z",)), paint("#FFFFFF", .55))
    k.drawPath(path(("M", 30, -90), ("L", 62, -90), ("L", 48, 90), ("L", 24, 90), ("Z",)), paint("#6F7680", .5)); k.drawOval(rect(-62, -104, 62, -76), paint("#8A5A2B")); k.drawOval(rect(-62, -104, 62, -76), paint("#E8ECEF", stroke=7)); k.restore()


def s_tea(c, t, t0):
    """He drinks boiling tea like water. The thermometer climbs. The tongue blisters. 'Mm. Warm.'"""
    kitchen(c)
    td, tb, tw = T(TEA, "drink"), T(TEA, "tongue"), T(TEA, "warm")
    sip = ease(span(t, td - .35, td + .15)) * (1 - ease(span(t, tb + .35, tb + .85)))
    s = 1.42; nx, ny = 860, 610
    hx, hy = 84 - 14 * sip, 62 - 72 * sip
    you(c, nx, ny, s, t, look=(.2, -.2) if sip > .5 else (.5, .3) if t < tw else (0, 0), mouth="shut" if t < tw - .2 else "smile", tilt=-9 * sip,
        arms=[dict(s=(-130, 74), h=(-168, 330), bend=1, l1=160, l2=150, sticker="", size=100)])

    def cup(k):
        k.save(); k.translate(nx, ny); k.scale(s, s)
        arm(k, (128, 74), (hx + 78, hy + 70), bend=-1, l1=180, l2=170, sticker="", color=SHIRT)
        tumbler(k, hx, hy, .92, -38 * sip); k.restore()
        k.save(); k.translate(nx + (hx + 30) * s, ny + (hy + 14) * s); k.rotate(-38 * sip); k.scale(s, s)
        for i in range(4):
            k.drawRRect(rr(-62, -44 + i * 25, 26, -22 + i * 25, 11), paint(SK)); k.drawRRect(rr(-62, -44 + i * 25, 26, -22 + i * 25, 11), paint(SKD, .55, stroke=2.5))
        k.drawOval(rect(-4, -40, 62, 66), paint(SK)); k.restore()
    cutout(c, cup, border=6, shadow=(6, 10))
    puffs(c, nx + hx * s, ny + (hy - 100) * s, t, n=8, rise=430, r=40, a=.95)
    counter(c)
    st(c, "thermometer", 250, 560, 640, rot=-4 + 1.2 * math.sin(t * 22) * span(t, td, td + .3))
    lv = ease(span(t, td - .2, td + .9))                                     # mercury runs up to the top
    c.save(); c.translate(250, 560); c.rotate(-4); c.drawRRect(rr(-9, -270 + 210 * (1 - lv), 25, 200, 14), paint("#D9442A")); c.restore()
    if t > tb - .25:
        q = settle(t, tb - .25, .5); c.save(); c.translate(1560, 520); c.scale(q, q); c.rotate(3)
        index_card(c, 0, 0, 440, 470, rot=0, seed=6); st(c, "tongue", 0, -30, 280, ky=1 + .03 * math.sin(t * 6))
        for i, (bx, by) in enumerate(((-52, 20), (30, 48), (64, -14), (-14, 74), (-70, 66))):
            b = settle(t, T(TEA, "blisters") - .15 + i * .09, .35)
            if b > 0:
                c.drawCircle(bx, by, 19 * b, paint("#F7D0B8")); c.drawCircle(bx, by, 19 * b, paint("#A61E28", .8, stroke=4)); c.drawCircle(bx - 6, by - 6, 5 * b, paint("#FFFFFF", .9))
        type_text(c, "BLISTERED", 0, 182, 48, 1.0, color=RED_INK); c.restore()
    if t > tw - .25:
        bubble(c, "MM. WARM.", 1290, 150, 74, span(t, tw - .25, tw), tail=(-200, 130))


def s_lean(c, t, t0):
    """You lean on the counter, looking the other way. Beside your hand, the tawa goes from black to red."""
    kitchen(c)
    q = ease(span(t, t0, t0 + .5)); heat = ease(span(t, T(TEA, "tawa") - .7, T(TEA, "up") + .5))
    you(c, 1330 + 20 * q, 500, 1.3, t, look=(.9, -.25), mouth="shut", tilt=7 * q,
        arms=[dict(s=(128, 74), h=(170, 260), bend=-1, l1=150, l2=130, sticker="", size=100)])
    for i in range(3):                                                        # whistling
        ph = (t * .55 + i / 3) % 1
        nx, ny = 1530 + 230 * ph, 340 - 130 * ph - 20 * math.sin(ph * 9); pt = paint("#2A2A33", 1 - ph ** 3, stroke=8)
        c.drawOval(rect(nx - 17, ny - 11, nx + 17, ny + 13), paint("#2A2A33", 1 - ph ** 3)); c.drawLine(nx + 14, ny, nx + 14, ny - 66, pt); c.drawPath(path(("M", nx + 14, ny - 64), ("Q", nx + 26, ny - 44, nx + 40, ny - 34)), pt)
    counter(c)
    x, ty, ry = stove(c, 560, t, heat, rx=380)

    def d(k):
        s_, w_ = (1330 + 20 * q - 166, 590), (1000 - 20 * q, 738)
        e = elbow(s_, w_, 190, 190, -1); taper(k, e, w_, 90, 72, SK); taper(k, s_, e, 116, 94, SK)
        m = (s_[0] + (e[0] - s_[0]) * .7, s_[1] + (e[1] - s_[1]) * .7); taper(k, s_, m, 134, 120, SHIRT)
        st(k, "back", w_[0] + 26, w_[1] + 12, 270, rot=-93, kx=.6, ay=.95, border=0)
    cutout(c, d, border=7, shadow=(5, 9))
    for i in range(6):                                                        # heat shimmer lines
        hx = 330 + i * 92; p = skia.Path(); p.moveTo(hx, ty - 60)
        for j in range(1, 14):
            p.lineTo(hx + 12 * math.sin(j * .9 + t * 7 + i), ty - 60 - j * 13 * heat)
        c.drawPath(p, paint("#D9442A", .55 * heat, stroke=9))
    strip(c, "THE TAWA HEATS UP", 760, 118, 70, T(TEA, "tawa"), t, seed=43)


def gb_paths(cx, cy, k):
    f = math.cos(math.radians(56.5)); X = lambda lo: cx + (lo + 3.6) * k * f; Y = lambda la: cy - (la - 55.8) * k
    p = skia.Path()
    for r in GB:
        for i, (lo, la) in enumerate(r):
            (p.moveTo if i == 0 else p.lineTo)(X(lo), Y(la))
        p.close()
    b = [(-9, 54.2), (-5.4, 54.45), (-3.6, 54.75), (-3.05, 54.98), (-2.6, 55.25), (-2.03, 55.81), (-1, 56.1), (1.5, 56.4), (1.5, 62), (-9, 62)]
    q = skia.Path(); q.moveTo(X(b[0][0]), Y(b[0][1])); [q.lineTo(X(a), Y(d)) for a, d in b[1:]]; q.close()
    return p, q, X, Y


def paperclip(c, x, y, w, h, title, body, quotes, t, rot, key, size=46):
    """A journal page: black masthead, the paper's real title, highlighted findings."""
    dx, dy, _ = jit(key, t, 1.2)
    c.save(); c.translate(x + dx, y + dy); c.rotate(rot)
    c.save(); c.translate(12, 16); c.drawRect(rect(-w / 2, -h / 2, w / 2, h / 2), paint("#000000", .3)); c.restore()
    c.save(); c.rotate(-1.6); c.drawRect(rect(-w / 2, -h / 2, w / 2, h / 2), paint("#E3DAC4")); c.restore()
    c.drawRect(rect(-w / 2, -h / 2, w / 2, h / 2), paint("#FBF7EC"))
    c.drawRect(rect(-w / 2, -h / 2, w / 2, -h / 2 + 104), paint("#2A2420")); type_text(c, title, 0, -h / 2 + 52, 42, 1.0, color="#FBF7EC")
    for i, ln in enumerate(body):
        type_text(c, ln, -w / 2 + 56, -h / 2 + 168 + i * 54, 40, 1.0, color="#4A4038", align="left")
    yq = -h / 2 + 200 + len(body) * 54 + 40
    for i, (ln, tm) in enumerate(quotes):
        p = span(t, tm - .25, tm + .55)
        if p > 0:
            tw_ = text_w(ln, type_font(ln, size)); c.drawRect(rect(-w / 2 + 44, yq + i * 92 - 36, -w / 2 + 44 + (tw_ + 30) * ease(p), yq + i * 92 + 40), paint("#FFE36E", .95))
            type_text(c, ln, -w / 2 + 58, yq + i * 92, size, p, color=INK, align="left")
    tape(c, -w / 2 + 50, -h / 2, 150, 46, rot=-20); tape(c, w / 2 - 50, -h / 2, 150, 46, rot=18); c.restore()


def s_scotland(c, t, t0):
    """Scotland lifts out of the map. Beside it, the paper that described her."""
    collage_bg(c, t)
    ts = T(TEA, "scotland"); up = settle(t, ts - .15, .7)
    p, clip_, X, Y = gb_paths(400, 700, 92)
    c.save(); c.clipRect(rect(0, 0, 860, H)); cutout(c, lambda k: (k.drawPath(p, paint("#B9AE96")), halftone(k, p, "#5A4A30", .2, step=16)), border=6)
    c.save(); c.clipPath(clip_, doAntiAlias=True); c.translate(-8 * up, -12 * up)
    cutout(c, lambda k: (k.drawPath(p, paint("#2E6E9E" if up > 0 else "#B9AE96")), halftone(k, p, "#0E2F4A", .3, step=15)), border=6, shadow=(9, 14)); c.restore(); c.restore()
    f = fall(t, ts + .1, 500, .7)
    if f is not None:
        x, y = X(-4.22), Y(57.48) + f; c.drawLine(x, y - 12, x, y - 70, paint("#F4EFE3", stroke=7)); pin(c, x, y - 76)
        c.drawCircle(x, y - 76, 24, paint("#D62828"))
    label(c, "SCOTLAND", 250, 150, 62, ts, t, rot=-4)
    q = settle(t, t0 + .1, .7)
    paperclip(c, 1290, 560 + (1 - q) * 900, 1130, 760, "BRITISH JOURNAL OF ANAESTHESIA · 2019",
              ("Microdeletion in a FAAH pseudogene", "identified in a patient with high", "anandamide concentrations and", "pain insensitivity"),
              [("\"often smelling her burning flesh", T(TEA, "smell", 2)), ("before noticing any injury\"", T(TEA, "noticed"))], t, 1.6, "bja", 50)
    strip(c, "THIS IS REAL", 1290, 1005, 70, T(TEA, "real") - .1, t, seed=42, ink=RED_INK)


def xray(c, t, fl=1.0):
    """The light box: pelvis and two hip joints, the right-hand socket worn flat."""
    cutout(c, lambda k: (k.drawRRect(rr(400, 60, 1520, 1020, 26), paint("#D8DEE3")), k.drawRect(rect(440, 100, 1480, 980), paint("#123047" if fl > .5 else "#0B1B29"))), border=6, shadow=(10, 14))
    c.save(); c.clipRect(rect(440, 100, 1480, 980)); glow_ = skia.GradientShader.MakeRadial(skia.Point(960, 520), 620, [skia.Color(70, 140, 180, int(150 * fl)), skia.Color(10, 30, 50, 0)])
    c.drawRect(rect(440, 100, 1480, 980), skia.Paint(Shader=glow_))
    B1, B2 = "#DCEBF2", "#9FC2D3"

    def bones(k):
        k.drawPath(path(("M", 910, 100), ("L", 1010, 100), ("C", 1000, 240, 1040, 260, 1050, 300), ("C", 1030, 420, 990, 500, 960, 540), ("C", 930, 500, 890, 420, 870, 300), ("C", 880, 260, 920, 240, 910, 100), ("Z",)), paint(B1, .75))
        for i in range(5):
            k.drawLine(905 + i * 7, 300 + i * 44, 1015 - i * 7, 300 + i * 44, paint("#123047", .5, stroke=6))
        for sg in (-1, 1):
            w = sg > 0
            P = lambda *s: path(*[(q[0],) + tuple(960 + sg * (v - 960) if i % 2 == 0 else v for i, v in enumerate(q[1:])) for q in s])
            wing = P(("M", 1030, 330), ("C", 1080, 210, 1230, 170, 1330, 260), ("C", 1370, 330, 1330, 420, 1280, 480), ("C", 1300, 540, 1270, 600, 1220, 610), ("C", 1190, 660, 1130, 720, 1080, 730), ("C", 1040, 730, 1010, 690, 975, 680), ("L", 975, 640), ("C", 1040, 640, 1090, 600, 1110, 560), ("C", 1080, 490, 1040, 420, 1030, 330), ("Z",))
            k.drawPath(wing, paint(B1, .82)); k.drawPath(wing, paint(B2, .9, stroke=5))
            k.drawOval(rect(960 + sg * 125 - 42, 618, 960 + sg * 125 + 42, 700), paint("#123047", .85))
            hx = 960 + sg * 272
            fem = P(("M", 1200, 520), ("C", 1262, 500, 1290, 560, 1300, 580), ("C", 1350, 560, 1390, 580, 1396, 640), ("C", 1392, 720, 1372, 860, 1370, 1000), ("L", 1290, 1000), ("C", 1286, 860, 1290, 760, 1262, 690), ("C", 1236, 650, 1200, 640, 1190, 600), ("Z",))
            k.drawPath(fem, paint(B1, .92)); k.drawPath(fem, paint(B2, .9, stroke=5))
            if not w:
                hd = skia.Path(); hd.addOval(rect(hx - 66, 505, hx + 48, 617))
                k.drawPath(hd, paint("#F2F9FC", .95)); k.drawPath(hd, paint(B2, 1, stroke=5))
                continue
            # the bad side: the ball is crushed flat and eaten away, no gap left, dark holes in the bone, cracks into the socket
            g = skia.GradientShader.MakeRadial(skia.Point(hx, 560), 150, [skia.Color(235, 70, 40, 190), skia.Color(235, 70, 40, 0)]); k.drawCircle(hx, 560, 150, skia.Paint(Shader=g))
            DK = "#0E2A3C"
            k.drawPath(path(("M", hx - 92, 520), ("L", hx - 70, 486), ("L", hx - 44, 506), ("L", hx - 20, 474), ("L", hx + 6, 504), ("L", hx + 34, 480), ("L", hx + 66, 520), ("L", hx + 88, 560), ("L", hx + 60, 600), ("L", hx - 60, 612), ("Z",)), paint(DK, .95))
            hd = path(("M", hx - 74, 560), ("L", hx - 58, 534), ("L", hx - 36, 548), ("L", hx - 18, 522), ("L", hx + 4, 546), ("L", hx + 26, 528), ("L", hx + 40, 552), ("L", hx + 64, 556), ("L", hx + 50, 596), ("L", hx + 8, 622), ("L", hx - 46, 612), ("Z",))
            k.drawPath(hd, paint("#FFF1E8", .98)); k.drawPath(hd, paint("#E8502E", 1, stroke=6))
            for pts in (((-36, 550), (-20, 572), (-32, 590), (-18, 612)), ((26, 532), (14, 560), (28, 578), (16, 616)), ((-20, 572), (14, 560)), ((-44, 506), (-58, 470), (-42, 440), (-60, 404)), ((6, 504), (18, 462), (4, 430)), ((40, 600), (62, 640), (52, 676), (76, 716))):
                k.drawPath(path(*[("M" if i == 0 else "L", hx + x, y) for i, (x, y) in enumerate(pts)]), paint(DK, .95, stroke=9 if max(abs(p[0]) for p in pts) > 40 or pts[0][1] < 510 else 6))
            for x, y, r in ((-88, 500, 8), (80, 508, 9), (-66, 636, 7)):
                k.drawRect(rect(hx + x - r, y - r, hx + x + r, y + r), paint("#F2F9FC", .95))
    bones(c); halftone(c, skia.Path().addRect(rect(440, 100, 1480, 980)), "#06131E", .30, step=15); c.restore()


def s_hip(c, t, t0):
    """An X-ray on a light box: pelvis, two hip joints. One socket is crushed flat. It never hurt."""
    c.drawRect(rect(0, 0, W, H), paint("#1A2028")); ht(c, rect(0, 0, W, H), "#000000", .35, 24)
    fl = 1 if t > t0 + .35 else (.35 + .65 * (math.sin(t * 60) > 0))
    xray(c, t, fl)
    tw, tn = T(TEA, "worn"), T(TEA, "never")
    marker_circle(c, 1226, 560, 140, 118, span(t, tw - .25, tw + .4), width=16)
    label(c, "AGE 65", 230, 240, 66, T(TEA, "sixtyfive"), t, rot=-6)
    label(c, "WORN OUT", 1640, 420, 58, tw, t, rot=5)
    slam(c, "NO PAIN", 1640, 780, tn, t, rot=-9, k=1.2, card=True)


# ================================================================ DAY THREE
def s_onein(c, t, t0):
    """One red paper child fills the frame; the view pulls back and back until he is lost in a sea of others."""
    collage_bg(c, t); tm = T(D3, "million")
    z = 6.2 * math.exp(-math.log(6.2) * ease(span(t, t0 + .9, tm + .5)))
    cw, ch = 60, 84; ox, oy = 960, 560
    c.save(); c.translate(ox, oy); c.scale(z, z)
    nx, ny = int(960 / z / cw) + 2, int(620 / z / ch) + 2
    cols = ("#5C86A8", "#7F8C8D", "#8AA38C", "#A79C86"); P = {k: skia.Path() for k in cols}; E_ = skia.Path(); one = skia.Path()
    for r_ in range(-ny, ny + 1):
        for q_ in range(-nx, nx + 1):
            x, y = q_ * cw, r_ * ch + 2 * math.sin(t * 2 + q_ * 1.3 + r_)
            for p in ((one,) if (q_, r_) == (0, 0) else (P[cols[(q_ * 7 + r_ * 5) % 4]], E_)):
                p.addCircle(x, y - 22, 13); p.addRRect(rr(x - 15, y - 7, x + 15, y + 30, 10))
    c.save(); c.translate(2, 3); c.drawPath(E_, paint("#000000", .20)); c.restore(); c.drawPath(E_, paint(PAPER, stroke=5))
    for k, p in P.items():
        c.drawPath(p, paint(k))
    k1 = 1 + .25 * span(t, tm - .3, tm + .3); c.scale(k1, k1); c.drawPath(one, paint(PAPER, stroke=7)); c.drawPath(one, paint("#C0392B")); c.restore()
    marker_circle(c, ox, oy, 62, 74, span(t, tm + .2, tm + .7), width=10)
    strip(c, "IMAGINE BEING BORN THIS WAY", W / 2, 112, 66, T(D3, "imagine"), t, seed=51)
    f = fall(t, tm - .3, 600, .6)
    if f is not None:
        c.save(); c.translate(960, 900 + f); c.rotate(-2); index_card(c, 0, 0, 1040, 260, rot=0, seed=21)
        type_text(c, "ABOUT 1 IN 1,000,000", 0, -14, 92, 1.0, color=RED_INK); type_text(c, "estimate (GeneReviews)", 0, 80, 36, 1.0); c.restore()


@cached
def _dusk(k):
    lin(k, 0, 0, 0, 760, ["#2B2142", "#7E3B4B", "#E08A4E"])
    k.drawRect(rect(0, 740, W, H), paint("#5A3A2A")); ht(k, rect(0, 0, W, 760), "#1A1024", .20, 24); ht(k, rect(0, 740, W, H), "#1A0E08", .25, 20)
    for d_, base, col_ in ((0, 700, "#4A2E45"), (1, 770, "#36202F")):
        def row(q):
            x = -40
            i = 0
            while x < W + 40:
                w = 130 + (i * 67 + d_ * 40) % 120; h = 150 + (i * 97 + d_ * 60) % 190
                q.drawRect(rect(x, base - h, x + w, base + 20), paint(col_)); q.drawRect(rect(x - 6, base - h - 14, x + w + 6, base - h), paint("#6B4A5A" if d_ == 0 else "#523647"))
                for a in range(2):
                    for b in range(2):
                        if (i + a + b * 2 + d_) % 3 == 0:
                            q.drawRect(rect(x + 26 + a * 48, base - h + 34 + b * 62, x + 52 + a * 48, base - h + 72 + b * 62), paint("#F2B44C"))
                x += w + 4; i += 1
        cutout(k, row, border=3, shadow=(0, -4))


def bulbs(c, t):
    for a, b, s in (((-20, 210), (980, 190), 120), ((940, 190), (1950, 230), 130)):
        p = skia.Path(); p.moveTo(*a); p.quadTo((a[0] + b[0]) / 2, a[1] + s * 2, *b); c.drawPath(p, paint("#1C1420", stroke=5))
        for i in range(1, 10):
            u = i / 10; x = (1 - u) ** 2 * a[0] + 2 * u * (1 - u) * (a[0] + b[0]) / 2 + u * u * b[0]; y = (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * (a[1] + s * 2) + u * u * b[1]
            g = .75 + .25 * math.sin(t * 3 + i * 1.7); c.drawCircle(x, y + 14, 30, paint("#FFD27A", .20 * g)); c.drawCircle(x, y + 14, 12, paint("#FFE3A0", g))


def crowd(c, t, y=1080, react=0.0):
    """Backs of heads in front of us, shifting their weight; hands go up when they gasp."""
    for i in range(13):
        x = 20 + i * 158; b = 7 * math.sin(t * 2.1 + i * 1.7) - 24 * react * abs(math.sin(t * 5 + i)); h = 150 + (i * 47) % 60
        cc = ["#1E1524", "#2A1B2C", "#231A33"][i % 3]
        cutout(c, lambda k, x=x, b=b, h=h, cc=cc: (k.drawRRect(rr(x - 82, y - h + 62 + b, x + 82, y + 80, 56), paint(cc)), k.drawCircle(x, y - h + b, 56, paint(cc)),
                                                    react > .2 and i % 3 == 0 and k.drawLine(x + 60, y - h + 90 + b, x + 104, y - h - 60 + b, paint(cc, stroke=34))), border=2, shadow=(0, 0), border_color="#8A5A5E")


def s_street(c, t, t0):
    """Dusk in a bazaar. A ring of people, a bed of coals, a boy stepping across it, arms out."""
    _dusk(c); bulbs(c, t)
    tc = T(D3, "coals"); tw = T(D3, "walked")
    cutout(c, lambda k: k.drawOval(rect(300, 720, 1620, 940), paint("#231512")), border=5)
    for i in range(70):
        a = i * 2.399; r_ = math.sqrt((i + .5) / 70); x, y = 960 + 620 * r_ * math.cos(a), 830 + 88 * r_ * math.sin(a)
        g = .5 + .5 * math.sin(t * 4 + i * 1.3); q = paper_circle(x, y, 22 + (i % 4) * 4, seed=i, amp=.12)
        c.drawPath(q, paint("#7E2412")); c.drawPath(paper_circle(x - 2, y - 3, 13 + (i % 4) * 2, seed=i + 9, amp=.12), paint("#F28C28" if g > .4 else "#D9442A", .5 + .5 * g))
    for i in range(22):                                                       # sparks
        ph = (t * .45 + i * .137) % 1; c.drawCircle(400 + (i * 211) % 1120 + 24 * math.sin(ph * 7 + i), 830 - 520 * ph, 5 * (1 - ph) + 1, paint("#FFD23F", 1 - ph))
    u = span(t, tw - .5, tc + 1.0); x = 420 + 1000 * u; stp = math.sin(t * 7.5) if 0 < u < 1 else 0
    q = settle(t, T(D3, "boy") - .3, .5)
    if q > 0:
        def boy(k):
            k.save(); k.translate(x, 850 - 10 * abs(stp)); k.scale(q, q); k.rotate(3 * stp)
            for sg in (-1, 1):
                lift = max(0, sg * stp) * 46; taper(k, (sg * 24, -190), (sg * 28 + sg * stp * 26, -34 - lift), 58, 40, "#E9DFC9"); k.drawOval(rect(sg * 28 + sg * stp * 26 - 22, -36 - lift, sg * 28 + sg * stp * 26 + 42, -4 - lift), paint(SK))
            for sg in (-1, 1):
                hy = -330 + sg * 26 * stp; taper(k, (sg * 58, -350), (sg * 196, hy), 44, 30, "#C8872E"); k.drawCircle(sg * 212, hy, 22, paint(SK))
            p = path(("M", -62, -372), ("C", -30, -392, 30, -392, 62, -372), ("L", 84, -120), ("L", -84, -120), ("Z",)); k.drawPath(p, paint("#D99A36")); halftone(k, p, "#6B3F0D", .28, step=12)
            taper(k, (0, -400), (0, -372), 40, 46, SKD); st(k, "boy", 0, -452, 170, border=0, rot=2 * stp); k.restore()
        cutout(c, boy, border=6, shadow=(5, 9))
        for j in range(3):
            puffs(c, x - 60 - j * 90, 850, t + j, n=3, rise=170, r=22, a=.6 * (u > .1 + j * .08), seed=j)
    crowd(c, t, react=span(t, tc - .1, tc + .5))
    label(c, "NORTHERN PAKISTAN", 390, 120, 54, T(D3, "pakistan"), t, rot=-3); strip(c, "THE STREET SHOW", 1450, 120, 66, T(D3, "street"), t, seed=52)


def s_knives(c, t, t0):
    """Lantern light, a bare forearm across the frame, three blades dropping onto it. The hand never flinches."""
    _dusk(c); c.drawRect(rect(0, 0, W, H), paint("#160E1C", .55)); bulbs(c, t)
    tk, tw, tf = T(D3, "knives"), T(D3, "watched"), T(D3, "nothing")
    c.drawCircle(980, 520, 560, paint("#FFD27A", .08)); c.drawCircle(980, 520, 380, paint("#FFD27A", .08))
    hits = [tk - .25, tk + .2, tk + .75]
    j = sum(8 * max(0, 1 - (t - h) / .25) for h in hits if t > h) * math.sin(t * 60)
    cutout(c, lambda k: (taper(k, (380, 674 + j), (1240, 640 + j), 200, 138, SK), pipe(k, (-160, 700 + j), (440, 672 + j), 262, 246, "#C8872E", "#8E5A14"), halftone(k, _poly([(420, 640), (1240, 600), (1240, 710), (420, 772)]), "#5A2F1A", .25, step=13),
                         st(k, "hand_r", 1370, 632 + j, 290, rot=-3, border=0)), border=8, shadow=(9, 16))
    for i, (x, r_) in enumerate(((600, -8), (820, 4), (1030, -3))):
        u = span(t, hits[i] - .32, hits[i])
        if u > 0:
            y = 566 - (i * 12) - 760 * (1 - u ** 2); wob = 9 * max(0, 1 - (t - hits[i]) / .5) * math.sin(t * 50) if t > hits[i] else 0
            st(c, "knife", x, y, 420, rot=46 + r_ + wob, ax=.98, ay=.98); burst(c, x, 580, span(t, hits[i], hits[i] + .35), 30, 100, 8, w=9)
    crowd(c, t, react=span(t, tw - .3, tw + .2))
    slam(c, "HE FELT NOTHING", 1420, 270, tf - .1, t, rot=-6, k=1.15, card=True)


@cached
def _roofset(k):
    lin(k, 0, 0, 0, H, ["#2A2344", "#8E4657", "#F0A868"]); ht(k, rect(0, 0, W, H), "#1E1426", .14, 26)
    k.drawCircle(1500, 700, 120, paint("#FFE0A0", .9)); k.drawCircle(1500, 700, 190, paint("#FFE0A0", .18))
    cutout(k, lambda q: [q.drawRect(rect(900 + i * 150, 900 - (i * 61) % 110, 1060 + i * 150, H + 20), paint("#3A2438")) for i in range(8)], border=3, shadow=(0, -4))
    cutout(k, lambda q: (q.drawRect(rect(-20, 720, 900, H + 20), paint("#5E3F3C")), q.drawRect(rect(-20, 690, 920, 734), paint("#8A6458")), ht(q, rect(-20, 734, 900, H), "#1E0F0E", .3, 18),
                         q.drawRect(rect(120, 560, 260, 690), paint("#4A302F")), q.drawRect(rect(108, 546, 272, 566), paint("#6B4A44")), q.drawLine(400, 690, 400, 500, paint("#4A302F", stroke=12)), q.drawLine(820, 690, 820, 500, paint("#4A302F", stroke=12)), q.drawPath(path(("M", 400, 510), ("Q", 610, 556, 820, 510)), paint("#C9B7A6", stroke=4)), [q.drawPath(path(("M", 450 + i * 92, 524 + (12 if i in (1, 2) else 2)), ("L", 520 + i * 92, 528 + (12 if i in (1, 2) else 2)), ("L", 516 + i * 92, 622 + i % 2 * 24), ("L", 452 + i * 92, 616 + i % 2 * 24), ("Z",)), paint(["#B8704A", "#D9B88A", "#7E5A78", "#C98A5B"][i])) for i in range(4)]), border=5, shadow=(8, 10))


def s_roof(c, t, t0):
    """The show is over. An empty rooftop at dusk; his kite comes loose and drifts away. Nothing else."""
    _roofset(c)
    tj = T(D3, "jumped"); u = ease(span(t, tj, tj + 6.5))
    x, y = 960 + 640 * u + 22 * math.sin(t * 1.1), 420 - 330 * u + 16 * math.sin(t * 1.6)
    p = skia.Path(); ex, ey = 820 + 200 * u, 504 - 70 * u + 190 * u * (1 - u) * 2
    p.moveTo(x - 40, y + 60); p.quadTo((x + ex) / 2 - 30, max(y, ey) + 150, ex, ey); c.drawPath(p, paint("#F4EFE3", .75, stroke=3))
    st(c, "kite", x, y, 230 , rot=-10 + 9 * math.sin(t * 1.3), k=1 - .5 * u)
    p = span(t, T(D3, "around") + .1, T(D3, "birthday"))
    type_text(c, "around his fourteenth birthday", 960, 985, 54, p, color="#F4EFE3")


def s_nature(c, t, t0):
    """The Nature report on the families; what the relatives did, drawn beside each finding."""
    collage_bg(c, t)
    q = settle(t, t0 + .05, .7); tb, tk = T(D3, "bitten"), T(D3, "broken")
    paperclip(c, 700, 560 + (1 - q) * 900, 1120, 790, "NATURE · DECEMBER 2006", ("An SCN9A channelopathy causes", "congenital inability to", "experience pain", "(families from northern Pakistan)"),
              [("bitten lips and tongues", tb), ("fractured bones, unnoticed", tk)], t, -1.8, "nat", 52)
    if t > tb - .2:
        k_ = settle(t, tb - .2, .5); c.save(); c.translate(1580, 330); c.scale(k_, k_); c.rotate(3); index_card(c, 0, 0, 430, 390, rot=0, seed=71)
        st(c, "tongue", 0, 10, 250); marker_line(c, [(-56, 66), (-22, 82), (8, 62), (36, 84), (62, 64)], span(t, T(D3, "tongues") - .2, T(D3, "tongues") + .2), width=10); c.restore()
    if t > tk - .2:
        k_ = settle(t, tk - .2, .5); g = settle(t, T(D3, "bones") - .1, .35); c.save(); c.translate(1580, 790); c.scale(k_, k_); c.rotate(-3); index_card(c, 0, 0, 430, 390, rot=0, seed=72)
        for sg in (-1, 1):                                                    # the bone snaps in two
            c.save(); c.translate(sg * 16 * g, sg * -6 * g); c.rotate(sg * 7 * g)
            c.clipPath(_poly([(-300, 300), (-300, -300), (-70, -300), (30, -40), (-26, 10), (46, 60), (80, 300)] if sg < 0 else [(300, 300), (300, -300), (-70, -300), (30, -40), (-26, 10), (46, 60), (80, 300)]), doAntiAlias=True)
            st(c, "bone", 0, 14, 250, border=0); c.restore()
        c.restore()


def s_fingers(c, t, t0):
    """A child's hand. Fingertips circled one by one, and the alarm wire that should have stopped it, cut."""
    collage_bg(c, t)
    tf, ts = T(D3, "fingers"), T(D3, "stop"); q = settle(t, t0, .6)
    x, y, h = 960, 640 + (1 - q) * 600, 760
    st(c, "splay_light", x, y, h, rot=1.5 * math.sin(t * 1.6))
    w = 800 * h / 938
    for i, (px, py) in enumerate(((.055, .23), (.25, .085), (.505, .035), (.735, .10), (.955, .50))):
        marker_circle(c, x - w / 2 + px * w + (6 if i == 0 else 0), y - h / 2 + py * h + 26, 58, 56, span(t, tf - .75 + i * .16, tf - .4 + i * .16), seed=i + 3, width=11)
    label(c, "NO SIGNAL", 1600, 480, 60, T(D3, "nothing", 2), t, rot=5)
    strip(c, "NOTHING TELLS THEM TO STOP", W / 2, 1000, 66, T(D3, "tells"), t, seed=56, ink=RED_INK)


def s_stopstove(c, t, t0):
    """Pain is what stops you: the hand drifts to the flame, STOP slams down, the hand jumps back."""
    kitchen(c); counter(c)
    a, b = T(D3, "isnt"), T(D3, "stops")
    cutout(c, lambda k: (k.drawRRect(rr(1000, 770, 1700, 892, 16), paint("#AEB4BB")), k.drawRRect(rr(1160, 742, 1540, 776, 12), paint("#2A2A33"))), border=6)
    gas(c, 1350, 744, 330, t); fires(c, [(1270, 748, .8), (1350, 752, 1.1), (1430, 748, .82)], t, h=240)
    rch = ease(span(t, t0 + .1, b - .15)); jmp = settle(t, b + .02, .5) if t > b else 0
    hx = 420 + 620 * rch - 520 * jmp; hy = 650 - 40 * jmp + 4 * math.sin(t * 3)
    cutout(c, lambda k: (taper(k, (hx - 350, 694), (hx - 40, hy), 160, 124, SK), pipe(k, (hx - 1000, 860), (hx - 290, 684), 240, 206, SHIRT, SHIRT_D, 34), st(k, "hand_r", hx + 80, hy - 14, 270, rot=-4 - 16 * jmp, border=0)), border=8, shadow=(8, 13))
    strip(c, "PAIN ISN'T WHAT HURTS YOU.", W / 2, 110, 74, a - .3, t, seed=57)
    if t > b - .12:
        u = ease_out(span(t, b - .12, b + .04)); sh = 9 * (1 - span(t, b + .04, b + .35)) * math.sin(t * 70)
        c.save(); c.translate(1080 + sh, 480); c.scale(2.3 - 1.3 * u, 2.3 - 1.3 * u)
        p = _poly([(math.cos(math.radians(22.5 + i * 45)) * 205, math.sin(math.radians(22.5 + i * 45)) * 205) for i in range(8)]); p.close()
        cutout(c, lambda k: (k.drawPath(p, paint("#D9302A")), halftone(k, p, "#6B0E0A", .3, step=14)), border=12, shadow=(9, 14)); type_text(c, "STOP", 0, 4, 128, 1.0, color="#FFFFFF"); c.restore()
        strip(c, "PAIN IS WHAT STOPS YOU.", W / 2, 985, 88, b - .1, t, seed=58, ink=RED_INK)


def s_switch(c, t, t0):
    """One big switch: PAIN ON, PAIN OFF. A finger hovers over it."""
    collage_bg(c, t)
    tw = T(D3, "switch"); fl = settle(t, tw, .3); on = t < tw + .05
    st(c, "lamp", 1500, 380, 430, a=1, rot=2 * math.sin(t * 1.5)); None if on else c.drawPath(paper_circle(1500, 310, 150, seed=2, amp=.01), paint("#4A4038", .62))
    if on:
        for i in range(12):
            an = i * math.pi / 6; c.drawLine(1500 + 210 * math.cos(an), 320 + 210 * math.sin(an), 1500 + 262 * math.cos(an), 320 + 262 * math.sin(an), paint("#E8A92E", stroke=13))
    cutout(c, lambda k: (k.drawRRect(rr(690, 150, 1130, 740, 46), paint("#FBF7EC")), ht(k, rect(690, 150, 1130, 740), "#8A7A5A", .14, 16), k.drawRRect(rr(790, 250, 1030, 640, 30), paint("#4A4A55"))), border=9, shadow=(10, 15))
    ky = 268 + 176 * fl
    cutout(c, lambda k: (k.drawRRect(rr(806, ky, 1014, ky + 178, 22), paint("#D9442A" if on else "#8D857A")), k.drawRect(rect(850, ky + 82, 970, ky + 96), paint("#FFFFFF", .6))), border=4, shadow=(4, 8))
    type_text(c, "PAIN", 910, 200, 54, 1.0); type_text(c, "ON" if on else "OFF", 910, 692, 60, 1.0, color=RED_INK)
    px = 480 + 170 * ease(span(t, t0, tw - .1)) - 190 * ease(span(t, tw + .35, tw + .9))
    cutout(c, lambda k: (taper(k, (px - 700, 760), (px - 100, 500 + 60 * fl), 190, 140, SHIRT), st(k, "hand_r", px + 40, 460 + 90 * fl, 260, rot=8, border=0)), border=7, shadow=(8, 12))
    for s_, w_, x_, r_, cc in (("YES", "yes", 330, -8, "#2E8B57"), ("NO", "no", 1500, 7, "#B3261E")):
        q = settle(t, T(D3, w_) - .1, .4)
        if q > 0:
            c.save(); c.translate(x_, 250 if x_ < 960 else 700); c.scale(q, q); c.rotate(r_); torn_strip(c, 0, 0, 380, 190, seed=len(s_)); type_text(c, s_, 0, 4, 130, 1.0, color=cc); c.restore()
    comment_card(c, W / 2, 905, 1.0, "WOULD YOU SWITCH OFF YOUR PAIN FOR A DAY?", span(t, T(D3, "would"), T(D3, "would") + .6), t)


# ================================================================ MONTH SIX
def bighand(c, t, q=1.0, h=800, x=960, y=640, name="back", rot=0):
    yy = y + (1 - q) * 700
    cutout(c, lambda k: (taper(k, (x + 40, yy + 760), (x + 24, yy + h * .40), 330, 240, SHIRT), st(k, name, x, yy, h, rot=rot, border=0)), border=9, shadow=(9, 14))
    return x, yy, h, 695 * h / 890


def s_cuts(c, t, t0):
    """Your own hand, held up. Plaster after plaster after plaster."""
    bedroom(c); c.drawRect(rect(0, 0, W, H), paint("#CDB68C", .35))
    x, y, h, w = bighand(c, t, settle(t, t0, .6), 820, 960, 660)
    tc = T(M6, "covered")
    for i, (px, py, r_, k_) in enumerate(((.40, .16, 40, .9), (.60, .13, 52, .85), (.80, .20, 44, .85), (.90, .36, 52, .8), (.16, .62, -20, .9), (.62, .70, 10, 1.25), (.52, .36, 48, .9))):
        q = settle(t, tc - .25 + i * .24, .4)
        if q > 0:
            st(c, "bandage", x - w / 2 + px * w, y - h / 2 + py * h, 150, rot=r_, k=q * k_, border=5)
    strip(c, "WHERE DID THESE COME FROM?", W / 2, 105, 66, T(M6, "dont"), t, seed=61)


def s_myth(c, t, t0):
    """The old belief: fingers crumble away. MYTH slams down, and the missing pieces fly back."""
    collage_bg(c, t)
    tl, tf, tm = T(M6, "leprosy"), T(M6, "fall"), T(M6, "myth")
    x, y, h = 960, 660, 800; w = 695 * h / 890
    off = ease(span(t, tf - .1, tf + .8)) * (1 - settle(t, tm + .12, .55))
    cut = y - h / 2 + h * .235
    jag = [(x - 700, cut)] + [(x - 350 + i * 50, cut + (16 if i % 2 else -16)) for i in range(15)] + [(x + 700, cut)]
    lo, up = _poly(jag + [(x + 700, H + 400), (x - 700, H + 400)]), _poly(jag + [(x + 700, -400), (x - 700, -400)])
    c.save(); c.clipPath(lo, doAntiAlias=True); bighand(c, t, 1, h, x, y); c.restore()
    for i, (a_, b_) in enumerate(((-400, .44), (.44, .635), (.635, .80), (.80, 3))):   # each fingertip falls on its own
        xa = x - w / 2 + a_ * w if a_ > -1 else -400; xb = x - w / 2 + b_ * w if b_ < 1 else W + 400
        v = max(0, off * 1.25 - i * .07)
        c.save(); c.translate((i - 1.5) * 150 * v, 980 * v * v - 150 * v); c.rotate((i - 1.5) * 34 * v, (max(xa, x - w / 2) + min(xb, x + w / 2)) / 2, cut - 60)
        c.clipPath(up, doAntiAlias=True); c.clipRect(rect(xa, -400, xb, H)); bighand(c, t, 1, h, x, y); c.restore()
    strip(c, "\"LEPROSY MAKES FINGERS FALL OFF\"", W / 2, 105, 64, tl - .1, t, seed=62)
    slam(c, "MYTH", 960, 640, tm, t, rot=-12, k=2.3)


def s_vellore(c, t, t0):
    """1946. A surgeon's bag of notes on the left, the whole map of India, a pin dropping on Vellore."""
    collage_bg(c, t); tv, ts = T(M6, "vellore"), T(M6, "surgeon"); q = settle(t, t0, .6)
    P = india_map(c, 1270 + (1 - q) * 900, 545, 29)
    k_ = settle(t, t0 + .05, .5); c.save(); c.translate(430, 250); c.scale(k_, k_); c.rotate(-4); torn_strip(c, 0, 0, 620, 260, seed=6); type_text(c, "1946", 0, 6, 200, 1.0, color=RED_INK); c.restore()
    if t > ts - .2:
        k_ = settle(t, ts - .2, .5); c.save(); c.translate(430, 700); c.scale(k_, k_); c.rotate(3); index_card(c, 0, 0, 640, 480, rot=0, seed=77)
        cutout(c, lambda k: (k.drawRRect(rr(-150, -110, 150, 90, 26), paint("#6B3F1D")), k.drawRect(rect(-150, -40, 150, -24), paint("#4A2A12")), k.drawPath(path(("M", -56, -108), ("C", -56, -176, 56, -176, 56, -108)), paint("#4A2A12", stroke=20)), k.drawCircle(0, 18, 46, paint("#FBF7EC")),
                             k.drawRect(rect(-30, 8, 30, 28), paint("#B3261E")), k.drawRect(rect(-10, -12, 10, 48), paint("#B3261E"))), border=6)
        type_text(c, "PAUL BRAND", 0, 142, 60, span(t, T(M6, "paul") - .15, T(M6, "brand") + .25)); type_text(c, "surgeon", 0, 200, 40, span(t, T(M6, "brand"), T(M6, "brand") + .4), color="#6F675C"); c.restore()
    f = fall(t, tv - .35, 700, .55)
    if f is not None:
        x, y = P(79.13, 12.92)
        for j in range(2):
            ph = (t * .8 + j * .5) % 1; c.drawCircle(x, y, 16 + 80 * ph, paint("#D62828", .7 * (1 - ph) * (f > -2), stroke=6))
        c.drawLine(x, y + f, x, y - 74 + f, paint("#4A4A55", stroke=7)); c.drawCircle(x, y - 84 + f, 30, paint("#D62828")); c.drawCircle(x - 9, y - 93 + f, 8, paint("#FFFFFF", .7))
        label(c, "VELLORE", x + 215, y + 16, 60, tv + .15, t, rot=-4)


def s_nerves(c, t, t0):
    """The same hand: gold pain wires in every finger. One by one they go black."""
    collage_bg(c, t)
    te, tk, tn = T(M6, "eating"), T(M6, "killing"), T(M6, "nerves")
    x, y, h, w = bighand(c, t, settle(t, t0, .6), 820, 960, 660)
    P = lambda px, py: (x - w / 2 + px * w, y - h / 2 + py * h)
    base = P(.62, .97)
    for i, (px, py, mx, my) in enumerate(((.05, .56, .34, .78), (.43, .06, .46, .5), (.60, .035, .60, .5), (.775, .08, .72, .5), (.93, .25, .83, .56))):
        off = span(t, tk - .1 + i * .28, tk + .25 + i * .28)
        a, m, e = base, P(mx, my), P(px, py)
        q = skia.Path(); q.moveTo(*a); q.quadTo(*P((.62 + mx) / 2 + (mx - .62) * .3, .8), *m); q.quadTo(*P(mx + (px - mx) * .3, my + (py - my) * .5), *e)
        c.drawPath(q, paint("#5A2F16", .5, stroke=20)); c.drawPath(q, paint(GOLD if off < .5 else "#1C1A17", stroke=12)); c.drawCircle(*e, 17, paint("#FFD23F" if off < .5 else "#1C1A17"))
        if off < .5:                                                          # living nerve: a pulse runs down it
            m_ = skia.PathMeasure(q, False); d = (1 - (t * .9 + i * .21) % 1) * m_.getLength(); pt = m_.getPosTan(d)[0]; c.drawCircle(pt.x(), pt.y(), 13, paint("#FFF3C9"))
        elif off < 1:
            burst(c, *e, off, 20, 70, 7, color="#FFD23F", w=8)
    label(c, "PAUL BRAND, SURGEON", 380, 330, 46, T(M6, "watched"), t, rot=-4)
    strip(c, "NOT EATEN.", W / 2, 105, 74, te, t, seed=63) if t < tk - .3 else strip(c, "NUMB.", W / 2, 105, 96, tk, t, seed=64, ink=RED_INK)
    label(c, "PAIN NERVES", 1560, 560, 54, tn, t, rot=5)


def s_shoe(c, t, t0):
    """A tight shoe, step after step after step. The clock runs from morning to night."""
    bedroom(c)
    ts, ta = T(M6, "shoe"), T(M6, "all"); ph = (t - t0) * 2.6; s_ = math.sin(ph * math.pi)
    lift = max(0, s_) * 80
    d = span(t, ta - .4, T(M6, "day") + .3); c.drawRect(rect(0, 0, W, H), paint("#1B2638", .5 * d))

    def leg(k):
        k.save(); k.translate(0, -lift); k.rotate(-7 * max(0, s_), 700, 900); taper(k, (560, 300), (640, 640), 150, 140, "#2A2A33"); st(k, "shoe", 900, 780, 420, border=0); pipe(k, (560, -260), (642, 590), 270, 244, "#4B4F63", "#34384A"); k.restore()
    cutout(c, leg, border=8, shadow=(10, 14))
    marker_circle(c, 980, 740 - lift, 150, 90, span(t, T(M6, "cut") - .3, T(M6, "cut") + .2), width=15)
    if t > T(M6, "cut") - .15:
        marker_line(c, [(925, 752 - lift), (962, 724 - lift), (992, 758 - lift), (1034, 728 - lift)], span(t, T(M6, "cut") - .15, T(M6, "cut") + .2), width=17)
    if lift < 6 and s_ < 0 and t > t0 + .3:
        for sg in (-1, 1):
            c.drawLine(900 + sg * 460, 960, 900 + sg * 540, 930, paint("#7A4A2A", .7, stroke=10))
    cx, cy = 1600, 330                                                        # clock
    cutout(c, lambda k: (k.drawPath(paper_circle(cx, cy, 165, seed=2, amp=.01), paint("#FBF7EC")), [k.drawLine(cx + 130 * math.cos(i * .5236), cy + 130 * math.sin(i * .5236), cx + 150 * math.cos(i * .5236), cy + 150 * math.sin(i * .5236), paint(INK, stroke=9)) for i in range(12)]), border=8)
    a = (t - t0) * 3.6
    c.drawLine(cx, cy, cx + 112 * math.sin(a), cy - 112 * math.cos(a), paint(INK, stroke=10)); c.drawLine(cx, cy, cx + 74 * math.sin(a / 12 - 1), cy - 74 * math.cos(a / 12 - 1), paint(RED_INK, stroke=14)); c.drawCircle(cx, cy, 13, paint(INK))
    strip(c, "ALL DAY LONG", 960, 108, 72, ta, t, seed=65)


def s_rats(c, t, t0):
    """A hospital ward at night. A man asleep. Two rats at his fingers. He does not stir."""
    night(c)
    tr, tb, ts = T(M6, "rats"), T(M6, "bit"), T(M6, "slept")
    cutout(c, lambda k: ([k.drawLine(1440 + i * 84, 330, 1440 + i * 84, 700, paint("#8C94A3", stroke=16)) for i in range(6)], k.drawLine(1420, 330, 1880, 330, paint("#8C94A3", stroke=24))), border=4)
    cutout(c, lambda k: k.drawRRect(rr(1330, 520, 1860, 730, 80), paint("#C6CFDF")), border=5)
    br = 5 * math.sin(t * 1.6)

    def man(k):
        k.save(); k.translate(1580, 560 + br * .4); k.rotate(-78); son_head(k, 0, 0, 128, 1.815, mouth="shut", foamy=False, age=50, dad=True, wide=.95); k.restore()
    cutout(c, man, border=5, shadow=(5, 8))
    q = path(("M", -40, 720), ("C", 300, 650 + br, 700, 700 - br, 1010, 660 - br), ("C", 1160, 640 - br, 1330, 650, 1440, 690), ("L", 1500, H + 40), ("L", -40, H + 40), ("Z",))
    cutout(c, lambda k: (k.drawPath(q, paint("#34557D")), halftone(k, q, "#0A1424", .3, step=20), [k.drawPath(path(("M", 200 + i * 300, 700), ("Q", 260 + i * 300, 860, 180 + i * 300, H)), paint("#0F1B30", .35, stroke=10)) for i in range(4)]), border=6, shadow=(0, -6))
    hx = 720
    cutout(c, lambda k: (taper(k, (1130, 790), (hx + 200, 836), 134, 108, "#8E6448"), pipe(k, (1480, 672), (1085, 798), 190, 164, "#C9D2E4", "#8FA0BC", 34), st(k, "palm", hx + 60, 838, 330, rot=-94, border=0)), border=6, shadow=(7, 11))
    c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply)); c.drawRect(rect(0, 0, W, H), paint("#93A9D6", .42)); c.restore()
    for i, (x1, dl, h) in enumerate(((400, 0, 270), (520, .55, 200))):
        u = ease(span(t, tr - .9 + dl, tb + .1 + dl)); mv = u < 1
        nib = (0 if mv else 7 * max(0, math.sin(t * 17 + i * 2)))
        x = -260 + (x1 + 260) * u
        st(c, "rat", x + nib, 990 - i * 105 - (abs(math.sin(t * 10 + i)) * 22 if mv else 0), h, flip=True, rot=3 * math.sin(t * 10) if mv else -nib * .5, ay=1)
    for i in range(3):
        ph = (t * .32 + i / 3) % 1; type_text(c, "z", 1440 - 90 * ph + 24 * math.sin(ph * 6), 420 - 270 * ph, 54 + 60 * ph, 1.0, color="#DCE6F5" if ph < .85 else "#8FA0BC")
    strip(c, "AT NIGHT", 960, 92, 66, T(M6, "night"), t, seed=66)
    strip(c, "...AND HE SLEPT.", 960, 92, 66, ts, t, seed=67, ink=RED_INK) if t > ts - .2 else None


def s_book(c, t, t0):
    """The surgeon's book: it drops on the desk, the title types itself."""
    collage_bg(c, t)
    f = fall(t, t0, 1000, .7) or 0
    c.save(); c.translate(960, 560 + f); c.rotate(-5 + .8 * math.sin(t * .9)); c.scale(1.12, 1.12)
    c.drawRect(rect(-296, -386, 330, 414), paint("#000000", .28))
    c.drawRect(rect(-290, -384, 316, 402), paint("#E9E0CC")); [c.drawLine(306 + i * 3, -376, 306 + i * 3, 396, paint("#A79C86", stroke=1.5)) for i in range(4)]
    r_ = rect(-300, -400, 300, 390); c.drawRect(r_, paint("#1F4E79")); ht(c, r_, "#071C30", .32, 16); c.drawRect(rect(-300, -400, -252, 390), paint("#163A5B")); c.drawRect(rect(-222, -370, 272, 360), paint("#E8B13A", stroke=5))
    type_text(c, "PAIN", 25, -262, 128, 1.0, color="#FBF7EC"); st(c, "splay", 25, -40, 260, rot=2 * math.sin(t * 1.4), border=6)
    tg = T(M6, "gift"); p = span(t, tg - .15, T(M6, "wants") + .2)
    type_text(c, "THE GIFT", 25, 170, 70, min(1, p * 2.2), color="#FFD23F"); type_text(c, "NOBODY WANTS", 25, 246, 60, max(0, p * 2.2 - 1), color="#FFD23F")
    type_text(c, "PAUL BRAND & PHILIP YANCEY", 25, 325, 27, 1.0, color="#FBF7EC"); c.restore()
    label(c, "1993", 1500, 820, 64, T(M6, "nobody"), t, rot=6)


# ================================================================ THE TWIST
def cube(k, x, y, s, r_=0):
    k.save(); k.translate(x, y); k.rotate(r_); k.scale(s, s)
    k.drawPath(path(("M", 0, -34), ("L", 40, -16), ("L", 0, 4), ("L", -40, -16), ("Z",)), paint("#FFFFFF")); k.drawPath(path(("M", -40, -16), ("L", 0, 4), ("L", 0, 46), ("L", -40, 26), ("Z",)), paint("#E3DCCB"))
    k.drawPath(path(("M", 40, -16), ("L", 0, 4), ("L", 0, 46), ("L", 40, 26), ("Z",)), paint("#C9BFA8")); k.restore()


def s_sugarfoot(c, t, t0):
    """Sugar rains down and piles up; in the foot, the gold wires go dark from the toes."""
    collage_bg(c, t)
    ts, tk = T(TW, "sugar"), T(TW, "kill"); q = settle(t, t0, .6)
    x, y, h = 960, 580 + (1 - q) * 500, 820; w = 916 * h / 903
    cutout(c, lambda k: (st(k, "foot", x, y, h, border=0), pipe(k, (x + 215, y - h * .72), (x + 215, y - h * .37), 420, 410, "#4B4F63", "#34384A")), border=9, shadow=(10, 14))
    P = lambda px, py: (x - w / 2 + px * w, y - h / 2 + py * h)
    for i, (px, py) in enumerate(((.045, .845), (.10, .90), (.17, .935), (.25, .955), (.34, .965))):
        off = span(t, tk - .5 + (4 - i) * .0 + i * .22, tk - .1 + i * .22)
        q_ = skia.Path(); q_.moveTo(*P(.74, .12)); q_.cubicTo(*P(.76, .45), *P(.66, .62 + i * .02), *P(.44, .72 + i * .035)); q_.quadTo(*P(.26, .80 + i * .025), *P(px, py))
        m = skia.PathMeasure(q_, False); ln = m.getLength()
        c.drawPath(q_, paint("#5A2F16", .45, stroke=17)); c.drawPath(q_, paint(GOLD, stroke=11))
        if off > 0:
            seg = skia.Path(); m.getSegment(ln * (1 - .78 * ease(off)), ln, seg, True); c.drawPath(seg, paint("#1C1A17", stroke=12))
        else:
            pt = m.getPosTan((1 - (t * .8 + i * .2) % 1) * ln)[0]; c.drawCircle(pt.x(), pt.y(), 12, paint("#FFF3C9"))
        c.drawCircle(*P(px, py), 13, paint("#1C1A17" if off > 0 else "#FFD23F"))
    for i in range(34):
        st_ = ts - .5 + (i * .618 % 1) * 2.6; u = (t - st_) / .62
        if u > 0:
            col = i % 9; gx = 1430 + col * 52 - (i // 9) * 0; gy = 1040 - (i // 9) * 52
            if i % 2:
                gx = 60 + col * 46
                gy = 1040 - (i // 9) * 46
            cube(c, gx, gy - (1 - min(1, u) ** 2) * 1100, 1.0, (1 - min(1, u)) * 200)
    label(c, "HIGH SUGAR", 330, 220, 62, ts, t, rot=-5)
    strip(c, "THE NERVES GO DARK", 1390, 985, 60, T(TW, "quietly"), t, seed=71, ink=RED_INK)


def s_people(c, t, t0):
    """A wall of paper people. One in nine turns red, in a wave."""
    collage_bg(c, t)
    tm = T(TW, "diabetes")
    for r_ in range(4):
        for q_ in range(18):
            i = r_ * 18 + q_; x = 110 + q_ * 100; y = 470 + r_ * 160
            a = settle(t, t0 + (q_ + r_) * .012, .35)
            red = i % 9 == (4 + r_ * 2) % 9; on = settle(t, tm - .35 + q_ * .045, .35) if red else 0
            if a <= 0:
                continue
            k_ = a * (1 + .22 * min(1, on)); yy = y - 16 * min(1, on) + 3 * math.sin(t * 2 + i)
            p = skia.Path(); p.addCircle(x, yy - 44 * k_, 23 * k_); p.addRRect(rr(x - 30 * k_, yy - 18 * k_, x + 30 * k_, yy + 66 * k_, 20 * k_))
            c.save(); c.translate(3, 6); c.drawPath(p, paint("#000000", .22)); c.restore(); c.drawPath(p, paint(PAPER, stroke=9)); c.drawPath(p, paint("#C0392B" if on > .3 else "#7F8C8D")); 
    f = fall(t, t0 + .1, 500, .6)
    if f is not None:
        c.save(); c.translate(960, 200 + f); c.rotate(-1.5); index_card(c, 0, 0, 1240, 310, rot=0, seed=21); type_text(c, "1 IN 9 HAS DIABETES", 0, -10, 98, 1.0, color=RED_INK)
        type_text(c, "about 101 million people · ICMR-INDIAB, 2023", 0, 96, 40, 1.0); c.restore()


def s_three(c, t, t0):
    """Three small things, one after another, each filling the frame: stone, crack, cut."""
    a, b, d = T(TW, "stone") - .2, T(TW, "crack") - .2, T(TW, "cut") - .2
    bedroom(c); c.drawRect(rect(0, 0, W, H), paint("#CDB68C", .5))
    i = 0 if t < b else 1 if t < d else 2; st0 = (a, b, d)[i]; q = settle(t, st0, .5)
    c.save(); c.translate(960, 560); c.rotate((-2, 1.6, -1.4)[i] + (1 - q) * 10); c.scale(q, q)
    index_card(c, 0, 0, 1240, 820, rot=0, seed=70 + i)
    if i == 0:
        f = fall(t, st0 + .25, 520, .5)
        st(c, "shoe", 0, 60, 480)
        if f is not None:
            st(c, "rock", -286, -128 + f, 120, rot=f * .3)
        marker_circle(c, -286, -130, 120, 100, span(t, st0 + .75, st0 + 1.1), width=14)
    elif i == 1:
        c.save(); c.clipRect(rect(-560, -260, 560, 300)); st(c, "foot", 40, 110, 900, ax=.78, ay=.80); u = span(t, st0 + .25, st0 + .9)
        for z, pts in enumerate(([(150, 60), (110, 96), (140, 130), (84, 176)], [(196, 0), (150, 26), (176, 60), (124, 84)], [(60, 130), (40, 160), (62, 184), (20, 210)])):
            marker_line(c, pts, max(0, min(1, u * 2 - z * .4)), color="#5A1410", width=14)
        c.restore(); marker_circle(c, 110, 100, 190, 170, span(t, st0 + .8, st0 + 1.2), width=14)
    else:
        st(c, "foot", 0, -10, 560); marker_line(c, [(-150, 130), (-96, 112), (-44, 128), (4, 108)], span(t, st0 + .2, st0 + .5), color="#C0261E", width=17)
        for j in range(3):
            q2 = settle(t, T(TW, "never") + .15 * j, .3)
            if q2 > 0:
                type_text(c, "?", -130 + j * 90, -30 - j * 26, 90 * q2, 1.0, color=RED_INK)
    type_text(c, ("A STONE IN THE SHOE", "A CRACK IN THE HEEL", "A CUT THAT NEVER HURTS")[i], 0, 352, 64, span(t, st0 + .1, st0 + .55)); c.restore()


def s_doctor(c, t, t0):
    """The doctor waits at an open door. You walk straight past: nothing hurts."""
    _clinic(c)
    ts, td = T(TW, "shown"), T(TW, "doctor")
    c.save(); c.clipRect(rect(1130, 210, 1530, 900)); st(c, "doctor", 1330, 640, 300, rot=2 * math.sin(t * 2))
    cutout(c, lambda k: (k.drawRect(rect(1100, 760, 1560, 792), paint("#8B5A32")), k.drawRect(rect(1130, 792, 1530, 910), paint("#6B3F1D")), k.drawRect(rect(1390, 716, 1470, 762), paint("#F4EFE3"))), border=4); c.restore()
    u = span(t, t0, td + .35); x = 120 + 1660 * u; s_ = math.sin(t * 7)
    st(c, "walker", x, 1040 - 10 * abs(s_), 560, rot=2.5 * s_, ay=1, kx=.93 + .09 * s_)
    for i in range(int((x - 120) / 120)):
        c.drawPath(paper_circle(120 + i * 120, 1046 + (i % 2) * 14, 11, seed=i), paint("#B3261E", .85))
    slam(c, "NEVER SHOWN", 600, 330, ts + .1, t, rot=-8, k=1.35)


@cached
def _clinic(k):
    _room(k, "#D9E4DF", "#5F8F88", "#B8C4BF", "#A9C4BC")
    cutout(k, lambda q: (q.drawRect(rect(1090, 170, 1570, 900), paint("#5F8F88")), q.drawRect(rect(1130, 210, 1530, 900), paint("#F6E7C4")), ht(q, rect(1130, 210, 1530, 900), "#A98A4A", .16, 20)), border=6)
    index_card(k, 1330, 110, 330, 96, rot=0, seed=12); type_text(k, "DOCTOR", 1330, 114, 54, 1.0)


def s_clock30(c, t, t0):
    """A stopwatch sweeps thirty seconds. At the end of the sweep, one more leg drops out of the row."""
    collage_bg(c, t)
    t30, tl = T(TW, "thirty"), T(TW, "leg")
    u = span(t, t30 - .3, tl); cx, cy = 480, 590
    st(c, "stopwatch", cx, 540, 860, k=1 + .012 * math.sin(t * 12) * (0 < u < 1)); cy = 540 + 860 * (.572 - .5); cx = 480 - 747 * (.5 - .489)
    r = 268
    c.drawPath(paper_circle(cx, cy, r, seed=2, amp=.004), paint("#FBF7EC"))
    if u > 0:
        p = skia.Path(); p.moveTo(cx, cy); p.arcTo(rect(cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8), -90, min(359.9, 360 * u), False); p.close(); c.drawPath(p, paint("#D9442A", .85)); halftone(c, p, "#6B1410", .35, step=15)
    for i in range(12):
        a = i * math.pi / 6; c.drawLine(cx + (r - 46) * math.cos(a), cy + (r - 46) * math.sin(a), cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a), paint(INK, stroke=10))
    a = 2 * math.pi * u; c.drawLine(cx - 40 * math.sin(a), cy + 40 * math.cos(a), cx + 216 * math.sin(a), cy - 216 * math.cos(a), paint(INK, stroke=13)); c.drawCircle(cx, cy, 20, paint(INK))
    torn_strip(c, cx, cy + 120, 230, 96, seed=5); type_text(c, f"{int(round(30 * u)):02d} s", cx, cy + 122, 62, 1.0, color=RED_INK)
    for i in range(3):
        x = 1030 + i * 330; q = settle(t, t0 + .1 + i * .09, .5)
        if i == 1 and t > tl - .05:
            v = span(t, tl - .05, tl + .75); st(c, "leg", x + 20, 530 + 950 * v * v, 440, rot=-34 * v)
            p = path(("M", x - 130, 330), ("L", x + 130, 330), ("L", x + 130, 742), ("L", x - 130, 742), ("Z",)); pt = skia.Paint(AntiAlias=True, Color=skia.Color(179, 38, 30, int(220 * v)), Style=skia.Paint.kStroke_Style, StrokeWidth=8); pt.setPathEffect(skia.DashPathEffect.Make([26, 20], t * 30)); c.drawPath(p, pt)
        elif q > 0:
            st(c, "leg", x, 530, 440, k=q, rot=1.5 * math.sin(t * 1.6 + i))
    strip(c, "EVERY 30 SECONDS", 1360, 118, 78, t30, t, seed=72); strip(c, "SOMEONE LOSES A LEG", 1360, 880, 70, T(TW, "loses"), t, seed=73, ink=RED_INK)
    src("WHO, 2005 (worldwide)", t0 + .4)(c, t, t0)


# ================================================================ THE ENDING
def s_dna(c, t, t0):
    """Her DNA turning under the microscope."""
    collage_bg(c, t)
    q = settle(t, t0, .6); st(c, "lab", 420, 620 + (1 - q) * 500, 720)
    N = 26; seg = []
    for i in range(N):
        u = i / (N - 1); x = 820 + 1000 * u; ph = u * 9.5 + t * 1.8
        seg.append((x, 560 + 170 * math.sin(ph), math.cos(ph), 560 - 170 * math.sin(ph)))
    for (x, y1, z, y2) in seg:
        c.drawLine(x, y1, x, y2, paint("#F4EFE3", stroke=20)); m = (y1 + y2) / 2; i = int(x) % 4; c.drawLine(x, y1, x, m, paint(("#C0392B", "#2E8B57", "#E8A92E", "#3F86C6")[i], stroke=12)); c.drawLine(x, m, x, y2, paint(("#2E8B57", "#C0392B", "#3F86C6", "#E8A92E")[i], stroke=12))
    for back in (True, False):
        for k_, s_, col_ in ((1, 1, "#1F5C58"), (3, -1, "#8E2A5A")):
            for i in range(N - 1):
                a, b = seg[i], seg[i + 1]
                if ((a[2] * s_) < 0) == back:
                    w_ = 30 + 10 * a[2] * s_
                    c.drawLine(a[0], a[k_], b[0], b[k_], paint(PAPER, stroke=w_ + 12))
            for i in range(N - 1):
                a, b = seg[i], seg[i + 1]
                if ((a[2] * s_) < 0) == back:
                    c.drawLine(a[0], a[k_], b[0], b[k_], paint(col_, stroke=30 + 10 * a[2] * s_))
    label(c, "THE WOMAN IN SCOTLAND", 1310, 150, 58, T(EN, "woman"), t, rot=-2)
    label(c, "HER GENES", 1310, 290, 58, T(EN, "genes"), t, rot=2)
    strip(c, "BETTER PAINKILLERS?", 1310, 940, 74, T(EN, "painkillers"), t, seed=81)


def s_gotyou(c, t, t0):
    """The board again. This time the ache is smiling, and hurrying to tell you."""
    ta, ti = T(EN, "ache"), T(EN, "ive")
    u = ease(span(t, ta - .7, ti - .1)); wk = max(0, 1 - (t - ti + .1) / 1.0) if t > ti - .1 else 0
    w1, w2 = nerveboard(c, t, wake=wk * .6)
    if t < t0 + .8:
        burst(c, 118, 965, span(t, T(EN, "toe") - .1, T(EN, "toe") + .5), 40, 130, 10, color=RED_INK)
    x, y = bez(w2, u)
    if u < 1:
        slowblob(c, x, y - 30, t * 1.6, r=52, smile=True)
    else:
        for i in range(6):                                                    # paper hearts
            ph = (t * .5 + i / 6) % 1; hx, hy, s_ = 1420 + i * 66 + 14 * math.sin(ph * 7), 380 - 330 * ph, 22 * (1 - ph * .4)
            p = path(("M", hx, hy + s_), ("C", hx - 2 * s_, hy - .4 * s_, hx - .8 * s_, hy - 1.5 * s_, hx, hy - .5 * s_), ("C", hx + .8 * s_, hy - 1.5 * s_, hx + 2 * s_, hy - .4 * s_, hx, hy + s_), ("Z",))
            c.drawPath(p, paint(PAPER, 1 - ph, stroke=9)); c.drawPath(p, paint("#D9302A", 1 - ph))
    strip(c, "\"I'VE GOT YOU.\"", 1130, 960, 104, ti - .1, t, seed=82, ink=RED_INK)


def s_checkfeet(c, t, t0):
    """Their foot up on a stool; the magnifier slides along it and stops on a small cut."""
    bedroom(c)
    tf, tn = T(EN, "feet"), T(EN, "tonight"); q = settle(t, t0, .6); y0 = (1 - q) * 500
    cutout(c, lambda k: (k.drawRRect(rr(620, 832 + y0, 1420, 930 + y0, 40), paint("#8E3B46")), ht(k, rect(620, 832 + y0, 1420, 930 + y0), "#2A0A10", .3, 16), [k.drawRect(rect(x_, 926 + y0, x_ + 46, 1090 + y0), paint("#6B3F1D")) for x_ in (680, 1310)]), border=7, shadow=(8, 12))
    cutout(c, lambda k: (st(k, "foot", 1000, 520 + y0, 640, border=0), pipe(k, (1190, -260 + y0), (1172, 270 + y0), 340, 326, "#B9A9C9", "#8F7DA6")), border=8, shadow=(9, 13))
    marker_line(c, [(800, 742 + y0), (846, 728 + y0), (888, 744 + y0)], 1.0, color="#C0261E", width=12)
    u = ease(span(t, t0 + .15, tf + .25)); mx, my = 1500 - 656 * u, 300 + 436 * u
    c.save(); lens = skia.Path().addCircle(mx, my, 118); c.clipPath(lens, doAntiAlias=True); c.drawPath(lens, paint(SK)); halftone(c, lens, "#5A2F16", .28, step=22); 
    if u > .8:
        marker_line(c, [(mx - 84, my + 10), (mx - 10, my - 22), (mx + 78, my + 14)], 1.0, color="#C0261E", width=26)
    c.drawArc(skia.Rect(mx - 92, my - 92, mx + 92, my + 92), 190, 70, False, paint("#FFFFFF", .55, stroke=12)); c.restore()
    cutout(c, lambda k: (k.drawCircle(mx, my, 126, paint("#2A2A33", stroke=22)), taper(k, (mx + 98, my + 98), (mx + 250, my + 250), 44, 56, "#6B3F1D")), border=6, shadow=(8, 12))
    strip(c, "CHECK THEIR FEET", 560, 118, 78, T(EN, "check"), t, seed=93)
    slam(c, "TONIGHT", 470, 330, tn, t, rot=-8, k=1.3)


def s_scale(c, t, t0):
    """The pain chart from every clinic wall, 1 to 10, and a pointer that can't decide."""
    collage_bg(c, t)
    cols = ["#2E8B57", "#5FA84A", "#94B83C", "#C9C232", "#E8B13A", "#E8962E", "#E07A1F", "#D9573D", "#C0392B", "#8E2A20"]
    torn_strip(c, W / 2, 470, 1760, 380, seed=95, color="#F4EFE3")
    pos = 4.5 + 4.5 * math.sin((t - t0) * 1.35 - 1.2)
    for i in range(10):
        q = settle(t, t0 + .05 + i * .06, .4)
        if q <= 0:
            continue
        x = 204 + i * 168; near = max(0, 1 - abs(pos - i)); r = (66 + 16 * near) * q; y = 480 - 14 * near
        c.save(); c.translate(4, 8); c.drawPath(paper_circle(x, y, r, seed=i, amp=.015), paint("#000000", .22)); c.restore()
        p = paper_circle(x, y, r, seed=i, amp=.015); c.drawPath(p, paint(cols[i])); halftone(c, p, "#000000", .16, step=12)
        for sg in (-1, 1):
            c.drawCircle(x + sg * r * .32, y - r * .14, r * .10, paint(INK))
            if i > 6:
                c.drawLine(x + sg * r * .52, y - r * .30, x + sg * r * .16, y - r * .50, paint(INK, stroke=6))
                c.drawPath(paper_circle(x + sg * r * .40, y + r * .12, r * .10, seed=i, amp=.02), paint("#BFE3F5"))
        m = (4.5 - i) / 4.5 * r * .34; mp = skia.Path(); mp.moveTo(x - r * .4, y + r * .36); mp.quadTo(x, y + r * .36 + m * 1.6, x + r * .4, y + r * .36); c.drawPath(mp, paint(INK, stroke=7))
        type_text(c, str(i + 1), x, 612, 50, q)
    px = 204 + pos * 168; cutout(c, lambda k: k.drawPath(path(("M", px, 372), ("L", px - 34, 300), ("L", px + 34, 300), ("Z",)), paint("#D62828")), border=6)
    strip(c, "WORST PAIN EVER?", W / 2, 130, 82, t0 + .1, t, seed=94, ink=RED_INK)
    comment_card(c, W / 2, 870, 1.0, "WHAT'S THE WORST PAIN YOU'VE EVER FELT?", span(t, T(EN, "tell") - .8, T(EN, "tell") - .2), t)


def tease_bg(c, t):
    collage_bg(c, t)
    st(c, "battery", 960, 650, 620, rot=3 * math.sin(t * 1.5), k=1 + .02 * math.sin(t * 5))
    for i in range(10):
        a = i * .6283 + t * .3; c.drawLine(960 + 330 * math.cos(a), 650 + 330 * math.sin(a), 960 + 400 * math.cos(a), 650 + 400 * math.sin(a), paint("#E8A92E", stroke=15))


def SHOTS():
    return [
        # HOOK
        (0.0, s_frame0, "cut"),
        (at(HK, "its", -0.2), s_face, "cut"),
        (at(HK, "sounds", -0.2), s_cape, "cut"),
        (at(HK, "but", -0.2), s_alarms, "cut"),
        (at(HK, "and", -0.2), L("elder1", hl("SOMEONE IN YOUR HOME?", T(HK, "someone") - .2, y=980, size=66), start=18.0), "cut"),
        # ONE SECOND IN
        (B(TOE) - 0.6, card("1 SECOND IN", "The toe"), "fade"),
        (at(TOE, "you", -0.3), s_toe, "cut"),
        (at(TOE, "normally", -0.2), s_twice, "cut"),
        (at(TOE, "the", -0.2, 3), s_race, "cut"),
        (at(TOE, "today", -0.2), s_neither, "cut"),
        (at(TOE, "by", -0.3), s_shadowrat, "cut"),
        # MINUTE TEN
        (B(TEA) - 0.6, card("MINUTE 10", "The tea"), "fade"),
        (at(TEA, "you", -0.2), s_tea, "cut"),
        (at(TEA, "you", -0.2, 2), s_lean, "cut"),
        (at(TEA, "and", -0.2), L("pan_smoke", hl("THAT SMELL AGAIN...", T(TEA, "smell") - .2, y=140, size=66), start=8.0), "cut"),
        (at(TEA, "this", -0.3), s_scotland, "cut"),
        (at(TEA, "at", -0.2), s_hip, "cut"),
        (at(TEA, "so", -0.3), L("child_sleep", hl("AND A CHILD?", T(TEA, "child") - .2, y=980, size=70), start=4.0), "cut"),
        # DAY THREE
        (B(D3) - 0.6, card("DAY 3", "The street show"), "fade"),
        (at(D3, "now", -0.2), s_onein, "cut"),
        (at(D3, "in", -0.2, 2), s_street, "cut"),
        (at(D3, "he", -0.2, 2), s_knives, "cut"),
        (at(D3, "around", -0.3), s_roof, "fade"),
        (at(D3, "his", -0.3, 3), s_nature, "cut"),
        (at(D3, "little", -0.3), s_fingers, "cut"),
        (at(D3, "pain", -0.2), s_stopstove, "cut"),
        (at(D3, "if", -0.2), L("kids_run", hl("HIT LIKE, SO IT REACHES SOMEONE ELSE", T(D3, "like") - .2, y=980, size=56), kr("happy"), start=6.0, d=0.15), "cut"),
        (at(D3, "would", -0.2), s_switch, "cut"),
        # MONTH SIX
        (B(M6) - 0.6, card("MONTH 6", "The rats"), "fade"),
        (at(M6, "your", -0.2), s_cuts, "cut"),
        (at(M6, "youve", -0.2), s_myth, "cut"),
        (at(M6, "nineteen", 0.45), s_vellore, "cut"),
        (at(M6, "he", -0.2), s_nerves, "cut"),
        (at(M6, "so", -0.2), L("burner", hl("A HOT STOVE", T(M6, "stove") - .2, y=140, size=66), start=4.0), "cut"),
        (at(M6, "or", -0.2), s_shoe, "cut"),
        (at(M6, "and", -0.3), s_rats, "cut"),
        (at(M6, "he", -0.2, 2), s_book, "cut"),
        # THE TWIST (after the hard silence)
        (B(TW) - 0.4, L("elder2", hl("YOU DON'T HAVE TO BE BORN LIKE THIS", T(TW, "you", 2), y=980, size=58), start=3.0, d=0.15), "fade"),
        (at(TW, "it", -0.2), L("india_homes_night", hl("SOMEONE IN YOUR HOME", T(TW, "someone") - .2, y=980, size=66), start=0.0, rate=0.6), "cut"),
        (at(TW, "one", -0.3), L("city_crowd", hl("101 MILLION INDIANS", T(TW, "million"), y=980, size=72), start=2.0, d=0.1), "cut"),
        (at(TW, "have", -0.3, 2), s_people, "cut"),
        (at(TW, "over", -0.2), s_sugarfoot, "cut"),
        (at(TW, "a", -0.3), s_three, "cut"),
        (at(TW, "so", -0.2), s_doctor, "cut"),
        (at(TW, "w", -0.5), s_clock30, "cut"),
        (at(TW, "not", -0.3), L("elder2", hl("BECAUSE IT DIDN'T HURT AT ALL", T(TW, "because", 2), y=980, size=62), start=12.0, d=0.2), "cut"),
        # ENDING
        (B(EN) - 0.4, s_dna, "fade"),
        (at(EN, "so", -0.2), s_gotyou, "cut"),
        (at(EN, "if", -0.2), L("gran", hl("SOMEONE AT HOME WITH DIABETES?", T(EN, "diabetes") - .3, y=980, size=60), start=6.5), "cut"),
        (at(EN, "and", -0.3, 3), s_checkfeet, "cut"),
        (at(EN, "whats", -0.2), s_scale, "cut"),
        (at(EN, "and", -0.2, 4), L("india_homes_night", hl("SUBSCRIBE FOR THE NEXT WHAT IF", T(EN, "subscribe"), y=980, size=60), start=0.0, rate=0.6), "cut"),
        (at(EN, "next", -0.2, 2), tease("NEXT: WHAT IF YOU NEVER FELT TIRED?", bg=tease_bg), "cut"),
        (E(EN) + 0.3, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
