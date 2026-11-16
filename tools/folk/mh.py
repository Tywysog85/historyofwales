"""Read the MakeHuman base mesh, its targets and its proxies (hair, eyes, brows, lashes) from the
makehuman-data npm package (MakeHuman's own files as JSON), and shape a body.

Used by tools/folk/make_people.py, which runs inside Blender (the bpy module). Plain numpy here.
The MakeHuman units are decimetres; the caller scales to metres.
"""
import json, os
import numpy as np

MH = os.environ.get("MH_DATA", "/tmp/claude-0/assets/makehuman-data-0.0.2/package")
D = MH + "/public/data"


def parse_faces(f, nuv_layers=1):
    """three.js JSON 3.x faces -> list of (vertex indices, material index, uv indices)."""
    out, i, n = [], 0, len(f)
    while i < n:
        t = f[i]; i += 1
        q = t & 1; nv = 4 if q else 3
        vs = f[i:i + nv]; i += nv
        mat = 0
        if t & 2: mat = f[i]; i += 1
        if t & 4: i += nuv_layers
        uvs = None
        if t & 8:
            uvs = f[i:i + nv]; i += nv * nuv_layers
        if t & 16: i += 1
        if t & 32: i += nv
        if t & 64: i += 1
        if t & 128: i += nv
        out.append((vs, mat, uvs))
    return out


def load_json(path):
    with open(path) as fh:
        return json.load(fh)


class Base:
    def __init__(self):
        d = load_json(D + "/models/human_full_size.json")
        self.v0 = np.array(d["vertices"], dtype=np.float64).reshape(-1, 3)
        self.uv = np.array(d["uvs"][0], dtype=np.float64).reshape(-1, 2)
        self.faces = parse_faces(d["faces"])
        self.groups = [m["DbgName"] for m in d["materials"]]
        self.bones = [b["name"] for b in d["bones"]]
        k = d["influencesPerVertex"]
        self.si = np.array(d["skinIndices"], dtype=np.int32).reshape(-1, k)
        self.sw = np.array(d["skinWeights"], dtype=np.float64).reshape(-1, k)
        self.n = len(self.v0)
        # which group each vertex belongs to (a vertex of a face of that group)
        self.vgroup = np.full(self.n, -1, dtype=np.int32)
        for vs, mat, _ in self.faces:
            for v in vs:
                if self.vgroup[v] < 0: self.vgroup[v] = mat
        tl = sorted(load_json(MH + "/src/json/targets/target-list.json")["targets"].keys())
        self.tindex = {p.replace("data/targets/", "").replace(".target", ""): i for i, p in enumerate(tl)}
        self._tb = np.memmap(D + "/targets/targets.bin", dtype=np.int16, mode="r", shape=(len(tl), self.n * 3))

    def target(self, name):
        i = self.tindex[name]
        return np.asarray(self._tb[i], dtype=np.float64).reshape(-1, 3) * 1e-3

    def shape(self, gender=1.0, age=0.5, muscle=0.5, weight=0.5, height=0.5, extra=None):
        """MakeHuman's macro modifiers: returns vertex positions (dm)."""
        gw = {"female": 1 - gender, "male": gender}
        if age < .5: aw = {"young": 1.0} if age >= .5 else {"child": 1 - (age - .1875) / .3125, "young": (age - .1875) / .3125}
        else: aw = {"young": 1 - (age - .5) / .5, "old": (age - .5) / .5}
        tri = lambda v, lo, mid, hi: ({lo: 1 - 2 * v, mid: 2 * v} if v < .5 else {mid: 2 - 2 * v, hi: 2 * v - 1})
        mw = tri(muscle, "minmuscle", "averagemuscle", "maxmuscle")
        ww = tri(weight, "minweight", "averageweight", "maxweight")
        hw = {"minheight": 1 - 2 * height} if height < .5 else {"maxheight": 2 * height - 1}
        v = self.v0.copy()
        for g, a in gw.items():
            for ag, b in aw.items():
                if a * b <= 0: continue
                v += a * b * self.target(f"macrodetails/caucasian-{g}-{ag}")
                for mu, c in mw.items():
                    for we, e in ww.items():
                        k = a * b * c * e
                        if k <= 1e-6: continue
                        v += k * self.target(f"macrodetails/universal-{g}-{ag}-{mu}-{we}")
                        for he, hh in hw.items():
                            if k * hh > 1e-6:
                                v += k * hh * self.target(f"macrodetails/height/{g}-{ag}-{mu}-{we}-{he}")
        for name, k in (extra or {}).items():
            v += k * self.target(name)
        return v

    def group_verts(self, name):
        gi = self.groups.index(name)
        return np.where(self.vgroup == gi)[0]

    def joint(self, v, name):
        return v[self.group_verts("joint-" + name)].mean(axis=0)


class Proxy:
    """A MakeHuman proxy (hair, eyebrows, eyes...) fitted to a shaped body by its reference vertices."""
    def __init__(self, path):
        d = load_json(path)
        m = d["metadata"]
        self.ref = np.array(m["ref_vIdxs"], dtype=np.int64)
        self.w = np.array(m["weights"], dtype=np.float64)
        self.off = np.array(m["offsets"], dtype=np.float64)
        self.v0 = np.array(d["vertices"], dtype=np.float64).reshape(-1, 3)
        self.uv = np.array(d["uvs"][0], dtype=np.float64).reshape(-1, 2)
        self.faces = parse_faces(d["faces"])
        self.tex = d["materials"][0].get("mapDiffuse") if d["materials"] else None
        self.dir = os.path.dirname(path)
        self.delete = np.array(m.get("deleteVerts") or [], dtype=bool)

    def fit(self, body_v, base_v=None):
        """Place the proxy's vertices on a shaped body. The offsets were measured on the base body, so the
        shift between the base fit and the stored vertices is kept as it is."""
        r = self.ref
        if r.ndim == 1: r = r.reshape(-1, 3)
        w = self.w.reshape(-1, 3) if self.w.ndim == 1 else self.w
        off = self.off.reshape(-1, 3)
        return (body_v[r] * w[..., None]).sum(axis=1) + off
