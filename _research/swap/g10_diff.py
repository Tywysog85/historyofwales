import re,sys,ast,difflib,json
sys.path.insert(0,"/home/user/historyofwales/src")
S="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad"
F="/home/user/historyofwales/src/event_more_kings.py"
import importlib.util
# load wiki checker
sys.path.insert(0,"/home/user/historyofwales")
try:
    import cites
except Exception:
    from src import cites
W=set(k for k,v in cites.S.items() if cites.is_wikipedia(v))
def iswiki(k): return k.strip() in W
def entries(text):
    out={}
    for m in re.finditer(r'ADD\["(.+?)"\] = dict\(en=\[(.*?)(?=\n#####|\Z)',text,re.S):
        out[m.group(1)]=m.group(2)
    return out
orig=entries(open(S+"/g10_en.txt",encoding="utf-8").read())
cur_t=open(F,encoding="utf-8").read()
cur={}
for name in orig:
    i=cur_t.index('ADD["%s"] = dict('%name); j=cur_t.index("cy=[",i)
    cur[name]=cur_t[i:j]
SENT=re.compile(r'(.+?[.!?’”)]+)((?:\[\[cite:[^\]]*\]\])+)',re.S)
def sents(blk):
    res=[]
    for para in re.findall(r'"((?:[^"\\]|\\.)*)"',blk):
        for m in SENT.finditer(para):
            s=m.group(1).strip(); keys=re.findall(r'cite:([^\]]*)',m.group(2))
            keys=[k for ks in keys for k in ks.split(',')]
            res.append((s,keys))
    return res
strip=lambda s: re.sub(r'\[\[cite:[^\]]*\]\]','',s)
rep=[];stats=dict(orig_en=0,fixed_same=0,waiting=0,reworded=0,removed=0)
for name in orig:
    os_=sents(orig[name]); cs=sents(cur[name]); ctext=strip(cur[name])
    for s,keys in os_:
        nw=1 if any(iswiki(k) for k in keys) else 0
        if not nw: continue
        stats["orig_en"]+=nw
        if s in ctext:
            # find current keys
            ck=[k for (cs_,kk) in cs if cs_.endswith(s) or s.endswith(cs_) for k in kk]
            if any(iswiki(k) for k in ck): stats["waiting"]+=1
            else: stats["fixed_same"]+=1
            continue
        best=max(cs,key=lambda c: difflib.SequenceMatcher(None,s,c[0]).ratio(),default=("",[]))
        r=difflib.SequenceMatcher(None,s,best[0]).ratio()
        kind="reworded" if r>=0.45 else "removed?"
        stats["reworded" if r>=0.45 else "removed"]+=1
        rep.append(dict(entry=name,old=s,oldkeys=keys,kind=kind,ratio=round(r,2),new=best[0],newkeys=best[1]))
json.dump(rep,open(S+"/g10_diff.json","w"),ensure_ascii=False,indent=1)
print(stats,len(rep))

# finer pass
SPL=re.compile(r'(?<=[.!?’”])\s+(?=[A-Z‘“ÆÂÔ])')
def fine(s): return [x.strip() for x in SPL.split(s) if x.strip()]
tot=dict(changed_chunks=0,rew=0,rem=0)
out=[]
for name in orig:
    ctext=strip(cur[name])
    csents=[x for para in re.findall(r'"((?:[^"\\]|\\.)*)"',cur[name]) for x in fine(strip(para))]
    for s,keys in sents(orig[name]):
        if not any(iswiki(k) for k in keys): continue
        if s in ctext: continue
        tot["changed_chunks"]+=1
        for x in fine(s):
            if x.startswith("##"): continue
            if x in ctext: continue
            best=max(csents,key=lambda c: difflib.SequenceMatcher(None,x,c).ratio())
            r=difflib.SequenceMatcher(None,x,best).ratio()
            k="reworded" if r>=0.5 else "removed"
            tot["rew" if r>=.5 else "rem"]+=1
            out.append(dict(entry=name,old=x,kind=k,r=round(r,2),new=best,oldkeys=keys))
json.dump(out,open(S+"/g10_diff2.json","w"),ensure_ascii=False,indent=1)
print(tot)
