"""Short + Reel for 'What If India Ran Out of Groundwater?' (documentary look, native 9:16, standard captions).
Short = the shock (your bath is 11 buckets of 100). Reel = the feeling (free rain, paid tanker)."""
import math

import skia
from krwi.vertical import scene, native, vclip  # noqa: F401
from krwi.art import paint, span, ease, ease_out, back_out, text, font, rng, draw_kr, draw_logo
from krwi.doc import draw_headline, draw_tag, backdrop, anton, YELLOW, RED, INK, WHITE
from art import *  # noqa: F401,F403

VW, VH = 1080, 1920
HOOK = {"short": "NO BATH FOR 1 YEAR", "reel": "IT RAINED ALL NIGHT"}
SUB = {"short": "", "reel": ""}
FIX = {"eightyseven": "87", "eighty-seven": "87", "seventy": "70", "eleven": "11"}
CAPTIONS = "standard"


def vl(*fns, kind=None):
    def f(c, t, t0):
        for g in fns:
            g(c, t, t0)
    f.kind = kind or getattr(fns[0], "kind", "vgraphic"); f.clip = getattr(fns[0], "clip", None)
    return f


def hl(lines, when, y=420, size=120, x=VW / 2, align="center"):
    lines = [lines] if isinstance(lines, str) else lines
    return lambda c, t, t0: draw_headline(c, lines, span(t, when, when + 0.5), x, y, size, align)


def tag(s, when, y=300, size=46, color=YELLOW, x=70):
    return lambda c, t, t0: draw_tag(c, s, span(t, when, when + 0.35), x, y, size, color)


# ---------------------------------------------------------------- Short
def v_nobath(c, t, t0):
    """A year without a bath: dry shower, cobwebs, dusty bucket, and KR nobody wants to sit next to."""
    c.drawRect(skia.Rect(0, 0, VW, VH), vgrad(0, VH, ["#CFE3E4", "#A9C8CB"]))
    for i in range(10):
        c.drawLine(i * 120, 0, i * 120, 1210, paint("#8FB3B7", 0.8, stroke=4))
    for j in range(11):
        c.drawLine(0, j * 120, VW, j * 120, paint("#8FB3B7", 0.8, stroke=4))
    c.drawRect(skia.Rect(0, 1210, VW, VH), vgrad(1210, VH, ["#8FA9AB", "#5E7678"]))
    c.drawRect(skia.Rect(690, 270, 716, 500), hgrad(690, 716, ["#6E7781", "#F2F5F8", "#6E7781"]))             # shower
    c.drawRect(skia.Rect(520, 270, 716, 296), vgrad(270, 296, ["#F2F5F8", "#7B858F"]))
    p = skia.Path(); p.moveTo(490, 296); p.lineTo(560, 296); p.lineTo(620, 372); p.lineTo(430, 372); p.close(); c.drawPath(p, hgrad(430, 620, ["#7B858F", "#F7FAFC", "#6E7781"]))
    for i in range(6):                                                                                        # cobweb
        a = math.pi / 2 * i / 5; c.drawLine(1080, 250, 1080 - 330 * math.cos(a), 250 + 330 * math.sin(a), paint(WHITE, 0.9, stroke=3))
    for r in (90, 170, 250, 320):
        w = skia.Path(); w.moveTo(1080 - r, 250)
        for i in range(1, 6):
            a = math.pi / 2 * i / 5; m = a - math.pi / 20; w.quadTo(1080 - r * .88 * math.cos(m), 250 + r * .88 * math.sin(m), 1080 - r * math.cos(a), 250 + r * math.sin(a))
        c.drawPath(w, paint(WHITE, 0.9, stroke=3))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(80, 330, 400, 690), 14, 14), paint(WHITE)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(80, 330, 400, 420), 14, 14), paint(RED))
    text(c, "LAST BATH", 240, 392, anton(56), paint(WHITE)); text(c, "365", 240, 580, anton(170), paint(INK)); text(c, "DAYS AGO", 240, 660, anton(62), paint(RED))
    bucket(c, 850, 1270, 1.35, "#7C8FA6", 0.0, t)
    for i in range(26):
        c.drawCircle(740 + 220 * rng(i, 3), 1000 + 240 * rng(i, 5), 3 + 5 * rng(i, 7), paint("#6B5B4A", 0.5))
    for k, x in enumerate((470, 590, 700)):                                                                   # smell
        s = skia.Path(); yy = 840 - (t * 40 + k * 20) % 60; s.moveTo(x, yy)
        for j in range(4):
            s.quadTo(x + (34 if j % 2 else -34), yy - 28 - j * 56, x, yy - 56 - j * 56)
        c.drawPath(s, paint("#6FA82B", 0.85, stroke=13))
    draw_kr(c, 440, 1290, 1.75, "worried", t)
    for i in range(6):                                                                                        # flies
        a = t * (3 + i) + i * 2; x = 440 + (190 + 20 * i) * math.cos(a); y = 900 + (90 + 16 * i) * math.sin(a * 1.3)
        c.drawCircle(x, y, 9, paint(INK)); c.drawOval(skia.Rect(x - 16, y - 14, x - 2, y - 4), paint(WHITE, .8)); c.drawOval(skia.Rect(x + 2, y - 14, x + 16, y - 4), paint(WHITE, .8))


VG = grid(100, 10, 95, 395, 99, 77)


def v_grid(vt):
    e, f2 = vt.T("eleven"), vt.T("two"); q = vt.T("eightyseven") if vt.has("eightyseven") else vt.T("eighty-seven")
    look = vt.T("farms")
    items = [("BATH", vt.T("bath"), 0, 3), ("DISHES", vt.T("dishes"), 3, 5), ("WASHING", vt.T("machine"), 5, 7), ("FLUSH", vt.T("flush"), 7, 9), ("EVERY OTHER HOME", vt.T("home"), 9, 11)]
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, VW, VH), vgrad(0, VH, ["#1B4B66", "#0A2233"]))
        for i, (x, y) in enumerate(VG):
            p = back_out(span(t, vt.T("hundred") - 0.2 + i * 0.01, vt.T("hundred") + 0.1 + i * 0.01)) if t < look - 1 else 1.0
            if p <= 0:
                continue
            k = "#B9C7D1"
            if i < 11:
                w = next(w for _, w, a, b in items if a <= i < b)
                if t > w - 0.1 or t >= look - 1:
                    k = COLORS[1]
            elif i < 13 and t > f2 - 0.5:
                k = COLORS[5]
            elif i >= 13 and t > look - 1 and t > vt.T("use") + (i - 13) * 0.006:
                k = "#E0A100"
            bucket(c, x, y, 0.4 * p * (1.12 if i >= 13 and vt.T("using") < t < look - 1 and int(t * 5) % 2 else 1), k, 0.95, t, shadow=False)
        draw_headline(c, ["100 BUCKETS"], span(t, vt.T("hundred") - 0.1, vt.T("hundred") + 0.4) if t < look - 1 else 1, VW / 2, 275, 120, "center")
        if t < e - 0.3:
            if t > vt.T("now") - 0.2:
                draw_headline(c, ["*PLUS EVERY OTHER HOME"], span(t, vt.T("now") - 0.1, vt.T("now") + 0.4), VW / 2, 1225, 96, "center")
        elif t < f2 - 0.6:
            draw_headline(c, ["*HOMES"], span(t, e - 0.2, e + 0.3), VW / 2, 1225, 104, "center")
        elif t < vt.T("using") - 0.2:
            draw_headline(c, ["*FACTORIES"], span(t, f2 - 0.5, f2), VW / 2, 1225, 104, "center")
        elif t < look - 1:
            draw_headline(c, ["*WHO?"], span(t, vt.T("using") - 0.2, vt.T("using") + 0.3), VW / 2, 1225, 104, "center")
        else:
            draw_headline(c, ["*FARMS"], span(t, vt.T("use") - 0.1, vt.T("use") + 0.4), VW / 2, 1230, 112, "center")
    f.kind = "vgraphic"
    return f


def v_washer(c, t, t0):
    c.drawRect(skia.Rect(0, 0, VW, VH), vgrad(0, VH, ["#CFE3E4", "#8FB3B7"]))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(150, 330, 930, 1260), 50, 50), hgrad(150, 930, ["#C5CED6", "#FFFFFF", "#DDE4EA", "#B3BEC8"]))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(200, 380, 560, 470), 14, 14), paint("#DCE4EA")); c.drawCircle(800, 425, 48, paint("#6E7781")); c.drawCircle(800, 425, 34, paint("#E9EEF3"))
    c.drawCircle(540, 850, 330, hgrad(210, 870, ["#8D98A3", "#F2F5F8", "#8D98A3"])); c.save(); p = skia.Path(); p.addCircle(540, 850, 270); c.clipPath(p, doAntiAlias=True)
    c.drawCircle(540, 850, 270, paint("#16354A")); c.save(); c.translate(540, 850); c.rotate(t * 300)
    for i, k in enumerate(("#E23D3D", "#F2B705", "#2F7DE1", "#26A65B", "#E0457B")):
        c.save(); c.rotate(i * 72); c.drawOval(skia.Rect(40, -70, 230, 60), paint(k)); c.restore()
    c.restore(); c.drawRect(skia.Rect(200, 880 + 10 * math.sin(t * 7), 880, 1200), paint(WATER, 0.6)); c.restore()


v_washer.kind = "vgraphic"


def v_depth(vt):
    a = vt.T("deeper")
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, VW, 420), vgrad(0, 420, ["#F0A35E", "#FBE3B8"])); soil(c, VW, 420, VH, 0, t, 1880)
        d = 640 + 560 * ease(span(t, t0 + 0.2, a + 0.8)); pipe(c, 760, 400, d, 40)
        p = skia.Path(); p.moveTo(730, d); p.lineTo(790, d); p.lineTo(760, d + 36); p.close(); c.drawPath(p, paint("#D7DEE6"))
        c.drawRect(skia.Rect(700, 350, 820, 422), paint("#394049"))
        draw_tag(c, "PUNJAB", span(t, t0 + 0.1, t0 + 0.4), 70, 330, 56)
        draw_headline(c, ["30 FT"], span(t, t0 + 0.5, t0 + 0.9), 70, 720, 130); text(c, "ten years ago", 74, 780, font("semibold", 44), paint(WHITE, span(t, t0 + .7, t0 + 1)), "left")
        draw_headline(c, ["*80 TO", "*200 FT"], span(t, a - 0.1, a + 0.4), 70, 1120, 150); text(c, "now", 74, 1180, font("semibold", 44), paint(WHITE, span(t, a + .2, a + .5)), "left")
    f.kind = "vgraphic"
    return f


def plan_short(vt):
    look, end = vt.T("look"), vt.T("and", 2)
    return [
        native(0.0, v_nobath),
        native(vt.T("say") - 0.15, v_grid(vt)),
        native(vt.T("your") - 0.1, vclip("shower_bucket_v", start=3.0)),
        native(vt.T("dishes") - 0.3, vclip("dishes_v", start=4.0)),
        native(vt.T("washing") - 0.25, v_washer),
        native(vt.T("flush") - 0.25, vclip("flush_v", start=2.0)),
        native(vt.T("now") - 0.15, v_grid(vt)),
        native(look - 0.15, vl(vclip("rotis", start=6.0, focus=0.55), hl(["LOOK AT", "*YOUR PLATE"], vt.T("plate") - 0.3, 520, 150))),
        native(vt.T("rice") - 0.45, vl(vclip("pump_paddy", start=1.0, focus=0.62), hl("*YOUR RICE", vt.T("rice") - 0.2, 430, 160))),
        native(vt.T("farms") - 0.15, v_grid(vt)),
        native(vt.T("and") - 0.15, v_depth(vt)),
        native(vt.T("so", 2) - 0.15, vl(vclip("tap_drop", start=20.0, focus=0.49), hl("*NONE LEFT?", vt.T("none") - 0.1, 1200, 190))),
        native(vt.T("thats") - 0.15, vl(backdrop("pump_out", 1, 14, 0.5, VW, VH, True), hl(["THE FULL STORY", "*IS ON THE CHANNEL"], vt.T("full") - 0.2, 800, 116), kind="vgraphic")),
        native(end - 0.1, v_nobath),
    ]


# ---------------------------------------------------------------- Reel
def v_free_paid(c, t, t0):
    """Frame 0: free rain pouring out of the roof pipe, and right under it a tanker you're paying for."""
    c.save(); c.clipRect(skia.Rect(0, 0, VW, 860)); c.translate(0, -300); _pipe_clip(c, t, t0); c.restore(); c.drawRect(skia.Rect(0, 0, VW, 860), paint("#05070C", 0.25))
    c.drawRect(skia.Rect(0, 860, VW, VH), vgrad(860, VH, ["#7E95A3", "#52636F"]))
    c.drawRect(skia.Rect(0, 1222, VW, VH), vgrad(1190, VH, ["#3C4650", "#242B32"]))
    for i in range(7):                                                                       # puddles from the night
        x = (i * 190) % 1100; c.drawOval(skia.Rect(x - 130, 1255 + 60 * (i % 4), x + 130, 1284 + 60 * (i % 4)), paint("#9CC4DA", 0.45))
    tanker(c, 525, 1235, 1.2, 0.0); rain(c, t, VW, 860, 40, 0.35)
    c.drawRect(skia.Rect(0, 852, VW, 868), paint(YELLOW))
    draw_headline(c, ["*FREE"], 1, 70, 800, 190)
    c.save(); c.translate(890, 960); c.rotate(-8); c.drawRect(skia.Rect(-150, -80, 150, 66), paint(RED)); text(c, "YOU PAID", 0, 26, anton(76), paint(WHITE)); c.restore()


_pipe_clip = vclip("downspout", start=5.0, focus=0.2)


def v_well(vt, stage):
    """Village cut-away: dry well, then the pond, then the well filling."""
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, VW, 700), vgrad(0, 700, ["#5D7C8F", "#B8C4BF", "#E4D6B8"]))
        for i in range(4):
            p = skia.Path(); x = i * 330 - 120; p.moveTo(x, 700); p.lineTo(x + 210, 520 + 40 * rng(i, 5)); p.lineTo(x + 440, 700); p.close(); c.drawPath(p, paint("#A98A66", 0.8))
        b = vt.T("started"); lvl = ease(span(t, b - 0.6, b + 1.2)) if stage else 0.0
        soil(c, VW, 690, VH, 0.05 + 0.6 * lvl, t, 1250)
        d = ease(span(t, vt.T("dug") - 0.1, vt.T("dug") + 0.6)) if stage else 0.0; fl = ease(span(t, vt.T("place") - 0.3, vt.T("place") + 1.2)) if stage else 0.0
        if d > 0:
            pond = skia.Path(); pond.moveTo(60, 684); pond.quadTo(330, 684 + 380 * d, 600, 684); pond.close(); c.drawPath(pond, paint("#3A2A20"))
            c.save(); c.clipPath(pond, doAntiAlias=True); y = 880 - 180 * fl; c.drawRect(skia.Rect(40, y, 620, 960), vgrad(y, 880, ["#6BD0F7", "#1F8FD0"])) if fl > 0 else None; c.restore()
        if fl > 0.6:
            for i in range(14):
                q = (t * 0.6 + rng(i, 3)) % 1; drop(c, 130 + 390 * rng(i, 5) + 70 * q, 880 + 300 * q, 0.6, 1)
        c.drawRect(skia.Rect(760, 690, 960, 1500), paint("#120D0B")); y = 1490 - 520 * lvl
        if lvl > 0:
            c.drawRect(skia.Rect(760, y, 960, 1500), vgrad(y, 1500, ["#6BD0F7", "#1F8FD0"]))
        for k in range(18):
            for x in (734, 960):
                c.drawRect(skia.Rect(x, 690 + k * 45, x + 26, 731 + k * 45), paint("#B07A55" if k % 2 else "#9A6646"))
        c.drawRect(skia.Rect(716, 600, 1004, 694), hgrad(716, 1004, ["#8A5A3E", "#C58B62", "#7A4C34"]))
        if not stage:
            rain(c, t, VW, 700, 60, 0.6 * (1 - span(t, vt.T("ran"), vt.T("later"))))
            a = span(t, vt.T("rained") - 0.1, vt.T("rained") + 0.5) * (1 - span(t, vt.T("later") - .2, vt.T("later") + .4))      # the rain runs off
            c.drawRect(skia.Rect(0, 684 - 42 * a, 734, 690), vgrad(642, 690, ["#6BD0F7", "#1F8FD0"]))
            for i in range(9):
                x = 700 - ((t * 620) + i * 95) % 860; c.drawLine(x, 664, x + 60, 664, paint(WHITE, 0.75 * a, stroke=6))
            if a > .5:
                draw_headline(c, ["RUNS OFF"], span(t, vt.T("ran") - .1, vt.T("ran") + .3), 70, 560, 120)
            draw_tag(c, "RAJASTHAN", span(t, t0 + .1, t0 + .4), 70, 320, 56); draw_headline(c, ["*DRY WELL"], span(t, vt.T("dry") - 0.1, vt.T("dry") + 0.4), 70, 1160, 140)
        else:
            rain(c, t, VW, 700, 60, 0.5); draw_headline(c, ["DIG A POND"], span(t, vt.T("dug"), vt.T("dug") + .5), VW / 2, 420, 150, "center") if t < b - .3 else draw_headline(c, ["*THE WELL FILLS"], span(t, b - .1, b + .4), VW / 2, 420, 140, "center")
    f.kind = "vgraphic"
    return f


def v_river(vt):
    """Seventy ponds, and a river that keeps going."""
    a, r = vt.T("seventy"), vt.T("river"); k = vt.T("kept")
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, VW, VH), vgrad(0, VH, ["#D9B98A", "#B98E5C"]))
        for i in range(500):
            c.drawCircle(rng(i, 2) * VW, rng(i, 4) * VH, 2 + 5 * rng(i, 6), paint("#8E6A42", 0.35))
        g = span(t, r, k + 0.8); green = ease(g)
        riv = skia.Path(); riv.moveTo(620, -20); riv.cubicTo(180, 420, 980, 700, 520, 1050); riv.cubicTo(260, 1300, 700, 1600, 480, VH + 20)
        c.drawPath(riv, paint("#7FA548", 0.75 * green, stroke=230)); c.drawPath(riv, paint("#C9A574", stroke=130))
        m = skia.PathMeasure(riv, False); L = m.getLength(); sg = skia.Path(); m.getSegment(0, L * ease(g), sg, True); c.drawPath(sg, paint("#2EA7E0", stroke=112)); c.drawPath(sg, paint("#9BE1FF", 0.7, stroke=22))
        pts = [m.getPosTan(L * j / 60)[0] for j in range(61)]
        n = 0
        for i in range(900):
            if n >= 70:
                break
            x, y = 60 + rng(i, 12) * 960, 480 + rng(i, 14) * 780
            if min(math.hypot(x - q_.x(), y - q_.y()) for q_ in pts) < 165:
                continue
            w = a - 0.1 + n * 0.02; p = back_out(span(t, w, w + 0.25)); n += 1
            if p > 0:
                c.drawOval(skia.Rect(x - 36 * p, y - 20 * p, x + 36 * p, y + 20 * p), paint("#6E4E30")); c.drawOval(skia.Rect(x - 28 * p, y - 14 * p, x + 28 * p, y + 14 * p), paint("#2EA7E0"))
        draw_headline(c, ["*70 VILLAGES"], span(t, a, a + .4), VW / 2, 340, 160, "center") if t < k - .3 else draw_headline(c, ["THE RIVER", "*KEPT FLOWING"], span(t, k - .2, k + .3), VW / 2, 440, 150, "center")
    f.kind = "vgraphic"
    return f


def v_end(c, t, t0):
    b = _homes; b(c, t, t0); draw_logo(c, VW / 2, 700, 1.15, span(t, t0, t0 + 0.8), t)
    draw_headline(c, ["FULL STORY", "*ON YOUTUBE"], span(t, t0 + .2, t0 + .7), VW / 2, 1210, 120, "center")


v_end.kind = "vgraphic"
_homes = backdrop("rain_market", 1, 16, 0.55, VW, VH, True)


def plan_reel(vt):
    return [
        native(0.0, v_free_paid),
        native(vt.T("all", 2) - 0.15, vl(vclip("roof_gutter", start=2.0, focus=0.72), hl(["YOUR ROOF.", "*FREE WATER."], vt.T("free") - 0.7, 470, 140))),
        native(vt.T("and", 2) - 0.1, vl(vclip("downspout", start=9.0, focus=0.2), lambda c, t, t0: c.drawRect(skia.Rect(0, 0, VW, VH), paint("#05070C", 0.38)), hl(["STRAIGHT", "*INTO THE DRAIN"], vt.T("drain") - 0.3, 1190, 140))),
        native(vt.T("gone") - 0.35, vl(vclip("rain_kerala_v", start=20.0), hl("*GONE.", vt.T("gone"), 460, 210))),
        native(vt.T("some") - 0.15, v_well(vt, 0)),
        native(vt.T("so") - 0.15, v_well(vt, 1)),
        native(vt.T("then") - 0.15, v_river(vt)),
        native(vt.T("so", 2) - 0.15, vl(vclip("india_homes_night", start=0.0, rate=0.5), hl(["YOUR BUILDING?"], vt.T("building") - 0.3, 420, 130),
               lambda c, t, t0: _choice(c, t, vt))),
        native(vt.T("full") - 0.2, v_end),
    ]


def _choice(c, t, vt):
    for s, w, y in (("KEEP IT", vt.T("keep"), 760), ("DRAIN IT", vt.T("drain", 2), 980)):
        p = back_out(span(t, w - 0.1, w + 0.25))
        if p > 0:
            c.save(); c.translate(VW / 2, y); c.scale(p, p); c.drawRect(skia.Rect(-260, -95, 260, 85), paint(YELLOW)); text(c, s, 0, 48, anton(120), paint(INK)); c.restore()
