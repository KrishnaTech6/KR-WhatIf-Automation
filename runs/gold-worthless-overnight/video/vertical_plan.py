"""Short + Reel plans for 'What If Gold Became Worthless Overnight?' (collage, native 9:16, bold captions).
Short = the shock (Indian homes beat 10 central banks), loops back to the locker. Reel = the feeling (the cube, value = agreement)."""
from krwi.vertical import scene, native, vclip, vbig, vcount, vstack, vbg  # noqa: F401
from krwi.timeline import T as MT, at as MAT, B as MB, E as ME  # noqa: F401
from art import *  # noqa: F401,F403

VW, VH = 1080, 1920
HOOK = {"short": "BIGGEST GOLD VAULT? NOT A BANK", "reel": "ALL GOLD EVER MINED FITS IN THIS"}
SUB = {"short": "", "reel": ""}
FIX = {"ten": "10", "five": "5", "percent": "%", "twentytwo": "22", "twenty-two": "22", "k": "K", "r's": "R's"}
CAPTIONS = "bold"   # fact-led verticals; the last video used standard


def vhl(text, when, y=300, size=58, seed=3, rot=-2, x=VW / 2):
    def f(c, t, t0):
        p = 1.0 if when <= 0 else span(t, when, when + 0.5)
        if p > 0:
            dx, dy, a = jit("vh" + text[:6], t)
            headline(c, text, x + dx, y + dy, size, p, seed=seed, rot=rot)
    return f


def vlayer(*fns):
    def f(c, t, t0):
        for g in fns:
            g(c, t, t0)
    f.kind = getattr(fns[0], "kind", None); f.clip = getattr(fns[0], "clip", None)
    return f


def vdim(a=0.35):
    return lambda c, t, t0: c.drawRect(skia.Rect(0, 0, VW, VH), paint("#000000", a))


def vcard(big, sub, when, y=760, w=860, h=420, size=150, rot=-3, seed=21):
    def f(c, t, t0):
        q = ease_out(span(t, when - 0.1, when + 0.3))
        if q <= 0:
            return
        dx, dy, a = jit("vc" + big, t)
        c.save(); c.translate(VW / 2 + dx, y + dy); c.scale(0.6 + 0.4 * q, 0.6 + 0.4 * q)
        index_card(c, 0, 0, w, h, rot=rot, seed=seed)
        type_text(c, big, 0, -30, size, 1.0, color=RED_INK)
        type_text(c, sub, 0, h / 2 - 60, 36, span(t, when + 0.2, when + 0.8))
        c.restore()
    return f


# ---------------------------------------------------------------- SHORT
def v_vault(vt=None, loop=False):
    """Frame 0 / loop frame: a huge gold pile 'Indian homes' > a small pile 'top 10 central banks, combined'."""
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        glow(c, VW / 2, 640, 520, "gold", 0.7)
        bar_stack(c, VW / 2, 820, 1.05, 21, t, key="vvbig")
        torn_strip(c, VW / 2, 900, 640, 84, seed=83, color=PAPER, rot=-2)
        type_text(c, "INDIAN HOMES", VW / 2, 902, 58, 1.0, color=RED_INK)
        type_text(c, ">", VW / 2, 1010, 110, 1.0, color=RED_INK)
        bar_stack(c, VW / 2, 1170, 0.5, 6, t, key="vvsmall", col="#C9A97A")
        type_text(c, "TOP 10 CENTRAL BANKS, COMBINED", VW / 2, 1240, 40, 1.0, color=INK)
    return f


def v_stacks(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        headline(c, "INDIAN HOMES", VW / 2, 300, 64, span(t, t0, t0 + 0.4), seed=7)
        bar_stack(c, VW / 2, 900, 0.9, 21, t, key="vih")
        for i in range(10):
            q = span(t, vt.T("ten", 2) - 0.4 + i * 0.07, vt.T("ten", 2) + i * 0.07)
            if q > 0:
                bar_stack(c, 150 + (i % 5) * 195, 1200 + (i // 5) * 0 + (0 if i < 5 else 150), 0.34, 3, t, key=f"vcb{i}")
        type_text(c, "> TOP 10 CENTRAL BANKS, COMBINED", VW / 2, 1420, 38, span(t, vt.T("central", 2) - 0.2, vt.T("central", 2) + 0.6), color=RED_INK)
        torn_strip(c, VW / 2, 1520, 520, 50, seed=77, color=PAPER, rot=-1)
        type_text(c, "ASSOCHAM 2026 · HSBC 2025", VW / 2, 1522, 26, 1.0)
    return f


def v_grey(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        velvet_tray(c, VW / 2, 900, 960, 520, t, key="vtray")
        g = span(t, vt.T("worthless") - 0.3, vt.T("worthless") + 1.2)
        bangle_pair(c, VW / 2, 900, 0.85, t, grey=0.85 * g, key="vbp")
        crumbs(c, VW / 2 + 220, 940, 240, t, t0, g)
        headline(c, "GOLD = WORTHLESS?", VW / 2, 330, 64, span(t, t0, t0 + 0.4), seed=9)
        headline(c, "FAMILIES LOSE FIRST", VW / 2, 1300, 54, span(t, vt.T("families") - 0.2, vt.T("families") + 0.4), seed=10, rot=2)
    return f


def v_file(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        loan_file(c, VW / 2, 920, 1.15, t, peel=span(t, vt.T("nothing") - 0.3, vt.T("behind") + 0.5), key="vfile")
        headline(c, "THE LOANS ON IT", VW / 2, 330, 60, span(t, t0, t0 + 0.4), seed=11)
    return f


def v_board(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        rate_board(c, VW / 2, 860, 1.4, t, drop=span(t, vt.T("already") - 0.3, vt.T("already") + 0.5), key="vboard")
        headline(c, "ALREADY STARTED", VW / 2, 1300, 66, span(t, vt.T("already") - 0.2, vt.T("already") + 0.4), seed=12, rot=2)
    return f


def plan_short(vt):
    return [
        native(0.0, v_vault()),                                                      # frame 0 = the loop frame
        native(vt.T("add") - 0.2, v_stacks(vt)),
        native(vt.T("so") - 0.2, v_grey(vt)),
        native(vt.T("bangles") - 0.2, vlayer(vclip("bride_hands", rate=0.5, focus=0.5), vhl("BANGLES · CHAINS · WEDDING COINS", vt.T("bangles"), y=330, size=44))),
        native(vt.T("even") - 0.2, v_file(vt)),
        native(vt.T("scariest") - 0.4, v_board(vt)),
        native(vt.T("whole") - 0.3, vlayer(vclip("jewellery_shop", start=1.0, focus=0.5), vdim(0.3), vhl("FULL STORY ON THE CHANNEL", vt.T("whole"), y=330, size=50))),
        native(vt.T("because") - 0.2, v_vault(loop=True)),                           # loop back to frame 0
    ]


# ---------------------------------------------------------------- REEL
def v_cube(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        tower(c, 880, 1150, 200, 620, 7, t, key="vtower")
        gold_cube(c, 400, 1150, 500, t, p=1.0, key="vcube")
        person(c, 1020, 1150, 0.32, t, key="vscale")
        torn_strip(c, VW / 2, 1240, 760, 84, seed=85, color=PAPER, rot=-1)
        type_text(c, "ONE CUBE · 22.6 m = 7 STOREYS", VW / 2, 1242, 48, 1.0, color=RED_INK)
    return f


def v_agree(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        x, y = VW / 2, 820
        cr = span(t, vt.T("stops") - 0.3, vt.T("agreeing") + 0.4) if vt.T("stops") else 0.0
        glow(c, x, y, 300, "gold", 0.5 * (1 - cr))
        cutout(c, lambda k: (k.drawCircle(x, y, 200, paint(GOLD)), k.drawCircle(x, y, 160, paint(GOLD_D, stroke=10))), border=8, shadow=(6, 10))
        type_text(c, "WE AGREE", x, y, 56, 1.0, color=INK)
        for i in range(4):
            person(c, 170 + i * 250, 1380, 0.6, t, key=f"vag{i}", i=i, female=i % 2 == 1)
        if cr > 0:
            marker_line(c, [(x - 20, y - 210), (x + 30, y - 90), (x - 25, y + 10), (x + 35, y + 110), (x - 5, y + 210)], cr, color=INK, width=9)
        headline(c, "EVERYONE AGREED", VW / 2, 330, 64, span(t, t0, t0 + 0.4), seed=13)
    return f


def plan_reel(vt):
    return [
        native(0.0, v_cube(vt)),
        native(vt.T("and") - 0.2, vlayer(vclip("jewellery_boxes", start=1.0, focus=0.5), vhl("MOST OF IT JUST SITS THERE", vt.T("sits"), y=330, size=48))),
        native(vt.T("only", 2) - 0.2, vlayer(vclip("circuit_gold", start=2.0, focus=0.5), vdim(0.35), vcard("≈5%", "goes into electronics (WGC 2025)", vt.T("five"), w=900, h=460, size=200))),
        native(vt.T("so") - 0.2, vlayer(vclip("bride_hands", rate=0.5, focus=0.5), vhl("YOUR MOTHER'S GOLD: WHY SO PRECIOUS?", vt.T("so"), y=330, size=42))),
        native(vt.T("because") - 0.2, v_agree(vt)),
        native(vt.T("full") - 0.2, vlayer(vclip("jewellery_shop", start=2.0, focus=0.5), vdim(0.35), vhl("FULL STORY ON YOUTUBE", vt.T("full"), y=330, size=52))),
    ]
