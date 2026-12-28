"""Short + Reel for 'What If You Couldn't Feel Pain?': native 9:16 collage, bold captions.
Short = the shock (Vellore, the rats, the leprosy myth). Reel = the feeling (the woman in Scotland)."""
from krwi.vertical import native, vclip  # noqa: F401
from sets import *  # noqa: F401,F403
from sets import _room  # noqa: F401
from krwi.style import type_font
from shots import strip, label, slam, _poly, gb_paths, rays, paperclip  # noqa: F401
from logo import draw_logo

VW, VH = 1080, 1920
HOOK = {"short": "HE SLEPT THROUGH THIS", "reel": "HIP DESTROYED. PAIN: 0"}
SUB = {"short": "", "reel": ""}
FIX = {"nineteen": "1946", "forty-six": "", "sixty-five": "65", "k": "", "r's": "KR's"}
CAPTIONS = "bold"


def vbgk(c, t):
    collage_bg(c, t, W=VW, H=VH)


def vset(c, draw, cx, z=1.0):
    """A 16:9 set, scaled to fill the tall frame, centred on x = cx."""
    k = VH / 1080 * z
    c.save(); c.translate(VW / 2, 0); c.scale(k, k); c.translate(-cx, 0); draw(c); c.restore()


def vl(*fns):
    def f(c, t, t0):
        for g in fns:
            g(c, t, t0)
    f.kind, f.clip = getattr(fns[0], "kind", None), getattr(fns[0], "clip", None)
    return f


def shade(a):
    return lambda c, t, t0: c.drawRect(rect(0, 0, VW, VH), paint("#000000", a))


def say(s, when, y=300, size=60, x=540, seed=3, rot=-2, ink=INK):
    return lambda c, t, t0: strip(c, s, x, y, size, when, t, seed=seed, rot=rot, ink=ink)


# ================================================================ SHORT
def v_rats(vt, hook=True):
    """A ward at night: a man asleep, his arm over the edge of the quilt, two fat rats at his fingers."""
    def f(c, t, t0):
        vset(c, night, 330)
        cutout(c, lambda k: ([k.drawLine(420 + i * 100, 300, 420 + i * 100, 720, paint("#8C94A3", stroke=20)) for i in range(7)], k.drawLine(390, 300, 1060, 300, paint("#8C94A3", stroke=30))), border=4)
        cutout(c, lambda k: k.drawRRect(rr(360, 540, 1140, 800, 100), paint("#C6CFDF")), border=5)
        br = 7 * math.sin(t * 1.6)

        def man(k):
            k.save(); k.translate(700, 575 + br * .3); k.rotate(-70); son_head(k, 0, 0, 178, 1.815, mouth="shut", foamy=False, age=50, dad=True, wide=.95); k.restore()
        cutout(c, man, border=7, shadow=(7, 11))
        q = path(("M", -40, 830), ("C", 260, 770 + br, 640, 770 - br, 1120, 800), ("L", 1120, VH + 40), ("L", -40, VH + 40), ("Z",))
        cutout(c, lambda k: (k.drawPath(q, paint("#34557D")), halftone(k, q, "#0A1424", .3, step=22), [k.drawPath(path(("M", 90 + i * 280, 830), ("Q", 170 + i * 280, 1200, 60 + i * 280, VH)), paint("#0F1B30", .35, stroke=12)) for i in range(4)]), border=7, shadow=(0, -8))
        cutout(c, lambda k: (taper(k, (760, 960), (560, 1072), 178, 142, "#8E6448"), pipe(k, (1010, 800), (742, 966), 250, 214, "#C9D2E4", "#8FA0BC", 40), st(k, "palm", 440, 1100, 430, rot=-100, border=0)), border=8, shadow=(9, 14))
        c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply)); c.drawRect(rect(0, 0, VW, VH), paint("#93A9D6", .40)); c.restore()
        for i, (x, y, h, fl) in enumerate(((120, 1290, 380, True), (520, 1035, 260, False))):
            nib = 9 * max(0, math.sin(t * 17 + i * 2)); st(c, "rat", x + (nib if fl else -nib * .3), y, h, flip=fl, rot=-nib * .5, ay=1)
        for i in range(3):
            ph = (t * .32 + i / 3) % 1; type_text(c, "z", 420 - 120 * ph, 480 - 220 * ph, 70 + 70 * ph, 1.0, color="#DCE6F5")
        if hook:
            label(c, "VELLORE, 1946", 300, 262, 58, vt.T("vellore") - .3, t, rot=-4)
    return f


def v_ward(vt):
    def f(c, t, t0):
        vset(c, night, 1500)
        for i in range(3):
            q = settle(t, t0 + i * .16, .5); y = 430 + i * 330
            st(c, "bed_person", 560 + (1 - q) * 900, y, 300, k=1 + .012 * math.sin(t * 1.6 + i))
            type_text(c, "z", 330 + 20 * math.sin(t + i), y - 170 - (t * 30 + i * 20) % 50, 64, 1.0, color="#DCE6F5")
    return f


def vhand(c, t, q=1.0, h=860, x=540, y=760, name="back"):
    yy = y + (1 - q) * 900
    cutout(c, lambda k: (taper(k, (x + 40, yy + 1300), (x + 26, yy + h * .40), 380, 262, SHIRT), st(k, name, x, yy, h, border=0)), border=9, shadow=(9, 14))
    return x, yy, h, 695 * h / 890


def v_myth(vt):
    def f(c, t, t0):
        vbgk(c, t)
        tf, tm = vt.T("fall"), vt.T("not")
        x, y, h = 540, 790, 860; w = 695 * h / 890
        off = ease(span(t, tf - .1, tf + .8)) * (1 - settle(t, tm + .15, .55)); cut = y - h / 2 + h * .235
        jag = [(x - 700, cut)] + [(x - 350 + i * 50, cut + (16 if i % 2 else -16)) for i in range(15)] + [(x + 700, cut)]
        lo, up = _poly(jag + [(x + 700, VH + 400), (x - 700, VH + 400)]), _poly(jag + [(x + 700, -400), (x - 700, -400)])
        c.save(); c.clipPath(lo, doAntiAlias=True); vhand(c, t, 1, h, x, y); c.restore()
        for i, (a_, b_) in enumerate(((None, .44), (.44, .635), (.635, .80), (.80, None))):
            xa = -400 if a_ is None else x - w / 2 + a_ * w; xb = VW + 400 if b_ is None else x - w / 2 + b_ * w; v = max(0, off * 1.25 - i * .07)
            c.save(); c.translate((i - 1.5) * 130 * v, 1300 * v * v - 150 * v); c.rotate((i - 1.5) * 34 * v, (max(xa, x - w / 2) + min(xb, x + w / 2)) / 2, cut - 60)
            c.clipPath(up, doAntiAlias=True); c.clipRect(rect(xa, -400, xb, VH)); vhand(c, t, 1, h, x, y); c.restore()
        strip(c, "\"FINGERS FALL OFF\"", 540, 270, 78, vt.T("makes"), t, seed=62)
        slam(c, "MYTH", 540, 800, tm, t, rot=-12, k=2.6)
    return f


def v_brand(vt):
    """The surgeon looks: a magnifier slides over a patient's hand."""
    def f(c, t, t0):
        vbgk(c, t); vhand(c, t, settle(t, t0, .6), 820, 540, 800, "palm")
        u = t - t0; mx, my = 540 + 190 * math.sin(u * 1.5), 700 + 150 * math.sin(u * 2.1 + .6)
        lens = skia.Path().addCircle(mx, my, 165)
        c.save(); c.clipPath(lens, doAntiAlias=True); c.translate(mx, my); c.scale(1.5, 1.5); c.translate(-mx, -my); vbgk(c, t); vhand(c, t, 1, 820, 540, 800, "palm"); c.restore()
        cutout(c, lambda k: (k.drawCircle(mx, my, 172, paint("#2A2A33", stroke=28)), taper(k, (mx + 130, my + 130), (mx + 310, my + 310), 56, 70, "#6B3F1D")), border=7, shadow=(9, 14))
        label(c, "PAUL BRAND, SURGEON", 540, 270, 62, vt.T("paul"), t, rot=-3)
    return f


def v_nerves(vt):
    def f(c, t, t0):
        vbgk(c, t); tk = vt.T("killing"); x, y, h, w = vhand(c, t, settle(t, t0, .6), 860, 540, 790)
        P = lambda px, py: (x - w / 2 + px * w, y - h / 2 + py * h)
        for i, (px, py, mx, my) in enumerate(((.05, .56, .34, .78), (.43, .06, .46, .5), (.60, .035, .60, .5), (.775, .08, .72, .5), (.93, .25, .83, .56))):
            off = span(t, tk + i * .28, tk + .35 + i * .28); e = P(px, py)
            q = skia.Path(); q.moveTo(*P(.62, .97)); q.quadTo(*P((.62 + mx) / 2 + (mx - .62) * .3, .8), *P(mx, my)); q.quadTo(*P(mx + (px - mx) * .3, my + (py - my) * .5), *e)
            c.drawPath(q, paint("#5A2F16", .5, stroke=22)); c.drawPath(q, paint(GOLD if off < .5 else "#1C1A17", stroke=14)); c.drawCircle(*e, 20, paint("#FFD23F" if off < .5 else "#1C1A17"))
            if off < .5:
                m_ = skia.PathMeasure(q, False); pt = m_.getPosTan((1 - (t * .9 + i * .21) % 1) * m_.getLength())[0]; c.drawCircle(pt.x(), pt.y(), 15, paint("#FFF3C9"))
            elif off < 1:
                burst(c, *e, off, 20, 80, 7, w=9)
        strip(c, "THE PAIN NERVES", 540, 262, 78, vt.T("nerves"), t, seed=63, ink=RED_INK)
    return f


def v_stove(vt):
    """Real flame; a paper hand rests over it and stays."""
    def f(c, t, t0):
        tb = vt.T("burned"); q = settle(t, vt.T("stove") - .1, .7); hy = 700 - (1 - q) * 700
        cutout(c, lambda k: (taper(k, (1240, hy - 420), (690, hy - 40), 230, 150, SK), st(k, "hand_r", 560, hy + 10, 330, flip=True, rot=-24, border=0)), border=8, shadow=(9, 14))
        if t > tb - .2:
            p = paper_circle(560, hy + 40, 96, seed=4, amp=.1); c.drawPath(p, paint("#FF4B1F", .5)); halftone(c, p, "#6B1410", .5, step=13)
            puffs(c, 540, hy - 90, t, n=7, rise=430, r=50, a=.95)
        strip(c, "NOBODY PULLED AWAY", 540, 1120, 66, vt.T("nobody"), t, seed=9, ink=RED_INK)
    return vl(vclip("burner", start=3.0, focus=.5), f)


def v_shoe(vt):
    def f(c, t, t0):
        vset(c, bedroom, 900); s_ = math.sin((t - t0) * 2.6 * math.pi); lift = max(0, s_) * 90

        def leg(k):
            k.save(); k.translate(0, -lift); k.rotate(-7 * max(0, s_), 400, 1100); taper(k, (290, 420), (330, 800), 170, 160, "#2A2A33"); st(k, "shoe", 540, 960, 470, border=0); pipe(k, (240, -100), (268, 758), 320, 290, "#4B4F63", "#34384A"); k.restore()
        cutout(c, leg, border=8, shadow=(10, 14))
        marker_circle(c, 640, 920 - lift, 170, 100, span(t, vt.T("cut") - .2, vt.T("cut") + .3), width=17)
        marker_line(c, [(570, 936 - lift), (612, 902 - lift), (650, 940 - lift), (700, 906 - lift)], span(t, vt.T("cut") - .1, vt.T("cut") + .25), width=19)
        strip(c, "ALL DAY", 720, 300, 90, vt.T("all"), t, seed=65)
    return f


def v_noalarm(vt):
    """Hurt after hurt after hurt lands on the hand. The alarm bell is dead."""
    def f(c, t, t0):
        vbgk(c, t); x, y, h, w = vhand(c, t, 1, 800, 540, 860)
        ta, tb = vt.T("getting"), vt.T("alarm")
        for i, (px, py, r_, k_) in enumerate(((.42, .16, 40, 1), (.60, .13, 52, .95), (.80, .20, 44, .95), (.90, .38, 52, .9), (.14, .62, -20, 1), (.62, .72, 10, 1.4), (.52, .38, 48, 1))):
            q = settle(t, ta + i * .33, .4)
            if q > 0:
                st(c, "bandage", x - w / 2 + px * w, y - h / 2 + py * h, 160, rot=r_, k=q * k_, border=5)
        off = t > tb - .15; v = span(t, tb + .25, tb + .9)
        st(c, "bell", 540, 270 + 1700 * v * v, 230, rot=(14 * math.sin(t * 3) if not off else 10 + 120 * v), ay=.1)
        if off:
            xmark(c, 540, 370, 1.9, span(t, tb - .1, tb + .15))
        strip(c, "NOT ROTTING. HURT.", 540, 1165, 70, vt.T("rotting"), t, seed=66) if t < tb - .3 else strip(c, "NO ALARM", 540, 1165, 90, tb - .25, t, seed=67, ink=RED_INK)
    return f


def v_homes(vt):
    """India at dusk, lit window by lit window."""
    pts = [(77.2, 28.6), (72.9, 19.1), (88.3, 22.6), (80.2, 13.1), (75.8, 26.9), (80.9, 26.8), (85.1, 25.6), (78.5, 17.4), (72.6, 23.0), (91.7, 26.1), (74.9, 31.6), (79.1, 21.1), (76.3, 10.0), (75.9, 22.7), (77.6, 13.0), (83.3, 17.7), (81.6, 21.2)]

    def f(c, t, t0):
        c.drawRect(rect(0, 0, VW, VH), paint("#24364F")); halftone(c, skia.Path().addRect(rect(0, 0, VW, VH)), "#050A14", .28, step=26)
        P = india_map(c, 560, 800, 27)
        for i, (lo, la) in enumerate(pts):
            q = settle(t, t0 + .2 + i * .09, .35)
            if q > 0:
                x, y = P(lo, la); c.drawCircle(x, y - 26, 52 * q, paint("#FFD27A", .28 + .1 * math.sin(t * 3 + i))); c.save(); c.translate(x, y); c.scale(q, q); cutout(c, lambda k: house(k, 0, 0, .62, lit=True), border=3, shadow=(3, 5)); c.restore()
        strip(c, "MILLIONS OF HOMES", 540, 245, 74, vt.T("millions"), t, seed=70, ink=RED_INK)
    return f


# ================================================================ REEL
def v_hip(vt):
    """An X-ray: one hip socket crushed flat, circled in red, and the stamp that makes no sense: NO PAIN."""
    def f(c, t, t0):
        c.drawRect(rect(0, 0, VW, VH), paint("#1A2028")); halftone(c, skia.Path().addRect(rect(0, 0, VW, VH)), "#000000", .35, step=26)
        import shots as S
        c.save(); c.translate(540, 700); c.scale(.93, .93); c.translate(-960, -540); S.xray(c, t); c.restore()
        gx, gy = 540 + (1226 - 960) * .93, 700 + (560 - 540) * .93
        marker_circle(c, gx, gy, 150, 128, 1.0, width=18)
        tn = vt.T("never", 2); k_ = 1 + .02 * math.sin(t * 3) + .16 * max(0, 1 - abs(t - tn - .12) / .22); label(c, "AGE 65", 210, 330, 70, -5, t, rot=-6)
        slam(c, "NO PAIN", 540, 1105, -5, t, rot=-8, k=1.5 * k_, card=True)
    return f


def v_scot(vt):
    def f(c, t, t0):
        vbgk(c, t); ts = vt.T("scotland"); up = settle(t, ts - .1, .7); p, clip_, X, Y = gb_paths(560, 1040, 128)
        cutout(c, lambda k: (k.drawPath(p, paint("#B9AE96")), halftone(k, p, "#5A4A30", .2, step=18)), border=6)
        c.save(); c.clipPath(clip_, doAntiAlias=True); c.translate(-10 * up, -14 * up); cutout(c, lambda k: (k.drawPath(p, paint("#2E6E9E" if up > 0 else "#B9AE96")), halftone(k, p, "#0E2F4A", .3, step=17)), border=7, shadow=(10, 15)); c.restore()
        fy = fall(t, ts + .15, 700, .7)
        if fy is not None:
            x, y = X(-4.22), Y(57.48) + fy; c.drawLine(x, y, x, y - 90, paint("#F4EFE3", stroke=9)); c.drawCircle(x, y - 100, 34, paint("#D62828")); c.drawCircle(x - 10, y - 110, 9, paint("#FFFFFF", .7))
        label(c, "SCOTLAND", 300, 290, 72, ts, t, rot=-4); strip(c, "ALMOST NO PAIN", 540, 1150, 78, vt.T("without") - .1, t, seed=41, ink=RED_INK)
    return f


def v_three(vt):
    """Burns. Cuts. Surgery. Each card lands; each gets crossed out: nothing."""
    def f(c, t, t0):
        vbgk(c, t); tn = vt.T("nothing")
        for i, (s, w, n, h) in enumerate((("BURNS", "burns", "fire", 210), ("CUTS", "cuts", "bandage", 200), ("SURGERY", "surgery", "splay", 220))):
            f_ = fall(t, vt.T(w) - .35, 1200, .6); y = 390 + i * 320
            if f_ is None:
                continue
            c.save(); c.translate(540, y + f_); c.rotate((-2, 1.6, -1.2)[i]); index_card(c, 0, 0, 820, 270, rot=0, seed=20 + i); st(c, n, -250, 14, h); type_text(c, s, 120, 14, 88, 1.0); c.restore()
            q = span(t, tn - .1 + i * .13, tn + .12 + i * .13)
            if q > 0:
                c.save(); c.translate(540, y); c.rotate(-6 + i * 5); torn_strip(c, 170, 10, 430, 130, seed=i + 5); type_text(c, "NOTHING", 170, 14, 84, 1.0, color=RED_INK); c.restore()
    return f


def v_smell(vt):
    def f(c, t, t0):
        sn = max(0, math.sin((t - t0) * 5)); puffs(c, 420, 1180, t, n=8, rise=640, r=60, a=.9, drift=70)
        st(c, "nose", 640, 560, 460, ky=1 - .05 * sn, kx=1 + .07 * sn, rot=3 * math.sin(t * 2))
        strip(c, "SHE SMELLS IT FIRST", 540, 262, 72, vt.T("smell"), t, seed=44); strip(c, "THEN SHE SEES THE BURN", 540, 1130, 62, vt.T("noticed") - .1, t, seed=45, ink=RED_INK)
    return vl(vclip("pan_smoke", start=8.0, focus=.42), shade(.2), f)


def v_meter(vt):
    """The anxiety gauge. The needle trembles, then drops to zero, and stays there."""
    def f(c, t, t0):
        vbgk(c, t); tz = vt.T("zero"); td = vt.T("danger"); cx, cy, r = 540, 860, 390
        cutout(c, lambda k: k.drawPath(path(("M", cx - r - 60, cy + 70), ("C", cx - r - 60, cy - 640, cx + r + 60, cy - 640, cx + r + 60, cy + 70), ("Z",)), paint("#FBF7EC")), border=10, shadow=(10, 15))
        for i, col_ in enumerate(("#2E8B57", "#94B83C", "#E8B13A", "#E07A1F", "#B3261E")):
            c.drawArc(skia.Rect(cx - r + 20, cy - r + 20, cx + r - 20, cy + r - 20), 180 + i * 36 + 1, 34, False, paint(col_, stroke=84))
        u = settle(t, tz - .25, .8); trem = 5 * math.sin(t * 23) * (1 - min(1, u)) + 1.2 * math.sin(t * 2)
        a = math.radians(180 + (92 + 20 * math.sin(t * 3)) * (1 - u) + 6 * u + trem)
        cutout(c, lambda k: taper(k, (cx, cy), (cx + 300 * math.cos(a), cy + 300 * math.sin(a)), 44, 12, "#2A2420"), border=4, shadow=(6, 9)); c.drawCircle(cx, cy, 40, paint("#2A2420"))
        type_text(c, "ANXIETY TEST", cx, 262, 74, 1.0)
        if u > 0:
            strip(c, "0 / 21", 540, 1040, 130, tz, t, seed=50, ink=RED_INK, d=.2)
        src("Habib et al., 2019 (GAD-7)", t0 + .5, x=540, y=1178)(c, t, t0) if u > 0 else None
        if td - 2.6 < t:
            label(c, "PANIC: NEVER", 540, 420, 64, vt.T("panics"), t, rot=-4)
    return f


def v_perfect(vt):
    """A brain on holiday: sunglasses, sunshine. PERFECT LIFE... right?"""
    def f(c, t, t0):
        k = VH / 1080; c.save(); c.scale(k, k); c.translate(-660, 0); rays(c, 960, 420, t); c.restore()
        q = settle(t, t0, .6); bob = 14 * math.sin(t * 2.4)
        c.save(); c.translate(540, 730 + bob); c.scale(q, q); c.rotate(4 * math.sin(t * 1.8)); st(c, "brain", 0, 0, 520)
        g = fall(t, vt.T("perfect") - .5, 700, .6)
        if g is not None:
            cutout(c, lambda k: (k.drawRRect(rr(-250, -70 + g, -40, 70 + g, 46), paint("#1C1A17")), k.drawRRect(rr(20, -70 + g, 230, 70 + g, 46), paint("#1C1A17")), k.drawRect(rect(-60, -46 + g, 40, -24 + g), paint("#1C1A17")),
                                 k.drawLine(-210, -30 + g, -150, -48 + g, paint("#FFFFFF", .7, stroke=12)), k.drawLine(60, -30 + g, 120, -48 + g, paint("#FFFFFF", .7, stroke=12))), border=6)
        c.restore(); strip(c, "THE PERFECT LIFE?", 540, 270, 84, vt.T("perfect"), t, seed=53)
    return f


def v_born(vt):
    """A wall of paper children. One of them, only one, is different."""
    def f(c, t, t0):
        vbgk(c, t); tb = vt.T("born")
        for r_ in range(5):
            for q_ in range(8):
                x, y = 134 + q_ * 116, 450 + r_ * 142; one = (r_, q_) == (2, 5); a = settle(t, t0 + (q_ + r_) * .02, .35)
                if a <= 0:
                    continue
                on = settle(t, tb - .1, .5) if one else 0; k = a * (1 + .55 * on); yy = y + 4 * math.sin(t * 2.2 + r_ * 8 + q_)
                p = skia.Path(); p.addCircle(x, yy - 30 * k, 25 * k); p.addRRect(rr(x - 27 * k, yy - 2 * k, x + 27 * k, yy + 52 * k, 18 * k))
                if not one:
                    c.save(); c.translate(3, 6); c.drawPath(p, paint("#000000", .2)); c.restore(); c.drawPath(p, paint(PAPER, stroke=9)); c.drawPath(p, paint(["#5C86A8", "#7F8C8D", "#8AA38C"][(r_ + q_) % 3]))
                else:
                    keep = (p, x, yy, on)
        p, x, yy, on = keep if t > t0 + .2 else (None, 0, 0, 0)
        if p is not None:
            c.drawPath(p, paint("#000000", .25, stroke=20)); c.drawPath(p, paint(PAPER, stroke=12)); c.drawPath(p, paint("#C0392B" if on > .2 else "#7F8C8D")); marker_circle(c, x, yy + 10, 92, 104, span(t, tb + .1, tb + .7), width=14)
        strip(c, "BORN WITHOUT PAIN", 540, 262, 76, tb, t, seed=54); strip(c, "IT DOESN'T END WELL", 540, 1172, 68, vt.T("doesnt"), t, seed=5, ink=RED_INK)
    return f


def v_cards(vt):
    def f(c, t, t0):
        vbgk(c, t); tb, tk = vt.T("tongues"), vt.T("bones"); tn = vt.T("know")
        q = settle(t, t0 + .1, .5); c.save(); c.translate(540, 470); c.scale(q, q); c.rotate(-2); index_card(c, 0, 0, 760, 500, rot=0, seed=71); st(c, "tongue", 0, 10, 330)
        marker_line(c, [(-84, 80), (-40, 102), (6, 76), (50, 104), (90, 78)], span(t, tb - .1, tb + .3), width=14); c.restore()
        q = settle(t, vt.T("break") - .2, .5)
        if q > 0:
            g = settle(t, tk - .05, .35); c.save(); c.translate(540, 970); c.scale(q, q); c.rotate(2); index_card(c, 0, 0, 760, 420, rot=0, seed=72)
            for sg in (-1, 1):
                c.save(); c.translate(sg * 22 * g, -8 * sg * g); c.rotate(sg * 7 * g)
                c.clipPath(_poly([(-400, 400), (-400, -400), (-80, -400), (36, -48), (-30, 12), (54, 70), (90, 400)] if sg < 0 else [(400, 400), (400, -400), (-80, -400), (36, -48), (-30, 12), (54, 70), (90, 400)]), doAntiAlias=True); st(c, "bone", 0, 14, 300, border=0); c.restore()
            c.restore()
        slam(c, "NEVER KNEW", 540, 720, tn, t, rot=-8, k=1.7, card=True)
    return f


def v_trade(vt):
    """Two cards swap places: YOUR PAIN, HER LIFE."""
    def f(c, t, t0):
        vbgk(c, t); u = ease(span(t, vt.T("trade") - .2, vt.T("life", 2) + .1)); a = math.pi * u
        for s, n, h, sg in (("YOUR PAIN", "brain", 260, -1), ("HER LIFE", "xray", 300, 1)):
            y = 760 + sg * 218 * math.cos(a); x = 540 + sg * 230 * math.sin(a)
            c.save(); c.translate(x, y); c.rotate(sg * 2 + sg * 6 * math.sin(a)); index_card(c, 0, 0, 780, 410, rot=0, seed=80 + sg); st(c, n, -215, 26, h); type_text(c, s, 145, 30, 72, 1.0, color=RED_INK if sg < 0 else INK); c.restore()
        strip(c, "WOULD YOU TRADE?", 540, 262, 82, vt.T("would"), t, seed=83, ink=RED_INK)
    return f


def v_end(vt):
    def f(c, t, t0):
        lin(c, 0, 0, 0, VH, ["#0A0716", "#2A1450", "#8A2A5C"], rect=rect(0, 0, VW, VH))
        q = back_out(span(t, t0, t0 + .5)); c.save(); c.translate(540, 640); c.scale(q, q); draw_logo(c, 0, 0, 1.05, 1.0, t); c.restore()
        text(c, "Full story on YouTube", 540, 1090, font("bold", 64), paint("cream", span(t, t0 + .2, t0 + .6)))
    return f


def plan_short(vt):
    return [
        native(0.0, v_rats(vt)),
        native(vt.T("that") - .2, v_ward(vt)),
        native(vt.T("youve") - .2, v_myth(vt)),
        native(vt.T("a") - .2, v_brand(vt)),
        native(vt.T("the") - .2, v_nerves(vt)),
        native(vt.T("so") - .2, v_stove(vt)),
        native(vt.T("tight") - .3, v_shoe(vt)),
        native(vt.T("the", 3) - .2, v_noalarm(vt)),
        native(vt.T("and", 4) - .3, vl(vclip("elder1", start=18.0, focus=.45), shade(.12), say("YOU DON'T NEED LEPROSY", vt.T("need"), y=270, size=64), say("ALREADY HAPPENING", vt.T("already"), y=1130, size=76, seed=5, ink=RED_INK))),
        native(vt.T("in") - .25, v_homes(vt)),
        native(vt.T("the", 4) - .2, vl(vclip("elder2", start=3.0, focus=.5), shade(.25), say("FULL STORY ON THE CHANNEL", vt.T("story") - .3, y=1110, size=60))),
        native(vt.T("it", 3) - .15, v_rats(vt, hook=False)),
    ]


def plan_reel(vt):
    return [
        native(0.0, v_hip(vt)),
        native(vt.T("shes") - .2, v_scot(vt)),
        native(vt.T("burns") - .35, v_three(vt)),
        native(vt.T("shed") - .2, v_smell(vt)),
        native(vt.T("then") - .2, v_meter(vt)),
        native(vt.T("sounds") - .2, v_perfect(vt)),
        native(vt.T("for", 2) - .2, v_born(vt)),
        native(vt.T("they", 2) - .2, v_cards(vt)),
        native(vt.T("and", 3) - .2, vl(vclip("elder1", start=22.0, focus=.45), shade(.1), say("IT'S ALREADY HERE", vt.T("already"), y=270, size=76), say("MILLIONS IN INDIA", vt.T("millions"), y=1130, size=78, seed=5, ink=RED_INK))),
        native(vt.T("would") - .2, v_trade(vt)),
        native(vt.T("full") - .2, v_end(vt)),
    ]
