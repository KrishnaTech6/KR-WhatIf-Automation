"""Shot list for 'What If Every Mother in India Went on Strike?' (collage, ~60% real footage).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E."""
from art import *  # noqa: F401,F403
from people import *  # noqa: F401,F403
from krwi.style import type_font

HK, SO, PH, D1, N1, D3, IC, W1, TW, LM = ("hook", "the_sofa", "the_phone_calls", "day_one", "the_first_night", "day_three",
                                          "nineteen_seventy_five", "week_one", "the_twist", "the_last_morning")


def L(name, *fns, start=0.0, d=0.0, **kw):
    """Real footage with collage pieces on top."""
    parts = [clip(name, start=start, **kw)] + ([dim(d)] if d else []) + list(fns)
    return layer(*parts)


def crop(fn, z, cx, cy):
    """A fixed crop of a shot (e.g. hands and newspaper only)."""
    def f(c, t, t0):
        c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy); fn(c, t, t0); c.restore()
    f.__name__, f.kind, f.clip = getattr(fn, "__name__", "crop"), getattr(fn, "kind", None), getattr(fn, "clip", None)
    return f


def ask(q, when):
    def f(c, t, t0):
        comment_card(c, W / 2, H / 2, 1.2, q, span(t, when, when + 0.6), t)
    return f


def room(c, t, wall="#D9C39A", floor="#A97F4F"):
    collage_bg(c, t)
    c.drawRect(skia.Rect(0, 0, W, 860), paint(wall))
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, 860)), "#8A6A3A", 0.12, step=26)
    c.drawRect(skia.Rect(0, 860, W, H), paint(floor))
    c.drawRect(skia.Rect(0, 848, W, 868), paint("#6B3F1D"))


# ---------------------------------------------------------------- HOOK + SOFA
def scene_door(c, t, mouth="shout", look=(0.9, 0.1), wave=1.0, **mk):
    living(c, t)
    bathdoor(c, t)
    son_door(c, t, mouth=mouth, look=look, wave=wave)
    door_leaf(c, t)
    for i in range(5):
        ph = (t * 0.8 + i * 0.27) % 1.0
        drip(c, 330 + i * 46, 640 + ph * 350, 1.0, 1 - ph * 0.5)
    c.drawOval(skia.Rect(300, 985, 640, 1030), paint("#7CC0D8", 0.6))
    mum_seated(c, t, **mk)


def s_towel(c, t, t0):
    """Frame 0: foam on his head, half out of the bathroom, shouting. She's behind the paper, ON STRIKE."""
    scene_door(c, t)
    bubble(c, "MUMMY!|WHERE'S MY TOWEL?", 830, 150, 62, 1.0, tail=(-330, 170))


def s_noanswer(c, t, t0):
    """Close-up: only her eyes, over the top of the newspaper. They look at him. They go back down."""
    tn = T(HK, "today")
    living(c, t)
    c.drawRect(skia.Rect(0, 0, W, H), paint("#2F6B66")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, H)), "#123A38", 0.25, step=26)
    up = ease(span(t, tn, tn + 0.35)) * (1 - ease(span(t, tn + 1.15, tn + 1.45)))
    cutout(c, lambda k: mum_head(k, 960, 560 - 60 * up, 390, t, look=(-0.95 * up, 0.5 - 0.6 * up), lid=0.42 - 0.2 * up, brow=0.07 * up), border=8, shadow=(8, 12))
    dx, dy, _ = jit("np", t, 1.5)
    cutout(c, lambda k: newspaper(k, 960 + dx, 1010 + dy, 1780, 760), border=8, shadow=(0, -8))
    for sg in (-1, 1):
        cutout(c, lambda k, sg=sg: hand(k, 960 + sg * 850, 880, 92, 90 - sg * 90, MK, MKD, grip=True), border=6, shadow=(5, 8))


def s_ages(c, t, t0):
    """Three comic panels: the same shout at seven, at fifteen, at twenty-four."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("#F4EFE3"))
    a, b = T(HK, "youve"), T(HK, "life")
    for i, (age, line, r, y, col_, ag) in enumerate([("AGE 7", "TOWEEEEL!", 165, 640, "#8CC7D4", 7), ("AGE 15", "MUMMY! TOWEL!", 190, 620, "#E9B872", 15), ("AGE 24", "MUM. TOWEL.", 205, 610, "#D98F7A", 24)]):
        w = a + i * (b - a) / 3
        q = ease_out(span(t, w - 0.15, w + 0.2))
        if q <= 0:
            continue
        x0 = 30 + i * 625; q_ = skia.Rect(x0, 30, x0 + 610, 1050)
        c.save(); c.translate(0, (1 - q) * 1100)
        c.drawRect(q_, paint(col_)); c.save(); c.clipRect(q_)
        for m in range(9):
            for n in range(12):
                c.drawRect(skia.Rect(x0 + m * 78 + 3, 30 + n * 90 + 3, x0 + m * 78 + 75, 30 + n * 90 + 87), paint("#FFFFFF", 0.16))
        cx = x0 + 320

        def bust(k):
            k.drawPath(path(("M", cx - r * 1.55, 1100), ("C", cx - r * 1.6, y + r * 1.45, cx - r * 0.8, y + r * 1.35, cx, y + r * 1.25), ("C", cx + r * 0.8, y + r * 1.35, cx + r * 1.6, y + r * 1.45, cx + r * 1.55, 1100), ("Z",)), paint(SK))
            limb(k, ((cx, y + r * 0.7), (cx, y + r), (cx, y + r * 1.4)), r * 0.85, r * 0.95, SK)
            k.drawPath(path(("M", cx - r * 0.42, y + r * 0.95), ("Q", cx, y + r * 1.4, cx + r * 0.42, y + r * 0.95), ("L", cx + r * 0.42, y + r * 1.2), ("Q", cx, y + r * 1.55, cx - r * 0.42, y + r * 1.2), ("Z",)), paint(SKD, 0.35))
            son_head(k, cx, y, r, t + i * 0.4, mouth="shout" if ag < 24 else "shut", age=ag, look=(0, -0.1), rot=[-5, 4, 0][i], wide=[1.25, 1.1, 0.75][i])
        cutout(c, bust, border=7, shadow=(6, 9))
        for d_ in range(4):
            ph = (t * 0.7 + d_ * 0.31 + i * 0.2) % 1.0
            drip(c, cx + (-1.1 + d_ * 0.72) * r, y - r * 0.6 + ph * 520, 1.5, 1 - ph * 0.5)
        c.restore()
        c.drawRect(q_, paint("#2A2420", stroke=9))
        bubble(c, line, cx, 150, [58, 50, 46][i], span(t, w + 0.1, w + 0.35), tail=(-20, 120))
        headline(c, age, x0 + 130, 985, 50, 1.0, seed=20 + i)
        c.restore()


def s_comeout(c, t, t0):
    """He walks up to her in the shower curtain."""
    living(c, t)
    u = span(t, t0, T(SO, "newspaper") + 0.1)
    mum_seated(c, t, x=1310, y=950, s=1.0)
    x = 90 + 430 * u
    for i in range(7):
        fx = 40 + i * 74
        if fx < x - 20:
            c.drawOval(skia.Rect(fx, 1000 + (i % 2) * 22, fx + 58, 1018 + (i % 2) * 22), paint("#7CC0D8", 0.8))
    son_curtain(c, t, x, 1015, 0.98, walk=u * 3.0, look=(1.0, 0.1))


def s_page(c, t, t0):
    """She turns the page. That's the answer."""
    living(c, t)
    mum_seated(c, t, x=1000, y=1040, s=1.5, sign=False, look=(0, 0.7), lid=0.45, mouth="smirk")
    u = span(t, T(D1, "turns") - 0.1, T(D1, "page") + 0.2)
    if 0 < u < 1:
        cx, cy, hw, hh = 1037, 1040 - 345 * 1.5, 322, 202
        k_, l_ = math.cos(u * math.pi), 70 * math.sin(u * math.pi)
        p = path(("M", cx, cy - hh * 0.9), ("Q", cx + hw * k_ * 0.5, cy - hh - l_ * 1.4, cx + hw * k_, cy - hh - l_), ("L", cx + hw * k_, cy + hh * 0.9 - l_), ("Q", cx + hw * k_ * 0.5, cy + hh * 0.9 - l_ * 1.4, cx, cy + hh), ("Z",))
        cutout(c, lambda k: k.drawPath(p, paint("#FBF7EC")), border=3)


def s_demand(c, t, t0):
    living(c, t)
    p = T(W1, "salary")
    mum_seated(c, t, x=960, y=1010, s=1.2, lower=ease(span(t, p - 0.4, p)), look=(-0.2, 0), mouth="talk" if p - 0.1 < t < p + 0.5 else "smirk", sign_text="ON STRIKE" if t < p - 0.05 else "₹ SALARY?")
    headline(c, "WEEK 1: HER DEMAND", 420, 160, 54, span(t, t0 + 0.2, t0 + 0.8), seed=15)


def s_cookersong(c, t, t0):
    room(c, t, wall="#E8D3A6", floor="#8B6B3A")
    cooker(c, 900, 960, 1.45, t, steam=1.0)
    for i in range(3):
        type_text(c, "sssSSS", 1420 + i * 60, 300 + i * 120, 60 + i * 18, span(t, t0 + i * 0.25, t0 + 0.3 + i * 0.25), color=RED_INK)


def s_strike(c, t, t0):
    """She lowers the paper just enough, says it, and goes back to reading."""
    tf, ts = T(SO, "find"), T(SO, "strike")
    low = ease(span(t, tf - 0.25, tf + 0.1))
    living(c, t)
    talk = (tf < t < T(SO, "yourself") + 0.35) or (T(SO, "im") < t < ts + 0.4)
    son_curtain(c, t, 330, 1025, 1.02, mouth="shock" if t > ts else "shut", look=(1.0, 0.15), arm=ease(span(t, ts + 0.05, ts + 0.35)))
    mum_seated(c, t, x=1370, y=985, s=1.24, lower=low, look=(-1.0 * low, 0.1), lid=0.3, brow=0.06 * low, mouth="talk" if talk else ("smirk" if t > ts + 0.4 else "flat"), sign=False)
    q = back_out(span(t, ts - 0.12, ts + 0.2))
    if t < T(SO, "im") - 0.1:
        bubble(c, "FIND IT YOURSELF.", 930, 170, 68, span(t, tf - 0.1, tf + 0.2), tail=(300, 130))
    if q > 0:
        dx, dy, _ = jit("sg", t, 2)
        c.save(); c.translate(985 + dx, 330 + dy + (1 - q) * 700); c.rotate(-6 * q)
        cutout(c, lambda k: board(k, 0, 0, 1.25), border=6, shadow=(7, 11)); c.restore()


def boardover(when=0.0, x=1500, y=300, s=0.9):
    def f(c, t, t0):
        q = seen(t, max(when, t0))
        if q > 0:
            dx, dy, a = jit("bo", t, 2.0)
            c.save(); c.translate(x + dx, y + dy + (1 - q) * 500); c.rotate(4)
            cutout(c, lambda k: board(k, 0, 0, s), border=6, shadow=(6, 10)); c.restore()
    return f


# ---------------------------------------------------------------- THE PHONE CALLS
def packover(when, x=560, y=590, s=1.15):
    def f(c, t, t0):
        q = seen(t, when)
        if q > 0:
            packet(c, x, y + (1 - q) * 700, s, t)
    return f


def msgs(items):
    def f(c, t, t0):
        for i, (txt, when, x, y) in enumerate(items):
            bubble(c, txt, x, y, 50, span(t, when - 0.1, when + 0.25), tail=(-60, 90) if i % 2 == 0 else (60, 90), color=["#DCF3D0", "#FDFCF7"][i % 2])
    return f


def s_india(c, t, t0):
    """The complete India map filling with mothers who have sat down."""
    collage_bg(c, t)
    P = india_map(c, 960, 560, 28)
    cities = [(77.2, 28.6), (72.9, 19.1), (88.3, 22.6), (80.2, 13.1), (77.6, 12.9), (75.8, 26.9), (80.9, 26.8), (85.1, 25.6),
              (78.5, 17.4), (72.6, 23.0), (91.7, 26.1), (74.9, 31.6), (79.1, 21.1), (85.8, 20.3), (76.3, 10.0), (77.4, 23.3)]
    a = T(PH, "every")
    for i, (lo, la) in enumerate(cities):
        q = back_out(span(t, a + i * 0.09, a + i * 0.09 + 0.25))
        if q > 0:
            x, y = P(lo, la)
            c.save(); c.translate(x, y + 26); c.scale(q, q)
            mother_sofa(c, 0, 0, 0.155, t, key=f"in{i}", sign=False)
            c.restore()
    headline(c, "EVERY MOTHER IN INDIA", 350, 300, 42, span(t, a, a + 0.6), seed=12, rot=-4)
    stamp(c, 1560, 850, "STOPPED", span(t, T(PH, "stopped") - 0.1, T(PH, "stopped") + 0.15), color="coral", rot=-10)
    headline(c, "SAME MORNING", 1540, 260, 56, span(t, T(PH, "morning") - 0.4, T(PH, "morning") + 0.1), seed=14, rot=4)


def s_sameidea(c, t, t0):
    collage_bg(c, t)
    a = T(PH, "thirty")
    for i in range(60):
        cx, cy = 150 + (i % 12) * 148, 330 + (i // 12) * 160
        q = back_out(span(t, a - 0.3 + (i % 17) * 0.05, a + (i % 17) * 0.05))
        if q > 0:
            dx, dy, _ = jit(f"h{i}", t, 1.0)
            c.save(); c.translate(cx + dx, cy + dy); c.scale(q, q)
            cutout(c, lambda k, i=i: (house(k, 0, 0, 1.0, lit=True, col=["#D9A066", "#C98B6B", "#B7A98A"][i % 3]),
                                      k.drawRRect(rr(34, -112, 66, -58, 7), paint("#22222A")), k.drawRRect(rr(38, -106, 62, -66, 4), paint("#7EE0C0"))), border=4, shadow=(3, 5))
            c.restore()
    headline(c, "30 CRORE+ HOMES · SAME IDEA", W / 2, 140, 64, span(t, a, a + 0.7), seed=17)


def s_shelf(c, t, t0, word_t=None):
    """A shop shelf: the sausage packets go one by one, then SOLD OUT."""
    te = word_t or T(PH, "sausages")
    collage_bg(c, t)
    for r in range(3):
        y = 400 + r * 230
        cutout(c, lambda k, y=y: k.drawRect(skia.Rect(260, y, 1660, y + 28), paint("#8B6B3A")), border=4)
    n = 18
    gone = int(span(t, t0 + 0.3, te + 0.1) * n)
    for i in range(n):
        if i < gone:
            continue
        x, y = 380 + (i % 6) * 232, 400 + (i // 6) * 230 - 62
        dx, dy, _ = jit(f"sp{i}", t, 1.5)
        cutout(c, lambda k, x=x + dx, y=y + dy: (k.drawRRect(rr(x - 100, y - 58, x + 100, y + 58, 10), paint("#F4EFE3")),
                                                 sausage(k, x, y - 20, 0.85), sausage(k, x, y + 22, 0.85)), border=4, shadow=(4, 6))
    headline(c, "SAUSAGES", W / 2, 170, 76, 1.0, seed=19)
    stamp(c, W / 2, 520, "SOLD OUT", span(t, te - 0.05, te + 0.2), color="coral", rot=-12)


def later(c, t, t0):
    q = seen(t, t0)
    envelope(c, 960, 560 + (1 - q) * 500, 1.35, t)
    stamp(c, 900, 480, "LATER", span(t, T(PH, "sausages", 2) - 0.1, T(PH, "sausages", 2) + 0.15), color="teal", rot=-6)


# ---------------------------------------------------------------- DAY ONE
def s_whistles(c, t, t0):
    """MEME 1: the dramatic triple zoom. Dad. Cooker. KR."""
    a = T(D1, "whistles") + 0.35
    e = T(D1, "she") - 0.1
    k3 = max(0.3, (e - a) / 3)
    if t < a:
        room(c, t, wall="#BFD3C6", floor="#8B6B3A")
        cooker(c, 640, 900, 1.2, t, steam=0.5)
        dad(c, 1430, 1070, 1.05, t, arms=("up", "down"), look=(0.9, -0.1), mouth="shout")
        bubble(c, "HOW MANY WHISTLES?!", 700, 190, 74, span(t, T(D1, "how") - 0.1, T(D1, "how") + 0.25), tail=(330, 150))
        return
    n = min(2, int((t - a) / k3)); u = clamp((t - a - n * k3) / k3)
    c.drawRect(skia.Rect(0, 0, W, H), paint(["#7A2E1C", "#22222A", "#3D5A80"][n]))
    for i in range(28):   # speed lines
        an = i / 28 * 2 * math.pi
        p = skia.Path(); p.moveTo(960 + 520 * math.cos(an), 540 + 420 * math.sin(an))
        p.lineTo(960 + 1400 * math.cos(an - 0.05), 540 + 1400 * math.sin(an - 0.05)); p.lineTo(960 + 1400 * math.cos(an + 0.05), 540 + 1400 * math.sin(an + 0.05)); p.close()
        c.drawPath(p, paint("#F4EFE3", 0.22))
    z = 1.0 + 0.35 * ease_out(min(1, u * 2.2))
    c.save(); c.translate(960, 560); c.scale(z, z)
    if n == 0:
        cutout(c, lambda k: (k.drawPath(path(("M", -520, 620), ("C", -480, 380, -200, 340, 0, 330), ("C", 200, 340, 480, 380, 520, 620), ("Z",)), paint("#5C86A8")), limb(k, ((0, 180), (0, 260), (0, 350)), 210, 230, SKD), son_head(k, 0, -20, 270, t, mouth="shock", look=(0, 0), foamy=False, dad=True, age=50, wide=1.35)), border=8)
    elif n == 1:
        cooker(c, -60, 330, 1.5, t, steam=1.0)
    else:
        kr_cutout(c, lambda k: draw_kr(k, 0, 470, 1.6, "shocked", t))
    c.restore()
    headline(c, ["HOW.", "MANY.", "WHISTLES."][n], W / 2, 960, 110, 1.0, seed=6, rot=0, ink=RED_INK)


def s_rotis(c, t, t0):
    """MEME 2: expectation vs reality."""
    collage_bg(c, t)
    ta = T(D1, "australia")
    cutout(c, lambda k: k.drawRect(skia.Rect(90, 190, 920, 960), paint("#81B29A")), border=10)
    cutout(c, lambda k: k.drawRect(skia.Rect(1000, 190, 1830, 960), paint("#E07A5F")), border=10)
    headline(c, "EXPECTATION", 505, 150, 62, 1.0, seed=3, rot=-2)
    headline(c, "REALITY", 1415, 150, 62, span(t, T(D1, "other") - 0.2, T(D1, "other") + 0.2), seed=4, rot=2)
    roti(c, 505, 580, 270, t)
    q = back_out(span(t, ta - 0.25, ta + 0.15))
    if q > 0:
        c.save(); c.translate(1415, 580); c.scale(q, q); c.translate(-1415, -580)
        roti(c, 1415, 580, 300, t, shape="aus", key="rau"); c.restore()
        if t > ta + 0.45:
            sx, sy = 1415 + (151.2 - 134) / 20.5 * 300, 580 - (-33.9 + 26.5) / 20.5 * 300 * 1.12
            pin(c, sx, sy)
            tag_s(c, "SYDNEY", sx - 30, sy + 90, 34)


def tag_s(c, s, x, y, size):
    torn_strip(c, x, y, text_w(s, type_font(s, size)) + 50, size * 1.8, seed=8, color=PAPER, rot=-3)
    type_text(c, s, x, y, size, 1.0, color=RED_INK)


def s_housework(c, t, t0):
    """Ten women, eight with a broom. Ten men, not quite three."""
    collage_bg(c, t)
    te, tq = T(D1, "eight"), T(D1, "roughly")
    tm = T(D1, "men")
    for row, (n, when, fem, y) in enumerate([(8, te, True, 520), (2.7, tq, False, 930)]):
        if row == 1 and t < tm - 0.4:
            break
        for i in range(10):
            x = 560 + i * 130
            on = i < n and t > when - 0.2 + i * 0.05
            part = n - int(n) if (i == int(n) and n != int(n)) else 1
            person(c, x, y, 1.0, t, key=f"hw{row}{i}", i=i, female=fem, bindi=fem, mono=None if (on and part == 1) else "#A79C8A")
            if on and part < 1:                     # the third man is only partly filled in: 2.7 of 10
                c.save(); c.clipRect(skia.Rect(x - 80, y - 400, x - 46 + 92 * part, y + 20)); person(c, x, y, 1.0, t, key=f"hw{row}{i}", i=i, female=fem, bindi=fem); c.restore()
            if on and part == 1:
                c.drawLine(x + 48, y - 230, x + 60, y - 20, paint("#8B6B3A", stroke=9))
                cutout(c, lambda k, x=x, y=y: k.drawRect(skia.Rect(x + 34, y - 50, x + 86, y), paint("#E8B13A")), border=3, shadow=(2, 3))
    index_card(c, 260, 330, 400, 250, rot=-4, seed=61)
    type_text(c, "WOMEN + GIRLS", 260, 250, 36, 1.0); type_text(c, "8 IN 10", 260, 350, 92, span(t, te - 0.1, te + 0.3), color=RED_INK)
    if t > tm - 0.4:
        index_card(c, 260, 760, 400, 250, rot=3, seed=62)
        type_text(c, "MEN + BOYS", 260, 690, 36, 1.0); type_text(c, "1 IN 4", 260, 790, 92, span(t, tq - 0.1, tq + 0.3), color=RED_INK)
    headline(c, "WHO DID ANY HOUSEWORK THAT DAY", 1130, 85, 48, span(t, t0, t0 + 0.6), seed=63)
    src("Time Use Survey 2024 · age 6+", t0 + 0.5, x=1600, y=H - 50)(c, t, t0)


# ---------------------------------------------------------------- FIRST NIGHT
def s_burnt(c, t, t0):
    room(c, t, wall="#B9A88A", floor="#5A4632")
    cooker(c, 960, 900, 1.6, t, steam=1.0, burnt=1.0)
    tag("8:00 PM", x=300, y=150, when=t0)(c, t, t0)
    stamp(c, 1420, 420, "BURNT", span(t, T(N1, "burnt") - 0.1, T(N1, "burnt") + 0.15), color="coral", rot=-10)


def s_sixty(c, t, t0):
    """Sixty homes. One light stays on."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("#1F2430"))
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, H)), "#0E1118", 0.35, step=30)
    to, tk = T(N1, "one"), T(N1, "sixty")
    off = span(t, to - 1.3, to - 0.1)
    for i in range(60):
        x, y = 330 + (i % 12) * 115, 365 + (i // 12) * 130
        lucky = i == 31
        lit = lucky or rng(i, 9) > off * 1.02
        dx, dy, _ = jit(f"sx{i}", t, 1.0)
        cutout(c, lambda k, x=x + dx, y=y + dy: house(k, x, y, 0.92, lit=lit, col="#D9A066" if lit else "#6F675C"), border=3, shadow=(2, 4),
               border_color=PAPER if lit else "#4A4A55")
    if t > to - 0.1:
        x, y = 330 + (31 % 12) * 115, 365 + (31 // 12) * 130
        marker_circle(c, x, y - 45, 84, 84, span(t, to - 0.1, to + 0.5), color="#FFD54A")
    headline(c, "60 FAMILIES ORDER DINNER", W / 2, 130, 58, span(t, tk - 0.4, tk + 0.3), seed=27)
    headline(c, "1 GETS IT", W / 2, 1000, 60, span(t, to, to + 0.4), seed=28, rot=2, ink=RED_INK)
    if t > tk:
        type_text(c, "50 lakh orders ÷ 30 crore homes (estimate)", W / 2, 232, 36, 1.0, color="#F4EFE3")


# ---------------------------------------------------------------- DAY THREE
def s_secondjob(c, t, t0):
    collage_bg(c, t)
    items = [("6 AM", "HOME", 480, "#E07A1F"), ("9 AM", "WORK", 1000, "#3D5A80"), ("7 PM", "HOME AGAIN", 1500, "#E07A1F")]
    tw_ = T(D3, "work")
    for i, (h, l, x, col_) in enumerate(items):
        when = t0 + 0.2 + i * max(0.35, (tw_ - t0 - 0.3) / 3)
        if t > when - 0.2:
            person(c, x, 880, 1.7, t, key=f"sj{i}", i=i + 1, female=True, bindi=True, cloth=SARI)
            if i == 1:
                cutout(c, lambda k: (k.drawRRect(rr(x + 80, 700, x + 220, 810, 12), paint("#6B3F1D")), k.drawArc(skia.Rect(x + 120, 665, x + 180, 735), 180, 180, False, paint("#6B3F1D", stroke=9))), border=4)
            headline(c, h, x, 170, 50, span(t, when, when + 0.3), seed=30 + i)
            headline(c, l, x, 965, 50, span(t, when, when + 0.3), seed=33 + i)
    red_string(c, [(590, 170), (890, 170)], span(t, t0 + 0.8, t0 + 1.4)); red_string(c, [(1110, 170), (1390, 170)], span(t, tw_ - 0.4, tw_ + 0.2))
    if t > tw_ - 0.1:
        headline(c, "STOPPED TOO", 1000, 600, 74, span(t, tw_, tw_ + 0.3), seed=39, rot=-5, ink=RED_INK)


def s_doors(c, t, t0):
    """One sir, four classes: he runs from door to door, and somebody leans out of every one of them."""
    room(c, t, wall="#C9D6B8", floor="#A97F4F")
    u = (t - t0) * 0.62
    tri = 1 - abs((u % 2.0) - 1.0); x = 220 + tri * 1480; d = -1 if (u % 2) < 1 else 1
    for i in range(4):
        dx_ = 300 + i * 440
        cutout(c, lambda k, x=dx_: (k.drawRect(skia.Rect(x - 130, 370, x + 130, 860), paint("#2F5759")), k.drawRect(skia.Rect(x - 112, 390, x + 112, 860), paint("#17302F"))), border=5)
        if abs(dx_ - x) > 230:                     # sir's elsewhere: the class is out of control
            c.save(); c.clipRect(skia.Rect(dx_ - 112, 390, dx_ + 112, 860))
            kid(c, dx_ + 10, 900, 0.9, t, f"dk{i}", cloth="#F4EFE3", girl=i % 2 == 1, look=(0.8 if x > dx_ else -0.8, 0), hop=abs(math.sin(t * 7 + i)) * 46); c.restore()
        cutout(c, lambda k, x=dx_: k.drawRect(skia.Rect(x - 120, 268, x + 120, 344), paint("#F4EFE3")), border=4)
        type_text(c, f"CLASS {i + 5}", dx_, 306, 44, 1.0, color=RED_INK)
    dad(c, x, 1030 - abs(math.sin(t * 11)) * 26, 0.8, t, key="sir", arms=("up", "ask") if d < 0 else ("ask", "up"), look=(-0.9 * d, 0), mouth="shout", apron=False, shirt="#F4EFE3", check=False, glasses=True, trousers="#5A5148", tie="#8E2A20")
    for i in range(3):
        c.drawLine(x + d * (150 + i * 40), 700 + i * 60, x + d * (250 + i * 40), 700 + i * 60, paint(INK, 0.5, stroke=8))
    headline(c, "ONE SIR. FOUR CLASSES.", W / 2, 130, 66, span(t, T(D3, "one") - 0.2, T(D3, "one") + 0.4), seed=41)


def s_cooks(c, t, t0):
    """The empty pot and the ten people who'd normally fill it."""
    collage_bg(c, t)
    tn = T(D3, "nine")
    for i in range(10):
        x = 210 + i * 167
        person(c, x, 800, 1.1, t, key=f"ck{i}", i=i, female=i < 9, bindi=i < 9, cloth=[SARI, "#2E8B57", "#6C3483", "#E07A1F"][i % 4] if i < 9 else None,
               mono=None if i == 9 or t < tn + i * 0.05 else "#8C8478")
    def pot(k):
        k.drawOval(skia.Rect(660, 800, 1260, 900), paint("#2A2A33")); k.drawRRect(rr(660, 850, 1260, 1050, 60), paint(STEEL))
    cutout(c, pot, border=6); type_text(c, "EMPTY", 960, 960, 70, 1.0, color=RED_INK)
    headline(c, "WHO COOKS THE SCHOOL MEAL", W / 2, 130, 56, span(t, t0, t0 + 0.5), seed=44)
    stamp(c, W / 2, 290, "9 IN 10: WOMEN", span(t, T(D3, "women", 2) - 0.1, T(D3, "women", 2) + 0.15), color="coral", rot=-5)
    src("Press estimates, 2024-26", t0 + 0.4)(c, t, t0)


# ---------------------------------------------------------------- ICELAND
def iceland_over(c, t, t0):
    outline_map(c, "ISL", 1330, 590, 82, "#7FB3C8", t, "isl")
    ring = OUT["ISL"][0]
    lo0 = sum(p[0] for p in ring) / len(ring); la0 = sum(p[1] for p in ring) / len(ring)
    x, y = 1330 + (-21.9 - lo0) * 82, 590 - (64.13 - la0) * 82 / math.cos(math.radians(la0))
    pin(c, x, y); tag_s(c, "REYKJAVIK", x + 60, y + 75, 32)
    headline(c, "ICELAND", 420, 170, 84, span(t, T(IC, "iceland") - 0.2, T(IC, "iceland") + 0.2), seed=50)
    tag("24 OCT 1975", x=440, y=400, when=T(IC, "october"))(c, t, t0)


def s_nine(c, t, t0):
    """Nine of ten women put it down and walk."""
    collage_bg(c, t)
    ts = T(IC, "stopped")
    for i in range(10):
        stay = i == 6
        g = ease(span(t, ts + i * 0.05, ts + 0.9 + i * 0.05)) if not stay else 0
        x = 210 + i * 167
        person(c, x, 710, 1.15, t, key=f"nn{i}", i=i, female=True, skin=["#F1CDB2", "#EBC0A0", "#F4D6BF"][i % 3], hair_c=["#C99A55", "#7A4A28", "#A5522E", "#E0BE7C"][i % 4], mono=None if not g > 0.5 else "#A79C8A")
        if g > 0.3:
            type_text(c, "OFF", x, 245, 46, 1.0, color=RED_INK)
    for i, (lab, w) in enumerate([("THE OFFICE", "office"), ("THE COOKING", "cooking"), ("THE KIDS", "kids")]):
        p = span(t, T(IC, w) - 0.1, T(IC, w) + 0.25)
        if p > 0:
            index_card(c, 460 + i * 500, 900, 420, 180, rot=[-4, 2, 5][i], seed=70 + i)
            type_text(c, lab, 460 + i * 500, 910, 46, p)
            marker_line(c, [(300 + i * 500, 920), (620 + i * 500, 900)], span(t, T(IC, w) + 0.2, T(IC, w) + 0.5))
    headline(c, "ABOUT 9 IN 10 WOMEN", W / 2, 100, 60, span(t, T(IC, "nine") - 0.2, T(IC, "nine") + 0.4), seed=52)


def s_dayoff(c, t, t0):
    collage_bg(c, t)
    tf, td = T(IC, "fired"), T(IC, "day", 2)
    dx, dy, _ = jit("do", t, 2)
    cutout(c, lambda k: (k.drawRect(skia.Rect(430 + dx, 260 + dy, 1490 + dx, 620 + dy), paint("#F7F3EA")), k.drawRect(skia.Rect(950 + dx, 620 + dy, 980 + dx, 1000 + dy), paint("#8B6B3A"))), border=8)
    p = span(t, td - 0.1, td + 0.25)
    if p <= 0:
        type_text(c, "STRIKE", 960, 440, 220, 1.0, color=RED_INK)
        stamp(c, 1420, 760, "YOU'RE FIRED", span(t, tf - 0.1, tf + 0.15), color="coral", rot=-10)
        marker_line(c, [(520, 470), (1400, 410)], span(t, T(IC, "so") - 0.1, T(IC, "so") + 0.4), width=26)
    else:
        type_text(c, "DAY OFF", 960, 440, 220, 1.0, color="#1D6F5C")
        stamp(c, 1440, 760, "ALLOWED", p, color="teal", rot=-8)


def s_after(c, t, t0):
    ty, te = T(IC, "year"), T(IC, "eighty")
    for x, big, l1, l2, when, r in [(560, "1976", "Equality law", "passed", ty, -3), (1360, "1980", "First country to elect", "a woman as president", te, 3)]:
        q = seen(t, when)
        if q > 0:
            c.save(); c.translate(x, 540 + (1 - q) * 500)
            index_card(c, 0, 0, 660, 480, rot=r, seed=int(x)); type_text(c, big, 0, -40, 170, 1.0, color=RED_INK)
            type_text(c, l1, 0, 95, 46, 1.0); type_text(c, l2, 0, 160, 46, 1.0); c.restore()
    red_string(c, [(800, 300), (1130, 300)], span(t, te - 0.6, te))
    headline(c, "AFTER ONE DAY OFF", W / 2, 130, 58, span(t, t0, t0 + 0.5), seed=55)


# ---------------------------------------------------------------- WEEK ONE: THE JOB ADVERT
ROWS = [("HOURS", "Every day of the year", "every"), ("NIGHTS", "A lot of them", "nights"), ("WEEKLY OFF", "None", "sunday"), ("SICK LEAVE", "None", "sick")]


def s_advert(c, t, t0, full=False):
    """MEME 3: the job advert nobody clicks."""
    collage_bg(c, t)
    dx, dy, _ = jit("ad", t, 1.5)
    c.save(); c.translate(dx, dy)
    cutout(c, lambda k: (k.drawRRect(rr(400, 70, 1520, 1010, 26), paint("#FFFFFF")), k.drawRect(skia.Rect(400, 70, 1520, 190), paint("#2F5D8A"))), border=8, shadow=(8, 12))
    type_text(c, "WE'RE HIRING: MOTHER", 960, 130, 62, 1.0, color="#FFFFFF")
    for i, (a, b, w) in enumerate(ROWS):
        when = T(W1, w) - 0.1
        p = 1.0 if full else span(t, when, when + 0.45)
        y = 270 + i * 105
        type_text(c, a, 470, y, 40, 1.0 if p > 0 else 0, color="#6F675C", align="left")
        type_text(c, b, 860, y, 46, p, align="left", color=INK)
        c.drawLine(460, y + 50, 1460, y + 50, paint(INK, 0.15, stroke=3))
    if full:
        tz = T(W1, "zero")
        type_text(c, "SALARY", 470, 715, 48, 1.0, color="#6F675C", align="left")
        type_text(c, "₹0", 860, 715, 130, span(t, tz - 0.1, tz + 0.15), color=RED_INK, align="left")
        marker_circle(c, 930, 715, 150, 85, span(t, tz + 0.15, tz + 0.6))
        if t > tz + 0.5:
            c.drawRRect(rr(460, 850, 860, 950, 50), paint("#81B29A")); type_text(c, "APPLY NOW", 660, 900, 44, 1.0, color="#FFFFFF")
            type_text(c, "0 people clicked Apply", 910, 900, 40, span(t, tz + 0.6, tz + 1.0), align="left", color="#6F675C")
    c.restore()
    if full:
        kr("shocked" if t > T(W1, "zero") else "curious", x=1720, y=1030, s=0.62)(c, t, t0)


def s_rose(c, t, t0):
    collage_bg(c, t)
    cutout(c, lambda k: (k.drawRRect(rr(660, 60, 1260, 1130, 60), paint("#22222A")), k.drawRRect(rr(690, 100, 1230, 1130, 40), paint("#E9E1D0"))), border=8)
    q = back_out(span(t, T(W1, "rose") - 0.15, T(W1, "rose") + 0.2))
    if q > 0:
        c.save(); c.translate(960, 520); c.scale(q, q)
        c.drawRRect(rr(-230, -300, 230, 300, 24), paint("#DCF3D0"))
        c.drawLine(0, 40, 0, 200, paint("#2E8B57", stroke=14))
        for i in range(9):
            a = i * 0.7; r = 70 - i * 6
            c.drawCircle(r * 0.6 * math.cos(a), -50 + r * 0.6 * math.sin(a), 46 - i * 3, paint(["#C0392B", "#A33B2B", "#D64545"][i % 3]))
        type_text(c, "HAPPY MOTHER'S DAY", 0, 240, 36, 1.0, color=RED_INK)
        type_text(c, "Forwarded many times", 0, -265, 26, 1.0, color="#6F675C"); c.restore()
    headline(c, "ANNUAL BONUS", 330, 300, 60, span(t, t0 + 0.2, t0 + 0.7), seed=58, rot=-5)
    headline(c, "1 ROSE", 1590, 640, 70, span(t, T(W1, "rose") + 0.2, T(W1, "rose") + 0.5), seed=59, rot=5, ink=RED_INK)


# ---------------------------------------------------------------- THE TWIST
def s_court(c, t, t0):
    collage_bg(c, t)
    sc_india(c, 540, 860, 1.05, t)
    q = seen(t, T(TW, "june"))
    if q > 0:
        index_card(c, 1420, 480 + (1 - q) * 400, 760, 400, rot=2, seed=31)
        type_text(c, "11 JUNE 2026", 1420, 328, 50, q, color=RED_INK)
        type_text(c, "Shishupal v. Surjeet", 1420, 470, 42, q); type_text(c, "2026 LiveLaw (SC) 617", 1420, 540, 34, q)
    for i, (n, x, y, r) in enumerate([("LiveLaw", 1330, 790, -3), ("Business Standard", 1560, 930, 3)]):
        p = span(t, T(TW, "june") + 0.6 + i * 0.3, T(TW, "june") + 0.9 + i * 0.3)
        if p > 0:
            torn_strip(c, x, y, 420, 90, seed=40 + i, color="#EDE4CF", rot=r); type_text(c, n, x, y, 34, p)


def s_haryana(c, t, t0):
    collage_bg(c, t)
    india_map(c, 960, 560, 28, highlight=["Haryana"], hcol="#8E2A20", ha=ease(span(t, T(TW, "haryana") - 0.4, T(TW, "haryana") + 0.2)))
    if t > T(TW, "haryana") - 0.1:
        hx, hy = 960 + (76.3 - 82.5) * 28, 560 - (29.1 - 22) * 28 * 1.08
        red_string(c, [(hx, hy), (520, 300)], span(t, T(TW, "haryana") - 0.1, T(TW, "haryana") + 0.3))
        tag_s(c, "HARYANA", 440, 300, 64)


def s_claim(c, t, t0):
    index_card(c, 960, 500, 1000, 600, rot=-1.5, seed=85)
    type_text(c, "₹30,000 A MONTH", 960, 400, 96, 1.0, color=INK)
    type_text(c, "used to work out:", 960, 520, 42, span(t, t0 + 0.3, t0 + 0.8))
    stamp(c, 960, 680, "ACCIDENT CLAIMS", span(t, T(TW, "accident", 2) - 0.1, T(TW, "accident", 2) + 0.2), color="coral", rot=-6)


def s_bill(c, t, t0):
    """The bill she never sent: a long paper receipt."""
    collage_bg(c, t)
    tn = T(TW, "ninety")
    u = ease(span(t, t0, T(TW, "comes") + 0.2))
    h = 200 + 780 * u
    cutout(c, lambda k: k.drawRect(skia.Rect(620, 40, 1300, 40 + h), paint("#FDFCF7")), border=5, shadow=(8, 12))
    rows = [("MOTHER", None), ("per month", "₹30,000"), ("months", "x 12"), ("years", "x 25")]
    for i, (a, b) in enumerate(rows):
        y = 130 + i * 130
        if 40 + h > y + 50:
            if b is None:
                type_text(c, "BILL", 960, y, 80, 1.0, color=RED_INK)
            else:
                type_text(c, a, 680, y, 46, 1.0, align="left"); type_text(c, b, 1240, y, 54, 1.0, align="right")
    if t > tn - 0.2:
        c.drawLine(670, 640, 1250, 640, paint(INK, stroke=6))
        type_text(c, "₹90 LAKH", 960, 760, 128, span(t, tn - 0.1, tn + 0.35), color=RED_INK)
        type_text(c, "never sent", 960, 890, 44, span(t, tn + 0.7, tn + 1.1), color="#6F675C")


# ---------------------------------------------------------------- THE LAST MORNING
def s_spoon(c, t, t0, hand=False):
    room(c, t, wall="#E8D3A6", floor="#8B6B3A")
    cutout(c, lambda k: k.drawRect(skia.Rect(560, 780, 1360, 1080), paint("#A97F4F")), border=6)
    cooker(c, 900, 790, 0.95, t, steam=0.6)
    dad(c, 330, 1050, 1.0, t, arms=("down", "hold"), look=(0.8, 0.1), mouth="shout" if not hand and T(LM, "how") < t < T(LM, "whistles") + 0.3 else "shut")
    mum_stand(c, 1570, 1050, 2.0, t, look=(-0.8, 0.1), arm=span(t, T(LM, "hands") - 0.3, T(LM, "hands")) if hand else 0.0)
    cutout(c, lambda k: (k.drawRect(skia.Rect(400, 600, 540, 780), paint("#FDFCF7")), k.drawRect(skia.Rect(400, 600, 540, 630), paint(RED_INK))), border=4)
    for i in range(4):
        c.drawLine(418, 660 + i * 28, 418 + 105 * span(t, t0 + i * 0.4, t0 + 0.4 + i * 0.4), 660 + i * 28, paint(INK, 0.6, stroke=5))
    if hand:
        u = ease(span(t, T(LM, "hands") - 0.1, T(LM, "spoon") + 0.3))
        sx, sy = 1440 - 820 * u, 520 - 160 * math.sin(u * math.pi)
        cutout(c, lambda k: (k.drawOval(skia.Rect(sx - 48, sy - 60, sx + 48, sy + 50), paint(STEEL)), k.drawLine(sx, sy + 40, sx + 30, sy + 270, paint(STEEL, stroke=22))), border=5)
        headline(c, "YOUR TURN", W / 2, 190, 70, span(t, T(LM, "spoon") - 0.1, T(LM, "spoon") + 0.3), seed=91)
    else:
        if t < T(LM, "three") - 0.15:
            bubble(c, "HOW MANY WHISTLES?", 700, 150, 58, span(t, T(LM, "how") - 0.1, T(LM, "how") + 0.25), tail=(-240, 170))
        bubble(c, "THREE.", 1200, 170, 90, span(t, T(LM, "three") - 0.1, T(LM, "three") + 0.25), tail=(260, 130), ink=RED_INK)


def s_lid(c, t, t0):
    """The cooker: dal in, lid comes down and locks."""
    room(c, t, wall="#BFD3C6", floor="#8B6B3A")
    u = ease(span(t, t0 + 0.1, T(D1, "lid") + 0.15))
    c.save(); c.clipRect(skia.Rect(0, 900 - 1.5 * 232, W, H)); cooker(c, 900, 900, 1.5, t); c.restore()
    c.drawOval(skia.Rect(900 - 300, 900 - 1.5 * 250, 900 + 300, 900 - 1.5 * 215), paint("#E8A92E", 1 - u * 0.99))
    c.save(); c.translate(0, -(1 - u) * 230); c.rotate(-8 * (1 - u), 900, 500); c.clipRect(skia.Rect(0, 0, W, 900 - 1.5 * 200)); cooker(c, 900, 900, 1.5, t); c.restore()
    dad(c, 1640, 1050, 1.02, t, key="dadl", arms=("ask", "down"), look=(-0.8, 0.3))


def s_office(c, t, t0):
    """Reykjavik, 1975: fathers at their desks, children everywhere."""
    room(c, t, wall="#B9C8C2", floor="#7A6A55")
    cutout(c, lambda k: (k.drawRect(skia.Rect(1290, 150, 1790, 520), paint("#8FB5C9")), k.drawPath(_hill(1290, 1790, 520), paint("#EDF3F5")), k.drawRect(skia.Rect(1532, 150, 1548, 520), paint("#F4EFE3"))), border=12)
    for i, x in enumerate([420, 1090]):
        tk = T(IC, "children")
        fair(lambda: dad(c, x, 1130, 1.06, t, key=f"of{i}", arms=("down", "down"), look=((0.8 if i == 0 else -0.8) if t > tk - 0.5 else 0, 0.3), mouth="shock" if t > tk - 0.3 else "shut", apron=False, grey=False, check=False, shirt=["#6F7F8C", "#B08D57"][i], tie=["#8E2A20", "#2F5D8A"][i], glasses=i == 1))
        cutout(c, lambda k, x=x: (k.drawRect(skia.Rect(x - 290, 760, x + 290, 815), paint("#8B5A32")), k.drawRect(skia.Rect(x - 270, 815, x + 270, 1000), paint("#6B3F1D")),
                                  k.drawRect(skia.Rect(x + 110, 680, x + 260, 760), paint("#4A4A55")), k.drawRect(skia.Rect(x + 140, 630, x + 230, 690), paint("#FDFCF7"))), border=5)
    tk = T(IC, "children")
    for i, (x, y) in enumerate([(760, 1060), (150, 1060), (1440, 1060), (1690, 1060)]):
        q = back_out(span(t, tk - 0.7 + i * 0.16, tk - 0.4 + i * 0.16))
        if q > 0:
            fair(lambda: kid(c, x, y + (1 - q) * 500, 1.0, t, f"kd{i}", cloth=["#C0392B", "#2E8B57", "#E8B13A", "#6C3483"][i], girl=i % 2 == 0, look=(0.5 - i % 2, 0), hop=abs(math.sin(t * 6 + i)) * 30))
    headline(c, "BRING YOUR KID TO WORK", 760, 92, 54, span(t, tk - 0.2, tk + 0.4), seed=45)


def _hill(x0, x1, y):
    p = skia.Path(); p.moveTo(x0, y); p.lineTo(x0, y - 90); p.lineTo(x0 + 150, y - 230); p.lineTo(x0 + 260, y - 110); p.lineTo(x0 + 380, y - 200); p.lineTo(x1, y - 80); p.lineTo(x1, y); p.close()
    return p


def s_fever(c, t, t0):
    fever_scene(c, t, 1000, 960, 1.15)
    headline(c, "NIGHT NURSE", 360, 150, 66, span(t, T(W1, "sit"), T(W1, "sit") + 0.4), seed=3)
    headline(c, "FINDER OF AADHAAR CARDS", 1330, 1010, 54, span(t, T(W1, "aadhaar") - 0.2, T(W1, "aadhaar") + 0.4), seed=7, rot=2)


def s_doorreveal(c, t, t0):
    """The bathroom door swings, and there it is, on the back of it."""
    room(c, t, wall="#A9CFD6", floor="#6F8E94")
    u = ease(span(t, t0 + 0.2, T(LM, "door") + 0.1))
    cutout(c, lambda k: (k.drawRect(skia.Rect(640, 90, 1290, 1010), paint("#6B3F1D")), k.drawRect(skia.Rect(680, 130, 1250, 1010), paint("#5F98A6"))), border=6)
    wd = 560 * abs(1 - 2 * u) + 20
    x0, x1 = (690, 690 + wd) if u < 0.5 else (690 - wd, 690)
    back = u >= 0.5
    cutout(c, lambda k: k.drawRect(skia.Rect(x0, 130, x1, 1005), paint("#A9743F" if not back else "#C08A52")), border=5)
    if back:
        m, hw = (x0 + x1) / 2, wd * 0.30
        cutout(c, lambda k: (k.drawRect(skia.Rect(m - hw, 290, m + hw, 760), paint("#F7D6E0")), k.drawRect(skia.Rect(m - hw, 640, m + hw, 668), paint("#C0392B")), k.drawRect(skia.Rect(m - hw, 690, m + hw, 706), paint("#C0392B")), k.drawRect(skia.Rect(m - 10, 255, m + 10, 300), paint("#4A4A55"))), border=5)
        marker_circle(c, m, 520, 250, 330, span(t, T(LM, "door") + 0.1, T(LM, "door") + 0.7), width=16)
    headline(c, "THE WHOLE TIME", 1440, 900, 74, span(t, T(LM, "whole") - 0.1, T(LM, "whole") + 0.3), seed=66, rot=3, ink=RED_INK)


def s_backtonews(c, t, t0):
    living(c, t)
    mum_seated(c, t, x=1010, y=1010, s=1.3, sign=False, mouth="smirk")


def towelring(c, t, t0):
    marker_circle(c, 640, 470, 330, 420, span(t, T(LM, "towel") - 0.1, T(LM, "towel") + 0.6), width=16)


def tease_bg(c, t):
    collage_bg(c, t)
    cutout(c, lambda k: k.drawRect(skia.Rect(560, 380, 1360, 900), paint("#FDFCF7")), border=6)
    type_text(c, "SALARY SLIP", 960, 460, 62, 1.0)
    for i in range(4):
        c.drawLine(640, 560 + i * 70, 1280 - i * 90, 560 + i * 70, paint(INK, 0.3, stroke=12))
    stamp(c, 1000, 700, "STOPPED", 1.0, color="coral", rot=-12)


def s_firstday(c, t, t0):
    """Dad proudly holds up the Australia roti."""
    room(c, t, wall="#BFD3C6", floor="#8B6B3A")
    cutout(c, lambda k: k.drawRect(skia.Rect(1130, 760, 1920, 1080), paint("#A97F4F")), border=6)
    cooker(c, 1560, 770, 0.8, t, steam=0.7)
    dad(c, 720, 1120, 1.22, t, key="fd", arms=("ask", "up"), look=(0.8, -0.35), mouth="shut")
    roti(c, 1025, 200, 125, t, shape="aus", key="rfd")
    headline(c, "FIRST DAY ON THE JOB", 1490, 130, 58, span(t, T(D1, "never") - 0.2, T(D1, "never") + 0.4), seed=3)


def goodluck(c, t, t0):
    w = T(PH, "luck")
    q = seen(t, w - 0.3)
    if q > 0:
        torn_strip(c, 1420, 790 + (1 - q) * 400, 560, 190, seed=9, color="#F4EFE3", rot=-6)
        type_text(c, "GOOD LUCK", 1420, 790 + (1 - q) * 400, 82, 1.0, color=RED_INK)


def s_wake(c, t, t0):
    wake_scene(c, t, z=1.0, cx=1000, clock=(-620, -740))
    bubble(c, "GET UP! IT'S|9 O'CLOCK!", 890, 190, 76, span(t, t0 + 0.1, t0 + 0.3), tail=(370, 130), ink=RED_INK)


def s_fair(c, t, t0):
    """Dad says that's fair, and goes to write the job down. He has no idea how long the list is."""
    living(c, t)
    tf, tp = T(W1, "fair"), T(W1, "pen")
    mum_seated(c, t, x=1330, y=1010, s=1.1, lower=1.0 if t > tp else 0.0, look=(-0.9, 0) if t > tp else (-0.1, 0.4), mouth="smirk", sign_text="₹ SALARY?")
    dad(c, 430, 1060, 1.08, t, key="df", arms=("down", "hold") if t > tp - 0.3 else ("ask", "down"), look=(0.8, 0.1) if t < tp else (0.5, 0.8), mouth="shout" if T(W1, "thats") - 0.1 < t < tf + 0.3 else "shut")
    if t > tp - 0.3:
        q = back_out(span(t, tp - 0.3, tp))
        c.save(); c.translate(560, 640); c.scale(q, q); c.rotate(-6)
        cutout(c, lambda k: (k.drawRect(skia.Rect(-85, -115, 85, 115), paint("#FDFCF7")), k.drawRect(skia.Rect(-85, -115, 85, -84), paint(RED_INK))), border=4)
        for i in range(5):
            c.drawLine(-65, -52 + i * 34, -65 + 125 * span(t, tp + 0.2 + i * 0.3, tp + 0.5 + i * 0.3), -52 + i * 34, paint(INK, 0.6, stroke=6))
        c.restore()
    bubble(c, "THAT'S FAIR.", 860, 150, 68, span(t, tf - 0.25, tf) * (1 if t < tp + 0.4 else 0), tail=(-290, 110))
    if t > tp + 0.4:
        headline(c, "HOW HARD CAN IT BE?", 1010, 120, 62, span(t, tp + 0.4, tp + 0.9), seed=73)


def s_calc(c, t, t0):
    """Somebody did the sum: a calculator trying to price a mother."""
    collage_bg(c, t)
    dx, dy, _ = jit("calc", t, 1.5)
    tw, tr = T(W1, "work", 1) if False else t0 + 1.4, T(W1, "reason")
    c.save(); c.translate(960 + dx, 560 + dy); c.rotate(-3)
    cutout(c, lambda k: (k.drawRRect(rr(-330, -480, 330, 480, 46), paint("#34343F")), k.drawRRect(rr(-280, -430, 280, -230, 18), paint("#C9D8B6"))), border=8, shadow=(9, 13))
    n = int((t - t0) * 9)
    for r_ in range(4):
        for q_ in range(4):
            hit = (n * 7 + 3) % 16 == r_ * 4 + q_ and t < tr - 0.3
            c.drawRRect(rr(-280 + q_ * 144, -190 + r_ * 160 + (6 if hit else 0), -280 + q_ * 144 + 126, -60 + r_ * 160 + (6 if hit else 0), 18), paint("#E07A1F" if q_ == 3 else ("#FBF7EC" if not hit else "#E8B13A")))
            type_text(c, "789÷456x123-0.=+"[r_ * 4 + q_], -280 + q_ * 144 + 63, -125 + r_ * 160, 64, 1.0, color="#FFFFFF" if q_ == 3 else INK)
    s = "₹ " + "".join(str((n * (i + 3) + i * 5) % 10) for i in range(5)) if t < tr - 0.3 else "₹ ?????"
    type_text(c, s, 250, -325, 116, 1.0, color=INK, align="right"); c.restore()
    headline(c, "ONE MOTHER", 340, 330, 64, span(t, t0 + 0.2, t0 + 0.7), seed=71, rot=-5)
    headline(c, "SOMEBODY DID THE SUM", 1610, 760, 40, span(t, t0 + 1.0, t0 + 1.6), seed=72, rot=4)


def finds(c, t, t0):
    """Joke answers dropping in around the question."""
    w = T(IC, "find")
    for i, (s, x, y, rt) in enumerate([("THE SCISSORS", 420, 250, -6), ("MY OTHER SOCK", 1500, 220, 5), ("THE CHARGER", 440, 860, 4), ("MY PATIENCE", 1480, 870, -4)]):
        q = seen(t, w - 2.6 + i * 0.7)
        if q > 0:
            torn_strip(c, x, y + (1 - q) * 200, 480, 110, seed=80 + i, color="#EDE4CF", rot=rt); type_text(c, s, x, y + (1 - q) * 200, 50, q, color=RED_INK)


def SHOTS():
    return [
        # HOOK
        (0.0, s_towel, "cut"),
        (at(HK, "youve", -0.2), s_ages, "cut"),
        (at(HK, "today", -0.2), s_noanswer, "cut"),
        (at(SO, "so", -0.2), s_comeout, "cut"),
        (at(SO, "find", -0.2), s_strike, "cut"),
        # THE PHONE CALLS
        (at(PH, "you", -0.2), L("man_sofa", hl("SHE'S JOKING. RIGHT?", T(PH, "joking"), y=140, size=60), start=8.0), "cut"),
        (at(PH, "then", -0.2), L("man_kitchen", packover(T(PH, "reading")), start=0.0, focus=0.7, rate=0.5), "cut"),
        (at(PH, "and", -0.2), L("phone_ring", msgs([("My mum's stopped too!!", T(PH, "friends"), 1180, 230), ("SAME HERE. No breakfast.", T(PH, "cousins"), 1250, 430)]), start=6.0), "cut"),
        (at(PH, "every", -0.2), s_india, "cut"),
        (at(PH, "fine", -0.2), L("app_phone", hl("\"I'LL ORDER SOMETHING\"", T(PH, "order"), y=140, size=58), goodluck, start=9.0), "cut"),
        (at(PH, "thirty", -0.2), s_sameidea, "cut"),
        (at(PH, "and", -0.2, 2), L("rvk_dusk", hl("A COUNTRY REALLY DID THIS", T(PH, "country"), y=140, size=60), start=1.0), "cut"),
        (at(PH, "and", -0.2, 3), s_shelf, "cut"),
        (at(PH, "ill", -0.2, 2), L("sausages_v", later, start=2.0, d=0.35), "cut"),
        # DAY ONE
        (B(D1) - 0.6, card("DAY 1", "Dad's kitchen"), "fade"),
        (at(D1, "your", -0.2), L("pan_smoke", hl("HE CAN HANDLE THIS", T(D1, "handle"), y=140, size=60), start=8.0), "cut"),
        (at(D1, "he", -0.2, 2), L("dal_heap", hl("DAL", T(D1, "dal"), y=140, size=70), start=12.0), "cut"),
        (at(D1, "shuts", -0.4), s_lid, "cut"),
        (at(D1, "how", -0.3), s_whistles, "cut"),
        (at(D1, "she", -0.1), s_page, "cut"),
        (at(D1, "he", -0.2, 3), L("rotis", hl("ROTIS TOO", T(D1, "rotis"), y=140, size=64), start=1.0), "cut"),
        (at(D1, "one", -0.3, 2), s_rotis, "cut"),
        (at(D1, "hes", -0.2), s_firstday, "cut"),
        (at(D1, "on", -0.2), s_housework, "cut"),
        # FIRST NIGHT
        (B(N1) - 0.4, s_burnt, "fade"),
        (at(N1, "everyones", -0.1), L("oil_pour", hl("EVERYONE'S HUNGRY", T(N1, "hungry"), y=140, size=60), start=3.2), "cut"),
        (at(N1, "the", -0.2, 3), L("rider_in", numcard("50 LAKH", "orders a day · two apps · estimate", T(N1, "fifty"), x=1450, y=360, w=760, h=360, big_size=140), start=0.0, rate=0.5), "cut"),
        (at(N1, "but", -0.2), s_sixty, "cut"),
        (at(N1, "youre", -0.2), L("bread_man", hl("TONIGHT'S SPECIAL", T(N1, "youre", 2), y=140, size=62), start=20.0), "cut"),
        # DAY THREE
        (B(D3) - 0.6, card("DAY 3", "Out of the house"), "fade"),
        (at(D3, "because", -0.2), s_secondjob, "cut"),
        (at(D3, "more", -0.2), L("boy_wait", numcard("54.9%", "of school teachers are women", T(D3, "half"), x=560, y=720, w=780, h=360, big_size=150), src("UDISE+ 2025-26", T(D3, "half")), start=5.0), "cut"),
        (at(D3, "so", -0.2), L("class_sir", start=4.0), "cut"),
        (at(D3, "one", -0.2), s_doors, "cut"),
        (at(D3, "and", -0.2, 2), L("kids_run", hl("BEST WEEK EVER", T(D3, "best"), y=140, size=64), start=0.5), "cut"),
        (at(D3, "at", -0.2, 2), L("boy_wait", hl("LUNCH HASN'T COME", T(D3, "lunch"), y=140, size=60), start=11.0), "cut"),
        (at(D3, "about", -0.2), s_cooks, "cut"),
        # ICELAND
        (B(IC) - 0.6, card("1975", "The sausages"), "fade"),
        (at(IC, "this", -0.2), L("reykjavik", iceland_over, start=19.0, d=0.2), "cut"),
        (at(IC, "about", -0.2), s_nine, "cut"),
        (at(IC, "you", -0.2), s_dayoff, "cut"),
        (at(IC, "schools", -0.2), s_office, "cut"),
        (at(IC, "people", -0.2), L("radio", msgs([("...and now the news...", T(IC, "news"), 420, 200), ("PAPA! PAPA!", T(IC, "kids", 2), 1560, 300)]), start=7.0), "cut"),
        (at(IC, "and", -0.2, 2), L("father_work", hl("THAT EVENING...", T(IC, "evening"), y=140, size=58), start=1.0), "cut"),
        (at(IC, "bought", -0.2), L("sausages", hl("THE ONE DINNER THEY KNEW", T(IC, "one"), y=130, size=58), hl("EVERY SHOP: SOLD OUT", T(IC, "make") + 0.2, y=960, size=66, seed=11, rot=2), start=1.0), "cut"),
        (at(IC, "it", -0.2, 4), L("rvk_snow", s_after, start=1.0, d=0.45), "cut"),
        (at(IC, "if", -0.2), L("mother_cook", hl("LEAVE A LIKE FOR HER", T(IC, "like", 2), y=980, size=58), start=9.0), "cut"),
        (at(IC, "and", -0.2, 5), L("towel", ask("WHAT CAN ONLY YOUR MOTHER FIND?", T(IC, "comments") - 0.2), finds, start=0.5, d=0.3), "cut"),
        # WEEK ONE
        (B(W1) - 0.6, card("WEEK 1", "The job"), "fade"),
        (at(W1, "and", -0.2), s_demand, "cut"),
        (at(W1, "your", -0.2), s_fair, "cut"),
        (at(W1, "its", -0.5), s_advert, "cut"),
        (at(W1, "you", -0.2, 3), L("roll_dough", hl("COOK", T(W1, "cook"), y=150, size=74), start=1.0), "cut"),
        (at(W1, "you", -0.1, 4), s_wake, "cut"),
        (at(W1, "you", -0.1, 5), s_fever, "cut"),
        (at(W1, "then", -0.2), lambda c, t, t0: s_advert(c, t, t0, full=True), "cut"),
        (at(W1, "although", -0.2), s_rose, "cut"),
        (at(W1, "so", -0.2), L("thali_sink", numcard("= ₹ ?", "a mother's work", T(W1, "pay"), x=1380, y=560, w=760, h=420, big_size=170), start=3.0), "cut"),
        (at(W1, "well", -0.2), s_calc, "cut"),
        # TWIST
        (B(TW) - 0.4, s_court, "fade"),
        (at(TW, "they", -0.2), L("woman_trad", numcard("₹30,000", "a month, at least", T(TW, "thirty"), x=1420, y=560, w=760, h=380, big_size=140), start=2.0, d=0.15), "cut"),
        (at(TW, "but", -0.2), L("news_seller", hl("NOBODY ASKED FOR A SALARY", T(TW, "nobody"), y=140, size=56), start=2.0, d=0.15), "cut"),
        (at(TW, "a", -0.2, 4), s_haryana, "cut"),
        (at(TW, "and", -0.2), L("chairs", hl("WHAT DID HER FAMILY LOSE?", T(TW, "lost"), y=140, size=54), start=14.0), "cut"),
        (at(TW, "that", -0.2), L("news_seller", s_claim, start=12.0, d=0.4), "cut"),
        (at(TW, "nobody", -0.2, 2), L("mother_cook", start=19.0), "cut"),
        (at(TW, "over", -0.3), s_bill, "cut"),
        (at(TW, "if", -0.2), L("family_hug", start=5.0), "cut"),
        (at(TW, "and", -0.2, 3), L("chairs", start=44.0), "cut"),
        # LAST MORNING
        (B(LM) - 0.6, card("DAY 8", "The spoon"), "fade"),
        (at(LM, "you", -0.1), L("gas", hl("ssssSSSSS", T(LM, "hear"), y=200, size=90), start=0.0, rate=0.6), "cut"),
        (at(LM, "shes", -0.2), L("mother_cook", start=10.0), "cut"),
        (at(LM, "so", -0.2), s_spoon, "cut"),
        (at(LM, "then", -0.2, 2), lambda c, t, t0: s_spoon(c, t, t0, hand=True), "cut"),
        (at(LM, "goes", -0.2), s_backtonews, "cut"),
        (at(LM, "your", -0.3, 2), s_doorreveal, "cut"),
        (at(LM, "so", -0.2, 2), L("delhi_st", ask("HOW LONG WOULD YOUR HOUSE LAST?", T(LM, "how", 2) - 0.2), start=1.0, d=0.35), "cut"),
        (at(LM, "i", -0.2), L("family_eat", hl("SUBSCRIBE FOR THE NEXT WHAT IF", T(LM, "subscribe"), y=970, size=54), start=3.0), "cut"),
        (at(LM, "next", -0.2, 2), tease("NEXT: WHAT IF YOUR SALARY STOPPED?", bg=tease_bg), "cut"),
        (E(LM) + 0.3, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
