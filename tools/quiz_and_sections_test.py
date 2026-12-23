"""Quick tests without a build (Ifan's items 17, 18, 37 and 38, 23 Dec 2026): repeated ids, the language switch's section pairs,
the weekly quiz checks and the leaderboard's answer keys. Run: python3 tools/quiz_and_sections_test.py   (exit 1 on a failure)"""
import copy, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import weeklyquiz as WQ   # noqa: E402
from welshpages import pair_ids   # noqa: E402

bad = []


def same(what, got, want):
    print(("  ✓ " if got == want else "  ✗ ") + what)
    if got != want:
        bad.append(f"{what}: got {got!r}, wanted {want!r}")


# 18: the real function, taken out of build.py (importing build.py would start a build's worth of work)
src = open(os.path.join(ROOT, "build.py"), encoding="utf-8").read()
ns = {"re": re}
exec(src[src.index("_ID = re.compile("):src.index("def unique_titles_en")], ns)
ids = lambda *names: re.findall(r'id="([^"]+)"', ns["unique_ids"]("x", "".join(f'<p id="{n}">' for n in names)))
same("repeats of one id get their own numbers", ids("name", "name", "name"), ["name", "name-2", "name-3"])
same("an id already written as name-2 keeps its address", ids("name", "name", "name-2"), ["name", "name-3", "name-2"])
same("also when it stands first", ids("name-2", "name", "name", "name"), ["name-2", "name", "name-3", "name-4"])

# 17
h = lambda *x: [("h2", i) for i in x]
same("sections in the same order pair one by one", pair_ids(h("early", "late"), h("cynnar", "hwyr")), ({"early": "cynnar", "late": "hwyr"}, []))
same("a section with one id in both languages is itself, wherever it stands", pair_ids(h("a", "faq", "b"), h("faq", "c", "d"))[0].get("faq"), None)
same("an extra section in one language leaves the others paired", pair_ids(h("a", "faq", "b", "only-english"), h("aa", "faq", "bb", "cc", "dd")), ({"a": "aa"}, ["b", "only-english", "bb", "cc", "dd"]))
same("different heading levels never pair", pair_ids([("h2", "a"), ("h3", "b")], [("h3", "x"), ("h2", "y")])[0], {})

# 37
weeks = WQ.load()
same("the quiz weeks on the site are all right", WQ.problems(weeks), [])
first = sorted(weeks)[0]


def broken(what, change, word):
    w = {first: copy.deepcopy(weeks[first])}
    w = change(w) or w
    got = WQ.problems(w, {})
    same("caught: " + what, any(word in x for x in got), True)


broken("a right answer that is no option", lambda w: w[first]["qs"][1].update(a=9), "right answer")
broken("True as an answer", lambda w: w[first]["qs"][1].update(a=True), "right answer")
broken("two options the same", lambda w: w[first]["qs"][2]["o"].__setitem__(1, w[first]["qs"][2]["o"][0]), "two options")
broken("nine questions", lambda w: w[first]["qs"].pop() and None, "9 questions")
broken("no Cymraeg question", lambda w: w[first]["qs"][3].update(h=["Which?", ""]), "question is missing")
broken("no explanation", lambda w: w[first]["qs"][3].pop("x") and None, "explanation is missing")
broken("a week that is not a Monday", lambda w: {"2026-11-10": w[first]}, "not a Monday")
broken("a wrong week number", lambda w: w[first].update(n=7), "should be week 1")
broken("no weeks at all", lambda w: {"x": {}}, "not a date")

# 38
known = WQ.keys()
w = {first: copy.deepcopy(weeks[first])}
v = WQ.version(w[first])
same("every published week's key is kept", [k for k in known if WQ.version(weeks[k]) not in known[k]], [])
w[first]["qs"][0]["x"][0] += " More."
same("a reworded explanation is the same version", WQ.version(w[first]), v)
w[first]["qs"][0]["a"] = (w[first]["qs"][0]["a"] + 1) % 4
same("a corrected answer is a new version", WQ.version(w[first]) != v, True)
same("and the build asks for its key to be kept", any("quiz_keys.json" in x for x in WQ.problems(w, known)), True)

if bad:
    sys.exit("FAILED:\n  " + "\n  ".join(bad))
print("Quiz and sections test passed")
