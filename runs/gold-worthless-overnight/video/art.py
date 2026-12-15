"""Topic art for 'What If Gold Became Worthless Overnight?' (collage style; people/buildings reused from earlier runs).
Every drawing takes (c, x, y, s, t, ...) and draws itself as a cut-out with its own stop-motion jitter."""
import math
import skia
from krwi.lib import *  # noqa: F401,F403
from krwi.art import *  # noqa: F401,F403

SEPIA = "#C9A97A"
SKIN = ["#8D5A3B", "#A8704A", "#7A4A2E", "#B07D52"]
CLOTH = ["#2F5D8A", "#C0392B", "#2E8B57", "#E07A1F", "#6C3483", "#D4A017", "#3D5A80", "#A33B2B"]
GREY_HAIR = "#D9D4CC"


def rr(x0, y0, x1, y1, r):
    return skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)


def _j(key, t, x, y, amt=3.0):
    dx, dy, a = jit(key, t, amt)
    return x + dx, y + dy, a


def headline(c, s, x, y, size, p, seed=2, rot=-2, color="#F4EFE3", ink=INK):
    f = font("extrabold", size)
    w = text_w(s, f)
    torn_strip(c, x, y, w + size * 1.6, size * 1.9, seed=seed, color=color, rot=rot)
    type_text(c, s, x, y, size, p, color=ink)


def CamC(c, zoom=1.0, cx=W / 2, cy=H / 2, t=0.0):
    """Cam that never shows past the frame edge: the centre is clamped for the current zoom."""
    mx, my = (W / 2) * (1 - 1 / max(zoom, 1.0)), (H / 2) * (1 - 1 / max(zoom, 1.0))
    return Cam(c, zoom, clamp(cx, W / 2 - mx, W / 2 + mx), clamp(cy, H / 2 - my, H / 2 + my), t=t)


# ---------------------------------------------------------------- people
def figure(k, x, y, s, i=0, old=False, child=False, female=False, cloth=None, mono=None):
    """One faceless paper person drawn on k (feet at x, y). mono = a single colour for sepia / silhouettes."""
    if child:
        s = s * 0.62
    skin = ("#8C6E50" if mono else SKIN[i % len(SKIN)])
    cl = (["#4E3B28", "#6A503A", "#5C452F"][i % 3] if mono else (cloth or CLOTH[i % len(CLOTH)]))
    hair = mono or (GREY_HAIR if old else "#1B1030")
    leg = paint(mono or "#2A2A33", stroke=24 * s)
    k.drawLine(x - 13 * s, y - 115 * s, x - 13 * s, y, leg)
    k.drawLine(x + 13 * s, y - 115 * s, x + 13 * s, y, leg)
    if female:
        body = skia.Path(); body.moveTo(x - 44 * s, y - 275 * s); body.lineTo(x + 44 * s, y - 275 * s)
        body.lineTo(x + 74 * s, y - 95 * s); body.lineTo(x - 74 * s, y - 95 * s); body.close()
        k.drawRRect(rr(x - 44 * s, y - 350 * s, x + 44 * s, y - 250 * s, 30 * s), paint(hair))
        k.drawPath(body, paint(cl))
        if not mono:
            halftone(k, body, "#000000", 0.22, step=14)
    else:
        k.drawRRect(rr(x - 46 * s, y - 275 * s, x + 46 * s, y - 108 * s, 28 * s), paint(cl))
        if not mono:
            halftone(k, skia.Path().addRRect(rr(x - 46 * s, y - 275 * s, x + 46 * s, y - 108 * s, 28 * s)), "#000000", 0.22, step=14)
    k.drawCircle(x, y - 314 * s, 38 * s, paint(skin))
    k.drawCircle(x, y - 332 * s, 37 * s, paint(hair))
    k.drawCircle(x, y - 310 * s, 33 * s, paint(skin))
    if old and not mono:
        k.drawCircle(x, y - 352 * s, 17 * s, paint(hair)) if female else None
        # spectacles
        k.drawCircle(x - 13 * s, y - 310 * s, 9 * s, paint("#2A2A33", stroke=3 * s))
        k.drawCircle(x + 13 * s, y - 310 * s, 9 * s, paint("#2A2A33", stroke=3 * s))
    if old:
        k.drawLine(x + 52 * s, y - 180 * s, x + 62 * s, y, paint(mono or "#6B3F1D", stroke=9 * s))   # walking stick


def person(c, x, y, s, t, key="p", **kw):
    x, y, a = _j(key, t, x, y, 2.0)
    cutout(c, lambda k: figure(k, x, y, s, **kw), border=7, shadow=(5, 8))


def family_photo(c, x, y, s, t, adults, kids, sepia=False, key="photo", rot=-3.0, p=1.0, peel=0.0, old_rows=0):
    """A taped family photo: `adults` standing at the back, `kids` in front. sepia = the old one.
    old_rows = number of grey-haired adults (grandparents) in the back row. peel = the last kid fades/slides out."""
    x, y, a = _j(key, t, x, y, 2.5)
    if p <= 0:
        return
    w, h = 820 * s, 600 * s
    sc = 0.6 + 0.4 * ease_out(p)

    def d(k):
        k.save()
        k.translate(x, y); k.rotate(rot); k.scale(sc, sc); k.translate(-x, -y)
        k.drawRect(skia.Rect(x - w / 2 - 26 * s, y - h / 2 - 26 * s, x + w / 2 + 26 * s, y + h / 2 + 70 * s), paint("#F6F1E4"))
        bg = "#B89868" if sepia else "#8FB8C9"
        k.drawRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), paint(bg))
        if not sepia:
            k.drawRect(skia.Rect(x - w / 2, y + h / 6, x + w / 2, y + h / 2), paint("#C9B38A"))
        k.save(); k.clipRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2))
        mono = "#5A4632" if sepia else None
        back = adults
        for i in range(back):
            bx = x + (i - (back - 1) / 2) * min(150, (w - 120) / max(back, 1)) * s / s
            figure(k, bx, y + h / 2 - 40 * s, 0.95 * s, i=i + 1, old=i < old_rows, female=i % 2 == 1, mono=mono)
        for j in range(kids):
            kx = x + (j - (kids - 1) / 2) * min(118, (w - 80) / max(kids, 1))
            ky = y + h / 2 + 10 * s
            al = 1.0
            if j == kids - 1 and peel > 0:
                kx += 260 * peel * s
                ky += 120 * peel * s
            if al > 0:
                figure(k, kx, ky, 0.95 * s, i=j + 3, child=True, female=j % 2 == 0, mono=mono)
        k.restore()
        if sepia:
            halftone(k, skia.Path().addRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2)), "#3A2A18", 0.25, step=10)
        k.restore()
    cutout(c, d, border=4, shadow=(8, 12))
    tape(c, x - w * 0.42 * sc, y - h * 0.55 * sc, 150 * s, 46 * s, -22 + rot)
    tape(c, x + w * 0.42 * sc, y - h * 0.55 * sc, 150 * s, 46 * s, 20 + rot)


def baby(k, x, y, s, i=0):
    k.drawOval(skia.Rect(x - 40 * s, y - 60 * s, x + 40 * s, y + 30 * s), paint(["#F4EFE3", "#F7D6E0", "#D6E6F7"][i % 3]))
    k.drawCircle(x, y - 80 * s, 34 * s, paint(SKIN[i % 4]))


# ---------------------------------------------------------------- places and things
def kerala_house(c, x, y, s, t, locks=0.0, key="khouse"):
    """A big Kerala house: sloped tiled roof, four windows; `locks` (0-3) padlocks pop onto windows 2-4."""
    x, y, a = _j(key, t, x, y)

    def d(k):
        k.drawRect(skia.Rect(x - 380 * s, y - 330 * s, x + 380 * s, y), paint("#EFE2C4"))
        halftone(k, skia.Path().addRect(skia.Rect(x - 380 * s, y - 330 * s, x + 380 * s, y)), "#7A5A2A", 0.2)
        r = skia.Path(); r.moveTo(x - 460 * s, y - 310 * s); r.lineTo(x - 260 * s, y - 520 * s)
        r.lineTo(x + 260 * s, y - 520 * s); r.lineTo(x + 460 * s, y - 310 * s); r.close()
        k.drawPath(r, paint("#A9442E")); halftone(k, r, "#000000", 0.3, step=12)
        for i in range(4):
            wx = x + (-270 + i * 180) * s
            k.drawRect(skia.Rect(wx - 55 * s, y - 270 * s, wx + 55 * s, y - 140 * s), paint("#3C6E71" if i == 0 else "#2B2B33"))
            k.drawRect(skia.Rect(wx - 62 * s, y - 278 * s, wx + 62 * s, y - 262 * s), paint("#6B3F1D"))
        k.drawRect(skia.Rect(x - 50 * s, y - 120 * s, x + 50 * s, y), paint("#6B3F1D"))
        k.drawRect(skia.Rect(x - 420 * s, y, x + 420 * s, y + 24 * s), paint("#8B6B3A"))
    cutout(c, d)
    glow(c, x - 270 * s, y - 205 * s, 70 * s, "gold", 0.35)
    for i in range(3):
        q = ease_out(clamp(locks - i, 0, 1))
        if q > 0:
            padlock(c, x + (-90 + i * 180) * s, y - 200 * s, 0.8 * s * q, t, key=f"lk{i}")


def padlock(c, x, y, s, t, key="lock"):
    x, y, a = _j(key, t, x, y, 2.0)

    def d(k):
        k.drawArc(skia.Rect(x - 30 * s, y - 70 * s, x + 30 * s, y - 10 * s), 180, 180, False, paint("#8A8F98", stroke=12 * s))
        k.drawRRect(rr(x - 46 * s, y - 30 * s, x + 46 * s, y + 46 * s, 8 * s), paint("#D4A017"))
        k.drawCircle(x, y + 6 * s, 8 * s, paint("#3A2A10"))
    cutout(c, d, border=5, shadow=(4, 6))


def old_phone(c, x, y, s, t, ring=0.0, key="oldphone"):
    x, y, a = _j(key, t, x, y, 2.0)
    sh = math.sin(t * 50) * 6 * ring

    def d(k):
        k.drawRRect(rr(x - 150 * s, y - 70 * s, x + 150 * s, y + 90 * s, 30 * s), paint("#A33B2B"))
        halftone(k, skia.Path().addRRect(rr(x - 150 * s, y - 70 * s, x + 150 * s, y + 90 * s, 30 * s)), "#000000", 0.25)
        k.drawRRect(rr(x - 170 * s + sh, y - 130 * s, x + 170 * s + sh, y - 70 * s, 26 * s), paint("#7E2A1E"))
        k.drawCircle(x, y + 15 * s, 50 * s, paint("#F4EFE3"))
        for i in range(10):
            an = i / 10 * 2 * math.pi
            k.drawCircle(x + 34 * s * math.cos(an), y + 15 * s + 34 * s * math.sin(an), 6 * s, paint("#3A2A20"))
    cutout(c, d)
    if ring > 0:
        for i in range(3):
            r = 200 * s + i * 50 * s + (t * 120) % 50
            c.drawArc(skia.Rect(x - r, y - r - 60 * s, x + r, y + r - 60 * s), -60, 30, False, paint(RED_INK, 0.8 * ring, stroke=8))
            c.drawArc(skia.Rect(x - r, y - r - 60 * s, x + r, y + r - 60 * s), -150, 30, False, paint(RED_INK, 0.8 * ring, stroke=8))


def train(c, y, s, t, t0, brake=0.0, key="train", cars=14, speed=520):
    """A long paper train rolling left to right; `brake` (0-1) shows sparks under the wheels."""
    dx, dy, a = jit(key, t, 1.5)
    off = (t - t0) * speed * (1 - 0.55 * brake)
    k_len = 430 * s
    track = paint("#5A4632", stroke=10)
    c.drawLine(-50, y + 70 * s, W + 50, y + 70 * s, track)
    for i in range(30):
        tx = (i * 90 - off * 0.0) % (W + 100) - 50
        c.drawLine(tx, y + 62 * s, tx + 30, y + 86 * s, paint("#6B5A44", stroke=6))
    for i in range(cars):
        cx0 = -i * (k_len + 20 * s) + off - 100
        if cx0 > W + 50 or cx0 + k_len < -60:
            continue

        def d(k, cx0=cx0, i=i):
            colr = "#2F5D8A" if i else "#A33B2B"
            k.drawRRect(rr(cx0 + dx, y - 170 * s + dy, cx0 + k_len + dx, y + 40 * s + dy, 22 * s), paint(colr))
            k.drawRect(skia.Rect(cx0 + dx, y - 10 * s + dy, cx0 + k_len + dx, y + 10 * s + dy), paint("#F2B44C"))
            for wdx in range(5):
                wx = cx0 + 40 * s + wdx * 78 * s + dx
                k.drawRect(skia.Rect(wx, y - 130 * s + dy, wx + 50 * s, y - 70 * s + dy), paint("#F4EFE3"))
            for wh in (70, k_len / s - 70):
                k.drawCircle(cx0 + wh * s + dx, y + 50 * s + dy, 26 * s, paint("#2A2A33"))
        cutout(c, d, border=6, shadow=(4, 6))
        if brake > 0:
            for wh in (70, k_len / s - 70):
                for j in range(4):
                    ang = rng(i * 7 + j + int(t * 12), 3) * 1.2 + 3.4
                    sx, sy = cx0 + wh * s, y + 70 * s
                    c.drawLine(sx, sy, sx + math.cos(ang) * 50, sy + math.sin(ang) * 40, paint("gold", 0.9 * brake, stroke=4))


def desk_row(c, x, y, s, t, n, kids, key="desks"):
    """Rows of school desks; the first `kids` desks have a child behind them."""
    for i in range(n):
        dx = x + (i % 6 - 2.5) * 230 * s
        dy = y + (i // 6) * 210 * s
        if i < kids:
            person(c, dx, dy - 10 * s, 0.75 * s, t, key=f"{key}k{i}", i=i, child=True, female=i % 2 == 0)

        def d(k, dx=dx, dy=dy):
            k.drawRect(skia.Rect(dx - 90 * s, dy - 80 * s, dx + 90 * s, dy - 60 * s), paint("#8B5A2B"))
            k.drawLine(dx - 80 * s, dy - 60 * s, dx - 80 * s, dy + 10 * s, paint("#5A3A1B", stroke=8 * s))
            k.drawLine(dx + 80 * s, dy - 60 * s, dx + 80 * s, dy + 10 * s, paint("#5A3A1B", stroke=8 * s))
        cutout(c, d, border=5, shadow=(4, 6))


def bell(c, x, y, s, t, swing=0.0, key="bell"):
    x, y, a = _j(key, t, x, y, 1.5)
    ang = math.sin(t * 9) * 18 * swing

    def d(k):
        k.save(); k.translate(x, y); k.rotate(ang)
        b = skia.Path(); b.moveTo(-90 * s, 120 * s); b.cubicTo(-90 * s, -40 * s, -40 * s, -110 * s, 0, -110 * s)
        b.cubicTo(40 * s, -110 * s, 90 * s, -40 * s, 90 * s, 120 * s); b.close()
        k.drawPath(b, paint("#D4A017")); halftone(k, b, "#5A3A00", 0.3, step=12)
        k.drawRect(skia.Rect(-110 * s, 110 * s, 110 * s, 135 * s), paint("#B8860B"))
        k.drawCircle(0, 150 * s, 22 * s, paint("#6B4A00"))
        k.drawRect(skia.Rect(-10 * s, -150 * s, 10 * s, -110 * s), paint("#5A3A1B"))
        k.restore()
    cutout(c, d)


def building(c, x, y, s, t, kind="hospital", key="bld"):
    x, y, a = _j(key, t, x, y)

    def d(k):
        k.drawRect(skia.Rect(x - 220 * s, y - 420 * s, x + 220 * s, y), paint("#F4EFE3" if kind == "hospital" else "#E8C27A"))
        halftone(k, skia.Path().addRect(skia.Rect(x - 220 * s, y - 420 * s, x + 220 * s, y)), "#7A5A2A", 0.18)
        for r in range(3):
            for cc in range(3):
                k.drawRect(skia.Rect(x + (-170 + cc * 120) * s, y + (-380 + r * 100) * s, x + (-110 + cc * 120) * s, y + (-320 + r * 100) * s), paint("#5C8FB0"))
        if kind == "hospital":
            k.drawRect(skia.Rect(x - 20 * s, y - 520 * s, x + 20 * s, y - 430 * s), paint("#C0392B"))
            k.drawRect(skia.Rect(x - 45 * s, y - 495 * s, x + 45 * s, y - 455 * s), paint("#C0392B"))
        elif kind == "school":
            r2 = skia.Path(); r2.moveTo(x - 250 * s, y - 410 * s); r2.lineTo(x, y - 540 * s); r2.lineTo(x + 250 * s, y - 410 * s); r2.close()
            k.drawPath(r2, paint("#A33B2B"))
            k.drawCircle(x, y - 450 * s, 34 * s, paint("#F4EFE3"))
            k.drawLine(x, y - 450 * s, x, y - 472 * s, paint(INK, stroke=4 * s)); k.drawLine(x, y - 450 * s, x + 16 * s, y - 450 * s, paint(INK, stroke=4 * s))
        k.drawRect(skia.Rect(x - 45 * s, y - 110 * s, x + 45 * s, y), paint("#4A3020"))
    cutout(c, d)


def balance(c, x, y, s, t, tilt, key="scale"):
    """A paper balance: tilt > 0 = the right pan goes down."""
    x, y, a = _j(key, t, x, y, 1.5)
    ang = 14 * tilt
    L = 420 * s
    lx, ly = x - L * math.cos(math.radians(ang)), y - 260 * s - L * math.sin(math.radians(ang))
    rx, ry = x + L * math.cos(math.radians(ang)), y - 260 * s + L * math.sin(math.radians(ang))

    def d(k):
        k.drawRect(skia.Rect(x - 16 * s, y - 260 * s, x + 16 * s, y + 160 * s), paint("#6B3F1D"))
        k.drawRect(skia.Rect(x - 140 * s, y + 140 * s, x + 140 * s, y + 175 * s), paint("#6B3F1D"))
        k.drawLine(lx, ly, rx, ry, paint("#8B5A2B", stroke=20 * s))
        for (px, py) in ((lx, ly), (rx, ry)):
            k.drawLine(px, py, px - 110 * s, py + 170 * s, paint("#5A4632", stroke=4))
            k.drawLine(px, py, px + 110 * s, py + 170 * s, paint("#5A4632", stroke=4))
            k.drawArc(skia.Rect(px - 150 * s, py + 120 * s, px + 150 * s, py + 230 * s), 0, 180, True, paint("#C9A060"))
    cutout(c, d)
    return (lx, ly + 170 * s), (rx, ry + 170 * s)


def skyline(c, x, y, s, t, city="delhi", key="sky"):
    x, y, a = _j(key, t, x, y, 2.0)

    def d(k):
        base = "#3D5A80" if city == "delhi" else "#6C3483"
        hs = [260, 340, 200, 420, 300, 240, 380, 220] if city == "delhi" else [380, 300, 460, 260, 340, 420, 280, 320]
        for i, h in enumerate(hs):
            bx = x - 400 * s + i * 100 * s
            k.drawRect(skia.Rect(bx, y - h * s, bx + 90 * s, y), paint(base, 0.85 + 0.15 * (i % 2)))
            for r in range(int(h / 60)):
                k.drawRect(skia.Rect(bx + 20 * s, y - h * s + 30 * s + r * 60 * s, bx + 36 * s, y - h * s + 50 * s + r * 60 * s), paint("#F2D06B", 0.8))
        if city == "delhi":
            # India Gate-like arch silhouette in front
            k.drawRect(skia.Rect(x - 110 * s, y - 330 * s, x + 110 * s, y), paint("#C79A5C"))
            k.drawRect(skia.Rect(x - 50 * s, y - 230 * s, x + 50 * s, y), paint("#3A2A1A"))
            k.drawArc(skia.Rect(x - 50 * s, y - 280 * s, x + 50 * s, y - 180 * s), 180, 180, True, paint("#3A2A1A"))
            k.drawRect(skia.Rect(x - 130 * s, y - 360 * s, x + 130 * s, y - 330 * s), paint("#B5884A"))
        else:
            # lattice tower silhouette
            tw = skia.Path(); tw.moveTo(x - 90 * s, y); tw.lineTo(x - 12 * s, y - 560 * s); tw.lineTo(x + 12 * s, y - 560 * s); tw.lineTo(x + 90 * s, y); tw.close()
            k.drawPath(tw, paint("#D9573D"))
            for r in range(6):
                yy = y - r * 90 * s
                k.drawLine(x - (90 - r * 13) * s, yy, x + (90 - r * 13) * s, yy, paint("#F4EFE3", stroke=6 * s))
        k.drawRect(skia.Rect(x - 440 * s, y, x + 440 * s, y + 30 * s), paint("#5A4632"))
    cutout(c, d)


def chair(k, x, y, s, colr="#C0392B"):
    k.drawRRect(rr(x - 40 * s, y - 150 * s, x + 40 * s, y - 60 * s, 16 * s), paint(colr))
    k.drawRect(skia.Rect(x - 48 * s, y - 70 * s, x + 48 * s, y - 50 * s), paint(colr))
    k.drawLine(x - 40 * s, y - 50 * s, x - 40 * s, y, paint("#D4A017", stroke=7 * s))
    k.drawLine(x + 40 * s, y - 50 * s, x + 40 * s, y, paint("#D4A017", stroke=7 * s))


def car(k, x, y, s, colr):
    body = skia.Path(); body.moveTo(x - 120 * s, y - 20 * s); body.lineTo(x - 70 * s, y - 80 * s); body.lineTo(x + 60 * s, y - 80 * s)
    body.lineTo(x + 110 * s, y - 20 * s); body.close()
    k.drawPath(body, paint(colr))
    k.drawRRect(rr(x - 140 * s, y - 30 * s, x + 140 * s, y + 20 * s, 14 * s), paint(colr))
    k.drawRect(skia.Rect(x - 55 * s, y - 70 * s, x + 50 * s, y - 30 * s), paint("#BFD9E6"))
    k.drawCircle(x - 80 * s, y + 22 * s, 24 * s, paint("#2A2A33")); k.drawCircle(x + 80 * s, y + 22 * s, 24 * s, paint("#2A2A33"))


def line_graph(c, x0, y0, w, h, pts, p, color=RED_INK, width=12):
    """Hand-drawn line through normalised pts [(0..1, 0..1)], drawn on over p, inside the box (x0, y0, w, h)."""
    P = [(x0 + u * w, y0 + h - v * h) for u, v in pts]
    marker_line(c, P, p, color=color, width=width)
    return P


def pie(c, x, y, r, frac, p, t, col1="#C0392B", col2="#E9D8A6", key="pie"):
    """Paper pie: frac of the circle in col1 (drawn on over p)."""
    x, y, a = _j(key, t, x, y, 2.0)

    def d(k):
        k.drawPath(paper_circle(x, y, r, 5), paint(col2))
        sweep = 360 * frac * ease(p)
        pa = skia.Path(); pa.moveTo(x, y); pa.arcTo(skia.Rect(x - r, y - r, x + r, y + r), -90, sweep, False); pa.close()
        k.drawPath(pa, paint(col1)); halftone(k, pa, "#000000", 0.3)
    cutout(c, d)




# ================================================================ gold
GOLD = "#E9B949"
GOLD_D = "#B8860B"
GOLD_L = "#FFE08A"
DULL = "#8E8A84"
DULL_D = "#5E5A55"
VELVET = "#8E1B2C"


def bangle(k, x, y, rx, ry, th, grey=0.0, t=0.0, seed=0):
    """One gold bangle seen at an angle (ellipse ring). grey 0..1 turns its right part dull and crumbling."""
    for i in range(36):
        a0 = i / 36 * 2 * math.pi
        a1 = (i + 1.05) / 36 * 2 * math.pi
        u = (math.cos((a0 + a1) / 2) + 1) / 2            # 0 left .. 1 right
        dull = grey > 0 and u > 1 - grey
        col = DULL if dull else (GOLD_L if math.sin((a0 + a1) / 2) < -0.3 else GOLD)
        off = 0.0
        if dull:
            off = 10 * grey * (0.5 + 0.5 * math.sin(i * 7.1 + seed))
        p = skia.Path()
        p.moveTo(x + (rx + off) * math.cos(a0), y + (ry + off) * math.sin(a0))
        p.lineTo(x + (rx + off) * math.cos(a1), y + (ry + off) * math.sin(a1))
        p.lineTo(x + (rx - th) * math.cos(a1), y + (ry - th * 0.6) * math.sin(a1))
        p.lineTo(x + (rx - th) * math.cos(a0), y + (ry - th * 0.6) * math.sin(a0))
        p.close()
        k.drawPath(p, paint(col))
        if dull:
            halftone(k, p, "#000000", 0.35, step=10)
    # shine
    if grey < 0.9:
        k.drawOval(skia.Rect(x - rx * 0.55, y - ry - 6, x - rx * 0.1, y - ry + 12), paint("#FFFFFF", 0.55))


def crumbs(c, x, y, w, t, t0, p, n=26, seed=3):
    """Grey dust falling from a crumbling edge."""
    if p <= 0:
        return
    for i in range(n):
        r = rng(seed * 100 + i)
        tt = (t - t0) * (0.6 + 0.8 * r) + r * 2
        fy = y + (tt % 2.2) * 160 * p
        fx = x + (r - 0.5) * w + 14 * math.sin(tt * 3 + i)
        c.drawCircle(fx, fy, 3 + 4 * rng(i, 2.0), paint(DULL if i % 3 else GOLD, 0.85 * p))


def velvet_tray(c, x, y, w, h, t, key="tray"):
    x, y, a = _j(key, t, x, y, 1.5)
    def d(k):
        k.drawRRect(rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 30), paint(VELVET))
        halftone(k, skia.Path().addRRect(rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 30)), "#000000", 0.25, step=12)
        k.drawRRect(rr(x - w / 2 + 16, y - h / 2 + 16, x + w / 2 - 16, y + h / 2 - 16, 22), paint("#B32A3E", stroke=5))
    cutout(c, d, border=8, shadow=(6, 10))


def bangle_pair(c, x, y, s, t, grey=0.0, key="bp"):
    """A stack of thin kangan bangles (reads as bangles, not rings); grey turns their right side dull."""
    x, y, a = _j(key, t, x, y, 1.5)
    cutout(c, lambda k: [bangle(k, x - 240 * s + i * 96 * s, y + (i % 2) * 6 * s, 150 * s, 150 * s, 20 * s, grey, t, i) for i in range(6)],
           border=6, shadow=(6, 10))


def price_tag(c, x, y, text_, p, strike=0.0, rot=8, key="tag"):
    if p <= 0:
        return
    c.save(); c.translate(x, y); c.rotate(rot)
    q = ease_out(p)
    c.scale(0.7 + 0.3 * q, 0.7 + 0.3 * q)
    cutout(c, lambda k: (k.drawPath(skia.Path().moveTo(-150, -70).lineTo(110, -70).lineTo(170, 0).lineTo(110, 70).lineTo(-150, 70).close(), paint(PAPER)),
                         k.drawCircle(120, 0, 12, paint(INK))), border=5, shadow=(4, 6))
    type_text(c, text_, -20, 4, 64, 1.0, color=RED_INK)
    if strike > 0:
        marker_line(c, [(-140, -40), (100, 40)], strike, width=10)
    c.restore()


def locker(c, x, y, s, t, open_=0.0, glow_=0.0, key="locker"):
    """A steel family almirah locker; open_ swings the door; glow_ lights gold inside."""
    x, y, a = _j(key, t, x, y, 1.5)
    w, h = 420 * s, 560 * s
    def d(k):
        k.drawRRect(rr(x - w / 2, y - h, x + w / 2, y, 18 * s), paint("#6F7D86"))
        k.drawRect(skia.Rect(x - w / 2 + 24 * s, y - h + 24 * s, x + w / 2 - 24 * s, y - 24 * s), paint("#2A2620"))
        if glow_ > 0:
            k.drawRect(skia.Rect(x - w / 2 + 24 * s, y - h + 24 * s, x + w / 2 - 24 * s, y - 24 * s), paint(GOLD, 0.35 * glow_))
            for i in range(3):
                bangle(k, x - 70 * s + i * 70 * s, y - 180 * s, 70 * s, 34 * s, 16 * s)
        dw = (w - 48 * s) * (1 - open_)
        if dw > 4:
            k.drawRect(skia.Rect(x + w / 2 - 24 * s - dw, y - h + 24 * s, x + w / 2 - 24 * s, y - 24 * s), paint("#8796A0"))
            k.drawCircle(x + w / 2 - 24 * s - dw + 30 * s, y - h / 2, 12 * s, paint("#3A3A3A"))
    cutout(c, d, border=8, shadow=(6, 10))
    if glow_ > 0:
        glow(c, x, y - h / 2, 380 * s, "gold", 0.5 * glow_)


def gold_bar(k, x, y, s, col=GOLD):
    p = skia.Path().moveTo(x - 90 * s, y).lineTo(x + 90 * s, y).lineTo(x + 70 * s, y - 50 * s).lineTo(x - 70 * s, y - 50 * s).close()
    k.drawPath(p, paint(col))
    k.drawPath(skia.Path().moveTo(x - 70 * s, y - 50 * s).lineTo(x + 70 * s, y - 50 * s).lineTo(x + 60 * s, y - 60 * s).lineTo(x - 60 * s, y - 60 * s).close(), paint(GOLD_L))
    halftone(k, p, "#000000", 0.18, step=12)


def bar_stack(c, x, y, s, n, t, key="stack", col=GOLD):
    x, y, a = _j(key, t, x, y, 1.2)
    def d(k):
        rows = max(1, int(math.sqrt(n)) + 1)
        i, row = 0, 0
        while i < n:
            per = max(1, rows - row)
            for j in range(per):
                if i >= n:
                    break
                gold_bar(k, x + (j - (per - 1) / 2) * 175 * s, y - row * 55 * s, s, col)
                i += 1
            row += 1
    cutout(c, d, border=5, shadow=(4, 6))


def rate_board(c, x, y, s, t, drop=0.0, key="board"):
    """Shop gold-rate board: GOLD 24K / 10 g, digits; drop 0..1 flips the first digit down with a red arrow."""
    x, y, a = _j(key, t, x, y, 1.2)
    w, h = 620 * s, 300 * s
    def d(k):
        k.drawRRect(rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 16 * s), paint("#1E1B16"))
        k.drawRRect(rr(x - w / 2 + 10 * s, y - h / 2 + 10 * s, x + w / 2 - 10 * s, y + h / 2 - 10 * s, 12 * s), paint(GOLD_D, stroke=4 * s))
    cutout(c, d, border=6, shadow=(5, 8))
    type_text(c, "GOLD 24K · 10 g", x, y - 80 * s, int(40 * s), 1.0, color=GOLD_L)
    digits = "1,80,000" if drop < 0.5 else "1,30,000"
    type_text(c, "₹ " + digits, x, y + 30 * s, int(76 * s), 1.0, color=("#FF6B5A" if drop >= 0.5 else "#F4EFE3"))
    if drop > 0:
        marker_line(c, [(x + w / 2 - 40 * s, y - 60 * s), (x + w / 2 + 40 * s, y + 80 * s)], drop, width=12)


def loan_file(c, x, y, s, t, peel=0.0, note="", note_p=0.0, key="file"):
    """A manila loan file with a SECURED stamp that peels off (peel 0..1) and an optional sticky note."""
    x, y, a = _j(key, t, x, y, 1.2)
    w, h = 520 * s, 640 * s
    def d(k):
        k.drawRRect(rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10 * s), paint("#D9B97A"))
        k.drawRect(skia.Rect(x - w / 2, y - h / 2 - 34 * s, x - w / 2 + 180 * s, y - h / 2 + 4 * s), paint("#D9B97A"))
        for i in range(7):
            k.drawLine(x - w / 2 + 50 * s, y - 180 * s + i * 48 * s, x + w / 2 - 60 * s - (i % 3) * 40 * s, y - 180 * s + i * 48 * s, paint("#8C7A55", stroke=5 * s))
    cutout(c, d, border=7, shadow=(5, 8))
    type_text(c, "GOLD LOAN", x, y - 250 * s, int(44 * s), 1.0)
    if peel < 1:
        c.save(); c.translate(x + 80 * s + 300 * s * peel, y + 180 * s - 260 * s * peel); c.rotate(-12 + 70 * peel)
        stamp(c, 0, 0, "SECURED", 1.0 - 0.6 * peel, color="teal", rot=0)
        c.restore()
    if note and note_p > 0:
        q = ease_out(note_p)
        c.save(); c.translate(x + 150 * s, y + 160 * s); c.rotate(6); c.scale(q, q)
        cutout(c, lambda k: k.drawRect(skia.Rect(-170 * s, -110 * s, 170 * s, 110 * s), paint("#FFE76A")), border=4, shadow=(3, 6))
        for i, ln in enumerate(note.split("|")):
            type_text(c, ln, 0, -30 * s + i * 60 * s, int(40 * s), 1.0, color=RED_INK)
        c.restore()


def gold_cube(c, x, y, side, t, p=1.0, key="cube"):
    """Isometric gold cube of `side` px rising in over p, with a glow."""
    if p <= 0:
        return
    x, y, a = _j(key, t, x, y, 1.0)
    s = side * ease_out(p)
    dx, dy = s * 0.62, s * 0.36
    s = s * 0.72
    def d(k):
        top = skia.Path().moveTo(x, y - s - 2 * dy).lineTo(x + dx, y - s - dy).lineTo(x, y - s).lineTo(x - dx, y - s - dy).close()
        lft = skia.Path().moveTo(x - dx, y - s - dy).lineTo(x, y - s).lineTo(x, y).lineTo(x - dx, y - dy).close()
        rgt = skia.Path().moveTo(x + dx, y - s - dy).lineTo(x, y - s).lineTo(x, y).lineTo(x + dx, y - dy).close()
        k.drawPath(lft, paint(GOLD)); k.drawPath(rgt, paint(GOLD_D)); k.drawPath(top, paint(GOLD_L))
        halftone(k, rgt, "#000000", 0.2, step=12)
    glow(c, x, y - s / 2, s * 1.2, "gold", 0.45 * p)
    cutout(c, d, border=7, shadow=(6, 10))


def tower(c, x, y, w, h, floors, t, key="tower"):
    x, y, a = _j(key, t, x, y, 1.0)
    def d(k):
        k.drawRect(skia.Rect(x - w / 2, y - h, x + w / 2, y), paint("#5C6670"))
        fh = h / floors
        for f in range(floors):
            for j in range(3):
                k.drawRect(skia.Rect(x - w / 2 + 14 + j * (w - 28) / 3, y - h + f * fh + 10, x - w / 2 + 14 + j * (w - 28) / 3 + (w - 28) / 3 - 12, y - h + f * fh + fh - 8), paint("#F2D98B" if (f + j) % 3 == 0 else "#2E343A"))
    cutout(c, d, border=6, shadow=(5, 8))


def price_line(c, x0, y0, w, h, p, t):
    """Gold price, hand-drawn: rises to the Jan 2026 record, then falls about a third by December."""
    pts = [(0.0, 0.18), (0.12, 0.28), (0.25, 0.42), (0.38, 0.58), (0.5, 0.78), (0.56, 1.0), (0.62, 0.8), (0.7, 0.86),
           (0.78, 0.74), (0.86, 0.72), (0.93, 0.6), (1.0, 0.64)]
    c.drawLine(x0, y0 + h, x0 + w, y0 + h, paint(INK, stroke=4))
    P = line_graph(c, x0, y0, w, h, pts, p, color=GOLD_D, width=14)
    return P


def handshake_coin(c, x, y, s, t, crack=0.0, key="hs"):
    x, y, a = _j(key, t, x, y, 1.2)
    def d(k):
        for sgn, col in ((-1, "#A8704A"), (1, "#7A4A2E")):
            k.drawRRect(rr(x + sgn * 60 * s - 200 * s * (sgn > 0), y - 60 * s, x + sgn * 60 * s + 200 * s * (sgn < 0), y + 60 * s, 50 * s), paint(col))
            k.drawRect(skia.Rect(x + sgn * 330 * s - 70 * s, y - 80 * s, x + sgn * 330 * s + 70 * s, y + 80 * s), paint("#2F5D8A"))
        k.drawCircle(x, y - 70 * s, 70 * s, paint(GOLD))
        k.drawCircle(x, y - 70 * s, 54 * s, paint(GOLD_D, stroke=6 * s))
    cutout(c, d, border=7, shadow=(5, 8))
    if crack > 0:
        marker_line(c, [(x - 10 * s, y - 140 * s), (x + 12 * s, y - 100 * s), (x - 8 * s, y - 70 * s), (x + 14 * s, y - 30 * s)], crack, color=INK, width=7)


def phone_diagram(c, x, y, s, t, p=1.0, key="ph"):
    x, y, a = _j(key, t, x, y, 1.2)
    def d(k):
        k.drawRRect(rr(x - 170 * s, y - 330 * s, x + 170 * s, y + 330 * s, 40 * s), paint("#2A2E3A"))
        k.drawRRect(rr(x - 150 * s, y - 300 * s, x + 150 * s, y + 300 * s, 24 * s), paint("#3C7A5A"))
        for i in range(6):
            k.drawLine(x - 120 * s, y - 220 * s + i * 80 * s, x + 120 * s, y - 220 * s + i * 80 * s, paint("#9ED8B0", stroke=3 * s))
        k.drawRect(skia.Rect(x - 60 * s, y - 60 * s, x + 60 * s, y + 60 * s), paint("#1E1E1E"))
    cutout(c, d, border=7, shadow=(5, 8))
    if p > 0:
        for i in range(8):
            c.drawCircle(x - 80 * s + (i % 4) * 54 * s, y - 120 * s + (i // 4) * 260 * s, 9 * s, paint(GOLD, p))
        glow(c, x, y, 200 * s, "gold", 0.3 * p)


def vault_building(c, x, y, s, t, key="vault", name="FORT KNOX", flag=True):
    """Fort Knox-style vault: stone block, columns, steel door, name plate, a small US flag."""
    x, y, a = _j(key, t, x, y, 1.0)
    def d(k):
        k.drawRect(skia.Rect(x - 380 * s, y - 420 * s, x + 380 * s, y), paint("#B8B2A6"))
        k.drawPath(skia.Path().moveTo(x - 420 * s, y - 420 * s).lineTo(x, y - 560 * s).lineTo(x + 420 * s, y - 420 * s).close(), paint("#A39C90"))
        for i in range(6):
            cx = x - 300 * s + i * 120 * s
            if abs(cx - x) < 100 * s:
                continue
            k.drawRect(skia.Rect(cx - 26 * s, y - 400 * s, cx + 26 * s, y - 20 * s), paint("#D8D2C6"))
        k.drawCircle(x, y - 170 * s, 120 * s, paint("#6F7D86"))
        k.drawCircle(x, y - 170 * s, 120 * s, paint("#3A3A3A", stroke=10 * s))
        for ang in range(0, 360, 60):
            r = math.radians(ang)
            k.drawLine(x, y - 170 * s, x + 90 * s * math.cos(r), y - 170 * s + 90 * s * math.sin(r), paint("#3A3A3A", stroke=8 * s))
        if not flag:
            return
        k.drawRect(skia.Rect(x + 340 * s, y - 700 * s, x + 348 * s, y - 420 * s), paint("#3A3A3A"))
        for i in range(7):
            k.drawRect(skia.Rect(x + 348 * s, y - 700 * s + i * 14 * s, x + 470 * s, y - 700 * s + (i + 1) * 14 * s), paint("#B22234" if i % 2 == 0 else "#FFFFFF"))
        k.drawRect(skia.Rect(x + 348 * s, y - 700 * s, x + 400 * s, y - 658 * s), paint("#3C3B6E"))
    cutout(c, d, border=8, shadow=(6, 10))
    torn_strip(c, x, y - 470 * s, 360 * s, 60 * s, seed=81, color=PAPER, rot=0)
    type_text(c, name, x, y - 468 * s, int(40 * s), 1.0)
