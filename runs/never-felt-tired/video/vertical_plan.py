"""Short + Reel plans, composed natively for 9:16. Key content y 200-1150, captions at 1360."""
from art import *  # noqa: F401,F403
from krwi.vertical import native, vclip, vbig, vbg  # noqa: F401
from krwi.ctx import VW, VH

HOOK = {"short": "AWAKE? NOT FULLY.", "reel": "NOBODY COULD STAND."}
SUB = {"short": "one part of the brain is asleep", "reel": "8 cyclists, right after one race"}
FIX = {"three": "3", "half": "HALF"}
CAPTIONS = "standard"                        # the last video's verticals were bold
CX = VW / 2


def vl(s, when, y=330, size=60, color="cream", until=None):
    return label(s, when, x=CX, y=y, size=size, color=color, until=until)


def night(c, t, tint="teal"):
    night_sky(c, VW, VH, t); glow(c, CX, 820, 900, tint, 0.3); c.drawRect(skia.Rect(0, 0, VW, VH), paint("deep", 0.5))


def layer_v(*fns):
    f = layer(*fns); f.kind = getattr(fns[0], "kind", "vgraphic"); return f


# ---------------------------------------------------------------- SHORT
def v_head(line=None, when=0.0):
    def f(c, t, t0):
        night(c, t)
        p = 1.0 if t0 == 0.0 or t > 47 else span(t, when - 0.1, when + 0.4)
        awake_head(c, 500, 800, 1.85, t, off=(3, 4, 12, 6), p=p)
        if line:
            vl(line, when, y=330, size=56)(c, t, t0)
    return f


def v_rat_ok(vt):
    def f(c, t, t0):
        night(c, t)
        rat_reach(c, VW, VH, t, 0.0, 0.0, 0.0, vertical=True, s=1.15)
        ta, tf = vt.T("four"), vt.T("fine")
        p = back_out(span(t, ta - 0.2, ta + 0.2)) * (1 - span(t, tf - 0.5, tf - 0.2))
        if p > 0:
            c.save(); c.translate(270, 370); c.scale(p, p); clock(c, 0, 0, 120, 4 * span(t, ta, ta + 1.3), 0); text(c, "+4 HOURS", 0, 200, font("extrabold", 58), color="gold"); c.restore()
        label("LOOKS FINE", tf - 0.1, x=290, y=400, size=58)(c, t, t0)
    return f


def v_cells(vt):
    def f(c, t, t0):
        night(c, t)
        ts = vt.T("switching"); g = ((3, 4, 12), (9, 10, 13), (0, 1, 8), (5, 6, 15))
        q = max(0, t - ts + 0.3) / 0.95; i = int(q) % 4; fr = q % 1
        brain(c, CX, 780, 660, t, off=g[i], p=0.0 if t < ts - 0.3 else min(1, fr * 6) * min(1, (1 - fr) * 6))
        big_text(c, "SWITCHING OFF", CX, 330, 96, span(t, ts, ts + 0.4), ICE)
    return f


def v_rat_miss(vt):
    def f(c, t, t0):
        night(c, t)
        tw, tr, tm = vt.T("wrong"), vt.T("reached"), vt.T("missed")
        rat_reach(c, VW, VH, t, span(t, tw - 0.2, tw + 0.3), ease(span(t, tr - 0.2, tm)), 1.0, vertical=True, s=1.15)
        stamp(c, 300, 420, "MISSED", span(t, tm, tm + 0.3), "coral", -8)
    return f


def v_drivers(vt):
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, VW, VH), paint("deep", 0.7))
        th = vt.T("half")
        for i in range(10):
            on = span(t, th - 0.1 + (i // 2) * 0.14, th + 0.2 + (i // 2) * 0.14) if i % 2 == 0 else 0
            driver_icon(c, 220 + (i % 4 if i < 8 else i - 7 + 0.0) * 213, 520 + (i // 4) * 290, 1.35, on, t, i)
        vl("ABOUT HALF DRIVE SLEEPY", th - 0.1, y=310, size=60, color="gold")(c, t, t0)
        text(c, "SaveLIFE Foundation survey, 10 Indian cities, 2020", CX, 1265, font("bold", 32), span(t, t0, t0 + 0.4), color="sand")
    return f


def v_gauge(vt):
    def f(c, t, t0):
        night(c, t, "magenta")
        tn = vt.T("never")
        gauge(c, CX, 860, 370, 0.7 + 0.05 * math.sin(t * 5), "AWAKE", "SLEEPY", needle=1 - span(t, tn - 0.2, tn + 0.3))
        big_text(c, "WHAT IF YOU", CX, 300, 88, span(t, t0 + 0.1, t0 + 0.4)); big_text(c, "NEVER FELT IT?", CX, 400, 88, span(t, tn - 0.1, tn + 0.3), "gold")
        vl("FULL VIDEO ON THE CHANNEL", vt.T("full"), y=1190, size=54)(c, t, t0)
    return f


def plan_short(vt):
    T_ = vt.T
    return [
        native(0.0, v_head()),
        native(T_("scientists") - 0.15, vclip("micro", start=11.0, focus=0.42)),
        native(T_("awake", 2) - 0.12, v_rat_ok(vt)),
        native(T_("but", 2) - 0.12, v_cells(vt)),
        native(T_("and", 3) - 0.12, v_rat_miss(vt)),
        native(T_("so") - 0.15, layer_v(vclip("man_kitchen", start=0.2, rate=0.55, focus=0.93), vl("WHY DID I COME HERE?", T_("why") - 0.2, size=64))),
        native(T_("maybe") - 0.12, v_head("A BIT OF YOU, ASLEEP", T_("bit"))),
        native(T_("now") - 0.15, layer_v(vclip("truck_v1", start=9.0), vl("3:00 AM", T_("three", 1) - 0.1, size=96, color="gold"))),
        native(T_("about", 2) - 0.12, layer_v(vclip("truck_v1", start=18.0), v_drivers(vt))),
        native(T_("and", 6) - 0.12, vclip("yawn_a", start=2.0, focus=0.45)),
        native(T_("what") - 0.12, v_gauge(vt)),
        native(T_("and", 7) - 0.1, v_head()),
    ]


# ---------------------------------------------------------------- REEL
def v_held(c, t, t0):
    sunset(c, VW, VH); hills(c, t, 1010, w=VW, drift=0); c.drawRect(skia.Rect(0, 1150, VW, VH), paint("#1C1236"))
    c.save(); c.translate(CX, 1210); c.rotate(-78, 0, 0); c.restore()
    held_rider(c, CX, 1180, 2.25, t)
    # his cycle, dropped on the ground
    c.save(); c.translate(CX, 1262); c.scale(1, 0.42)
    for x in (-250, 250):
        c.drawCircle(x, 0, 125, paint("#E9E3F4", stroke=13)); c.drawCircle(x, 0, 12, paint("#E9E3F4"))
        for k in range(8):
            c.drawLine(x, 0, x + math.cos(k * math.tau / 8) * 122, math.sin(k * math.tau / 8) * 122, paint("#E9E3F4", 0.4, stroke=3))
    for a, b in (((-250, 0), (-30, 40)), ((-30, 40), (170, -110)), ((-30, 40), (-80, -120)), ((-80, -120), (160, -100)), ((170, -110), (250, 0))):
        c.drawLine(*a, *b, paint("coral", stroke=17))
    c.restore()


def v_inject(vt):
    def f(c, t, t0):
        sunset(c, VW, VH); hills(c, t, 960, w=VW); road(c, 1130, t, 0.7, VW, VH)
        ti, tb = vt.T("injection"), vt.T("block")
        cyclist(c, CX, 1225, 1.62, t, signal=span(t, t0 + 0.1, t0 + 0.5), gate=ease(span(t, tb - 0.2, tb + 0.35)), speed=0.8)
        p = span(t, ti - 0.1, ti + 0.4)
        if p > 0 and t < tb + 0.2:
            o = (1 - ease(p)) * 260
            c.save(); c.translate(438 - o, 672 - o * 0.35); c.rotate(35); c.scale(0.9, 0.9)
            c.drawLine(-120, 0, 0, 0, paint("cream", stroke=6)); c.drawRRect(rr(-330, -30, -120, 30, 8), paint("#BFE9FF", 0.9)); c.drawRRect(rr(-330, -30, -230 + 60 * p, 30, 8), paint("teal"))
            c.drawLine(-400, 0, -330, 0, paint("cream", stroke=14)); c.drawLine(-400, -36, -400, 36, paint("cream", stroke=12)); c.restore()
        vl("“LEGS ARE TIRED!”", t0 + 0.4, y=250, size=64, color="gold", until=tb + 0.1)(c, t, t0)
        vl("SIGNAL BLOCKED", tb + 0.1, y=250, size=76, color="coral")(c, t, t0)
    return f


def v_track(vt):
    """Seen top to bottom: two lanes, the blocked rider leads, fades, they finish level."""
    def f(c, t, t0):
        vbg(c, t); night(c, t, "magenta")
        th, tn, ts = vt.T("halfway"), vt.T("nothing"), vt.T("same")
        a = span(t, t0, ts + 0.2); pos = 0.06 + 0.86 * a; lead = 0.20 * math.sin(math.pi * min(1, a / 0.98)) if a < 0.98 else 0
        half = span(t, th, tn + 0.6)
        for i, (y, lab, col_, p, sl) in enumerate(((690, "NORMAL DAY", "#7C6BA8", pos, 0), (1140, "SIGNAL BLOCKED", "teal", pos + lead, half))):
            c.drawRect(skia.Rect(0, y - 6, VW, y + 60), paint("#2E2052")); c.drawRect(skia.Rect(0, y - 6, VW, y), paint("gold", 0.5))
            for k in range(8):
                c.drawRect(skia.Rect(980 + (k % 2) * 18, y - 6 + (k // 2) * 17, 998 + (k % 2) * 18, y + 11 + (k // 2) * 17), paint("cream" if (k + k // 2) % 2 else INK))
            c.drawLine(CX, y - 6, CX, y + 60, paint("cream", 0.8, stroke=6))
            cyclist(c, 190 + 650 * min(1, p), y + 22, 0.62, t, jersey=col_, speed=1.0 if i == 0 else 1.3 - 0.75 * sl, slump=sl * 0.9)
            text(c, lab, 60, y - 320 + 30, font("extrabold", 46), 1.0, align="left", color="cream" if i == 0 else "gold")
        text(c, "HALFWAY", CX, 1250, font("bold", 40), span(t, th - 0.4, th))
        vl("LEGS EMPTY", tn - 0.1, y=290, size=72, color="coral", until=ts - 0.2)(c, t, t0)
        vl("SAME FINISH TIME", ts - 0.1, y=290, size=76, color="gold")(c, t, t0)
    return f


def v_eight(vt):
    def f(c, t, t0):
        sunset(c, VW, VH); c.drawRect(skia.Rect(0, 0, VW, VH), paint("deep", 0.35))
        te = vt.T("eight", 2); js = ("teal", "coral", "#6D9F4B", "#C99A2E", "#7C6BA8", "#C0563B", "#2A7F9D", "#B0527F")
        for i in range(8):
            row, k = divmod(i, 3); n = 3 if row < 2 else 2
            x = CX + (k - (n - 1) / 2) * 345; y = 640 + row * 310
            p = back_out(span(t, te - 0.5 + i * 0.12, te - 0.2 + i * 0.12))
            if p > 0:
                c.save(); c.translate(x, y); c.scale(p, p); held_rider(c, 0, 0, 0.76, t + i, jersey=js[i]); c.restore()
        vl("ALL 8 NEEDED HELP", te, y=290, size=80, color="gold")(c, t, t0)
    return f


def v_tank(vt):
    def f(c, t, t0):
        sunset(c, VW, VH); hills(c, t, 1000, w=VW, drift=0); c.drawRect(skia.Rect(0, 1130, VW, VH), paint("#1C1236"))
        ts, th = vt.T("save"), vt.T("home")
        tank(c, 330, 780, 340, 560, 0.55 - 0.29 * ease(span(t, t0, ts)), t, reserve=span(t, ts - 0.1, ts + 0.4))
        house(c, 810, 1130, 1.25, t)
        p = ease(span(t, ts + 0.3, th)); pa = paint("teal", 0.95, stroke=14); pa.setPathEffect(skia.DashPathEffect.Make([4, 28], 0)); c.drawLine(515, 1040, 515 + 130 * p, 1090, pa)
        vl("KEPT FOR GETTING HOME", ts + 0.1, y=290, size=66, color="gold")(c, t, t0)
    return f


def plan_reel(vt):
    T_ = vt.T
    return [
        native(0.0, v_held),
        native(T_("scientists") - 0.15, v_inject(vt)),
        native(T_("and") - 0.12, vclip("race_a", start=9.0, focus=0.12)),
        native(T_("they", 2) - 0.12, layer_v(vclip("bike_v1", start=1.5), vl("FASTER THAN NORMAL", T_("faster") - 0.1, size=72, color="gold"))),
        native(T_("and", 2) - 0.12, v_track(vt)),
        native(T_("but") - 0.15, v_eight(vt)),
        native(T_("because") - 0.15, vclip("tiredbike", start=0.3, focus=0.66)),
        native(T_("you", 2) - 0.12, v_tank(vt)),
        native(T_("so", 3) - 0.15, layer_v(vclip("desk_v2", start=1.0), vl("“JUST ONE MORE THING...”", T_("just", 3) - 0.1, size=62, color="gold"))),
        native(T_("the", 5) - 0.15, vbig("FULL STORY ON YOUTUBE", "KR's What If Explained", size=74, bg=lambda c, t: night(c, t))),
    ]
