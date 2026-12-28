"""Properly drawn characters for the opening: the wet son and the mother (paper-cut look, real anatomy, expressions)."""
from art import *  # noqa: F401,F403

SK, SKD, SKL = "#B8794F", "#96593A", "#D0956A"        # son: skin, shade, light
MK, MKD, MKL = "#AD7048", "#8A5234", "#C68C62"        # mother
HAIR = "#1E1722"


def path(*seg):
    """('M',x,y) ('L',x,y) ('C',x1,y1,x2,y2,x,y) ('Q',x1,y1,x,y) ('Z',)"""
    p = skia.Path()
    for s in seg:
        {"M": p.moveTo, "L": p.lineTo, "C": p.cubicTo, "Q": p.quadTo, "Z": p.close}[s[0]](*s[1:])
    return p


def limb(k, pts, w0, w1, color, shade=None):
    """A tapered arm/leg along a quadratic curve."""
    (ax, ay), (bx, by), (cx, cy) = pts
    n = 40; P = []
    for i in range(n + 1):
        u = i / n
        P.append(((1 - u) ** 2 * ax + 2 * u * (1 - u) * bx + u * u * cx, (1 - u) ** 2 * ay + 2 * u * (1 - u) * by + u * u * cy, w0 + (w1 - w0) * u))
    for x, y, w in P:
        k.drawCircle(x, y, w / 2, paint(color))
    if shade:
        for x, y, w in P[2:-1]:
            k.drawCircle(x + w * 0.24, y + w * 0.12, w * 0.22, paint(shade, 0.16))


def hand(k, x, y, r, ang, color, shade, spread=1.0, grip=False):
    k.save(); k.translate(x, y); k.rotate(ang)
    if grip:                                   # fingers curled over an edge
        for i in range(4):
            k.drawRRect(rr(-r * 0.2, (-0.95 + i * 0.5) * r, r * 1.05, (-0.95 + i * 0.5) * r + r * 0.42, r * 0.2), paint(color))
            k.drawLine(r * 0.75, (-0.62 + i * 0.5) * r, r * 1.0, (-0.62 + i * 0.5) * r, paint(shade, 0.5, stroke=2))
        k.drawCircle(-r * 0.2, 0, r * 0.85, paint(color))
    else:
        for i, a in enumerate((-26, -9, 8, 25)):
            k.save(); k.rotate(a * spread); L = (1.75, 1.95, 1.9, 1.6)[i]
            k.drawRRect(rr(-r * 0.2, -r * L, r * 0.2, 0, r * 0.2), paint(color)); k.restore()
        k.save(); k.rotate(-68 * spread); k.drawRRect(rr(-r * 0.22, -r * 1.35, r * 0.22, 0, r * 0.22), paint(color)); k.restore()
        k.drawOval(skia.Rect(-r * 0.78, -r * 0.8, r * 0.78, r * 0.85), paint(color))
        k.drawArc(skia.Rect(-r * 0.5, -r * 0.5, r * 0.6, r * 0.6), 100, 90, False, paint(shade, 0.45, stroke=3))
    k.restore()


def head_shape(r, jaw=0.74):
    return path(("M", -0.84 * r, -0.25 * r), ("C", -0.9 * r, -1.25 * r, 0.9 * r, -1.25 * r, 0.84 * r, -0.25 * r),
                ("C", 0.86 * r, 0.35 * r, jaw * r, 0.7 * r, 0.3 * r, 0.98 * r), ("C", 0.12 * r, 1.08 * r, -0.12 * r, 1.08 * r, -0.3 * r, 0.98 * r),
                ("C", -jaw * r, 0.7 * r, -0.86 * r, 0.35 * r, -0.84 * r, -0.25 * r), ("Z",))


def eyes(k, r, look=(0, 0), lid=0.0, wide=1.0, brow=0.0, brow_tilt=0.0, blink=False, grey=False):
    for sg in (-1, 1):
        ex, ey = sg * 0.36 * r, -0.08 * r
        ew, eh = 0.2 * r, 0.155 * r * wide
        if blink:
            k.drawArc(skia.Rect(ex - ew, ey - eh * 0.6, ex + ew, ey + eh * 0.6), 10, 160, False, paint("#2A1A14", stroke=0.05 * r))
        else:
            o = skia.Path().addOval(skia.Rect(ex - ew, ey - eh, ex + ew, ey + eh))
            k.drawPath(o, paint("#FFFDF7"))
            k.save(); k.clipPath(o, doAntiAlias=True)
            k.drawCircle(ex + look[0] * ew * 0.5, ey + look[1] * eh * 0.5, 0.105 * r, paint("#4A2A18"))
            k.drawCircle(ex + look[0] * ew * 0.5, ey + look[1] * eh * 0.5, 0.055 * r, paint("#120B0A"))
            k.drawCircle(ex + look[0] * ew * 0.5 - 0.035 * r, ey + look[1] * eh * 0.5 - 0.04 * r, 0.025 * r, paint("#FFFFFF"))
            if lid > 0:
                k.drawRect(skia.Rect(ex - ew, ey - eh, ex + ew, ey - eh + 2 * eh * lid), paint(MKD))
            k.restore()
            k.drawArc(skia.Rect(ex - ew, ey - eh + 2 * eh * lid * 0.9, ex + ew, ey + eh), 195, 150, False, paint("#2A1A14", stroke=0.045 * r))
        b = path(("M", ex - sg * 0.24 * r, ey - (0.3 + brow - brow_tilt * 0.5) * r), ("Q", ex, ey - (0.42 + brow) * r, ex + sg * 0.25 * r, ey - (0.28 + brow + brow_tilt * 0.5) * r))
        k.drawPath(b, paint("#8E8790" if grey else HAIR, stroke=0.075 * r))


def foam(k, r, t):
    """Shampoo foam piled on the hair."""
    B = [(-0.78, -0.62, .27), (-0.6, -0.95, .33), (-0.25, -1.16, .36), (0.14, -1.2, .37), (0.5, -1.02, .34), (0.77, -0.68, .27), (-0.05, -1.45, .28), (0.3, -1.42, .22), (-0.38, -1.42, .2), (0.02, -0.88, .3), (-0.42, -0.78, .24), (0.42, -0.78, .24)]
    for i, (x, y, q) in enumerate(B):
        k.drawCircle(x * r, y * r, q * r * 1.0, paint("#BFD9E6"))
    for i, (x, y, q) in enumerate(B):
        k.drawCircle((x - 0.03) * r, (y - 0.04) * r, q * r * 0.93, paint("#FFFFFF"))
    for i, (x, y, q) in enumerate(B):
        k.drawArc(skia.Rect((x - q * .55) * r, (y - q * .55) * r, (x + q * .55) * r, (y + q * .55) * r), 20, 80, False, paint("#A9CBDC", 0.8, stroke=0.025 * r))
    # one blob sliding down the forehead
    d = (t * 0.25) % 1.0
    k.drawOval(skia.Rect(0.5 * r, (-0.72 + 0.35 * d) * r, 0.72 * r, (-0.35 + 0.35 * d) * r), paint("#FFFFFF"))


def son_head(k, x, y, r, t, mouth="shout", look=(0.6, 0.2), age=24, rot=0, foamy=True, wide=1.15, dad=False):
    k.save(); k.translate(x, y); k.rotate(rot)
    for sg in (-1, 1):
        k.drawOval(skia.Rect(sg * 0.86 * r - 0.17 * r, -0.2 * r, sg * 0.86 * r + 0.17 * r, 0.3 * r), paint(SK if sg < 0 else SKD))
        k.drawOval(skia.Rect(sg * 0.87 * r - 0.08 * r, -0.08 * r, sg * 0.87 * r + 0.08 * r, 0.18 * r), paint(SKD, 0.7))
    hp = head_shape(r, 0.86 if age < 10 else 0.76)
    k.drawPath(hp, paint(SK))
    k.save(); k.clipPath(hp, doAntiAlias=True)
    k.drawPath(path(("M", 0.42 * r, -1.2 * r), ("C", 0.75 * r, -0.2 * r, 0.62 * r, 0.6 * r, 0.05 * r, 1.1 * r), ("L", 1.2 * r, 1.1 * r), ("L", 1.2 * r, -1.2 * r), ("Z",)), paint(SKD, 0.32))
    if age >= 18 and not dad:
        k.drawPath(path(("M", -0.9 * r, 0.12 * r), ("C", -0.6 * r, 0.52 * r, -0.36 * r, 0.3 * r, 0, 0.36 * r), ("C", 0.36 * r, 0.3 * r, 0.6 * r, 0.52 * r, 0.9 * r, 0.12 * r), ("L", 0.9 * r, 1.2 * r), ("L", -0.9 * r, 1.2 * r), ("Z",)), paint(HAIR, 0.34))
    k.restore()
    k.drawPath(path(("M", -0.88 * r, -0.08 * r), ("C", -1.0 * r, -1.45 * r, 1.0 * r, -1.45 * r, 0.88 * r, -0.08 * r), ("C", 0.76 * r, -0.62 * r, 0.3 * r, -0.6 * r, 0.05 * r, -0.66 * r), ("C", -0.3 * r, -0.6 * r, -0.74 * r, -0.62 * r, -0.88 * r, -0.08 * r), ("Z",)), paint(HAIR))
    if dad:
        for sg in (-1, 1):
            k.drawPath(path(("M", sg * 0.9 * r, -0.05 * r), ("C", sg * 0.95 * r, -0.5 * r, sg * 0.86 * r, -0.75 * r, sg * 0.7 * r, -0.86 * r), ("L", sg * 0.66 * r, -0.5 * r), ("L", sg * 0.76 * r, 0.02 * r), ("Z",)), paint("#A7A1AA"))
    elif foamy:
        foam(k, r, t)
    eyes(k, r, look=look, wide=wide, brow=0.07 if mouth in ("shout", "shock") else 0, brow_tilt=0.08 if mouth == "shout" else -0.06, blink=((t + 1.3) % 3.1) < 0.09)
    k.drawPath(path(("M", 0.0, 0.02 * r), ("Q", 0.15 * r, 0.3 * r, 0.02 * r, 0.3 * r), ("Q", -0.07 * r, 0.31 * r, -0.1 * r, 0.26 * r)), paint(SKD, stroke=0.05 * r))
    if dad:
        k.drawPath(path(("M", -0.36 * r, 0.5 * r), ("C", -0.26 * r, 0.32 * r, -0.08 * r, 0.33 * r, 0, 0.38 * r), ("C", 0.08 * r, 0.33 * r, 0.26 * r, 0.32 * r, 0.36 * r, 0.5 * r), ("C", 0.2 * r, 0.46 * r, 0.1 * r, 0.5 * r, 0, 0.48 * r), ("C", -0.1 * r, 0.5 * r, -0.2 * r, 0.46 * r, -0.36 * r, 0.5 * r), ("Z",)), paint("#3A3038"))
    if mouth == "shout":
        o = 0.5 + 0.5 * abs(math.sin(t * 9))
        m = path(("M", -0.27 * r, 0.52 * r), ("Q", 0, 0.42 * r, 0.27 * r, 0.52 * r), ("Q", 0.3 * r, (0.6 + 0.3 * o) * r, 0, (0.64 + 0.28 * o) * r), ("Q", -0.3 * r, (0.6 + 0.3 * o) * r, -0.27 * r, 0.52 * r), ("Z",))
        k.drawPath(m, paint("#4A1418"))
        k.save(); k.clipPath(m, doAntiAlias=True); k.drawRect(skia.Rect(-0.22 * r, 0.44 * r, 0.22 * r, 0.56 * r), paint("#FFFFFF")); k.drawOval(skia.Rect(-0.18 * r, 0.76 * r, 0.18 * r, 1.05 * r), paint("#D0605E")); k.restore()
    elif mouth == "shock":
        k.drawOval(skia.Rect(-0.11 * r, 0.52 * r, 0.11 * r, 0.8 * r), paint("#4A1418"))
    elif mouth == "smile":
        k.drawPath(path(("M", -0.26 * r, 0.52 * r), ("Q", 0, 0.78 * r, 0.26 * r, 0.52 * r)), paint("#5A2A22", stroke=0.06 * r))
    else:
        k.drawPath(path(("M", -0.2 * r, 0.62 * r), ("Q", 0, 0.56 * r, 0.2 * r, 0.64 * r)), paint("#5A2A22", stroke=0.05 * r))
    k.restore()


def mum_head(k, x, y, r, t, look=(0, 0.3), lid=0.35, brow=0.0, mouth="flat", rot=0, only_top=False):
    k.save(); k.translate(x, y); k.rotate(rot)
    k.drawCircle(0.72 * r, -0.78 * r, 0.46 * r, paint(HAIR)); k.drawCircle(0.72 * r, -0.78 * r, 0.46 * r, paint("#6E6872", stroke=0.05 * r))
    k.drawArc(skia.Rect(0.45 * r, -1.05 * r, 0.98 * r, -0.5 * r), 200, 200, False, paint("#8E8790", stroke=0.05 * r))
    for i in range(6):                         # jasmine
        a = 0.6 + i * 0.45
        k.drawCircle((0.72 + 0.44 * math.cos(a)) * r, (-0.78 + 0.44 * math.sin(a)) * r, 0.085 * r, paint("#FFFDF2"))
    k.drawPath(path(("M", -0.93 * r, 0.25 * r), ("C", -1.12 * r, -1.45 * r, 1.12 * r, -1.45 * r, 0.93 * r, 0.25 * r), ("Z",)), paint(HAIR))
    for sg in (-1, 1):
        k.drawOval(skia.Rect(sg * 0.87 * r - 0.14 * r, -0.12 * r, sg * 0.87 * r + 0.14 * r, 0.3 * r), paint(MK))
        k.drawCircle(sg * 0.9 * r, 0.36 * r, 0.09 * r, paint("#E2B33C")); k.drawCircle(sg * 0.9 * r, 0.5 * r, 0.055 * r, paint("#C0392B"))
    hp = head_shape(r, 0.8)
    k.drawPath(hp, paint(MK))
    k.save(); k.clipPath(hp, doAntiAlias=True)
    k.drawPath(path(("M", 0.42 * r, -1.2 * r), ("C", 0.75 * r, -0.2 * r, 0.62 * r, 0.6 * r, 0.05 * r, 1.1 * r), ("L", 1.2 * r, 1.1 * r), ("L", 1.2 * r, -1.2 * r), ("Z",)), paint(MKD, 0.32))
    for sg in (-1, 1):                         # hair, parted in the middle
        k.drawPath(path(("M", 0, -1.15 * r), ("C", sg * 0.3 * r, -0.72 * r, sg * 0.72 * r, -0.6 * r, sg * 0.9 * r, 0.02 * r), ("L", sg * 1.1 * r, -1.3 * r), ("Z",)), paint(HAIR))
        for j in range(3):
            k.drawPath(path(("M", sg * (0.05 + j * 0.1) * r, -1.05 * r), ("C", sg * (0.35 + j * 0.1) * r, (-0.85 - j * 0.04) * r, sg * (0.7 + j * 0.05) * r, (-0.72 - j * 0.08) * r, sg * 0.88 * r, (-0.2 - j * 0.12) * r)), paint("#9A949E", 0.75, stroke=0.025 * r))
    k.restore()
    k.drawCircle(0, -0.46 * r, 0.075 * r, paint("#C22A22"))
    eyes(k, r, look=look, lid=lid, brow=brow, blink=((t + 2.2) % 3.7) < 0.09, grey=True)
    for sg in (-1, 1):                         # spectacles
        k.drawRRect(rr(sg * 0.36 * r - 0.29 * r, -0.29 * r, sg * 0.36 * r + 0.29 * r, 0.19 * r, 0.17 * r), paint("#FFFFFF", 0.14))
        k.drawRRect(rr(sg * 0.36 * r - 0.29 * r, -0.29 * r, sg * 0.36 * r + 0.29 * r, 0.19 * r, 0.17 * r), paint("#2A2A33", stroke=0.05 * r))
        k.drawLine(sg * 0.65 * r, -0.12 * r, sg * 0.86 * r, -0.08 * r, paint("#2A2A33", stroke=0.05 * r))
        k.drawArc(skia.Rect(sg * 0.36 * r - 0.2 * r, 0.14 * r, sg * 0.36 * r + 0.2 * r, 0.36 * r), 30, 120, False, paint(MKD, 0.6, stroke=0.03 * r))
    k.drawLine(-0.07 * r, -0.08 * r, 0.07 * r, -0.08 * r, paint("#2A2A33", stroke=0.05 * r))
    k.drawPath(path(("M", 0.0, 0.05 * r), ("Q", 0.16 * r, 0.34 * r, 0.02 * r, 0.35 * r), ("Q", -0.08 * r, 0.36 * r, -0.11 * r, 0.3 * r)), paint(MKD, stroke=0.05 * r))
    k.drawCircle(-0.1 * r, 0.27 * r, 0.035 * r, paint("#F3D36B"))
    if mouth == "smirk":
        k.drawPath(path(("M", -0.2 * r, 0.64 * r), ("Q", 0.05 * r, 0.72 * r, 0.27 * r, 0.54 * r)), paint("#7A2E2A", stroke=0.065 * r))
    elif mouth == "talk":
        o = abs(math.sin(t * 11))
        k.drawOval(skia.Rect(-0.17 * r, (0.62 - 0.05 * o) * r, 0.17 * r, (0.68 + 0.12 * o) * r), paint("#6A1F22"))
    else:
        k.drawPath(path(("M", -0.2 * r, 0.64 * r), ("Q", 0, 0.66 * r, 0.2 * r, 0.63 * r)), paint("#7A2E2A", stroke=0.06 * r))
    k.restore()


def newspaper(k, x, y, w, h, fold=0.05, head1="MOTHERS ON", head2="STRIKE"):
    """An open broadsheet with columns, a photo and a headline."""
    for sg in (-1, 1):
        p = path(("M", x, y - h * (0.5 - fold)), ("L", x + sg * w / 2, y - h * 0.5), ("L", x + sg * w / 2, y + h * (0.5 - fold)), ("L", x, y + h * 0.5), ("Z",))
        k.drawPath(p, paint("#F3EDDD" if sg < 0 else "#E6DDC8"))
        x0 = x - w / 2 + w * 0.035 if sg < 0 else x + w * 0.035
        cw = w * 0.43
        k.save(); k.clipPath(p, doAntiAlias=True)
        k.drawRect(skia.Rect(x0, y - h * 0.43, x0 + cw, y - h * 0.42), paint(INK, 0.6))
        type_text(k, head1 if sg < 0 else head2, x0 + cw / 2, y - h * 0.335, h * 0.105, 1.0, color=INK if sg < 0 else RED_INK)
        for c_ in range(3):
            cx = x0 + c_ * cw / 3
            for i in range(13):
                yy = y - h * 0.23 + i * h * 0.05
                if sg > 0 and c_ > 0 and i < 7:
                    continue
                k.drawLine(cx, yy, cx + cw / 3 - w * (0.018 + 0.03 * rng(i + c_ * 7, 4)), yy, paint(INK, 0.38, stroke=h * 0.011))
        if sg > 0:
            q = skia.Rect(x0 + cw / 3, y - h * 0.24, x0 + cw, y + h * 0.1)
            k.drawRect(q, paint("#A79C86")); halftone(k, skia.Path().addRect(q), "#2A2420", 0.45, step=max(6, h * 0.018))
        k.restore()
    k.drawLine(x, y - h * (0.5 - fold), x, y + h * 0.5, paint("#B9AE96", 0.8, stroke=3))


# ---------------------------------------------------------------- sets
def living(c, t):
    """An Indian living room: framed photos, clock, window, curtain, plant, rug."""
    c.drawRect(skia.Rect(0, 0, W, 850), paint("#E9C98F"))
    for i in range(33):
        for j in range(15):
            c.drawCircle(i * 62 + (31 if j % 2 else 0), j * 58 + 20, 5, paint("#D9AF6C", 0.55))
    c.drawRect(skia.Rect(0, 640, W, 850), paint("#C9804F")); c.drawRect(skia.Rect(0, 630, W, 648), paint("#8F4F2C"))
    for i in range(20):
        c.drawLine(i * 100, 648, i * 100, 850, paint("#8F4F2C", 0.28, stroke=4))
    c.drawRect(skia.Rect(0, 850, W, H), paint("#9A5B3A"))
    for i in range(9):
        c.drawLine(-200 + i * 300, H, 200 + i * 200, 850, paint("#7C452A", 0.45, stroke=4))
    c.drawRect(skia.Rect(0, 845, W, 860), paint("#6B3820"))
    # window light on the floor and wall
    c.drawPath(path(("M", 980, 0), ("L", 1240, 0), ("L", 900, 850), ("L", 560, 850), ("Z",)), paint("#FFF3C9", 0.16))
    for x, y, w, h, col_ in ((835, 300, 150, 190, "#7FA8A0"), (1010, 250, 120, 150, "#C98A6B")):
        cutout(c, lambda k: (k.drawRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), paint("#5A3320")), k.drawRect(skia.Rect(x - w / 2 + 12, y - h / 2 + 12, x + w / 2 - 12, y + h / 2 - 12), paint(col_)),
                             k.drawCircle(x, y - 8, w * 0.17, paint("#F0D5B0")), k.drawOval(skia.Rect(x - w * 0.28, y + h * 0.1, x + w * 0.28, y + h * 0.5 - 12), paint("#4A3340"))), border=3, shadow=(4, 7))
    c.drawOval(skia.Rect(760, 900, 1860, 1060), paint("#7E2A2A")); c.drawOval(skia.Rect(800, 912, 1820, 1048), paint("#D9A441", stroke=8)); c.drawOval(skia.Rect(860, 930, 1760, 1030), paint("#A03A34"))


def bathdoor(c, t, x=40, w=470):
    """The bathroom opening: tiles, mirror, geyser pipe, bucket and mug, steam."""
    def d(k):
        k.drawRect(skia.Rect(x, 60, x + w, 985), paint("#5A3320")); q = skia.Rect(x + 34, 94, x + w - 34, 985)
        k.drawRect(q, paint("#A9D3DA")); k.save(); k.clipRect(q)
        for i in range(12):
            k.drawLine(x, 94 + i * 78, x + w, 94 + i * 78, paint("#FFFFFF", 0.7, stroke=5))
            k.drawLine(x + 34 + i * 78, 94, x + 34 + i * 78, 985, paint("#FFFFFF", 0.7, stroke=5))
        k.drawRect(skia.Rect(x, 860, x + w, 985), paint("#6FA0AA"))
        k.drawLine(x + 330, 94, x + 330, 250, paint("#C9CED3", stroke=14)); k.drawOval(skia.Rect(x + 270, 240, x + 390, 285), paint("#DDE2E6"))
        k.drawLine(x + 90, 330, x + 90, 390, paint("#4A4A55", stroke=9)); k.drawArc(skia.Rect(x + 72, 370, x + 108, 410), 0, 200, False, paint("#4A4A55", stroke=9))
        k.restore()
    cutout(c, d, border=5, shadow=(6, 9))
    for i in range(5):
        ph = (t * 0.18 + i / 5) % 1.0
        c.drawCircle(x + 120 + i * 60 + math.sin(t + i) * 14, 520 - ph * 420, 40 + 50 * ph, paint("#FFFFFF", 0.28 * (1 - ph)))


def drip(c, x, y, s, a=0.95):
    c.drawPath(path(("M", x, y - 20 * s), ("C", x + 4 * s, y - 6 * s, x + 14 * s, y, x + 11 * s, y + 10 * s), ("C", x + 8 * s, y + 20 * s, x - 8 * s, y + 20 * s, x - 11 * s, y + 10 * s), ("C", x - 14 * s, y, x - 4 * s, y - 6 * s, x, y - 20 * s), ("Z",)), paint("#4FA3C7", a))
    c.drawCircle(x - 3 * s, y + 7 * s, 3 * s, paint("#FFFFFF", 0.8 * a))


def son_door(c, t, x=300, y=420, s=1.0, mouth="shout", look=(0.8, 0.15), wave=1.0):
    """Leaning out from behind the bathroom door, foam on his head, one hand on the edge, one waving."""
    dx, dy, _ = jit("sond", t, 1.2)
    lean = 3 * math.sin(t * 2.2)

    def d(k):
        k.save(); k.translate(x + dx, y + dy); k.rotate(7 + lean * 0.5, 0, 500); k.scale(s, s)
        k.drawPath(path(("M", -150, 210), ("C", -140, 150, -60, 135, 0, 130), ("C", 60, 135, 150, 145, 172, 220), ("C", 176, 330, 90, 440, 10, 640), ("L", -300, 640), ("C", -230, 470, -180, 330, -150, 210), ("Z",)), paint(SK))
        k.drawPath(path(("M", 60, 140), ("C", 130, 150, 172, 180, 172, 220), ("C", 176, 330, 90, 440, 10, 640), ("L", -70, 640), ("C", 40, 450, 90, 300, 60, 140), ("Z",)), paint(SKD, 0.28))
        k.drawPath(path(("M", -90, 300), ("Q", -40, 335, 5, 305), ("Q", 50, 335, 105, 298)), paint(SKD, 0.5, stroke=6))
        k.drawCircle(-48, 288, 7, paint(SKD)); k.drawCircle(62, 286, 7, paint(SKD)); k.drawCircle(-20, 440, 6, paint(SKD))
        k.drawPath(path(("M", -80, 178), ("Q", -30, 196, 2, 180), ("Q", 34, 196, 88, 176)), paint(SKD, 0.5, stroke=6))
        limb(k, ((0, 60), (0, 110), (2, 165)), 96, 104, SK); k.drawPath(path(("M", -46, 100), ("Q", 0, 150, 48, 98), ("L", 48, 130), ("Q", 0, 168, -46, 128), ("Z",)), paint(SKD, 0.35))
        wv = math.sin(t * 7) * 16 * wave
        limb(k, ((140, 215), (270, 250), (300 + wv * 0.6, 95)), 74, 48, SK, SKD)
        hand(k, 304 + wv * 0.7, 74, 34, 12 + wv, SK, SKD)
        for fx, fy, fr in ((-100, 200, 34), (-66, 186, 26), (120, 212, 30), (-20, 176, 20)):
            k.drawCircle(fx, fy, fr, paint("#CFE4EE")); k.drawCircle(fx - 3, fy - 4, fr * 0.9, paint("#FFFFFF"))
        son_head(k, 0, 0, 104, t, mouth=mouth, look=look, rot=4 + lean)
        k.restore()
    c.save(); c.clipRect(skia.Rect(80, -300, W * 2, 980)); cutout(c, d, border=6, shadow=(6, 9)); c.restore()


def door_leaf(c, t, x0=74, x1=272):
    def d(k):
        p = path(("M", x0, 94), ("L", x1, 130), ("L", x1, 1030), ("L", x0, 985), ("Z",))
        k.drawPath(p, paint("#B87B45"))
        for a, b in ((0.08, 0.46), (0.53, 0.93)):
            q = path(("M", x0 + 34, 94 + a * 891 + 14), ("L", x1 - 34, 130 + a * 900), ("L", x1 - 34, 130 + b * 900 - 10), ("L", x0 + 34, 94 + b * 891), ("Z",))
            k.drawPath(q, paint("#9C6233")); k.drawPath(q, paint("#7E4B25", stroke=5))
        k.drawRect(skia.Rect(x1 - 10, 130, x1 + 8, 1030), paint("#8A5429")); k.drawCircle(x1 - 24, 590, 14, paint("#E2B33C"))
    cutout(c, d, border=5, shadow=(8, 10))
    cutout(c, lambda k: hand(k, x1 - 4, 610, 34, 180, SK, SKD, grip=True), border=4, shadow=(3, 5))


def mum_seated(c, t, x=1290, y=940, s=1.0, lower=0.0, look=(-0.1, 0.4), lid=0.35, brow=0.0, mouth="flat", sign=True, sign_up=0.0, sign_text="ON STRIKE"):
    """The mother on her sofa: feet crossed on a stool, saree, tea beside her, newspaper up. lower 0..1 drops the paper."""
    dx, dy, _ = jit("mumS", t, 1.0)
    X = lambda v: x + dx + v * s
    Y = lambda v: y + dy + v * s

    def sofa(k):
        k.drawRRect(rr(X(-330), Y(-470), X(350), Y(-40), 70 * s), paint("#2F6B66"))
        halftone(k, skia.Path().addRRect(rr(X(-330), Y(-470), X(350), Y(-40), 70 * s)), "#123A38", 0.22, step=16)
        for i in range(3):
            for j in range(2):
                k.drawCircle(X(-190 + i * 200), Y(-390 + j * 110), 8 * s, paint("#1F4C49"))
        k.drawRRect(rr(X(-300), Y(-215), X(320), Y(-70), 34 * s), paint("#3F8882")); k.drawLine(X(10), Y(-210), X(10), Y(-76), paint("#2F6B66", stroke=6 * s))
        for a, b in ((-400, -280), (300, 420)):
            k.drawRRect(rr(X(a), Y(-310), X(b), Y(-20), 52 * s), paint("#357973")); k.drawArc(skia.Rect(X(a + 22), Y(-292), X(b - 22), Y(-216)), 0, 360, False, paint("#1F4C49", 0.6, stroke=5 * s))
        for a in (-360, 370):
            k.drawRect(skia.Rect(X(a - 16), Y(-24), X(a + 16), Y(18)), paint("#5A3320"))
        k.drawPath(path(("M", X(190), Y(-400)), ("L", X(320), Y(-370)), ("L", X(290), Y(-235)), ("L", X(165), Y(-262)), ("Z",)), paint("#E2A63A")); k.drawPath(path(("M", X(205), Y(-385)), ("L", X(305), Y(-248))), paint("#B5533C", stroke=9 * s))
    cutout(c, sofa, border=6, shadow=(8, 12))
    if sign:
        u = sign_up
        cutout(c, lambda k: board(k, X(345), Y(-655 - 40 * u), 0.9 * s, sign_text), border=5, shadow=(6, 9))

    def body(k):
        k.drawRRect(rr(X(-640), Y(-150), X(-470), Y(-112), 14 * s), paint("#8F4F2C")); k.drawRRect(rr(X(-650), Y(-176), X(-460), Y(-140), 20 * s), paint("#D9A441"))
        for a, b in ((-620, -636), (-490, -474)):
            k.drawLine(X(a), Y(-112), X(b), Y(14), paint("#6B3820", stroke=16 * s))
        # saree legs, folds, gold border, crossed feet
        lg = path(("M", X(60), Y(-250)), ("C", X(-120), Y(-300), X(-330), Y(-262), X(-500), Y(-236)), ("L", X(-508), Y(-160)), ("C", X(-300), Y(-150), X(-120), Y(-110), X(90), Y(-100)), ("Z",))
        k.drawPath(lg, paint("#B8322A")); halftone(k, lg, "#5E1410", 0.25, step=14)
        for i in range(4):
            k.drawPath(path(("M", X(-40 - i * 26), Y(-250 + i * 26)), ("C", X(-190), Y(-262 + i * 30), X(-330), Y(-236 + i * 22), X(-490), Y(-218 + i * 16))), paint("#8E221C", 0.75, stroke=5 * s))
        k.drawPath(path(("M", X(-470), Y(-240)), ("L", X(-508), Y(-236)), ("L", X(-514), Y(-160)), ("L", X(-474), Y(-158)), ("Z",)), paint("#E2A63A"))
        for ox, oy, ro in ((-540, -196, -14), (-548, -236, 8)):
            k.save(); k.translate(X(ox), Y(oy)); k.rotate(ro)
            k.drawPath(path(("M", 44 * s, -20 * s), ("C", 0, -30 * s, -30 * s, -62 * s, -48 * s, -56 * s), ("C", -66 * s, -48 * s, -52 * s, 10 * s, -34 * s, 22 * s), ("L", 44 * s, 24 * s), ("Z",)), paint(MK))
            for i in range(5):
                k.drawCircle((-52 + i * 3) * s, (-52 + i * 14) * s, (8 - i * 0.6) * s, paint(MKL))
            k.drawLine(30 * s, -20 * s, 30 * s, 22 * s, paint("#D9DEE2", stroke=8 * s)); k.restore()
        # torso: blouse, pallu
        k.drawPath(path(("M", X(-90), Y(-425)), ("C", X(-60), Y(-462), X(120), Y(-462), X(150), Y(-420)), ("L", X(168), Y(-130)), ("L", X(-100), Y(-130)), ("Z",)), paint("#8E221C"))
        k.drawPath(path(("M", X(20), Y(-455)), ("C", X(110), Y(-460), X(160), Y(-430), X(170), Y(-390)), ("L", X(180), Y(-110)), ("L", X(-90), Y(-110)), ("C", X(20), Y(-220), X(60), Y(-330), X(20), Y(-455)), ("Z",)), paint("#C93A30"))
        k.drawPath(path(("M", X(20), Y(-455)), ("C", X(60), Y(-330), X(20), Y(-220), X(-90), Y(-110))), paint("#E2A63A", stroke=18 * s))
        limb(k, ((X(25), Y(-500)), (X(25), Y(-470)), (X(28), Y(-440))), 74 * s, 84 * s, MKD)
    cutout(c, body, border=5, shadow=(5, 8))
    cutout(c, lambda k: mum_head(k, X(22), Y(-560), 92 * s, t, look=look, lid=lid, brow=brow, mouth=mouth), border=5, shadow=(4, 7))
    ny = -345 + 95 * lower

    def paper_(k):
        for sg in (-1, 1):
            limb(k, ((X(25 + sg * 105), Y(-395)), (X(25 + sg * 215), Y(-300)), (X(25 + sg * 205), Y(ny + 12))), 74 * s, 46 * s, "#8E221C" if False else MK, MKD)
            limb(k, ((X(25 + sg * 98), Y(-408)), (X(25 + sg * 150), Y(-372)), (X(25 + sg * 172), Y(-335))), 86 * s, 78 * s, "#8E221C")
        newspaper(k, X(25), Y(ny), 430 * s, 270 * s)
        for sg in (-1, 1):
            for i in range(4):
                k.drawRRect(rr(X(25 + sg * 214 - (0 if sg > 0 else 0) - 26), Y(ny - 26 + i * 19), X(25 + sg * 214 + 26), Y(ny - 10 + i * 19), 8 * s), paint(MK if i % 2 else MKL))
            for i in range(3):
                k.drawArc(skia.Rect(X(25 + sg * 208 - 24), Y(ny + 60 + i * 9), X(25 + sg * 208 + 24), Y(ny + 78 + i * 9)), 0, 180, False, paint(["#E2A63A", "#2E8B57", "#E2A63A"][i], stroke=6 * s))
    cutout(c, paper_, border=5, shadow=(5, 9))
    # tea on a side table

    def tea(k):
        k.drawRRect(rr(X(455), Y(-185), X(585), Y(-160), 8 * s), paint("#8F4F2C")); k.drawLine(X(520), Y(-160), X(520), Y(10), paint("#6B3820", stroke=18 * s))
        k.drawPath(path(("M", X(485), Y(-255)), ("L", X(555), Y(-255)), ("L", X(545), Y(-186)), ("L", X(495), Y(-186)), ("Z",)), paint("#F4F1E8")); k.drawOval(skia.Rect(X(485), Y(-263), X(555), Y(-247)), paint("#9C5A2C"))
        k.drawArc(skia.Rect(X(540), Y(-245), X(575), Y(-205)), -80, 200, False, paint("#F4F1E8", stroke=9 * s))
    if s < 1.25:
        cutout(c, tea, border=4, shadow=(4, 7))
        for i in range(3):
            ph = (t * 0.35 + i / 3) % 1
            c.drawCircle(X(520) + math.sin(t * 2 + i * 2) * 10, Y(-275 - ph * 90), 9 + 12 * ph, paint("#FFFFFF", 0.4 * (1 - ph)))


def son_curtain(c, t, x, y, s, walk=0.0, mouth="shut", look=(0.9, 0.1), arm=0.0):
    """Out of the bathroom in the only thing he could find: the shower curtain, rings and all."""
    dx, dy, _ = jit("sonc", t, 1.2)
    st = math.sin(walk * math.pi * 2)
    bob = abs(st) * 12 * s

    def d(k):
        k.save(); k.translate(x + dx, y + dy - bob); k.scale(s, s)
        for sg in (-1, 1):
            f = sg * st * 46
            limb(k, ((sg * 44, -260), (sg * 48 + f * 0.6, -140), (sg * 44 + f, -26 + bob / s)), 74, 46, SK if sg < 0 else SKD, SKD)
            k.drawPath(path(("M", sg * 44 + f - 24, -30 + bob / s), ("L", sg * 44 + f + 22, -30 + bob / s), ("C", sg * 44 + f + 70, -22 + bob / s, sg * 44 + f + 78, 4 + bob / s, sg * 44 + f + 66, 6 + bob / s), ("L", sg * 44 + f - 26, 6 + bob / s), ("Z",)), paint(SK if sg < 0 else SKD))
        limb(k, ((-112, -560), (-190, -470), (-70, -452)), 66, 46, SKD)
        k.drawPath(path(("M", -128, -590), ("C", -100, -640, 100, -640, 130, -588), ("L", 120, -450), ("L", -120, -450), ("Z",)), paint(SK))
        k.drawPath(path(("M", -78, -606), ("Q", -30, -590, 0, -604), ("Q", 34, -590, 80, -606)), paint(SKD, 0.5, stroke=6))
        sw = math.sin(t * 5) * 10
        cu = path(("M", -140, -510), ("C", -60, -486, 60, -486, 142, -512), ("C", 150, -400, 168 + sw, -260, 176 + sw, -170), ("Q", 120 + sw, -140, 70 + sw, -168), ("Q", 20, -138, -40, -168), ("Q", -100, -140, -168 + sw, -172), ("C", -160, -280, -150, -400, -140, -510), ("Z",))
        k.drawPath(cu, paint("#F4D35E")); k.save(); k.clipPath(cu, doAntiAlias=True)
        for i in range(8):
            for j in range(7):
                k.drawCircle(-180 + i * 54 + (27 if j % 2 else 0), -500 + j * 56, 14, paint("#E4572E"))
        for i in range(5):
            k.drawPath(path(("M", -110 + i * 55, -500), ("Q", -120 + i * 60 + sw, -330, -130 + i * 66 + sw, -150)), paint("#B98A1E", 0.45, stroke=8))
        k.restore()
        for i in range(6):
            k.drawCircle(-122 + i * 49, -512 + abs(i - 2.5) * -3 + 12, 11, paint("#8A8F98", stroke=6))
        limb(k, ((0, -680), (0, -640), (0, -608)), 82, 92, SK)
        ax, ay = 60 + 160 * arm, -470 - 170 * arm
        limb(k, ((116, -566), (196 + 30 * arm, -500), (ax, ay)), 68, 46, SK, SKD)
        if arm > 0.3:
            hand(k, ax + 4, ay - 14, 32, 25, SK, SKD)
        else:
            hand(k, ax - 6, ay, 32, 200, SK, SKD, grip=True)
        son_head(k, 0, -760, 98, t, mouth=mouth, look=look, rot=3 * math.sin(t * 2))
        k.restore()
    cutout(c, d, border=6, shadow=(7, 10))
    for i in range(5):
        ph = (t * 0.9 + i * 0.23) % 1.0
        drip(c, x + (-120 + i * 60) * s, y - (520 - 500 * ph) * s, 0.9, 0.9 * (1 - ph * 0.4))


def dad(c, x, y, s, t, key="dad", mouth="shut", look=(0, 0), arms=("down", "down"), apron=True, flip=1, dark=0.0,
        shirt="#5C86A8", check=True, trousers="#4B4F63", glasses=False, grey=True, tie=None, legs=True):
    """The father: check shirt, moustache, greying sides, her apron. (x, y) = feet. arms: down | up | hold | ask."""
    dx, dy, _ = jit(key, t, 1.2)

    def d(k):
        k.save(); k.translate(x + dx, y + dy); k.scale(s * flip, s)
        for sg in (-1, 1):
            limb(k, ((sg * 38, -300), (sg * 44, -160), (sg * 42, -26)), 84, 62, trousers, "#1E2130")
            k.drawPath(path(("M", sg * 42 - 30, -28), ("L", sg * 42 + 24, -28), ("C", sg * 42 + 62, -22, sg * 42 + 66, 2, sg * 42 + 58, 4), ("L", sg * 42 - 32, 4), ("Z",)), paint("#6B3820"))
        sh = path(("M", -118, -566), ("C", -90, -606, -46, -612, 0, -612), ("C", 46, -612, 92, -606, 120, -566), ("L", 112, -270), ("L", -110, -270), ("Z",))
        k.drawPath(sh, paint(shirt)); k.save(); k.clipPath(sh, doAntiAlias=True)
        for i in range(9 if check else 0):
            k.drawLine(-120 + i * 30, -620, -120 + i * 30, -260, paint("#E9EEF2", 0.45, stroke=4)); k.drawLine(-130, -600 + i * 38, 130, -600 + i * 38, paint("#2F4F6B", 0.4, stroke=4))
        k.drawRect(skia.Rect(60, -620, 130, -260), paint("#22384C", 0.22)); k.restore()
        k.drawPath(path(("M", -46, -612), ("L", 0, -560), ("L", 46, -612), ("L", 30, -634), ("L", -30, -634), ("Z",)), paint("#7FA3BF" if check else "#FBF7EC"))
        if tie:
            k.drawPath(path(("M", -14, -574), ("L", 14, -574), ("L", 24, -380), ("L", 0, -346), ("L", -24, -380), ("Z",)), paint(tie))
        limb(k, ((0, -690), (0, -650), (0, -612)), 80, 84, SKD)
        if apron:
            ap = path(("M", -62, -520), ("L", 62, -520), ("C", 70, -440, 104, -420, 112, -400), ("L", 104, -190), ("Q", 0, -170, -104, -190), ("L", -112, -400), ("C", -104, -420, -70, -440, -62, -520), ("Z",))
            k.drawPath(ap, paint("#D9534F")); k.drawPath(path(("M", -58, -518), ("L", -34, -612)), paint("#B23A36", stroke=10)); k.drawPath(path(("M", 58, -518), ("L", 34, -612)), paint("#B23A36", stroke=10))
            for i in range(4):
                for j in range(4):
                    k.drawCircle(-66 + i * 44 + (j % 2) * 10, -470 + j * 74, 8, paint("#FBE3D6"))
            k.drawRRect(rr(-52, -350, 52, -262, 12), paint("#B23A36"))
        for sg, a in zip((-1, 1), arms):
            sx = sg * 112
            p = {"down": ((sx, -552), (sx + sg * 48, -430), (sx + sg * 26, -318)), "up": ((sx, -552), (sx + sg * 110, -520), (sx + sg * 92, -676)),
                 "hold": ((sx, -552), (sx + sg * 70, -440), (sg * 46, -424)), "ask": ((sx, -552), (sx + sg * 60, -420), (sx + sg * 150, -470))}[a]
            limb(k, p, 70, 44, SK, SKD); limb(k, (p[0], ((p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2), ((p[0][0] + 2 * p[1][0] + p[2][0]) / 4 * 0.6 + p[0][0] * 0.4, (p[0][1] + 2 * p[1][1] + p[2][1]) / 4 * 0.6 + p[0][1] * 0.4)), 80, 72, shirt)
            hx, hy = p[2]
            hand(k, hx, hy + (10 if a == "down" else -8), 30, {"down": 180, "up": sg * 12, "hold": -sg * 70, "ask": sg * 60}[a], SK, SKD)
        k.save(); k.scale(1, 1); son_head(k, 0, -766, 96, t, mouth=mouth, look=look, foamy=False, dad=grey, rot=2 * math.sin(t * 2), age=50)
        if glasses:
            for sg in (-1, 1):
                k.drawCircle(sg * 36, -774, 27, paint("#22181C", stroke=6))
            k.drawLine(-9, -774, 9, -774, paint("#22181C", stroke=6))
        k.restore()
        k.restore()
    cutout(c, d, border=6, shadow=(6, 9))


def mum_stand(c, x, y, s, t, key="mumk", mouth="smirk", look=(-0.6, 0.1), arm=0.0, brow=0.03):
    """The same mother, standing: full saree, pleats, pallu, bangles. arm 0..1 reaches out to the left with something."""
    dx, dy, _ = jit(key, t, 1.2)
    s = s * 0.5

    def d(k):
        k.save(); k.translate(x + dx, y + dy); k.scale(s, s)
        for sg in (-1, 1):
            k.drawOval(skia.Rect(sg * 40 - 38, -22, sg * 40 + 34, 8), paint(MK))
        sk = path(("M", -104, -390), ("C", -140, -250, -150, -120, -152, -12), ("Q", 0, 14, 152, -12), ("C", 150, -120, 140, -250, 106, -390), ("Z",))
        k.drawPath(sk, paint("#C93A30")); halftone(k, sk, "#5E1410", 0.22, step=18)
        for i in range(6):
            k.drawPath(path(("M", -34 + i * 13, -386), ("Q", -46 + i * 18, -200, -58 + i * 23, -10)), paint("#8E221C", 0.8, stroke=6))
        k.drawPath(path(("M", -152, -22), ("Q", 0, 6, 152, -22)), paint("#E2A63A", stroke=24))
        k.drawPath(path(("M", -112, -596), ("C", -80, -640, 80, -640, 114, -596), ("L", 106, -380), ("L", -104, -380), ("Z",)), paint("#8E221C"))
        limb(k, ((0, -716), (0, -676), (0, -636)), 76, 84, MKD)
        limb(k, ((108, -580), (176, -480), (70, -424)), 64, 42, MK, MKD); limb(k, ((104, -588), (134, -556), (146, -520)), 78, 70, "#8E221C"); hand(k, 62, -420, 28, -80, MK, MKD)
        k.drawPath(path(("M", 30, -636), ("C", 96, -640, 120, -610, 122, -580), ("L", 112, -360), ("L", -110, -372), ("C", -40, -440, 40, -520, 30, -636), ("Z",)), paint("#C93A30"))
        k.drawPath(path(("M", 30, -636), ("C", 40, -520, -40, -440, -110, -372)), paint("#E2A63A", stroke=20))
        ax, ay = -96 - 210 * arm, -400 - 90 * arm
        limb(k, ((-106, -580), (-176 - 40 * arm, -470), (ax, ay)), 64, 42, MK, MKD); limb(k, ((-102, -588), (-134, -556), (-148, -520)), 78, 70, "#8E221C")
        for i in range(3):
            k.drawCircle(ax + 14 + i * 9, ay + 2 + i * 2, 24, paint(["#E2A63A", "#2E8B57", "#E2A63A"][i], stroke=6))
        hand(k, ax - 6, ay - 4, 28, -80, MK, MKD)
        mum_head(k, 0, -790, 96, t, look=look, lid=0.28, brow=brow, mouth=mouth)
        k.restore()
    cutout(c, d, border=6, shadow=(6, 9))


def fever_scene(c, t, x, y, s, w=W, h=H):
    """3 AM: a child in bed, the mother beside him with a wet cloth."""
    c.drawRect(skia.Rect(0, 0, w, h), paint("#27304A"))
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, w, h)), "#0E1424", 0.3, step=28)
    c.drawCircle(x + 330 * s, y - 560 * s, 210 * s, paint("#FFD54A", 0.18))
    cutout(c, lambda k: (k.drawRRect(rr(x + 280 * s, y - 640 * s, x + 380 * s, y - 540 * s, 20), paint("#F2CC8F")), k.drawLine(x + 330 * s, y - 540 * s, x + 330 * s, y - 330 * s, paint("#6B3F1D", stroke=12 * s))), border=4)
    mum_stand(c, x + 150 * s, y + 40 * s, 1.75 * s, t, key="fvm", mouth="flat", look=(-0.7, 0.8), arm=0.9, brow=0.1)
    dx, dy, _ = jit("fv", t, 1.5)

    def bed(k):
        k.drawRRect(rr(x - 560 * s, y - 330 * s, x - 510 * s, y + 60 * s, 12), paint("#6B3F1D"))
        k.drawRRect(rr(x - 530 * s, y - 130 * s, x + 90 * s, y + 20 * s, 24), paint("#EFE6D2"))
        k.drawRRect(rr(x - 510 * s, y - 200 * s, x - 330 * s, y - 110 * s, 36), paint("#FFFFFF"))
        k.drawCircle(x - 400 * s, y - 190 * s, 62 * s, paint("#1B1030")); k.drawCircle(x - 394 * s, y - 180 * s, 55 * s, paint("#C2714F"))
        k.drawRect(skia.Rect(x - 446 * s, y - 226 * s, x - 342 * s, y - 196 * s), paint("#BFE3EC"))
        k.drawRRect(rr(x - 330 * s, y - 190 * s, x + 80 * s, y - 20 * s, 50), paint("#3D5A80"))
    cutout(c, bed, border=6, shadow=(5, 8))
    cutout(c, lambda k: (k.drawCircle(x - 200 * s, y - 640 * s, 84 * s, paint("#F4EFE3")), k.drawLine(x - 200 * s, y - 640 * s, x - 146 * s, y - 640 * s, paint(INK, stroke=9)), k.drawLine(x - 200 * s, y - 640 * s, x - 200 * s, y - 706 * s, paint(INK, stroke=6))), border=5)
    type_text(c, "3 AM", x - 200 * s, y - 520 * s, 48 * s, 1.0, color="#F4EFE3")


def fair(fn):
    """Draw fn with Icelandic colouring (fair skin, light-brown hair)."""
    g = globals(); keep = g["SK"], g["SKD"], g["HAIR"]
    g["SK"], g["SKD"], g["HAIR"] = "#EBC0A0", "#C48F70", "#8A5E34"
    try:
        fn()
    finally:
        g["SK"], g["SKD"], g["HAIR"] = keep


def kid(c, x, y, s, t, key, cloth="#C0392B", girl=False, look=(0, 0), hop=0.0):
    """A small child with a proper face (x, y = feet)."""
    dx, dy, _ = jit(key, t, 1.2)

    def d(k):
        k.save(); k.translate(x + dx, y + dy - hop); k.scale(s, s)
        for sg in (-1, 1):
            limb(k, ((sg * 26, -120), (sg * 28, -70), (sg * 27, -14)), 42, 34, "#3D4A63", "#1E2130")
            k.drawOval(skia.Rect(sg * 30 - 26, -20, sg * 30 + 26, 6), paint("#6B3820"))
            up = sg > 0
            limb(k, ((sg * 56, -262), (sg * 100, -230 if not up else -270), (sg * (92 if not up else 118), -160 if not up else -360)), 36, 28, cloth)
            k.drawCircle(sg * (92 if not up else 118), -150 if not up else -372, 18, paint(SK))
        b = path(("M", -60, -282), ("Q", 0, -304, 60, -282), ("L", 74 if girl else 60, -100), ("L", -74 if girl else -60, -100), ("Z",))
        k.drawPath(b, paint(cloth)); halftone(k, b, "#000000", 0.16, step=14)
        if girl:
            for sg in (-1, 1):
                k.drawPath(path(("M", sg * 66, -400), ("C", sg * 118, -390, sg * 120, -310, sg * 96, -270), ("C", sg * 80, -300, sg * 76, -340, sg * 60, -360), ("Z",)), paint(HAIR))
        son_head(k, 0, -366, 80, t, mouth="shout", look=look, foamy=False, age=7, rot=4 * math.sin(t * 4 + x), wide=1.2)
        k.restore()
    cutout(c, d, border=6, shadow=(5, 8))


def wake_scene(c, t, w=W, h=H, z=1.0, cx=960, gy=1010, clock=(-60, -720)):
    """7:00 on the clock. "Get up, it's nine o'clock!" """
    c.drawRect(skia.Rect(0, 0, w, h), paint("#F2C879")); halftone(c, skia.Path().addRect(skia.Rect(0, 0, w, h)), "#D99A3A", 0.22, step=30)
    c.save(); c.translate(cx, gy); c.scale(z, z)
    c.drawRect(skia.Rect(-3000, -70, 3000, 3000), paint("#8B5A32"))
    ring = 5 * math.sin(t * 60)
    # wall clock, seven sharp
    c.save(); c.translate(*clock); c.rotate(ring)
    cutout(c, lambda k: (k.drawCircle(0, 0, 120, paint("#FDFCF7")), k.drawCircle(0, 0, 120, paint("#8E2A20", stroke=16))), border=6)
    for i in range(12):
        a = i * math.pi / 6; c.drawLine(92 * math.sin(a), -92 * math.cos(a), 104 * math.sin(a), -104 * math.cos(a), paint(INK, stroke=6))
    c.drawLine(0, 0, 0, -78, paint(INK, stroke=9)); a = 7 * math.pi / 6; c.drawLine(0, 0, 54 * math.sin(a), -54 * math.cos(a), paint(INK, stroke=13)); c.restore()
    # bed, blanket lump, one foot out
    cutout(c, lambda k: (k.drawRect(skia.Rect(-700, -400, -660, 0), paint("#6B3F1D")), k.drawRect(skia.Rect(-660, -170, 60, -30), paint("#F4EFE3")), k.drawRect(skia.Rect(30, -200, 70, 0), paint("#6B3F1D"))), border=6)
    lump = 8 * math.sin(t * 2.2)
    cutout(c, lambda k: k.drawRRect(rr(-640, -240, -430, -150, 40), paint("#FBF7EC")), border=5)
    c.save(); c.translate(-520, -262); c.rotate(-82)
    cutout(c, lambda k: son_head(k, 0, 0, 78, 0.5, mouth="shut", look=(0, 0.8), foamy=False, age=15), border=5); c.restore()
    b = path(("M", -480, -60), ("C", -500, -330 - lump, -330, -350 - lump, -200, -280), ("C", -80, -250, 10, -260, 40, -190), ("L", 40, -60), ("Z",))
    cutout(c, lambda k: (k.drawPath(b, paint("#3D6B8C")), halftone(k, b, "#17324A", 0.25, step=18)), border=6)
    c.restore()
    c.save(); c.translate(cx, gy); c.scale(z, z)
    mum_stand(c, 420, 20, 1.95, t, key="wk", mouth="talk", look=(-0.8, 0.3), arm=0.6 + 0.4 * abs(math.sin(t * 7)), brow=0.07); c.restore()
