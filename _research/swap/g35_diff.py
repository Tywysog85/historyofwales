import re,sys,difflib,ast
sys.path.insert(0,'/home/user/historyofwales/src')
import cites
WIKI={k for k,v in cites.S.items() if 'wikipedia.org' in (v.get('url') or '') or 'wikipedia.org' in (v.get('url_cy') or '')}
def pages(path):
    t=open(path,encoding='utf-8').read()
    out={}
    for m in re.finditer(r'^(\w+)\["(.+?)"\] = dict\(', t, re.M):
        start=m.end()
        nxt=re.search(r'^\w+\[".+?"\] = dict\(', t[start:], re.M)
        body=t[start:start+nxt.start()] if nxt else t[start:]
        em=re.search(r'\ben=\[(.*?)\n    \],', body, re.S)
        if not em: continue
        lines=[ast.literal_eval(l.strip().rstrip(',')) for l in em.group(1).split('\n') if l.strip().startswith('"') or l.strip().startswith("'")]
        out[m.group(2)]=lines
    return out
def strip(s): return re.sub(r'\[\[cite:[^\]]*\]\]','',s)
def haswiki(s): return any(k in WIKI for mk in re.findall(r'\[\[cite:([^\]]*)\]\]',s) for k in mk.split(','))
def sents(lines):
    r=[]
    for l in lines:
        if l.startswith(('##','!!','||')): continue
        for p in re.split(r'(?<=\]\])\s*', l):
            if p.strip(): r.append(p.strip())
    return r
for fn in ['event_long_modern_a.py','event_long_modern_b.py']:
    old=pages('/home/user/hw-build/src/'+fn); new=pages('/home/user/historyofwales/src/'+fn)
    for title in old:
        o=[s for s in sents(old[title])]; n=sents(new.get(title,[]))
        nstr=set(strip(x) for x in n)
        for s in o:
            if not haswiki(s): continue
            if strip(s) in nstr: continue
            print(f"{fn}|{title}|{strip(s)}")

print("=====")
for fn in ['event_long_modern_a.py','event_long_modern_b.py']:
    old=pages('/home/user/hw-build/src/'+fn); new=pages('/home/user/historyofwales/src/'+fn)
    for title in old:
        if title not in sys.argv[1:]: continue
        print("##",title)
        for l in difflib.unified_diff([strip(x) for x in old[title]],[strip(x) for x in new[title]],lineterm='',n=0):
            if l.startswith(('---','+++','@@')): continue
            print(l)
