"""Short + Reel for 'What If Every Indian in the Gulf Came Home Tomorrow?' (collage, native 9:16, standard captions).
Short = the shock (one in three, gone). Reel = the feeling (the money didn't come, your brother did)."""
from krwi.vertical import native, vclip  # noqa: F401
from gulf import *  # noqa: F401,F403
import gulf as G

VW, VH = 1080, 1920
HOOK = {"short": "1 IN 3 HERE IS INDIAN", "reel": "NO MONEY THIS MONTH"}
SUB = {"short": "", "reel": ""}
FIX = {}
CAPTIONS = "standard"


def vhl(text, when, y=300, size=58, seed=3, rot=-2, x=VW / 2, ink=INK):
    def f(c, t, t0):
        p = span(t, when, when + 0.45)
        if p > 0:
            dx, dy, a = jit("vh" + text[:6], t)
            headline(c, text, x + dx, y + dy, size, p, seed=seed, rot=rot, ink=ink)
    return f


def vlayer(*fns):
    def f(c, t, t0):
        for g in fns:
            g(c, t, t0)
    f.kind = getattr(fns[0], "kind", None); f.clip = getattr(fns[0], "clip", None)
    return f


def vdim(a=0.35):
    return lambda c, t, t0: c.drawRect(skia.Rect(0, 0, VW, VH), paint("#000000", a))


def vwi(c, t, t0=0):
    whatif(c, t, x=205, y=235)


def v_street(gone_at, base=0.0):
    """Frame 0 of the Short: a UAE street; every third person has a suitcase and is walking out, leaving a dashed gap."""
    def f(c, t, t0):
        street(c, t, gone_at, [(1190, 0.78, 6), (1540, 1.2, 5), (1880, 1.45, 4)], w=VW, h=VH, ground=1000, burj=560, base=base)
        index_card(c, 905, 235, 260, 120, rot=4, seed=8); type_text(c, "UAE", 905, 240, 78, 1.0, color=RED_INK)
    return f


def v_america(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        c.save(); c.translate(540, 690); c.scale(0.82, 0.82); c.translate(-700, -590); usa(c, 700, 590, t); c.restore()
        type_text(c, "AMERICA", 535, 690, 140, span(t, vt.T("america") - 0.2, vt.T("america") + 0.25), color="#FFFFFF")
        headline(c, "INDIANS ABROAD?", 540, 300, 74, span(t, t0, t0 + 0.4), seed=34)
        kr_cutout(c, lambda k: draw_kr(k, 800, 1240, 0.62, "thinking", t))
    return f


def v_onefour(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        cutout(c, lambda k: k.drawRect(skia.Rect(70, 230, 1010, 640), paint("#3D5A80")), border=8); cutout(c, lambda k: k.drawRect(skia.Rect(70, 720, 1010, 1210), paint("#C98B3C")), border=8)
        headline(c, "AMERICA", 280, 225, 52, 1.0, seed=35); person(c, 540, 610, 0.95, t, key="vu", i=2); type_text(c, "1", 880, 460, 170, 1.0, color="#FFFFFF")
        tm = vt.T("more")
        if t < tm - 0.1:
            type_text(c, "?", 540, 970, 260, 1.0, color="#FFFFFF")
        headline(c, "THE GULF", 280, 715, 52, span(t, tm - 0.2, tm + 0.2), seed=36, rot=2)
        for i in range(4):
            q = back_out(span(t, tm + i * 0.15, tm + 0.3 + i * 0.15))
            if q > 0:
                c.save(); c.translate(0, (1 - q) * 500); person(c, 165 + i * 145, 1170, 0.95, t, key=f"vg{i}", i=i, female=i % 2 == 1); c.restore()
        type_text(c, "4+", 850, 980, 200, span(t, vt.T("four") - 0.1, vt.T("four") + 0.2), color="#FFFFFF")
    return f


def stage(draw, z=1.0, x0=400, top=250):
    """Put a 1920x1080 room scene on the 9:16 canvas: same art, framed on the two people, wall above and floor below."""
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, VW, VH), paint("#8FB9A8")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, VW, 900)), "#3F6B5B", 0.14, step=26)
        c.drawRect(skia.Rect(0, top + 1000, VW, VH), paint("#A9563A"))
        c.save(); c.translate(-x0 * z, top); c.scale(z, z); draw(c, t, t0); c.restore()
    return f


def v_hook(c, t, t0):
    """Frame 0 of the Reel: his suitcase and him at the table; her phone shows nothing came."""
    def room(c, t, t0):
        kitchen(c, t); mum_stand(c, 640, 1180, 2.2, t, mouth="flat", look=(0.9, 0.1))
        dad(c, 1240, 1330, 1.12, t, key="son", arms=("hold", "hold"), look=(-0.85, 0.05), **SON); table(c, t)
    stage(room, top=200)(c, t, t0)
    phone(c, 350, 1560, 1.18, t, [("DEC  received", "ok", 1.0), ("JAN  nothing", "x", 1.0)], rot=-6)
    dx, dy, _ = jit("sc", t, 1.2)
    cutout(c, lambda k: suitcase(k, 800 + dx, 1840 + dy, 4.6, "#8E2A20"), border=8, shadow=(8, 12))
    index_card(c, 905 + dx, 1500 + dy, 250, 120, rot=8, seed=3); type_text(c, "DUBAI", 905 + dx, 1504 + dy, 62, 1.0, color=RED_INK)
    vwi(c, t)


def v_table(vt):
    def f(c, t, t0):
        th, tk = vt.T("happy"), vt.T("keeps")
        def room(c, t, t0):
            kitchen(c, t); full = 0.7 + 1.5 * ease(span(t, tk, tk + 1.6))
            mum_stand(c, 640, 1180, 2.2, t, mouth="smirk", look=(0.8, 0.4))
            dad(c, 1240, 1330, 1.12, t, key="son", arms=("hold", "hold"), look=(-0.6, 0.3) if t < tk + 0.8 else (0, 0.9), mouth="smile" if t < tk + 0.9 else "shock", **SON)
            table(c, t); plate(c, 1240, 838, 1.0, full=full); plate(c, 800, 842, 0.8)
            p = back_out(span(t, th - 0.1, th + 0.3)) * (1 - span(t, tk - 0.2, tk))
            for i in range(3 if p > 0 else 0):
                hx, hy, hs = 930 + i * 62, 330 - i * 66 - 14 * math.sin(t * 3 + i), p * (0.7 + 0.2 * i)
                cutout(c, lambda k: k.drawPath(path(("M", hx, hy + 34 * hs), ("C", hx - 66 * hs, hy - 12 * hs, hx - 30 * hs, hy - 56 * hs, hx, hy - 20 * hs), ("C", hx + 30 * hs, hy - 56 * hs, hx + 66 * hs, hy - 12 * hs, hx, hy + 34 * hs), ("Z",)), paint("#C0392B")), border=4)
        stage(room)(c, t, t0)
        vhl("HAVE SOME MORE", vt.T("more"), y=290, size=70)(c, t, t0)
    return f


def v_goesout(vt):
    def f(c, t, t0):
        def room(c, t, t0):
            kitchen(c, t, wall=False)
            cutout(c, lambda k: (k.drawRect(skia.Rect(960, 90, 1400, 1010), paint("#6B3F1D")), k.drawRect(skia.Rect(992, 125, 1368, 1010), paint("#FBE7B0"))), border=6)
            x = 1130 + 60 * ease(span(t, t0, t0 + 2.2))
            dad(c, x, 1030, 1.08, t, key="son2", look=(0.9, 0), **SON); dx, dy, _ = jit("fl", t, 1.5)
            cutout(c, lambda k: (k.drawRect(skia.Rect(x + 60 + dx, 655 + dy, x + 220 + dx, 865 + dy), paint("#D4A017")), k.drawRect(skia.Rect(x + 76 + dx, 670 + dy, x + 204 + dx, 720 + dy), paint("#F4EFE3"))), border=4); type_text(c, "CV", x + 140 + dx, 697 + dy, 38, 1.0)
            mum_stand(c, 640, 1060, 1.75, t, key="m3", mouth="flat", look=(0.9, 0.0))
        stage(room)(c, t, t0)
        vhl("LOOKING FOR WORK", vt.T("look"), y=290, size=72)(c, t, t0)
    return f


def v_ask(vt):
    def f(c, t, t0):
        q = back_out(span(t, t0, t0 + 0.35))
        c.save(); c.translate(540, 760); c.scale(q, q); index_card(c, 0, 0, 900, 520, rot=-2, seed=33)
        type_text(c, "WHAT WORK", 0, -90, 104, 1.0, color=RED_INK); type_text(c, "WOULD HE DO HERE?", 0, 60, 66, 1.0); c.restore()
    return f


def v_emi(c, t, t0):
    p = span(t, t0 + 0.05, t0 + 0.35)
    index_card(c, 540, 760, 640, 360, rot=-3, seed=14); type_text(c, "LOAN", 540, 690, 120, p, color=INK); type_text(c, "EMI DUE", 540, 830, 80, p, color=RED_INK)


def plan_short(vt):
    T_ = vt.T
    return [
        native(0.0, vlayer(v_street(T_("tomorrow") + 0.1, base=0.12), lambda c, t, t0: headline(c, "WHAT IF THEY ALL LEFT?", VW / 2, 395, 62, 1.0, seed=3))),
        native(T_("say") - 0.15, vlayer(vclip("plane_close_v", start=1.0), lambda c, t, t0: vwi(c, t), vhl("ALL ON THE SAME DAY", T_("same"), y=1080, size=66))),
        native(T_("shops") - 0.15, lambda c, t, t0: shops(c, t, t0, w=VW, h=VH, n=1, when=T_("shut"))),
        native(T_("building") - 0.1, vlayer(vclip("crane_v", start=8.0), vhl("QUIET", T_("quiet"), y=320, size=130, ink=RED_INK))),
        native(T_("and") - 0.1, vlayer(vclip("bell", start=2.0, focus=0.33), vhl("NOBODY", T_("answers"), y=320, size=120, ink=RED_INK))),
        native(T_("we") - 0.15, v_america(vt)),
        native(T_("but") - 0.15, v_onefour(vt)),
        native(T_("and", 2) - 0.15, vlayer(vclip("dubai_day_v", start=0.5), vhl("IF THEY ALL CAME HOME", T_("all", 2), y=320, size=64))),
        native(T_("india") - 0.15, vlayer(vclip("oil_ship", start=6.0, focus=0.45), vhl("FEWER DOLLARS TO BUY OIL", T_("fewer"), y=320, size=56))),
        native(T_("so") - 0.15, vlayer(vclip("delhi_st", start=4.0, focus=0.6), vdim(0.4), pump(T_("petrol"), T_("more", 2) + 0.4, x=500, y=1210, s=1.0), vhl("YOUR PETROL COULD COST MORE", T_("petrol"), y=320, size=50))),
        native(T_("the", 5) - 0.15 if False else T_("whole") - 0.3, vlayer(vclip("dubai_air_v", start=1.0), vhl("FULL VIDEO ON THE CHANNEL", T_("full"), y=320, size=54))),
        native(T_("because") - 0.1, v_street(10 ** 6, base=0.0)),
    ]


def plan_reel(vt):
    T_ = vt.T
    return [
        native(0.0, v_hook),
        native(T_("say") - 0.15, vlayer(vclip("plane_close_v", start=1.0), lambda c, t, t0: vwi(c, t), vhl("EVERYONE FLEW HOME", T_("flown"), y=1080, size=66))),
        native(T_("and") - 0.15, v_table(vt)),
        native(T_("but") - 0.15, vlayer(vclip("counting_notes", start=0.5, focus=0.5), vhl("THAT MONEY PAID FOR...", T_("money", 2), y=320, size=58))),
        native(T_("school") - 0.15, vlayer(vclip("boy_wait", start=5.0, focus=0.66), vhl("SCHOOL FEES", T_("school"), y=1120, size=90))),
        native(T_("a") - 0.1, vlayer(vclip("phone_hand_v", start=2.0), vdim(0.25), v_emi)),
        native(T_("maybe") - 0.1, vlayer(vclip("bride_hands", start=0.2, focus=0.6, rate=0.8), vhl("A WEDDING", T_("sisters"), y=320, size=90))),
        native(T_("and", 2) - 0.15, v_goesout(vt)),
        native(T_("along") - 0.15, vlayer(vclip("station2", start=1.0, focus=0.45), vhl("LAKHS, ALL AT ONCE", T_("lakhs"), y=320, size=66))),
        native(T_("so", 2) - 0.15, vlayer(vclip("delhi_st", start=1.0, focus=0.6), vdim(0.4), v_ask(vt))),
        native(T_("the", 3) - 0.1 if False else T_("full") - 0.35, vlayer(vclip("palms_v", start=6.0), vhl("FULL STORY ON YOUTUBE", T_("youtube") - 0.4, y=320, size=62))),
    ]
