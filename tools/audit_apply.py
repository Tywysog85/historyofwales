"""Find and apply the wording changes of a long outside audit report (28 Dec 2026, J132-J431).

    python3 tools/audit_apply.py REPORT.txt J392          # dry run from J392 on: what would change, what was not found
    python3 tools/audit_apply.py REPORT.txt J392 --write  # apply; --skip J397.1,J400 leaves those for a hand edit

The report gives each change as "address | place", CURRENT, the words, REPLACE WITH, the words. The words on the page are
matched in src/ word by word, across cite marks, links, tags, string joins and curly or straight quotes, and "Cymraeg" on an
English page also matches "Welsh" in the source (src/cymraeg_rule.py turns it round at build). Only the words that differ
are changed, so cite marks between them stay. Read the dry run: short words can match other pages ("--only J399.0=sd11b").
Never apply before a second checker has read the findings against their sources (CLAUDE.md, second fact-check).
"""
import difflib
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GAP = r"(?:\s|<[^<>]{0,400}>|\[\[[^\[\]|]*\]\]|\[\[[^\[\]|]*\||\]\]|[\"']\s*\+?\s*[\"']|\\n|\*|\\)*"
MARK = re.compile(r"\[\[(?:cite:)?[\w,-]+\]\]|<[^<>]+>|\[\[[^\]|]+\|")


def findings(text):
    """{"J392": [(address, place, current words, new words), ...]}"""
    out, key = {}, None
    for line in text.split("\n"):
        m = re.match(r"(J\d{2,3}) \| ", line)
        if m:
            key = m[1]
            out[key] = []   # the index at the top names each finding too: the last block is the full one
        if key:
            out[key].append(line)
    pat = re.compile(r"^(https://\S+) \| ([^\n]*)\nCURRENT\n(.*?)\nREPLACE WITH\n(.*?)(?=\n\nhttps://\S+ \| [^\n]*\nCURRENT|\n\n*Evidence|\Z)", re.S | re.M)
    return {k: pat.findall("\n".join(v)) for k, v in out.items()}


def word_pattern(w):
    o = "".join("['’‘]" if c in "'’‘" else r'(?:\\?["“”])' if c in '"“”' else "[–-]" if c in "–-" else re.escape(c) for c in w)
    m = re.match(r"^(\W*)(Cymraeg|Cymry)(\W.*|)$", w, re.S)
    return f"(?:{o}|{re.escape(m[1])}(?:the )?Welsh{re.escape(m[3])})" if m else o


def changes(source, spans, old, new):
    """[(start, end, words)] for the words that differ, and the cite marks or tags a change would swallow."""
    out, marks = [], []
    for tag, a, b, x, y in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        words = " ".join(new[x:y])
        if b > a:
            s, t = spans[a][0], spans[b - 1][1]
            marks += MARK.findall(source[s:t])
            if not words:
                t, s = (t + 1, s) if source[t:t + 1] == " " else (t, s - 1 if source[s - 1:s] == " " else s)
            out.append((s, t, words))
        elif a:
            out.append((spans[a - 1][1], spans[a - 1][1], " " + words))
        else:
            out.append((spans[0][0], spans[0][0], words + " "))
    return out, marks


def main(argv):
    write = "--write" in argv
    opt = {argv[i]: argv[i + 1] for i in range(len(argv) - 1) if argv[i] in ("--skip", "--only")}
    skip = set(opt.get("--skip", "").split(","))
    only = dict(x.split("=") for x in opt.get("--only", "").split(",") if x)
    first = int(argv[1].lstrip("J"))
    files = {f: open(f, encoding="utf-8", newline="").read() for f in glob.glob(os.path.join(ROOT, "src", "**", "*.py"), recursive=True)}
    todo = {}
    for key, rows in findings(open(argv[0], encoding="utf-8").read()).items():
        if int(key[1:]) < first or key in skip:
            continue
        for i, (address, place, cur, new) in enumerate(rows):
            name = f"{key}.{i}"
            if name in skip:
                continue
            old = cur.split()
            rare = sorted(set(re.findall(r"[^\W\d_]{4,}", cur)) - {"Cymraeg", "Cymry"}, key=len, reverse=True)[:6]
            pat = re.compile(GAP.join(f"({word_pattern(w)})" for w in old)) if len(old) <= 95 else None
            hits = [(f, m) for f, s in files.items() if pat and all(w in s for w in rare) and only.get(name, "") in f for m in pat.finditer(s)]
            if not hits:
                print(f"NOT FOUND {name} {address} | {cur[:80]!r}")
            elif len(hits) > 2:
                print(f"{len(hits)} PLACES {name}: {sorted({os.path.basename(f) for f, _ in hits})[:6]}")
            for f, m in hits:
                eds, marks = changes(files[f], [m.span(n + 1) for n in range(len(old))], old, new.split())
                if marks:
                    print(f"HAND EDIT {name} {os.path.basename(f)}: the change holds {marks}")
                    continue
                for s, t, words in eds:
                    todo.setdefault(f, {}).setdefault((s, t), []).append((name, words))
    n = 0
    for f, eds in todo.items():
        s, last = files[f], None
        for (a, b), v in sorted(eds.items(), reverse=True):
            if len({w for _, w in v}) > 1 or (last is not None and b > last):
                print(f"CLASH {os.path.basename(f)}: {[x for x, _ in v]}")
                continue
            s, last, n = s[:a] + v[0][1] + s[b:], a, n + 1
        if write:
            open(f, "w", encoding="utf-8", newline="").write(s)
    print(f"{n} changes in {len(todo)} files, {'written' if write else 'dry run'}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1:])
