"""Where to read the proper sources behind an old Wikipedia chip.
usage: python3 research.py <wiki chip key> [<key> ...]   -> the research files (and their sizes) for each key
       python3 research.py --grep "<words>"               -> research files that mention the words (case-insensitive)
Research files: /tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/research/<name>.txt
Each holds "=== SOURCE: <url>" sections (text of the Dictionary of Welsh Biography, Oxford DNB, Coflein, Cadw and the
pages the Wikipedia article itself cites) and a list of OTHER LINKS CITED that were not read.
"""
import json, os, re, sys

D = "/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad"
R = os.path.join(D, "research")
chipmap = json.load(open(os.path.join(D, "chipmap.json")))
if sys.argv[1:2] == ["--need"]:
    # pages fetched for a group's needs file: python3 research.py --need g01
    N = "/home/user/historyofwales/_research/need"
    mp = json.load(open(os.path.join(D, "needs_map.json")))
    for k, v in sorted(mp.items()):
        if v["group"] == sys.argv[2]:
            p = os.path.join(N, k + ".txt")
            print(("READY " if os.path.exists(p) else "not yet ") + p + "  <- " + v["label"][:120])
    sys.exit()
if sys.argv[1:2] == ["--grep"]:
    pat = re.compile(re.escape(" ".join(sys.argv[2:])), re.I)
    for f in sorted(os.listdir(R)):
        t = open(os.path.join(R, f), encoding="utf-8").read()
        n = len(pat.findall(t))
        if n:
            print(n, os.path.join(R, f))
    sys.exit()
for k in sys.argv[1:]:
    fks = chipmap.get(k)
    if fks is None:
        print(k, "-> not a Wikipedia chip")
        continue
    for fk in fks:
        p = os.path.join(R, fk + ".txt")
        if os.path.exists(p):
            t = open(p, encoding="utf-8").read()
            srcs = re.findall(r"^=== SOURCE: (\S+)(?! FAILED)", t, re.M)
            ok = [s for s in re.findall(r"^=== SOURCE: (.+)$", t, re.M) if "FAILED" not in s]
            print(f"{k} -> {p} ({len(t)} chars; {len(ok)} sources read)")
        else:
            print(f"{k} -> {p} (NOT FETCHED YET)")
