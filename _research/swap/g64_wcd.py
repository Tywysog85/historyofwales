import sys,re,glob
txt=""
for f in ["/home/user/historyofwales/_research/need/need-g64-g64_wcd_part01.txt"]+sorted(glob.glob("/home/user/historyofwales/_research/need/need-g45-g45_wcd_part*.txt")):
    t=open(f,encoding="utf-8").read()
    i=t.find("\n",t.find("(characters"))
    txt+=t[i:]
if sys.argv[1]=="-h":
    for m in re.finditer(r"\n("+sys.argv[2]+r"[^\n]{0,60})", txt): print(m.start(), m.group(1)[:80])
    sys.exit()
pat=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 6000
for m in re.finditer(r"\n"+pat+r"\.", txt):
    s=txt[m.start()+1:m.start()+n]
    nx=re.search(r"\n[A-Z][A-Z'’ ]{2,}[a-zA-Z ’']*[A-Z]+\.\s*(\(|See)", s[20:])
    if nx: s=s[:20+nx.start()]
    print("@@",m.start()); print(s); print()
