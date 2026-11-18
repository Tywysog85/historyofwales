"""Turn scratchpad/needs/*.json into a source research round. Writes tools/source_research_in.json and needs_map.json."""
import json, os, re, glob, sys
S = "/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad"
R = "/home/user/historyofwales"
mp = json.load(open(f"{S}/needs_map.json")) if os.path.exists(f"{S}/needs_map.json") else {}
items, new = [], 0
DONE = {l.split()[0] for l in open(f"{S}/agents.txt") if l.strip().endswith("DONE")}
for f in sorted(glob.glob(f"{S}/needs/*.json")):
    g = os.path.basename(f)[:-5]
    if g in DONE:
        continue
    try:
        d = json.load(open(f))
    except Exception as e:
        print("BAD JSON", f, e); continue
    for label, urls in d.items():
        if isinstance(urls, str): urls = [urls]
        urls = [u for u in urls if isinstance(u, str) and u.startswith("http") and "wikipedia.org" not in u]
        slug = re.sub(r"[^A-Za-z0-9]+", "_", label.split(" (")[0])[:60].strip("_") or "x"
        key = f"need-{g}-{slug}"
        ent = mp.get(key)
        if ent and ent.get("done") and set(ent["urls"]) >= set(urls):
            continue
        fp = f"{R}/_research/need/{key}.txt"
        if ent and not set(ent["urls"]) >= set(urls) and os.path.exists(fp):
            os.remove(fp)  # new addresses for an old label: fetch again
        if ent and not ent.get("done") and os.path.exists(fp):
            ent["done"] = True; continue
        mp[key] = dict(group=g, label=label, urls=urls, done=False)
        if any(i["key"] == key for i in items): continue
        items.append(dict(key=key, urls=urls, wiki=[], chars=250000))
        new += 1
cfg = dict(branch="claude/project-thread-j63wma", out="_research/need", shards=min(10, max(1, len(items) // 15 + 1)), read=0, chars=250000, threads=6, items=items)
json.dump(cfg, open(f"{R}/tools/source_research_in.json", "w"), ensure_ascii=False, indent=1)
json.dump(mp, open(f"{S}/needs_map.json", "w"), ensure_ascii=False, indent=1)
print("items", len(items), "shards", cfg["shards"])
