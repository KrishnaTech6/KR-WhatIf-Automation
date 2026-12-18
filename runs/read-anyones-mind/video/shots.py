"""Shot list for 'What If You Could Read Anyone's Mind?' (style: atlas + real footage).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E."""
from art import *  # noqa: F401,F403

HK, M1, H1, D1, W1, TW, BK = "hook", "minute_one", "hour_one", "day_one", "week_one", "twist", "back_on_the_train"


# ---------------------------------------------------------------- overlay helpers
def label(s, when, x=W / 2, y=130, size=64, color="cream"):
    def f(c, t, t0):
        p = span(t, when, when + 0.5)
        if p > 0:
            w = len(s) * size * 0.62 + 80
            r = skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - size * 0.95, x + w / 2, y + size * 0.55), 22, 22)
            c.drawRRect(r, paint("space", 0.6 * p))
            big_text(c, s, x, y, size, p, color)
    return f


def src(s):
    """Small source strip bottom-left (the proof on screen)."""
    def f(c, t, t0):
        p = span(t, t0 + 0.3, t0 + 0.8)
        if p > 0:
            r = skia.RRect.MakeRectXY(skia.Rect(60, 990, 60 + 22 * len(s) + 60, 1050), 16, 16)
            c.drawRRect(r, paint("space", 0.75 * p))
            text(c, s, 90 + 11 * len(s), 1030, font("bold", 30), p)
    return f


def kr(expr, x=1700, y=1040, s=0.55, flip=False):
    def f(c, t, t0):
        draw_kr(c, x, y, s, expr, t, flip=flip)
    return f


def thoughts_over(points, when, until=None):
    """Thought ribbons rising from given points over footage."""
    def f(c, t, t0):
        p = span(t, when, when + 0.8)
        if until is not None:
            p *= 1 - span(t, until - 0.5, until)
        for i, (x, y) in enumerate(points):
            ribbon(c, x, y, t, i + 3, length=340, s=1.5, a=p, rise=p, bold=True)
    return f


# ---------------------------------------------------------------- HOOK
def s_cold(c, t, t0):
    """Frame 0: a packed train where every head is already streaming thoughts; the viewer's see-through glowing head in front."""
    carriage(c, t, roar=0.25)
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.25))
    mind_head(c, 520, 520, 1.25, t, glow_a=1.0, ring=1.0)
    ribbon(c, 560, 250, t, 99, length=600, s=1.6, a=1.0, bold=True)
    p = 1.0 if t < 0.05 else span(t, 0, 0.4)
    bubble(c, 1150, 300, 520, 120, "Did I lock the door?", 1.0, color="#BFEAF2", size=40)
    bubble(c, 1640, 420, 420, 120, "He's so loud...", 1.0, color="#F4F1E8", size=40)
    c.drawRect(skia.Rect(1000, 560, 1880, 860), paint("space", 0.55 * p))
    big_text(c, "EVERYONE AROUND YOU", 1440, 660, 72, p, "cream")
    big_text(c, "IS THINKING OUT LOUD", 1440, 780, 72, p, "gold")


def s_why_gone(c, t, t0):
    explainer_bg(c, t)
    g = span(t, t0, t0 + 0.6)
    tg = T(HK, "gone")
    flick = 1.0 - 0.6 * span(t, tg - 0.1, tg + 0.1) * (0.5 + 0.5 * math.sin(t * 40))
    mind_head(c, 760, 580, 1.15, t, glow_a=g * flick, ring=flick)
    big_text(c, "WHY WOULD YOU WANT IT GONE?", 1340, 300, 54, span(t, T(HK, "why") - 0.2, T(HK, "why") + 0.4), "gold")
    pop(c, 1350, 520, "WITHIN A WEEK", t, T(HK, "week") - 0.2, color="coral", size=40)


# ---------------------------------------------------------------- MINUTE ONE
def s_roar(c, t, t0):
    td = T(M1, "deafening")
    carriage(c, t, roar=span(t, td - 1.2, td + 0.3))
    # sound meter
    lv = span(t, t0, td + 0.2)
    for i in range(12):
        on = i / 12 < lv
        c.drawRect(skia.Rect(1700, 900 - i * 50, 1800, 940 - i * 50), paint("coral" if i > 8 else "teal", 0.9 if on else 0.15))
    big_text(c, "100 PEOPLE. NOBODY SPEAKING.", W / 2, 130, 60, span(t, T(M1, "speaking") - 0.6, T(M1, "speaking")), "cream")


def s_myth(c, t, t0):
    ts = T(M1, "sixty")
    big_text(c, "60,000", W / 2, 380, 150, span(t, ts - 0.2, ts + 0.4), "cream")
    big_text(c, "THOUGHTS A DAY?", W / 2, 520, 80, span(t, ts, ts + 0.5), "cream")
    tn = T(M1, "nobody")
    p = span(t, tn - 0.1, tn + 0.5)
    if p > 0:
        c.drawLine(700, 360, 700 + 520 * ease(p), 320, paint("coral", stroke=20))
    stamp(c, W / 2, 760, "NO STUDY", span(t, T(M1, "study") - 0.1, T(M1, "study") + 0.15), color="coral", rot=-8)


def s_queens(c, t, t0):
    paper(c, 600, 520, 1.2, "Queen's University", "Nat. Comms · 2020", color="teal", rot=-3,
          a=span(t, t0, t0 + 0.5))
    tm = T(M1, "measured")
    counter_text(c, 60000, 6200, ease(span(t, tm, T(M1, "two") + 0.6)), lambda v: f"{v:,.0f}", 1400, 560, 150, "gold")
    text(c, "THOUGHTS A DAY", 1400, 660, font("bold", 40), span(t, tm, tm + 0.5))


def s_calc(c, t, t0):
    explainer_bg(c, t)
    tr = T(M1, "numbers")
    rows = [("100 people", T(M1, "train") - 0.3), ("× 6,200 thoughts", T(M1, "carriage")),
            ("÷ 16 waking hours", T(M1, "thats"))]
    for i, (s, w) in enumerate(rows):
        big_text(c, s, 640, 360 + i * 110, 56, span(t, w - 0.2, w + 0.3), "cream")
    te = T(M1, "eleven")
    big_text(c, "≈ 11 THOUGHTS / SECOND", 640, 780, 80, span(t, te - 0.3, te + 0.3), "gold")
    for i in range(11):                                         # per-second ticker
        p = span(t, te + i * 0.09, te + i * 0.09 + 0.2)
        if p > 0:
            ribbon(c, 360 + i * 56, 960, t, 40 + i, length=120, s=0.5, a=p)
    draw_kr(c, 1560, 1000, 0.75, "thinking" if t < te else "shocked", t)
    if t > tr:
        src("Calculated from Tseng & Poppenk, 2020")(c, t, t0)


def s_eye(c, t, t0):
    carriage(c, t, quiet=0.0, roar=0.0, seed=5)
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.55))
    tm = T(M1, "machine")
    mind_head(c, 520, 560, 1.0, t)
    eye_open = span(t, tm - 0.6, tm + 0.6)
    look = -1.0 * span(t, T(M1, "so", 2) - 0.2, T(M1, "you", 2) + 0.2)
    machine_eye(c, 1420, 470, 200, eye_open, t, look=look)
    big_text(c, "SO IT CAN READ YOU", 1420, 860, 62, span(t, T(M1, "so", 2) - 0.1, T(M1, "you", 2) + 0.3), "cream")


# ---------------------------------------------------------------- HOUR ONE
def great_idea(c, t, t0):
    bubble(c, 1250, 260, 520, 170, "Great idea!", span(t, T(H1, "great") - 0.2, T(H1, "great") + 0.3), size=58)


def scrambled(c, t, t0):
    p = span(t, T(H1, "head") - 0.3, T(H1, "head") + 0.4)
    bubble(c, 1250, 300, 620, 170, "...terrible idea.", p, color="#F4B9A8", size=54)
    if t > T(H1, "never") - 0.3:
        label("YOU COULD NEVER TELL", T(H1, "never") - 0.3, y=960, size=64, color="gold")(c, t, t0)


def s_badly(c, t, t0):
    mind_head(c, 600, 560, 1.0, t, glow_a=0.6)
    tb = T(H1, "badly")
    big_text(c, "READING MINDS YOUR WHOLE LIFE", 1250, 420, 50, span(t, T(H1, "reading") - 0.2, T(H1, "minds") + 0.3), "cream")
    c.drawRect(skia.Rect(1050, 560, 1450, 690), paint("space", 0.7 * span(t, tb - 0.1, tb + 0.15)))
    stamp(c, 1250, 620, "BADLY", span(t, tb - 0.1, tb + 0.15), color="coral", rot=-8)


def s_meme1(c, t, t0):
    """MEME 1: Expectation vs Reality, redrawn with KR: 13/20 vs 5/20."""
    explainer_bg(c, t)
    c.drawLine(W / 2, 120, W / 2, 1000, paint("cream", 0.6, stroke=6))
    t5, t13 = T(H1, "five"), T(H1, "thirteen")
    big_text(c, "REALITY", 3 * W / 4, 120, 56, span(t, t5 - 0.4, t5), "coral")
    scorecard(c, 3 * W / 4, 450, "Guessed right", "5 / 20", "couples, years together", span(t, t5 - 0.3, t5 + 0.2), color="coral", w=640, h=440)
    big_text(c, "EXPECTATION", W / 4, 120, 56, span(t, t13 - 0.8, t13 - 0.4), "teal")
    scorecard(c, W / 4, 450, "They were sure", "13 / 20", "", span(t, t13 - 0.6, t13), color="teal", w=640, h=440)
    if t > t13 - 0.6:
        draw_kr(c, W / 4 + 260, 1040, 0.7, "happy", t)
    if t > t5:
        draw_kr(c, 3 * W / 4 + 260, 1040, 0.7, "worried", t)
    src("Eyal, Steffel & Epley · via Chicago Booth Review")(c, t, t0)


# ---------------------------------------------------------------- DAY ONE
def s_detective(c, t, t0):
    explainer_bg(c, t, tint="magenta")
    lamp_cone(c, 760, 120, 760, 900, a=1.0)
    detective(c, 620, 560, 1.0)
    tl = T(D1, "liar")
    bubble(c, 1150, 300, 360, 150, "LIAR!", span(t, tl - 0.2, tl + 0.2), color="coral", size=60)
    label("IN MOVIES: SECONDS", T(D1, "movies") - 0.2, x=1300, y=900, size=56)(c, t, t0)


def s_meme2(c, t, t0):
    """MEME 2 (Drake format, redrawn with KR): 'Trained detective' no / 'A coin' yes."""
    explainer_bg(c, t)
    tr = T(D1, "reality")
    for row, (lab, expr, when) in enumerate((("A trained detective", "worried", tr - 0.4), ("A coin toss", "happy", T(D1, "coin") - 0.3))):
        y = 300 + row * 420
        p = span(t, when, when + 0.4)
        if p <= 0:
            continue
        r = skia.RRect.MakeRectXY(skia.Rect(160, y - 180, W - 160, y + 180), 30, 30)
        c.drawRRect(r, paint("#170E33", 0.85 * p))
        draw_kr(c, 420, y + 175, 0.85, expr, t, flip=row == 0)
        big_text(c, lab, 1080, y + 25, 84, p, "cream")
        if row == 0:
            xmark(c, 1650, y, 1.4, span(t, when + 0.3, when + 0.6))
        else:
            coin(c, 1650, y, 120, t)
    big_text(c, "≈ 54% vs 50%", W / 2, 1010, 44, span(t, T(D1, "toss") - 0.2, T(D1, "toss") + 0.4), "gold")


def s_crowd(c, t, t0):
    explainer_bg(c, t)
    ts, th = T(D1, "six"), T(D1, "half")
    big_text(c, "MOST PEOPLE AREN'T LYING", W / 2, 120, 60, span(t, T(D1, "surprise") - 0.2, T(D1, "lying") + 0.2), "gold")
    for i in range(20):
        x = 300 + (i % 10) * 147
        y = 450 + (i // 10) * 280
        honest = i in (0, 1, 3, 4, 6, 8, 10, 11, 13, 15, 16, 18)
        g = span(t, ts - 0.2 + i * 0.03, ts + 0.3 + i * 0.03)
        colr = "teal" if honest and g > 0 else "#8C7AA8"
        liar = i == 7
        if liar and t > th - 0.3:
            colr = "coral"
            for k in range(10):
                a = k / 10 * math.tau + t * 2
                rr = 90 + 20 * math.sin(t * 5 + k)
                c.drawCircle(x + math.cos(a) * rr, y - 40 + math.sin(a) * rr, 7, paint("coral", span(t, th - 0.3, th + 0.4)))
        figure(c, x, y, 1.3, colr)
    text(c, "6 in 10: no lies that day", W / 2, 900, font("bold", 48), span(t, ts, ts + 0.5))
    if t > th:
        text(c, "almost half of all lies: 1 person in 20", W / 2, 970, font("bold", 44), span(t, th, th + 0.5), color="coral")
    if t < th:
        src("Serota, Levine & Boster, 2010")(c, t, t0)


def s_like(c, t, t0):
    tl = T(D1, "like")
    p = span(t, tl - 0.3, tl + 0.2)
    if p > 0:
        pill(c, 1560, 940, 1.8 + 0.2 * back_out(p), "LIKE", "coral")


# ---------------------------------------------------------------- WEEK ONE
def s_world(c, t, t0):
    p = span(t, t0, t0 + 0.6)
    for i, s in enumerate(("BREAKING: A MIND READER IS REAL", "ÚLTIMA HORA: UN LECTOR DE MENTES", "EILMELDUNG: EIN GEDANKENLESER")):
        y = 760 + i * 90
        c.drawRect(skia.Rect(0, y - 40, W, y + 30), paint(["coral", "plum", "teal"][i], 0.9 * p))
        x = 120 - (t - t0) * 30 + i * 80
        text(c, s, x, y + 14, font("extrabold", 44), p, align="left")
    big_text(c, "THE WHOLE WORLD KNOWS", W / 2, 140, 70, span(t, T(W1, "world") - 0.3, T(W1, "world") + 0.3), "cream")


def s_meme3(c, t, t0):
    """MEME 3: 'Nobody: / Poker players in week one:' with an empty table."""
    explainer_bg(c, t, tint="teal")
    text(c, "Nobody:", 200, 150, font("extrabold", 56), span(t, t0, t0 + 0.3), align="left")
    text(c, "Poker players in week one:", 200, 240, font("extrabold", 56), span(t, t0 + 0.6, t0 + 1.0), align="left")
    poker_table(c, W / 2, 680, 1.0, t)
    if t > t0 + 1.2:
        draw_kr(c, 1640, 1050, 0.95, "shocked", t)
    big_text(c, "EMPTY.", W / 2, 1000, 90, span(t, t0 + 1.4, t0 + 1.8), "gold")


def s_curtains(c, t, t0):
    explainer_bg(c, t)
    tp = T(W1, "private")
    mind_head(c, W / 2, 560, 0.9, t)
    fold = span(t, T(W1, "secrets") - 0.3, tp + 0.4)
    for i, x in enumerate((360, 560, 1360, 1560)):
        ribbon(c, x, 900, t, 70 + i, length=420 * (1 - 0.8 * fold), s=1.0, a=1 - 0.8 * fold)
        figure(c, x, 1000, 1.4, "#3A2A5A")
    big_text(c, "THEIR LAST PRIVATE PLACE", W / 2, 140, 64, span(t, tp - 0.4, tp + 0.4), "gold")


# ---------------------------------------------------------------- TWIST
def s_not_whatif(c, t, t0):
    explainer_bg(c, t, tint="magenta")
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.55))
    mind_head(c, W / 2, 700, 0.6, t, glow_a=0.35, ring=0.3)
    s = "THIS ISN'T A WHAT IF."
    n = int(len(s) * span(t, T(TW, "heres") - 0.2, T(TW, "if") + 0.2))
    text(c, s[:n], W / 2, 300, font("extrabold", 100), 1.0)


def s_texas_proof(c, t, t0):
    paper(c, 1320, 470, 1.15, "Tang & Huth", "Nat. Neuro · 2023", color="teal", rot=3, a=span(t, t0, t0 + 0.5))
    pop(c, 1320, 820, "3 PEOPLE · ~16 HOURS OF STORIES", t, T(TW, "sixteen") - 0.3, color="coral", size=38)
    src("University of Texas at Austin")(c, t, t0)


def s_decoder(c, t, t0):
    """Hero: Heard / Machine wrote, typing side by side."""
    explainer_bg(c, t)
    th, tm = T(TW, "heard"), T(TW, "wrote")
    for i, (lab, s, a, b, colr) in enumerate((("HEARD", "I don't have my driver's license yet.", T(TW, "i") - 0.1, T(TW, "yet") + 0.3, "teal"),
                                             ("MACHINE WROTE", "She has not even started to learn to drive yet.", T(TW, "she") - 0.1, T(TW, "yet", 2) + 0.3, MACHINE))):
        x = 520 + i * 880
        p = span(t, (th if i == 0 else tm) - 0.3, (th if i == 0 else tm))
        if p <= 0:
            continue
        r = skia.RRect.MakeRectXY(skia.Rect(x - 400, 280, x + 400, 820), 30, 30)
        c.drawRRect(r, paint("#170E33", 0.9 * p))
        c.drawRRect(r, paint(colr, 0.9 * p, stroke=5))
        text(c, lab, x, 350, font("extrabold", 44), p)
        n = int(len(s) * span(t, a, b))
        words, line, y = s[:n].split(" "), "", 470
        for w in words:
            if len(line + w) > 20:
                text(c, line, x, y, font("bold", 54), 1.0); y += 80; line = ""
            line += w + " "
        text(c, line, x, y, font("bold", 54), 1.0)
    if t > T(TW, "drive") - 0.2:
        glow(c, 1400, 660, 160, "gold", 0.4 * span(t, T(TW, "drive") - 0.2, T(TW, "drive") + 0.3))


def s_animals(c, t, t0):
    explainer_bg(c, t)
    ta = T(TW, "animals")
    brain_side(c, 620, 450, 1.0, a=1 - 0.7 * span(t, ta - 0.6, ta + 0.4))
    for i, k in enumerate(("cat", "fish", "elephant")):
        p = span(t, ta - 0.6 + i * 0.2, ta - 0.2 + i * 0.2)
        if p > 0:
            animal(c, k, 300 + i * 330, 860, 0.85 * back_out(p), a=p)
    out = "she has not even started..." if t < ta - 0.6 else "#@!? ... fish ... ???"
    text(c, out, 1430, 540, font("extrabold", 56 if t >= ta - 0.6 else 44), 1.0, color="gold" if t >= ta - 0.6 else "cream")
    big_text(c, "BLOCKED BY... ANIMALS", 1430, 300, 60, span(t, T(TW, "block") - 0.3, T(TW, "block") + 0.3), "gold")
    draw_kr(c, 1700, 1040, 0.45, "neutral", t)


def s_stanford(c, t, t0):
    explainer_bg(c, t)
    brain_side(c, 600, 540, 1.1)
    implant(c, 560, 470, 1.0, t, a=span(t, T(TW, "implants") - 0.3, T(TW, "implants") + 0.3))
    implant(c, 700, 520, 0.8, t, a=span(t, T(TW, "implants") - 0.1, T(TW, "implants") + 0.5))
    paper(c, 1400, 360, 1.0, "Stanford", "Cell · 2025", color="plum", rot=-2, a=span(t, t0, t0 + 0.5))
    tc = T(TW, "counting")
    for i in range(3):
        p = span(t, tc - 0.6 + i * 0.4, tc + i * 0.4)
        if p > 0:
            big_text(c, f"{i + 1}...", 900 + i * 220, 360 - 120 * p, 70, p, MACHINE)
    big_text(c, "IMAGINED WORDS TURNED INTO TEXT", 1400, 760, 52, span(t, T(TW, "imagined") - 0.2, T(TW, "saying") + 0.2), "cream")
    src("NINDS / Stanford Medicine, Aug 2025")(c, t, t0)


def s_password(c, t, t0):
    explainer_bg(c, t)
    tp, tu = T(TW, "password"), T(TW, "unlock")
    mind_head(c, 640, 580, 1.0, t, glow_a=0.5 + 0.5 * span(t, tu, tu + 0.4))
    padlock(c, 620, 420, 1.0, span(t, tu - 0.1, tu + 0.4), t)
    bubble(c, 1320, 360, 640, 160, "a phrase only you think", span(t, T(TW, "phrase") - 0.2, T(TW, "phrase") + 0.3),
           color="#BFEAF2", size=42)
    big_text(c, "A PASSWORD FOR YOUR MIND", 1320, 760, 56, span(t, tp - 0.2, tp + 0.4), "gold")


def s_yours(c, t, t0):
    explainer_bg(c, t, tint="magenta")
    ty = T(TW, "yours")
    mind_head(c, 640, 560, 1.1, t, read=True)
    machine_eye(c, 1440, 470, 220, 1.0, t, look=-1.0)
    for i in range(8):                                       # scan lines from the eye to the head
        p = span(t, ty - 0.6 + i * 0.05, ty)
        if p > 0:
            c.drawLine(1240, 470, 840, 330 + i * 40, paint(MACHINE, 0.25 * p, stroke=3))
    big_text(c, "WHO GETS TO READ YOURS?", W / 2, 960, 66, span(t, T(TW, "who") - 0.2, ty + 0.2), "cream")


def s_tiles(c, t, t0):
    explainer_bg(c, t)
    tn = T(TW, "twentynine")
    big_text(c, "30 BRAIN-WAVE GADGET COMPANIES", W / 2, 120, 54, span(t, T(TW, "thirty") - 0.3, T(TW, "thirty") + 0.3), "cream")
    for i in range(30):
        x = 285 + (i % 10) * 150
        y = 300 + (i // 10) * 175
        p = span(t, T(TW, "review") - 0.3 + i * 0.02, T(TW, "review") + i * 0.02)
        flip = span(t, tn - 0.3 + i * 0.03, tn + i * 0.03) if i != 17 else 0.0
        r = skia.RRect.MakeRectXY(skia.Rect(x - 65, y - 75, x + 65, y + 75), 18, 18)
        c.drawRRect(r, paint("coral" if flip > 0.5 else "#5A4A7A", p))
        if p > 0:
            padlock(c, x, y + 10, 0.32, 1.0 if flip > 0.5 else 0.0, t, color="cream" if flip > 0.5 else "#8C7AA8")
    big_text(c, "29 / 30", W / 2, 860, 120, span(t, tn - 0.2, tn + 0.3), "gold")
    text(c, "no meaningful limits", W / 2, 940, font("bold", 40), span(t, T(TW, "limits") - 0.3, T(TW, "limits")))
    src("Neurorights Foundation, April 2024")(c, t, t0)


def s_colorado(c, t, t0):
    explainer_bg(c, t)
    tc = T(TW, "colorado")
    r = us_map(c, 760, 560, 18, hl=span(t, tc - 0.2, tc + 0.4), t=t)
    big_text(c, "COLORADO · 2024", 1500, 420, 60, span(t, tc - 0.2, tc + 0.4), "gold")
    text(c, "first US state to protect", 1500, 520, font("bold", 40), span(t, T(TW, "first") - 0.2, T(TW, "first") + 0.4))
    text(c, "brain data by law", 1500, 580, font("bold", 40), span(t, T(TW, "law") - 0.4, T(TW, "law")))


def s_file(c, t, t0):
    tf, ty = T(TW, "five"), T(TW, "now")
    data_file(c, 620, 560, 1.0, span(t, tf - 0.3, ty + 0.6), t)
    pill(c, 1400, 380, 1.1, "TODAY: FOCUS · SLEEP", "teal")
    p = span(t, tf - 0.4, tf + 0.3)
    if p > 0:
        pill(c, 1400, 620, 1.1, "+5 YEARS: ?", "coral")


# ---------------------------------------------------------------- BACK ON THE TRAIN
def s_quiet(c, t, t0):
    tq = T(BK, "quiet")
    carriage(c, t, quiet=span(t, T(BK, "hundred") - 0.3, tq + 0.6))
    mind_head(c, 520, 560, 1.1, t, glow_a=1 - 0.8 * span(t, tq - 0.5, tq + 1.0), ring=1 - span(t, tq - 0.5, tq + 1.0))
    if t > T(BK, "yours") - 1.5:
        big_text(c, "STILL ONLY YOURS.", W / 2 + 300, 200, 70, span(t, T(BK, "yours") - 0.4, T(BK, "yours") + 0.2), "cream")
        big_text(c, "FOR NOW.", W / 2 + 300, 300, 60, span(t, T(BK, "for", 2) - 0.2, T(BK, "now") + 0.2), "gold")
    if t > T(BK, "gift") - 0.4:
        draw_kr(c, 1700, 1040, 0.5, "neutral", t)


def s_subscribe(c, t, t0):
    ts = T(BK, "subscribe")
    p = span(t, ts - 0.3, ts + 0.2)
    if p > 0:
        pill(c, W / 2, 960, 1.8 + 0.2 * back_out(p), "SUBSCRIBE", "coral")


def s_tease_art(c, t, t0):
    p = span(t, t0 + 0.2, t0 + 0.8)
    animal(c, "cat", 760, 700, 1.6 * back_out(p) if p > 0 else 0.01, a=p)
    bubble(c, 1120, 560, 300, 140, "?", p, color="#BFEAF2", size=80)


def eye_overlay(c, t, t0):
    machine_eye(c, 1500, 420, 160, span(t, t0, t0 + 0.4), t, look=-1.0)
    big_text(c, "SO IT CAN READ YOU", W / 2, 960, 66, span(t, T(M1, "so", 2) - 0.1, T(M1, "you", 2) + 0.3), "cream")


def one_in_twenty(c, t, t0):
    p = span(t, T(D1, "one", 2) - 0.3, T(D1, "twenty") + 0.2)
    marker = paint("coral", p, stroke=10)
    c.drawCircle(1020, 520, 120, marker)
    label("ALMOST HALF OF ALL LIES", t0, y=140, size=62)(c, t, t0)
    label("COME FROM 1 PERSON IN 20", T(D1, "one", 2) - 0.3, y=960, size=70, color="gold")(c, t, t0)


def only_yours(c, t, t0):
    big_text(c, "STILL ONLY YOURS.", W / 2, 420, 90, span(t, T(BK, "yours") - 0.4, T(BK, "yours") + 0.2), "cream")
    big_text(c, "FOR NOW.", W / 2, 560, 80, span(t, T(BK, "for", 2) - 0.2, T(BK, "now") + 0.2), "gold")


# ---------------------------------------------------------------- the list
def SHOTS():
    return [
        (0.0, s_cold, "cut"),
        (at(HK, "can", -0.4), layer(clip("train_phone", start=2.0), dim(0.25),
                                    thoughts_over([(960, 250)], T(HK, "read"))), "cut"),
        (at(HK, "boss", -0.3), layer(clip("boss_meeting", start=1.0), thoughts_over([(880, 300), (1560, 260)], T(HK, "boss"))), "cut"),
        (at(HK, "partner", -0.3), layer(clip("couple_sofa", start=2.0), thoughts_over([(640, 330), (930, 430)], T(HK, "partner"))), "cut"),
        (at(HK, "so", -0.2), s_why_gone, "cut"),
        # MINUTE ONE
        (B(M1) - 0.5, card("MINUTE ONE", "The noise"), "fade"),
        (at(M1, "you", -0.2), layer(clip("metro_crowd"), label("A PACKED TRAIN", T(M1, "train") - 0.3, y=120)), "fade"),
        (at(M1, "not", -0.3), s_roar, "cut"),
        (at(M1, "youve", -0.3), layer(clip("tokyo_street", start=2.0), dim(0.55), s_myth), "cut"),
        (at(M1, "researchers", -0.2), layer(clip("brain_scan_screen", start=8.0), dim(0.62), s_queens), "cut"),
        (at(M1, "i", -0.2), s_calc, "cut"),
        (at(M1, "but", -0.2), s_eye, "cut"),
        (at(M1, "not", -0.3, n=2), layer(clip("metro_crowd", push=(1.06, 1.12)), dim(0.45), eye_overlay), "cut"),
        # HOUR ONE
        (B(H1) - 0.5, card("HOUR ONE", "The office"), "fade"),
        (at(H1, "your", -0.2), layer(clip("boss_meeting", start=3.0), great_idea), "fade"),
        (at(H1, "his", -0.3), layer(clip("meeting", start=4.0), dim(0.2), scrambled), "cut"),
        (at(H1, "because", -0.2), layer(clip("meeting", start=10.0), dim(0.6), s_badly), "cut"),
        (at(H1, "study", -0.8), layer(clip("couple_walk"), label("TOGETHER FOR YEARS", T(H1, "together") - 0.2, y=980, size=56)), "cut"),
        (at(H1, "they", -0.2), s_meme1, "cut"),
        # DAY ONE
        (B(D1) - 0.6, card("DAY ONE", "The lies"), "fade"),
        (at(D1, "now", -0.2), layer(clip("family_dinner", start=8.0), label("YOU HEAR EVERY LIE", T(D1, "lie") - 0.4, y=120)), "fade"),
        (at(D1, "in", -0.2), s_detective, "cut"),
        (at(D1, "reality", -0.3), s_meme2, "cut"),
        (at(D1, "but", -0.2), s_crowd, "cut"),
        (at(D1, "almost", -0.2), layer(clip("tokyo_street", start=12.0), dim(0.35), one_in_twenty), "cut"),
        (at(D1, "by", -0.2), layer(clip("family_dinner", start=40.0), label("WHO ONLY PRETENDED TO LOVE YOUR COOKING", T(D1, "pretended") - 0.4, y=980, size=48)), "cut"),
        (at(D1, "if", -0.2), layer(clip("smile_close", start=2.0), s_like), "cut"),
        (at(D1, "whose", -0.3), layer(clip("family_dinner", start=60.0), dim(0.55),
                                      comment_prompt("Whose mind scares you most?", T(D1, "whose"), bg=lambda c, t: None)), "cut"),
        # WEEK ONE
        (B(W1) - 0.6, card("WEEK ONE", "The world"), "fade"),
        (at(W1, "the", -0.2), layer(clip("tokyo_street", start=8.0), dim(0.3), s_world), "fade"),
        (at(W1, "job", -0.3), layer(clip("interview", start=1.0), label("INTERVIEWS STOP WORKING", T(W1, "interviews") - 0.3, y=120)), "cut"),
        (at(W1, "every", -0.2), layer(clip("boss_meeting", start=6.0), label("SALARY TALK: 1 MINUTE", T(W1, "salary") - 0.3, y=120)), "cut"),
        (at(W1, "poker", -0.3), layer(clip("poker_photo"), label("POKER PLAYERS WON'T SIT ACROSS FROM YOU", T(W1, "poker") - 0.1, y=980, size=50)), "cut"),
        (at(W1, "and", -0.2), layer(clip("couple_silent", start=0.0), label("THEY THINK CAREFULLY AROUND YOU", T(W1, "carefully") - 0.4, y=980, size=52)), "cut"),
        (at(W1, "which", -0.3), s_curtains, "cut"),
        # TWIST (hard silence before it)
        (B(TW) - 2.3, s_not_whatif, "cut"),
        (at(TW, "in", -0.3), layer(clip("mri_slide", start=0.5), label("UNIVERSITY OF TEXAS · 2023", T(TW, "texas") - 0.4, y=120)), "fade"),
        (at(TW, "each", -0.3), layer(clip("mri_test", start=3.0), dim(0.55), s_texas_proof), "cut"),
        (at(TW, "then", -0.2), layer(clip("brain_scan_screen", start=2.0), label("BRAIN ACTIVITY TURNED INTO SENTENCES", T(TW, "sentences") - 0.5, y=980, size=56)), "cut"),
        (at(TW, "one", -0.3), s_decoder, "cut"),
        (at(TW, "and", -0.3), s_animals, "cut"),
        (at(TW, "twentyfive", -0.8), s_stanford, "cut"),
        (at(TW, "so", -0.2), s_password, "cut"),
        (at(TW, "real", -0.4), s_yours, "cut"),
        (at(TW, "headbands", -0.3), layer(clip("headphones_v", start=1.0, focus=0.4), label("SOLD ONLINE TODAY", T(TW, "online") - 0.4, y=980)), "cut"),
        (at(TW, "review", -0.6), s_tiles, "cut"),
        (at(TW, "same", -0.6), s_colorado, "cut"),
        (at(TW, "today", -0.2), layer(clip("headphones_v", start=6.0, focus=0.4), dim(0.55), s_file), "cut"),
        # BACK ON THE TRAIN
        (B(BK) - 0.4, layer(clip("hand_hold_v", start=1.0, focus=0.5), dim(0.35), label("BUILT FOR PEOPLE WHO CAN BARELY SPEAK", T(BK, "speak") - 0.5, y=980, size=50)), "fade"),
        (at(BK, "so", -0.2), layer(clip("nurse", start=2.0), label("TO TALK TO THEIR FAMILIES AGAIN", T(BK, "families") - 0.5, y=980, size=54)), "cut"),
        (at(BK, "back", -0.3), s_quiet, "fade"),
        (at(BK, "maybe", -0.3, n=2), layer(clip("city_crowd", start=0.0), dim(0.5), only_yours), "fade"),
        (T(BK, "would") - 1.1, layer(clip("couple_sofa", start=9.0), dim(0.5),
                                    comment_prompt("Would you switch it on? YES or NO", T(BK, "would") - 0.5, bg=lambda c, t: None), s_subscribe), "cut"),
        (T(BK, "time") - 0.6, layer(tease("NEXT: What if we could finally understand animals?"), s_tease_art), "fade"),
        (E(BK) + 0.3, end_screen(), "fade"),
    ]
