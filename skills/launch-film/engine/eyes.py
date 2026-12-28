"""eyes.py: how well does a picture show what a few words say? SigLIP 2 of Google (Apache-2.0), 0.5 GB, on the processor"""
import os, sys, urllib.request
from pathlib import Path

HOME = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "launch-film/eyes"
FROM = "https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX/resolve/dedd1e35000301332db9d8d769b3c0f9d5af72ad/"
# what nobody wants to see between two scenes
# measured: the word file at a quarter of its size chooses the same pictures as the full one, the picture file only at half its size
POOR = ["a title card with large text", "a logo on a plain background", "a diagram, a chart or a map", "a screenshot of a computer program", "a person who talks to the camera in an interview", "a blurry, dark picture of poor quality", "an empty black frame", "people who pose in suits at a ceremony", "war, weapons, an accident or people who are hurt"]
_n = {}


def net(name):
    f = HOME / Path(name).name
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True); tmp = f.with_suffix(f".{os.getpid()}.part"); print(f"fetching {f.name} (once)", file=sys.stderr, flush=True); urllib.request.urlretrieve(FROM + name, tmp); tmp.replace(f)
    if f.suffix == ".json":
        from tokenizers import Tokenizer
        return Tokenizer.from_file(str(f))
    import onnxruntime as ort; o = ort.SessionOptions(); o.intra_op_num_threads = max(2, min(8, len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 2)); return ort.InferenceSession(str(f), o, providers=["CPUExecutionProvider"])


def of(kind, name): return _n.get(kind) or _n.setdefault(kind, net(name))
def unit(a):
    import numpy as np
    return a / np.linalg.norm(a, axis=1, keepdims=True)


def words(ts):
    """one row of numbers for each text"""
    import numpy as np
    ids = np.array([(e.ids[:64] + [0] * 64)[:64] for e in of("tok", "tokenizer.json").encode_batch([t.lower() for t in ts])], np.int64); return unit(of("text", "onnx/text_model_quantized.onnx").run(["pooler_output"], {"input_ids": ids})[0])


def pictures(ims):
    """one row of numbers for each PIL picture"""
    import numpy as np
    x = np.stack([np.asarray(im.convert("RGB").resize((224, 224), 2), np.float32) for im in ims]).transpose(0, 3, 1, 2) / 127.5 - 1; return unit(np.concatenate([of("see", "onnx/vision_model_fp16.onnx").run(["pooler_output"], {"pixel_values": x[i:i + 8]})[0] for i in range(0, len(x), 8)]))


def fits(query, ims):
    """for each picture how well it shows the query, less half of what it shares with a poor picture. From about 0.05 the query is in the picture"""
    t = words([f"a photo of {query}", query, *POOR]); s = pictures(ims) @ t.T; return s[:, :2].mean(1) - .5 * s[:, 2:].max(1).clip(0)
