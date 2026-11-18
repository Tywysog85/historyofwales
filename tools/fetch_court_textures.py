"""Real surfaces for the 3D courts: photographed materials from Poly Haven (CC0), in place of the noise-made ones of
tools/make_court_textures.py for stone, daub, thatch, slate, oak, boards, bark (the palisade logs) and lime (limewashed rubble).

Poly Haven itself is blocked from Claude's cloud computer, so the maps come from a GitHub copy of its library
(dunkean/magna-urbis, kept in Git LFS, so they are fetched from media.githubusercontent.com). Each colour picture is
brought to the mean colour of the old one (so the tints in the engine still give the same colours), turned so its grain
runs the way the engine expects (along x for wood, straw down the picture for thatch), and saved as WebP at full size and
half size (-s) beside its normal map (_n), in src/static/court/tex/.

    python3 tools/fetch_court_textures.py [name ...]

Each set also gets its AO/roughness/metal map (ARM) straight from Poly Haven's own download site where it can be
reached: the crevices' shade (AO) is worked into the colour picture, and the roughness is saved as <name>_r(-s).webp,
so stone is dull in its joints and shinier on its faces, worn wood polished where hands and feet go.
"""
import io, json, os, sys, urllib.request
import numpy as np
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "static", "court", "tex")
SRC = "https://media.githubusercontent.com/media/dunkean/magna-urbis/HEAD/assets/materials/buildings/"
CACHE = os.environ.get("TEX_CACHE", "/tmp/claude-0/ph")

# our name: (folder in the library, Poly Haven name, turn the picture a quarter (grain along x), mean linear colour)
SETS = {
    "stone": ("wall/polyhaven-stone_wall", "stone_wall", False, (.251, .228, .182)),
    "daub": ("wall/polyhaven-white_plaster_02", "white_plaster_02", False, (.71, .655, .537)),
    "thatch": ("roof/polyhaven-thatch_roof_angled", "thatch_roof_angled", False, (.169, .105, .039)),
    "slate": ("roof/polyhaven-roof_slates_02", "roof_slates_02", False, (.049, .059, .078)),
    "oak": ("wood/polyhaven-rough_wood", "rough_wood", True, (.143, .085, .04)),
    "boards": ("ground_built/polyhaven-old_planks_02", "old_planks_02", True, (.145, .081, .035)),
    "bark": ("wood/polyhaven-bark_brown_01", "bark_brown_01", False, (.072, .052, .033)),   # the palisade logs
    "lime": ("wall/polyhaven-white_plaster_rough_01", "white_plaster_rough_01", False, (.71, .655, .537)),   # limewash over rubble
}
# a set whose stones show through: its colour is shaded by the stone picture's light and dark, and the stones' relief
# is laid under its own (limewash brushed over a rubble wall, as at Garth Celyn and Aberffraw)
UNDER = {"lime": ("wall/polyhaven-stone_wall", "stone_wall", .28, .8)}   # (folder, name, how much shading, how much relief)


def get(folder, fname):
    path = os.path.join(CACHE, fname)
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(SRC + folder + "/" + fname) as r: data = r.read()
        if data.startswith(b"version https://git-lfs"): raise SystemExit("got a Git LFS pointer for " + fname)
        open(path, "wb").write(data)
    return Image.open(path)


def arm(ph):
    """Poly Haven's ARM map (red: ambient occlusion, green: roughness), or None if it cannot be had."""
    path = os.path.join(CACHE, f"{ph}_arm_1k.jpg")
    if not os.path.exists(path):
        try:
            hdr = {"User-Agent": "Mozilla/5.0"}
            info = json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.polyhaven.com/files/{ph}", headers=hdr)))
            data = urllib.request.urlopen(urllib.request.Request(info["arm"]["1k"]["jpg"]["url"], headers=hdr)).read()
            os.makedirs(CACHE, exist_ok=True); open(path, "wb").write(data)
        except Exception as e:
            print("  no ARM map for", ph, e); return None
    return Image.open(path).convert("RGB")


def make(name):
    folder, ph, turn, mean = SETS[name]
    col = get(folder, f"{ph}_diff_1k.jpg").convert("RGB")
    nor = get(folder, f"{ph}_nor_gl_1k.png").convert("RGB")
    if turn:
        col = col.rotate(90, expand=True)
        n = np.asarray(nor.rotate(90, expand=True)).astype(np.float32) / 255
        # the picture turned a quarter left: the slope across it turns too (x, y) -> (-y, x)
        n = np.stack([1 - n[..., 1], n[..., 0], n[..., 2]], -1)
        nor = Image.fromarray((n * 255 + .5).clip(0, 255).astype(np.uint8), "RGB")
    am = arm(ph)
    if am is not None and turn: am = am.rotate(90, expand=True)
    if am is not None:
        ao = np.asarray(am.resize(col.size, Image.LANCZOS)).astype(np.float32)[..., 0] / 255
        c = np.asarray(col).astype(np.float32) * (ao[..., None] ** .7)
        col = Image.fromarray(c.clip(0, 255).astype(np.uint8), "RGB")
        rough = am.split()[1].resize((1024, 1024), Image.LANCZOS)
        rough.save(os.path.join(OUT, f"{name}_r.webp"), quality=78, method=6)
        rough.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, f"{name}_r-s.webp"), quality=78, method=6)
    if name in UNDER:
        uf, un, shade, relief = UNDER[name]
        sc = np.asarray(get(uf, f"{un}_diff_1k.jpg").convert("L").resize(col.size, Image.LANCZOS)).astype(np.float32) / 255
        sc = (sc / sc.mean()) ** shade
        c = np.asarray(col).astype(np.float32); c = c.mean(-1, keepdims=True) * .75 + c * .25   # fresh limewash: the plaster's green stains mostly taken out
        col = Image.fromarray((c * sc[..., None]).clip(0, 255).astype(np.uint8), "RGB")
        a = np.asarray(nor.resize(col.size, Image.LANCZOS)).astype(np.float32) / 255 * 2 - 1
        b = np.asarray(get(uf, f"{un}_nor_gl_1k.png").convert("RGB").resize(col.size, Image.LANCZOS)).astype(np.float32) / 255 * 2 - 1
        v = np.stack([a[..., 0] + b[..., 0] * relief, a[..., 1] + b[..., 1] * relief, a[..., 2] * b[..., 2]], -1)   # slopes added
        v /= np.linalg.norm(v, axis=-1, keepdims=True)
        nor = Image.fromarray(((v * .5 + .5) * 255 + .5).clip(0, 255).astype(np.uint8), "RGB")
    lin = (np.asarray(col).astype(np.float32) / 255) ** 2.2
    lin *= np.array(mean, np.float32) / lin.reshape(-1, 3).mean(0)
    col = Image.fromarray((lin.clip(0, 1) ** (1 / 2.2) * 255 + .5).astype(np.uint8), "RGB")
    col = col.resize((1024, 1024), Image.LANCZOS); nor = nor.resize((1024, 1024), Image.LANCZOS)
    col.save(os.path.join(OUT, f"{name}.webp"), quality=74, method=6)
    col.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, f"{name}-s.webp"), quality=74, method=6)
    nor.save(os.path.join(OUT, f"{name}_n.webp"), quality=80, method=6)
    nor.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, f"{name}_n-s.webp"), quality=80, method=6)
    print(name, "from", ph)


if __name__ == "__main__":
    for nm in (sys.argv[1:] or SETS): make(nm)
