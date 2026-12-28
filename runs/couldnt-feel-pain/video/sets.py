"""Sets, the 'you' character and moving props for this video (collage, smooth motion)."""
import functools
from people import *  # noqa: F401,F403
from krwi.stickers import st

SHIRT, SHIRT_D = "#2F7F79", "#1F5C58"
GOLD, ACHE = "#E8A92E", "#3F86C6"


def cached(fn):
    """A still background: drawn once per process, then a single image."""
    @functools.lru_cache(maxsize=4)
    def img():
        s = skia.Surface(W, H); fn(s.getCanvas()); return s.makeImageSnapshot()

    def draw(c):
        c.drawImage(img(), 0, 0)
    return draw


def rect(x0, y0, x1, y1):
    return skia.Rect(x0, y0, x1, y1)


def ht(k, r, color="#000000", a=0.12, step=20):
    halftone(k, skia.Path().addRect(r), color, a, step=step)


# ---------------------------------------------------------------- motion
def settle(t, when, d=0.55):
    """0 -> 1 with one soft overshoot."""
    u = span(t, when, when + d)
    return 0 if u <= 0 else 1 - math.cos(u * math.pi * 2.2) * (1 - u) ** 2.2


def fall(t, when, h=900, d=0.75):
    """y offset for something dropped into place: falls, two small bounces."""
    u = span(t, when, when + d)
    if u <= 0:
        return None
    for a, b, k in ((0, .5, 1.0), (.5, .82, .10), (.82, 1.0, .025)):
        if u <= b:
            v = (u - a) / (b - a)
            return -h * (1 - v * v) if a == 0 else -h * k * 4 * v * (1 - v)
    return 0.0


def bez(p, u):
    (a, b, c_, d) = p; v = 1 - u
    return tuple(v ** 3 * a[i] + 3 * v * v * u * b[i] + 3 * v * u * u * c_[i] + u ** 3 * d[i] for i in (0, 1))


def bpath(p):
    q = skia.Path(); q.moveTo(*p[0]); q.cubicTo(*p[1], *p[2], *p[3]); return q


# ---------------------------------------------------------------- smoke, flames, heat
def puffs(c, x, y, t, n=6, rise=520, r=46, a=0.9, drift=40, speed=0.28, color="#E8E3D6", shade="#8F887A", seed=0):
    """Paper smoke: scalloped cut-out clouds that rise, turn and fade."""
    for i in range(n):
        ph = (t * speed + i / n) % 1.0
        px = x + math.sin(ph * 4.2 + i * 1.9 + seed) * drift * (0.4 + ph) + (i % 3 - 1) * 14
        py, pr = y - rise * ph, r * (0.45 + 1.15 * ph)
        al = a * min(1, ph * 6) * (1 - ph) ** 0.8
        q = skia.Path()
        for j in range(6):
            an = j * 1.047 + ph * 1.3 + i
            q.addCircle(px + math.cos(an) * pr * 0.62, py + math.sin(an) * pr * 0.5, pr * (0.55 + 0.12 * math.sin(j * 2.1 + i)))
        q.setFillType(skia.PathFillType.kWinding)
        c.saveLayerAlpha(None, int(255 * al))
        c.save(); c.translate(4, 7); c.drawPath(q, paint("#000000", 0.16)); c.restore()
        c.drawPath(q, paint(color)); halftone(c, q, shade, 0.30, step=13)
        c.restore()


def fires(c, spots, t, h=230):
    """Flame stickers that flicker (height and lean), each on its own beat."""
    for i, (x, y, k) in enumerate(spots):
        f = 0.92 + 0.10 * math.sin(t * 9.1 + i * 2.3) + 0.06 * math.sin(t * 15.7 + i)
        st(c, "fire", x, y, h, rot=5 * math.sin(t * 6.3 + i * 1.7), k=k, ky=f, kx=1.04 - 0.08 * math.sin(t * 9.1 + i * 2.3), ay=0.98, border=6)


def gas(c, x, y, w, t):
    """The blue ring of a gas burner, seen from the side."""
    for i in range(17):
        fx = x - w / 2 + i * w / 16; hh = 30 + 9 * math.sin(t * 13 + i * 1.9)
        c.drawPath(path(("M", fx - 9, y), ("Q", fx - 8, y - hh * .6, fx, y - hh), ("Q", fx + 8, y - hh * .6, fx + 9, y), ("Z",)), paint("#4F9DDE", 0.95))
        c.drawPath(path(("M", fx - 4, y), ("Q", fx, y - hh * .5, fx + 4, y), ("Z",)), paint("#DDF1FF"))


# ---------------------------------------------------------------- the kitchen
@cached
def _kitchen(k):
    k.drawRect(rect(0, 0, W, H), paint("#7FB3A6"))
    for j in range(11):                                                   # tiles
        for i in range(21):
            x, y = i * 96 - (48 if j % 2 else 0), 250 + j * 60
            k.drawRRect(rr(x + 3, y + 3, x + 93, y + 57, 6), paint("#8FC2B4" if (i * 7 + j * 3) % 5 else "#A5D0C3"))
    k.drawRect(rect(0, 0, W, 250), paint("#E9C98F")); ht(k, rect(0, 0, W, 250), "#8A6A3A", 0.14, 22)
    k.drawRect(rect(0, 238, W, 256), paint("#5A8F84"))
    # window
    cutout(k, lambda q: (q.drawRect(rect(70, 70, 420, 520), paint("#F4EFE3")), q.drawRect(rect(92, 92, 398, 498), paint("#F6D08A")), q.drawCircle(300, 200, 52, paint("#FFF1C4")),
                         [house(q, 130 + i * 62, 498, 0.95 + 0.25 * (i % 2), lit=i % 2 == 1, col=["#D9A066", "#C98A6B", "#B9A27A"][i % 3]) for i in range(5)],
                         q.drawRect(rect(238, 92, 252, 498), paint("#F4EFE3")), q.drawRect(rect(92, 288, 398, 302), paint("#F4EFE3"))), border=5)
    # shelf with steel tins
    cutout(k, lambda q: (q.drawRect(rect(1180, 300, 1860, 326), paint("#8B5A32")), [(q.drawRRect(rr(1210 + i * 108, 300 - h_, 1290 + i * 108, 300, 8), paint(c_)), q.drawRRect(rr(1204 + i * 108, 288 - h_, 1296 + i * 108, 308 - h_, 8), paint("#E8ECEF")),
                                                                                       q.drawRect(rect(1222 + i * 108, 306 - h_, 1232 + i * 108, 292), paint("#FFFFFF", 0.4)))
                                                                                      for i, (h_, c_) in enumerate(((120, "#B9BEC4"), (90, "#C0392B"), (140, "#B9BEC4"), (100, "#D4A017"), (76, "#B9BEC4"), (118, "#2E8B57")))]), border=5)
    for i, x in enumerate((520, 590, 660)):                                # hanging ladles
        k.drawLine(x, 256, x, 400 + i * 14, paint("#8A8F98", stroke=8)); k.drawCircle(x, 420 + i * 14, 28, paint("#B9BEC4")); k.drawCircle(x - 6, 414 + i * 14, 10, paint("#FFFFFF", .5))
    k.drawLine(480, 258, 700, 258, paint("#4A4A55", stroke=8))


def kitchen(c):
    _kitchen(c)


@cached
def _counter(k):
    r = rect(-20, 800, W + 20, H + 20)
    cutout(k, lambda q: (q.drawRect(r, paint("#B0683C")), q.drawRect(rect(-20, 780, W + 20, 838), paint("#3B3A40")), ht(q, rect(0, 838, W, H), "#5A2F16", 0.25, 22),
                         [q.drawRRect(rr(40 + i * 470, 880, 470 + i * 470, 1100, 10), paint("#8F4F2C", stroke=8)) for i in range(5)]), border=6, shadow=(0, -6))
    for i in range(90):
        k.drawCircle((i * 211) % W, 790 + (i * 37) % 40, 2.4, paint("#FFFFFF", 0.35))


def counter(c):
    c.save(); c.clipRect(rect(0, 740, W, H)); _counter(c); c.restore()


def stove(c, x, t, tawa_heat=1.0, rx=380, lit=True):
    """Steel gas stove with a tawa on it, seen slightly from above. The iron goes from black to red with tawa_heat."""
    y = 800
    cutout(c, lambda k: (k.drawRRect(rr(x - 430, y - 30, x + 430, y + 92, 16), paint("#AEB4BB")), k.drawRect(rect(x - 430, y + 40, x + 430, y + 52), paint("#7E858D")),
                         [(k.drawCircle(x - 230 + i * 460, y + 72, 25, paint("#2A2A33")), k.drawLine(x - 230 + i * 460, y + 72, x - 230 + i * 460 + 14, y + 56, paint("#F4EFE3", stroke=6))) for i in range(2)],
                         ht(k, rect(x - 430, y - 30, x + 430, y + 92), "#2A2A33", 0.16, 16)), border=6)
    for sx in (-1, 1):
        c.drawLine(x + sx * 250, y - 26, x + sx * 200, y - 84, paint("#2A2A33", stroke=14))
    if lit:
        gas(c, x, y - 34, 420, t)
    ty, ry = y - 112, rx * 0.30

    def pan(k):
        k.drawPath(path(("M", x - rx, ty), ("C", x - rx, ty + ry * 1.5, x + rx, ty + ry * 1.5, x + rx, ty), ("Z",)), paint("#1E1B1A"))
        k.drawOval(rect(x - rx, ty - ry, x + rx, ty + ry), paint("#35302E"))
        k.drawRRect(rr(x + rx - 20, ty - 20, x + rx + 250, ty + 16, 16), paint("#6B3F1D"))
        k.drawCircle(x + rx + 222, ty - 2, 8, paint("#F4EFE3"))
    cutout(c, pan, border=6)
    c.drawOval(rect(x - rx + 26, ty - ry + 12, x + rx - 26, ty + ry - 14), paint("#443D3A"))
    if tawa_heat > 0:
        fl = 0.92 + 0.08 * math.sin(t * 5)
        for q_, col_, a_ in ((0.93, "#8E2A20", .75), (0.72, "#D9442A", .75), (0.48, "#F28C28", .8), (0.26, "#FFD23F", .75)):
            z = q_ * (0.55 + 0.45 * tawa_heat)
            c.drawOval(rect(x - rx * z, ty - ry * z, x + rx * z, ty + ry * z), paint(col_, a_ * tawa_heat * fl))
    halftone(c, skia.Path().addOval(rect(x - rx + 10, ty - ry + 6, x + rx - 10, ty + ry - 8)), "#120A08", 0.28, step=15)
    return x, ty, ry


# ---------------------------------------------------------------- YOU
def taper(k, a, b, wa, wb, color):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; nx, ny = -dy / d, dx / d
    p = skia.Path(); p.moveTo(a[0] + nx * wa / 2, a[1] + ny * wa / 2); p.lineTo(b[0] + nx * wb / 2, b[1] + ny * wb / 2)
    p.lineTo(b[0] - nx * wb / 2, b[1] - ny * wb / 2); p.lineTo(a[0] - nx * wa / 2, a[1] - ny * wa / 2); p.close()
    k.drawPath(p, paint(color)); k.drawCircle(*a, wa / 2, paint(color)); k.drawCircle(*b, wb / 2, paint(color))


def pipe(k, a, b, wa, wb, color, dark=None, cuff=46):
    """A trouser leg / sleeve seen from the side: straight cut end with a folded cuff at b."""
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; ux, uy = dx / d, dy / d; nx, ny = -uy, ux
    q = path(("M", a[0] + nx * wa / 2, a[1] + ny * wa / 2), ("L", b[0] + nx * wb / 2, b[1] + ny * wb / 2), ("Q", b[0] + ux * 16, b[1] + uy * 16, b[0] - nx * wb / 2, b[1] - ny * wb / 2), ("L", a[0] - nx * wa / 2, a[1] - ny * wa / 2), ("Z",))
    k.drawPath(q, paint(color)); halftone(k, q, "#0A0E1C", .22, step=16)
    if dark:
        e, w = (b[0] - ux * cuff, b[1] - uy * cuff), wb / 2 + 7
        k.drawPath(path(("M", e[0] + nx * w, e[1] + ny * w), ("L", b[0] + nx * w, b[1] + ny * w), ("Q", b[0] + ux * 18, b[1] + uy * 18, b[0] - nx * w, b[1] - ny * w), ("L", e[0] - nx * w, e[1] - ny * w), ("Z",)), paint(dark))


def elbow(s, h, l1, l2, bend):
    dx, dy = h[0] - s[0], h[1] - s[1]; d = min(math.hypot(dx, dy), (l1 + l2) * 0.999) or 1
    a = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))); b = math.atan2(dy, dx) + a * bend
    return s[0] + math.cos(b) * l1, s[1] + math.sin(b) * l1


def arm(k, s, h, bend=1, l1=190, l2=190, sticker="back", size=120, rot=None, flip=False, skw=1.0, color=SHIRT, dark=SHIRT_D):
    """Short sleeve, bare forearm, a properly drawn hand. s = shoulder, h = wrist."""
    e = elbow(s, h, l1, l2, bend)
    taper(k, e, h, 62, 44, SK); taper(k, s, e, 84, 66, SK)
    m = (s[0] + (e[0] - s[0]) * .72, s[1] + (e[1] - s[1]) * .72)
    taper(k, s, m, 100, 88, color)
    k.drawLine(m[0] - 2, m[1], m[0] + 2, m[1], paint(dark, stroke=6))
    if sticker:
        an = math.degrees(math.atan2(h[1] - e[1], h[0] - e[0])) + 90 if rot is None else rot
        st(k, sticker, h[0], h[1], size, rot=an, flip=flip, ky=skw, ay=0.90, border=0)


def bust(k, t, mouth="smile", look=(0, 0), tilt=0.0, blink=None, color=SHIRT):
    """Head, neck, tee, waist up. Origin = base of the neck."""
    br = 3 * math.sin(t * 1.9)
    p = path(("M", -150, 42 + br), ("C", -120, 0 + br, -60, -8, -44, -18), ("L", 44, -18), ("C", 60, -8, 120, 0 + br, 150, 42 + br), ("C", 158, 170, 140, 330, 138, 560), ("L", -138, 560), ("C", -140, 330, -158, 170, -150, 42 + br), ("Z",))
    k.drawPath(p, paint(color)); halftone(k, p, "#0E2F2D", 0.26, step=13)
    limb(k, ((0, -78), (0, -40), (0, -6)), 78, 88, SKD)
    k.drawPath(path(("M", -52, -20), ("Q", 0, 40, 52, -20), ("L", 62, -10), ("Q", 0, 66, -62, -10), ("Z",)), paint(SHIRT_D))
    son_head(k, 0, -160 + br * .6, 118, blink if blink is not None else t, mouth=mouth, look=look, foamy=False, wide=0.95, rot=tilt)


def you(c, x, y, s, t, arms=(), key="you", front=None, **kw):
    """The viewer's stand-in. (x, y) = base of the neck. arms = dicts for arm() in local units; drawn over the body."""
    dx, dy, a = jit(key, t, 1.2)

    def d(k):
        k.save(); k.translate(x + dx, y + dy); k.scale(s, s)
        bust(k, t, **kw)
        for q in arms:
            arm(k, **q)
        k.restore()
    cutout(c, d, border=7, shadow=(7, 11))


# ---------------------------------------------------------------- bedroom, ward, street
def _room(k, wall, dado, floor, spots):
    k.drawRect(rect(0, 0, W, 860), paint(wall))
    for i in range(26):
        for j in range(12):
            k.drawCircle(i * 78 + (39 if j % 2 else 0), j * 72 + 24, 6, paint(spots, 0.35))
    k.drawRect(rect(0, 846, W, 872), paint(dado)); k.drawRect(rect(0, 872, W, H), paint(floor))
    for i in range(11):
        k.drawLine(-300 + i * 260, H, 120 + i * 190, 872, paint("#000000", 0.13, stroke=4))


@cached
def bedroom(k):
    _room(k, "#C9D8C6", "#7A4A2A", "#A97243", "#8FAE94")
    cutout(k, lambda q: (q.drawRect(rect(120, 130, 520, 560), paint("#F4EFE3")), q.drawRect(rect(144, 154, 496, 536), paint("#F6D9A0")), q.drawCircle(390, 260, 48, paint("#FFF4D0")), q.drawRect(rect(312, 154, 328, 536), paint("#F4EFE3")), q.drawRect(rect(144, 338, 496, 352), paint("#F4EFE3"))), border=5)
    k.drawPath(path(("M", 150, 872), ("L", 520, 872), ("L", 900, H), ("L", 420, H), ("Z",)), paint("#FFF3C9", 0.20))


@cached
def night(k):
    _room(k, "#24364F", "#141C2B", "#1B2638", "#3A5273")
    ht(k, rect(0, 0, W, H), "#050A14", 0.28, 24)
    cutout(k, lambda q: (q.drawRect(rect(150, 90, 610, 520), paint("#8C94A3")), q.drawRect(rect(174, 114, 586, 496), paint("#0F1B30"))), border=4)
    st(k, "moon", 430, 250, 170, border=5)
    k.drawRect(rect(372, 114, 388, 496), paint("#8C94A3")); k.drawRect(rect(174, 300, 586, 314), paint("#8C94A3"))
    k.drawPath(path(("M", 260, 872), ("L", 820, 872), ("L", 1500, H), ("L", 640, H), ("Z",)), paint("#A9C1E8", 0.16))


def bed_side(c, x0, y, col_="#B8452F", dark=False):
    """The side of a bed: wooden frame, mattress, a folded quilt. x0 = left edge."""
    wd, w2, sheet = ("#4A2E1E", "#5C3A26", "#7D879B") if dark else ("#7A4A2A", "#9B6A3F", "#FBF7EC")
    cutout(c, lambda k: (k.drawRect(rect(x0 + 10, y - 170, x0 + 110, y + 210), paint(wd)), ht(k, rect(x0 + 10, y - 170, x0 + 110, y + 210), "#2A1408", .25, 14),
                         k.drawRect(rect(x0 - 14, y - 190, W + 60, y - 70), paint(w2)), k.drawRRect(rr(x0 + 30, y - 330, W + 60, y - 176, 34), paint(sheet)),
                         k.drawPath(path(("M", x0 + 260, y - 344), ("C", x0 + 500, y - 384, W - 200, y - 350, W + 60, y - 372), ("L", W + 60, y - 120), ("C", x0 + 640, y - 96, x0 + 420, y - 140, x0 + 250, y - 116), ("Z",)), paint(col_)),
                         [k.drawCircle(x0 + 330 + i * 110, y - 220 + (i % 2) * 60, 17, paint("#F4D35E", .8)) for i in range(9)]), border=7, shadow=(7, 11))


# ---------------------------------------------------------------- the nerve board: a foot, a brain, two wires
FOOT_XY, BRAIN_XY = (330, 790), (1600, 330)
WIRE1 = [(118, 965), (560, 480), (1000, 160), (1420, 330)]
WIRE2 = [(118, 965), (720, 1080), (1160, 760), (1440, 440)]


def nerveboard(c, t, on=1.0, sag=0.0, wake=0.0, shake=0.0):
    collage_bg(c, t)
    for i in range(7):
        c.drawLine(0, 90 + i * 160, W, 90 + i * 160, paint("#8A6A3A", .13, stroke=3))
    st(c, "foot", *FOOT_XY, 470, rot=shake * 3 * math.sin(t * 40))
    w1 = [WIRE1[0], (WIRE1[1][0], WIRE1[1][1] + 260 * sag), (WIRE1[2][0], WIRE1[2][1] + 420 * sag), WIRE1[3]]
    w2 = [WIRE2[0], (WIRE2[1][0], WIRE2[1][1] + 40 * sag), (WIRE2[2][0], WIRE2[2][1] + 240 * sag), WIRE2[3]]
    for w_, col_ in ((w1, GOLD), (w2, ACHE)):
        c.save(); c.translate(5, 9); c.drawPath(bpath(w_), paint("#000000", .22, stroke=13)); c.restore()
        c.drawPath(bpath(w_), paint(col_ if on > .5 else "#8D857A", stroke=13)); c.drawPath(bpath(w_), paint("#FFFFFF", .35, stroke=3))
    pin(c, *WIRE1[0]); pin(c, *WIRE1[3]); pin(c, *WIRE2[3])
    st(c, "brain", *BRAIN_XY, 330, k=1 + 0.10 * wake + 0.012 * math.sin(t * 2.2), rot=6 * wake * math.sin(t * 32))
    return w1, w2


def bolt(c, x, y, s, t):
    p = path(("M", x + 14 * s, y - 62 * s), ("L", x - 34 * s, y + 10 * s), ("L", x - 4 * s, y + 10 * s), ("L", x - 16 * s, y + 62 * s), ("L", x + 36 * s, y - 14 * s), ("L", x + 6 * s, y - 14 * s), ("Z",))
    cutout(c, lambda k: k.drawPath(p, paint("#FFD23F")), border=6, shadow=(4, 6))


def slowblob(c, x, y, t, r=44, color=ACHE, face=True, smile=False):
    """The ache: a heavy blue lump that squashes along like a snail."""
    q = math.sin(t * 5)
    cutout(c, lambda k: (k.drawOval(rect(x - r * (1.15 + .16 * q), y - r * (1 - .14 * q), x + r * (1.15 + .16 * q), y + r * (1 - .14 * q) * .82), paint(color)),
                         face and (k.drawCircle(x + r * .3, y - r * .22, 5, paint(INK)), k.drawCircle(x + r * .72, y - r * .22, 5, paint(INK)), k.drawPath(path(("M", x + r * .34, y + r * .10), ("Q", x + r * .53, y + r * (.42 if smile else .10), x + r * .72, y + r * .10)), paint(INK, stroke=4)))), border=6, shadow=(4, 6))


def burst(c, x, y, p, r0=70, r1=170, n=10, color="#FFD23F", w=13):
    """Comic impact lines flying out as p goes 0 -> 1."""
    if 0 < p < 1:
        for i in range(n):
            a = i / n * 2 * math.pi + .2; q = ease_out(p)
            a0, a1 = r0 + (r1 - r0) * q * .75, r0 + (r1 - r0) * q + 26
            c.drawLine(x + math.cos(a) * a0, y + math.sin(a) * a0, x + math.cos(a) * a1, y + math.sin(a) * a1, paint(color, 1 - p * p, stroke=w))


def card3(c, x, y, w, h, q, rot=0.0, seed=3):
    """A taped card that swings in and settles. Leaves the canvas moved to its centre; call c.restore() after."""
    c.save(); c.translate(x, y - (1 - q) * 700); c.rotate(rot + (1 - q) * 14)
    index_card(c, 0, 0, w, h, rot=0, seed=seed)
