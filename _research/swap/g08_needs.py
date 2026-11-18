import json, sys, os
P="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/needs/g08.json"
d=json.load(open(P)) if os.path.exists(P) else {}
d.setdefault(sys.argv[1], [])
for u in sys.argv[2:]:
    if u not in d[sys.argv[1]]: d[sys.argv[1]].append(u)
json.dump(d, open(P,"w"), indent=1, ensure_ascii=False)
print(len(d), "labels;", sum(len(v) for v in d.values()), "urls")
