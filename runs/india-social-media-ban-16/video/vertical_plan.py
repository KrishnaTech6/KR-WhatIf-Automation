"""Short + Reel plans for 'What If India Banned Social Media for Under-16s?' (collage, native 9:16).
Short = the shock (4.7 million shut, 86 -> 82), loops back to the glowing phone. Reel = the feeling (parents in the dark)."""
from krwi.vertical import scene, native, vclip, vbig, vcount, vstack, vbg  # noqa: F401
from krwi.timeline import T as MT, at as MAT, B as MB, E as ME  # noqa: F401
from art import *  # noqa: F401,F403

VW, VH = 1080, 1920
HOOK = {"short": "4.7M ACCOUNTS SHUT. KIDS STILL SCROLL", "reel": "1 IN 3 PARENTS DIDN'T KNOW"}
SUB = {"short": "", "reel": ""}
FIX = {"four": "4", "point": ".", "seven": "7", "eightysix": "86", "percent": "%", "eightytwo": "82",
       "ten": "10", "fifteen": "15", "one": "1", "three": "3", "sixteen": "16", "undersixteens": "under-16s"}
CAPTIONS = "bold"   # Short is number-led; the last two videos (mind, dog) used standard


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


def vcard(big, sub, when, y=760, w=820, h=420, size=150, rot=-3, seed=21):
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


def vtape(label, when, y=1050, w=980, rot=-7, size=64):
    def f(c, t, t0):
        q = ease_out(span(t, when - 0.05, when + 0.25))
        if q <= 0:
            return
        dx, dy, a = jit("vt" + label, t)
        c.save(); c.translate(VW / 2 + dx, y + dy); c.rotate(rot); c.scale(0.4 + 0.6 * q, 1.0)
        c.drawRect(skia.Rect(-w / 2, -size * 0.85, w / 2, size * 0.85), paint("#C62828"))
        type_text(c, label, 0, 0, size, 1.0, color=PAPER)
        c.restore()
    return f


def v_scan(vt, first, second, older_word):
    """Selfie scan: DENIED, then an older face leans in: PASSED."""
    def f(c, t, t0):
        vclip("siblings_couch", focus=0.55)(c, t, t0)
        vdim(0.25)(c, t, t0)
        L, x, y, w, h = 80, VW / 2, 640, 640, 760
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx, cy = x + sx * w / 2, y + sy * h / 2
                c.drawLine(cx, cy, cx - sx * L, cy, paint(PAPER, stroke=12))
                c.drawLine(cx, cy, cx, cy - sy * L, paint(PAPER, stroke=12))
        tf, to = vt.T(first), vt.T(older_word)
        stamp(c, VW / 2, 1100, "DENIED", span(t, tf - 0.1, tf + 0.15) * (1 - span(t, to - 0.1, to + 0.1)), color="coral", rot=-8)
        stamp(c, VW / 2, 1100, "PASSED", span(t, to + 0.2, to + 0.4), color="teal", rot=-6)
        headline(c, second, VW / 2, 260, 54, span(t, t0, t0 + 0.5), seed=12)
    f.kind = "broll"
    return f


def v_parents(vt, when, head=True):
    def f(c, t, t0):
        vclip("mom_daughter_kitchen", focus=0.5)(c, t, t0)
        vdim(0.5)(c, t, t0)
        for i in range(3):
            x = 220 + i * 320
            grey = i == 2 and t > when
            person(c, x, 1080, 0.85, t, key=f"vp{i}", i=i + 2, female=(i % 2 == 0), mono=("#8C8C8C" if grey else None))
            if grey:
                type_text(c, "?", x, 640, 160, span(t, when, when + 0.4), color=RED_INK)
        if head:
            headline(c, "1 IN 3 PARENTS: NO IDEA", VW / 2, 300, 56, 1.0, seed=7)
    f.kind = "broll"
    return f


def v_india(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        headline(c, "NOW IMAGINE INDIA", VW / 2, 300, 62, span(t, t0, t0 + 0.5), seed=31)
        te = vt.T("except")
        x0, y0 = VW / 2, 820
        cutout(c, lambda k: k.drawRect(skia.Rect(x0 - 330, y0 - 210, x0 + 330, y0 + 210), paint("#CDB68C")), border=6, shadow=(6, 10))
        c.drawCircle(x0, y0 - 40, 44, paint(RED_INK))
        type_text(c, "INDIA · ALREADY LAW", x0, y0 + 110, 44, span(t, te - 0.1, te + 0.5), color=RED_INK)
        type_text(c, "AGE: ?", x0, 1200, 120, span(t, vt.T("age") - 0.1, vt.T("age") + 0.3), color=RED_INK)
    return f


def v_reelhook(c, t, t0):
    """Frame 0: a kid on the phone in the dark; a grey paper parent with a question mark."""
    vclip("kid_phone_bed", start=1.0, focus=0.62)(c, t, t0)
    person(c, 950, 1060, 0.62, t, key="rh", i=2, female=True, mono="#8C8C8C")
    type_text(c, "?", 950, 760, 130, 1.0, color=RED_INK)
    vtape("KID: STILL ONLINE", 0.0, y=1180, w=820, rot=-6, size=64)(c, t, t0)
v_reelhook.kind = "broll"


def plan_short(vt):
    return [
        native(0.0, vlayer(vclip("kid_phone_bed", start=1.0, focus=0.62), vtape("UNDER 16: BANNED", 0.0, y=1150))),                                   # frame 0 = loop frame
        native(vt.T("this") - 0.2, vlayer(vclip("school_grounds", start=3.0, focus=0.55), vdim(0.3),
                                           vhl("AUSTRALIA · UNDER-16 BAN", vt.T("australias"), y=300, size=54))),
        native(vt.T("three") - 0.2, vlayer(vclip("people_phones2", start=2.0, focus=0.5), vdim(0.3),
                                            vhl("3 MONTHS LATER: THE CHECK", vt.T("checked"), y=300, size=52))),
        native(vt.T("before") - 0.2, vlayer(vclip("people_phones2", start=7.0, focus=0.5), vdim(0.45),
                                             vcard("86%", "kids 10–15 on these apps", vt.T("eightysix"), y=640, size=170),
                                             vcard("82%", "three months later", vt.T("eightytwo"), y=1120, size=170, rot=3, seed=22))),
        native(vt.T("so") - 0.2, v_scan(vt, "fooled", "THE FACE SCAN", "older")),
        native(vt.T("now") - 0.2, v_india(vt)),
        native(vt.T("full") - 0.2, vlayer(vclip("kid_phone_bed", start=1.0, focus=0.62), vtape("UNDER 16: BANNED", vt.T("started"), y=1150),
                                           vhl("FULL STORY ON THE CHANNEL", vt.T("full"), y=300, size=52))),
    ]


def plan_reel(vt):
    return [
        native(0.0, v_reelhook),                                                                    # frame 0 = the hook
        native(vt.T("australia") - 0.2, vlayer(vclip("school_grounds", start=8.0, focus=0.5), vdim(0.3),
                                                vhl("AUSTRALIA · UNDER 16", vt.T("australia"), y=300, size=56),
                                                vtape("ACCOUNTS LOCKED", vt.T("locked"), y=1080))),
        native(vt.T("some") - 0.2, v_scan(vt, "fooled", "BACK IN", "older")),
        native(vt.T("three", 2) - 0.2, v_parents(vt, vt.T("number"))),
        native(vt.T("phone") - 0.3, vlayer(vclip("phone_bed_lying", start=14.0, focus=0.6),
                                                                              vhl("UNDER THE BLANKET", vt.T("blanket"), y=300, size=60))),
        native(vt.T("so") - 0.2, vlayer(vclip("family_table_v", start=1.0), vdim(0.35),
                                         vhl("WHO SHOULD DECIDE?", vt.T("decide"), y=300, size=60),
                                         vhl("THE GOVERNMENT... OR YOUR FAMILY?", vt.T("family"), y=1100, size=44, seed=8, rot=2))),
    ]
