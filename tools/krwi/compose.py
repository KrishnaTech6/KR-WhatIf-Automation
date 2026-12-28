"""Shot list -> frame. A shot list is [(start_seconds, fn(c, t, t0), transition), ...] sorted by start.
The compositor draws the previous shot under the new one during the transition, then the film finish
(grain + vignette). Everything is a pure function of t, so frames render in any order."""
import skia

from .art import W, H, span, ease, paint
from . import style

TRANS = {"cut": 0.0, "fade": 0.35, "iris": 0.5, "zoom": 0.4, "whip": 0.3, "flash": 0.25}


def render_frame(c, t, shots):
    idx = max(i for i, s in enumerate(shots) if s[0] <= t or i == 0)
    st, fn, tr = shots[idx]
    kind = getattr(fn, "kind", None)
    t = style.frame_time(t, kind)          # collage: 12 fps stop-motion (identity in atlas / cinematic)
    style.ctx_t[0] = t
    c.save()
    style.frame_jitter(c, W, H, t, kind)   # collage: tiny whole-frame boil per drawing
    d = TRANS[tr]
    p = span(t, st, st + d) if d else 1.0
    if p < 1 and idx > 0:
        pst, pfn, _ = shots[idx - 1]
        pfn(c, t, pst)
        if tr == "iris":
            c.save(); clip = skia.Path(); clip.addCircle(W / 2, H / 2, ease(p) * 1150); c.clipPath(clip, doAntiAlias=True)
            fn(c, t, st); c.restore()
        elif tr == "flash":
            fn(c, t, st); c.drawRect(skia.Rect(0, 0, W, H), paint("cream", 1 - p))
        elif tr == "whip":
            c.saveLayerAlpha(None, int(255 * ease(p))); c.translate((1 - ease(p)) * 300, 0); fn(c, t, st); c.restore()
        elif tr == "zoom":
            c.saveLayerAlpha(None, int(255 * ease(p))); k = 1.25 - 0.25 * ease(p)
            c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-W / 2, -H / 2); fn(c, t, st); c.restore()
        else:
            c.saveLayerAlpha(None, int(255 * ease(p))); fn(c, t, st); c.restore()
    else:
        fn(c, t, st)
    c.restore()
    style.finish(c, W, H, t, kind)         # atlas: the original grain + vignette
    if kind not in ("logo", "end"):
        logo_bug(c, t)
    return shots[idx]


_bug = []


def _bug_span():
    """Krishna, 13 Dec 2026: retention fell hardest at 0:07-0:17, right where the logo sting sat, so the opening has no
    sting. The brand shows as a small corner logo through the first chapter instead (from the end of the hook to the
    end of the next beat). video/run.json {"logo_bug": false} turns it off."""
    if not _bug:
        span_ = None
        try:
            import json, os
            from . import ctx
            cfg = os.path.join(ctx.VIDEO, "run.json")
            on = json.load(open(cfg)).get("logo_bug", True) if os.path.exists(cfg) else True
            from .timeline import E, BEAT_KEYS
            if on and len(BEAT_KEYS) > 2:
                span_ = (E(BEAT_KEYS[0]), E(BEAT_KEYS[1]))
        except Exception:
            span_ = None
        _bug.append(span_)
    return _bug[0]


def logo_bug(c, t, x=W - 92, y=92, s=0.2):
    sp = _bug_span()
    if not sp or not (sp[0] <= t <= sp[1]):
        return
    from logo import draw_logo                  # brand/logo.py, unchanged (LOCKED)
    a = min(1.0, (t - sp[0]) / 0.5, (sp[1] - t) / 0.5) * 0.85
    c.saveLayerAlpha(None, int(255 * max(0.0, a)))
    draw_logo(c, x, y, s, 1.0, t)
    c.restore()


def frame_key(t, shots):
    """Same key = same picture (collage holds each drawing 1/12 s), so renders can reuse the last frame.
    None = always draw (atlas, cinematic, brand moments)."""
    if style.NAME != "collage" or style.SMOOTH:
        return None
    idx = max(i for i, s in enumerate(shots) if s[0] <= t or i == 0)
    kind = getattr(shots[idx][1], "kind", None)
    if kind in ("logo", "end"):
        return None
    return (idx, round(style.frame_time(t, kind) * 12))


def check(shots):
    """Shot list sanity: sorted starts, known transitions. Returns a list of problems (empty = OK)."""
    bad = []
    for i, (st, fn, tr) in enumerate(shots):
        if tr not in TRANS:
            bad.append(f"shot {i} ({getattr(fn, '__name__', fn)}): unknown transition {tr!r}")
        if i and st < shots[i - 1][0]:
            bad.append(f"shot {i} ({getattr(fn, '__name__', fn)}) starts at {st:.2f} s, before shot {i - 1} ({shots[i - 1][0]:.2f} s)")
    return bad
