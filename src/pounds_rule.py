"""Pounds, never dollars, for money on every page in English and Cymraeg (Ifan, 15 Dec 2026).

Money is given in pounds (£). A sum first paid in dollars is turned into pounds at that year's rate (src/proper_money.py
holds the sources) and the dollar figure, written in words, goes in brackets only where it is needed for accuracy:
"about £3.8 million a series (9 million dollars)". This check reads the page text files in src/ before the long build
and stops it if a dollar sign before a number ($9, US$50, C$4,000) has crept in. Comment lines are skipped; the old
books of the Library (src/library_texts/) and src/static/ are left alone, and a source's own title can carry the
marker  pounds-ok  on the same line.
"""
import os
import re

DOLLAR = re.compile(r"(?<![\w/\\])(?:US|C|A|NZ|HK)?\$\s?\d")
COMMENT = re.compile(r"^\s*(?:#|//|/\*|\*)")
SKIP_DIRS = {"static", "library_texts", "__pycache__"}


def find(root):
    src, bad = os.path.join(root, "src"), []
    for dirpath, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            if not f.endswith((".py", ".json", ".html", ".txt", ".md")) or f == "pounds_rule.py":
                continue
            path = os.path.join(dirpath, f)
            try:
                text = open(path, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            if "$" not in text:
                continue
            for n, line in enumerate(text.split("\n"), 1):
                if "$" not in line or COMMENT.match(line) or "pounds-ok" in line:
                    continue
                m = DOLLAR.search(line)
                if m:
                    s = max(0, m.start() - 40)
                    bad.append((os.path.relpath(path, root), n, line[s:m.end() + 30]))
    return bad


def check(root):
    bad = find(root)
    if bad:
        print("\nPOUNDS RULE (Ifan, 15 Dec 2026): give money in pounds (£), never dollars.")
        for path, n, bit in bad[:40]:
            print(f"  {path}:{n}: …{bit}…")
        if len(bad) > 40:
            print(f"  … and {len(bad) - 40} more")
        print("Turn the sum into pounds at that year's rate (sources in src/proper_money.py), with the dollar figure in words\n"
              "in brackets only if needed: “about £3.8 million (9 million dollars)”. A source's own title may carry  pounds-ok.")
        raise SystemExit(1)


if __name__ == "__main__":
    check(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    print("pounds rule: no dollar signs in page text")
