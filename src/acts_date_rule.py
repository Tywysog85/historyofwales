"""The Laws in Wales Acts are dated 1535 and 1542, in English and Cymraeg (Ifan, 7 Dec 2026).

Books give 1535/1536 and 1542/1543 (old or modern count of the year); the site uses one way only, the years of
the Acts' short titles in law. This check reads src/ before the build and stops it if "1536" or "1543" stands next
to the Acts (Laws in Wales Act, Act(s) of Union, Deddf(au) Uno, Deddf Cyfreithiau yng Nghymru, "the Act of 1536",
"Deddf 1536", "1536–1543" ...). The one line on the Laws in Wales Acts page that explains the two ways of counting
carries the marker  acts-date-ok  in a comment on the same line. The Library's old books keep their own dates.
"""
import os
import re

ACTS = r"(?:laws in wales acts?|acts? of union|union acts?|d?deddf(?:au)? uno|n?[dh]?deddf(?:au)? cyfreithiau yng nghymru|language clause|cymal iaith|\bacts?\b|n?d?deddf(?:au)?\b|statud|statute)"
YEAR = r"(?<![\w/-])(?:1536|1543)(?![\w-])"
YEAR_RE = re.compile(YEAR)
BEFORE = re.compile(rf"{ACTS}[^.\n]{{0,25}}$", re.I)
AFTER = re.compile(rf"^[^.\n]{{0,6}}{ACTS}|^\s*(?:–|-|—|and|a|to|i)\s*(?:15)?4[23]\b", re.I)
SKIP = re.compile(r"suppression|diddymu 15|dissolution|act of supremacy|\bba\b|cite:", re.I)


def find(root):
    src, bad = os.path.join(root, "src"), []
    for dirpath, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in ("library_texts",)]
        for f in sorted(files):
            if not f.endswith((".py", ".json", ".js", ".html", ".txt")) or f == "acts_date_rule.py":
                continue
            path = os.path.join(dirpath, f)
            try:
                text = open(path, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            if "1536" not in text and "1543" not in text:
                continue
            for n, line in enumerate(text.split("\n"), 1):
                if "acts-date-ok" in line:
                    continue
                if "1536" not in line and "1543" not in line:
                    continue
                for m in YEAR_RE.finditer(line):
                    if not (BEFORE.search(line[max(0, m.start() - 70):m.start()]) or AFTER.search(line[m.end():m.end() + 40])):
                        continue
                    bit = line[max(0, m.start() - 30):m.end() + 20]
                    if not SKIP.search(bit):
                        bad.append((os.path.relpath(path, root), n, bit))
                        break
    return bad


def check(root):
    bad = find(root)
    if bad:
        print("\nACTS DATE RULE (Ifan, 7 Dec 2026): the Laws in Wales Acts are 1535 and 1542, never 1536 / 1543.")
        for path, n, bit in bad[:40]:
            print(f"  {path}:{n}: …{bit}…")
        if len(bad) > 40:
            print(f"  … and {len(bad) - 40} more")
        print("Change them to 1535 / 1542 (Deddf 1535, 1535–1542), or add  acts-date-ok  in a comment for a real exception.")
        raise SystemExit(1)


if __name__ == "__main__":
    for b in find(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))):
        print(*b)
