"""Real footage, full frame, for the main video (16:9) and native verticals (9:16).

Clips live in runs/<slug>/broll/<name>.mp4 (any shape). runs/<slug>/broll/sources.json keeps where each came from:
    {"<name>": {"url": "...", "page": "https://www.pexels.com/video/...", "credit": "Name / Pexels", "focus": 0.5}}
`focus` (0 = left edge, 1 = right edge) is where the subject sits, so a crop never cuts it off.

    wi.py <slug> broll get NAME URL [PAGE] [CREDIT]   download one clip (direct file link) + record its source
    wi.py <slug> broll list                           every clip: length, size, shape, used in which shot, footage share

In shots.py (from krwi.lib import *):
    clip("rain_street", start=2.0, rate=1.0, push=(1.0, 1.06), focus=None, grade=True)          16:9 full frame
    layer(clip("traffic"), pop_at("MUMBAI", T("hook", "mumbai")))                               style drawn on top
In vertical_plan.py:  vclip("rain_street", ...) draws the same clip natively on the 1080x1920 canvas
(portrait clips fill it; landscape clips are cropped around `focus`), never a crop of the finished 16:9 frame.

Frames are decoded straight at the output size by ffmpeg (cover-scaled, cropped around the focus, graded), so a
render worker reads them in order with almost no cost; a jump restarts the decoder at that time.
"""
import json
import os
import subprocess
import sys

import numpy as np
import skia

from . import ctx

GRADE = "eq=contrast=1.06:saturation=1.06:gamma=0.98"
FPS = ctx.FPS
_readers = {}


def folder():
    return os.path.join(ctx.RUN, "broll")


def sources():
    p = os.path.join(folder(), "sources.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def path_of(name):
    for ext in (".mp4", ".mov", ".webm", ".m4v"):
        p = os.path.join(folder(), name + ext)
        if os.path.exists(p):
            return p
    return None


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height:format=duration", "-of", "json", p], capture_output=True, text=True)
    d = json.loads(r.stdout or "{}")
    s = (d.get("streams") or [{}])[0]
    return s.get("width", 0), s.get("height", 0), float(d.get("format", {}).get("duration", 0) or 0)


class Reader:
    """Sequential RGBA frames of one clip at one output size; restarts the decoder only on a jump."""
    def __init__(self, p, w, h, focus, grade, rate):
        self.p, self.w, self.h, self.focus, self.grade, self.rate = p, w, h, focus, grade, rate
        sw, sh, self.dur = probe(p)
        self.proc, self.next_i, self.last = None, -1, (None, None)

    def _start(self, i):
        if self.proc:
            self.proc.kill()
        f = self.focus
        vf = (f"scale={self.w}:{self.h}:force_original_aspect_ratio=increase:flags=bicubic,"
              f"crop={self.w}:{self.h}:(iw-{self.w})*{f:.3f}:(ih-{self.h})/2,fps={FPS / self.rate:.4f}")
        if self.grade:
            vf += "," + GRADE
        ss = (i / FPS * self.rate) % max(0.04, self.dur - 0.1)
        self.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", self.p, "-vf", vf,
                                      "-pix_fmt", "rgba", "-f", "rawvideo", "-"], stdout=subprocess.PIPE,
                                     stderr=subprocess.DEVNULL)
        self.next_i = i

    def frame(self, i):
        if self.last[0] == i:
            return self.last[1]
        if self.proc is None or i != self.next_i or i - self.next_i > 3:
            self._start(i)
        n = self.w * self.h * 4
        buf = self.proc.stdout.read(n)
        if len(buf) < n:                                  # clip ran out: loop it
            self._start(0 if i == 0 else i % max(1, int((self.dur - 0.1) * FPS / self.rate)))
            buf = self.proc.stdout.read(n)
        self.next_i = i + 1
        if len(buf) < n:
            return None
        img = skia.Image.fromarray(np.frombuffer(buf, np.uint8).reshape(self.h, self.w, 4),
                                   colorType=skia.ColorType.kRGBA_8888_ColorType)
        self.last = (i, img)
        return img


def _reader(name, w, h, focus, grade, rate):
    p = path_of(name)
    if p is None:
        return None
    if focus is None:
        focus = float(sources().get(name, {}).get("focus", 0.5))
    key = (name, w, h, round(focus, 3), grade, rate)
    if key not in _readers:
        while len(_readers) >= 5:                          # each reader holds an ffmpeg decoder: keep only the last few
            old = _readers.pop(next(iter(_readers)))
            if old.proc:
                old.proc.kill(); old.proc.stdout.close(); old.proc.wait()
        _readers[key] = Reader(p, w, h, focus, grade, rate)
    else:
        _readers[key] = _readers.pop(key)                  # most recently used last
    return _readers[key]


def _missing(c, w, h, name):
    from .art import paint, font, text
    c.drawRect(skia.Rect(0, 0, w, h), paint("space"))
    text(c, f"CLIP MISSING: {name}", w / 2, h / 2, font("bold", 44 if w > h else 40), paint("coral"))


def _draw(c, name, t, t0, w, h, start, rate, push, focus, grade, hold):
    r = _reader(name, w, h, focus, grade, rate)
    if r is None:
        _missing(c, w, h, name); return
    i = int(round((max(0.0, t - t0) + start / rate) * FPS))
    img = r.frame(i)
    if img is None:
        _missing(c, w, h, name); return
    k = push[0] + (push[1] - push[0]) * min(1.0, max(0.0, t - t0) / hold)
    c.save()
    c.translate(w / 2, h / 2); c.scale(k, k); c.translate(-w / 2, -h / 2)
    c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()


def clip(name, start=0.0, rate=1.0, push=(1.0, 1.06), focus=None, grade=True, hold=8.0):
    """Main-video shot: the clip full frame, graded, with a slow push (1.00 -> 1.06 over `hold` s).
    rate < 1 = slow motion. Overlays go on top with layer(clip(...), ...)."""
    def f(c, t, t0):
        _draw(c, name, t, t0, ctx.W, ctx.H, start, rate, push, focus, grade, hold)
    f.__name__, f.kind, f.clip = f"clip:{name}", "broll", name
    return f


def vclip(name, start=0.0, rate=1.0, push=(1.0, 1.05), focus=None, grade=True, hold=6.0):
    """Vertical-native shot fn(c, t, t0) on the 1080x1920 canvas (use inside vertical_plan.py with native())."""
    def f(c, t, t0):
        _draw(c, name, t, t0, ctx.VW, ctx.VH, start, rate, push, focus, grade, hold)
    f.__name__, f.kind, f.clip = f"vclip:{name}", "broll", name
    return f


def share(shots, total):
    """Fraction of the runtime on real footage (shots whose kind is 'broll', or a layer that starts with one)."""
    on = 0.0
    for i, (st, fn, tr) in enumerate(shots):
        end = shots[i + 1][0] if i + 1 < len(shots) else total
        if getattr(fn, "kind", None) == "broll":
            on += max(0.0, end - st)
    return on / max(1e-6, total)


def get(name, url, page="", credit=""):
    os.makedirs(folder(), exist_ok=True)
    ext = os.path.splitext(url.split("?")[0])[1] or ".mp4"
    dst = os.path.join(folder(), name + ext)
    subprocess.run(["curl", "-sS", "-f", "-L", "-m", "300", "-o", dst, url], check=True)
    w, h, d = probe(dst)
    if not d:
        os.remove(dst)
        raise SystemExit(f"{name}: not a video ({url[:80]})")
    S = sources()
    S.setdefault(name, {}).update({"url": url, "page": page, "credit": credit})
    S[name].setdefault("focus", 0.5)
    json.dump(S, open(os.path.join(folder(), "sources.json"), "w"), indent=1)
    print(f"{name}: {w}x{h} {'portrait' if h > w else 'landscape'}, {d:.1f} s, {os.path.getsize(dst) / 1e6:.1f} MB")


def list_clips():
    S = sources()
    used = {}
    try:
        import shots as SH
        from .timeline import TOTAL
        L = SH.SHOTS()
        for st, fn, tr in L:
            for x in [fn] + list(getattr(fn, "parts", [])):
                if getattr(x, "clip", None):
                    used.setdefault(x.clip, []).append(round(st, 1))
        print(f"footage share of the main video: {share(L, TOTAL):.0%} (target ~60%)")
    except Exception as e:                                  # no shots.py yet
        print("(no shot list yet:", type(e).__name__, ")")
    names = sorted({os.path.splitext(f)[0] for f in os.listdir(folder()) if not f.endswith(".json")}) if os.path.isdir(folder()) else []
    for n in names:
        w, h, d = probe(path_of(n))
        print(f"  {n:24s} {w}x{h} {d:5.1f} s  focus {S.get(n, {}).get('focus', 0.5)}  used at {used.get(n, '-')}  "
              f"{S.get(n, {}).get('credit', '')}")
    for n in sorted(set(used) - set(names)):
        print(f"  {n:24s} MISSING (used at {used[n]})")


def cli(args):
    if not args or args[0] == "list":
        list_clips()
    elif args[0] == "get":
        get(*args[1:5])
    else:
        print(__doc__)


if __name__ == "__main__":
    cli(sys.argv[1:])
