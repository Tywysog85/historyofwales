"""The "What the name means" box (Ifan, 16 November 2026): on every page whose name can be put into English.

A box has two parts: the meaning in words ("Llancarfan: the church on the Carfan stream") and, under it, the name broken
into its words, each with its meaning ("Llan: church" + "Carfan: the stream Carfan"). The two must always agree.

Where the words come from, best first:
  1. PARTS below: the breakdown written out by hand, checked against Owen and Morgan, Dictionary of the Place-Names of
     Wales (2007), and the other standard works. Use it whenever the decoder would split the name the wrong way.
  2. The decoder (decode(), the same steps as src/placenames.js, words from src/placenames.py), but only when it explains
     EVERY letter of the name. A name with any part the decoder does not know gets no word boxes at all: the box then shows
     the meaning in words alone. "Not in the glossary yet" is never shown on a page.
  PARTS[name] = None hides the word boxes for that name (when the decoder's split would not match the meaning).

Pages: towns and villages (src/townpages.py) use the meaning from src/ref_towns.py / src/villages.py; historic places,
kingdoms and people use src/namemeaning_more.py (PLACES, REALMS, PEOPLE), each written by hand with its source.
"""
import html
import re
import unicodedata

import placenames as PNW


def _low(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def _norm(s):
    return re.sub(r"[^a-z]", "", _low(s))


# ---------- the decoder, in Python (keep in step with src/placenames.js) ----------
_DIG = {"ch", "dd", "ff", "ll", "ng", "ph", "rh", "th"}
_RULES = [("s", [("p", "b"), ("t", "d"), ("c", "g"), ("b", "f"), ("d", "dd"), ("g", ""), ("m", "f"), ("ll", "l"), ("rh", "r")]),
          ("n", [("p", "mh"), ("t", "nh"), ("c", "ngh"), ("b", "m"), ("d", "n"), ("g", "ng")]),
          ("a", [("p", "ph"), ("t", "th"), ("c", "ch")])]
_COST = {"s": 3, "n": 5, "a": 5}
BASE, MUT, ENG, WHOLE = {}, {}, {}, {}


def _load():
    rows = [(w, en, cy, "w") for w, en, cy in PNW.WORDS] + [(w, en, cy, "r") for w, en, cy in PNW.RIVERS]
    rows += [(w, en, cy, "s") for w, en, cy in PNW.SAINTS if en] + [(w, en, cy, "e") for w, en, cy in PNW.ENGLISH]
    rows += [(w, en, cy, "n") for w, en, cy in PNW.OLDNAMES]
    for w, en, cy, k in rows:
        sp = w.split("|")
        ent = dict(w=sp[0], en=en, cy=cy, k=k)
        into = ENG if k == "e" else WHOLE if k == "n" else BASE
        for x in sp:
            into.setdefault(_norm(x), ent)
    for k, ent in list(BASE.items()):
        for typ, pairs in _RULES:
            for a, b in pairs:
                if not k.startswith(a) or (len(a) == 1 and k[:2] in _DIG):
                    continue
                f = b + k[len(a):]
                if len(f) < 3 or f in BASE or (f in MUT and _COST[MUT[f]["type"]] <= _COST[typ]):
                    continue
                MUT[f] = dict(e=ent, type=typ, a=a, b=b)


_load()
_MAXL = max(len(k) for k in list(BASE) + list(MUT))


def _cut(s):
    n = len(s)
    best, back = [0] + [float("inf")] * n, [None] * (n + 1)
    for i in range(n):
        if best[i] == float("inf"):
            continue
        for j in range(i + 1, min(n, i + _MAXL) + 1):
            sub = s[i:j]
            hit = {"e": BASE[sub]} if sub in BASE else MUT.get(sub) or ({"e": ENG[sub], "eng": 1} if j == n and len(sub) > 3 and sub in ENG else None)
            if not hit:
                continue
            c = best[i] + 10 + (_COST[hit["type"]] if hit.get("type") else 0) + ((8 if len(sub) == 1 else 4) if len(sub) <= 2 else 0) + (6 if hit.get("eng") else 0)
            if c < best[j]:
                best[j], back[j] = c, (i, hit)
        for j in range(i + 1, n + 1):
            u = best[i] + 25 + 6 * (j - i)
            if u < best[j]:
                best[j], back[j] = u, (i, None)
    out, j = [], n
    while j > 0:
        i, hit = back[j]
        out.insert(0, (i, j, hit))
        j = i
    return out


def decode(raw):
    """name -> list of words, each a list of parts {t, e, type, a, b} (e is None for letters no word explains)."""
    words = []
    for w in re.split(r"[\s\-‐-―/,.;:]+", raw or ""):
        mp = [k for k, ch in enumerate(w) if _norm(ch)]
        s = "".join(_norm(w[k]) for k in mp)
        if not s:
            continue
        piece = lambda a, b: w[mp[a]:mp[b - 1] + 1]  # noqa: E731
        if s in BASE:
            words.append([dict(t=w, e=BASE[s])])
        elif s in WHOLE:
            words.append([dict(t=w, e=WHOLE[s])])
        elif s in ENG:
            words.append([dict(t=w, e=ENG[s])])
        else:
            words.append([dict(t=piece(i, j), e=(h or {}).get("e"), type=(h or {}).get("type"), a=(h or {}).get("a"), b=(h or {}).get("b")) for i, j, h in _cut(s)])
    return words


def _cap(s):
    return s[:1].upper() + s[1:]


def _show(ent):
    return _cap(ent["w"]) if ent["k"] in "rs" else ent["w"]


_MUTN = {"s": ("soft mutation", "treiglad meddal"), "n": ("nasal mutation", "treiglad trwynol"), "a": ("aspirate mutation", "treiglad llaes")}


def label(p):
    """one decoded part -> (text, English meaning, Welsh meaning, note EN, note CY, kind) with kind w / e (English) / n (old name)."""
    ent = p["e"]
    if ent["k"] == "r":
        en = "the river " + _cap(ent["w"]) + (", " + ent["en"] if ent["en"] else "")
        cy = "afon " + _cap(ent["w"]) + (", " + ent["cy"] if ent["cy"] else "")
    else:
        en, cy = ent["en"], ent["cy"]
    ne = nc = ""
    if p.get("type"):
        m = _MUTN[p["type"]]
        ne = f"from {_show(ent)} ({m[0]}: {p['a']} → {p['b'] or '–'})"
        nc = f"o {_show(ent)} ({m[1]}: {p['a']} → {p['b'] or '–'})"
    elif ent["k"] not in "en" and _norm(p["t"]) != _norm(ent["w"]):
        ne, nc = f"a spelling of {_show(ent)}", f"ffurf ar {_show(ent)}"
    kind = "e" if ent["k"] == "e" else "n" if ent["k"] == "n" else "w"
    return (p["t"], en, cy, ne, nc, kind)


# ---------- the breakdowns written by hand ----------
# PARTS[name] = [word, word ...], each word a list of parts (text, English, Welsh) or (text, English, Welsh, note EN, note CY).
# Used before the decoder, for every page that shows this name. None = show the meaning in words only.
def W(*parts):
    """one word: W(("Llan", "church", "eglwys"), ("carfan", "the Carfan stream", "nant Carfan")) ..."""
    return [tuple(p) for p in parts]


_LLAN = ("Llan", "church, holy enclosure", "eglwys, tir sanctaidd caeedig")
_TRE = ("Tre", "town, homestead", "tref")
_FORT = ("Caer", "fort", "caer")

PARTS = {
 # towns and villages: where the decoder's split would not match the meaning (Owen and Morgan, Dictionary of the Place-Names of Wales)
 "Llancarfan": [W(_LLAN, ("carfan", "the Carfan stream", "nant Carfan"))],
 "Llanystumdwy": [W(_LLAN, ("ystum", "bend in a river", "tro mewn afon"), ("dwy", "the river Dwy (Dwyfor)", "afon Dwy (Dwyfor)"))],
 "Bodelwyddan": [W(("Bod", "dwelling", "trigfan"), ("elwyddan", "Elwyddan, a person’s name", "Elwyddan, enw person"))],
 "Abergwaun": [W(("Aber", "river mouth", "ceg afon"), ("gwaun", "the river Gwaun", "afon Gwaun"))],
 "Tregynon": [W(_TRE, ("gynon", "Cynon, a man’s name", "Cynon, enw dyn", "from Cynon (soft mutation: c → g)", "o Cynon (treiglad meddal: c → g)"))],
 "Margam": None, "Morriston": None, "Tredegar": None, "Narberth": None, "Pumsaint": [W(("Pum", "five", "pump"), ("saint", "saints (plural of sant)", "lluosog sant"))],
 "Treforys": [W(("Tre", "town", "tref"), ("forys", "Morris (Sir John Morris, who founded it)", "Morris (Syr John Morris, a’i sefydlodd)", "from Morys (soft mutation: m → f)", "o Morys (treiglad meddal: m → f)"))],
 "Aberpennar": [W(("Aber", "river mouth", "ceg afon"), ("pennar", "the river Pennar", "afon Pennar"))],
 "Aberfan": [W(("Aber", "river mouth", "ceg afon"), ("fan", "the Fan brook", "nant Fan"))],
 "Penarth": [W(("Pen", "head, headland", "pen, pentir"), ("arth", "bear (or garth, a hill: the meaning is argued over)", "arth (neu garth, bryn: mae dadl am yr ystyr)"))],
 "Blaenavon": [W(("Blaen", "head of a valley, source of a stream", "pen cwm, tarddle"), ("avon", "afon, river (the English spelling)", "afon (y sillafiad Saesneg)"))],
 "Llansteffan": [W(_LLAN, ("steffan", "Ystyffan, an early saint", "Ystyffan, sant cynnar"))],
 "Pontypridd": [W(("Pont", "bridge", "pont"), ("y", "the house (y tŷ, worn down to y)", "y tŷ (wedi treulio’n y)"), ("pridd", "earth", "pridd"))],
 "Caeriw": [W(("Cae", "fort (caer, its r lost before the next word)", "caer (collwyd yr r)"), ("riw", "probably rhiw, a slope", "rhiw, llethr, yn ôl pob tebyg"))],
 "Hendy-gwyn": [W(("Hen", "old", "hen"), ("dy", "house", "tŷ", "from tŷ (soft mutation: t → d)", "o tŷ (treiglad meddal: t → d)")), W(("gwyn", "white", "gwyn"))],
 "Dinbych": [W(("Din", "fort", "caer"), ("bych", "little (bach)", "bach"))],
 "Dinbych-y-pysgod": [W(("Din", "fort", "caer"), ("bych", "little (bach)", "bach")), W(("y", "the", "y fannod")), W(("pysgod", "fish", "pysgod"))],
 "Corwen": [W(("Cor", "choir, church (côr)", "côr"), ("wen", "white, holy", "gwyn, sanctaidd", "from gwen (soft mutation: g → –)", "o gwen (treiglad meddal: g → –)"))],
 "Trefaldwyn": [W(("Tref", "town", "tref"), ("aldwyn", "Baldwin (Baldwin de Bollers, who built the first castle)", "Baldwin (Baldwin de Bollers, a gododd y castell cyntaf)", "from Baldwyn (soft mutation: b → f)", "o Baldwyn (treiglad meddal: b → f)"))],
 "Llanrhaeadr-ym-Mochnant": [W(_LLAN, ("rhaeadr", "waterfall", "rhaeadr")), W(("ym", "in", "yn")), W(("Mochnant", "Mochnant, an old commote named after a stream", "Mochnant, hen gwmwd a enwyd ar ôl nant"))],
 "Nanhyfer": [W(("Nan", "stream, valley (nant)", "nant"), ("hyfer", "the river Nyfer", "afon Nyfer"))],
 "Maenorbŷr": [W(("Maenor", "manor", "maenor"), ("bŷr", "Pŷr, a man’s name", "Pŷr, enw dyn", "from Pŷr (soft mutation: p → b)", "o Pŷr (treiglad meddal: p → b)"))],
 "Gorseinon": [W(("Gors", "marsh (cors)", "cors", "from cors (soft mutation: c → g)", "o cors (treiglad meddal: c → g)"), ("einon", "Einon, a man’s name", "Einon, enw dyn"))],
 "Porth Einon": [W(("Porth", "harbour", "porthladd")), W(("Einon", "Einion, a man’s name", "Einion, enw dyn"))],
 "Port Talbot": [W(("Port", "port", "porthladd", "", "", "e")), W(("Talbot", "the Talbot family of Margam", "teulu Talbot, Margam"))],
 "Pontrhydyfen": [W(("Pont", "bridge", "pont"), ("rhyd", "ford", "rhyd"), ("y", "the", "y fannod"), ("fen", "waggon (men)", "men, wagen", "from men (soft mutation: m → f)", "o men (treiglad meddal: m → f)"))],
 "Porthcawl": [W(("Porth", "harbour", "porthladd"), ("cawl", "sea kale", "bresych y môr"))],
 "Trefflemin": [W(("Tref", "town", "tref"), ("flemin", "Fleming, a man from Flanders", "Ffleminiad, gŵr o Fflandrys"))],
 "Tongwynlais": [W(("Ton", "grassland, lea", "ton, tir glas"), ("gwynlais", "the Gwynlais stream", "nant Gwynlais"))],
 "Treherbert": [W(_TRE, ("herbert", "Herbert, the family name of the Marquess of Bute", "Herbert, cyfenw teulu Ardalydd Bute"))],
 "Treharris": [W(_TRE, ("harris", "F. W. Harris of the colliery company", "F. W. Harris o’r cwmni glo"))],
 "Dowlais": [W(("Dow", "black (du)", "du"), ("lais", "stream (glais)", "nant (glais)", "from glais (soft mutation: g → –)", "o glais (treiglad meddal: g → –)"))],
 "Crymlyn": [W(("Crym", "curved (crwm)", "crwm"), ("lyn", "valley or lake (glyn or llyn)", "glyn neu llyn"))],
 "Pont-y-pŵl": [W(("Pont", "bridge", "pont")), W(("y", "the", "y fannod")), W(("pŵl", "pool", "pwll"))],
 "Pontypool": [W(("Pont", "bridge", "pont"), ("y", "the", "y fannod"), ("pool", "pool", "pwll", "", "", "e"))],
 "Caerllion": [W(_FORT, ("llion", "of the legions (from the Latin legionum)", "y llengoedd (o’r Lladin legionum)"))],
 "Brynbuga": [W(("Bryn", "hill", "bryn"), ("buga", "Buga, a man’s name", "Buga, enw dyn"))],
 "Rhaglan": [W(("Rhag", "before, in front of", "o flaen"), ("lan", "bank, rampart (glan)", "glan, clawdd", "from glan (soft mutation: g → –)", "o glan (treiglad meddal: g → –)"))],
 "Raglan": [W(("Rag", "before, in front of (rhag)", "rhag"), ("lan", "bank, rampart (glan)", "glan, clawdd", "from glan (soft mutation: g → –)", "o glan (treiglad meddal: g → –)"))],
 "Tyndyrn": [W(("Tyn", "fort (din)", "din, caer"), ("dyrn", "king (teyrn)", "teyrn", "from teyrn (soft mutation: t → d)", "o teyrn (treiglad meddal: t → d)"))],
 "Llanfihangel Crucornau": [W(_LLAN, ("fihangel", "Saint Michael", "Mihangel Sant", "from Mihangel (soft mutation: m → f)", "o Mihangel (treiglad meddal: m → f)")), W(("Crucornau", "the horned mound (crug + cornau, horns)", "y crug corniog (crug + cornau)"))],
 "Llanofer": [W(_LLAN, ("ofer", "Gofor, an early saint", "Gofor, sant cynnar", "from Gofor (soft mutation: g → –)", "o Gofor (treiglad meddal: g → –)"))],
 "Tryleg": [W(("Try", "three (tri)", "tri"), ("leg", "stones (llech)", "llech", "from llech", "o llech"))],
 "Trellech": [W(("Tre", "three (tri)", "tri"), ("llech", "stone, slab", "llech"))],
 "Llanddewi Nant Hodni": [W(_LLAN, ("ddewi", "Saint David", "Dewi Sant", "from Dewi (soft mutation: d → dd)", "o Dewi (treiglad meddal: d → dd)")), W(("Nant", "stream, small valley", "nant")), W(("Hodni", "the Hodni stream", "nant Hodni"))],
 "Llanthony": [W(_LLAN, ("thony", "the Hodni stream, in English mouths", "nant Hodni, ar dafod Saesneg"))],
 "Llanfaches": [W(_LLAN, ("faches", "Saint Maches", "Maches Sant", "from Maches (soft mutation: m → f)", "o Maches (treiglad meddal: m → f)"))],
 "Llanymynech": [W(_LLAN, ("y", "the", "y fannod"), ("mynech", "monks (mynaich)", "mynaich"))],
 "Llanwddyn": [W(_LLAN, ("wddyn", "Wddyn, an early saint", "Wddyn, sant cynnar"))],
 "Meifod": [W(("Mei", "middle (mai), probably", "canol (mai), yn ôl pob tebyg"), ("fod", "dwelling", "trigfan", "from bod (soft mutation: b → f)", "o bod (treiglad meddal: b → f)"))],
 "Llanfihangel-yng-Ngwynfa": [W(_LLAN, ("fihangel", "Saint Michael", "Mihangel Sant", "from Mihangel (soft mutation: m → f)", "o Mihangel (treiglad meddal: m → f)")), W(("yng", "in", "yn")), W(("Ngwynfa", "Gwynfa, the blessed land", "Gwynfa, y tir bendigaid", "from Gwynfa (nasal mutation: g → ng)", "o Gwynfa (treiglad trwynol: g → ng)"))],
 "Cegidfa": [W(("Cegid", "hemlock", "cegid"), ("fa", "place (ma)", "man (ma)", "from ma (soft mutation: m → f)", "o ma (treiglad meddal: m → f)"))],
 "Y Gelli Gandryll": [W(("Y", "the", "y fannod")), W(("Gelli", "grove", "llwyn", "from celli (soft mutation: c → g)", "o celli (treiglad meddal: c → g)")), W(("Gandryll", "of a hundred plots (cantryll)", "cantryll, can darn"))],
 "Crucywel": [W(("Cruc", "mound (crug)", "crug"), ("ywel", "Hywel", "Hywel"))],
 "Ysbyty Ifan": [W(("Ysbyty", "hospice (of the Knights of St John)", "ysbyty (Marchogion Sant Ioan)")), W(("Ifan", "John (Saint John)", "Ioan Sant"))],
 "Llangernyw": [W(_LLAN, ("gernyw", "the Cornishman (Cernyw, Cornwall)", "y Cernywiad (Cernyw)", "from Cernyw (soft mutation: c → g)", "o Cernyw (treiglad meddal: c → g)"))],
 "Penrhyndeudraeth": [W(("Penrhyn", "headland", "pentir"), ("deu", "two (dau)", "dau"), ("draeth", "beaches", "traethau", "from traeth (soft mutation: t → d)", "o traeth (treiglad meddal: t → d)"))],
 "Clynnog Fawr": [W(("Clynnog", "place of holly trees (celynnog)", "lle celyn (celynnog)")), W(("Fawr", "great", "mawr", "from mawr (soft mutation: m → f)", "o mawr (treiglad meddal: m → f)"))],
 "Porthaethwy": [W(("Porth", "ferry, landing place", "porth, glanfa"), ("aethwy", "the Daethwy, an old people of Môn", "y Daethwy, hen lwyth ym Môn"))],
 "Menai Bridge": [W(("Menai", "the Menai Strait", "Afon Menai")), W(("Bridge", "bridge", "pont", "", "", "e"))],
 "Cricieth": [W(("Cric", "mound (crug)", "crug"), ("ieth", "captives (caith), probably", "caethion (caith), yn ôl pob tebyg"))],
 "Abermaw": [W(("Aber", "river mouth", "ceg afon"), ("maw", "the Mawddach", "afon Mawddach"))],
 "Y Rhyl": [W(("Y", "the", "y fannod")), W(("Rhyl", "hill (yr hyl: the English word hill with the Welsh yr)", "bryn (yr hyl: y gair Saesneg hill gyda’r fannod)"))],
 "Prestatyn": [W(("Presta", "priests’ (Old English prēosta)", "offeiriaid (Hen Saesneg prēosta)"), ("tyn", "farm (Old English tūn)", "fferm (Hen Saesneg tūn)"))],
 "Y Fflint": [W(("Y", "the", "y fannod")), W(("Fflint", "flint, hard rock", "fflint, craig galed"))],
 "Cei Connah": [W(("Cei", "quay", "cei")), W(("Connah", "a man called Connah", "dyn o’r enw Connah"))],
 "Connah’s Quay": [W(("Connah’s", "a man called Connah", "dyn o’r enw Connah")), W(("Quay", "quay", "cei", "", "", "e"))],
 "Rhiwabon": [W(("Rhiw", "slope, hill", "rhiw, bryn"), ("abon", "Mabon", "Mabon"))],
 "Talyllychau": [W(("Tal", "end, head", "tal, pen"), ("y", "the", "y fannod"), ("llychau", "lakes (llwch)", "llynnoedd (llwch)"))],
 "Llanarthne": [W(_LLAN, ("arthne", "Arthneu, an early saint", "Arthneu, sant cynnar"))],
 "Llanddowror": [W(_LLAN, ("ddowror", "the watermen (dyfrwyr)", "y dyfrwyr"))],
 "Holywell": [W(("Holy", "holy", "sanctaidd", "", "", "e"), ("well", "well, spring", "ffynnon", "", "", "e"))],
 "Cwmbrân": [W(("Cwm", "valley", "cwm"), ("brân", "crow, or the river Brân", "brân, neu afon Brân"))],
 "Cwmbran": [W(("Cwm", "valley", "cwm"), ("bran", "crow, or the river Brân", "brân, neu afon Brân"))],
 "Caer-went": [W(_FORT), W(("went", "Venta, the Roman town whose name became Gwent", "Venta, y dref Rufeinig a roes ei henw i Went"))],
 "Caerwent": [W(_FORT, ("went", "Venta, the Roman town whose name became Gwent", "Venta, y dref Rufeinig a roes ei henw i Went"))],
 "Llansawel": [W(_LLAN, ("sawel", "Saint Sawyl", "Sawyl Sant"))],
 # Newport in Pembrokeshire is Trefdraeth in Welsh; the decoder's "Newport" entry (Casnewydd) is the city on the Usk
 "Newport (Pembrokeshire)": [W(("Newport", "English, ‘new market town’; in Welsh this Newport is Trefdraeth, ‘town on the beach’", "Saesneg, ‘tref farchnad newydd’; Trefdraeth yw’r Newport hwn yn Gymraeg", "", "", "n"))],
}


def parts(name):
    """The word boxes for a name: hand-written if there are any, else the decoder's when it explains every letter, else []."""
    if name in PARTS:
        return PARTS[name] or []
    out = []
    for word in decode(name):
        if any(p["e"] is None for p in word):
            return []
        out.append([label(p) for p in word])
    return out


def known(name):
    """True when the name gets word boxes (used by the audit in tools/check_names.py)."""
    return bool(parts(name))


# ---------- the box itself ----------
def _e(s):
    return html.escape(s, quote=True)


def words_html(name, bi, plist=None):
    plist = parts(name) if plist is None else plist
    if not plist:
        return ""
    rows = []
    for word in plist:
        lis = []
        for p in word:
            t, en, cy = p[:3]
            ne, nc = (p[3], p[4]) if len(p) > 4 else ("", "")
            kind = p[5] if len(p) > 5 else "w"
            eng = kind in ("e", "n")
            mean = (f'<em>{bi("English:", "Saesneg:")}</em> ' if kind == "e" else "") + bi(en, cy)
            note = f"<small>{bi(ne, nc)}</small>" if ne or nc else ""
            lis.append(f'<li class="{"en" if eng else ""}"><b lang="cy">{_e(t)}</b><span>{mean}</span>{note}</li>')
        rows.append(f'<ul class="tw-parts">{"".join(lis)}</ul>')
    return f'<div class="tn-parts"><p class="tn-n" lang="cy">{_e(name)}</p><div class="tw-words-out">{"".join(rows)}</div></div>'


def box(name, mean_en, mean_cy, bi, names=None, link=True, plist=None):
    """The whole box: the meaning in words, then the word boxes for each of `names` (default: just `name`), or `plist`
    (word boxes written out for this page alone, as for people)."""
    words = (words_html(name, bi, plist) if plist is not None else
             "".join(words_html(n, bi) for n in (names if names is not None else [name])))
    more = (f'<p class="tn-more"><a href="towns.html#tw-in">{bi("Decode any other Welsh place name", "Datgodio unrhyw enw lle arall")} →</a></p>'
            if link else "")
    return (f'<div class="tn-name"><p class="eyebrow">{bi("What the name means", "Ystyr yr enw")}</p>'
            f'<p class="tn-mean"><b lang="cy">{_e(name)}</b>: {bi(mean_en, mean_cy)}</p>{words}{more}</div>')


# ---------- the boxes for places, kingdoms and people (build.py) ----------
def place_box(pid, bi):
    import namemeaning_more as M
    x = M.PLACES.get(pid)
    if not x:
        return ""
    return box(x[0], x[1], x[2], bi, names=[] if x[0] in M.NO_WORDS else None)


def realm_box(rid, bi):
    import namemeaning_more as M
    x = M.REALMS.get(rid)
    return box(x[0], x[1], x[2], bi, names=x[3], link=False) if x else ""


def person_box(slug, bi):
    import namemeaning_more as M
    x = M.PEOPLE.get(slug)
    return box(x[0], x[1], x[2], bi, link=False, plist=x[3]) if x else ""
