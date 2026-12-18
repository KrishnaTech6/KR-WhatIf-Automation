"""Short + Reel plans for 'What If You Could Read Anyone's Mind?' (atlas, native 9:16, standard captions).
Short = the shock (60,000 is a myth; ~11 thoughts a second on one train), loops back to the struck-out 60,000.
Reel = the feeling (your partner guesses 5 of 20, sure of 13)."""
from krwi.vertical import scene, native, vclip, vbig, vcount, vstack, vbg  # noqa: F401
from krwi.timeline import T as MT, at as MAT, B as MB, E as ME  # noqa: F401
from art import *  # noqa: F401,F403

VW, VH = 1080, 1920
HOOK = {"short": "60,000? WRONG.", "reel": "YOUR PARTNER: 5 / 20"}
SUB = {"short": "", "reel": ""}
FIX = {"eleven": "11", "five": "5", "twenty": "20", "thirteen": "13"}
CAPTIONS = "standard"   # gold-worthless-overnight used bold; never two in a row


def vlayer(*fns):
    def f(c, t, t0):
        for g in fns:
            g(c, t, t0)
    f.kind = getattr(fns[0], "kind", None); f.clip = getattr(fns[0], "clip", None)
    return f


def vdim(a=0.4):
    return lambda c, t, t0: c.drawRect(skia.Rect(0, 0, VW, VH), paint("space", a))


def vlabel(s, when, y=300, size=64, color="cream"):
    def f(c, t, t0):
        p = 1.0 if when <= 0 else span(t, when, when + 0.45)
        if p > 0:
            w = min(VW - 60, len(s) * size * 0.62 + 70)
            r = skia.RRect.MakeRectXY(skia.Rect(VW / 2 - w / 2, y - size * 0.95, VW / 2 + w / 2, y + size * 0.55), 22, 22)
            c.drawRRect(r, paint("space", 0.62 * p))
            big_text(c, s, VW / 2, y, size, p, color)
    return f


# ---------------------------------------------------------------- SHORT
def v_myth(vt=None):
    """Frame 0 / loop frame: a glowing head, '60,000' huge above it, struck out in coral, 'WRONG.'"""
    def f(c, t, t0):
        vbg(c, t)
        mind_head(c, VW / 2, 1080, 1.15, t)
        ribbon(c, VW / 2 + 10, 800, t, 7, length=200, s=1.3, a=1.0, bold=True)
        big_text(c, "60,000", VW / 2, 420, 190, 1.0, "cream")
        c.drawLine(170, 380, 910, 330, paint("coral", stroke=24))
        big_text(c, "THOUGHTS A DAY?", VW / 2, 540, 70, 1.0, "cream")
        stamp(c, VW / 2, 680, "WRONG.", 1.0, color="coral", rot=-8)
    return f


def v_tenth(vt):
    def f(c, t, t0):
        vbg(c, t)
        paper(c, VW / 2, 520, 1.1, "Queen's University", "Nat. Comms · 2020", color="teal", rot=-3, a=span(t, t0, t0 + 0.4))
        tt = vt.T("tenth")
        counter_text(c, 60000, 6200, ease(span(t, t0 + 0.4, tt + 0.3)), lambda v: f"{v:,.0f}", VW / 2, 1020, 150, "gold")
        big_text(c, "≈ A TENTH", VW / 2, 1160, 70, span(t, tt - 0.2, tt + 0.3), "cream")
    return f


def v_head(vt):
    def f(c, t, t0):
        vbg(c, t)
        mind_head(c, VW / 2, 900, 1.35, t, glow_a=span(t, t0, t0 + 0.5))
        big_text(c, "NOW IMAGINE...", VW / 2, 320, 72, span(t, t0, t0 + 0.4), "gold")
    return f


def v_train(vt):
    def f(c, t, t0):
        vbg(c, t)
        te = vt.T("eleven")
        for row in range(3):
            for i in range(6):
                k = row * 6 + i
                x = 110 + i * 172 + (60 if row % 2 else 0)
                y = 760 + row * 230
                c.drawPath(head_path(x, y, 0.36), paint("#07040F", 0.95))
                ribbon(c, x + 14, y - 80, t, k, length=200 + 160 * span(t, te - 0.5, te + 0.5), s=0.9, a=1.0, bold=True)
        big_text(c, "≈ 11", VW / 2, 360, 200, span(t, te - 0.3, te + 0.2), "gold")
        big_text(c, "THOUGHTS EVERY SECOND", VW / 2, 470, 58, span(t, te, te + 0.4), "cream")
    return f


def v_eye(vt):
    def f(c, t, t0):
        vbg(c, t, tint="magenta")
        mind_head(c, VW / 2, 1150, 1.0, t)
        machine_eye(c, VW / 2, 500, 230, span(t, t0, t0 + 0.6), t, look=0.0)
        big_text(c, "SOMEONE'S BUILDING IT", VW / 2, 820, 62, span(t, vt.T("machine") - 0.2, vt.T("machine") + 0.3), "cream")
    return f


def plan_short(vt):
    return [
        native(0.0, v_myth()),                                                              # frame 0 = loop frame
        native(vt.T("scientists") - 0.2, v_tenth(vt)),
        native(vt.T("now") - 0.2, v_head(vt)),
        native(vt.T("step") - 0.2, vlayer(vclip("subway_v", start=4.0), vlabel("100 PEOPLE. NOBODY SPEAKING.", vt.T("hundred") - 0.2, y=330, size=52))),
        native(vt.T("youd") - 0.2, v_train(vt)),
        native(vt.T("every", 2) - 0.2, vlayer(vclip("smile_v", start=1.0), vdim(0.2),
                                           lambda c, t, t0: ribbon(c, 560, 420, t, 3, length=320, s=1.6, a=span(t, t0, t0 + 0.6), bold=True),
                                           vlabel("EVERY POLITE FACE...", vt.T("every", 2), y=1150, size=60))),
        native(vt.T("and") - 0.2, v_eye(vt)),
        native(vt.T("full") - 0.2, vlayer(vclip("doors_v", start=2.0), vdim(0.3), vlabel("FULL STORY ON THE CHANNEL", vt.T("full"), y=330, size=54))),
        native(vt.T("so") - 0.1, v_myth()),                                                 # loop back to frame 0
    ]


# ---------------------------------------------------------------- REEL
def v_score(vt=None):
    """Frame 0: two heads back to back, a 5/20 scorecard between them."""
    def f(c, t, t0):
        vbg(c, t)
        c.save(); c.translate(VW / 2 + 130, 0); c.scale(-1, 1); c.translate(-(VW / 2 + 130), 0)
        mind_head(c, VW / 2 + 130, 1100, 0.9, t, ring=0.0)
        c.restore()
        mind_head(c, VW / 2 - 130, 1100, 0.9, t, ring=0.0)
        scorecard(c, VW / 2, 560, "Your partner reads your mind", "5 / 20", "", 1.0, color="coral", w=880, h=420)
    return f


def v_sheets(vt):
    def f(c, t, t0):
        vbg(c, t)
        t5, t13 = vt.T("five", 2), vt.T("thirteen")
        q = span(t, t0, t0 + 0.4)
        for side in (-1, 1):
            x = VW / 2 + side * 250
            for k in range(6):
                yy = 1380 + k * 46
                c.drawRect(skia.Rect(x - 160, yy, x - 160 + 320 * span(t, t0 + 0.3 + k * 0.4, t0 + 0.7 + k * 0.4), yy + 14), paint("cream", 0.8 * q))
        big_text(c, "GUESS EACH OTHER'S ANSWERS", VW / 2, 300, 54, q, "cream")
        scorecard(c, VW / 2, 560, "Guessed right", "5 / 20", "couples, years together", span(t, t5 - 0.3, t5 + 0.2), color="coral", w=820, h=420)
        scorecard(c, VW / 2, 1080, "They were sure", "13 / 20", "", span(t, t13 - 0.3, t13 + 0.2), color="teal", w=820, h=420)
    return f


def v_wish(vt):
    def f(c, t, t0):
        vbg(c, t)
        p = span(t, t0, t0 + 0.8)
        for side in (-1, 1):
            x = VW / 2 + side * 230
            c.save()
            if side > 0:
                c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
            mind_head(c, x, 1050, 0.75, t, glow_a=p, ring=0.0)
            c.restore()
            ribbon(c, x, 800, t, 5 + side, length=320 * p, s=1.2, a=p, bold=True)
        big_text(c, "WOULD YOU WANT TO?", VW / 2, 360, 70, span(t, vt.T("would") - 0.2, vt.T("would") + 0.3), "gold")
    return f


def plan_reel(vt):
    return [
        native(0.0, v_score()),
        native(vt.T("your") - 0.2, vlayer(vclip("couple_sad_v", start=0.5), vlabel("YOUR PARTNER CAN'T READ YOUR MIND", vt.T("your"), y=330, size=46))),
        native(vt.T("in") - 0.2, v_sheets(vt)),
        native(vt.T("so") - 0.2, vlayer(vclip("couple_walk", focus=0.55), vlabel("MOSTLY GUESSING", vt.T("guessing") - 0.3, y=330, size=60))),
        native(vt.T("and", 2) - 0.2, vlayer(vclip("couple_sad_v", start=5.0), vlabel("YOU'RE GUESSING TOO", vt.T("guessing", 2) - 0.3, y=330, size=56))),
        native(vt.T("full") - 0.2, vbig("FULL STORY ON YOUTUBE", "KR's What If Explained", size=74)),
        native(vt.T("but") - 0.2, v_wish(vt)),
    ]
