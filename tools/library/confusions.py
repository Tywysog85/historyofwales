"""The last pass over a scanned Welsh text: a word found at most three times in the whole book is put right when one of the
usual misreadings of the 1849 type (e for c, li for h, rn for m, tb for th and so on) turns it into a word the book
uses at least eight times (and six times as often). mend(chapters) changes the paragraphs in place and returns the changes made."""
import collections, re

PAIRS = [("e", "c"), ("li", "h"), ("rn", "m"), ("m", "rn"), ("tb", "th"), ("cb", "ch"), ("ii", "u"), ("n", "u"),
         ("u", "n"), ("I", "l"), ("cl", "d"), ("f", "ff"), ("y", "v"), ("b", "h"), ("h", "b")]
# real words of the text that only look like misreadings
KEEP = {"aderyn", "tair", "pori", "wisc", "oll", "llw", "uar", "ben", "heu", "bone", "nyd", "ner", "kann", "dot", "medwi",
        "ieu", "eno", "doi", "llann", "adaf", "drwed", "olldeu", "garwyn", "gorwyn", "ganthi", "gallai", "byn"}


def variants(w):
    for a, b in PAIRS:
        for m in re.finditer(re.escape(a), w):
            yield w[:m.start()] + b + w[m.end():]


def mend(chapters, skip=("taliesin",)):
    C = collections.Counter(w for c in chapters if c["id"] not in skip for p in c["welsh"] for w in re.findall(r"[\w’']+", p))
    done = []
    for c in chapters:
        if c["id"] in skip:
            continue
        def fix(m):
            w = m.group(0)
            if C[w] > 3 or len(w) < 3 or w.lower() in KEEP:
                return w
            best = max(variants(w), key=lambda v: C[v], default=w)
            if C[best] >= max(8, 6 * C[w]):
                done.append((c["id"], w, best))
                return best
            return w
        c["welsh"] = [re.sub(r"[\w’']+", fix, p) for p in c["welsh"]]
    return done
