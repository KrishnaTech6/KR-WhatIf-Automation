"""Shot list for 'What If India Had a 4-Day Work Week?' (style: collage, ~50-60% real footage).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E."""
from art import *  # noqa: F401,F403

H1, W1, W2, M6, Y1, TW, FA = "hook", "week_one", "week_two", "month_six", "year_one", "the_twist", "friday_again"


# ---------------------------------------------------------------- overlay helpers (collage on footage)
def hl(text, when, x=W / 2, y=130, size=56, seed=3, rot=-2):
    """Typewriter headline on a torn strip, typing in at `when`."""
    def f(c, t, t0):
        p = span(t, when, when + 0.6)
        if p > 0:
            dx, dy, a = jit("hl" + text[:6], t)
            headline(c, text, x + dx, y + dy, size, p, seed=seed, rot=rot)
    return f


def numcard(big, sub, when, x=1480, y=560, w=620, h=360, rot=4, seed=21, big_size=150):
    """Index card with a big number + a small label, landing at `when`."""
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


def dim(a=0.35):
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, W, H), paint("#000000", a))
    return f


def bubble(text, when, x=1300, y=300):
    def f(c, t, t0):
        q = ease_out(span(t, when - 0.1, when + 0.3))
        if q <= 0:
            return
        c.save(); c.translate(x, y); c.scale(q, q)
        cutout(c, lambda k: (k.drawRRect(rr(-360, -110, 360, 110, 60), paint(PAPER)),
                             k.drawPath(skia.Path().moveTo(-120, 100).lineTo(-200, 190).lineTo(-40, 104).close(), paint(PAPER))), border=6, shadow=(4, 8))
        type_text(c, text, 0, 0, 44, span(t, when, when + 0.8), color=INK)
        c.restore()
    return f


def kr(expr, x=1640, y=1000, s=0.9):
    def f(c, t, t0):
        kr_cutout(c, lambda k: draw_kr(k, x, y, s, expr, t))
    return f


def cont(fn, start):
    """Continue a shot with its own clock running from `start` (a new framing, not a restart)."""
    return lambda c, t, t0: fn(c, t, start)


# ---------------------------------------------------------------- HOOK
def s_cold(c, t, t0):
    """Frame 0: the torn Friday (thumbnail echo: calendar + torn FRIDAY column + red marker circle)."""
    collage_bg(c, t)
    torn = 1.0 if t > 0.9 else 0.35 + 0.65 * span(t, 0.0, 0.9)
    x0, cw, ch = calendar(c, W / 2, 640, 1.62, t, torn=torn)
    marker_circle(c, x0 + 4.5 * cw, 640, cw * 0.62, ch * 0.66, span(t, 0.2, 1.0))
    headline(c, "FRIDAY: CANCELLED", W / 2, 110, 92, span(t, 0.0, 0.5), seed=4, rot=-2)
    stamp(c, 1560, 960, "FOREVER", span(t, T(H1, "forever") - 0.1, T(H1, "forever") + 0.15), color="coral", rot=-10)


def s_same(c, t, t0):
    collage_bg(c, t)
    x0, cw, ch = calendar(c, 760, 560, 0.95, t, torn=1.0, gold=span(t, T(H1, "threeday") - 0.3, T(H1, "threeday") + 0.4))
    salary_slip(c, 1560, 420, 1.0, t, span(t, T(H1, "salary") - 0.1, T(H1, "salary") + 0.2))
    headline(c, "3-DAY WEEKENDS", 1480, 840, 56, span(t, T(H1, "threeday") - 0.1, T(H1, "threeday") + 0.5), seed=6, rot=2)


def s_who(c, t, t0):
    collage_bg(c, t)
    headline(c, "WHO PAYS FOR FRIDAY?", W / 2, 120, 62, span(t, t0, t0 + 0.6), seed=8)
    tb, tc, ty = T(H1, "boss"), T(H1, "city"), T(H1, "you")
    if t > tb - 0.3:
        building(c, 420, 900, 1.0, t, kind="office", key="wb")
        type_text(c, "YOUR BOSS", 420, 960, 44, span(t, tb - 0.2, tb + 0.4))
    if t > tc - 0.3:
        skyline(c, 960, 900, 0.9, t, city="mumbai", key="wc")
        type_text(c, "YOUR CITY", 960, 960, 44, span(t, tc - 0.2, tc + 0.4))
    if t > ty - 0.3:
        person(c, 1500, 900, 1.15, t, key="wy", i=2)
        type_text(c, "YOU?", 1500, 960, 54, span(t, ty - 0.2, ty + 0.3), color=RED_INK)
        marker_circle(c, 1500, 720, 190, 260, span(t, ty, ty + 0.6))


# ---------------------------------------------------------------- WEEK 1
def s_meme1(c, t, t0):
    """MEME 1: Expectation vs Reality, redrawn with KR (no real meme image)."""
    collage_bg(c, t)
    c.drawLine(W / 2, 140, W / 2, 1040, paint(INK, stroke=8))
    headline(c, "EXPECTATION", W / 4, 120, 50, span(t, t0, t0 + 0.4), seed=11, rot=-2)
    headline(c, "REALITY", 3 * W / 4, 120, 50, span(t, t0 + 0.6, t0 + 1.0), seed=12, rot=2)
    # left: a beach (sun + sea) with KR relaxing
    c.drawRect(skia.Rect(80, 220, W / 2 - 40, 1000), paint("#7EC8E3"))
    c.drawRect(skia.Rect(80, 760, W / 2 - 40, 1000), paint("#E9D8A6"))
    c.drawCircle(760, 340, 70, paint(GOLD))
    kr_cutout(c, lambda k: draw_kr(k, W / 4, 960, 0.8, "happy", t))
    if t > t0 + 0.6:
        c.drawRect(skia.Rect(W / 2 + 40, 220, W - 80, 1000), paint("#2A2E3A"))
        for i in range(5):
            car_y = 820 + (i % 2) * 90
            cx = W / 2 + 140 + i * 150
            cutout(c, lambda k, cx=cx, car_y=car_y, i=i: car(k, cx, car_y, 0.7, CLOTH[i]), border=4, shadow=(2, 4))
        kr_cutout(c, lambda k: draw_kr(k, 3 * W / 4 + 80, 960, 0.75, "worried", t))


def s_52(c, t, t0):
    collage_bg(c, t)
    ta, tf = T(W1, "add"), T(W1, "fiftytwo")
    for i in range(52):
        q = span(t, ta + i * 0.045, ta + i * 0.045 + 0.25)
        if q <= 0:
            continue
        col_, row = i % 13, i // 13
        x, y = 260 + col_ * 110, 340 + row * 130
        dx, dy, a = jit(f"f{i}", t, 2.0)
        cutout(c, lambda k, x=x + dx, y=y + dy: k.drawRect(skia.Rect(x - 44, y - 50, x + 44, y + 50), paint(GOLD)), border=4, shadow=(2, 4))
        type_text(c, "FRI", x + dx, y + dy, 26, 1.0)
    headline(c, f"+{min(52, max(1, int(1 + 51 * span(t, ta, tf + 0.3)))):d} DAYS OFF A YEAR", W / 2, 940, 64, span(t, ta, ta + 0.5), seed=14, color="#FFF3C4", ink=RED_INK)


# ---------------------------------------------------------------- WEEK 2
def s_table(c, t, t0):
    collage_bg(c, t)
    ts = T(W2, "shorter")
    tf = T(W2, "fewer")
    timer = 1.0 - 0.5 * ease(span(t, ts - 0.2, ts + 0.8))
    chairs = 12 - 7 * ease(span(t, tf - 0.2, tf + 0.9))
    meeting_table(c, 820, 620, 1.0, t, chairs=chairs, timer=timer)
    headline(c, "SAME PAY", 420, 140, 56, span(t, T(W2, "same") - 0.2, T(W2, "same") + 0.4), seed=15)
    headline(c, "SHORTER MEETINGS · FEWER PEOPLE", 1180, 960, 44, span(t, ts, ts + 0.8), seed=16, rot=1)


def s_meme2(c, t, t0):
    """MEME 2: nope / yes with KR (the two-panel reaction format, redrawn)."""
    collage_bg(c, t)
    c.drawLine(140, H / 2, W - 140, H / 2, paint(INK, stroke=8))
    kr_cutout(c, lambda k: draw_kr(k, 380, 520, 0.62, "worried", t))
    type_text(c, "1-HOUR MEETING, 12 PEOPLE", 1150, 300, 54, span(t, t0, t0 + 0.5))
    if t > t0 + 0.9:
        kr_cutout(c, lambda k: draw_kr(k, 380, 1040, 0.62, "happy", t))
        type_text(c, "30 MINUTES, 5 PEOPLE", 1150, 800, 54, span(t, t0 + 0.9, t0 + 1.4), color=RED_INK)
    stamp(c, 620, 230, "NOPE", span(t, t0 + 0.2, t0 + 0.4), color="coral", rot=-10)
    if t > t0 + 1.0:
        stamp(c, 620, 760, "YES", span(t, t0 + 1.0, t0 + 1.2), color="teal", rot=-10)


def s_bosses(c, t, t0):
    collage_bg(c, t)
    clock_face(c, 960, 560, 300, t, hand=span(t, t0, t0 + 6.0))
    t7, t9 = T(W2, "seventy"), T(W2, "ninety")
    headline(c, "SOME BOSSES WANT MORE", W / 2, 120, 56, span(t, t0, t0 + 0.6), seed=18)
    stamp(c, 520, 420, "70 HOURS", span(t, t7 - 0.1, t7 + 0.15), color="coral", rot=-12)
    stamp(c, 1420, 700, "90 HOURS", span(t, t9 - 0.1, t9 + 0.15), color="coral", rot=9)


def s_law(c, t, t0):
    collage_bg(c, t)
    law_book(c, 960, 560, 1.0, t, open_=0.0)
    headline(c, "ALREADY PASSED", 960, 980, 54, span(t, T(W2, "already") - 0.2, T(W2, "passed") + 0.3), seed=19)
    q = span(t, T(W2, "nobody") - 0.2, T(W2, "read") + 0.2)
    if q > 0:
        tape(c, 1240, 300, 220, 60, rot=-12)
        type_text(c, "UNREAD", 1240, 300, 40, q, color=RED_INK)


# ---------------------------------------------------------------- MONTH 6
def s_uk(c, t, t0):
    collage_bg(c, t)
    t56 = T(M6, "fiftysix")
    for i in range(61):
        x, y = 380 + (i % 11) * 116, 250 + (i // 11) * 120
        keep = i < 56 and t > t56 - 0.2 + i * 0.012
        dx, dy, a = jit(f"uk{i}", t, 2.0)
        cutout(c, lambda k, x=x + dx, y=y + dy, keep=keep: (
            k.drawRect(skia.Rect(x - 34, y - 46, x + 34, y + 40), paint(GOLD if keep else "#9A8F80")),
            [k.drawRect(skia.Rect(x - 22 + j % 2 * 26, y - 34 + j // 2 * 24, x - 6 + j % 2 * 26, y - 20 + j // 2 * 24), paint(PAPER, 0.8)) for j in range(6)]),
            border=3, shadow=(2, 3))
    headline(c, "61 UK COMPANIES · FULL PAY", W / 2, 100, 50, span(t, t0, t0 + 0.6), seed=22)
    if t > t56 - 0.2:
        headline(c, "56 KEPT IT", W / 2, 1000, 64, span(t, t56 - 0.2, t56 + 0.4), seed=23, color="#FFF3C4", ink=RED_INK)


def s_belgium_old(c, t, t0):
    collage_bg(c, t)
    sq = ease(span(t, T(M6, "squeezed") - 0.3, T(M6, "squeezed") + 0.7))
    headline(c, "BELGIUM: THE RIGHT TO ASK", W / 2, 120, 58, span(t, t0, t0 + 0.6), seed=24)
    n = 5
    for i in range(n):
        if i == 4 and sq > 0.95:
            continue
        w = 220 * (1 - sq) + 270 * sq
        x = W / 2 - (2 if sq < 0.5 else 1.5) * w + i * w * (1 - 0.0 * sq)
        x = W / 2 + (i - (n - 1) / 2) * 230 * (1 - sq) + (min(i, 3) - 1.5) * 280 * sq
        dx, dy, a = jit(f"bd{i}", t, 2.0)
        al = 1.0 - (span(sq, 0.6, 1.0) if i == 4 else 0)
        cutout(c, lambda k, x=x + dx: k.drawRect(skia.Rect(x - 110 - 30 * sq, 380, x + 110 + 30 * sq, 800), paint("#EFE6D2", al)), border=5, shadow=(3, 6))
        type_text(c, DAYS[i], x + dx, 430, 40, al)
        type_text(c, "38 H" if i == 0 and sq > 0.9 else "", x + dx, 600, 40, 1.0)
    headline(c, "SAME HOURS · 4 DAYS", W / 2, 940, 54, span(t, T(M6, "four") - 0.1, T(M6, "four") + 0.5), seed=25, rot=2)


def tease_bg(c, t):
    collage_bg(c, t)
    salary_slip(c, W / 2, 620, 1.8, t, 0.0, key="tslip")
    for i in range(3):   # the amount, blurred by torn strips
        torn_strip(c, W / 2, 610 + i * 70, 420, 50, seed=90 + i, color="#CDB68C", rot=(-3 if i % 2 else 2))
    type_text(c, "₹ ? ? ? ? ?", W / 2, 680, 70, 1.0, color=RED_INK)


def s_stall(c, t, t0):
    """The stall outside your office: a lunchtime queue that peels away on Friday."""
    collage_bg(c, t)
    tg = T(Y1, "fridays")
    gone = ease(span(t, tg - 0.2, tg + 1.0))
    dx_, dy_, a = jit("stall", t, 1.5); x, y = 560 + dx_, 960 + dy_
    c.save(); c.translate(x, y); c.scale(1.45, 1.45); c.translate(-x, -y)

    def st(k):
        k.drawRect(skia.Rect(x - 260, y - 380, x + 260, y - 330), paint(RED_INK))
        for i in range(6):
            k.drawRect(skia.Rect(x - 260 + i * 87, y - 330, x - 260 + i * 87 + 43, y - 300), paint(PAPER if i % 2 else RED_INK))
        k.drawLine(x - 240, y - 330, x - 240, y, paint("#6B3F1D", stroke=14))
        k.drawLine(x + 240, y - 330, x + 240, y, paint("#6B3F1D", stroke=14))
        k.drawRect(skia.Rect(x - 280, y - 170, x + 280, y), paint("#8C5A3C"))
        k.drawCircle(x - 120, y - 200, 50, paint("#5A5A5A"))
        k.drawCircle(x + 90, y - 196, 40, paint("#C9A97A"))
    cutout(c, st, border=8, shadow=(6, 10))
    person(c, x, y - 170, 0.75, t, key="vendor", i=3)
    c.restore()
    for i in range(6):
        xx = 1060 + i * 140
        al = 1.0 - span(gone, i * 0.12, i * 0.12 + 0.3)
        if al > 0.05:
            c.saveLayerAlpha(None, int(255 * al))
            person(c, xx + 300 * (1 - al), 920, 0.7, t, key=f"q{i}", i=i, female=i % 2 == 1)
            c.restore()
    headline(c, "FRIDAY: OFFICE SHUT", 1400, 140, 54, span(t, tg - 0.2, tg + 0.4), seed=35)
    stamp(c, 1400, 600, "EMPTY", span(t, T(Y1, "empty") - 0.1, T(Y1, "empty") + 0.15), color="coral", rot=-10)


# ---------------------------------------------------------------- YEAR 1
def s_belgium(c, t, t0):
    """Belgium: the right to ASK for a full week squeezed into 4 days (5 columns -> 4 wider ones, same hours)."""
    collage_bg(c, t)
    sq = ease(span(t, T(M6, "squeezed") - 0.3, T(M6, "squeezed") + 0.8))
    headline(c, "BELGIUM: THE RIGHT TO ASK", W / 2, 120, 58, span(t, t0, t0 + 0.6), seed=24)
    n = 5 - sq          # columns morph from 5 to 4
    total_w = 1300
    cw = total_w / (5 - sq)
    for i in range(5):
        al = 1.0 if i < 4 else 1.0 - sq
        if al < 0.03:
            continue
        x = W / 2 - total_w / 2 + (i + 0.5) * cw
        dx, dy, a = jit(f"bd{i}", t, 2.0)
        hgt = 300 + 120 * sq   # each remaining day gets longer
        cutout(c, lambda k, x=x + dx, al=al: k.drawRect(skia.Rect(x - cw / 2 + 10, 820 - hgt, x + cw / 2 - 10, 820), paint("#EFE6D2", al)), border=5, shadow=(3, 6))
        type_text(c, DAYS[i], x + dx, 820 - hgt + 50, 44, al)
    headline(c, "SAME HOURS · 4 DAYS · IF THE BOSS AGREES", W / 2, 950, 46, span(t, T(M6, "four") - 0.1, T(M6, "four") + 0.6), seed=25, rot=2)


def s_informal(c, t, t0):
    collage_bg(c, t)
    informal_row(c, W / 2, 820, 1.12, t, span(t, T(Y1, "nine") - 0.2, T(Y1, "informal") + 0.6))
    headline(c, "9 IN 10: INFORMAL JOBS", W / 2, 130, 60, span(t, T(Y1, "nine"), T(Y1, "nine") + 0.6), seed=31)
    for i, (w_, lab) in enumerate([("office", "NO OFFICE"), ("h", "NO HR"), ("nobody", "NO FRIDAY")]):
        tw = T(Y1, w_) if w_ != "nobody" else T(Y1, "nobody", 2)
        stamp(c, 520 + i * 440, 330, lab, span(t, tw - 0.1, tw + 0.15), color="coral", rot=-8 + i * 7)


def s_weekend_stack(c, t, t0):
    collage_bg(c, t)
    stack_weekend(c, W / 2, 1010, 1.35, t, span(t, t0, T(Y1, "week", 1) + 0.3 if False else t0 + 2.2))
    headline(c, "BUILT ON SOMEBODY'S LONG WEEK", W / 2, 110, 50, span(t, T(Y1, "built") - 0.2, T(Y1, "built") + 0.6), seed=33)


# ---------------------------------------------------------------- TWIST
def s_codes(c, t, t0):
    collage_bg(c, t)
    law_book(c, 820, 560, 0.95, t, open_=0.0, key="law2")
    dx, dy, a = jit("pib", t)
    index_card(c, 1480 + dx, 480 + dy, 640, 420, rot=4, seed=41)
    type_text(c, "LABOUR CODES", 1480 + dx, 360 + dy, 54, span(t, T(TW, "labour") - 0.2, T(TW, "labour") + 0.5), color=RED_INK)
    type_text(c, "IN FORCE", 1480 + dx, 450 + dy, 42, span(t, T(TW, "force") - 0.1, T(TW, "force") + 0.4))
    type_text(c, "21 NOV 2025", 1480 + dx, 520 + dy, 54, span(t, T(TW, "twenty") - 0.1, T(TW, "twentyfive") + 0.3))
    type_text(c, "Ministry of Labour", 1480 + dx, 610 + dy, 30, span(t, T(TW, "already"), T(TW, "already") + 0.6))
    stamp(c, 1300, 900, "4-DAY WEEK: ALLOWED", span(t, T(TW, "allow") - 0.1, T(TW, "allow") + 0.15), color="teal", rot=-6)


def s_print(c, t, t0):
    collage_bg(c, t)
    law_book(c, 960, 520, 0.95, t, open_=1.0, key="law3", text="")
    tf = T(TW, "four")
    p = span(t, tf - 0.3, tf + 0.8)
    if p > 0:
        q = ease_out(p)
        c.save(); c.translate(1240, 520); c.scale(0.6 + 0.4 * q, 0.6 + 0.4 * q)
        c.drawCircle(0, 0, 210, paint(PAPER))
        c.drawCircle(0, 0, 210, paint(INK, stroke=18))
        type_text(c, "UP TO 12 H", 0, -40, 54, 1.0, color=RED_INK)
        type_text(c, "× 4 DAYS", 0, 30, 44, 1.0)
        type_text(c, "breaks included", 0, 100, 28, span(t, T(TW, "breaks") - 0.1, T(TW, "breaks") + 0.5))
        c.restore()
        c.drawLine(1400, 680, 1560, 860, paint(INK, stroke=26))
    headline(c, "THE SMALL PRINT", W / 2, 110, 58, span(t, t0, t0 + 0.6), seed=42)


def s_blocks(c, t, t0):
    collage_bg(c, t)
    ts = T(TW, "squeezed")
    hour_blocks(c, W / 2 + 60, 900, 1.0, t, span(t, T(TW, "same") - 0.3, ts + 0.6))
    headline(c, "SAME 48 HOURS · FEWER DAYS", W / 2, 110, 56, span(t, T(TW, "fortyeighthour") - 0.2, T(TW, "fortyeighthour") + 0.5), seed=43)


def s_ring(c, t, t0):
    collage_bg(c, t)
    tw_, tr_, tl_ = T(TW, "twelve", 2), T(TW, "ride", 2), T(TW, "ten")
    day_ring(c, 720, 560, 330, t, span(t, tw_ - 0.3, tw_ + 0.9), span(t, tr_ - 0.2, tr_ + 0.6), span(t, tl_ - 0.2, tl_ + 0.9))
    type_text(c, "24 H", 720, 560, 80, 1.0)
    rows = [("12 H AT WORK", tw_, INK), ("1.5 H ON THE ROAD", tr_, RED_INK), ("13.5 H AWAY", T(TW, "thirteen"), RED_INK),
            ("10.5 H LEFT", tl_, "#8A6A00")]
    for i, (lab, w_, colr) in enumerate(rows):
        q = span(t, w_ - 0.1, w_ + 0.6)
        if q > 0:
            torn_strip(c, 1440, 300 + i * 150, 600, 100, seed=50 + i, color=PAPER, rot=(-2 if i % 2 else 2))
            type_text(c, lab, 1440, 300 + i * 150, 50, q, color=colr)
    for i, (lab, w_) in enumerate([("SLEEP", "sleep"), ("FOOD", "food"), ("FAMILY", "everyone")]):
        stamp(c, 1260 + i * 230, 920, lab, span(t, T(TW, w_) - 0.1, T(TW, w_) + 0.15), color="teal", rot=-8 + i * 6)


def s_iceland_map(c, t, t0):
    collage_bg(c, t)
    p = span(t, T(TW, "nine", 1) - 0.3, T(TW, "ten", 2) + 0.6) if False else span(t, T(TW, "today") - 0.2, T(TW, "today") + 1.6)
    for i in range(100):
        x, y = 560 + (i % 10) * 80, 220 + (i // 10) * 72
        on = i < 86 * p
        dx, dy, a = jit(f"ic{i}", t, 1.5)
        cutout(c, lambda k, x=x + dx, y=y + dy, on=on: k.drawCircle(x, y, 28, paint(GOLD if on else "#9A8F80")), border=3, shadow=(1, 3))
    headline(c, "ICELAND: 86% HAVE SHORTER HOURS OR THE RIGHT TO", W / 2, 1000, 44, span(t, T(TW, "almost") - 0.2, T(TW, "almost") + 0.8), seed=46)


# ---------------------------------------------------------------- FRIDAY AGAIN
def s_end_cal(c, t, t0):
    collage_bg(c, t)
    calendar(c, W / 2, 600, 1.25, t, torn=1.0, taped=span(t, t0 + 0.2, t0 + 0.8), key="cal2")
    headline(c, "4 × 12 H FOR A 3-DAY WEEKEND?", W / 2, 120, 58, span(t, t0, t0 + 0.6), seed=51)
    stamp(c, 600, 930, "YES", span(t, T(FA, "yes") - 0.1, T(FA, "yes") + 0.15), color="teal", rot=-8)
    stamp(c, 1320, 930, "NO", span(t, T(FA, "no", 2) - 0.1, T(FA, "no", 2) + 0.15), color="coral", rot=8)


# ---------------------------------------------------------------- the list: (start, shot, transition)
def SHOTS():
    return [
        # HOOK
        (0.0, s_cold, "cut"),
        (at(H1, "india", -0.2), layer(clip("blr_traffic", start=1.0), hl("INDIA: 4-DAY WORK WEEK", T(H1, "india"), y=150, size=62)), "cut"),
        (at(H1, "same", -0.15), s_same, "cut"),
        (at(H1, "somebody", -0.2), s_who, "cut"),
        # WEEK 1
        (B(W1) - 0.5, card("WEEK 1", "The long weekend"), "fade"),
        (at(W1, "friday", -0.3), layer(clip("alarm_off", start=4.0), hl("FRIDAY, 10 AM", T(W1, "friday"), x=520, y=150)), "fade"),
        (at(W1, "by", -0.2), s_meme1, "cut"),
        (at(W1, "highways", -0.1), layer(clip("highway_night"), hl("THURSDAY NIGHT: EVERYONE LEAVES", T(W1, "highways"), y=150, size=50)), "cut"),
        (at(W1, "add", -0.2), layer(clip("highway_night", start=6.0), dim(0.35), numcard("+52", "extra days off a year", T(W1, "fiftytwo"), x=W / 2, y=620, w=700, h=380, big_size=190)), "cut"),
        (at(W1, "monday", -0.3), layer(clip("monday_office", start=3.0), hl("MONDAY", T(W1, "monday"), x=360, y=150),
                                      bubble("WHO'S DOING FRIDAY'S WORK?", T(W1, "who"))), "cut"),
        # WEEK 2
        (B(W2) - 0.5, card("WEEK 2", "The meeting"), "fade"),
        (at(W2, "microsoft", -0.2), layer(clip("tokyo_street"), hl("MICROSOFT JAPAN · AUG 2019", T(W2, "microsoft"), y=150, size=52),
                                        hl("EVERY FRIDAY: OFF", T(W2, "friday"), y=960, size=48, seed=9, rot=2)), "cut"),
        (at(W2, "same", -0.2), s_table, "cut"),
        (at(W2, "sales", -0.2), layer(clip("tokyo_street", start=8.0), dim(0.3),
                                    numcard("+39.9%", "sales per employee", T(W2, "forty"), x=W / 2, y=540, w=760, big_size=170)), "cut"),
        (at(W2, "because", -0.2), layer(clip("bored_office", start=6.0), hl("THE MEETING ABOUT THE MEETING", T(W2, "meeting", 1), y=960, size=48)), "cut"),
        (at(W2, "its", -0.2), s_meme2, "cut"),
        (at(W2, "but", -0.2), layer(clip("monday_office", start=14.0), dim(0.25), hl("SOME BOSSES WANT MORE", T(W2, "bosses"), y=150, size=52),
                                         stamp_at("70 HOURS", T(W2, "seventy"), x=620, y=520, rot=-12), stamp_at("90 HOURS", T(W2, "ninety"), x=1300, y=700, rot=9)), "cut"),
        (at(W2, "so", -0.2), layer(clip("meeting", start=9.0), hl("SO WHO'S RIGHT?", T(W2, "whos"), y=150, size=56)), "cut"),
        (at(W2, "answer", -0.3), s_law, "cut"),
        # MONTH 6
        (B(M6) - 0.5, card("MONTH 6", "The test"), "fade"),
        (at(M6, "thats", -0.2), layer(clip("london_street"), hl("61 BRITISH COMPANIES · FULL PAY", T(M6, "british"), y=150, size=50)), "cut"),
        (at(M6, "at", -0.2), s_uk, "cut"),
        (at(M6, "belgium", -0.2), s_belgium, "cut"),
        (at(M6, "sick", -0.2), layer(clip("london_street", start=7.0), dim(0.35),
                                   numcard("-65%", "sick days", T(M6, "sick"), x=380, y=560, w=520, h=320, big_size=120, rot=-4, seed=26),
                                   numcard("-57%", "people quitting", T(M6, "quit"), x=960, y=560, w=520, h=320, big_size=120, rot=3, seed=27),
                                   numcard("+1.4%", "revenue", T(M6, "barely"), x=1540, y=560, w=520, h=320, big_size=120, rot=-2, seed=28)), "cut"),
        (at(M6, "people", -0.2), layer(clip("meeting"), hl("NOT WORKING LESS. WASTING LESS.", T(M6, "wasting"), y=960, size=50)), "cut"),
        (at(M6, "if", -0.2), layer(clip("bored_office", start=20.0), hl("THIS MEETING COULD BE A MESSAGE", T(M6, "message"), y=150, size=48),
                                  stamp_at("LIKE IT = YOUR BOSS SEES IT", T(M6, "like"), x=1330, y=330, color="teal", rot=-4)), "cut"),
        (at(M6, "tell", -0.3), layer(clip("food_stall", start=6.0), dim(0.5),
                                   numcard("YOUR FRIDAY?", "one word, in the comments", T(M6, "friday"), x=W / 2, y=540, w=900, h=380, big_size=100, rot=-2, seed=29)), "cut"),
        # YEAR 1
        (B(Y1) - 0.5, card("YEAR 1", "The stall outside"), "fade"),
        (at(Y1, "about", -0.2), s_informal, "cut"),
        (at(Y1, "think", -0.2), layer(clip("food_stall"), hl("LUNCHTIME, OUTSIDE YOUR OFFICE", T(Y1, "food"), y=150, size=50)), "cut"),
        (at(Y1, "now", -0.2), s_stall, "fade"),
        (at(Y1, "nurse", -0.3), layer(clip("nurse"), hl("THE NURSE", T(Y1, "nurse"), x=480, y=960)), "cut"),
        (at(Y1, "train", -0.3), layer(clip("train_v"), hl("THE TRAIN DRIVER", T(Y1, "train"), x=560, y=960)), "cut"),
        (at(Y1, "delivery", -0.3), layer(clip("delivery"), hl("THE DELIVERY RIDER", T(Y1, "delivery"), x=600, y=960),
                                       hl("SOMEONE WORKS YOUR FRIDAY", T(Y1, "someone"), y=150, size=52, seed=7)), "cut"),
        (at(Y1, "long", -0.6), s_weekend_stack, "cut"),
        # TWIST (hard silence before it)
        (B(TW) - 1.2, card("TODAY", "The small print"), "fade"),
        (at(TW, "indias", -0.3), s_codes, "cut"),
        (at(TW, "but", -0.2), s_print, "cut"),
        (at(TW, "same", -0.2), s_blocks, "cut"),
        (at(TW, "i", -0.2), layer(clip("blr_traffic"), hl("BENGALURU · 10 KM · EVENING", T(TW, "bengaluru"), y=150, size=52),
                                numcard("~45 MIN", "TomTom Traffic Index 2025", T(TW, "fortyfive"), x=1480, y=640, w=560, h=300, big_size=110)), "cut"),
        (at(TW, "twelve", -0.3, 2), s_ring, "cut"),
        (at(TW, "didnt", -0.5), layer(clip("blr_traffic", start=3.0), dim(0.4),
                                                                      hl("YOU DIDN'T GET A DAY OFF.", T(TW, "didnt"), y=420, size=60),
                                                                      hl("YOU JUST MOVED IT.", T(TW, "moved"), y=620, size=60, seed=8, rot=2),
                                                                      kr("worried", x=1700, y=930, s=0.6)), "cut"),
        (at(TW, "one", -0.3), layer(clip("reykjavik"), hl("ICELAND: CUT THE HOURS", T(TW, "iceland"), y=150, size=54),
                                  numcard("~35 H", "a week · same pay", T(TW, "thirtyfive"), x=1460, y=640, w=520, h=300, big_size=120)), "cut"),
        (at(TW, "today", -0.2), layer(clip("reykjavik", start=5.0), dim(0.4), numcard("86%", "now have shorter hours, or the right to ask", T(TW, "almost"), x=W / 2, y=540, w=900, h=400, big_size=190)), "cut"),
        # FRIDAY AGAIN
        (B(FA) - 0.5, layer(clip("alarm_off", start=4.0), hl("FRIDAY MORNING", T(FA, "friday"), x=520, y=150)), "fade"),
        (at(FA, "so", -0.2), s_end_cal, "cut"),
        (at(FA, "theres", -0.2), layer(clip("office_exit", start=12.0), dim(0.3), hl("A NEW WHAT IF EVERY COUPLE OF DAYS", T(FA, "theres"), y=150, size=48)), "cut"),
        (at(FA, "time", -0.6), tease("NEXT: What if everyone could see your salary?", bg=tease_bg), "fade"),
        (E(LAST_BEAT) + 0.3, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
