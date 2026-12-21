"""Shot list for 'What If India Banned Social Media for Under-16s?' (style: collage, ~60% real footage).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E."""
from art import *  # noqa: F401,F403

KRAFT = "#CDB68C"
HK, Q, D1, W1, M3, M6, TW, Y1 = ("hook", "the_question", "day_one", "week_one", "month_three", "month_six",
                                 "the_twist", "year_one")


# ---------------------------------------------------------------- overlay helpers (collage on footage)
def hl(text, when, x=W / 2, y=130, size=56, seed=3, rot=-2):
    def f(c, t, t0):
        p = span(t, when, when + 0.6)
        if p > 0:
            dx, dy, a = jit("hl" + text[:6], t)
            headline(c, text, x + dx, y + dy, size, p, seed=seed, rot=rot)
    return f


def numcard(big, sub, when, x=W / 2, y=560, w=700, h=380, rot=3, seed=21, big_size=160):
    def f(c, t, t0):
        q = ease_out(span(t, when - 0.1, when + 0.3))
        if q <= 0:
            return
        dx, dy, a = jit("nc" + big, t)
        c.save(); c.translate(x + dx, y + dy); c.scale(0.6 + 0.4 * q, 0.6 + 0.4 * q)
        index_card(c, 0, 0, w, h, rot=rot, seed=seed)
        type_text(c, big, 0, -30, big_size, 1.0, color=RED_INK)
        type_text(c, sub, 0, h / 2 - 60, 34, span(t, when + 0.2, when + 0.8))
        c.restore()
    return f


def src(text, when=0.0, x=W - 330, y=H - 70):
    """Small typed source tag, bottom right."""
    def f(c, t, t0):
        p = span(t, max(when, t0), max(when, t0) + 0.5)
        if p > 0:
            torn_strip(c, x, y, 560, 54, seed=77, color="#EFE6D2", rot=0)
            type_text(c, text, x, y, 24, p)
    return f


def dim(a=0.4):
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, W, H), paint("#000000", a))
    return f


def kr(expr, x=1660, y=1010, s=0.7):
    def f(c, t, t0):
        kr_cutout(c, lambda k: draw_kr(k, x, y, s, expr, t))
    return f


def tag(text, x=300, y=110, size=48, rot=-3, when=0.0):
    """A taped paper tag (clock / label)."""
    def f(c, t, t0):
        p = span(t, max(when, t0), max(when, t0) + 0.3)
        if p > 0:
            dx, dy, a = jit("tag" + text, t)
            index_card(c, x + dx, y + dy, len(text) * size * 0.62 + 80, size * 2.0, rot=rot, seed=9)
            tape(c, x + dx, y + dy - size, 120, 38, rot=-6)
            type_text(c, text, x + dx, y + dy, size, p, color=RED_INK)
    return f


def red_tape(label, when, x=W / 2, y=H / 2, w=1500, rot=-8, size=74):
    """The premise symbol: red tape slapped across the frame with a label."""
    def f(c, t, t0):
        q = ease_out(span(t, when - 0.05, when + 0.25))
        if q <= 0:
            return
        dx, dy, a = jit("rt" + label, t)
        c.save(); c.translate(x + dx, y + dy); c.rotate(rot); c.scale(0.4 + 0.6 * q, 1.0)
        c.drawRect(skia.Rect(-w / 2, -size * 0.85, w / 2, size * 0.85), paint("#C62828"))
        halftone(c, skia.Path().addRect(skia.Rect(-w / 2, -size * 0.85, w / 2, size * 0.85)), "#000000", 0.18)
        type_text(c, label, 0, 0, size, 1.0, color=PAPER)
        c.restore()
    return f


def facedown(when, x=W / 2 + 120, y=930):
    """A paper phone lying face down on the table, circled in marker."""
    def f(c, t, t0):
        q = ease_out(span(t, when - 0.2, when + 0.3))
        if q <= 0:
            return
        dx, dy, a = jit("fd", t, 1.0)
        cutout(c, lambda k: (k.drawRRect(rr(x + dx - 150, y + dy - 70, x + dx + 150, y + dy + 70, 26), paint("#2A2A33")),
                             k.drawCircle(x + dx + 100, y + dy - 30, 16, paint("#555560"))), border=6, shadow=(4, 8))
        marker_circle(c, x + dx, y + dy, 230, 120, span(t, when, when + 0.7))
    return f


def bgd(c, t, t0, name, start=0.0, a=0.55):
    """Real footage, dimmed, under a collage drawing."""
    clip(name, start=start)(c, t, t0)
    dim(a)(c, t, t0)


def lockkey(tl, tk):
    """Paper phone with a padlock; a paper key slides to a parent cut-out, red string between."""
    def f(c, t, t0):
        q = span(t, tl - 0.3, tl + 0.2)
        if q <= 0:
            return
        c.save(); c.translate(1500, 560); c.scale(0.6, 0.6); paper_phone(c, 0, 0, 1.0, t, "feed", key="lk", locked=q); c.restore()
        qk = span(t, tk - 0.4, tk + 0.3)
        if qk > 0:
            person(c, 420, 980, 0.9, t, key="lkp", i=2, female=True)
            red_string(c, [(1500, 640), (430, 600)], qk)
            stamp(c, 420, 440, "PARENT: KEY", qk, color="teal", rot=-8)
    return f


def cont(fn, start):
    return lambda c, t, t0: fn(c, t, start)


# ---------------------------------------------------------------- topic drawings
def paper_phone(c, x, y, s, t, screen="feed", text="", dark=0.0, key="ph", locked=0.0):
    """A paper-cut phone. screen: feed (photo grid), dialog (a message), dark."""
    x, y, a = jit(key, t, 1.5)[0] + x, jit(key, t, 1.5)[1] + y, 0

    def d(k):
        k.drawRRect(rr(x - 170 * s, y - 330 * s, x + 170 * s, y + 330 * s, 40 * s), paint("#22222A"))
        k.drawRRect(rr(x - 150 * s, y - 300 * s, x + 150 * s, y + 300 * s, 22 * s), paint("#F7F3EA"))
        if screen == "feed":
            cols = ["#E07A5F", "#3D5A80", "#81B29A", "#F2CC8F", "#C0392B", "#6C3483", "#2E8B57", "#D4A017", "#98C1D9"]
            for i in range(9):
                cx, cy = x - 95 * s + (i % 3) * 95 * s, y - 150 * s + (i // 3) * 95 * s
                k.drawRect(skia.Rect(cx - 44 * s, cy - 44 * s, cx + 44 * s, cy + 44 * s), paint(cols[i]))
            k.drawCircle(x - 100 * s, y - 250 * s, 26 * s, paint("#E07A5F"))
            k.drawRect(skia.Rect(x - 60 * s, y - 262 * s, x + 110 * s, y - 240 * s), paint(INK, 0.5))
            for i in range(3):
                k.drawRect(skia.Rect(x - 130 * s, y + 160 * s + i * 34 * s, x + 130 * s - i * 60 * s, y + 176 * s + i * 34 * s), paint(INK, 0.25))
        if dark > 0:
            k.drawRRect(rr(x - 150 * s, y - 300 * s, x + 150 * s, y + 300 * s, 22 * s), paint("#0B0B10", dark))
    cutout(c, d, border=7, shadow=(6, 10))
    if screen == "dialog" and text:
        index_card(c, x, y, 270 * s, 220 * s, rot=0, seed=14)
        for i, line in enumerate(text.split("|")):
            type_text(c, line, x, y - 50 * s + i * 50 * s, 34 * s, 1.0, color=RED_INK if i == 0 else INK)
    if locked > 0:
        padlock(c, x, y + 190 * s, 1.6 * s * ease_out(locked), t, key=key + "L")


def envelope(c, x, y, s, t, open_=0.0, label="INDIA · ALREADY LAW", key="env", peel=0.0):
    x0, y0, a = jit(key, t, 1.5)
    x, y = x + x0, y + y0

    def d(k):
        k.drawRect(skia.Rect(x - 300 * s, y - 190 * s, x + 300 * s, y + 190 * s), paint(KRAFT))
        halftone(k, skia.Path().addRect(skia.Rect(x - 300 * s, y - 190 * s, x + 300 * s, y + 190 * s)), "#000000", 0.15)
        flap = skia.Path(); flap.moveTo(x - 300 * s, y - 190 * s); flap.lineTo(x + 300 * s, y - 190 * s)
        fy = y - 190 * s + (1 - 2 * min(1, open_ + peel * 0.25)) * 210 * s
        flap.lineTo(x, fy); flap.close()
        k.drawPath(flap, paint("#B89A6A"))
    cutout(c, d, border=6, shadow=(6, 10))
    if open_ < 0.5:
        c.drawCircle(x, y - 40 * s, 40 * s, paint("#B3261E"))
        type_text(c, label, x, y + 100 * s, 40 * s, 1.0, color=RED_INK)


def scan_frame(c, x, y, w, h, t, p, color="#F4EFE3"):
    """Face-scan corners + a sweeping line."""
    if p <= 0:
        return
    L = 70
    pt = paint(color, stroke=10)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = x + sx * w / 2, y + sy * h / 2
            c.drawLine(cx, cy, cx - sx * L, cy, pt)
            c.drawLine(cx, cy, cx, cy - sy * L, pt)
    yy = y - h / 2 + h * ((t * 0.8) % 1.0)
    c.drawLine(x - w / 2 + 20, yy, x + w / 2 - 20, yy, paint("#7EE0C0", 0.8 * p, stroke=6))


def court(c, x, y, s, t, key="crt"):
    """A paper court building: steps, columns, pediment."""
    dx, dy, a = jit(key, t, 1.5)
    x, y = x + dx, y + dy

    def d(k):
        k.drawRect(skia.Rect(x - 300 * s, y - 40 * s, x + 300 * s, y), paint("#E9DFC9"))
        k.drawRect(skia.Rect(x - 270 * s, y - 70 * s, x + 270 * s, y - 40 * s), paint("#DCCFB2"))
        for i in range(6):
            cx = x - 225 * s + i * 90 * s
            k.drawRect(skia.Rect(cx - 22 * s, y - 380 * s, cx + 22 * s, y - 70 * s), paint("#F4EFE3"))
            k.drawLine(cx, y - 370 * s, cx, y - 80 * s, paint("#000000", 0.12, stroke=6 * s))
        k.drawRect(skia.Rect(x - 285 * s, y - 420 * s, x + 285 * s, y - 380 * s), paint("#DCCFB2"))
        p = skia.Path(); p.moveTo(x - 310 * s, y - 420 * s); p.lineTo(x, y - 560 * s); p.lineTo(x + 310 * s, y - 420 * s); p.close()
        k.drawPath(p, paint("#C9B48E"))
        halftone(k, p, "#000000", 0.18)
    cutout(c, d, border=8, shadow=(6, 10))
    type_text(c, "HIGH COURT", x, y - 455 * s, 34 * s, 1.0)


def meter(c, x, y, r, t, needle, key="mt"):
    """A paper mood meter (needle 0..1 left->right)."""
    dx, dy, a = jit(key, t, 1.5)
    x, y = x + dx, y + dy

    def d(k):
        k.drawArc(skia.Rect(x - r, y - r, x + r, y + r), 180, 180, True, paint(PAPER))
        for i, col in enumerate(["#C0392B", "#E07A1F", "#D4A017", "#81B29A", "#2E8B57"]):
            k.drawArc(skia.Rect(x - r * 0.9, y - r * 0.9, x + r * 0.9, y + r * 0.9), 180 + i * 36, 36, False, paint(col, stroke=r * 0.16))
    cutout(c, d, border=6, shadow=(5, 8))
    ang = math.radians(180 + 180 * needle)
    c.drawLine(x, y, x + math.cos(ang) * r * 0.78, y + math.sin(ang) * r * 0.78, paint(INK, stroke=12))
    c.drawCircle(x, y, 16, paint(INK))


# ---------------------------------------------------------------- HOOK
def s_cold(c, t, t0):
    """Frame 0: a teen in bed, face lit by the phone, 11:58 PM, and the red UNDER 16 tape already across it."""
    clip("kid_phone_bed", start=1.0)(c, t, t0)
    tag("11:58 PM", x=300, y=120, when=0.0)(c, t, t0)
    red_tape("UNDER 16: BANNED", 0.0, y=800, rot=-6, w=1700, size=110)(c, t, t0)


def s_midnight(c, t, t0):
    collage_bg(c, t)
    tl = T(HK, "logs")
    paper_phone(c, 620, 560, 1.15, t, "feed", dark=span(t, tl - 0.1, tl + 0.4), key="ph1")
    tm = T(HK, "midnight")
    tag("11:59 PM" if t < tm + 0.2 else "12:00 AM", x=620, y=110, when=t0)(c, t, t0)
    stamp(c, 620, 600, "LOGGED OUT", span(t, tl - 0.05, tl + 0.2), color="coral", rot=-10)
    q = ease_out(span(t, T(HK, "india") - 0.2, T(HK, "india") + 0.2))
    if q > 0:
        index_card(c, 1360, 420, 760 * q, 300 * q, rot=2, seed=5)
        type_text(c, "THE DAILY NEWS", 1360, 320, 30 * q, 1.0)
        c.drawLine(1040, 345, 1680, 345, paint(INK, stroke=3))
        type_text(c, "INDIA BANS", 1360, 400, 70 * q, 1.0, color=RED_INK)
        type_text(c, "SOCIAL MEDIA", 1360, 480, 62 * q, 1.0, color=RED_INK)
    red_tape("UNDER 16", T(HK, "sixteen") - 0.1, x=1360, y=640, w=620, rot=-4, size=80)(c, t, t0)


# ---------------------------------------------------------------- THE QUESTION
def s_envelope(c, t, t0):
    bgd(c, t, t0, "phone_bed_lying", 2.0)
    envelope(c, W / 2, 560, 1.2, t)
    headline(c, "INDIA HAS QUIETLY PASSED ITS OWN LAW", W / 2, 140, 54, span(t, T(Q, "quietly") - 0.2, T(Q, "quietly") + 0.6), seed=12)
    type_text(c, "?", W / 2 + 420, 520, 220, span(t, T(Q, "law") - 0.1, T(Q, "law") + 0.3), color=RED_INK)
    stamp(c, W / 2, 930, "MORE ON THIS LATER", span(t, T(Q, "back") - 0.1, T(Q, "back") + 0.2), color="teal", rot=-4)


def s_court(c, t, t0):
    """Proof shot in minute one: the court + the clippings it was reported in."""
    collage_bg(c, t)
    court(c, 520, 860, 1.1, t)
    q = span(t, T(Q, "madras") - 0.2, T(Q, "madras") + 0.4)
    if q > 0:
        index_card(c, 1340, 430, 860, 380, rot=2, seed=31)
        type_text(c, "MADRAS HIGH COURT", 1340, 330, 50, q, color=RED_INK)
        type_text(c, "Madurai Bench · Dec 2025", 1340, 400, 34, q)
        type_text(c, "Asks the Centre to consider", 1340, 470, 36, span(t, T(Q, "asked") - 0.1, T(Q, "asked") + 0.6))
        type_text(c, "a law like Australia's", 1340, 520, 36, span(t, T(Q, "australias") - 0.1, T(Q, "australias") + 0.6))
    qa = span(t, T(Q, "australias") - 0.2, T(Q, "australias") + 0.3)
    if qa > 0:
        index_card(c, 300, 230, 360, 150, rot=-5, seed=36)
        type_text(c, "AUSTRALIA", 300, 215, 40, qa, color=RED_INK)
        type_text(c, "UNDER-16 LAW", 300, 260, 26, qa)
        red_string(c, [(470, 260), (980, 330)], span(t, T(Q, "australias"), T(Q, "australias") + 0.6))
    for i, (name, x, y, r) in enumerate([("Bar & Bench", 1180, 800, -5), ("Business Standard", 1560, 840, 4)]):
        p = span(t, T(Q, "version") - 0.3 + i * 0.3, T(Q, "version") + i * 0.3)
        if p > 0:
            torn_strip(c, x, y, 380, 90, seed=40 + i, color="#EDE4CF", rot=r)
            type_text(c, name, x, y, 32, p)


# ---------------------------------------------------------------- DAY 1
def s_agecheck(c, t, t0):
    bgd(c, t, t0, "boy_wakes_phone", 10.0)
    paper_phone(c, W / 2 - 300, 560, 1.15, t, "dialog", text="PROVE YOUR AGE|to keep using|this app", key="ph2")
    headline(c, "7:02 AM · OUT OF HABIT", 1300, 300, 52, span(t, t0, t0 + 0.5), seed=15, rot=2)
    stamp(c, 1300, 640, "AGE CHECK", span(t, T(D1, "prove") - 0.1, T(D1, "prove") + 0.2), color="teal", rot=-8)


def s_facescan(c, t, t0):
    clip("kid_phone_bed", start=5.0, focus=0.62)(c, t, t0)
    scan_frame(c, 1180, 500, 520, 600, t, span(t, T(D1, "face") - 0.2, T(D1, "face") + 0.2))
    stamp(c, 1180, 860, "AGE: 15", span(t, T(D1, "fifteen") - 0.1, T(D1, "fifteen") + 0.15), color="coral", rot=-8)
    red_tape("LOCKED OUT", T(D1, "locks") - 0.05, x=W / 2, y=560, w=1300, rot=-7, size=80)(c, t, t0)


def s_fines(c, t, t0):
    """Kid, parents, company: the FINE stamps fly past the family and land on the company."""
    collage_bg(c, t)
    person(c, 330, 900, 0.95, t, key="kid", i=1, child=True)
    person(c, 700, 900, 1.05, t, key="mom", i=2, female=True)
    person(c, 880, 900, 1.08, t, key="dad", i=3)
    building(c, 1500, 900, 1.25, t, kind="office", key="co")
    type_text(c, "YOUR BROTHER", 330, 960, 36, span(t, t0, t0 + 0.4))
    type_text(c, "YOUR PARENTS", 790, 960, 36, span(t, T(D1, "parents") - 0.2, T(D1, "parents") + 0.3))
    type_text(c, "THE APP COMPANY", 1500, 960, 36, span(t, T(D1, "company") - 0.2, T(D1, "company") + 0.3))
    stamp(c, 330, 420, "NO FINE", span(t, T(D1, "trouble") - 0.1, T(D1, "trouble") + 0.15), color="teal", rot=-10)
    stamp(c, 790, 380, "NO FINE", span(t, T(D1, "neither") - 0.1, T(D1, "neither") + 0.15), color="teal", rot=8)
    stamp(c, 1500, 360, "FINED", span(t, T(D1, "pays") - 0.1, T(D1, "pays") + 0.15), color="coral", rot=-8)
    red_string(c, [(330, 470), (790, 430)], span(t, T(D1, "family") - 0.3, T(D1, "family") + 0.4))
    red_string(c, [(790, 430), (1500, 410)], span(t, T(D1, "company") - 0.3, T(D1, "company") + 0.5))
    headline(c, "AUSTRALIA'S RULES", W / 2, 110, 52, span(t, T(D1, "rules") - 0.2, T(D1, "rules") + 0.4), seed=18)


# ---------------------------------------------------------------- WEEK 1
def s_poof(c, t, t0):
    """The app tile lifts off the home screen... and gets taped right back on."""
    bgd(c, t, t0, "scroll_feed", 5.0)
    tv, td = T(W1, "vanishes"), T(W1, "doesnt")
    lift = ease(span(t, tv - 0.3, tv + 0.4)) * (1 - ease(span(t, td - 0.2, td + 0.3)))
    x, y = W / 2, 600 - 220 * lift
    dx, dy, a = jit("tile", t, 2.0)
    cutout(c, lambda k: (k.drawRRect(rr(x + dx - 170, y + dy - 170, x + dx + 170, y + dy + 170, 50), paint("#E07A5F")),
                         k.drawCircle(x + dx, y + dy, 70, paint(PAPER, stroke=22)),
                         k.drawCircle(x + dx + 95, y + dy - 95, 16, paint(PAPER))), border=8, shadow=(10 + 30 * lift, 14 + 40 * lift))
    if t > td:
        tape(c, x - 150, y - 150, 180, 52, rot=-35)
        tape(c, x + 150, y + 150, 180, 52, rot=-35)
    headline(c, "A BAN = THE APP VANISHES?", W / 2, 120, 56, span(t, T(W1, "think") - 0.2, T(W1, "think") + 0.5), seed=21)
    stamp(c, 1480, 840, "STILL HERE", span(t, td - 0.1, td + 0.15), color="coral", rot=-10)


def s_scan2(c, t, t0):
    """One scan, with your face: DENIED -> an older face leans in -> OK."""
    clip("siblings_couch", start=3.0)(c, t, t0)
    dim(0.25)(c, t, t0)
    ts = T(W1, "scan")
    scan_frame(c, 620, 480, 440, 520, t, span(t, t0, t0 + 0.3))
    stamp(c, 620, 820, "AGE CHECK: PASSED", span(t, ts + 0.3, ts + 0.5), color="teal", rot=-6)
    hl("ONE SCAN. YOUR FACE.", T(W1, "scan"), y=120, size=56)(c, t, t0)
    hl("\"I'LL NEVER ASK AGAIN\"", T(W1, "never"), x=1380, y=960, size=46, seed=7, rot=2)(c, t, t0)


def s_helpers(c, t, t0):
    bgd(c, t, t0, "class_out", 10.0, 0.7)
    items = [("OLDER BROTHER", "brother", 420, 0, False), ("OLDER SISTER", "sister", 960, 2, True), ("SOMETIMES, A PARENT", "parent", 1500, 4, True)]
    for lab, w, x, i, fem in items:
        tw_ = T(W1, w, 2) if w == "brother" else T(W1, w)
        if t > tw_ - 0.3:
            person(c, x, 860, 1.05, t, key="h" + w, i=i, female=fem)
            torn_strip(c, x, 935, 400, 70, seed=80 + i, color=PAPER)
            type_text(c, lab, x, 935, 34, span(t, tw_ - 0.2, tw_ + 0.4))
            stamp(c, x, 380, "SCAN OK", span(t, tw_ + 0.1, tw_ + 0.3), color="teal", rot=-8 + i * 3)
    headline(c, "HOW KIDS GOT BACK IN · AUSTRALIA", W / 2, 110, 50, span(t, t0, t0 + 0.5), seed=24)


# ---------------------------------------------------------------- MONTH 3
def s_grid(c, t, t0):
    """100 paper squares = 100 kids aged 10-15. 86 lit, then only 4 go dark."""
    collage_bg(c, t)
    t86, t82 = T(M3, "eightysix"), T(M3, "eightytwo")
    for i in range(100):
        x, y = 560 + (i % 10) * 82, 230 + (i // 10) * 72
        lit = i < 86 * span(t, t86 - 0.8, t86 + 0.2)
        if t > t82 and 82 <= i < 86:
            lit = False
        dx, dy, a = jit(f"g{i}", t, 1.2)
        cutout(c, lambda k, x=x + dx, y=y + dy, lit=lit: k.drawRRect(rr(x - 30, y - 26, x + 30, y + 26, 8), paint(GOLD if lit else "#9A8F80")), border=3, shadow=(1, 3))
    q1 = span(t, t86 - 0.1, t86 + 0.5)
    if q1 > 0:
        index_card(c, 250, 460, 340, 220, rot=-4, seed=61)
        type_text(c, "BEFORE", 250, 400, 34, q1)
        type_text(c, "86%", 250, 480, 96, q1, color=INK)
    q2 = span(t, t82 - 0.1, t82 + 0.5)
    if q2 > 0:
        index_card(c, 1680, 640, 340, 220, rot=4, seed=62)
        type_text(c, "3 MONTHS LATER", 1680, 580, 28, q2)
        type_text(c, "82%", 1680, 660, 96, q2, color=RED_INK)
        marker_circle(c, 560 + 4 * 82, 230 + 8 * 72 + 2, 200, 60, span(t, t82 + 0.2, t82 + 0.9))
    headline(c, "100 KIDS AGED 10–15 · AUSTRALIA", W / 2, 1000, 46, span(t, t0, t0 + 0.5), seed=63)
    src("eSafety Australia · 3-month report", t0 + 0.4, y=H - 40)(c, t, t0)


def s_eight(c, t, t0):
    """Ten kids, eight phones still glowing."""
    bgd(c, t, t0, "teens_phones", 4.0, 0.6)
    te = T(M3, "eight")
    for i in range(10):
        x = 190 + i * 170
        person(c, x, 880, 0.8, t, key=f"e{i}", i=i, child=True, female=(i % 2 == 1))
        if i < 8 and t > te - 0.4 + i * 0.06:
            c.drawCircle(x + 30, 640, 34, paint("#BFF4FF", 0.35))
            c.drawRRect(rr(x + 18, 616, x + 42, 664, 6), paint("#D9FAFF"))
    numcard("8 IN 10", "still scrolling", te, y=330, w=620, h=300, big_size=130)(c, t, t0)


def s_evening(c, t, t0):
    bgd(c, t, t0, "eating_table", 2.0, 0.55)
    te = T(Y1, "evenings")
    clock_face(c, 640, 560, 240, t, hand=0.58 + 0.25 * span(t, te - 0.5, te + 2.0), key="ev")
    tag("7 PM", x=1260, y=420, when=te - 0.2)(c, t, t0)
    tag("8 PM", x=1420, y=560, when=te + 0.1, rot=3)(c, t, t0)
    tag("9 PM", x=1300, y=700, when=te + 0.4, rot=-2)(c, t, t0)


def tease_bg(c, t):
    collage_bg(c, t)
    salary_slip(c, W / 2, 640, 1.6, t, p=0.0, key="tslip")
    stamp(c, W / 2 + 60, 700, "STOPPED", 1.0, color="coral", rot=-12)


def s_parents(c, t, t0):
    clip("mom_daughter_kitchen", start=2.0)(c, t, t0)
    dim(0.5)(c, t, t0)
    ti = T(M3, "idea")
    for i in range(3):
        x = 560 + i * 400
        if i == 2:
            g = span(t, ti - 0.2, ti + 0.6)
            person(c, x, 880, 1.15, t, key=f"par{i}", i=i + 2, female=(i % 2 == 0), mono=("#8C8C8C" if g > 0.5 else None))
            type_text(c, "?", x, 380, 200, g, color=RED_INK)
        else:
            person(c, x, 880, 1.15, t, key=f"par{i}", i=i + 2, female=(i % 2 == 0))
    hl("1 IN 3 PARENTS: NO IDEA", T(M3, "parents"), y=120, size=60)(c, t, t0)
    hl("MORE THAN BEFORE THE BAN", T(M3, "thats"), y=980, size=46, seed=9, rot=2)(c, t, t0)
    src("eSafety Australia · 3-month report", T(M3, "parents"))(c, t, t0)


# ---------------------------------------------------------------- MONTH 6
def s_aser(c, t, t0):
    clip("rural_view", start=12.0)(c, t, t0)
    dim(0.45)(c, t, t0)
    hl("RURAL INDIA · TEENS 14–16 WHO CAN USE A SMARTPHONE", t0 + 0.1, y=110, size=40)(c, t, t0)
    for i in range(4):
        x = 300 + i * 160
        person(c, x, 980, 0.7, t, key=f"as{i}", i=i, child=True, female=(i % 2 == 0))
        if i < 3 and t > T(M6, "three") - 0.2 + i * 0.1:
            c.drawRRect(rr(x + 16, 760, x + 40, 806, 6), paint("#D9FAFF"))
            c.drawCircle(x + 28, 783, 34, paint("#BFF4FF", 0.3))
    numcard("3 IN 4", "on social media in one week", T(M6, "three"), x=540, y=470, w=600, h=300, rot=-3, seed=33, big_size=120)(c, t, t0)
    numcard("MORE THAN HALF", "used it to study", T(M6, "half"), x=1360, y=600, w=760, h=360, rot=3, seed=34, big_size=92)(c, t, t0)
    src("ASER 2024 (rural)", t0 + 0.5)(c, t, t0)


def s_meter(c, t, t0):
    clip("window_young", start=8.0)(c, t, t0)
    dim(0.45)(c, t, t0)
    wob = 0.5 + 0.03 * math.sin(t * 2.0)
    meter(c, W / 2, 700, 300, t, wob)
    hl("WELLBEING AFTER 3 MONTHS", t0 + 0.1, y=130, size=54)(c, t, t0)
    stamp(c, W / 2, 860, "BARELY ANY CHANGE", span(t, T(M6, "barely") - 0.1, T(M6, "barely") + 0.15), color="coral", rot=-6)
    src("eSafety Australia · 3-month report", t0 + 0.4)(c, t, t0)


def s_envelope2(c, t, t0):
    bgd(c, t, t0, "window_young", 5.0)
    envelope(c, W / 2, 600, 1.25, t, key="env2", peel=span(t, t0, t0 + 2.0))
    headline(c, "REMEMBER THAT LAW?", W / 2, 140, 60, span(t, T(M6, "remember") - 0.2, T(M6, "remember") + 0.5), seed=27)


# ---------------------------------------------------------------- TWIST
def s_open(c, t, t0):
    collage_bg(c, t)
    op = span(t, t0 + 0.2, t0 + 1.0)
    if op < 0.6:
        envelope(c, W / 2, 600, 1.25, t, open_=op, key="env3")
    else:
        index_card(c, W / 2, 560, 1100, 640, rot=-1, seed=41)
        type_text(c, "DIGITAL PERSONAL DATA PROTECTION", W / 2, 360, 46, span(op, 0.6, 0.8), color=RED_INK)
        type_text(c, "RULES, 2025", W / 2, 430, 46, span(op, 0.6, 0.85), color=RED_INK)
        type_text(c, "Notified · 13 November 2025", W / 2, 520, 38, span(t, T(TW, "november") - 0.2, T(TW, "november") + 0.5))
        for i in range(5):
            c.drawLine(W / 2 - 420, 600 + i * 44, W / 2 + 420 - (i % 2) * 140, 600 + i * 44, paint(INK, 0.2, stroke=10))
        stamp(c, W / 2 + 320, 760, "NOT CALLED A BAN", span(t, T(TW, "called") - 0.1, T(TW, "called") + 0.2), color="teal", rot=-8)


def s_18(c, t, t0):
    collage_bg(c, t)
    t16, t18 = T(TW, "sixteen"), T(TW, "eighteen")
    type_text(c, "16", 640, 560, 380, span(t, t0, t0 + 0.4), color=INK)
    if t > t16 + 0.2:
        marker_line(c, [(440, 700), (840, 420)], span(t, t16 + 0.2, t16 + 0.7))
    q = ease_out(span(t, t18 - 0.1, t18 + 0.25))
    if q > 0:
        c.save(); c.translate(1260, 560); c.scale(0.5 + 0.5 * q, 0.5 + 0.5 * q)
        type_text(c, "18", 0, 0, 420, 1.0, color=RED_INK)
        c.restore()
        marker_circle(c, 1260, 560, 330, 280, span(t, t18 + 0.2, t18 + 0.9))
    kr("shocked", x=1700, y=1040, s=0.55)(c, t, t0)
    headline(c, "INDIA'S DATA PROTECTION RULES", W / 2, 110, 50, span(t, t0, t0 + 0.4), seed=43)


def s_consent(c, t, t0):
    collage_bg(c, t)
    paper_phone(c, 560, 560, 1.15, t, "dialog", text="UNDER 18?|ask a parent|to verify", key="ph4",
                locked=span(t, T(TW, "permission") - 0.2, T(TW, "permission") + 0.4))
    headline(c, "BY MID-2027", 1360, 280, 64, span(t, T(TW, "middle") - 0.2, T(TW, "middle") + 0.5), seed=45, rot=2)
    headline(c, "A PARENT'S VERIFIED PERMISSION", 1360, 520, 42, span(t, T(TW, "verified") - 0.2, T(TW, "verified") + 0.6), seed=46)
    headline(c, "FOR ANYONE UNDER 18", 1360, 720, 50, span(t, T(TW, "eighteen", 2) - 0.2, T(TW, "eighteen", 2) + 0.5), seed=47, rot=-2)
    src("DPDP Rules 2025, Rule 10", t0 + 0.5)(c, t, t0)


def s_id(c, t, t0):
    collage_bg(c, t)
    ti, td = T(TW, "id"), T(TW, "digilocker")
    q = ease_out(span(t, ti - 0.2, ti + 0.3))
    if q > 0:
        index_card(c, 640, 560, 600 * q, 380 * q, rot=-4, seed=51)
        type_text(c, "ID", 640, 470, 90, q, color=RED_INK)
        for i in range(3):
            c.drawLine(470, 560 + i * 50, 810 - i * 60, 560 + i * 50, paint(INK, 0.3, stroke=12))
    q2 = ease_out(span(t, td - 0.4, td + 0.1))
    if q2 > 0:
        paper_phone(c, 1340, 560, 0.95, t, "dialog", text="DIGILOCKER|parent: adult|verified", key="ph5")
        c.drawCircle(1440, 330, 60 * q2, paint("#2E8B57"))
        marker_line(c, [(1410, 330), (1435, 355), (1475, 300)], q2, color=PAPER, width=12)
    headline(c, "THE PARENT GETS CHECKED", W / 2, 120, 56, span(t, T(TW, "parent") - 0.2, T(TW, "parent") + 0.5), seed=53)


def s_survey(c, t, t0):
    clip("eating_table", start=8.0)(c, t, t0)
    dim(0.55)(c, t, t0)
    tf = T(TW, "four")
    for i in range(4):
        x = 420 + i * 360
        yes = i < 3 and t > tf - 0.2 + i * 0.15
        person(c, x, 900, 1.0, t, key=f"sv{i}", i=i, female=(i % 2 == 1))
        if yes:
            stamp(c, x, 420, "YES", span(t, tf - 0.2 + i * 0.15, tf + i * 0.15), color="teal", rot=-8 + i * 4)
    hl("CITY PARENTS WHO WANT THIS: NEARLY 3 IN 4", T(TW, "survey"), y=120, size=46)(c, t, t0)
    src("LocalCircles survey, 2023", T(TW, "survey"))(c, t, t0)


# heroes drawn on top of real footage count as footage
for _f in (s_eight, s_evening, s_cold, s_facescan, s_scan2, s_parents, s_aser, s_meter, s_survey, s_envelope, s_agecheck, s_envelope2, s_helpers, s_poof):
    _f.kind = "broll"


# ---------------------------------------------------------------- the list: (start, shot, transition)
def SHOTS():
    return [
        # HOOK
        (0.0, s_cold, "cut"),
        (at(HK, "one", -0.2), layer(clip("scroll_close", start=2.0), hl("ONE MORE REEL. THEN ONE MORE.", T(HK, "one"), y=140, size=54)), "cut"),
        (at(HK, "midnight", -0.3), s_midnight, "cut"),
        # THE QUESTION
        (at(Q, "sounds", -0.3), layer(clip("teens_phones", start=1.0), hl("SOUNDS EXTREME?", T(Q, "sounds"), y=140, size=60)), "cut"),
        (at(Q, "australia", -0.2), layer(clip("school_grounds", start=3.0), dim(0.45), hl("AUSTRALIA ALREADY DID IT", T(Q, "australia"), y=130, size=56),
                                       numcard("4.7 MILLION", "accounts shut, within days", T(Q, "million"), y=600, w=820, big_size=120)), "cut"),
        (at(Q, "oh", -0.2), s_envelope, "cut"),
        (at(Q, "and", -0.2, 2), s_court, "cut"),
        (at(Q, "so", -0.2), layer(clip("phone_bed_lying", start=6.0), hl("WHAT HAPPENS IN YOUR HOUSE?", T(Q, "happens"), y=140, size=54),
                                hl("THE MORNING AFTER", T(Q, "morning"), y=960, size=50, seed=6, rot=2)), "cut"),
        # DAY 1
        (B(D1) - 0.5, card("DAY 1", "The face scan"), "fade"),
        (at(D1, "your", -0.2), layer(clip("boy_wakes_phone", start=4.0), tag("7:02 AM", x=1600, y=120, when=T(D1, "your"))), "cut"),
        (at(D1, "gets", -0.2), s_agecheck, "cut"),
        (at(D1, "he", -0.2), s_facescan, "cut"),
        (at(D1, "and", -0.2, 3), layer(clip("dad_daughter_phone"), hl("HE ISN'T IN TROUBLE", T(D1, "trouble"), y=130, size=58),
                                      hl("NEITHER ARE YOUR PARENTS", T(D1, "neither"), y=980, size=52, seed=8, rot=2)), "cut"),
        (at(D1, "under", -0.2), s_fines, "cut"),
        (at(D1, "youtube", -0.2), layer(clip("surf_close", start=1.0), hl("YOUTUBE", T(D1, "youtube"), y=130, size=60),
                                      stamp_at("WATCH: YES", T(D1, "watch"), color="teal", x=560, y=520, rot=-8),
                                      stamp_at("LOG IN: NO", T(D1, "log"), color="coral", x=1360, y=640, rot=8)), "cut"),
        (at(D1, "so", -0.2), layer(clip("siblings_couch"), hl("BY LUNCH...", T(D1, "lunch"), y=130, size=56),
                                 hl("IT INVOLVES YOU", T(D1, "involves"), y=980, size=56, seed=8, rot=2)), "cut"),
        # WEEK 1
        (B(W1) - 0.5, card("WEEK 1", "The workaround"), "fade"),
        (at(W1, "youd", -0.2), s_poof, "cut"),
        (at(W1, "your", -0.2), layer(clip("siblings_couch", start=1.5), hl("NO HACKER NEEDED", T(W1, "hacker"), y=130, size=54),
                                   hl("HE NEEDS YOUR FACE", T(W1, "face"), y=980, size=56, seed=6, rot=2), kr("curious", x=1720, y=1040, s=0.5)), "cut"),
        (at(W1, "one", -0.2, 2), s_scan2, "cut"),
        (at(W1, "in", -0.2), layer(clip("school_grounds", start=8.0), hl("AUSTRALIA: SOME KIDS DID EXACTLY THIS", T(W1, "australia"), y=130, size=50)), "cut"),
        (at(W1, "an", -0.2), s_helpers, "cut"),
        (at(W1, "so", -0.2), layer(clip("people_phones", start=2.0), hl("SO... DID IT WORK?", T(W1, "work"), y=130, size=60)), "cut"),
        # MONTH 3
        (B(M3) - 0.5, card("MONTH 3", "The number"), "fade"),
        (at(M3, "before", -0.2), layer(s_grid, kr("thinking", x=1760, y=1040, s=0.45)), "cut"),
        (at(M3, "eight", -0.2), s_eight, "cut"),
        (at(M3, "but", -0.2), layer(clip("teens_thinking", start=3.0), hl("THE NUMBER THAT WORRIES ME", T(M3, "worries"), y=130, size=54),
                                  kr("worried", x=1700, y=1040, s=0.55)), "cut"),
        (at(M3, "three", -0.2, 3), s_parents, "cut"),
        (at(M3, "phone", -0.4), layer(clip("phone_bed_lying", start=14.0), hl("UNDER THE BLANKET", T(M3, "blanket"), y=130, size=58),
                                       hl("WHERE NOBODY'S WATCHING", T(M3, "nobodys"), y=980, size=50, seed=8, rot=2)), "cut"),
        (at(M3, "if", -0.2), layer(clip("dad_daughter_phone", start=3.0), hl("IS THIS YOUR HOUSE?", T(M3, "house"), y=130, size=56),
                                 hl("A LIKE HELPS ANOTHER FAMILY SEE THIS", T(M3, "like"), y=980, size=48, seed=9, rot=2)), "cut"),
        (at(M3, "and", -0.3), comment_prompt("AT 15, WOULD YOU HAVE GOT AROUND IT?", card_at=T(M3, "comments")), "cut"),
        # MONTH 6
        (B(M6) - 0.5, card("MONTH 6", "The study hour"), "fade"),
        (at(M6, "now", -0.2), layer(clip("rural_view"), hl("AWAY FROM THE BIG CITIES", T(M6, "cities"), y=130, size=56)), "cut"),
        (at(M6, "in", -0.2), s_aser, "cut"),
        (at(M6, "thats", -0.2), layer(clip("study_tired", start=1.0), hl("A MATHS DOUBT, 11 PM", T(M6, "maths"), y=130, size=56)), "cut"),
        (at(M6, "and", -0.2), layer(clip("study_online", start=4.0), hl("A LESSON NEEDS NO ACCOUNT", T(M6, "account"), y=130, size=54),
                                  stamp_at("SURVIVES THE BAN", T(M6, "survives"), color="teal", x=1460, y=820, rot=-6)), "cut"),
        (at(M6, "what", -0.2), layer(clip("teens_thinking", start=8.0), hl("HOW DO KIDS ACTUALLY FEEL?", T(M6, "feel"), y=130, size=54)), "cut"),
        (at(M6, "after", -0.2), s_meter, "cut"),
        (at(M6, "now", -0.2, 2), s_envelope2, "cut"),
        # TWIST (hard silence before it)
        (B(TW) - 0.4, s_open, "fade"),
        (at(TW, "its", -0.2), layer(lambda c, t, t0: (collage_bg(c, t), law_book(c, W / 2, 600, 1.0, t, open_=1.0, text="", key="dp"),
                                                       torn_strip(c, W / 2 + 260, 610, 460, 110, seed=71, color="#FFF3C4"),
                                                       type_text(c, "CHILD = UNDER 18", W / 2 + 260, 610, 48, 1.0, color=RED_INK),
                                                       marker_circle(c, W / 2 + 260, 610, 280, 90, span(t, T(TW, "rules") - 0.2, T(TW, "rules") + 0.6))),
                                  hl("TUCKED INSIDE THE DATA PROTECTION RULES", T(TW, "tucked"), y=120, size=48)), "cut"),
        (at(TW, "and", -0.3), s_18, "cut"),
        (at(TW, "by", -0.2), s_consent, "cut"),
        (at(TW, "parent", -0.4), s_id, "cut"),
        (at(TW, "so", -0.2), layer(clip("lock_key"), lockkey(T(TW, "lock"), T(TW, "key")), hl("INDIA DIDN'T BAN ANYTHING", T(TW, "didnt"), y=130, size=56),
                                 hl("A LOCK. YOUR PARENTS HOLD THE KEY.", T(TW, "key"), y=980, size=52, seed=8, rot=2)), "cut"),
        (at(TW, "would", -0.2), s_survey, "cut"),
        # YEAR 1
        (B(Y1) - 0.5, card("YEAR 1", "The dinner table"), "fade"),
        (at(Y1, "early", -0.2), layer(clip("class_out", start=4.0), hl("THE FEW WHO LOGGED OFF: A LITTLE BETTER", T(Y1, "few"), y=130, size=46),
                                    src("Early research · not yet peer-reviewed", T(Y1, "research"))), "cut"),
        (at(Y1, "a", -0.2, 2), layer(s_evening, hl("A LAW CAN TAKE AN APP AWAY", T(Y1, "law"), y=130, size=54),
                                   hl("NOT GIVE YOUR EVENINGS BACK", T(Y1, "evenings"), y=980, size=50, seed=8, rot=2)), "cut"),
        (at(Y1, "your", -0.2), layer(clip("eating_table"), hl("PHONE FACE DOWN", T(Y1, "face"), y=130, size=58), facedown(T(Y1, "face"))), "cut"),
        (at(Y1, "so", -0.2), comment_prompt("16? 18? OR NO BAN AT ALL? ONE WORD", card_at=T(Y1, "where")), "cut"),
        (at(Y1, "theres", -0.2), layer(clip("eating_table", start=10.0), dim(0.4), hl("A NEW WHAT IF EVERY COUPLE OF DAYS", T(Y1, "theres"), y=140, size=48),
                                     kr("happy", x=1650, y=1040, s=0.6)), "cut"),
        (at(Y1, "next", -0.4, 2), tease("NEXT: What if your salary stopped tomorrow?", bg=tease_bg), "fade"),
        (E(LAST_BEAT) + 0.3, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
