"""Miles, never kilometres, on every page in English and Cymraeg (Ifan, 26 Nov 2026).

Distances are given in miles ("milltir" in Cymraeg; "1 filltir", "2 filltir", "dwy filltir"), areas in square miles
("milltir sgwâr"). This check reads every text, data and script file in src/ before the long build and stops it if
a distance in km, kilometres, cilometr or cilomedr (and their mutations) has crept back in. Comment lines are skipped, and a genuine exception
(a quoted old text, a picture's file name) can carry the marker  miles-ok  on the same line.
Metres for heights and small sizes are fine.
"""
import os
import re

NUM_KM = re.compile(r"(?<![\w/+])\d(?:[\d,.]*\d)?\s?-?(?:km²?|kilometres?|kilometers?|[cgk]ilometr\w*|chilometr\w*|[cg]ilomedr\w*|chilomedr\w*)(?![\w/+]|-[0-9a-z]|\.(?:jpe?g|png|webp))")
WORD_KM = re.compile(r"\b(?:kilometres?|kilometers?|cilometr\w*|gilometr\w*|chilometr\w*|cilomedr\w*|gilomedr\w*|chilomedr\w*|kilometre)\b", re.I)
COMMENT = re.compile(r"^\s*(?:#|//|/\*|\*)")


def find(root):
    src, bad = os.path.join(root, "src"), []
    for dirpath, _dirs, files in os.walk(src):
        for f in sorted(files):
            if not f.endswith((".py", ".json", ".js", ".html", ".txt", ".md")) or f == "miles_rule.py":
                continue
            path = os.path.join(dirpath, f)
            try:
                text = open(path, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            if "km" not in text and "ilometr" not in text and "ILOMETR" not in text and "ilomedr" not in text.lower():
                continue
            for n, line in enumerate(text.split("\n"), 1):
                if COMMENT.match(line) or "miles-ok" in line:
                    continue
                m = NUM_KM.search(line) or WORD_KM.search(line)
                if m:
                    s = max(0, m.start() - 40)
                    bad.append((os.path.relpath(path, root), n, line[s:m.end() + 20]))
    return bad


def check(root):
    bad = find(root)
    if bad:
        print("\nMILES RULE (Ifan, 26 Nov 2026): give distances in miles / milltir, never km or kilometres.")
        for path, n, bit in bad[:40]:
            print(f"  {path}:{n}: …{bit}…")
        if len(bad) > 40:
            print(f"  … and {len(bad) - 40} more")
        print("Convert them to miles (1 km = 0.62 miles), or add  miles-ok  on the line for a quoted old text.")
        raise SystemExit(1)
