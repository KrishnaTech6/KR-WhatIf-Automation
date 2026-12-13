"""Voice processing + music/sfx/ambience levelling, ducking, -14 LUFS master."""
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, fftconvolve
from .sfx import SR

meter = pyln.Meter(SR)


def db(x): return 10 ** (x / 20)


def peq(x, f, gain_db, q=1.0):
    from scipy.signal import iirpeak
    b, a = iirpeak(f, q, fs=SR)
    from scipy.signal import lfilter
    return x + (db(gain_db) - 1) * lfilter(b, a, x)


def voice_chain(v):
    v = sosfilt(butter(2, 80, 'high', fs=SR, output='sos'), v)
    v = peq(v, 250, -2, 1.0); v = peq(v, 3200, 2.5, 1.2); v = peq(v, 120, 1.5, 1.0)
    # de-ess: compress 5.5-9 kHz band
    s = sosfilt(butter(2, [5500, 9000], 'band', fs=SR, output='sos'), v)
    env = np.convolve(np.abs(s), np.ones(480) / 480, 'same')
    g = np.minimum(1, 0.05 / np.maximum(env, 1e-6)) ** 0.5
    v = v - s + s * g
    # gentle compression
    env = np.convolve(np.abs(v), np.ones(960) / 960, 'same')
    thr = np.percentile(env, 90) * 0.7
    gain = np.where(env > thr, (thr / np.maximum(env, 1e-9)) ** 0.4, 1.0)
    v = v * gain
    return v * db(-16 - meter.integrated_loudness(v))


def reverb(x, sec=2.6, wet=0.2, predelay=0.022, seed=1):
    """Stereo hall for the music: decorrelated left/right tails that darken as they decay (high frequencies die
    first, like a real room), a short pre-delay so the dry note stays clear. Mono in -> (n, 2) out."""
    n = int(sec * SR); t = np.arange(n) / SR
    out = np.zeros((len(x), 2))
    pd = int(predelay * SR)
    for ch in range(2):
        ir = np.random.default_rng(seed + ch).standard_normal(n) * np.exp(-t * 6.9 / sec)
        early = sosfilt(butter(2, 9000, 'low', fs=SR, output='sos'), ir[:int(0.25 * SR)])
        late = sosfilt(butter(1, 2500, 'low', fs=SR, output='sos'), ir[int(0.25 * SR):])
        ir = np.concatenate([np.zeros(pd), early, late])
        ir /= np.sqrt(np.sum(ir ** 2))
        out[:, ch] = x * (1 - wet) + fftconvolve(x, ir)[:len(x)] * wet
    return out


def level_sections(m, sections, voice_env):
    """sections: [(t0, t1, target_lufs_or_None)]; per-section gain to target, smoothed."""
    g = np.ones(len(m))
    for a, b, tgt in sections:
        i, j = int(a * SR), min(len(m), int(b * SR))
        if j - i < SR // 2:
            continue
        seg = m[i:j]
        if tgt is None:
            g[i:j] = 0; continue
        try:
            L = meter.integrated_loudness(seg) if j - i > SR * 0.5 else -70
        except Exception:
            L = -70
        if L > -70:
            g[i:j] = db(tgt - L)
    k = int(0.6 * SR)
    g = np.convolve(g, np.ones(k) / k, 'same')
    return m * (g[:, None] if m.ndim > 1 else g)


def _talk_curve(v, hold=0.45, attack=0.06, release=0.35):
    """0..1 "voice is talking" curve at sample rate. Gaps shorter than ~2 x hold stay ducked, so the music doesn't
    pump up between sentences; it comes up only in real pauses, smoothly (fast attack, slow release)."""
    from scipy.ndimage import maximum_filter1d
    hop = SR // 100
    n = len(v) // hop
    e = np.sqrt(np.mean(v[:n * hop].reshape(n, hop) ** 2, 1) + 1e-12)
    on = (e > np.percentile(e, 60) * 0.3).astype(float)
    on = maximum_filter1d(on, int(2 * hold * 100) + 1)
    out, cur = np.empty(n), 0.0
    ka, kr = np.exp(-1 / (attack * 100)), np.exp(-1 / (release * 100))
    for i in range(n):
        k = ka if on[i] > cur else kr
        cur = k * cur + (1 - k) * on[i]
        out[i] = cur
    return np.interp(np.arange(len(v)) / hop, np.arange(n), out)


def duck(m, v, depth_db=6.0):
    on = _talk_curve(v)
    g = 1 - (1 - db(-depth_db)) * on
    band = sosfilt(butter(2, [900, 4000], 'band', fs=SR, output='sos'), m, axis=0)
    if m.ndim > 1:
        g, on = g[:, None], on[:, None]
    return m * g - band * on * 0.4                 # carve 0.9-4 kHz while he talks


SWELL_DB = {"music": 5.0, "transition": 3.5, "reveal": 2.0, "weight": 1.5}


def swell(m, pauses):
    """Lift the music inside the planned pauses (audio/pauses_JOB.json from the AI Awaaz build): it breathes where
    the script asked for room, eased in and out, and never under a spoken word."""
    g = np.ones(len(m))
    for p in pauses or []:
        d = SWELL_DB.get(p.get("kind"), 0.0)
        if not d or p["dur"] < 0.5:
            continue
        a, b = int((p["at"] + 0.08) * SR), int((p["at"] + p["dur"] - 0.12) * SR)
        if b - a < int(0.2 * SR) or a >= len(g):
            continue
        r = min(int(0.3 * SR), (b - a) // 2)
        seg = np.ones(b - a) * db(d)
        seg[:r] = 1 + (db(d) - 1) * np.sin(np.linspace(0, np.pi / 2, r)) ** 2
        seg[-r:] = 1 + (db(d) - 1) * np.cos(np.linspace(0, np.pi / 2, r)) ** 2
        g[a:min(b, len(g))] = np.maximum(g[a:min(b, len(g))], seg[:len(g) - a])
    return m * (g[:, None] if m.ndim > 1 else g)


def limiter(x, ceil_db=-1.2):
    c = db(ceil_db)
    env = np.maximum.accumulate(np.abs(x)[::-1])[::-1]  # placeholder not used
    peak = np.abs(x)
    k = int(0.005 * SR)
    pk = np.convolve(peak, np.ones(k), 'same') / k * 0 + peak
    g = np.minimum(1, c / np.maximum(pk, 1e-9))
    rel = int(0.08 * SR)
    g = np.minimum.accumulate(g) if False else g
    # smooth gain (fast attack, slow release)
    out = np.empty_like(g); cur = 1.0; a = np.exp(-1 / rel)
    for i in range(len(g)):
        cur = g[i] if g[i] < cur else a * cur + (1 - a) * g[i]
        out[i] = cur
    return x * out


def master(voice, mus, fx, amb, sections, total, fade=1.8, pauses=None):
    """Voice centred, music in stereo (hall reverb, section levels, planned-pause swells, ducking that holds through
    short gaps), SFX and ambience under it; -14 LUFS, true peak <= -1 dB. Returns ((n, 2) float32, stems)."""
    n = int(total * SR)
    def fit(x):
        y = np.zeros(n); y[:min(n, len(x))] = x[:n]; return y
    v, m, f, a = fit(voice), fit(mus), fit(fx), fit(amb)
    m = reverb(m, 2.6, 0.22)
    m = level_sections(m, sections, v)
    m = swell(m, pauses)
    m = duck(m, v, 6.0)
    f = f * db(-27 - meter.integrated_loudness(f + 1e-9)) if np.any(f) else f
    a = a * db(-32 - meter.integrated_loudness(a + 1e-9)) if np.any(a) else a
    mix = m + (v + f + a)[:, None]
    mix *= db(-14 - meter.integrated_loudness(mix))
    from scipy.ndimage import maximum_filter1d
    from scipy.signal import resample_poly
    c = db(-1.2)
    pk = maximum_filter1d(np.abs(mix).max(1), int(0.004 * SR))
    g = np.minimum(1, c / np.maximum(pk, 1e-9))
    g = np.minimum(np.convolve(g, np.ones(int(0.02 * SR)) / int(0.02 * SR), 'same'), g)
    mix = mix * g[:, None]
    mix = sosfilt(butter(4, 16000, 'low', fs=SR, output='sos'), mix, axis=0)
    for _ in range(3):                               # true-peak control (AAC adds ~1 dB of overs)
        tp = np.abs(resample_poly(mix, 4, 1, axis=0)).max(1)
        tpk = maximum_filter1d(tp[:len(mix) * 4].reshape(-1, 4).max(1), int(0.01 * SR))
        g2 = np.minimum(1, db(-2.2) / np.maximum(tpk, 1e-9))
        g2 = np.convolve(g2, np.ones(int(0.01 * SR)) / int(0.01 * SR), 'same')
        mix = mix * np.minimum(g2, 1)[:, None]
    c2 = db(-2.0)
    mix = np.where(np.abs(mix) > c2 * 0.7, np.sign(mix) * (c2 * 0.7 + c2 * 0.3 * np.tanh((np.abs(mix) - c2 * 0.7) / (c2 * 0.3))), mix)
    fl = int(fade * SR); mix[-fl:] *= np.linspace(1, 0, fl)[:, None]
    return mix.astype(np.float32), dict(v=v, m=m, f=f, a=a)


def load_pauses(job):
    """Planned pauses of a job, only when the voice file is the AI Awaaz build (an edited wav moves them)."""
    import json, os
    from . import ctx
    p = os.path.join(ctx.RUN, "audio", f"pauses_{job}.json")
    if not os.path.exists(p) or os.path.exists(os.path.join(ctx.FINAL, f"{job}_edit.wav")):
        return None
    return json.load(open(p))
