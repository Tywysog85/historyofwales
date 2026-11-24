"""Mend the plain, mechanical scanning (OCR) mistakes in the Library's English texts (fourth site check, 24 Nov 2026).

Only mistakes where the right word is certain: "tbe"/"tlie" -> "the", "IVIay" -> "May", "may he he" -> "may he be",
a small word printed twice ("in in", "the the"), and words split by an old line-end hyphen ("some- what" -> "somewhat",
"soul- corroding" -> "soul-corroding"). The translators' own wording is never changed, and the Welsh and Latin columns
are left alone (except tbe/IVIay, which are never Welsh). Run: python3 tools/library/fix_scan_errors.py [--dry]
Then build; pages too garbled to mend this way carry the "uncorrected scan" note (scan_note in src/library.py).
"""
import collections, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOUBLE = "the|of|in|and|a|he|they|his|with|to|been"   # never "that that", "had had", "her her", "will will" (real English)
COMPOUND_END = re.compile(r"(ed|ing|like|born|mown|stones|way|children|father|daughter|name|spread|about|day|four|nine|three|six|five|seven|eight)$")


def vocab():
    v = collections.Counter()
    for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")):
        for ch in json.load(open(f, encoding="utf-8")).get("chapters", []):
            for p in ch.get("english") or []:
                if isinstance(p, str):
                    v.update(w.lower() for w in re.findall(r"[A-Za-z]+", p))
    return v


def mend_english(p, v, log):
    def hy(m):
        a, b = m.group(1), m.group(2)
        j = (a + b).lower()
        if (not a[0].islower() and a not in ("Cy", "Drem")) or a.endswith("ing"):   # "being- wasted" is a dash
            return m.group(0)
        if COMPOUND_END.search(b) and v[a.lower()] >= 3 and v[b.lower()] >= 3 and v[j] < 3:
            log.append(f"{m.group(0)} -> {a}-{b}")
            return f"{a}-{b}"
        if v[j] >= 3 and not (v[a.lower()] >= 3 and v[b.lower()] >= 3 and COMPOUND_END.search(b)):
            log.append(f"{m.group(0)} -> {a}{b}")
            return a + b
        return m.group(0)
    q = re.sub(r"\bmay he he\b", "may he be", p)
    q = re.sub(r"\b(Merionethshire|Every) \1\b", r"\1", q)
    q = re.sub(r"\b(" + DOUBLE + r") \1\b", r"\1", q)
    q = re.sub(r"\b([A-Za-z]{2,})- ([a-z]{2,})\b", hy, q)
    return q


def mend_any(p):
    q = re.sub(r"\b(tbe|tlie)\b", "the", p)
    q = re.sub(r"\b(Tbe|Tlie)\b", "The", q)
    return q.replace("IVIay", "May")


def main(dry):
    v = vocab()
    total = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json"))):
        raw = open(f, encoding="utf-8").read()
        d = json.loads(raw)
        n = 0
        for ch in d.get("chapters", []):
            for key in ("english", "welsh"):
                xs = ch.get(key)
                if not isinstance(xs, list):
                    continue
                for i, p in enumerate(xs):
                    if not isinstance(p, str):
                        continue
                    log = []
                    q = mend_any(p)
                    if key == "english":
                        q = mend_english(q, v, log)
                    if q != p:
                        n += 1
                        xs[i] = q
                        if dry:
                            for x in log:
                                print(os.path.basename(f), x)
        if n:
            total += n
            print(f"{os.path.basename(f)}: {n} paragraphs mended")
            if not dry:
                indent = 1 if raw.startswith("{\n ") else 0 if raw.startswith("{\n") else None
                with open(f, "w", encoding="utf-8") as fh:
                    json.dump(d, fh, ensure_ascii=False, indent=indent)
                    if raw.endswith("\n"):
                        fh.write("\n")
    print("total paragraphs:", total)


if __name__ == "__main__":
    main("--dry" in sys.argv)
