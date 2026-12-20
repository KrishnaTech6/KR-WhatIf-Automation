"""Transcribe a voice file (sherpa-onnx parakeet, word timestamps) and align it to the voice script.
main  -> video/anchors.json        (beat spans + word times; timeline.py switches to real mode)
short -> video/anchors_short.json  (script words as written + heard start times; used by vertical.py)
"""
import difflib
import re
import json
import os

import numpy as np
import soundfile as sf

from . import ctx
from .assets import asr_dir
from .script import Beats, norm, vertical_lines


def transcribe(path):
    import sherpa_onnx
    A = asr_dir()
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=f"{A}/encoder.int8.onnx", decoder=f"{A}/decoder.int8.onnx", joiner=f"{A}/joiner.int8.onnx",
        tokens=f"{A}/tokens.txt", model_type="nemo_transducer", num_threads=4)
    x, sr = sf.read(path, dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    if sr != 16000:
        import scipy.signal as ss
        x = ss.resample_poly(x, 16000, sr).astype(np.float32); sr = 16000
    hop = int(0.01 * sr)
    e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
    cuts, pos = [0], 0
    while pos + 25 * sr < len(x):                      # ~25 s chunks, cut at the quietest 10 ms
        lo, hi = (pos + 20 * sr) // hop, min(len(e), (pos + 28 * sr) // hop)
        k = lo + int(np.argmin(e[lo:hi])); pos = k * hop; cuts.append(pos)
    cuts.append(len(x))
    words = []
    for a, b in zip(cuts, cuts[1:]):
        s = rec.create_stream(); s.accept_waveform(sr, x[a:b]); rec.decode_stream(s)
        r, cur = s.result, None
        for tok, ts in zip(r.tokens, r.timestamps):
            if tok.startswith(" ") or cur is None:
                if cur:
                    words.append(cur)
                cur = [a / sr + ts, tok.strip()]
            else:
                cur[1] += tok
        if cur:
            words.append(cur)
    return spoken_form(words), len(x) / sr


_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen " \
        "seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _under100(n):
    return _ONES[n] if n < 20 else _TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")


def _num_words(n):
    """1234567 -> ['one', 'million', 'two', 'hundred', 'thirty-four', 'thousand', ...] (as the scripts spell them)."""
    if n < 100:
        return [_under100(n)]
    for size, name in ((10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand"), (100, "hundred")):
        if n >= size:
            q, r = divmod(n, size)
            return _num_words(q) + [name] + (_num_words(r) if r else [])
    return [str(n)]


def _year_words(n):
    hi, lo = divmod(n, 100)
    return [_under100(hi)] + (["oh", _ONES[lo]] if 0 < lo < 10 else [_under100(lo)] if lo else ["hundred"])


def spoken_form(words):
    """The ASR writes numbers as digits ('7 a.m.', '2007', '70%', '6pm?'); the voice scripts spell them out
    ('seven AM', 'twenty oh seven', 'seventy percent'). Rewrite the heard words the way the scripts spell them,
    so word-match QA and anchors don't count every number as unheard (Dec 2026)."""
    out = []
    for t, w in words:
        m = re.fullmatch(r"([^\w]*)(\d+(?:,\d{3})*(?:\.\d+)?)(%|[ap]\.?m\.?)?([^\w]*)", w, re.I)
        if not m:
            lw = w.lower().strip(".,?!")
            if lw in ("a.m", "p.m", "a.m.", "p.m.") or (lw in ("am", "pm") and out):
                out.append([t, lw.replace(".", "").upper()]); continue
            if lw.rstrip(".") in ("m",) and out and out[-1][1].lower() in ("p", "a"):
                out[-1][1] = out[-1][1].upper() + "M"; continue
            if re.fullmatch(r"[A-Z]{2,3}", w.strip(".,?!")) and w.strip(".,?!") not in ("AI", "AM", "PM", "OK"):
                for k, ch in enumerate(w.strip(".,?!")):          # 'KR s' -> 'K', "R's" (scripts spell acronyms)
                    out.append([t + 0.12 * k, ch])
                continue
            if lw == "s" and out and re.fullmatch(r"[A-Z]", out[-1][1]):
                out[-1][1] += "'s"; continue
            if lw == "cent" and out and out[-1][1].lower() == "per":
                out[-1][1] = "percent"; continue
            out.append([t, w]); continue
        num = m.group(2).replace(",", "")
        if "." in num:
            a, b = num.split(".")
            toks = _num_words(int(a)) + ["point"] + [_ONES[int(d)] for d in b]
        else:
            n = int(num)
            toks = _year_words(n) if 1900 <= n <= 2099 and "," not in m.group(2) and not m.group(3) else _num_words(n)
        suf = (m.group(3) or "").lower().replace(".", "")
        if suf == "%":
            toks.append("percent")
        elif suf in ("am", "pm"):
            toks.append(suf.upper())
        toks[-1] += m.group(4) or ""
        for k, tok in enumerate(toks):
            out.append([t + 0.18 * k, tok])
    return out


def _match(script_words, words, step):
    """difflib-align normalized script words to heard words; interpolate the unmatched ones."""
    heard = [norm(w) for _, w in words]
    sm = difflib.SequenceMatcher(None, script_words, heard, autojunk=False)
    times = [None] * len(script_words)
    for blk in sm.get_matching_blocks():
        for i in range(blk.size):
            times[blk.a + i] = words[blk.b + i][0]
    idx = [i for i, t in enumerate(times) if t is not None]
    for i in range(len(times)):
        if times[i] is None:
            p = max([j for j in idx if j < i], default=None); n = min([j for j in idx if j > i], default=None)
            if p is None:
                times[i] = times[n] - step * (n - i)
            elif n is None:
                times[i] = times[p] + step * (i - p)
            else:
                times[i] = times[p] + (times[n] - times[p]) * (i - p) / (n - p)
    return times, len(idx) / max(1, len(script_words))


def align_main(words, total):
    bt = Beats("full")
    script = [(k, norm(tok)) for k, toks in zip(bt.keys, bt.toks()) for tok in toks if tok != "(beat)" and norm(tok)]
    times, match = _match([w for _, w in script], words, 0.4)
    W, S = {}, {}
    for (k, w), t in zip(script, times):
        W.setdefault(k, []).append((w, round(t, 3)))
    for k in bt.keys:
        S[k] = (W[k][0][1], W[k][-1][1] + 0.45)
    return {"words": W, "spans": S, "total": total, "match": round(match, 4)}


def align_vertical(job, words, total):
    toks = [t for l in vertical_lines(job) for t in l.split() if t != "(beat)"]
    times, match = _match([norm(t) for t in toks], words, 0.35)
    return {"words": [[round(t, 3), w] for t, w in zip(times, toks)], "total": total, "match": round(match, 3)}


def run(job):
    wav = ctx.voice_wav(job)
    words, total = transcribe(wav)
    json.dump({"words": words}, open(os.path.join(ctx.VIDEO, f"transcript_{job}.json"), "w"))
    if job == "main":
        d = align_main(words, total)
        json.dump(d, open(os.path.join(ctx.VIDEO, "anchors.json"), "w"))
        for k, sp in d["spans"].items():
            print(f"  {k:12s} {sp[0]:7.2f} - {sp[1]:7.2f}")
    else:
        d = align_vertical(job, words, total)
        json.dump(d, open(os.path.join(ctx.VIDEO, f"anchors_{job}.json"), "w"))
    print(f"{job}: {os.path.basename(wav)}  words {len(words)}  match {d['match']:.1%}  total {total:.1f} s")
    return d
