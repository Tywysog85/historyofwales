"""Phones go down the page, never across (Ifan, 23 and 25 Nov 2026).

Chip, filter, tab and button rows must wrap down the page on phones (a grid, two a row, like the Timeline's filters),
never sit in one row that scrolls sideways. The People page's age chips slipped through once because its own rule
(in v6.css) still said "nowrap; overflow-x: auto" after the Timeline and Search were fixed. This check reads every
stylesheet and every CSS string in src/ and build.py, and stops the build if a rule for a chip/filter/tab/row
selector makes it scroll sideways. A genuine exception (not a row of choices) can end its selector list with the
comment /* sideways-ok */ inside the rule.
"""
import os
import re

ROW_SEL = re.compile(r"chip|filter|tabs?\b|pills?|-row\b|-btns\b|-buttons\b|toggles?\b", re.I)
SIDEWAYS = re.compile(r"flex-wrap\s*:\s*nowrap|overflow(?:-x)?\s*:\s*(?:auto|scroll)|scroll-snap-type\s*:\s*x", re.I)


def _files(root):
    src = os.path.join(root, "src")
    for f in sorted(os.listdir(src)):
        if f.endswith((".css", ".py", ".html", ".js")):
            yield os.path.join(src, f)
    yield os.path.join(root, "build.py")


def find(root):
    bad = []
    for path in _files(root):
        text = open(path, encoding="utf-8").read()
        if path.endswith(".js"):
            # inline style strings in scripts: a chip row given a sideways scroll by script
            for m in re.finditer(r"chip[^\n]{0,200}?(overflow-x\s*[:=]\s*['\"]?(?:auto|scroll)|flexWrap\s*=\s*['\"]nowrap)", text):
                bad.append((path, text.count("\n", 0, m.start()) + 1, m.group(0)[:90]))
            continue
        # walk the braces once (a regex over the big data files would take minutes)
        last = 0
        for m in re.finditer(r"[{}]", text):
            if m.group() == "}":
                last = m.end()
                continue
            end = text.find("}", m.end())
            nxt = text.find("{", m.end())
            if end < 0 or (0 <= nxt < end):
                last = m.end()
                continue
            sel, body = text[max(last, m.start() - 300):m.start()], text[m.end():end]
            sel = re.sub(r"/\*.*?\*/", "", sel, flags=re.S).strip().split("\n")[-1]
            last = m.end()
            if "sideways-ok" in body or not ROW_SEL.search(sel) or not SIDEWAYS.search(body):
                continue
            bad.append((path, text.count("\n", 0, m.start()) + 1, sel.strip()[:90]))
    return bad


def check(root):
    bad = find(root)
    if bad:
        msg = "\n".join(f"   {os.path.relpath(p, root)}:{n}  {s}" for p, n, s in bad)
        raise SystemExit("STOP: a chip/filter row would scroll sideways on phones. Rows must wrap down the page "
                         "(two a row, like the Timeline's filters; CLAUDE.md, Phones):\n" + msg)


if __name__ == "__main__":
    import sys
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    b = find(here)
    print("\n".join(f"{os.path.relpath(p, here)}:{n}  {s}" for p, n, s in b) or "OK: no sideways chip rows")
    sys.exit(1 if b else 0)
