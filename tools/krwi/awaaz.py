"""AI Awaaz voiceover: plan the chunks, keep the character budget, check the takes, fix pacing, build the final wavs.

    wi.py <slug> voice plan [main|short|reel|all] [--balance N]   pre-flight (free): lint + chunks + cost -> voice/awaaz_plan.json
    wi.py <slug> voice fetch JOB IDX URL [--chars N]              download chunk IDX -> audio/chunks/JOB_IDX.mp3 (+ ledger);
                                                                  IDX.S = a regenerated sentence, spliced in at once
    wi.py <slug> voice qa [JOB ...]                               measure every sentence: speed, gaps, flat delivery, wrong words
    wi.py <slug> voice patch JOB IDX[.S] FILE                     swap in a regenerated chunk (IDX) or one sentence (IDX.S)
    wi.py <slug> voice build [JOB ...]                            auto-fix pacing + exact pauses -> audio/final/JOB.wav, report.json
    wi.py <slug> voice budget [BALANCE]                           characters spent on this run, and what is left
    wi.py voice measure FILE [FILE ...]                           speed / pitch range of any audio (calibration, no script needed)

Script marks (voice-*.txt, see the studio skill):
    (breath)               short pause the voice makes itself: sent as <break time="0.35s"/>
    (beat)                 1 s of silence, placed exactly afterwards (free)
    (pause 1.5 music)      planned silence of 1.5 s; kind = music | transition | reveal | weight (BGM swells on music/transition)
    [curious] ...          an AI Awaaz v2 emotion tag at the start of a line, max 2 per beat (never charged)
    {mood}                 music mood switch, never sent to the voice
Long pauses are never asked of the voice: it is asked for a short break there, and the exact length is set in post.
"""
import json
import os
import re
import subprocess
import sys
import time

import numpy as np
import soundfile as sf

from . import ctx

SR = 48000
JOBS = {"main": "full", "short": "short", "reel": "reel"}
EMOTIONS = {"curious", "serious", "calm", "warm", "excited", "happy", "sad", "surprised", "thoughtful", "dramatic",
            "mysterious", "whispering", "whispers", "softly", "sigh", "laughing", "confident", "concerned", "amazed"}
SLANG = {"chai", "bas", "yaar", "arre", "dosto", "bhai", "guys", "accha", "theek", "jugaad", "desi", "bro"}
PAUSE_KINDS = {"music", "transition", "reveal", "weight"}
CHUNK_MAX = 1200          # characters per generation: a bad take costs one chunk, not the script
GEN_MAX = 5000            # AI Awaaz hard limit per audio
RESERVE = 0.15            # budget kept for redos


_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _num_words(n):
    """Integer -> spoken words (to the millions), the way the voice scripts spell numbers."""
    if n < 20:
        return [_ONES[n]]
    if n < 100:
        return [_TENS[n // 10]] + ([_ONES[n % 10]] if n % 10 else [])
    if n < 1000:
        return [_ONES[n // 100], "hundred"] + (_num_words(n % 100) if n % 100 else [])
    if 2000 <= n < 2100 and n % 100:                       # years: 2025 -> twenty twenty-five
        return ["twenty"] + _num_words(n % 100)
    if n < 1_000_000:
        return _num_words(n // 1000) + ["thousand"] + (_num_words(n % 1000) if n % 1000 else [])
    return _num_words(n // 1_000_000) + ["million"] + (_num_words(n % 1_000_000) if n % 1_000_000 else [])


def _heard_set(words):
    """What the speech-to-text heard, normalised so spelling differences are not counted as missing words:
    digits ('40%', '2025', '10km') -> spoken words, British/US spellings, split compounds ('lunch time')
    and letters ('HR' for 'H R')."""
    from .script import norm
    toks = []
    for _, w in words:
        m = re.fullmatch(r"(\d+)(%|km)?", re.sub(r"[^0-9a-z%]", "", w.lower()))
        if m:
            toks += _num_words(int(m.group(1))) + ({"%": ["percent"], "km": ["kilometre"]}.get(m.group(2), []))
        else:
            toks.append(norm(w))
    heard = set(toks)
    heard |= {a + b for a, b in zip(toks, toks[1:])}
    heard |= {t.replace("or", "our") for t in toks} | {c for t in toks if len(t) <= 3 for c in t}
    return heard


def _is_heard(w, heard):
    """A script word counts as heard if it, or every hyphen part of it, was heard."""
    from .script import norm
    n = norm(w)
    if not n or n in heard:
        return True
    parts = [norm(x) for x in re.split(r"[-\u2013]", w) if norm(x)]
    return len(parts) > 1 and all(x in heard for x in parts)



def settings():
    s = json.load(open(os.path.join(ctx.REPO, "settings.json"))).get("awaaz", {})
    return {"voice_id": s.get("voice_id", "AIA-RZNJ-7A6J-7CSH"), "model": s.get("model", "v2"),
            "language": s.get("language", "en-IN"), "speed": s.get("speed", {"main": 1.0, "short": 1.0, "reel": 1.0}),
            "wpm": s.get("wpm", {"main": [120, 165, 185], "short": [130, 175, 198], "reel": [125, 170, 192]}),
            "gap": s.get("gap", {"main": [0.38, 0.6], "short": [0.22, 0.35], "reel": [0.28, 0.45]}),
            "beat_gap": s.get("beat_gap", {"main": 0.9, "short": 0.35, "reel": 0.45}),
            "hard_cut": s.get("hard_cut", 2.4)}


# ------------------------------------------------------------------ script -> sentences -> chunks
PAUSE_RE = re.compile(r"\((?:beat|pause\s+([\d.]+)(?:\s+(\w+))?)\)")


def sentences(job):
    """The voice script of a job as a flat list of sentences with their beat, marks and spoken words."""
    from .script import read
    headers, beats = read(JOBS[job])
    out = []
    for bi, b in enumerate(beats):
        text = " ".join(l.strip() for l in b["lines"] if l.strip())
        text = re.sub(r"\{\w+\}", "", text)
        # split after . ? ! … and around pause marks, keeping the marks
        parts = re.split(r"(?<=[.?!])\s+|(?<=\.\.\.)\s+(?=[A-Z\[(])|\s*(\((?:beat|pause[^)]*)\))\s*", text)
        cur_pause = None
        for p in [x for x in parts if x and x.strip()]:
            p = p.strip()
            m = PAUSE_RE.fullmatch(p)
            if m:
                dur = 1.0 if p == "(beat)" else float(m.group(1))
                kind = (m.group(2) or "weight").lower() if p != "(beat)" else "weight"
                if out and out[-1]["beat"] == bi:
                    out[-1]["pause_after"] = (dur, kind)
                continue
            tags = re.findall(r"\[(\w+)\]", p)
            spoken = re.sub(r"\[\w+\]|\(breath\)", " ", p)
            words = [w for w in spoken.split() if re.search(r"\w", w)]
            if not words:
                continue
            out.append({"beat": bi, "beat_name": b["name"], "text": p, "tags": tags, "words": words,
                        "pause_after": None})
    return headers, beats, out


def tts_text(s):
    """What AI Awaaz gets for one sentence: emotion tags kept, (breath) -> short break, marks removed."""
    t = s["text"].replace("(breath)", '<break time="0.35s"/>')
    if s["pause_after"]:
        t += ' <break time="%.1fs"/>' % min(1.0, s["pause_after"][0])
    return t


def charged(t):
    return len(re.sub(r"<[^>]+>|\[\w+\]", "", t).strip())


def chunks(job):
    headers, beats, sents = sentences(job)
    out, cur = [], None
    for i, s in enumerate(sents):
        t = tts_text(s)
        if cur is None or cur["beat"] != s["beat"] or charged(cur["text"] + " " + t) > CHUNK_MAX:
            cur = {"idx": len(out) + 1, "beat": s["beat"], "beat_name": s["beat_name"], "sents": [], "text": ""}
            out.append(cur)
        cur["sents"].append(i)
        cur["text"] = (cur["text"] + " " + t).strip()
    for c in out:
        c["chars"] = charged(c["text"])
    return headers, beats, sents, out


def lint(job, headers, beats, sents, chs):
    """Pre-flight: everything that would waste characters if it went to the voice unchecked."""
    probs = []
    for s in sents:
        spoken = " ".join(s["words"])
        if re.search(r"\d", spoken):
            probs.append(("FAIL", f"digits: {spoken[:60]!r} (spell numbers as spoken)"))
        if len(s["words"]) > 24:
            probs.append(("WARN", f"long sentence ({len(s['words'])} words): {spoken[:60]!r}"))
        for t in s["tags"]:
            if t.lower() not in EMOTIONS:
                probs.append(("WARN", f"unknown emotion tag [{t}] (allowed: {', '.join(sorted(EMOTIONS))})"))
        bad = [w for w in re.findall(r"[a-z']+", spoken.lower()) if w in SLANG]
        if bad:
            probs.append(("FAIL", f"slang/filler {sorted(set(bad))}: {spoken[:60]!r}"))
    per_beat = {}
    for s in sents:
        per_beat[s["beat"]] = per_beat.get(s["beat"], 0) + len(s["tags"])
    for b, n in per_beat.items():
        if n > 2:
            probs.append(("WARN", f"beat {b + 1} has {n} emotion tags (max 2: tags on every line sound jumpy)"))
    for c in chs:
        if c["chars"] > GEN_MAX:
            probs.append(("FAIL", f"chunk {c['idx']} is {c['chars']} chars (AI Awaaz max {GEN_MAX})"))
    if job == "main":
        txt = " ".join(" ".join(s["words"]) for s in sents).lower()
        if "subscribe" not in txt:
            probs.append(("WARN", "no like/subscribe line in the main video (one mid-video, one at the end)"))
    elif "subscribe" in " ".join(" ".join(s["words"]) for s in sents).lower():
        probs.append(("FAIL", f"{job} asks to subscribe: verticals point to the full video instead"))
    return probs


def plan(jobs, balance=None):
    cfg = settings()
    os.makedirs(os.path.join(ctx.RUN, "voice"), exist_ok=True)
    out, total, fails = {}, 0, 0
    for job in jobs:
        if not os.path.exists(os.path.join(ctx.SCRIPT, f"voice-{JOBS[job]}.txt")):
            continue
        headers, beats, sents, chs = chunks(job)
        probs = lint(job, headers, beats, sents, chs)
        chars = sum(c["chars"] for c in chs)
        total += chars
        words = sum(len(s["words"]) for s in sents)
        print(f"\n{job}: {len(chs)} chunks, {chars} chars, {words} words, ~{words / cfg['wpm'][job][1] * 60:.0f} s "
              f"speech at speed {cfg['speed'][job]}")
        for c in chs:
            print(f"  {c['idx']:2d}  {c['chars']:5d} ch  {c['beat_name'][:40]}")
        for st, msg in probs:
            print(f"  {st:4s}  {msg}")
            fails += st == "FAIL"
        slug = os.path.basename(ctx.RUN)
        out[job] = {"speed": cfg["speed"][job], "chunks": [
            {"idx": c["idx"], "title": f"{slug} {job} {c['idx']:02d} {c['beat_name'][:30]}", "chars": c["chars"],
             "text": c["text"], "sents": c["sents"]} for c in chs]}
    plan_d = {"voice_id": cfg["voice_id"], "model": cfg["model"], "language": cfg["language"], "jobs": out,
              "chars": total, "with_reserve": int(total * (1 + RESERVE))}
    json.dump(plan_d, open(os.path.join(ctx.RUN, "voice", "awaaz_plan.json"), "w"), indent=1)
    print(f"\ntotal {total} chars, {plan_d['with_reserve']} with the {RESERVE:.0%} redo reserve")
    if balance is not None:
        ok = plan_d["with_reserve"] <= balance
        print(f"{'PASS' if ok else 'FAIL'}  budget: {balance} chars left on AI Awaaz -> {balance - total} after this run")
        fails += not ok
    print("plan OK: generate the chunks" if not fails else f"{fails} FAIL: fix the script before spending characters")
    return not fails


# ------------------------------------------------------------------ ledger
def _ledger_path():
    return os.path.join(ctx.RUN, "voice", "ledger.json")


def ledger_add(job, idx, chars, kind):
    p = _ledger_path()
    L = json.load(open(p)) if os.path.exists(p) else []
    L.append({"at": time.strftime("%Y-%m-%d %H:%M"), "job": job, "chunk": idx, "chars": chars, "kind": kind})
    json.dump(L, open(p, "w"), indent=1)


def budget(balance=None):
    p = _ledger_path()
    L = json.load(open(p)) if os.path.exists(p) else []
    spent = sum(x["chars"] for x in L)
    redo = sum(x["chars"] for x in L if x["kind"] != "first")
    print(f"this run: {spent} chars spent ({redo} on redos, {redo / max(1, spent):.0%})")
    if balance is not None:
        print(f"AI Awaaz balance {balance} -> about {balance // 7000} more videos at ~7,000 chars each")


# ------------------------------------------------------------------ audio io
def _chunk_path(job, idx):
    return os.path.join(ctx.RUN, "audio", "chunks", f"{job}_{int(idx):02d}.mp3")


def load(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def fetch(job, ref, url, chars=None):
    """ref "4": chunk 4 (a second fetch of the same chunk is a redo; the old take is kept).
    ref "4.2": a regenerated sentence 2 of chunk 4, spliced in at once."""
    os.makedirs(os.path.join(ctx.RUN, "audio", "chunks"), exist_ok=True)
    if "." in ref:
        tmp = os.path.join(ctx.RUN, "audio", "chunks", f"redo_{job}_{ref.replace('.', '_')}.mp3")
        subprocess.run(["curl", "-sS", "-f", "-m", "120", "-o", tmp, url], check=True)
        ledger_add(job, ref, int(chars or 0), "redo")
        patch(job, ref, tmp)
        return
    p = _chunk_path(job, ref)
    redo = os.path.exists(p)
    if redo:
        os.replace(p, p.replace(".mp3", f"_old{int(time.time())}.mp3"))
    subprocess.run(["curl", "-sS", "-f", "-m", "120", "-o", p, url], check=True)
    if chars is None:
        pl = json.load(open(os.path.join(ctx.RUN, "voice", "awaaz_plan.json")))
        chars = next(c["chars"] for c in pl["jobs"][job]["chunks"] if c["idx"] == int(ref))
    ledger_add(job, int(ref), int(chars), "redo" if redo else "first")
    print(f"saved {os.path.relpath(p, ctx.RUN)} ({len(load(p)) / SR:.1f} s, {chars} chars{', redo' if redo else ''})")


# ------------------------------------------------------------------ measuring
def envelope(x, hop=480):
    n = len(x) // hop
    e = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, 1) + 1e-12)
    return 20 * np.log10(e)


def speech_bounds(x, a, b, floor_db, last_word=None):
    """Where speech really starts and stops inside [a, b) seconds. A breath or room noise in the gap after a sentence
    is ~25 dB below the voice, so "quiet" is relative to the sentence's own loudness, and the end is the start of the
    first quiet run of 0.2 s after the last word begins (`last_word`), not the last frame above the noise floor."""
    e = envelope(x)
    i, j = int(a * 100), min(len(e), int(b * 100))
    if j <= i:
        return a, a
    seg = e[i:j]
    thr = max(floor_db, float(seg.max()) - 26)
    on = np.where(seg > thr)[0]
    if not len(on):
        return a, a
    start = i + on[0]
    k = int(last_word * 100) - i if last_word is not None else on[0]
    k = max(k, on[0])
    end = i + on[-1] + 1
    run = 0
    for n in range(k, len(seg)):
        run = run + 1 if seg[n] <= thr else 0
        if run >= 20:
            end = i + n - 19; break
    return start / 100, end / 100


def pitch_stats(x, a, b):
    """Pitch range (semitones, p90 - p10) and loudness movement (dB std) of the voiced frames in [a, b)."""
    import parselmouth
    seg = x[int(a * SR):int(b * SR)]
    if len(seg) < SR * 0.4:
        return None, None
    snd = parselmouth.Sound(seg.astype(np.float64), SR)
    f0 = snd.to_pitch(time_step=0.01, pitch_floor=70, pitch_ceiling=350).selected_array["frequency"]
    f0 = f0[f0 > 0]
    if len(f0) < 15:
        return None, None
    st = 12 * np.log2(f0 / 100.0)
    e = envelope(seg)
    e = e[e > e.max() - 30]
    return float(np.percentile(st, 90) - np.percentile(st, 10)), float(np.std(e))


def noise_floor(x):
    e = envelope(x)
    return max(float(np.percentile(e, 10)) + 8, float(e.max()) - 42)


def measure(paths):
    """Calibration and spot checks without a script: words per minute while talking, pauses, pitch range."""
    from .asr import transcribe
    for p in paths:
        x = load(p) if not p.endswith(".wav") else sf.read(p, dtype="float32")[0]
        if x.ndim > 1:
            x = x.mean(1)
        tmp = "/tmp/_measure.wav"
        sf.write(tmp, x, SR)
        words, total = transcribe(tmp)
        fl = noise_floor(x)
        e = envelope(x)
        talk = float(np.sum(e > fl)) / 100
        st, ld = pitch_stats(x, 0, total)
        gaps = [words[i + 1][0] - words[i][0] for i in range(len(words) - 1)]
        long_gaps = sum(1 for g in gaps if g > 0.7)
        print(f"{os.path.basename(p)}: {total:.1f} s, {len(words)} words, {len(words) / total * 60:.0f} wpm overall, "
              f"{len(words) / max(1, talk) * 60:.0f} wpm while talking, {long_gaps} pauses > 0.7 s, "
              f"pitch range {st:.1f} st, loudness movement {ld:.1f} dB")


def qa(jobs):
    """Per sentence: speed, gap after it, pitch range, loudness movement, word match. Writes audio/qa_JOB.json."""
    from .asr import transcribe, _match
    from .script import norm
    cfg = settings()
    for job in jobs:
        try:
            headers, beats, sents, chs = chunks(job)
        except FileNotFoundError:
            continue
        lo, target, hi = cfg["wpm"][job]
        gmin, gq = cfg["gap"][job]
        rows = []
        for c in chs:
            p = _chunk_path(job, c["idx"])
            if not os.path.exists(p):
                print(f"  {job} chunk {c['idx']}: not fetched yet"); continue
            x = load(p)
            tmp = f"/tmp/_qa_{job}_{c['idx']}.wav"
            sf.write(tmp, x, SR)
            words, total = transcribe(tmp)
            fl = noise_floor(x)
            sw = [(si, w) for si in c["sents"] for w in sents[si]["words"]]
            times, _ = _match([norm(w) for _, w in sw], words, 0.35)
            heard = _heard_set(words)
            for k, si in enumerate(c["sents"]):
                idx = [n for n, (s, _) in enumerate(sw) if s == si]
                t0 = times[idx[0]]
                nxt = times[idx[-1] + 1] if idx[-1] + 1 < len(times) else total
                a, b = speech_bounds(x, max(0, t0 - 0.15), nxt, fl, times[idx[-1]])
                n = len(idx)
                dur = max(0.05, b - a)
                wpm = n / dur * 60
                gap = (nxt - b) if idx[-1] + 1 < len(times) else None
                rng, mov = pitch_stats(x, a, b)
                missing = [w for _, w in (sw[i] for i in idx) if not _is_heard(w, heard)]
                rows.append({"chunk": c["idx"], "sent": k, "si": si, "beat": c["beat_name"], "text": " ".join(sents[si]["words"]),
                             "a": round(a, 3), "b": round(b, 3), "next": round(nxt, 3), "words": n, "wpm": round(wpm),
                             "gap": None if gap is None else round(gap, 2), "pitch_range": rng and round(rng, 1),
                             "loud_move": mov and round(mov, 1), "missing": missing,
                             "ends": sents[si]["text"].rstrip()[-3:], "pause_after": sents[si]["pause_after"]})
        ranges = [r["pitch_range"] for r in rows if r["pitch_range"]]
        med = float(np.median(ranges)) if ranges else 0
        flags = 0
        for r in rows:
            f = []
            if r["words"] >= 5 and r["wpm"] > hi and not r["pause_after"]:
                f.append(f"fast line {r['wpm']} wpm: more room after it")      # info; the build lengthens the gap
            want = gq if r["ends"].endswith(("?", "...")) else gmin
            if r["words"] >= 5 and r["wpm"] > hi:
                want += 0.15                                   # a fast line needs a longer breath after it
            if r["gap"] is not None and r["gap"] < want and not r["pause_after"]:
                f.append(f"no breathing room ({r['gap']:.2f} s gap, want {want})")
            if r["pitch_range"] and r["words"] >= 5 and (r["pitch_range"] < 0.6 * med or r["pitch_range"] < 2.5):
                f.append(f"flat ({r['pitch_range']} st vs your {med:.1f} st median): add one emotion tag or end on the key word")
            if len(r["missing"]) >= 2 or (r["missing"] and r["words"] <= 4):
                f.append(f"words not heard: {', '.join(r['missing'][:4])}: add_pronunciation or respell")
            r["flags"] = f
            flags += bool(f)
        json.dump({"job": job, "median_pitch_range": med, "rows": rows},
                  open(os.path.join(ctx.RUN, "audio", f"qa_{job}.json"), "w"), indent=1)
        print(f"\n{job}: {len(rows)} sentences, {flags} flagged (median pitch range {med:.1f} st, "
              f"target {target} wpm)")
        for r in rows:
            if r["flags"]:
                fix = "auto-fix" if all(x.startswith(("fast line", "no breathing")) for x in r["flags"]) else "REGENERATE"
                print(f"  {r['chunk']:2d}.{r['sent']}  {fix:10s} {'; '.join(r['flags'])}  | {r['text'][:60]}")
    return True


# ------------------------------------------------------------------ fixing + building
def _quiet_cut(x, a, b):
    """The quietest 10 ms point between a and b seconds (where silence can be added or removed cleanly)."""
    e = envelope(x)
    i, j = int(a * 100), max(int(a * 100) + 1, min(len(e), int(b * 100)))
    return (i + int(np.argmin(e[i:j]))) / 100


def _silence(d):
    return np.zeros(int(round(max(0.0, d) * SR)), np.float32)


def _fade(x, n=int(0.012 * SR)):
    x = x.copy()
    if len(x) > 2 * n:
        x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x


def _room_tone(x, n):
    """n samples of the take's own background (its quietest 300 ms, looped with crossfades), so added time sounds
    like the same room instead of dead digital silence."""
    if n <= 0:
        return np.zeros(0, np.float32)
    e = envelope(x)
    w = 30
    k = int(np.argmin(np.convolve(e, np.ones(w) / w, "valid"))) if len(e) > w else 0
    tone = x[k * 480:(k + w) * 480].copy()
    if len(tone) < 960:
        return np.zeros(n, np.float32)
    f = 240
    out = tone.copy()
    while len(out) < n:
        nxt = tone.copy()
        out[-f:] = out[-f:] * np.linspace(1, 0, f) + nxt[:f] * np.linspace(0, 1, f)
        out = np.concatenate([out, nxt[f:]])
    return out[:n].astype(np.float32)


def _xfade_join(a, b, f=int(0.02 * SR)):
    if len(a) < f or len(b) < f:
        return np.concatenate([a, b])
    mid = a[-f:] * np.linspace(1, 0, f) + b[:f] * np.linspace(0, 1, f)
    return np.concatenate([a[:-f], mid, b[f:]])


def build_chunk(job, c, rows, cfg):
    """One chunk, edited as ONE continuous take (Krishna, 13 Dec 2026: cutting sentences apart and gluing them with
    fixed digital silence sounded mechanical). Breaths, word tails and the room stay; only gaps that are too short or
    planned get room tone added at their quietest point, and an over-long accidental gap is shortened there. The
    voice's own speed is never changed (Krishna, 13 Dec 2026: slowing it, at generation or afterwards, sounds
    unnatural); breathing room comes only from pauses."""
    x = load(_chunk_path(job, c["idx"]))
    lo, target, hi = cfg["wpm"][job]
    gmin, gq = cfg["gap"][job]
    R = [r for r in rows if r["chunk"] == c["idx"]]
    fixes, pauses = [], []
    f = 1.0                                              # the voice's speed is never changed (Krishna, 13 Dec 2026)
    edits = []                                           # (cut point s, change s, planned pause or None)
    rnd = np.random.default_rng(c["idx"])
    for k, r in enumerate(R[:-1]):
        nx = R[k + 1]
        b, a2 = r["b"] * f, nx["a"] * f
        natural = a2 - b
        if r["pause_after"]:
            d, kind = r["pause_after"]
            want = d
        else:
            base = gq if r["ends"].endswith(("?", "...")) else gmin
            if r["words"] >= 5 and r["wpm"] > hi:
                base += 0.15                                   # a fast line gets a longer breath after it
            want = max(natural, base * rnd.uniform(0.95, 1.2))   # never a metronome: a little natural variation
            if natural > 1.1:
                want = 0.8 + rnd.uniform(0, 0.2)          # an accidental long hole
        delta = want - natural
        if abs(delta) < 0.04:
            if r["pause_after"]:
                pauses.append((b, d, kind))
            continue
        cut = _quiet_cut(x, b + 0.03, max(b + 0.04, a2 - 0.03))
        edits.append((cut, delta, (b, d, kind) if r["pause_after"] else None))
        if not r["pause_after"] and natural < want:
            fixes.append(f"{c['idx']}.{r['sent']} gap {natural:.2f} -> {want:.2f} s")
    out, pos, shift = [], 0, 0.0
    for cut, delta, pl in edits:
        i = int(cut * SR)
        if delta > 0:
            out.append(x[pos:i]); out.append(_room_tone(x, int(delta * SR))); pos = i
        else:
            j = min(len(x), i + int(-delta * SR))
            out.append(x[pos:i]); pos = j
        if pl:
            pauses.append((pl[0] + shift, pl[1], pl[2]))
        shift += delta
    out.append(x[pos:])
    y = out[0]
    for seg in out[1:]:
        y = _xfade_join(y, seg)
    head = max(0.0, (R[0]["a"] * f - 0.12)) if R else 0.0
    y = y[int(head * SR):]
    tail_end = (R[-1]["b"] * f + shift - head + 0.35) if R else len(y) / SR
    y = y[:int(tail_end * SR)]
    n = int(0.03 * SR)
    y[-n:] *= np.linspace(1, 0, n)
    return y.astype(np.float32), [{"at": p0 - head, "dur": d, "kind": k} for p0, d, k in pauses], fixes


def build(jobs):
    from .script import Beats
    cfg = settings()
    rep = {}
    rp = os.path.join(ctx.RUN, "audio", "report.json")
    if os.path.exists(rp):
        rep = json.load(open(rp))
    for job in jobs:
        qp = os.path.join(ctx.RUN, "audio", f"qa_{job}.json")
        if not os.path.exists(qp):
            print(f"{job}: run `voice qa {job}` first"); continue
        Q = json.load(open(qp))
        headers, beats, sents, chs = chunks(job)
        hard = None
        if job == "main":
            bt = Beats("full"); hard = bt.keys.index(bt.hard_cut) if bt.hard_cut else None
        parts, pauses, fixes, t = [_silence(0.25)], [], [], 0.25      # 0.25 s lead-in (faded room tone below)
        for n, c in enumerate(chs):
            if n:
                new_beat = c["beat"] != chs[n - 1]["beat"]
                g = cfg["hard_cut"] if (new_beat and c["beat"] == hard) else cfg["beat_gap"][job] if new_beat else cfg["gap"][job][0]
                kind = "hard_cut" if (new_beat and c["beat"] == hard) else "transition" if new_beat else "weight"
                last = sents[chs[n - 1]["sents"][-1]]["pause_after"]
                if last:
                    g, kind = max(g, last[0]), last[1]
                pauses.append({"at": t, "dur": g, "kind": kind})
                gap_at = len(parts)
                parts.append(None); t += g                # filled with the next chunk's room tone below
            y, ps, fx = build_chunk(job, c, Q["rows"], cfg)
            if n:
                parts[gap_at] = _room_tone(y, int(g * SR))
            pauses += [dict(p, at=p["at"] + t) for p in ps]
            fixes += fx
            parts.append(y); t += len(y) / SR
        parts.append(_room_tone(parts[-1], int(0.6 * SR)) * np.linspace(1, 0, int(0.6 * SR)).astype(np.float32))
        parts[0] = _room_tone(parts[1], int(0.25 * SR)) * np.linspace(0, 1, int(0.25 * SR)).astype(np.float32)
        y = parts[0]
        for seg in parts[1:]:
            y = _xfade_join(y, seg)
        y *= 10 ** (-1.5 / 20) / max(1e-6, float(np.abs(y).max()))
        os.makedirs(ctx.FINAL, exist_ok=True)
        sf.write(os.path.join(ctx.FINAL, f"{job}.wav"), y, SR)
        json.dump([dict(p, at=round(p["at"], 3), dur=round(p["dur"], 3)) for p in pauses],
                  open(os.path.join(ctx.RUN, "audio", f"pauses_{job}.json"), "w"), indent=1)
        rows = Q["rows"]
        heard = sum(r["words"] - len(r["missing"]) for r in rows)
        total_w = sum(r["words"] for r in rows)
        left = [r for r in rows if any(not f.startswith(("fast line", "no breathing")) for f in r.get("flags", []))]
        rep[job] = {"overall": round(100 * heard / max(1, total_w), 1), "engine": "aiawaaz",
                    "beats": [{"n": r["chunk"], "start": 0.0, "name": r["beat"],
                               "issues": [{"heard": "", "text": r["text"], "why": "; ".join(r["flags"])}]} for r in left]}
        json.dump(rep, open(rp, "w"), indent=1)
        print(f"{job}: {len(y) / SR:.1f} s -> audio/final/{job}.wav, {len(pauses)} planned pauses, {len(fixes)} auto-fixes, "
              f"{len(left)} lines still need a regenerate")
        for f in fixes:
            print("   ", f)


def patch(job, ref, path):
    """Swap in a regenerated chunk ("4") or a regenerated sentence ("4.2") and keep the old take as *_old.mp3."""
    dst = _chunk_path(job, ref.split(".")[0])
    keep = dst.replace(".mp3", f"_old{int(time.time())}.mp3")
    os.replace(dst, keep)
    if "." not in ref:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ar", str(SR), "-ac", "1", dst], check=True)
        print(f"chunk {ref} replaced (old take kept as {os.path.basename(keep)}); run voice qa + build again"); return
    ci, sk = map(int, ref.split("."))
    Q = json.load(open(os.path.join(ctx.RUN, "audio", f"qa_{job}.json")))
    r = next(r for r in Q["rows"] if r["chunk"] == ci and r["sent"] == sk)
    x = load(keep)
    new = load(path)
    fl = noise_floor(new)
    a, b = speech_bounds(new, 0, len(new) / SR, fl)
    new = _fade(new[int(max(0, a - 0.04) * SR):int((b + 0.08) * SR)])
    cut_a = _quiet_cut(x, max(0, r["a"] - 0.25), r["a"] + 0.02)
    cut_b = _quiet_cut(x, r["b"] - 0.02, min(len(x) / SR, r["next"]))
    y = np.concatenate([_fade(x[:int(cut_a * SR)]), _silence(0.05), new, _silence(0.05), _fade(x[int(cut_b * SR):])])
    tmp = "/tmp/_patch.wav"
    sf.write(tmp, y, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-b:a", "192k", dst], check=True)
    print(f"sentence {ref} replaced inside chunk {ci}; run voice qa {job} + voice build {job} again")


def cli(args):
    if not args:
        print(__doc__); return
    cmd, rest = args[0], args[1:]
    bal = None
    if "--balance" in rest:
        i = rest.index("--balance"); bal = int(rest[i + 1]); rest = rest[:i] + rest[i + 2:]
    jobs = [j for j in rest if j in JOBS] or list(JOBS)
    if cmd == "plan":
        sys.exit(0 if plan(jobs, bal) else 1)
    elif cmd == "fetch":
        chars = None
        if "--chars" in rest:
            i = rest.index("--chars"); chars = int(rest[i + 1]); rest = rest[:i] + rest[i + 2:]
        fetch(rest[0], rest[1], rest[2], chars)
    elif cmd == "qa":
        qa(jobs)
    elif cmd == "build":
        build(jobs)
    elif cmd == "patch":
        patch(rest[0], rest[1], rest[2])
    elif cmd == "budget":
        budget(int(rest[0]) if rest else None)
    elif cmd == "measure":
        measure(rest)
    else:
        raise SystemExit(f"unknown voice command {cmd!r}\n{__doc__}")
