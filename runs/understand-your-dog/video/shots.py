"""Shot list for 'What If You Could Understand Your Dog?' (style: atlas + real footage).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E."""
from art import *  # noqa: F401,F403

HK, S7, A8, P1, P5, P8, MC, TW, HM = ("hook", "seven_am", "eight_am", "one_pm", "five_pm", "eight_pm",
                                      "the_machine", "the_twist", "eleven_pm")


# ---------------------------------------------------------------- overlay helpers
def label(s, when, x=W / 2, y=130, size=64, color="cream", until=None):
    def f(c, t, t0):
        p = span(t, when, when + 0.5)
        if until is not None:
            p *= 1 - span(t, until - 0.3, until)
        if p > 0:
            w = text_w(s, font("extrabold", size)) + 90
            r = skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - size * 0.95, x + w / 2, y + size * 0.55), 22, 22)
            c.drawRRect(r, paint("space", 0.62 * p))
            big_text(c, s, x, y, size, p, color)
    return f


def src(s, when=None):
    """Small source strip bottom-left (the proof on screen)."""
    def f(c, t, t0):
        a = when if when is not None else t0
        p = span(t, a + 0.3, a + 0.8)
        if p > 0:
            w = text_w(s, font("bold", 30)) + 60
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(60, 990, 60 + w, 1050), 16, 16), paint("space", 0.75 * p))
            text(c, s, 60 + w / 2, 1030, font("bold", 30), p)
    return f


def kr(expr, x=1700, y=1040, s=0.55, flip=False):
    def f(c, t, t0):
        draw_kr(c, x, y, s, expr, t, flip=flip)
    return f


def dog_bg(c, t):
    explainer_bg(c, t)
    dog(c, 300, 1000, 0.55, look_up=0.6, glow_a=0.5, t=t)


def dusk(c, t):
    lin(c, 0, 0, 0, H, ["deep", "plum", "sunset"], [0.0, 0.62, 1.0])
    c.drawRect(skia.Rect(0, 860, W, H), paint("space", 0.85))


# ---------------------------------------------------------------- HOOK
def cold_overlay(c, t, t0):
    """Frame 0 over a real dog's face: a glowing speech bubble already out, the hook in big type."""
    lin(c, 0, 0, W * 0.55, 0, [("space", 0.75), ("space", 0.0)], rect=skia.Rect(0, 0, W * 0.6, H))
    bubble(c, 560, 300, 640, 190, "WALK. NOW. PLEASE.", 1.0, t=t, tail=(1, 1), size=54)
    big_text(c, "YOUR DOG", 520, 720, 104, 1.0, "cream")
    big_text(c, "JUST SPOKE", 520, 850, 118, 1.0, "gold")


def s_about_you(c, t, t0):
    explainer_bg(c, t)
    tf = T(HK, "first", 2)
    dog(c, 480, 930, 0.85, look_up=0.6, glow_a=0.5, t=t)
    k = span(t, tf, tf + 0.8)
    bubble(c, 1000 + 200 * k, 380, 560, 180, "", 1.0, blur=1.0, t=t, tail=(-1, 1))
    person(c, 1480, 900, 0.75 * ease(span(t, T(HK, "about", 2) - 0.4, T(HK, "about", 2) + 0.3)), color="#3B2C5C")
    big_text(c, "...IT'S ABOUT YOU", 1300, 1010, 70, span(t, T(HK, "about", 2) - 0.2, T(HK, "about", 2) + 0.4), "gold")


# ---------------------------------------------------------------- 7 AM: the bark
def bark_words(c, t, t0):
    for i, (w, x) in enumerate((("STRANGER.", 560), ("DOOR.", 960), ("NOW.", 1300))):
        tw = T(S7, w.strip(".").lower())
        word_card(c, x, 250, w, span(t, tw - 0.1, tw + 0.25), size=70)


def wolf_bar(c, t, t0):
    p = span(t, T(S7, "two") - 0.4, T(S7, "percent") + 0.3)
    if p <= 0:
        return
    x, y, w = 260, 900, 1400
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 30, y - 120, x + w + 30, y + 70), 24, 24), paint("space", 0.7 * p))
    text(c, "ALL THE SOUNDS AN ADULT WOLF MAKES", x + w / 2, y - 60, font("bold", 36), p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y - 20, x + w, y + 30), 20, 20), paint("teal", 0.6 * p))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y - 20, x + w * 0.02 * ease(p) + 18, y + 30), 20, 20), paint("gold", p))
    big_text(c, "≈ 2% BARKS", x + 240, y - 150, 60, p, "gold")


def s_for_us(c, t, t0):
    explainer_bg(c, t)
    dog(c, 520, 930, 0.8, t=t, glow_a=0.3)
    person(c, 1500, 940, 0.9)
    for i in range(4):
        ph = (t * 0.9 + i / 4) % 1
        r = 140 + ph * 700
        pa = skia.Path(); pa.addArc(skia.Rect(760 - r, 470 - r * 0.6, 760 + r, 470 + r * 0.6), -30, 60)
        c.drawPath(pa, paint(ICE, 0.8 * (1 - ph), stroke=8))
    big_text(c, "MEANT FOR US?", W / 2, 150, 72, span(t, T(S7, "meant") - 0.3, T(S7, "meant") + 0.3), "gold")


def s_unheard(c, t, t0):
    explainer_bg(c, t)
    ts = T(S7, "smallest")
    tb = T(S7, "biggest")
    dashed_ring(c, W / 2, 600, 700 * (0.6 + 0.4 * span(t, tb - 0.3, tb + 0.6)), 420, t, span(t, tb - 0.3, tb + 0.3))
    dog(c, W / 2 + 60, 900, 0.8, t=t)
    k = span(t, ts - 0.2, ts + 0.6)
    c.drawCircle(W / 2 + 340, 380, 60 * (1 - 0.8 * k) + 8, paint(ICE, 0.9))
    big_text(c, "THE BARK", W / 2 + 340, 260, 46, span(t, ts - 0.3, ts + 0.2), "cream")
    big_text(c, "THE BIGGEST PART?", W / 2, 140, 72, span(t, tb - 0.2, tb + 0.4), "gold")


# ---------------------------------------------------------------- 8 AM: the tail
def s_study07(c, t, t0):
    explainer_bg(c, t)
    paper(c, 620, 560, 1.15, "Current Biology", "2007 · Italy", color="teal", rot=-3, a=span(t, t0, t0 + 0.5))
    tn = T(A8, "thirty")
    for i in range(30):
        p = span(t, tn - 0.2 + i * 0.03, tn + i * 0.03 + 0.2)
        if p > 0:
            x = 1150 + (i % 6) * 120; y = 330 + (i // 6) * 120
            c.save(); c.translate(x, y); c.scale(0.12 * p, 0.12 * p); c.translate(0, 300)
            dog(c, 0, 0, 1.0, a=1.0); c.restore()
    big_text(c, "30 PET DOGS", 1450, 980, 64, span(t, tn, tn + 0.4), "gold")


def s_tail_dir(c, t, t0):
    explainer_bg(c, t)
    to, tl = T(A8, "owner"), T(A8, "left")
    right = span(t, to - 0.4, to + 0.2) * (1 - span(t, tl - 0.8, tl - 0.4))
    left = span(t, tl - 0.8, tl - 0.2)
    sw = right - left
    dog_top(c, W / 2, 560, 1.1, sw, t=t)
    wag_arc(c, W / 2, 730, 230, 1, right, "gold")
    wag_arc(c, W / 2, 730, 230, -1, left, "coral")
    person(c, 1500, 860, 0.7 * span(t, to - 0.4, to), a=right + 0.2 * left)
    c.save(); c.translate(380, 900); c.scale(1.25, 1.25)
    dog(c, 0, 0, 0.6, a=left, fill="#4A3B2E", flip=True)
    c.restore()
    big_text(c, "RIGHT = OWNER", 1500, 180, 60, right, "gold")
    big_text(c, "LEFT = BIG STRANGE DOG", 420, 180, 56, left, "coral")
    text(c, "(the dog's own right and left)", W / 2, 1040, font("bold", 30), 0.7 * max(right, left))


def s_lunch(c, t, t0):
    explainer_bg(c, t)
    c.drawOval(skia.Rect(1100, 640, 1600, 760), paint("cream", 0.9))
    c.drawOval(skia.Rect(1160, 655, 1540, 745), paint("amber", 0.85))
    dog(c, 640, 930, 0.8, look_up=1.0, glow_a=0.4, t=t)
    big_text(c, "...AND AT LUNCH", W / 2, 160, 70, span(t, t0, t0 + 0.4), "cream")


# ---------------------------------------------------------------- 1 PM: the eyebrows
def s_muscle(c, t, t0):
    explainer_bg(c, t)
    td, tw = T(P1, "dogs"), T(P1, "wolves")
    lift = 0.5 + 0.5 * math.sin(t * 2.4)
    m = span(t, td + 0.6, td + 1.4)
    dog(c, 380, 1450, 1.9, brow=lift * span(t, td, td + 0.8), muscle=m, glow_a=0.3, t=t)
    a = span(t, tw - 0.4, tw + 0.3)
    if a > 0:
        dog(c, 1280, 1450, 1.9, a=a, fill="#8C8C94", brow_col="#6A6A72", patch="#C9CBD2")
        dashed_ring(c, 1280 + 1.9 * 120 - 8, 1450 - 1.9 * 518, 60, 46, t, a=a, color="coral")
        big_text(c, "WOLVES: BARELY", 1450, 130, 56, a, "coral")
    big_text(c, "THE PUPPY-EYES MUSCLE", 520, 130, 56, span(t, td + 0.4, td + 1.0), "gold")
    src("Kaminski et al., PNAS 2019", td)(c, t, t0)


def s_together(c, t, t0):
    sky(c, 17)
    c.drawRect(skia.Rect(0, 900, W, H), paint("#1A1230", 0.95))
    eras = [("LONG AGO", 380, "#8C8C94", 0.0), ("LATER", 960, "#A06A3A", 0.5), ("NOW", 1540, FUR, 1.0)]
    for i, (lab, x, fur, m) in enumerate(eras):
        p = span(t, t0 + i * 0.8, t0 + i * 0.8 + 0.5)
        if p <= 0:
            continue
        if i == 0:
            glow(c, x - 120, 860, 140, "amber", 0.8 * p)
            for k in range(5):
                c.drawLine(x - 160 + k * 20, 900, x - 120, 820, paint("coral", 0.8 * p, stroke=8))
        elif i == 1:
            hut = skia.Path(); hut.moveTo(x - 230, 900); hut.lineTo(x - 230, 760); hut.lineTo(x - 150, 690); hut.lineTo(x - 70, 760); hut.lineTo(x - 70, 900); hut.close()
            c.drawPath(hut, paint("#3A2540", p))
        else:
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 260, 800, x - 40, 900), 24, 24), paint("teal", 0.8 * p))
        person(c, x - 150, 900, 0.45, a=p)
        dog(c, x + 60, 900, 0.42, a=p, fill=fur, brow_col="#6A6A72" if i == 0 else None, patch="#C9CBD2" if i == 0 else "#E8B583",
            muscle=m * span(t, t0 + i * 0.8 + 0.4, t0 + i * 0.8 + 1.0), brow=m, t=t)
        big_text(c, lab, x, 1010, 40, p, "sand")
    big_text(c, "THOUSANDS OF YEARS BESIDE US", W / 2, 150, 60, span(t, t0 + 0.4, t0 + 1.0), "gold")


def table_scene(c, t, look=1.0):
    sky(c, 13)
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.35))
    c.drawRect(skia.Rect(0, 720, W, H), paint("#5A3A28", 1.0))                       # table top
    c.drawRect(skia.Rect(0, 720, W, 736), paint("#7A5238", 1.0))
    c.drawOval(skia.Rect(1000, 760, 1600, 900), paint("#C9CBD2", 1.0))                 # thali
    c.drawOval(skia.Rect(1030, 772, 1570, 888), paint("#E0E2E8", 1.0))
    for k, (dx, dy, col_) in enumerate(((1120, 812, "amber"), (1220, 840, "#E9D8A6"), (1330, 808, "#C0392B"), (1440, 838, "#F2B44C"))):
        c.drawOval(skia.Rect(dx - 50, dy - 22, dx + 50, dy + 22), paint(col_, 0.95))
    dog(c, 520, 1150, 1.0, look_up=look, glow_a=0.5, brow=0.5 + 0.5 * math.sin(t * 2.4), t=t)


def s_table(c, t, t0):
    table_scene(c, t, 0.6)
    big_text(c, "...AND AT LUNCH", W / 2, 160, 70, span(t, t0, t0 + 0.4), "gold")


def s_table2(c, t, t0):
    table_scene(c, t, 1.0)
    big_text(c, "YOU SIT DOWN TO EAT", W / 2, 160, 66, span(t, t0, t0 + 0.4), "cream")


def s_home(c, t, t0):
    sky(c, 20)
    c.drawRect(skia.Rect(700, 200, 1220, 1000), paint("amber", 0.22))                 # lit doorway
    c.drawRect(skia.Rect(700, 200, 1220, 1000), paint("gold", 0.6, stroke=10))
    person(c, 960, 1000, 1.15, slump=1.0, rim="gold")
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1060, 700, 1180, 820), 14, 14), paint("#2A2540", 1.0))   # bag
    dog(c, 470, 1000, 0.75, look_up=1.0, glow_a=0.6, t=t)
    tf = T(P8, "fine")
    bubble(c, 1450, 320, 380, 150, "I'M FINE", span(t, tf - 0.3, tf + 0.2), tail=(-1, 1), size=56)
    tk = T(P8, "fooled")
    k = span(t, tk - 0.3, tk + 0.3)
    if k > 0:
        crack = skia.Path(); crack.moveTo(1300, 250); crack.lineTo(1380, 330); crack.lineTo(1350, 360); crack.lineTo(1440, 420)
        c.drawPath(crack, paint("coral", k, stroke=8))
        big_text(c, "NOT FOOLED", 470, 160, 66, k, "coral")


def s_tubes(c, t, t0):
    explainer_bg(c, t)
    for i, (lab, col_, x) in enumerate((("BEFORE", "teal", 700), ("AFTER", "coral", 1220))):
        p = span(t, t0 + 0.2 + i * 0.6, t0 + 0.7 + i * 0.6)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 70, 300, x + 70, 820), 70, 70), paint(ICE, 0.2 * p))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 70, 300, x + 70, 820), 70, 70), paint(ICE, 0.9 * p, stroke=6))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 56, 560, x + 56, 806), 56, 56), paint(col_, 0.8 * p))
        big_text(c, lab, x, 920, 58, p, "gold" if i else "cream")
    big_text(c, "BREATH + SWEAT", W / 2, 170, 70, span(t, t0, t0 + 0.4), "gold")
    text(c, "calm", 700, 990, font("bold", 34), span(t, t0 + 0.4, t0 + 0.9)); text(c, "after the test", 1220, 990, font("bold", 34), span(t, t0 + 1.0, t0 + 1.5))


def s_guesses(c, t, t0):
    explainer_bg(c, t)
    for i in range(10):
        p = span(t, t0 + i * 0.18, t0 + i * 0.18 + 0.2)
        ok = i not in (2, 6, 9)
        x = 330 + i * 140
        wave(c, x - 50, 360, 100, 40, t, a=0.7 * p, seed=i + 20)
        if p > 0:
            col_ = "teal" if ok else "coral"
            if ok:
                pk = skia.Path(); pk.moveTo(x - 30, 500); pk.lineTo(x - 8, 525); pk.lineTo(x + 34, 470)
            else:
                pk = skia.Path(); pk.moveTo(x - 28, 470); pk.lineTo(x + 28, 526); pk.moveTo(x + 28, 470); pk.lineTo(x - 28, 526)
            c.drawPath(pk, paint(col_, p, stroke=12))
    meter(c, 460, 700, 1000, 0.70, span(t, t0 + 0.6, T(MC, "seventy") + 0.6), "BEST SCORES ≈ 70%")


def s_stuck(c, t, t0):
    explainer_bg(c, t)
    x0, x1, y = 300, 1620, 600
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y - 30, x1, y + 30), 30, 30), paint("deep", 0.95))
    shake = math.sin(t * 22) * 8
    xv = x0 + (x1 - x0) * 0.7 + shake
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y - 30, xv, y + 30), 30, 30), paint("coral", 0.95))
    c.drawLine(x1, y - 80, x1, y + 80, paint("gold", 1.0, stroke=6))
    big_text(c, "100%", x1, y - 110, 50, 1.0, "gold")
    big_text(c, "≈ 70%", xv, y + 130, 64, 1.0, "coral")
    trophy(c, x1 + 140, y + 300, 0.4, a=0.7)
    big_text(c, "STILL STUCK", W / 2, 180, 72, span(t, t0, t0 + 0.4), "coral")


def phone_bg(c, t):
    explainer_bg(c, t)
    x, y = W / 2, 640
    sh = math.sin(t * 40) * 6
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 130 + sh, y - 230, x + 130 + sh, y + 230), 36, 36), paint("#0E0A1E", 1.0))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 112 + sh, y - 200, x + 112 + sh, y + 200), 24, 24), paint("teal", 0.85))
    text(c, "6:01 PM", x + sh, y - 120, font("extrabold", 46), 1.0)
    text(c, "BOSS calling...", x + sh, y, font("bold", 34), 1.0)
    for i in range(3):
        r = 170 + i * 50 + 30 * ((t * 2) % 1)
        pa = skia.Path(); pa.addArc(skia.Rect(x - r, y - r, x + r, y + r), -40, 80); c.drawPath(pa, paint(ICE, 0.4, stroke=5))


def s_like(c, t, t0):
    explainer_bg(c, t)
    c.drawOval(skia.Rect(1100, 640, 1600, 760), paint("cream", 0.9))
    pa = skia.Path(); pa.addArc(skia.Rect(1160, 655, 1540, 745), 0, 180); c.drawPath(pa, paint("amber", 0.85))
    dog(c, 640, 930, 0.8, look_up=1.0, glow_a=0.5, t=t)
    pill(c, 1350, 330, 2.4 * span(t, T(P1, "like") - 0.2, T(P1, "like") + 0.3), "LIKE", "teal", size=40)
    big_text(c, "LOST HALF YOUR LUNCH?", W / 2, 150, 64, span(t, t0, t0 + 0.5), "gold")


# ---------------------------------------------------------------- 5 PM: the words
def s_words(c, t, t0):
    explainer_bg(c, t)
    dog(c, 480, 940, 0.8, look_up=0.5, glow_a=0.4, t=t)
    words = ["walk", "sit", "outside", "treat", "come", "no", "ball", "dinner", "car", "bath", "good boy", "stay"]
    te = T(P5, "eightynine")
    for i, w in enumerate(words):
        p = span(t, t0 + 0.3 + i * 0.22, t0 + 0.6 + i * 0.22)
        x = 1000 + (i % 3) * 300 + 40 * rng(i); y = 300 + (i // 3) * 130
        word_card(c, x, y, w, p, size=40, rot=(rng(i + 9) - 0.5) * 8)
    counter_text(c, 0, 89, span(t, te - 1.0, te + 0.3), lambda v: f"≈ {v:.0f}", 1300, 900, 120, "gold")
    th = T(P5, "hundred")
    big_text(c, "SOME: 200+", 1300, 1020, 52, span(t, th - 0.4, th + 0.2), "cream")
    src("Dalhousie University survey, 2021", t0)(c, t, t0)


def s_buttons(c, t, t0):
    explainer_bg(c, t)
    floor_button(c, 760, 760, "OUTSIDE", pressed=span(t, T(P5, "outside") - 0.1, T(P5, "outside") + 0.2), color="amber")
    floor_button(c, 1160, 760, "PLAY", pressed=span(t, T(P5, "play") - 0.1, T(P5, "play") + 0.2), color="teal")
    dog(c, 400, 930, 0.7, t=t)
    big_text(c, "TALKING BUTTONS ON THE FLOOR", W / 2, 170, 64, span(t, T(P5, "buttons") - 0.4, T(P5, "buttons")), "gold")


def s_stranger(c, t, t0):
    explainer_bg(c, t)
    ts = T(P5, "stranger")
    floor_button(c, 900, 800, "OUTSIDE", pressed=span(t, ts - 0.2, ts + 0.2))
    person(c, 1150, 920, 0.75, color="#5A3B6B")
    turn = span(t, ts, ts + 0.6)
    dog(c, 480, 930, 0.7, t=t, flip=turn > 0.5, tail=turn)
    c.drawRect(skia.Rect(40, 300, 200, 930), paint("sand", 0.25 + 0.4 * turn))         # the door
    c.drawRect(skia.Rect(40, 300, 200, 930), paint("gold", 0.6, stroke=6))
    big_text(c, "A STRANGER PRESSED IT", 1250, 170, 60, span(t, ts - 0.3, ts + 0.3), "gold")
    src("UC San Diego · PLOS ONE 2024", t0)(c, t, t0)


def s_languages(c, t, t0):
    explainer_bg(c, t)
    person(c, 1450, 940, 0.85)
    dog(c, 520, 930, 0.75, t=t, glow_a=0.3)
    tl = T(P5, "learning")
    bubble(c, 1150, 330, 420, 150, "walk?", span(t, tl - 0.3, tl + 0.2), tail=(1, 1))
    th = T(P5, "how")
    bubble(c, 760, 330, 420, 150, "? ? ?", span(t, th - 0.2, th + 0.3), tail=(-1, 1), color=ICE)
    big_text(c, "HOW MUCH OF ITS LANGUAGE?", W / 2, 1020, 56, span(t, th, th + 0.5), "gold")


# ---------------------------------------------------------------- 8 PM: the nose
def s_scent(c, t, t0):
    explainer_bg(c, t)
    tb = T(P8, "nose")
    person(c, 1200, 960, 0.9)
    scent(c, 1200, 560, t, a=span(t, tb - 0.6, tb + 0.6))
    dashed_ring(c, 1200, 560, 520, 380, t, a=0.6)
    dog(c, 420, 960, 0.75, t=t, glow_a=0.5)
    big_text(c, "MOST OF IT IS SMELL", W / 2, 160, 64, span(t, tb - 0.2, tb + 0.4), "gold")


def s_belfast(c, t, t0):
    explainer_bg(c, t)
    paper(c, 520, 560, 1.1, "Queen's Univ. Belfast", "PLOS ONE · 2022", color="teal", rot=-3, a=span(t, t0, t0 + 0.5))
    tm = T(P8, "maths")
    p = span(t, tm - 0.3, tm + 0.3)
    big_text(c, "A HARD MATHS TEST", 1330, 420, 64, p, "cream")
    countdown(c, max(0.0, 180 - (t - tm) * 6), 1330, 600, 110) if p > 0 else None
    tc = T(P8, "breath")
    big_text(c, "BREATH + SWEAT: BEFORE / AFTER", 1330, 820, 44, span(t, tc - 0.3, tc + 0.3), "sand")


def s_jars(c, t, t0):
    explainer_bg(c, t)
    tt = T(P8, "ninetyfour")
    for i, (x, lab) in enumerate(((560, "CALM"), (960, "STRESSED"), (1360, "CALM"))):
        jar(c, x, 470, lab, hl=span(t, tt - 1.2, tt - 0.6) if i == 1 else 0.0)
    k = span(t, t0 + 0.3, tt - 0.6)
    dog(c, 300 + 560 * ease(k), 1040, 0.42, t=t, glow_a=0.4)
    counter_text(c, 0, 94, span(t, tt - 0.8, tt + 0.3), lambda v: f"≈ {v:.0f}%", W / 2, 190, 120, "gold")


# ---------------------------------------------------------------- THE MACHINE
def s_wave(c, t, t0):
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 1.0))
    a = span(t, t0 + 0.2, t0 + 1.0)
    wave(c, 160, 560, 1600, 230, t, a=a)
    big_text(c, "THIS PART ISN'T A WHAT IF", W / 2, 200, 64, span(t, t0 + 0.3, t0 + 1.0), "gold")


def s_umich(c, t, t0):
    explainer_bg(c, t)
    paper(c, 520, 560, 1.1, "Univ. of Michigan", "2024 · 74 dogs", color="teal", rot=-3, a=span(t, t0, t0 + 0.5))
    th = T(MC, "human")
    big_text(c, "AN AI BUILT FOR", 1330, 380, 56, span(t, th - 0.6, th), "cream")
    big_text(c, "HUMAN SPEECH", 1330, 480, 76, span(t, th - 0.3, th + 0.3), "gold")
    tb = T(MC, "barks")
    wave(c, 1000, 760, 660, 90, t, a=span(t, tb - 0.3, tb + 0.3), seed=4)


def s_sorter(c, t, t0):
    explainer_bg(c, t)
    labels = [("WHICH DOG?", "which"), ("BREED?", "breed"), ("AGGRESSIVE?", "aggressive")]
    for i, (lab, w) in enumerate(labels):
        tw = T(MC, w)
        p = span(t, tw - 0.2, tw + 0.3)
        x = 420 + i * 540
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 220, 330, x + 220, 560), 26, 26), paint("deep", 0.9 * p))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 220, 330, x + 220, 560), 26, 26), paint("teal", p, stroke=5))
        big_text(c, lab, x, 460, 46, p, "cream")
        wave(c, x - 160, 250, 320, 40, t, a=p * 0.8, seed=i + 7)
    tb = T(MC, "best")
    if t > tb - 0.4:
        meter(c, 460, 760, 1000, 0.70, span(t, tb - 0.4, T(MC, "seventy") + 0.6), "BEST SCORES ≈ 70%")


def s_prize(c, t, t0):
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 1.0))
    glow(c, W / 2, 600, 700, "amber", 0.25)
    trophy(c, W / 2, 760, 1.2, a=span(t, t0, t0 + 0.6))
    big_text(c, "UP TO $10,000,000", W / 2, 190, 84, span(t, T(MC, "ten") - 0.3, T(MC, "dollars") + 0.2), "gold")
    big_text(c, "FOR A REAL TWO-WAY CONVERSATION WITH AN ANIMAL", W / 2, 290, 38, span(t, T(MC, "conversation") - 0.6, T(MC, "conversation")), "cream")
    tn = T(MC, "nobody")
    stamp(c, W / 2, 900, "UNCLAIMED", span(t, tn - 0.1, tn + 0.15), color="coral", rot=-8)
    src("Coller Dolittle Challenge", t0)(c, t, t0)


# ---------------------------------------------------------------- THE TWIST
def s_split(c, t, t0):
    explainer_bg(c, t)
    a = span(t, t0, t0 + 0.6)
    server_wall(c, 80, 260, 520, 600, t, a=a)
    for k in range(6):                                                    # money stack
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(640, 820 - k * 46, 900, 860 - k * 46), 8, 8), paint("#3E8E5A", a))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(640, 820 - k * 46, 900, 860 - k * 46), 8, 8), paint("#9AD7A8", a, stroke=3))
    big_text(c, "$$$", 770, 520, 64, a, "sand")
    c.drawLine(W / 2 + 40, 220, W / 2 + 40, 1000, paint("cream", 0.4 * a, stroke=6))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(1180, 880, 1780, 950), 14, 14), paint("coral", 0.7 * a))
    dog(c, 1480, 900, 0.85, t=t, glow_a=0.6, look_up=0.4)
    big_text(c, "AI + MILLIONS", 480, 980, 54, a, "cream")
    big_text(c, "ONE DOG. NO TRAINING.", 1480, 1040, 50, a, "gold")
    big_text(c, "WHO DID THE HARD WORK?", W / 2, 140, 64, span(t, t0 + 0.2, t0 + 0.8), "gold")


def s_learned(c, t, t0):
    explainer_bg(c, t)
    dog(c, W / 2, 960, 0.85, t=t, glow_a=0.6 + 0.3 * math.sin(t * 2), look_up=0.3)
    items = [("YOUR WORDS", "words", 520, 300), ("YOUR MOODS", "moods", W / 2, 220), ("YOUR WORST DAY", "worst", 1400, 300)]
    for lab, w, x, y in items:
        tw = T(TW, w)
        p = span(t, tw - 0.3, tw + 0.3)
        k = span(t, tw + 0.4, tw + 1.6)
        word_card(c, x + (W / 2 - x) * ease(k), y + 300 * ease(k), lab, p * (1 - 0.7 * k), size=46)
    big_text(c, "IT NEEDED NOTHING", W / 2, 1040, 52, span(t, T(TW, "needed") - 0.2, T(TW, "needed") + 0.3), "gold")


def s_reverse(c, t, t0):
    dusk(c, t)
    glow(c, 580, 560, 420, "amber", 0.35)
    dog(c, 560, 880, 0.95, look_up=1.0, glow_a=0.9, t=t)
    tw = T(TW, "understood")
    bubble(c, 1300, 360, 640, 190, "IT UNDERSTOOD YOU", span(t, tw - 0.2, tw + 0.4), tail=(-1, 1), size=52)
    big_text(c, "THE WHOLE TIME", 1300, 760, 84, span(t, T(TW, "whole") - 0.2, T(TW, "whole") + 0.4), "gold")


def s_corner(c, t, t0):
    sky(c, 8); skyline(c, 8, t, base=760)
    c.drawRect(skia.Rect(0, 760, W, H), paint("#3A3550", 1.0))
    c.drawRect(skia.Rect(0, 760, W, 770), paint("sand", 0.4))
    k = span(t, t0, t0 + 2.0)
    dog(c, 2100 - 700 * ease(k), 1010, 0.85, fill="#4A3B2E", flip=True, t=t)
    dog(c, 520, 1010, 0.6, t=t, tail=1.0, glow_a=0.3)
    person(c, 330, 1010, 0.75)
    label("A BIG STREET DOG", at(A8, "big", -0.1), color="coral")(c, t, t0)


def s_unclaimed(c, t, t0):
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 1.0))
    glow(c, W / 2, 560, 600, "amber", 0.2)
    dashed_ring(c, W / 2, 560, 420, 380, t)
    trophy(c, W / 2, 720, 0.9)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - 260, 860, W / 2 + 260, 950), 18, 18), paint("deep", 0.95))
    text(c, "WINNER: ________", W / 2, 920, font("extrabold", 44), 1.0)
    big_text(c, "SO FAR, NOBODY", W / 2, 150, 72, span(t, T(MC, "nobody") - 0.3, T(MC, "nobody") + 0.2), "coral")


def convo_overlay(c, t, t0):
    bubble(c, 520, 300, 300, 130, "Hi!", span(t, t0 + 0.3, t0 + 0.7), tail=(1, 1), size=52)
    bubble(c, 1500, 360, 360, 130, "Woof?", span(t, t0 + 0.9, t0 + 1.3), tail=(-1, 1), color=ICE, size=52)


def clip_bg(name, start=0.0, focus=0.5):
    fn = clip(name, start=start, focus=focus)
    return lambda c, t: (fn(c, t, 0.0), c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.45)))


# ---------------------------------------------------------------- overlays on footage
def study_overlay(c, t, t0):
    dim(c, 0.3)
    paper(c, 420, 540, 1.0, "Current Biology", "2007 · Italy", color="teal", rot=-3, a=span(t, t0, t0 + 0.5))
    tn = T(A8, "thirty")
    big_text(c, "30 PET DOGS", 1300, 560, 110, span(t, tn - 0.2, tn + 0.3), "gold")
    big_text(c, "FILMED", 1300, 680, 60, span(t, T(A8, "filmed") - 0.2, T(A8, "filmed") + 0.3), "cream")


def reverse_overlay(c, t, t0):
    dim(c, 0.25)
    tw = T(TW, "understood")
    bubble(c, 1350, 300, 640, 170, "IT UNDERSTOOD YOU", span(t, tw - 0.2, tw + 0.4), tail=(-1, 1), size=52)
    label("THE WHOLE TIME", T(TW, "whole") - 0.2, y=980, color="gold", size=72)(c, t, t0)


def like_overlay(c, t, t0):
    pill(c, 1500, 300, 2.4 * span(t, T(P1, "like") - 0.2, T(P1, "like") + 0.3), "LIKE", "teal", size=40)
    label("LOST HALF YOUR LUNCH?", t0 + 0.1, color="gold")(c, t, t0)


def words_overlay(c, t, t0):
    lin(c, W * 0.4, 0, W, 0, [("space", 0.0), ("space", 0.8)], rect=skia.Rect(W * 0.4, 0, W, H))
    words = ["walk", "sit", "outside", "treat", "come", "no", "ball", "dinner", "car", "bath", "good boy", "stay"]
    for i, w in enumerate(words):
        p = span(t, t0 + 0.3 + i * 0.22, t0 + 0.6 + i * 0.22)
        word_card(c, 1180 + (i % 3) * 250, 230 + (i // 3) * 120, w, p, size=38, rot=(rng(i + 9) - 0.5) * 8)
    te = T(P5, "eightynine")
    counter_text(c, 0, 89, span(t, te - 1.0, te + 0.3), lambda v: f"≈ {v:.0f}", 1430, 850, 120, "gold")
    th = T(P5, "hundred")
    big_text(c, "SOME: 200+", 1430, 970, 52, span(t, th - 0.4, th + 0.2), "cream")
    src("Dalhousie University survey, 2021", t0)(c, t, t0)


def languages_overlay(c, t, t0):
    tl = T(P5, "learning")
    bubble(c, 1350, 260, 420, 150, "walk?", span(t, tl - 0.3, tl + 0.2), tail=(1, 1))
    th = T(P5, "how")
    bubble(c, 560, 260, 420, 150, "? ? ?", span(t, th - 0.2, th + 0.3), tail=(-1, 1), color=ICE)
    label("HOW MUCH OF ITS LANGUAGE?", th, y=980, color="gold", size=56)(c, t, t0)


def scent_overlay(c, t, t0):
    tb = T(P8, "nose")
    dim(c, 0.3)
    scent(c, 1250, 380, t, a=span(t, tb - 0.6, tb + 0.6))
    label("MOST OF IT IS SMELL", tb - 0.2, color="gold")(c, t, t0)


def learned_overlay(c, t, t0):
    items = [("YOUR WORDS", "words", 420, 300), ("YOUR MOODS", "moods", W / 2, 220), ("YOUR WORST DAY", "worst", 1500, 300)]
    for lab, w, x, y in items:
        tw = T(TW, w)
        word_card(c, x, y, lab, span(t, tw - 0.3, tw + 0.3), size=48)
    label("IT NEEDED NOTHING", T(TW, "needed") - 0.2, y=980, color="gold")(c, t, t0)


def meter_overlay(c, t, t0):
    dim(c, 0.35)
    meter(c, 460, 640, 1000, 0.70, span(t, t0, T(MC, "seventy") + 0.6), "BEST SCORES ≈ 70%")


# ---------------------------------------------------------------- the list: (start, shot, transition)
def SHOTS():
    return [
        # HOOK
        (0.0, layer(clip("dog_face_close", focus=0.62, push=(1.04, 1.1)), cold_overlay), "cut"),
        (at(HK, "from", -0.2), layer(clip("dog_face_close", focus=0.55), label("YOU UNDERSTAND YOUR DOG", at(HK, "from", 0.2), y=980),
                                     label("EVERY BARK. EVERY LOOK.", T(HK, "every") - 0.1, y=140, color="gold", size=56)), "cut"),
        (at(HK, "first", -0.3, n=2), s_about_you, "fade"),
        # 7 AM
        (B(S7) - 0.5, daycard("7 AM", "The bark", 7), "fade"),
        (at(S7, "doorbell", -0.3), layer(clip("dog_bark", focus=0.45), label("THE DOORBELL RINGS", at(S7, "doorbell", -0.1), until=T(S7, "stranger") - 0.3), bark_words), "cut"),
        (at(S7, "strange", -0.3), layer(clip("wolf_look", focus=0.4), label("WOLVES HARDLY EVER BARK", T(S7, "wolves") - 0.2), wolf_bar), "cut"),
        (at(S7, "barks", -0.4), layer(clip("shepherd_doorway", focus=0.55), label("YOUR DOG BARKS ALL DAY", at(S7, "barks", -0.2)), label("MEANT FOR US?", T(S7, "meant") - 0.3, y=980, color="gold")), "cut"),
        (at(S7, "smallest", -0.6), s_unheard, "cut"),
        # 8 AM
        (B(A8) - 0.5, daycard("8 AM", "The tail", 8), "fade"),
        (at(A8, "walk", -0.3), layer(clip("leash_walk"), label("ON YOUR WALK...", at(A8, "walk", -0.1), size=60)), "cut"),
        (at(A8, "big", -0.3), s_corner, "cut"),
        (at(A8, "tail", -0.3), layer(clip("tail_wiggle", focus=0.7), label("WAGGING = HAPPY?", T(A8, "movies") - 0.1),
                                     label("WATCH WHICH WAY IT SWINGS", T(A8, "watch") - 0.1, y=980, color="gold")), "cut"),
        (at(A8, "twenty", -0.3), layer(clip("run_grass", start=4.0, focus=0.5), study_overlay), "fade"),
        (at(A8, "owner", -0.6), s_tail_dir, "cut"),
        (at(A8, "so", -0.2), layer(clip("shepherd_bark", focus=0.5), label("I DON'T LIKE THIS ONE", T(A8, "dont") - 0.2, color="coral"),
                                   label("YOU HEARD: HELLO", T(A8, "heard") - 0.1, y=980, color="gold"), kr("thinking")), "cut"),
        (at(A8, "lunch", -0.6), layer(clip("pomeranian_treat", start=3.0, focus=0.5), label("...AND AT LUNCH", at(A8, "lunch", -0.4), color="gold")), "fade"),
        # 1 PM
        (B(P1) - 0.5, daycard("1 PM", "The eyebrows", 13), "fade"),
        (at(P1, "you", -0.2), s_table2, "cut"),
        (at(P1, "looks", -0.2), layer(clip("cute_close", focus=0.4), label("LOOKS UP...", at(P1, "looks"), y=980)), "cut"),
        (at(P1, "eyebrows", -0.4), layer(clip("pug_face", rate=0.8), label("EYEBROWS UP", T(P1, "eyebrows") - 0.2, color="gold"),
                                       label("NOT AN ACCIDENT", T(P1, "accident") - 0.3, y=980)), "cut"),
        (at(P1, "dogs", -0.3), s_muscle, "fade"),
        (at(P1, "most", -0.3), s_together, "cut"),
        (at(P1, "shelters", -0.3), layer(clip("shelter_kennel", focus=0.5), stamp_at("FOUND HOMES FASTER", T(P1, "faster") - 0.2, color="gold", y=880, rot=-6)), "cut"),
        (at(P1, "so", -0.2), layer(clip("feed2", focus=0.4), label("IT WORKS ON YOU", T(P1, "works") - 0.2, color="gold"), kr("happy")), "cut"),
        (at(P1, "if", -0.2), layer(clip("feeding", start=10.0, focus=0.5), like_overlay), "fade"),
        # 5 PM
        (B(P5) - 0.5, daycard("5 PM", "The words", 17), "fade"),
        (at(P5, "walk", -0.6), layer(clip("dog_wait_door", focus=0.55), label("WALK?", T(P5, "walk") - 0.1, color="gold", size=80)), "cut"),
        (at(P5, "survey", -0.6), layer(clip("tan_dog", start=2.0, focus=0.75), words_overlay), "fade"),
        (at(P5, "tell", -0.3), comment_prompt("Apart from WALK... which word?", card_at=T(P5, "tell"), bg=clip_bg("dog_wait_door", 1.0, 0.55)), "fade"),
        (at(P5, "america", -0.5), s_buttons, "cut"),
        (at(P5, "scientists", -0.3), s_stranger, "fade"),
        (at(P5, "learning", -0.6), layer(clip("couch_dog", focus=0.5), languages_overlay), "cut"),
        # 8 PM
        (B(P8) - 0.5, daycard("8 PM", "The nose", 20), "fade"),
        (at(P8, "come", -0.3), s_home, "cut"),
        (at(P8, "because", -0.2), layer(clip("shep4166", start=3.0, focus=0.4), scent_overlay), "fade"),
        (at(P8, "three", -0.3), bars([("DOG", 300, "gold"), ("YOU", 6, "teal")], title="SMELL RECEPTORS (MILLIONS)",
                                    at_t=T(P8, "three"), fmt="{:,.0f} M"), "cut"),
        (at(P8, "twenty", -0.3), s_belfast, "fade"),
        (at(P8, "they", -0.3), s_tubes, "cut"),
        (at(P8, "trained", -0.3), s_jars, "cut"),
        (at(P8, "so", -0.2), layer(clip("hug", focus=0.6), label("IT ALREADY KNOWS", T(P8, "already") - 0.2, color="gold")), "cut"),
        # THE MACHINE (after the hard silence)
        (B(MC) - 0.3, s_wave, "cut"),
        (at(MC, "twenty", -0.3), s_umich, "fade"),
        (at(MC, "barks", -0.5), layer(clip("shepherd_bark", start=4.0, focus=0.5), label("THE BARKS OF 74 DOGS", at(MC, "barks", -0.3), color="gold")), "cut"),
        (at(MC, "tried", -0.3), s_sorter, "cut"),
        (at(MC, "best", -0.3), s_guesses, "cut"),
        (at(MC, "prize", -1.0), s_prize, "fade"),
        (at(MC, "first", -0.3), layer(clip("selfie", focus=0.55), convo_overlay, label("A REAL TWO-WAY CONVERSATION", at(MC, "first", -0.1), color="gold")), "cut"),
        (at(MC, "so", -0.2), s_unclaimed, "cut"),
        # THE TWIST
        (B(TW) - 0.3, s_split, "fade"),
        (at(TW, "stuck", -0.6), s_stuck, "cut"),
        (at(TW, "needed", -0.6), layer(clip("scratches", focus=0.6), learned_overlay), "cut"),
        (at(TW, "wanted", -0.4), layer(clip("play_owners", focus=0.5), reverse_overlay), "fade"),
        (at(TW, "first", -0.3), layer(clip("tail_wiggle", start=6.0, focus=0.7), label("THE TAIL", T(TW, "tail") - 0.2, color="gold")), "cut"),
        (at(TW, "eyebrows", -0.3), layer(clip("cute_close", start=2.0, focus=0.4), label("THE EYEBROWS", T(TW, "eyebrows") - 0.2, color="gold", until=T(TW, "nose") - 0.3), label("THE NOSE", T(TW, "nose") - 0.2, color="gold")), "cut"),
        # 11 PM
        (B(HM) - 0.5, daycard("11 PM", "Home", 23), "fade"),
        (at(HM, "lights", -0.3), layer(clip("dog_sleep_home", focus=0.5), label("YOU'RE HOME", T(HM, "home") - 0.2, color="gold", y=980)), "fade"),
        (at(HM, "no", -0.3), layer(clip("spaniel_floor", focus=0.6), label("NO WORDS. JUST... HOME.", at(HM, "no", -0.1), color="gold", y=980)), "cut"),
        (at(HM, "honest", -0.3), comment_prompt("One sentence about you. Want to hear it?", card_at=T(HM, "honest"), bg=clip_bg("spaniel_floor", 3.0, 0.6)), "fade"),
        (at(HM, "subscribe", -0.3), layer(clip("dog_wait_door", start=1.0, focus=0.55), label("SUBSCRIBE", T(HM, "subscribe"), color="gold")), "cut"),
        (at(HM, "time", -0.6), tease("NEXT: What if your boss couldn't call you after 6 PM?", bg=phone_bg), "fade"),
        (E(LAST_BEAT) + 0.3, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
