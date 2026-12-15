"""Shot list for 'What If Gold Became Worthless Overnight?' (style: collage + real footage).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E."""
from art import *  # noqa: F401,F403

H1, N9, H3, D1, W1, TW, BG = "hook", "nine_am", "hour_three", "day_one", "week_one", "twist", "the_bangles"


# ---------------------------------------------------------------- overlay helpers
def hl(text, when, x=W / 2, y=130, size=56, seed=3, rot=-2):
    def f(c, t, t0):
        p = span(t, when, when + 0.6)
        if p > 0:
            dx, dy, a = jit("hl" + text[:6], t)
            headline(c, text, x + dx, y + dy, size, p, seed=seed, rot=rot)
    return f


def numcard(big, sub, when, x=1480, y=560, w=620, h=360, rot=4, seed=21, big_size=150):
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


def kr(expr, x=1640, y=1000, s=0.9):
    def f(c, t, t0):
        kr_cutout(c, lambda k: draw_kr(k, x, y, s, expr, t))
    return f


def src(text, x=330):
    """Small source strip (the proof on screen)."""
    def f(c, t, t0):
        torn_strip(c, x, 1010, 560, 54, seed=77, color=PAPER, rot=-1)
        type_text(c, text, x, 1012, 26, span(t, t0 + 0.3, t0 + 0.9))
    return f


# ---------------------------------------------------------------- HOOK
def s_cold(c, t, t0):
    """Frame 0: gold bangles on red velvet, right half already dull grey and crumbling; ₹0 tag struck in red."""
    collage_bg(c, t)
    velvet_tray(c, W / 2, 600, 1240, 560, t)
    g = 0.62 + 0.12 * span(t, 0.0, 3.0)
    bangle_pair(c, W / 2 - 40, 600, 1.15, t, grey=g)
    crumbs(c, W / 2 + 280, 660, 420, t, t0, 1.0, n=60)
    c.save(); c.translate(1520, 330); c.scale(1.7, 1.7); price_tag(c, 0, 0, "₹0", 1.0, strike=span(t, 0.3, 1.0), rot=10); c.restore()
    headline(c, "ALL GOLD: WORTHLESS", W / 2, 110, 84, 1.0 if t < 0.05 else span(t, 0.0, 0.4), seed=4, rot=-2)
    stamp(c, 420, 930, "OVERNIGHT", span(t, T(H1, "overnight") - 0.1, T(H1, "overnight") + 0.15), color="coral", rot=-8)


def s_locker(c, t, t0):
    collage_bg(c, t)
    ts = T(H1, "savings")
    locker(c, 760, 960, 1.35, t, open_=ease(span(t, t0, t0 + 0.8)), glow_=span(t, t0 + 0.3, t0 + 1.0))
    headline(c, "THE FAMILY SAVINGS", 1380, 330, 60, span(t, ts - 0.3, ts + 0.4), seed=5, rot=3)
    rate_board(c, 1420, 720, 0.8, t, drop=0.0, key="board0")


def s_board(c, t, t0):
    collage_bg(c, t)
    ta = T(H1, "already")
    rate_board(c, W / 2, 560, 1.5, t, drop=span(t, ta - 0.3, ta + 0.5))
    if t > ta:
        type_text(c, "January: ₹1,80,000  →  now", W / 2, 820, 40, span(t, ta, ta + 0.6), color=INK)
    headline(c, "ALREADY STARTED", W / 2, 950, 62, span(t, ta - 0.2, ta + 0.4), seed=6, rot=2)


# ---------------------------------------------------------------- 9 AM
def s_nobody(c, t, t0):
    collage_bg(c, t)
    tb, tbk = T(N9, "billionaires"), T(N9, "banks")
    headline(c, "WHO LOSES THE MOST?", W / 2, 120, 64, span(t, t0, t0 + 0.5), seed=7)
    person(c, 640, 980, 1.9, t, key="bil", i=4)
    type_text(c, "BILLIONAIRES", 640, 990, 44, span(t, tb - 0.2, tb + 0.4))
    marker_line(c, [(470, 520), (810, 900)], span(t, tb, tb + 0.5), width=14)
    vault_building(c, 1300, 960, 0.85, t, key="nbank", name="BANK", flag=False)
    type_text(c, "BANKS", 1280, 990, 44, span(t, tbk - 0.2, tbk + 0.4))
    marker_line(c, [(1120, 520), (1440, 900)], span(t, tbk, tbk + 0.5), width=14)


def s_homes_vault(c, t, t0):
    """India map, gold dots lighting up in homes, merging into one glowing vault outline."""
    collage_bg(c, t)
    p = span(t, t0, T(N9, "homes") + 0.4)
    india_map(c, 700, 560, 30, a=1.0)
    for i in range(220):
        r1, r2 = rng(i, 1.3), rng(i, 2.7)
        x, y = 520 + r1 * 380, 300 + r2 * 520
        if (r1 + r2) / 2 < p:
            glow(c, x, y, 26, "gold", 0.5)
            c.drawCircle(x, y, 11, paint(GOLD))
    glow(c, 700, 560, 480, "gold", 0.45 * p)
    headline(c, "THE BIGGEST GOLD VAULT ON EARTH", 1400, 180, 46, span(t, T(N9, "biggest") - 0.2, T(N9, "biggest") + 0.5), seed=8)
    stamp(c, 1420, 760, "INDIAN HOMES", span(t, T(N9, "homes") - 0.1, T(N9, "homes") + 0.15), color="coral", rot=-6)


def s_vs_banks(c, t, t0):
    collage_bg(c, t)
    ta = T(N9, "families")
    headline(c, "MORE GOLD THAN THE TOP 10 CENTRAL BANKS", W / 2, 110, 50, span(t, t0, t0 + 0.6), seed=9)
    bar_stack(c, 460, 900, 0.95, 21, t, key="ih")
    type_text(c, "INDIAN HOMES", 460, 950, 46, span(t, ta - 0.2, ta + 0.4), color=RED_INK)
    for i in range(10):
        q = span(t, T(N9, "ten") - 0.4 + i * 0.07, T(N9, "ten") + i * 0.07)
        if q > 0:
            x = 980 + (i % 5) * 180
            y = 620 + (i // 5) * 300
            bar_stack(c, x, y, 0.42, 3 if i else 6, t, key=f"cb{i}")
    type_text(c, "TOP 10 CENTRAL BANKS, COMBINED", 1340, 990, 36, span(t, T(N9, "central") - 0.2, T(N9, "central") + 0.6))
    src("ASSOCHAM 2026 · HSBC 2025", x=330)(c, t, t0)


def s_2026(c, t, t0):
    collage_bg(c, t)
    tw = T(N9, "twentysix")
    index_card(c, W / 2, 520, 760, 460, rot=-3, seed=31)
    type_text(c, "2026", W / 2, 500, 220, span(t, tw - 0.4, tw + 0.2), color=INK)
    marker_circle(c, W / 2, 500, 330, 160, span(t, tw, tw + 0.7))
    headline(c, "CLOSER TO YOUR HOME THAN YOU THINK", W / 2, 920, 48, span(t, T(N9, "closer") - 0.2, T(N9, "closer") + 0.6), seed=10, rot=2)


# ---------------------------------------------------------------- HOUR 3
def s_lab(c, t, t0):
    collage_bg(c, t)
    ts = T(H3, "steel")
    headline(c, "THOUGHT EXPERIMENT", W / 2, 110, 54, span(t, t0, t0 + 0.5), seed=11)
    # flask
    def flask(k):
        p = skia.Path().moveTo(560, 300).lineTo(660, 300).lineTo(660, 480).lineTo(800, 820).lineTo(420, 820).lineTo(560, 480).close()
        k.drawPath(p, paint("#DDEFF2")); k.drawPath(skia.Path().moveTo(470, 700).lineTo(750, 700).lineTo(800, 820).lineTo(420, 820).close(), paint(GOLD))
    cutout(c, flask, border=7, shadow=(5, 8))
    n = int(1 + 8 * span(t, T(H3, "tonne") - 0.3, ts + 0.6))
    bar_stack(c, 1300, 900, 0.8, n, t, key="labbars")
    stamp(c, 1300, 420, "= STEEL PRICE", span(t, ts - 0.1, ts + 0.15), color="teal", rot=-6)
    stamp(c, 1300, 600, "AS SAVINGS: ZERO", span(t, T(H3, "savings") - 0.1, T(H3, "savings") + 0.15), color="coral", rot=5)


def s_pie_cb(c, t, t0):
    collage_bg(c, t)
    headline(c, "WHO ELSE IS HOLDING IT?", W / 2, 110, 56, span(t, t0, t0 + 0.5), seed=12)
    pie(c, 720, 580, 300, 0.18, span(t, T(H3, "nearly") - 0.3, T(H3, "fifth") + 0.4), t, col1=GOLD_D, col2="#E9D8A6")
    type_text(c, "ALL GOLD EVER MINED", 720, 950, 40, span(t, T(H3, "mined") - 0.3, T(H3, "mined") + 0.3))
    stamp(c, 1360, 420, "GOVERNMENTS", span(t, T(H3, "governments") - 0.1, T(H3, "governments") + 0.15), color="coral", rot=-6)
    numcard("~18%", "central banks (WGC, 2026)", T(H3, "fifth"), x=1400, y=700, w=560, h=300, big_size=120)(c, t, t0)


def s_knox(c, t, t0):
    collage_bg(c, t)
    vault_building(c, 640, 930, 1.0, t)
    headline(c, "FORT KNOX", 700, 160, 70, span(t, T(H3, "fort") - 0.2, T(H3, "knox") + 0.3), seed=13)
    # ledger with $42.22
    index_card(c, 1400, 560, 600, 420, rot=3, seed=33)
    tf = T(H3, "fortytwo")
    type_text(c, "OFFICIAL BOOK VALUE", 1400, 440, 36, span(t, T(H3, "books") - 0.2, T(H3, "books") + 0.5))
    type_text(c, "$42.22 / oz", 1400, 560, 84, span(t, tf - 0.2, tf + 0.3), color=RED_INK)
    marker_circle(c, 1400, 560, 250, 70, span(t, tf + 0.3, tf + 1.0))
    if t > T(H3, "changes") - 0.5:
        kr("thinking", x=1720, y=1060, s=0.55)(c, t, t0)
        stamp(c, 1400, 860, "ON PAPER: NOTHING CHANGES", span(t, T(H3, "changes") - 0.4, T(H3, "changes") - 0.2), color="teal", rot=-5)


def s_paper_vs_real(c, t, t0):
    collage_bg(c, t)
    c.drawLine(W / 2, 160, W / 2, 1000, paint(INK, stroke=8))
    index_card(c, W / 4, 520, 640, 420, rot=-3, seed=41)
    type_text(c, "ON THE BOOKS", W / 4, 400, 44, 1.0)
    type_text(c, "$42.22 / oz", W / 4, 530, 90, 1.0, color=INK)
    stamp(c, W / 4, 760, "NO CHANGE", 1.0, color="teal", rot=-5)
    index_card(c, 3 * W / 4, 520, 640, 420, rot=3, seed=42)
    type_text(c, "IN THE REAL WORLD", 3 * W / 4, 400, 44, span(t, t0 + 0.3, t0 + 0.8))
    type_text(c, "$0", 3 * W / 4, 530, 120, span(t, T(H3, "lost") - 0.2, T(H3, "lost") + 0.2), color=RED_INK)
    stamp(c, 3 * W / 4, 760, "LOST LIKE EVERYONE'S", span(t, T(H3, "everyone") - 0.1, T(H3, "everyone") + 0.15), color="coral", rot=5)


def s_meme1(c, t, t0):
    """MEME 1: Expectation vs Reality, redrawn with KR. A note tied to a gold bar by red string; the string is cut."""
    collage_bg(c, t)
    c.drawLine(W / 2, 140, W / 2, 1040, paint(INK, stroke=8))
    headline(c, "EXPECTATION", W / 4, 120, 50, span(t, t0, t0 + 0.4), seed=14, rot=-2)
    headline(c, "REALITY", 3 * W / 4, 120, 50, span(t, t0 + 1.4, t0 + 1.8), seed=15, rot=2)
    for side in (0, 1):
        if side == 1 and t < t0 + 1.4:
            continue
        cx = W / 4 if side == 0 else 3 * W / 4
        cut = span(t, t0 + 0.5 + side * 1.4, t0 + 0.9 + side * 1.4)
        bar_stack(c, cx - 200, 820, 0.8, 1, t, key=f"m1b{side}")
        fall = ease(cut) * 420 if side == 0 else 0
        rot_ = 25 * ease(cut) if side == 0 else 0
        c.save(); c.translate(cx + 140, 420 + fall); c.rotate(rot_)
        cutout(c, lambda k: k.drawRect(skia.Rect(-170, -80, 170, 80), paint("#B9A6D6")), border=5, shadow=(3, 6))
        type_text(c, "₹ 500", 0, 0, 56, 1.0)
        c.restore()
        if cut < 1:
            marker_line(c, [(cx - 200, 760), (cx + 140, 500)], 1.0, color=RED_INK, width=6)
        else:
            marker_line(c, [(cx - 200, 760), (cx - 60, 640)], 1.0, color=RED_INK, width=6)
        if cut > 0:
            c.drawLine(cx - 60, 590, cx + 20, 650, paint(INK, stroke=6)); c.drawLine(cx - 60, 650, cx + 20, 590, paint(INK, stroke=6))
        kr_cutout(c, lambda k, cx=cx, side=side: draw_kr(k, cx + 230, 1010, 0.5, "shocked" if side == 0 else "happy", t))
    if t > t0 + 2.2:
        stamp(c, 3 * W / 4 + 120, 640, "STILL WORTH IT", span(t, t0 + 2.2, t0 + 2.4), color="teal", rot=-6)


def s_1971(c, t, t0):
    collage_bg(c, t)
    index_card(c, 760, 540, 900, 560, rot=-2, seed=35)
    type_text(c, "15 AUGUST 1971", 760, 380, 76, span(t, T(H3, "nineteen") - 0.2, T(H3, "august") + 0.3), color=INK)
    type_text(c, "DOLLAR-GOLD LINK: CUT", 760, 520, 54, span(t, T(H3, "cut") - 0.2, T(H3, "link") + 0.4), color=RED_INK)
    type_text(c, "(Federal Reserve History)", 760, 640, 30, span(t, T(H3, "cut"), T(H3, "cut") + 0.6))
    q = span(t, T(H3, "august") - 0.1, T(H3, "days") + 0.3)
    if q > 0:
        tape(c, 1480, 360, 300, 70, rot=8)
        type_text(c, "India's Independence Day too", 1480, 470, 36, q, color=RED_INK)
        # small tricolour
        for i, col in enumerate(("#FF9933", "#FFFFFF", "#138808")):
            c.drawRect(skia.Rect(1400, 540 + i * 34, 1560, 574 + i * 34), paint(col, q))
        c.drawCircle(1480, 591, 12, paint("#000080", stroke=3))


# ---------------------------------------------------------------- DAY 1
def s_pledged(c, t, t0):
    collage_bg(c, t)
    tl = T(D1, "pledged")
    bangle_pair(c, 620, 620, 0.85, t, key="bp2")
    loan_file(c, 1380, 560, 1.0, t, key="file1")
    marker_line(c, [(860, 620), (1100, 560)], span(t, tl - 0.2, tl + 0.5), width=10)
    headline(c, "PLEDGED FOR LOANS", 620, 160, 60, span(t, tl - 0.2, tl + 0.4), seed=16)


def s_safe_gone(c, t, t0):
    collage_bg(c, t)
    ts = T(D1, "safe")
    loan_file(c, 760, 560, 1.15, t, peel=span(t, T(D1, "just") - 0.3, T(D1, "did") + 0.6), key="file2")
    headline(c, "THE LOAN STAYS. THE SAFETY GOES.", W / 2, 110, 52, span(t, ts - 0.3, ts + 0.4), seed=17)
    if t > T(D1, "suddenly") - 0.3:
        building(c, 1460, 920, 1.0, t, kind="office", key="lender")
        type_text(c, "THE LENDERS", 1460, 990, 48, span(t, T(D1, "lenders") - 0.2, T(D1, "lenders") + 0.4), color=RED_INK)
        kr("worried", x=1720, y=1060, s=0.5)(c, t, t0)


# ---------------------------------------------------------------- WEEK 1
def s_useful(c, t, t0):
    collage_bg(c, t)
    headline(c, "GOLD GETS... USEFUL", W / 2, 120, 64, span(t, T(W1, "useful") - 0.3, T(W1, "useful") + 0.3), seed=18)
    pie(c, 700, 600, 280, 0.054, span(t, T(W1, "five") - 0.3, T(W1, "electronics") + 0.4), t, col1="#2E8B57", col2=GOLD)
    numcard("≈5%", "of gold bought in 2025 → electronics (WGC)", T(W1, "five"), x=1380, y=600, w=640, h=340, big_size=140)(c, t, t0)


def s_phone(c, t, t0):
    collage_bg(c, t)
    phone_diagram(c, 700, 560, 1.15, t, p=span(t, T(W1, "thirtieth") - 0.3, T(W1, "gram") + 0.3))
    numcard("≈ 1/30 g", "of gold in a phone (EPA / USGS)", T(W1, "thirtieth"), x=1380, y=520, w=620, h=320, big_size=110)(c, t, t0)


def s_meme2(c, t, t0):
    """MEME 2: 'Nobody: / Engineers with cheap gold:' with KR gold-plating everyday things."""
    collage_bg(c, t)
    type_text(c, "Nobody:", 380, 170, 56, span(t, t0, t0 + 0.3))
    type_text(c, "Engineers with cheap gold:", 760, 270, 56, span(t, t0 + 0.4, t0 + 0.9))
    def kettle(k, x, col):
        k.drawOval(skia.Rect(x - 130, 560, x + 130, 800), paint(col))
        k.drawPath(skia.Path().moveTo(x + 110, 640).lineTo(x + 210, 580).lineTo(x + 200, 620).lineTo(x + 120, 700).close(), paint(col))
        k.drawRect(skia.Rect(x - 40, 530, x + 40, 570), paint(col))
    def bike(k, x, col):
        for dx in (-110, 110):
            k.drawCircle(x + dx, 740, 80, paint(col, stroke=18))
        k.drawPath(skia.Path().moveTo(x - 110, 740).lineTo(x - 10, 620).lineTo(x + 110, 740).moveTo(x - 10, 620).lineTo(x + 60, 620), paint(col, stroke=14))
    def pencil(k, x, col):
        k.drawRect(skia.Rect(x - 40, 520, x + 40, 760), paint(col))
        k.drawPath(skia.Path().moveTo(x - 40, 760).lineTo(x + 40, 760).lineTo(x, 840).close(), paint("#E9D8A6"))
    for i, (lab, x, fn) in enumerate([("KETTLE", 520, kettle), ("BICYCLE", 960, bike), ("PENCIL", 1400, pencil)]):
        q = span(t, t0 + 0.8 + i * 0.45, t0 + 1.1 + i * 0.45)
        col = GOLD if q > 0.5 else "#8E8A84"
        cutout(c, lambda k, x=x, fn=fn, col=col: fn(k, x, col), border=6, shadow=(4, 8))
        type_text(c, lab, x, 900, 42, 1.0)
        if q > 0:
            glow(c, x, 680, 200, "gold", 0.45 * q)
    stamp(c, 960, 990, "GOLD EVERYTHING", span(t, t0 + 2.3, t0 + 2.5), color="coral", rot=-4)
    kr_cutout(c, lambda k: draw_kr(k, 1740, 1040, 0.55, "happy", t))


def s_meme3(c, t, t0):
    """MEME 3: Expanding brain, redrawn with KR."""
    collage_bg(c, t)
    rows = [("Gold is rare", 0.0), ("Gold is useful", 0.9), ("Gold is valuable because we all agree", 1.8)]
    for i, (s_, d) in enumerate(rows):
        q = span(t, t0 + d, t0 + d + 0.4)
        if q <= 0:
            continue
        y = 220 + i * 290
        torn_strip(c, 760, y, 1100, 200, seed=60 + i, color=PAPER, rot=(-1 if i % 2 else 1))
        type_text(c, s_, 760, y, 50 if i < 2 else 44, q, color=(RED_INK if i == 2 else INK))
        cutout(c, lambda k, y=y, i=i: k.drawCircle(1560, y, 70 + i * 22, paint(["#C9A97A", "#E9B949", "#FFE08A"][i])), border=5, shadow=(3, 6))
        if i == 2:
            glow(c, 1560, y, 260, "gold", 0.6 * q)


def s_cube(c, t, t0):
    collage_bg(c, t)
    tc = T(W1, "cube")
    tower(c, 1180, 960, 260, 600, 7, t)
    type_text(c, "7 storeys", 1180, 1010, 36, span(t, T(W1, "sevenstorey") - 0.2, T(W1, "sevenstorey") + 0.4))
    gold_cube(c, 700, 960, 520, t, p=span(t, tc - 0.4, tc + 0.6))
    person(c, 1380, 960, 0.35, t, key="scale")
    headline(c, "ALL THE GOLD EVER MINED", W / 2, 110, 58, span(t, T(W1, "every", 1) - 0.2, T(W1, "every", 1) + 0.5), seed=20)
    numcard("22.6 m", "per side (World Gold Council)", T(W1, "twentytwo"), x=1640, y=760, w=460, h=260, big_size=90, rot=-3)(c, t, t0)


def s_agree(c, t, t0):
    collage_bg(c, t)
    for i in range(6):
        person(c, 300 + i * 264 + (0 if i < 3 else 0), 1000, 0.75, t, key=f"ag{i}", i=i, female=i % 2 == 1)
    cr = span(t, T(W1, "change") - 0.4, T(W1, "change") + 0.4)
    x, y = W / 2, 470
    glow(c, x, y, 330, "gold", 0.5 * (1 - cr))
    cutout(c, lambda k: (k.drawCircle(x, y, 190, paint(GOLD)), k.drawCircle(x, y, 150, paint(GOLD_D, stroke=10))), border=8, shadow=(6, 10))
    type_text(c, "WE AGREE", x, y, 54, span(t, T(W1, "agreed") - 0.3, T(W1, "agreed") + 0.3), color=INK)
    if cr > 0:
        marker_line(c, [(x - 20, y - 200), (x + 30, y - 90), (x - 25, y + 10), (x + 35, y + 110), (x - 5, y + 200)], cr, color=INK, width=9)
    for i in range(6):
        marker_line(c, [(300 + i * 264, 700), (x, y + 190)], span(t, t0 + i * 0.12, t0 + i * 0.12 + 0.5) * (1 - cr), color=RED_INK, width=4)
    headline(c, "VALUABLE BECAUSE EVERYONE AGREED", W / 2, 140, 54, span(t, T(W1, "agreed") - 0.3, T(W1, "agreed") + 0.4), seed=21)


# ---------------------------------------------------------------- TWIST
def s_price(c, t, t0):
    collage_bg(c, t)
    p = span(t, t0 + 0.2, t0 + 3.2)
    P = price_line(c, 260, 260, 1400, 600, p, t)
    tj = T(TW, "january")
    if t > tj:
        pk = P[5]
        marker_circle(c, pk[0], pk[1], 70, 70, span(t, tj, tj + 0.6))
        stamp(c, pk[0] + 40, pk[1] + 130, "ALL-TIME HIGH · JAN 2026", span(t, T(TW, "highest") - 0.1, T(TW, "highest") + 0.15), color="coral", rot=-4)
        type_text(c, "DEC 2026", P[-1][0], P[-1][1] + 70, 40, span(t, T(TW, "falling"), T(TW, "falling") + 0.5), color=INK)
    if t > T(TW, "third") - 0.2:
        stamp(c, 1500, 820, "−⅓ (USD)", span(t, T(TW, "third") - 0.1, T(TW, "third") + 0.15), color="coral", rot=-6)
    headline(c, "NOT A WHAT IF", W / 2, 110, 66, span(t, t0, t0 + 0.4), seed=22)
    src("Reuters · Al Jazeera · Dec 2026")(c, t, t0)


def s_trillion(c, t, t0):
    collage_bg(c, t)
    tw_ = T(TW, "twelve")
    q = span(t, tw_ - 0.5, tw_ + 1.6)
    bar_stack(c, W / 2, 820, 1.1, max(1, int(21 * (1 - 0.6 * q))), t, key="drain")
    v = 12.5 * span(t, tw_ - 0.3, tw_ + 1.2)
    type_text(c, f"${v:,.1f} TRILLION", W / 2, 300, 120, span(t, tw_ - 0.3, tw_), color=RED_INK)
    type_text(c, "of market value, on paper", W / 2, 420, 46, span(t, T(TW, "market") - 0.2, T(TW, "market") + 0.6))
    src("Calculated: WGC stock × price fall")(c, t, t0)


def s_note(c, t, t0):
    collage_bg(c, t)
    loan_file(c, W / 2, 560, 1.2, t, note="ADD GOLD|OR REPAY", note_p=span(t, T(TW, "add") - 0.3, T(TW, "add") + 0.3), key="file3")
    headline(c, "ALREADY HAPPENING IN INDIA", W / 2, 110, 54, span(t, T(TW, "already") - 0.2, T(TW, "already") + 0.4), seed=23)
    src("Reuters · Business Today, Dec 2026")(c, t, t0)


def s_slow(c, t, t0):
    collage_bg(c, t)
    bangle_pair(c, W / 2, 580, 1.0 + 0.04 * span(t, t0, t0 + 4), t, grey=0.0, key="bp3")
    headline(c, "DAY ONE... IN SLOW MOTION", W / 2, 900, 56, span(t, T(TW, "slow") - 0.3, T(TW, "slow") + 0.4), seed=24)


# ---------------------------------------------------------------- BANGLES HOME
def s_home(c, t, t0):
    """Callback to frame 0: same velvet tray, bangles whole and gold again."""
    collage_bg(c, t)
    velvet_tray(c, W / 2, 600, 1240, 560, t, key="tray2")
    bangle_pair(c, W / 2 - 40, 600, 1.15, t, grey=0.0, key="bp4")
    glow(c, W / 2, 600, 600, "gold", 0.35)
    headline(c, "SAME WEIGHT. SAME SHINE.", W / 2, 110, 60, span(t, T(BG, "same") - 0.2, T(BG, "same") + 0.5), seed=25)
    stamp(c, 1480, 930, "ONLY THE PROMISE CHANGED", span(t, T(BG, "promise") - 0.1, T(BG, "promise") + 0.15), color="coral", rot=-4)


def tease_bg(c, t):
    collage_bg(c, t)
    phone_diagram(c, W / 2, 640, 0.9, t, p=0.0, key="tph")
    c.drawRRect(rr(W / 2 - 140, 400, W / 2 + 140, 880, 20), paint("#F4EFE3"))
    padlock(c, W / 2, 610, 1.0, t, key="tlock")
    type_text(c, "ACCOUNT FROZEN", W / 2, 780, 34, 1.0, color=RED_INK)


# ---------------------------------------------------------------- the list: (start, shot, transition)
def SHOTS():
    return [
        # HOOK
        (0.0, s_cold, "cut"),
        (at(H1, "all", -0.2), layer(clip("shop_lights_off", start=1.0), hl("EVERY RING · EVERY COIN · EVERY BAR", T(H1, "all"), y=150, size=50)), "cut"),
        (at(H1, "for", -0.2), s_locker, "cut"),
        (at(H1, "a", -0.2), s_board, "cut"),
        # 9 AM
        (B(N9) - 0.3, card("9 AM", "The counter"), "fade"),
        (at(N9, "the", -0.2), layer(clip("jewellery_shop", start=0.5), hl("9 AM · THE JEWELLER", T(N9, "jeweller"), y=150, size=54)), "cut"),
        (at(N9, "slides", -0.3), layer(clip("slide_back", start=1.0), hl("HE ISN'T BUYING", T(N9, "isnt"), y=150, size=54)), "cut"),
        (at(N9, "nobody", -0.2), layer(clip("jewellery_shop", start=4.0), dim(0.45), hl("NOBODY IS BUYING", T(N9, "nobody"), y=540, size=80)), "cut"),
        (at(N9, "so", -0.2), s_nobody, "cut"),
        (at(N9, "biggest", -0.4), s_homes_vault, "cut"),
        (at(N9, "families", -0.8), s_vs_banks, "cut"),
        (at(N9, "that", -0.3), layer(clip("india_homes_night", rate=0.5), hl("THAT SMALLER VERSION?", T(N9, "that"), y=150, size=56)), "cut"),
        (at(N9, "happened", -0.3), layer(clip("city_crowd", start=1.5), dim(0.4), numcard("2026", "closer to your home than you think", T(N9, "twentysix"), x=W / 2, y=540, w=760, h=400, big_size=180, rot=-3)), "cut"),
        # HOUR 3
        (B(H3) - 0.3, card("HOUR 3", "The vaults"), "fade"),
        (at(H3, "lets", -0.2), s_lab, "cut"),
        (at(H3, "so", -0.2), s_pie_cb, "cut"),
        (at(H3, "america", -0.3), s_knox, "cut"),
        (at(H3, "real", -0.5), s_paper_vs_real, "cut"),
        (at(H3, "but", -0.2), s_meme1, "cut"),
        (at(H3, "movies", -0.4), layer(clip("wallet_note", start=4.0), hl("\"EVERY NOTE IS BACKED BY GOLD\"", T(H3, "movies"), y=150, size=48)), "cut"),
        (at(H3, "reality", -0.4), s_1971, "cut"),
        (at(H3, "wallet", -0.6), layer(clip("counting_notes", start=3.5), hl("IT NEEDS TRUST", T(H3, "trust"), y=960, size=62, seed=9, rot=2)), "cut"),
        # DAY 1
        (B(D1) - 0.4, card("DAY 1", "The loan"), "fade"),
        (at(D1, "millions", -0.2), layer(clip("bride_hands", rate=0.5), hl("NOT IN LOCKERS", T(D1, "lockers"), y=150, size=56)), "cut"),
        (at(D1, "theyre", -0.2), s_pledged, "cut"),
        (at(D1, "gold", -0.2), layer(clip("counting_notes", start=4.0), dim(0.45), numcard("₹23.3 lakh crore", "gold loans in India · ≈ $250 billion (CRIF, Sep 2026)", T(D1, "twentythree"), x=W / 2, y=560, w=1000, h=380, big_size=110)), "cut"),
        (at(D1, "today", -0.2), layer(clip("slide_back", start=6.0), dim(0.45), hl("THE GOLD BEHIND THEM: WORTH ZERO", T(D1, "nothing"), y=540, size=70)), "cut"),
        (at(D1, "dont", -0.6), s_safe_gone, "cut"),
        # WEEK 1
        (B(W1) - 0.4, card("WEEK 1", "Cheap gold"), "fade"),
        (at(W1, "gold", -0.3), layer(clip("circuit_gold", start=3.0), dim(0.4), hl("GOLD GETS... USEFUL", T(W1, "useful") - 0.3, y=150, size=60),
                                     numcard("≈5%", "of gold bought in 2025 goes into electronics (WGC)", T(W1, "five"), x=W / 2, y=600, w=900, h=360, big_size=150)), "cut"),
        (at(W1, "your", -0.2), s_phone, "cut"),
        (at(W1, "never", -0.5), layer(clip("phone_hand", start=3.0), hl("NEVER RUSTS · CARRIES ELECTRICITY", T(W1, "rusts"), y=150, size=50),
                                     hl("WE JUST COULDN'T AFFORD IT", T(W1, "afford"), y=960, size=50, seed=9, rot=2)), "cut"),
        (at(W1, "now", -0.2), layer(clip("circuit_gold"), hl("CHIPS", T(W1, "chips"), x=420, y=960, size=60)), "cut"),
        (at(W1, "cables", -0.2), layer(clip("chips_cables"), hl("CABLES · CONNECTORS", T(W1, "cables"), x=760, y=960, size=56)), "cut"),
        (at(W1, "everywhere", -0.6), s_meme2, "cut"),
        (at(W1, "tell", -0.3), comment_prompt("Gold cheaper than steel: you'd make...?", bg=collage_bg), "cut"),
        (at(W1, "which", -0.2), s_meme3, "cut"),
        (at(W1, "bit", -0.5), s_cube, "cut"),
        (at(W1, "surprised", -0.7), layer(clip("jewellery_shop", start=5.0), dim(0.35), hl("IF THAT CUBE SURPRISED YOU: HIT LIKE", T(W1, "like") - 0.6, y=540, size=52)), "cut"),
        (at(W1, "most", -1.0), layer(clip("jewellery_boxes", start=5.0), hl("JUST... SITTING THERE", T(W1, "sat"), y=150, size=56)), "cut"),
        (at(W1, "agreed", -4.6), s_agree, "cut"),
        # TWIST (hard silence before it)
        (B(TW) - 1.2, card("2026", "Not a what if"), "fade"),
        (at(TW, "in", -0.2), s_price, "cut"),
        (at(TW, "falling", -0.3), layer(clip("stock_screen", start=2.0), dim(0.2), hl("DOWN ABOUT A THIRD (IN DOLLARS)", T(TW, "third"), y=150, size=54)), "cut"),
        (at(TW, "but", -0.2), layer(clip("stock_screen", start=12.0), dim(0.55), numcard("$12.5 trillion", "of market value, on paper", T(TW, "twelve"), x=W / 2, y=540, w=980, h=380, big_size=120), src("Calculated: WGC stock × price fall")), "cut"),
        (at(TW, "and", -0.3), layer(clip("loan_shop_dusk", start=1.0), hl("INDIA, DECEMBER 2026", T(TW, "india"), y=150, size=54)), "cut"),
        (at(TW, "asking", -0.4), s_note, "cut"),
        (at(TW, "day", -0.3), s_slow, "cut"),
        # HOME
        (B(BG) - 0.3, s_home, "fade"),
        (at(BG, "and", -0.2), layer(clip("counting_notes", start=1.0), hl("SAME PROMISE", T(BG, "promise", 2), y=960, size=62, seed=9, rot=2)), "cut"),
        (at(BG, "familys", -0.4), comment_prompt("Your family's gold: SELL or HOLD?", bg=collage_bg), "cut"),
        (at(BG, "subscribe", -0.2), layer(clip("india_homes_night", rate=0.5), dim(0.3), hl("A NEW WHAT IF EVERY COUPLE OF DAYS", T(BG, "subscribe"), y=150, size=48)), "cut"),
        (at(BG, "time", -0.5), tease("NEXT: What if your bank account froze tomorrow?", bg=tease_bg), "fade"),
        (E(LAST_BEAT) + 0.3, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
