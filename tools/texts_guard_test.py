"""Regression test for the old-text guard (src/texts_guard.py): python3 tools/texts_guard_test.py
Makes in-memory copies of real pages, damages them the ways a woven rewrite could, and checks the guard catches each."""
import copy
import json
import os
import sys

os.environ["TEXTS_GUARD_SNAPSHOT"] = "1"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import texts_guard as G  # noqa: E402
import welshtexts as W  # noqa: E402

snap = json.load(open(G.SNAP, encoding="utf-8"))
nomark = next(p for p in snap if not snap[p]["tail"] and snap[p]["bangs"] and snap[p]["quotes"]["en"])
mark = next(p for p in snap if snap[p]["tail"] and snap[p]["rows"])
fails = 0


def run(name, pid, damage, want):
    global fails
    pages = copy.deepcopy(W.PAGES)
    figs = dict(W.FIGS)
    damage(pages[pid], figs)
    new = G.page_print(pid, pages[pid], figs, W.REFS.get(f"text-{pid}"), W.CITES, W.BY_ID.get(pid))
    parts = {p for p, _ in G.losses(snap[pid], new, pages[pid])}
    ok = (want in parts) if want else not parts
    fails += not ok
    print(("ok  " if ok else "FAIL"), name, pid, sorted(parts))


def keep_story_add_more(p, f):        # growing the story: allowed
    p["pEn"] = p["pEn"][:1] + ["## More", "New sourced history."] + p["pEn"][1:]
    p["pCy"] = p["pCy"][:1] + ["## Mwy", "Hanes newydd."] + p["pCy"][1:]


def drop_bang(p, f):
    p["pEn"] = [x for x in p["pEn"] if not x.startswith("!! ")]


def change_fig(p, f):
    k = next(x[3:].strip() for x in p["pEn"] if x.startswith("!! ") and x[3:].strip() in f)
    f[k] = f[k].replace("</p>", " </p>", 1) + "x"


def change_quote(p, f):
    q = snap[nomark]["quotes"]["en"][0]
    p["pEn"] = [x.replace(q, q[:-3] + "zzz") for x in p["pEn"]]


def whole_rewrite(p, f):             # a woven entry that replaced everything
    p["pEn"], p["pCy"] = ["## New", "Only new words."], ["## Newydd", "Geiriau newydd."]


def touch_tail(p, f):
    a = G._mark(p["pEn"])
    p["pEn"][a + 1] = p["pEn"][a + 1] + " x"


def drop_row(p, f):
    p["pEn"] = [x for x in p["pEn"] if not x.startswith("|| ")]


run("growing is allowed", nomark, keep_story_add_more, None)
run("verse box line dropped", nomark, drop_bang, "bangs")
run("verse box changed", nomark, change_fig, "figs")
run("quotation changed", nomark, change_quote, "quotes")
run("whole write-up replaced", nomark, whole_rewrite, "bangs")
run("old text touched", mark, touch_tail, "tail")
run("fact row dropped", mark, drop_row, "rows")
G.check(W.PAGES, W.FIGS, W.REFS, W.CITES, W.BY_ID)
print("live pages: nothing lost")
sys.exit(1 if fails else 0)
