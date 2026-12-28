"""Music and weather for told stories. Every scene has a feeling; the feeling decides harmony, instruments and strength.
One theme goes through the whole film: alone and thin when it is sad, with the full orchestra near the end.
Instruments: VSCO-2-CE and VCSL (CC0). Rain, wind, sea, fire and crickets are made here from noise."""
import re

import numpy as np

import score
from score import MAJ, MIN, SR, dB, hall, lowpass, match, note, sub

FEELS = {   # which scale, chords, level, what plays
    "calm": (MAJ, (0, 5, 3, 4), -2.0), "wonder": (MAJ, (3, 0, 4, 5), 0.0), "sad": (MIN, (0, 3, 5, 4), -2.5), "dark": (MIN, (0, 5, 0, 6), 1.0),
    "hope": (MAJ, (5, 3, 0, 4), 0.5), "triumph": (MAJ, (0, 4, 5, 3), 3.5), "still": (MAJ, (0, 0, 0, 0), -9.0),
}
WORDS = [("triumph", r"\b(win|won|triumph|victory|at last|finally|succeed\w*|celebrat\w*|first (human|person|people|machine) ever|shone again|made it)\b"),
         ("dark", r"\b(storm|dark(ness)?|broke\w*|war|fear|danger\w*|lost|fell|crash\w*|died|death|dead|disaster|attack\w*|fail\w*|collaps\w*|explo\w*|panic|chaos|wreck\w*|threat|crisis|bug|lightning|violent)\b"),
         ("sad", r"\b(alone|cold|tired|sad|cr(y|ied)|tears?|goodbye|empty|last time|never came|miss(ed|ing)?|lonely|gave up|too far|none to spare|gone out|nobody|forgot(ten)?|switched off)\b"),
         ("hope", r"\b(began|begins?|found|hope|new|morning|rises?|rose|together|home|again|grew|idea|learn\w*|built|started?|not alone|then ten)\b"),
         ("wonder", r"\b(moon|stars?|space|universe|magic\w*|glow\w*|firefl\w*|discover\w*|dream\w*|ocean|planets?|galaxy|golden|enormous|a million|world|beam)\b")]


def feelings(specs, S):
    """one feeling for each scene: the brief's own word, else what its words say, else the usual course of a story; very short stretches join their neighbour"""
    end = S[-1]["start"] or 1; out, sure = [], []
    for s, q in zip(specs, S):
        p = q["start"] / end; own = s.get("feel"); t = " ".join(str(s.get(k) or "") for k in ("vo", "say", "picture", "chapter", "sub")); hits = {f: len(re.findall(r, str(s.get("vo") or ""), re.I)) * 2 + len(re.findall(r, t, re.I)) for f, r in WORDS}
        if p < .45: hits["triumph"] = 0
        if p > .7 and hits["hope"] and not hits["dark"]: hits["triumph"] += hits["hope"]
        best = max(hits, key=hits.get); f = own or (best if hits[best] else out[-1] if out else "calm"); f = "calm" if own is None and p < .06 and f in ("dark", "sad") and hits[best] < 3 else f; out.append(f); sure.append(own is not None)
    out[-1] = specs[-1].get("feel") or ("triumph" if "triumph" in out[-4:-1] else out[-1] if out[-1] in ("calm", "wonder", "hope") else "calm"); runs = []
    for i, f in enumerate(out):
        if runs and runs[-1][2] == f: runs[-1][1] = i + 1
        else: runs.append([i, i + 1, f])
    k = 0
    while k < len(runs) and len(runs) > 2:                                  # a turn needs at least five seconds
        a, b, f = runs[k]; long = (S[b - 1]["end"] - S[a]["start"])
        if long < 5 and not any(sure[a:b]) and k:
            runs[k - 1][1] = b; del runs[k]
            if k < len(runs) and runs[k][2] == runs[k - 1][2]: runs[k - 1][1] = runs[k][1]; del runs[k]
        else: k += 1
    return [f for a, b, f in runs for _ in range(b - a)], runs


def orchestra(I, tn, N, runs):
    beat = tn["beat"]; S = I["scenes"]; r = np.random.default_rng(tn["seed"] * 5 + 3); home = 48 + int(r.choice([-3, 0, 2, 5])); at = lambda b: int(round(b * beat * SR)); bus = {k: np.zeros((N, 2)) for k in ("keys", "pad", "low", "lead", "hit")}
    end = round(S[-1]["start"] / beat)
    def add(where, x, t, g, pan=0.0, secs=None, fade=.25):
        if secs: x = x[: int(secs * SR)].copy(); f = min(len(x) // 2, int(fade * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]
        o = max(0, int(t)); e = min(N, o + len(x))
        if e > o: bus[where][o:e] += x[: e - o] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)])
    def scale(f): s = FEELS[f][0]; root = home if s is MAJ else home - 3; return lambda d: root + s[d % 7] + 12 * (d // 7)
    # the theme: four bars, half and quarter notes, chord notes on the strong places
    shape = [[(0, 4, 2), (2, 5, 1), (3, 7, 1)], [(0, 6, 3), (3, 5, 1)], [(0, 4, 2), (2, 7, 1), (3, 9, 1)], [(0, 8, 4)]] if r.random() < .5 else [[(0, 7, 1.5), (1.5, 6, .5), (2, 4, 2)], [(0, 5, 3), (3, 4, 1)], [(0, 7, 1.5), (1.5, 8, .5), (2, 9, 2)], [(0, 7, 4)]]
    cuts = [round(S[a]["start"] / beat) for a, _, _ in runs] + [end]; cuts[0] = 0
    for si, ((a0, b0, f), a, z) in enumerate(zip(runs, cuts, cuts[1:])):
        if z <= a: continue
        _, prog, gain = FEELS[f]; g = dB(gain); deg = scale(f); L = z - a; big = f == "triumph"
        if si and f in ("hope", "triumph", "wonder"): [add("keys", note("harp", deg(prog[0] + k) + 12), at(a - 1 + k / 8), .16 * (.5 + k / 16), .4 - k / 12) for k in range(8)]      # the harp opens the door
        if si and f in ("triumph", "dark"): x = note("roll"); add("hit", x[: int(1.5 * beat * SR)] * np.linspace(0, 1, int(1.5 * beat * SR))[: len(x), None] ** 2, at(a - 1.5), .3 if big else .2)
        if si and f in ("triumph", "dark"): add("hit", note("timpani", deg(prog[0]) - 0), at(a), .5 if big else .42); big and add("hit", note("crash"), at(a), .16)
        for bar, b in enumerate(range(a, z, 4)):
            n = min(4, z - b); c = prog[bar % 4] if not (z - b <= 4 and si == len(runs) - 1) else 4; T = [deg(c), deg(c + 2), deg(c + 4), deg(c + 7), deg(c + 9), deg(c + 11)]; secs = n * beat + .5; grow = min(1.0, .7 + .3 * bar / max(1, L / 4 - 1)); t0 = at(b)
            if f == "dark": [add("pad", note("tremolo", m), t0, v * g, p, secs, .5) for m, v, p in ((T[0], .3, -.4), (T[2], .22, .4), (T[0] + 12, .1, .1))]; add("low", sub(T[0] - 12 if T[0] > 47 else T[0], secs * .95), t0, .22); bar % 2 == 0 and bar and add("hit", note("timpani", T[0]), t0, .3)
            elif f != "still" or bar % 2 == 0: [add("pad", note("strings", m), t0, v * g * grow * {"calm": .5, "wonder": .72, "sad": .62, "hope": .85, "triumph": 1.15, "still": 1}[f], p, secs, .5) for m, v, p in ((T[0] - 12, .3, -.4), (T[1], .22, .35), (T[2], .22, -.15), (T[4] if f != "sad" else T[3], .17, .5))]
            if big or f == "hope": add("low", sub(T[0] - 12 if T[0] > 47 else T[0], n * beat * .9), t0, .2 if big else .12); [add("lead", note("horn", m), t0, .13 * g * grow, p, secs, .5) for m, p in ((T[0], -.3), (T[2], .3))] if big or bar >= 2 else None
            if big: [add("hit", note("timpani", T[0]), at(b + q), v) for q, v in ((0, .26), (2.5, .12), (3, .18)) if q < n]
            # keys: how many notes, how strong
            pat = {"calm": [(0, 0, .3), (1, 2, .2), (2, 4, .24), (3, 2, .17)], "sad": [(0, 0, .26), (2, 3, .2)], "still": [(0, 0, .18)], "dark": [(0, 0, .2), (3.5, 0, .12)], "wonder": [(q / 2, [0, 2, 3, 4, 5, 4, 3, 2][q], .2) for q in range(8)], "hope": [(q / 2, [0, 2, 3, 2, 4, 2, 3, 2][q], .22 + .05 * (q % 4 == 0)) for q in range(8)], "triumph": [(q / 2, [0, 2, 3, 4, 5, 4, 3, 2][q], .24 + .08 * (q % 2 == 0)) for q in range(8)]}[f]
            for q, i, v in pat:
                if q >= n: continue
                m = T[i] - (12 if f == "dark" else 0); o = at(b + q) + int(r.integers(-160, 160)); inst = "harp" if f == "wonder" else "piano"; add("keys", note(inst, m + (12 if inst == "harp" and m < 60 else 0)), o, v * g * grow, .28 * (-1) ** i); f in ("hope", "triumph") and i == 0 and add("keys", note("piano", m - 12), o, v * .8 * g)
                if big and q % 1 == .5: add("keys", note("harp", m + 12), o, .12 * g, -.35)
        # the theme sings where there is room for it
        sing = {"calm": [("piano", 12, .2)], "wonder": [("flute", 12, .17)], "sad": [("violin", 0, .2)], "hope": [("violin", 12, .2)], "triumph": [("violin", 12, .3), ("horn", 0, .22), ("flute", 12, .12)]}.get(f, [])
        for bar in range(1 if f in ("calm", "wonder") else 0, L // 4):
            for q, d, n in shape[bar % 4]:
                if a + bar * 4 + q >= z - .25: continue
                c = prog[bar % 4]; m = deg(d + (0 if f != "dark" else -7)); near = [deg(c + k + 7 * o) for k in (0, 2, 4) for o in (0, 1)]; m = min(near, key=lambda v: abs(v - m)) if q in (0, 2) else m
                for inst, up, v in sing: add("lead", note(inst, m + up), at(a + bar * 4 + q), v * g, .12 if inst == "violin" else -.2, n * beat * 1.15, .3)
    # the last chord rings while the title stands
    f = runs[-1][2]; deg = scale("calm"); T = [deg(0) - 12, deg(0), deg(2), deg(4), deg(7), deg(9)]
    for i, m in enumerate(T): add("keys", note("harp", m + (12 if m < 45 else 0)), at(end + i * .16), .24, .3 * (-1) ** i); i < 5 and add("pad", note("strings", m), at(end), .26, (-.4, .3, -.2, .4, 0)[i], min(5.2, N / SR - end * beat), 1.6)
    add("low", sub(T[0], min(3, max(.5, N / SR - end * beat - .3))), at(end), .2); add("lead", note("violin", deg(4) + 12), at(end), .16, .1, 4.5, 1.6)
    dry = bus["keys"] + bus["pad"] * .9 + bus["low"] + bus["lead"] + bus["hit"]; wet = hall(bus["keys"] * .5 + bus["pad"] * .34 + bus["lead"] * .7 + bus["hit"] * .4, 2.8); return match(dry + wet * .75, .3)


# ---------- weather ----------
AIR = [("projector", r"\b(oldfilm|old film|newsreel|silent film)"), ("rain", r"\b(rain(?!bow|coat)|storm|monsoon|downpour|thunder)"), ("wind", r"\b(snow|blizzard|winter|mountain|desert|cliff|arctic|storm|winds?\b|windy|tower)"), ("sea", r"\b(seas?\b|seaside|seashore|ocean|waves?\b(?! (?:at|to|her|his|hello|goodbye))|harbou?r|lighthouse|boat|ships?\b|beach|shore|sail)"), ("night", r"\b(forest|jungle|meadow|garden|field|firefl|village)"), ("fire", r"\b(fire\b|campfire|forge|furnace|burning|candle|hearth)"), ("room", r"\b(space|orbit|galaxy|planet|spacecraft|probe|interstellar|machine room|server|computer|laboratory|factory)")]


def noise(n, lo, hi, tilt, seed):
    """noise between two frequencies; tilt: dB for each octave"""
    F = np.fft.rfft(np.random.default_rng(seed).normal(size=(n, 2)), axis=0); f = np.fft.rfftfreq(n, 1 / SR); g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4) * dB(tilt * np.log2(np.maximum(f, 20) / 1000)); x = np.fft.irfft(F * g[:, None], n, axis=0); return x / np.sqrt((x ** 2).mean())


def slow(n, hz, seed, lo=.3):
    """a soft random up and down between lo and 1"""
    k = max(4, int(n / SR * hz) + 4); v = np.random.default_rng(seed).random(k); x = np.linspace(0, k - 3, n); i = x.astype(int); u = x - i; u = u * u * (3 - 2 * u); return (lo + (1 - lo) * (v[i] * (1 - u) + v[i + 1] * u))[:, None]


def ambience(kind, n, seed):
    r = np.random.default_rng(seed)
    if kind == "rain": return noise(n, 700, 9000, -2, seed) * .8 + noise(n, 120, 500, -3, seed + 1) * .35 * slow(n, .4, seed)
    if kind == "wind": return noise(n, 140, 620, -4, seed) * slow(n, .35, seed, .15) ** 1.5 + .25 * noise(n, 900, 2400, -6, seed + 1) * slow(n, .5, seed + 2, .05) ** 2
    if kind == "sea": return noise(n, 90, 1500, -4.5, seed) * slow(n, .16, seed, .15) ** 1.3 + .3 * noise(n, 1200, 7000, -4, seed + 1) * slow(n, .16, seed, 0) ** 2.5
    if kind == "projector": t = np.arange(n) / SR * 18; return noise(n, 500, 5000, -4, seed) * (.12 + np.exp(-9 * (t % 1)) + .5 * np.exp(-14 * ((t + .45) % 1)))[:, None]
    if kind == "room": return noise(n, 45, 190, -5, seed) * slow(n, .12, seed, .6)
    if kind == "fire":
        x = noise(n, 80, 500, -4, seed) * .4 * slow(n, 1.5, seed, .4)
        for _ in range(int(n / SR * 9)): o = int(r.integers(0, max(1, n - 2000))); m = int(r.integers(80, 700)); x[o: o + m] += (r.normal(size=(m, 2)) * np.exp(-np.arange(m) / m * 6)[:, None]) * r.uniform(.4, 2.6)
        return x
    t = np.arange(n) / SR; x = np.zeros((n, 2))                             # crickets: a few voices, each with its own pitch, rate and place
    for v in range(5): f = 3900 + 260 * v + r.uniform(-60, 60); rate = r.uniform(1.6, 2.6); ph = (t * rate + r.random()) % 1; gate = np.clip((.42 - ph) / .04, 0, 1) * np.clip(ph / .02, 0, 1); x += (np.sin(2 * np.pi * f * t) * gate * (.5 + .5 * np.sin(2 * np.pi * 31 * t)) * r.uniform(.4, 1))[:, None] * np.array([r.uniform(.2, 1), r.uniform(.2, 1)])
    return x / np.sqrt((x ** 2).mean()) * .55 + noise(n, 200, 900, -5, seed) * .35 * slow(n, .3, seed)


def weather(specs, S, N):
    """what is heard in the picture, quiet, soft at both ends; neighbours with the same sound share it"""
    out = np.zeros((N, 2)); on = {}
    for s, q in zip(specs, S):
        if "picture" not in s: continue
        if s.get("move") == "draw":                                         # a pencil: short strokes on paper while the lines appear
            o = max(0, int(q["start"] * SR)); n = min(N - o, int(min(2.2, .35 * (q["end"] - q["start"])) * SR)); t = np.arange(n) / SR; strokes = np.abs(np.sin(np.pi * np.cumsum(np.random.default_rng(o).uniform(3.5, 8, n // 9600 + 1).repeat(9600)[:n]) / SR)) ** 1.6 * np.minimum(1, (t[-1] - t) * 6)
            out[o: o + n] += noise(n, 1800, 9000, -3, o) * strokes[:, None] * dB(-33)
        t = s["picture"] if isinstance(s["picture"], str) else " ".join(map(str, s["picture"])); air = s.get("air"); air = " ".join(air) if isinstance(air, list) else air or ""
        for k in [k for k, r in AIR if re.search(r, f"{t} {air}", re.I)][:2]: on.setdefault(k, []).append([q["start"], q["end"]])
    for k, spans in on.items():
        joined = []
        for a, b in spans:
            if joined and a - joined[-1][1] < .1: joined[-1][1] = b
            else: joined.append([a, b])
        for a, b in joined:
            a, b = max(0, a - .4), b + .5; o = int(a * SR); n = min(N - o, int((b - a) * SR))
            if n < SR: continue
            x = ambience(k, n, score.stable_seed(k, round(a, 1))); f = min(n // 2, int(.8 * SR)); e = np.ones(n); e[:f] = np.linspace(0, 1, f) ** 1.5; e[-f:] = np.linspace(1, 0, f) ** 1.5; out[o: o + n] += x * e[:, None] * dB({"rain": -33, "wind": -34, "sea": -34, "night": -40, "fire": -36, "room": -34, "projector": -37}[k])
    return out
