"""Short + Reel plans for 'What If You Could Understand Your Dog?' (atlas, native 9:16, standard captions).
Short = the shock (the misread wag: right for the owner, left for a big strange dog), loops back to the tail.
Reel = the feeling (the puppy-eyes muscle wolves barely have; shelter dogs that made the face found homes faster)."""
from krwi.vertical import scene, native, vclip, vbig, vcount, vstack, vbg  # noqa: F401
from krwi.timeline import T as MT, at as MAT, B as MB, E as ME  # noqa: F401
from art import *  # noqa: F401,F403

VW, VH = 1080, 1920
HOOK = {"short": "THAT WAG ISN'T HELLO", "reel": "WOLVES CAN'T DO THIS"}
SUB = {"short": "", "reel": ""}
FIX = {"thirty": "30", "twenty": "2007", "oh": "", "seven": ""}
CAPTIONS = "standard"   # gold-worthless-overnight bold, read-anyones-mind standard; standard again (about 1 in 3-4)


def vlayer(*fns):
    def f(c, t, t0):
        for g in fns:
            g(c, t, t0)
    f.kind = getattr(fns[0], "kind", None); f.clip = getattr(fns[0], "clip", None)
    return f


def vdim(a=0.4):
    return lambda c, t, t0: c.drawRect(skia.Rect(0, 0, VW, VH), paint("space", a))


def vlabel(s, when, y=300, size=64, color="cream", until=None):
    def f(c, t, t0):
        p = 1.0 if when <= 0 else span(t, when, when + 0.45)
        if until is not None:
            p *= 1 - span(t, until - 0.3, until)
        if p > 0:
            w = min(VW - 60, text_w(s, font("extrabold", size)) + 80)
            r = skia.RRect.MakeRectXY(skia.Rect(VW / 2 - w / 2, y - size * 0.95, VW / 2 + w / 2, y + size * 0.55), 22, 22)
            c.drawRRect(r, paint("space", 0.62 * p))
            big_text(c, s, VW / 2, y, size, p, color)
    return f


# ---------------------------------------------------------------- SHORT
def v_tail(vt=None):
    """Frame 0 / loop frame: a real wagging tail, a coral 'LEFT' arrow on it, the hook in big type."""
    clipf = vclip("tail_wiggle", focus=0.72)

    def f(c, t, t0):
        clipf(c, t, t0)
        a = skia.Path(); a.moveTo(760, 900); a.lineTo(360, 900)
        c.drawPath(a, paint("coral", 1.0, stroke=26))
        h = skia.Path(); h.moveTo(300, 900); h.lineTo(400, 840); h.lineTo(400, 960); h.close()
        c.drawPath(h, paint("coral", 1.0))
        big_text(c, "LEFT", 560, 1020, 70, 1.0, "coral")
    f.kind, f.clip = "broll", "tail_wiggle"
    return f


def v_study(vt):
    def f(c, t, t0):
        vbg(c, t)
        paper(c, VW / 2, 440, 0.85, "Current Biology", "2007 · Italy", color="teal", rot=-3, a=span(t, t0, t0 + 0.4))
        for i in range(30):
            p = span(t, t0 + 0.3 + i * 0.03, t0 + 0.5 + i * 0.03)
            if p > 0:
                x = 140 + (i % 6) * 160; y = 840 + (i // 6) * 90
                c.save(); c.translate(x, y); c.scale(0.1 * p, 0.1 * p); c.translate(0, 300)
                dog(c, 0, 0, 1.0); c.restore()
        big_text(c, "30 PET DOGS", VW / 2, 780, 64, span(t, t0 + 0.4, t0 + 0.9), "gold")
    return f


def v_dir(vt):
    def f(c, t, t0):
        vbg(c, t)
        to, tl = vt.T("owner"), vt.T("left")
        right = span(t, to - 0.4, to + 0.2) * (1 - span(t, tl - 0.8, tl - 0.4))
        left = span(t, tl - 0.8, tl - 0.2)
        dog_top(c, VW / 2, 760, 1.05, right - left, t=t)
        wag_arc(c, VW / 2, 925, 220, 1, right, "gold")
        wag_arc(c, VW / 2, 925, 220, -1, left, "coral")
        big_text(c, "RIGHT = OWNER", VW / 2, 300, 76, right, "gold")
        big_text(c, "LEFT = BIG STRANGE DOG", VW / 2, 300, 62, left, "coral")
        text(c, "(the dog's own right and left)", VW / 2, 1230, font("bold", 34), 0.7 * max(right, left))
    return f


def v_heart(vt):
    def f(c, t, t0):
        vbg(c, t)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(140, 320, 940, 780), 24, 24), paint("deep", 0.95))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(140, 320, 940, 780), 24, 24), paint("cream", 0.5, stroke=6))
        dog_top(c, VW / 2, 560, 0.55, -1.0, t=t)
        dog(c, VW / 2, 1240, 0.6, t=t, look_up=0.4, glow_a=0.4)
        th = vt.T("hearts")
        k = span(t, th - 0.4, th + 0.4)
        pth = skia.Path(); pth.moveTo(100, 900)
        for i in range(40):
            x = 100 + i * 22
            spike = (i % 8 == 4) * (60 + 80 * k)
            pth.lineTo(x, 900 - spike)
        c.drawPath(pth, paint("coral", 0.9, stroke=6))
        big_text(c, "HEART RATE UP", VW / 2, 1380, 64, k, "coral")
    return f


def plan_short(vt):
    return [
        native(0.0, v_tail()),                                                               # frame 0 = loop frame
        native(vt.T("scientists") - 0.2, v_study(vt)),
        native(vt.T("when") - 0.2, vlayer(vclip("woman_dogs_v", focus=0.5), vlabel("WHEN IT SEES ITS OWNER...", vt.T("when"), y=330, size=54))),
        native(vt.T("its", 2) - 0.6, v_dir(vt)),
        native(vt.T("later") - 0.2, v_heart(vt)),
        native(vt.T("so") - 0.2, vlayer(vclip("leash_sidewalk_v", focus=0.5),
                                        vlabel("I DON'T LIKE THIS ONE", vt.T("dont") - 0.2, y=330, size=60, color="coral", until=vt.T("heard") - 0.3),
                                        vlabel("YOU HEARD: HELLO", vt.T("heard") - 0.1, y=330, size=64, color="gold"))),
        native(vt.T("full") - 0.2, vlayer(vclip("walk_city_v", focus=0.5), vdim(0.25), vlabel("FULL VIDEO ON THE CHANNEL", vt.T("full"), y=330, size=54))),
        native(vt.T("so", 2) - 0.1, v_tail()),                                               # loop back to frame 0
    ]


# ---------------------------------------------------------------- REEL
def v_face(vt=None):
    """Frame 0: a real dog looking up with its eyebrows raised; the hook in big type."""
    clipf = vclip("cute_close", focus=0.42)

    def f(c, t, t0):
        clipf(c, t, t0)
        ring = skia.Path(); ring.addOval(skia.Rect(330, 540, 520, 650))
        c.drawPath(ring, paint(TEAL, 0.5, stroke=18)); c.drawPath(ring, paint(ICE, 1.0, stroke=6))
        ar = skia.Path(); ar.moveTo(700, 430); ar.quadTo(640, 470, 530, 560)
        c.drawPath(ar, paint("gold", 1.0, stroke=8))
        big_text(c, "THIS EYEBROW", 800, 410, 58, 1.0, "gold")
    f.kind, f.clip = "broll", "cute_close"
    return f


def v_compare(vt):
    def f(c, t, t0):
        vbg(c, t)
        lift = 0.5 + 0.5 * math.sin(t * 2.4)
        dog(c, 300, 1180, 0.85, brow=lift, muscle=1.0, glow_a=0.3, t=t)
        a = span(t, t0 + 0.3, t0 + 0.8)
        dog(c, 790, 1180, 0.85, a=a, fill="#8C8C94", brow_col="#6A6A72", patch="#C9CBD2")
        big_text(c, "DOG", 330, 380, 70, 1.0, "gold")
        big_text(c, "WOLF", 820, 380, 70, a, "coral")
    return f


def v_muscle(vt):
    def f(c, t, t0):
        vbg(c, t)
        lift = 0.5 + 0.5 * math.sin(t * 2.4)
        dog(c, 200, 1720, 2.0, brow=lift, muscle=span(t, t0 + 0.3, t0 + 1.0), glow_a=0.3, t=t)
        big_text(c, "THE PUPPY-EYES", VW / 2, 200, 70, span(t, t0, t0 + 0.4), "gold")
        big_text(c, "MUSCLE", VW / 2, 290, 70, span(t, t0, t0 + 0.4), "gold")
        tt = vt.T("thousands")
        big_text(c, "THOUSANDS OF YEARS BESIDE US", VW / 2, 1220, 46, span(t, tt - 0.3, tt + 0.3), "cream")
    return f


def plan_reel(vt):
    return [
        native(0.0, v_face()),
        native(vt.T("wolves") - 0.2, v_compare(vt)),
        native(vt.T("watch") - 0.2, vlayer(vclip("yellow_dog_up_v", focus=0.5), vlabel("WATCH THE EYEBROWS", vt.T("eyebrows") - 0.3, y=330, size=58))),
        native(vt.T("small") - 0.2, v_muscle(vt)),
        native(vt.T("so") - 0.2, vlayer(vclip("dog_fed", focus=0.5), vlabel("...PLEASE", vt.T("please") - 0.2, y=330, size=80, color="gold"))),
        native(vt.T("shelters") - 0.5, vlayer(vclip("shelter_kennel", focus=0.5),
                                              lambda c, t, t0: stamp(c, VW / 2, 1000, "FOUND HOMES FASTER", span(t, vt.T("faster") - 0.2, vt.T("faster")), color="gold", rot=-6))),
        native(vt.T("full") - 0.2, vlayer(vclip("petting_home", start=5.0, focus=0.5), vdim(0.2), vlabel("FULL VIDEO ON YOUTUBE", vt.T("full"), y=330, size=56))),
        native(vt.T("has") - 0.2, vlayer(vclip("cute_close", start=8.0, focus=0.33), vlabel("HAS IT WORKED ON YOU?", vt.T("has"), y=330, size=58, color="gold"))),
    ]
