#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pillow", "numpy", "onnxruntime", "tokenizers<1"]
# ///
"""Find one piece of free footage for a few plain words, without keys and without a language model.
A small picture model looks at the stills of the candidates and at every second of the best one, so the words need not be in a title.

  broll.py "city traffic night" --secs 4 --dir acme/broll     prints the path of a ready cut; its credit is beside it as .json
  broll.py "old: telephone operators at work" --dir acme      a moment from a film of about 1930 to 1970 (Prelinger Archives)
  broll.py "Hubble spacewalk" --image --list --dir acme       12 candidates with numbers in acme/found.jpg; choose by eye, then "search: nasa:s61-98-026"

Sources: Wikimedia Commons (CC0, public domain, CC BY), NASA, the Internet Archive, and for paintings and prints the Art Institute of Chicago (CC0). With a free PEXELS_API_KEY or PIXABAY_API_KEY in the
environment or in the film folder's .env, those are searched too. Every cut keeps its source, author and licence."""
import argparse, hashlib, html, io, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "engine")); import eyes
UA = {"User-Agent": "launch-film/1.0 (footage search)", "AIC-User-Agent": "launch-film"}      # the museum in Chicago asks for the second one
HOSTS = ("upload.wikimedia.org", "thumb.wikimedia.org", "images-assets.nasa.gov", "videos.pexels.com", "player.vimeo.com", "cdn.pixabay.com", "images.pexels.com", "archive.org", "www.artic.edu")   # footage is taken from these hosts only
STOP = set("a an the of in on at for with and or to from by footage video clip cinematic shot 4k hd stock b-roll broll".split())
# unattended search must never bring accidents, violence, news or people in trouble into a launch film
NEVER = re.compile(r"\b(kill|dead|death|die[ds]?|fatal|murder|homicid|shoot(?!ing stars?\b)|shot by|gun|weapon|bomb|explo(d|si)|terror|attack|assault|abuse|victim|injur|wound|blood|corpse|crash|collision|accident|hit.and.run|felony|crime|criminal|suspect|arrest|police|sheriff|prison|jail|protest|riot|tear gas|war\b|warfare|military|army|navy|airstrike|missile|combat|refugee|hostage|nazi|hitler|propaganda|election|president|minister|politic|parliament|funeral|suicid|drug|cocaine|overdose|surge(on|ry)|surgical|disease|covid|nud(e|ity)|sex|porn|erotic|naked|execution|slaughter|hunt|disaster|earthquake|tsunami|wildfire|flood(ed|ing)|tornado|hurricane)", re.I)
words = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]
stem = lambda w: re.sub(r"(ings?|ers?|es|s|ed)$", "", w) if len(w) > 4 else w
plain = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
short = lambda s, n=56: s if len(s) <= n else re.sub(r"[\s,;(/]+\S*$", "", s[:n + 1])                  # a credit ends at a word
meta = lambda m, k: plain((m.get(k) or {}).get("value", ""))
day = lambda m: (re.search(r"(1[5-9]|20)\d\d(-\d\d){0,2}", meta(m, "DateTimeOriginal")) or [""])[0]
pick = lambda q, kind, n: {"pageids": q[3:]} if q.startswith("id:") else {"generator": "search", "gsrsearch": f"{q} filetype:{kind}", "gsrnamespace": 6, "gsrlimit": n}


LAST = {}
CACHE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "launch-film/search"


def rest(e, wait):
    """how long a busy source asks us to wait; it can also answer with a date, then `wait` seconds"""
    q = e.headers.get("Retry-After") or ""; return int(q) if q.isdigit() else wait


def get(url, head={}, tries=4):
    """JSON from a source: at most one request in 1.5 s for each host, waits as long as the host asks, keeps answers for a day"""
    f = CACHE / (hashlib.sha256(url.encode()).hexdigest()[:24] + ".json"); host = urllib.parse.urlparse(url).hostname
    if f.exists() and time.time() - f.stat().st_mtime < 86400: return json.loads(f.read_text())
    for k in range(tries):
        time.sleep(max(0, LAST.get(host, 0) + 1.5 - time.time())); wait = 4 * (k + 1)
        try: r = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **head}), timeout=25).read())
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or k == tries - 1: raise
            r = None; wait = min(30, rest(e, wait))
        finally: LAST[host] = time.time()
        if r is not None and not (isinstance(r, dict) and "error" in r): f.parent.mkdir(parents=True, exist_ok=True); t = f.with_suffix(f".{os.getpid()}"); t.write_text(json.dumps(r)); t.replace(f); return r
        if k < tries - 1: time.sleep(max(wait, 4))
    raise RuntimeError((r or {}).get("error", {}).get("info", "the source is busy")[:80])


def commons(q, n=20):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", **pick(q, "video", n), "prop": "videoinfo", "viprop": "url|size|extmetadata|derivatives", "viurlwidth": 500, "maxlag": 5})
    for p in sorted((get(u).get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
        v = (p.get("videoinfo") or [{}])[0]; m = v.get("extmetadata") or {}; lic = (m.get("LicenseShortName") or {}).get("value", "")
        if not re.match(r"(CC0|Public domain|CC BY \d|CC-BY-\d)", lic, re.I) or (m.get("Restrictions") or {}).get("value"): continue          # share-alike would bind the whole film
        files = [(d.get("width", 0), d.get("height", 0), d["src"]) for d in v.get("derivatives", []) if d.get("src")] + [(v.get("width", 0), v.get("height", 0), v.get("url", ""))]
        yield {"source": "Wikimedia Commons", "id": str(p["pageid"]), "title": p["title"][5:].rsplit(".", 1)[0], "text": plain((m.get("ImageDescription") or {}).get("value", "")) + " " + (m.get("Categories") or {}).get("value", ""), "secs": float(v.get("duration") or 0), "files": files, "thumb": v.get("thumburl", ""), "date": day(m),
               "author": plain((m.get("Artist") or {}).get("value", "")) or "Wikimedia Commons", "licence": lic, "licence_url": (m.get("LicenseUrl") or {}).get("value", ""), "page": v.get("descriptionurl", "")}


def commons_pictures(q, n=40, wide=2560):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", **pick(q, "bitmap", n), "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": wide, "maxlag": 5})
    for p in sorted((get(u).get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
        v = (p.get("imageinfo") or [{}])[0]; m = v.get("extmetadata") or {}; lic = (m.get("LicenseShortName") or {}).get("value", "")
        if not re.match(r"(CC0|Public domain|PDM|CC BY \d|CC-BY-\d)", lic, re.I) or v.get("mime") not in ("image/jpeg", "image/png", "image/tiff", "image/webp") or (m.get("Restrictions") or {}).get("value"): continue
        by = plain((m.get("Artist") or {}).get("value", "")) or "Wikimedia Commons"; w = min(2560, v.get("width") or 1); h = round(w * (v.get("height") or 1) / (v.get("width") or 1))
        yield {"source": "Wikimedia Commons", "id": str(p["pageid"]), "title": p["title"][5:].rsplit(".", 1)[0], "text": plain((m.get("ImageDescription") or {}).get("value", "")) + " " + (m.get("Categories") or {}).get("value", ""), "secs": 0, "files": [(w, h, v.get("thumburl") or v.get("url", ""))], "author": by, "licence": lic, "licence_url": (m.get("LicenseUrl") or {}).get("value", ""), "page": v.get("descriptionurl", ""), "thumb": v.get("thumburl") or v.get("url", ""), "date": day(m), "credit": short(by) if re.match("CC0|Public|PDM", lic, re.I) else f"{short(by)}, {lic}"}


def still(it): return next((x["href"].replace("http://", "https://").replace(" ", "%20") for k in ("~small", "~medium", "~thumb", "") for x in it.get("links") or [] if k in x["href"] and re.search(r"\.(jpe?g|png)$", x["href"], re.I)), "")


def nasa_pictures(q, n=100):
    for it in get("https://images-api.nasa.gov/search?" + urllib.parse.urlencode({**({"nasa_id": q[3:]} if q.startswith("id:") else {"q": q}), "media_type": "image", "page_size": n}))["collection"]["items"]:
        d = it["data"][0]; by = d.get("secondary_creator") or d.get("photographer") or f'NASA {d.get("center", "")}'.strip()
        def files(i=d["nasa_id"]):
            hr = [x["href"].replace("http://", "https://").replace(" ", "%20") for x in get("https://images-api.nasa.gov/asset/" + urllib.parse.quote(i))["collection"]["items"] if re.search(r"\.(jpe?g|png)$", x["href"], re.I)]
            return [({"~large": 1920, "~orig": 1900, "~medium": 1280, "~small": 640}.get((re.search(r"(~\w+)\.\w+$", h) or [0, ""])[1], 1000), 0, h) for h in hr if "~thumb" not in h]
        yield {"source": "NASA", "id": d["nasa_id"], "title": d.get("title", ""), "text": d.get("description", "") + " " + " ".join(d.get("keywords") or []) + " " + d["nasa_id"], "secs": 0, "files": files, "author": by, "licence": "NASA media guidelines (credit NASA, no endorsement)", "licence_url": "https://www.nasa.gov/nasa-brand-center/images-and-media/", "page": f'https://images.nasa.gov/details/{urllib.parse.quote(d["nasa_id"])}', "thumb": still(it), "date": d.get("date_created", "")[:10], "credit": short(by if "NASA" in by else f"NASA/{by}")}


def nasa(q, n=20):
    for it in get("https://images-api.nasa.gov/search?" + urllib.parse.urlencode({**({"nasa_id": q[3:]} if q.startswith("id:") else {"q": " ".join(q.split()[:2])}), "media_type": "video", "page_size": n}))["collection"]["items"]:
        d = it["data"][0]
        def files(i=d["nasa_id"]):
            hr = [x["href"].replace("http://", "https://").replace(" ", "%20") for x in get("https://images-api.nasa.gov/asset/" + urllib.parse.quote(i))["collection"]["items"] if x["href"].endswith(".mp4")]
            return [({"~large": 1920, "~medium": 1280, "~small": 640}.get(re.search(r"(~\w+)?\.mp4$", h)[1] or "", 1000), 0, h) for h in hr if "~orig" not in h and "~preview" not in h]
        yield {"source": "NASA", "id": d["nasa_id"], "title": d.get("title", ""), "text": d.get("description", "") + " " + " ".join(d.get("keywords") or []), "secs": 0, "files": files, "author": d.get("photographer") or d.get("secondary_creator") or f'NASA {d.get("center", "")}'.strip(), "licence": "NASA media guidelines (credit NASA, no endorsement)", "licence_url": "https://www.nasa.gov/nasa-brand-center/images-and-media/", "page": "https://images.nasa.gov/details/" + urllib.parse.quote(d["nasa_id"]), "thumb": still(it), "date": d.get("date_created", "")[:10]}


def old(q, n=6):
    """films of the Prelinger Archives, in the public domain. They keep a still for each half minute, so nobody must load a whole film to find a moment"""
    a = "https://archive.org/"
    for d in get(a + "advancedsearch.php?" + urllib.parse.urlencode([("q", f"identifier:{q[3:]}" if q.startswith("id:") else f"collection:prelinger AND licenseurl:*publicdomain* AND ({q})"), ("rows", n), ("output", "json"), *(("fl[]", k) for k in ("identifier", "title", "description", "year"))]))["response"]["docs"]:
        i = d["identifier"]; fs = get(f"{a}metadata/{i}/files")["result"]; at = lambda f: f'{a}download/{i}/{urllib.parse.quote(f["name"])}'
        yield {"source": "Internet Archive", "id": i, "title": str(d.get("title", i)), "text": plain(str(d.get("description") or "")), "secs": 60, "files": [(int(f.get("width") or 0), int(f.get("height") or 0), at(f)) for f in fs if f["name"].endswith(".mp4")], "gif": next((at(f) for f in fs if f.get("format") == "Animated GIF"), ""), "times": sorted(int(m[1]) for f in fs if (m := re.search(r"\.thumbs/.*_(\d{6})\.jpg$", f["name"]))),
               "author": "Prelinger Archives", "licence": "Public domain", "licence_url": "https://creativecommons.org/publicdomain/mark/1.0/", "page": f"{a}details/{i}", "thumb": f"{a}services/img/{i}", "date": str(d.get("year") or "")}


def art(q, n=20):
    """paintings, drawings and prints that are in the public domain"""
    r = get("https://api.artic.edu/api/v1/artworks/search?" + urllib.parse.urlencode({"q": q, "query[term][is_public_domain]": "true", "fields": "id,title,image_id,artist_title,date_display,medium_display,thumbnail", "limit": n}))
    for d in r["data"]:
        if d.get("image_id"): u = f'https://www.artic.edu/iiif/2/{d["image_id"]}/full/'; T = d.get("thumbnail") or {}; w = min(1686, T.get("width") or 1686); yield {"source": "Art Institute of Chicago", "id": str(d["id"]), "title": d["title"], "text": f'{T.get("alt_text") or ""} {d.get("medium_display") or ""}', "secs": 0, "files": [(w, round(w * (T.get("height") or 1) / (T.get("width") or 1)), u + f"{w},/0/default.jpg")], "author": d.get("artist_title") or "unknown artist", "licence": "CC0", "licence_url": "https://creativecommons.org/publicdomain/zero/1.0/", "page": f'https://www.artic.edu/artworks/{d["id"]}', "thumb": u + "400,/0/default.jpg", "date": d.get("date_display") or "", "credit": short(d.get("artist_title") or "Art Institute of Chicago")}


def pexels(q, n=20, key=""):
    for v in [get("https://api.pexels.com/videos/videos/" + urllib.parse.quote(q[3:]), {"Authorization": key})] if q.startswith("id:") else get("https://api.pexels.com/videos/search?" + urllib.parse.urlencode({"query": q, "per_page": n}), {"Authorization": key})["videos"]:
        yield {"source": "Pexels", "id": str(v["id"]), "title": v["url"].rstrip("/").split("/")[-1].replace("-", " "), "text": " ".join(map(str, v.get("tags") or [])), "secs": v["duration"], "files": [(f["width"] or 0, f["height"] or 0, f["link"]) for f in v["video_files"] if f.get("file_type") == "video/mp4"], "author": v["user"]["name"], "licence": "Pexels licence", "licence_url": "https://www.pexels.com/license/", "page": v["url"], "thumb": v.get("image", ""), "date": ""}


def pixabay(q, n=20, key=""):
    for v in get("https://pixabay.com/api/videos/?" + urllib.parse.urlencode({"key": key, **({"id": q[3:]} if q.startswith("id:") else {"q": q, "per_page": n}), "safesearch": "true"}))["hits"]:
        yield {"source": "Pixabay", "id": str(v["id"]), "title": v["tags"], "text": "", "secs": v["duration"], "files": [(f["width"], f["height"], f["url"]) for f in v["videos"].values() if f.get("url")], "author": v["user"], "licence": "Pixabay content licence", "licence_url": "https://pixabay.com/service/license-summary/", "page": v["pageURL"], "thumb": next((f["thumbnail"] for f in v["videos"].values() if f.get("thumbnail")), ""), "date": ""}


def score(c, q, rank, tall, secs):
    """words found in the title and the description, place in the list, shape, length, size"""
    if c["id"].lower() == exact(q)[1].lower(): return 1, 99                 # an exact picture number
    want = {stem(w) for w in words(q)}; ti, tx = {stem(w) for w in words(c["title"])}, {stem(w) for w in words(c["text"])}; far = .6 if len(words(c["text"])) < 60 else .25; hit = sum(1 if w in ti else far if w in tx else 0 for w in want) / max(1, len(want))       # a long description mentions everything
    big = max((min(w, h) if h else w * 9 / 16 for w, h, _ in c["files"]), default=0) if isinstance(c["files"], list) else 1080; wide = next((w > h for w, h, _ in c["files"] if h), True) if isinstance(c["files"], list) else True
    return hit, 4 * hit + 2 / (1 + .25 * rank) + (2.5 if wide != tall else 0) + (0 if not c["secs"] else 2 if c["secs"] >= secs + 1 else -4) + (1 if big >= 1000 else 0 if big >= 700 or c.get("gif") else -9)


def exact(q):
    """"nasa:s61-98-026" -> ("nasa", "s61-98-026"); a bare number such as PIA23645 can be NASA's; other words -> ("", "")"""
    m = re.fullmatch(r"(?:(nasa|commons|pexels|pixabay|archive|chicago):\s*(.+)|(\S*[\d_-]\S*))", q.strip(), re.I); return ((m[1] or "").lower(), m[2] or m[3]) if m else ("", "")


def unframe(im):
    """a scan on light paper: the picture without the paper and the words that are printed on it. Everything else stays as it is"""
    s = im.convert("RGB").resize((400, max(8, round(400 * im.height / im.width)))); w, h = s.size; px = s.load(); base = px[3, 3]; paper = lambda p: max(abs(a - b) for a, b in zip(p, base)) < 36
    if min(base) < 150 or not all(paper(px[x, y]) for x in (3, w - 4) for y in (3, h - 4)): return im
    P = [[paper(px[x, y]) for x in range(w)] for y in range(h)]; x0, y0, x1, y1 = 0, 0, w, h; row = lambda y: sum(P[y][x0:x1]) / (x1 - x0); col = lambda x: sum(P[y][x] for y in range(y0, y1)) / (y1 - y0)
    for _ in range(2):
        ys = [y for y in range(h) if row(y) < .55]
        if not ys: return im
        y0, y1 = ys[0], ys[-1] + 1; xs = [x for x in range(w) if col(x) < .55]
        if not xs: return im
        x0, x1 = xs[0], xs[-1] + 1
    k = im.width / w; frame = x1 - x0 > 8 < y1 - y0 and max(row(y0 + 2), row(y1 - 3), col(x0 + 2), col(x1 - 3)) < .35      # a print has straight sides; an object on white has not
    return im.crop([round(q * k) for q in (x0 + 1.5, y0 + 1.5, x1 - 1.5, y1 - 1.5)]) if frame and (x1 - x0) * (y1 - y0) > .2 * w * h else im


def load(url):
    """a small file from a known address, or nothing. A busy source says how long to wait"""
    for k in range(4):
        try:
            if urllib.parse.urlparse(url).hostname not in HOSTS: return None
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r: return io.BytesIO(r.read(20 << 20))
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503): return None
            time.sleep(min(8, rest(e, 2)) + k)
        except OSError: time.sleep(k + 1)


def stills(c):
    """[(second, picture)] of one candidate. Most sources show one still; the Internet Archive keeps one for each half minute of a film, all in one small GIF"""
    from PIL import Image, ImageOps
    try:
        if not (b := load(c.get("gif") or c["thumb"])): return []
        g = Image.open(b); n = g.n_frames if c.get("gif") else 1; at = c["times"] if c.get("gif") and len(c["times"]) == n else [30 * k for k in range(n)]; out = []
        for k in range(n): g.seek(k); out.append((at[k], ImageOps.contain(unframe(g.convert("RGB")), (400, 300))))
        return [x for x in out if n < 4 or 20 < x[0] < at[-1] - 20]         # an old film begins and ends with titles
    except (OSError, ValueError): return []


def look(q, cs):
    """how well each candidate shows the words, best first. The best still stays with the candidate, and its second"""
    with ThreadPoolExecutor(3) as pool: shots = [(k, at, im) for k, x in enumerate(pool.map(stills, cs)) for at, im in x]
    for c in cs: c["fit"] = -1.
    for (k, at, im), good in zip(shots, eyes.fits(q, [x[2] for x in shots]) if shots else []):
        if good > cs[k]["fit"]: cs[k].update(fit=float(good), at=at, still=im)
    return sorted(cs, key=lambda c: -c["fit"])


def mixed(found, n=32):
    """the n best by words, but not more than two with the same title: an event with 60 photos would leave no place for others"""
    seen = {}; out = []
    for x in found:
        t = re.sub(r"[\W\d_]+", " ", x[2]["title"].lower()).strip()[:50]; seen[t] = seen.get(t, 0) + 1
        if x[1] > 0 and seen[t] <= 2: out.append(x)
    return out[:n]


def board(cs, out):
    """numbered stills of the candidates in one picture: one look is enough to choose"""
    from PIL import Image, ImageDraw, ImageFont
    ims = [c.get("still") or next((im for _, im in stills(c)), None) for c in cs]      # without a still the tile stays dark
    S = Image.new("RGB", (4 * 406, -(-len(cs) // 4) * 306), (24, 24, 27)); g = ImageDraw.Draw(S); f = ImageFont.load_default(30)
    for k, im in enumerate(ims):
        x, y = k % 4 * 406, k // 4 * 306
        if im: S.paste(im, (x + (400 - im.width) // 2, y + (300 - im.height) // 2))
        g.rectangle((x, y, x + 50, y + 38), (0, 0, 0)); g.text((x + 8, y + 1), str(k + 1), (255, 255, 255), f)
    S.save(out, quality=85)


def best_second(f, dur, secs, q):
    """the stretch without a cut inside it that shows the words best"""
    import numpy as np; from PIL import Image
    run = lambda *o: subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-t", "90", "-i", str(f), "-an", *o, "-"], capture_output=True); cut = [0.0] + [float(x) for x in re.findall(r"pts_time:([\d.]+)", run("-vf", "scale=320:-2,select='gt(scene,0.18)',showinfo", "-f", "null").stderr.decode())] + [min(dur, 90)]
    px = np.frombuffer(run("-vf", "fps=1:round=down,scale=224:224", "-pix_fmt", "rgb24", "-f", "rawvideo").stdout, np.uint8).reshape(-1, 224, 224, 3); good = eyes.fits(q, [Image.fromarray(x) for x in px]) if len(px) else np.zeros(1)
    at = [(float(good[int(s):int(s + secs) + 1].mean()), s) for a, b in zip(cut, cut[1:]) for s in np.arange(a + .15, b - secs - .1, .5) if int(s) < len(good)]; return max(at)[1] if at else max(0, (dur - secs) / 3)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("query"); p.add_argument("--secs", type=float, default=4); p.add_argument("--dir", default="broll"); p.add_argument("--portrait", action="store_true"); p.add_argument("--list", action="store_true", help="show the 12 best with their numbers, take none"); p.add_argument("--image", action="store_true", help="a picture, not a video"); a = p.parse_args(); top = d = Path(a.dir); d = d / ("pictures" if a.image else "broll") if (d / "brief.json").exists() else d; d.mkdir(parents=True, exist_ok=True); a.query = a.query.strip(); where, number = exact(a.query); ask = re.sub(r"^old:\s*", "", a.query, flags=re.I)
    name = hashlib.sha256(f"{a.query}|{a.secs}|{a.portrait}|{a.image}".encode()).hexdigest()[:10]; out = d / f"{'-'.join(words(a.query)[:4]) or 'clip'}-{name}.{'jpg' if a.image else 'mp4'}"; allowed = lambda c: not (m := NEVER.search(c["title"] + (" " + c["text"]) * (not c.get("gif")))) or a.image and bool(NEVER.search(a.query)) or c["id"].lower() == number.lower()      # a history film may ask for a hard subject by its name
    if out.exists() and out.with_suffix(".json").exists() and not a.list: print(out); return
    env = dict(os.environ); [env.setdefault(*[x.strip().strip("'\"") for x in l.split("=", 1)]) for f in (top / ".env", d / ".env", d.parent / ".env") if f.exists() for l in f.read_text().splitlines() if "=" in l and not l.startswith("#")]
    src = [("Pexels", lambda q: pexels(q, key=env["PEXELS_API_KEY"]))] if env.get("PEXELS_API_KEY") else []; src += [("Pixabay", lambda q: pixabay(q, key=env["PIXABAY_API_KEY"]))] if env.get("PIXABAY_API_KEY") else []; src += [("Commons", commons), ("NASA", nasa)]
    if a.image: src = [("NASA", nasa_pictures), ("Commons", lambda q: commons_pictures(q, wide=500))] + ([("Chicago", art)] if where == "chicago" or re.search(r"\b(paint(ing|ed)|drawing|engraving|etching|print|woodblock|watercolou?r|art)\b", a.query, re.I) else [])
    elif where == "archive" or a.query.lower().startswith("old:"): src = [("Archive", old)]
    used = {(j["source"], j["id"]) for f in d.glob("*.json") for j in [json.loads(f.read_text())]}; found, why = [], []; ws = words(ask); ladder = (["id:" + number] if number else []) + ([] if where else list(dict.fromkeys([" ".join(ws), " ".join(ws[:2]), " ".join(ws[-2:])])))
    for q in ladder:                                                      # all the words, then fewer
        for n, f in src:
            if q.startswith("id:") and (n.lower() != (where or "nasa") or n == "Commons" and not number.isdigit()): continue
            try: found += [(*score(c, ask, r, a.portrait, a.secs), c) for r, c in enumerate(f(q)) if (c["source"], c["id"]) not in used and allowed(c)]
            except Exception as e: why.append(f"{n}: {type(e).__name__} {str(e)[:80]}")
            if any(x[1] >= 99 for x in found): break                    # the picture with this number: no other source is asked
        found = sorted({(c["source"], c["id"]): (h, s, c) for h, s, c in sorted(found, key=lambda x: x[1])}.values(), key=lambda x: -x[1])
        if len([1 for h, s, c in found if s > 0]) >= 16 or found and found[0][1] >= 99: break
    if found and found[0][1] < 99:                                          # the words chose who may come, the pictures choose who wins
        few = mixed(found); look(ask, [c for _, _, c in few]); found = sorted(((c["fit"], s - 3 * h + 60 * c["fit"], c) for h, s, c in few), key=lambda x: -x[1])
    if a.list:
        cs = [c for h, s, c in found if s > 0][:12]; print(*(f'{k:2} {c["source"].split()[-1].lower()}:{c["id"]}  {c["date"] or "no date"}  {c["title"][:80]}  ({c["licence"][:18]}{f", {c['secs']:.0f} s" if c["secs"] else ""})' for k, c in enumerate(cs, 1)), *why, sep="\n")
        if cs: board(cs, top / "found.jpg"); print(f'{top / "found.jpg"} shows them by number. Write the one that you want: "{"picture" if a.image else "clip"}": "search: {cs[0]["source"].split()[-1].lower()}:{cs[0]["id"]}"')
        return
    for h, s, c in [x for x in found if x[0] >= .04 and x[1] > 0][:4]:
        try:
            fs = c["files"]() if callable(c["files"]) else c["files"]; ok = [f for f in fs if urllib.parse.urlparse(f[2]).hostname in HOSTS]
            if not ok: raise ValueError(f"no file from a known address: {[urllib.parse.urlparse(f[2]).hostname for f in fs][:2]}")
            side = lambda f: min(f[0], f[1]) if f[1] else f[0] * 9 / 16
            url = min(ok, key=lambda f: (side(f) < 1000, abs(side(f) - 1080)))[2]; raw = d / f".raw-{name}"; start = max(0, c.get("at") - 18) if c.get("gif") else 0
            if c.get("gif"): subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", str(start), "-t", "40", "-i", url, "-map", "0:v:0", "-c", "copy", "-f", "matroska", str(raw)], check=True, timeout=120)      # only the part around the best still
            else:
                if c["source"] == "Wikimedia Commons" and a.image: url = next(commons_pictures("id:" + c["id"]))["files"][0][2]      # the search showed a small copy
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r, open(raw, "wb") as w:
                    size = 0
                    while (b := r.read(1 << 20)):
                        size += len(b); w.write(b)
                        if size > 400e6: raise ValueError("larger than 400 MB")
            if a.image:
                subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(raw), "-frames:v", "1", "-vf", "scale='min(2560,iw)':-2:flags=lanczos,format=yuvj444p", "-q:v", "2", str(out)], check=True); raw.unlink()
                from PIL import Image
                with Image.open(out) as im: im.load(); cut = unframe(im); cut is im or cut.save(out, quality=94, subsampling=0)
                out.with_suffix(".json").write_text(json.dumps({k: c[k] for k in ("source", "id", "title", "date", "author", "licence", "licence_url", "page", "credit")} | {"query": a.query, "file": url, "taken": time.strftime("%Y-%m-%d")}, ensure_ascii=False, indent=1)); print(f'found "{a.query}": {c["title"][:80]} ({c["date"] or "no date"}, {short(c["credit"], 40)})', file=sys.stderr); print(out); return
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(raw)], capture_output=True, text=True).stdout.strip() or 0)
            if dur < a.secs: raise ValueError("too short")
            at = best_second(raw, dur, a.secs, ask); subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{at:.2f}", "-t", f"{a.secs + .2:.2f}", "-i", str(raw), "-map", "0:v:0", "-vf", "scale='if(gt(iw,ih),-2,min(1080,iw))':'if(gt(iw,ih),min(1080,ih),-2)',setsar=1", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-an", str(out)], check=True); raw.unlink()
            out.with_suffix(".json").write_text(json.dumps({k: c[k] for k in ("source", "id", "title", "date", "author", "licence", "licence_url", "page")} | {"query": a.query, "file": url, "from": round(start + at, 2), "secs": a.secs, "taken": time.strftime("%Y-%m-%d")}, ensure_ascii=False, indent=1)); print(f'found "{a.query}": {c["title"][:80]} ({c["date"] or "no date"}, {c["source"]}, {c["licence"][:30]})', file=sys.stderr); print(out); return
        except Exception as e: why.append(f'{c["title"][:40]}: {str(e)[:80]}'); (d / f".raw-{name}").unlink(missing_ok=True)
    sys.exit(f'nothing suitable for "{a.query}" ({"; ".join(why[-3:]) or "no good match"}). Give 1 to 4 concrete English words, let it be drawn ("picture": "{ask}"), or add a free PEXELS_API_KEY to the film folder\'s .env')


if __name__ == "__main__": main()
