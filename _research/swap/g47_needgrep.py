import json,sys,re,os
S="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad"
mp=json.load(open(S+'/needs_map.json'))
pat=re.compile(sys.argv[1],re.I)
for k,v in sorted(mp.items()):
    s=v['label']+' '+' '.join(v['urls'])
    if pat.search(s):
        p="/home/user/historyofwales/_research/need/"+k+".txt"
        sz=os.path.getsize(p) if os.path.exists(p) else -1
        print(k,sz,'|',v['label'][:150],'|',' '.join(v['urls'])[:300])
