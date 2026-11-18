#!/bin/bash
# One needs round: build input, push, wait for the files, mark done. Prints groups that got pages.
S=/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad
cd /home/user/historyofwales
git pull -q --ff-only origin claude/project-thread-j63wma
out=$(python3 $S/mkneeds.py); echo "$out"
n=$(echo "$out" | sed -n 's/items \([0-9]*\).*/\1/p')
[ "$n" = "0" ] && exit 0
keys=$(python3 -c "import json;print(' '.join(x['key'] for x in json.load(open('tools/source_research_in.json'))['items']))")
git add tools/source_research_in.json tools/source_research.py .github/workflows/source-research.yml && git commit -q -m "Source research: pages the helpers asked for

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01HQpyg82fpmdrm5B8LdkcWZ" -- tools/source_research_in.json tools/source_research.py .github/workflows/source-research.yml
for t in 1 2 3 4; do git push -q origin claude/project-thread-j63wma && break; git pull -q --no-rebase --no-edit origin claude/project-thread-j63wma; done
for i in $(seq 1 120); do
  sleep 20
  git fetch -q origin claude/project-thread-j63wma; git merge -q --no-edit origin/claude/project-thread-j63wma 2>/dev/null
  miss=0; for k in $(echo $keys | tr " " "\n" | sort -u); do [ -f _research/need/$k.txt ] || miss=$((miss+1)); done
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
