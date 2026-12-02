"""Check the new Cymraeg sentences for clear mutation and small-word slips (run after check_welsh.py).

    python3 tools/spellcheck/check_welsh.py --since $(cat tools/spellcheck/welsh_last.txt)
    python3 tools/spellcheck/check_welsh_mutations.py        # reads _spellcheck/welsh-new.tsv

Rules (only ones a machine can be sure of; quotations in ‘…’ and old Welsh are skipped):
- soft mutation after am, ar, at, dan, dros, drwy, trwy, heb, hyd, i, o, gan, wrth, dau, dwy, dy, pa, mor, rhy, go
  (mor, rhy and go leave ll and rh alone): "i gwneud" -> "i wneud", "o pobl" -> "o bobl"
- aspirate after â, gyda, tua, tri, chwe: "gyda cleddyf" -> "gyda chleddyf"
- nasal after fy: "fy tad" -> "fy nhad"
- aspirate on names after a (and), gyda, â, tua: "a Penda" -> "a Phenda" (only names the site mutates elsewhere; Cadw never); and "tra’n" -> "wrth"
- ym only before m, yng only before ng: "ym Ionawr" -> "ym mis Ionawr"
- ac before a consonant ("ac pan"), tuag before anything but at/ati/allan ("tuag Iwerddon")
A flag is only raised when the word is a real radical form (the hunspell Welsh dictionary knows it, and it is not
itself the mutated form of another word) and its mutated form is a real word too. Read each flag: names, English
words and set phrases can still trip it. Writes _spellcheck/welsh-mutations.txt.
"""
import collections, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from check_welsh import OUT, OLD, dictionary, unquote, words  # noqa: E402

SOFT_AFTER = set("am ar at dan dros drwy trwy heb i o gan wrth dau dwy dy pa mor rhy go".split())
# words that keep their first letter after these in good modern Welsh, or are set phrases
FIXED = set("tua mewn mai mor byth bron pan cyn gyda rhwng mwyaf lle pwy pa pob mlynedd mlwydd can".split())
NUMBERS = set("dau ddau dwy ddwy tri tair pedwar pedair pum chwe saith wyth naw deg un o ryw".split())
GEM = set("gêm gemau gôl goliau garsiwn garsiynau grantiau grant grwpiau gramau".split())  # g- loan words keep their g
NO_LLRH = {"mor", "rhy", "go"}
ASP_AFTER = set("â gyda gydag tua tri chwe".split())
SOFT = [("ll", "l"), ("rh", "r"), ("p", "b"), ("t", "d"), ("c", "g"), ("b", "f"), ("d", "dd"), ("g", ""), ("m", "f")]
ASP = [("p", "ph"), ("t", "th"), ("c", "ch")]
NAS = [("p", "mh"), ("t", "nh"), ("c", "ngh"), ("b", "m"), ("d", "n"), ("g", "ng")]
# ac is right before these in modern Welsh
AC_OK = set("mae maen mai mewn meddai mi fel felly fe yna yno ymlaen wedyn wedi nid ni na nad nis sydd medd mor fod rwy rwyf roedd roeddwn roedden roeddent roeddynt rydw rydych rydyn rydym maent mannau ger".split())
VOWEL = "aeiouwyâêîôûŵŷáéíóúàèìòùäëïöü"


def mutate(w, table):
    if w.startswith(("ts", "tsh")): return None  # loan words: tships stays
    for a, b in table:
        if w.startswith(a): return b + w[len(a):]
    return None


def unmutate_soft(w):
    """Radical forms whose soft mutation is w (dir -> tir, bobl -> pobl)."""
    out = []
    for a, b in SOFT:
        if b and w.startswith(b) and not (b == "d" and w.startswith("dd")) and not (b == "l" and w.startswith("ll")) \
                and not (b == "r" and w.startswith("rh")):
            out.append(a + w[len(b):])
    out.append("g" + w)
    return out


def main():
    rows = [l.rstrip("\n").split("\t", 1) for l in open(os.path.join(OUT, "welsh-new.tsv"), encoding="utf-8")]
    d = dictionary()
    freq = collections.Counter(w for f, s in rows for w in words(s))
    cache = {}

    def real(w):
        if w not in cache: cache[w] = freq[w] >= 2 or d.lookup(w)
        return cache[w]

    flags = collections.defaultdict(list)
    for f, s in rows:
        u = unquote(s)
        if len(OLD.findall(u)) >= 2: continue
        toks = re.findall(r"[^\W\d_]+(?:[’'][^\W\d_]+)?|\d+|[^\w\s]", u)
        for i in range(len(toks) - 1):
            a, w = toks[i], toks[i + 1]
            al = a.lower()
            if w[:1] in "PTC" and w[1:2].islower() and not w.startswith(("Ch", "Ph", "Th")) and w != "Cadw" and \
                    mutate(w.lower(), ASP) and freq[mutate(w.lower(), ASP).capitalize()] >= 2 and al in ("a", "gyda", "â", "tua") and a == al and \
                    not (i and toks[i - 1] in ("’", "'")) and (al != "a" or (i and toks[i - 1] not in ".;:")):
                flags[f"{al} {w} -> {al} {mutate(w.lower(), ASP).capitalize()}"].append((f, s))  # a Penda -> a Phenda
            if not w[0].islower() or not w.isalpha():
                if al == "ym" and w[:1].isupper() and not w.startswith("M"): flags[f"ym {w}"].append((f, s))
                if al == "yng" and w[:1].isupper() and not w.startswith("Ng"): flags[f"yng {w}"].append((f, s))
                if al in ("ac",) and w[:1].isupper() and w[0].lower() not in VOWEL and w.lower() not in AC_OK and i and toks[i - 1] not in ".;:": pass
                continue
            if i and toks[i - 1] in ("’", "'", "-"): continue
            if a != al or w in FIXED: continue  # sentence starts and Roman numerals (Edward I) are left out  # i’r, o’i are not the small words themselves
            key = None
            if al in SOFT_AFTER:
                if al in NO_LLRH and w.startswith(("ll", "rh")): continue
                m = mutate(w, SOFT)
                if al == "gan" and i and toks[i - 1] in NUMBERS: continue  # dau gan (cant)
                if w in GEM: continue
                if w.startswith("g") and not (d.lookup(m) and freq[m] >= 3): continue  # g- loan words (garsiwn, gêm)
                if m and len(w) > 2 and real(w) and real(m) and not any(real(r) for r in unmutate_soft(w) if r != w):
                    key = f"{al} {w} -> {al} {m}"
            elif al in ASP_AFTER:
                m = mutate(w, ASP)
                if m and real(w) and real(m): key = f"{al} {w} -> {al} {m}"
            elif al == "fy":
                m = mutate(w, NAS)
                if m and real(w) and real(m): key = f"fy {w} -> fy {m}"
            elif al == "ym" and not w.startswith("m"): key = f"ym {w}"
            elif al == "yng" and not w.startswith("ng"): key = f"yng {w}"
            elif al == "ac" and w[0] not in VOWEL and w not in AC_OK and not w.startswith(("h", "r")) and real(w):
                key = f"ac {w} -> a {w}"
            elif al == "tuag" and not w.startswith(("at", "allan", "adref", "i fyny", "yn")): key = f"tuag {w} -> tua {w}"
            if key: flags[key].append((f, s))
        for m in re.finditer(r"\btra[’']n\b", u):  # "tra’n darllen" -> "wrth ddarllen" (Cysill rounds, Nov 2026)
            flags["tra’n -> wrth"].append((f, s))
    out = sorted(flags.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    with open(os.path.join(OUT, "welsh-mutations.txt"), "w", encoding="utf-8") as o:
        o.write(f"{len(rows)} sentences; {len(out)} kinds of flag\n\n")
        for k, hits in out:
            f, s = hits[0]
            w = k.split(" ")[1]
            i = s.find(" " + w)
            o.write(f"{k} ×{len(hits)}  {f}: …{s[max(0, i - 60): i + len(w) + 50]}…\n")
    print(f"{len(out)} kinds of flag -> _spellcheck/welsh-mutations.txt")


if __name__ == "__main__":
    main()
