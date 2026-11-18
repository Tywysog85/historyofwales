import json,re,sys,difflib
exec(open("g10_diff.py").read().split("# finer pass")[0].replace("print(stats,len(rep))",""))
SPL=re.compile(r'(?<!\b[A-Z]\.)(?<=[.!?’”])\s+(?=[A-Z‘“ÆÂÔ])')
def fine(s): return [x.strip() for x in SPL.split(s) if x.strip()]
STOP=set("that this with from were their they which there have been after when where would about those into also only than them then other first these over some what more most such under while".split())
def toks(s): return [w.lower() for w in re.findall(r"[A-Za-zÀ-ÿŵŷ’']+|\d+",s) if (w.isdigit() or len(w)>=4) and w.lower() not in STOP]
res=[];c=dict(rew=0,rem=0)
for name in orig:
    ctext=strip(cur[name]); low=ctext.lower()
    cs=[]
    for para in re.findall(r'"((?:[^"\\]|\\.)*)"',cur[name]):
        for m in SENT.finditer(para):
            for x in fine(m.group(1)): cs.append((x,[k for ks in re.findall(r'cite:([^\]]*)',m.group(2)) for k in ks.split(',')]))
    for s,keys in sents(orig[name]):
        if not any(iswiki(k) for k in keys) or s in ctext: continue
        for x in fine(s):
            if x.startswith("##") or x in ctext: continue
            t=toks(x); f=sum(w in low for w in t)/max(1,len(t))
            best=max(cs,key=lambda c_: difflib.SequenceMatcher(None,x,c_[0]).ratio()) if cs else ("",[])
            k="reworded" if f>=0.6 else "removed"
            c["rew" if k=="reworded" else "rem"]+=1
            res.append(dict(entry=name,old=x,kind=k,f=round(f,2),newkeys=best[1],new=best[0],oldkeys=[k_ for k_ in keys if iswiki(k_)]))
json.dump(res,open(S+"/g10_cls.json","w"),ensure_ascii=False,indent=1)
print(c)
from collections import Counter
print(Counter((r['entry'],r['kind']) for r in res))
