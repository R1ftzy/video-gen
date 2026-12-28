#!/usr/bin/env -S uv run --script
# /// script
# requires-python = "==3.13.*"
# dependencies = ["bpy==5.3.1", "pillow"]
# ///
"""The places behind the scenes of a realistic film: a sea, a wet street at night, a room with light through a window. Blender draws only the
place. All words, windows, charts and logos are flat graphics that the page of the film puts on top. launch.py runs this when the "world" of
a scene is such a place. By hand:

  blend.py JOB.json...                 draws the frames that each job describes into its folder (the page of the film shows them)
  blend.py JOB.json 40                 draws only this frame
  blend.py --try sunset out.jpg        one still of a place
  blend.py --try stage out.jpg fox.glb one still with your own 3D figure in it

Blender is a Python package here (GPL, used as a program): nothing to install, no window. With an NVIDIA card it draws there (OptiX).
The light and the surfaces are in engine/real.py, the colours in engine/grade.py."""
import json, math, os, subprocess, sys, tempfile, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE / "engine"))
from rig import cores, nvidia
import bpy, grade, real
from mathutils import Vector
from real import add, lin

TAU = math.tau


# ---------- a 3D figure of the user ----------
def points(skin, frame):
    """where the surface of the thing is at this frame, after its bones have moved it"""
    import numpy as np; bpy.context.scene.frame_set(frame); g = bpy.context.evaluated_depsgraph_get(); out = []
    for e in (o.evaluated_get(g) for o in skin): m = e.to_mesh(); v = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("co", v); out.append(np.c_[v.reshape(-1, 3), np.ones(len(v) // 3)] @ np.array(e.matrix_world).T[:, :3]); e.to_mesh_clear()
    return np.concatenate(out)


def pace(now, then, fps):
    """how far a figure goes in a second: what stands on the ground does not slide. now, then: its points at some moments, and one frame later"""
    import numpy as np; low = min(p[:, 2].min() for p in now); tall = max(p[:, 2].max() for p in now) - low; feet = [(a - b)[np.maximum(a[:, 2], b[:, 2]) < low + .02 * tall, :2] for a, b in zip(now, then)]; steps = [np.median(q, 0) for q in feet if len(q)]
    v = np.median(steps, 0) * fps if steps else np.zeros(2); return v if np.hypot(*v) > .15 * tall else np.zeros(2)


def model(J):
    """a 3D file: made as large as the stage and put on the ground. A figure repeats the movement in its file; when it walks or rolls, the ground
    goes by. Returns (what moves: fn(t), how wide and high it is)"""
    import numpy as np
    f = J["file"]; ext = Path(f).suffix.lower(); before = set(bpy.data.objects); go = {".glb": lambda: bpy.ops.import_scene.gltf(filepath=f), ".gltf": lambda: bpy.ops.import_scene.gltf(filepath=f), ".obj": lambda: bpy.ops.wm.obj_import(filepath=f), ".stl": lambda: bpy.ops.wm.stl_import(filepath=f), ".ply": lambda: bpy.ops.wm.ply_import(filepath=f), ".fbx": lambda: bpy.ops.import_scene.fbx(filepath=f), ".usdz": lambda: bpy.ops.wm.usd_import(filepath=f)}
    if ext not in go: sys.exit(f"blend.py: {ext} is not a 3D file that this reads: {' '.join(go)}")
    try: go[ext]()
    except RuntimeError as e: sys.exit(f"blend.py: Blender cannot read {Path(f).name}. Save it again without compression. {e}")
    new = [o for o in bpy.data.objects if o not in before]; skin = [o for o in new if o.type == "MESH" and o.visible_get()]; own = [q.animation_data for o in new for q in (o, getattr(o.data, "shape_keys", None)) if q and q.animation_data and q.animation_data.action]
    if not skin: sys.exit("blend.py: the file has no surface to show")
    if J.get("play"):
        acts = {a.name.split("|")[-1].lower(): a for a in bpy.data.actions}; a = acts.get(J["play"].lower()) or sys.exit(f'blend.py: {Path(f).name} has no movement "{J["play"]}". It has: {", ".join(sorted(acts)) or "none"}')
        for d in own: d.action = a; d.action_slot = d.action_slot or next(iter(d.action_suitable_slots), None)
    [c.modifiers.new("CYCLES") for a in bpy.data.actions for c in real.curves(a)]
    end = max((d.action.frame_range[1] for d in own), default=0); when = [int(end * i / 12) for i in range(12)] if own else [0]; P = [points(skin, i) for i in when]; v = Vector(pace(P, [points(skin, i + 1) for i in when], J["fps"]) if own else (0, 0))
    lo, hi = (Vector(getattr(np, q)([getattr(p, q)(0) for p in P], 0)) for q in ("min", "max")); k = 2.5 / max(hi - lo); root = add(None, "model"); mid = (lo + hi) / 2; grey = None
    for o in new:
        if o.parent is None: o.parent = root; o.matrix_parent_inverse.identity()
        if o.type == "MESH" and not o.data.materials: grey = grey or real.plain(lin(J["colours"]["a"])[:3], .5); o.data.materials.append(grey)
    root.scale = (k, k, k); pivot = add(None, "pivot"); root.parent = pivot; root.location = (-mid.x * k, -mid.y * k, -lo.z * k)
    side = -.45; J["go"] = v.length and Vector((math.cos(side), math.sin(side))) * v.length * k      # to the right, and a little towards the camera
    turn = (lambda t: side - math.atan2(v.y, v.x)) if v.length else (lambda t: -.35 + .1 * t) if own else (lambda t: -.5 + .2 * t)
    return lambda t: setattr(pivot, "rotation_euler", (0, 0, turn(t))), max((hi - lo).x, (hi - lo).y) * k, (hi - lo).z * k


# ---------- the place ----------
def place(J):
    """the scene of one job: the ground, the air, the light and the camera. Returns (scene, what to do for the time t)"""
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; W, H = J["size"]; Q = J["colours"]; brand = lin(Q["a"])[:3]
    A = {"key": 1, "power": 1, "haze": 0, "lens": 40, "eye": 1.6, "line": .62, "go": (.5, .6), "blur": .5, "air": None, **real.SETS[J["set"]], **{k: J[k] for k in real.OWN if J.get(k) is not None}}
    s.render.engine = "CYCLES"; c = s.cycles; c.samples = J.get("samples", 16); c.use_adaptive_sampling = True; c.adaptive_threshold = .05 if c.samples < 32 else .02; c.use_denoising = True; c.max_bounces = 5; c.transmission_bounces = 2; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.blur_glossy = 1; c.seed = 3
    s.render.resolution_x, s.render.resolution_y = W, H; s.render.resolution_percentage = J.get("percent", 100); s.render.fps = J["fps"]; s.render.use_persistent_data = True; s.render.use_motion_blur = A["blur"] > 0; s.render.motion_blur_shutter = max(.01, A["blur"]); s.view_settings.view_transform = "AgX" if A.get("agx") else "Khronos PBR Neutral"; s.render.image_settings.file_format = "PNG"; s.render.image_settings.compression = 0
    move, wide, high = model(J) if J.get("file") else (None, 0, 0); theirs = set(bpy.data.actions)
    # the camera stands at `eye` metres and sees the horizon at the height `line` of the frame, under the words; it goes slowly, so near things pass far things
    fov = math.radians(A["lens"]); cam = bpy.data.cameras.new("camera"); cam.sensor_fit = "HORIZONTAL"; cam.angle = fov if W >= H else fov * .72; half = math.tan(cam.angle / 2); tall = half * H / W; co = add(cam, "camera"); s.camera = co; dist = max(wide / .5 / 2 / half, high / .56 / 2 / tall, 0) + .4 if move else A.get("dist", 8)
    cam.dof.use_dof = "focus" in A or bool(move); cam.dof.aperture_fstop = A.get("stop", 2.8); cam.dof.focus_distance = dist if move else A.get("focus", 8); cam.clip_end = 4000
    world = bpy.data.worlds.new("world"); s.world = world; b = world.node_tree.nodes["Background"]; b.inputs[0].default_value = (.02, .022, .028, 1); b.inputs[1].default_value = A.get("fill", .3)
    A["far"] = A.get("sky") and real.sky(world, A["sky"], A["power"], bool(A.get("seen")), math.radians(A.get("sun", 112)), (.02, .02, .02)) or (.5, .5, .5); real.put(A.get("things", ())); A.get("ground") and getattr(real, "ground_" + A["ground"])(J, A, brand)
    if not A.get("ground"): c.samples, c.use_denoising = min(c.samples, 8), False      # only a photo and what floats in the air: nothing here is noisy
    if A.get("key"): real.lamps(A, dist, brand, lin(Q["a2"] or Q["a"])[:3])
    if A["haze"]: real.haze(A["haze"], A.get("room", (150, 150, 60)))
    if A["air"] not in (None, "none"): real.specks(A["air"], J["fps"], (half * dist * 1.3, -dist * .4, dist * .6, dist * .55), [brand, lin(Q["a2"] or Q["a"])[:3], (1, 1, 1)], dist)
    if J.get("go"): [setattr(o.driver_add("location", i).driver, "expression", f"{o.location[i]:.5f} + ({-J['go'][i] / J['fps']:.6f}) * frame") for o in bpy.data.objects if o.name.startswith(("ground", "thing")) for i in (0, 1)]
    for a in set(bpy.data.actions) - theirs:
        for c in real.curves(a): c.extrapolation = "LINEAR"
    up = math.atan((A["line"] - .5) * 2 * tall); dx, dy = A["go"]
    def frame(t):
        p = (t - real.LONG / 2) / 6
        if move:
            move(t); a = .18 * p; look = Vector((0, 0, high / 2 + .08 * high)); co.location = look + Vector((math.sin(a) * dist, -math.cos(a) * dist, .12 * dist * (1 - .15 * p))); co.rotation_euler = (look - co.location).to_track_quat("-Z", "Y").to_euler(); return
        co.location = (dx * p, dy * p - dist, A["eye"]); co.rotation_euler = (TAU / 4 + up, 0, -math.radians(A.get("pan", 0)) * p)
    J["finish"] = A["grade"]; return s, frame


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
    """the frames that are not there yet, one after the other"""
    from PIL import Image
    s, frame = place(J); on = card(s); out = Path(J["dir"]); moving = [o for o in bpy.data.objects if o.name in ("camera", "pivot")]; frames = [f for f in frames if not (out / f"{f + 1:05}.jpg").exists()]
    if on == "CPU" and threads: s.render.threads_mode = "FIXED"; s.render.threads = threads
    if not frames: return on
    for f in range(min(frames) - 1, max(frames) + 2):                       # a key on every frame: Blender needs them to blur what is fast
        frame(max(0, f / J["fps"])); [o.keyframe_insert(k, frame=f) for o in moving for k in ("location", "rotation_euler")]
    for f in frames:
        raw, tmp = out / f".{f + 1:05}.png", out / f".{f + 1:05}.jpg"; s.frame_set(f); s.render.filepath = str(raw); bpy.ops.render.render(write_still=True)
        with Image.open(raw) as im: im = grade.finish(im.convert("RGB"), J["finish"])
        (grade.enlarge(im, J["size"]) if 50 < J.get("percent", 100) < 100 else im).save(tmp, quality=95, subsampling=0); raw.unlink(); tmp.replace(out / f"{f + 1:05}.jpg")
    return on


def main():
    a = sys.argv[1:]; files = [x for x in a if x.endswith(".json")]; nums = [int(x) for x in a if x.isdigit()]
    if a and a[0] == "--try":
        J = {"set": a[1], "file": a[3] if len(a) > 3 else None, "size": [1280, 720], "fps": 30, "colours": {"a": [.31, .36, .91], "a2": None}, "samples": 16, "dir": tempfile.mkdtemp(), **json.loads(os.environ.get("TRY") or "{}")}
        draw(J, [180]); out = Path(a[2] if len(a) > 2 else "try.jpg").resolve(); os.replace(Path(J["dir"]) / "00181.jpg", out); return print(out)
    if not files: return print(__doc__)
    if "--tied" in a: threading.Thread(target=lambda: (os.read(0, 1), os._exit(1)), daemon=True).start()      # the pipe closes when the program that started this one has gone: then this one ends too
    if "--part" in a:
        k, m, th = nums; J = json.loads(Path(files[0]).read_text(encoding="utf-8")); return draw(J, range(k, J["n"], m), th)
    m = 1 if nvidia() or cores < 16 else min(8, cores // 8)                 # one card, or on a large processor several pictures at the same time
    for f in files:
        J = json.loads(Path(f).read_text(encoding="utf-8")); t = time.time(); out = Path(J["dir"])
        if nums: draw(J, [n for n in nums if n < J["n"]]); continue
        if m == 1: on = draw(J, range(J["n"]))
        else:
            P = [subprocess.Popen([sys.executable, __file__, f, "--tied", "--part", str(k), str(m), str(max(1, cores // m))], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL) for k in range(m)]; on = f"processor, {m} at a time"
            if any([p.wait() for p in P]): sys.exit("blend.py: Blender could not draw the place")
        print(f"blender: {J['set']}, {J['n']} frames in {time.time() - t:.0f} s ({on})", file=sys.stderr)


if __name__ == "__main__": main()
