"""The parts of the places that blend.py draws. A place is one line in SETS: a ground, a sky, lamps, air, things that stand at the sides, and a
camera. The middle of every place is calm, because the words of the film stand there.

  ground_*()   sea, street, table, room, stage, peaks; without one the camera pans slowly in the photographed sky     "ground" in SETS
  sky()        light and background from a photographed sky (Poly Haven, CC0): its light from an HDRI, its picture sharp
  scan()       a photographed surface: colour, normal, roughness and occlusion maps (Poly Haven, CC0)
  put()        photographed 3D things: books, a lamp, a plant, a chair (Poly Haven, CC0)                           "things" in SETS
  haze()       air that shows the light as beams; mist() makes far things pale                                    "haze": 0 to 1
  specks()     dust, embers, snow, confetti or bubbles in the air                                                 "air"

Everything moves at an even speed, so a longer film keeps the frames that it has. Soft shadows and light that bounces come from Cycles
itself. Colour grades are in grade.py."""
import functools, json, math, os, random, re, sys, urllib.request
from pathlib import Path
import bpy, numpy as np
from mathutils import Matrix, Vector

STORE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "launch-film/polyhaven"; TAU = math.tau; LONG = 12        # seconds: the camera is in the middle of its way after half of this. engine/film.js begins a shot again when it would become longer
FLOORS = {"concrete": ("concrete_floor_worn_001", 4), "table": ("wood_table_001", 1.1), "asphalt": ("asphalt_02", 3), "plaster": ("white_plaster_02", 3), "rock": ("aerial_rocks_02", 240)}
SKIES = {"room": "studio_small_09", "loft": "brown_photostudio_02", "day": "kloofendal_48d_partly_cloudy_puresky", "sunset": "belfast_sunset_puresky", "dawn": "kloppenheim_06_puresky", "overcast": "overcast_soil_puresky", "city": "golden_bay", "pines": "misty_pines", "winter": "snowy_forest_path_01", "stars": "rogland_clear_night"}
# ground, sky (seen: it is the background too; sun: where its sun stands, 90 is straight ahead; power: how bright), key: strength of the lamps, beams: top or window
# eye: height of the camera; line: height of the horizon in the frame, 0 is the top; lens: angle of view; go: metres to the side and ahead in 6 seconds; pan: degrees in 6 seconds; focus, stop: the sharp distance and the opening of the lens
SETS = {"sea": dict(ground="sea", sky="day", seen=True, power=.30, key=0, grade="film", lens=46, eye=2.4, line=.60, go=(.5, 1.6), sun=140),
        "sunset": dict(ground="sea", sky="sunset", seen=True, power=.26, key=0, grade="warm", lens=46, eye=2.0, line=.62, go=(.5, 1.4), sun=108, mist=900),
        "mountains": dict(ground="peaks", sky="dawn", seen=True, power=.30, key=0, grade="film", lens=42, eye=520, line=.52, go=(60, 90), sun=165, mist=5200),
        "forest": dict(sky="pines", seen=True, power=.30, key=0, grade="cold", lens=44, line=.62, pan=7, sun=0),
        "winter": dict(sky="winter", seen=True, power=.45, key=0, grade="film", lens=44, line=.62, pan=7, sun=0, air="snow"),
        "night": dict(sky="stars", seen=True, power=.10, key=0, grade="film", lens=60, line=.86, pan=6, sun=90),
        "city": dict(ground="street", sky="city", seen=True, power=.10, key=.12, neon=True, grade="teal", lens=40, eye=.5, line=.62, go=(.25, .35), focus=6, stop=2.8, sun=300),
        "desk": dict(ground="table", sky="loft", seen=True, power=.16, key=.5, beams="window", grade="warm", lens=40, eye=.25, dist=1.75, line=.36, go=(.07, .1), focus=1.75, stop=2.0, sun=120, air="dust",
                     things=[("book_encyclopedia_set_01", -.70, .16, .35, 1), ("potted_plant_04", .74, .22, 0, 1.2), ("desk_lamp_arm_01", -.56, .66, 2.4, 1), ("ceramic_vase_03", .54, .66, 0, 1)]),
        "gallery": dict(ground="room", sky="room", power=.42, key=.9, beams="window", haze=.12, grade="film", lens=48, eye=1.5, line=.60, go=(.2, .3), air="dust", dist=5.6,
                        things=[("potted_plant_01", 3.0, 3.6, 0, 2.4), ("modern_arm_chair_01", -3.0, 3.1, .7, 1)]),
        "stage": dict(ground="stage", key=.7, beams="top", haze=1, grade="film", lens=40, eye=.9, line=.62, go=(.2, .5), air="dust", halo=4)}
OWN = "haze air grade key power blur".split()                               # what a film may change in every place


# ---------- small helpers ----------
lin = lambda c: tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c[:3]) + (1,)
mix = lambda a, b, p: a + (b - a) * p
def add(data, name="thing", mat=None, at=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, data); bpy.context.collection.objects.link(o); o.location = at; o.parent = parent
    if mat: o.data.materials.append(mat)
    return o


def sheet(name, mat, corners, at=(0, 0, 0)):
    """a flat piece with 1 metre of picture on each metre"""
    me = bpy.data.meshes.new(name); me.from_pydata(corners, [], [tuple(range(len(corners)))]); uv = me.uv_layers.new(); flat = max(range(3), key=lambda i: abs(me.polygons[0].normal[i])); a, b = [i for i in range(3) if i != flat]
    for l in me.loops: q = me.vertices[l.vertex_index].co; uv.data[l.index].uv = (q[a], q[b])
    return add(me, name, mat, at)


class Nodes:
    """short hand for shader nodes. N("TexNoise", Scale=4, Vector=p) makes one and gives its first output; an input is a value or the
    output of another node, i6=... names an input by its number, and a small letter sets a property of the node"""
    def __init__(s, owner): s.t = owner.node_tree
    def __call__(s, kind, out=0, **put):
        n = s.t.nodes.new("ShaderNode" + kind)
        for k, v in put.items():
            if k[0].islower() and not re.fullmatch(r"i\d+", k): setattr(n, k, v); continue
            s.put(n.inputs[int(k[1:]) if k[0] == "i" else k.replace("_", " ")], v)
        return n.outputs[out]
    def put(s, i, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, i)
        else: i.default_value = (*v, 1) if isinstance(v, tuple) and len(v) == 3 and i.type == "RGBA" else v
    def grey(s, v): return s("CombineColor", Red=v, Green=v, Blue=v)
    def times(s, a, b, how=1.0): return s("Mix", 2, data_type="RGBA", blend_type="MULTIPLY", i0=how, i6=a, i7=b)
    def blend(s, k, a, b): return s("Mix", 2, data_type="RGBA", i0=k, i6=a, i7=b)
    def between(s, v, a, b, x, y): return s("MapRange", i0=v, i1=a, i2=b, i3=x, i4=y)


def plain(colour, rough=.5, **more):
    m = bpy.data.materials.new("plain"); I = m.node_tree.nodes["Principled BSDF"].inputs; I["Base Color"].default_value = (*colour, 1); I["Roughness"].default_value = rough
    for k, v in more.items(): I[k.replace("_", " ")].default_value = v
    return m


def curves(a): return [c for l in a.layers for q in l.strips for b in q.channelbags for c in b.fcurves]


def moving(socket, a, b, last):
    """a value that goes evenly from a to b, and on"""
    e = bpy.context.preferences.edit; old = e.keyframe_new_interpolation_type; e.keyframe_new_interpolation_type = "LINEAR"
    for f, v in ((0, a), (last, b)): socket[0].__setattr__(socket[1], v); socket[0].keyframe_insert(socket[1], frame=f)
    e.keyframe_new_interpolation_type = old


# ---------- from Poly Haven ----------
NEED = {"surface": ("colour.jpg", "normal.jpg", "arm.jpg"), "sky": ("sky.hdr", "sky.jpg"), "thing": ("thing.gltf",)}
def get(kind, name):
    """the files of a surface, a sky or a 3D thing, kept on this computer; None if there is no network"""
    d = STORE / name
    if (d / "ok").exists() and all((d / f).exists() for f in NEED[kind]): return d
    load = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "launch-film/1.0"}), timeout=120).read()
    try:
        F = json.loads(load(f"https://api.polyhaven.com/files/{name}"))
        want = {"sky.hdr": F["hdri"]["2k"]["hdr"], "sky.jpg": F["tonemapped"]} if kind == "sky" else {f"{k}.jpg": F[v]["2k"]["jpg"] for k, v in (("colour", "Diffuse"), ("normal", "nor_gl"), ("arm", "arm"))} if kind == "surface" else {"thing.gltf": (g := F["gltf"]["1k"]["gltf"]), **g["include"]}
        for f, q in want.items():
            t = (d / f).resolve(); assert t.is_relative_to(d.resolve()), f
            if not t.exists(): t.parent.mkdir(parents=True, exist_ok=True); p = t.with_name(f".{t.name}.{os.getpid()}"); p.write_bytes(load(q["url"])); p.replace(t)
        (d / "ok").touch(); return d
    except Exception as e: print(f"blend.py: no {name} from Poly Haven ({type(e).__name__}); the place is drawn without it", file=sys.stderr); return None


def scan(kind, wet=0.0, tint=None):
    """a photographed surface with its colour, normal, roughness and occlusion maps. wet: how much of it lies under puddles"""
    name, tile = FLOORS[kind]; d = get("surface", name)
    if not d: return plain((.18, .18, .18), .7)
    m = bpy.data.materials.new(kind); N = Nodes(m); b = m.node_tree.nodes["Principled BSDF"]; p = N("Mapping", i0=N("TexCoord", 2), Scale=(1 / tile,) * 3); img = lambda f: N("TexImage", image=bpy.data.images.load(str(d / f), check_existing=True), Vector=p); c, n, a = img("colour.jpg"), img("normal.jpg"), img("arm.jpg")
    for q in (n, a): q.node.image.colorspace_settings.name = "Non-Color"
    s = N("SeparateColor", Color=a).node; base = N.times(c, N.grey(s.outputs[0]), .9); rough, force = s.outputs[1], 1.0
    if tint: base = N.times(base, tint, 1.0)
    if wet:                                                                  # water lies in the low places: dark, smooth and flat, so it mirrors
        pool = N.between(N("TexNoise", Vector=N("TexCoord", 3), Scale=.55, Detail=4.0, Roughness=.5), .5 - .16 * wet, .56 - .1 * wet, 0.0, 1.0); base = N.times(base, N.grey(N.between(pool, 0.0, 1.0, .8, .35))); rough = N("Mix", i0=pool, i2=rough, i3=.02); force = N.between(pool, 0.0, 1.0, 1.0, .03)
    N.put(b.inputs["Base Color"], base); N.put(b.inputs["Roughness"], rough); N.put(b.inputs["Metallic"], s.outputs[2]); N.put(b.inputs["Normal"], N("NormalMap", Strength=force, Color=n)); return m


def put(things):
    """photographed things at their places; the same thing is loaded one time"""
    made = {}
    for name, x, y, turn, size in things:
        if name not in made:
            d = get("thing", name); before = set(bpy.data.objects); made[name] = None
            if not d: continue
            bpy.ops.import_scene.gltf(filepath=str(d / "thing.gltf")); new = [o for o in bpy.data.objects if o not in before]; c = made[name] = bpy.data.collections.new(name); bpy.context.view_layer.update()
            low = min((o.matrix_world @ Vector(q)).z for o in new if o.type == "MESH" for q in o.bound_box); side = [(o.matrix_world @ Vector(q)) for o in new if o.type == "MESH" for q in o.bound_box]; c.instance_offset = (sum(q.x for q in side) / len(side), sum(q.y for q in side) / len(side), low)
            for o in new: [k.objects.unlink(o) for k in list(o.users_collection)]; c.objects.link(o)
        if made[name]: o = add(None, "thing", at=(x, y, 0)); o.instance_type = "COLLECTION"; o.instance_collection = made[name]; o.rotation_euler = (0, 0, turn); o.scale = (size,) * 3


@functools.cache
def pixels(im): w, h = im.size; q = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(q); return q.reshape(h, w, 4)[..., :3]


def sky(world, kind, power, seen, sun_at, plain_):
    """light all around from a photographed sky. Its strength is measured, so each sky gives the same amount of light; it is turned until its
    sun stands at the angle sun_at. seen: the camera sees it too, as a sharp photo; without that it sees the colour plain_. Returns the colour of the horizon"""
    d = get("sky", SKIES[kind])
    if not d: return None
    im = bpy.data.images.load(str(d / "sky.hdr"), check_existing=True); w, h = im.size; q = pixels(im) @ np.array([.2126, .7152, .0722], np.float32); lat = (np.arange(h) + .5) / h * math.pi - math.pi / 2; area = np.cos(lat)[:, None] * (math.pi / h) * (TAU / w)
    k = 8; b = q[:h // k * k, :w // k * k].reshape(h // k, k, w // k, k).mean((1, 3)); _, x = np.unravel_index(b.argmax(), b.shape); at = (.5 - (x + .5) / b.shape[1]) * TAU; look = (.5 - (np.arange(w) + .5) / w) * TAU - at + sun_at - math.pi / 2; front = np.abs((look + math.pi) % TAU - math.pi) < .4; rows = slice(int(h * .5), int(h * .58))      # what the camera sees, from the horizon to 14 degrees above it
    E = float(np.median(q[rows][:, front])) if seen else float((np.minimum(q, 400) * np.maximum(np.sin(lat)[:, None], 0) * area).sum()) / math.pi; power = power / max(E, 1e-5); far = np.maximum(np.median(pixels(im)[int(h * .5):int(h * .53)][:, front], axis=(0, 1)), 0) * power
    N = Nodes(world); t = world.node_tree; [t.nodes.remove(n) for n in list(t.nodes) if n.type != "OUTPUT_WORLD"]; v = N("Mapping", i0=N("TexCoord", 0), Rotation=(0, 0, at - sun_at)); e = N("Background", Color=N("TexEnvironment", image=im, Vector=v), Strength=power)
    if seen:                                                                 # the photo has the same brightness as the light, but eight times as many points
        j = bpy.data.images.load(str(d / "sky.jpg"), check_existing=True); W, H = j.size; p = pixels(j)[int(H * .5):int(H * .58):4, ::4]; p = np.where(p <= .04045, p / 12.92, ((p + .055) / 1.055) ** 2.4) @ np.array([.2126, .7152, .0722], np.float32); f = np.abs(((.5 - (np.arange(p.shape[1]) + .5) / p.shape[1]) * TAU - at + sun_at - math.pi / 2 + math.pi) % TAU - math.pi) < .4; E = float(np.median(p[:, f])) * power
        photo = N("Background", Color=N("TexEnvironment", image=j, Vector=v), Strength=float(np.median(q[rows][:, front])) * power / max(1e-4, float(np.median(p[:, f]))))
    e = N("MixShader", i0=N("LightPath", 0), i1=e, i2=photo if seen else N("Background", Color=plain_, Strength=1.0)); N.put(t.nodes["World Output"].inputs[0], e); world.cycles.sampling_method = "MANUAL"; world.cycles.sample_map_resolution = 512; world.cycles_visibility.scatter = False; return tuple(float(x) for x in far)


# ---------- the grounds ----------
def mist(m, far, colour):
    """far things become pale: the colour of the horizon covers a surface with the distance"""
    N = Nodes(m); o = m.node_tree.nodes["Material Output"].inputs["Surface"]; s = o.links[0].from_socket; d = N("CameraData", 1); N.put(o, N("MixShader", i0=N("Math", operation="SUBTRACT", i0=1.0, i1=N("Math", operation="EXPONENT", i0=N("Math", operation="DIVIDE", i0=d, i1=-float(far)))), i1=s, i2=N("Emission", Color=tuple(colour), Strength=1.0)))


def noise2(x, y, seed):
    """Perlin noise on arrays"""
    p = np.random.default_rng(seed).permutation(256); p = np.concatenate([p, p]); xi, yi = np.floor(x).astype(int), np.floor(y).astype(int); xf, yf = x - xi, y - yi; xi &= 255; yi &= 255; u, v = (t * t * t * (t * (t * 6 - 15) + 10) for t in (xf, yf))
    g = lambda h, a, b: np.cos(h * TAU / 256) * a + np.sin(h * TAU / 256) * b; q = lambda i, j: p[p[(xi + i) & 255] + ((yi + j) & 255)]; a, b, c, d = g(q(0, 0), xf, yf), g(q(1, 0), xf - 1, yf), g(q(0, 1), xf, yf - 1), g(q(1, 1), xf - 1, yf - 1); return mix(mix(a, b, u), mix(c, d, u), v)


def hills(name, m, x0, x1, y0, y1, n, height):
    """a ground whose height is height(x, y)"""
    X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, n)); v = np.stack([X, Y, height(X, Y)], -1).reshape(-1, 3); i = np.arange(n * n).reshape(n, n); f = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
    me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set("co", v.ravel()); me.loops.add(f.size); me.loops.foreach_set("vertex_index", f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set("loop_start", np.arange(0, f.size, 4)); me.polygons.foreach_set("use_smooth", np.ones(len(f), bool)); uv = me.uv_layers.new(); uv.data.foreach_set("uv", v[f.ravel()][:, :2].ravel()); me.update(); return add(me, name, m)


def ground_sea(J, A, brand):
    """real waves: Blender's model of an ocean, with small ripples on them"""
    m = plain((.003, .014, .020), .06, IOR=1.33); N = Nodes(m); b = m.node_tree.nodes["Principled BSDF"].inputs; r = N("TexNoise", noise_dimensions="4D", Vector=N("Mapping", i0=N("TexCoord", 3), Scale=(.8, 1.3, 1.0)), Scale=2.6, Detail=5.0, Roughness=.55); N.put(b["Normal"], N("Bump", Strength=.16, Distance=.12, Height=r)); last = LONG * J["fps"]; moving((r.node.inputs["W"], "default_value"), 0.0, .3 * LONG, last)
    o = add(bpy.data.meshes.new("ground"), "ground", m, (-190, -14, 0)); q = o.modifiers.new("sea", "OCEAN"); q.geometry_mode = "GENERATE"; q.spatial_size = 64; q.resolution = q.viewport_resolution = 15; q.repeat_x = 6; q.repeat_y = 8; q.wave_scale = A.get("waves", .55); q.wave_scale_min = .01; q.choppiness = 1.15; q.wind_velocity = 6.5; q.wave_alignment = .25; q.damping = .4; q.random_seed = 4; moving((q, "time"), 0.0, .8 * LONG, last)
    if A.get("mist"): mist(m, A["mist"], A["far"])
    sheet("ground", m, [(-3000, 480, -.1), (3000, 480, -.1), (3000, 3500, -.1), (-3000, 3500, -.1)])


def ground_street(J, A, brand): sheet("ground", scan("asphalt", wet=.8), [(-60, -20, 0), (60, -20, 0), (60, 90, 0), (-60, 90, 0)])


def ground_table(J, A, brand): sheet("ground", scan("table"), [(-1.7, -2.2, 0), (1.7, -2.2, 0), (1.7, .95, 0), (-1.7, .95, 0)])


def ground_room(J, A, brand):
    sheet("ground", scan("concrete"), [(-30, -20, 0), (30, -20, 0), (30, 4.6, 0), (-30, 4.6, 0)]); sheet("ground", scan("plaster", tint=(.62, .60, .57)), [(-30, 4.6, 0), (30, 4.6, 0), (30, 4.6, 14), (-30, 4.6, 14)])


def ground_stage(J, A, brand):
    """a dark floor that mirrors the same at every angle, and a round glow far behind"""
    m = plain((.012, .012, .015), .3, Specular_IOR_Level=0.0); N = Nodes(m); t = m.node_tree.nodes; N.put(t["Material Output"].inputs["Surface"], N("MixShader", i0=.5, i1=t["Principled BSDF"].outputs[0], i2=N("BsdfAnisotropic", Color=(1, 1, 1), Roughness=N.between(N("TexNoise", Vector=N("TexCoord", 3), Scale=1.1, Detail=6.0), .35, .7, .05, .2)))); sheet("ground", m, [(-160, -20, 0), (160, -20, 0), (160, 160, 0), (-160, 160, 0)])
    m = bpy.data.materials.new("halo"); N = Nodes(m); t = m.node_tree; t.nodes.remove(t.nodes["Principled BSDF"]); r = A["halo"]; f = N("Math", operation="POWER", i0=N.between(N("VectorMath", 1, operation="LENGTH", i0=N("TexCoord", 3)), 0.0, float(r), 1.0, 0.0), i1=2.6); N.put(t.nodes["Material Output"].inputs["Surface"], N("MixShader", i0=f, i1=N("BsdfTransparent"), i2=N("Emission", Color=brand, Strength=.55))); o = sheet("ground", m, [(-r, 0, -r), (r, 0, -r), (r, 0, r), (-r, 0, r)], (0, 9, 1.2)); o.visible_diffuse = o.visible_shadow = o.visible_volume_scatter = False


def ground_peaks(J, A, brand):
    """mountains: sharp ridges from folded noise, snow where the ground is not too steep"""
    def height(x, y):
        x, y = x / 2600, y / 2600; wx, wy = x + .22 * noise2(x * 1.3, y * 1.3, 11), y + .22 * noise2(x * 1.3 + 7, y * 1.3, 12); z = 0; w = 1.0; k = 1.0; a = .5
        for i in range(10): r = (1 - np.abs(noise2(wx * k * 1.7 + 3.1 * i, wy * k * 1.7, 20 + i)) * 1.9).clip(0, 1) ** 2; z = z + a * r * w; w = (r * 1.7).clip(0, 1); a *= .5; k *= 2.03
        far = ((y * 2600 - 900) / 3400).clip(0, 1); side = (np.abs(x) * 2600 / 2100).clip(0, 1) ** 1.4; return 1750 * z * (.10 + .55 * far * (.45 + .55 * side) + .42 * side) - 120
    m = scan("rock"); N = Nodes(m); b = m.node_tree.nodes["Principled BSDF"].inputs; rock = b["Base Color"].links[0].from_socket; g = N("NewGeometry", 1); up = N("SeparateXYZ", 2, i0=g); z = N("SeparateXYZ", 2, i0=N("NewGeometry", 0)); grain = N("TexNoise", Vector=N("TexCoord", 3), Scale=.012, Detail=8.0, Roughness=.65)
    s = N("Math", operation="MULTIPLY", i0=N.between(N("Math", operation="ADD", i0=up, i1=N("Math", operation="MULTIPLY", i0=grain, i1=.35)), .80, .94, 0.0, 1.0), i1=N.between(N("Math", operation="ADD", i0=z, i1=N("Math", operation="MULTIPLY", i0=grain, i1=500.0)), 260.0, 520.0, 0.0, 1.0)); N.put(b["Base Color"], N.blend(s, N.times(rock, (.55, .53, .52)), (.86, .89, .94))); hills("ground", m, -5200, 5200, 60, 9800, 1500, height); mist(m, A["mist"], A["far"])


# ---------- the light and the air ----------
def light(at, to, size, power, colour=(1, 1, 1)):
    l = bpy.data.lights.new("light", "AREA"); l.energy = power; l.size = size; l.color = colour; o = add(l, "light", at=at); o.rotation_euler = (Vector(to) - Vector(at)).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = o.visible_volume_scatter = o.visible_glossy = False; return o


def lamps(A, dist, brand, second):
    """soft lamps outside the frame, and beams that can be seen in the air. top: three cones from above; window: the sun through a window, with its bars on the wall"""
    k = (dist / 8) ** 2; K = A["key"]; one, two = (brand, second) if A.get("neon") else ((1, .95, .88), (.86, .93, 1)); light((-dist * .55, -dist * .5, dist * .75), (0, 0, .5), dist * .33, 1000 * k * K * (3 if A.get("neon") else .5), one); light((dist * .75, -dist * .35, dist * .4), (0, 0, .5), dist * .44, 220 * k * K * (9 if A.get("neon") else 1), two)
    def spot(at, aim, angle, power, soft, col): l = bpy.data.lights.new("beam", "SPOT"); l.energy = power; l.spot_size = math.radians(angle); l.spot_blend = .35; l.shadow_soft_size = soft; l.color = col; o = add(l, "beam", at=at); o.rotation_euler = (Vector(aim) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    if A.get("beams") == "top": [spot((x * 4.2, 4, 7.4), (x * 2.1, 2.6, 0), 13, 14000 * k * (1.1 if x == 0 else .8), .06, tuple(mix(1, v, .6) for v in brand)) for x in (-1, 0, 1)]
    if A.get("beams") == "window":
        s = dist / 5.6; at = Vector((-6.4, -3.2, 5.2)) * s; aim = Vector((.7, 4.6 if A["ground"] == "room" else .4, 1.6 if A["ground"] == "room" else 0)) * s; spot(at, aim, 40, 9000 * s * s * K, .05 * s, (1, .87, .70)); q = (aim - at).normalized(); mid = at + q * 2.2 * s; r = 2.2 * s * math.tan(math.radians(20)); v, f = [], []
        for x0, x1, y0, y1 in [(-3 * r, -r * .74, -3 * r, 3 * r), (r * .74, 3 * r, -3 * r, 3 * r), (-3 * r, 3 * r, r * .8, 3 * r), (-3 * r, 3 * r, -3 * r, -r * .8), (-r * .04, r * .04, -r, r), (-r, r, -r * .31, -r * .24), (-r, r, r * .24, r * .31)]: n = len(v); v += [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)]; f.append((n, n + 1, n + 2, n + 3))
        me = bpy.data.meshes.new("window"); me.from_pydata(v, [], f); g = add(me, "ground", plain((.05, .05, .05)), mid); g.rotation_euler = q.to_track_quat("-Z", "Y").to_euler(); g.visible_camera = g.visible_glossy = False


def haze(amount, box):
    """air with fine dust in it: lamps that may light it become beams"""
    x, y, z = box; me = bpy.data.meshes.new("haze"); v = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-.02, 1)]; me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); o = add(me, "haze"); m = bpy.data.materials.new("haze"); N = Nodes(m); t = m.node_tree; t.nodes.remove(t.nodes["Principled BSDF"])
    N.put(t.nodes["Material Output"].inputs["Volume"], N("VolumePrincipled", Color=(1, 1, 1), Density=.05 * amount, Anisotropy=.45)); me.materials.append(m); o.visible_shadow = False; bpy.context.scene.cycles.volume_bounces = 0


def specks(kind, fps, room, colours, dist, seed=5):
    """small things in the air. Each has a key only at the start and at the end, and Blender moves it between them"""
    n, r, speed, drift = {"dust": (260, (.0003 * dist, .0010 * dist), (0, 0, .006 * dist), .02 * dist), "embers": (90, (.006, .016), (0, .1, .9), .5), "snow": (800, (.010, .028), (.15, 0, -.7), .25), "confetti": (150, (.03, .06), (0, 0, -.65), .3), "bubbles": (34, (.03, .11), (0, 0, .4), .2)}[kind]; R = random.Random(seed); x, y0, y1, z = room; last = LONG * fps; C = bpy.context.collection; mats = []
    for i, c in enumerate(colours if kind == "confetti" else [(1, .42, .1)] if kind == "embers" else [(1, 1, 1)] * (3 if kind == "dust" else 1)):
        m = bpy.data.materials.new("speck"); I = m.node_tree.nodes["Principled BSDF"].inputs; I["Base Color"].default_value = (*c, 1); I["Roughness"].default_value = .5
        if kind == "embers": I["Emission Color"].default_value = (*c, 1); I["Emission Strength"].default_value = 18
        if kind == "snow": I["Emission Color"].default_value = (1, 1, 1, 1); I["Emission Strength"].default_value = .7      # white in front of white trees too
        if kind == "dust": I["Emission Color"].default_value = (1, .95, .85, 1); I["Emission Strength"].default_value = (.08, .3, .9)[i]
        if kind == "bubbles": I["Transmission Weight"].default_value = 1; I["Roughness"].default_value = 0; I["IOR"].default_value = 1.04; I["Coat Weight"].default_value = 1; I["Thin Film Thickness"].default_value = 420
        mats.append(m)
    import bmesh; shapes = []
    for m in mats:
        me = bpy.data.meshes.new("speck")
        if kind == "confetti": me.from_pydata([(-1, -.6, 0), (1, -.6, 0), (1, .6, .25), (-1, .6, .25)], [], [(0, 1, 2, 3)])
        else: b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=3 if kind == "bubbles" else 1, radius=1); b.to_mesh(me); b.free(); [setattr(p, "use_smooth", True) for p in me.polygons]
        me.materials.append(m); shapes.append(me)
    prefs = bpy.context.preferences.edit; old = prefs.keyframe_new_interpolation_type; prefs.keyframe_new_interpolation_type = "LINEAR"
    for i in range(n):
        o = bpy.data.objects.new("speck", shapes[i % len(shapes)]); C.objects.link(o); s = R.uniform(*r); o.scale = (s, s, s); v = Vector(speed) * R.uniform(.6, 1.4) + Vector([R.uniform(-drift, drift) for _ in range(3)]); p = Vector((R.uniform(-x, x), R.uniform(y0, y1), R.uniform(0, z))) - Vector((0, 0, v.z * LONG * R.random())); o.location = p; o.keyframe_insert("location", frame=0); o.location = p + v * LONG; o.keyframe_insert("location", frame=last)
        if kind == "confetti": a = [R.uniform(0, TAU) for _ in range(3)]; o.rotation_euler = a; o.keyframe_insert("rotation_euler", frame=0); o.rotation_euler = [q + R.uniform(-9, 9) for q in a]; o.keyframe_insert("rotation_euler", frame=last)
        o.visible_shadow = kind == "confetti"
    prefs.keyframe_new_interpolation_type = old
