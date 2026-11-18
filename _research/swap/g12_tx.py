import json,re
T="/root/.claude/projects/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/subagents/agent-a57d773972ba59b5d.jsonl"
uses={}; out=[]
for line in open(T):
    try: o=json.loads(line)
    except: continue
    m=o.get("message",{}); c=m.get("content")
    if not isinstance(c,list): continue
    for b in c:
        if b.get("type")=="tool_use" and b.get("name")=="Bash":
            uses[b["id"]]=b["input"].get("command","")
        if b.get("type")=="tool_result":
            cmd=uses.get(b.get("tool_use_id"),"")
            if "g12_show.py" not in cmd: continue
            cc=b.get("content"); 
            if isinstance(cc,list): cc="\n".join(x.get("text","") for x in cc if isinstance(x,dict))
            out.append((cmd,cc))
print(len(out))
for cmd,cc in out:
    print("CMD:",cmd[:200].replace("\n"," | "))
