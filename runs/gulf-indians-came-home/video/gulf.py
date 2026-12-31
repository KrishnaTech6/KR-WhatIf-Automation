"""Topic scenes for 'What If Every Indian in the Gulf Came Home Tomorrow?' (collage)."""
from people import *  # noqa: F401,F403
from krwi.style import type_font  # noqa: F401

INDIA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand", "india.json")))["outline"]
GULF = ["SAU", "ARE", "OMN", "KWT", "QAT", "BHR"]
GCOL = {"SAU": "#C98B3C", "ARE": "#C0392B", "OMN": "#3C6E71", "KWT": "#6C3483", "QAT": "#2E8B57", "BHR": "#D4A017"}
CITY = {"SAU": (46.7, 24.7), "ARE": (55.3, 25.0), "OMN": (57.5, 22.8), "KWT": (47.7, 29.3), "QAT": (51.3, 25.3), "BHR": (50.55, 26.05)}
HOMES = [(76.3, 10.0), (72.9, 19.0), (80.3, 13.1), (78.5, 17.4), (75.8, 26.9), (80.9, 26.8), (85.1, 25.6), (75.3, 31.3)]
SEA, LAND = "#A9C9CC", "#E4D7B8"


# ---------------------------------------------------------------- the map (India is always the complete outline)
class Map:
    def __init__(self, lon, lat, k):
        self.lon, self.lat, self.k = lon, lat, k
        self.cache = {}

    def xy(self, lo, la):
        return 960 + (lo - self.lon) * self.k, 540 - (la - self.lat) * self.k * 1.08

    def shape(self, code):
        if code not in self.cache:
            p = skia.Path()
            for ring in (INDIA if code == "IND" else OUT[code]):
                for i, q in enumerate(ring):
                    (p.moveTo if i == 0 else p.lineTo)(*self.xy(*q))
                p.close()
            self.cache[code] = p
        return self.cache[code]

    def draw(self, c, t, blank=None, blank_p=0.0, gulf=True, india=True, plain="#C98B3C"):
        c.drawRect(skia.Rect(0, 0, W, H), paint(SEA))
        for i in range(9):
            y = 60 + i * 125
            p = skia.Path(); p.moveTo(-20, y)
            for j in range(17):
                p.quadTo(-20 + j * 120 + 60, y + (14 if j % 2 else -14), -20 + (j + 1) * 120, y)
            c.drawPath(p, paint("#FFFFFF", 0.18, stroke=4))
        for code in OUT:
            if code not in GULF and code not in ("USA",):
                c.drawPath(self.shape(code), paint(LAND)); c.drawPath(self.shape(code), paint("#B9A77E", stroke=2))
        if gulf:
            for g in GULF:
                dx, dy, _ = jit("m" + g, t, 1.0)
                c.save(); c.translate(dx, dy)
                if g == blank and blank_p > 0:
                    c.drawPath(self.shape(g), paint("#F6F1E4")); c.drawPath(self.shape(g), paint(RED_INK, stroke=6))
                else:
                    cutout(c, lambda k, g=g: (k.drawPath(self.shape(g), paint(GCOL[g])), halftone(k, self.shape(g), "#000000", 0.16, step=14)), border=3, shadow=(3, 5))
                c.restore()
        if india:
            dx, dy, _ = jit("mIND", t, 1.0)
            c.save(); c.translate(dx, dy)
            cutout(c, lambda k: (k.drawPath(self.shape("IND"), paint("#E07A1F")), halftone(k, self.shape("IND"), "#8E3B1E", 0.22, step=16)), border=6, shadow=(5, 8))
            c.restore()


WIDE, NEAR, M90 = Map(66, 21.9, 30), Map(54.6, 24.2, 72), Map(64.9, 21.9, 27.6)


def airliner(k, x, y, s, rot, color="#F7F3EA"):
    """A small jet seen from above, nose to the right."""
    k.save(); k.translate(x, y); k.rotate(rot); k.scale(s, s)
    k.drawPath(path(("M", 10, 0), ("L", -22, -62), ("L", -40, -62), ("L", -18, 0), ("L", -40, 62), ("L", -22, 62), ("Z",)), paint("#C9CDD2"))
    k.drawPath(path(("M", -50, 0), ("L", -68, -24), ("L", -80, -24), ("L", -70, 0), ("L", -80, 24), ("L", -68, 24), ("Z",)), paint("#C0392B"))
    k.drawRRect(rr(-76, -10, 62, 10, 10), paint(color)); k.drawCircle(56, 0, 9, paint("#3D5A80"))
    k.restore()


def stream(c, m, t, t0, n=26, dur=2.6, homes=HOMES, rev=False, s=0.55, frm=GULF):
    """Paper planes flying from the Gulf to homes all over India."""
    for i in range(n):
        a = m.xy(*CITY[frm[i % len(frm)]]); b = m.xy(*homes[(i * 5 + i // 6) % len(homes)])
        u = ((t - t0) / dur + rng(i, 3)) % 1.0
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 90 - 130 * rng(i, 5)
        def q(u):
            return (1 - u) ** 2 * a[0] + 2 * u * (1 - u) * mx + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * my + u * u * b[1]
        x, y = q(u); x2, y2 = q(min(1, u + 0.02)); x1, y1 = q(max(0, u - 0.02))
        rot = math.degrees(math.atan2(y2 - y1, x2 - x1))
        cutout(c, lambda k: airliner(k, x, y, s * (0.7 + 0.6 * math.sin(math.pi * u)), rot), border=3, shadow=(5, 9))


def suitcase(k, x, y, s, color="#3D5A80"):
    k.drawRRect(rr(x - 20 * s, y - 118 * s, x + 20 * s, y - 60 * s, 8 * s), paint("#2A2A33", stroke=7 * s))
    k.drawRRect(rr(x - 46 * s, y - 92 * s, x + 46 * s, y - 6 * s, 12 * s), paint(color))
    for j in (-18, 18):
        k.drawLine(x + j * s, y - 88 * s, x + j * s, y - 10 * s, paint("#000000", 0.25, stroke=5 * s))
    for j in (-30, 30):
        k.drawCircle(x + j * s, y - 3 * s, 7 * s, paint("#2A2A33"))


def traveller(c, x, y, s, t, i, bag=True, **kw):
    fem = i % 3 == 1
    person(c, x, y, s, t, key=f"tv{i}", i=i, female=fem, child=i % 11 == 7, **kw)
    if bag and i % 11 != 7:
        cutout(c, lambda k: suitcase(k, x + 74 * s, y + 4 * s, 1.15 * s, ["#3D5A80", "#8E2A20", "#2E8B57", "#D4A017"][i % 4]), border=4, shadow=(3, 5))


def jet(c, x, y, s, t):
    """The big landed jet, side on, nose left, door open."""
    dx, dy, _ = jit("jet", t, 1.2)

    def d(k):
        k.save(); k.translate(x + dx, y + dy); k.scale(s, s)
        k.drawPath(path(("M", 560, -70), ("L", 720, -330), ("L", 810, -330), ("L", 770, -40), ("Z",)), paint("#C0392B"))
        k.drawPath(path(("M", -800, 40), ("C", -790, -60, -700, -110, -560, -112), ("L", 640, -112), ("C", 760, -100, 820, -60, 830, -40), ("C", 700, 60, 600, 110, 420, 112), ("L", -600, 112), ("C", -720, 110, -800, 90, -800, 40), ("Z",)), paint("#FBF8F0"))
        k.drawPath(path(("M", -800, 40), ("C", -790, 90, -720, 110, -600, 112), ("L", 420, 112), ("C", 540, 108, 640, 70, 740, 22), ("L", -800, 22), ("Z",)), paint("#C9CDD2"))
        k.drawPath(path(("M", -770, -18), ("C", -740, -64, -690, -84, -650, -88), ("L", -640, -30), ("Z",)), paint("#2B3A55"))
        for i in range(22):
            if i not in (3,):
                k.drawRRect(rr(-540 + i * 48, -58, -540 + i * 48 + 24, -22, 9), paint("#3D5A80"))
        k.drawRRect(rr(-410, -80, -352, 40, 10), paint("#2A2A33"))
        k.drawPath(path(("M", -60, 40), ("L", 260, 40), ("L", 420, 190), ("L", 330, 190), ("Z",)), paint("#A9B0B7"))
        k.drawRRect(rr(60, 90, 230, 170, 38), paint("#8D959D"))
        for gx in (-560, 130):
            k.drawLine(gx, 110, gx, 205, paint("#5A5148", stroke=16)); k.drawCircle(gx - 20, 215, 26, paint("#2A2A33")); k.drawCircle(gx + 24, 215, 26, paint("#2A2A33"))
        k.restore()
    cutout(c, d, border=9, shadow=(8, 14))


def whatif(c, t, x=1690, y=84):
    """Small always-there label so nobody takes the opening for news."""
    dx, dy, _ = jit("wi", t, 1.0)
    index_card(c, x + dx, y + dy, 330, 104, rot=3, seed=31); type_text(c, "WHAT IF?", x + dx, y + dy + 2, 56, 1.0, color=RED_INK)


def tarmac(c, t, sky="#F2C879", ground="#8C8478", y=700):
    c.drawRect(skia.Rect(0, 0, W, H), paint(sky)); halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, y)), "#C9762B", 0.22, step=26)
    c.drawCircle(1500, 330, 150, paint("#FBE7B0"))
    for i in range(13):                       # palm line: Kerala
        px, h_ = 30 + i * 158 + 40 * rng(i, 2), 210 + 120 * rng(i, 4)
        c.drawPath(path(("M", px - 8, y), ("Q", px + 14, y - h_ / 2, px + 26, y - h_), ("L", px + 36, y - h_), ("Q", px + 28, y - h_ / 2, px + 12, y), ("Z",)), paint("#4B3A2A"))
        for a in range(7):
            an = math.radians(-170 + a * 27)
            ex, ey = px + 30 + 105 * math.cos(an), y - h_ + 62 * math.sin(an) + 46
            c.drawPath(path(("M", px + 30, y - h_), ("Q", (px + 30 + ex) / 2, y - h_ + 50 * math.sin(an) - 26, ex, ey), ("Q", (px + 30 + ex) / 2, y - h_ + 50 * math.sin(an), px + 30, y - h_ + 8), ("Z",)), paint("#2F6B4F"))
    c.drawRect(skia.Rect(0, y, W, H), paint(ground)); halftone(c, skia.Path().addRect(skia.Rect(0, y, W, H)), "#3A342C", 0.2, step=22)


def s_landing(c, t, t0):
    """Frame 0: a jet from the Gulf in front of Kerala palms, a river of people with suitcases walking out of it."""
    tarmac(c, t)
    for i in range(6):                        # the next planes, already lined up behind it
        x, y, s_ = 1150 + i * 150 - (t - t0) * 16, 262 - i * 17, 0.115 - i * 0.012
        c.save(); c.translate(x, y); c.rotate(-7); jet(c, 0, 0, s_, t); c.restore()
    jet(c, 830, 500, 0.98, t)
    c.drawPath(path(("M", 400, 540), ("L", 478, 540), ("L", 640, 800), ("L", 480, 800), ("Z",)), paint("#6F675C"))
    dx, dy, _ = jit("sg", t, 1.0)
    for row, (y, s, n, sp) in enumerate([(800, 0.62, 15, 26), (915, 0.86, 12, 38), (1075, 1.12, 9, 52)]):
        for i in range(n):
            gap = (W + 260) / n
            x = ((i * gap + (t - t0) * sp * (1.6 if row else 1.2) + row * 70) % (W + 260)) - 130
            traveller(c, x, y + 10 * math.sin(t * 7 + i), s, t, row * 17 + i)
    headline(c, "WHAT IF EVERY INDIAN IN THE GULF CAME HOME?", W / 2, 105, 66, 1.0, seed=5, rot=-1)
    dx, dy, _ = jit("n99", t, 1.2)
    index_card(c, 1050 + dx, 445 + dy, 700, 230, rot=-3, seed=41); type_text(c, "99 LAKH PEOPLE", 1050 + dx, 450 + dy, 84, 1.0, color=RED_INK)


def s_crore(c, t, t0):
    WIDE.draw(c, t); stream(c, WIDE, t, t0 - 5, n=34)
    v = int(99.3 * ease_out(span(t, T("hook", "nearly") - 0.2, T("hook", "crore") + 0.3)))
    dx, dy, _ = jit("cr", t, 1.5)
    index_card(c, 760 + dx, 850 + dy, 720, 300, rot=-3, seed=40)
    type_text(c, f"{v} LAKH", 760 + dx, 815 + dy, 130, 1.0, color=RED_INK); type_text(c, "nearly one crore people", 760 + dx, 925 + dy, 42, 1.0)
    whatif(c, t)
    p = span(t, T("hook", "same") - 0.1, T("hook", "day") + 0.1)
    headline(c, "ALL IN ONE DAY", 760, 640, 58, p, seed=8, rot=2)
    if t < T("hook", "same"):
        src("MEA, Jan 2026", t0 + 0.3, x=300, y=1030)(c, t, t0)


def phone(c, x, y, s, t, lines=(), key="ph", rot=0.0, foot=None):
    """A big paper phone. lines = [(text, colour, struck p)]."""
    dx, dy, _ = jit(key, t, 1.5)
    c.save(); c.translate(x + dx, y + dy); c.rotate(rot); c.scale(s, s)
    cutout(c, lambda k: (k.drawRRect(rr(-230, -430, 230, 430, 54), paint("#22222A")), k.drawRRect(rr(-204, -390, 204, 390, 30), paint("#EEF3F1"))), border=8, shadow=(9, 14))
    c.drawRRect(rr(-204, -390, 204, -300, 26), paint("#2F6B66")); type_text(c, "BANK MESSAGES", 0, -342, 36, 1.0, color="#FFFFFF")
    for i, (a, b, st_) in enumerate(lines):
        yy = -235 + i * 128
        c.drawRRect(rr(-184, yy - 52, 184, yy + 52, 18), paint("#FFFFFF" if b != "x" else "#F3D9D3"))
        type_text(c, a, -168, yy, 34, st_, color=INK if b != "x" else RED_INK, align="left")
        if b == "ok":
            type_text(c, "OK", 150, yy, 34, st_, color="#2E8B57")
    if foot:
        type_text(c, foot[0], 0, 330, 40, foot[1], color=RED_INK)
    c.restore()


def s_stops(c, t, t0):
    collage_bg(c, t)
    ts = T("hook", "stops")
    q = [("OCT  received", "ok"), ("NOV  received", "ok"), ("DEC  received", "ok")]
    ln = [(a, b, span(t, t0 + 0.1 + i * 0.45, t0 + 0.3 + i * 0.45)) for i, (a, b) in enumerate(q)]
    if t > ts - 0.2:
        ln.append(("JAN  nothing", "x", span(t, ts - 0.15, ts + 0.1)))
    phone(c, 620, 560, 1.12, t, ln, rot=-4)
    headline(c, "MONEY FROM THE GULF", 1360, 330, 62, span(t, T("hook", "money") - 0.2, T("hook", "send") + 0.3), seed=12, rot=2)
    stamp(c, 1360, 600, "STOPPED", span(t, ts - 0.05, ts + 0.18), color="coral", rot=-9)
    whatif(c, t)


# ---------------------------------------------------------------- the country that lost a third
def names(c, m, p, skip=(), size=40):
    for g, s in (("SAU", "SAUDI ARABIA"), ("OMN", "OMAN"), ("KWT", "KUWAIT"), ("QAT", "QATAR"), ("BHR", "BAHRAIN"), ("ARE", "UAE")):
        if g in skip or p <= 0:
            continue
        x, y = m.xy(*{"SAU": (45.2, 23.4), "OMN": (57.3, 20.7), "KWT": (47.6, 30.7), "QAT": (51.3, 23.95), "BHR": (49.3, 27.35), "ARE": (54.3, 23.5)}[g])
        w = text_w(s, type_font(s, size)) + 34
        torn_strip(c, x, y, w, size * 1.6, seed=len(s), color=PAPER); type_text(c, s, x, y, size, p)


def s_which(c, t, t0):
    """Six countries. One of them has just lost a third of its people."""
    tl, tw = T("hour_one", "lost"), T("hour_one", "which")
    NEAR.draw(c, t, india=False); names(c, NEAR, 1.0); whatif(c, t, x=230, y=990)
    fl = int((t - t0) * 2.6) % 6
    if t < tw - 0.1:
        x, y = NEAR.xy(*[(45.2, 23.4), (54.3, 23.5), (57.3, 20.7), (47.6, 30.7), (51.3, 23.95), (49.3, 27.35)][fl])
        marker_circle(c, x, y, [190, 95, 105, 120, 105, 125][fl], 72, 1.0, seed=fl)
    dx, dy, _ = jit("tri", t, 1.4)
    c.save(); c.translate(75, 50)
    index_card(c, 1540 + dx, 745 + dy, 540, 500, rot=2.5, seed=15)
    for i in range(3):
        out = i == 1
        u = ease(span(t, tl, tl + 0.8)) if out else 0
        if u < 1:
            c.save(); c.translate(u * 700, 0); person(c, 1375 + i * 165, 905, 0.98, t, key=f"w3{i}", i=i + 1, female=i == 2); c.restore()
        if out and u > 0.3:
            for k_ in range(10):
                a = k_ / 10 * 2 * math.pi
                c.drawLine(1540 + 62 * math.cos(a), 740 + 165 * math.sin(a), 1540 + 62 * math.cos(a + 0.35), 740 + 165 * math.sin(a + 0.35), paint(RED_INK, stroke=7))
    type_text(c, "ABOUT 1 IN 3 WENT HOME", 1540 + dx, 950 + dy, 36, span(t, T("hour_one", "third") - 0.2, T("hour_one", "third") + 0.3), color=RED_INK); c.restore()
    headline(c, "WHICH COUNTRY?", 1400, 215, 80, span(t, tw - 0.1, tw + 0.35), seed=17, rot=-3)


def s_uae(c, t, t0):
    tu = T("week_two", "u")
    NEAR.draw(c, t, blank="ARE", blank_p=1.0, india=False)
    names(c, NEAR, 1.0, skip=("ARE",)); whatif(c, t, x=1690, y=84)
    x, y = NEAR.xy(54.2, 23.6)
    if t < tu - 0.3:
        type_text(c, "?", x, y, 150, 1.0, color=RED_INK)
    else:
        type_text(c, "UAE", x, y, 116, span(t, tu - 0.3, tu + 0.2), color=RED_INK)
        marker_circle(c, x, y, 225, 150, span(t, tu + 0.2, tu + 0.8), width=14)
    headline(c, "ABOUT A THIRD OF ITS PEOPLE WENT HOME", 1230, 960, 50, span(t, T("week_two", "lost") - 0.1, T("week_two", "third") + 0.2), seed=18, rot=1)


def dashed(c, x, y, s, col=RED_INK):
    """The gap somebody left: a dashed outline the size of a person."""
    for a in range(14):
        an = a / 14 * 2 * math.pi
        c.drawLine(x + 58 * s * math.cos(an), y - 178 * s + 172 * s * math.sin(an), x + 58 * s * math.cos(an + 0.25), y - 178 * s + 172 * s * math.sin(an + 0.25), paint(col, stroke=6))


def street(c, t, tgo, rows, w=W, h=H, ground=560, burj=906, base=0.0):
    """A street in the Emirates. Every third person picks up a suitcase and walks off to the airport."""
    c.drawRect(skia.Rect(0, 0, w, ground), paint("#F0D9A8")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, w, ground)), "#C9762B", 0.14, step=26)
    k0 = ground / 560
    for i in range(int(w / 165) + 1):
        w_, h_ = 120 + 45 * rng(i, 1), (200 + 260 * rng(i, 2)) * (0.8 if k0 > 1.3 else 1); x = i * 165 - 10
        if x < burj < x + w_ + 60:
            continue
        cutout(c, lambda k: (k.drawRect(skia.Rect(x, ground - h_, x + w_, ground), paint(["#C9A66B", "#B98F56", "#D8BC88"][i % 3])), [k.drawRect(skia.Rect(x + 16 + a * 34, ground + 15 - h_ + b * 44, x + 34 + a * 34, ground + 37 - h_ + b * 44), paint("#6B7F8C", 0.6)) for a in range(int((w_ - 20) // 34)) for b in range(int((h_ - 30) // 44))]), border=3, shadow=(3, 5))
    B_ = lambda a, b: (burj + a * k0 * 0.9, ground - b * k0 * 0.93)
    cutout(c, lambda k: k.drawPath(path(("M", *B_(-51, 0)), ("L", *B_(-38, 260)), ("L", *B_(-16, 270)), ("L", *B_(-10, 410)), ("L", *B_(0, 530)), ("L", *B_(10, 410)), ("L", *B_(16, 270)), ("L", *B_(38, 260)), ("L", *B_(51, 0)), ("Z",)), paint("#9FB1BC")), border=4)
    c.drawRect(skia.Rect(0, ground, w, h), paint("#B7AE9C"))
    for r_, (y, s, n) in enumerate(rows):
        goers = []
        for i in range(n):
            x = (0.5 + i) * w / n; go = (i + r_) % 3 == 1
            if not go:
                person(c, x, y, s, t, key=f"ot{r_}{i}", i=i + r_, female=i % 4 == 2, cloth=["#8C8478", "#A79C8A", "#6F675C"][i % 3]); continue
            u = max(base, ease(span(t, tgo - 0.3, tgo + 1.8)))
            if u > 0.25:
                dashed(c, x, y, s)
            goers.append((x + u * (w * 0.42 if u <= 0.5 else w * 0.42 + (u - 0.5) * w * 1.2), i, u))
        for x, i, u in goers:
            traveller(c, x, y + 10 * abs(math.sin(t * 7 + i)) * (1 if 0 < u < 1 else 0) + 10, s, t, 1 + r_ * 3 + i, cloth="#E07A1F")


def s_onethree(c, t, t0):
    street(c, t, T("week_two", "indian"), [(790, 0.72, 12), (1040, 1.0, 9)])
    headline(c, "ABOUT 1 IN 3 IS INDIAN", 1340, 110, 60, span(t, T("week_two", "one") - 0.1, T("week_two", "three") + 0.2), seed=20)
    whatif(c, t, x=230, y=84)


def shops(c, t, t0, w=W, h=H, n=3, when=None):
    """A row of shops; the shutters come down."""
    tw_ = when if when is not None else t0 + 0.2
    c.drawRect(skia.Rect(0, 0, w, h), paint("#F0D9A8")); g = h * 0.86
    c.drawRect(skia.Rect(0, g, w, h), paint("#B7AE9C"))
    for i in range(n):
        sw = w / n; x0, x1, y0 = i * sw + sw * 0.07, (i + 1) * sw - sw * 0.07, h * 0.2
        q = ease_out(span(t, tw_ - 0.35 + i * 0.1, tw_ + 0.15 + i * 0.1))
        def d(k):
            k.drawRect(skia.Rect(x0, y0, x1, g), paint(["#C98B3C", "#B0654A", "#7C9A8B"][i % 3])); k.drawRect(skia.Rect(x0 + 26, y0 + 130, x1 - 26, g), paint("#3A3038"))
            k.drawRect(skia.Rect(x0 + 50, g - 190, x1 - 50, g - 160), paint("#6B3F1D"))
            for a in range(4):
                k.drawRRect(rr(x0 + 70 + a * (x1 - x0 - 180) / 3, g - 270 + 20 * (a % 2), x0 + 125 + a * (x1 - x0 - 180) / 3, g - 190, 8), paint(["#C0392B", "#D4A017", "#2E8B57", "#3D5A80"][a]))
            yb = y0 + 130 + (g - y0 - 130) * q
            k.drawRect(skia.Rect(x0 + 26, y0 + 130, x1 - 26, yb), paint("#9BA3AB"))
            yy = y0 + 130
            while yy < yb:
                k.drawLine(x0 + 26, yy, x1 - 26, yy, paint("#6F7780", stroke=4)); yy += 28
            k.drawRect(skia.Rect(x0, y0, x1, y0 + 118), paint("#F4EFE3"))
        cutout(c, d, border=6, shadow=(6, 10))
        type_text(c, ["TAILOR", "GROCERY", "MOBILE REPAIR"][i], (x0 + x1) / 2, y0 + 60, min(62, (x1 - x0) / 8.4), 1.0)


def s_shut(c, t, t0):
    shops(c, t, t0, when=T("week_two", "shut")); whatif(c, t, x=230, y=84)


# ---------------------------------------------------------------- the house in Kerala
def kitchen(c, t, wall=True):
    c.drawRect(skia.Rect(0, 0, W, 800), paint("#8FB9A8")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, 800)), "#3F6B5B", 0.14, step=26)
    c.drawRect(skia.Rect(0, 800, W, H), paint("#A9563A")); c.drawRect(skia.Rect(0, 790, W, 808), paint("#6B3F1D"))
    cutout(c, lambda k: (k.drawRect(skia.Rect(110, 130, 530, 500), paint("#6B3F1D")), k.drawRect(skia.Rect(135, 155, 505, 475), paint("#BFE0E8"))), border=5)
    for px in (230, 420):                       # palms outside the window
        c.drawLine(px, 475, px + 16, 280, paint("#4B3A2A", stroke=10))
        for a in range(6):
            an = math.radians(-165 + a * 30)
            c.drawPath(path(("M", px + 16, 280), ("Q", px + 16 + 40 * math.cos(an), 240 + 20 * math.sin(an), px + 16 + 78 * math.cos(an), 292 + 36 * math.sin(an))), paint("#2F6B4F", stroke=10))
    c.drawLine(320, 155, 320, 475, paint("#6B3F1D", stroke=12)); c.drawLine(135, 315, 505, 315, paint("#6B3F1D", stroke=12))
    if not wall:
        return
    cutout(c, lambda k: (k.drawRect(skia.Rect(1560, 140, 1780, 420), paint("#D4A017")), k.drawRect(skia.Rect(1582, 162, 1758, 398), paint("#F4EFE3"))), border=4)
    for i in range(3):
        figure(c, 1622 + i * 48, 392, 0.42 + 0.05 * (i % 2), i=i, female=i == 1)
    cutout(c, lambda k: k.drawRect(skia.Rect(900, 250, 1300, 268), paint("#6B3F1D")), border=3)
    for i, col_ in enumerate(("#B9BEC4", "#C0392B", "#D4A017", "#B9BEC4")):
        cutout(c, lambda k: k.drawRRect(rr(925 + i * 92, 175 + 10 * (i % 2), 990 + i * 92, 250, 10), paint(col_)), border=3)


def table(c, t, y=835):
    cutout(c, lambda k: (k.drawRect(skia.Rect(330, y + 60, 372, 1120), paint("#6B3F1D")), k.drawRect(skia.Rect(1548, y + 60, 1590, 1120), paint("#6B3F1D")), k.drawRRect(rr(250, y, 1670, y + 70, 16), paint("#9A6233"))), border=6, shadow=(6, 12))


def plate(c, x, y, s, full=1.0):
    def d(k):
        k.drawOval(skia.Rect(x - 150 * s, y - 34 * s, x + 150 * s, y + 34 * s), paint("#9BA3AB")); k.drawOval(skia.Rect(x - 132 * s, y - 30 * s, x + 132 * s, y + 22 * s), paint("#CDD3D9"))
        h_ = 74 * s * full
        k.drawPath(path(("M", x - 84 * s, y - 4), ("Q", x, y - 2 * h_, x + 84 * s, y - 4), ("Z",)), paint("#FBF8F0"))
        k.drawOval(skia.Rect(x + 40 * s, y - 24 * s, x + 118 * s, y + 8 * s), paint("#C77A25")); k.drawOval(skia.Rect(x - 120 * s, y - 20 * s, x - 56 * s, y + 8 * s), paint("#6C8A2F"))
    cutout(c, d, border=4, shadow=(4, 7))


SON = dict(apron=False, check=False, shirt="#3D6EA5", grey=False, trousers="#3A3F55")


def s_waiting(c, t, t0):
    """She checks her phone. The slot where the money should be stays empty."""
    kitchen(c, t); tn = T("day_one", "doesnt")
    mum_stand(c, 640, 1180, 2.2, t, mouth="flat", look=(0.9, 0.35), arm=0.0)
    table(c, t)
    ln = [("OCT  received", "ok", 1.0), ("NOV  received", "ok", 1.0), ("DEC  received", "ok", 1.0)]
    if t > tn - 0.2:
        ln.append(("JAN  nothing", "x", span(t, tn - 0.15, tn + 0.25)))
    q = ease_out(span(t, T("day_one", "checks") - 0.2, T("day_one", "phone")))
    phone(c, 1330, 560 + (1 - q) * 900, 1.05, t, ln, rot=5)


def s_nexttoher(c, t, t0):
    """The camera has only shown her. Now it shows who's in the next chair."""
    u = ease(span(t, T("day_one", "sitting") - 0.3, T("day_one", "next") + 0.1))
    z = 1.35 - 0.35 * u
    c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-(960 - 236 * (1 - u) * 0.95), -(540 + 60 * (1 - u)))
    kitchen(c, t)
    mum_stand(c, 640, 1180, 2.2, t, mouth="flat" if u < 0.6 else "smirk", look=(0.95 * u, 0.2))
    dad(c, 1240, 1330, 1.12, t, key="son", arms=("hold", "hold"), look=(-0.85, 0.05), **SON)
    table(c, t); plate(c, 1240, 838, 1.0)
    c.restore()
    headline(c, "HE'S HOME", 960, 1000, 74, span(t, T("day_one", "next") - 0.1, T("day_one", "next") + 0.3), seed=22, rot=3)


def s_table(c, t, t0):
    """Back at the same table: the plate is full and she keeps adding to it."""
    kitchen(c, t); th = T("back_home", "happy")
    f = 0.7 + 0.5 * ease(span(t, T("back_home", "eating"), th))
    mum_stand(c, 640, 1180, 2.2, t, mouth="smirk", look=(0.8, 0.4))
    dad(c, 1240, 1330, 1.12, t, key="son", arms=("hold", "hold"), look=(-0.7 if t > th - 0.2 else 0, 0.3), mouth="smile", **SON)
    table(c, t); plate(c, 1240, 838, 1.05, full=f); plate(c, 800, 842, 0.8)
    p = back_out(span(t, th - 0.1, th + 0.3))
    if p > 0:
        for i in range(3):
            hx, hy, hs = 930 + i * 62, 330 - i * 66 - 14 * math.sin(t * 3 + i), p * (0.7 + 0.2 * i)
            cutout(c, lambda k: k.drawPath(path(("M", hx, hy + 34 * hs), ("C", hx - 66 * hs, hy - 12 * hs, hx - 30 * hs, hy - 56 * hs, hx, hy - 20 * hs), ("C", hx + 30 * hs, hy - 56 * hs, hx + 66 * hs, hy - 12 * hs, hx, hy + 34 * hs), ("Z",)), paint("#C0392B")), border=4)


def s_goesout(c, t, t0):
    """Tomorrow morning: him at the door with his file."""
    kitchen(c, t, wall=False); tl = T("back_home", "look")
    cutout(c, lambda k: (k.drawRect(skia.Rect(1130, 90, 1640, 1010), paint("#6B3F1D")), k.drawRect(skia.Rect(1165, 125, 1605, 1010), paint("#FBE7B0"))), border=6)
    for a in range(9):
        an = math.radians(-160 + a * 17.5)
        c.save(); c.clipRect(skia.Rect(1165, 125, 1605, 1010)); c.drawLine(1385, 700, 1385 + 900 * math.cos(an), 700 + 900 * math.sin(an), paint("#F2C879", 0.8, stroke=26)); c.restore()
    x = 1130 + 190 * ease(span(t, t0, tl + 0.8))
    dad(c, x, 1030, 1.08, t, key="son2", arms=("down", "down"), look=(0.9, 0), **SON)
    dx, dy, _ = jit("fl", t, 1.5)
    cutout(c, lambda k: (k.drawRect(skia.Rect(x + 96 + dx, 655 + dy, x + 262 + dx, 865 + dy), paint("#D4A017")), k.drawRect(skia.Rect(x + 112 + dx, 670 + dy, x + 246 + dx, 720 + dy), paint("#F4EFE3"))), border=4)
    type_text(c, "CV", x + 179 + dx, 697 + dy, 38, 1.0)
    mum_stand(c, 560, 1060, 1.75, t, key="m3", mouth="flat", look=(0.9, 0.0))
    headline(c, "LOOKING FOR WORK. AGAIN.", 580, 75, 50, span(t, tl - 0.2, tl + 0.4), seed=23)


# ---------------------------------------------------------------- the money
def note(k, x, y, w, h, col="#7C9A6B", s="₹"):
    k.drawRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), paint(col)); k.drawRect(skia.Rect(x - w / 2 + 8, y - h / 2 + 8, x + w / 2 - 8, y + h / 2 - 8), paint("#F4EFE3", 0.7, stroke=4))
    k.drawCircle(x, y, h * 0.28, paint("#F4EFE3", 0.85)); type_text(k, s, x, y, h * 0.4, 1.0)


def env(c, x, y, w, t, key, label=None, p=0.0, col="#E9D9B0"):
    dx, dy, a = jit(key, t, 1.6); h = w * 0.62; x, y = x + dx, y + dy
    def d(k):
        note(k, x, y - h * 0.42, w * 0.78, h * 0.62)
        k.drawRect(skia.Rect(x - w / 2, y - h / 2 + h * 0.12, x + w / 2, y + h / 2), paint(col))
        k.drawPath(path(("M", x - w / 2, y - h / 2 + h * 0.12), ("L", x, y + h * 0.16), ("L", x + w / 2, y - h / 2 + h * 0.12)), paint("#B08D4F", stroke=5))
    cutout(c, d, border=5, shadow=(5, 8))
    if label:
        stamp(c, x, y + h * 0.18, label, p, color="coral", rot=-8)


def share(c, t, t0):
    """One pile of money, dealt out equally: man, woman, child."""
    ts, tn, tc = T("day_one", "share"), T("day_one", "thirtyfive"), T("day_one", "children")
    who = [dict(i=0), dict(i=1, female=True), dict(i=2), dict(i=3, female=True), dict(i=1, child=True)]
    for i, kw in enumerate(who):
        x = 330 + i * 315
        person(c, x, 955, 1.05, t, key=f"sh{i}", **kw)
        q = ease_out(span(t, ts + i * 0.14, ts + 0.6 + i * 0.14))
        if q > 0:
            env(c, 960 + (x - 960) * q, 330 + 175 * q + (110 if i == 4 else 0) * q, 200, t, f"se{i}")
        if i == 4:
            marker_circle(c, x, 840, 130, 170, span(t, tc - 0.1, tc + 0.5), width=12)
    p = back_out(span(t, tn - 0.15, tn + 0.2))
    if p > 0:
        dx, dy, _ = jit("sn", t, 1.5)
        c.save(); c.translate(960 + dx, 250 + dy); c.scale(p, p)
        index_card(c, 0, 0, 1180, 270, rot=-1.5, seed=25)
        type_text(c, "₹35,000 to ₹40,000", 0, -36, 104, 1.0, color=RED_INK); type_text(c, "a month each, if shared equally", 0, 66, 46, 1.0); c.restore()
        src("Our calculation from RBI + MEA data", tn + 0.6, x=960, y=1036)(c, t, t0)


def zero(c, t, t0):
    v = int(40000 * (1 - ease(span(t, T("day_one", "today") - 0.1, T("day_one", "zero")))) // 500 * 500)
    dx, dy, _ = jit("zr", t, 1.5)
    index_card(c, 480 + dx, 800 + dy, 780, 340, rot=-3, seed=26)
    type_text(c, f"₹{v:,}", 480 + dx, 800 + dy, 190, 1.0, color=RED_INK)


def gap(c, t, t0):
    """What India buys, what it sells, and money from abroad filling close to half the gap."""
    tm, th = T("week_one", "money"), T("week_one", "half")
    b0, base = 210, 960
    a_, s_ = 700 * ease_out(span(t, T("week_one", "buys") - 0.4, T("week_one", "buys") + 0.4)) + 1, 330 * ease_out(span(t, T("week_one", "than") - 0.2, T("week_one", "sells") + 0.1)) + 1
    tm0 = T("week_one", "sells") + 0.1
    dx, dy, _ = jit("gp", t, 1.2)
    cutout(c, lambda k: (k.drawRect(skia.Rect(420 + dx, base - a_ + dy, 760 + dx, base + dy), paint("#C0392B")), halftone(k, skia.Path().addRect(skia.Rect(420 + dx, base - a_ + dy, 760 + dx, base + dy)), "#000000", 0.18)), border=6)
    cutout(c, lambda k: (k.drawRect(skia.Rect(960 + dx, base - s_ + dy, 1300 + dx, base + dy), paint("#2E8B57")), halftone(k, skia.Path().addRect(skia.Rect(960 + dx, base - s_ + dy, 1300 + dx, base + dy)), "#000000", 0.18)), border=6)
    headline(c, "INDIA BUYS", 590, 180, 52, span(t, T("week_one", "buys") - 0.2, T("week_one", "buys") + 0.3), seed=27); headline(c, "INDIA SELLS", 1130, 800, 48, span(t, T("week_one", "than") - 0.1, T("week_one", "sells") + 0.1), seed=28, rot=2)
    y0, y1 = base - s_, base - a_
    for i in range(12 if t > tm0 else 0):
        c.drawLine(960 + i * 30, y1, 976 + i * 30, y1, paint("#F4EFE3", stroke=8))
    f = 0.45 * ease(span(t, tm, th + 0.3))
    n = 6
    for i in range(n):
        q = span(t, tm + i * (th - tm) / n, tm + (i + 1.4) * (th - tm) / n)
        if q > 0:
            y = y0 - (i + 0.5) * (y0 - y1) * 0.45 / n
            cutout(c, lambda k: note(k, 1130 + (1 - ease_out(q)) * 700, y, 330, 30, s=""), border=3, shadow=(2, 4))
    if t > th - 0.2:
        headline(c, "CLOSE TO HALF THE GAP", 1620, 470, 40, span(t, th - 0.1, th + 0.4), seed=29, rot=-3)
        headline(c, "money from Indians abroad", 1620, 560, 30, span(t, th, th + 0.5), seed=6, rot=1)
    src("RBI · not to scale", t0 + 0.4, x=250, y=1036)(c, t, t0)


def twofive(c, t, t0):
    tt, tg = T("week_one", "two"), T("week_one", "gulf", 2)
    headline(c, "MONEY SENT HOME TO INDIA", W / 2, 180, 62, span(t, t0, t0 + 0.5), seed=30)
    for i in range(5):
        q = back_out(span(t, t0 + 0.1 + i * 0.09, t0 + 0.4 + i * 0.09))
        if q > 0:
            up = 70 * ease(span(t, tt - 0.1, tt + 0.3)) if i < 2 else 0
            env(c, 330 + i * 315, 620 - up + (1 - q) * 600, 285, t, f"tf{i}", "GULF" if i < 2 else None, span(t, tg - 0.15 + i * 0.12, tg + 0.1 + i * 0.12), col="#F0C67A" if (i < 2 and up > 10) else "#E9D9B0")
    headline(c, "ALMOST 2 OUT OF EVERY 5 RUPEES", W / 2, 905, 60, span(t, tt - 0.1, T("week_one", "five") + 0.3), seed=4, ink=RED_INK)
    src("RBI survey, 2023-24", t0 + 0.4, x=300, y=1040)(c, t, t0)


def rupee(c, t, t0):
    """A see-saw: the dollar gets heavy, the rupee floats up light."""
    tw_, to = T("week_one", "weaker"), T("week_one", "costs")
    a = 13 * ease(span(t, tw_ - 0.5, tw_ + 0.4))
    c.save(); c.translate(960, 700); c.rotate(a)
    cutout(c, lambda k: k.drawRRect(rr(-620, -18, 620, 18, 10), paint("#6B3F1D")), border=5)
    c.restore()
    cutout(c, lambda k: k.drawPath(path(("M", 960, 712), ("L", 1080, 960), ("L", 840, 960), ("Z",)), paint("#A9442E")), border=6)
    def coin(ang, r, s, col, x):
        yy = 700 + math.sin(math.radians(a)) * x; xx = 960 + math.cos(math.radians(a)) * x
        cutout(c, lambda k: (k.drawCircle(xx, yy - r - 22, r, paint(col)), k.drawCircle(xx, yy - r - 22, r * 0.84, paint("#000000", 0.2, stroke=8))), border=7)
        type_text(c, s, xx, yy - r - 22, r * 1.1, 1.0, color="#FFFFFF")
    g = ease(span(t, tw_ - 0.5, tw_ + 0.4))
    coin(a, 165 - 40 * g, "₹", "#E07A1F", -500); coin(a, 150 + 45 * g, "$", "#2E8B57", 500)
    headline(c, "WEAKER RUPEE", 430, 190, 66, span(t, tw_ - 0.2, tw_ + 0.3), seed=32)
    headline(c, "OIL COSTS MORE", 1440, 190, 66, span(t, to - 0.2, to + 0.3), seed=33, rot=2, ink=RED_INK)


# ---------------------------------------------------------------- America or the Gulf
def usa(c, x, y, t):
    ring = [p for p in OUT["USA"][0]] if min(p[0] for p in OUT["USA"][0]) > -130 else max((r for r in OUT["USA"] if min(p[0] for p in r) > -130), key=len)
    p = skia.Path()
    for i, (lo, la) in enumerate(ring):
        (p.moveTo if i == 0 else p.lineTo)(x + (lo + 96) * 19, y - (la - 38) * 24)
    p.close()
    dx, dy, _ = jit("usa", t, 1.2); c.save(); c.translate(dx, dy)
    cutout(c, lambda k: (k.drawPath(p, paint("#3D5A80")), halftone(k, p, "#000000", 0.2)), border=7, shadow=(6, 10)); c.restore()


def s_america(c, t, t0):
    collage_bg(c, t)
    usa(c, 700, 590, t)
    ta = T("week_two", "america")
    headline(c, "INDIANS ABROAD?", 760, 150, 70, span(t, t0, t0 + 0.5), seed=34)
    type_text(c, "AMERICA", 690, 590, 170, span(t, ta - 0.2, ta + 0.3), color="#FFFFFF")
    kr("thinking", x=1610, y=1010, s=1.05)(c, t, t0)


def s_onefour(c, t, t0):
    collage_bg(c, t)
    tm = T("week_two", "four"); to = T("week_two", "one", 2) if False else T("week_two", "citizen")
    cutout(c, lambda k: k.drawRect(skia.Rect(120, 230, 640, 1010), paint("#3D5A80")), border=8); cutout(c, lambda k: k.drawRect(skia.Rect(740, 230, 1800, 1010), paint("#C98B3C")), border=8)
    headline(c, "AMERICA", 380, 200, 64, 1.0, seed=35); headline(c, "THE GULF", 1270, 200, 64, span(t, T("week_two", "more") - 0.2, T("week_two", "more") + 0.2), seed=36, rot=2)
    if t > to - 0.3:
        person(c, 380, 880, 1.45, t, key="us1", i=2)
    if t > tm - 0.1:
        type_text(c, "+", 1725, 640, 170, 1.0, color="#FFFFFF")
    for i in range(4):
        w_ = T("week_two", "more") + i * 0.16
        q = back_out(span(t, w_, w_ + 0.3))
        if q > 0:
            x = 865 + i * 212
            c.save()
            c.translate(0, (1 - q) * 500); person(c, x, 880, 1.45, t, key=f"gf{i}", i=i, female=i % 2 == 1); c.restore()
    type_text(c, "1", 380, 950, 84, 1.0, color="#FFFFFF"); type_text(c, "MORE THAN 4", 1270, 950, 84, span(t, tm - 0.1, tm + 0.3), color="#FFFFFF")
    src("Indian citizens, MEA Jan 2026", t0 + 0.4, x=960, y=70)(c, t, t0)


# ---------------------------------------------------------------- the job hunt
def jobs(c, t, t0):
    """The queue India already has, then the second one that joins it."""
    te, tw = T("month_one", "eighty"), T("month_one", "without")
    dx, dy, _ = jit("jb", t, 1.5)
    index_card(c, 520 + dx, 300 + dy, 780, 330, rot=-2.5, seed=37)
    type_text(c, f"{int(80 * ease_out(span(t, te - 0.5, te + 0.3)))} LAKH", 520 + dx, 262 + dy, 140, 1.0, color=RED_INK); type_text(c, "new jobs needed, every year", 520 + dx, 380 + dy, 42, 1.0)
    for i in range(16):
        q = ease_out(span(t, t0 + i * 0.05, t0 + 0.4 + i * 0.05))
        person(c, 60 + i * 118 + (1 - q) * 900, 1030, 0.78, t, key=f"q1{i}", i=i, female=i % 3 == 1)
    if t > tw - 0.4:
        for i in range(12):
            q = ease_out(span(t, tw - 0.4 + i * 0.05, tw + 0.1 + i * 0.05))
            traveller(c, 1010 + i * 80 + (1 - q) * 1000, 710, 0.56, t, 20 + i, cloth="#E07A1F")
        headline(c, "+ EVERYONE FROM THE GULF", 1400, 400, 48, span(t, tw - 0.2, tw + 0.4), seed=38, rot=2)
    src("Economic Survey 2023-24, non-farm jobs", t0 + 0.4, x=1470, y=90)(c, t, t0)


def s_twoelec(c, t, t0):
    """Two electricians, one door, one job."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("#D9C39A")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, 900)), "#8A6A3A", 0.14, step=26)
    c.drawRect(skia.Rect(0, 900, W, H), paint("#8C8478"))
    cutout(c, lambda k: (k.drawRect(skia.Rect(770, 180, 1150, 905), paint("#2F5759")), k.drawRect(skia.Rect(800, 212, 1120, 905), paint("#3F7376")), k.drawCircle(1080, 580, 17, paint("#D4A017"))), border=7)
    dx, dy, _ = jit("jn", t, 1.4)
    index_card(c, 960 + dx, 370 + dy, 280, 170, rot=-3, seed=39); type_text(c, "WANTED:", 960 + dx, 335 + dy, 40, 1.0); type_text(c, "1 ELECTRICIAN", 960 + dx, 395 + dy, 32, 1.0, color=RED_INK)
    ts, ty = T("month_one", "street"), T("month_one", "yes")
    q1 = ease_out(span(t, t0 - 0.2, t0 + 0.6)); q2 = ease_out(span(t, T("month_one", "electrician", 2) - 0.4, T("month_one", "electrician", 2) + 0.3))
    dad(c, 420 - (1 - q1) * 700, 1040, 0.95, t, key="e1", arms=("down", "ask" if t > ty - 0.4 else "down"), look=(0.8, 0), mouth="shout" if ty - 0.3 < t < ty + 1.1 else "shut", **SON)
    cutout(c, lambda k: suitcase(k, 200 - (1 - q1) * 700, 1020, 1.9, "#8E2A20"), border=5)
    dad(c, 1500 + (1 - q2) * 700, 1040, 0.95, t, key="e2", arms=("down", "down"), look=(-0.8, 0.1), apron=False, shirt="#C98B3C", check=False, trousers="#4B4F63")
    def kit(k, x):
        k.drawRRect(rr(x - 80, 930, x + 80, 1020, 10), paint("#C0392B")); k.drawArc(skia.Rect(x - 40, 890, x + 40, 965), 180, 180, False, paint("#2A2A33", stroke=11)); k.drawPath(path(("M", x + 8, 942), ("L", x - 18, 980), ("L", x, 980), ("L", x - 8, 1010), ("L", x + 20, 968), ("L", x + 2, 968), ("Z",)), paint("#FFD54A"))
    cutout(c, lambda k: kit(k, 1720 + (1 - q2) * 700), border=5)
    tag_(c, "BACK FROM QATAR", 400, 88, 46, span(t, T("month_one", "qatar") - 0.2, T("month_one", "qatar") + 0.3)); tag_(c, "FROM YOUR STREET", 1520, 88, 46, span(t, ts - 0.4, ts + 0.1), rot=3)
    bubble(c, "I'LL DO IT|FOR LESS.", 650, 640, 54, span(t, ty - 0.35, ty - 0.1), tail=(-140, -190))


def tag_(c, s, x, y, size, p, rot=-3):
    if p > 0:
        torn_strip(c, x, y, text_w(s, type_font(s, size)) + 60, size * 1.9, seed=len(s), color=PAPER, rot=rot); type_text(c, s, x, y, size, p, color=RED_INK)


# ---------------------------------------------------------------- the real world
def s_1990(c, t, t0):
    """Kuwait, by road to Amman, then home by air."""
    M90.draw(c, t, gulf=True)
    k_, a_ = M90.xy(47.8, 29.4), M90.xy(35.9, 31.95); b_ = M90.xy(72.9, 19.1)
    ti, tg = T("the_real_world", "kuwait"), T("the_real_world", "get")
    if t > ti - 0.3:
        pin(c, *k_)
    tag_(c, "KUWAIT", k_[0] + 120, k_[1] - 62, 40, span(t, ti - 0.3, ti + 0.1))
    red_string(c, [k_, ((k_[0] + a_[0]) / 2, k_[1] - 22), a_], span(t, ti - 0.1, ti + 1.0)); tag_(c, "IRAQ", *M90.xy(43.4, 33.9), 40, span(t, T("the_real_world", "iraq") - 0.2, T("the_real_world", "iraq") + 0.1))
    if t > ti + 0.9:
        pin(c, *a_); tag_(c, "AMMAN", a_[0] + 30, a_[1] - 75, 40, 1.0); u = ease(span(t, ti + 1.0, tg + 0.1))
        for i in range(5):
            v = clamp(u * 1.3 - i * 0.09)
            x = a_[0] + (b_[0] - a_[0]) * v; y = a_[1] + (b_[1] - a_[1]) * v - 150 * math.sin(math.pi * v)
            if v > 0:
                cutout(c, lambda k: airliner(k, x, y, 0.75, 20 + 16 * v), border=3, shadow=(5, 9))
    if t < T("the_real_world", "nineteen") - 0.15:
        headline(c, "PARTS OF THIS HAVE HAPPENED", 800, 850, 54, span(t, T("the_real_world", "parts") - 0.1, T("the_real_world", "happened")), seed=5)
        return
    dx, dy, _ = jit("yr", t, 1.5)
    index_card(c, 800 + dx, 800 + dy, 620, 300, rot=-3, seed=41); type_text(c, "1990", 800 + dx, 760 + dy, 150, span(t, T("the_real_world", "nineteen") - 0.1, T("the_real_world", "ninety") + 0.3), color=RED_INK)
    type_text(c, "more than 1 lakh Indians", 800 + dx, 880 + dy, 42, span(t, T("the_real_world", "lakh") - 0.4, T("the_real_world", "lakh") + 0.4))


def cycle(k, x, y, s, col):
    for sx in (-78, 78):
        k.drawCircle(x + sx * s, y - 52 * s, 50 * s, paint("#2A2A33", stroke=9 * s)); k.drawCircle(x + sx * s, y - 52 * s, 7 * s, paint("#8D959D"))
        for j in range(4):
            a = j * math.pi / 4; k.drawLine(x + sx * s - 46 * s * math.cos(a), y - 52 * s - 46 * s * math.sin(a), x + sx * s + 46 * s * math.cos(a), y - 52 * s + 46 * s * math.sin(a), paint("#8D959D", stroke=2.5 * s))
    P = lambda a, b: (x + a * s, y - b * s)
    for a, b in ((P(-78, 52), P(-30, 128)), (P(-30, 128), P(48, 128)), (P(48, 128), P(0, 52)), (P(0, 52), P(-30, 128)), (P(0, 52), P(-78, 52)), (P(48, 142), P(78, 52)), (P(-30, 128), P(-36, 152)), (P(48, 142), P(40, 166))):
        k.drawLine(*a, *b, paint(col, stroke=10 * s))
    k.drawRRect(rr(x - 62 * s, y - 162 * s, x - 14 * s, y - 150 * s, 6 * s), paint("#2A2A33")); k.drawLine(*P(40, 166), *P(70, 172), paint("#2A2A33", stroke=9 * s))


def s_boy(c, t, t0):
    """What he left, and the one thing he carried."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("#D8B98A")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, 800)), "#8A5A2B", 0.18, step=26)
    c.drawRect(skia.Rect(0, 800, W, H), paint("#B98F56"))
    cutout(c, lambda k: (k.drawRect(skia.Rect(90, 250, 1010, 815), paint("#F1E6CF")), k.drawRect(skia.Rect(70, 225, 1030, 262), paint("#B9A77E")), k.drawRect(skia.Rect(480, 480, 640, 815), paint("#6B3F1D")), k.drawRect(skia.Rect(180, 390, 380, 540), paint("#7CA6B0")), k.drawRect(skia.Rect(730, 390, 930, 540), paint("#7CA6B0"))), border=7)
    tb, tc = T("the_real_world", "bicycles"), T("the_real_world", "video")
    for i, (x, col_) in enumerate(((230, "#C0392B"), (520, "#2E8B57"), (810, "#3D5A80"))):
        w_ = T("the_real_world", "three") - 0.2 + i * 0.16; q = back_out(span(t, w_, w_ + 0.3))
        if q > 0:
            c.save(); c.translate(0, (1 - q) * 300); dx, dy, _ = jit(f"cy{i}", t, 1.0); cutout(c, lambda k: cycle(k, x + dx, 930 + dy, 1.12, col_), border=5, shadow=(4, 7)); c.restore()
    x = 1330 + 60 * ease(span(t, T("the_real_world", "school"), tc))
    c.save(); c.translate(x, 1010); c.scale(1.75, 1.75)
    dx, dy, _ = jit("by", t, 0.8)
    cutout(c, lambda k: figure(k, dx, dy, 1.0, i=1, cloth="#F4EFE3", sad=True), border=5, shadow=(4, 6)); c.restore()
    if t > T("the_real_world", "carried") - 0.4:
        q = back_out(span(t, T("the_real_world", "carried") - 0.3, tc)); 
        def vcr(k):
            k.drawRRect(rr(x - 170, 640, x + 170, 762, 12), paint("#2A2A33")); k.drawRRect(rr(x - 145, 668, x + 25, 712, 6), paint("#555B66")); k.drawRect(skia.Rect(x + 52, 668, x + 146, 706), paint("#7CE0A0", 0.85))
            for j in range(4):
                k.drawCircle(x + 60 + j * 26, 734, 8, paint("#8D959D"))
        c.save(); c.translate(0, (1 - q) * 260); cutout(c, vcr, border=6)
        for sg in (-1, 1):
            hand(c, x + sg * 172, 706, 28, 90 * sg + 90, SKIN[1], SKD, grip=True)
        c.restore(); type_text(c, "12:00", x + 99, 688, 30, 1.0)
        headline(c, "ALL HE CARRIED", x, 170, 64, span(t, tc - 0.3, tc + 0.3), seed=42, rot=2)
    headline(c, "LEFT BEHIND", 550, 130, 64, span(t, T("the_real_world", "left") - 0.1, T("the_real_world", "behind") + 0.2), seed=43)


def covid(c, t, t0):
    """Fifteen people for fifteen lakh; more than ten of them have lost their jobs."""
    tt = T("the_real_world", "ten")
    ta = T("the_real_world", "fifteen")
    for i in range(15):
        if t < ta - 0.6 + i * 0.07:
            continue
        x, y = 260 + (i % 8) * 200 + (100 if i > 7 else 0), 570 if i < 8 else 965
        person(c, x, y, 0.95, t, key=f"cv{i}", i=i, female=i % 3 == 1, mono="#6F675C" if (i < 11 and t > tt + i * 0.05) else None)
        if i < 11 and t > tt + i * 0.05:
            tag_(c, "NO JOB", x, y - 175, 32, 1.0, rot=-8)
    if t < tt - 0.3:
        headline(c, "COVID: 15 LAKH CAME BACK TO KERALA", W / 2, 110, 56, span(t, T("the_real_world", "covid") - 0.2, T("the_real_world", "lakh", 2) + 0.2), seed=44)
    else:
        headline(c, "10 LAKH+ LOST THEIR JOBS", W / 2, 110, 64, span(t, tt - 0.3, tt + 0.5), seed=45, ink=RED_INK)
    src("Norka data, May 2020 to July 2021", t0 + 0.3, y=1036)(c, t, t0)


def stayed(c, t, t0):
    """A few leave. Most of the crowd doesn't move."""
    ts = T("the_real_world", "stayed")
    for r_, (y, s, n) in enumerate([(640, 0.62, 13), (810, 0.8, 11), (1020, 1.0, 9)]):
        for i in range(n):
            x = 80 + (i + 0.5 * (r_ % 2)) * (W - 60) / n; go = (i * 3 + r_ * 5) % 11 == 2
            u = ease(span(t, t0 + 0.2, ts - 0.4)) if go else 0
            if u < 1:
                c.save(); c.translate(u * 900, -u * 900)
                hat = not go
                person(c, x, y, s, t, key=f"st{r_}{i}", i=i + r_, cloth=["#56687F", "#5E7573", "#7F776A"][i % 3], female=(i + r_) % 5 == 3, sad="flat"); c.restore()
    headline(c, "MOST STAYED", W / 2, 230, 110, span(t, ts - 0.15, ts + 0.25), seed=45)
    src("DW, Semafor, East Asia Forum, 2026", t0 + 0.6, x=960, y=62)(c, t, t0)


def reasons(c, t, t0):
    """One man, and the strings that hold him there."""
    dad(c, 960, 1060, 1.12, t, key="wk", arms=("down", "down"), look=(0, 0.3), apron=False, shirt="#3D5A80", check=False, grey=False, trousers="#4B4F63")
    cutout(c, lambda k: (k.drawPath(path(("M", 845, 140), ("C", 850, 40, 1070, 40, 1075, 140), ("Z",)), paint("#FFC93C")), k.drawRRect(rr(822, 132, 1098, 158, 10), paint("#E5A91F"))), border=4)
    R = "the_real_world"
    for (s1, s2, when, x, y, rot) in (("COULDN'T", "GET OUT", T(R, "couldnt"), 380, 300, -4), ("LOANS", "TO PAY", T(R, "loans"), 1540, 330, 4), ("FAMILY NEEDS", "THE MONEY", T(R, "family"), 420, 800, 3)):
        q = back_out(span(t, when - 0.2, when + 0.15))
        if q > 0:
            red_string(c, [(960, 560), ((960 + x) / 2, (560 + y) / 2 + 40), (x, y - 100)], span(t, when - 0.1, when + 0.4))
            dx, dy, _ = jit(s1, t, 1.5); c.save(); c.translate(x + dx, y + dy); c.scale(q, q)
            index_card(c, 0, 0, 470, 260, rot=rot, seed=len(s1)); type_text(c, s1, 0, -32, 52, 1.0, color=RED_INK); type_text(c, s2, 0, 46, 52, 1.0, color=RED_INK); pin(c, 0, -104); c.restore()


def tease_bg(c, t):
    collage_bg(c, t)
    def pump(k):
        k.drawRRect(rr(790, 370, 1130, 1010, 26), paint("#C0392B")); k.drawRRect(rr(835, 420, 1085, 600, 12), paint("#F4EFE3")); k.drawRect(skia.Rect(760, 1000, 1160, 1040), paint("#2A2A33"))
        k.drawPath(path(("M", 1130, 520), ("C", 1270, 540, 1250, 850, 1205, 890), ("C", 1175, 920, 1165, 870, 1167, 790)), paint("#2A2A33", stroke=20))
    cutout(c, pump, border=8); type_text(c, f"₹{int(200 * ease_out(span(t, T('back_home', 'petrol') - 0.2, T('back_home', 'hundred') + 0.4)))}", 960, 510, 100, 1.0, color=RED_INK); type_text(c, "PETROL", 960, 720, 66, 1.0, color="#FFFFFF")


def bill(c, t, t0):
    """On the blank phone screen: the loan instalment is due."""
    p = span(t, t0 + 0.1, t0 + 0.4)
    type_text(c, "LOAN", 1003, 470, 84, p, color=INK); type_text(c, "EMI DUE", 1003, 590, 60, p, color=RED_INK)


# ---------------------------------------------------------------- scenes that replaced foreign-looking stock clips
def s_ticket(c, t, t0):
    """The return half of the ticket, cancelled."""
    collage_bg(c, t); dx, dy, _ = jit("tk", t, 1.4)
    c.save(); c.translate(960 + dx, 560 + dy); c.rotate(-4)
    cutout(c, lambda k: (k.drawRRect(rr(-640, -230, 640, 230, 26), paint("#FBF8F0")), k.drawRect(skia.Rect(-640, -230, 640, -130), paint("#3D6EA5")), k.drawLine(300, -120, 300, 225, paint("#8C8478", stroke=5))), border=9, shadow=(9, 14))
    type_text(c, "RETURN TICKET", -170, -180, 58, 1.0, color="#FFFFFF"); type_text(c, "KOCHI", -420, 0, 92, 1.0); type_text(c, "DUBAI", 90, 0, 92, 1.0); type_text(c, "SEAT 14A", 470, 0, 46, 1.0); type_text(c, "PASSENGER: EVERYONE", -170, 130, 46, 1.0)
    c.save(); c.translate(-165, 0); airliner(c, 0, 0, 0.8, 0); c.restore(); c.restore()
    p = back_out(span(t, T("hook", "not") - 0.15, T("hook", "not") + 0.15))
    if p > 0:
        c.save(); c.translate(960, 730); c.scale(1.75 * p, 1.75 * p); stamp(c, 0, 0, "CANCELLED", 1.0, color="coral", rot=-11); c.restore()
    whatif(c, t)


def pump(t0_, t1_, x=960, y=1010, s=1.0, text="PRICE", u0=0.0, u1=1.0):
    """A paper petrol pump whose needle climbs between t0_ and t1_ (no invented number on it)."""
    def f(c, t, t0):
        dx, dy, _ = jit("pp", t, 1.2); u = u0 + (u1 - u0) * ease(span(t, t0_, t1_))
        c.save(); c.translate(x + dx, y + dy); c.scale(s, s)
        def d(k):
            k.drawPath(path(("M", 190, -560), ("C", 340, -540, 320, -200, 270, -150), ("C", 235, -120, 222, -180, 226, -270)), paint("#2A2A33", stroke=22))
            k.drawRRect(rr(-200, -760, 200, 0, 28), paint("#C0392B")); k.drawRRect(rr(-160, -715, 160, -440, 16), paint("#F4EFE3")); k.drawRect(skia.Rect(-235, -14, 235, 26), paint("#2A2A33"))
        cutout(c, d, border=9, shadow=(9, 14))
        c.drawArc(skia.Rect(-125, -665, 125, -415), 200, 140, False, paint("#8C8478", stroke=16)); c.drawArc(skia.Rect(-125, -665, 125, -415), 285, 55, False, paint(RED_INK, stroke=16))
        an = math.radians(205 + 125 * u); c.drawLine(0, -540, 98 * math.cos(an), -540 + 98 * math.sin(an), paint("#2A2A33", stroke=11)); c.drawCircle(0, -540, 13, paint("#2A2A33"))
        type_text(c, text, 0, -475, 40, 1.0, color=RED_INK); type_text(c, "PETROL", 0, -300, 72, 1.0, color="#FFFFFF")
        c.restore()
    return f


def s_crowdwork(c, t, t0):
    """Everyone who came home, a CV in every hand, one office door."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("#D9C39A")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, 860)), "#8A6A3A", 0.14, step=26); c.drawRect(skia.Rect(0, 860, W, H), paint("#8C8478"))
    cutout(c, lambda k: (k.drawRect(skia.Rect(1500, 250, 1840, 865), paint("#2F5759")), k.drawRect(skia.Rect(1528, 280, 1812, 865), paint("#3F7376"))), border=7)
    index_card(c, 1670, 200, 380, 130, rot=2, seed=5); type_text(c, "JOBS OFFICE", 1670, 204, 48, 1.0, color=RED_INK)
    for r_, (y, s, n) in enumerate([(870, 0.78, 11), (1050, 1.05, 9)]):
        for i in range(n):
            q = ease_out(span(t, t0 + i * 0.07, t0 + 0.6 + i * 0.07)); x = 90 + i * (1400 if r_ == 0 else 1500) / n - (1 - q) * 1500
            person(c, x, y, s, t, key=f"cw{r_}{i}", i=i + r_, female=i % 3 == 1)
            cutout(c, lambda k: (k.drawRect(skia.Rect(x + 30 * s, y - 215 * s, x + 108 * s, y - 112 * s), paint("#FDFCF7")), k.drawRect(skia.Rect(x + 40 * s, y - 200 * s, x + 98 * s, y - 184 * s), paint(RED_INK))), border=3, shadow=(2, 4))
    headline(c, "EVERYONE NEEDS WORK", 760, 170, 72, span(t, T("month_one", "everyone") - 0.1, T("month_one", "work")), seed=11)


def s_war(c, t, t0):
    """2026, on a plain map. No drama, a date and a source."""
    M90.draw(c, t, gulf=True)
    c.drawRect(skia.Rect(0, 0, W, H), paint("#2A2A33", 0.3 * ease(span(t, T("the_real_world", "war") - 0.2, T("the_real_world", "war") + 0.4))))
    x, y = M90.xy(51.5, 25.2); marker_circle(c, x, y, 330, 235, span(t, T("the_real_world", "reached") - 0.1, T("the_real_world", "gulf") + 0.4), width=14)
    dx, dy, _ = jit("w26", t, 1.4)
    index_card(c, 830 + dx, 830 + dy, 760, 320, rot=-3, seed=44); type_text(c, "2026", 830 + dx, 785 + dy, 150, span(t, T("the_real_world", "twenty") - 0.1, T("the_real_world", "twentysix") + 0.2), color=RED_INK)
    type_text(c, "war in the Gulf, not over yet", 830 + dx, 910 + dy, 40, span(t, T("the_real_world", "war") - 0.1, T("the_real_world", "over")))
    src("As of 30 Dec 2026 · Gulf News", T("the_real_world", "still"), x=1560, y=1036)(c, t, t0)


def s_rush(c, t, t0):
    tarmac(c, t, y=560)
    for r_, (y, s, n, v) in enumerate([(700, 0.72, 11, 330), (870, 0.95, 9, 400), (1060, 1.22, 7, 480)]):
        for i in range(n):
            x = ((i * (W + 300) / n + (t - t0) * v + r_ * 60) % (W + 300)) - 150
            traveller(c, x, y - 22 * abs(math.sin(t * 9 + i)), s, t, r_ * 13 + i, sad=True)
    headline(c, "EVERYONE WOULD RUSH HOME. RIGHT?", W / 2, 130, 62, span(t, T("the_real_world", "everyone") - 0.1, T("the_real_world", "home") + 0.1), seed=9)


def s_didfly(c, t, t0):
    WIDE.draw(c, t); c.drawRect(skia.Rect(0, 0, W, H), paint("#2A2A33", 0.25)); stream(c, WIDE, t, t0 - 4, n=6, s=0.7, dur=6.5)
    headline(c, "LAKHS DID FLY TO INDIA", 800, 850, 60, span(t, T("the_real_world", "lakhs") - 0.1, T("the_real_world", "fly") + 0.2), seed=13)
    src("Passengers, Feb to Apr 2026 · MEA", t0 + 0.5, x=420, y=1036)(c, t, t0)


def s_vacancy(c, t, t0):
    """Him, his CV, and a row of doors."""
    c.drawRect(skia.Rect(0, 0, W, H), paint("#C9D6B8")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, W, 880)), "#5E6B4C", 0.14, step=26); c.drawRect(skia.Rect(0, 880, W, H), paint("#A97F4F"))
    for i in range(4):
        x = 300 + i * 440
        cutout(c, lambda k: (k.drawRect(skia.Rect(x - 140, 300, x + 140, 885), paint("#2F5759")), k.drawRect(skia.Rect(x - 115, 326, x + 115, 885), paint("#3F7376")), k.drawCircle(x + 88, 620, 13, paint("#D4A017"))), border=5)
        q = back_out(span(t, t0 + 0.25 + i * 0.55, t0 + 0.5 + i * 0.55)) if i < 3 else 1
        if q > 0:
            c.save(); c.translate(x, 450); c.scale(q, q); index_card(c, 0, 0, 230, 140, rot=[-3, 2, -2, 3][i], seed=60 + i)
            type_text(c, "NO" if i < 3 else "?", 0, -26 if i < 3 else 0, 44 if i < 3 else 96, 1.0, color=RED_INK); type_text(c, "VACANCY", 0, 28, 40, 1.0, color=RED_INK) if i < 3 else None; c.restore()
    u = span(t, t0, T("the_real_world", "here") + 0.5); x = 180 + 1250 * u
    dad(c, x, 1070, 0.86, t, key="son3", arms=("down", "down"), look=(0.8, -0.2), **SON); dx, dy, _ = jit("fl3", t, 1.5)
    cutout(c, lambda k: (k.drawRect(skia.Rect(x + 76 + dx, 770 + dy, x + 210 + dx, 940 + dy), paint("#D4A017")), k.drawRect(skia.Rect(x + 90 + dx, 784 + dy, x + 196 + dx, 824 + dy), paint("#F4EFE3"))), border=4); type_text(c, "CV", x + 143 + dx, 805 + dy, 32, 1.0)
    headline(c, "WOULD THEY FIND WORK HERE?", W / 2, 140, 64, span(t, T("the_real_world", "would", 2) - 0.1, T("the_real_world", "work")), seed=14)


def s_savings(c, t, t0):
    """The stack in the steel box gets shorter and shorter."""
    kitchen(c, t); q = ease(span(t, T("month_one", "savings") - 0.4, T("month_one", "down") + 0.1)); n = int(round(16 - 13 * q))
    cutout(c, lambda k: k.drawRect(skia.Rect(200, 820, 1720, 1120), paint("#9A6233")), border=6)
    for i in range(n):
        cutout(c, lambda k: note(k, 960 + 7 * math.sin(i * 2.1), 800 - i * 25, 460, 60, s=""), border=3, shadow=(2, 4))
    cutout(c, lambda k: (k.drawRRect(rr(660, 760, 1260, 960, 18), paint("#B9BEC4")), k.drawRRect(rr(690, 785, 1230, 930, 12), paint("#9BA3AB", stroke=6))), border=6)
    type_text(c, "SAVINGS", 960, 860, 84, 1.0, color=INK)


def s_tease(c, t, t0):
    tease_bg(c, t); headline(c, "NEXT: WHAT IF PETROL COST ₹200?", W / 2, 200, 74, span(t, T("back_home", "what", 2) - 0.2, T("back_home", "litre")), seed=16)


def lift(a=0.3):
    """Brighten a dark clip."""
    def f(c, t, t0):
        p = paint("#C8C8C8", a); p.setBlendMode(skia.BlendMode.kColorDodge); c.drawRect(skia.Rect(0, 0, W, H), p)
    return f


def chap(value, name, clip_name, start=0.0, **kw):
    """Chapter card over the chapter's own footage (no blank frame between chapters)."""
    base = clip(clip_name, start=start, **kw)
    def f(c, t, t0):
        base(c, t, t0); c.drawRect(skia.Rect(0, 0, W, H), paint("#000000", 0.35))
        q = back_out(span(t, t0, t0 + 0.35)); dx, dy, _ = jit("ch" + value, t, 1.4)
        c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.scale(q, q); index_card(c, 0, 0, 940, 430, rot=-2, seed=9)
        c.rotate(-2); type_text(c, value, 0, -30, 150, span(t, t0 + 0.15, t0 + 0.6), color=RED_INK); type_text(c, name, 0, 118, 54, span(t, t0 + 0.4, t0 + 0.85)); c.restore()
    f.__name__, f.kind, f.clip, f.card = "card", "broll", clip_name, True
    return f
