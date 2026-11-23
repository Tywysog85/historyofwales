"""Check archive.org books for the no-Celts library rule.
Usage: python3 -I tools/library/celt_check.py <download-dir> <archive.org id> ...
Prints word count, Celt/Kelt hits with context, and Cymry / Ancient Britons counts."""
import sys,json,re,urllib.request,os
out=sys.argv[1]
def get(u,t=90):
    return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-script"}),timeout=t).read()
for i in sys.argv[2:]:
    try:
        p=os.path.join(out,i+".txt")
        if not os.path.exists(p):
            m=json.loads(get(f"https://archive.org/metadata/{i}"))
            fs=[f["name"] for f in m.get("files",[]) if f["name"].endswith("_djvu.txt")]
            if not fs: print(i,"NO TEXT",[f["name"] for f in m.get("files",[])][:8]);continue
            open(p,"wb").write(get(f"https://archive.org/download/{i}/{fs[0]}",180))
        t=open(p,encoding="utf8",errors="ignore").read()
        c=[x for x in re.finditer(r"\b(celt|kelt|keltic|celtic|celtae|celtæ|celtiaid|celtaidd|kelts|celts)\w*",t,re.I)]
        cy=len(re.findall(r"\b(cymry|kymry|cymri|kymri|cymbri|cimbri)\b",t,re.I)); ab=len(re.findall(r"ancient britons|hen frythoniaid",t,re.I))
        print(f"\n## {i} words={len(t.split())} celt={len(c)} cymry={cy} ancientbritons={ab}")
        for x in c[:4]: print("   …",re.sub(r"\s+"," ",t[max(0,x.start()-110):x.end()+80]))
    except Exception as e: print(i,"ERR",e)
