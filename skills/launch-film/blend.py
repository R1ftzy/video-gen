#!/usr/bin/env -S uv run --script
# /// script
# requires-python = "==3.13.*"
# dependencies = ["bpy==5.3.1", "fonttools", "brotli", "svgelements", "pillow"]
# ///
"""Blender scenes for a film: real light, glass, metal, soft shadows. launch.py runs this for the scenes with "blender"; by hand:

  blend.py JOB.json...         draws the frames that each job describes into its folder (the page of the film shows them)
  blend.py JOB.json 40         draws only this frame
  blend.py --try icons rocket,zap,heart out.jpg [glass]      one still, to look at a material: title TEXT, icons NAMES, bars 3,5,9

Blender is a Python package here (GPL, used as a program): nothing to install, no window. With an NVIDIA card it draws there (OptiX).
The things are in this file, the light and the surfaces in engine/real.py, the colours in engine/grade.py."""
import functools, json, math, os, re, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE / "engine"))
from rig import cores, nvidia
import bpy, grade, real
from mathutils import Matrix, Vector

TAU = math.tau
clamp = lambda v, a=0.0, b=1.0: min(b, max(a, v))
mix = lambda a, b, p: a + (b - a) * p
ease = lambda p: (p := clamp(p)) * p * (3 - 2 * p)
rand = lambda *k: (hash_(json.dumps(k)) % 100003) / 100003
def hash_(s):
    x = 2166136261
    for c in s.encode(): x = (x ^ c) * 16777619 & 0xffffffff
    return x
def spring(t, f=1.6, z=.62):
    if t <= 0: return 0.0
    w = TAU * f; d = w * math.sqrt(1 - z * z); return 1 - math.exp(-z * w * t) * (math.cos(d * t) + z * w / d * math.sin(d * t))


# ---------- the parts ----------
lin = lambda c: tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c[:3]) + (1,)
PLAIN = {"clay": dict(Roughness=.62, Subsurface_Weight=.25, Subsurface_Scale=.10, Sheen_Weight=.15), "plastic": dict(Roughness=.28, Coat_Weight=.7, Coat_Roughness=.08), "paper": dict(Roughness=.95, Specular_IOR_Level=.2), "wax": dict(Roughness=.36, Subsurface_Weight=1.0, Subsurface_Scale=.34, Coat_Weight=.35, Coat_Roughness=.2),
         "glass": dict(Roughness=.02, IOR=1.46, Transmission_Weight=1.0, Coat_Weight=.4), "chrome": dict(Metallic=1.0, Roughness=.09), "gold": dict(Metallic=1.0, Roughness=.16), "brushed": dict(Metallic=1.0, Roughness=.32, Anisotropic=.8), "neon": dict(Roughness=.4, Emission_Strength=5.0)}
def material(kind, colour, rough=None, wear=0.0, tint=True):
    """one surface: a plain one (clay plastic paper wax glass chrome gold brushed neon) or a photographed one (the names in real.FLOORS)"""
    c = lin(colour)
    if kind in real.FLOORS:
        if m := real.scan(kind, False, tint=c[:3] if tint else None): return m
        kind = "clay"
    m = bpy.data.materials.new(kind); b = m.node_tree.nodes["Principled BSDF"].inputs
    if kind == "gold": c = (1.0, .62, .2, 1)
    if kind in ("chrome", "brushed"): c = (.82, .83, .85, 1)
    if kind == "glass": c = tuple(mix(1, x, .45) for x in c[:3]) + (1,)
    b["Base Color"].default_value = c
    if kind in ("clay", "wax"): b["Subsurface Radius"].default_value = tuple(max(.12, x) for x in c[:3])      # light travels furthest in the colour of the thing
    if kind == "neon": b["Emission Color"].default_value = c
    for k, x in PLAIN[kind].items(): b[k.replace("_", " ")].default_value = x
    if rough is not None: b["Roughness"].default_value = rough
    return real.surface(m, wear)


def shown(path):
    """a screen that shines: the picture as light, with a little gloss of the glass above it"""
    m = bpy.data.materials.new("screen"); t = m.node_tree; b = t.nodes["Principled BSDF"]; i = t.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(str(path)); t.links.new(i.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 1.0; b.inputs["Base Color"].default_value = (0, 0, 0, 1); b.inputs["Roughness"].default_value = .12; b.inputs["Specular IOR Level"].default_value = .35; return m


def add(data, name="thing", mat=None, at=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, data); bpy.context.collection.objects.link(o); o.location = at; o.parent = parent
    if mat: o.data.materials.append(mat)
    return o


def smooth(o, width=.02, steps=4):
    b = o.modifiers.new("bevel", "BEVEL"); b.width = width; b.segments = steps; b.limit_method = "ANGLE"
    for p in o.data.polygons: p.use_smooth = True
    return o


def slab(w, h, d, r, mat, at=(0, 0, 0), parent=None, edge=.02, name="slab", uv=False):
    """a rounded plate that stands upright and looks to -y; its middle is at `at`"""
    c = bpy.data.curves.new(name, "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = max(0, d / 2 - edge); c.bevel_depth = edge; c.bevel_resolution = 4; s = c.splines.new("POLY"); k = 10; r = min(r, w / 2, h / 2); pts = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (r - w / 2, h / 2 - r, 1), (r - w / 2, r - h / 2, 2), (w / 2 - r, r - h / 2, 3)):
        for i in range(k + 1): a = (a0 + i / k) * TAU / 4; f = 1 - edge / max(r, 1e-6) if r > edge else .001; pts.append((cx + r * f * math.cos(a), cy + r * f * math.sin(a)))
    s.points.add(len(pts) - 1)
    for p, (x, y) in zip(s.points, pts): p.co = (x, y, 0, 1)
    s.use_cyclic_u = True; o = add(c, name, mat, at, parent); o.rotation_euler = (TAU / 4, 0, 0); return o


def panel(w, h, mat, at, parent=None):
    """a flat picture that looks to -y"""
    m = bpy.data.meshes.new("panel"); m.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)]); u = m.uv_layers.new()
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): u.data[i].uv = q
    return add(m, "panel", mat, at, parent)


@functools.cache
def typeface(src, weight=750):
    """(a font that Blender reads, its widths): woff2 becomes ttf, and a font with many weights becomes one weight"""
    from fontTools.ttLib import TTFont; from fontTools.varLib import instancer
    f = TTFont(src); f.flavor = None
    if "fvar" in f: a = {x.axisTag: x for x in f["fvar"].axes}; f = instancer.instantiateVariableFont(f, {t: clamp(weight, x.minValue, x.maxValue) if t == "wght" else x.defaultValue for t, x in a.items()})
    out = Path(tempfile.mkdtemp(prefix="blend-font-")) / "font.ttf"; f.save(out); cmap, hm, u = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm; os2 = f["OS/2"]
    font = bpy.data.fonts.load(str(out)); cap = (getattr(os2, "sCapHeight", 0) or 700) / u; c = bpy.data.curves.new("H", "FONT"); c.body = "H"; c.font = font; o = add(c, "H"); bpy.context.view_layer.update(); k = o.dimensions.y / cap; bpy.data.objects.remove(o)      # Blender scales a font by its line height, not by its em
    return font, (lambda ch: k * hm[cmap[ord(ch)]][0] / u if ord(ch) in cmap else .3), cap * k


def letter(ch, size, font, mat, depth, parent=None, edge=.022):
    c = bpy.data.curves.new(ch, "FONT"); c.body = ch; c.font = font; c.size = size; c.extrude = depth / 2 * size; c.bevel_depth = edge * size; c.bevel_resolution = 5; c.offset = -edge * size * .55; c.align_x = "CENTER"; c.resolution_u = 16
    o = add(c, ch, mat, parent=parent); o.rotation_euler = (TAU / 4, 0, 0); return o


def lines_of(text, most):
    """[[(word, accent)]]: words in lines of about the same length"""
    ws = [(re.sub(r"[*_=~]", "", w), "*" in w or "_" in w or "=" in w) for w in re.sub(r"\*([^*]+)\*", lambda m: " ".join(f"*{w}*" for w in m[1].split()), text).split()]; total = sum(len(w) + 1 for w, _ in ws); n = max(1, min(3, round(total / most + .3))); out = [[]]
    for w in ws:
        if len(out) < n and out[-1] and sum(len(x) + 1 for x, _ in out[-1]) + len(w[0]) / 2 > total / n: out.append([])
        out[-1].append(w)
    return out


# ---------- the scenes: each returns (what moves: fn(t) for each frame, how wide and high it is, where the camera looks) ----------
def title(J, M):
    """solid letters that fly in one after the other and stop in front of a near wall, which takes their shadow"""
    font, adv, cap = typeface(J["font"]); W, H = J["size"]; L = lines_of(J["text"], 15 if W > 1.2 * H else 9); size = 1.0; gap = .012; rows = []; items = []; k = 0
    for i, line in enumerate(L):
        x = 0; row = []
        for w, acc in line:
            for ch in w: a = adv(ch) * size + gap; row.append((ch, x + a / 2, acc, k)); x += a
            x += adv(" ") * size; k += 1
        rows.append((row, x - adv(" ") * size))
    wide = max(w for _, w in rows); step = cap * 1.42; high = len(rows) * step - step + cap; n = 0; times = J.get("at") or []
    for i, (row, w) in enumerate(rows):
        z = (len(rows) - 1 - i) * step
        for ch, x, acc, k in row:
            hang = .24 * bool(re.search(r"[gjpqy,;]", J["text"])); o = letter(ch, size, font, M["accent"] if acc or not any(a for q, _ in rows for _, _, a, _ in q) and J["material"] in ("glass", "chrome", "gold", "neon") else M["main"], .24); t0 = (times[k] if k < len(times) else .1 + k * .22) + .035 * n % .2; items.append((o, Vector((x - w / 2, 0, z + hang)), t0, n)); n += 1
    def move(t):
        for o, p, t0, n in items: s = spring(t - t0, 1.5, .6); o.location = p + Vector(((rand(n, 3) - .5) * 2.5 * (1 - s), -5 * (1 - s), 1.6 * (1 - s))); o.rotation_euler = (TAU / 4 + .5 * (1 - s) * (rand(n) - .5), .9 * (1 - s) * (rand(n, 1) - .5), .9 * (1 - s) * (rand(n, 2) - .5)); o.scale = [1 if t > t0 else .0001] * 3
    return move, wide, high + hang, (high + hang) / 2


def tube(points, r, mat, parent, closed=False):
    c = bpy.data.curves.new("line", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 7; c.use_fill_caps = True; s = c.splines.new("POLY"); s.points.add(len(points) - 1); s.use_cyclic_u = closed
    for p, (x, y) in zip(s.points, points): p.co = (x, 0, y, 1)
    o = add(c, "line", mat, parent=parent)
    if not closed:
        for x, y in (points[0], points[-1]):
            m = bpy.data.meshes.new("end"); import bmesh; b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=20, v_segments=14, radius=r); b.to_mesh(m); b.free(); e = add(m, "end", mat, (x, 0, y), parent); [setattr(q, "use_smooth", True) for q in m.polygons]
    return o


def outline(shapes):
    """a Lucide drawing (24 x 24) as lines of points around the middle, height 1; a brand's sign is one filled path"""
    import svgelements as sv; out = []
    for tag, a in shapes:
        d = "".join(f' {k}="{v}"' for k, v in a.items() if k != "key"); doc = sv.SVG.parse(__import__("io").StringIO(f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><{tag}{d}/></svg>'))
        for e in doc.elements():
            if not isinstance(e, sv.Shape): continue
            for sub in sv.Path(e).as_subpaths():
                p = sv.Path(sub); n = max(2, min(160, int(p.length() * 3))); q = [p.point(i / n) for i in range(n + 1)]; pts = [((v.x - 12) / 24, (12 - v.y) / 24) for v in q]; ends = math.dist(pts[0], pts[-1]) < 1e-3; out.append((pts[:-1] if ends and len(pts) > 3 else pts, ends and len(pts) > 3))
    return out


def icons(J, M):
    """each icon is a thing: thick round lines on a soft tile, or free if there is only one"""
    W, H = J["size"]; q = J["items"]; n = len(q); tall = W < H; cols = n if n < 4 or not tall and n < 6 else math.ceil(n / 2) if not tall else 2; rows = math.ceil(n / cols); step = 1.42; objs = []; font = typeface(J["font"], 620)[0]
    label = any(b for _, b in q); sy = step + (.34 if label else 0)
    for i, (shape, text) in enumerate(q):
        e = add(None, "icon"); inrow = min(cols, n - i // cols * cols); x = (i % cols - (inrow - 1) / 2) * step; z = ((rows - 1) / 2 - i // cols) * sy; alone = n == 1; surf = [M["accent"], M["main"], M["second"]][i % 3]; line = M["accent"] if alone else M["light"] if i % 3 != 1 or max(J["colours"]["ground"]) > .4 else M["accent"]
        if not alone: slab(1.08, 1.08, .3, .27, surf, (0, .12, 0), e, .05)
        k = 1.6 if alone else .62
        if isinstance(shape, str): sign(shape, k, line, e, .1 if alone else 0)
        else:
            for pts, closed in outline(shape): tube([(a * k, b * k) for a, b in pts], .1 if alone else .036, line, e, closed)
            for c in e.children: c.location.y -= 0 if c.name.startswith("slab") else .075
            if alone: melt(e, line)
        if text: c = bpy.data.curves.new("label", "FONT"); c.body = text; c.font = font; c.size = .19; c.extrude = .008; c.align_x = "CENTER"; l = add(c, "label", M["ink"], (0, -.05, -.84), e); l.rotation_euler = (TAU / 4, 0, 0)
        objs.append((e, Vector((x, 0, z)), (J.get("at") or {i: .15 + i * .2 for i in range(n)})[i] if i < len(J.get("at") or range(n)) else .15 + i * .2, i))
    def move(t):
        for e, p, t0, i in objs:
            s = spring(t - t0, 1.35, .55); u = max(0, t - t0); e.location = p + Vector((0, 0, .055 * math.sin(u * 1.5 + i * 1.3) - .9 * (1 - s))); e.scale = [max(1e-4, s)] * 3; e.rotation_euler = (.10 * math.sin(u * .9 + i), .05 * math.sin(u * 1.1 + i * 2), (1 - s) * 2.4 + (.5 if n == 1 else .24) * math.sin(u * (.7 if n == 1 else .8) + i * .9))
    return move, cols * step - .3 if n > 1 else 1.9, rows * sy - .3 if n > 1 else 1.9, 0


def sign(path, size, mat, parent, back=0):
    """the filled sign of a brand (24 x 24) as a solid"""
    import svgelements as sv; c = bpy.data.curves.new("sign", "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = .035 + back; c.bevel_depth = .012; c.bevel_resolution = 3
    for sub in sv.Path(path).as_subpaths():
        p = sv.Path(sub); n = max(8, min(240, int(p.length() * 5))); q = [p.point(i / n) for i in range(n)]; s = c.splines.new("POLY"); s.points.add(n - 1); s.use_cyclic_u = True
        for a, v in zip(s.points, q): a.co = ((v.x - 12) / 24 * size, (12 - v.y) / 24 * size, 0, 1)
    o = add(c, "sign", mat, (0, -.08 + back, 0), parent); o.rotation_euler = (TAU / 4, 0, 0); return o


def logo(J, M):
    """the sign of the product as a solid thing: a plain SVG gets depth, each shape in its own colour; a picture is the face of a tile"""
    f = J["file"]; root = add(None, "logo"); had = set(bpy.data.objects); new = []
    if f.lower().endswith(".svg"): bpy.ops.import_curve.svg(filepath=f); new = [o for o in bpy.data.objects if o not in had and o.type == "CURVE"]; bpy.context.view_layer.update()
    if new:
        P = [o.matrix_world @ Vector(c) for o in new for c in o.bound_box]; lo, hi = (Vector(g(p[i] for p in P) for i in range(3)) for g in (min, max)); k = min(3.4 / (hi - lo).x, 1.9 / (hi - lo).y); wide, high = (hi - lo).x * k, (hi - lo).y * k; flip = add(None, "flip", parent=root); flip.rotation_euler = (TAU / 4, 0, 0)
        for i, o in enumerate(new):
            c = o.data; q = o.matrix_world.copy(); line = c.dimensions == "3D"; col = c.materials[0].diffuse_color[:3] if c.materials else None; srgb = col and tuple(12.92 * x if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055 for x in col); c.materials.clear(); c.materials.append(M["accent"] if not col or J["material"] in ("gold", "chrome", "brushed") and i else material(J["material"] if i or J["material"] in ("clay", "plastic", "glass", "wax") else "plastic", srgb))
            c.extrude = 0 if line else .11 / k; c.bevel_depth = (.05 if line else .016) / k; c.bevel_resolution = 4; o.parent = flip; o.matrix_parent_inverse.identity(); o.matrix_basis = Matrix.Translation((-(lo.x + hi.x) / 2 * k, -(lo.y + hi.y) / 2 * k, .03 * i)) @ Matrix.Scale(k, 4) @ q      # what comes later in the file lies in front
    else:
        from PIL import Image
        im = Image.open(f).convert("RGBA"); a = im.width / im.height; high = min(1.9, 3.4 / a); wide = high * a; r = .22 * min(wide, high); clear = im.getchannel("A").getextrema()[0] < 200; px = [p for p in im.resize((48, 48)).getdata() if p[3] > 128] or [(0, 0, 0, 255)]; light_ = sum(sum(p[:3]) for p in px) / len(px) / 765 > .6
        face = material(J["material"] if J["material"] in ("clay", "plastic", "paper") else "plastic", (.1, .1, .12) if clear and light_ else (.98, .98, .99)); pad = .24 if clear else 0; t = face.node_tree; i = t.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(f); m = t.nodes.new("ShaderNodeMix"); m.data_type = "RGBA"; b = t.nodes["Principled BSDF"]; m.inputs[6].default_value = b.inputs["Base Color"].default_value; t.links.new(i.outputs["Alpha"], m.inputs[0]); t.links.new(i.outputs["Color"], m.inputs[7]); t.links.new(m.outputs[2], b.inputs["Base Color"])
        side = material(J["material"], (.1, .1, .12) if clear and light_ else (.98, .98, .99)); slab(wide + 2 * pad + .03, high + 2 * pad + .03, .34, r + pad, side, (0, .17, 0), root, .05); o = panel(wide, high, face, (0, -.006, 0), root); clear or round_corners(o, wide, high, r); wide += 2 * pad; high += 2 * pad
    def move(t): s = spring(t - .05, 1.1, .6); root.scale = [max(1e-4, s)] * 3; root.rotation_euler = (.05 * math.sin(t * .9), 0, 2.6 * (1 - s) + .42 * math.sin(t * .75 - .4)); root.location = (0, 0, .05 * math.sin(t * 1.3))
    return move, wide, high, 0


def melt(e, mat, grain=.012):
    """many tubes become one smooth body: glass then has no walls inside"""
    bpy.context.view_layer.update(); dep = bpy.context.evaluated_depsgraph_get(); import bmesh; b = bmesh.new()
    for c in list(e.children):
        m = bpy.data.meshes.new_from_object(c.evaluated_get(dep)); m.transform(c.matrix_world); b.from_mesh(m); bpy.data.objects.remove(c)
    m = bpy.data.meshes.new("body"); b.to_mesh(m); b.free(); m.materials.clear(); o = add(m, "body", mat, parent=e); r = o.modifiers.new("melt", "REMESH"); r.mode = "VOXEL"; r.voxel_size = grain; r.use_smooth_shade = True; q = o.modifiers.new("soft", "SMOOTH"); q.iterations = 12; q.factor = .5


def device(J, M):
    """the product on a real device: aluminium, glass, and the true picture of the site on its screen"""
    from rig import picture_size
    w, h = picture_size(J["screen"]); a = w / h; root = add(None, "device"); al = material("chrome", (.30, .31, .34), .32); dark = material("plastic", (.02, .02, .025)); scr = shown(J["screen"])
    if a < .8:                                                              # a phone
        hh = 2.5; ww = hh * a; b = .055; slab(ww + 2 * b + .05, hh + 2 * b + .05, .2, .33, al, (0, .1, 0), root, .05); slab(ww + 2 * b, hh + 2 * b, .06, .3, dark, (0, .0, 0), root, .012); m = panel(ww, hh, scr, (0, -.034, 0), root); round_corners(m, ww, hh, .25)
        slab(.36, .1, .02, .05, dark, (0, -.04, hh / 2 - .13), root, .004); size = (1.9, hh + .3)
        for z, l in ((.55, .28), (.12, .42)): slab(.05, l, .05, .02, al, (ww / 2 + b + .035, .1, z), root, .012)
    else:                                                                   # a laptop: the lid opens at the start
        J["laptop"] = True
        ww = 3.4; hh = ww / a; b = .07; lid = add(None, "lid", parent=root); slab(ww + 2 * b, hh + 2 * b, .06, .12, al, (0, .03, hh / 2 + b), lid, .02); slab(ww + 1.6 * b, hh + 1.6 * b, .02, .1, dark, (0, -.004, hh / 2 + b), lid, .004); panel(ww, hh, scr, (0, -.018, hh / 2 + b), lid)
        base = slab(ww + 2 * b, 2.35, .1, .12, al, (0, -1.175, -.05), root, .03); base.rotation_euler = (0, 0, 0); k = material("plastic", (.035, .035, .04), .5)
        for r in range(5):
            for c in range(13 if r < 4 else 7):
                wd = .205 if r < 4 else (.205 if c not in (3,) else 1.35); x = -1.43 + c * .2385 if r < 4 else [-1.43, -1.19, -.95, -.03, .9, 1.15, 1.4][c]; q = slab(wd, .19, .03, .035, k, (x, -.42 - r * .235, .006), root, .008); q.rotation_euler = (0, 0, 0)
        q = slab(1.25, .72, .01, .05, material("chrome", (.18, .185, .2), .26), (0, -1.86, -.003), root, .004); q.rotation_euler = (0, 0, 0); size = (ww + .6, hh + .7)
    def move(t):
        s = spring(t - .05, .9, .8); u = ease(t / J["secs"])
        if a < .8: root.location = (0, 0, .08 * math.sin(t * 1.1) - 1.6 * (1 - s)); root.rotation_euler = (.02, .0, mix(-.95, .34, s * .62 + .38 * u) if s < 2 else 0)
        else: lid.rotation_euler = (mix(TAU * .245, -.24, ease(t / 1.15)), 0, 0); root.rotation_euler = (0, 0, mix(-.42, .2, u)); root.location = (0, .35, .105)
    return move, size[0], size[1], 0 if a < .8 else hh * .42


def round_corners(o, w, h, r):
    """a flat picture with round corners"""
    m = o.data; import bmesh; b = bmesh.new(); k = 12; pts = [(cx + r * math.cos((a + i / k) * TAU / 4), cy + r * math.sin((a + i / k) * TAU / 4)) for cx, cy, a in ((w / 2 - r, h / 2 - r, 0), (r - w / 2, h / 2 - r, 1), (r - w / 2, r - h / 2, 2), (w / 2 - r, r - h / 2, 3)) for i in range(k + 1)]
    vs = [b.verts.new((x, 0, y)) for x, y in pts]; f = b.faces.new(vs); u = b.loops.layers.uv.new()
    for l in f.loops: l[u].uv = (l.vert.co.x / w + .5, l.vert.co.z / h + .5)
    f.normal_update(); f.normal.y > 0 and f.normal_flip(); b.to_mesh(m); b.free()


def bars(J, M):
    """a chart that is built of blocks: the last one, or the one that is named, has the accent"""
    V = [float(v) for v in J["items"]]; top = max(V) or 1; n = len(V); step = 1.12; tall = 2.6; font = typeface(J["font"], 700)[0]; names = J.get("x") or []; B = []
    def word(s, size, mat, at, deep=.03): c = bpy.data.curves.new("w", "FONT"); c.body = s; c.font = font; c.size = size; c.extrude = deep; c.bevel_depth = deep / 5; c.align_x = "CENTER"; o = add(c, "w", mat, at); o.rotation_euler = (TAU / 4, 0, 0); return o
    if len(names) == 2 < n and all(re.fullmatch(r"-?\d+", str(x)) for x in names) and int(names[1]) - int(names[0]) == n - 1: names = [int(names[0]) + i for i in range(n)]
    for i, v in enumerate(V):
        hot = str(J.get("mark", "")) == str(names[i]) if J.get("mark") is not None and names else i == n - 1; h = max(.06, tall * v / top); x = (i - (n - 1) / 2) * step; o = slab(.86, h + .5, .86, .16, M["accent"] if hot else M["main"], (x, 0, 0), None, .06); val = word(J.get("unit", "").replace("#", f"{v:,.10g}") if "#" in J.get("unit", "") else f"{v:,.10g}{J.get('unit', '')}", .36 if n < 7 else .25, M["ink"], (x, 0, h + .16), .02); name = i < len(names) and word(str(names[i]), .24 if n < 9 else .17, M["ink"], (x, -.95, .05), .004); name and setattr(name, "rotation_euler", (TAU / 4 - .55, 0, 0)); B.append((o, val, h, x, (J.get("at") or [])[i] if i < len(J.get("at") or []) else .2 + i * .16))
    def move(t):
        for o, val, h, x, t0 in B: q = h * spring(t - t0, 1.1, .7) - .01; o.location = (x, 0, q - (h + .5) / 2); val.location.z = q + .16; val.scale = [max(1e-4, clamp((t - t0 - .12) * 5))] * 3
    return move, n * step, tall + .6, tall / 2


def model(J, M):
    """a 3D file of the user: made as large as the stage, on the ground, seen from all sides"""
    f = J["file"]; ext = Path(f).suffix.lower(); before = set(bpy.data.objects); go = {".glb": lambda: bpy.ops.import_scene.gltf(filepath=f), ".gltf": lambda: bpy.ops.import_scene.gltf(filepath=f), ".obj": lambda: bpy.ops.wm.obj_import(filepath=f), ".stl": lambda: bpy.ops.wm.stl_import(filepath=f), ".ply": lambda: bpy.ops.wm.ply_import(filepath=f), ".fbx": lambda: bpy.ops.import_scene.fbx(filepath=f), ".usdz": lambda: bpy.ops.wm.usd_import(filepath=f)}
    if ext not in go: sys.exit(f"blend.py: {ext} is not a 3D file that this reads: {' '.join(go)}")
    go[ext](); new = [o for o in bpy.data.objects if o not in before]; bpy.context.view_layer.update(); P = [o.matrix_world @ Vector(c) for o in new if o.type == "MESH" for c in o.bound_box]
    if not P: sys.exit("blend.py: the file has no surface to show")
    lo, hi = (Vector(f_(p[i] for p in P) for i in range(3)) for f_ in (min, max)); k = 2.5 / max(hi - lo); root = add(None, "model"); mid = (lo + hi) / 2
    for o in new:
        if o.parent is None: o.parent = root; o.matrix_parent_inverse.identity()
        if o.type == "MESH" and not o.data.materials: o.data.materials.append(M["accent"])
    root.scale = (k, k, k); base = Vector((-mid.x * k, -mid.y * k, -lo.z * k)); pivot = add(None, "pivot"); root.parent = pivot; root.location = base
    def move(t): s = spring(t, 1, .75); pivot.rotation_euler = (0, 0, -1.1 * (1 - s) - .5 + 1.5 * t / J["secs"]); pivot.scale = [max(1e-4, s)] * 3
    return move, max((hi - lo).x, (hi - lo).y) * k, (hi - lo).z * k, (hi - lo).z * k / 2


# ---------- the studio ----------
def light(at, to, size, power, colour=(1, 1, 1), y=None):
    l = bpy.data.lights.new("light", "AREA"); l.energy = power; l.size = size; l.color = colour
    if y: l.shape = "RECTANGLE"; l.size_y = y
    o = add(l, "light", at=at); o.rotation_euler = (Vector(to) - Vector(at)).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = o.visible_volume_scatter = False; return o


def lamps(w, dark, floor=.05, back=1.0):
    """soft boxes all around that only metal and glass see; without them a mirror shows the dark room. back: how bright they are behind the thing, where a mirror floor looks"""
    import numpy as np; X, Y = np.meshgrid(np.linspace(0, 1, 512), np.linspace(0, 1, 256)); v = np.where(Y > .5, .45 + 1.7 * np.exp(-(Y - .5) / .05), floor + .55 * np.clip((.5 - Y) / .16, 0, 1) ** 2); soft = lambda q, a, b, e=.02: 1 / (1 + np.exp((a - q) / e)) / (1 + np.exp((q - b) / e))
    for x0, x1, y0, y1, k in ((.02, .10, .35, .95, 3.2), (.17, .2, .2, .9, 2.4), (.30, .44, .55, .88, 3.0), (.56, .60, .25, .95, 2.6), (.68, .86, .6, .92, 3.4), (.92, .95, .2, .85, 2.2)): v += k * soft(X, x0, x1, .008) * soft(Y, y0, y1)
    v = v * (1 - (1 - back) * soft(X, .06, .44, .02))
    im = bpy.data.images.new("lamps", 512, 256, float_buffer=True); im.pixels.foreach_set(np.dstack([v, v, v * 1.03, np.ones_like(v)]).astype("f").ravel()); t = w.node_tree; n = t.nodes.new; e = n("ShaderNodeTexEnvironment"); e.image = im; b = n("ShaderNodeBackground"); b.inputs[1].default_value = .95 if dark else .8; lp = n("ShaderNodeLightPath"); add_ = n("ShaderNodeMath"); add_.operation = "MAXIMUM"; m = n("ShaderNodeMixShader"); L = t.links.new
    L(e.outputs[0], b.inputs[0]); L(lp.outputs["Is Glossy Ray"], add_.inputs[0]); L(lp.outputs["Is Transmission Ray"], add_.inputs[1]); L(add_.outputs[0], m.inputs[0]); L(t.nodes["Background"].outputs[0], m.inputs[1]); L(b.outputs[0], m.inputs[2]); L(m.outputs[0], t.nodes["World Output"].inputs[0])


THINGS = {"title": title, "icons": icons, "device": device, "logo": logo, "bars": bars, "model": model}; OWN = "floor sky haze air wear grade key power beams blur".split()
def studio(J):
    """the scene of one job: the thing, the place it stands in, the lamps and the camera. Returns (scene, what to do for the time t)"""
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; W, H = J["size"]; kind, mat = J["kind"], J["material"]; Q = J["colours"]; dark = max(Q["ground"]) < .35; name = J.get("set") or ("stage" if dark else "studio"); C = grade.palette(**{**Q, **({"ground": real.SETS[name]["ground"], "fixed": True} if "ground" in real.SETS[name] else {})}); bg = C["ground"]
    A = {"key": 1, "power": 1, "wear": .3, "haze": 0, "lens": 26, "low": None, "blur": .5, **real.SETS[name], **{k: J[k] for k in OWN if J.get(k) is not None}}; clear = mat == "glass"; brand = C["a"]
    if A.get("swap"): C["a"], C["a2"] = C["a2"], C["a"]
    s.render.engine = "CYCLES"; c = s.cycles; c.samples = J.get("samples", 16); c.use_adaptive_sampling = True; c.adaptive_threshold = .05 if c.samples < 32 else .02; c.use_denoising = True; c.max_bounces = 10 if clear else 5; c.transmission_bounces = 8 if clear else 2; c.diffuse_bounces = 2; c.glossy_bounces = 4; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.blur_glossy = 1; c.seed = 3
    s.render.resolution_x, s.render.resolution_y = W, H; s.render.resolution_percentage = J.get("percent", 100); s.render.fps = J["fps"]; s.render.use_persistent_data = True; s.render.use_motion_blur = A["blur"] > 0; s.render.motion_blur_shutter = max(.01, A["blur"]); s.view_settings.view_transform = "AgX" if A.get("seen") else "Khronos PBR Neutral"; s.view_settings.look = "AgX - Medium High Contrast" if A.get("seen") else "None"; s.render.image_settings.file_format = "PNG"; s.render.image_settings.compression = 0
    make = lambda k, col, **o: material(k, col, wear=A["wear"], **o); scanned = mat in real.FLOORS
    M = {"main": make(mat if mat not in ("gold", "neon") else "plastic", C["main"], tint=False), "accent": make(mat, C["a"]), "second": make(mat, C["a2"]), "light": make("plastic", C["light"]), "ink": material("plastic", C["ink"], .5)}
    if kind == "bars" and not scanned: M["main"] = make(mat if mat not in ("neon", "gold") else "plastic", tuple(mix(b, i, .7 if dark else .72) for b, i in zip(bg, C["ink"])))
    move, wide, high, cz = THINGS[kind](J, M); far_off = bool(A.get("seen")); stands = kind in ("title", "bars", "model") or bool(J.get("laptop"))
    # the camera. room: how much of the frame the thing may fill; up: how far it stands above the middle
    fov = math.radians(A["lens"]); cam = bpy.data.cameras.new("camera"); cam.sensor_fit = "HORIZONTAL"; cam.angle = fov if W >= H else fov * .72; ch = 2 * math.atan(math.tan(cam.angle / 2) * H / W); room = J.get("room", [.74, .62]); dist = max(wide / room[0] / 2 / math.tan(cam.angle / 2), high / room[1] / 2 / math.tan(ch / 2)) + .4; up = J.get("up", 0) * 2 * dist * math.tan(ch / 2)
    co = add(cam, "camera"); s.camera = co; cam.dof.use_dof = True; cam.dof.aperture_fstop = {"bars": 14, "title": 5.6, "icons": 4, "device": 5.6, "logo": 5.6, "model": 4}[kind] * (.6 if far_off else 1); cam.dof.focus_distance = dist
    # what it stands on
    ground, flat = real.floor(A["floor"], bg, dark); near = kind == "title" and not flat and A["floor"] == "paper"; base = 0 if stands and not near else cz - high / 2 - (1.6 if near else .75 if not flat else .35)
    if flat: X = 160 if not A.get("edge") else wide * .5 + A["edge"]; prof = [(-60, 0), (A.get("edge") or X, 0)]
    if not flat: n, far, r = 24, .75 if near else max(5, wide), 1.2 if near else 4.5; X = 80; prof = [(-60, 0)] + [(far + r * math.sin(i / n * TAU / 4), r - r * math.cos(i / n * TAU / 4)) for i in range(n + 1)] + [(far + r, 60)]      # the ground bends up into the wall, so there is no horizon
    me = bpy.data.meshes.new("ground"); me.from_pydata([(x, y, z) for y, z in prof for x in (-X, X)], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)]); [setattr(p, "use_smooth", True) for p in me.polygons]; uv = me.uv_layers.new(); [setattr(uv.data[l.index], "uv", me.vertices[l.vertex_index].co.xy) for l in me.loops]; add(me, "ground", ground, (0, 0, base))
    if flat and not far_off and A["floor"] in real.FLOORS: wall = add(bpy.data.meshes.new("ground"), "ground", real.scan("plaster") or ground); y = max(4.5, wide * 1.1); wall.data.from_pydata([(-80, 0, 0), (80, 0, 0), (80, 0, 60), (-80, 0, 60)], [], [(0, 1, 2, 3)]); wall.location = (0, y, base); uv = wall.data.uv_layers.new(); [setattr(uv.data[l.index], "uv", (wall.data.vertices[l.vertex_index].co.x, wall.data.vertices[l.vertex_index].co.z)) for l in wall.data.loops]
    # light
    k = (dist / 8) ** 2; w = bpy.data.worlds.new("world"); s.world = w; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = lin([mix(x, 1, .5) for x in bg]); b.inputs[1].default_value = .2 if dark else .3; S = max(3.2, dist * .55); t = (0, 0, cz); K = A["key"]
    horizon = A.get("sky") and real.sky(w, A["sky"], A["power"], far_off, math.radians(112), lin(bg)[:3])
    if not horizon and (mat in ("chrome", "gold", "glass", "brushed")): lamps(w, dark, .9 if kind == "bars" and clear else .05, .02 if A["floor"] == "mirror" else 1)
    one, two = (lin(C["a"])[:3], lin(C["a2"])[:3]) if A.get("neon") else ((1, .95, .88), (.86, .93, 1))
    light((-dist * .55, -dist * .5, cz + dist * .75), t, S * .6, 1000 * k * K * (3 if A.get("neon") else 1), one); light((dist * .75, -dist * .35, cz + dist * .3), t, S * .8, 220 * k * K * (9 if A.get("neon") else 1), two); rim = light((dist * .15, dist * .5, cz + dist * .8), t, S * .5, 700 * k * K, tuple(mix(1, x, .45) for x in lin(brand)[:3]) if dark else (1, 1, 1))
    if A["floor"] in ("mirror", "marble", "gloss"): rim.visible_glossy = False      # a lamp must not be seen in a mirror floor
    if not flat and not A.get("beams"): glow = light((0, far * .45, cz), (0, far + r, cz), max(1.5, wide * .45), (900 if dark else 120) * max(1, wide / 4) ** 2, tuple(mix(1, x, .8) for x in lin(brand)[:3]), y=max(1.2, high * .6)); glow.visible_glossy = glow.visible_transmission = False
    sweep = light((-dist, -dist * .6, cz + dist * .1), t, .35, 260 * k * max(.5, K), y=dist)      # a narrow light travels over the surfaces: metal and glass live from it
    if A.get("beams"): beams(A["beams"], t, wide, high, base, dist, k, lin(brand)[:3] if dark else (1, .9, .76))
    if A.get("halo"): real.halo(lin(brand)[:3], A["halo"], dist * .62, (0, dist * .75, cz + high * .2))
    if A["haze"]: real.haze(A["haze"], (150, 150, 60) if far_off else (dist * 1.6, dist * 1.6, dist * 1.1), horizon if far_off else None).location.z = base
    if A.get("air") not in (None, "none"): real.specks(A["air"], J["secs"], J["fps"], (max(wide, high) * .9, -dist * .55, dist * .4, max(high, 2) * 1.6), [lin(C[q])[:3] for q in ("a", "a2", "light")])
    low = A["low"] if A["low"] is not None else None
    def frame(t):
        move(t); p = ease(t / J["secs"]); a = mix(-.2, .16, p) * J.get("orbit", 1); e = low * mix(1.25, .9, p) if low is not None and stands else (mix(.34, .26, p) if kind == "bars" else mix(.2, .13, p)) if stands and not near else .03; d = dist * mix(1.07, .97, p); look = Vector((0, 0, cz - up)); co.location = look + Vector((math.sin(a) * math.cos(e) * d, -math.cos(a) * math.cos(e) * d, math.sin(e) * d)); co.location.z = max(co.location.z, base + .16); co.rotation_euler = (look - co.location).to_track_quat("-Z", "Y").to_euler(); cam.dof.focus_distance = max(.5, (co.location - Vector((0, 0, cz))).length - .15); x = mix(-1.3, 1.3, ease((t - J["secs"] * .25) / (J["secs"] * .6))); sweep.location = (x * dist, -dist * .55, cz + dist * .18); sweep.rotation_euler = (Vector((0, 0, cz)) - sweep.location).to_track_quat("-Z", "Y").to_euler()
    J["finish"] = A["grade"]; return s, frame


def beams(kind, to, wide, high, base, dist, k, colour):
    """lamps whose light can be seen in the air. top: three cones from above; window: the sun through a blind, with its stripes on the floor"""
    def spot(at, aim, angle, power, soft): l = bpy.data.lights.new("beam", "SPOT"); l.energy = power; l.spot_size = math.radians(angle); l.spot_blend = .35; l.shadow_soft_size = soft; l.color = tuple(mix(1, x, .55) for x in colour); o = add(l, "beam", at=at); o.rotation_euler = (Vector(aim) - Vector(at)).to_track_quat("-Z", "Y").to_euler(); return o
    if kind == "top": [spot((x * wide * .8, dist * .5, base + dist * .9), (x * wide * .34, dist * .3, base), 13, 14000 * k * (1.2 if x == 0 else .8), .06) for x in (-1, 0, 1)]
    else:
        at = Vector((-dist * .95, dist * .1, base + dist * .72)); o = spot(at, (wide * .1, .2, base + high * .3), 34, 15000 * k, .05); d = (Vector((wide * .1, .2, base + high * .3)) - at).normalized(); q = d.to_track_quat("-Z", "Y"); mid = at + d * dist * .32; r = dist * .32 * math.tan(math.radians(20)); me = bpy.data.meshes.new("blind"); v, f = [], []
        for x0, x1, y0, y1 in [(-r, r, -r + i * r / 3.5, -r + i * r / 3.5 + r / 9) for i in range(8)] + [(-r * .05, r * .05, -r, r), (-3 * r, -r * .8, -3 * r, 3 * r), (r * .8, 3 * r, -3 * r, 3 * r), (-3 * r, 3 * r, r * .82, 3 * r), (-3 * r, 3 * r, -3 * r, -r * .82)]: n = len(v); v += [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)]; f.append((n, n + 1, n + 2, n + 3))
        me.from_pydata(v, [], f); g = add(me, "ground", material("paper", (.05, .05, .05)), mid); g.rotation_euler = q.to_euler(); g.visible_camera = g.visible_glossy = False


def card(s):
    """draw on the graphics card if there is one: OptiX, else CUDA, else HIP or Metal; else on the processor"""
    if os.environ.get("LAUNCH_GPU") == "0": return "CPU"
    p = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA", "METAL", "HIP"):
        try: p.compute_device_type = kind
        except TypeError: continue                                          # this build of Blender does not know it
        p.refresh_devices(); hit = [d for d in p.devices if d.type == kind]
        if hit:
            for d in p.devices: d.use = d.type == kind
            s.cycles.device = "GPU"; s.cycles.denoiser = "OPTIX" if kind == "OPTIX" else "OPENIMAGEDENOISE"; return kind
    return "CPU"


def draw(J, frames, threads=0):
    from PIL import Image
    s, frame = studio(J); on = card(s); out = Path(J["dir"]); moving = [o for o in bpy.data.objects if not o.name.startswith(("ground", "speck", "haze", "beam"))]
    if on == "CPU" and threads: s.render.threads_mode = "FIXED"; s.render.threads = threads
    for f in range(min(frames) - 1, max(frames) + 2):                       # a key on every frame: Blender needs them to blur what is fast
        frame(max(0, f / J["fps"]))
        for o in moving: [o.keyframe_insert(k, frame=f) for k in ("location", "rotation_euler", "scale")]
        s.camera.data.dof.keyframe_insert("focus_distance", frame=f)
    for f in frames:
        p = out / f"{f + 1:05}.jpg"
        if p.exists(): continue
        raw, tmp = out / f".{f + 1:05}.png", out / f".{f + 1:05}.jpg"; s.frame_set(f); s.render.filepath = str(raw); bpy.ops.render.render(write_still=True); grade.finish(Image.open(raw).convert("RGB"), J["finish"]).save(tmp, quality=95, subsampling=0); raw.unlink(); tmp.replace(p)
    return on


def main():
    a = sys.argv[1:]; files = [x for x in a if x.endswith(".json")]; nums = [int(x) for x in a if x.isdigit()]
    if a and a[0] == "--try":
        out = Path(a[3] if len(a) > 3 else "try.jpg").resolve(); I = json.loads((HERE / "engine/icons.json").read_text(encoding="utf-8")); it = a[2].split(",") if a[1] in ("icons", "bars") else []
        J = {"kind": a[1], "items": [[I[k], t] for k, _, t in (x.partition(":") for x in it)] if a[1] == "icons" else it, "text": a[2], "file": a[2], "screen": a[2], "material": a[4] if len(a) > 4 else "plastic", "size": [1280, 720], "fps": 30, "secs": 4, "colours": {"ground": [.93, .94, .97], "ink": [.1, .11, .16], "a": [.31, .36, .91], "a2": [.95, .45, .25]}, "font": str(HERE / "engine/fonts/Geist.woff2"), "samples": 16, "dir": tempfile.mkdtemp(), **json.loads(os.environ.get("TRY") or "{}")}
        draw(J, [100]); os.replace(Path(J["dir"]) / "00101.jpg", out); return print(out)
    if not files: return print(__doc__)
    if "--part" in a: k, m, th = nums; J = json.loads(Path(files[0]).read_text(encoding="utf-8")); return draw(J, range(k, J["n"], m), th)
    m = 1 if nvidia() or cores < 16 else min(8, cores // 8)                 # one card, or on a large processor several pictures at the same time
    for f in files:
        J = json.loads(Path(f).read_text(encoding="utf-8")); t = time.time(); out = Path(J["dir"])
        if nums: draw(J, [n for n in nums if n < J["n"]]); continue
        if m == 1: on = draw(J, range(J["n"]))
        else:
            P = [subprocess.Popen([sys.executable, __file__, f, "--part", str(k), str(m), str(max(1, cores // m))], stdout=subprocess.DEVNULL) for k in range(m)]; on = f"processor, {m} at a time"
            if any([p.wait() for p in P]): sys.exit("blend.py: Blender could not draw the scene")
        (out / "ok").touch(); print(f"blender: {J['kind']}, {J['n']} frames in {time.time() - t:.0f} s ({on})", file=sys.stderr)


if __name__ == "__main__": main()
