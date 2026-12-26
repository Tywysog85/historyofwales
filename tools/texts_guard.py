"""Old-text guard tool (src/texts_guard.py).
python3 tools/texts_guard.py snapshot                 save every page's print (only from a clean main, by hand)
python3 tools/texts_guard.py check                    run the guard without a build
python3 tools/texts_guard.py accept <id> "<reason>"   re-save one page after the second checker proved a fact wrong
python3 tools/texts_guard.py owner-fig <id> <fig> "<reason>"   re-save ONE verse box only, for a word change Ifan himself approved (name his message in the reason)
"""
import datetime
import json
import os
import sys

os.environ["TEXTS_GUARD_SNAPSHOT"] = "1"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import texts_guard as G  # noqa: E402
import welshtexts as W  # noqa: E402

now = G.prints(W.PAGES, W.FIGS, W.REFS, W.CITES, W.BY_ID)
cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
if cmd == "snapshot":
    json.dump(now, open(G.SNAP, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print(f"saved {len(now)} pages to {G.SNAP}")
elif cmd == "check":
    G.check(W.PAGES, W.FIGS, W.REFS, W.CITES, W.BY_ID)
    print("old-text guard: nothing lost")
elif cmd == "accept" and len(sys.argv) > 3:
    pid, why = sys.argv[2], " ".join(sys.argv[3:])
    snap = json.load(open(G.SNAP, encoding="utf-8"))
    if pid not in snap or pid not in now:
        sys.exit(f"no page {pid}")
    bad = G.losses(snap[pid], now[pid], W.PAGES[pid])
    never = [b for b in bad if b[0] in G.NEVER]
    if never:
        sys.exit("REFUSED: the old text, a '!! ' line or a verse box would be lost; put it back:\n" + "\n".join(f"  [{p}] {d}" for p, d in never))
    snap[pid] = now[pid]
    json.dump(snap, open(G.SNAP, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    with open(G.LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.date.today()} {pid}: {why} | accepted: " + "; ".join(f"[{p}] {d}" for p, d in bad) + "\n")
    print(f"accepted {pid} ({len(bad)} changes), logged in src/texts_guard_log.txt")
elif cmd == "owner-fig" and len(sys.argv) > 4:
    pid, fig, why = sys.argv[2], sys.argv[3], " ".join(sys.argv[4:])
    snap = json.load(open(G.SNAP, encoding="utf-8"))
    if pid not in snap or pid not in now or fig not in snap[pid]["figs"] or fig not in now[pid]["figs"]:
        sys.exit(f"no verse box {fig} on page {pid}")
    other = [b for b in G.losses(snap[pid], now[pid], W.PAGES[pid]) if not (b[0] == "figs" and f" {fig} " in b[1])]
    if other:
        sys.exit("REFUSED: more than this one verse box changed:\n" + "\n".join(f"  [{p}] {d}" for p, d in other))
    snap[pid]["figs"][fig] = now[pid]["figs"][fig]
    json.dump(snap, open(G.SNAP, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    with open(G.LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.date.today()} {pid}: OWNER-APPROVED verse box {fig}: {why}\n")
    print(f"accepted verse box {fig} on {pid}, logged in src/texts_guard_log.txt")
else:
    sys.exit(__doc__)
