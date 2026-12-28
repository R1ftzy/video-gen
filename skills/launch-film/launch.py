#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright==1.65.3", "numpy", "pillow"]
# ///
"""A launch film from a short brief. One script: photographs the product, draws, scores, checks, renders.

  launch.py https://acme.dev          the whole thing with no questions: ./acme/film.mp4   (--secs 90, --voice clear: told by a voice)
  launch.py new https://acme.dev      photograph the site and write ./acme/brief.json, a complete draft to edit
  launch.py new acme --format story   the same without a site, for another kind of film: yc story documentary explainer changelog tutorial data testimonial reel teaser hook
  launch.py sheet acme                check the brief and draw acme/sheet.jpg, the whole film at one look (sheet acme 4-9 or 4,7: these scenes, larger, in acme/scenes.jpg)
  launch.py render acme               acme/film.mp4 with sound, then checked   (--size 9:16, --draft, --out FILE)
  launch.py test                      checks the skill itself: names, documents, and one small film
  launch.py strip acme 12.4           twelve frames around second 12.4, to look at one move
  launch.py gpu                       what an NVIDIA card does here; it is tried again
"""
import argparse, atexit, base64, difflib, hashlib, io, json, math, mimetypes, os, platform, queue, re, shutil, subprocess, sys, tempfile, time, urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote, urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "engine"))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright, Error as BrowserError
from rig import cores, in_list, nvenc, nvidia, picture_size, probe, seconds, uv, WIN
from far import beside, far, far_host, leave, waits

SIZES = {"16:9": (1920, 1080), "9:16": (1080, 1920), "1:1": (1080, 1080), "4:5": (1080, 1350)}
LOOKS = ["studio", "bloom", "flat", "paper", "night", "swiss", "vivid", "pastel", "mono"]; ASKED = ["story", "field", "terminal", "zine"]      # looks that are used only when the brief asks
LANDS = "hills sky dusk peaks meadow dunes".split()                           # landscapes in engine/grounds
SPARE = "check x arrow-up arrow-right plus paperclip mic lock".split()
CAPS = {w: i for i, ws in {"command:cmd": "cmd command ⌘", "option:option": "option opt ⌥", "arrow-big-up:shift": "shift ⇧", "corner-down-left:enter": "enter return ↵ ⏎", "arrow-right-to-line:tab": "tab ⇥", "delete:delete": "backspace ⌫", "arrow-up:": "up ↑", "arrow-down:": "down ↓", "arrow-left:": "left ←", "arrow-right:": "right →"}.items() for w in ws.split()}      # keys that have a sign
UA = {"User-Agent": "launch-film/1.0"}; mimetypes.add_type("text/javascript", ".js"); mimetypes.add_type("image/webp", ".webp"); mimetypes.add_type("font/woff2", ".woff2")      # Windows takes these from its registry, where they can be missing or wrong
FAST = ["--enable-begin-frame-control", "--run-all-compositor-stages-before-draw", "--disable-threaded-animation", "--disable-threaded-scrolling", "--disable-checker-imaging",
        "--disable-image-animation-resync", "--enable-surface-synchronization", "--font-render-hinting=none", "--disable-lcd-text", "--force-color-profile=srgb", "--use-gl=angle", "--ignore-gpu-blocklist",
        "--disable-gpu-rasterization"]                                     # without this a part of an earlier scene stays on the screen now and then
GL = lambda film: [f"--use-angle={film['gl']}", "--enable-gpu"] if film.get("gl") else ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]      # 3D and pictures: on the card, or on the processor
stable = lambda *k: int(hashlib.sha256("|".join(map(str, k)).encode()).hexdigest()[:8], 16)
NOTES = []; CACHE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "launch-film"
die = lambda m: sys.exit(f"launch.py: {m}")


# ---------- the brief ----------
WORLDS = "plain bloom glow horizon grid dots aurora rays rings waves beams silk".split() + LANDS
VIAS = "cut fade flash blur zoom push flood stairs dive iris stack slit mosaic whip carry ink tear dots tide".split()
FXS = "blur rise zoom wave glow neon caret block decode snap".split()
FONTS = "Geist Instrument Bricolage Hanken Serif".split()
BIG = "solid giant rows particles"
TOP = "name url accent look icon logo type font world fx warm music bpm seed size fps voice speed said captions style cast wear real scenes".split()
MOVES = "push pull left right up down orbit still draw".split()
AIRS = "snow rain dust embers fireflies leaves petals bubbles stars fog oldfilm none".split()
SOLIDS = (".glb", ".gltf", ".obj", ".stl", ".ply", ".fbx", ".usdz")          # 3D files that Blender reads
ANY = "tone world via fx hold vo corner friend side feel".split()
SETS = {"sea": ("dark", .3), "sunset": ("dark", .3), "mountains": ("dark", .34), "forest": ("dark", .42), "winter": ("light", .5), "night": ("dark", .2), "city": ("dark", .3), "desk": ("dark", .42), "gallery": ("dark", .4), "stage": ("dark", 0)}      # places that Blender draws: the tone of the words on them, and how strong the veil behind the words is
FLOOR = ["city", "desk", "gallery", "stage"]                               # the places where a 3D file of the user can stand
REAL = {"air": "dust embers snow confetti bubbles none", "grade": "none clean film teal warm cold vivid bleach noir", "quality": "fast good best"}      # what a film may change in all its places: words
REAL01 = {"haze": 1, "blur": 1, "key": 4, "power": 4}                       # and numbers, from 0 to this
FEELS = "calm wonder sad dark hope triumph still".split()                                      # every scene takes these
KINDS = {                                                                   # kind: (what its value is, its other fields, its styles)
    "picture": ("either", "say name role move air take place live spot behind", ""),
    "desk": ("list", "say", "windows alerts notes"),
    "say": ("words", "sub", "center center2 follow left " + BIG), "beat": ("list", "pace", ""), "count": ("words", "label", ""), "roll": ("list", "say", ""), "prompt": ("words", "say button then", ""),
    "screen": ("words", "say click zoom scroll tag frame with url", "flat laptop spin glide"), "cards": ("list", "say", "row carousel grid bento"), "list": ("list", "say", ""), "chart": ("list", "say type value x mark axis notes unit", ""),
    "timeline": ("list", "say", ""), "race": ("numbers", "say unit", ""), "form": ("list", "say button", ""), "table": ("list", "say", ""), "doc": ("words", "title from", ""), "keys": ("list", "say", ""), "bill": ("numbers", "say unit per now", ""),
    "logos": ("list", "say", ""), "posts": ("list", "say", ""), "compare": ("list", "say", ""), "collage": ("either", "say print", "disc strip rays"), "mask": ("words", "say text img", ""), "pin": ("list", "say", ""), "stick": ("list", "say set", ""),
    "hub": ("list", "say", ""), "versus": ("list", "", "replace both"), "switch": ("words", "say", ""), "chat": ("list", "say", ""), "code": ("list", "say title", ""), "wall": ("list", "say", "tilt tunnel"), "clip": ("words", "say from to secs frame sound", ""),
    "model": ("words", "say play", ""), "logo": ("words", "cta url", ""), "chapter": ("words", "sub accent", BIG), "flow": ("list", "say", ""), "layers": ("list", "say", ""), "globe": ("list", "say", ""), "feature": ("words", "text art img", ""),
    "quote": ("words", "by role img", ""), "recap": ("true", "say", ""), "talk": ("true", "say name role", "full card"), "split": ("list", "", "")}


PLACES = "none street hill stairs room night nature".split()
ACTS = {k: v.split() for k, v in {                                           # what a stick figure can do: the words that mean it
    "walk": "walk enter come arrive go leave exit", "run": "run rush hurry chase escape", "cheer": "cheer jump celebrate win", "wave": "wave greet", "point": "point show present", "talk": "say ask answer reply shout talk explain speak tell", "type": "type work code write", "sit": "sit",
    "think": "think wonder", "idea": "idea realise realize", "shrug": "shrug", "push": "push roll shove", "carry": "carry lift", "hold": "hold take pick", "phone": "phone call text scroll", "fall": "fall trip slip", "sleep": "sleep nap", "sad": "sad cry tired", "laugh": "laugh smile happy", "angry": "angry rage",
    "give": "give hand pass", "meet": "meet shake agree", "dance": "dance", "climb": "climb", "stand": "stand wait stop listen"}.items()}


def acts(lines):
    """The actions of a "stick" scene: "Ana: walks in", "Ben: holds a key", "both: cheer", "Ana: says It works.", "Ben: waves: Hello". A line without a name goes on with the same figure. A text as the answer is the fault."""
    out, who = [], ""
    for x in lines:
        if not text(x): return "every action must be text"
        name, line = re.match(r"\s*(?:([A-Z][\w-]*|both|all):)?\s*(.*)", x, re.S).groups(); who = {"both": "*", "all": "*"}.get(name, name) or who; line, _, words = line.partition(":")
        act, at = next(((k, m) for m in re.finditer(r"[a-z]+", line.lower()) for k, v in ACTS.items() for q in (m[0], m[0].removesuffix("s"), m[0].removesuffix("es"), re.sub("ies$", "y", m[0])) if q in v), (None, None))
        if not act: return f'"{x}" has no known action. Known: {", ".join(ACTS)}'
        rest = line[at.end():].strip(" ,"); q = {"who": who, "act": act, "say": f"{name or ''} {line} {words}".strip()}; verb = at[0]
        if re.match("say|ask|answer|repl|shout", verb) and (told := (rest + (":" + words if words else "")).strip(' "')): words, rest = told, ""
        if words.strip(' "'): q["words"] = words.strip(' "')
        if act in ("walk", "run", "push", "climb") and (way := "in" if re.search(r"\bin(to)?\b", rest) or re.match("ent|com|arr", verb) else "out" if re.search(r"\b(out|off|away|back)\b", rest) or re.match("lea|exi", verb) else ""): q["way"] = way
        thing = rest if act in ("hold", "carry", "give", "push") else rest.partition("with ")[2]; thing = re.sub(r"^((over|up|out|away) )?((a|an|the|his|her|their|its|one|some) )?", "", re.split(r"(?<!^)\b(?:up|to|at|in|on|with|for|into|over|from|out|off|away|back)\b", thing.lower())[0]).strip()
        thing = thing or {"idea": "lightbulb", "phone": "smartphone"}.get(act)
        if thing and not re.search(r"\b(rock|boulder|stone|ball|hands?)$", thing): q["thing"] = re.sub(r"[^a-z0-9]+", "-", thing).strip("-")
        elif act in ("hold", "carry", "give"): return f'"{x}" needs a thing, for example "{line.strip()} a key"'
        out.append(q)
    if len({q["who"] for q in out} - {"*"}) > 3 or len(out) > 8: return "holds up to 3 figures and 8 actions. Make two scenes of it"
    return out


text = lambda x: isinstance(x, str) and x.strip()
def worlds(B, s): return WORLDS + own_ground(s) + (list(SETS) if "real" in B or s.get("world") in SETS else [])      # faults() has its own words for a place without "real"
def own_ground(s): x = s.get("world"); return [x] if text(x) and re.search(r"^(draw|search):\s*\S|\.(jpe?g|png|webp)$", x, re.I) else []      # a picture as the ground
SHAPES = {                                                                  # what a list must look like; each gives the fault in words, or nothing
    "cards": lambda v: any(isinstance(x, dict) and (set(x) - {"title", "text", "icon", "img", "accent"} or "accent" in x and not re.fullmatch(r"#[0-9a-fA-F]{6}", str(x["accent"]))) for x in v) and 'every card is "icon:Text", or {"title": "", "text": "", "icon": "", "img": "", "accent": "#17A34A"}',
    "race": lambda v: len(v) < 2 and "needs two or more names" or min(v.values()) <= 0 and "every number must be more than 0",
    "form": lambda v: any(not text(x) or not re.match(r"\s*[^:]{1,48}:\s+\S", x) for x in v) and 'every line is "label: value", for example "Plan: {Free|*Team*|Pro}" or "Reminders: on"',
    "table": lambda v: (len(v) < 2 or any(not isinstance(r, list) or len(r) != len(v[0]) for r in v) or not 2 <= len(v[0]) <= 5) and 'needs rows of the same length, 2 to 5 cells. The first row names the columns: [["", "Acme", "Others"], ["Works offline", true, false]]',
    "posts": lambda v: any(not (text(x) and re.match(r"[^:]{1,48}:\s+\S", x) or isinstance(x, dict) and text(x.get("by")) and text(x.get("text"))) for x in v) and 'every post is "Ada Lovelace: her words", or {"by": "", "role": "", "text": "", "img": ""}',
    "compare": lambda v: (len(v) != 2 or not all(map(text, v))) and 'needs two pictures: ["old.jpg|1950", "new.jpg|Today"]',
    "versus": lambda v: (len(v) != 2 or any(not isinstance(x, list) or len(x) != 2 for x in v)) and 'needs two sides, for example [["Before", "3 days"], ["Now", "20 minutes"]]',
    **dict.fromkeys(("roll", "wall", "beat", "globe", "code", "chat", "desk"), lambda v: any(isinstance(x, dict) for x in v) and "every item of the list must be text"),
    "collage": lambda v: len(v) > 6 and "holds up to 6 pictures", "pin": lambda v: (not 4 <= len(v) <= 12 or not all(map(text, v)) or sum(bool(re.match(r"[a-z][a-z0-9:.-]*:\S", x)) for x in v if isinstance(x, str)) < 3) and 'needs 4 to 12 short items, three or more with an icon: ["zap:Fast", "lock:Private", "globe:Everywhere", "Free"]' or any(len(x.partition(":")[2] or x) > 22 for x in v) and "every item is at most 22 letters long", "stick": lambda v: isinstance(q := acts(v), str) and q, "timeline": lambda v: len(v) > 9 and "holds up to 9 events. Make two scenes of it"}

TYPES = {**dict.fromkeys("say sub label title by role name cta url button tag text unit per behind vo img art with click zoom accent value place frame side".split(), ((str, int, float), "text")), "take": (int, "a whole number"), "pace": ((int, float), "a number"), "then": (list, "a list: [...]"), "x": (list, "a list: [...]"), "notes": (dict, 'an object such as {"1988": "352"}')}


def plan(name):
    """the rules and the skeleton of one kind of film"""
    P = {m[1]: (m[2].strip(), json.loads(m[3])) for m in re.finditer(r"^## (\S+)\n(.*?)```json\n(.*?)```", (HERE / "references/formats.md").read_text(), re.S | re.M)}
    return P.get(name) or die(f'unknown format {name}. Formats: {", ".join(P)}')


def faults(B):
    """Every mistake in the brief at once, each with the words that are right."""
    out = []
    def one(where, what, got, right):
        if got is None or str(got) in right: return
        near = difflib.get_close_matches(str(got), right, 1, .6); out.append(f'{where}: {what} "{got}"' + (f', did you mean "{near[0]}"?' if near else f'. Known: {", ".join(right)}' if right else " is not possible here"))
    for k in B: one("brief", "unknown field", k, TOP)
    for ks, t, what in (("name url icon logo font voice music style size look type world fx", str, "text"), ("fps seed", int, "a whole number"), ("bpm speed", (int, float), "a number"), ("cast", dict, 'an object such as {"Mira": "a young engineer, short black hair, a yellow raincoat"}'), ("said", dict, 'an object such as {"Weespy": "wee spy"}'), ("wear", dict, 'an object such as {"Ravi": "tilak", "Imran": "cap"}'), ("real", dict, 'an object such as {"grade": "film"}'), ("scenes", list, "a list of scenes")):
        out += [f'brief: "{k}" must be {what}' for k in ks.split() if B.get(k) is not None and (not isinstance(B[k], t) or isinstance(B[k], bool))]
    if out: return out                                                      # what follows trusts these types
    for q in B.get("real") or {}: one('"real"', "unknown field", q, [*REAL, *REAL01])
    out += real_faults('"real"', B.get("real") or {}); one("brief", "unknown look", B.get("look"), LOOKS + ASKED + ["auto"]); one("brief", "unknown size", B.get("size"), list(SIZES)); one("brief", "unknown type", B.get("type"), FONTS); one("brief", "unknown world", B.get("world"), worlds(B, B)); one("brief", "unknown fx", B.get("fx"), FXS)
    out += [f'said: the sound of "{x}" must be text' for x, v in (B.get("said") or {}).items() if not isinstance(v, str)]
    out += [f'wear: "{x}" can have "tilak" or "cap"' for x, v in (B.get("wear") or {}).items() if v not in ("tilak", "cap")] if isinstance(B.get("wear") or {}, dict) else []
    out += [f'cast: "{x}" must begin with a capital letter' for x in B.get("cast") or {} if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", x)]
    if "real" not in B and (no := [x for s in [B, *(B.get("scenes") or [])] if isinstance(s, dict) for x in ("model", s.get("world")) if x in SETS or x == "model" and x in s]): out.append(f'"{no[0]}" is drawn by Blender, only for a realistic film. Flat grounds do more for all other films: "plain", "bloom", "hills". If the user asked for a realistic film, write "real": {{}} at the top of the brief')
    if left := [f"{w}: write {m[0]}" for w, q in [("brief", {k: v for k, v in B.items() if k != "scenes"}), *((f"scene {i}", s) for i, s in enumerate(B.get("scenes") or [], 1))] for m in [re.search(r"<<.*?>>", json.dumps(q, ensure_ascii=False))] if m]: return left + ["(only the first open place of each scene is listed)"]
    if not isinstance(B.get("scenes"), list) or not B["scenes"]: return out + ['the brief has no "scenes": [...]']
    for i, s in enumerate(B["scenes"], 1):
        if not isinstance(s, dict): out.append(f"scene {i}: must be an object such as {{\"say\": \"...\"}}"); continue
        if isinstance(s.get("vo"), (list, dict, bool)): out.append(f'scene {i}: "vo" must be text'); continue
        kinds = [k for k in KINDS if k in s and k != "say"] or [k for k in s if k == "say"] or [k for k in s if k == "vo"]
        if kinds == ["vo"]: continue                                        # only spoken words: they are shown too
        if len(kinds) != 1: out.append(f"scene {i}: " + (f'has {" and ".join(kinds)}; make them two scenes' if kinds else f'no known kind in {", ".join(s)}. Known: {", ".join(KINDS)}')); continue
        k = kinds[0]; v = s[k]; form, own, styles = KINDS[k]; w = f"scene {i} ({k})"
        if wrong := form == "either" and not (isinstance(v, (str, list)) and v) or form == "list" and (not isinstance(v, list) or not v) or form == "words" and not (isinstance(v, (str, int, float)) and str(v).strip() or k == "say" and isinstance(v, list) and v) or form == "numbers" and not (isinstance(v, dict) and v and all(isinstance(x, (int, float)) and not isinstance(x, bool) and x >= 0 for x in v.values())): out.append(f"{w}: needs " + {"list": "a list: [...]", "words": "words", "numbers": 'names with plain numbers, for example {"By hand": 240, "Acme": 4}'}.get(form, "words, or a list"))
        out += [f'{w}: "{q}" must be {TYPES[q][1]}' for q, x in s.items() if q != k and q in TYPES and x is not None and (not isinstance(x, TYPES[q][0]) or isinstance(x, bool))]
        for q in s: one(w, "unknown field", q, [k, "style", *own.split(), *ANY] if styles else [k, *own.split(), *ANY])
        if isinstance(v, list) and any(x in (None, "", [], {}) for x in v): out.append(f"{w}: the list has an empty item")
        if isinstance(v, list) and k not in ("versus", "table", "split") and any(isinstance(x, (list, bool)) for x in v): out.append(f"{w}: every item of the list must be text")
        if not wrong and isinstance(v, (list, dict)) and k in SHAPES and (why := SHAPES[k](v)): out.append(f"{w}: {why}")
        for q in ("from", "to", "secs") if k == "clip" else ():
            try: q in s and seconds(s[q])
            except ValueError as e: out.append(f'{w}: "{q}": {e}')
        one(w, "unknown tone", s.get("tone"), ["light", "tint", "dark", "accent"]); one(w, "unknown world", s.get("world"), worlds(B, s)); one(w, "unknown via", s.get("via"), VIAS); one(w, "unknown fx", s.get("fx"), FXS)
        one(w, "unknown place", s.get("place"), ["center"]); one(w, "unknown side", s.get("side"), ["left", "right"]); one(w, "unknown frame", s.get("frame"), ["card"] if k == "clip" else ["phone", "browser"])
        one(w, "unknown feel", s.get("feel"), FEELS); one(w, "unknown move", s.get("move"), MOVES); [one(w, "unknown air", x, AIRS) for x in (s["air"] if isinstance(s.get("air"), list) else [s.get("air")])]
        if s.get("friend") and str(s["friend"]).split(":")[0] not in (B.get("cast") or {}): out.append(f'{w}: "friend" needs a name from "cast", for example "Mira: waves hello"')
        if s.get("live") and (k != "picture" or len(names(v)) > 1 or names(v)[0].startswith("search:")): out.append(f'{w}: "live" moves one drawn picture; a found photo is never made to do what did not happen')
        if s.get("behind") and not wrong and len(names(v)) > 1: out.append(f'{w}: "behind" needs one picture')
        if "spot" in s and not (isinstance(s["spot"], list) and 1 < len(s["spot"]) < 4 and all(isinstance(x, (int, float)) and 0 <= x <= 1 for x in s["spot"][:2])): out.append(f'{w}: "spot" is [x, y] or [x, y, "label"], where x and y go from 0 to 1 over the picture')
        if styles: one(w, "unknown style", s.get("style"), styles.split())
        if k == "stick": one(w, "unknown set", s.get("set"), PLACES)
        if k == "chart" and not wrong: out += [f"{w}: {x}" for x in chart_faults(v, s)]
        if k == "model" and not wrong and not v.lower().endswith(SOLIDS): out.append(f'{w}: "model" shows your own 3D file: {" ".join(SOLIDS)}')
        if k == "model" and s.get("world") in SETS: one(w, "no floor for a figure in", s["world"], FLOOR)
        if k == "split" and isinstance(v, list) and (no := [x for x in ("clip", "picture", "collage", "recap", "model", "vo") if any(isinstance(q, dict) and x in q for q in v)]): out.append(f'{w}: "{no[0]}" cannot be inside a half. ' + ('Write "vo" beside "split"' if no[0] == "vo" else "Use it in a scene of its own"))
        elif k == "split" and isinstance(v, list): out += [f"{w}: needs exactly two scenes"] if len(v) != 2 else [x.replace("scene 1", f"{w}, {n} half", 1) for q, n in zip(v, ("first", "second")) for x in faults({"scenes": [q]})]
        if not isinstance(s.get("hold", 0), (int, float)): out.append(f'{w}: "hold" is a number of seconds')
    return out


def numbers_as_words(s):
    """{"quote": 42} is read as {"quote": "42"}: the page works with text"""
    num = lambda x: str(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else x
    for q, x in s.items():
        if q == "split": [numbers_as_words(h) for h in x]
        elif q in KINDS and KINDS[q][0] in ("words", "either", "list") and q not in ("chart", "table", "versus"): s[q] = [num(y) for y in x] if isinstance(x, list) else num(x)
        elif q in TYPES and TYPES[q][1] == "text": s[q] = num(x)


def real_faults(w, s):
    out = []
    for q, right in REAL.items():
        if s.get(q) is not None and str(s[q]) not in right.split(): near = difflib.get_close_matches(str(s[q]), right.split(), 1, .5); out.append(f'{w}: unknown {q} "{s[q]}"' + (f', did you mean "{near[0]}"?' if near else f". Known: {right.replace(' ', ', ')}"))
    return out + [f'{w}: "{q}" is a number from 0 to {top}' for q, top in REAL01.items() if s.get(q) is not None and not (isinstance(s[q], (int, float)) and 0 <= s[q] <= top)]


def chart_faults(v, s):
    """what makes a chart wrong or not honest"""
    try: v = [float(x) for x in v]
    except (TypeError, ValueError): return ['needs plain numbers, for example 1200 and not "1,200" or "1.2k"']
    x = [str(q) for q in s.get("x") or []]; n = len(v); a = s.get("axis"); t = s.get("type")
    if t not in (None, "bars", "line", "rows", "donut", "dots"): return [f'unknown type "{t}". Known: bars, line, rows, donut, dots']
    if t == "line" and n < 2: return ['a line needs two numbers or more']
    if t in ("rows", "donut") and (len(x) != n or min(v) < 0 or not sum(v)): return [f'"{t}" needs a name in "x" for every number, and no number below 0']
    if t == "dots" and not (n <= 2 and all(q == int(q) for q in v) and 0 <= v[0] <= (v + [100])[1] <= 200): return ['"dots" shows so many out of so many: [7, 10], or [73] for 73 of 100']
    bars = (s.get("type") or ("bars" if n <= 7 else "line")) == "bars"
    if len(x) == 2 < n and all(re.fullmatch(r"-?\d+", q) for q in x) and int(x[1]) - int(x[0]) == n - 1: x = [str(int(x[0]) + i) for i in range(n)]
    out = [f'the note "{q}" is not a label in "x"' for q in s.get("notes") or {} if q not in x]
    if a is not None and not isinstance(a, (int, float)): out.append('"axis" is the number at which the values begin')
    elif a and bars: out.append('bars begin at 0. Use "type": "line" for an axis that begins at another number')
    elif a is not None and a > min(v): out.append(f'"axis" is above the smallest number, {min(v):g}')
    return out


def nearest(name, every):
    """old or guessed icon name -> the icon that is meant: same words in another order, then a tag, then spelling"""
    w = {q for q in re.split(r"[-\d]+", name) if q}; same = [k for k in every if set(k.split("-")) == w]
    if same: return same[0]
    tags = json.loads((HERE / "engine/icon-tags.json").read_text()); score = {k: 3 * len(w & set(k.split("-"))) + 2 * (name.replace("-", " ") in t) + len(w & set(t)) - .1 * k.count("-") for k, t in tags.items() if k in every}; best = max(score, key=score.get)
    return best if score[best] >= 1 else (difflib.get_close_matches(name, every, 1, .6) or [None])[0]


APPS = (("message-square", "slack|teams|chat|messages?|whatsapp|discord"), ("mail", "e?-?mails?|inbox|gmail|outlook"), ("calendar", "calendar|meetings?|invite|standup"), ("sheet", "sheets?|excel|budget|csv"), ("git-pull-request", "github|gitlab|pull request|review"), ("square-check", "jira|linear|tickets?|tasks?|to-?dos?|asana|trello"), ("receipt", "invoices?|bank|billing|payments?"),
        ("file-text", "notion|docs?|word|pdf|report|plan|contract"), ("phone", "calls?|phone|voicemail"), ("folder", "drive|dropbox|folder|files?"), ("pen-tool", "figma|design"), ("clock", "deadline|reminder|due|overdue"))
def alert(x):
    """"Slack: Is this still on?" -> "message-square:Slack|Is this still on?": the name of an app gets its icon"""
    if not isinstance(x, str) or re.match(r"[a-z][a-z0-9:-]*:\S", x): return x
    m = re.match(r"([^:|]{2,24}):\s+(.+)", x); a, b = (m[1], m[2]) if m else map(str.strip, x.partition("|")[::2]); k = next((i for t in (a, b) for i, w in APPS if re.search(rf"\b(?:{w})\b", t, re.I)), "bell"); return f"{k}:{a}" + (f"|{b}" if b else "")


def brand_sign(slug, d):
    """the drawing of a brand's sign (simple-icons, CC0), kept with the film; None if there is none"""
    f = d / ".cache" / f"brand-{slug}.svg"
    if not f.exists():
        try: data = urllib.request.urlopen(urllib.request.Request(f"https://cdn.jsdelivr.net/npm/simple-icons/icons/{slug}.svg", headers=UA), timeout=20).read()
        except Exception: return None
        f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(data)
    m = re.search(r'<path d="([^"]+)"', f.read_text()); return m and m[1]


SIGNS = "github gitlab slack linkedin twitter facebook instagram youtube figma framer dribbble codepen codesandbox twitch trello".split()      # signs that Lucide had once: "github" means "brand:github"


def icon_table(brief, d):
    """Only the icons the brief names. A name that does not exist gets the nearest one, and the run says so."""
    every = json.loads((HERE / "engine/icons.json").read_text()); old = json.loads((HERE / "engine/icon-old.json").read_text()); out = {k: every[k] for k in SPARE}; bad = []
    def want(name, sure):
        if name in out: return
        now = next((k for q in (name, re.sub(r"-?\d+$", "", name)) if (k := old.get(q, q)) in every), None)
        if now: out[name] = every[now]
        elif name.startswith("brand:") or sure and name in SIGNS:
            slug = re.sub(r"[^a-z0-9]", "", name.removeprefix("brand:").lower()); slug = "x" if slug == "twitter" else slug; out[name] = brand_sign(slug, d) or bad.append(f'no brand icon "{slug}" at simpleicons.org')
        elif sure:
            k = nearest(name, every)
            if not k: return bad.append(f'no icon "{name}" (names: lucide.dev)')
            out[name] = every[k]; NOTES.append(f'icon "{name}" does not exist, used "{k}"')
    def walk(v, items=False):
        if isinstance(v, str):
            for m in re.finditer(r"\[([a-z][a-z0-9:-]*):[^\]]*\]", v): want(m[1], True)
            if items and (m := re.match(r"(brand:[a-z0-9.-]+)|([a-z][a-z0-9-]*):(?=\S)(?!//)", v)): want(m[1] or m[2], True)
        elif isinstance(v, list): [walk(x, items) for x in v]
        elif isinstance(v, dict):
            if isinstance(v.get("icon"), str): want(v["icon"], True)
            [walk(x, items or k in ("cards", "hub", "list", "tag", "flow", "layers", "feature", "desk", "keys", "logos", "pin")) for k, x in v.items()]
    for s in brief.get("scenes", []):
        if s.get("desk") and s.get("style") != "notes": s["desk"] = [alert(x) for x in s["desk"]]; want("bell", True)
        if s.get("keys"): s["keys"] = [CAPS.get(str(x).lower(), str(x)) for x in s["keys"]]
        [want(q["thing"], True) for q in acts(s.get("stick", [])) if "thing" in q]
    walk(brief.get("scenes", [])); brief.get("icon") and want(brief["icon"], True)
    if bad: die("; ".join(bad))
    return out


def load(d, a):
    f = d / "brief.json"
    try: B = json.loads(f.read_text())
    except json.JSONDecodeError as e: die(f"{f} is not valid JSON: line {e.lineno}, {e.msg}")
    if bad := faults(B): die(f"{len(bad)} mistake{'s' * (len(bad) > 1)} in {f}\n  " + "\n  ".join(bad))
    [numbers_as_words(s) for s in B["scenes"]]
    if getattr(a, "plain", False): B["captions"] = False
    B.setdefault("name", d.name); seed = a.seed if a.seed is not None else B.get("seed", stable(B["name"], B.get("url", "")) % 9973)
    look = B.get("look") if B.get("look") not in (None, "auto") else LOOKS[seed % len(LOOKS)]
    size = a.size or B.get("size", "16:9")
    if size not in SIZES: die(f"unknown size {size}. Sizes: {', '.join(SIZES)}")
    fps = 30 if a.draft else int(B.get("fps", 60)); B.setdefault("accent", "#4F5BE8"); W, H = SIZES[size]
    two = B["accent"] if isinstance(B["accent"], list) else [B["accent"]]
    if not 1 <= len(two) <= 2 or not all(re.fullmatch(r"#?[0-9a-fA-F]{3}|#?[0-9a-fA-F]{6}", str(x)) for x in two): die('"accent" must be a hex colour such as "#4F5BE8", or a list of two: then marked words run from the first to the second')
    B["accent"] = two[0]; B.pop("accent2", 0); B.update({"accent2": two[1]} if len(two) > 1 else {})
    icons = icon_table(B, d); images, shots, clips, pics, cuts = [], {}, {}, {}, {}; site = json.loads((d / "site/site.json").read_text()) if (d / "site/site.json").exists() else {"shots": {}}
    def picture(name, must=True):
        if name in shots: return True
        s = site["shots"].get(name)
        if s: shots[name] = {**s, "src": "/p/site/" + s["file"]}
        elif (d / name).is_file() and mimetypes.guess_type(name)[0] in ("image/png", "image/jpeg", "image/webp", "image/svg+xml", "image/gif"):
            w, h = picture_size(d / name) if not name.endswith(".svg") else (1600, 1000); k = 2 if w > 2200 else 1; shots[name] = {"src": "/p/" + name, "w": w / k, "h": h / k, "texts": []}
        else: return die(f'no picture "{name}". Captured: {", ".join(site["shots"]) or "none (launch.py new URL)"}; or give a file inside {d}/') if must else False
        images.append(shots[name]["src"]); return True
    shown, poses = art(d, B, W, H); said = speech(d, B); own = {id(s): said[i] for i, s in enumerate(B["scenes"]) if i in said}
    for s in B["scenes"]:                                                  # a search that finds nothing must not stop the film: the scene keeps its words
        if str(s.get("clip", "")).startswith("search:") and (why := search(d, s, W < H)):
            s.pop("clip"); s.pop("frame", None); told = re.sub(r"<[\d.]+>|\^", "", str(s.get("vo", "")))
            if told and not s.get("say"): s["say"] = re.split(r"(?<=[.!?])\s+", told.strip())[0]
            NOTES.append(why + ("; the scene shows only its words" if s.get("say") else "; the scene was left out"))
    B["scenes"] = [s for s in B["scenes"] if s]
    for i, s in enumerate(B["scenes"]):
        if "clip" in s: clips[i] = footage(d, s, W, H, min(fps, 30))
        if isinstance(q := s.get("model"), str) and not (d / q).is_file(): die(f'no 3D file "{q}" in {d}/. Put the file there')
        if "pin" in s and "home" in site["shots"]: picture("home")
        if s.get("screen") == "home" and W < H and "phone" in site["shots"]: s["screen"] = "phone"
        for h in [s, *s.get("split", [])]:
            if "screen" in h: picture(h["screen"]); h.get("with") and picture(h["with"])
            if h.get("img"): h["img"] = shown.get(("card", h["img"]), {"file": h["img"]})["file"]; picture(h["img"])
            for q in h.get("cards", []):
                if isinstance(q, dict) and q.get("img"): q["img"] = shown.get(("card", q["img"]), {"file": q["img"]})["file"]; picture(q["img"])
            for q in h.get("posts", []): isinstance(q, dict) and q.get("img") and picture(q["img"])
            if "compare" in h: h["compare"] = ["|".join([shown.get(("card", f), {"file": f})["file"], *l]) for q in h["compare"] for f, *l in [[x.strip() for x in q.split("|")]]]; [picture(q.split("|")[0]) for q in h["compare"]]
            if "wall" in h: h["wall"] = [shown.get(("card", q), {"file": q})["file"] for q in h["wall"]]; [picture(q, False) for q in h["wall"]]
        if "collage" in s: cuts[i] = [{"src": "/p/" + q["file"], "w": q["w"], "h": q["h"], "label": x.partition("|")[2].strip(), "name": re.sub(r"^(draw|search):", "", x.partition("|")[0]).strip()} for x in names(s["collage"]) for q in [shown[("cut", x.partition("|")[0].strip(), printed(s, x))]]]; images.extend(q["src"] for q in cuts[i])
        if "picture" in s: pics[i] = [{**{k: v for k, v in q.items() if k not in ("file", "depth", "raw", "live")}, "src": "/p/" + q["file"], "depth": q.get("depth") and "/p/" + q["depth"], **({"mask": "/p/" + q["mask"]} if q.get("mask") else {}), **({"frames": {**m, "dir": "/p/" + m["dir"]}} if s.get("live") and (m := q.get("live", {}).get(moves(s))) else {}), **({"label": x.partition("|")[2]} if "|" in x else {}), **({"drawn": 1} if "raw" in q else {})} for x in names(s["picture"]) for q in [shown[("full", x.partition("|")[0].strip(), s.get("take", 1))]]]; images.extend(q["src"] for q in pics[i])
    if any(q.get("credit") for v in pics.values() for q in v): [q.setdefault("credit", "Drawing") for v in pics.values() for q in v if q.get("drawn")]          # among photos, a drawing says that it is one
    if look == "field": B.setdefault("world", "hills")
    lands = {x: f"/engine/grounds/{x}.webp" if x in LANDS else "/p/" + shown[("full", x, 1)]["file"] for x in {B.get("world"), *(s.get("world") for s in B["scenes"])} if x in LANDS or x and x not in WORLDS and x not in SETS}; images.extend(lands.values())
    if B.get("logo"):
        if not (d / B["logo"]).is_file(): die(f'no logo file {d / B["logo"]}')
        icons[B["logo"]] = "/p/" + B["logo"]; images.append(icons[B["logo"]])
    font = None
    if B.get("font"):
        if not (d / B["font"]).is_file(): die(f'no font file {d / B["font"]}')
        font = "Own"
    import score
    voice = {i: own[id(s)] for i, s in enumerate(B["scenes"]) if id(s) in own}; tune = score.tune(B.get("music", "auto"), look, seed, B.get("bpm"), d, bool(voice))
    return {"brief": B, "size": [W, H], "fps": fps, "look": look, "seed": seed, "beat": tune["beat"], "icons": icons, "images": images, "shots": shots, "clips": clips, "pictures": pics, "cuts": cuts, "acts": {i: acts(s["stick"]) for i, s in enumerate(B["scenes"]) if "stick" in s}, "lands": lands, "sets": SETS if "real" in B else {}, "poses": poses, "voice": voice, "font": font, "fontFile": B.get("font")}, tune


def search(d, s, tall):
    """"clip": "search: words" becomes a file in broll/; returns why not, if nothing suits"""
    q = s["clip"][7:].strip(); r = subprocess.run([uv(), "run", "-q", "--script", str(HERE / "broll.py"), q, "--dir", str(d / "broll"), "--secs", str(seconds(s.get("secs", 4))), *(["--portrait"] if tall else [])], capture_output=True, text=True)
    if r.returncode: return (r.stderr or r.stdout).strip().splitlines()[-1]
    print(r.stderr.strip(), end="\n" * bool(r.stderr.strip()))
    s["clip"] = "broll/" + Path(r.stdout.strip().splitlines()[-1]).name


def footage(d, s, W, H, fps):
    """Cut the wanted seconds out of a video and store them as frames the page can draw."""
    src = s["clip"]; f = beside(d, src)
    if not f: die(f"no video {src}")
    a, b = seconds(s.get("from", 0)), s.get("to"); dur = seconds(b) - a if b else seconds(s.get("secs", 4)); m = probe(f) or die(f"{f} has no picture"); dur = min(dur, m["dur"] - a)
    if dur < .5: die(f"{f.name}: nothing to show from {a:g} s" + (f" to {seconds(b):g} s" if b else "") + f", the file is {m['dur']:.1f} s long")
    r = m["w"] / m["h"]; w = W if s.get("frame") != "card" else min(W, 1500); w = max(w, round(H * r)) if s.get("frame") != "card" else w; w = min(w, m["w"], 2400) // 2 * 2; h = round(w / r) // 2 * 2
    out = d / ".cache" / f"clip-{stable(f.resolve(), f.stat().st_mtime, a, dur, w, h, fps):08x}"
    if not (out / "ok").exists():
        out.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", str(a), "-t", str(dur), "-i", str(f), "-vf", f"fps={fps},scale={w}:{h}:flags=lanczos", "-q:v", "2", str(out / "%05d.jpg")], check=True); (out / "ok").touch()
    return {"dir": f"/p/.cache/{out.name}", "n": len(list(out.glob("*.jpg"))), "w": w, "h": h, "fps": fps, "file": str(f), "from": a, "sound": bool(s.get("sound")) and m["audio"]}


# ---------- the page ----------
def launch(pw, args):
    if sys.platform == "darwin" and FAST[0] in args: die("Chromium on macOS cannot draw frame by frame. Put the SSH name of a Linux computer in ~/.config/launch-film/host, then the work runs there")
    for again in (False, True):
        try: return pw.chromium.launch(args=args)
        except BrowserError as e:
            if "install-deps" in str(e) or "shared libraries" in str(e): die(f"Chromium needs some system libraries on the computer {platform.node()}. Run this there one time:  uvx playwright install-deps chromium")
            if again or "playwright install" not in str(e): raise
            subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)


class Stage:
    """The film page in a browser that only draws when told to."""
    def __init__(s, pw, film, d, scale=1.0):
        W, H = film["size"]; s.b = launch(pw, FAST + GL(film) + ["--disable-gpu-compositing"] * (scale < 1)); p = s.page = s.b.new_context(viewport={"width": W, "height": H}, device_scale_factor=scale).new_page(); s.errors = []; s.n = 0
        def serve(r):
            path = unquote(urlparse(r.request.url).path); f = (d / path[3:] if path.startswith("/p/") else HERE / path[1:]).resolve()
            if film.get("drawing") and (f.parent / "job.json").is_file(): await_frame(f)
            if not any(q.resolve() in f.parents for q in (d, HERE)) or not f.is_file(): s.errors.append(f"missing file {path}"); return r.fulfill(status=404)
            r.fulfill(body=f.read_bytes(), content_type=mimetypes.guess_type(f.name)[0] or "application/octet-stream")
        p.route("**/*", serve); p.on("pageerror", lambda e: s.errors.append(str(e))); p.add_init_script("window.FILM=" + json.dumps(film))
        p.goto("http://film/engine/film.html")
        if film["font"]: p.evaluate("async u=>{const f=new FontFace('Own',`url(${u})`);document.fonts.add(await f.load())}", "/p/" + film["fontFile"])
        try: s.info = p.evaluate("ready")
        except BrowserError as e: s.b.close(); die(re.sub(r"\n\s+at .*", "", str(e).split("Error: ", 1)[-1], flags=re.S).strip() + ("\n" + "\n".join(s.errors[:3]) if s.errors else ""))
        s.cdp = p.context.new_cdp_session(p); s.cdp.send("HeadlessExperimental.enable"); s.shot(0)
    def shot(s, t, still=None, q=95):
        r = s.cdp.send("Runtime.evaluate", {"expression": f"seek({t:.6f},{t if still is None else still:.6f})", "awaitPromise": True})
        if "exceptionDetails" in r: die("the page failed at %.2f s: %s" % (t, r["exceptionDetails"].get("exception", {}).get("description", "?")[:300]))
        for _ in range(4):
            s.n += 1; r = s.cdp.send("HeadlessExperimental.beginFrame", {"frameTimeTicks": 1e6 + s.n * 33.333, "interval": 33.333, "screenshot": {"format": "jpeg", "quality": q, "optimizeForSpeed": True}})
            if "screenshotData" in r: return base64.b64decode(r["screenshotData"])
        die(f"the browser gave no picture at {t:.2f} s")


# ---------- an NVIDIA card ----------
def card(again=False):
    """What the card takes over: {"gl": the browser draws 3D and pictures with it, "nvenc": ffmpeg writes the video with it}. It is tried one time for each card and driver,
    each way in a program of its own, because a driver can crash or hang. It is used only when it draws the same picture as the processor, and sooner."""
    if not nvidia(): return {}
    f = CACHE / f"card-{stable(*nvidia()):08x}.json"
    if again or not f.exists():
        q = {"nvenc": 1} if nvenc() else {}
        for kind in ("vulkan", "d3d11") if WIN else ("vulkan", "gl-egl"):
            try: r = subprocess.run([sys.executable, str(HERE / "launch.py"), "gpu", kind], capture_output=True, text=True, timeout=180)
            except subprocess.TimeoutExpired: continue
            if not r.returncode: q.update(json.loads(r.stdout.splitlines()[-1])); break
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(q)); print(f'{nvidia()[0]}: 3D and pictures on the {"card" if "gl" in q else "processor"}, video files on the {"card" if "nvenc" in q else "processor"} (launch.py gpu says more)', file=sys.stderr)
    return json.loads(f.read_text())


def same_picture(kind):
    """The frames of a small film with solid letters, a picture with depth and flat words, from the card and from the processor: {"gl", "ms": [card, processor]}, or it ends with the reason"""
    with tempfile.TemporaryDirectory() as t:
        d = Path(t); (d / "brief.json").write_text(json.dumps({"name": "Card", "accent": "#5B4BFF", "scenes": [{"chapter": "Now", "style": "solid"}, {"say": "x"}, {"say": "It *works*."}]})); film, _ = load(d, argparse.Namespace(seed=1, size=None, draft=True)); g = "/engine/grounds/hills.webp"
        film["brief"]["scenes"][1] = {"picture": "hills"}; film["pictures"][1] = [{"src": g, "depth": g, "w": 1920, "h": 1080}]; film["images"].append(g); got = {}
        for gl in ("", kind):
            with sync_playwright() as pw:
                s = Stage(pw, {**film, "gl": gl}, d); at = [q["start"] + v for q in s.info["scenes"] for v in (.5, .8, 1.1, 1.4)]; [s.shot(v) for v in at]; t0 = time.time(); got[gl] = [np.asarray(Image.open(io.BytesIO(s.shot(v))), np.int16) for v in at], round((time.time() - t0) * 1000 / len(at))
                name = s.page.evaluate("(() => { const g = document.createElement('canvas').getContext('webgl'), e = g.getExtension('WEBGL_debug_renderer_info'); return g.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : g.RENDERER); })()"); s.b.close()
    off = [np.abs(a - b) for a, b in zip(got[""][0], got[kind][0])]; far_ = max(float((q.max(2) > 40).mean()) for q in off); ms = [got[kind][1], got[""][1]]; print(f"{kind}: {name}; {ms[0]} ms for a frame, the processor {ms[1]} ms; {far_:.2%} of the points differ", file=sys.stderr)
    if "NVIDIA" not in name and os.environ.get("LAUNCH_GPU") != "any": die(f"{kind} does not run on the card")
    if far_ > .004 or max(q.mean() for q in off) > 1.5: die(f"{kind} draws another picture")
    if ms[0] >= ms[1] and os.environ.get("LAUNCH_GPU") != "any": die(f"{kind} is not faster")
    return {"gl": kind, "ms": ms}


def gpu(kind):
    if kind: return print(json.dumps(same_picture(kind)))
    if not nvidia(): return print("no NVIDIA card was found: the processor does all the work. That gives the same films")
    q = card(True); import draw; ready = draw.exe().exists(); print(*nvidia()[:2], "GB, driver", nvidia()[2])
    for what, on, way in (("3D and pictures", "gl" in q, f'{q.get("gl")}, {q.get("ms", [0])[0]} ms for a frame, the processor needs {q.get("ms", [0])[-1]}'), ("video files", "nvenc" in q, "NVENC"), ("drawing", ready, "CUDA"), ("Blender", True, "OptiX or CUDA")): print(f"  {what:16}", f"on the card ({way})" if on else "not ready. Run once: draw.py --setup" if what == "drawing" else "on the processor")


BLENDER = None                                                              # the process that draws the places of a film
def blender(s, film, d, quick=True):
    """The page says which places its scenes show and for how long; blend.py draws the frames into folders. The name of a folder says all
    that its pictures depend on, but not how many there are: a film that becomes longer only needs the missing ones. quick: a sheet or a
    draft gets small pictures. soft: behind cards a place is far out of focus, so a quarter of the size is enough. Returns the jobs that are not complete."""
    out, todo, B, fps = {}, [], film["brief"], min(film["fps"], 30); Q = {"fast": (67, 8), "good": (100, 32) if nvidia() else (75, 16), "best": (100, 96)}; own = b"".join((HERE / f).read_bytes() for f in ("blend.py", "engine/real.py", "engine/grade.py")); hexa = lambda c: c and [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    for key, j in s.page.evaluate("film.shoots"):
        n = math.ceil(j.pop("secs") * fps) + 1; soft = j.pop("soft"); more = {k: v for k, v in (B.get("real") or {}).items() if v is not None}; percent, samples = Q[more.pop("quality", "good")]; mine = (d / j["file"]).read_bytes() if j.get("file") else b""
        j = {k: v for k, v in j.items() if v} | more | {"size": film["size"], "fps": fps, "percent": 25 if soft else 50 if quick else percent, "samples": 8 if quick or soft else samples, "colours": {"a": hexa(B["accent"]), "a2": hexa(B.get("accent2"))}} | ({"file": str(d / j["file"])} if mine else {})
        o = d / ".cache" / ("blend-" + hashlib.sha256(own + json.dumps(j, sort_keys=True).encode() + mine).hexdigest()[:16]); o.mkdir(parents=True, exist_ok=True); (o / "job.json").write_text(json.dumps({**j, "n": n, "dir": str(o)}), encoding="utf-8")
        out[key] = {"dir": f"/p/.cache/{o.name}", "n": n, "fps": fps, **dict(zip("wh", (v // 2 if quick else v for v in film["size"])))}; all((o / f"{k + 1:05}.jpg").exists() for k in range(n)) or todo.append(o / "job.json")
    film["blends"] = out; s.page.evaluate("b => { FILM.blends = b }", out); return todo


def ahead(s, film, d, times):
    """a sheet needs few frames of a place: the page says which, and they are drawn at the same time"""
    if not film.get("blends"): return
    want = {}; [want.setdefault(i, set()).add(k) for i, k in s.page.evaluate("async ts => { film.dry = []; for (const t of ts) await seek(t); const d = film.dry; film.dry = null; return d }", times)]
    def one(i): o = d / film["blends"][i]["dir"][3:]; k = [str(k) for k in want[i] if not (o / f"{k + 1:05}.jpg").exists()]; k and subprocess.run([uv(), "run", "-q", "--script", str(HERE / "blend.py"), str(o / "job.json"), *k], stdout=subprocess.DEVNULL).returncode and die("Blender could not draw a place; its message is above")
    with ThreadPoolExecutor(1 if nvidia() else max(1, cores // 4)) as pool: list(pool.map(one, want))


def await_frame(f):
    """a film asks for a frame that Blender has not drawn yet"""
    while not f.exists():
        if BLENDER and BLENDER.poll(): die("Blender could not draw a place; its message is above")
        time.sleep(.2)


def recap(s, film, d):
    """A recap scene shows the film's own frames, so draw those first."""
    S = s.info["scenes"]; want = sorted({j for q in S for j in q["shows"]}); o = d / ".cache/recap"; out = {}
    if not want: return
    o.mkdir(parents=True, exist_ok=True)
    for j in want:
        f = o / f"{S[j]['own']}-{film['size'][0]}.jpg"
        if not f.exists(): f.write_bytes(s.shot(min(S[j]["settle"], S[j]["end"] - .3), q=90))
        out[j] = "/p/.cache/recap/" + f.name
    film["recap"] = out; film["images"] += out.values(); s.page.evaluate("r => { FILM.recap = r; return Promise.all(Object.values(r).map(u => { const i = new Image(); i.src = u; return i.decode() })) }", out)


def font(px): return ImageFont.truetype(str(next(iter((HERE / "engine/fonts").glob("GeistMono*.ttf")), "")) or None, px) if list((HERE / "engine/fonts").glob("GeistMono*.ttf")) else ImageFont.load_default(px)


def tile(frames, cols, w, out, q=88):
    """frames: [(jpeg bytes, label)] -> one picture"""
    ims = [Image.open(io.BytesIO(b)).convert("RGB") for b, _ in frames]; h = round(w * ims[0].height / ims[0].width); bar = 24; rows = -(-len(ims) // cols)
    S = Image.new("RGB", (cols * w + (cols + 1) * 6, rows * (h + bar) + 6), (24, 24, 27)); g = ImageDraw.Draw(S); f = font(15)
    for i, (im, (_, lab)) in enumerate(zip(ims, frames)): x, y = 6 + i % cols * (w + 6), i // cols * (h + bar); g.text((x + 3, y + 3), lab, (225, 225, 230), f); S.paste(im.resize((w, h), Image.LANCZOS), (x, y + bar))
    S.save(out, quality=q); return out


def chosen(text, n):
    """"4-6,9" -> [3, 4, 5, 8]; numbers after the last scene are left out"""
    if not re.fullmatch(r"\d+(-\d+)?(,\d+(-\d+)?)*", text): die(f'"{text}" is not a choice of scenes. Write for example 4-6 or 4,7,9')
    return sorted({k for m in re.finditer(r"(\d+)(?:-(\d+))?", text) for k in range(max(1, int(m[1])) - 1, min(n, int(m[2] or m[1])))}) or die(f"the film has {n} scenes")


def audit(s, film, d, least=1.9):
    """what the page finds wrong, and what the eye sees: words that do not stand out from what is really behind them"""
    bad = s.page.evaluate("audit()"); at = None; words = s.page.evaluate("film.words"); film.get("drawing") or ahead(s, film, d, sorted({q["t"] for q in words}))
    for q in words:
        if at != q["t"]: at = q["t"]; im = LIN[np.asarray(Image.open(io.BytesIO(s.shot(at))).convert("RGB"))] @ np.float32([.2126, .7152, .0722])
        x0, y0, x1, y1 = (max(0, round(v * im.shape[1])) for v in q["box"]); p = im[y0:y1, x0:x1]; c = float(LIN[np.clip(q["rgb"], 0, 255)] @ [.2126, .7152, .0722])
        if p.size > 11 and np.percentile((np.maximum(p, c) + .05) / (np.minimum(p, c) + .05), 70) < least: bad.append(f'{q["of"]} is hard to see: its colour is close to what is behind it')
    return bad


def sheet(d, a):
    """The film at one look. With a choice ("4-9" or "4,7") only these scenes, larger and with more moments."""
    film, tune = load(d, a); film.update(card()); W, H = film["size"]; tall = H > W * 1.05; r = a.at
    if r: chosen(r, 1 << 20)
    with sync_playwright() as pw:
        s = Stage(pw, film, d, 1 if r else .5); blender(s, film, d); I = s.info; S = I["scenes"]; bad = audit(s, film, d); fr = []; pick = chosen(r, len(S)) if r else range(len(S)); n = 6 if r and len(pick) <= 4 else 4 if r else 2 if len(S) > 14 else 3
        for i in pick:
            q = S[i]; a0, z = q["start"], q["end"]; st = min(q["settle"], z - .06); lab = f'{i + 1} {q["kind"]}'
            at = [a0 + .1 + (z - .13 - a0) * k / (n - 1) for k in range(n)] if r else [a0 + .12 + (st - a0) * .3, st, z - .03][:n] if not q["look"] or q["look"] - st < .5 else [st, min(q["look"], z - .06), z - .03][:n]
            if q.get("moments"): at = q["moments"]
            fr += [(t, f"{lab} {t:.1f}s" + (f' > {S[i + 1]["via"]}' if k == len(at) - 1 and i + 1 < len(S) else "") + (f' {q["picks"]}' if k == 0 else "")) for k, t in enumerate(at)]
        ahead(s, film, d, [t for t, _ in fr] + [min(S[j]["settle"], S[j]["end"] - .3) for q in S for j in q["shows"]]); recap(s, film, d); fr = [(s.shot(t), x) for t, x in fr]; s.b.close()
    cols, w = (n, 270) if tall and r else (min(n, 3) if n != 4 else 4, 620) if r else (12 if len(fr) > 40 else 9, 200) if tall else (8, 250) if len(fr) > 40 else (6, 320) if len(fr) > 24 else (3, 470)
    out = tile(fr, cols, w, d / ("scenes.jpg" if r else "sheet.jpg")); bpm = 60 / film["beat"]
    print(f'{out.name}  {I["duration"]:.1f} s, {len(S)} scenes, look {film["look"]}, {bpm:.0f} bpm'); report(NOTES + bad + s.errors + claims(film["brief"])); return film, tune, I


def claims(B):
    """Numbers in the copy: the script cannot know if they are true, so it lists them."""
    txt = json.dumps([{k: v for k, v in s.items() if k in ("say", "sub", "count", "label", "value", "versus", "cards", "list", "beat", "logo", "wall", "chapter", "flow", "layers", "quote", "chat", "hub", "prompt", "feature", "text", "notes", "timeline", "race", "table", "bill", "now", "posts", "doc")} for s in B["scenes"]], ensure_ascii=False); txt = re.sub(r"(pictures|broll)/[\w.-]+|#[0-9a-fA-F]{6}\b", "", txt); n = sorted({x.strip() for x in re.findall(r"[₹$€£]?\d(?:[\d,.]*\d)?\s?(?:%|x|×|k|M|B|\+)?(?![\w#])", txt)})
    return [f"confirm these numbers are true: {', '.join(n)}"] if n else []


def report(bad):
    for b in dict.fromkeys(bad): print("LOOK ", b)
    if not bad: print("no problems found")


def strip(d, a):
    if not re.fullmatch(r"\d*\.?\d+", a.at or "1"): die(f"strip needs one time in seconds, for example: launch.py strip {d.name} 12.4")
    film, _ = load(d, a); film.update(card()); n = 12; step = a.step; a.at = float(a.at or 1)
    with sync_playwright() as pw: s = Stage(pw, film, d, .3 if film["size"][0] > film["size"][1] else .22); blender(s, film, d); at = [max(0, a.at + (i - n // 2) * step) for i in range(n)]; ahead(s, film, d, at); fr = [(s.shot(t), f"{t:.2f}") for t in at]; s.b.close()
    print(tile(fr, 4 if film["size"][0] > film["size"][1] else 6, 480 if film["size"][0] > film["size"][1] else 236, d / "strip.jpg").name)


# ---------- render ----------
V = np.arange(256) / 255; LIN = np.where(V <= .04045, V / 12.92, ((V + .055) / 1.055) ** 2.4).astype(np.float32)
X = np.arange(4096) / 4095; GAM = (np.where(X <= .0031308, X * 12.92, 1.055 * np.maximum(X, 1e-9) ** (1 / 2.4) - .055) * 255 + .5).astype(np.uint8)
VIDEO = ["-profile:v", "high", "-bf", "2", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


def encode(s, film, lo, hi, out, scale):
    """Render one run of frames. Fast frames get several shutter samples, averaged in linear light."""
    fps = film["fps"]; N = s.page.evaluate(f"plan({lo},{hi})"); tmp = out.with_suffix(f".{os.getpid()}.mp4")
    code = ["h264_nvenc", "-preset", "p4" if scale < 1 else "p6", "-tune", "hq", "-rc", "vbr", "-cq", "23" if scale < 1 else "19", "-b:v", "0", "-spatial-aq", "1"] if film.get("nvenc") else ["libx264", "-preset", "veryfast" if scale < 1 else "slow", "-crf", "21" if scale < 1 else "17.5", "-aq-mode", "3", "-threads", "2"]
    ff = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(fps), "-i", "-", "-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p", "-c:v", *code, *VIDEO,
                           "-maxrate", "12M", "-bufsize", "24M", "-g", str(fps * 2), "-video_track_timescale", "90000", str(tmp)], stdin=subprocess.PIPE)
    for f, n in zip(range(lo, hi), N):
        t = f / fps
        if n == 1: ff.stdin.write(s.shot(t)); continue
        acc = 0
        for k in range(n): acc = acc + LIN[np.asarray(Image.open(io.BytesIO(s.shot(t + .5 / fps * (k + .5) / n, t))))]
        b = io.BytesIO(); Image.fromarray(GAM[(acc / n * 4095 + .5).astype(np.uint16)]).save(b, "JPEG", quality=96); ff.stdin.write(b.getvalue())
    ff.stdin.close()
    if ff.wait(): raise RuntimeError("ffmpeg could not write the frames")
    tmp.replace(out); return sum(N)


def worker(film, d, scale, todo, done):
    """One browser, kept open, takes runs of frames until there are none left."""
    leave()
    try:
        with sync_playwright() as pw:
            s = Stage(pw, film, d, scale)
            while (job := todo.get()) is not None: done.put((encode(s, film, *job, scale), s.errors[:]))
            s.b.close()
    except BaseException as e: done.put((None, f"{type(e).__name__}: {str(e)[:600]}"))


def names(v): return [str(x) for x in (v if isinstance(v, list) else [v])]


def printed(s, x):
    """a photo in a collage is printed in black dots on paper, a drawing keeps its colours; "print" says it otherwise"""
    return s["print"] if isinstance(s.get("print"), bool) else bool(re.match(r"search:", x) or re.search(r"\.(jpe?g|png|webp)\s*(\||$)", x, re.I) and not x.startswith("draw:"))


def moves(s): return names(s["picture"])[0].removeprefix("draw:").partition("|")[0].strip().rstrip(".") + ". " + (s["live"] if isinstance(s["live"], str) else "Slow, gentle, natural movement")


def art(d, B, W, H):
    """Everything that must be drawn or found becomes a file in pictures/. Returns ({(kind, what the brief says[, take]): {file, w, h, depth, credit}}, {"Mira:waves": pose})"""
    items, got, deep, masks, cut, poses, live = {}, {}, [], [], [], {}, []; cast = B.get("cast") or {}; NOTES.extend(f'"{m[0]}" in the looks of {n}: a picture model draws what you name. Say only what is there' for n, t in cast.items() for m in [re.search(r"\b(no|not|without|never) \w+( \w+)?", str(t), re.I)] if m); card = lambda x: isinstance(x, str) and re.match(r"(draw|search):", x)
    def want(k, x):
        if k in got or k in items: return
        if x.startswith("search:"):
            q = x[7:].strip(); r = subprocess.run([uv(), "run", "-q", "--script", str(HERE / "broll.py"), q, "--image", "--dir", str(d / "pictures")], capture_output=True, text=True)
            if r.returncode: die((r.stderr or r.stdout).strip().splitlines()[-1])
            print(r.stderr.strip(), end="\n" * bool(r.stderr.strip())); f = Path(r.stdout.strip().splitlines()[-1]); c = json.loads(f.with_suffix(".json").read_text()); w, h = Image.open(f).size; got[k] = {"file": f"pictures/{f.name}", "w": w, "h": h, "credit": c["credit"]}
        elif not x.startswith("draw:") and re.search(r"\.(jpe?g|png|webp|gif|svg|heic|avif|tiff?|bmp)$", x, re.I) and not (d / x).is_file(): die(f'no picture "{x}" in {d}/. Put the file there')
        elif not x.startswith("draw:") and (d / x).is_file(): w, h = picture_size(d / x); got[k] = {"file": x, "w": w, "h": h}
        else: items[k] = {"id": json.dumps(k, ensure_ascii=False), "text": x.removeprefix("draw:").strip(), "kind": k[0], "take": k[2] if k[0] == "full" else 1}
    every = [q for s in B["scenes"] for q in [s, *s.get("split", [])]]
    for s in (s for s in every if isinstance(s.get("cards"), list)): s["cards"] = [{"img": q.partition("|")[0].strip(), "title": q.partition("|")[2].strip()} if card(q) and not re.fullmatch(r"search:\S[^|]*", q) else q for q in s["cards"]]       # "draw: words|Title"; "search:Find it" is the icon
    for s in B["scenes"]:
        if "picture" in s: [want(("full", x.partition("|")[0].strip(), s.get("take", 1)), x.partition("|")[0].strip()) for x in names(s["picture"])]; len(names(s["picture"])) == 1 and deep.append(("full", names(s["picture"])[0].partition("|")[0].strip(), s.get("take", 1))); s.get("behind") and masks.append(deep[-1])
        if "collage" in s:
            for x in names(s["collage"]): k = ("cut", x.partition("|")[0].strip(), printed(s, x)); want(k, k[1]); cut.append(k)
        if s.get("live") and deep[-1] in got: NOTES.append(f'"live" moves drawn pictures only: {deep[-1][1]} stays still')
        elif s.get("live"): x = deep[-1][1]; secs = s.get("hold") or (.9 + .4 * len(re.sub(r"<[\d.]+>|\^", " ", str(s["vo"])).split()) if s.get("vo") else 4.5); live.append({"id": json.dumps(("full", x, s.get("take", 1)), ensure_ascii=False), "words": moves(s), "n": min(81, max(41, 4 * round(3 * secs) + 1))})
        for x in {f"{m[1]}:{m[2]}" for m in re.finditer(r"\[([A-Z][A-Za-z0-9]*):([^\]]+)\]", json.dumps(s, ensure_ascii=False)) if m[1] in cast} | ({str(s["friend"])} if s.get("friend") else set()): n, _, how = x.partition(":"); items[("pose", x)] = {"id": json.dumps(("pose", x), ensure_ascii=False), "text": f"{n} {how.strip() or 'stands and smiles'}", "kind": "pose"}
    for x in [x for s in every for x in [s.get("img"), *(q.get("img") for q in s.get("cards", []) if isinstance(q, dict)), *(s.get("wall") or []), *(q.partition("|")[0].strip() for q in s.get("compare") or [])]]: card(x) and want(("card", x), x)
    for x in dict.fromkeys(x for s in [B, *B["scenes"]] for x in own_ground(s)): want(("full", x, 1), x)
    if items or deep or cut:
        o = d / ".cache/draw"; o.mkdir(parents=True, exist_ok=True); (o / "jobs.json").write_text(json.dumps({"style": B.get("style"), "cast": cast, "seed": int(B.get("seed", 7)), "size": [W, H], "items": list(items.values()), "live": live, "cut": [{"id": json.dumps(["cut out", *k[1:]]), "from": items[k]["id"] if k in items else got[k]["file"], "print": k[2]} for k in dict.fromkeys(cut)], **{n: [items[k]["id"] if k in items else got[k]["file"] for k in ks] for n, ks in (("depth", deep), ("mask", masks))}}, ensure_ascii=False))
        if subprocess.run([uv(), "run", "-q", "--script", str(HERE / "draw.py"), str(d)]).returncode: sys.exit(1)
        R = json.loads((o / "out.json").read_text())
        for k, q in items.items(): got[k] = R[q["id"]]
        for k in deep: k in items or got[k].update(R[got[k]["file"]])
        for k in dict.fromkeys(cut): got[k] = R[json.dumps(["cut out", *k[1:]])]
        poses = {k[1]: {"src": "/p/" + q["file"], "w": q["w"], "h": q["h"]} for k, q in got.items() if k[0] == "pose"}
    return got, poses


def speech(d, B):
    """The voice is a script of its own, because it needs other libraries. It keeps every line that it has spoken."""
    for s in B["scenes"]:
        if s.get("vo") and not any(k in s for k in KINDS): line = re.fullmatch(r"[\d\s-]+", str(s["vo"])); s["talk" if line else "say"] = True if line else re.sub(r"<[\d.]+>|\^", "", s["vo"]).strip()
    if not any(s.get("vo") for s in B["scenes"]): return {}
    o = d / ".cache/voice"; o.mkdir(parents=True, exist_ok=True); (o / "brief.json").write_text(json.dumps(B, ensure_ascii=False))
    if subprocess.run([uv(), "run", "-q", "--script", str(HERE / "voice.py"), str(d)]).returncode: sys.exit(1)
    q = json.loads((o / "voice.json").read_text()); NOTES.extend(q["notes"]); return {int(k): v for k, v in q["scenes"].items()}


def segments(film, d, I, scale, cost):
    """Cut the film into short runs inside its scenes. The file name says everything the pixels depend on, so a run
    that was rendered before is used again: change one scene and only that scene and its neighbours are drawn."""
    h = hashlib.sha256(); S = I["scenes"]; fps = film["fps"]; seg = d / ".cache/seg"; seg.mkdir(parents=True, exist_ok=True); own = {}
    h.update(" ".join(FAST).encode())
    for f in sorted((HERE / "engine").rglob("*")): f.suffix in (".js", ".html", ".woff2", ".json", ".webp") and h.update(f.read_bytes())
    h.update(json.dumps([{k: v for k, v in film.items() if k not in ("brief", "clips", "shots", "images", "icons", "fontFile", "recap", "voice", "pictures", "cuts", "poses", "blends", "drawing")}, {k: v for k, v in film["brief"].items() if k != "scenes"}, scale], sort_keys=True).encode())
    if film.get("fontFile"): h.update((d / film["fontFile"]).read_bytes())
    def pictures(v):
        if isinstance(v, str): x = v.partition("|")[0].strip(); f = d / (film["shots"][x]["src"][3:] if x in film["shots"] else x); return [hashlib.sha256(f.read_bytes()).hexdigest()] if re.search(r"\.(png|jpe?g|webp|gif|svg)$", f.name, re.I) and f.is_file() else []
        return [x for q in (v.values() if isinstance(v, dict) else v if isinstance(v, list) else []) for x in pictures(q)]
    h.update(repr(pictures({k: v for k, v in film["brief"].items() if k != "scenes"})).encode())
    for i, s in enumerate(S): own[i] = [s["own"], pictures(film["brief"]["scenes"][i]), film["clips"].get(i, {}).get("dir"), film["blends"].get(s["shot"], {}).get("dir"), film["voice"].get(i), film["pictures"].get(i), film["cuts"].get(i), [v["src"] for k, v in film["poses"].items() if k in json.dumps(film["brief"]["scenes"][i], ensure_ascii=False)]]
    out = []
    for i, s in enumerate(S):
        a, b = round(s["start"] * fps), round(s["end"] * fps); slow = s["heavy"] or s["kind"] in ("globe", "recap", "wall", "picture") or "particles" in s["picks"] or s["world"] in ("waves", "dots"); n = max(1, round((b - a) / (24 if slow else 45))); k = h.copy(); k.update(json.dumps([own.get(i - 1), own[i], own.get(i + 1), [own[j] for j in s["shows"]], b - a], sort_keys=True).encode()); k = k.hexdigest()[:20]
        out += [(a + (b - a) * j // n, a + (b - a) * (j + 1) // n, seg / f"{k}-{j}of{n}.mp4", cost[i], bool(s["shot"])) for j in range(n)]      # what waits for Blender comes last
    return out


def render(d, a):
    import multiprocessing as mp
    import score
    global BLENDER; film, tune = load(d, a); film.update(card()); t0 = time.time(); scale = .5 if a.draft else 1; fps = film["fps"]
    with sync_playwright() as pw:
        s = Stage(pw, film, d, scale if any("recap" in q for q in film["brief"]["scenes"]) else .25)
        if todo := blender(s, film, d, a.draft): film["drawing"] = True; BLENDER = subprocess.Popen([uv(), "run", "-q", "--script", str(HERE / "blend.py"), "--tied", *map(str, todo)], stdin=subprocess.PIPE); atexit.register(BLENDER.terminate)
        recap(s, film, d); I = s.info; bad = [] if todo else audit(s, film, d) + s.errors; cost = s.page.evaluate("film.scenes.map(s => s.cost || 20)"); s.b.close()
    n = round(I["duration"] * fps); size = a.size or film["brief"].get("size", "16:9")
    out = Path(a.out) if a.out else d / ("draft.mp4" if a.draft else "film-plain.mp4" if a.plain else "film.mp4" if size == film["brief"].get("size", "16:9") else f"film-{size.replace(':', 'x')}.mp4")
    segs = segments(film, d, I, scale, cost); jobs = sorted({q[2]: q for q in segs if not q[2].exists()}.values(), key=lambda q: (q[4], -q[3] * (q[1] - q[0]))); J = max(1, min(a.jobs or min(max(2, cores * 3 // 4), 6 if "gl" in film or "nvenc" in film else 48), len(jobs)))      # a card slows down when many browsers share it
    print(f'{I["duration"]:.1f} s, {n} frames, {len(I["scenes"])} scenes; {sum(q[1] - q[0] for q in jobs)} frames to draw with {J if jobs else 0} browsers', flush=True)
    ctx = mp.get_context("spawn"); todo, done = ctx.Queue(), ctx.Queue(); todo.cancel_join_thread(); [todo.put(q[:3]) for q in jobs]; [todo.put(None) for _ in range(J)]; crew = [ctx.Process(target=worker, args=(film, d, scale, todo, done), daemon=True) for _ in range(J if jobs else 0)]
    with tempfile.TemporaryDirectory(dir=d, prefix=".parts-") as tmp, ProcessPoolExecutor(1, ctx, initializer=leave) as pool:
        tmp = Path(tmp); snd = pool.submit(score.soundtrack, I, tune, film, str(d), str(tmp / "sound.wav")); [p.start() for p in crew]; res = []
        while len(res) < len(jobs):
            try: r = done.get(timeout=5)
            except queue.Empty:
                if BLENDER and BLENDER.poll(): [p.terminate() for p in crew]; die("Blender could not draw a place; its message is above")
                if any(p.is_alive() for p in crew): continue
                die("the browsers stopped before the film was complete")
            if r[0] is None: [p.terminate() for p in crew]; die(r[1])
            res.append(r)
        if BLENDER:                                                          # now all places are drawn, so the check does not wait for them
            with sync_playwright() as pw: s = Stage(pw, film, d, .25); bad = audit(s, film, d) + s.errors; s.b.close()
        note = snd.result(); [p.join(20) for p in crew]; (tmp / "list").write_text("".join(in_list(q[2]) for q in segs))
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list"), "-i", str(tmp / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{n / fps:.4f}", "-movflags", "+faststart", str(out)], check=True)
    old = lambda p, secs: time.time() - p.stat().st_mtime > secs; [shutil.rmtree(p, ignore_errors=True) for p in d.glob(".parts-*") if old(p, 3600)]; keep = {q[2] for q in segs}; [f.unlink() for f in (d / ".cache/seg").glob("*.mp4") if f not in keep and old(f, 2 * 86400)]
    keep = {Path(q["dir"]).name for q in (*film["clips"].values(), *film["blends"].values())}; [shutil.rmtree(p, ignore_errors=True) for k in ("clip", "blend") for p in (d / ".cache").glob(k + "-*") if p.name not in keep and old(p, 2 * 86400)]      # frames of places and footage take the most room
    credits(film, d, out); subtitles(film, I, out); print(f"{out.name}  {out.stat().st_size / 1e6:.0f} MB in {time.time() - t0:.0f} s ({sum(r[0] for r in res)} pictures drawn); {note}")
    found = check(out, I, film)
    said = {i: q["voice"]["t"] for i, q in enumerate(I["scenes"]) if q.get("voice")}
    if said and not a.draft: (d / ".cache/voice/at.json").write_text(json.dumps(said)); subprocess.run([uv(), "run", "-q", "--script", str(HERE / "voice.py"), str(d), "--heard", str(out)])
    report(NOTES + bad + [e for r in res for e in r[1]] + found + claims(film["brief"]))


def credits(film, d, out):
    """who made what is in the film: for the text of the post"""
    found = [json.loads(f.read_text()) for f in sorted({(d / m[0]).with_suffix(".json") for m in re.finditer(r"(?:pictures|broll)/[\w.-]+", json.dumps([film["pictures"], film["shots"], film["brief"]["scenes"]]))}) if f.exists()]; drawn = any(q.get("drawn") for v in film["pictures"].values() for q in v) or bool(film["poses"]); live = any(q.get("frames") for v in film["pictures"].values() for q in v); rec = any(v.get("rec") for v in film["voice"].values())
    L = [*dict.fromkeys(f'- {q["title"]}. {q["author"]}. {q["licence"]}. {q["page"]}' for q in found)]
    for c in dict.fromkeys(beside(d, s["clip"]) for s in film["brief"]["scenes"] if s.get("clip")):         # a clip of another film brings the names of its pictures
        n = c and (Path(f"{c}.txt") if Path(f"{c}.txt").is_file() else c.parent / "credits.txt")
        if n and n.is_file() and n != d / "credits.txt": L += [x for x in n.read_text().splitlines() if x.startswith("- ") and not x.startswith(("- Voice", "- Music")) and x not in L]
    L += ["- Drawn pictures: made by a computer (MOSS-Image, Apache-2.0" + ("; movement: Wan2.2 TI2V 5B with FastWan, Apache-2.0" if live else "") + ")."] if drawn else []
    L += ["- Voice: a real recording." if rec else "- Voice: spoken by a computer (Kokoro-82M, Apache-2.0)."] if film["voice"] else []; f = film["brief"].get("music"); f = f if isinstance(f, str) and beside(d, f) else None; L += ["- Music: " + (f"{Path(f).name}, the user's own file: check its licence." if f else "none." if film["brief"].get("music") == "none" else "written by launch-film for this film, played with CC0 samples.")]
    (d / "credits.txt").write_text(f"Credits for {out.name}\n" + "\n".join(L) + ("\n\nCC BY and CC BY-SA need the author and the licence in the text of the post. NASA: name NASA, and do not suggest that NASA supports the product.\n" if any("https://" in x for x in L) else "\n")); return len(found)


def subtitles(film, I, out):
    """the spoken words as a file, for the sites that show their own; a line goes when the next one comes"""
    clock = lambda t: f"{int(t // 3600):02}:{int(t // 60 % 60):02}:{int(t % 60):02},{int(t * 1000 % 1000):03}"; C, run = [], []
    for i, q in film["voice"].items():
        for k, (a, b, w) in enumerate(q["words"]):
            run.append((I["scenes"][i]["voice"]["t"] + a, I["scenes"][i]["voice"]["t"] + b, w))
            if k + 1 == len(q["words"]) or w[-1:] in ".!?" or len(run) > 5 and w[-1:] in ",;:" or len(run) > 9: C.append((run[0][0], run[-1][1] + .15, " ".join(x[2] for x in run))); run = []
    if C: out.with_suffix(".srt").write_text("\n".join(f"{k}\n{clock(a)} --> {clock(min([b, *(x[0] for x in C[k:k + 1])]))}\n{w}\n" for k, (a, b, w) in enumerate(C, 1)))


def flashes(lum):
    """the first of more than 3 flashes in 30 frames: such light can hurt people with epilepsy. A flash is a jump up and then a jump down, however long the light stays"""
    j = [(i, v) for i, v in enumerate(np.diff(lum)) if abs(v) > 25]; up = [i for (_, u), (i, v) in zip(j, j[1:]) if u > 0 > v]; return next((a for a, b in zip(up, up[3:]) if b - a <= 30), None)


def check(f, I=None, film=None):
    """Look at the finished file, not at the plan."""
    bad = []; m = probe(f) or die(f"{f} is not a film"); W, H = 96, 54; raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-vf", f"fps=30,scale={W}:{H}:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, "u1").reshape(-1, H, W, 3).astype(np.float32); d = np.abs(np.diff(x, axis=0)).mean((1, 2, 3)); flat = x.std((1, 2)).mean(1)
    if I and abs(m["dur"] - I["duration"]) > .1: bad.append(f'the file is {m["dur"]:.2f} s long, the plan was {I["duration"]:.2f} s')
    run = 0; empty = []
    for i, v in enumerate(flat): run = run + 1 if v < 1.2 else 0; empty += [i / 30] if run == 9 else []
    bad += [f"nothing on screen near {t:.1f} s" for t in empty[:3]]
    run = best = at = 0
    for i, v in enumerate(d[:-45]): run = run + 1 if v < .1 else 0; best, at = (run, i) if run > best else (best, at)
    if best > 45: bad.append(f"nothing moves for {best / 30:.1f} s before {at / 30:.1f} s")
    if (t := flashes(x.mean((1, 2, 3)))) is not None: bad.append(f"it flashes more than 3 times in one second near {t / 30:.1f} s")
    e = subprocess.run(["ffmpeg", "-nostdin", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; tail = e[e.rfind("Summary"):]
    lu, tp = (float(re.search(r, tail)[1]) if re.search(r, tail) else -99 for r in (r"I:\s+(-?[\d.]+) LUFS", r"Peak:\s+(-?[\d.]+) dBFS"))
    if m["audio"] and not -15.5 <= lu <= -12.5 and lu > -60: bad.append(f"loudness is {lu} LUFS, wanted -14")
    if tp > -.8: bad.append(f"true peak is {tp} dB, wanted under -1")
    busy = np.mean([d[i:i + 15].sum() > 8 for i in range(0, max(1, len(d) - 14), 15)]) if len(d) > 15 else 1
    slow = film and sum(any(k in s for k in ("picture", "clip", "talk")) for s in film["brief"]["scenes"]) > len(film["brief"]["scenes"]) / 3    # pictures and people may be calm
    if busy < (.3 if film and film.get("voice") else .5) and not slow: bad.append(f"calm film: something happens in {busy:.0%} of the half-seconds" + ("" if film and film.get("voice") else ", the films we measured have 56 to 93%"))
    print(f'checked: {m["w"]}x{m["h"]} {m["fps"]:.0f} fps, {m["dur"]:.2f} s, {lu:.1f} LUFS, peak {tp:.1f} dB, movement in {busy:.0%} of half-seconds'); return bad


# ---------- the first brief ----------
def new(d, url, a):
    import draft
    d.mkdir(parents=True, exist_ok=True); out = d / "brief.json"; seen = history(); look = min(LOOKS, key=lambda k: (max([i for i, q in enumerate(seen) if q == k], default=-1), stable(d.name, k))); S = None; secs = 12
    if not url: B = {"name": d.name.replace("-", " ").title(), "accent": "#4F5BE8", "look": look, "scenes": [{"say": "Say the one thing that *matters*."}, {"prompt": "What the user types", "button": "Go"}, {"cards": ["zap:First benefit", "shield-check:Second benefit", "users:Third benefit"]}, {"logo": "One line people repeat", "cta": "Try it"}]}
    else:
        with sync_playwright() as pw: S = draft.capture(launch, pw, d, url)
        B, secs = draft.draft(S, url, look, a.secs, a.voice); a.voice and "voice" not in B and print("LOOK  the page is not in English, and the built-in voices read only English: this film has music and no voice. Your own recording can be the voice"); slug = lambda x: re.sub(r"[^a-z0-9]", "", x.lower().replace(".", "dot").replace("+", "plus"))
        for s in B["scenes"]:
            if "hub" in s: s["hub"] = [next((f"brand:{g}:{x}" for g in (slug(x), slug(x) + "dotjs") if slug(x) and brand_sign(g, d)), x) for x in s["hub"]]                 # a known name brings its sign
    if a.format: rules, F = plan(a.format); B = {k: v for k, v in B.items() if k != "scenes"} | F | ({"voice": a.voice} if a.voice else {})
    if out.exists() and not a.force: print(f"kept your {d.name}/brief.json (--force writes a new draft)")
    elif a.format: out.write_text(pretty(B)); history(B["look"]); print(f"{d.name}/brief.json  {a.format} film, {len(B['scenes'])} scenes. Fill each <<place>>, add or drop scenes, then: launch.py sheet {d.name}\n\n{rules}\n")
    else: out.write_text(pretty(B)); history(B["look"]); print(f"{d.name}/brief.json  draft with {len(B['scenes'])} scenes, about {secs:.0f} s, look {B['look']}" + (f". The page has text for no more: add scenes to reach {a.secs:.0f} s" if url and secs < a.secs * .85 else ""))
    if S:
        acts = list(dict.fromkeys(q["t"] for q in S["texts"] if q["k"] in ("a", "button") and 1 <= len(q["t"].split()) <= 4))[:14]
        print(f'pictures: {", ".join(f"{k} {v["w"]:.0f}x{v["h"]:.0f}" for k, v in S["shots"].items())}\nabout: {S["about"][:240]}\nsections: ' + " | ".join(f'{q["h"][:60]}' + (f' ({len(q["items"])} parts)' if q["items"] else "") for q in S["sections"] if q["h"])[:900] + "\nbuttons and links: " + " | ".join(acts))


def pretty(B):
    """one scene per line: cheap to read, cheap to edit"""
    j = lambda v: json.dumps(v, ensure_ascii=False); return "{\n" + "".join(f" {j(k)}: {j(v)},\n" for k, v in B.items() if k != "scenes") + ' "scenes": [\n' + ",\n".join("  " + j(x) for x in B["scenes"]) + "\n ]\n}\n"


def history(add=None):
    f = CACHE / "looks.json"; q = json.loads(f.read_text()) if f.exists() else []
    if add: f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps((q + [add])[-20:]))
    return q


def outside(d):
    """Files that the brief names but that far() does not send with the film folder: [(file, the name it gets beside the film)]"""
    f = d / "brief.json"; B = json.loads(f.read_text()) if f.exists() else {}
    names = [B.get("voice"), B.get("music")] + [s.get("clip") for s in B.get("scenes", []) if isinstance(s, dict)]; out = [(p, waits(n)) for n in names if isinstance(n, str) and "." in n and not n.startswith("search:") and (p := beside(d, n)) and (d not in Path(os.path.abspath(p)).parents or re.match(r"(film|draft).*\.mp4$|source\.", p.name))]
    return out + [(c, w + ".txt") for p, w in out if (c := p.parent / "credits.txt").is_file()]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("cmd"); p.add_argument("what", nargs="?"); p.add_argument("at", nargs="?")
    p.add_argument("--dir"); p.add_argument("--format", help="with new: the kind of film (yc story documentary explainer changelog tutorial data testimonial reel teaser hook)"); p.add_argument("--secs", type=float, default=90, help="wanted length of a draft"); p.add_argument("--voice", help="with an address or new: a voice reads the words of the page (founder clear bright deep story tale)"); p.add_argument("--size"); p.add_argument("--draft", action="store_true"); p.add_argument("--plain", action="store_true", help="without subtitles in the picture; film.srt holds them"); p.add_argument("--out"); p.add_argument("--seed", type=int); p.add_argument("--jobs", type=int); p.add_argument("--force", action="store_true"); p.add_argument("--step", type=float, default=1 / 30); p.add_argument("--here", action="store_true", help="run on this machine even if a host is set"); a = p.parse_args()
    url = lambda s: s if re.match(r"https?://", s or "") else None; name = lambda u: Path(a.dir or re.sub(r"\W+", "-", m[1] if (m := re.match(r"https?://(?:www\.)?(?:github|gitlab)\.com/[^/]+/([^/?#]+)", u)) else urlparse(u).netloc.removeprefix("www.").rsplit(".", 1)[0]).strip("-") or "film")
    if a.cmd == "gpu": return gpu(a.what)
    if a.cmd == "test": a.what = a.what or "test"
    if a.cmd == "new" and url(a.at): a.dir, a.what = a.dir or a.what, a.at              # new NAME ADDRESS
    link = url(a.cmd) or url(a.what); d = (name(link) if link else Path(a.dir or a.what or p.error("say which film, for example: launch.py sheet acme"))).resolve(); host = "" if a.here else far_host()
    if a.cmd == "test": d = Path(tempfile.gettempdir()) / "launch-film/test"       # it leaves nothing in the user's folder
    if not link and a.cmd in ("sheet", "render", "strip") and not (d / "brief.json").exists(): die(f"no {d}/brief.json. Go to the folder that holds the film, or start one with: launch.py new {d.name}")
    if host and a.cmd != "check":                                          # paths on the other side are plain folder names
        rest = [x for x in sys.argv[1:] if x != "--here"]; rest = [d.name if x == (a.dir if link else a.what) else x for x in rest]; rest = [d.name if i and rest[i - 1] == "--dir" else x for i, x in enumerate(rest)]; rest += ["--dir", d.name] if link and not a.dir else []
        sys.exit(far(host, "launch.py", rest, d, outside(d)))
    if url(a.cmd): new(d, a.cmd, a); sheet(d, a); return render(d, a)
    if a.cmd == "new": return new(d, link, a)
    if a.cmd == "test": import selftest; return selftest.run(sys.modules[__name__])
    if a.cmd == "check": return report(check(d))
    ({"sheet": sheet, "render": render, "strip": strip}.get(a.cmd) or p.error(f"unknown command {a.cmd}"))(d, a)


if __name__ == "__main__": main()
