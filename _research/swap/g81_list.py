import sys, re, collections, os, json
os.chdir("/home/user/historyofwales"); sys.path.insert(0,"src"); a=sys.argv[1:]; sys.argv=sys.argv[:1]
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
FILES="place_long_tudor_b.py princes.py princes2.py princes3.py princes4.py quiz_weeks.json realm_rich.py silver_cy.py silver_en.py slate_cy.py slate_en.py stones_cy.py stones_en.py".split()
tot=collections.Counter(); per=collections.defaultdict(collections.Counter)
for f in FILES:
    t=open("src/"+f,encoding="utf-8").read()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", t):
        ks=[k.strip() for k in m.group(1).split(",")]
        for k in ks:
            if k in W: tot[k]+=1; per[f][k]+=1
    # keys outside markers
    for k in W:
        n=len(re.findall(r'["\']'+re.escape(k)+r'["\']', t))
        if n: print("BARE", f, k, n)
for f in FILES: print(f, sum(per[f].values()), dict(per[f]))
print(len(tot))
