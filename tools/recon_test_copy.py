"""Make a test copy of one of Ifan's 3D reconstructions for tools/recon_stops_test.js (SKILLS.md).

Usage: python3 tools/recon_test_copy.py <id> <folder>   -> <folder>/<id>/ with window.__h={t:camera,n:controls} added
just before the function his viewer runs for a stop button. Then serve <folder> and run the test on <id>/index.html."""
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rid, out = sys.argv[1], sys.argv[2]
dest = os.path.join(out, rid)
shutil.rmtree(dest, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, "src", "static", "recon", rid), dest)
p = os.path.join(dest, "app.js")
c = open(p, encoding="utf-8").read()
# most viewers: function v(x){n.autoRotate=!1,n.enableDamping=!1,...  (n = controls, the camera is t)
c, k = re.subn(r"(function \w+\(\w+\)\{(?:\w+\.suspend\(\),)?)(\w+)(\.autoRotate=!1,\2\.enableDamping=!1)", r"window.__h={t,n:\2};\1\2\3", c, count=1)
if not k:  # Caerphilly: function p(T){m=T;let{p:N,t:z}=d[T] ... n.fov=..., l.target.copy(V)
    m = re.search(r"(\w+)\.updateProjectionMatrix\(\),__hwCam\.on=!1,\1\.position\.copy\([\w$]+\),(\w+)\.target\.copy", c)
    f = re.search(r"function \w+\(\w+\)\{\w+=\w+;let\{p:", c)
    if m and not f:  # Dolbadarn 15 Dec: the nearest "function x(y){" before the camera move is the stop function
        f = list(re.finditer(r"function \w+\(\w+\)\{", c[:m.start()]))[-1:]
        f = f[0] if f else None
    assert m and f, "could not find the stop function: add window.__h by hand"
    c = c[:f.start()] + f"window.__h={{t:{m.group(1)},n:{m.group(2)}}};" + c[f.start():]
open(p, "w", encoding="utf-8").write(c)
print("ready:", dest)
