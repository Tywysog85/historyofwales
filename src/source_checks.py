"""Checks on the sources beside the claims (Ifan's list of 22 December 2026, items 29 and 32). build.py runs them.

clashes()        Two source files must never give one source name ([[cite:name]]) to two different sources: the later one
                 silently took the place of the first (the lines on Rhodri Mawr's sons showed the source for the old man
                 of Pencader, and Paul Robeson's lines a report on the holy well at Penrhys). Also a name given twice
                 inside one file.
bad_marks(pages) Every marker on a finished page is well formed and names real sources, before the chips are made:
                 [[cite:name]] or [[cite:name,other-name]], small letters, figures and hyphens. Says the page, the
                 language and the source file and line.
leftover(out)    No marker, whole or broken, is left as text in any file of the built site.
Tests: python3 tools/test_source_checks.py
"""
import ast
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GOOD = re.compile(r"\[\[cite:([a-z0-9][a-z0-9-]*(?: ?, ?[a-z0-9][a-z0-9-]*)*)\]\]")
# anything that was meant as a marker: "[[cite", "[cite:", "[[ cite", "[[Cite:", "[[citee:", "[[cte:x]]", and "cite:x]]"
LOOSE = re.compile(r"\[\[?\s*cite\b[^<\n]{0,80}|\[\[\s*c[a-z]{1,5}\s*:[^<\n]{0,80}|\bcite:[a-z0-9,\- ]+\]\]?", re.I)


def clashes(modules=None):
    """[(name, file, file)] for a source name that stands for two different sources."""
    if modules is None:
        modules = [m for m in list(sys.modules.values())
                   if m and os.path.dirname(os.path.abspath(getattr(m, "__file__", None) or "/")) == HERE]
    first, bad = {}, []
    for m in modules:
        c = getattr(m, "CITES", None)
        for k, v in (c.items() if isinstance(c, dict) else ()):
            if not isinstance(v, dict):
                continue
            if k in first and first[k][1] != v:
                bad.append((k, first[k][0], m.__name__))
            first.setdefault(k, (m.__name__, v))
    return bad


def twice(src, name="a file"):
    """[(name, file, file)] for a source name written twice inside one file (Python keeps only the last)."""
    bad = []
    if "CITES" not in src:
        return bad
    seen = {}
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, ast.Dict):
            here = {}
            for k, v in zip(n.keys, n.values):
                if isinstance(k, ast.Constant) and isinstance(k.value, str) and isinstance(v, ast.Call):
                    d = ast.dump(v)
                    if k.value in here and here[k.value] != d:
                        bad.append((k.value, name, name))
                    here[k.value] = d
        elif isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Subscript):
            t = n.targets[0]
            if getattr(t.value, "id", "") == "CITES" and isinstance(t.slice, ast.Constant):
                d = ast.dump(n.value)
                if seen.get(t.slice.value, d) != d:
                    bad.append((t.slice.value, name, name))
                seen[t.slice.value] = d
    return bad


def check_names():
    bad = clashes()
    for f in sorted(glob.glob(os.path.join(HERE, "*.py"))):
        with open(f, encoding="utf-8") as fh:
            bad += twice(fh.read(), os.path.basename(f)[:-3])
    if bad:
        raise SystemExit("SOURCE NAMES USED TWICE (src/source_checks.py): one name stands for two different sources, so one "
                         "of them would be lost. Give one a name of its own and use it in the text it belongs to:\n"
                         + "\n".join(f"  {k}: src/{a}.py and src/{b}.py" for k, a, b in bad[:40]))
    print("Source names (src/source_checks.py): every name stands for one source")


def _where(frag):
    """file:line of a broken marker in src/, for the message."""
    for f in sorted(glob.glob(os.path.join(HERE, "*.py")) + glob.glob(os.path.join(HERE, "*.json"))):
        with open(f, encoding="utf-8") as fh:
            s = fh.read()
        i = s.find(frag)
        if i >= 0:
            return f"src/{os.path.basename(f)}:{s.count(chr(10), 0, i) + 1}"
    return "source file not found"


def broken(text, names):
    """The broken markers in one text: badly formed, with an empty place, or naming a source that is not there."""
    if not re.search(r"cite\s*:|\[\[\s*c", text, re.I):
        return []
    bad = [f"[[cite:{m.group(1)}]] (no source called {k.strip()})" for m in GOOD.finditer(text)
           for k in m.group(1).split(",") if k.strip() not in names]
    return bad + [m.group(0)[:70] for m in LOOSE.finditer(GOOD.sub("", text))]


def bad_marks(pages, names):
    out = []
    for name, text in pages.items():
        if not isinstance(text, str) or not name.endswith(".html"):
            continue
        for b in broken(re.sub(r"<(script|style)\b.*?</\1\s*>", "", text, flags=re.S), names):
            out.append((name, "Cymraeg" if name.startswith("cy/") else "English", b))
    if out:
        raise SystemExit(f"BROKEN SOURCE MARKERS: {len(out)} (src/source_checks.py). Write [[cite:name]] or [[cite:name,other]]:\n"
                         + "\n".join(f"  {n} ({lang}): {b}  <- {_where(b.split(' (no source')[0][:40])}" for n, lang, b in out[:40]))


def leftover(out):
    bad = []
    for d, _, fs in os.walk(out):
        for f in fs:
            if f.endswith((".html", ".json", ".xml", ".txt", ".md")) or f in ("data.js", "welsh.js", "placenames.js"):
                with open(os.path.join(d, f), encoding="utf-8", errors="replace") as fh:
                    s = fh.read()
                if "cite:" in s or "[[cite" in s:
                    bad += [f"{os.path.relpath(os.path.join(d, f), out)}: {m.group(0)[:60]}" for m in LOOSE.finditer(s)][:3]
    if bad:
        raise SystemExit(f"SOURCE MARKERS LEFT AS TEXT on the built site: {len(bad)} (src/source_checks.py):\n  " + "\n  ".join(bad[:40]))
