import json,re,ast
O=json.load(open("g12_orig.json"))
src=open("/home/user/historyofwales/src/event_more_revival.py",encoding="utf-8").read()
tree=ast.parse(src); ADD={}
for node in tree.body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Subscript) and getattr(node.targets[0].value,'id','')=='ADD':
        ADD[ast.literal_eval(node.targets[0].slice)]={kw.arg:ast.literal_eval(kw.value) for kw in node.value.keywords if kw.arg in('en','cy')}
SP=re.compile(r'(?<=[.!?’”\]])\s+(?=[A-Z‘“(\d])')
def sents(p): return [s for s in SP.split(p) if s.strip()]
WK=re.compile(r'cite:([^\]]*)')
def wiki(s):
    return any(k.endswith('-wiki') or '-wiki-' in k or k.endswith('-cy') and not k.startswith('g12') for m in WK.findall(s) for k in m.split(','))
stop=set("the a an and of in to was were his her he she it its on at by for with as from that this which their they them is be had has have but not or into".split())
def words(s): return set(w for w in re.findall(r"[A-Za-z0-9]+",re.sub(r'\[\[cite:[^\]]*\]\]','',s).lower()) if w not in stop and len(w)>2)
out=[]
for k,d in O.items():
    cur=ADD[k]['en']; curtxt=" ".join(cur); cw=words(curtxt)
    for i,(a,b) in enumerate(zip(d['en'],cur)):
        if a==b: continue
        bs=set(sents(b))
        for s in sents(a):
            if s in bs or s.startswith('##') : continue
            if s.replace(re.sub(r'.*(\[\[cite:[^\]]*\]\])$',r'\1',s),'') in curtxt: kind='source swapped'
            else:
                w=words(s); r=len(w&cw)/max(1,len(w))
                kind='reworded' if r>=0.6 else 'taken out'
            out.append(dict(entry=k,para=i,old=s,kind=kind,wiki=wiki(s)))
json.dump(out,open("g12_diff.json","w"),ensure_ascii=False,indent=0)
from collections import Counter
print(Counter((x['kind'],x['wiki']) for x in out))
# heading changes
for k,d in O.items():
    for a,b in zip(d['en'],ADD[k]['en']):
        if a.startswith('##') and a!=b: print("HEAD",k,"|",a,"->",b)
