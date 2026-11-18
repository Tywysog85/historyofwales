import json,re,sys
sys.path.insert(0,"/home/user/historyofwales/src")
P=json.load(open('/home/user/historyofwales/_listen/pages.json'))
src=open("/home/user/historyofwales/src/event_more_revival.py",encoding="utf-8").read()
ns={}
# parse ADD blocks crudely by exec of a stub
import ast
tree=ast.parse(src)
ADD={}
for node in tree.body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Subscript):
        t=node.targets[0]
        if getattr(t.value,'id','')=='ADD':
            key=ast.literal_eval(t.slice)
            d={kw.arg:ast.literal_eval(kw.value) for kw in node.value.keywords if kw.arg in('en','cy')}
            ADD[key]=d
byname={}
for pid,p in P.items():
    byname.setdefault(p.get('en'),[]).append(pid)
res={}
for k,d in ADD.items():
    ids=byname.get(k,[])
    if not ids: print("NOPAGE",k); continue
    p=P[ids[0]]; pen=p.get('pEn') or p.get('pen') or []
    n=len(d['en'])
    tail=pen[-n:]
    same=sum(a==b for a,b in zip(tail,d['en']))
    # find start: first heading of ADD
    try: i=pen.index(d['en'][0])
    except ValueError: i=None
    print(f"{k[:40]:40} n={n} pEn={len(pen)} tailsame={same} firstidx={i}")
    res[k]=dict(en=tail,cy=(p.get('pCy') or [])[-n:])
json.dump(res,open("g12_orig.json","w"),ensure_ascii=False,indent=0)
