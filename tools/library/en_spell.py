"""A last pass on scanned English: a word the library's other English never uses becomes the commonest word that the
usual scan slips (or one small change) make of it, and two words run together are parted. Used by make_hengwrt2.py."""
import re

ABC = "abcdefghijklmnopqrstuvwxyz"
MULTI = [("rn", "m"), ("m", "rn"), ("ni", "m"), ("in", "m"), ("iii", "m"), ("ii", "u"), ("ii", "n"), ("li", "h"), ("h", "li"),
         ("hi", "lu"), ("cl", "d"), ("d", "cl"), ("vv", "w"), ("tb", "th"), ("jj", "p"), ("jp", "p"), ("1", "l"), ("1", "i"),
         ("ü", "u"), ("í", "i"), ("ì", "i"), ("î", "i"), ("ï", "i"), ("é", "e"), ("è", "e"), ("rc", "re"), ("ri", "n"),
         ("fi", "h"), ("f", "s"), ("U", "ll"), ("H", "ll"), ("I", "l"), ("l", "i"), ("i", "l"), ("c", "e"), ("o", "e"),
         ("e", "c"), ("n", "u"), ("u", "n"), ("a", "e"), ("s", "a"), ("j", "i"), ("y", "v"), ("b", "h"), ("h", "b")]
KEEP = {"thee", "thou", "thy", "thine", "hast", "hath", "doth", "quoth", "ye", "art", "wot", "wist", "nay", "aye", "lo",
        "unto", "wherefore", "whither", "thither", "hither", "shalt", "wilt", "canst", "dost", "didst", "saith"}


def _ocr(w):
    out = set()
    for a, b in MULTI:
        i = w.find(a)
        while i >= 0:
            out.add(w[:i] + b + w[i + len(a):])
            i = w.find(a, i + 1)
    return out


def _edits1(w):
    sp = [(w[:i], w[i:]) for i in range(len(w) + 1)]
    return ({l + r[1:] for l, r in sp if r} | {l + c + r[1:] for l, r in sp if r for c in ABC}
            | {l + c + r for l, r in sp for c in ABC})


def speller(vocab, own):
    memo = {}

    def fix(m):
        w = m.group(0)
        if w in memo:
            return memo[w]
        lw = w.lower()
        best = w
        if len(lw) > 2 and vocab[lw] == 0 and lw not in KEEP:
            cands = {}
            for v in _ocr(lw) | {y for x in _ocr(lw) for y in _ocr(x)}:
                if vocab[v.lower()] >= 2:
                    cands[v.lower()] = vocab[v.lower()] * 4
            if not cands and len(lw) > 4:
                for v in _edits1(lw):
                    if vocab[v] >= 30:
                        cands[v] = vocab[v]
            if not cands and len(lw) > 5:          # a scan slip and one more small change
                for x in _ocr(lw):
                    for v in _edits1(x):
                        if vocab[v] >= 60:
                            cands[v] = vocab[v]
            if not cands and len(lw) > 5:          # two words run together
                for i in range(2, len(lw) - 1):
                    a, b = lw[:i], lw[i:]
                    if vocab[a] >= 200 and vocab[b] >= 50:
                        cands[a + " " + b] = min(vocab[a], vocab[b])
            if cands:
                v = max(cands, key=cands.get)
                best = v[0].upper() + v[1:] if w[0].isupper() else v
        memo[w] = best
        return best
    return fix


def apply(text, fix):
    return re.sub(r"[A-Za-zÀ-ſ1]*[A-Za-z][A-Za-zÀ-ſ1]*", fix, text)
