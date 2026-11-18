import sys, re, json, os
D="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad"
cm=json.load(open(D+"/chipmap.json"))
for k in sys.argv[1:]:
    for fk in cm.get(k,[]):
        p=f"{D}/research/{fk}.txt"
        if not os.path.exists(p): print(k,"NOFILE",fk); continue
        t=open(p,encoding="utf-8",errors="replace").read()
        print(f"## {k} {p}")
        for m in re.finditer(r"^=== SOURCE: (.+)$",t,re.M):
            if "FAILED" not in m.group(1):
                nxt=t[m.end():m.end()+200].split("\n")[1][:120]
                print("   OK", m.group(1)[:150], "|", nxt)
        if "=== OTHER LINKS" in t:
            print("   other links:", len(t.split("=== OTHER LINKS")[1].strip().splitlines())-1)
