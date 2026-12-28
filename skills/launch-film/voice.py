#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["kokoro-onnx>=0.4.9", "faster-whisper", "numpy", "soundfile", "opencv-python-headless", "pillow"]
# ///
"""The voice of a film: speaks each scene's "vo" words with a local model, or cuts them out of a recording, and says when each word is heard.
launch.py runs this by itself. By hand:

  voice.py acme                       makes the voice for acme/brief.json
  voice.py --say "One line to try." --voice story try.wav
  voice.py --list                     the voices
  voice.py acme --heard acme/film.mp4 how many of the spoken words are clear in the finished film, over music and effects

In a brief: "voice": "story"  and  {"say": "...", "vo": "What is spoken during this scene."}
In "vo": ^ before a word = the next item appears there; <0.6> = a pause of 0.6 seconds.
With a recording: "voice": "founder.mp4" and "vo": "3-5", the line numbers that clip.py prints for it."""
import argparse, difflib, hashlib, json, os, re, subprocess, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE / "engine")]
import numpy as np
from rig import cores, probe
from far import beside

SR = 48000
CACHE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "launch-film/voice"
die = lambda m: sys.exit(f"voice.py: {m}")
NOTES = []
# name: (model voice, speed, extra air after a sentence in seconds, what it suits); about 185 words a minute for a launch, 160 for a story
VOICES = {
    "story": ("am_michael", .92, .15, "a calm man, for stories"), "founder": ("am_adam", .87, .15, "a young man, for a launch"), "clear": ("af_heart", .94, .12, "a warm woman, for anything"),
    "bright": ("af_bella", 1.0, .1, "a lively woman, for a launch"), "deep": ("bm_george", .92, .2, "a British man, for a documentary"), "tale": ("bf_emma", .8, .45, "a British woman, for stories"),
}
FILES = {"kokoro-v1.0.onnx": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx", "voices-v1.0.bin": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin"}


def model_file(name):
    f = CACHE / name
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True); tmp = f.with_suffix(".part"); print(f"fetching {name} (once)", flush=True)
        urllib.request.urlretrieve(FILES[name], tmp); tmp.replace(f)
    return f


_k = None
def kokoro(text, voice, speed):
    """float mono at 24 kHz"""
    global _k
    if _k is None:
        import onnxruntime as ort; from kokoro_onnx import Kokoro
        o = ort.SessionOptions(); o.intra_op_num_threads = max(2, min(16, cores // 2)); _k = Kokoro.from_session(ort.InferenceSession(str(model_file("kokoro-v1.0.onnx")), o, providers=["CPUExecutionProvider"]), str(model_file("voices-v1.0.bin")))
    x, sr = _k.create(text, voice=voice, speed=speed, lang="en-gb" if voice[0] == "b" else "en-us"); return x, sr


def trim(x, sr, keep=.03):
    """without the silence at both ends"""
    n = sr // 100; e = np.sqrt(np.maximum(0, np.convolve(x ** 2, np.ones(n) / n, "same"))); on = np.flatnonzero(e > max(.004, e.max() * .02)); k = int(keep * sr)
    return x[max(0, on[0] - k): on[-1] + 2 * k] if len(on) else x


def up(x, sr):
    from math import gcd
    if sr == SR: return x
    n = int(round(len(x) * SR / sr)); F = np.fft.rfft(x, len(x)); G = np.zeros(n // 2 + 1, complex); m = min(len(F), len(G)); G[:m] = F[:m]; return np.fft.irfft(G, n) * n / len(x)


# ---------- when is each word heard ----------
_w = None
def ears(x):
    """[(from, to, word)] as a speech recogniser hears it"""
    global _w
    os.environ.setdefault("HF_HUB_VERBOSITY", "error"); from faster_whisper import WhisperModel
    _w = _w or WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=max(2, min(4, cores // 2)))      # 16 threads that wait for each other need 18 s for one line on a busy computer, 4 need 0.7 s
    n = int(len(x) * 16000 / SR); y = np.interp(np.arange(n) * SR / 16000, np.arange(len(x)), np.convolve(x, np.hanning(7) / np.hanning(7).sum(), "same")).astype(np.float32)
    seg, _ = _w.transcribe(y, word_timestamps=True, beam_size=3, vad_filter=False, condition_on_previous_text=False); return [(w.start, w.end, w.word.strip()) for s in seg for w in s.words if w.word.strip()]


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()
NUM = {**{w: i for i, w in enumerate(ONES)}, **{w: 20 + 10 * i for i, w in enumerate(TENS)}, **{t + o: 20 + 10 * i + j for i, t in enumerate(TENS) for j, o in enumerate(ONES[:10]) if j}, "first": 1, "second": 2, "third": 3, "fifth": 5, "eighth": 8, "ninth": 9, "twelfth": 12}


# ---------- what is said for what is written ----------
SPELL = "AWS FAQ ROI ERP SEO OKR CLI IDE YC UX QA CI IPO OSS AR ETA LED EV AGI NGO UPI EMI GIS IIT UPSC PIL POS ARR SOP ICP ACV DAU MAU EOD EPA ESA ICU ECG IVF OTP SEC EDA AOV CTA UAE USP".split()      # the model would read these as words: YC as "ick"
SAID = {"SaaS": "sass", "IoT": "I O T", "Postgres": "post gress", "PostgreSQL": "post gress Q L", "SQLite": "S Q lite", "LaTeX": "lay tek", "Qwen": "kwen", "vs.": "versus", "vs": "versus", "e.g.": "for example", "i.e.": "that is", "a.m.": "AM", "p.m.": "PM", "1:1": "one to one", "1/2": "one half", "1/3": "one third", "2/3": "two thirds", "1/4": "one quarter", "3/4": "three quarters"}
COIN = {"$": ("dollar", "cents"), "€": ("euro", "cents"), "£": ("pound", "pence"), "₹": ("rupee", "paise")}; SCALE = {"k": "thousand", "K": "thousand", "m": "million", "M": "million", "B": "billion", "bn": "billion"}
UNIT = {"km": "kilometers", "kg": "kilograms", "ms": "milliseconds", "KB": "kilobytes", "MB": "megabytes", "GB": "gigabytes", "TB": "terabytes", "fps": "frames a second", "mph": "miles an hour", "min": "minutes", "mins": "minutes", "sec": "seconds", "hrs": "hours", "px": "pixels"}
EACH = {"mo": "month", "yr": "year", "wk": "week", "hr": "hour", "h": "hour", "s": "second", "sec": "second", "min": "minute"}


def coin(m):
    name, small = COIN[m[2]]; n, part, scale, then = m[3], m[4] or "", SCALE.get(m[5], m[6]), (m[7] or "").strip(); cents = len(part) == 3 and not scale
    one = (n, part, scale) == ("1", "", None) or m[1] and then and then not in "a an per for and or in to is was of from with on at".split()        # a 49 dollar plan, but 49 dollars a month
    whole = f'{n}{"" if cents else part}{" " + scale if scale else ""} {name}{"" if one else "s"}'; c = f"{int(part[1:])} {small}" if cents and int(part[1:]) else ""
    return (m[1] or "") + (c if c and n == "0" else whole + (" and " + c if c else ""))


def year(m): a, b = divmod(int(m[1]), 100); return f"{a} " + ("hundred" if not b else f"oh {b}" if b < 10 else str(b))
def web(m): return m[1].replace(".", " dot ") + m[2].replace(".", " dot ").replace("/", " slash ")
def span(m): return f'{m[1]}{m[2] or ""} {"" if m[1] == m[3] or (m[1], m[3]) == ("24", "7") else "to "}{m[3]}'


RULES = [(re.compile(p), r) for p, r in (
    (r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", ""), (r"\s*(?:→|->|=>)\s*", " to "), (r"\.js\b", " J S"), (r"(?:https?://)?(?:www\.)?\b((?:[\w-]+\.)+[A-Za-z]{2,})((?:/[\w.-]*\w)*)/?", web),
    (r"\b((?:[A-Za-z]\.){2,})", lambda m: m[1].replace(".", " ").strip() + ("." if not m.string[m.end():].strip() or re.match(r"\s+[A-Z]", m.string[m.end():]) else "")), (r"\b(Mr|Mrs|Ms|Dr|St|Prof|Mt)\.(?=\s)", r"\1"), (r"(?:\bNo\. ?|#)(?=\d)", "number "), (r"~\s?(?=[\d$€£₹])", "about "),
    (r"([$€£₹])(\d[\d,.]*)\s?[-–]\s?[$€£₹]?(?=\d)", r"\2 to \1"), (r"(?<![\w.-])(\d[\d,.]*)(%|x|k|K|M)?\s?[-–]\s?(\d[\d,.]*)(?!-?\d)", span),
    (r"(\b(?:an?|the|this|that|each|every|our|your)\s+)?([$€£₹])\s?(\d[\d,]*)(\.\d+)?(?:\s?(k|K|m|M|bn|B)\b|\s(thousand|million|billion|trillion)\b)?(?=(\s+[a-z]+)?)", coin),
    (r"\b(\d[\d,.]*)\s?(k|M|bn|B)\b|\b(\d\d[\d,.]*)\s?(K)\b", lambda m: f"{m[1] or m[3]} {SCALE[m[2] or m[4]]}"), (r"(\d)\s?[x×]\s?(?=\d)", r"\1 by "), (rf"(?<=\d)\s?({'|'.join(UNIT)})\b", lambda m: " " + UNIT[m[1]]),
    (rf"/({'|'.join(EACH)}|month|year|week|day|hour|minute|second|user|seat|person|team)\b", lambda m: f' {"an" if EACH.get(m[1], m[1]) == "hour" else "a"} {EACH.get(m[1], m[1])}'), (r"(?<=[\w%])\s?/\s?(?=\w)", " "),
    (r"\b(\d{1,2}):00(?=\s?[AaPp][Mm]\b)", r"\1"), (r"\b(\d|1[0-2]):00\b", r"\1 o'clock"), (r"\b(\d\d?):0(?=[1-9]\b)", r"\1 oh "), (r"\b(\d+):1\b", r"\1 to 1"), (r"(?<=\d):(?=\d)", " "),
    (r"(?<![\d.,])(1[1-9]\d\d|20[1-9]\d|1080)(?!\d|[.,-]\d)", year), (r"'?\b([2-9]0)s\b", lambda m: TENS[int(m[1]) // 10 - 2][:-1] + "ies"), (r"(\b[A-Z][a-z]+ )(II|III|IV|VI|VII|VIII|IX)\b", lambda m: m[1] + str(["II", "III", "IV", "V", "VI", "VII", "VIII", "IX"].index(m[2]) + 2)),
    (rf"\b({'|'.join(SPELL)})('?s)?\b", lambda m: " ".join(m[1]) + ("'s" if m[2] else "")), (r"\bA(?= [A-Z]\b)|(?<=\b[A-Z] )A\b", "eh"), (r"  +", " "))]


def aloud(t, own=None):
    """$49 -> 49 dollars, 24/7 -> 24 7, YC -> Y C, acme.dev -> acme dot dev; "said" in the brief comes first. The words on the screen stay as they are written"""
    for D, f in ((own or {}, re.I), (SAID, 0)):
        for a, b in D.items(): t = re.sub(rf"(?<!\w){re.escape(a)}(?!\w)", lambda m: b, t, flags=f)
    for p, r in RULES: t = p.sub(r, t)
    return t.strip()


def bare(w):
    """a word as it can be compared: small letters, numbers as digits, one spelling"""
    w = re.sub(r"[^a-z0-9]", "", w.lower()); n = NUM.get(w, NUM.get(re.sub(r"(th|ieth)$", lambda m: "y" if m[1] == "ieth" else "", w))); return str(n) if n is not None else re.sub(r"(met|cent|lit|theat)re(s?)$", r"\1er\2", re.sub(r"^(\d+)(st|nd|rd|th)$", r"\1", w))


def spoken(H, a):
    """the recogniser writes figures; this gives what was said, in the form of bare(): 1959 -> 19 59, 316 -> 3 hundred 16, 2.4% -> 2 point 4 percent, 60s -> sixties"""
    def big(n):
        for k, name in ((10**9, "billion"), (10**6, "million"), (1000, "thousand"), (100, "hundred")):
            if n >= k: return big(n // k) + [name] + (big(n % k) if n % k else [])
        return [str(n)]
    out = []
    for s, e, w in H:
        m = re.fullmatch(r"\W*?(\$?)(\d(?:[\d,]*\d)?)(?:\.(\d+))?(%|s)?\W*", w); n = int(m[2].replace(",", "")) if m else 0; c = n % 100
        if not m or bare(w) in a or n < 100 and not (m[1] or m[3] or m[4]): out.append((s, e, w)); continue
        if m[4] == "s" and c >= 20 and c % 10 == 0: p = [str(n // 100)] * (n > 99) + [TENS[c // 10 - 2][:-1] + "ies"]
        elif 1100 <= n < 2100 and not 2000 <= n < 2010 and not m[3] and "," not in m[2]: p = [str(n // 100)] + (["hundred"] if not c else ["oh", str(c)] if c < 10 else [str(c)])
        else: p = big(n) + (["point", *m[3]] if m[3] else []) + ["percent"] * (m[4] == "%") + ["dollars"] * bool(m[1])
        L = np.cumsum([0] + [len(x) + 2 for x in p]) / sum(len(x) + 2 for x in p); out += [(s + (e - s) * float(L[i]), s + (e - s) * float(L[i + 1]), x) for i, x in enumerate(p)]
    J = []
    for q in out:                                                           # "motion studio" is the name motion-studio
        if J and (w := bare(J[-1][2]) + bare(q[2])) in a and bare(q[2]) not in a: J[-1] = (J[-1][0], q[1], w)
        else: J.append(q)
    return J


def align(words, H, dur):
    """times for the words we know, from what the recogniser heard; unknown ones lie between their neighbours in proportion to their length"""
    a = [bare(w) for w in words]; H = spoken(H, a); b = [bare(q[2]) for q in H]; t = [None] * len(words)
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n): t[i + k] = [H[j + k][0], H[j + k][1]]
    heard = sum(q is not None for q in t) / max(1, len(t)); near = difflib.SequenceMatcher(None, "".join(a), "".join(b), autojunk=False).ratio(); heard = max(heard, near if near > .8 else 0); i = 0      # a name in another spelling has the same letters
    while i < len(t):
        if t[i]: i += 1; continue
        j = i
        while j < len(t) and not t[j]: j += 1
        lo = t[i - 1][1] if i else 0; hi = t[j][0] if j < len(t) else dur; L = [len(a[k]) + 2 for k in range(i, j)]; s = sum(L); at = lo
        for k, n in zip(range(i, j), L): t[k] = [at, at + max(.05, (hi - lo)) * n / s]; at = t[k][1]
        i = j
    return t, heard


def breathe(x, ws, T, s):
    """more air after each sentence, let in at the quietest moment there; moves the times in T"""
    f = np.linspace(0, 1, SR // 200)
    for i in range(len(ws) - 2, -1, -1):
        if not s or not re.search(r"[.!?][\"')\u2019\u201d]*$", ws[i]): continue
        a = max(0, int((T[i][1] - .08) * SR)); k = a + int(np.argmin(np.convolve(x[a:int((T[i + 1][0] + .08) * SR)] ** 2, np.ones(SR // 50), "same"))); k = min(max(k, len(f)), len(x) - len(f))
        x = np.concatenate([x[:k - len(f)], x[k - len(f):k] * f[::-1], np.zeros(int(s * SR)), x[k:k + len(f)] * f, x[k + len(f):]])
        for q in T[i + 1:]: q[0] += s; q[1] += s
    return x


def speak(vo, voice, speed, out, air=0, own=None):
    """one scene's words -> wav, words with times, marks"""
    parts = re.split(r"<([\d.]+)>", vo); bits = []; words = []; marks = []; off = 0; good = 0
    for i, p in enumerate(parts):
        if i % 2: bits.append(np.zeros(int(float(p) * SR))); off += float(p); continue
        if not p.strip(): continue
        plain = re.sub(r"\s+", " ", re.sub(r"[*_={}\[\]]|~(?!\d)", "", p)).strip(); ws = plain.split(" "); x, sr = kokoro(aloud(plain.replace("^", ""), own), voice, speed); x = up(trim(np.asarray(x, np.float64), sr), sr); T, ok = align([w.replace("^", "") for w in ws], ears(x), len(x) / SR); good += ok * len(ws); x = breathe(x, ws, T, air)
        for w, (a, b) in zip(ws, T):
            if w.startswith("^"): marks.append(round(off + a, 3))
            words.append([round(off + a, 3), round(off + b, 3), w.replace("^", "")])
        bits.append(x); off += len(x) / SR
    x = np.concatenate(bits); rms = np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) if (np.abs(x) > .02).any() else 1; import soundfile as sf; sf.write(out, (x * .1 / rms).clip(-.98, .98), SR, subtype="PCM_16")
    return {"dur": round(len(x) / SR, 3), "words": words, "marks": marks, "heard": round(good / max(1, len(words)), 2)}


# ---------- a recording ----------
def cut_out(v, spec, d, W, L):
    """the numbered lines of a recording, without long silences and without "um" -> wav, words, and which stretches of the picture belong to them"""
    import clip, soundfile as sf
    m = re.fullmatch(r"\s*(\d+)(?:\s*-\s*(\d+))?\s*", str(spec)) or die(f'"vo": "{spec}" must be line numbers such as "3-5", because the voice is a recording (clip.py {v.name} prints the lines)'); a, b = int(m[1]), int(m[2] or m[1])
    if not 1 <= a <= b <= len(L): die(f'"vo": "{spec}": {v.name} has lines 1 to {len(L)}')
    fill = re.compile(r"^(u+h*m*|e+r+m*|a+h+m*|h+m+)[,.]?$", re.I); keep = [i for i in range(L[a - 1][0], L[b - 1][1] + 1) if not fill.match(W[i][2])]; Wk = [W[i] for i in keep]; runs = clip.spans(Wk, 0, len(Wk) - 1); bits, words, off = [], [], 0
    for s, e, r in runs:
        x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", str(v), "-vn", "-af", "highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(np.float64)
        n = min(480, len(x) // 2); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); bits.append(x); words += [[round(off + Wk[i][0] - s, 3), round(off + Wk[i][1] - s, 3), Wk[i][2]] for i in r]; off += len(x) / SR
    x = np.concatenate(bits); return x, {"dur": round(len(x) / SR, 3), "words": words, "marks": [], "rec": True, "runs": [[round(s, 3), round(e, 3)] for s, e, _ in runs]}


def shows(s): return isinstance(s, dict) and ("talk" in s or bool(s.get("corner")) or any(shows(q) for q in s.get("split", []) if isinstance(q, dict)))


def pictures(v, q, key, out):
    """the frames of the speaker for these words, and where the face is in each stretch"""
    os.environ["OPENCV_LOG_LEVEL"] = "ERROR"; import cv2
    m = probe(v) or die(f"{v.name} has no picture, so the speaker cannot be shown"); w = min(m["w"], 1920) // 2 * 2; h = round(m["h"] * w / m["w"]) // 2 * 2; fps = 30; pad = .6; o = out / f"pic-{key}"; meta = o / "ok.json"
    if meta.exists(): return json.loads(meta.read_text())
    o.mkdir(exist_ok=True); runs = q["runs"]; n = 0; R = []; dw = 640; dh = round(h * dw / w) // 2 * 2; det = cv2.FaceDetectorYN.create(str(HERE / "engine/face.onnx"), "", (dw, dh), .65, .3, 40)
    for i, (s, e) in enumerate(runs):
        a = max(0, s - pad) if not i else s; lead = s - a; z = min(m["dur"], e + pad) if i == len(runs) - 1 else e; want = max(1, round((z - a) * fps))
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{z - a:.3f}", "-i", str(v), "-vf", f"fps={fps},scale={w}:{h}:flags=lanczos", "-frames:v", str(want), "-q:v", "2", str(o / f"r{i}-%05d.jpg")], check=True); F = sorted(o.glob(f"r{i}-*.jpg")); faces = []
        for f in F[::10]:
            _, r = det.detect(cv2.resize(cv2.imread(str(f)), (dw, dh)))
            if r is not None: b = max(r, key=lambda k: k[2] * k[3] * k[-1]); faces.append([(b[0] + b[2] / 2) / dw, (b[1] + b[3] / 2) / dh, b[3] / dh])
        if not i: first = round(lead * fps)
        R.append({"from": n, "to": n + len(F), "face": np.median(faces, 0).round(4).tolist() if faces else None})
        for f in F: n += 1; f.rename(o / f"{n:05}.jpg")
    q = {"dir": f"/p/.cache/voice/{o.name}", "n": n, "w": w, "h": h, "fps": fps, "first": first, "runs": R}; meta.write_text(json.dumps(q)); return q


def make(d):
    f = d / ".cache/voice/brief.json"; B = json.loads((f if f.exists() else d / "brief.json").read_text()); name = B.get("voice") or "clear"; out = d / ".cache/voice"; out.mkdir(parents=True, exist_ok=True); R = {}
    src = beside(d, name)
    if src:
        import clip, soundfile as sf
        W = clip.listen(src, out, None); L = clip.lines(W)
    elif name not in VOICES and not re.fullmatch(r"[a-z]{2}_[a-z]+", str(name)): die(f'no voice "{name}". Use a recording in {d.name}/, or one of: {", ".join(VOICES)}')
    voice, speed, air, _ = VOICES.get(name, (name, 1.0, 0, "")); speed = float(B.get("speed", speed)); own = B.get("said") or {}
    for i, s in enumerate(B["scenes"]):
        if not str(s.get("vo") or "").strip(): continue
        said = aloud(s["vo"], own); key = hashlib.sha256(json.dumps([s["vo"], src and src.stat().st_size, voice, speed, air, 6] + [said] * (not src and said != s["vo"])).encode()).hexdigest()[:16]; wav, meta = out / f"{key}.wav", out / f"{key}.json"
        if not (wav.exists() and meta.exists()):
            if src: x, q = cut_out(src, s["vo"], d, W, L); rms = np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); sf.write(wav, (x * .1 / rms).clip(-.98, .98), SR, subtype="PCM_16"); q["src"] = str(src)
            else: q = speak(s["vo"], voice, speed, wav, air, own)
            meta.write_text(json.dumps(q, ensure_ascii=False))
        q = json.loads(meta.read_text()); q["file"] = str(wav); R[i] = q
        if src and shows(s): q["pic"] = pictures(src, q, key, out)
        elif shows(s): die(f"scene {i + 1}: a speaker can be shown only if the voice is a video of them")
        if q.get("heard", 1) < .7: NOTES.append(f'scene {i + 1}: the voice is hard to understand ({q["heard"]:.0%} of the words); use simpler words, or give a name its sound with "said"')
    (out / "voice.json").write_text(json.dumps({"scenes": R, "notes": NOTES}, ensure_ascii=False)); return R


def heard(d, f):
    """nobody listens before the user does: a recogniser hears the finished sound, and each spoken word must be in it"""
    snd = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); V = d / ".cache/voice"; S = json.loads((V / "voice.json").read_text())["scenes"]; good = total = 0; bad = []
    for i, t in json.loads((V / "at.json").read_text()).items():
        q = S[i]; w = [bare(x[2]) for x in q["words"]]; h = [bare(x[2]) for x in spoken(ears(snd[max(0, int((t - .3) * SR)): int((t + q["dur"] + .4) * SR)]), w)]; n = sum(m.size for m in difflib.SequenceMatcher(None, w, h, autojunk=False).get_matching_blocks()); good += n; total += len(w)
        if len(w) > 3 and n < .6 * len(w): bad.append(f"LOOK  scene {int(i) + 1}: only {n / len(w):.0%} of the words are clear; use shorter sentences and simpler words, or a calmer feel")
    print(f"voice: a listener understands {good / max(1, total):.0%} of the words in the finished film", *bad, sep="\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("film", nargs="?"); p.add_argument("--say"); p.add_argument("--voice", default="clear"); p.add_argument("--list", action="store_true"); p.add_argument("--heard"); a = p.parse_args()
    if a.list: return print("\n".join(f"{k:9} {v[3]}" for k, v in VOICES.items()))
    if a.say: v, sp, air, _ = VOICES.get(a.voice, (a.voice, 1.0, 0, "")); q = speak(a.say, v, sp, a.film or "say.wav", air); return print(json.dumps(q, ensure_ascii=False))
    if a.heard: return heard(Path(a.film).resolve(), a.heard)
    R = make(Path(a.film or p.error("say which film")).resolve()); print(f'voice: {len(R)} scenes, {sum(q["dur"] for q in R.values()):.1f} s of speech'); [print("LOOK ", n) for n in NOTES]


if __name__ == "__main__": main()
