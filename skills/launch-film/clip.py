#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["faster-whisper", "numpy", "opencv-python-headless", "pillow"]
# ///
"""Short clips from a long recording. The script listens, cuts, frames, captions and checks; you only choose the lines.

  clip.py talk.mp4                         listens once and prints the talk as numbered lines
  clip.py talk.mp4 12-19 44-51:"Why it failed"      makes one clip for each choice, in talk-clips/; a title is shown for the first seconds
Options: --size 9:16|1:1|16:9   --fit (whole picture on a soft ground, for slides and screens)   --plain (no captions)   --accent #FFD84D   --lang en"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE / "engine"))
from far import far, far_host, leave

SIZES = {"9:16": (1080, 1920), "1:1": (1080, 1080), "4:5": (1080, 1350), "16:9": (1920, 1080)}
die = lambda m: sys.exit(f"clip.py: {m}")
cores = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 4


def probe(f):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(f)], capture_output=True, text=True).stdout or "{}"); v = next((s for s in j.get("streams", []) if s["codec_type"] == "video"), None)
    if not v or not any(s["codec_type"] == "audio" for s in j["streams"]): die(f"{f} needs a picture and a sound")
    n, k = map(int, v["avg_frame_rate"].split("/")); w, h = v["width"], v["height"]
    if abs(int(next((s["rotation"] for s in v.get("side_data_list", []) if "rotation" in s), 0))) % 180 == 90: w, h = h, w
    return {"w": w, "h": h, "dur": float(j["format"]["duration"]), "fps": min(60, n / max(k, 1))}


def loud(e):
    """integrated loudness out of what ffmpeg's ebur128 printed"""
    return float(re.search(r"I:\s+(-?[\d.]+)", e[e.rfind("Summary"):])[1])


def listen(v, d, lang):
    """[[start, end, word], ...], kept in words.json so a talk is heard once"""
    f = d / "words.json"
    if f.exists(): return json.loads(f.read_text())
    os.environ.setdefault("HF_HUB_VERBOSITY", "error"); import numpy as np; from faster_whisper import BatchedInferencePipeline, WhisperModel
    snd = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(v), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    m = BatchedInferencePipeline(WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=max(2, min(32, cores * 3 // 4))))
    seg, info = m.transcribe(snd, batch_size=16, word_timestamps=True, vad_filter=True, beam_size=1, language=lang); W = []
    for w in (w for s in seg for w in s.words if w.word.strip()):
        if W and re.match(r"[-'’%.,]", w.word): W[-1][1:] = [round(w.end, 2), W[-1][2] + w.word.strip()]          # "world" "-class" is one word
        else: W.append([round(w.start, 2), round(w.end, 2), w.word.strip()])
    if not W: die("no speech found")
    f.write_text(json.dumps(W, ensure_ascii=False)); return W


def lines(W):
    """[(first word, last word)]: sentences; a long breath also ends a line"""
    out, a = [], 0
    for i, (s, e, w) in enumerate(W):
        gap = W[i + 1][0] - e if i + 1 < len(W) else 99; n = i - a + 1
        if re.search(r"[.?!…]['\"”’)]*$", w) and n >= 3 or gap > 1.2 or n >= 32 and (gap > .3 or w.endswith(",")) or n >= 46: out.append((a, i)); a = i + 1
    return out


WEAK = {"so", "and", "but", "um", "uh", "like", "well", "okay", "ok", "now", "right", "yeah", "because", "or"}


def spans(W, a, b):
    """the stretches to keep: long silences go, a weak first word goes, no word is cut"""
    while b - a > 6 and re.sub(r"\W", "", W[a][2]).lower() in WEAK: a += 1
    keep, run = [], [a]
    for i in range(a + 1, b + 1):
        if W[i][0] - W[i - 1][1] > .6: keep.append(run); run = []
        run.append(i)
    keep.append(run); out = []
    for r in keep:
        lo = W[r[0] - 1][1] + .02 if r[0] else 0; hi = W[r[-1] + 1][0] - .02 if r[-1] + 1 < len(W) else W[r[-1]][1] + 1
        out.append((max(0, lo, W[r[0]][0] - .12), max(W[r[-1]][1], min(hi, W[r[-1]][1] + (.18 if r is not keep[-1] else .4))), r))
    return out


def speaker(there, cut):
    """there: the faces [(face, x)] of each quarter second. Which one to follow: the one whose mouth moves. -> its x or None, and if the person changed"""
    talks = lambda t, i, a=12, b=13: sum(t["moves"].get(j, 0) for j in range(3 * i - a, 3 * i + b)) / (a + b); xs, new, who, lost = [], [], None, 0
    for i, q in enumerate(there):
        faces = [t for t, _ in q]; here = any(t is who for t in faces); lost = 0 if here else lost + 1; was = who
        if faces and (cut[i] or who is None or lost > 3): who = max(faces, key=lambda t: (talks(t, i, 0, 36) + .3) * t["size"] ** .5)      # the first choice looks three seconds ahead
        elif here and talks(best := max(faces, key=lambda t: talks(t, i)), i) > 1.5 * talks(who, i) + 1.2: who = best      # measured on an interview: a speaker 2 to 6, a listener 0.2 to 2
        new.append(who is not was); xs.append(next((x for t, x in q if t is who), None))
    return xs, new


def follow(v, m, sp, cw):
    """for each span the crop centre over time [(t, x, hard)], and how often a face was found. Of several faces it follows the one whose mouth moves"""
    os.environ["OPENCV_LOG_LEVEL"] = "ERROR"; import cv2, numpy as np
    w = 640; h = round(m["h"] * w / m["w"]) // 2 * 2; det = cv2.FaceDetectorYN.create(str(HERE / "engine/face.onnx"), "", (w, h), .65, .3, 40); paths, seen, total = [], 0, 0; half = cw / m["w"] / 2
    def moved(a, b, at, r): x, y, r = int(at[0]), int(at[1]), max(4, int(r)); q = np.s_[max(0, y - r):y + r, max(0, x - r):x + r]; return float(np.abs(a[q].astype(int) - b[q]).mean()) if a[q].size else 0.0
    for s, e, _ in sp:
        ff = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", str(v), "-vf", f"fps=12,scale={w}:{h}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); cut, there, live, prev, old, k = [], [], [], None, None, 0
        while len(b := ff.stdout.read(w * h * 3)) == w * h * 3:              # there: the faces of each quarter second; a face keeps how much its mouth moves in each frame, more than the rest of it
            f = np.frombuffer(b, "u1").reshape(h, w, 3); grey = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
            if k % 3 == 0:
                g = cv2.resize(f, (64, 36)).astype(int); c = prev is not None and np.abs(g - prev).mean() > 30; prev = g; cut.append(c); total += 1; _, q = det.detect(f); q = [] if q is None else [r for r in q if r[2] * r[3] > .3 * max(z[2] * z[3] for z in q)]; seen += bool(len(q)); there.append([])
                if c: live, old = [], None
                for r in q:
                    x = float((r[0] + r[2] / 2) / w); face = next((t for t in live if abs(t["x"] - x) < .08), None)
                    if face is None: face = {"moves": {}}; live.append(face)
                    face |= {"x": x, "size": float(r[2] * r[3] * r[-1]), "mouth": (r[10:14:2].mean(), r[11:14:2].mean()), "bridge": (r[4:9:2].mean(), r[5:10:2].mean()), "r": r[2] * .2}; there[-1].append((face, x))
            if old is not None:
                for t, _ in there[-1]: t["moves"][k] = max(0.0, moved(grey, old, t["mouth"], t["r"]) - moved(grey, old, t["bridge"], t["r"]))
            old = grey; k += 1
        ff.wait(); xs, new = speaker(there, cut)
        cam = next((x for x in xs if x is not None), .5); path = [(0.0, cam, True)]; away = 0
        for i, x in enumerate(xs):                                          # the camera stays still until the face has really moved
            if (cut[i] or new[i]) and i: nxt = next((q for q in xs[i:i + 6] if q is not None), .5); cam = nxt; path.append((i / 4, cam, True)); away = 0; continue
            if x is None: continue
            away = away + 1 if abs(x - cam) > .055 else 0
            if away >= 3: cam = float(np.median([q for q in xs[i - 2:i + 1] if q is not None])); path.append(((i - 1) / 4, cam, False)); away = 0
        paths.append([(t, min(1 - half, max(half, x)), hard) for t, x, hard in path])
    return paths, seen / max(1, total)


def centre(path, t):
    x = path[0][1]
    for at, to, hard in path[1:]:
        if t < at: break
        p = 1 if hard else min(1, (t - at) / .55); p = p * p * (3 - 2 * p); x += (to - x) * p
    return x


ASS = 1.35                                                                 # the subtitle renderer counts a size as this font's full line height, not as its em


def captions(W, sp, size, accent, title, f):
    """up to three words at a time, the spoken one in colour; a title stands in a box for the first seconds"""
    from PIL import ImageFont
    w, h = size; off, T = 0, []; tall = h > w * 1.2; k = min(w, h * 9 / 16 if h > w else h) / 1080; wide = lambda s, px: ImageFont.truetype(str(HERE / "engine/fonts/GeistCaption.ttf"), 100).getlength(s) * px / 100
    for s, e, r in sp: T += [[max(0, off + W[i][0] - s - .04), off + W[i][1] - s, W[i][2]] for i in r]; off += e - s
    for p, q in zip(T, T[1:]): q[0] = max(q[0], p[0] + .04)                                                        # each word starts after the one before it, so two captions never show together
    cards, cur = [], []; fs = round((112 if tall else 92) * k)
    for i, q in enumerate(T):
        cur.append(i); nx = T[i + 1] if i + 1 < len(T) else None
        if not nx or len(cur) == 3 or wide(" ".join(T[j][2] for j in cur) + " " + nx[2], fs) > w * .84 or re.search(r"[.?!,;:]$", q[2]) or nx[0] - q[1] > .35: cards.append(cur); cur = []
    col = "&H00%s%s%s&" % (accent[5:7], accent[3:5], accent[1:3]); y = round(h * (.7 if tall else .84)); ts = lambda t: f"{int(t // 3600)}:{int(t // 60 % 60):02}:{t % 60:05.2f}"; esc = lambda s: s.replace("\\", "").replace("{", "(").replace("}", ")"); L = []
    for card in cards:
        size1 = min(1, w * .9 / wide(" ".join(T[j][2] for j in card), fs)); s1 = "" if size1 == 1 else f"\\fs{fs * size1 * ASS:.0f}"
        for i in card:
            a, z = T[i][0], min(T[i + 1][0] if i + 1 < len(T) else off, max(T[i][1], T[i][0]) + .5)
            pop = r"\fscx88\fscy88\t(0,90,\fscx100\fscy100)" if i == card[0] else ""; L.append(f"Dialogue: 0,{ts(a)},{ts(z)},C,,0,0,0,,{{\\an5\\pos({w // 2},{y}){s1}{pop}}}" + " ".join(f"{{\\c{col}}}{esc(T[j][2])}{{\\c&H00FFFFFF&}}" if j == i else esc(T[j][2]) for j in card))
    if title:
        px = round(70 * k)
        def wrap(most, rows=()):
            for x in esc(title).split(): rows = (*rows[:-1], rows[-1] + " " + x) if rows and wide(rows[-1] + " " + x, px) <= most else (*rows, x)
            return rows[:3]
        most = w * .76; rows = wrap(most)
        while len(wrap(most * .96)) == len(rows) and most > w * .2: most *= .96                                      # lines of about the same length, no lonely last word
        rows = wrap(most); bw, bh = max(wide(r, px) for r in rows) + 72 * k, len(rows) * px * 1.16 + 44 * k; x0, y0 = (w - bw) / 2, h * (.13 if tall else .07); r = 26 * k; c = r * .45; end = f"{ts(.1)},{ts(min(4, off))}"
        L.append(f"Dialogue: 1,{end},B,,0,0,0,,{{\\an7\\pos({x0:.0f},{y0:.0f})\\fad(140,180)\\p1}}m {r:.0f} 0 l {bw - r:.0f} 0 b {bw - c:.0f} 0 {bw:.0f} {c:.0f} {bw:.0f} {r:.0f} l {bw:.0f} {bh - r:.0f} b {bw:.0f} {bh - c:.0f} {bw - c:.0f} {bh:.0f} {bw - r:.0f} {bh:.0f} l {r:.0f} {bh:.0f} b {c:.0f} {bh:.0f} 0 {bh - c:.0f} 0 {bh - r:.0f} l 0 {r:.0f} b 0 {c:.0f} {c:.0f} 0 {r:.0f} 0")
        L += [f"Dialogue: 2,{end},B,,0,0,0,,{{\\an5\\pos({w // 2},{y0 + 22 * k + (i + .5) * px * 1.16:.0f})\\fad(140,180)\\c&H00101010&\\fs{px * ASS:.0f}}}{x}" for i, x in enumerate(rows)]
    f.write_text(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {w}\nPlayResY: {h}\nWrapStyle: 2\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Spacing\nStyle: C,Geist Caption,{fs * ASS:.0f},&H00FFFFFF,&H00101010,&H90000000,0,1,{5.5 * k:.1f},{2.5 * k:.1f},5,60,60,60,{-1.5 * k:.1f}\nStyle: B,Geist Caption,{fs * ASS:.0f},&H00FFFFFF,&H00101010,&H90000000,0,1,0,0,5,0,0,0,{-1 * k:.1f}\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n" + "\n".join(L) + "\n", encoding="utf-8"); return off


def make(job):
    v, m, W, a, b, title, d, size, fit, plain, accent, no = job; os.environ["OPENCV_LOG_LEVEL"] = "ERROR"; import cv2, numpy as np
    sp = spans(W, a, b); w, h = size; fps = m["fps"]; note = []; cw = min(m["w"], m["h"] * w / h); wide = m["w"] / m["h"] > w / h * 1.05; paths, faces = follow(v, m, sp, cw) if wide and not fit else ([[(0, .5, True)]] * len(sp), 1)
    if wide and not fit and faces < .3: fit = True; note.append("few faces: shown whole, on a soft ground")
    name = f"{no:02}-{re.sub(r'[^a-z0-9]+', '-', (title or ' '.join(q[2] for q in W[a:a + 5])).lower()).strip('-')[:44]}"; out = d / f"{name}.mp4"; tmp = d / ".cache"; tmp.mkdir(exist_ok=True); ass, wav = tmp / f"{name}.ass", tmp / f"{name}.wav"; dur = captions(W, sp, size, accent, title, ass)
    snd = [np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", str(v), "-vn", "-ac", "2", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy() for s, e, _ in sp]
    for x in snd: n = min(480, len(x) // 2); x[:n] *= np.linspace(0, 1, n)[:, None]; x[-n:] *= np.linspace(1, 0, n)[:, None]                                       # 10 ms at each joint: no clicks
    pcm = np.concatenate(snd).tobytes(); raw = ["ffmpeg", "-hide_banner", "-nostdin", "-y", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", "-af"]; gain = 0
    for _ in range(2): e = subprocess.run([*raw, f"highpass=f=70,volume={gain:.2f}dB,alimiter=limit=-1.8dB:level=false,ebur128", "-f", "null", "-"], input=pcm, capture_output=True).stderr.decode(); gain += max(-30, min(30, -14 - loud(e)))                    # the limiter takes a little away, so measure twice
    subprocess.run([*raw, f"highpass=f=70,volume={gain:.2f}dB,alimiter=limit=-1.8dB:level=false", "-ar", "48000", str(wav)], input=pcm, check=True, capture_output=True)
    vf = "null" if plain else f"subtitles={ass}:fontsdir={HERE / 'engine/fonts'}"; ff = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", f"{fps:.5f}", "-i", "-", "-i", str(wav), "-vf", vf + ",scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    H = min(m["h"], 1920) // 2 * 2; Wd = round(m["w"] * H / m["h"]) // 2 * 2; total = 0
    for (s, e, _), path in zip(sp, paths):
        dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", str(v), "-vf", f"fps={fps:.5f},scale={Wd}:{H}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); k = 0; want = round((e - s) * fps); f = None
        while k < want:
            raw = dec.stdout.read(Wd * H * 3)
            if len(raw) == Wd * H * 3: f = np.frombuffer(raw, "u1").reshape(H, Wd, 3)
            elif f is None: break                                           # a missing last frame repeats the one before: sound and picture stay together
            if fit and wide:
                hh = round(w * H / Wd) // 2 * 2; g = cv2.resize(f, (w // 8, h // 8), interpolation=cv2.INTER_AREA); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), 14), (w, h)); o = (g * .55).astype("u1"); y = (h - hh) // 2 - (h // 14 if h > w else 0); o[y:y + hh] = cv2.resize(f, (w, hh), interpolation=cv2.INTER_AREA if Wd > w else cv2.INTER_CUBIC)
            else: c = round(H * w / h) if wide else Wd; hh = H if wide else min(H, round(Wd * h / w)); x = round(min(Wd - c, max(0, centre(path, k / fps) * Wd - c / 2))); y = (H - hh) // 3; o = cv2.resize(f[y:y + hh, x:x + c], (w, h), interpolation=cv2.INTER_CUBIC if c < w else cv2.INTER_AREA)
            ff.stdin.write(o.tobytes()); k += 1; total += 1
        dec.kill(); dec.wait()
    ff.stdin.close()
    if ff.wait(): return f"{out.name}: ffmpeg could not write it", None
    got = float(json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_format", "-of", "json", str(out)], capture_output=True, text=True).stdout)["format"]["duration"]); e = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(out), "-vf", "blackdetect=d=.5,freezedetect=n=-60dB:d=4", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; lu = loud(e)
    if abs(got - dur) > .3: note.append(f"{got:.1f} s long, planned {dur:.1f}")
    if not -16.5 < lu < -12: note.append(f"loudness {lu:.0f} LUFS")
    if "black_start" in e: note.append("a black stretch")
    if not 12 <= dur <= 95: note.append("best clips are 15 to 60 s")
    return f'{out.name}  {got:.1f} s, {len(sp) - 1} silences cut, {lu:.1f} LUFS' + (f", face in {faces:.0%}" if wide and not fit else "") + "".join(f"\nLOOK  {x}" for x in note), str(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("video"); p.add_argument("pick", nargs="*"); p.add_argument("--size", default="9:16", choices=SIZES); p.add_argument("--fit", action="store_true"); p.add_argument("--plain", action="store_true"); p.add_argument("--accent", default="#FFD84D"); p.add_argument("--lang"); p.add_argument("--here", action="store_true"); p.add_argument("--dir"); a = p.parse_args()
    v = Path(a.video).expanduser().resolve(); d = Path(a.dir).resolve() if a.dir else v.parent / f"{v.stem}-clips"; host = "" if a.here else far_host()
    if not v.is_file(): die(f"no file {a.video}")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", a.accent): die("--accent must be like #FFD84D")
    if host: src = "source" + v.suffix.lower(); rest = [f"{d.name}/{src}" if x == a.video else x for x in sys.argv[1:] if x != "--here"]; sys.exit(far(host, "clip.py", [*rest, "--dir", d.name], d, [(v, src)]))
    d.mkdir(parents=True, exist_ok=True); m = probe(v); W = listen(v, d, a.lang); S = lines(W)
    if not a.pick:
        print(f"{m['dur'] / 60:.0f} minutes, {len(S)} lines. Choose with numbers, for example: clip.py VIDEO 12-19 40-47"); [print(f"{i} {int(W[x][0] // 60)}:{int(W[x][0] % 60):02} " + " ".join(q[2] for q in W[x:y + 1])) for i, (x, y) in enumerate(S, 1)]; return
    jobs = []
    for i, q in enumerate(a.pick, 1):
        r = re.fullmatch(r"(\d+)(?:-(\d+))?(?::(.*))?", q)
        if not r or not 1 <= int(r[1]) <= int(r[2] or r[1]) <= len(S): die(f'"{q}" is not a choice like 12-19 or 12-19:Title (lines 1 to {len(S)})')
        jobs.append((v, m, W, S[int(r[1]) - 1][0], S[int(r[2] or r[1]) - 1][1], r[3], d, SIZES[a.size], a.fit, a.plain, a.accent, i))
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max(1, min(len(jobs), cores // 6 or 1)), initializer=leave) as ex: res = list(ex.map(make, jobs))
    print("\n".join(r[0] for r in res)); ok = [r[1] for r in res if r[1]]
    from PIL import Image
    import io
    rows = [[Image.open(io.BytesIO(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=-2:360", "-c:v", "mjpeg", "-f", "image2pipe", "-"], capture_output=True).stdout)) for t in (.3, *[float(probe(f)["dur"]) * k for k in (.25, .5, .75, .97)])] for f in ok]
    if rows: w, h = rows[0][0].size; sh = Image.new("RGB", (5 * (w + 6), len(rows) * (h + 6)), (24, 24, 27)); [sh.paste(im, (x * (w + 6), y * (h + 6))) for y, r in enumerate(rows) for x, im in enumerate(r)]; sh.save(d / "clips.jpg", quality=88); print("clips.jpg shows five moments of each clip")


if __name__ == "__main__": main()
