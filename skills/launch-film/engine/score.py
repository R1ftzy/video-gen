"""Sound for a film: an original piece written for its exact cuts and played on recorded CC0 instruments, plus every
effect on the frame that causes it. With "music": "song.mp3" the film is cut to that song instead.
Mixing chain after Sarthak-Sidhant/film-skills mix.py (MIT)."""
import hashlib, json, re, subprocess
from pathlib import Path
import numpy as np
from far import beside

SR = 48000
HERE = Path(__file__).resolve().parent
dB = lambda v: 10 ** (v / 20)
MAJ, MIN = (0, 2, 4, 5, 7, 9, 11), (0, 2, 3, 5, 7, 8, 10)
P_MAJ = [(0, 4, 5, 3), (5, 3, 0, 4), (0, 5, 3, 4), (3, 0, 5, 4), (0, 2, 3, 4)]
P_MIN = [(0, 5, 2, 6), (5, 6, 0, 6), (0, 3, 5, 6), (0, 2, 5, 6)]
MOODS = {   # tempo range, scale, plucked part, chords, long notes, drum feel
    "pulse": ((112, 120), MIN, "marimba", "ep", "strings", "house"),
    "bright": ((116, 124), MAJ, "kalimba", "ep", "strings", "clap"),
    "warm": ((98, 106), MAJ, "piano", "ep", "strings", "soft"),
    "drive": ((122, 128), MIN, "pizz", "piano", "strings", "house"),
    "calm": ((88, 96), MAJ, "vibes", "piano", "strings", "none"),
    "story": ((68, 76), MAJ, "piano", "piano", "strings", "none"),      # follows the feeling of each scene: feel.py
}
FOR = {"story": ("story", "story"), "studio": ("pulse", "bright"), "paper": ("warm", "bright"), "night": ("pulse", "drive"), "vivid": ("bright", "drive"), "mono": ("drive", "pulse"),
       "bloom": ("pulse", "bright"), "field": ("warm", "pulse"), "flat": ("bright", "drive"), "pastel": ("warm", "bright"), "swiss": ("drive", "pulse"), "terminal": ("pulse", "drive"), "zine": ("drive", "bright")}
# sixteenths of one bar
ARPS = ["x.x.xx.x.x.xx.x.", "x..x..x.x..x..x.", "x.xx.x.xx.xx.x.x", "x...x.x...x.x.x.", "xx.x.xx.x.xx.x.x"]
BASS = {0: "x...............", 1: "x.....x...x.....", 2: "x..x..x.x..x..x."}


stable_seed = lambda *a: int.from_bytes(hashlib.sha256(repr(a).encode()).digest()[:4], "big")


def tune(music, look, seed, bpm, d, voice=False):
    """Decide the beat before the film is laid out, because the cuts sit on it."""
    r = np.random.default_rng(seed + 11)
    if music in (None, False, "none"): return {"kind": "none", "beat": 60 / (bpm or 116)}
    if music != "auto" and music not in MOODS:
        f = beside(d, music)
        if not f: raise SystemExit(f'launch.py: no music "{music}". Use a file, "none", "auto" or one of: {", ".join(MOODS)}')
        beat, first = beats(load(f).mean(1)); beat = 60 / bpm if bpm else beat; return {"kind": "file", "file": str(f), "beat": beat, "start": first}
    mood = music if music in MOODS else "story" if look == "story" else (("warm", "calm") if voice and look == "paper" else ("pulse", "warm") if voice else FOR[look])[int(r.integers(2))]; lo, hi = MOODS[mood][0]
    return {"kind": "own", "mood": mood, "beat": 60 / (bpm or int(r.integers(lo, hi + 1))), "seed": int(seed)}


def load(f, a=None, n=None):
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *(["-ss", str(a)] if a else []), *(["-t", str(n)] if n else []), "-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    if q.returncode or not q.stdout: raise SystemExit(f"launch.py: cannot read the sound of {f}")
    return np.frombuffer(q.stdout, np.float32).reshape(-1, 2).astype(np.float64)


def beats(x):
    """(seconds per beat, time of the first beat): spectral flux, autocorrelation, then the best grid"""
    h, n = 512, 2048; x = x[: 90 * SR]; F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, n)[::h] * np.hanning(n), axis=1)); L = np.log1p(40 * F[:, :500])
    o = np.maximum(0, np.diff(L, axis=0)).sum(1); o = np.maximum(0, o - np.convolve(o, np.ones(43) / 43, "same")); fr = SR / h
    ac = np.correlate(o, o, "full")[len(o) - 1:]; lag = np.arange(int(fr * 60 / 175), int(fr * 60 / 68)); w = np.exp(-.5 * (np.log2(60 * fr / lag / 118) / .7) ** 2); c = lag[np.argmax(ac[lag] * w)]
    best = max(((o[np.clip((ph + np.arange(int((len(o) - 1 - ph) / p)) * p).astype(int), 0, len(o) - 1)].mean(), p, ph) for p in np.arange(c - 1.2, c + 1.2, .02) for ph in np.arange(0, p, max(1, p / 24))), key=lambda q: q[0])
    loud = np.abs(x).max() * .05; t0 = np.argmax(np.abs(x) > loud) / SR; p, ph = best[1] / fr, best[2] / fr; k = int(np.ceil((t0 - .03 - ph) / p)); return p, max(0, ph + max(0, k) * p + n / 2 / SR * 0)


# ---------- instruments ----------
_bank, _raw, _note = None, {}, {}
def bend(x, ratio):
    """play faster or slower, four-point interpolation"""
    j = np.arange(1, len(x) - 3, ratio); i = j.astype(int); f = (j - i)[:, None]; a, b, c, d = x[i - 1], x[i], x[i + 1], x[i + 2]
    return b + .5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a)))

def note(inst, midi=None, k=0):
    global _bank; _bank = _bank or json.loads((HERE / "notes/notes.json").read_text()); key = (inst, midi, k)
    if key not in _note:
        rs = _bank[inst]; r = rs[k % len(rs)] if midi is None else min(rs, key=lambda q: abs(q["midi"] - midi)); f = r["file"]
        if f not in _raw: _raw[f] = load(HERE / "notes" / f)
        _note[key] = _raw[f] if midi is None else bend(_raw[f], 2 ** ((midi - r["midi"]) / 12))
    return _note[key]

def kick():
    t = np.arange(int(.34 * SR)) / SR; f = 46 + 95 * np.exp(-t * 34); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) + .25 * np.exp(-t * 420) * np.sin(2 * np.pi * 1900 * t); x = np.tanh(1.7 * x); x[-960:] *= np.linspace(1, 0, 960); return np.stack([x, x], 1)

def sub(midi, secs):
    t = np.arange(int((secs + .06) * SR)) / SR; f = 440 * 2 ** ((midi - 69) / 12); x = np.sin(2 * np.pi * f * t) + .28 * np.sin(4 * np.pi * f * t) + .1 * np.sin(6 * np.pi * f * t); e = np.minimum(1, t / .008) * np.minimum(1, np.maximum(0, secs + .06 - t) / .06) * (.65 + .35 * np.exp(-t * 6)); x = np.tanh(1.2 * x * e) * .8; return np.stack([x, x], 1)

def lowpass(x, hz):
    """gentle one-pole pair, done in the frequency domain"""
    n = len(x); F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(n, 1 / SR); return np.fft.irfft(F / (1 + (f / hz) ** 2)[:, None], n, axis=0)

def hall(x, secs=1.9, seed=3):
    n = int(secs * SR); r = np.random.default_rng(seed).normal(size=(n, 2)); t = np.arange(n) / SR; ir = r * np.exp(-6.2 * t / secs)[:, None] * np.minimum(1, t / .012)[:, None]; m = len(x) + n; m = 1 << int(np.ceil(np.log2(m))); F = np.fft.rfft(ir, m, axis=0); f = np.fft.rfftfreq(m, 1 / SR); F *= ((f / 260) ** 2 / (1 + (f / 260) ** 2) / (1 + (f / 5200) ** 2))[:, None]
    y = np.fft.irfft(np.fft.rfft(x, m, axis=0) * F, m, axis=0)[: len(x)]; return y / np.sqrt((ir ** 2).sum(0).mean())


def synth(midi, secs, bright=9.0, decay=3.2, voices=3):
    """a bright plucked synth: harmonics that die sooner the higher they are, a few voices slightly out of tune"""
    key = ("synth", round(midi), round(secs, 2), bright, decay)
    if key not in _note:
        t = np.arange(int((secs + .25) * SR)) / SR; f0 = 440 * 2 ** ((midi - 69) / 12); x = np.zeros((len(t), 2)); rs = np.random.default_rng(int(midi))
        for v in range(voices):
            f = f0 * 2 ** ((v - (voices - 1) / 2) * .11 / 12); p = np.array([.5 - .35 * (v - 1), .5 + .35 * (v - 1)])
            for k in range(1, min(34, int(13000 / f)) + 1): x += (np.sin(2 * np.pi * f * k * t + rs.uniform(0, 6.3)) * np.exp(-t * (decay + 9.0 * k / bright)) / k ** .9)[:, None] * p
        x *= (np.minimum(1, t / .004) * np.clip((secs + .25 - t) / .2, 0, 1))[:, None]; _note[key] = x / np.abs(x).max() * .8
    return _note[key]


# ---------- the piece ----------
GAIN = {"intro": 2.5, "verse": -1.8, "chorus": 0.0, "break": -5.0, "finale": .6}
LEADS = ["x...x.x...x.x...", "x..x..x...x.....", "..x.x.x...x.x...", "x.x...x.x...x...", "x.....x.x.x....."]
# how the sound of real launch films is spread: median of 58 films, dB of the whole in each band
BANDS = [(20, 60, -5.7), (60, 120, -5.9), (120, 250, -8.6), (250, 500, -10.2), (500, 1000, -12.1), (1000, 2000, -14.2), (2000, 4000, -17.1), (4000, 8000, -19.6), (8000, 15500, -22.8)]


def sections(I, beat, B0):
    """[first beat, end beat, kind]: the music turns where the film turns"""
    S = I["scenes"]; cuts = [round(q["start"] / beat) for q in S]; first = max(3, cuts[1]) if len(S) > 1 else 3; first = min(first, max(1, B0 - 1))
    marks = sorted({b for q, b in zip(S, cuts) if q["kind"] in ("chapter", "recap") and first + 6 <= b <= B0 - 4}); big = next((b for q, b in list(zip(S, cuts))[1:-1] if q["energy"] >= 1.4), first)
    edges = [0, first] + ([big] if not marks and first + 3 < big < B0 - 4 else []) + marks + [B0]; out = []
    for a, b in zip(edges, edges[1:]):
        while b - a > 40:                                                   # a long stretch turns once more, on a cut
            m = min((c for c in cuts if a + 12 <= c <= b - 12), key=lambda c: abs(c - a - 24) + 3 * ((c - a) % 4 > 0), default=None)
            if m is None: break
            out.append([a, m]); a = m
        if b > a: out.append([a, b])
    n = len(out) - 1; kinds = ["intro"] + [("verse", "chorus")[i % 2] for i in range(n)]                # a song: verse and chorus in turn, a quiet break, then everything
    if n: kinds[-1] = "finale"
    if n >= 3: kinds[-2] = "break"
    return [(a, b, k) for (a, b), k in zip(out, kinds)]


def compose(I, tn, N):
    beat = tn["beat"]; (_, scale, pick, chord, long, feel) = MOODS[tn["mood"]]; r = np.random.default_rng(tn["seed"] * 7 + 5); S = I["scenes"]; dur = N / SR; modern = feel in ("house", "clap")
    root = 48 + int(r.choice([-3, -1, 0, 2, 4, 5])); P_ = P_MAJ if scale is MAJ else P_MIN; two = r.permutation(len(P_))[:2]; progs = {"verse": P_[two[0]], "chorus": P_[two[1]]}; arps = [ARPS[i] for i in r.permutation(len(ARPS))[:2]]; shape = r.permutation([0, 1, 2, 3, 2, 4, 1, 3])
    end = S[-1]["start"]; B0 = round(end / beat); nb = int(np.ceil(dur / beat)); deg = lambda d: root + scale[d % 7] + 12 * (d // 7); at = lambda b: int(round(b * beat * SR)); secs_ = sections(I, beat, B0)
    lead2 = {"marimba": "vibes", "kalimba": "vibes", "piano": "kalimba", "pizz": "marimba", "vibes": "kalimba"}[pick]; bus = {k: np.zeros((N, 2)) for k in ("pluck", "chord", "pad", "bass", "kick", "perc", "lead", "fx")}
    def add(where, x, t, g, pan=0.0):
        o = int(t); s = 0
        if o < 0: s, o = -o, 0
        e = min(N, o + len(x) - s)
        if e > o: bus[where][o:e] += x[s: s + e - o] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)])
    # the tune: four bars, the first and third nearly the same, notes of the chord on the strong places
    rh = [LEADS[i] for i in r.permutation(len(LEADS))[:2]]; tune_ = []; d = 9
    for bar in range(4):
        pat = rh[0] if bar != 1 and bar != 3 else rh[1] if bar == 1 else "x.....x........."; c = progs["chorus"][bar]; on = [i for i, v in enumerate(pat) if v == "x"]
        if bar == 2: tune_.append([(i, d2 + (0 if j < 2 else int(r.choice([-1, 1]))), n) for j, (i, d2, n) in enumerate(tune_[0])]); continue
        q = []
        for j, i in enumerate(on):
            tones = [c + k + 7 * o for k in (0, 2, 4) for o in (0, 1, 2)]; d = min(tones, key=lambda v: abs(v - d) + 2 * abs(v - 10) / 3 + r.random()) if i % 8 == 0 or j == len(on) - 1 else d + int(r.choice([-1, 1, 1, -2])); d = int(np.clip(d, 5, 15)); q.append((i, d, ((on + [16])[j + 1] - i)))
        tune_.append(q)
    roll = lambda b, n, g: [add("perc", note("snare", k=j % 2), at(b + j / 4), g * (.25 + .75 * j / n), .12 * (-1) ** j) for j in range(n)]
    for si, (a, z, kind) in enumerate(secs_):
        nxt = secs_[si + 1][2] if si + 1 < len(secs_) else "end"; full = kind in ("chorus", "finale"); prog = progs["chorus" if full else "verse"]; g0 = dB(GAIN[kind]); L = z - a; arp = arps[full]
        if si: add("fx", note("crash"), at(a), .15 if kind == "break" else .24); add("bass", sub(deg(prog[0]) - (24 if deg(prog[0]) - 12 > 43 else 12), beat * 1.5), at(a), .2)
        if si + 1 < len(secs_) or L > 3: x = note("swell"); add("fx", x, at(z) - int(np.argmax(np.convolve(np.abs(x[:, 0]), np.ones(2400) / 2400, "same"))), .3)
        for b in range(a, z):
            k = b - a; bar, q4 = k // 4, k % 4; last = z - b; c = prog[bar % 4] if not (last <= 4 and nxt == "end" and L >= 8) else (4 if scale is MAJ else 6); tones = [deg(c), deg(c + 2), deg(c + 4), deg(c + 7), deg(c + 9)]; grow = k >= L / 2 and L >= 12; fill = last <= (2 if L >= 8 else 1) and nxt != "break"
            if q4 == 0:
                n = min(4, z - b); secs = n * beat + .45; ms = (tones[0] - 12, tones[1], tones[2], tones[4] if scale is MAJ else tones[3])
                for i, m in enumerate(ms): x = note(long, m)[: int(secs * SR)].copy(); f = min(len(x) // 2, int(.3 * SR)); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]; add("pad", x, at(b), .32 * g0 * (1.15 if kind == "break" else 1), (-.5, .4, -.2, .55)[i])
                if kind == "break" or (kind == "verse" and not modern): [add("chord", note(chord, m), at(b) + i * 420, .34 * g0, p) for i, (m, p) in enumerate(zip([tones[0] - 12] + tones[:4], (0, -.25, .25, -.4, .4)))]
            if kind == "break" and q4 == 0: add("bass", sub(tones[0] - (24 if tones[0] - 12 > 41 else 12), min(4, z - b) * beat * .95), at(b), .26)
            for q in range(4):                                              # sixteenths
                st = q4 * 4 + q; t = at(b + q / 4); acc = 1 if q == 0 else .74 if q == 2 else .55
                if arp[st] == "x" and (kind != "intro" or st % 2 == 0) and (kind != "break" or st % 4 == 0):
                    i = int(shape[st % 8]); m = tones[i] + (12 if tones[i] < 60 else 0); add("pluck", note(pick, m), t + r.integers(-90, 90), .5 * acc * g0, .34 * (-1) ** st)
                    if modern and kind != "intro" and (full or grow): add("pluck", synth(m + 12, .16), t, .13 * acc * g0, -.4 * (-1) ** st)
                if kind in ("verse", "chorus", "finale"):
                    pb = BASS[2 if full else 1]
                    if pb[st] == "x" and not (fill and last == 1): m = tones[0] - 12; m = m - 12 if m > 41 else m; run = next((j for j in range(1, 17) if st + j >= 16 or pb[st + j] == "x")); add("bass", sub(m, min(run * beat / 4 * .9, beat * 1.6)), t, .36)
                    if full and st in (0, 6, 11): j = (0, 6, 11).index(st); [add("chord", synth(m + (12 if m < 57 else 0), beat * .55, 7.0, 2.4) if modern else note(chord, m), t, (.15, .11, .1)[j] * (1 if modern else 1.5) * g0, p) for m, p in zip(tones[:4], (-.3, .35, -.45, .4))]
                    if feel != "none":
                        hit = (q == 0 and (full or q4 % 2 == 0) or not full and st in (7,)) if feel == "house" else st in ((0, 7, 10) if full else (0, 10))
                        if hit and not (fill and last <= 1): add("kick", kick(), t, .62)
                        if st in (4, 12): add("perc", note("clap", k=b % 4), t, (.46 if feel != "soft" else .22) * (1 if full else .62)); add("perc", note("rim" if feel == "soft" else "snare", k=b % 2), t, (.3 if feel == "soft" else .17) * (1 if full else .6))
                        add("perc", note("shaker", k=q), t + r.integers(-60, 60), (.24, .11, .19, .12)[q] * (1 if full else .72), .35)
                        if (full or grow) and q == 2: add("perc", note("openhat") if full and q4 == 3 else note("hat", k=b % 2), t, .2 if full else .13, -.3)
                        if full and q % 2 == 1 and modern: add("perc", note("hat", k=q % 2), t, .06, -.3)
                        if kind == "finale" and st in (4, 12): add("perc", note("tamb"), t, .14, .25)
                    elif full and st in (4, 12): add("perc", note("rim", k=b % 2), t, .18)
                elif kind == "break" and q % 2 == 0: add("perc", note("shaker", k=q), t, .07, .35)
            if fill and feel != "none" and last == (2 if L >= 8 else 1): roll(b, last * 4, .3 if nxt in ("chorus", "finale", "end") else .16)
        if full or kind == "break":                                         # the tune sings over the wide parts
            for bar in range(0, max(1, L // 4)):
                for i, dg, n in tune_[bar % 4]:
                    b = a + bar * 4 + i / 4
                    if b >= z - .5: continue
                    m = deg(dg) + (0 if deg(dg) >= 64 else 12); secs = n * beat / 4 * 1.1; soft = kind == "break"; add("lead", note(lead2, m), at(b), (.34 if soft else .4) * g0, -.12)
                    if modern and not soft: add("lead", synth(m, min(secs, .7), 12.0, 2.2), at(b), .16, .14)
                    if kind == "finale": add("lead", note(lead2, m + 12), at(b), .16, .3)
    # the last chord: home, all together, left to ring
    if B0 * beat < dur:
        T = [deg(0) - 12, deg(0), deg(2), deg(4), deg(8)]; [add("chord", note(chord, m), at(B0) + i * 500, .32, p) for i, (m, p) in enumerate(zip(T, (0, -.3, .3, -.15, .4)))]; [add("pluck", note(pick, m + 12), at(B0 + i * .5), .42 * .8 ** i, .3 * (-1) ** i) for i, m in enumerate((deg(4), deg(2), deg(0), deg(7)))]
        for i, m in enumerate((deg(0) - 12, deg(2), deg(4), deg(8))): x = note(long, m)[: int(min(4.5, dur - B0 * beat) * SR)].copy(); f = min(len(x) // 2, int(.25 * SR)); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]; add("pad", x, at(B0), .3, (-.5, .4, -.2, .55)[i])
        add("kick", kick(), at(B0), .8); add("bass", sub(deg(0) - (24 if deg(0) - 12 > 41 else 12), min(2.6, dur - B0 * beat - .2)), at(B0), .36); add("fx", note("crash"), at(B0), .26)
        if modern: [add("chord", synth(m + 12, 1.6, 8.0, 1.6), at(B0), .12, p) for m, p in zip(T[1:], (-.3, .3, -.4, .4))]
    k = np.zeros(N); n = int(.24 * SR); env = (1 - np.arange(n) / n) ** 1.4
    if feel != "none":                                                      # everything breathes with the kick
        for a, z, kind in secs_:
            if kind in ("verse", "chorus", "finale"):
                for b in range(a, z):
                    if kind != "verse" or (b - a) % 2 == 0: o = at(b); e = min(N, o + n); k[o:e] = np.maximum(k[o:e], env[: e - o])
    k = k[:, None]; first = secs_[0][1]; f = np.clip((np.arange(N) / SR - first * beat * .3) / max(.1, first * beat * .9), 0, 1)[:, None]; pad = (lowpass(bus["pad"], 900) * (1 - f) + bus["pad"] * f) * (1 - .42 * k)
    dry = bus["pluck"] * (1 - .14 * k) + bus["chord"] * (1 - .4 * k) + pad * .8 + bus["bass"] * (1 - .62 * k) + bus["kick"] + bus["perc"] + bus["lead"] * (1 - .1 * k) + bus["fx"]
    wet = hall(bus["pluck"] * .34 + bus["chord"] * .32 + bus["pad"] * .26 + bus["perc"] * .1 + bus["lead"] * .42 + bus["fx"] * .2); return match(dry + wet * .5, .85 if feel != "none" else .5)


def match(x, amount):
    """bring the balance of low and high towards that of real launch films, at most 9 dB in any band"""
    n = len(x); F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(n, 1 / SR); p = (np.abs(F) ** 2).sum(1); tot = p[(f >= 20) & (f < 15500)].sum(); c = []; g = []
    for a, b, want in BANDS: c.append(np.log2(np.sqrt(a * b))); g.append(np.clip((want - 10 * np.log10(p[(f >= a) & (f < b)].sum() / tot + 1e-9)) * amount, -9, 9))
    return np.fft.irfft(F * dB(np.interp(np.log2(np.maximum(f, 1)), c, g))[:, None], n, axis=0)


# a clear speaking voice, in dB below the whole, in bands of two thirds of an octave: the long-term average of speech (Byrne et al., 1994) with a little more presence
SPEECH = [(80, -20), (125, -9.5), (200, -7.5), (315, -7), (500, -5.5), (800, -8.5), (1250, -11.5), (2000, -14.5), (3150, -16), (5000, -18.5), (8000, -21.5), (11000, -27)]


def natural(x):
    """take the boom and the hiss out of a voice: each band goes most of the way to a natural balance, at most 6 dB down and 4 dB up"""
    n = len(x); F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(n, 1 / SR); p = (np.abs(F) ** 2).sum(1); tot = p[(f > 60) & (f < 12000)].sum() + 1e-12; r = 2 ** (1 / 3)
    g = [np.clip((want - 10 * np.log10(p[(f >= c / r) & (f < c * r)].sum() / tot + 1e-9)) * .75, -6, 4 if c > 150 else 0) for c, want in SPEECH]
    y = np.fft.irfft(F * dB(np.interp(np.log2(np.maximum(f, 20)), np.log2([c for c, _ in SPEECH]), g))[:, None], n, axis=0); return y * np.sqrt((x ** 2).sum() / max(1e-12, (y ** 2).sum()))


def soundtrack(I, tn, film, d, out):
    N = int(I["duration"] * SR); note_ = "effects only"; M = np.zeros((N, 2)); S = np.zeros((N, 2)); V = np.zeros((N, 2)); R = np.random.default_rng(3); t_ = np.arange(N) / SR
    if tn["kind"] == "own" and tn["mood"] == "story":
        import feel
        each, runs = feel.feelings(film["brief"]["scenes"], I["scenes"]); M = feel.orchestra(I, tn, N, runs); note_ = "story music: " + " > ".join(f for _, _, f in runs)
    elif tn["kind"] == "own": M = compose(I, tn, N); note_ = f'score "{tn["mood"]}"'
    elif tn["kind"] == "file":
        x = load(tn["file"], tn["start"], I["duration"] + 1)[:N]; M[: len(x)] = x; end = I["scenes"][-1]["start"]; note_ = f'music {re.sub(r"^.outside-.{6}-", "", Path(tn["file"]).name)}, {60 / tn["beat"]:.1f} bpm' + ("" if len(x) >= N - SR // 5 else f", which ends {(N - len(x)) / SR:.1f} s before the film")
    if M.any(): on = np.abs(M).max(1) > 1e-3; M *= dB(-18.5) / np.sqrt((M[on] ** 2).mean())
    if any("picture" in s for s in film["brief"]["scenes"]):
        import feel
        V += feel.weather(film["brief"]["scenes"], I["scenes"], N)
    for i, c in film["clips"].items():
        if c["sound"] and probe_audio(c["file"]): q = I["scenes"][int(i)]; x = load(c["file"], c["from"], q["end"] - q["start"]); o = int(q["start"] * SR); e = min(N, o + len(x)); V[o:e] += x[: e - o] * dB(-17) / max(1e-4, np.sqrt((x ** 2).mean())); M[o:e] *= dB(-9)
    said = np.zeros(N); Z = np.zeros((N, 2))
    for q in (q for q in I["scenes"] if q.get("voice")):
        x = load(q["voice"]["file"]); o = max(0, int(q["voice"]["t"] * SR)); e = min(N, o + len(x)); on = np.abs(x) > .02; Z[o:e] += x[: e - o] * dB(-16) / max(1e-4, np.sqrt((x[on] ** 2).mean()) if on.any() else 1); said[max(0, o - SR // 6): min(N, e + SR // 5)] = 1
    if said.any(): V += natural(Z)
    if said.any():                                                          # the music makes room while somebody speaks: lower, and softer where speech lives
        w = np.hanning(int(.36 * SR)); w /= w.sum(); L = N + len(w); k = np.clip(np.fft.irfft(np.fft.rfft(said, L) * np.fft.rfft(w, L), L)[len(w) // 2: len(w) // 2 + N], 0, 1)[:, None]
        F = np.fft.rfft(M, axis=0); f = np.fft.rfftfreq(N, 1 / SR); dip = dB(-6 * np.exp(-.5 * (np.log2(np.maximum(f, 1) / 1500) / 1.5) ** 2)); soft = np.fft.irfft(F * dip[:, None], N, axis=0); M = M * (1 - k) + soft * dB(-9) * k
    raw, used, last = {}, {}, {}
    for c in I["cues"]:
        f = c["name"]; raw.setdefault(f, None)
        if raw[f] is None: x = load(HERE / "sfx" / f"{f}.ogg"); raw[f] = x / np.abs(x).max()
        if c["t"] - last.get(f, -9) < .028: continue                          # the same sound twice at once only gets louder
        n = used[f] = used.get(f, 0) + 1; rate = c.get("rate", 1) * (1 if n == 1 else 2 ** (R.uniform(-.7, .7) / 12)); x = raw[f] if abs(rate - 1) < 1e-3 else bend(raw[f], rate); last[f] = c["t"]
        if c.get("secs"): x = x[: int(c["secs"] * SR)].copy(); x[-2400:] *= np.linspace(1, 0, 2400)[:, None]
        o = max(0, int(c["t"] * SR)); e = min(N, o + len(x)); S[o:e] += x[: e - o] * dB(c["db"] + (0 if n == 1 else R.uniform(-1.2, .6)))
    if said.any(): S *= dB(-5 * k)
    x = M + S + V; fade = min(.9, I["duration"] * .06); x *= np.clip((I["duration"] - t_) / fade, 0, 1)[:, None] ** .8; x[:240] *= np.linspace(0, 1, 240)[:, None]
    inp = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-"]; data = x.astype(np.float32).tobytes(); chain = lambda g: f"highpass=f=26,volume={g:.2f}dB,aresample=192000,alimiter=limit=-2.4dB:attack=4:release=70:level=0,aresample={SR}"
    def lufs(g): e = subprocess.run(["ffmpeg", "-hide_banner", *inp, "-af", chain(g) + ",ebur128", "-f", "null", "-"], input=data, capture_output=True).stderr.decode(); return float(re.search(r"I:\s+(-?[\d.]+) LUFS", e[e.rfind("Summary"):])[1])
    g = 0.0
    for _ in range(3): g += np.clip(-14.0 - lufs(g), -30, 30)                # the limiter takes a little away, so measure after it
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *inp, "-af", chain(g), "-c:a", "pcm_s24le", out], input=data, check=True)
    return f"{note_}, {sum(used.values())} effects"


def probe_audio(f): return bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())
