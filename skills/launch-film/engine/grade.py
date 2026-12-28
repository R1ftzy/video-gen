"""Colour for the whole film: contrast that is measured, and grades like a cinema film. No Blender here, only numpy and Pillow.

  palette()   colours for a 3D scene that stand out from their ground and from each other (contrast ratio of at least 3)
  GRADES      each grade is a few numbers; table() turns them into one colour table, which Pillow and ffmpeg both read
  finish()    grade, glow of the lights and dark corners on one picture
  level()     a flat, pale picture gets a full range from dark to light; a picture that has it already stays as it is"""
import functools, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageChops, ImageFilter

# contrast: S-curve; lift: how far black is raised; sat: colour; cool, warm: how much blue-green the shadows and how much orange the lights get; glow, edge: see finish()
GRADES = {"none": {}, "clean": dict(contrast=.10, sat=1.06, glow=.06, edge=.05), "film": dict(contrast=.22, lift=.012, sat=1.02, cool=.030, warm=.030, glow=.16, edge=.16), "teal": dict(contrast=.28, lift=.008, sat=1.08, cool=.065, warm=.055, glow=.18, edge=.2),
          "warm": dict(contrast=.18, lift=.012, sat=1.06, cool=-.012, warm=.06, glow=.2, edge=.16), "cold": dict(contrast=.22, sat=.94, cool=.05, warm=-.03, glow=.12, edge=.18), "vivid": dict(contrast=.2, sat=1.24, glow=.08, edge=.06), "bleach": dict(contrast=.4, sat=.55, cool=.02, warm=.01, glow=.16, edge=.2), "noir": dict(contrast=.45, lift=.01, sat=0, glow=.18, edge=.28)}
LUMA = np.array([.2126, .7152, .0722])

lin = lambda c: np.where(np.asarray(c, float) <= .04045, np.asarray(c, float) / 12.92, ((np.asarray(c, float) + .055) / 1.055) ** 2.4)
gam = lambda c: np.where(np.asarray(c) <= .0031308, np.asarray(c) * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
light = lambda c: float(lin(c) @ LUMA)
ratio = lambda a, b: (max(light(a), light(b)) + .05) / (min(light(a), light(b)) + .05)
M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]]); M2 = np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]])
def lch(c): L, a, b = M2 @ np.cbrt(M1 @ lin(c)); return float(L), math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360
def rgb(L, C, H):
    """OKLCH to RGB; a colour that a screen cannot show loses chroma until it can"""
    while True:
        a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H)); x = np.linalg.inv(M1) @ (np.linalg.inv(M2) @ [L, a, b]) ** 3
        if C < .004 or x.min() > -.002 and x.max() < 1.002: return tuple(float(v) for v in np.clip(gam(np.clip(x, 0, 1)), 0, 1))
        C *= .96


def distance(a, b):
    """how different two colours look on large shapes: lightness counts a little more than colour"""
    (L, C, H), (l, c, h) = lch(a), lch(b); return math.hypot(1.35 * (L - l), C * math.cos(math.radians(H)) - c * math.cos(math.radians(h)), C * math.sin(math.radians(H)) - c * math.sin(math.radians(h)))


def apart(c, ground, least=.34):
    """the same hue, as much lighter or darker as it takes to stand out from the ground"""
    L, C, H = lch(c); up = light(ground) < .18; best = c
    for i in range(60):
        best = rgb(min(.98, max(.12, L + (.012 if up else -.012) * i)), C, H)
        if distance(best, ground) >= least: break
    return best


OPPOSITE = [0, 25, 50, 95, 150, 195, 265, 300, 340, 385], [183, 195, 255, 290, 375, 390, 412, 430, 530, 555]      # the painter's opposite of a hue: red and teal, orange and blue, yellow and violet, green and coral
def palette(ground, ink, a, a2=None, fixed=False):
    """{ground, ink, a, a2, main, light}: a2 is the opposite colour if the brand has none. fixed: the ground is a real place and keeps its
    colour; if it has nearly the hue of the brand (blue on water), or the brand is grey, the two change places"""
    gL, gC, gH = lch(ground); aL, aC, aH = lch(a); plain = aC < .04
    if gL > .93 and not fixed: ground = rgb(.875, min(.04, .008 + aC * .17), aH if not plain else gH); a = rgb(min(aL, .56), aC, aH)          # on pure white neither light nor white things can be seen
    if gL < .24 and not fixed: ground = rgb(.15, min(.05, .01 + aC * .2), aH if not plain else gH)
    ground = tuple(ground); up = light(ground) < .18
    if a2 is None: h = float(np.interp(260 if plain else aH, *OPPOSITE)) % 360; a2 = rgb(.74 if up else .66, .2, h if up or not 58 < h < 128 else 52)
    near = gC > .03 and abs((aH - gH + 180) % 360 - 180) < 50
    if fixed and (plain or near) and distance(a, ground) < .8 * distance(a2, ground): a, a2 = a2, a
    return {"ground": ground, "ink": rgb(.97, .005, aH) if up else tuple(ink) if light(ink) < .1 else rgb(.2, .02, aH), "a": apart(a, ground), "a2": apart(a2, ground), "main": rgb(.96, .008, aH) if up else rgb(.25, min(.04, aC * .3), aH), "light": rgb(.985, .004, aH)}


def curve(x, g):
    """one grade on RGB values from 0 to 1"""
    k = g.get("contrast", 0); y = x + k * (x - .5) * 4 * x * (1 - x) * 1.35; lum = (y @ LUMA)[..., None]; y = lum + (y - lum) * g.get("sat", 1); c, w = g.get("cool", 0), g.get("warm", 0); dark, bright = (1 - lum) ** 2 * lum ** .5 * 1.9, lum ** 1.5 * (1 - lum) ** .5 * 2.3
    y = y + dark * c * np.array([-1.0, .22, .85]) + bright * w * np.array([1.0, .28, -.85]); lift = g.get("lift", 0); return np.clip(lift + y * (1 - lift), 0, 1)


@functools.cache
def table(name, n=33):
    """the grade as a colour table of n x n x n"""
    q = np.linspace(0, 1, n); b, g, r = np.meshgrid(q, q, q, indexing="ij"); return curve(np.stack([r, g, b], -1).reshape(-1, 3), GRADES[name])


def cube(name, folder):
    """the table as a .cube file for ffmpeg: -vf lut3d=file.cube"""
    f = Path(folder) / f"grade-{name}.cube"; f.exists() or f.write_text("LUT_3D_SIZE 33\n" + "\n".join("%.5f %.5f %.5f" % tuple(v) for v in table(name))); return f


@functools.lru_cache(4)
def edges(size, k):
    x, y = np.meshgrid(np.linspace(-1, 1, size[0]), np.linspace(-1, 1, size[1])); r = np.sqrt((x * x + y * y) / 2); return Image.fromarray((255 * (1 - k * np.clip((r - .45) / .55, 0, 1) ** 1.8 * 1.6)).clip(0, 255).astype("uint8")).convert("RGB")


def finish(im, name, scale=1.0):
    """the grade on one picture. scale: 0 to 1, how much of it"""
    g = GRADES[name]
    if not g or not scale: return im
    im = im.convert("RGB"); out = im.filter(ImageFilter.Color3DLUT(33, table(name).ravel().tolist()))
    if k := g.get("glow"):                                                  # light spreads around what is bright, as in a lens
        s = im.resize((im.width // 4, im.height // 4), Image.BILINEAR); hot = s.point([max(0, (v - 176) * 3.2) for v in range(256)] * 3); soft = Image.blend(hot.filter(ImageFilter.GaussianBlur(im.width / 260)), hot.filter(ImageFilter.GaussianBlur(im.width / 70)), .55).resize(im.size, Image.BILINEAR); out = ImageChops.screen(out, soft.point([v * k for v in range(256)] * 3))
    if k := g.get("edge"): out = ImageChops.multiply(out, edges(out.size, k))
    return out if scale == 1 else Image.blend(im, out, scale)


def enlarge(im, size):
    """a picture that was drawn smaller, at the size of the film, with its edges crisp again"""
    return im.resize(tuple(size), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 60, 2))


def level(im, most=1.3):
    """stretch a flat picture until its darkest and lightest 1% reach the ends; never more than `most`, and a dark picture stays a dark one"""
    im = im.convert("RGB"); h = np.cumsum(im.convert("L").histogram()) / (im.width * im.height); lo, hi = int(np.searchsorted(h, .01)), int(np.searchsorted(h, .99)); k = min(most, 243 / max(1, hi - lo))
    if k <= 1.02: return im
    half = k * (hi - lo) / 2; mid = min(249 - half, max(6 + half, (lo + hi) / 2)); return im.point([max(0, min(255, round((v - (lo + hi) / 2) * k + mid))) for v in range(256)] * 3)


if __name__ == "__main__":
    for g, i, a in (((.985, .985, .99), (.1, .11, .16), (.31, .36, .91)), ((.07, .07, .1), (.95, .95, .97), (.45, .5, .98)), ((.985, .985, .985), (.1, .1, .1), (.13, .13, .13)), ((.98, .97, .94), (.2, .15, .1), (.92, .35, .2)), ((.97, .99, .97), (.1, .12, .1), (.1, .62, .4))):
        p = palette(g, i, a); print({k: "#%02x%02x%02x" % tuple(round(255 * x) for x in v) for k, v in p.items()}, "distance from the ground: a %.2f a2 %.2f main %.2f" % tuple(distance(p[k], p["ground"]) for k in ("a", "a2", "main")))
