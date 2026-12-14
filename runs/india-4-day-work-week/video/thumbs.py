"""Thumbnail for 'What If India Had a 4-Day Work Week?' (rules: brand/thumbnail_rules.md).
One thumbnail; text = the title; hero = an office calendar with the FRIDAY column torn clean out, circled in red."""
import math
import skia
from art import *  # noqa: F401,F403
from krwi.thumb import canvas, save, compare

T0 = 0.0


def outline_text(c, s, x, y, size, color="cream", stroke=18, kind="extrabold"):
    f = font(kind, size)
    sh = paint("#000000", 0.55); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12))
    c.drawString(s, x + 6, y + 10, f, sh)
    c.drawString(s, x, y, f, paint("#120A24", stroke=stroke))
    c.drawString(s, x, y, f, paint(color))


def words(c, parts, x, y, size):
    f = font("extrabold", size)
    for s, colr in parts:
        outline_text(c, s, x, y, size, colr)
        x += text_w(s, f)


def hero_calendar(c, cx, cy, s):
    """Big calendar, white sticker outline; the FRI column is a dashed hole; the torn strip flies off top-right."""
    cw, ch = 150 * s, 360 * s
    x0 = cx - 3.5 * cw
    top = cy - ch / 2 - 120 * s

    def body(k):
        k.drawRect(skia.Rect(x0 - 26 * s, top, x0 + 7 * cw + 26 * s, cy + ch / 2 + 26 * s), paint(PAPER))
        k.drawRect(skia.Rect(x0 - 26 * s, top, x0 + 7 * cw + 26 * s, cy - ch / 2 - 24 * s), paint(RED_INK))
        for i, d in enumerate(DAYS):
            if i == 4:
                continue
            on = i >= 5
            k.drawRect(skia.Rect(x0 + i * cw + 6 * s, cy - ch / 2, x0 + (i + 1) * cw - 6 * s, cy + ch / 2), paint(GOLD if on else "#EFE6D2"))
            type_text(k, d, x0 + (i + 0.5) * cw, cy - ch / 2 + 44 * s, 42 * s, 1.0)
            type_text(k, str(9 + i), x0 + (i + 0.5) * cw, cy + 40 * s, 96 * s, 1.0, color=RED_INK if on else INK)
    # white sticker outline + shadow
    sh = paint("#000000", 0.45); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
    c.drawRect(skia.Rect(x0 - 26 * s + 14, top + 22, x0 + 7 * cw + 26 * s + 14, cy + ch / 2 + 48 * s), sh)
    c.drawRect(skia.Rect(x0 - 40 * s, top - 14 * s, x0 + 7 * cw + 40 * s, cy + ch / 2 + 40 * s), paint("#FFFFFF"))
    body(c)
    fx0, fx1 = x0 + 4 * cw + 6 * s, x0 + 5 * cw - 6 * s
    c.drawRect(skia.Rect(fx0, cy - ch / 2, fx1, cy + ch / 2), paint("#1B1030", 0.85))   # the hole
    dash = paint("#FFFFFF", 0.9, stroke=6 * s); dash.setPathEffect(skia.DashPathEffect.Make([20 * s, 12 * s], 0))
    c.drawRect(skia.Rect(fx0, cy - ch / 2, fx1, cy + ch / 2), dash)
    marker_circle(c, (fx0 + fx1) / 2, cy, cw * 0.6, ch * 0.64, 1.0, width=16)
    # the torn FRI strip flying away
    c.save(); c.translate(fx1 + 170 * s, top - 150 * s); c.rotate(24)
    c.drawRect(skia.Rect(-(fx1 - fx0) / 2 - 10, -ch / 2 - 10, (fx1 - fx0) / 2 + 10, ch / 2 + 10), paint("#FFFFFF"))
    torn_strip(c, 0, 0, fx1 - fx0, ch, seed=17, color="#EFE6D2", shadow=False)
    type_text(c, "FRI", 0, -ch / 2 + 46 * s, 44 * s, 1.0)
    type_text(c, "13", 0, 40 * s, 96 * s, 1.0)
    c.restore()
    return fx0, fx1


def thumb(c):
    lin(c, 0, 0, W, H, ["#0E2A5C", "#2B1460", "#7A1E5A"], [0, 0.55, 1])
    cx, cy = 1400, 560
    for i in range(18):
        a = i / 18 * 2 * math.pi
        p = skia.Path(); p.moveTo(cx, cy)
        p.lineTo(cx + math.cos(a - 0.08) * 1400, cy + math.sin(a - 0.08) * 1400)
        p.lineTo(cx + math.cos(a + 0.08) * 1400, cy + math.sin(a + 0.08) * 1400); p.close()
        c.drawPath(p, paint("#FFB347", 0.16))
    glow(c, cx, cy, 700, "#FF8A3D", 0.95)
    glow(c, cx, cy, 300, "#FFE3A3", 0.6)
    hero_calendar(c, 1400, 600, 0.8)
    words(c, [("WHAT IF", "cream")], 60, 220, 132)
    words(c, [("INDIA HAD A", "cream")], 60, 370, 116)
    words(c, [("4-DAY", "gold")], 60, 560, 190)
    words(c, [("WORK WEEK?", "cream")], 60, 720, 128)


if __name__ == "__main__":
    s, c = canvas()
    thumb(c)
    p = save(s, "THUMB.jpg")
    compare([p])
