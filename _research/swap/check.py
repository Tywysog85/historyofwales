"""Quick check for a helper's files (no full build).
usage: python3 check.py src/file1.py [src/file2.py ...]
- imports src/cites.py fresh (catches syntax errors, key clashes, the page modules' own checks)
- every [[cite:...]] key in the given files must exist
- lists the markers in those files that still name a Wikipedia source
- checks every chip in src/proper_*.py: no Wikipedia, notes in both languages
"""
import os, re, subprocess, sys, json

ROOT = "/home/user/historyofwales"
files = sys.argv[1:]
code = r'''
import sys, re, json
sys.path.insert(0, "src")
sys.argv = sys.argv[:1] + sys.argv[1:]
_files = sys.argv[1:]
sys.argv = sys.argv[:1]
import build
import cites
sys.argv = sys.argv[:1] + _files
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
out = {"bad": [], "wiki": [], "proper": []}
for f in sys.argv[1:]:
    t = open(f, encoding="utf-8").read()
    for ln, line in enumerate(t.splitlines(), 1):
        for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", line):
            ks = [k.strip() for k in m.group(1).split(",") if k.strip()]
            for k in ks:
                if k not in cites.S:
                    out["bad"].append(f"{f}:{ln} unknown key {k}")
            w = [k for k in ks if k in W]
            if w:
                out["wiki"].append(f"{f}:{ln} {','.join(w)}")
import glob, os, importlib
for pf in sorted(glob.glob("src/proper_*.py")):
    mod = importlib.import_module(os.path.basename(pf)[:-3])
    for k, s in mod.CITES.items():
        if cites.is_wikipedia(s):
            out["proper"].append(f"{pf}: {k} points at Wikipedia")
        for fld in ("short", "by", "note"):
            v = s.get(fld)
            if not (isinstance(v, tuple) and len(v) == 2 and all(isinstance(x, str) and x.strip() for x in v)):
                out["proper"].append(f"{pf}: {k} needs {fld}=(English, Welsh)")
        if not s.get("t"):
            out["proper"].append(f"{pf}: {k} needs t (title)")
print(json.dumps(out))
'''
r = subprocess.run([sys.executable, "-c", code] + files, cwd=ROOT, capture_output=True, text=True)
if r.returncode:
    print("IMPORT FAILED:\n" + r.stderr[-3000:] + r.stdout[-2000:])
    sys.exit(1)
out = json.loads(r.stdout.strip().splitlines()[-1])
for x in out["bad"]:
    print("ERROR", x)
for x in out["proper"]:
    print("ERROR", x)
print(f"{len(out['wiki'])} markers in these files still name a Wikipedia source")
for x in out["wiki"][:40]:
    print("  ", x)
sys.exit(1 if out["bad"] or out["proper"] else 0)
