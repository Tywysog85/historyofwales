"""Mend scanned (OCR) words in the Library that were garbled by stray brackets (tenth site check, 27 Nov 2026).

Two kinds, and only where the right word is certain:
1. English column: a word with a stray bracket or slash ("y)lace", "ha(l", "t(jp", "x\\nd", "L)amascus") is tried with
   the usual scan swaps (y) or i) -> p, (l or (i -> d, (j -> o, V) -> B, I) L) J) -> D, x\\ -> A, c -> e) and changed only
   when the result is a word at least 4 letters long and printed at least 5 times elsewhere in the Library's English ("place", "had", "top", "And").
2. Welsh column: a word printed twice with a scan mark between ("gwyrdd^vyrdd", "mewn\\vn", "dairgwaith^waith"):
   the second, broken copy is dropped. The old spelling is never changed.
3. Myvyrian scans (twelfth site check, 27 Nov 2026): "6" read inside a Welsh word ("6rth", "sa6l", "h6nn")
   becomes "w", the letter these two books print everywhere else (the old "ỽ" is printed as w in them); "IVI" read for "M" before small letters ("IVIaredud") becomes "M", in either column.
4. A few books' own habits (BOOK below: Cyfraith Hywel, Meddygon Myddfai, Seren Foreu, 28 Nov 2026).
Anything else is left for a proofreader; those pages keep the "uncorrected scan" note (scan_note in src/library.py).
Run: python3 tools/library/mend_garbles.py [--dry]
"""
import collections, glob, itertools, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORD = re.compile(r"\b[A-Za-z]+[\(\)\[\]\\|^{}][A-Za-z]+\b")
SWAPS = [("y)", "p"), ("i)", "p"), ("(l", "d"), ("(i", "d"), ("(j", "o"), ("(J", "e"), ("V)", "B"), ("I)", "D"), ("L)", "D"),
         ("J)", "D"), ("x\\", "A"), ("n)", "m")]
HAND = {"iosej)h": "ioseph", "conse(iuence": "consequence", "ne[)llew": "nephew"}   # checked one by one against the line (Welsh "ioseph" in the old spelling)
SKIP = {"y)ear"}   # "among the y)ear": "poor"? not certain, left for a proofreader
ECHO = re.compile(r"\b([A-Za-zŵŷâêîôû]{3,})[\^\\}]([a-zŵŷ]{2,})\b")


def vocab(files):
    v = collections.Counter()
    for f in files:
        for ch in json.load(open(f, encoding="utf-8")).get("chapters", []):
            for p in ch.get("english") or []:
                if isinstance(p, str):
                    v.update(w for w in re.findall(r"[A-Za-z]+", p))
    return v


def candidates(w):
    """Every way of applying the scan swaps to w, plus c -> e after them ("re(lceme" -> "redeeme")."""
    out = {w}
    for a, b in SWAPS:
        out |= {x.replace(a, b) for x in out}
    more = set()
    for x in out:
        idx = [i for i, ch in enumerate(x) if ch == "c"][:4]
        for r in range(1, len(idx) + 1):
            for pick in itertools.combinations(idx, r):
                more.add("".join("e" if i in pick else ch for i, ch in enumerate(x)))
    return {x for x in out | more if x.isalpha()}


def mend_english(p, v, log):
    def one(m):
        w = m.group(0)
        if w in SKIP:
            return w
        good = sorted({c for c in candidates(w) if len(c) >= 4 and (v[c] >= 5 or (c[:1].isupper() and v[c.lower()] >= 5))}, key=lambda c: -v[c])
        if len(good) == 1 or (good and v[good[0]] >= 10 * max(1, v[good[1]])):
            log.append(f"{w} -> {good[0]}")
            return good[0]
        return w
    return WORD.sub(one, p)


# 5. Read one by one in their lines (28 Nov 2026): the bracket slips in Campeu Charlymaen and Purdan Padric whose word is
#    certain (English translation and Welsh text; the Welsh keeps its old spelling). Uncertain ones are left.
FIX = {
 "campeu-charlymaen.json": {
  "re(lceme(l": "redeemed", "y)atriai'ch": "patriarch", "the)ike": "the like", "no i)Lace": "no place", "their i)prayer": "their prayer",
  "n(jr one": "nor one", "with h)ve": "with love", "thanks(l God": "thanked God", "piloTÌma<re": "pilgrimage", "at h\\st": "at last",
  "temptatit>n": "temptation", "P)Ourgcs": "Bourges", "])rcccy)ts": "precepts", "V)battle": "battle", "O (nod": "O God",
  "ha(l sent": "had sent", "i)orcoivo(l": "perceived", "his:iruis,;ui(l": "his arms, and", "A\\ith": "with", "y)risen": "prison",
  "oI>taiticd": "obtained", "iuvokc(l": "invoked", "h\\ow\\": "blow.", "ho(l recovered": "had recovered", "li:iii(l": "hand",
  "líolau<l": "Roland", ";ui(l": " and", ":ui(l": " and", "agrcciugal)out": "agreeing about", "covcu:tutc(l": "covenanted",
  "o])))rcssc(l": "oppressed", "thcrcu)ion": "thereupon", "a(X'ount": "account", "aer\\iludc": "servitude", "v>has ])art": "what part",
  "an<l dykes": "and dykes", "y)Cople": "people", "l<ing": "king", "l>rcastplate": "breastplate", "beckone(i": "beckoned",
  "s[)un-e(l": "spurred", "'rnry)in": "Turpin", "y)saltcr": "psalter", "y)promise": "promise", "]K)wcrful": "powerful",
  "thercupi)n": "thereupon", "h\\mner": "hanner", "a\\leugeint": "a deugeint", "i\\Iegis": "Megis"},
 "seren-foreu.json": {"E^hagymadrodd": "Rhagymadrodd", "Ysj)ryd": "Ysbryd", "J^drych": "Edrych", "j)wll": "pwll", "P^wl": "Pawl"},
 "purdan-padric.json": {
  "I)ope": "Pope", "tl>c while": "the while", "i\\Ieekness": "Meekness", "L)se": "lose", "kin(lied": "kindled", "i[uires": "quires",
  "theglori(jus": "the glorious", "t<i him": "to him", "t(nny)lc": "temple", "walk(l": "walked", "X\\nd": "And", "rcnìend)cr": "remember",
  "y)ui\"pie": "purple", "th(w called": "they called", "wor<is": "words", "A\\ hen i\\hiry": "When Mary", "trcnd)led": "trembled",
  "i\\nd all": "And all", "cxtinguislic(l": "extinguished", "An(i there": "And there", "y)ruphet S])ake": "prophet spake",
  "s;ri(l unto": "said unto", "t(dd": "told", "e\\alted": "exalted", "sr)ake": "snake", "t(i raraJi.so": "to Paradise",
  "pru]forty": "property", "disciy)ica": "disciples", "s\\ir as": "far as", "'riicrouy)on": "Thereupon", "n(it afraid": "not afraid",
  "look(l": "looked", "bk)tted": "blotted", "l\\iul": "Paul", "V)ofore": "before", "king(loins": "kingdoms", "api)cariiii;'": "appearing",
  "splcu(h)ur": "splendour", "si\\th": "sixth", "])assiug": "passing", "rouudal)out": "round about", "rcuowncd ])C()i)lc": "renowned people",
  "p(x)r": "poor", "gcucra(iou": "generation", "n:itiün,:ui(l": "nation, and", "kii)gs": "kings", "kin<jdoins": "kingdoms",
  "s\\d)dued": "subdued", "a[)])carancc": "appearance", "splcn(bd ])rcscncc": "splendid presence", "chatterin<i": "chattering",
  "E>ei ohonunt": "Rei ohonunt", "ma\\A'r": "mawr", "anffydk)nder": "anffydlonder", "dyw\\awt": "dywawt", "dy(L": "dyd",
  "j)erued": "perued", "j\\lawr": "Mawr", "hcr\\Ayd": "herwyd", "h(jll": "holl"},
}


def mend_hand(p, log):
    for a, b in list(HAND.items()) + list(FIX.get(CUR[0], {}).items()):
        if a in p:
            log.append(f"{a} -> {b}")
            p = p.replace(a, b)
    return p


SIX = re.compile(r"(?<![\w])[^\W\d_]*6(?:[^\W\d_]|6)*(?![\w])")
ORD = re.compile(r"^6(ed|eg|fed|ain|th|st|nd|rd|s)$", re.I)
IVI = re.compile(r"\bIVI(?=[a-zŵŷâêîôû])")


def mend_m(p, log):
    def one(m):
        log.append("IVI -> M")
        return "M"
    return IVI.sub(one, p)


SIX_FILES = {"myvyrian-archaiology.json", "red-book-histories.json", "cyfraith-hywel.json", "anwyl-prolegomena.json", "iolo-manuscripts.json", "iolo-poems-1794.json", "british-kymry.json"}   # the books whose scans read w as 6
CUR = [""]


def mend_six(p, log):
    if CUR[0] not in SIX_FILES:
        return p
    def one(m):
        w = m.group(0)
        if ORD.match(w) or not re.search(r"[a-zŵŷ]", w.replace("6", "")):
            return w
        log.append(f"{w} -> {w.replace('6', 'w')}")
        return w.replace("6", "w")
    return SIX.sub(one, p)


# 4. One book's own scan habit, checked against its lines (28 Nov 2026): Cyfraith Hywel prints the old "ỽ" as "(" inside
#    a word ("keina(c", "kyureitha(l", "g(erth"), which the edition's other copies print as w; Meddygon Myddfai repeats
#    a letter after an apostrophe ("phwya'n^n", "a'r^r"), reads "yw" as "y\v" and "mêl" as "m^l"; Seren Foreu reads
#    "Duw" as "L)uw" / "I)uw". A "(" before an "e" at a word's end ("keinna(e", c or e?) is left for a proofreader.
BOOK = {
    "cyfraith-hywel.json": [(re.compile(r"(?<=[a-zŵŷ])\((?=[a-df-zŵŷ]|e\w)"), "w")],
    "meddygon-myddfai.json": [(re.compile(r"'n\^n\b"), "'n"), (re.compile(r"'r\^r\b"), "'r"), (re.compile(r"\bm\^l\b"), "mêl"),
                              (re.compile(r"\bgw\^(?=[ey])"), "gw"), (re.compile(r"\bgwayw\\vay\\v"), "gwayw"), (re.compile(r"\by\\v\b"), "yw")],
    "seren-foreu.json": [(re.compile(r"\b[LIl]\)uw\b"), "Duw")],
}


def mend_book(p, log):
    for rx, to in BOOK.get(CUR[0], []):
        def one(m):
            log.append(f"{m.group(0)} -> {to}")
            return to
        p = rx.sub(one, p)
    return p


def mend_welsh(p, log):
    p = mend_book(mend_six(mend_m(p, log), log), log)
    def one(m):
        a, b = m.group(1), m.group(2)
        if a.lower().endswith(b.replace("v", "w")) or a.lower().endswith(b):
            log.append(f"{m.group(0)} -> {a}")
            return a
        return m.group(0)
    return ECHO.sub(one, p)


def main(dry):
    files = sorted(glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")))
    v = vocab(files)
    total = 0
    for f in files:
        raw = open(f, encoding="utf-8").read()
        b = json.loads(raw)
        CUR[0] = os.path.basename(f)
        log = []
        for ch in b.get("chapters", []):
            for key, fn in (("english", lambda p: mend_english(mend_m(mend_hand(p, log), log), v, log)), ("welsh", lambda p: mend_welsh(mend_hand(p, log), log))):
                if ch.get(key):
                    ch[key] = [fn(p) if isinstance(p, str) else p for p in ch[key]]
        if log:
            total += len(log)
            print(os.path.basename(f), len(log), "; ".join(log[:12]))
            if not dry:
                with open(f, "w", encoding="utf-8") as fh:
                    json.dump(b, fh, ensure_ascii=False, indent=1 if raw.startswith("{\n ") else 0 if raw.startswith("{\n") else None)   # as the file was
                    if raw.endswith("\n"):
                        fh.write("\n")
    print("mended", total)


if __name__ == "__main__":
    main("--dry" in sys.argv)
