import sys, re, importlib, os
os.chdir("/home/user/historyofwales"); sys.path.insert(0,"src"); a=sys.argv[1:]; sys.argv=sys.argv[:1]
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
mod = importlib.import_module(a[0])
allk=set()
for pid in a[1:]:
    e = mod.LONG[pid]
    print("=====", pid)
    for i,(x,y) in enumerate(zip(e["en"], e["cy"])):
        ks=[k for m in re.findall(r"\[\[cite:([^\]]*)\]\]", x) for k in m.split(",")]
        allk|=set(ks)
        flag = "W" if any(k in W for k in ks) else " "
        if "-a" in os.environ.get("SHOWALL","") or flag=="W" or x.startswith("##") is False and x.startswith("||"):
            print(f"{flag}[{i}] {x}")
            if os.environ.get("CY") and flag=="W": print(f"   cy[{i}] {y}")
    print("chips:", ", ".join(sorted(k for k in allk if k not in W)))
    print("wiki:", ", ".join(sorted(k for k in allk if k in W)))
