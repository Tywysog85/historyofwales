"""Every card with a coloured strip down its left side also has a thin soft-gold border all the way round (Ifan, 25 Nov
2026: "give them all that small border ... check every page for it", then "put the thicker bit back and keep the borders").

A card or panel (a rule with a full `border:` all round) that has a thicker coloured `border-left` must draw its full
border in var(--edge) (a soft gold, set in v6.css), not the faint var(--line), so the other three sides show. The strip's
colour is the card's own colour (--c: the age or section it belongs to). This check reads every stylesheet and CSS string
in src/ and build.py and stops the build on a strip card whose full border is not var(--edge). Quote bars (a left line and
no full border) are not cards and are left alone. A genuine exception can put the comment /* edge-ok */ inside the rule.
"""
import os
import re

FULL = re.compile(r"(?<![-\w])border\s*:\s*1px\s+solid\s+(?!var\(--edge\))", re.I)
THICK_LEFT = re.compile(r"border-left\s*:\s*([2-9]|\d\d)px\s+solid", re.I)


def _files(root):
    src = os.path.join(root, "src")
    for f in sorted(os.listdir(src)):
        if f.endswith((".css", ".py")) and f != "card_borders.py":
            yield os.path.join(src, f)
    yield os.path.join(root, "build.py")


def rules(text):
    """(selector, body, start of body, end of body) for each simple CSS rule in a text."""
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
        sel = re.sub(r"/\*.*?\*/", "", text[max(last, m.start() - 300):m.start()], flags=re.S).strip().split("\n")[-1]
        last = m.end()
        yield sel, text[m.end():end], m.end(), end


def find(root):
    bad = []
    for path in _files(root):
        text = open(path, encoding="utf-8").read()
        if "border-left" not in text:
            continue
        for sel, body, a, _ in rules(text):
            if "edge-ok" not in body and FULL.search(body) and THICK_LEFT.search(body):
                bad.append((path, text.count("\n", 0, a) + 1, sel.strip()[:90]))
    return bad


def check(root):
    bad = find(root)
    if bad:
        msg = "\n".join(f"   {os.path.relpath(p, root)}:{n}  {s}" for p, n, s in bad)
        raise SystemExit("STOP: a card with a coloured left strip has no visible border round the other sides. "
                         "Use border: 1px solid var(--edge) as well (src/card_borders.py):\n" + msg)


if __name__ == "__main__":
    import sys
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    b = find(here)
    print("\n".join(f"{os.path.relpath(p, here)}:{n}  {s}" for p, n, s in b) or "OK: every strip card has its thin border all round")
    sys.exit(1 if b else 0)
