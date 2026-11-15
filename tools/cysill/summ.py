import csv, glob, os, difflib, collections, re
W = r"D:\Website\historyofwales.cymru\_work\cysill"
flags, auto, pairs = {}, {}, collections.Counter()
for i in range(1, 15):
    nn = f"{i:02d}"
    rows = list(csv.DictReader(open(os.path.join(W, f"log-{nn}.tsv"), encoding="utf-8"), delimiter="\t"))
    flags[nn] = (len(rows), sum(bool(r["explanation"]) for r in rows), sum(r["flagged"].startswith("[no highlight") for r in rows))
    cp = os.path.join(W, f"changes-{nn}.tsv")
    n = 0
    if os.path.exists(cp):
        for r in csv.DictReader(open(cp, encoding="utf-8"), delimiter="\t"):
            a = re.findall(r"\S+", r["original line"]); b = re.findall(r"\S+", r["line after Cysill auto-correct (not saved)"])
            for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
                if t != "equal":
                    n += 1; pairs[(" ".join(a[i1:i2]), " ".join(b[j1:j2]))] += 1
    auto[nn] = n
L = ["Cysill 3.0 check of rhan-01.txt to rhan-14.txt - 14 Nov 2026 (rhan-14 re-exported and checked later the same day)", "",
     "file\tflags\twith explanation\tposition-only flags\tauto-corrections (changes-NN.tsv)"]
for nn in flags:
    L.append(f"rhan-{nn}.txt\t{flags[nn][0]}\t{flags[nn][1]}\t{flags[nn][2]}\t{auto[nn]}")
L.append(f"TOTAL\t{sum(v[0] for v in flags.values())}\t{sum(v[1] for v in flags.values())}\t{sum(v[2] for v in flags.values())}\t{sum(auto.values())}")
L += ["", "Notes:",
"- log-NN.tsv columns: file, line (line number in rhan-NN.txt), flagged text, Cysill's explanation balloon (read by OCR, so expect the odd misread letter; ' | ' separates its lines), first 3 suggestions, the full line of the file (~150 chars either side if the line is over 400 chars). ' / ' marks a line break inside a flag.",
"- Every flag was dismissed with Anwybyddu (ignore all), so a word is logged at its first occurrence in each file. The ignore list was cleared before each file, so each log stands alone.",
"- 'Position-only' flags have no highlighted word (e.g. 'A oes eisiau marc cwestiwn fan hyn?'); the flagged column shows the text just before the position.",
"- Cysill's Cywiro Awtomatig (auto-correct) is on and silently changed some words in memory without raising a flag. These are listed in changes-NN.tsv (original line vs line after auto-correct). Nothing was saved: the rhan-NN.txt files are unchanged.",
"", "Most frequent auto-corrections:"]
for (a, b), c in pairs.most_common(25):
    L.append(f"  {c}x  {a}  ->  {b}")
open(os.path.join(W, "summary.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))
