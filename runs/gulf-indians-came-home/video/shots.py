"""Shot list for 'What If Every Indian in the Gulf Came Home Tomorrow?' (collage, real footage + paper scenes).
Each shot: (start_time, fn(c, t, t0), transition). Times are anchored to words with T / at / B / E."""
from gulf import *  # noqa: F401,F403
import gulf as G

HK, H1, D1, W1, W2, M1, RW, BH = "hook", "hour_one", "day_one", "week_one", "week_two", "month_one", "the_real_world", "back_home"


def L(name, *fns, start=0.0, d=0.0, bright=0.0, **kw):
    """Real footage with collage pieces on top."""
    return layer(*([clip(name, start=start, **kw)] + ([lift(bright)] if bright else []) + ([dim(d)] if d else []) + list(fns)))


def ask(q, when):
    def f(c, t, t0):
        comment_card(c, W / 2, 880, 1.12, q, span(t, when, when + 0.6), t)
    return f


def wi(c, t, t0):
    whatif(c, t)


def lbl(s, x, y, when, size=56, rot=-3):
    def f(c, t, t0):
        G.tag_(c, s, x, y, size, span(t, when - 0.15, when + 0.25), rot)
    return f


def third(c, t, t0):
    """₹30,000 then, barely a third now."""
    w = T(M1, "making")
    dx, dy, _ = jit("th", t, 1.4)
    index_card(c, 1430 + dx, 640 + dy, 700, 470, rot=2, seed=50)
    type_text(c, "THEN", 1180 + dx, 540 + dy, 44, 1.0, align="left"); c.drawRect(skia.Rect(1180 + dx, 575 + dy, 1680 + dx, 635 + dy), paint("#2E8B57")); type_text(c, "₹30,000", 1430 + dx, 605 + dy, 48, 1.0, color="#FFFFFF")
    p = ease_out(span(t, w - 0.1, w + 0.5))
    if p > 0:
        type_text(c, "NOW", 1180 + dx, 700 + dy, 44, 1.0, align="left"); c.drawRect(skia.Rect(1180 + dx, 735 + dy, 1180 + 158 * p + dx, 795 + dy), paint(RED_INK)); type_text(c, "barely a third", 1370 + dx, 765 + dy, 44, p, color=RED_INK, align="left")


def SHOTS():
    return [
        (0.0, s_landing, "cut"),
        (at(HK, "thats", -0.15), s_crore, "cut"),
        (at(HK, "and", -0.2), s_ticket, "cut"),
        (at(HK, "so", -0.15), s_stops, "cut"),
        # HOUR ONE
        (B(H1) - 0.6, chap("HOUR 1", "The airport", "terminal2", start=1.0), "fade"),
        (at(H1, "even", -0.15), L("bags_two", hl("NOBODY IN YOUR FAMILY THERE?", T(H1, "nobody"), y=960, size=56), start=0.5), "cut"),
        (at(H1, "your", -0.15, 2), L("delhi_st", pump(T(H1, "could") - 0.1, T(H1, "more") + 0.6, x=1420, u0=0.0, u1=0.25), hl("YOUR PETROL COULD COST MORE", T(H1, "petrol"), x=640, y=930, size=50), start=4.0, d=0.35), "cut"),
        (at(H1, "and", -0.15), s_which, "cut"),
        # DAY ONE
        (B(D1) - 0.6, chap("DAY 1", "The phone", "palms_v", start=5.0, focus=0.5), "fade"),
        (at(D1, "in", -0.15), L("palms_v", lbl("KERALA", 330, 150, T(D1, "house"), 72), start=6.7, focus=0.5), "cut"),
        (at(D1, "a", -0.4, 2), s_waiting, "cut"),
        (at(D1, "her", -0.15, 3), s_nexttoher, "cut"),
        (at(D1, "and", -0.15), L("counting_notes", hl("IT'S A LOT OF MONEY", T(D1, "lot"), y=960, size=60), start=0.5), "cut"),
        (at(D1, "if", -0.15), L("dubai_wide", share, start=60.0, d=0.45), "cut"),
        (at(D1, "that", -0.15), L("boy_wait", lbl("SCHOOL FEES", 400, 930, T(D1, "school"), 72), start=5.0), "cut"),
        (at(D1, "a", -0.2, 5), L("phone_table", bill, start=2.0, push=(1.0, 1.0)), "cut"),
        (at(D1, "sisters", -0.05), L("bride_hands", lbl("A WEDDING", 420, 160, T(D1, "sisters") + 0.2, 72), start=0.2, rate=0.8), "cut"),
        (at(D1, "today", -0.05), L("phone_hand", zero, start=1.0, d=0.15), "cut"),
        # WEEK ONE
        (B(W1) - 0.6, chap("WEEK 1", "Your petrol", "delhi_st", start=8.0), "fade"),
        (at(W1, "maybe", -0.15), L("blr_traffic", hl("NOT YOUR PROBLEM. RIGHT?", T(W1, "problem"), y=960, size=60), start=0.5), "cut"),
        (at(W1, "well", -0.15), L("port", gap, pump(T(W1, "well"), T(W1, "feel"), x=1790, y=1010, s=0.3, u0=0.25, u1=0.9), start=5.0, d=0.62), "cut"),
        (at(W1, "and", -0.15), L("counting_notes", twofive, pump(T(W1, "well"), T(W1, "feel"), x=1790, y=1040, s=0.3, u0=0.25, u1=0.9), start=0.5, d=0.62), "cut"),
        (at(W1, "take", -0.15), L("oil_ship", hl("FEWER DOLLARS TO BUY OIL", T(W1, "fewer"), y=150, size=62), pump(T(W1, "well"), T(W1, "feel"), x=1790, y=1010, s=0.3, u0=0.25, u1=0.9), start=6.0), "cut"),
        (at(W1, "so", -0.15, 2), L("oil_ship", rupee, pump(T(W1, "well"), T(W1, "feel"), x=1790, y=1010, s=0.3, u0=0.25, u1=0.9), start=14.0, d=0.55), "cut"),
        (at(W1, "and", -0.15, 3), L("blr_traffic", pump(T(W1, "feel") - 0.3, T(W1, "pump") + 0.2, x=1420, u0=0.8, u1=1.08), hl("YOU FEEL IT HERE", T(W1, "feel"), x=640, y=930, size=62), start=5.0, d=0.35), "cut"),
        (at(W1, "does", -0.15), L("family_table_v", ask("WHICH COUNTRY IS YOUR FAMILY IN?", T(W1, "family") - 0.2), start=2.0, d=0.12), "cut"),
        # WEEK TWO
        (B(W2) - 0.6, chap("WEEK 2", "The missing third", "dubai_sea", start=1.0), "fade"),
        (at(W2, "and", -0.15), s_uae, "cut"),
        (at(W2, "where", -0.2), L("dubai_wide", lbl("DUBAI", 330, 160, T(W2, "dubai"), 84), start=6.0), "cut"),
        (at(W2, "about", -0.1, 2), s_onethree, "cut"),
        (at(W2, "so", -0.05), s_shut, "cut"),
        (at(W2, "building", -0.1), L("crane_v", lbl("QUIET", 380, 900, T(W2, "go"), 90), lambda c, t, t0: whatif(c, t, x=230, y=84), start=8.0, focus=0.5), "cut"),
        (at(W2, "and", -0.1, 2), L("bell", lbl("NOBODY", 1480, 200, T(W2, "answers"), 90, 3), lambda c, t, t0: whatif(c, t, x=230, y=84), start=2.0), "cut"),
        (at(W2, "we", -0.15), s_america, "cut"),
        (at(W2, "but", -0.15), s_onefour, "cut"),
        (at(W2, "if", -0.15), layer(s_onefour, kr("happy", x=1700, y=1060, s=0.95), hl("LEAVE A LIKE", T(W2, "like") - 0.1, x=700, y=1000, size=64, seed=9)), "cut"),
        # MONTH ONE
        (B(M1) - 0.6, chap("MONTH 1", "The job hunt", "city_crowd", start=1.0), "fade"),
        (at(M1, "the", -0.1), s_savings, "cut"),
        (at(M1, "so", -0.15), s_crowdwork, "cut"),
        (at(M1, "heres", -0.15), L("jewellery_shop", lbl("SAUDI ARABIA", 420, 150, T(M1, "one", 2), 64), numcard("₹30,000", "a month, at a jewellery shop", T(M1, "thirty"), x=1400, y=720, w=760, h=330, big_size=140), src("Real example: Reuters, May 2026 · not his actual shop", T(M1, "real"), x=590, y=1030), start=0.0), "cut"),
        (at(M1, "in", -0.15, 2), L("tea_stall", lbl("KANPUR, MAY 2026", 460, 150, T(M1, "may"), 64), third, start=0.5, bright=0.42), "cut"),
        (at(M1, "now", -0.15, 2), L("station1", hl("LAKHS OF PEOPLE. SAME MONTH.", T(M1, "lakhs"), y=960, size=58), lambda c, t, t0: whatif(c, t, x=230, y=84), start=1.0), "cut"),
        (at(M1, "and", -0.15), L("station2", jobs, start=13.5, d=0.6, rate=0.8), "cut"),
        (at(M1, "so", -0.15, 2), s_twoelec, "cut"),
        # THE REAL WORLD
        (B(RW) - 0.6, card("FOR REAL", "What already happened"), "fade"),
        (at(RW, "because", -0.15), s_1990, "cut"),
        (at(RW, "one", -0.15), s_boy, "cut"),
        (at(RW, "during", -0.15), L("rain_kerala_v", covid, start=2.0, d=0.35), "cut"),
        (at(RW, "and", -0.15, 4), s_war, "cut"),
        (at(RW, "youd", -0.15), s_rush, "cut"),
        (at(RW, "and", -0.15, 6), s_didfly, "cut"),
        (at(RW, "but", -0.15), L("dubai_wide", stayed, start=20.0, d=0.35), "cut"),
        (at(RW, "some", -0.15), L("dubai_wide", reasons, start=30.0, d=0.5), "cut"),
        (at(RW, "and", -0.15, 7), s_vacancy, "cut"),
        # BACK HOME
        (B(BH) - 0.3, L("palms_v", lbl("BACK HOME", 380, 150, T(BH, "back"), 72), start=8.5, focus=0.5), "fade"),
        (at(BH, "her", -0.15), s_table, "cut"),
        (at(BH, "but", -0.15), s_goesout, "cut"),
        (at(BH, "if", -0.15), layer(s_goesout, dim(0.15), ask("WHAT WORK WOULD THEY DO HERE?", T(BH, "what") - 0.2)), "cut"),
        (at(BH, "and", -0.15, 2), L("delhi_st", kr("pointing", x=430, y=1050, s=1.0), hl("SUBSCRIBE", T(BH, "subscribe"), x=1130, y=800, size=90), start=1.0, d=0.2), "cut"),
        (at(BH, "next", -0.15, 2), s_tease, "cut"),
        (E(BH) + 0.3, end_screen(), "fade"),
    ]


LAST_BEAT = BEAT_KEYS[-1]
