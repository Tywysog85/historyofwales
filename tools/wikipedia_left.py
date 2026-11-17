"""Rewrite tools/wikipedia_left.txt: the source keys that still point at Wikipedia (being replaced batch by batch).
Run it after replacing some, so the list only ever shrinks: python3 tools/wikipedia_left.py
It never adds a key that was not already on the list (a new Wikipedia source must be replaced, not listed)."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, ROOT)
sys.argv = sys.argv[:1]
import build  # noqa: E402,F401  (so every module has added its sources to cites.S)
import cites  # noqa: E402

P = os.path.join(ROOT, "tools", "wikipedia_left.txt")
HEAD = ("# Source keys that still point at Wikipedia. Ifan (17 Nov 2026) asked for every one to be replaced with a proper source.\n"
        "# This list only shrinks: build.py warns about any Wikipedia source not on it. Rewrite it with tools/wikipedia_left.py.\n")
old = {ln.strip() for ln in open(P, encoding="utf-8") if ln.strip() and not ln.startswith("#")} if os.path.exists(P) else None
wiki = sorted(k for k, s in cites.S.items() if cites.is_wikipedia(s))
keep = [k for k in wiki if old is None or k in old]
open(P, "w", encoding="utf-8").write(HEAD + "".join(k + "\n" for k in keep))
print(f"{len(keep)} left" + (f" ({len(old) - len(keep)} replaced since last time)" if old is not None else ""))
