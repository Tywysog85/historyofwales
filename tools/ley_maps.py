"""The Ordnance Survey maps and the measurements for the ley lines long read (src/leylines.py, story-leys.html).

For each line in leylines.LINES (a list of Cadw scheduled monument numbers, from tools/data/sites_cadw.json, plus any
places given by hand with an OS grid position) this:
  * turns each monument's position into an Ordnance Survey National Grid reference (pyproj, EPSG:27700),
  * fits the straightest line through them (least squares) and measures how far each lies from it, in metres,
  * stitches the map tiles of the Ordnance Survey One-inch Popular Edition (1919 to 1926, the maps Alfred Watkins used,
    out of copyright; scanned and served by the National Library of Scotland) into one picture per map in
    leylines.MAPS, and saves it as src/static/leys/<id>.webp,
  * works out where each monument falls on that picture, so build.py can draw the line and numbered pins over it.
Writes src/leylines_data.json, which build.py reads. Run it again after changing LINES or MAPS:
    pip install pyproj pillow numpy && python3 tools/ley_maps.py
The tiles come from mapseries-tilesets.s3.amazonaws.com (reachable from Claude's cloud computer); they are cached in
~/.cache/leytiles so a second run is quick.
"""
import io, json, math, os, sys, time, urllib.request

import numpy as np
from PIL import Image
from pyproj import Geod, Transformer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import leylines as LL  # noqa: E402

TILES = "https://mapseries-tilesets.s3.amazonaws.com/os/popular-england/{z}/{x}/{y}.png"
CACHE = os.path.expanduser("~/.cache/leytiles")
TO_GRID = Transformer.from_crs(4326, 27700, always_xy=True)
TO_LL = Transformer.from_crs(27700, 4326, always_xy=True)
GEOD = Geod(ellps="WGS84")


def ngr(e, n, digits=4):
    """An OS grid reference such as SN 0644 3802."""
    e100, n100 = int(e // 100000), int(n // 100000)
    l1 = (19 - n100) - (19 - n100) % 5 + (e100 + 10) // 5
    l2 = (19 - n100) * 5 % 25 + e100 % 5
    l1, l2 = l1 + (l1 > 7), l2 + (l2 > 7)
    div = 10 ** (5 - digits)
    return f"{chr(65 + l1)}{chr(65 + l2)} {int(e % 100000) // div:0{digits}d} {int(n % 100000) // div:0{digits}d}"


def tile(z, x, y):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, f"{z}-{x}-{y}.png")
    if not os.path.exists(f):
        for t in range(4):
            try:
                with urllib.request.urlopen(TILES.format(z=z, x=x, y=y), timeout=30) as r:
                    open(f, "wb").write(r.read())
                break
            except Exception as err:  # noqa: BLE001
                if "404" in str(err):
                    Image.new("RGB", (256, 256), (240, 234, 218)).save(f)
                    break
                time.sleep(1 + t)
        time.sleep(0.05)
    return Image.open(f).convert("RGB")


def gpx(lat, lon, z):
    """Global Web Mercator pixel position at zoom z."""
    s = 256 * 2 ** z
    return (lon + 180) / 360 * s, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * s


def site_points():
    cadw = {s["p"]["SAMNumber"]: s for s in json.load(open(os.path.join(ROOT, "tools", "data", "sites_cadw.json"), encoding="utf-8"))}
    return cadw


def main():
    cadw = site_points()
    out = {"lines": {}, "maps": {}}
    for ln in LL.LINES:
        pts = []
        for p in ln["sites"]:
            if isinstance(p, str):
                s = cadw[p]
                e, n = TO_GRID.transform(s["lon"], s["lat"])
                pts.append(dict(sam=p, cadw=s["n"], type=s["p"].get("SiteType", ""), lat=s["lat"], lon=s["lon"], e=e, n=n))
            else:  # (key, easting, northing): a place not on Cadw's list, its position read from the OS map
                key, e, n, *kind = p  # kind: e.g. "Old Map Stone", see KIND in src/leylines.py
                lon, lat = TO_LL.transform(e, n)
                pts.append(dict(sam=key, cadw="", type=kind[0] if kind else "", lat=lat, lon=lon, e=e, n=n))
        xy = np.array([[p["e"], p["n"]] for p in pts])
        c = xy.mean(0)
        u = np.linalg.svd(xy - c)[2][0]  # the direction of the straightest line through them
        t = (xy - c) @ u
        if t[-1] < t[0]:
            u, t = -u, -t
        off = (xy - c) @ np.array([-u[1], u[0]])
        a, b = c + u * t.min(), c + u * t.max()
        (lon1, lat1), (lon2, lat2) = TO_LL.transform(*a), TO_LL.transform(*b)
        az = GEOD.inv(lon1, lat1, lon2, lat2)[0] % 360
        for p, tt, oo in zip(pts, t, off):
            p.update(ngr=ngr(p["e"], p["n"]), km=round((tt - t.min()) / 1000, 2), off=round(abs(float(oo))))
            del p["e"], p["n"]
        out["lines"][ln["id"]] = dict(km=round(float(t.max() - t.min()) / 1000, 1), maxoff=max(p["off"] for p in pts), azimuth=round(az, 1),
                                      ends=[[lat1, lon1], [lat2, lon2]], pts=pts)
        print(ln["id"], out["lines"][ln["id"]]["km"], "km, widest", out["lines"][ln["id"]]["maxoff"], "m, true bearing", round(az, 1))
    for m in LL.MAPS:
        ln = out["lines"][m["line"]]
        z, pad = m.get("z", 13), m.get("pad", 0.12)
        extra = [out["lines"][k] for k in m.get("also", [])]  # other lines drawn on the same map
        if m.get("around"):  # a close-up: the middle as an OS grid position (easting, northing), and its width and height in km
            lon, lat = TO_LL.transform(*m["around"])
            wk, hk = m["km"]
            cx, cy = gpx(lat, lon, z)
            mpp = 156543.03 * math.cos(math.radians(lat)) / 2 ** z
            x0, x1, y0, y1 = cx - wk * 500 / mpp, cx + wk * 500 / mpp, cy - hk * 500 / mpp, cy + hk * 500 / mpp
        else:
            g = [gpx(p["lat"], p["lon"], z) for p in ln["pts"]]
            xs, ys = [q[0] for q in g], [q[1] for q in g]
            w, h = max(xs) - min(xs), max(ys) - min(ys)
            d = max(w, h) * pad + 60
            x0, x1, y0, y1 = min(xs) - d, max(xs) + d, min(ys) - d, max(ys) + d
            minh = (x1 - x0) * m.get("min_ratio", 0.42)  # a line that runs east and west still gets some map above and below
            if y1 - y0 < minh:
                y0, y1 = (y0 + y1) / 2 - minh / 2, (y0 + y1) / 2 + minh / 2
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        im = Image.new("RGB", (x1 - x0, y1 - y0))
        for tx in range(x0 // 256, x1 // 256 + 1):
            for ty in range(y0 // 256, y1 // 256 + 1):
                im.paste(tile(z, tx, ty), (tx * 256 - x0, ty * 256 - y0))
        k = min(1.0, m.get("w", 1500) / max(im.width, im.height))  # the longer side at most 1500 px
        if k < 1:
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        im.save(os.path.join(ROOT, "src", "static", "leys", f"{m['id']}.webp"), quality=m.get("q", 72), method=6)

        def px(lat, lon):
            gx, gy = gpx(lat, lon, z)
            return [round((gx - x0) * k, 1), round((gy - y0) * k, 1)]
        out["maps"][m["id"]] = dict(line=m["line"], w=im.width, h=im.height, pts=[px(p["lat"], p["lon"]) for p in ln["pts"]],
                                    ends=[px(*ln["ends"][0]), px(*ln["ends"][1])],
                                    also=[dict(line=k, pts=[px(p["lat"], p["lon"]) for p in x["pts"]], ends=[px(*x["ends"][0]), px(*x["ends"][1])])
                                          for k, x in zip(m.get("also", []), extra)],
                                    mpp=round(156543.03 * math.cos(math.radians(ln["pts"][0]["lat"])) / 2 ** z / k, 2))
        print("map", m["id"], im.size, os.path.getsize(os.path.join(ROOT, "src", "static", "leys", f"{m['id']}.webp")) // 1024, "KB")
    json.dump(out, open(os.path.join(ROOT, "src", "leylines_data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
