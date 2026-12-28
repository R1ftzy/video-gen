#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "pillow", "onnxruntime", "opencv-python-headless"]
# ///
"""Draw pictures from words on this computer: one style for the film, the same characters in every picture, a depth map for
each picture, cut-out poses of the characters. On the NVIDIA card if there is one. No service, no key, no language model.

  draw.py FILM                                        what the brief needs (launch.py calls this)
  draw.py --say "a fox in the snow" --style ink a.jpg one picture, to try a style
  draw.py --setup [--move]                            fetch the program and the models (12 GB, once for each computer; --move: 12 GB more, for live pictures)
  draw.py --list                                      the styles

MOSS-Image in 4 steps (Apache-2.0) in stable-diffusion.cpp (MIT); depth by Depth Anything V2 Small (Apache-2.0); cut-outs by BiRefNet (MIT); movement by Wan2.2 TI2V 5B with FastWan (Apache-2.0)."""
import argparse, base64, functools, hashlib, json, os, platform, re, shutil, struct, subprocess, sys, tempfile, time, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "engine"))
from rig import WIN, cores, nvidia, uv
from far import far, far_host

HOME = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "launch-film/draw"
SD = "400a53052b71177602590abfb33f8a39829d7d0a"                             # the version that was tested
READY = f"https://github.com/leejet/stable-diffusion.cpp/releases/download/master-1352-{SD[:7]}/"
BUILDS = {("Windows", True): {f"sd-master-{SD[:7]}-bin-win-cuda12-x64.zip": "5418d1f04722f90dcbe6355371769899b677ada42e02af088ad62c6f86093b54", "cudart-sd-bin-win-cu12-x64.zip": "fe20366827d357c00797eebb58244dddab7fd9a348d70090c3871004c320f38d"},
          ("Windows", False): {f"sd-master-{SD[:7]}-bin-win-cpu-x64.zip": "3e33a8c40f7527dcf2a9e0942f44df200529badc1ba7e747c3bc023dcd7e4be0"},
          ("Linux", True): {f"sd-master-{SD[:7]}-bin-Linux-Ubuntu-24.04-x86_64-cuda12.zip": "371de58a09cde25469771796e8d7fdd49d81d902bd8c722ec7bf110aa2abb4ef"},
          ("Linux", False): {f"sd-master-{SD[:7]}-bin-Linux-Ubuntu-24.04-x86_64.zip": "d4ea6a1a1e3d98ae55efb136ea62c1e86406547896766fc14dd75cc75e9393dd"}}
HF = "https://huggingface.co/"                                              # each address names one fixed state of the files
MODELS = {"moss.gguf": HF + "unsloth/MOSS-Image-SFT-GGUF/resolve/40d3b35cea314e6069cd09bd5ac9a4005760b3b1/MOSS-Image-SFT-Q8_0.gguf", "moss-4.safetensors": HF + "lvladikov/MOSS-SFT-Distill-4step-LoRA/resolve/a4d7d0e0fdb301ff373ef5db0dc3a51294d6a18c/moss_sft_4step_rank_64_lora_comfyui.safetensors",
          "moss-words.gguf": HF + "unsloth/Qwen3.5-9B-GGUF/resolve/3885219b6810b007914f3a7950a8d1b469d598a5/Qwen3.5-9B-Q4_K_M.gguf", "moss-words.json": HF + "OpenMOSS-Team/MOSS-Image-Base/resolve/85975793d8b3d432f1b6e27f352abaa4c2a4c0d3/tokenizer/tokenizer.json",
          "moss-vae.safetensors": HF + "Comfy-Org/MOSS-Image/resolve/2929efe3cdd506c0a430bcfca70a9a8d805cc095/vae/flux2-vae.safetensors", "cut.onnx": HF + "onnx-community/BiRefNet_lite-ONNX/resolve/de15b22ba131738a16dff04aab8bdf8dc32e3ac1/onnx/model.onnx",
          "depth.onnx": HF + "onnx-community/depth-anything-v2-small/resolve/4472b7362082ad9968fee890ca0f1e5aca36b93d/onnx/model.onnx"}
STEPS = 1.0, .910, .717, .024, 0.0                                          # how much noise is left after each step: the four that the small LoRA was trained for
MOVE = {"move.gguf": HF + "QuantStack/Wan2.2-TI2V-5B-GGUF/resolve/57437632ddd08bdcbd1508c866aa22e126ed51d2/Wan2.2-TI2V-5B-Q8_0.gguf", "fast/fast.safetensors": HF + "Kijai/WanVideo_comfy/resolve/8260d429d19fd7a72304cad059160b95d843913f/FastWan/Wan2_2_5B_FastWanFullAttn_lora_rank_128_bf16.safetensors",
        "move-words.gguf": HF + "city96/umt5-xxl-encoder-gguf/resolve/b535255bee98c2b0a59ea7c0ae2dcd0c6657b3b7/umt5-xxl-encoder-Q8_0.gguf", "move-tae.safetensors": "https://github.com/madebyollin/taehv/raw/fa579a9a726b0a55951998d73e309bfdf0abd342/safetensors/taew2_2.safetensors"}
STYLES = {                                                                  # each one says where the light and the contrast come from; a picture without them looks flat
    "anime": "frame of a hand-painted anime film, cel-shaded figures with clean lines, richly painted detailed background, strong light and shadow, deep blue against warm colours",
    "manga": "black and white manga art, fine ink lines, screentone shading, strong solid blacks, one single picture",
    "storybook": "gouache illustration for children, clean rounded shapes, soft grain, warm light against deep teal shadows",
    "paper": "everything is cut out of coloured card and stacked in layers, paper craft diorama, visible paper edges and fibres, flat matte shapes, real shadows between the layers, a warm lamp from one side",
    "collage": "mid-century cut-paper collage, black and white halftone photo pieces on flat strong colours, torn paper edges",
    "clay": "stop-motion clay film, figures and houses shaped by hand from plasticine, fingerprints and soft dents everywhere, thick round simple shapes, handmade miniature set, warm key light, cool rim light",
    "comic": "bold comic book art, thick ink outlines, halftone shading, strong flat colours, deep black shadows",
    "noir": "black and white graphic novel, hard shadows, deep blacks, one small bright light",
    "ink": "black ink and wash drawing on cream paper, loose brush lines, much empty paper, one red accent",
    "watercolor": "loose luminous watercolour, white paper left open, soft wet edges, a few dark accents",
    "oil": "oil painting, thick visible brush strokes, dramatic light from one side, warm light and cool shadows",
    "concept": "cinematic concept art, digital matte painting, huge scale, rays of light, strong light and dark, teal and orange",
    "toy": "cute 3D render, soft matte vinyl toys, rounded shapes, saturated contrasting colours, studio light, shallow depth of field",
    "iso": "isometric miniature diorama, clean 3D render, tiny details, saturated colours, plain coloured background",
    "pixel": "16-bit pixel art from an old video game, big square pixels, hard stair-stepped edges on every shape, 32 colours, dithered shading, glowing windows against dark shapes",
    "retro": "1960s screen print poster, four flat contrasting colours, rough print texture, bold simple shapes",
    "riso": "risograph print in two inks, fluorescent orange and deep blue, coarse grain, bold shapes on white paper",
    "pencil": "coloured pencil drawing on textured paper, visible strokes, strong dark lines, bright accents",
    "film": "cinematic film still, 35 mm, natural light, deep shadows and warm highlights, shallow depth of field",
}
SIZES = {"wide": (1344, 768), "tall": (768, 1344), "square": (1024, 1024), "post": (912, 1136), "card": (1152, 768), "pose": (768, 1024), "cut": (1024, 1024)}
WOMAN = re.compile(r"\b(wom[ae]n|lad(y|ies)|mothers?|queen|princess|heroine|actress|dancer)\b", re.I); CLOSED = ", in clothes that are closed up to the neck"      # the model likes to open a collar that nobody spoke about
GREEN = "Full body, the whole figure is visible from head to feet, alone, centred, on a plain solid pure green #00FF00 background, no shadow"
ALONE = "The whole thing is visible, alone, centred, on a plain solid pure green #00FF00 background, no shadow, no ground"
FULL = "The picture fills the whole frame to its edges"                    # never write "blank signs" or "no text" here: the model draws what it reads
key = lambda *a: hashlib.sha256(json.dumps(a).encode()).hexdigest()[:12]


@functools.cache
def exe(): return HOME / f"sd-{SD[:7]}{'-cuda' if nvidia() else ''}" / ("sd-cli.exe" if WIN else "sd-cli")


def get(f, url, sha=""):
    """a file from the internet, complete or not at all"""
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True); part = f.with_name(f.name + ".part"); subprocess.run(["curl", "-fsSL", "--retry", "5", "-C", "-", "-o", str(part), url], check=True)
        if sha:
            with open(part, "rb") as q: same = hashlib.file_digest(q, "sha256").hexdigest() == sha
            if not same: part.unlink(); sys.exit(f"draw.py: {f.name} is not the file that was tested, so it was deleted. Try again")
        part.replace(f)
    print("ready", f.name, flush=True); return f


def program():
    """the program that draws, in the version that was tested: a ready build for this system, for the card if there is one. Where none runs, it is built from its source"""
    if exe().exists(): return
    new = HOME / "sd-new"; shutil.rmtree(new, ignore_errors=True); new.mkdir(parents=True); cli = new / exe().name; starts = lambda: cli.exists() and not subprocess.run([str(cli), "--version"], capture_output=True).returncode
    for name, sha in (BUILDS.get((platform.system(), bool(nvidia())), {}) if platform.machine().lower() in ("x86_64", "amd64") else {}).items():
        z = get(HOME / name, READY + name, sha)
        with zipfile.ZipFile(z) as q: q.extractall(new)
        z.unlink()
    if cli.exists(): cli.chmod(0o755)
    if not starts():
        if WIN: sys.exit("draw.py: the drawing program does not start on this computer. Install the Microsoft Visual C++ Redistributable (winget install Microsoft.VCRedist.2015+.x64) and try again")
        src = HOME / "src"; run = lambda *c: subprocess.run(c, check=True); tool = lambda n, *a: subprocess.run([uv(), "tool", "run", "--from", n, n, *a], check=True, stdout=subprocess.DEVNULL)
        if not src.exists(): run("git", "init", "-q", str(src)); run("git", "-C", str(src), "fetch", "-q", "--depth", "1", "https://github.com/leejet/stable-diffusion.cpp", SD); run("git", "-C", str(src), "checkout", "-q", SD); run("git", "-C", str(src), "submodule", "update", "-q", "--init", "--recursive", "--depth", "1")
        tool("cmake", "-S", str(src), "-B", str(src / "build"), "-DCMAKE_BUILD_TYPE=Release", "-DGGML_NATIVE=ON", *(["-DSD_CUDA=ON"] if nvidia() and shutil.which("nvcc") else [])); tool("cmake", "--build", str(src / "build"), "--target", "sd-cli", "-j", str(cores))
        shutil.rmtree(new); shutil.copytree(src / "build/bin", new, symlinks=True)
    shutil.rmtree(exe().parent, ignore_errors=True); new.rename(exe().parent)


def setup(move=False):
    """the program and the models, all in one folder"""
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda q: get(HOME / "models" / q[0], q[1]), {**MODELS, **(MOVE if move else {})}.items()))
    program(); old = [str(HOME / x) for x in ("models/klein.gguf", "models/words.gguf", "models/vae.safetensors", "src", "sd") if (HOME / x).exists()]
    print("the picture model is ready in", HOME, f"\non the {nvidia()[0]}, {nvidia()[1]} GB" if nvidia() else "\non the processor (no NVIDIA card was found)"); old and print("not used any more, you can delete them:", *old)


def script(jobs):
    """in the program's own small language: read all the words, let that model go, then draw all the pictures. So 12 GB of memory on a card are enough, and each model is loaded once"""
    q = lambda v: json.dumps(str(v)); m = HOME / "models"; n = range(len(jobs))
    return "\n".join(["# version: 0.0.0", "fn draw(model, vae, words, w, h, seed, out) {", "  p = predictor(model, words)", "  empty = tensor::zeros(latent_shape(vae, width = w, height = h))", '  rng = make_rng("cuda", seed = seed)',
        f'  steps = tensor::literal(dtype = "f32", shape = [{len(STEPS)}], data = {q(base64.b64encode(struct.pack(f"<{len(STEPS)}f", *STEPS)).decode())})',
        "  x = sample(add_noise(p, empty, tensor::randn_like(empty, rng = rng), sigma = steps[0]), steps, predict = p, rng = rng)", "  return image::save(out, vae_decode(vae, dit_to_vae_latents(vae, x)))", "}",
        "fn main() {", f'  text = load_text_encoder({q(m / "moss-words.gguf")}, family = "moss_image", tokenizer = {q(m / "moss-words.json")})', *(f"  w{i} = encode_prompt(text, {q(jobs[i][0])}, width = {jobs[i][1]}, height = {jobs[i][2]})" for i in n),
        f'  model = apply_loras(load_dit({q(m / "moss.gguf")}, family = "moss_image"), load_loras([{q(m / "moss-4.safetensors")}]), weights = [1.0])', f'  vae = load_vae({q(m / "moss-vae.safetensors")}, family = "moss_image")',
        *(f"  p{i} = draw(model, vae, w{i}, {jobs[i][1]}, {jobs[i][2]}, {jobs[i][3]}, {q(part(jobs[i][4]))})" for i in n), "  return {" + ", ".join(f"p{i} = p{i}" for i in n) + "}", "}", ""])


part = lambda f: f.with_suffix(".part.png")
def keep(f):
    """a picture counts only when it is complete: the program may have been stopped while it wrote"""
    from PIL import Image; from broll import unframe
    try:
        with Image.open(part(f)) as im: im.load(); cut = unframe(im)       # the model sometimes draws a margin of paper
    except OSError: return
    if cut is not im: cut.save(part(f))
    part(f).replace(f)


def paint(jobs, threads=0):
    """jobs: [(words, width, height, seed, file)]. One run of the program draws all that are not there yet"""
    for *_, f in jobs: f.parent.mkdir(parents=True, exist_ok=True); f.exists() or keep(f)
    jobs = [q for q in jobs if not q[4].exists()]
    if not jobs: return
    if not exe().exists() or not all((HOME / "models" / x).exists() for x in MODELS): sys.exit("draw.py: this computer has no picture model yet. Run once: draw.py --setup (12 GB)")
    plan = jobs[0][4].with_suffix(".dgl"); plan.write_text(script(jobs), encoding="utf-8"); t = time.time(); log = []; n = 0
    with subprocess.Popen([str(exe()), "-M", "dgl", "--script", str(plan), *(["-t", str(threads)] if threads else [])], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace") as p:
        for line in p.stdout:
            log = [*log[-30:], line]
            while n < len(jobs) and part(jobs[n][4]).exists(): n += 1; print(f"drawn after {time.time() - t:.0f} s: {jobs[n - 1][0][:90]}", file=sys.stderr, flush=True)
    plan.unlink(); [keep(q[4]) for q in jobs]
    if any(not q[4].exists() for q in jobs): raise RuntimeError("the picture was not drawn: " + " ".join("".join(log).split()[-60:]))


def save(out, a):
    """complete or not at all: a run that is stopped leaves no half picture for the next run"""
    import cv2; out.parent.mkdir(parents=True, exist_ok=True); t = out.with_name(f"part-{os.getpid()}-{out.name}"); cv2.imwrite(str(t), a); t.replace(out); return out


_net = None
def depth(src, out):
    """near = white. Edges follow the picture; near things are a little larger, so that their rim moves with them"""
    global _net
    if out.exists(): return out
    import cv2, numpy as np, onnxruntime as ort
    if _net is None: o = ort.SessionOptions(); o.intra_op_num_threads = min(16, cores); _net = ort.InferenceSession(str(HOME / "models/depth.onnx"), o, providers=["CPUExecutionProvider"])
    im = cv2.imread(str(src)); h, w = im.shape[:2]; k = 518 / min(h, w); sz = (round(w * k / 14) * 14, round(h * k / 14) * 14); x = cv2.resize(im, sz, interpolation=cv2.INTER_AREA)[:, :, ::-1].astype(np.float32) / 255
    d = _net.run(None, {_net.get_inputs()[0].name: ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32)})[0].squeeze(); lo, hi = np.percentile(d, [1, 99]); d = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1).astype(np.float32)
    W = 1280 if w >= h else round(1280 * w / h); H = round(W * h / w); d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC); g = cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    box = lambda q, r=9: cv2.boxFilter(q, -1, (2 * r + 1, 2 * r + 1)); mg, md = box(g), box(d); a = (box(g * d) - mg * md) / (box(g * g) - mg * mg + 1e-4); d = box(a) * g + box(md - a * mg)             # guided filter
    d = cv2.GaussianBlur(cv2.dilate(np.clip(d, 0, 1), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))), (0, 0), 1.6); return save(out, (d * 255).round().astype(np.uint8))


def finish(png, jpg, W, H):
    """the size of the frame, a full range from dark to light, and a little crispness back if it was drawn smaller"""
    from PIL import Image, ImageFilter; import grade
    if not jpg.exists():
        im = grade.level(Image.open(png)); k = max(W / im.width, H / im.height, 1); im = im if k == 1 else im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2)); jpg.parent.mkdir(parents=True, exist_ok=True); t = jpg.with_name(f"part-{os.getpid()}-{jpg.name}"); im.save(t, quality=93, subsampling=0); t.replace(jpg)
    return jpg


_cut = None
def mask(im):
    """how much of each point belongs to the main thing in a picture, 0 to 1 (BiRefNet). im: BGR"""
    global _cut
    import cv2, numpy as np, onnxruntime as ort
    if _cut is None: o = ort.SessionOptions(); o.intra_op_num_threads = min(16, cores); _cut = ort.InferenceSession(str(HOME / "models/cut.onnx"), o, providers=["CPUExecutionProvider"])
    x = cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA)[:, :, ::-1].astype(np.float32) / 255; y = _cut.run(None, {_cut.get_inputs()[0].name: ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32)})[-1].squeeze()
    return cv2.resize(1 / (1 + np.exp(-y)) if y.min() < 0 or y.max() > 1 else y, im.shape[1::-1], interpolation=cv2.INTER_CUBIC).clip(0, 1)


def cutout(png, out):
    """the main thing of a picture on nothing. A figure on a green ground loses also the green that shines on its edges; any other picture is cut by a small network"""
    import cv2, numpy as np
    if out.exists(): return out
    a = cv2.imread(str(png)).astype(np.float32); b, g, r = a[..., 0], a[..., 1], a[..., 2]; over = g - np.maximum(r, b); rim = np.concatenate([over[:12].ravel(), over[-12:].ravel(), over[:, :12].ravel(), over[:, -12:].ravel()]); full = float(np.median(rim))
    if full > 60:
        al = 1 - np.clip((over - .12 * full) / (.55 * full), 0, 1)
        _, lab = cv2.connectedComponents((over > .55 * full).astype(np.uint8)); edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); ground = np.isin(lab, edge[edge > 0]) | (over > .85 * full); near = cv2.dilate(ground.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; al[~near] = 1          # a green figure stays solid: only the rim beside the ground is soft
        a[..., 1] = np.where(near, np.minimum(g, np.maximum(r, b) + .06 * np.abs(r - b)), g)
    else:
        al = np.clip((mask(a.astype(np.uint8)) - .06) / .88, 0, 1).astype(np.float32); m = al[..., None]; soft = lambda q: cv2.blur(q, (31, 31)).reshape(q.shape); a = np.where(m > .97, a, soft(a * m) / (soft(m) + 1e-3))       # on the soft rim: the colour of the thing beside it, not of what was behind
    al = cv2.GaussianBlur(al, (0, 0), .7); n, lab, st, _ = cv2.connectedComponentsWithStats((al > .5).astype(np.uint8)); big = st[1:, 4].max() if n > 1 else 0
    if big < .004 * al.size: raise RuntimeError(f"nothing stands out in {Path(png).name}, so it cannot be cut out")
    for i in range(1, n):
        if st[i, 4] < .004 * big: al[lab == i] = 0                          # crumbs
    ys, xs = np.where(al > .05); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; return save(out, np.dstack([a, al * 255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8))


def sticker(png, out, dots):
    """a cut-out as a piece of paper: a cream edge from the scissors, a hard shadow. dots: printed in black dots like an old newspaper"""
    import cv2, numpy as np
    if out.exists(): return out
    a = cv2.imread(str(png), cv2.IMREAD_UNCHANGED).astype(np.float32); k = 1200 / max(a.shape[:2]); a[..., :3] *= a[..., 3:] / 255; a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).clip(0, 255); m = 34; a = cv2.copyMakeBorder(a, m, m, m, m, cv2.BORDER_CONSTANT); al = a[..., 3] / 255; c = a[..., :3] / np.maximum(al, 1e-3)[..., None]; h, w = al.shape; y, x = np.mgrid[:h, :w].astype(np.float32); paper = np.float32([240, 249, 253])
    if dots:
        g = cv2.cvtColor(c.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY); lo, hi = np.percentile(g[al > .6], [2, 98]); g = cv2.createCLAHE(2.2, (6, 6)).apply(((g - lo) / max(hi - lo, 1) * 255).clip(0, 255).astype(np.uint8)).astype(np.float32) / 255; f = np.pi / 5.2; u, v = (x + y) * .7071 * f, (x - y) * .7071 * f
        ink = np.clip((g - .5 + .5 * (np.cos(u) * np.cos(v)) * .92) * 3.2 + .5, 0, 1) * .62 + np.clip(g * 1.15 - .05, 0, 1) * .38; c = np.float32([24, 27, 30]) * (1 - ink[..., None]) + paper * ink[..., None]
    r = np.random.default_rng(3); rough = cv2.resize(r.normal(0, 1, (h // 26 + 2, w // 26 + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); far = cv2.distanceTransform((al < .5).astype(np.uint8), cv2.DIST_L2, 5); edge = np.clip(13 + 2.6 * rough - far + .5, 0, 1); edge = cv2.GaussianBlur(edge, (0, 0), .8)      # cut by hand: the edge is not everywhere as wide
    body = paper * (1 - al[..., None]) + c * al[..., None]; sh = cv2.warpAffine(edge, np.float32([[1, 0, 9], [0, 1, 13]]), (w, h)) * .3; top = edge + sh * (1 - edge); rgb = (body * edge[..., None] + np.float32([12, 18, 24]) * (sh * (1 - edge))[..., None]) / np.maximum(top, 1e-3)[..., None]
    return save(out, np.dstack([rgb, top * 255]).clip(0, 255).astype(np.uint8))


def animate(png, words, out, n, W, H, threads):
    """out/00001.jpg ...: the drawing moves. n frames, made to be shown 12 in a second as in a drawn film; the first one is the drawing itself"""
    if (out / "ready").exists(): return
    import cv2
    from PIL import Image
    w, h = (832, 480) if W > 1.2 * H else (480, 832) if H > 1.05 * W else (640, 640); im = Image.open(png).convert("RGB"); k = max(w / im.width, h / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); x, y = (im.width - w) // 2, (im.height - h) // 2
    out.mkdir(parents=True, exist_ok=True); im.crop((x, y, x + w, y + h)).save(out / "start.png"); m, avi, t = HOME / "models", out / "move.avi", time.time()
    r = subprocess.run([str(exe()), "-M", "vid_gen", "--diffusion-model", m / "move.gguf", "--t5xxl", m / "move-words.gguf", "--tae", m / "move-tae.safetensors", "--lora-model-dir", m / "fast", "-i", out / "start.png", "-p", f"{words} <lora:fast:0.7>", "--sampling-method", "euler", "--steps", "6", "--cfg-scale", "1", "--flow-shift", "5", "-W", str(w), "-H", str(h), "--video-frames", str(n), "--fps", "24", "-t", str(threads), "-s", "7", "-o", avi], capture_output=True, text=True, errors="replace")
    v = cv2.VideoCapture(str(avi)); i = 0; k = max(W / w, H / h)
    while (q := v.read())[0]: i += 1; f = cv2.resize(q[1], (round(w * k), round(h * k)), interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(str(out / f"{i:05d}.jpg"), cv2.addWeighted(f, 1.45, cv2.GaussianBlur(f, (0, 0), 1.8), -.45, 0), [cv2.IMWRITE_JPEG_QUALITY, 89])
    if i < .8 * n: raise RuntimeError("the picture did not move: " + " ".join((r.stderr + r.stdout).split()[-40:]))
    avi.unlink(); (out / "ready").write_text(f"{i} {w} {h}"); print(f"moves, {time.time() - t:.0f} s: {words[:90]}", file=sys.stderr, flush=True)


def told(t, cast):
    """the model does not know the names. The first time, a name becomes what the character looks like; after that, the short form of it"""
    for x, looks in cast.items(): short = re.sub(r"^an? ", "the ", re.split(r",| with | in | who | that | wearing ", str(looks))[0]); first = iter([str(looks)]); t = re.sub(rf"\b{re.escape(x)}\b", lambda m: next(first, short), t)
    return t


def make(d, J):
    """J: {style, cast {name: looks}, seed, size [W, H], items [{id, text, kind, take}], live [{id, words, n}]} -> {id: {file, depth, w, h, live {words: {dir, n, w, h}}}}"""
    from PIL import Image
    style = STYLES.get(J.get("style") or "storybook", J.get("style")); cast = J.get("cast") or {}; C = d / ".cache/draw"; W, H = J["size"]; shape = "wide" if W > 1.2 * H else "square" if W > .95 * H else "post" if W > .7 * H else "tall"; crew = lambda jobs: min(len(jobs), 2 if cores >= 48 and not nvidia() else 1) or 1; threads = lambda n: max(2, (cores - 4) // n); R = {}
    def plan(q):
        kind = q.get("kind", "full"); w, h = SIZES[shape if kind == "full" else kind]; w, h = (round(v * 1.43 / 16) * 16 for v in (w, h)) if kind == "full" and nvidia() else (w, h); s = J.get("seed", 7) + 101 * (int(q.get("take", 1)) - 1)      # with a card, in the full size of the film
        t = told(q["text"].strip().rstrip("."), cast); p = f"{t}{CLOSED if WOMAN.search(t) else ''}. {style}. { {'pose': GREEN, 'cut': ALONE}.get(kind, FULL)}."; return p, w, h, s, C / f"{key('moss-4', p, w, h, s)}.png"
    P = {q["id"]: plan(q) for q in J["items"]}; todo = list({p[4]: p for p in P.values()}.values())
    with ThreadPoolExecutor(n := crew(todo)) as ex: list(ex.map(lambda k: paint(todo[k::n], threads(n)), range(n)))
    for q in J["items"]:
        png = P[q["id"]][4]
        if q["kind"] == "cut": R[q["id"]] = {"raw": png.name}; continue
        name = "-".join(re.findall(r"[a-z0-9]+", q["text"].lower())[:6]) + "-" + png.stem[:6]; full = q.get("kind", "full") == "full"
        f = cutout(png, d / f"pictures/{name}.png") if q.get("kind") == "pose" else finish(png, d / f"pictures/{name}.jpg", W if full else 0, H if full else 0); w, h = Image.open(f).size; R[q["id"]] = {"file": f.relative_to(d).as_posix(), "w": w, "h": h, "raw": png.name}
    def move(q):
        r = R[q["id"]]; t = told(q["words"], cast); f = C / f"live-{key(r['raw'], t, q['n'], W, H, 1)}"; animate(C / r["raw"], f"{t}. {style}", f, q["n"], W, H, threads(crew(L))); i, w, h = map(int, (f / "ready").read_text().split()); r.setdefault("live", {})[q["words"]] = {"dir": f.relative_to(d).as_posix(), "n": i, "w": w, "h": h}
    L = J.get("live") or []
    if L and not all((HOME / "models" / x).exists() for x in MOVE): print("LOOK  this computer has no model for live pictures, so they stay still. Run once: draw.py --setup --move (12 GB)")
    else:
        with ThreadPoolExecutor(crew(L)) as ex: list(ex.map(move, L))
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
    if a.say:
        f = Path(a.film or "picture.jpg"); w, h = SIZES["wide"]; w, h = (1920, 1104) if nvidia() else (w, h); q = f"{a.say.rstrip('.')}. {STYLES.get(a.style, a.style)}. {FULL}."; g = Path(tempfile.gettempdir()) / f"launch-film-{key(q, w)}.png"; paint([(q, w, h, 7, g)]); f.unlink(missing_ok=True); return print(finish(g, f, 1920, 1080))
    d = Path(a.film or p.error("say which film")).resolve(); C = d / ".cache/draw"; J = json.loads((C / "jobs.json").read_text(encoding="utf-8")); t = time.time(); R = make(d, J) if J["items"] else {}
    own = lambda x: d / R.get(x, {}).get("file", x)                         # a drawn picture has a name in R, the user's own file is its name
    for x in J.get("depth", []): f = own(x); s = f.stat(); R.setdefault(x, {})["depth"] = depth(f, C / f"depth-{key(f.name, s.st_size)}.png").relative_to(d).as_posix()
    for x in J.get("mask", []):                                            # what stands in front, for words that go behind it; and the same in 32 x 18 steps, so that the page can find a good place for them
        import cv2; f = own(x); o = C / f"mask-{key(f.name, f.stat().st_size)}.png"
        if not o.exists(): im = cv2.imread(str(f)); m = mask(im); save(o, cv2.resize(m * 255, None, fx=min(1, 1280 / max(m.shape)), fy=min(1, 1280 / max(m.shape)), interpolation=cv2.INTER_AREA))
        R.setdefault(x, {}).update(mask=o.relative_to(d).as_posix(), grid=["".join(str(round(v / 255 * 9)) for v in row) for row in cv2.resize(cv2.imread(str(o), 0), (32, 18), interpolation=cv2.INTER_AREA).astype(float)])
    for q in J.get("cut", []): f = C / R[q["from"]]["raw"] if q["from"] in R else d / q["from"]; n = key(f.name, f.stat().st_size, 1); o = sticker(cutout(f, C / f"cut-{n}.png"), C / f"paper-{n}-{int(q['print'])}.png", q["print"]); from PIL import Image; w, h = Image.open(o).size; R[q["id"]] = {"file": o.relative_to(d).as_posix(), "w": w, "h": h}
    (C / "out.json").write_text(json.dumps(R), encoding="utf-8"); len(J["items"]) and print(f"pictures: {len(J['items'])} ready, {time.time() - t:.0f} s")


if __name__ == "__main__": main()
