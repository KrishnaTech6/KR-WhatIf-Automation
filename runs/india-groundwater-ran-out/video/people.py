"""The mother from "What If Every Mother in India Went on Strike?" (approved by Krishna), without the paper outline."""
import math

import skia
from art import *  # noqa: F401,F403

MK, MKD, MKL = "#AD7048", "#8A5234", "#C68C62"
HAIR = "#1E1722"


def rr(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)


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
    if mouth == "shout":
        o = 0.6 + 0.4 * abs(math.sin(t * 9))
        m = path(("M", -0.3 * r, 0.5 * r), ("Q", 0, 0.4 * r, 0.3 * r, 0.5 * r), ("Q", 0.34 * r, (0.62 + 0.3 * o) * r, 0, (0.68 + 0.28 * o) * r), ("Q", -0.34 * r, (0.62 + 0.3 * o) * r, -0.3 * r, 0.5 * r), ("Z",))
        k.drawPath(m, paint("#4A1418")); k.save(); k.clipPath(m, doAntiAlias=True); k.drawRect(skia.Rect(-0.24 * r, 0.42 * r, 0.24 * r, 0.55 * r), paint("#FFFFFF")); k.drawOval(skia.Rect(-0.2 * r, 0.76 * r, 0.2 * r, 1.08 * r), paint("#D0605E")); k.restore()
    elif mouth == "sad":
        k.drawPath(path(("M", -0.2 * r, 0.7 * r), ("Q", 0, 0.56 * r, 0.2 * r, 0.7 * r)), paint("#7A2E2A", stroke=0.06 * r))
    elif mouth == "smirk":
        k.drawPath(path(("M", -0.2 * r, 0.64 * r), ("Q", 0.05 * r, 0.72 * r, 0.27 * r, 0.54 * r)), paint("#7A2E2A", stroke=0.065 * r))
    elif mouth == "talk":
        o = abs(math.sin(t * 11))
        k.drawOval(skia.Rect(-0.17 * r, (0.62 - 0.05 * o) * r, 0.17 * r, (0.68 + 0.12 * o) * r), paint("#6A1F22"))
    else:
        k.drawPath(path(("M", -0.2 * r, 0.64 * r), ("Q", 0, 0.66 * r, 0.2 * r, 0.63 * r)), paint("#7A2E2A", stroke=0.06 * r))
    k.restore()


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


def mum_half(c, x, y, s, t, mouth="shout", look=(0.8, 0.2), lid=0.05, brow=0.1, left="cup", right="point", rot=0):
    """The mother from the waist up; (x, y) = waist. left/right: cup (at her mouth) | point | hip | rest."""
    c.save(); c.translate(x, y + (3 * math.sin(t * 9) if mouth == "shout" else 0)); c.scale(s, s); k = c
    k.drawPath(path(("M", -150, -330), ("C", -110, -392, 110, -392, 152, -330), ("L", 140, 20), ("L", -140, 20), ("Z",)), hgrad(-150, 152, ["#7A1A15", "#9C2A22", "#7A1A15"]))
    limb(k, ((0, -450), (0, -410), (0, -372)), 84, 96, MKD)
    k.drawPath(path(("M", 34, -374), ("C", 120, -384, 160, -340, 160, -300), ("L", 150, 20), ("L", -146, 20), ("C", -40, -80, 50, -210, 34, -374), ("Z",)), hgrad(-146, 160, ["#A92C24", "#D8453A", "#B3322A"]))
    k.drawPath(path(("M", 34, -374), ("C", 50, -210, -40, -80, -146, 20)), paint("#E2A63A", stroke=22))
    J = {"cup": lambda g: ((g * 138, -318), (g * 262, -150), (g * 118, -430)), "point": lambda g: ((g * 138, -318), (g * 230, -160), (g * 372, -262)),
         "hip": lambda g: ((g * 138, -318), (g * 290, -170), (g * 150, -60)), "rest": lambda g: ((g * 138, -318), (g * 210, -130), (g * 120, -10))}
    def arm(g, pose):
        a, b, e = J[pose](g); limb(k, (a, b, e), 82, 50, MK, MKD); sl = tuple(a[i] + (b[i] - a[i]) * 0.42 for i in (0, 1)); limb(k, (a, ((a[0] + sl[0]) / 2 + g * 5, (a[1] + sl[1]) / 2), sl), 100, 88, "#8E221C")
        d = math.degrees(math.atan2(e[1] - b[1], e[0] - b[0])); u = (math.cos(math.radians(d)), math.sin(math.radians(d)))
        for i in range(3):
            q = 34 + i * 12; k.save(); k.translate(e[0] - u[0] * q, e[1] - u[1] * q); k.rotate(d); k.drawOval(skia.Rect(-7, -30, 7, 30), paint(["#E2A63A", "#2E8B57", "#E2A63A"][i], stroke=7)); k.restore()
        hand(k, e[0], e[1], 33, d, MK, MKD)
    arm(1, right)
    if left != "cup":
        arm(-1, left)
    mum_head(k, 0, -532, 122, t, look=look, lid=lid, brow=brow, mouth=mouth, rot=rot)
    if left == "cup":
        arm(-1, left)
    c.restore()
