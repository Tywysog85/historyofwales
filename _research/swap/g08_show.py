import sys
F = "/home/user/historyofwales/src/town_rich_south.py"
lines = open(F, encoding="utf-8").read().split("\n")
e = sys.argv[1]; full = len(sys.argv) > 2
st = next(i for i, l in enumerate(lines) if l.startswith('LONG["%s"]' % e))
mid = next(i for i in range(st, len(lines)) if lines[i].startswith("], cy=["))
end = next(i for i in range(mid, len(lines)) if lines[i].startswith("])"))
en = lines[st+1:mid]; cy = lines[mid+1:end]
for i,(a,b) in enumerate(zip(en,cy)):
    print(i, a.strip())
    if full: print("  CY", b.strip())
