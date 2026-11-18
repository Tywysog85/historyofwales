"""List paragraphs of person_long_britons.py with markers: page, en line, cy line, markers, English text."""
import re, sys
F = "/home/user/historyofwales/src/person_long_britons.py"
L = open(F, encoding="utf-8").read().split("\n")
page = None; mode = None; en = []; cy = []; out = []
def flush():
    if page and en:
        if len(en) != len(cy): print("LEN MISMATCH", page, len(en), len(cy))
        for (a, ta), (b, tb) in zip(en, cy):
            ma = re.findall(r"\[\[cite:([^\]]*)\]\]", ta); mb = re.findall(r"\[\[cite:([^\]]*)\]\]", tb)
            if ma or mb:
                out.append((page, a, b, ma, mb, ta))
for i, line in enumerate(L, 1):
    m = re.match(r'^LONG\["([^"]+)"\]', line)
    if m:
        flush(); page = m.group(1); en = []; cy = []; mode = None; continue
    s = line.strip()
    if s.startswith("en=["): mode = "en"; continue
    if s.startswith("cy=["): mode = "cy"; continue
    if s.startswith("],") or s.startswith("refs="): mode = None; continue
    if mode and s.startswith('"'):
        (en if mode == "en" else cy).append((i, s))
flush()
want = sys.argv[1:]
for page, a, b, ma, mb, ta in out:
    if want and page not in want: continue
    flag = "" if ma == mb else "  !! MARKERS DIFFER " + str(mb)
    print(f"[{page}] {a}/{b} {ma}{flag}\n    {re.sub(r'\[\[cite:[^\]]*\]\]', '#', ta)[1:-2]}")
