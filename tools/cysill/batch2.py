import re,sys
sys.path.insert(0,'.')
from filt import score
def sents(l):
    for s in re.split(r'(?<=[.!?…])\s+|\s*[·•|]\s*|←|→|↗', l):
        s=s.strip(' "“”')
        if s: yield s
def pieces(s):
    for p in re.sub(r'([a-zà-ÿŵŷ’.,;:!?)\]])([A-ZÀ-ÝŴŶ])', r'\1\n\2', s).split('\n'):
        p=p.strip()
        if p: yield p
old=set()
for fn in ['old.tsv','new.tsv']:
    for line in open(fn):
        for s in sents(line.rstrip('\n').split('\t',1)[1]):
            old.add(s)
            for p in pieces(s): old.add(p)
for line in open('/mnt/project-files/welsh-check/hanes-cymru-welsh-text.txt'):
    for s in sents(line.strip()): old.add(s)
out=[];seen=set()
for line in open('new2.tsv'):
    f,l=line.rstrip('\n').split('\t',1)
    for s in sents(l):
        if s in old: continue
        for p in pieces(s):
            if p in old or p in seen: continue
            seen.add(p)
            w,e,c=score(p)
            if re.search(r'\b(Press|edition|published|eds?\.|trans\.|University|Books|Prynu|AbeBooks)\b',p): continue
            if e>0 and e>=c: continue
            if not [x for x in re.findall(r"[^\W\d_]+",p) if x[0].islower()]: continue
            if len(w)>=3 and c>=1 or (len(w)>=6 and c>e):
                out.append((f,p))
print(len(out),sum(len(p) for f,p in out))
open('all2.tsv','w').write(''.join(f+'\t'+p+'\n' for f,p in out))
from collections import Counter
c=Counter(f.split('-')[0] for f,p in out); print(c.most_common(15))
