"""The realism kit of blend.py. Each part is one function with one switch in the brief, so each can be used, changed or left out alone:

  surface()   noise in colour, height and gloss, and dark corners (ambient occlusion), on every material       "wear": 0 to 1
  scan()      a photographed surface: colour, normal, roughness and occlusion maps (Poly Haven, CC0)           "floor", "material"
  floor()     what the thing stands on, with true reflections: paper gloss mirror wet water, or a scan         "floor"
  sky()       light and background from a photographed sky or room (HDRI, Poly Haven, CC0)                     "sky"
  haze()      air that shows the light as beams                                                                "haze": 0 to 1
  specks()    dust, embers, snow, confetti or bubbles in the air                                               "air"
  SETS        names for whole places, made of the parts above                                                  "set"

Soft shadows, light that bounces, and light inside wax or marble come from Cycles itself. Colour grades are in grade.py."""
import functools, json, math, os, random, re, sys, urllib.request
from pathlib import Path
import bpy, numpy as np
from mathutils import Vector

STORE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "launch-film/polyhaven"; TAU = math.tau
FLOORS = {"concrete": ("concrete_floor_worn_001", 4), "wood": ("wood_table_001", 3.2), "oak": ("oak_veneer_01", 2.4), "planks": ("weathered_brown_planks", 3), "asphalt": ("asphalt_02", 4), "plaster": ("white_plaster_02", 3), "leather": ("brown_leather", 1.6), "denim": ("denmin_fabric_02", 1.2), "steel": ("metal_plate", 2.4), "rust": ("rusty_metal_02", 2.4), "sand": ("coast_sand_rocks_02", 5), "brick": ("red_brick", 3)}
SKIES = {"room": "studio_small_09", "loft": "brown_photostudio_02", "day": "kloofendal_48d_partly_cloudy_puresky", "sunset": "belfast_sunset_puresky", "dawn": "kloppenheim_06_puresky", "overcast": "overcast_soil_puresky", "night": "dikhololo_night", "city": "shanghai_bund", "street": "wide_street_01"}
# floor, sky; seen: the sky is also the background; power: how bright the sky is (behind the thing if it is seen); key: strength of the lamps
# beams: top or window; neon: the lamps have the colours of the brand; edge: where a table ends; lens: angle of view in degrees; low: how low the camera is
# swap: the lamps have the brand colour, the words get the opposite one
# ground: the colour that the words must stand out from, if the floor has its own
SETS = {"studio": dict(floor="paper", grade="clean"),
        "stage": dict(floor="mirror", swap=True, beams="top", haze=.6, halo=1.1, air="dust", key=.7, grade="film", low=.07),
        "gallery": dict(floor="concrete", ground=(.36, .36, .34), sky="room", power=.5, beams="window", haze=.1, air="dust", key=.8, wear=.5, grade="film", lens=30),
        "marble": dict(floor="marble", sky="room", power=.5, key=.7, grade="film", lens=30),
        "desk": dict(floor="wood", ground=(.25, .13, .08), sky="loft", seen=True, power=.2, beams="window", air="dust", key=1, wear=.5, grade="warm", lens=30, edge=5),
        "sunset": dict(floor="water", ground=(.42, .27, .14), sky="sunset", seen=True, power=.36, key=.8, haze=.2, air="dust", grade="warm", lens=38, low=.05),
        "day": dict(floor="water", ground=(.25, .36, .46), sky="day", seen=True, power=.5, key=1, haze=.1, grade="vivid", lens=38, low=.05),
        "night": dict(floor="wet", ground=(.08, .06, .08), sky="city", seen=True, power=.035, key=.35, neon=True, air="dust", grade="teal", lens=34, low=.07),
        "snow": dict(floor="snow", ground=(.86, .9, .95), sky="overcast", seen=True, power=.2, key=.7, haze=.2, air="snow", grade="cold", lens=34, low=.08)}
AIR = "dust embers snow confetti bubbles none".split()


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
    def value(s, i): return i.links[0].from_socket if i.is_linked else i.default_value if isinstance(i.default_value, (int, float)) else tuple(i.default_value)
    def grey(s, v): return s("CombineColor", Red=v, Green=v, Blue=v)
    def times(s, a, b, how=1.0): return s("Mix", 2, data_type="RGBA", blend_type="MULTIPLY", i0=how, i6=a, i7=b)
    def between(s, v, a, b, x, y): return s("MapRange", i0=v, i1=a, i2=b, i3=x, i4=y)


def surface(m, wear=.35, size=1.0):
    """what makes a clean 3D surface look real: smudges change its gloss, fine grain its height, broad stains its colour, and corners are darker"""
    N = Nodes(m); b = m.node_tree.nodes["Principled BSDF"]; I = b.inputs
    if not wear or I["Emission Strength"].default_value > 0 or I["Normal"].is_linked: return m
    p = N("TexCoord", 3); solid = I["Transmission Weight"].default_value == 0; metal = I["Metallic"].default_value > .5; r = I["Roughness"].default_value
    big = N("TexNoise", Vector=p, Scale=2.4 * size, Detail=5.0, Roughness=.62, Distortion=.3); fine = N("TexNoise", Vector=p, Scale=70 * size, Detail=3.0, Roughness=.7)
    N.put(I["Roughness"], N.between(big, .32, .7, max(.015, r - .12 * wear), min(1, r + (.30 if solid else .06) * wear)))
    N.put(I["Normal"], N("Bump", Strength=(.35 if solid and not metal else .06) * wear, Distance=.012, Height=fine))
    if solid and not metal:
        c = N.times(N.value(I["Base Color"]), N.grey(N.between(big, .28, .72, 1 - .30 * wear, 1.0)))
        N.put(I["Base Color"], N.times(c, N.grey(N.between(N("AmbientOcclusion", 1, samples=1, only_local=True, Distance=.3), .0, .8, 1 - .85 * min(1, wear + .25), 1.0))))
    return m


def get(name):
    """the files of a surface or a sky, kept on this computer; None if there is no network"""
    d = STORE / name
    if (d / "ok").exists(): return d
    load = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "launch-film/1.0"}), timeout=60).read()
    try:
        F = json.loads(load(f"https://api.polyhaven.com/files/{name}")); want = {"sky.hdr": F["hdri"]["2k"]["hdr"]} if "hdri" in F else {f"{k}.jpg": F[v]["2k"]["jpg"] for k, v in (("colour", "Diffuse"), ("normal", "nor_gl"), ("arm", "arm"))}; d.mkdir(parents=True, exist_ok=True)
        for f, q in want.items(): t = d / f".{f}.{os.getpid()}"; t.write_bytes(load(q["url"])); t.replace(d / f)
        (d / "ok").touch(); return d
    except Exception as e: print(f"blend.py: no {name} from Poly Haven ({type(e).__name__}); a plain surface is used", file=sys.stderr); return None


def scan(kind, on_plane=True, wet=0.0, tint=None):
    """a photographed surface with its colour, normal, roughness and occlusion maps. wet: how much of it lies under puddles"""
    name, tile = FLOORS[kind]; d = get(name)
    if not d: return None
    m = bpy.data.materials.new(kind); N = Nodes(m); b = m.node_tree.nodes["Principled BSDF"]; tile = tile if on_plane else tile * .45; p = N("Mapping", i0=N("TexCoord", 2 if on_plane else 3), Scale=(1 / tile,) * 3)
    img = lambda f, colour: N("TexImage", image=bpy.data.images.load(str(d / f), check_existing=True), projection="FLAT" if on_plane else "BOX", projection_blend=.25, Vector=p)
    c, n, a = img("colour.jpg", 1), img("normal.jpg", 0), img("arm.jpg", 0)
    for q in (n, a): q.node.image.colorspace_settings.name = "Non-Color"
    s = N("SeparateColor", Color=a).node; base = N.times(c, N.grey(s.outputs[0]), .9); rough, force = s.outputs[1], 1.0
    if tint: base = N.times(base, tint, .6)
    if wet:                                                                  # water lies in the low places: dark, smooth and flat, so it mirrors
        pool = N.between(N("TexNoise", Vector=N("TexCoord", 3), Scale=.42, Detail=4.0, Roughness=.5), .5 - .16 * wet, .56 - .1 * wet, 0.0, 1.0); base = N.times(base, N.grey(N.between(pool, 0.0, 1.0, .8, .35))); rough = N("Mix", i0=pool, i2=rough, i3=.025); force = N.between(pool, 0.0, 1.0, 1.0, .03)
    N.put(b.inputs["Base Color"], base); N.put(b.inputs["Roughness"], rough); N.put(b.inputs["Metallic"], s.outputs[2])
    if on_plane: N.put(b.inputs["Normal"], N("NormalMap", Strength=force, Color=n))
    else: N.put(b.inputs["Normal"], N("Bump", Strength=.35, Distance=.02, Height=N("RGBToBW", Color=c)))      # a normal map needs flat coordinates; around a body the height comes from the picture
    return m


def marble(m, dark):
    """polished stone with veins; it goes through the whole body"""
    N = Nodes(m); b = m.node_tree.nodes["Principled BSDF"]; I = b.inputs; p = N("TexCoord", 3);
    bent = N("VectorMath", operation="ADD", i0=p, i1=N("VectorMath", operation="SCALE", i0=N("TexNoise", 1, Vector=p, Scale=.9, Detail=6.0, Roughness=.6), Scale=1.5)); crack = lambda k, w: N.between(N("TexVoronoi", feature="DISTANCE_TO_EDGE", Vector=bent, Scale=k), 0.0, w, 1.0, 0.0); fade = N.between(N("TexNoise", Vector=p, Scale=.7, Detail=3.0), .38, .62, 0.0, 1.0)
    v = N("Math", operation="MULTIPLY", i0=N("Math", operation="MAXIMUM", i0=crack(.33, .022), i1=N("Math", operation="MULTIPLY", i0=crack(1.1, .02), i1=.4)), i1=fade); cloud = N("TexNoise", Vector=p, Scale=.8, Detail=5.0, Roughness=.6)
    stone, line, shade = ((.010, .010, .013), (.34, .29, .21), .5) if dark else ((.80, .79, .77), (.16, .16, .18), .72)
    N.put(I["Base Color"], N("Mix", 2, data_type="RGBA", i0=v, i6=N.times(stone, N.grey(N.between(cloud, .35, .7, shade, 1.0))), i7=line)); N.put(I["Roughness"], N.between(cloud, .3, .7, .05, .14)); N.put(I["Subsurface Weight"], 0.0 if dark else .1); N.put(I["Subsurface Scale"], .1); return m


def floor(kind, colour, dark):
    """(material, is it flat to the horizon). paper gloss mirror marble wet water snow, or the name of a scan"""
    if kind == "wet": m = scan("asphalt", wet=.75)
    elif kind in FLOORS: m = scan(kind)
    else: m = None
    if m: return m, True
    m = bpy.data.materials.new(kind); N = Nodes(m); b = m.node_tree.nodes["Principled BSDF"]; I = b.inputs; p = N("TexCoord", 3); lin = lambda c: tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c); c = lin(colour); noise = lambda k, d=4.0: N("TexNoise", Vector=p, Scale=k, Detail=d, Roughness=.6)
    if kind == "marble": return marble(m, dark), False
    if kind == "water": N.put(I["Base Color"], (.004, .012, .018)); N.put(I["Roughness"], .02); N.put(I["IOR"], 1.33); N.put(I["Normal"], N("Bump", Strength=.10, Distance=.25, Height=N("TexNoise", noise_dimensions="4D", Vector=N("Mapping", i0=p, Scale=(.55, 1.6, 1.0)), Scale=1.5, Detail=5.0, Roughness=.5, Distortion=.4))); return m, True
    if kind == "snow": N.put(I["Base Color"], (.82, .86, .92)); N.put(I["Roughness"], .7); N.put(I["Subsurface Weight"], .35); N.put(I["Subsurface Radius"], (.2, .35, .5)); N.put(I["Subsurface Scale"], .25); N.put(I["Normal"], N("Bump", Strength=.8, Distance=.35, Height=noise(.7, 9.0))); return m, True
    if kind == "mirror": r = N.between(noise(1.1, 6.0), .35, .7, .04, .16); N.put(I["Base Color"], tuple(x * .5 for x in c)); N.put(I["Specular IOR Level"], 0.0); N.put(m.node_tree.nodes["Material Output"].inputs["Surface"], N("MixShader", i0=.42, i1=b.outputs[0], i2=N("BsdfAnisotropic", Color=(1, 1, 1), Roughness=r))); return m, True      # the same reflection at every angle: no grey horizon
    if kind == "gloss": N.put(I["Base Color"], c); N.put(I["Roughness"], N.between(noise(.9, 6.0), .35, .7, .14, .3)); N.put(I["Coat Weight"], .5); return m, False
    N.put(I["Base Color"], c); N.put(I["Roughness"], .7 if dark else .55); N.put(I["Specular IOR Level"], .15 if dark else .4); N.put(I["Normal"], N("Bump", Strength=.06, Distance=.01, Height=noise(45.0))); return m, False


@functools.cache
def pixels(im): w, h = im.size; q = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(q); return q.reshape(h, w, 4)[..., :3]


def waves(m, secs, fps):
    """the water moves: its noise runs through time"""
    n = next(n for n in m.node_tree.nodes if n.type == "TEX_NOISE"); e = bpy.context.preferences.edit; old = e.keyframe_new_interpolation_type; e.keyframe_new_interpolation_type = "LINEAR"; i = n.inputs["W"]
    for f, v in ((0, 0.0), (round(secs * fps), .22 * secs)): i.default_value = v; i.keyframe_insert("default_value", frame=f)
    e.keyframe_new_interpolation_type = old


def sky(world, kind, power, seen, sun_at, plain):
    """light all around from a photographed sky. Its strength is measured, so each sky gives the same amount of light; it is turned until its
    sun stands at the angle sun_at. seen: it is also the background; without that the camera sees the colour `plain`. Returns the colour of the horizon, or None"""
    d = get(SKIES.get(kind, kind))
    if not d: return None
    im = bpy.data.images.load(str(d / "sky.hdr"), check_existing=True); w, h = im.size; q = pixels(im) @ np.array([.2126, .7152, .0722], np.float32); up = np.sin((np.arange(h) + .5) / h * math.pi - math.pi / 2)[:, None]; area = np.cos((np.arange(h) + .5) / h * math.pi - math.pi / 2)[:, None] * (math.pi / h) * (TAU / w)
    k = 8; b = q[:h // k * k, :w // k * k].reshape(h // k, k, w // k, k).mean((1, 3)); _, x = np.unravel_index(b.argmax(), b.shape); at = (.5 - (x + .5) / b.shape[1]) * TAU
    look = (.5 - (np.arange(w) + .5) / w) * TAU - at + sun_at - math.pi / 2; front = np.abs((look + math.pi) % TAU - math.pi) < .33; view = q[int(h * .5):int(h * .58)][:, front]      # what the camera has behind the thing, from the horizon to 14 degrees above it
    E = float(np.median(view)) + .15 * float(np.minimum(view, 50 * np.median(view)).mean()) if seen else float((np.minimum(q, 400) * np.maximum(up, 0) * area).sum()) / math.pi; horizon = np.maximum(np.median(pixels(im)[int(h * .5):int(h * .53)][:, front], axis=(0, 1)), 0); power = power / max(E, 1e-5)
    N = Nodes(world); t = world.node_tree; [t.nodes.remove(n) for n in list(t.nodes) if n.type != "OUTPUT_WORLD"]; v = N("Mapping", i0=N("TexCoord", 0), Rotation=(0, 0, at - sun_at)); e = N("Background", Color=N("TexEnvironment", image=im, Vector=v), Strength=power)
    if not seen: e = N("MixShader", i0=N("LightPath", 0), i1=e, i2=N("Background", Color=plain, Strength=1.0))
    N.put(t.nodes["World Output"].inputs[0], e); world.cycles.sampling_method = "MANUAL"; world.cycles.sample_map_resolution = 512; world.cycles_visibility.scatter = False; return tuple(float(x) * power for x in horizon)


def haze(amount, box, far=None):
    """air with fine dust in it: lamps that may light it become beams. far: the colour of the horizon; then things far away fade into it"""
    x, y, z = box; me = bpy.data.meshes.new("haze"); v = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-.02, 1)]; me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); o = bpy.data.objects.new("haze", me); bpy.context.collection.objects.link(o); m = bpy.data.materials.new("haze"); N = Nodes(m); t = m.node_tree; t.nodes.remove(t.nodes["Principled BSDF"]); d = (.02 if far else .05) * amount
    N.put(t.nodes["Material Output"].inputs["Volume"], N("VolumePrincipled", Color=(1, 1, 1) if not far else (.02, .02, .02), Density=d, Anisotropy=.45, Emission_Strength=d if far else 0.0, Emission_Color=far or (0, 0, 0))); me.materials.append(m); o.visible_shadow = False; bpy.context.scene.cycles.volume_bounces = 0; return o


def halo(colour, power, size, at):
    """a round glow far behind the thing; a mirror floor shows it again"""
    me = bpy.data.meshes.new("ground"); me.from_pydata([(-size, 0, -size), (size, 0, -size), (size, 0, size), (-size, 0, size)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new("ground", me); bpy.context.collection.objects.link(o); o.location = at; m = bpy.data.materials.new("halo"); N = Nodes(m); t = m.node_tree; t.nodes.remove(t.nodes["Principled BSDF"])
    r = N("VectorMath", 1, operation="LENGTH", i0=N("TexCoord", 3)); f = N("Math", operation="POWER", i0=N.between(r, 0.0, size, 1.0, 0.0), i1=2.6); N.put(t.nodes["Material Output"].inputs["Surface"], N("MixShader", i0=f, i1=N("BsdfTransparent"), i2=N("Emission", Color=colour, Strength=power))); me.materials.append(m); o.visible_diffuse = o.visible_shadow = o.visible_volume_scatter = False; return o


def specks(kind, secs, fps, room, colours, seed=5):
    """small things in the air. Each has a key only at the start and at the end, and Blender moves it between them"""
    n, r, speed, drift = {"dust": (230, (.0015, .0065), (0, 0, .03), .12), "embers": (90, (.006, .016), (0, .1, .9), .5), "snow": (420, (.010, .028), (.15, 0, -.7), .25), "confetti": (150, (.03, .06), (0, 0, -.65), .3), "bubbles": (34, (.03, .11), (0, 0, .4), .2)}[kind]; R = random.Random(seed); x, y0, y1, z = room; last = round(secs * fps) + 2; C = bpy.context.collection; mats = []
    for i, c in enumerate(colours if kind == "confetti" else [(1, .42, .1)] if kind == "embers" else [(1, 1, 1)] * (3 if kind == "dust" else 1)):
        m = bpy.data.materials.new("speck"); I = m.node_tree.nodes["Principled BSDF"].inputs; I["Base Color"].default_value = (*c, 1); I["Roughness"].default_value = .5
        if kind == "embers": I["Emission Color"].default_value = (*c, 1); I["Emission Strength"].default_value = 18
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
        o = bpy.data.objects.new("speck", shapes[i % len(shapes)]); C.objects.link(o); s = R.uniform(*r); o.scale = (s, s, s); v = Vector(speed) * R.uniform(.6, 1.4) + Vector([R.uniform(-drift, drift) for _ in range(3)]); p = Vector((R.uniform(-x, x), R.uniform(y0, y1), R.uniform(0, z))) - Vector((0, 0, min(0, v.z) * secs * R.random() + max(0, v.z) * secs * R.random())); o.location = p; o.keyframe_insert("location", frame=0); o.location = p + v * secs; o.keyframe_insert("location", frame=last)
        if kind == "confetti": a = [R.uniform(0, TAU) for _ in range(3)]; o.rotation_euler = a; o.keyframe_insert("rotation_euler", frame=0); o.rotation_euler = [q + R.uniform(-9, 9) for q in a]; o.keyframe_insert("rotation_euler", frame=last)
        o.visible_shadow = kind == "confetti"
    prefs.keyframe_new_interpolation_type = old
