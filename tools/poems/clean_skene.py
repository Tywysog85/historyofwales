"""Rough clean of Skene's Four Ancient Books (1868) OCR (archive.org djvu.txt) for one poem.

python3 tools/poems/clean_skene.py <djvu.txt> <first line> <last line> welsh|english
Prints the poem lines with running heads, page numbers and blank lines taken out and the commonest scan errors mended
(U or Il for ll, b for h after a capital, doubled spaces). The output is checked and finished by hand.
"""
import re
import sys

f, a, b, kind = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
lines = open(f, encoding="utf-8", errors="replace").read().split("\n")[a - 1:b]
HEAD = re.compile(r"(BLACK BOOK OF CAER|BOOK OF TALIESSIN|BOOK OF ANEURIN|RED BOOK OF HERGEST|POEMS RELATING|LEGENDARY HEROES|"
                  r"HISTORICAL POEMS|^\d+$|^Fol\. |handwriting|written in a different hand|^[ivxlcIVXLC\d]+\.?$|^\W*$)")
out = []
for ln in lines:
    s = re.sub(r"\s+", " ", ln).strip()
    if not s or HEAD.search(s):
        continue
    if kind == "welsh":
        s = re.sub(r"\bU(?=[a-z])", "ll", s)
        s = re.sub(r"(?<=[a-z])U(?=[a-z])", "ll", s)
        s = re.sub(r"\bIl(?=[aeiouwy])", "ll", s)
        s = s.replace(" .", ".").replace("  ", " ")
    else:
        s = re.sub(r"^[ivxlIVXL]+[.,]?\s+", "", s)
        s = re.sub(r"\bUw", "Llw", s)
    out.append(s)
print("\n".join(out))
