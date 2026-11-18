import sys,re,collections
sys.path.insert(0,"/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
for f in sys.argv[1:]:
    t=open(f).read()
    cur=None; c=collections.defaultdict(collections.Counter)
    for line in t.splitlines():
        m=re.match(r'(LONG|ADD|GROW)\["([^"]+)"\]',line)
        if m: cur=m.group(2)
        for mm in re.finditer(r"\[\[cite:([^\]]*)\]\]",line):
            for k in mm.group(1).split(","):
                k=k.strip()
                if k in W: c[cur][k]+=1
    print("==",f)
    for e,cc in c.items(): print(" ",e,dict(cc))
