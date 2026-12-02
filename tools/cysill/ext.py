"""Extract Welsh sentences from a built site's cy/ folder (recursive).
usage: ext.py <site_cy_dir> <out.tsv>   -> rows: relpath \t sentence
"""
import sys, os, re
sys.path.insert(0, r"D:\Website\historyofwales.cymru\tools\cysill")
from html.parser import HTMLParser
from filt import score

SKIP = {'script', 'style', 'svg', 'noscript', 'template', 'head'}
BLOCK = {'p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'td', 'th', 'dt', 'dd', 'blockquote',
         'figcaption', 'caption', 'section', 'article', 'header', 'footer', 'nav', 'button', 'summary',
         'label', 'option', 'title', 'br', 'tr'}


VOID = {'br','img','meta','link','input','hr','source','wbr','area','base','col','embed','param','track'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.depth=0; s.stack=[]; s.buf=[]; s.lines=[]
    @property
    def q(s): return any(x[1] for x in s.stack)
    def flush(s):
        t=re.sub(r'\s+',' ',''.join(s.buf)).strip()
        if t: s.lines.append((t, s._bq))
        s.buf=[]
    def handle_starttag(s,tag,a):
        d=dict(a)
        if tag in SKIP: s.depth+=1
        elif tag in BLOCK: s.flush()
        if tag not in VOID:
            cls=d.get('class') or ''
            isq = tag in ('blockquote','q','cite') or (d.get('lang') not in (None,'cy')) or any(w in cls for w in ('poem','verse','quote','orig','source-text'))
            s.stack.append((tag,isq))
        s._bq=s.q
        for k in ('alt','title','aria-label','placeholder'):
            if s.depth==0 and d.get(k): s.lines.append((d[k].strip(), s.q))
    def handle_endtag(s,tag):
        if tag in SKIP: s.depth=max(0,s.depth-1)
        elif tag in BLOCK: s.flush()
        for i in range(len(s.stack)-1,-1,-1):
            if s.stack[i][0]==tag: del s.stack[i:]; break
        s._bq=s.q
    def handle_data(s,d):
        if s.depth==0:
            if not s.buf: s._bq=s.q
            s.buf.append(d)

def sents(l):
    for x in re.split(r'(?<=[.!?…])\s+|\s*[·•|]\s*|←|→|↗', l):
        x = x.strip(' "“”')
        if x: yield x


def main(root, out):
    rows = []
    for dp, dn, fn in os.walk(root):
        for f in sorted(fn):
            if not f.endswith('.html'): continue
            path = os.path.join(dp, f)
            rel = os.path.relpath(path, root).replace('\\', '/')
            p = P(); p.feed(open(path, encoding='utf-8').read()); p.flush()
            for l, quoted in p.lines:
                for s in sents(l):
                    rows.append((rel, 'Q' if quoted else '', s))
    with open(out, 'w', encoding='utf-8') as o:
        for r in rows: o.write('\t'.join(r) + '\n')
    print(len(rows))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

