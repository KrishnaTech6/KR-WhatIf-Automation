"""Documentary look (Krishna, 4 Dec 2026): real footage first, Anton headlines, one yellow accent, news tags.
Run style stays `cinematic`; build shots with clip() + these pieces:
    layer(clip("station"), news_tag("CHENNAI, 2019", T(...)), headline(["330 TRAINS", "EVERY DAY"], T(...)))
Overlays are fn(c, t, t0). Graphics shots set kind="doc" (light finish, not counted as footage)."""
import os

import skia

from . import ctx
from .art import W, H, back_out, ease, ease_out, paint, span, text, text_w, font
from .broll import clip

YELLOW, RED, INK, WHITE = "#FFD23F", "#E63946", "#0B0D12", "#FFFFFF"
_tf = []


def anton(size):
    if not _tf:
        _tf.append(skia.Typeface.MakeFromFile(os.path.join(ctx.BRAND, "fonts", "Anton_400Regular.ttf")))
    f = skia.Font(_tf[0], size); f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


def shadow(a=0.6, blur=10):
    return skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(255 * a)),
                      MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def draw_headline(c, lines, p, x=70, y=900, size=120, align="left", colors=None, lead=1.12):
    """Lines rise out of a mask; `y` is the last line's baseline. A line starting with * is yellow."""
    n = len(lines)
    for i, s in enumerate(lines):
        yellow = s.startswith("*"); s = s.lstrip("*")
        q = ease_out(span(p, i * 0.15, 0.7 + i * 0.15))
        if q <= 0:
            continue
        by = y - (n - 1 - i) * size * lead
        f = anton(size)
        c.save(); c.clipRect(skia.Rect(-400, by - size * 1.12, 4000, by + size * 0.26))
        dy = (1 - q) * size * 1.3
        text(c, s, x + 3, by + dy + 5, f, shadow(0.7), align)
        text(c, s, x, by + dy, f, paint(YELLOW if yellow else WHITE), align)
        c.restore()


def low_shade(c, a, w=W, h=H, top=0.5, k=0.62):
    """Soft dark gradient at the bottom of the frame so a headline reads on busy footage."""
    if a <= 0:
        return
    g = skia.GradientShader.MakeLinear([skia.Point(0, h * top), skia.Point(0, h)], [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, int(255 * k * a))])
    c.drawRect(skia.Rect(0, h * top, w, h), skia.Paint(Shader=g))


def headline(lines, when=None, x=70, y=900, size=120, align="left", until=None):
    lines = [lines] if isinstance(lines, str) else lines
    def f(c, t, t0):
        a = t0 if when is None else when
        if t < a or (until and t > until):
            return
        if y > 700:
            low_shade(c, span(t, a - 0.0, a + 0.4))
        draw_headline(c, lines, span(t, a, a + 0.55), x, y, size, align)
    f.__name__ = "headline"
    return f


def draw_tag(c, s, p, x=70, y=120, size=44, color=YELLOW):
    if p <= 0:
        return
    f = font("bold", size); w = text_w(s, f) + 44; h = size * 1.55
    c.save(); c.clipRect(skia.Rect(x - 12, y - h, x + w * ease_out(p) + 4, y + h))
    c.drawRect(skia.Rect(x, y - h * 0.68, x + w, y + h * 0.32), paint(color))
    text(c, s, x + 22, y, f, paint(INK if color == YELLOW else WHITE), "left"); c.restore()


def news_tag(s, when=None, x=70, y=120, size=44, color=YELLOW, until=None):
    def f(c, t, t0):
        a = t0 if when is None else when
        if until and t > until:
            return
        draw_tag(c, s, span(t, a, a + 0.35), x, y, size, color)
    f.__name__ = "news_tag"
    return f


def backdrop(name, start=0.0, sigma=18, dim=0.5, w=W, h=H, vertical=False):
    """A clip, blurred and dimmed, as a background for graphics."""
    if vertical:
        from .broll import vclip as _clip
    else:
        _clip = clip
    src = _clip(name, start=start, push=(1.05, 1.1))
    pt = skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma, skia.TileMode.kClamp))
    def f(c, t, t0):
        c.save(); c.clipRect(skia.Rect(0, 0, w, h)); c.saveLayer(None, pt); src(c, t, t0); c.restore(); c.restore()
        c.drawRect(skia.Rect(0, 0, w, h), paint("#05070C", dim))
    f.clip = name
    return f


def doc_card(value, name, bg):
    """Chapter card: the next clip blurred, one huge yellow word, the chapter name, a thin yellow line."""
    b = backdrop(bg)
    def f(c, t, t0):
        b(c, t, t0)
        p = span(t, t0 + 0.05, t0 + 0.6)
        draw_headline(c, ["*" + value], p, W / 2, 620, 300, "center")
        c.drawRect(skia.Rect(W / 2 - 480 * ease(p), 672, W / 2 + 480 * ease(p), 678), paint(YELLOW))
        draw_headline(c, [name], span(t, t0 + 0.2, t0 + 0.75), W / 2, 790, 84, "center")
    f.kind = "card"; f.__name__ = "doc_card"
    return f


def freeze(name, stop, word, start=0.0, sub=None):
    """The clip runs, freezes on `stop`, dims, and a huge yellow word slams in."""
    from .broll import _draw
    def f(c, t, t0):
        q = span(t, stop, stop + 0.35)
        c.save(); k = 1 + 0.05 * ease_out(q); c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-W / 2, -H / 2)
        _draw(c, name, min(t, stop), t0, W, H, start, 1.0, (1.0, 1.04), None, True, 8.0); c.restore()
        if q > 0:
            c.drawRect(skia.Rect(0, 0, W, H), paint("#05070C", 0.62 * q))
            s = 1.35 - 0.35 * ease_out(q)
            c.save(); c.translate(W / 2, 640); c.scale(s, s)
            text(c, word, 4, 8, anton(330), shadow(0.8 * q, 14)); text(c, word, 0, 0, anton(330), paint(YELLOW, q)); c.restore()
    f.kind, f.clip, f.__name__ = "broll", name, "freeze"
    return f


def doc_prompt(question, options, bg, when=None, start=0.0):
    """Comment question over blurred footage: the question in white, the answers as big yellow tags."""
    b = backdrop(bg, start, dim=0.55)
    def f(c, t, t0):
        b(c, t, t0); a = t0 if when is None else when
        draw_headline(c, [question], span(t, a, a + 0.5), W / 2, 420, 110, "center")
        fz = anton(96); ws = [text_w(o, fz) + 90 for o in options]; gap = 50
        x = W / 2 - (sum(ws) + gap * (len(ws) - 1)) / 2
        for i, (o, w) in enumerate(zip(options, ws)):
            q = span(t, a + 0.4 + i * 0.3, a + 0.8 + i * 0.3)
            if q > 0:
                k = back_out(q); c.save(); c.translate(x + w / 2, 630); c.scale(k, k)
                c.drawRect(skia.Rect(-w / 2, -85, w / 2, 75), paint(YELLOW)); text(c, o, 0, 38, fz, paint(INK)); c.restore()
            x += w + gap
        text(c, "Tell me in the comments", W / 2, 830, font("semibold", 46), paint(WHITE, span(t, a + 1.0, a + 1.5)))
    f.__name__, f.kind = "comment_prompt", "doc"
    return f


def black():
    def f(c, t, t0):
        c.drawRect(skia.Rect(0, 0, W, H), paint("#000000"))
    f.__name__, f.kind = "black", "doc"
    return f


def light_bg(c, t=0.0, w=W, h=H):
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, h)], [skia.Color(0x12, 0x3A, 0x55), skia.Color(0x07, 0x1E, 0x33)])
    c.drawRect(skia.Rect(0, 0, w, h), skia.Paint(Shader=g))
