#!/bin/bash
S=/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad
cd /home/user/historyofwales
n=$(python3 -c "import json;print(len(json.load(open(\"tools/source_research_in.json\"))[\"items\"]))")
keys=$(python3 -c "import json;print(\" \".join(x[\"key\"] for x in json.load(open(\"tools/source_research_in.json\"))[\"items\"]))")
for i in $(seq 1 120); do
  sleep 20
  git fetch -q origin claude/project-thread-j63wma; git merge -q --ff-only origin/claude/project-thread-j63wma 2>/dev/null
  miss=0; for k in $keys; do [ -f _research/need/$k.txt ] || miss=$((miss+1)); done
  [ $miss -le $((n/20)) ] && break
done
python3 - <<'PY'
import json, os
S="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad"
mp=json.load(open(S+"/needs_map.json")); from collections import Counter; c=Counter()
for k,v in mp.items():
    if not v["done"] and os.path.exists("/home/user/historyofwales/_research/need/"+k+".txt"):
        v["done"]=True; c[v["group"]]+=1
json.dump(mp,open(S+"/needs_map.json","w"),ensure_ascii=False,indent=1)
print("READY", dict(c))
PY
