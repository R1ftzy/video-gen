#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pillow", "onnxruntime", "opencv-python-headless"]
# ///
"""Draw pictures from words on this machine's processor: one style for the film, the same characters in every picture,
a depth map for each picture, cut-out poses of the characters. No service, no key, no language model.

  draw.py FILM                                        what the brief needs (launch.py calls this)
  draw.py --say "a fox in the snow" --style ink a.jpg one picture, to try a style
  draw.py --setup [--move]                            build the program and fetch the models (12 GB, once for each machine; --move: 12 GB more, for live pictures)
  draw.py --list                                      the styles

FLUX.2 klein 4B (Apache-2.0) in stable-diffusion.cpp (MIT); depth by Depth Anything V2 Small (Apache-2.0); movement by Wan2.2 TI2V 5B with FastWan (Apache-2.0)."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "engine"))
from far import far, far_host

HOME = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "launch-film/draw"
SD = "400a53052b71177602590abfb33f8a39829d7d0a"                             # the version that was tested
HF = "https://huggingface.co/"
MODELS = {"klein.gguf": HF + "unsloth/FLUX.2-klein-4B-GGUF/resolve/main/flux-2-klein-4b-BF16.gguf", "words.gguf": HF + "unsloth/Qwen3-4B-GGUF/resolve/main/Qwen3-4B-Q8_0.gguf",
          "vae.safetensors": HF + "black-forest-labs/FLUX.2-klein-4B/resolve/main/vae/diffusion_pytorch_model.safetensors", "depth.onnx": HF + "onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx"}
MOVE = {"move.gguf": HF + "QuantStack/Wan2.2-TI2V-5B-GGUF/resolve/main/Wan2.2-TI2V-5B-Q8_0.gguf", "fast/fast.safetensors": HF + "Kijai/WanVideo_comfy/resolve/main/FastWan/Wan2_2_5B_FastWanFullAttn_lora_rank_128_bf16.safetensors",
        "move-words.gguf": HF + "city96/umt5-xxl-encoder-gguf/resolve/main/umt5-xxl-encoder-Q8_0.gguf", "move-tae.safetensors": "https://github.com/madebyollin/taehv/raw/refs/heads/main/safetensors/taew2_2.safetensors"}
STYLES = {
    "storybook": "flat gouache storybook illustration, soft grain, warm light, clean shapes",
    "paper": "layered paper cut-out diorama, matte coloured paper, soft shadows between the layers",
    "ink": "black ink and wash drawing on cream paper, loose brush lines, one red accent",
    "clay": "stop-motion clay figures in a miniature set, soft studio light, visible fingerprints",
    "anime": "hand-painted animation background, tall detailed clouds, clear light, cel-shaded figures",
    "comic": "bold comic book panel, thick ink outlines, halftone shading, strong flat colours",
    "noir": "black and white graphic novel, hard shadows, high contrast, one small light",
    "watercolor": "loose watercolour, white paper showing through, soft wet edges",
    "toy": "cute 3D render, soft matte plastic toys, rounded shapes, gentle studio light, shallow depth of field",
    "iso": "isometric miniature diorama, clean 3D render, soft light, plain background",
    "oil": "oil painting, thick visible brush strokes, dramatic light",
    "retro": "1960s screen print poster, few flat colours, rough print texture",
    "pencil": "coloured pencil drawing on textured paper, visible strokes",
    "film": "cinematic film still, 35 mm, natural light, shallow depth of field",
}
SIZES = {"wide": (1344, 768), "tall": (768, 1344), "square": (1024, 1024), "card": (1152, 768), "pose": (768, 768)}
NOTES = []
key = lambda *a: hashlib.sha256(json.dumps(a).encode()).hexdigest()[:12]


def setup(move=False):
    """builds the program from its source and fetches the models, all in one folder"""
    m = HOME / "models"; m.mkdir(parents=True, exist_ok=True); src = HOME / "src"; need = {**MODELS, **(MOVE if move else {})}
    def get(q):
        f = m / q[0]; f.parent.mkdir(exist_ok=True)
        if not f.exists(): subprocess.run(["curl", "-fsSL", "--retry", "5", "-C", "-", "-o", f"{f}.part", q[1]], check=True); Path(f"{f}.part").replace(f)
        print("ready", q[0], flush=True)
    with ThreadPoolExecutor(4) as ex: list(ex.map(get, need.items()))
    if not (HOME / "sd").exists():
        run = lambda *c, **k: subprocess.run(c, check=True, **k); tool = lambda n, *a: run(os.environ.get("UV") or "uv", "tool", "run", "--from", n, n, *a, stdout=subprocess.DEVNULL)
        if not src.exists(): run("git", "init", "-q", str(src)); run("git", "-C", str(src), "fetch", "-q", "--depth", "1", "https://github.com/leejet/stable-diffusion.cpp", SD); run("git", "-C", str(src), "checkout", "-q", SD); run("git", "-C", str(src), "submodule", "update", "-q", "--init", "--recursive", "--depth", "1")
        tool("cmake", "-S", str(src), "-B", str(src / "build"), "-DCMAKE_BUILD_TYPE=Release", "-DGGML_NATIVE=ON"); tool("cmake", "--build", str(src / "build"), "--target", "sd-cli", "-j", str(os.cpu_count() or 4))
        (src / "build/bin/sd-cli").rename(HOME / "sd")
    print("the picture model is ready in", HOME)


def paint(prompt, w, h, out, refs=(), seed=7, threads=8):
    """one picture; out is written only when it is complete"""
    if out.exists(): return out
    out.parent.mkdir(parents=True, exist_ok=True); tmp = out.with_suffix(".part.png"); t = time.time()
    r = subprocess.run([HOME / "sd", "--diffusion-model", HOME / "models/klein.gguf", "--vae", HOME / "models/vae.safetensors", "--llm", HOME / "models/words.gguf", "--cfg-scale", "1", "--steps", "4", "-t", str(threads), "-W", str(w), "-H", str(h), "-s", str(seed), "-p", prompt, "-o", tmp, *(x for q in refs for x in ("-r", q))], capture_output=True, text=True, errors="replace")
    if r.returncode or not tmp.exists(): raise RuntimeError("the picture was not drawn: " + " ".join((r.stderr + r.stdout).split()[-40:]))
    from PIL import Image; from broll import unframe
    with Image.open(tmp) as im: cut = unframe(im); cut is im or cut.save(tmp)      # the model sometimes draws a margin of paper
    tmp.replace(out); print(f"drawn in {time.time() - t:.0f} s: {prompt[:90]}", file=sys.stderr, flush=True); return out


_net = None
def depth(src, out):
    """near = white. Edges follow the picture; near things are a little larger, so that their rim moves with them"""
    global _net
    if out.exists(): return out
    import cv2, numpy as np, onnxruntime as ort
    if _net is None: o = ort.SessionOptions(); o.intra_op_num_threads = min(16, os.cpu_count() or 4); _net = ort.InferenceSession(str(HOME / "models/depth.onnx"), o, providers=["CPUExecutionProvider"])
    im = cv2.imread(str(src)); h, w = im.shape[:2]; k = 518 / min(h, w); sz = (round(w * k / 14) * 14, round(h * k / 14) * 14); x = cv2.resize(im, sz, interpolation=cv2.INTER_AREA)[:, :, ::-1].astype(np.float32) / 255
    d = _net.run(None, {_net.get_inputs()[0].name: ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32)})[0].squeeze(); lo, hi = np.percentile(d, [1, 99]); d = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1).astype(np.float32)
    W = 1280 if w >= h else round(1280 * w / h); H = round(W * h / w); d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC); g = cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    box = lambda q, r=9: cv2.boxFilter(q, -1, (2 * r + 1, 2 * r + 1)); mg, md = box(g), box(d); a = (box(g * d) - mg * md) / (box(g * g) - mg * mg + 1e-4); d = box(a) * g + box(md - a * mg)             # guided filter
    d = cv2.GaussianBlur(cv2.dilate(np.clip(d, 0, 1), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))), (0, 0), 1.6); out.parent.mkdir(parents=True, exist_ok=True); cv2.imwrite(str(out), (d * 255).round().astype(np.uint8)); return out


def finish(png, jpg, W, H):
    """the size of the frame, with a little crispness back"""
    from PIL import Image, ImageFilter
    if not jpg.exists():
        im = Image.open(png).convert("RGB"); k = max(W / im.width, H / im.height, 1); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2)); jpg.parent.mkdir(parents=True, exist_ok=True); im.save(jpg, quality=92, subsampling=0)
    return jpg


def cutout(png, out):
    """a figure on a green ground becomes a figure on nothing; the green that shines on its edges goes too"""
    import cv2, numpy as np
    if out.exists(): return out
    a = cv2.imread(str(png)).astype(np.float32); b, g, r = a[..., 0], a[..., 1], a[..., 2]; over = g - np.maximum(r, b); rim = np.concatenate([over[:12].ravel(), over[-12:].ravel(), over[:, :12].ravel(), over[:, -12:].ravel()]); full = float(np.median(rim))
    if full < 60: raise RuntimeError("the ground of a pose is not green")
    al = 1 - np.clip((over - .12 * full) / (.55 * full), 0, 1)
    _, lab = cv2.connectedComponents((over > .55 * full).astype(np.uint8)); edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); ground = np.isin(lab, edge[edge > 0]) | (over > .85 * full); near = cv2.dilate(ground.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; al[~near] = 1          # a green figure stays solid: only the rim beside the ground is soft
    al = cv2.GaussianBlur(al, (0, 0), .7); n, lab, st, _ = cv2.connectedComponentsWithStats((al > .5).astype(np.uint8)); big = st[1:, 4].max() if n > 1 else 0
    for i in range(1, n):
        if st[i, 4] < .004 * big: al[lab == i] = 0                          # crumbs
    a[..., 1] = np.where(near, np.minimum(g, np.maximum(r, b) + .06 * np.abs(r - b)), g); ys, xs = np.where(al > .05); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; out.parent.mkdir(parents=True, exist_ok=True); cv2.imwrite(str(out), np.dstack([a, al * 255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8)); return out


def animate(png, words, out, n, W, H, threads):
    """out/00001.jpg ...: the drawing moves. n frames, made to be shown 12 in a second as in a drawn film; the first one is the drawing itself"""
    if (out / "ready").exists(): return
    import cv2
    from PIL import Image
    w, h = (832, 480) if W > 1.2 * H else (480, 832) if H > 1.05 * W else (640, 640); im = Image.open(png).convert("RGB"); k = max(w / im.width, h / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); x, y = (im.width - w) // 2, (im.height - h) // 2
    out.mkdir(parents=True, exist_ok=True); im.crop((x, y, x + w, y + h)).save(out / "start.png"); m, avi, t = HOME / "models", out / "move.avi", time.time()
    r = subprocess.run([HOME / "sd", "-M", "vid_gen", "--diffusion-model", m / "move.gguf", "--t5xxl", m / "move-words.gguf", "--tae", m / "move-tae.safetensors", "--lora-model-dir", m / "fast", "-i", out / "start.png", "-p", f"{words} <lora:fast:0.7>", "--sampling-method", "euler", "--steps", "6", "--cfg-scale", "1", "--flow-shift", "5", "-W", str(w), "-H", str(h), "--video-frames", str(n), "--fps", "24", "-t", str(threads), "-s", "7", "-o", avi], capture_output=True, text=True, errors="replace")
    v = cv2.VideoCapture(str(avi)); i = 0; k = max(W / w, H / h)
    while (q := v.read())[0]: i += 1; f = cv2.resize(q[1], (round(w * k), round(h * k)), interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(str(out / f"{i:05d}.jpg"), cv2.addWeighted(f, 1.45, cv2.GaussianBlur(f, (0, 0), 1.8), -.45, 0), [cv2.IMWRITE_JPEG_QUALITY, 89])
    if i < .8 * n: raise RuntimeError("the picture did not move: " + " ".join((r.stderr + r.stdout).split()[-40:]))
    avi.unlink(); (out / "ready").write_text(f"{i} {w} {h}"); print(f"moves, {time.time() - t:.0f} s: {words[:90]}", file=sys.stderr, flush=True)


def make(d, J):
    """J: {style, cast {name: looks}, seed, size [W, H], items [{id, text, kind, take}], live [{id, words, n}]} -> {id: {file, depth, w, h, live {words: {dir, n, w, h}}}}"""
    from PIL import Image
    style = STYLES.get(J.get("style") or "storybook", J.get("style")); cast = J.get("cast") or {}; seed = J.get("seed", 7); C = d / ".cache/draw"; W, H = J["size"]; cores = os.cpu_count() or 4; n = 2 if cores >= 48 else 1; th = max(2, (cores - 4) // n)
    if not (HOME / "sd").exists() or not (HOME / "models/klein.gguf").exists(): sys.exit("draw.py: this machine has no picture model yet. Run once: draw.py --setup (12 GB)")
    who = lambda t: [x for x in cast if re.search(rf"\b{re.escape(x)}\b", t)]; used = {x for q in J["items"] for x in who(q["text"])}
    look = {x: f"{x}, {cast[x]}. Full body, standing, front view, centred, the whole figure is visible, on a plain solid pure green #00FF00 background, no shadow. {style}" for x in used}
    def sheet(x):
        big = paint(look[x], 768, 1024, C / f"cast-{key(look[x], seed)}.png", seed=seed, threads=th); small = big.with_suffix(".ref.jpg")
        if not small.exists(): im = Image.open(big).convert("RGB"); im.thumbnail((512, 512), Image.LANCZOS); im.save(small, quality=95)
        return x, small
    def draw(q):
        t = q["text"].strip().rstrip("."); in_it = who(t); kind = q.get("kind", "full"); w, h = SIZES[("wide" if W > 1.2 * H else "tall" if H > 1.05 * W else "square") if kind == "full" else kind]
        intro = " ".join(f"Image {i + 1} shows {x}: {cast[x]}. {x} must look exactly the same as in image {i + 1}." for i, x in enumerate(in_it))
        p = f"{intro} {t}. " + (f"Full body, the whole figure is visible, centred, on a plain solid pure green #00FF00 background, no shadow. {style}" if kind == "pose" else f"{style}. Clear foreground, middle ground and background."); p = p.strip(); k = key(p, w, h, seed + 101 * (int(q.get("take", 1)) - 1), [look[x] for x in in_it])
        png = paint(p + ("" if kind == "pose" else " The picture fills the whole frame to its edges: no border, no paper margin, no writing."), w, h, C / f"{k}.png", [sheets[x] for x in in_it], seed + 101 * (int(q.get("take", 1)) - 1), th); slug = "-".join(re.findall(r"[a-z0-9]+", t.lower())[:6])
        if kind == "pose": f = cutout(png, d / f"pictures/{slug}-{k[:6]}.png"); w, h = Image.open(f).size; return q["id"], {"file": str(f.relative_to(d)), "w": w, "h": h}
        f = finish(png, d / f"pictures/{slug}-{k[:6]}.jpg", W if kind == "full" else 0, H if kind == "full" else 0); w, h = Image.open(f).size; return q["id"], {"file": str(f.relative_to(d)), "w": w, "h": h, "raw": png.name}
    def move(q):
        r = R[q["id"]]; t = q["words"]
        for x in who(t): t = re.sub(rf"\b{re.escape(x)}\b", cast[x], t)       # the model that moves things does not know the names
        f = C / f"live-{key(r['raw'], t, q['n'], W, H, 1)}"; animate(C / r["raw"], f"{t}. {style}", f, q["n"], W, H, th); i, w, h = map(int, (f / "ready").read_text().split()); r.setdefault("live", {})[q["words"]] = {"dir": str(f.relative_to(d)), "n": i, "w": w, "h": h}
    with ThreadPoolExecutor(n) as ex:
        sheets = dict(ex.map(sheet, sorted(used))); R = dict(ex.map(draw, J["items"])); L = J.get("live") or []
        if L and not all((HOME / "models" / x).exists() for x in MOVE): print("LOOK  this machine has no model for live pictures, so they stay still. Run once: draw.py --setup --move (12 GB)")
        else: list(ex.map(move, L))
    return R


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("film", nargs="?"); p.add_argument("--say"); p.add_argument("--style", default="storybook"); p.add_argument("--setup", action="store_true"); p.add_argument("--move", action="store_true", help="with --setup: also the model that makes drawings move (12 GB more)"); p.add_argument("--list", action="store_true"); p.add_argument("--here", action="store_true", help="work on this machine, not on the host"); a = p.parse_args()
    if a.list: return print("\n".join(f"{k:11} {v}" for k, v in STYLES.items()))
    host = "" if a.here else far_host()
    if host and (a.setup or a.say):                                        # the models live where the films are drawn
        d = Path(tempfile.gettempdir()) / "launch-film-draw"; f = Path(a.film or "picture.jpg"); r = far(host, "draw.py", ["--setup", *(["--move"] if a.move else [])] if a.setup else ["--say", a.say, "--style", a.style, f"{d.name}/{f.name}"], d)
        if a.say and not r: shutil.move(d / f.name, f); print(f)
        sys.exit(r)
    if a.setup: return setup(a.move)
    if a.say: s = STYLES.get(a.style, a.style); f = Path(a.film or "picture.jpg"); q = f"{a.say}. {s}"; return print(finish(paint(q, *SIZES["wide"], f.with_name(f".{key(q)}.png"), threads=max(2, (os.cpu_count() or 4) - 4)), f, 1920, 1080))
    d = Path(a.film or p.error("say which film")).resolve(); C = d / ".cache/draw"; J = json.loads((C / "jobs.json").read_text()); t = time.time(); R = make(d, J) if J["items"] else {}
    for x in J.get("depth", []): f = d / (R[x]["file"] if x in R else x); s = f.stat(); R.setdefault(x, {})["depth"] = str(depth(f, C / f"depth-{key(f.name, s.st_size)}.png").relative_to(d))
    (C / "out.json").write_text(json.dumps(R)); len(J["items"]) and print(f"pictures: {len(J['items'])} ready, {time.time() - t:.0f} s")


if __name__ == "__main__": main()
