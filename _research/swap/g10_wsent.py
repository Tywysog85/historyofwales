import re,sys
sys.path.insert(0,"/home/user/historyofwales/src")
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
t=open("/home/user/historyofwales/src/event_more_kings.py",encoding="utf-8").read()
exec(open("/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/g10_list.py").read().split("ENTRIES=")[1].split("\n")[0].join(["ENTRIES=",""]))
for e in ENTRIES:
    i=t.index('ADD["%s"] = dict('%e); j=t.index("cy=[",i)
    blk=t[i:j]
    for para in re.findall(r'^    "(.*)",$',blk,flags=re.M):
        # split into sentence groups ending with markers
        for m in re.finditer(r"(.*?)\[\[cite:([^\]]*)\]\]",para):
            ks=[k.strip() for k in m.group(2).split(",")]
            if any(k in W for k in ks):
                print("##",e,"|",m.group(2)); print("  ",m.group(1).strip()[-400:])
