"""Every card has the same thin border all the way round (Ifan, 25 Nov 2026: "some of the cards have a full border
around it ... others don't. Give them all that small border. Check every page for it").

A card or panel (a rule with a full `border:` all round) must not also have a thicker coloured `border-left`, which made
the edge look missing on the other three sides. Cards use `border: 1px solid var(--edge)` (a soft gold, set in v6.css),
the same all round. This check reads every stylesheet and CSS string in src/ and build.py and stops the build if a rule
has both a full border and a thick left edge. Quote bars (a left line and no full border) are not cards and are left alone.
A genuine exception can put the comment /* edge-ok */ inside the rule.
"""
import os
import re

FULL = re.compile(r"(?<![-\w])border\s*:\s*1px\s+solid", re.I)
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
        raise SystemExit("STOP: a card has a thick coloured left edge. Every card has the same thin border all round "
                         "(border: 1px solid var(--edge); src/card_borders.py):\n" + msg)


if __name__ == "__main__":
    import sys
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    b = find(here)
    print("\n".join(f"{os.path.relpath(p, here)}:{n}  {s}" for p, n, s in b) or "OK: every card has a full thin border")
    sys.exit(1 if b else 0)
