"""Rebuild two early-modern English histories of Wales in the library from the Text Creation Partnership's hand-typed XML.

    python3 tools/library/make_tcp_histories.py <A17946.xml> <A33602.xml>

writes src/library_texts/historie-cambria.json and wynne-history-wales.json.

  historie-cambria     The Historie of Cambria, now called Wales (London, 1584): Caradog of Llancarfan's chronicle, put
                       into English by Humphrey Llwyd, augmented and published by David Powel, with Sir John Price's
                       description of Wales. EEBO-TCP A17946 (github.com/textcreationpartnership/A17946).
  wynne-history-wales  William Wynne, The History of Wales (London, 1697), the same history reworked.
                       EEBO-TCP A33602 (github.com/textcreationpartnership/A33602).

The TCP files are TEI: <div> for the book's own divisions (one for each prince), <head>, <p>, <lg>/<l>, <list>/<item>.
Margin notes (<note>), page breaks (<pb>) and figures are dropped; <g> special letters become plain ones (the long s,
the black dot for an unclear stop); an illegible bit (<gap>) shows as "…". The spelling is kept as printed (u/v, i/j,
é for ee); only the long s is made a plain s. Wynne's margin years (<label>A.D. 720</label>) are kept as "[A.D. 720]".
Each prince or reign opens with a "## " heading, and the princes are put together into parts (`PARTS`, by hand) of about
7,000-12,000 words; a long reign is cut at a paragraph (`cut_index`). The dedications and Powel's To the Reader are
kept; Wynne's long preface (on the credit of Geoffrey of Monmouth's history), the indexes, the errata, the publisher's list and Wynne's Latin appendix (the Peckham records in Latin) are left out. Where an old
author says something unkind of the Welsh or of a Welsh figure, the passage is left out and "…" marks the gap (`CUTS`).
"""
import json, os, re, sys
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "..", "..", "src", "library_texts")

SKIP = {"note", "pb", "milestone", "figure", "am", "fw", "teiHeader", "figDesc"}
BLOCK = {"p", "head", "item", "lg", "l", "opener", "closer", "salute", "signed", "dateline", "trailer", "list", "floatingText",
         "div", "table", "row", "cell", "byline", "argument", "epigraph", "q", "sp", "speaker", "bibl", "postscript"}
INLINE_OK = {"hi", "g", "gap", "seg", "expan", "ex", "ref", "date", "abbr", "choice", "sic", "corr", "orig", "reg", "name",
             "persName", "placeName", "foreign", "label", "title", "unclear", "add", "del", "lb", "q", "num", "w", "c"}
G = {"char:punc": "", "char:V": "V", "char:cmbAbbrStroke": "\u0304", "char:EOLhyphen": "", "char:EOLunhyphen": "", "char:abque": "que"}


def tag(e):
    return etree.QName(e).localname if isinstance(e.tag, str) else ""


def norm(s):
    s = s.replace("ſ", "s").replace("¶", "").replace("▪", "").replace("Ʋ", "V")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"(…\s*){2,}", "… ", s)
    s = re.sub(r"\s+([,.;:?!)])", r"\1", s)
    s = re.sub(r"\(\s+", "(", s)
    return s.strip()


def inline(e, out):
    """The text of an inline element into out (a list of strings)."""
    t = tag(e)
    if t in SKIP:
        pass
    elif t == "g":
        out.append(G.get(e.get("ref"), e.text or ""))
    elif t == "gap":
        if e.get("reason") != "duplicate":
            out.append("…")
    elif t == "label":
        txt = norm("".join(x for x in e.itertext()))
        if re.search(r"\d", txt) and len(txt) < 30:
            out.append(f" [{txt}] ")
        else:
            out.append(" " + txt + " ")
    elif t == "lb":
        out.append(" ")
    else:
        if e.text:
            out.append(e.text)
        for c in e:
            inline(c, out)
            if c.tail:
                out.append(c.tail)
        return
    if e.tail is not None and False:
        pass


def text_of(e):
    out = []
    if e.text:
        out.append(e.text)
    for c in e:
        inline(c, out)
        if c.tail:
            out.append(c.tail)
    return norm("".join(out))


def has_block(e):
    return any(tag(c) in BLOCK and tag(c) != "q" for c in e.iter() if c is not e and tag(c) not in SKIP)


def blocks(e, out, first_head=[True]):
    """Walk a division into a list of ("h", text) / ("p", text) / ("v", text)."""
    for c in e:
        t = tag(c)
        if t in SKIP or t == "gap":
            continue
        if t == "div":
            out.append(("div", c))
            continue
        if t == "head":
            fig = c.find("{*}figure")
            fh = fig.find("{*}head") if fig is not None else None
            if fh is not None:   # Powel's portrait heads: the prince's name in the picture, then the line under it
                out.append(("h", text_of(fh)))
            out.append(("h", text_of(c)))
        elif t == "lg":
            ls = [text_of(l) for l in c.iter("{*}l")]
            out.append(("v", "\n".join(x for x in ls if x)))
        elif t == "l":
            out.append(("v", text_of(c)))
        elif t in ("list", "floatingText", "body", "front", "back", "table", "row", "sp"):
            blocks(c, out)
        elif t in BLOCK and has_block(c):
            # a paragraph with a list or letter inside it: the text around it, then the blocks
            cur = [c.text or ""]
            for k in c:
                if tag(k) in BLOCK and tag(k) != "q" and tag(k) not in SKIP:
                    out.append(("p", norm("".join(cur))))
                    cur = []
                    blocks_one(k, out)
                else:
                    inline(k, cur)
                cur.append(k.tail or "")
            out.append(("p", norm("".join(cur))))
        else:
            out.append(("p", text_of(c)))


def blocks_one(k, out):
    wrap = etree.Element("x")
    wrap.append(etree.fromstring(etree.tostring(k, with_tail=False)))
    blocks(wrap, out)


def units_of(divs):
    """Each top division (a prince, a reign) as (title, [paragraphs]); a heading opens with "## "."""
    res = []
    for d in divs:
        ev = []
        blocks(d, ev)
        ps, first = [], True
        stack = list(ev)
        flat = []
        def expand(evs):
            for k, v in evs:
                if k == "div":
                    sub = []
                    blocks(v, sub)
                    flat.append(("subdiv", None))
                    expand(sub)
                else:
                    flat.append((k, v))
        expand(stack)
        title = None
        new_div = True
        prev = None
        for k, v in flat:
            if k == "subdiv":
                new_div = True
                continue
            if not v:
                continue
            if k == "v" and prev == "v":   # lines of verse set one by one: one poem
                ps[-1] += "\n" + v
                continue
            prev = k
            if k == "h":
                if new_div:
                    ps.append("## " + v.rstrip("."))
                    title = title or v
                    new_div = False
                else:
                    ps.append(v)
            else:
                new_div = False
                # the printer's great first letter is followed by a capital (AFter, EDward, IN primis): made plain
                ps.append(re.sub(r"^(?!VV)([A-Z])([A-Z])(?=[a-z]|\s[a-z])", lambda m: m.group(1) + m.group(2).lower(), v))
        res.append((title or "", ps))
    return res


def wc(ps):
    return sum(len(p.split()) for p in ps)


# passages left out (old words unkind to the Welsh or to a Welsh figure): (book, first words, last words); "…" marks the
# gap. With last words None, the whole paragraph goes.
CUTS = [
    ("historie-cambria", "Some other doo thinke, that (if anie such vision", "but howsoeuer it was,"),
    ("historie-cambria", "By these toies and fables, men may learne", None),
    ("historie-cambria", "By these Petegrées it is euident, that the title which Owen Glyndoure", "which was but a verie small thing."),
    ("historie-cambria", "10 That we much lament to heare that the Welshmen", None),
    ("historie-cambria", "These things being laid before Owen by such as were", "father to king Richard."),
    ("wynne-history-wales", "Whether this Vision was signified to him", "is very dubious:"),
    ("wynne-history-wales", "This cruel and inhuman Custom of plucking", "Banishment upon them."),
    ("wynne-history-wales", "Moreover, he much lamented to hear of the excessive Cruelty", "great need to forsake and repent of."),
    ("wynne-history-wales", "and desirous to quell the Pride and Stubborness of the Welch, but most of all", "and desirous to quell the Pride and Stubborness of the Welch, but most of all"),
    ("wynne-history-wales", "to which some of the Lords replied, That they did not fear", "People."),
    ("wynne-history-wales", "and very severely handled by Owen, to terrify him", "in his rebellious Actings,"),
    ("wynne-history-wales", "the swelling mind of Glyndwr overflow its Banks, and", "the swelling mind of Glyndwr overflow its Banks, and"),
    ("wynne-history-wales", "to correct the presumptuous Attempts of the Welch,", "to correct the presumptuous Attempts of the Welch,"),
    ("wynne-history-wales", "This was done (as some said) thro' a foolish Credit", "among themselves."),
    ("wynne-history-wales", "But these rebellious Practices of Glyndwr, highly exasperated", "insomuch that"),
    ("wynne-history-wales", "And for a better grace of the matter, he feigned himself", "acted the part of a Prince, and"),
    ("wynne-history-wales", "Sir David promised very loudly, but with the reservation never to perform; for", "Sir David promised very loudly, but with the reservation never to perform; for"),
    ("wynne-history-wales", "While Sir David lay in Prison at Machynlleth", "this Englyn was made upon him."),
    ("wynne-history-wales", "Dafydd Gam dryglam dreigl", None),
]
USED = set()


def apply_cuts(book, ps):
    out = []
    for p in ps:
        for b, a, z in CUTS:
            if b == book and p.startswith(a) and z is None:
                p = "…"
                USED.add(a)
            elif b == book and a in p:
                i = p.index(a)
                j = p.index(z, i) + len(z)
                p = (p[:i].rstrip() + " … " + p[j:].lstrip()).strip()
                USED.add(a)
        if p == "…" and out and out[-1].endswith("…"):
            continue
        out.append(p)
    return out


def load(path):
    t = etree.parse(path)
    return t.getroot().find("{*}text")


def kids(e, name):
    return [c for c in e if tag(c) == name]


def cut_index(ps, frac):
    """Where to cut a list of paragraphs near frac of its words: before a paragraph (a heading if one is near)."""
    if frac <= 0:
        return 0
    if frac >= 1:
        return len(ps)
    total, run, best = wc(ps), 0, None
    target = total * frac
    for i, p in enumerate(ps):
        if i and (best is None or abs(run - target) < abs(best[1] - target)):
            best = (i, run)
        run += len(p.split())
    i = best[0]
    for j in range(max(1, i - 6), min(len(ps), i + 7)):   # a heading close by is a better place
        if ps[j].startswith("## "):
            i = j
            break
    return i


def dump(book, chs):
    fn = os.path.join(OUTDIR, book + ".json")
    for c in chs:
        c["english"] = [p for p in apply_cuts(book, c["english"]) if p.strip()]
    json.dump({"chapters": chs}, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(book, len(chs), "parts:", ", ".join(f'{c["id"]} {wc(c["english"])}' for c in chs))


def build(units, parts, book):
    """parts: (id, en, cy, [unit indexes, or (index, from, to) for a share of one])."""
    chs = []
    for pid, en, cy, idx in parts:
        ps = []
        for x in idx:
            if isinstance(x, tuple):   # (unit, from, to): a share of a long reign
                i, f0, f1 = x
                u = units[i][1]
                b = u[cut_index(u, f0):cut_index(u, f1)]
                if f0 > 0 and not b[0].startswith("## "):   # the heading the cut falls under, carried on
                    last = [h for h in u[:cut_index(u, f0)] if h.startswith("## ")][-1]
                    ps.append(last.replace(" (continued)", "") + " (continued)")
                ps += b
            else:
                ps += units[x][1]
        chs.append({"id": pid, "en": en, "cy": cy, "english": ps})
    return chs


def cambria(path):
    t = load(path)
    front, body = t.find("{*}front"), t.find("{*}body")
    fdivs = {d.get("type"): d for d in kids(front, "div")}
    pre = units_of([fdivs["dedication"], fdivs["to_the_reader"]])
    pre[1][1].insert(0, "## To the Reader")
    bdivs = [d for d in kids(body, "div") if d.get("type") == "part"]
    units = pre + units_of(bdivs)
    # the copy of the winning of Glamorgan ends, and the chronicle of Gruffudd ap Cynan goes on
    g = units[24][1]
    k = next(i for i, p in enumerate(g) if p.startswith("## Thus farre the copie"))
    g[k:k + 1] = ["## Gruffyth ap Conan (continued)", g[k][3:] + "."]
    return units


def wynne(path):
    t = load(path)
    front, body = t.find("{*}front"), t.find("{*}body")
    fdivs = [d for d in kids(front, "div") if d.get("type") in ("dedication", "preface", "text")]
    units = units_of(fdivs)
    text = kids(body, "div")[0]
    units += units_of([d for d in kids(text, "div")])
    back = t.find("{*}back")
    eng_app = [d for d in kids(back, "div") if d.get("type") == "appendix" and d.get("{http://www.w3.org/XML/1998/namespace}lang") != "lat"]
    units += units_of(eng_app)
    return units


# the parts: (id, English title, Welsh title, [unit numbers, or (unit, from, to) for a share of a long reign]);
# the units are the book's own divisions in order (python3 make_tcp_histories.py A17946.xml A33602.xml --list)
PARTS_CAMBRIA = [
    ("preface", "The dedication, To the Reader, and Sir John Price’s description of Wales", "Y cyflwyniad, At y darllenydd, a disgrifiad Syr John Prys o Gymru", [0, 1, 2]),
    ("cadwaladr-to-anarawd", "From Cadwaladr to Anarawd", "O Gadwaladr hyd Anarawd", [3, 4, 5, 6, 7, 8, 9]),
    ("idwal-foel-to-iago", "From Idwal Foel to Iago ab Idwal", "O Idwal Foel hyd Iago ab Idwal", list(range(10, 20))),
    ("gruffudd-ap-llywelyn", "From Gruffudd ap Llywelyn to Gruffudd ap Cynan", "O Ruffudd ap Llywelyn hyd Ruffudd ap Cynan", [20, 21, 22, 23]),
    ("glamorgan", "The winning of Glamorgan, and the days of Gruffudd ap Cynan", "Ennill Morgannwg, a dyddiau Gruffudd ap Cynan", [(24, 0, .5)]),
    ("gruffudd-ap-cynan", "Gruffudd ap Cynan’s last years", "Blynyddoedd olaf Gruffudd ap Cynan", [(24, .5, 1)]),
    ("owain-gwynedd", "Owain Gwynedd", "Owain Gwynedd", [25]),
    ("dafydd-ab-owain", "Dafydd ab Owain, and the first years of Llywelyn ab Iorwerth", "Dafydd ab Owain, a blynyddoedd cyntaf Llywelyn ab Iorwerth", [26, (27, 0, .33)]),
    ("llywelyn-ab-iorwerth", "Llywelyn ab Iorwerth, Llywelyn the Great", "Llywelyn ab Iorwerth, Llywelyn Fawr", [(27, .33, 1)]),
    ("dafydd-ap-llywelyn", "Dafydd ap Llywelyn, and Llywelyn ap Gruffudd", "Dafydd ap Llywelyn, a Llywelyn ap Gruffudd", [28, (29, 0, .25)]),
    ("llywelyn-ap-gruffudd", "Llywelyn ap Gruffudd and Archbishop Peckham", "Llywelyn ap Gruffudd a’r Archesgob Peckham", [(29, .25, .62)]),
    ("llywelyn-the-last", "The grievances of Wales, and the last prince", "Cwynion Cymru, a’r tywysog olaf", [(29, .62, 1)]),
    ("princes-english-blood", "The Princes of Wales of the royal blood of England", "Tywysogion Cymru o waed brenhinol Lloegr", [30, 31]),
]
PARTS_WYNNE = [
    ("description", "The dedication, and Sir John Price’s description of Wales", "Y cyflwyniad, a disgrifiad Syr John Prys o Gymru", [0, 2]),
    ("cadwaladr-to-rhodri-mawr", "From Cadwaladr to Rhodri Mawr", "O Gadwaladr hyd Rodri Mawr", [3, 4, 5, 6, 7, 8]),
    ("anarawd-to-idwal", "From Anarawd to Idwal ap Meurig", "O Anarawd hyd Idwal ap Meurig", list(range(9, 17))),
    ("aeddan-to-bleddyn", "From Aeddan ap Blegywryd to Bleddyn and Rhiwallon", "O Aeddan ap Blegywryd hyd Fleddyn a Rhiwallon", list(range(17, 22))),
    ("trahaearn-and-gruffudd-ap-cynan", "Bleddyn ap Cynfyn, Trahaearn ap Caradog and Gruffudd ap Cynan", "Bleddyn ap Cynfyn, Trahaearn ap Caradog a Gruffudd ap Cynan", [22, 23, (24, 0, .4)]),
    ("gruffudd-ap-cynan", "Gruffudd ap Cynan’s later years", "Blynyddoedd diweddarach Gruffudd ap Cynan", [(24, .4, 1)]),
    ("owain-gwynedd", "Owain Gwynedd", "Owain Gwynedd", [25]),
    ("dafydd-ab-owain", "Dafydd ab Owain, and the first years of Llywelyn ab Iorwerth", "Dafydd ab Owain, a blynyddoedd cyntaf Llywelyn ab Iorwerth", [26, (27, 0, .2)]),
    ("llywelyn-ab-iorwerth", "Llywelyn ab Iorwerth, Llywelyn the Great", "Llywelyn ab Iorwerth, Llywelyn Fawr", [(27, .2, .6)]),
    ("dafydd-ap-llywelyn", "The last years of Llywelyn the Great, and Dafydd ap Llywelyn", "Blynyddoedd olaf Llywelyn Fawr, a Dafydd ap Llywelyn", [(27, .6, 1), 28]),
    ("llywelyn-ap-gruffudd", "Llywelyn ap Gruffudd, the last prince", "Llywelyn ap Gruffudd, y tywysog olaf", [29]),
    ("princes-english-blood", "The Princes of Wales of English blood", "Tywysogion Cymru o waed Seisnig", [30]),
    ("appendix", "Appendix: the Welsh descent of King Henry VII", "Atodiad: ach Gymreig y Brenin Harri VII", [31]),
]


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[3] == "--list":
        for f in (cambria, wynne):
            us = f(sys.argv[1] if f is cambria else sys.argv[2])
            for i, (h, ps) in enumerate(us):
                print(f.__name__, i, wc(ps), h[:70], "|", (ps[0] if ps else "")[:60])
        sys.exit()
    dump("historie-cambria", build(cambria(sys.argv[1]), PARTS_CAMBRIA, "historie-cambria"))
    dump("wynne-history-wales", build(wynne(sys.argv[2]), PARTS_WYNNE, "wynne-history-wales"))
    for b, a, z in CUTS:
        assert a in USED, f"cut not found: {a}"
