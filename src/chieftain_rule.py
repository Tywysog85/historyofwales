"""No king or prince is ever called a "chieftain" (Ifan, 21 Dec 2026), on any page, in the site's own words.

The rule is for the site's own wording only, never poems (Ifan, 21 Dec 2026): a poem written or translated with
"chieftain" in it stays that way, and so do quotes.

Welsh rulers are kings (brenin) or princes (tywysog); a lesser ruler is a lord (arglwydd). This check reads the site's
own text in src/ before the long build and stops it if "chieftain", "chieftains" or "chieftaincy" has crept back in.

Left alone, because they are other people's words: a quote inside ‘…’ or “…” on the same line, the Library's old books
(src/library_texts/), old published translations (src/poems_full/, src/famous_poems/, the *_text.py files) and the
Centre's Guto'r Glyn translations. Comment lines are skipped. A quote that runs over two lines, or a book or
picture title, can carry the marker  chieftain-ok  on the same line. Poem lines are skipped: src/poems_en/ and the verse
lines (english=[...] lists) of src/poets_poems/. Any other line to leave goes in src/chieftain_ok.txt (path|words).
"""
import os
import re

WORD = re.compile(r"chieftain\w*", re.I)
COMMENT = re.compile(r"^\s*(?:#|//|/\*|\*)")
SKIP_DIRS = ("library_texts", "poems_full", "poems_en", "famous_poems")


def _quoted(line, pos):
    d = s = 0
    for i, ch in enumerate(line[:pos]):
        if ch == "“":
            d += 1
        elif ch == "”":
            d = max(0, d - 1)
        elif ch == "‘":
            s += 1
        elif ch == "’" and s and not (line[i + 1:i + 2] or " ").isalpha():
            s -= 1
    return d > 0 or s > 0


def _known(root):
    path = os.path.join(root, "src", "chieftain_ok.txt")
    if not os.path.exists(path):
        return []
    rows = [r.split("|", 1) for r in open(path, encoding="utf-8").read().split("\n") if "|" in r and not r.startswith("#")]
    return [(a.strip(), b.strip()) for a, b in rows]


def find(root):
    src, bad, known = os.path.join(root, "src"), [], _known(root)
    for dirpath, _dirs, files in os.walk(src):
        if any(x in dirpath for x in SKIP_DIRS):
            continue
        for f in sorted(files):
            if (not f.endswith((".py", ".en", ".json", ".js", ".html", ".txt", ".md")) or f in ("chieftain_rule.py", "chieftain_ok.txt")
                    or f.endswith("_text.py") or "guto-r-glyn" in f):
                continue
            path = os.path.join(dirpath, f)
            try:
                text = open(path, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            if "hieftain" not in text and "HIEFTAIN" not in text:
                continue
            verse = "poets_poems" in dirpath
            in_list = False
            for n, line in enumerate(text.split("\n"), 1):
                if verse:  # poem lines: an english=[...] list, which may run over several lines
                    if "english=[" in line:
                        in_list = "]" not in line.split("english=[", 1)[1]
                        continue
                    if in_list:
                        in_list = "]" not in line
                        continue
                if COMMENT.match(line) or "chieftain-ok" in line:
                    continue
                rel = os.path.relpath(path, root).replace(os.sep, "/")  # Windows gives src\\x.py; the allow-list uses src/x.py
                if any(rel == a and b in line for a, b in known):
                    continue
                for m in WORD.finditer(line):
                    if not _quoted(line, m.start()):
                        s = max(0, m.start() - 50)
                        bad.append((os.path.relpath(path, root), n, line[s:m.end() + 20]))
                        break
    return bad


def check(root):
    bad = find(root)
    if bad:
        print("\nCHIEFTAIN RULE (Ifan, 21 Dec 2026): no king or prince is ever called a chieftain.")
        for path, n, bit in bad[:40]:
            print(f"  {path}:{n}: …{bit}…")
        if len(bad) > 40:
            print(f"  … and {len(bad) - 40} more")
        print("Write king, prince (tywysog) or lord (arglwydd) instead; a quote that runs over two lines can carry  chieftain-ok.")
        raise SystemExit(1)


if __name__ == "__main__":
    check(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    print("Chieftain rule: no problems.")
