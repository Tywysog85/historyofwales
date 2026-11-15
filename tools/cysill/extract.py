import sys, os, re, html
from html.parser import HTMLParser
SKIP = {'script','style','svg','noscript','template','head'}
BLOCK = {'p','div','li','h1','h2','h3','h4','h5','h6','td','th','dt','dd','blockquote','figcaption','caption','section','article','header','footer','nav','button','a','summary','label','option','title','br','tr','span'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.depth=0; s.buf=[]; s.lines=[]
    def flush(s):
        t=re.sub(r'\s+',' ',''.join(s.buf)).strip()
        if t: s.lines.append(t)
        s.buf=[]
    def handle_starttag(s,tag,a):
        if tag in SKIP: s.depth+=1
        elif tag in BLOCK and tag not in ('a','span'): s.flush()
        d=dict(a)
        for k in ('alt','title','aria-label','placeholder'):
            if s.depth==0 and d.get(k): s.lines.append(d[k].strip())
    def handle_endtag(s,tag):
        if tag in SKIP: s.depth=max(0,s.depth-1)
        elif tag in BLOCK and tag not in ('a','span'): s.flush()
    def handle_data(s,d):
        if s.depth==0: s.buf.append(d)
root=sys.argv[1]; seen=set(); out=[]
for f in sorted(os.listdir(root)):
    if not f.endswith('.html'): continue
    p=P(); p.feed(open(os.path.join(root,f),encoding='utf-8').read()); p.flush()
    for l in p.lines:
        if l not in seen:
            seen.add(l); out.append((f,l))
for f,l in out: print(f+'\t'+l)
