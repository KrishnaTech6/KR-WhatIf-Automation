"""Shot list for 'What If You Never Felt Tired Again?' (style: atlas + real footage).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E."""
from art import *  # noqa: F401,F403

HK, N1, N3, N5, N11, TW, HM = "hook", "night_one", "night_three", "night_five", "night_eleven", "the_twist", "home"


def lift(k=0.35):
    """Brighten a dark clip (exposure gain 1 / (1 - k)); goes right after the clip in layer()."""
    def f(c, t, t0):
        g = int(255 * k); p = skia.Paint(Color=skia.Color(g, g, g)); p.setBlendMode(skia.BlendMode.kColorDodge); c.drawRect(skia.Rect(0, 0, W, H), p)
    return f


def answers(items, when, y=800, gap=300, s=1.7):
    """Tappable-looking answers popping up under a comment card: (text, colour)."""
    def f(c, t, t0):
        for i, (lab, col_) in enumerate(items):
            w = when[i] if isinstance(when, (list, tuple)) else when + i * 0.14
            k = back_out(span(t, w - 0.05, w + 0.25))
            if k > 0:
                c.save(); c.translate(W / 2 + (i - (len(items) - 1) / 2) * gap, y); c.scale(k, k); pill(c, 0, 0, s, lab, col_); c.restore()
    return f


# ---------------------------------------------------------------- HOOK
def s_fridge0(c, t, t0):
    """Frame 0: from inside the fridge at 4 AM: KR, very pleased, has just stood his phone next to the milk."""
    fridge_scene(c, W, H, t, buzz=1.0 if 0.9 < t < 1.7 else 0.0)
    label("NIGHT 11. NO SLEEP.", -1, x=W / 2, y=112, size=70, color="gold")(c, t, t0)


def tally(c, t, t0):
    """Eleven nights as moons, lighting up on 'eleven nights'."""
    a = T(HK, "eleven") - 0.5
    p0 = span(t, t0, t0 + 0.4)
    c.drawRRect(rr(300, 800, 1620, 970, 34), paint("space", 0.72 * p0))
    for i in range(11):
        k = back_out(span(t, a + i * 0.085, a + i * 0.085 + 0.25))
        x = 390 + i * 114
        c.drawCircle(x, 885, 40, paint("#4A3488", 0.7 * p0))
        if k > 0:
            c.drawCircle(x, 885, 46 * k, soft("gold", 0.5, 14)); st(c, "moon", x, 885, 82, border=0, k=k)


def s_doze(c, t, t0):
    explainer_bg(c, t)
    td = T(HK, "dozed")
    awake_head(c, 640, 560, 1.32, t, off=(1, 2, 8), p=span(t, td - 0.1, td + 0.5))
    big_text(c, "EYES: OPEN", 1410, 440, 76, span(t, T(HK, "small") - 0.2, T(HK, "small") + 0.3), "cream")
    big_text(c, "THIS PART: ASLEEP", 1410, 570, 76, span(t, td, td + 0.4), ICE)
    if t > td:
        p = ease(span(t, td, td + 0.5)); c.drawLine(1010, 545, 1010 - 322 * p, 545 - 138 * p, paint(ICE, 0.95, stroke=6)); c.drawCircle(1010 - 322 * p, 545 - 138 * p, 11, paint(ICE))


def night_card(value, name, draw):
    """Chapter card with a small lit scene inside the dashed ring."""
    base = card(value, name)

    def f(c, t, t0):
        base(c, t, t0)
        p = back_out(span(t, t0 + 0.15, t0 + 0.6))
        if p > 0:
            glow(c, W / 2, 330, 260, "gold", 0.3 * min(1, p)); c.save(); c.translate(W / 2, 330); c.scale(p, p); draw(c, t); c.restore()
    f.kind = "card"
    return f


# ---------------------------------------------------------------- NIGHT ONE
def s_sand(c, t, t0):
    explainer_bg(c, t, "magenta")
    f = 0.08 + 0.72 * ease(span(t, T(N1, "piles"), T(N1, "sleepy", 2) + 0.4))
    sand_brain(c, W / 2, 600, 560, t, f)
    big_text(c, "ADENOSINE", W / 2, 170, 96, span(t, T(N1, "adenosine") - 0.15, T(N1, "adenosine") + 0.35), "#D9B8FF")
    for i, (s, x) in enumerate((("MORNING", 330), ("NIGHT", 1590))):
        w = T(N1, "all") if i == 0 else T(N1, "day")
        text(c, s, x, 960, font("bold", 44), span(t, w - 0.3, w + 0.2), color="sand")
    sa = span(t, T(N1, "all") - 0.3, T(N1, "all") + 0.2); c.drawCircle(330, 860, 38, paint("gold", sa))
    for k in range(10):
        an = k * math.tau / 10 + t * 0.2; c.drawLine(330 + math.cos(an) * 50, 860 + math.sin(an) * 50, 330 + math.cos(an) * 68, 860 + math.sin(an) * 68, paint("gold", sa, stroke=8))
    st(c, "moon", 1590, 860, 100, border=0, a=span(t, T(N1, "day") - 0.3, T(N1, "day") + 0.2))


def s_curtain(c, t, t0):
    """Coffee slides in front of the pile; behind it, the pile keeps growing."""
    explainer_bg(c, t, "magenta")
    th, ts = T(N1, "hides"), T(N1, "still")
    grow = 0.62 + 0.26 * span(t, ts - 0.4, T(N1, "feel") + 0.5)
    sand_brain(c, 960, 590, 560, t, grow)
    slide = ease(span(t, th - 0.5, th + 0.2)) * (1 - 0.34 * ease(span(t, T(N1, "in", 3) - 0.2, ts)))
    x0 = -1520 + slide * 1520
    c.drawRRect(rr(x0 + 480, 210, x0 + 1440, 960, 40), paint("#3B2116", 0.97))
    c.drawRRect(rr(x0 + 480, 210, x0 + 1440, 960, 40), paint("gold", 0.8, stroke=6))
    st(c, "cup", x0 + 960, 560, 420, border=0)
    text(c, "HIDDEN FOR A FEW HOURS", x0 + 960, 890, font("extrabold", 52), 1 - span(t, T(N1, "in", 3) - 0.2, ts))
    big_text(c, "STILL PILING UP", W / 2, 150, 88, span(t, ts, ts + 0.4), "#D9B8FF")
    big_text(c, "YOU JUST CAN'T FEEL IT", W / 2, 1040, 60, span(t, T(N1, "just", 3), T(N1, "just", 3) + 0.4), "gold")


def s_months(c, t, t0):
    """8 h x 365 = 122 whole days = 4 calendar pages."""
    explainer_bg(c, t, "teal")
    tf = T(N1, "four")
    for i, m in enumerate(("+1", "+2", "+3", "+4")):
        p = back_out(span(t, tf - 0.35 + i * 0.16, tf + 0.05 + i * 0.16))
        if p <= 0:
            continue
        x = 390 + i * 380
        c.save(); c.translate(x, 580); c.scale(p, p); c.rotate((-3, 2, -2, 3)[i])
        c.drawRRect(rr(-156, -196, 156, 204, 22), soft("space", 0.6, 16)); c.drawRRect(rr(-160, -200, 160, 200, 22), paint("cream"))
        c.drawRRect(rr(-160, -200, 160, -116, 22), paint("teal")); c.drawRect(skia.Rect(-160, -140, 160, -116), paint("teal"))
        text(c, "MONTH " + m[1], 0, -142, font("extrabold", 40), 1.0)
        for d in range(30):
            q = span(t, tf + i * 0.16 + d * 0.02, tf + i * 0.16 + d * 0.02 + 0.15)
            c.drawCircle(-115 + (d % 6) * 46, -72 + (d // 6) * 55, 15, paint("gold" if q > 0 else "#CFC7E6", 1.0))
        c.restore()
    big_text(c, "4 EXTRA MONTHS A YEAR", W / 2, 200, 88, span(t, tf, tf + 0.4), "gold")
    text(c, "8 hours × 365 nights = 122 full days", W / 2, 930, font("bold", 48), span(t, T(N1, "months") - 0.1, T(N1, "months") + 0.4), color="sand")


def send(c, t, t0):
    """Something silly: one tap on SEND."""
    ts = T(N1, "silly"); p = back_out(span(t, T(N1, "because") - 0.1, T(N1, "because") + 0.3)); hit = span(t, ts - 0.05, ts + 0.1) * (1 - 0.6 * span(t, ts + 0.1, ts + 0.3))
    if p <= 0:
        return
    c.save(); c.translate(540, 420); c.scale(p, p)
    c.drawRRect(rr(-400, -190, 400, 210, 34), soft("space", 0.7, 18)); c.drawRRect(rr(-400, -190, 400, 210, 34), paint("cream"))
    text(c, "To: Boss", -350, -110, font("bold", 44), align="left", color="#4A3488"); text(c, "Here's the file!", -350, -30, font("extrabold", 58), align="left", color=INK)
    c.save(); c.translate(230, 110); c.scale(1 - 0.12 * hit, 1 - 0.12 * hit); c.drawRRect(rr(-130, -52, 130, 52, 52), paint("coral" if t < ts else "teal")); text(c, "SEND" if t < ts else "SENT", 0, 18, font("extrabold", 50)); c.restore()
    c.drawCircle(300, 150, 34 + 60 * hit, paint("coral", 0.5 * (1 - hit) if t > ts - 0.05 else 0.0, stroke=8))
    text(c, "3:58 AM", -350, 140, font("extrabold", 58), align="left", color="#B23A2A"); c.restore()


def s_think(c, t, t0):
    """What would you do with four months? Guitar, a trip, a cricket bat."""
    explainer_bg(c, t, "teal")
    draw_kr(c, W / 2, 1010, 1.75, "thinking", t)
    a0 = T(N1, "would")
    thought(c, 440, 420, 170, back_out(span(t, a0 - 0.2, a0 + 0.15)), lambda k: plectrum_guitar(k, -30, 24, 0.62))
    thought(c, 1480, 420, 170, back_out(span(t, a0 + 0.35, a0 + 0.7)), lambda k: (k.drawCircle(0, 0, 150, paint("#8ED0F0")), k.drawCircle(70, -70, 34, paint("gold")), k.drawPath(skia.Path().moveTo(-140, 60).lineTo(-40, -70).lineTo(30, 20).lineTo(70, -20).lineTo(140, 60).close(), paint("#3F7F5B")), k.drawPath(skia.Path().moveTo(-66, -36).lineTo(-40, -70).lineTo(-14, -36).close(), paint("cream"))))
    thought(c, 960, 210, 150, back_out(span(t, a0 + 0.7, a0 + 1.05)), lambda k: (k.save(), k.rotate(35), k.drawRRect(rr(-28, -40, 28, 110, 14), paint("#E0B06A")), k.drawLine(0, -110, 0, -40, paint("#5B3A2A", stroke=16)), k.restore(), k.drawCircle(66, 40, 24, paint("#C0392B"))))


# ---------------------------------------------------------------- NIGHT THREE
def boss_ping(c, t, t0):
    p = back_out(span(t, T(N3, "boss") - 0.1, T(N3, "boss") + 0.3))
    if p > 0:
        c.save(); c.translate(500, 230); c.scale(p, p)
        c.drawRRect(rr(-420, -110, 420, 110, 34), paint("space", 0.9)); c.drawRRect(rr(-420, -110, 420, 110, 34), paint("coral", stroke=5))
        c.drawCircle(-330, 0, 52, paint("coral")); text(c, "B", -330, 20, font("extrabold", 58))
        text(c, "Boss", -250, -22, font("extrabold", 46), align="left"); text(c, "Oh good, you're awake.", -250, 46, font("semibold", 46), align="left", color="sand"); c.restore()


def s_week(c, t, t0):
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.45))
    days = ("MON", "TUE", "WED", "THU", "FRI")
    tm, t5 = T(N3, "midnight"), T(N3, "five")
    c.drawRRect(rr(190, 210, 1730, 900, 30), paint("#170E33", 0.95)); c.drawRRect(rr(190, 210, 1730, 900, 30), paint("teal", 0.7, stroke=4))
    for i, d in enumerate(days):
        x = 344 + i * 308
        fri = i == 4
        hl = span(t, T(N3, "friday") - 0.1, T(N3, "friday") + 0.3) if fri else 0
        if fri:
            c.drawRRect(rr(x - 146, 224, x + 146, 886, 20), paint("coral", 0.22 * hl))
        text(c, d, x, 290, font("extrabold", 52), 1.0, color="gold" if fri else "cream")
        if i:
            c.drawLine(x - 154, 230, x - 154, 880, paint("cream", 0.15, stroke=3))
        c.drawRRect(rr(x - 124, 650, x + 124, 860, 14), paint("#4A3488")); text(c, "9 to 6", x, 770, font("bold", 38), 0.8)
    for when, y, lab in ((tm, 322, "12 AM"), (t5, 478, "5 AM")):
        p = back_out(span(t, when - 0.1, when + 0.25))
        if p > 0:
            c.save(); c.translate(344 + 4 * 308, y + 60); c.scale(p, p)
            c.drawRRect(rr(-128, -62, 128, 62, 16), paint("coral")); text(c, lab, 0, -4, font("extrabold", 48)); text(c, "MEETING", 0, 40, font("bold", 30)); c.restore()


def invites(c, t, t0):
    """Invites keep landing on KR, none of them says sorry."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.25))
    kr("worried", x=430, y=1080, s=1.35)(c, t, t0)
    a0 = T(N3, "nobody") - 0.6
    for i, (h_, l_) in enumerate((("12:00 AM", "Quick sync"), ("5:00 AM", "Early catch-up"), ("2:30 AM", "Small thing, 1 hour"), ("3:45 AM", "Since you're up..."))):
        p = back_out(span(t, a0 + i * 0.7, a0 + i * 0.7 + 0.3))
        if p <= 0:
            continue
        c.save(); c.translate(1240 + i * 36, 240 + i * 170); c.scale(p, p); c.rotate((-3, 2, -2, 3)[i])
        c.drawRRect(rr(-400, -72, 400, 72, 20), soft("space", 0.6, 14)); c.drawRRect(rr(-400, -72, 400, 72, 20), paint("cream")); c.drawRRect(rr(-400, -72, -376, 72, 10), paint("coral"))
        text(c, h_, -340, 18, font("extrabold", 52), align="left", color=INK); text(c, l_, -60, 16, font("semibold", 40), align="left", color="#4A3488"); c.restore()
    label("NOBODY SAYS SORRY", T(N3, "sorry") - 0.1, x=W / 2, y=1010, size=64, color="gold")(c, t, t0)


def paper90(c, t, t0):
    """The 90-hour week as a proof card over the night office."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.5))
    p = ease_out(span(t, t0 + 0.1, t0 + 0.6)); tn = T(N3, "ninetyhour")
    c.save(); c.translate(W / 2, 540 + (1 - p) * 400); c.rotate(-2)
    c.drawRRect(rr(-560, -300, 560, 300, 14), paint("cream", p)); c.drawRect(skia.Rect(-500, -240, 500, -232), paint(INK, p))
    text(c, "INDIA  ·  JANUARY 2025", 0, -190, font("bold", 34), p, color=INK)
    q = back_out(span(t, tn - 0.15, tn + 0.15))
    if q > 0:
        c.save(); c.translate(0, 0); c.scale(q, q); text(c, "90 HOURS A WEEK", 0, 30, font("extrabold", 104), p, color="#B23A2A"); c.restore()
    text(c, "asked for by the head of one of India's biggest companies", 0, 150, font("semibold", 33), p, color=INK)
    c.restore()


def s_taken(c, t, t0):
    """KR hugs four calendar pages; the boss's hand slides them away."""
    explainer_bg(c, t, "magenta")
    tg, th = T(N3, "gone"), T(N3, "has")
    pull = ease(span(t, tg - 0.2, th + 0.3))
    for i in range(4):
        x, y = 780 + i * 185 + pull * 300, 560 - i * 12
        c.save(); c.translate(x, y); c.rotate(-8 + i * 5)
        c.drawRRect(rr(-120, -150, 120, 150, 18), paint("cream")); c.drawRRect(rr(-120, -150, 120, -86, 18), paint("teal")); text(c, "MONTH", 0, -104, font("extrabold", 38)); text(c, str(i + 1), 0, 70, font("extrabold", 130), color=INK); c.restore()
    hx = 1760 - 60 * pull + 300 * (1 - span(t, tg - 0.5, tg))
    c.drawLine(hx, 560, hx + 1200, 470, paint("#20304E", stroke=170)); c.drawLine(hx - 10, 562, hx + 70, 556, paint("cream", stroke=150))
    c.drawCircle(hx - 70, 566, 78, paint(SKIN))
    for k in range(4):
        c.drawLine(hx - 90, 520 + k * 34, hx - 200, 516 + k * 36, paint(SKIN, stroke=34))
    draw_kr(c, 480, 960, 1.35, "worried" if pull > 0.25 else "happy", t)
    big_text(c, "YOUR 4 MONTHS", 960, 180, 88, span(t, T(N3, "four", 2) - 0.2, T(N3, "four", 2) + 0.2) * (1 - span(t, th - 0.2, th)), "gold")
    big_text(c, "YOUR BOSS'S 4 MONTHS", 960, 180, 88, span(t, th - 0.05, th + 0.35), "coral")


# ---------------------------------------------------------------- NIGHT FIVE
def nightgrade(c, t, t0):
    c.drawRect(skia.Rect(0, 0, W, H), paint("#0B1238", 0.52)); glow(c, 1500, 150, 700, "gold", 0.12)


def s_friends(c, t, t0):
    """You and three friends racing through the city at night; you pull ahead without trying."""
    night_sky(c, W, H, t); glow(c, 330, 210, 300, "cream", 0.25); st(c, "moon", 330, 210, 150, border=0)
    for lay, (sp, col_, hh) in enumerate(((40, "#1E1244", 420), (90, "#160C34", 290))):
        for i in range(-1, 15):
            x = i * 160 - (t * sp) % 160; k = int(i + (t * sp) // 160); bh = hh * (0.55 + 0.45 * rng(k, 3 + lay))
            c.drawRect(skia.Rect(x, 800 - bh, x + 138, 800), paint(col_))
            if rng(k, 8 + lay) > 0.5:
                c.drawRect(skia.Rect(x + 40, 800 - bh - 40, x + 98, 800 - bh), paint(col_))            # water tank
            for r_ in range(int(bh // 60)):
                for q in range(3):
                    if rng(k * 31 + r_ * 7 + q, 5 + lay) > 0.62:
                        c.drawRect(skia.Rect(x + 18 + q * 40, 800 - bh + 18 + r_ * 60, x + 38 + q * 40, 800 - bh + 46 + r_ * 60), paint("gold", 0.75))
    road(c, 800, t, 1.2)
    p = ease(span(t, t0, t0 + 2.6))
    for i, (x, sl, col_) in enumerate(((250, 0.75, "#7C6BA8"), (560, 0.6, "#6D9F4B"), (850, 0.5, "#C0563B"))):
        cyclist(c, x - 60 * p, 905 + (i % 2) * 46, 0.92, t + i * 0.37, jersey=col_, speed=0.9, slump=sl)
    cyclist(c, 1080 + 380 * p, 960, 1.12, t, jersey="teal", speed=1.3)
    label("YOU", T(N5, "race"), x=1215 + 380 * p, y=310, size=62, color="gold")(c, t, t0)


def s_inject(c, t, t0):
    sunset(c); hills(c, t, 700); road(c, 860, t, 0.7)
    ti, tb = T(N5, "injection"), T(N5, "block")
    sig = span(t, t0 + 0.2, t0 + 0.8)
    cyclist(c, 760, 930, 1.5, t, signal=sig, gate=ease(span(t, tb - 0.2, tb + 0.35)), speed=0.8)
    p = span(t, ti - 0.1, ti + 0.4)
    if p > 0 and t < tb + 0.2:                                            # needle to the lower back
        o = (1 - ease(p)) * 260
        c.save(); c.translate(664 - o, 418 - o * 0.35); c.rotate(20)
        c.drawLine(-120, 0, 0, 0, paint("cream", stroke=6)); c.drawRRect(rr(-330, -30, -120, 30, 8), paint("#BFE9FF", 0.9)); c.drawRRect(rr(-330, -30, -230 + 60 * p, 30, 8), paint("teal"))
        c.drawLine(-400, 0, -330, 0, paint("cream", stroke=14)); c.drawLine(-400, -36, -400, 36, paint("cream", stroke=12)); c.restore()
    label("“LEGS ARE TIRED!”", t0 + 0.6, x=1440, y=330, size=56, color="gold", until=tb + 0.1)(c, t, t0)
    label("SIGNAL BLOCKED", tb + 0.1, x=1440, y=330, size=64, color="coral")(c, t, t0)
    src("8 trained cyclists, 5 km · Amann et al., J Physiol, 2009")(c, t, t0)


def s_track(c, t, t0):
    """Same riders, two days: a normal day and the blocked day. The blocked one leads, fades, they finish level."""
    explainer_bg(c, t, "magenta"); hills(c, t, 420, drift=30, col="#2B1753"); c.drawRect(skia.Rect(0, 590, W, H), paint("#150C2E")); hills(c, t, 800, drift=30, col="#34205F", seed=4)
    th, tn, ts = T(N5, "halfway"), T(N5, "nothing"), T(N5, "same")
    x0, x1 = 330, 1540
    a = span(t, t0, ts + 0.2)
    norm_ = 0.10 + 0.86 * a
    lead = 0.17 * math.sin(math.pi * min(1.0, a / 0.98)) if a < 0.98 else 0.0
    half = span(t, th, tn + 0.6)
    for i, (y, lab, col_, pos, slump) in enumerate(((520, "NORMAL DAY", "#7C6BA8", norm_, 0.0), (900, "SIGNAL BLOCKED", "teal", norm_ + lead, half))):
        c.drawRect(skia.Rect(0, y - 6, W, y + 70), paint("#241842")); c.drawRect(skia.Rect(0, y - 6, W, y), paint("gold", 0.5))
        for k in range(8):
            c.drawRRect(rr(120 + k * 240, y + 28, 230 + k * 240, y + 38, 5), paint("cream", 0.35))
        c.drawLine(W * 0.525, y - 6, W * 0.525, y + 70, paint("cream", 0.8, stroke=6))
        for k in range(8):
            c.drawRect(skia.Rect(1790 + (k % 2) * 20, y - 6 + (k // 2) * 19, 1810 + (k % 2) * 20, y + 13 + (k // 2) * 19), paint("cream" if (k + k // 2) % 2 else INK))
        cyclist(c, x0 + (x1 - x0) * pos, y + 24, 0.62, t, jersey=col_, speed=1.0 if i == 0 else 1.3 - 0.75 * slump, slump=slump * 0.9)
        text(c, lab, 60, y - 330 + (90 if i else 90), font("extrabold", 40), 1.0, align="left", color="cream" if i == 0 else "gold")
    text(c, "HALFWAY", W * 0.525, 1010, font("bold", 36), span(t, th - 0.4, th))
    label("LEGS EMPTY", tn - 0.1, x=1010, y=640, size=56, color="coral", until=ts - 0.2)(c, t, t0)
    label("SAME FINISH TIME", ts - 0.1, x=W / 2, y=130, size=72, color="gold")(c, t, t0)


def s_helped(c, t, t0):
    sunset(c); hills(c, t, 640, drift=0); c.drawRect(skia.Rect(0, 760, W, H), paint("#1C1236"))
    te = T(N5, "eight", 2)
    js = ("teal", "coral", "#6D9F4B", "#C99A2E", "#7C6BA8", "#C0563B", "#2A7F9D", "#B0527F")
    for i in range(8):
        row = 0 if i < 4 else 1
        x = 300 + (i % 4) * 440; y = 610 + row * 400
        p = back_out(span(t, t0 + 0.12 + i * 0.15, t0 + 0.42 + i * 0.15))
        if p > 0:
            c.save(); c.translate(x, y); c.scale(p, p); held_rider(c, 0, 0, 0.92, t + i, jersey=js[i]); c.restore()
    label("ALL 8 NEEDED HELP TO STAND", te, x=W / 2, y=140, size=72, color="gold")(c, t, t0)


def s_tank(c, t, t0):
    sunset(c); hills(c, t, 760, drift=0); c.drawRect(skia.Rect(0, 880, W, H), paint("#1C1236"))
    ts, th = T(N5, "save"), T(N5, "home")
    lv = 0.55 - 0.29 * ease(span(t, t0, ts))
    tank(c, 620, 560, 360, 560, lv, t, reserve=span(t, ts - 0.1, ts + 0.4))
    house(c, 1450, 880, 1.7, t)
    p = ease(span(t, ts + 0.3, th))
    pa = paint("teal", 0.95, stroke=14); pa.setPathEffect(skia.DashPathEffect.Make([4, 30], 0))
    c.drawLine(830, 800, 830 + 400 * p, 850, pa)
    label("KEPT FOR GETTING HOME", ts + 0.1, x=W / 2, y=150, size=72, color="gold")(c, t, t0)


def ask(q, when):
    def f(c, t, t0):
        comment_card(c, W / 2, H / 2, 1.3, q, span(t, when, when + 0.6), t)
    return f


def like(c, t, t0):
    tl = T(N5, "leave")
    p = back_out(span(t, tl - 0.15, tl + 0.25))
    if p > 0:
        c.save(); c.translate(1380, 330); c.scale(p, p); pill(c, 40, 0, 1.9, "      LIKE", "coral")
        c.translate(34, -2); c.drawRRect(rr(-118, -8, -92, 38, 6), paint("cream")); th = skia.Path(); th.moveTo(-84, 38); th.lineTo(-84, -6); th.lineTo(-62, -44); th.quadTo(-44, -46, -48, -22); th.lineTo(-52, -8); th.lineTo(-22, -8); th.quadTo(-10, 0, -18, 14); th.lineTo(-28, 38); th.close(); c.drawPath(th, paint("cream")); c.restore()


# ---------------------------------------------------------------- NIGHT ELEVEN
def s_1964(c, t, t0):
    """Eleven days ticking up to 264 hours."""
    explainer_bg(c, t)
    p = ease(span(t, t0 + 0.1, T(N11, "nineteen")))
    d = 11 * p
    for i in range(11):
        an = -math.pi / 2 + i * math.tau / 11
        on = span(d, i, i + 1)
        x, y = 640 + math.cos(an) * 300, 560 + math.sin(an) * 300
        c.drawCircle(x, y, 52, paint("#4A3488")); c.drawCircle(x, y, 52 * on, paint("gold"))
        text(c, str(i + 1), x, y + 16, font("extrabold", 46), 1.0, color=INK if on > 0.5 else "cream")
    text(c, f"{264 * p:.0f}", 640, 580, font("extrabold", 150), 1.0, color="gold"); text(c, "HOURS AWAKE", 640, 650, font("bold", 40))
    ty = T(N11, "nineteen")
    a = span(t, ty - 0.3, ty + 0.2)
    if a > 0:
        c.save(); c.translate(1420, 540); c.rotate(3)
        c.drawRRect(rr(-300, -330, 300, 330, 12), paint("cream", a)); c.drawRRect(rr(-300, -330, 300, -190, 12), paint("teal", a))
        text(c, "SCIENCE FAIR", 0, -238, font("extrabold", 62), a); text(c, "San Diego", 0, -90, font("extrabold", 64), a, color=INK); text(c, "January 1964", 0, -10, font("bold", 50), a, color=INK)
        c.drawLine(-220, 50, 220, 50, paint(INK, 0.4 * a, stroke=4)); text(c, "How long can you", 0, 130, font("semibold", 44), a, color=INK); text(c, "stay awake?", 0, 190, font("semibold", 44), a, color=INK); c.restore()


def forget(c, t, t0):
    """Words fall off his notes."""
    tf = T(N11, "forgetting")
    c.drawRRect(rr(180, 200, 900, 780, 16), paint("cream", 0.95 * span(t, t0, t0 + 0.4)))
    words = ("what day it is", "what I was saying", "where I put it", "why I came here", "what comes next")
    for i, w_ in enumerate(words):
        y = 300 + i * 100; q = span(t, tf - 1.0 + i * 0.28, tf - 0.7 + i * 0.28)
        c.drawLine(240, y + 18, 840, y + 18, paint("#9FB6D6", 0.8, stroke=3))
        text(c, w_, 250, y, font("bold", 50), (1 - 0.35 * q) * span(t, t0, t0 + 0.4), align="left", color=INK)
        if q > 0:
            c.drawLine(240, y - 16, 240 + (text_w(w_, font("bold", 50)) + 24) * ease(q), y - 16, paint("coral", stroke=5))
    label("DAY 5", T(N11, "day"), x=540, y=150, size=76, color="gold")(c, t, t0)


def s_rat_ok(c, t, t0):
    explainer_bg(c, t, "teal")
    rat_reach(c, W, H, t, 0.0, 0.0, 0.0)
    ta = T(N11, "four")
    if t < T(N11, "looked"):
        p = back_out(span(t, ta - 0.2, ta + 0.2))
        if p > 0:
            c.save(); c.translate(1540, 710); c.scale(p, p); clock(c, 0, -20, 100, 4 * span(t, ta, ta + 1.2), 0); c.restore()
            text(c, "4 HOURS PAST BEDTIME", 1540, 872, font("extrabold", 44), min(1, p), color="gold")
    else:
        label("LOOKS COMPLETELY FINE", T(N11, "fine") - 0.1, x=1440, y=760, size=54)(c, t, t0)


def s_cells(c, t, t0):
    """Inside its brain: little groups switch off for a moment, one here, one there."""
    explainer_bg(c, t, "teal")
    ts = T(N11, "switching")
    groups = ((3, 4, 12), (9, 10, 13), (0, 1, 8), (5, 6, 15), (2, 3, 7))
    i = int(max(0, t - ts + 0.3) / 0.95) % len(groups)
    f = (max(0, t - ts + 0.3) / 0.95) % 1
    p = 0.0 if t < ts - 0.3 else min(1, f * 6) * min(1, (1 - f) * 6)
    brain(c, W / 2, 570, 640, t, off=groups[i], p=p)
    big_text(c, "SWITCHING OFF", W / 2, 150, 92, span(t, ts, ts + 0.4), ICE)
    label("the way they do in sleep", T(N11, "way"), x=W / 2, y=1000, size=48)(c, t, t0)


def s_rat_miss(c, t, t0):
    explainer_bg(c, t, "teal")
    tw, tr, tm = T(N11, "wrong"), T(N11, "reached"), T(N11, "missed")
    rat_reach(c, W, H, t, span(t, tw - 0.2, tw + 0.3), ease(span(t, tr - 0.2, tm)), 1.0)
    stamp(c, 1500, 780, "MISSED", span(t, tm, tm + 0.3), "coral", -8)


def knows(c, t, t0):
    """The driver's sleepiness dial works. Yours doesn't."""
    c.drawRRect(rr(90, 170, 830, 700, 40), paint("space", 0.72))
    gauge(c, 460, 540, 290, 0.5 + 0.36 * ease(span(t, t0 + 0.1, T(N11, "know"))) + 0.01 * math.sin(t * 6), "AWAKE", "SLEEPY")
    text(c, "TRUCK DRIVER", 460, 675, font("extrabold", 44), color="gold")


def great(c, t, t0):
    """Your own dial is stuck on AWAKE. And there go the car keys."""
    c.drawRRect(rr(90, 170, 830, 700, 40), paint("space", 0.80))
    gauge(c, 460, 540, 290, 0.10 + 0.008 * math.sin(t * 7), "AWAKE", "SLEEPY"); text(c, "YOU", 460, 675, font("extrabold", 48), color="gold")
    p = back_out(span(t, T(N11, "car") - 0.25, T(N11, "car") + 0.15))
    if p > 0:
        c.save(); c.translate(1480, 560); c.scale(p, p); c.drawCircle(0, 110, 260, paint("space", 0.80)); car_key(c, 0, -10, 1.25, t); c.restore()


def s_drivers(c, t, t0):
    c.drawRect(skia.Rect(0, 0, W, H), paint("deep", 0.72))
    tk = T(N11, "keep")
    for i in range(10):
        on = span(t, tk - 0.2 + (i // 2) * 0.16, tk + 0.1 + (i // 2) * 0.16) if i % 2 == 0 else 0
        driver_icon(c, 330 + (i % 5) * 315, 420 + (i // 5) * 330, 1.45, on, t, i)
    big_text(c, "ABOUT HALF SAY THEY DRIVE SLEEPY", W / 2, 170, 76, span(t, tk, tk + 0.4), "gold")
    src("1,217 truck drivers, 10 Indian cities · SaveLIFE Foundation, 2020")(c, t, t0)


# ---------------------------------------------------------------- THE TWIST
def nights14(c, t, t0):
    ts, tw = T(TW, "six"), T(TW, "two")
    p0 = span(t, t0 + 0.25, t0 + 0.6); p6 = span(t, ts - 0.1, ts + 0.25)
    c.drawRRect(rr(230, 760, 1690, 1000, 34), paint("space", 0.78 * p0))
    text(c, "HEALTHY PEOPLE, 14 NIGHTS", W / 2, 838, font("extrabold", 62), p0 * (1 - p6), color="cream")
    text(c, "6 HOURS IN BED  ×  14 NIGHTS", W / 2, 838, font("extrabold", 62), p6, color="gold")
    for i in range(14):
        k = back_out(span(t, T(TW, "some") + i * 0.2, T(TW, "some") + 0.25 + i * 0.2))
        x = 330 + i * 97
        c.drawCircle(x, 920, 32, paint("#4A3488", 0.8 * p0)); st(c, "moon", x, 920, 66, border=0, k=k)


def s_score(c, t, t0):
    """Test scores slide down night by night until they meet the 'awake all night' line."""
    explainer_bg(c, t)
    tb, ta = T(TW, "end"), T(TW, "all")
    x0, x1, y0, y1 = 300, 1640, 330, 860
    c.drawLine(x0, y0 - 40, x0, y1 + 60, paint("cream", 0.6, stroke=5)); c.drawLine(x0, y1 + 60, x1 + 60, y1 + 60, paint("cream", 0.6, stroke=5))
    big_text(c, "HOW WELL THEY DID ON THE TESTS", W / 2, 180, 62, span(t, t0, t0 + 0.4), "cream")
    pl = span(t, ta - 0.6, ta)
    pa = paint("coral", pl, stroke=8); pa.setPathEffect(skia.DashPathEffect.Make([26, 18], 0)); c.drawLine(x0, y1 - 40, x1 + 60, y1 - 40, pa)
    label("AWAKE ALL NIGHT", ta - 0.5, x=600, y=y1 - 70, size=46, color="coral")(c, t, t0)
    p = 0.16 + 0.84 * ease(span(t, t0 + 0.1, ta - 0.2))
    pts = [(x0 + (x1 - x0) * i / 14, y0 + (y1 - 40 - y0) * (i / 14) ** 0.85 ) for i in range(15)]
    path = skia.Path(); path.moveTo(*pts[0]); n = p * 14
    for i in range(1, 15):
        if n >= i:
            path.lineTo(*pts[i])
        elif n > i - 1:
            f = n - i + 1; path.lineTo(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
    c.drawPath(path, soft("gold", 0.5, 12)); c.drawPath(path, paint("gold", stroke=12))
    for i in range(15):
        if n >= i:
            c.drawCircle(*pts[i], 13, paint("cream"))
    text(c, "NIGHT 1", x0 + 60, y1 + 120, font("bold", 38)); text(c, "NIGHT 14", x1, y1 + 120, font("bold", 38), span(p, 0.8, 1))
    src("Illustration of the trend · 48 people · Van Dongen et al., Sleep, 2003")(c, t, t0)


def s_gauge(c, t, t0):
    explainer_bg(c, t)
    to = T(TW, "only")
    v = 0.5 + 0.06 * math.sin(t * 5) if t < to - 0.3 else 0.5 + (0.24 - 0.5) * back_out(span(t, to - 0.3, to + 0.3))
    gauge(c, W / 2, 760, 430, v, "WIDE AWAKE", "CAN'T STAY UP")
    big_text(c, "HOW SLEEPY ARE YOU?", W / 2, 170, 84, span(t, T(TW, "how") - 0.1, T(TW, "how") + 0.3), "cream")
    big_text(c, "“ONLY A LITTLE.”", W / 2, 1000, 84, span(t, to, to + 0.4), "gold")


def felt_did(c, t, t0):
    """Two dials: how tired they felt, how tired their test scores say they were."""
    for x, title, v0, v1, w in ((330, "HOW THEY FELT", 0.5, 0.17, T(TW, "used") - 0.2), (1590, "HOW THEY DID", 0.5, 0.90, T(TW, "couldnt") - 0.2)):
        k = back_out(span(t, w - 0.5, w - 0.15))
        if k <= 0:
            continue
        c.save(); c.translate(x, 470); c.scale(k, k)
        c.drawRRect(rr(-280, -260, 280, 200, 34), paint("space", 0.86))
        gauge(c, 0, 90, 200, v0 + (v1 - v0) * back_out(span(t, w, w + 0.6)) + 0.006 * math.sin(t * 6), "AWAKE", "SLEEPY")
        text(c, title, 0, -170, font("extrabold", 48), color="gold"); c.restore()


def s_fridge_shut(c, t, t0):
    """'Forget the fridge': the door closes on the night-eleven joke."""
    fridge_scene(c, W, H, t, buzz=0.0)
    k = ease(span(t, T(TW, "forget") - 0.1, T(TW, "minute") + 0.55))
    x = W + 60 - (W + 60) * k                                            # the door swings in from the right
    c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.55 * k))
    lin(c, x, 0, x + 900, 0, ["#CBD3E6", "#8E9ABB"], None, skia.Rect(x, 0, W + 80, H)); c.drawRect(skia.Rect(x, 0, x + 34, H), paint("#EDF1FA"))
    c.drawRRect(rr(x + 110, 300, x + 160, 780, 25), paint("#5D6888"))
    if x < W:
        c.drawRect(skia.Rect(x - 40, 0, x, H), soft("space", 0.5, 20))


_WIN = None


def s_india(c, t, t0):
    """India as a map of lit windows: almost half stay on through the night."""
    global _WIN
    night_sky(c, W, H, t); c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.45))
    k = 30; P = india_map(c, 700, 560, k, a=0.0)
    if _WIN is None:
        from krwi.art import _INDIA
        p = skia.Path()
        for r in _INDIA["outline"]:
            p.moveTo(*P(*r[0])); [p.lineTo(*P(*q)) for q in r[1:]]; p.close()
        pts = [(x, y) for y in range(60, 1070, 21) for x in range(180, 1230, 21) if p.contains(x, y)]
        order = sorted(range(len(pts)), key=lambda i: rng(i, 77)); rank = {i: n / len(pts) for n, i in enumerate(order)}
        _WIN = (p, pts, rank)
    p, pts, rank = _WIN
    c.drawPath(p, paint("#241650")); c.drawPath(p, paint("cream", 0.8, stroke=3))
    ta = T(TW, "almost"); q = span(t, ta - 0.3, ta + 1.2)
    for i, (x, y) in enumerate(pts):
        awake = rank[i] < 0.46
        lit = 1.0 if awake else 1 - span(q, rank[i] * 0.8, rank[i] * 0.8 + 0.2)
        c.drawRect(skia.Rect(x - 6, y - 7, x + 6, y + 7), paint("gold" if awake else "#FFE9A8", 0.25 + 0.75 * lit) if lit > 0.05 else paint("#4A3488", 0.8))
    big_text(c, f"{46 * ease(q):.0f}%", 1520, 520, 190, span(t, ta - 0.3, ta), "gold")
    text(c, "of those who answered sleep", 1520, 610, font("bold", 46), span(t, ta + 0.3, ta + 0.7)); text(c, "under 6 hours unbroken", 1520, 670, font("bold", 46), span(t, ta + 0.5, ta + 0.9))
    src("19,998 answers · LocalCircles, 2026", x=1230)(c, t, t0)


# ---------------------------------------------------------------- HOME
def one_day(c, x, y, r, t, start, until, sleep=None):
    """The empty 24-hour ring, labelled, until the number is spoken."""
    a = span(t, start, start + 0.35)
    if t >= until or a <= 0:
        return
    c.drawCircle(x, y, r, paint("#120A28", 0.8 * a)); c.drawCircle(x, y, r, paint("#6B5A9C", 0.9 * a, stroke=r * 0.17))
    text(c, "ONE DAY", x, y + 4, font("extrabold", r * 0.26), a); text(c, "24 hours", x, y + r * 0.26, font("bold", r * 0.16), a, color="sand")
    if sleep is not None:
        q = span(t, sleep, sleep + 0.4); c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), -90, max(0.01, 10.5 * q), False, paint("gold", q, stroke=r * 0.17, cap=skia.Paint.kButt_Cap))


def s_forty(c, t, t0):
    """Same bird, now at night: a sliver of the 24-hour ring is sleep."""
    night_sky(c, W, H, t); st(c, "moon", 420, 220, 150, border=0); glow(c, 420, 220, 260, "cream", 0.3)
    c.drawRect(skia.Rect(0, 800, W, H), paint("#120D30"))
    for i in range(26):
        y = 815 + i * 11; x = (rng(i, 2) * W + t * (20 + 40 * rng(i, 4))) % W
        c.drawLine(x, y, x + 60 + 160 * rng(i, 6), y, paint("cream" if abs(x - 420) < 240 else "teal", 0.4, stroke=4))
    frigatebird(c, 700, 540, 0.80, t)
    for k in range(2):
        q = (t * 0.3 + k / 2) % 1; text(c, "z", 850 + 90 * q, 470 - 170 * q, font("extrabold", 44 + 40 * q), 0.9 * math.sin(math.pi * q), color=ICE)
    a = T(HM, "forty"); one_day(c, 1400, 440, 280, t, t0 + 0.1, a - 0.1, T(HM, "sleeps") - 0.1)
    if t > a - 0.1:
        day_ring(c, 1400, 440, 280, 42, max(0.6, ease(span(t, a - 0.1, a + 0.5))), "gold", t, "40 MIN", "of sleep a day", 1.0)


def ring40(c, t, t0):
    a = T(HM, "forty")
    p = span(t, T(HM, "sleeps") - 0.2, T(HM, "sleeps") + 0.3)
    if p > 0:
        c.drawCircle(1480, 470, 330, paint("space", 0.55 * p)); day_ring(c, 1480, 470, 250, 42, ease(span(t, a - 0.1, a + 0.6)), "gold", t, "40 MIN", "of sleep a day", p)


def s_ten(c, t, t0):
    """The bird out over the ocean, days ticking by, no land."""
    sunset(c); glow(c, 1500, 760, 420, "gold", 0.5); c.drawCircle(1500, 760, 92, paint("gold"))
    c.drawRect(skia.Rect(0, 760, W, H), paint("#1B1540"))
    for i in range(26):
        y = 780 + i * 12; x = (rng(i, 2) * W + t * (20 + 40 * rng(i, 4))) % W
        c.drawLine(x, y, x + 60 + 160 * rng(i, 6), y, paint("gold" if abs(x - 1450) < 260 else "teal", 0.45, stroke=4))
    frigatebird(c, 800, 545, 0.74, t)
    td = T(HM, "ten"); d = 1 + 9 * ease(span(t, t0, td + 0.7))
    for i in range(10):
        c.drawCircle(510 + i * 100, 975, 30, paint("gold" if d >= i + 1 else "#4A3488")); text(c, str(i + 1), 510 + i * 100, 988, font("extrabold", 34), color=INK if d >= i + 1 else "cream")
    big_text(c, "10 DAYS. NO LANDING.", W / 2, 150, 84, span(t, td, td + 0.4), "cream")


def s_nest(c, t, t0):
    sunset(c); c.drawRect(skia.Rect(0, 900, W, H), paint("#120A28")); hills(c, t, 860, drift=0, col="#1C1236")
    c.drawLine(180, 1080, 420, 720, paint("#2A1B3E", stroke=46)); c.drawLine(420, 720, 1000, 680, paint("#2A1B3E", stroke=34))
    for i in range(34):
        a = rng(i, 1) * math.pi; c.drawLine(560 + math.cos(a) * 210 * rng(i, 2), 690 - rng(i, 3) * 46, 560 + math.cos(a + 0.7) * 240, 662 + rng(i, 5) * 34, paint("#8A5A34" if i % 2 else "#B07B45", stroke=9))
    br = 1 + 0.02 * math.sin(t * 1.6)                                     # the bird asleep: a round dark body, head tucked in
    p = skia.Path(); p.moveTo(380, 640); p.cubicTo(400, 640 - 190 * br, 640, 640 - 230 * br, 720, 630); p.cubicTo(700, 690, 420, 690, 380, 640); p.close()
    c.drawPath(p, paint("#0D0A1C")); c.drawPath(p, paint("gold", 0.95, stroke=9)); c.drawPath(skia.Path().moveTo(390, 640).lineTo(250, 700).lineTo(330, 690).lineTo(280, 740).lineTo(440, 670).close(), paint("#0D0A1C"))
    c.drawCircle(640, 520, 50, paint("#17122E")); c.drawArc(skia.Rect(630, 508, 664, 528), 0, 180, False, paint("cream", stroke=5)); c.drawPath(skia.Path().moveTo(600, 548).quadTo(560, 590, 520, 586), paint("#C9CDD8", stroke=13))
    for k in range(3):
        q = (t * 0.3 + k / 3) % 1; text(c, "z", 700 + 130 * q, 440 - 230 * q, font("extrabold", 56 + 60 * q), math.sin(math.pi * q), color=ICE)
    tt = T(HM, "twelve")
    one_day(c, 1370, 480, 280, t, t0 - 0.3, tt - 0.2)
    if t >= tt - 0.2:
        day_ring(c, 1370, 480, 280, 12.8 * 60, max(0.06, ease(span(t, tt - 0.2, tt + 0.7))), "teal", t, "12+ HOURS", "of sleep a day", 1.0)
    tl = T(HM, "lazy")
    if t > tl - 0.5:
        q = back_out(span(t, tl - 0.5, tl - 0.1)); c.save(); c.translate(560, 860); c.scale(q, q)
        c.drawRRect(rr(-160, -60, 160, 60, 14), paint("cream")); text(c, "LAZY?", 0, 24, font("extrabold", 74), color=INK); c.restore(); xmark(c, 560, 860, 2.6, span(t, tl, tl + 0.35))


def s_fridge_out(c, t, t0):
    """Callback: the phone finally leaves the fridge."""
    ph = T(HM, "phone"); up = ease(span(t, ph - 0.1, ph + 0.9))
    s = fridge_inside(c, W, H, t, who="shocked" if t < ph - 0.2 else "happy", clock_hm=(4, 31))
    base = s + 60
    milk(c, W * 0.80, base, 420); jar(c, W * 0.275, base, 200, "#C0563B"); bowl(c, W * 0.9, base + 30, 200); tomato(c, W * 0.355, base + 46, 48); tomato(c, W * 0.40, base + 60, 40)
    tk = T(HM, "keys"); kd = span(t, tk - 0.35, tk + 0.05)                     # keys first: dropped back on the shelf
    if kd > 0:
        c.save(); c.translate(W * 0.565, base + 34 - 420 * (1 - ease(kd))); c.rotate(96); car_key(c, 0, 0, 0.62, 0.0); c.restore()
    x, y = W * 0.665 + 6 * up, base + 6 - 250 * up
    sx, sy = W * 0.47 + 205, s - 40
    if up > 0:                                                            # his arm reaches in and lifts it out
        c.drawPath(skia.Path().moveTo(sx, sy).quadTo(sx + 40, y + 60, x - 60, y - 40), paint("#1F7F74", up, stroke=88)); c.drawPath(skia.Path().moveTo(sx, sy).quadTo(sx + 40, y + 60, x - 60, y - 40), paint("teal", up, stroke=78))
    phone(c, x, y, 400, t, rot=-4 + 8 * up, line="4:31")
    if up > 0:
        c.drawCircle(x - 78, y - 60, 46, paint(SKIN, up))
        for k in range(3):
            c.drawLine(x - 74, y - 86 + k * 34, x - 8, y - 92 + k * 34, paint(SKIN, up, stroke=28))


def s_bed(c, t, t0):
    tb = T(HM, "bed")
    off = span(t, tb - 0.05, tb + 0.12)
    bedroom(c, W, H, t, lit=1 - 0.45 * off, sleep=span(t, tb + 0.3, tb + 1.0))
    label("GO TO BED", tb - 0.4, x=W / 2, y=130, size=72, color="gold", until=T(HM, "still"))(c, t, t0)


def s_sub(c, t, t0):
    explainer_bg(c, t, "teal")
    draw_kr(c, 660, 960, 1.6, "happy", t)
    ts = T(HM, "subscribe"); p = back_out(span(t, ts - 0.1, ts + 0.3))
    if p > 0:
        c.save(); c.translate(1300, 470); c.scale(p, p); pill(c, 0, 0, 2.0, "SUBSCRIBE", "coral"); c.restore()
    text(c, "then go to sleep", 1300, 640, font("bold", 56), span(t, T(HM, "sleep", 2) - 0.3, T(HM, "sleep", 2) + 0.1), color="sand")


def plane(c, x, y, s, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(70, 0); p.cubicTo(60, -12, 20, -12, 10, -11); p.lineTo(-22, -62); p.lineTo(-38, -62); p.lineTo(-20, -10); p.lineTo(-52, -8); p.lineTo(-66, -26); p.lineTo(-78, -26); p.lineTo(-70, 0)
    p.lineTo(-78, 26); p.lineTo(-66, 26); p.lineTo(-52, 8); p.lineTo(-20, 10); p.lineTo(-38, 62); p.lineTo(-22, 62); p.lineTo(10, 11); p.cubicTo(20, 12, 60, 12, 70, 0); p.close()
    c.drawPath(p, paint("cream", a)); c.restore()


def s_gulf(c, t, t0):
    """Next: planes streaming from the Gulf to India."""
    night_sky(c, W, H, t); c.drawRect(skia.Rect(0, 0, W, H), paint("space", 0.4))
    P = india_map(c, 1330, 645, 22)
    gx, gy = 430, 560
    glow(c, gx, gy, 300, "gold", 0.6)
    for i, (dx, hh, w_) in enumerate(((-190, 150, 46), (-128, 230, 50), (-62, 180, 56), (0, 420, 34), (52, 250, 54), (118, 190, 50), (176, 130, 48))):
        c.drawRect(skia.Rect(gx + dx - w_ / 2, gy + 190 - hh, gx + dx + w_ / 2, gy + 190), paint("#1A1038")); c.drawRect(skia.Rect(gx + dx - w_ / 2, gy + 190 - hh, gx + dx - w_ / 2 + 5, gy + 190), paint("gold", 0.8))
        if i == 3:
            c.drawLine(gx, gy - 230, gx, gy - 320, paint("gold", stroke=6))
        for k in range(int(hh / 32)):
            if rng(i * 13 + k, 2) > 0.35:
                c.drawRect(skia.Rect(gx + dx - 10, gy + 180 - k * 32 - 14, gx + dx + 4, gy + 180 - k * 32), paint("gold", 0.8))
    text(c, "THE GULF", gx, gy + 260, font("extrabold", 48), color="gold")
    x1, y1 = P(76, 13)
    for i in range(11):
        q = ((t - t0) * 0.28 + i / 11) % 1
        x = gx + 120 + (x1 - gx - 120) * q; y = gy + 40 + (y1 - gy - 40) * q - math.sin(math.pi * q) * (120 + 150 * rng(i, 3))
        plane(c, x, y, 0.62, rot=8 + (q - 0.5) * 55, a=min(1, q * 8) * min(1, (1 - q) * 8))
    text(c, "NEXT WHAT IF", W / 2, 110, font("bold", 40), span(t, t0, t0 + 0.4), color="sand")
    big_text(c, "EVERY INDIAN IN THE GULF CAME HOME?", W / 2, 196, 64, span(t, T(HM, "every") - 0.2, T(HM, "every") + 0.3), "gold")


# ---------------------------------------------------------------- the list
def SHOTS():
    c4 = lambda s, w, **k: label(s, w, **k)  # noqa: E731
    return [
        (0.0, s_fridge0, "cut"),
        (T(HK, "you", 2) - 0.12, layer(clip("fridge_a", start=9.0, focus=0.45), tally, c4("FEELING GREAT", T(HK, "great") - 0.15, y=150, color="gold")), "cut"),
        (T(HK, "but", 2) - 0.12, s_doze, "cut"),
        # night one
        (B(N1) - 0.5, night_card("NIGHT 1", "The guitar", lambda c, t: plectrum_guitar(c, -50, 40, 0.62)), "iris"),
        (T(N1, "its") - 0.15, layer(clip("tv_b", start=2.0), c4("2:00 AM", T(N1, "two") - 0.1, x=400, y=170, size=84, color="gold")), "fade"),
        (T(N1, "youve") - 0.12, clip("closet_b", start=5.0), "cut"),
        (T(N1, "youve", 2) - 0.12, clip("tv_a", start=1.0, focus=0.5), "cut"),
        (T(N1, "and", 2) - 0.1, clip("guitar_a", start=9.0), "cut"),
        (T(N1, "normally") - 0.15, s_sand, "fade"),
        (T(N1, "coffee") - 0.12, layer(clip("coffee_a", start=4.0), c4("DOESN'T CLEAR IT", T(N1, "clear") - 0.1, x=W / 2, y=960, size=64)), "cut"),
        (T(N1, "it", 2) - 0.15, s_curtain, "cut"),
        (T(N1, "but") - 0.12, layer(clip("guitar_b", start=2.0), c4("+8 HOURS, EVERY NIGHT", T(N1, "eight") - 0.1, y=150, size=68, color="gold")), "cut"),
        (T(N1, "thats") - 0.12, s_months, "cut"),
        (T(N1, "so") - 0.15, s_think, "fade"),
        (T(N1, "you", 4) - 0.12, layer(clip("tv_b", start=14.0), send), "cut"),
        # night three
        (B(N3) - 0.55, night_card("NIGHT 3", "The boss", lambda c, t: phone(c, 0, 105, 210, t, rot=6, buzz=1.0, line="4:00")), "iris"),
        (T(N3, "you") - 0.12, layer(clip("type_b", start=7.0), lift(0.30), c4("4:00 AM", T(N3, "four") - 0.1, x=400, y=170, size=84, color="gold")), "fade"),
        (T(N3, "now") - 0.12, layer(clip("phone_bed_lying", start=4.0, focus=0.4), lift(0.42), boss_ping), "cut"),
        (T(N3, "by") - 0.12, layer(clip("type_b", start=9.0), s_week), "cut"),
        (T(N3, "and", 2) - 0.12, layer(clip("office_exit", start=2.0, rate=0.9), lift(0.30), invites), "cut"),
        (T(N3, "the", 2) - 0.12, layer(clip("office_exit", start=20.0), lift(0.40), paper90), "cut"),
        (T(N3, "and", 4) - 0.12, clip("yawn_a", start=26.0), "cut"),
        (T(N3, "so") - 0.12, s_taken, "cut"),
        (T(N3, "does") - 0.15, layer(clip("phone_bed_lying", start=30.0, focus=0.4), lift(0.48), dim(0.12), ask("Does your boss message you at night?", T(N3, "does")), answers((("YES", "coral"), ("NO", "teal")), (T(N3, "yes"), T(N3, "no")), y=810)), "fade"),
        # night five
        (B(N5) - 0.6, night_card("NIGHT 5", "The race", lambda c, t: cyclist(c, 0, 100, 0.42, t)), "iris"),
        (T(N5, "you") - 0.12, s_friends, "fade"),
        (T(N5, "and", 2) - 0.12, layer(clip("legs_b", start=0.5), nightgrade, c4("LEGS: NO PAIN", T(N5, "dont") - 0.1, x=1440, y=170, size=66, color="gold")), "cut"),
        (T(N5, "scientists") - 0.15, layer(clip("legs_a", start=0.5), c4("A REAL EXPERIMENT", T(N5, "tried") - 0.1, x=W / 2, y=150, size=72, color="gold")), "cut"),
        (T(N5, "they") - 0.12, s_inject, "cut"),
        (T(N5, "and", 3) - 0.12, layer(clip("race_a", start=6.0), c4("FASTER THAN NORMAL", T(N5, "faster") - 0.1, x=1300, y=960, size=64, color="gold")), "cut"),
        (T(N5, "but") - 0.12, s_track, "cut"),
        (T(N5, "and", 4) - 0.15, s_helped, "fade"),
        (T(N5, "because") - 0.15, clip("tiredbike", start=0.3), "fade"),
        (T(N5, "and", 6) - 0.12, s_tank, "cut"),
        (T(N5, "so", 3) - 0.15, layer(clip("stressed_banker", start=5.0), like), "fade"),
        # night eleven
        (B(N11) - 0.6, night_card("NIGHT 11", "The missing phone", lambda c, t: (milk(c, -62, 100, 190), phone(c, 62, 100, 180, t, rot=-6))), "iris"),
        (T(N11, "youre") - 0.12, layer(clip("fridge_c", start=11.0, focus=0.75), c4("WHERE'S MY PHONE?", T(N11, "looking") - 0.1, x=560, y=880, size=60)), "fade"),
        (T(N11, "somebodys") - 0.15, s_1964, "cut"),
        (T(N11, "a") - 0.12, layer(clip("study_tired", start=0.0, rate=0.9), c4("17 YEARS OLD", T(N11, "seventeenyearold") - 0.1, x=560, y=170, size=66, color="gold"), src("Reconstruction · 264 hours awake, San Diego, 1964 · NPR")), "cut"),
        (T(N11, "by") - 0.12, layer(clip("study_tired", start=3.4, rate=0.7), forget, src("Reconstruction · the list is an illustration")), "cut"),
        (T(N11, "years") - 0.15, clip("micro", start=9.0), "fade"),
        (T(N11, "just") - 0.12, s_rat_ok, "cut"),
        (T(N11, "but", 1) - 0.12, s_cells, "cut"),
        (T(N11, "and", 3) - 0.12, s_rat_miss, "cut"),
        (T(N11, "in", 5) - 0.15, clip("truck_in1", start=0.0), "fade"),
        (T(N11, "the", 7) - 0.12, layer(clip("truck_in1", start=4.0), s_drivers), "cut"),
        (T(N11, "but", 2) - 0.12, layer(clip("truck_v1", start=10.5), knows), "cut"),
        (T(N11, "you") - 0.12, layer(clip("carkey", start=0.0, rate=0.5, push=(1.0, 1.03)), great), "cut"),
        # the twist
        (B(TW) - 0.3, s_fridge_shut, "fade"),
        (T(TW, "because") - 0.12, layer(clip("india_homes_night", rate=0.8, push=(1.05, 1.22), hold=2.4), lift(0.22), c4("THIS ONE COULD BE YOU", T(TW, "could") - 0.1, size=72, color="gold")), "fade"),
        (T(TW, "scientists") - 0.15, layer(clip("lamp_b", start=0.3), lift(0.45), nights14), "fade"),
        (T(TW, "by") - 0.15, s_score, "cut"),
        (T(TW, "so") - 0.15, s_gauge, "cut"),
        (T(TW, "and", 3) - 0.15, layer(clip("yawn_a", start=2.0), felt_did, c4("THEY COULDN'T TELL ANY MORE", T(TW, "couldnt") - 0.1, y=960, size=62)), "fade"),
        (T(TW, "and", 4) - 0.15, s_india, "fade"),
        (T(TW, "less") - 0.12, layer(clip("alarm_off", start=22.0), c4("UNDER 6 HOURS", T(TW, "six", 2) - 0.1, x=1400, y=170, size=72, color="gold")), "cut"),
        (T(TW, "so", 3) - 0.15, layer(clip("yawn_b", start=0.2, rate=0.9), c4("THIS TIRED", T(TW, "that") - 0.1, x=420, y=860, size=72, color="coral"), c4("BUT IT FEELS NORMAL", T(TW, "think") - 0.1, x=560, y=980, size=72, color="gold")), "cut"),
        # home
        (B(HM) - 0.5, clip("bird_c", start=0.0, focus=0.5, push=(1.25, 1.35)), "fade"),
        (T(HM, "for") - 0.12, s_ten, "cut"),
        (T(HM, "and") - 0.12, s_forty, "fade"),
        (T(HM, "then") - 0.12, s_nest, "fade"),
        (T(HM, "so") - 0.15, s_fridge_out, "fade"),
        (T(HM, "and", 5) - 0.15, layer(clip("boy_phone_bed", start=1.0), lift(0.25), c4("ONE MORE VIDEO?", T(HM, "one") - 0.1, x=480, y=170, size=72, color="gold")), "fade"),
        (T(HM, "just") - 0.12, s_bed, "cut"),
        (T(HM, "how") - 0.15, layer(clip("lamp_b", start=18.5), lift(0.45), dim(0.10), ask("How many hours did you sleep last night?", T(HM, "how")), answers((("4", "coral"), ("5", "coral"), ("6", "#C99A2E"), ("7", "teal"), ("8", "teal")), T(HM, "sleep") - 0.1, y=810, gap=190, s=2.0)), "fade"),
        (T(HM, "and", 7) - 0.12, s_sub, "cut"),
        (T(HM, "next") - 0.15, s_gulf, "fade"),
        (T(HM, "but") - 0.15, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
