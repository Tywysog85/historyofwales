import sys,re
lim=int(sys.argv[2]) if len(sys.argv)>2 else 6000
t=open("research/"+sys.argv[1]+".txt",encoding="utf-8").read()
parts=re.split(r"^(=== SOURCE: .*)$",t,flags=re.M)
for i in range(1,len(parts),2):
    h=parts[i]; b=parts[i+1]
    if "FAILED" in h: continue
    print(h)
    out=[l for l in b.splitlines() if len(l)>=70 and "Dictionary of Welsh Biography is provided" not in l and "Bywgraffiadur Cymreig yn cael" not in l]
    s="\n".join(out)
    print(s[:lim]); print()
if "OTHER LINKS" in t: print(t[t.index("=== OTHER LINKS"):][:2500])
