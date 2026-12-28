"""Paper stickers: well-drawn objects (hands, feet, brain, rat, shoe...) printed with a halftone screen, with the
collage paper border and shadow baked in, so drawing one is a single drawImage. See stickers/README.md."""
import functools
import os

import numpy as np
import skia
from PIL import Image, ImageFilter

from .style import PAPER

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stickers")
_LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
PAD = 34


def _skimg(im):
    a = np.asarray(im.convert("RGBA"))
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()


@functools.lru_cache(maxsize=256)
def _make(name, h, border, shadow):
    im = Image.open(os.path.join(DIR, name + ".png")).convert("RGBA")
    w = max(1, round(im.width * h / im.height))
    im = im.resize((w, h), Image.LANCZOS)
    if not border:
        return _skimg(im), w, h
    S = Image.new("RGBA", (w + 2 * PAD, h + 2 * PAD))
    S.paste(im, (PAD, PAD))
    al = S.getchannel("A")
    r = border
    big = al.filter(ImageFilter.GaussianBlur(r * 0.62)).point(lambda v: min(255, max(0, (v - 14) * 9)))   # round dilate
    out = Image.new("RGBA", S.size)
    if shadow:
        sh = Image.new("RGBA", S.size); sh.paste((0, 0, 0, 255), (0, 0), big)
        m = Image.new("L", S.size); m.paste(big.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.38)), (7, 11))
        out = Image.new("RGBA", S.size, (0, 0, 0, 0)); out.putalpha(m)
    p = tuple(int(PAPER[i:i + 2], 16) for i in (1, 3, 5))
    edge = Image.new("RGBA", S.size, p + (0,)); edge.putalpha(big)
    out = Image.alpha_composite(out, edge)
    out = Image.alpha_composite(out, S)
    return _skimg(out), w, h


def size(name, h):
    with Image.open(os.path.join(DIR, name + ".png")) as im:
        return im.width * h / im.height, h


def st(c, name, x, y, h, rot=0.0, flip=False, k=1.0, kx=1.0, ky=1.0, a=1.0, border=8, shadow=True, tint=None, ax=0.5, ay=0.5):
    """Draw sticker `name`, h px tall, with its anchor (ax, ay: 0-1 inside the picture) at (x, y). Animate k / kx / ky / rot / a, not h
    (each h is prepared once). border=0 = bare picture, for building a bigger cut-out. tint = flat colour (shadows)."""
    if k <= 0.001 or a <= 0.003:
        return
    img, w, h_ = _make(name, int(h), border, shadow)
    pad = PAD if border else 0
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * kx * (-1 if flip else 1), k * ky)
    p = skia.Paint(AntiAlias=True, Alphaf=max(0.0, min(1.0, a)))
    if tint:
        r, g, b = (int(tint[i:i + 2], 16) for i in (1, 3, 5))
        p.setColorFilter(skia.ColorFilters.Blend(skia.Color(r, g, b, int(255 * max(0, min(1, a)))), skia.BlendMode.kSrcIn)); p.setAlphaf(1.0)
    c.drawImage(img, -ax * w - pad, -ay * h_ - pad, _LIN, p)
    c.restore()
