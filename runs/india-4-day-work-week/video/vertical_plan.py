"""Short + Reel plans for 'What If India Had a 4-Day Work Week?' (collage, native 9:16).
Short = the shock (Microsoft Japan, ~40%), loops back to the torn Friday. Reel = the feeling (the stall outside)."""
from krwi.vertical import scene, native, vclip, vbig, vcount, vstack, vbg  # noqa: F401
from krwi.timeline import T as MT, at as MAT, B as MB, E as ME  # noqa: F401
from art import *  # noqa: F401,F403

VW, VH = 1080, 1920
HOOK = {"short": "4 DAYS. NOT 5.", "reel": "9 IN 10 NEVER GET IT"}
SUB = {"short": "+40% sales", "reel": "your Friday off"}
FIX = {"forty": "40", "seventy": "70", "nine": "9", "ten": "10", "percent": "%"}
CAPTIONS = "standard"   # this video: standard (bold possible next time on a number-led vertical)


def vhl(text, when, y=300, size=58, seed=3, rot=-2, x=VW / 2):
    def f(c, t, t0):
        p = span(t, when, when + 0.5)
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


def vcard(big, sub, when, y=760, w=820, h=420, size=170, rot=-3, seed=21):
    def f(c, t, t0):
        q = ease_out(span(t, when - 0.1, when + 0.3))
        if q <= 0:
            return
        dx, dy, a = jit("vc" + big, t)
        c.save(); c.translate(VW / 2 + dx, y + dy); c.scale(0.6 + 0.4 * q, 0.6 + 0.4 * q)
        index_card(c, 0, 0, w, h, rot=rot, seed=seed)
        type_text(c, big, 0, -30, size, 1.0, color=RED_INK)
        type_text(c, sub, 0, h / 2 - 60, 40, span(t, when + 0.2, when + 0.8))
        c.restore()
    return f


def v_cal(head, torn_from=None, tape_at=None):
    """The torn-Friday calendar, vertical. torn_from=None -> already torn (loop frame = first frame)."""
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        torn = 1.0 if torn_from is None else 0.3 + 0.7 * span(t, torn_from, torn_from + 0.8)
        x0, cw, ch = calendar(c, VW / 2, 800, 0.86, t, torn=torn, taped=span(t, tape_at, tape_at + 0.5) if tape_at else 0.0)
        marker_circle(c, x0 + 4.5 * cw, 800, cw * 0.9, ch * 0.78, 1.0)
        headline(c, head, VW / 2, 330, 72, 1.0, seed=4)
    return f


def v_table(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        ts, tf = vt.T("shorter"), vt.T("fewer")
        c.save(); c.translate(VW / 2 - 820 * 0.62, 820 - 620 * 0.62); c.scale(0.62, 0.62)
        meeting_table(c, 820, 620, 1.0, t, chairs=12 - 7 * ease(span(t, tf - 0.2, tf + 0.9)), timer=1.0 - 0.5 * ease(span(t, ts - 0.2, ts + 0.8)))
        c.restore()
        headline(c, "THE MEETINGS", VW / 2, 330, 70, span(t, t0, t0 + 0.5), seed=15)
    return f


def v_stall(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        tg = vt.T("fridays")
        gone = ease(span(t, tg - 0.1, tg + 1.0))
        person(c, 330, 1000, 0.8, t, key="vv", i=3)
        cutout(c, lambda k: (k.drawRect(skia.Rect(150, 640, 520, 690), paint(RED_INK)),
                             k.drawRect(skia.Rect(130, 850, 540, 1010), paint("#8C5A3C"))), border=8, shadow=(6, 10))
        for i in range(4):
            al = 1.0 - span(gone, i * 0.15, i * 0.15 + 0.35)
            if al > 0.05:
                c.saveLayerAlpha(None, int(255 * al))
                person(c, 640 + i * 110 + 200 * (1 - al), 1040, 0.62, t, key=f"vq{i}", i=i, female=i % 2 == 1)
                c.restore()
        headline(c, "FRIDAY: OFFICE SHUT", VW / 2, 330, 60, span(t, tg - 0.2, tg + 0.4), seed=35)
        stamp(c, VW / 2, 1150, "EMPTY", span(t, vt.T("empty") - 0.1, vt.T("empty") + 0.15), color="coral", rot=-10)
    return f


def v_informal(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        p = span(t, vt.T("informal") - 0.6, vt.T("informal") + 0.8)
        for r in range(2):
            for i in range(5):
                k = r * 5 + i
                xx, yy = 160 + i * 190, 820 + r * 360
                person(c, xx, yy, 0.6, t, key=f"vi{k}", i=k, female=k % 3 == 1)
                if k < 9:
                    q = span(p, k * 0.08, k * 0.08 + 0.25)
                    if q > 0:
                        torn_strip(c, xx, yy + 44, 170, 50, seed=70 + k, color="#E8C27A")
                        type_text(c, "INFORMAL", xx, yy + 44, 26, q)
        headline(c, "NO OFFICE. NO HR.", VW / 2, 330, 60, span(t, t0, t0 + 0.5), seed=31)
    return f


def v_stack(c, t, t0):
    collage_bg(c, t, W=VW, H=VH)
    stack_weekend(c, VW / 2, 1150, 0.95, t, span(t, t0, t0 + 2.2))
    headline(c, "BUILT ON SOMEBODY'S LONG WEEK", VW / 2, 300, 44, span(t, t0 + 0.6, t0 + 1.2), seed=33)


def plan_short(vt):
    return [
        native(0.0, v_cal("FRIDAY: CANCELLED")),                                     # frame 0 = the loop frame
        native(vt.T("sales") - 0.2, vlayer(vclip("tokyo_street", start=8.0, focus=0.5), vdim(0.3),
                                            vcard("~40%", "more sales per worker", vt.T("forty")))),
        native(vt.T("microsoft") - 0.2, vlayer(vclip("tokyo_street", focus=0.55), vhl("MICROSOFT JAPAN · 2019", vt.T("microsoft"), y=300, size=52),
                                                vhl("EVERY FRIDAY: OFF", vt.T("friday"), y=1080, size=56, seed=9, rot=2))),
        native(vt.T("so") - 0.2, v_table(vt)),
        native(vt.T("because") - 0.2, vlayer(vclip("bored_office", start=6.0, focus=0.55),
                                              vhl("THE MEETING ABOUT THE MEETING", vt.T("meeting", 1), y=1080, size=44))),
        native(vt.T("now") - 0.2, vlayer(vclip("briefcase_v", start=3.0), vdim(0.3), vhl("SOME BOSSES WANT MORE", vt.T("now"), y=300, size=52),
                                          lambda c, t, t0: stamp(c, VW / 2, 1240, "70 HOURS", span(t, vt.T("seventy") - 0.1, vt.T("seventy") + 0.15), color="coral", rot=-10))),
        native(vt.T("and") - 0.2, lambda c, t, t0: (collage_bg(c, t, W=VW, H=VH),
                                                     law_book(c, VW / 2, 820, 0.8, t, open_=0.0, key="vlaw"),
                                                     headline(c, "A CATCH NOBODY READS", VW / 2, 330, 56, span(t, vt.T("catch") - 0.2, vt.T("catch") + 0.4), seed=19))),
        native(vt.T("whole", 2) - 0.3, vlayer(vclip("office_exit", start=12.0, focus=0.5), vdim(0.3), vhl("FULL VIDEO ON THE CHANNEL", vt.T("whole", 2), y=330, size=50))),
        native(vt.T("because", 2) - 0.2, v_cal("FRIDAY: CANCELLED")),               # loop back to frame 0
    ]


def plan_reel(vt):
    return [
        native(0.0, v_informal(vt)),
        native(vt.T("picture") - 0.2, vlayer(vclip("food_stall", focus=0.45), vhl("LUNCHTIME, OUTSIDE YOUR OFFICE", vt.T("food"), y=300, size=44))),
        native(vt.T("now") - 0.2, v_stall(vt)),
        native(vt.T("nurse") - 0.3, vlayer(vclip("nurse", focus=0.3), vhl("THE NURSE", vt.T("nurse"), y=1080))),
        native(vt.T("train") - 0.3, vlayer(vclip("train_v"), vhl("THE TRAIN DRIVER", vt.T("train"), y=1080))),
        native(vt.T("delivery") - 0.3, vlayer(vclip("delivery", focus=0.75), vhl("THE DELIVERY RIDER", vt.T("delivery"), y=1080),
                                               vhl("NOBODY GIVES THEM A FRIDAY", vt.T("nobody"), y=300, size=46, seed=7))),
        native(vt.T("someone") - 0.3, vlayer(vclip("vendor_alone_v"), vdim(0.25), vhl("SOMEONE WORKS YOUR FRIDAY", vt.T("someone"), y=300, size=46))),
        native(vt.T("your", 3) - 0.3 if False else vt.T("long") - 0.6, v_stack),
        native(vt.T("full") - 0.2, vlayer(vclip("highway_jam_v"), vdim(0.35), vhl("FULL STORY ON YOUTUBE", vt.T("full"), y=330, size=52))),
    ]
