"""What this computer has, and how a media file looks. Every script of the skill imports this first."""
import functools, json, os, re, shutil, subprocess, sys

WIN = os.name == "nt"
if WIN and not sys.flags.utf8_mode and __name__ != "__main__":             # Windows reads and writes text in an old code page; with this every file is UTF-8, as on the other systems
    os.environ["PYTHONUTF8"] = "1"; sys.exit(subprocess.run([sys.executable, *sys.argv]).returncode)
cores = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 4


@functools.cache
def nvidia():
    """(name, memory in GB) of the NVIDIA card, or None. LAUNCH_GPU=0 switches it off"""
    if os.environ.get("LAUNCH_GPU") == "0": return None
    try: r = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired): return None
    m = re.match(r"(.+?),\s*(\d+),\s*(\S+)", r.stdout); return (m[1], round(int(m[2]) / 1024), m[3]) if m and not r.returncode else None


@functools.cache
def nvenc():
    """can ffmpeg encode on the card? It is tried, because a driver or a build without it says so only then"""
    return bool(nvidia()) and not subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=640x360:r=30:d=.2", "-c:v", "h264_nvenc", "-f", "null", "-"], capture_output=True).returncode


def uv():
    return os.environ.get("UV") or shutil.which("uv") or sys.exit("uv is needed: https://docs.astral.sh/uv")


def seconds(v):
    """12, "12.5" or a time as players show it: "1:12", "1:02:03" """
    if isinstance(v, (int, float)) and not isinstance(v, bool): return float(v)
    if not re.fullmatch(r"(\d+:){0,2}\d+(\.\d+)?", str(v)): raise ValueError(f'"{v}" is not a time: write seconds (12.5) or a time such as "1:12"')
    return sum(float(x) * 60 ** i for i, x in enumerate(reversed(str(v).split(":"))))


def probe(f):
    """size as it is shown, length, frame rate, sound; None if the file has no moving picture"""
    ask = lambda *a: subprocess.run(["ffprobe", "-v", "error", *a, str(f)], capture_output=True, text=True).stdout
    j = json.loads(ask("-show_streams", "-show_format", "-of", "json") or "{}"); S = j.get("streams", []); v = next((s for s in S if s["codec_type"] == "video"), None)
    if not v: return None
    fps = next((a / b for k in ("avg_frame_rate", "r_frame_rate") for a, b in [map(int, v.get(k, "0/0").split("/"))] if a and b), 30); w, h = v["width"], v["height"]
    if (r := re.fullmatch(r"([1-9]\d*):([1-9]\d*)", v.get("sample_aspect_ratio", ""))): w = round(w * int(r[1]) / int(r[2]))      # the pixels of a DV or HDV camera are not square
    if abs(int(next((s["rotation"] for s in v.get("side_data_list", []) if "rotation" in s), 0))) % 180 == 90: w, h = h, w
    dur = float(j["format"].get("duration") or v.get("duration") or max((float(x) for x in re.findall(r"^[\d.]+", ask("-show_entries", "packet=pts_time", "-of", "csv=p=0"), re.M)), default=0))      # a recording made in a browser does not say how long it is
    return {"w": w, "h": h, "dur": dur, "fps": min(fps, 120), "audio": any(s["codec_type"] == "audio" for s in S)}


def picture_size(f):
    """width and height as a browser shows them: a phone writes how its photo is turned beside the picture"""
    from PIL import Image
    try:
        with Image.open(f) as im: return im.size[::-1] if im.getexif().get(0x112, 1) in (5, 6, 7, 8) else im.size
    except OSError: sys.exit(f"launch.py: {f} is not a picture that can be read. Use jpg, png or webp")


def in_filter(p):
    """a path inside an ffmpeg filter: both of its parsers must leave the characters alone"""
    once = re.sub(r"([\\':])", r"\\\1", str(p).replace("\\", "/") if WIN else str(p)); return re.sub(r"([\\'\[\],;])", r"\\\1", once)


in_list = lambda p: "file '" + str(p).replace("'", r"'\''") + "'\n"         # a line for ffmpeg's concat list
