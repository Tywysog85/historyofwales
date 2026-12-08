"""No feelings in the site's own voice (Ifan, 8 Dec 2026), English and Cymraeg.

The site speaks as "I" for facts and for finding your way ("I have drawn the hall", "please tell me"), but page text
never says how "I" feel about something: no "I feel", "I love", "I find it moving", "for me this is", "to me",
"I like to think", "I hope", "I am glad / proud" (Cymraeg: "rwy’n teimlo", "rwy’n caru", "rwy’n hoffi meddwl",
"mae’n fy nghyffwrdd", "i mi, ...", "teimlaf", "hoffaf"). Write the fact instead, still proud.

This check reads src/*.py before the long build and WARNS (it does not stop the build). Words inside quotation marks
(‘…’ “…”) and quoted blocks ("> ...") are skipped, because real people and old poets may say "I love"; so are the poem
folders. A line that must keep such words can carry the marker  feelings-ok .
"""
import os
import re

EN = (r"\bI (?:feel|felt|love|adore|admire|cherish|enjoy|like to (?:think|picture|imagine|keep)|like (?:that|a book|best)"
      r"|can[’']t help|cannot help|am (?:moved|glad|thrilled|touched|proud to)|was (?:moved|touched)"
      r"|find (?:it|this|that|the)\b[^.]{0,40}\b(?:moving|fitting|touching|heartening|proudest|hard to think)|hope (?:that|so|one day))\b"
      r"|\bwhat moves me\b|\bmoves me\b|\bmy favourite\b|(?:^|[\"\]] |[.!?] )(?:For|To) me,? (?:this|it|that|the|these)\b"
      r"|\bto my mind\b|\bI think this story is most moving\b")
CY = (r"[Rr]wy[’']n (?:teimlo|caru|hoffi|mwynhau|gobeithio|falch o|hoff iawn|edmygu)|\b[Tt]eimlaf\b|\bHoffaf\b|\bHoffwn feddwl\b"
      r"|[Aa]nodd gennyf|fy nghyffwrdd|[Mm]ae[’']n well gennyf feddwl|yr wyf yn (?:ei )?(?:charu|caru|hoffi|falch)|fy ffefryn"
      r"|yn fy marn i|\bGobeithiaf\b|(?:^|[\"\]] |[.!?] )I mi,? (?:mae|dyma|dyna|y |yr )")
PAT = re.compile(f"(?:{EN})|(?:{CY})")
SKIP_DIRS = ("famous_poems", "poets_poems")
SKIP_FILES = ("feelings_rule.py", "cymraeg.py", "bk_cymraeg_sanskrit.py")
QUOTE = re.compile(r"‘[^‘]*?’(?=[\s.,;:!?)\]|\"']|$)|“[^”]*”")


def _mask(line):
    return QUOTE.sub(lambda m: m.group(0)[0] + "Q" * (len(m.group(0)) - 2) + m.group(0)[-1], line)


def find(root):
    src, hits = os.path.join(root, "src"), []
    for dirpath, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            if not f.endswith(".py") or f in SKIP_FILES or (f.startswith("welshtexts_") and f.endswith("_text.py")):
                continue
            path = os.path.join(dirpath, f)
            try:
                lines = open(path, encoding="utf-8").read().split("\n")
            except (UnicodeDecodeError, OSError):
                continue
            for n, line in enumerate(lines, 1):
                s = line.strip()
                if "feelings-ok" in line or s.startswith(("#", '"> ', "'> ", '"""')):
                    continue
                m = PAT.search(_mask(line))
                if m:
                    a = max(0, m.start() - 40)
                    hits.append((os.path.relpath(path, root), n, line[a:m.end() + 30].strip()))
    return hits


def warn(root):
    hits = find(root)
    if hits:
        print(f"\nFEELINGS RULE (Ifan, 8 Dec 2026): {len(hits)} line(s) may say how 'I' feel. Rewrite as a plain, proud fact"
              " (EDITORIAL.md, Voice), or add  feelings-ok  if it is a quotation:")
        for path, n, bit in hits[:30]:
            print(f"  {path}:{n}: …{bit}…")
        if len(hits) > 30:
            print(f"  … and {len(hits) - 30} more")
    return hits


if __name__ == "__main__":
    warn(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
