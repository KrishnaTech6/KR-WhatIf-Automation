"""One check for a video: `python3 tools/wi.py <slug> check [script|audio|shots|video|text|all]`.

Every rule that used to live only as an instruction is code here, so it runs the same way every time.
Each line is PASS, WARN (look at it, may be fine) or FAIL (fix before the next checkpoint). Exit code 1 on any FAIL.
Parts that have nothing to check yet (no audio, no render) are skipped with an INFO line.
"""
import json
import os
import re
import subprocess
import sys

from . import ctx

VENDOR = os.path.join(ctx.TOOLS, "vendor", "ig")
MOODS = {"soft", "neutral", "wonder", "deep", "tense", "dramatic", "warm", "playful", "deadpan"}
LENGTHS = {"3-4 min": (480, 580), "4-5 min": (620, 720), "8-10 min": (1250, 1500)}
# Krishna, 14 Dec 2026: a vertical is as long as its story needs, not one second longer (3,098-Shorts study:
# 35-60 s did slightly worse than normal, under 20 s or over 90 s made almost no difference). So no target band:
# only a floor (a complete micro-story) and a padding alarm past ~90 s.
VERTICAL_WORDS = {"short": (40, 240), "reel": (40, 240)}


class Report:
    def __init__(self):
        self.fails = self.warns = 0

    def head(self, name):
        print(f"\n{name}")

    def line(self, status, name, msg):
        if status == "FAIL":
            self.fails += 1
        elif status == "WARN":
            self.warns += 1
        print(f"  {status:4s}  {name:16s} {msg}")

    def ok(self, cond, name, msg, bad="FAIL"):
        self.line("PASS" if cond else bad, name, msg)


MARKS = r"\{\w+\}|\[\w+\]|\(breath\)|\(pause\s+[\d.]+(?:\s+\w+)?\)|\(beat\)"
SLANG = {"chai", "bas", "yaar", "arre", "dosto", "bhai", "guys", "accha", "theek", "jugaad", "desi", "bro"}
META = re.compile(r"\b(in this video|let's find out|let's dive|let's begin|before we (start|begin)|welcome( back)?|"
                  r"i went through|i checked|i read|stick around|stay till the end|without further ado|subscribe)\b")
LOOP = re.compile(r"\?|\b(but (that's|here's|this)|here's (the|what)|the real|what nobody|and that's (when|where)|"
                  r"until|except|wait|which means|the strange part|the worst part)\b")


def _spoken_words(lines):
    return [w for l in lines for w in re.sub(MARKS, " ", l).split()]


def _est_seconds(lines, wpm):
    words = len(_spoken_words(lines))
    beats = sum(l.count("(beat)") for l in lines)
    pauses = sum(float(x) for l in lines for x in re.findall(r"\(pause\s+([\d.]+)(?:\s+\w+)?\)", l))
    return words * 60 / wpm + beats + pauses


def _first_sentence(lines):
    txt = " ".join(_spoken_words(lines[:1]))
    m = re.match(r"(.+?[.?!])(\s|$)", txt)
    return (m.group(1) if m else txt).split()


HIGH = {"tense", "dramatic", "deep", "wonder"}            # a reveal or escalation; the rest are breathers
TITLE_STOP = {"the", "a", "an", "of", "and", "to", "in", "on", "is", "it", "its", "your", "you", "what", "if", "why",
              "how", "for", "with", "from", "at", "by", "be", "was", "were", "did", "do", "does", "had", "has", "have",
              "would", "will", "could", "got", "became", "started", "india", "indias", "indian", "every", "all"}
EFFORT = re.compile(r"\bi (went through|checked|read|ran|worked|calculated|crunched|dug|looked at|counted|pulled|"
                    r"studied|compared|asked|tracked)\b|\b(reports|studies|surveys|datasets|papers|sources)\b")


def _timed(bt):
    """Estimated timing of the main script, same rules as the timeline's estimate mode.
    -> words [(beat_index, token, t)], spans [(t0, t1)] per beat, total."""
    from .script import norm
    t, words, spans = 0.0, [], []
    for i, (k, toks) in enumerate(zip(bt.keys, bt.toks())):
        if k == bt.hard_cut:
            t += 1.2
        t0 = t
        for tok in toks:
            if tok == "(beat)":
                t += 1.0; continue
            if norm(tok):
                words.append((i, tok, t))
            t += 0.4 + (0.15 if tok.endswith(("...", "?", ".")) else 0.0)
        spans.append((t0, t)); t += 1.2
    return words, spans, t


def _segments(beat):
    """A beat split at its {mood} switches -> [(mood, seconds)]."""
    segs, mood, cur = [], beat["mood"], []
    for l in beat["lines"]:
        m = re.match(r"\s*\{(\w+)\}", l)
        if m and cur:
            segs.append((mood, _est_seconds(cur, 150))); cur = []
        if m:
            mood = m.group(1).lower()
        cur.append(l)
    if cur:
        segs.append((mood, _est_seconds(cur, 150)))
    return segs


def _retention(R, bt, beats):
    """Retention rules from the MrBeast breakdown (Krishna, 15 Nov 2026). All WARN: look, then decide."""
    from .script import norm
    words, spans, total = _timed(bt)
    # title said in plain words within 5 s, not read out as a question
    title = bt.headers.get("TITLE", "")
    keys = [w for w in (norm(x) for x in title.split()) if w and not w.isdigit() and w not in TITLE_STOP]
    early = [norm(tok) for _, tok, t in words if t <= 5.0]
    stem = lambda w: w[:5]
    hit = [k for k in keys if any(stem(e) == stem(k) for e in early)]
    need = (len(keys) + 1) // 2
    R.ok(not keys or len(hit) >= need, "title echo", f"{len(hit)}/{len(keys)} title words said by 0:05 "
         f"({', '.join(hit) or '-'}; need {need}: say the title's promise in plain words)", "WARN")
    first = " ".join(_spoken_words(beats[0]["lines"][:1])).lower()
    R.ok(not first.startswith("what if"), "hook opener", "starts with the consequence, not the title as a question"
         if not first.startswith("what if") else "opens with 'What if...?': say it as something already happening", "WARN")
    # first 60 s (Krishna, 13 Dec 2026: retention fell to ~60% in minute 1): no throat-clearing, curiosity loops open
    first60 = " ".join(tok for _, tok, t in words if t <= 60.0).lower()
    meta = META.search(first60)
    R.ok(meta is None, "no setup talk", "nothing in the first 60 s talks about the video instead of the story" if meta is None
         else f"{meta.group(0)!r} in the first 60 s: cut it or move it after minute one", "WARN")
    ch_t = [t for _, tok, t in words if norm(tok) == "explained"]
    R.ok(not ch_t or ch_t[0] > 60, "channel line", "channel name not spoken in minute one"
         if not ch_t or ch_t[0] > 60 else f"channel name spoken at {ch_t[0]:.0f} s: drop it from minute one", "WARN")
    ch = next((n for n, (i, tok, t) in enumerate(words) if norm(tok) == "explained"), None)
    sents = re.split(r"(?<=[.?!])\s+", " ".join(tok for _, tok, t in words if 10.0 <= t <= 60.0))
    loops = sum(1 for x in sents if LOOP.search(x.lower()))
    R.ok(loops >= 2, "open loops", f"{loops} curiosity lines between 0:10 and 1:00 (need 2+)", "WARN")
    cta = [t for _, tok, t in words if norm(tok) == "subscribe"]
    R.ok(not cta or min(cta) >= 0.35 * total, "cta place", "like/subscribe after the first third" if not cta or min(cta) >= 0.35 * total
         else f"subscribe asked at {min(cta):.0f} s: not before the viewer got real value (after ~35%)", "WARN")
    alltext = " ".join(_spoken_words([l for b in beats for l in b["lines"]])).lower()
    n_ran = len(re.findall(r"i ran the numbers|i worked it out", alltext))
    R.ok(n_ran <= 1, "ran the numbers", f"'I ran the numbers' / 'I worked it out' x{n_ran} (max 1)", "WARN")
    # energy curve, from the beat after the channel line to the end
    start = (words[ch][0] + 1) if ch is not None else 1
    segs = []                                            # (beat_index, t0, t1, high)
    for i in range(start, len(beats)):
        t = spans[i][0]
        for mood, s in _segments(beats[i]):
            segs.append((i, t, t + s, mood in HIGH)); t += s
    if segs:
        dom = {}
        for i, a, b, h in segs:
            dom.setdefault(i, [0.0, 0.0])[h] += b - a
        lvl = [(i, dom[i][1] > dom[i][0]) for i in sorted(dom)]
        pairs = [(bt.keys[a], bt.keys[b]) for (a, ha), (b, hb) in zip(lvl, lvl[1:]) if ha and hb]
        R.ok(not pairs, "energy peaks", "no two high beats back to back" if not pairs else
             f"high beats back to back: {pairs[0][0]} -> {pairs[0][1]} (put a breather between)", "WARN")
        longest, run0, where = 0.0, None, None
        for i, a, b, h in segs + [(None, segs[-1][2], segs[-1][2], True)]:
            if h:
                if run0 is not None and a - run0 > longest:
                    longest, where = a - run0, run0
                run0 = None
            elif run0 is None:
                run0 = a
        R.ok(longest <= 60.0, "energy lows", f"longest low stretch ~{longest:.0f} s" + (f" from {where:.0f} s" if where is not None else "")
             + " (max 60 s without a reveal or escalation)", "WARN")
        peak = next((a for i, a, b, h in segs if h), None)
        gap = (peak - segs[0][1]) if peak is not None else None
        R.ok(gap is not None and gap <= 45.0, "first peak", f"~{gap:.0f} s after the setup starts (cycles short early, max 45 s)"
             if gap is not None else "no high beat after the setup at all", "WARN")
    # bonus beat and a short outro after the twist
    kb = [bt.alias.get(w.strip().lower()) for w in bt.headers.get("KEY_BEATS", "").split(",")]
    tw = next((k for k in kb if k and any(x in k for x in ("payoff", "twist"))), None) or \
        next((k for k, b in zip(bt.keys, beats) if re.search(r"payoff|twist", b["name"], re.I)), None)
    if tw is None:
        R.line("WARN", "twist beat", "no beat named 'payoff' or 'twist' (name it so the outro can be checked)")
    else:
        ti = bt.keys.index(tw)
        after = total - 1.2 - spans[ti][1]
        R.ok(after <= 30.0, "after twist", f"~{after:.0f} s after the {tw} beat (max 30 s)", "WARN")
        later = _segments(beats[ti])[1:] + [s for b in beats[ti + 1:] for s in _segments(b)]
        bonus = any(m in ("warm", "playful", "deadpan") for m, _ in later[:-1] or later)
        R.ok(bonus, "bonus beat", "a warm/playful line after the twist" if bonus else
             "nothing warm or funny after the twist: end on a high note before the sign-off", "WARN")


def _run(tool, *args):
    r = subprocess.run([sys.executable, "-I", os.path.join(VENDOR, tool)] + list(args), capture_output=True, text=True)
    return r.stdout + r.stderr


# ---------------------------------------------------------------- script
def script(R):
    from .script import read, Beats
    R.head("SCRIPT (voice-full/short/reel.txt)")
    if not os.path.exists(os.path.join(ctx.SCRIPT, "voice-full.txt")):
        R.line("INFO", "script", "no voice-full.txt yet"); return
    bt = Beats("full")
    for job in ("full", "short", "reel"):
        p = os.path.join(ctx.SCRIPT, f"voice-{job}.txt")
        if not os.path.exists(p):
            R.line("FAIL", f"{job} script", f"missing voice-{job}.txt"); continue
        txt = open(p).read()
        _, beats = read(job)
        spoken = [l for b in beats for l in b["lines"]]
        digits = [l.strip() for l in spoken if re.search(r"\d", re.sub(MARKS, "", l))]
        R.ok(not digits, f"{job} digits", "numbers spelled out" if not digits else f"digits left: {digits[0][:60]!r}")
        R.ok('"""' not in txt and "'''" not in txt, f"{job} quotes", 'no """ in the script')
        bad = sorted({b["mood"] for b in beats} - MOODS)
        R.ok(not bad, f"{job} moods", "only the 9 moods" if not bad else f"unknown mood(s): {', '.join(bad)}", "WARN")
        sl = sorted({w for w in re.findall(r"[a-z']+", " ".join(_spoken_words(spoken)).lower()) if w in SLANG})
        R.ok(not sl, f"{job} language", "clean, no slang or regional filler" if not sl else f"slang/filler: {', '.join(sl)}")
        tags = max((sum(len(re.findall(r"\[\w+\]", l)) for l in b["lines"]) for b in beats), default=0)
        R.ok(tags <= 2, f"{job} emotion tags", f"max {tags} per beat (2 at most: tags on every line sound jumpy)", "WARN")
        said = " ".join(_spoken_words(spoken)).lower()
        if job == "full":
            last = " ".join(_spoken_words(beats[-1]["lines"])).lower()
            R.ok("subscribe" in said, "cta", "like/subscribe asked" if "subscribe" in said else
                 "no like/subscribe line (one natural ask mid-video, one at the end)", "WARN")
        else:
            R.ok("subscribe" not in said and "like and" not in said, f"{job} cta", "no subscribe ask" if "subscribe" not in said
                 else "asks to subscribe: a Short/Reel points to the full video instead")
            end = " ".join(_spoken_words(beats[-1]["lines"][-2:])).lower()
            R.ok(any(k in end for k in ("full", "youtube", "channel", "whole story", "rest of")), f"{job} pointer",
                 "ends with a cue to the full video" if any(k in end for k in ("full", "youtube", "channel", "whole story", "rest of"))
                 else "last lines don't point to the full video on YouTube", "WARN")
    # main video
    _, beats = read("full")
    lines = [l for b in beats for l in b["lines"]]
    words = len(_spoken_words(lines))
    secs = _est_seconds(lines, 150) + 1.2 * (len(beats) - 1) + 1.2
    band = next((k for k, (a, b) in LENGTHS.items() if a * 0.9 <= words <= b * 1.1), None)
    R.ok(band is not None, "length", f"{words} words, ~{secs / 60:.1f} min" + (f" (fits {band})" if band else
         " (outside every length band +-10%)"), "WARN")
    hook = beats[0]
    hs = _est_seconds(hook["lines"], 150)
    R.line("PASS" if hs <= 15.0 else "WARN" if hs <= 17.0 else "FAIL", "hook length", f"~{hs:.1f} s estimated (max 15 s, then straight into the story)")
    first = _first_sentence(hook["lines"])
    R.ok(len(first) <= 8, "hook line 1", f"{len(first)} words: {' '.join(first)[:70]!r} (under 3 s)", "WARN")
    for h in ("KEY_BEATS", "HARD_CUT_BEFORE"):
        for w in [x.strip() for x in bt.headers.get(h, "").split(",") if x.strip()]:
            R.ok(w.lower() in bt.alias, h.lower(), f"{w!r} -> {bt.alias.get(w.lower(), 'matches no beat name')}")
    hc = bt.hard_cut
    if hc:
        pos = bt.keys.index(hc) / max(1, len(bt.keys) - 1)
        R.ok(0.45 <= pos <= 0.85, "hard cut place", f"before {hc} ({pos:.0%} through the beats; aim ~65-75% of runtime)", "WARN")
    else:
        R.line("WARN", "hard cut", "no HARD_CUT_BEFORE: the biggest escalation gets no silence before it")
    last = " ".join(beats[-1]["lines"]).lower()
    R.ok("next" in last and "what if" in last, "sign-off", "fixed sign-off with the next What If" if "next" in last and "what if" in last
         else "last beat has no 'Next time ... next What If' sign-off", "WARN")
    _retention(R, bt, beats)
    # verticals
    for job, (a, b) in VERTICAL_WORDS.items():
        if not os.path.exists(os.path.join(ctx.SCRIPT, f"voice-{job}.txt")):
            continue
        _, vb = read(job)
        vl = [l for x in vb for l in x["lines"]]
        n = len(_spoken_words(vl))
        R.ok(a <= n <= b, f"{job} words", f"{n}, ~{_est_seconds(vl, 160):.0f} s (no target length: as long as the story "
             f"needs; under {a} words is too thin, over {b} is probably padded)", "WARN")
        f1 = _first_sentence(vl)
        R.ok(len(f1) <= 7, f"{job} line 1", f"{len(f1)} words: {' '.join(f1)[:60]!r} (under 2 s)", "WARN")
        hp = os.path.join(ctx.SCRIPT, f"hooks_{job}.txt")
        if os.path.exists(hp):
            scores = [float(x) for x in re.findall(r"^\s*(?:->)?\s*([\d.]+)\s+(?:STRONG|OK|WEAK|SOLID|FAIR|POOR)", _run("hookscore.py", hp), re.M)]
            if scores:
                top = max(scores)
                R.line("PASS" if top >= 70 else "WARN" if top >= 50 else "FAIL", f"{job} hook score",
                       f"best {top:.0f} (>= 70 strong, under 50 never ships)")


# ---------------------------------------------------------------- audio
def audio(R):
    R.head("VOICE (audio/report.json + final wavs, gate A3)")
    rp = os.path.join(ctx.RUN, "audio", "report.json")
    if not os.path.exists(rp):
        R.line("INFO", "voice", "no audio/report.json yet"); return
    import numpy as np
    import soundfile as sf
    from .script import read
    rep = json.load(open(rp))
    for job, sj in (("main", "full"), ("short", "short"), ("reel", "reel")):
        j = rep.get(job)
        if not j:
            R.line("WARN" if job != "main" else "FAIL", job, "not in report.json"); continue
        ov = j.get("overall")
        if ov is None:
            R.line("WARN", f"{job} words", "no overall word match (redo-only report?)")
        else:
            R.ok(ov >= 97 if job == "main" else ov >= 95, f"{job} words", f"{ov:.1f}% of script words heard (main >= 97)",
                 "FAIL" if job == "main" else "WARN")
        for b in j.get("beats", []):
            for iss in b.get("issues", []):
                R.line("WARN", f"{job} beat {b['n']}", f"@{b['start']:.1f}s {b['name']}: said {iss.get('heard', '')[:50]!r} "
                       f"for {iss.get('text', '')[:50]!r} ({iss.get('why', '')})")
        wav = os.path.join(ctx.FINAL, f"{job}.wav")
        if os.path.exists(wav):
            x, sr = sf.read(wav, dtype="float32")
            pk = 20 * np.log10(max(1e-9, float(np.abs(x).max())))
            R.ok(pk <= -0.9, f"{job} peak", f"{pk:.1f} dBFS (max -1)")
            _, beats = read(sj)
            words = len(_spoken_words([l for b in beats for l in b["lines"]]))
            want = words / 150 * 60
            dur = len(x) / sr
            R.ok(abs(dur - want) <= 0.15 * want + 4 * len(beats) * 0.3, f"{job} length",
                 f"{dur:.1f} s for {words} words (~{want:.0f} s at 150 wpm + pauses)", "WARN")


# ---------------------------------------------------------------- shots + timing
def shots(R):
    R.head("SHOTS + TIMING (video/shots.py, anchors)")
    if not os.path.exists(os.path.join(ctx.VIDEO, "shots.py")):
        R.line("INFO", "shots", "no video/shots.py yet"); return
    from .timeline import MODE, E, B, TOTAL, BEAT_KEYS
    from .compose import check as cc
    import shots as S
    from . import style as st
    cfg = os.path.join(ctx.VIDEO, "run.json")
    set_ = os.path.exists(cfg) and "style" in json.load(open(cfg))
    R.ok(set_, "style", f"{st.NAME} (video/run.json)" if set_ else "no style in video/run.json: rendering atlas; "
         "pick one by the topic rule (`wi.py <slug> style NAME`)", "WARN")
    L = S.SHOTS()
    probs = cc(L)
    R.ok(not probs, "shot list", f"{len(L)} shots, order and transitions OK" if not probs else probs[0])
    R.ok(L[0][0] == 0, "cold open", "first shot at 0.0 s (frame 0 = the hook's consequence)")
    logo = [st for st, fn, tr in L if getattr(fn, "kind", None) == "logo" or "logo" in getattr(fn, "__name__", "")]
    early = [x for x in logo if x <= 60.0]
    R.ok(not early, "no logo sting", "no logo sting in minute one (the corner logo carries the brand)" if not early else
         f"logo sting at {early[0]:.1f} s: remove it (the biggest drops were at 0:07-0:17, where the sting sat)")
    early = [getattr(fn, "__name__", "") for s, fn, tr in L if s <= 60.0]
    eff = [n for n in early if "papers" in n or "counter" in n]
    if eff:
        R.line("INFO", "proof shot", f"{eff[0]} in the first 60 s (sources go on screen, not in the voice)")
    cards = [st for st, fn, tr in L if getattr(fn, "kind", None) == "card" or getattr(fn, "__name__", "") == "f"]
    R.ok(len(cards) >= 3, "chapter cards", f"{len(cards)} (every chapter gets one)", "WARN")
    long = [(i, L[i + 1][0] - st) for i, (st, fn, tr) in enumerate(L[:-1]) if L[i + 1][0] - st > 8.0]
    R.ok(not long, "shot length", "no shot over 8 s" if not long else
         f"{len(long)} shot(s) over 8 s, e.g. #{long[0][0]} {getattr(L[long[0][0]][1], '__name__', '')} {long[0][1]:.1f} s "
         "(needs a change inside at least every 3 s)", "WARN")
    R.ok(L[-1][0] >= TOTAL - 1.0, "end card", f"last shot at {L[-1][0]:.1f} s, voice ends {TOTAL:.1f} s", "WARN")
    # Krishna, 13 Dec 2026: ~60% real footage / ~40% animation; calm, smooth editing; minimal SFX
    from .broll import share, path_of
    fs = share(L, TOTAL)
    R.ok(0.5 <= fs <= 0.72, "footage share", f"{fs:.0%} real footage (target ~60%, animation ~40%)", "WARN")
    miss = sorted({getattr(x, "clip", None) for s, fn, tr in L for x in [fn] + list(getattr(fn, "parts", []))
                   if getattr(x, "clip", None) and not path_of(x.clip)})
    R.ok(not miss, "clips", "every clip downloaded" if not miss else f"missing: {', '.join(miss[:6])}", "WARN")
    jumpy = [i for i, (s, fn, tr) in enumerate(L) if tr in ("whip", "flash")]
    R.ok(len(jumpy) <= 2, "smooth edit", f"{len(jumpy)} whip/flash transitions (max 2: cuts and fades read calmer)", "WARN")
    short = [i for i, (st, fn, tr) in enumerate(L[:-1]) if L[i + 1][0] - st < 1.5 and getattr(fn, "kind", None) != "card"]
    R.ok(len(short) <= 3, "cut rhythm", f"{len(short)} shots under 1.5 s (rapid cuts feel jarring)", "WARN")
    cues = ctx.run_module("cues")
    hits = len(cues.HITS()) if cues and hasattr(cues, "HITS") else 0
    R.ok(hits <= TOTAL / 30 + 1, "sfx budget", f"{hits} extra SFX in cues.HITS() for {TOTAL / 60:.1f} min "
         f"(max ~1 per 30 s: only where a sound lifts the moment)", "WARN")
    vp = ctx.run_module("vertical_plan")
    if vp:
        from .vertical import VT, native_share
        for job in ("short", "reel"):
            try:
                vt = VT(job); ns = native_share(getattr(vp, f"plan_{job}")(vt), vt.total)
                R.ok(ns >= 0.7, f"{job} native", f"{ns:.0%} drawn natively for 9:16 (min 70%; reframed 16:9 frames read as crops)", "WARN")
            except Exception as e:
                R.line("WARN", f"{job} native", f"could not read plan_{job}: {type(e).__name__} {e}")
    R.line("INFO" if MODE == "estimate" else "PASS", "timing", f"{MODE} mode")
    for job, f, lim in (("main", "anchors.json", 0.90), ("short", "anchors_short.json", 0.85), ("reel", "anchors_reel.json", 0.85)):
        p = os.path.join(ctx.VIDEO, f)
        if os.path.exists(p):
            m = json.load(open(p)).get("match", 0)
            R.ok(m >= lim, f"{job} anchors", f"{m:.1%} of script words found in the audio (min {lim:.0%})",
                 "WARN" if m >= lim - 0.1 else "FAIL")


# ---------------------------------------------------------------- rendered files
def video(R):
    from .qa import check as qa
    R.head("RENDERED FILES (video/out)")
    found = False
    for job, name in (("main", "MAIN.mp4"), ("short", "SHORT.mp4"), ("reel", "REEL.mp4")):
        p = os.path.join(ctx.OUT, name)
        if not os.path.exists(p):
            continue
        found = True
        if job == "main":
            from .timeline import TOTAL
            exp = TOTAL + 4.0
        else:
            ap = os.path.join(ctx.VIDEO, f"anchors_{job}.json")
            exp = json.load(open(ap))["total"] if os.path.exists(ap) else None
        ok = qa(p, exp)
        R.ok(ok, name, "all QA lines pass" if ok else "QA failed (see above)")
    thumbs = os.path.join(ctx.VIDEO, "thumbs")
    for f in sorted(os.listdir(thumbs)) if os.path.isdir(thumbs) else []:
        if f.startswith("THUMB") and f.endswith(".jpg"):
            import skia
            im = skia.Image.open(os.path.join(thumbs, f))
            size = os.path.getsize(os.path.join(thumbs, f))
            R.ok((im.width(), im.height()) == (1280, 720) and size < 2_000_000, f, f"{im.width()}x{im.height()}, {size // 1024} KB "
                 "(1280x720, under 2 MB)")
            found = True
    if not found:
        R.line("INFO", "files", "nothing rendered yet")


# ---------------------------------------------------------------- captions + upload text
def text(R):
    R.head("TEXT (Instagram captions, upload.json)")
    any_ = False
    for job in ("reel", "short"):
        p = next((os.path.join(ctx.SCRIPT, n) for n in (f"caption_{job}.clean.txt", f"caption_{job}.txt")
                  if os.path.exists(os.path.join(ctx.SCRIPT, n))), None)
        if not p:
            continue
        any_ = True
        out = _run("caption.py", p)
        for st, name, msg in re.findall(r"^\s*(PASS|WARN|FAIL)\s+([A-Z][A-Z ]+?)\s{2,}(.+)$", out, re.M):
            if st != "PASS" or name.strip() in ("FIRST LINE", "ONE ASK", "HASHTAGS"):
                R.line(st, f"{job} {name.strip().lower()}"[:16], msg.strip())
        body = "\n".join(l for l in open(p).read().splitlines() if not l.strip().startswith("#"))
        tmp = p + ".nohash.tmp"
        open(tmp, "w").write(body)
        m = re.search(r"HUMAN SCORE.*?([\d.]+)\s+(PASS|REVIEW|FLAGGED)", _run("detect.py", tmp))
        os.remove(tmp)
        if m:
            sc, lab = float(m.group(1)), m.group(2)
            R.line({"PASS": "PASS", "REVIEW": "WARN", "FLAGGED": "FAIL"}[lab], f"{job} human score",
                   f"{sc:.0f} {lab} (caption without hashtags; FLAGGED never ships)")
    up = os.path.join(ctx.RUN, "publish", "upload.json")
    if os.path.exists(up):
        any_ = True
        u = json.load(open(up))
        t = u["main"]["title"]
        R.ok(len(t) <= 60, "main title", f"{len(t)} chars: {t!r} (max 60)", "WARN")
        stamps = re.findall(r"^(\d{1,2}:\d{2})\s", u["main"]["description"], re.M)
        R.ok(len(stamps) >= 3 and stamps[0] in ("0:00", "00:00"), "chapters", f"{len(stamps)} timestamps, first {stamps[0] if stamps else '-'} "
             "(YouTube needs 0:00 first and at least 3)")
        for i, s in enumerate(u.get("shorts", [])):
            R.ok("{MAIN_URL}" in s["description"], f"short {i + 1} link", "description links the main video ({MAIN_URL})", "WARN")
            words = re.sub(r"\s*#\w+", "", s["title"]).strip()
            tags = re.findall(r"#\w+", s["title"])
            R.ok(len(words) <= 60 and len(s["title"]) <= 100, f"short {i + 1} title",
                 f"{len(words)} chars before hashtags (max 60), {len(s['title'])} in all (max 100)", "WARN")
            # Krishna, 14 Dec 2026: hashtags in the Shorts title did ~5% better than the channel's normal
            R.ok(len(tags) >= 2 and "#shorts" in [t.lower() for t in tags], f"short {i + 1} hashtags",
                 f"{' '.join(tags) or 'none'} (want #shorts plus 1-2 topic tags, e.g. #whatif #india)", "WARN")
    pk = os.path.join(ctx.RUN, "publish", "package.json")
    if os.path.exists(pk):
        any_ = True
        _package(R, json.load(open(pk)))
    if not any_:
        R.line("INFO", "text", "no captions, upload.json or package.json yet")


def _package(R, P):
    """publish/package.json, the vidIQ upload package (Krishna, 13 Dec 2026). Schema in the full-pipeline skill."""
    limit = json.load(open(os.path.join(ctx.REPO, "settings.json"))).get("instagram_hashtags", 3)
    for job, y in P.get("youtube", {}).items():
        t, d, tags = y.get("title", ""), y.get("description", ""), y.get("tags", [])
        R.line("FAIL" if not t or len(t) > 100 else "WARN" if len(t) > 60 else "PASS", f"yt {job} title",
               f"{len(t)} chars: {t[:60]!r} (max 100; over 60 the end is hidden in search)")
        R.ok(all(isinstance(x, str) and x.strip() for x in tags), f"yt {job} tags", "a list of strings")
        n, chars = len(tags), sum(len(x) + (2 if " " in x else 0) for x in tags) + max(0, len(tags) - 1)
        R.ok(15 <= n <= 30 and chars <= 500, f"yt {job} tags", f"{n} tags, {chars} chars (min 15, max 30 and 500 chars)")
        R.ok(len(d) >= (400 if job == "main" else 80), f"yt {job} desc", f"{len(d)} chars")
        if job == "main":
            st = re.findall(r"^(\d{1,2}:\d{2})\s", d, re.M)
            R.ok(len(st) >= 3 and st[0] in ("0:00", "00:00"), "yt chapters", f"{len(st)} timestamps (0:00 first, at least 3)")
        else:
            R.ok("{MAIN_URL}" in d, f"yt {job} link", "description links the main video ({MAIN_URL})", "WARN")
    for job, g in P.get("instagram", {}).items():
        cap, hs, tags = g.get("caption", ""), g.get("hashtags", []), g.get("tags")
        first = cap.splitlines()[0] if cap else ""
        R.ok(0 < len(first) <= 125, f"ig {job} line 1", f"{len(first)} chars (max 125, shown before 'more')", "WARN")
        R.ok(len(hs) <= limit and all(h.startswith("#") for h in hs), f"ig {job} hashtags", f"{len(hs)} (max {limit}, settings)")
        R.ok(isinstance(tags, list) and len(tags) >= 5 and all(isinstance(x, str) for x in tags), f"ig {job} tags",
             f'{json.dumps(tags)[:70] if tags else "missing"} (a ["tag1", "tag2"] list of strings, 5+)')
        R.ok("subscribe" not in cap.lower(), f"ig {job} cta", "points to the full video, no subscribe ask")


PARTS = {"script": script, "audio": audio, "shots": shots, "video": video, "text": text}


def run(which="all"):
    R = Report()
    print(f"CHECK {os.path.basename(ctx.RUN)}")
    for name, fn in PARTS.items():
        if which in ("all", name):
            try:
                fn(R)
            except Exception as e:                       # a broken part is a FAIL, the rest still runs
                R.line("FAIL", name, f"check crashed: {type(e).__name__}: {e}")
    print(f"\n{'FAIL' if R.fails else 'PASS'}: {R.fails} fail, {R.warns} warn")
    return R.fails == 0
