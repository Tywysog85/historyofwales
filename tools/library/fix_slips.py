"""Put right scanning slips left in the English of the library books, by hand, after reading them against the printed
page (Peter Roberts 1811 checked against the archive.org page images of chronicleofkings00geof).

Run after any make_*.py rebuild:  python3 tools/library/fix_slips.py
Only true scanning slips are mended; the translators' own wording, spelling and headings are kept as printed
(Roberts's "Book the First", "chace", "untill", "prophecied" stay). In Roberts the double quotes are his own: they mark
words supplied from another copy (his notes say "omitted in B. T. and supplied from B. G."), so they stay. A lone ' or ''
after a word is a footnote number read as a quote mark, and goes.
Each entry is (scan text, printed text), applied in order to the "english" paragraphs; an entry that no longer matches
is skipped, so the script can run any number of times."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TYSILIO = [
    # w read as Av, AV, AT, AY or vA
    ("Avas", "was"), ("Avith", "with"), ("Avhich", "which"), ("Avho", "who"), ("ATOuld", "would"), ("ATas", "was"),
    ("ATere", "were"), ("AYales", "Wales"), ("AYhich", "which"), ("GvAalchmai", "Gwalchmai"), ("MaesmaAvr", "Maesmawr"),
    ("MeiriadaAVg", "Meiriadawg"), ("NydaAvs", "Nydaws"), ("doAver,'", "dower,"), ("sAvay", "sway"), ("\\A'as", "was"),
    ("\\ras", "was"), ("\\Ta>", "was"), ("M'hich", "which"), ("M'ere", "were"), ("v ere", "were"), ("at ere", "were"),
    ("Avarw}';", "Avarwy;"), ("w'eak", "weak"), ("w hole", "whole"),
    # h, th and the like
    ("who alter long", "who after long"), ("died, alter a reign", "died, after a reign"), ("Cadwallon alter the", "Cadwallon after the"),
    ("tlie", "the"), ("tbe", "the"), (" bis ", " his "), (" arid ", " and "), ("i& bim", "with him"), ("n& one", "no one"),
    ("which lie had", "which he had"), ("which lie frequently", "which he frequently"), ("that lie would", "that he would"),
    ("that lie might year it", "that he might wear it"), ("he left hi wife", "he left his wife"), ("by hi art", "by his art"),
    ("wa> more", "was more"), ("wa?, that", "was, that"), ("which wa? a blade", "which was a blade"), ("]ic died", "he died"),
    ("(Uie Loire)", "(the Loire)"), ("(tJie hard", "(the hard"), ("otJicr.", "other."), ("wJien", "when"), ("tl ey", "they"),
    ("tj'at avouUI", "that would"), ("the.-e,", "these,"), ("aro.-e", "arose"), ("dispo-e", "dispose"), ("who. e name", "whose name"),
    ("ga e them", "gave them"), ("lea e the", "leave the"), ("sons-in-laW", "sons-in-law"), ("knoW", "know"), ("sO that", "so that"),
    ("n:ade", "made"), ("ne[)hews", "nephews"), ("irom Ambri", "from Ambri"), ("iU armed", "ill armed"), ("cut ofi\"", "cut off"),
    ("carried ofi\"", "carried off"), ("not far ofl\",", "not far off,"), ("shake oS", "shake off"), ("roving <m", "roving on"),
    ("it ou all", "it on all"), ("honour ol the", "honour of the"), ("Bishop ef", "Bishop of"), ("authorities ef", "authorities of"),
    ("great Jy, and;", "greatly, and"), ("was galled", "was called"), ("afterward?,", "afterwards,"), ("diflBculty", "difficulty"),
    ("diflUculties", "difficulties"), ("sufBcient", "sufficient"), ("dilTcrent", "different"), ("the?overeign-s", "the sovereign's"),
    ("v?ssels", "vessels"), ("ca4le", "castle"), ("wive?,", "wives,"), ("kaight?,", "knights,"), ("Pict?,", "Picts,"),
    ("Tuaintained", "maintained"), ("/inchester", "Winchester"), ("WinChester", "Winchester"), ("( Winchester)\\", "(Winchester)"),
    ("Soutliampton", "Southampton"), ("Frght bravely", "Fight bravely"), ("Arthur Ml upon", "Arthur fell upon"),
    ("desiga", "design"), ("vcomen", "women"), ("gavCr", "gave"), ("Uress", "dress"), ("His ons,", "His sons,"),
    ("made i acred", "made sacred"), ("prophe cied", "prophecied"), ("prophecicd", "prophecied"), ("confu ed", "confused"),
    ("Pro perous", "Prosperous"), ("abo- unding", "abounding"), ("a- consultation", "a consultation"), ("glen, n the way", "glen, in the way"),
    ("assistance- for", "assistance for"), ("women P Eidiol", "women. Eidiol"), ("from place (o place", "from place to place"),
    ("the si i of Sodom", "the sin of Sodom"), ("(no-w Shrewsbury)", "(now Shrewsbury)"), ("did I'ealty", "did fealty"),
    ("Cometh's beam of b'ght", "Comet's beam of light"), ("and.bloody", "and bloody"), ("rein' forcement", "reinforcement"),
    ("there' fore", "therefore"), ("son o' Einion", "son of Einion"), ("laws of D Dyfnwal", "laws of Dyfnwal"),
    ("Cse ar.", "Cæsar."), ("Csesar", "Cæsar"), ("Cjesar", "Cæsar"), ("Ceesar", "Cæsar"),
    # names
    ("Coriineus", "Corineus"), ("Latiuus", "Latinus"), ("Silvias Latinus", "Silvius Latinus"), ("Bassiaiius", "Bassianus"),
    ("Bassiaims", "Bassianus"), ("Sererus", "Severus"), ("Heqgist", "Hengist"), ("LlcTvelyn", "Llewelyn"), ("HoweJ", "Howel"),
    ("MeurJg", "Meurig"), ("OITrid", "Offrid"), ("OfFrid", "Offrid"), ("OfTrid", "Offrid"), ("ClofF", "Cloff"), ("CyflTm", "Cyffin"),
    ("GormunU", "Gormund"), ("CarJeon", "Carleon"), ("CaerIwyd-coed", "Caerlwyd-coed"), ("CoUwyn", "Collwyn"), ("Lopgria", "Loegria"),
    ("Lhidd,", "Lludd,"), ("Nyniawj of", "Nyniaw; of"), ("(Iju(Ps Town.)", "(Lludd's Town.)"), ("(LudPs Town)", "(Lud's Town)"),
    ("ArthaPs", "Arthal's"), ("(St. DavldPs)", "(St. David's)"), ("Arthuiacl", "Arthmael"),
    ("Rvvydon", "Rwydon"), ("VVidon", "Widon"), ("Gor'ais", "Gorlais"), ("Mei'ddyn", "Merddyn"), ("Prydwcnn", "Prydwenn"),
    ("(Ulher of the dragon'' s head.)", "(Uther of the dragon's head.)"), ("(Goffar the Picl)", "(Goffar the Pict)"),
    ("Goffar FficJidi,", "Goffar Ffichdi,"), ("Gwrthefyr (P'orlwier)", "Gwrthefyr (Vortimer)"), ("(Meuganl)", "(Meugant)"),
    ("Cenonia (Senoniu);", "Cenonia (Senonia);"), ("Pelidvs", "Pelidys"), ("and lago's", "and Jago's"), ("(Ihe field of bailie", "(the field of battle"), ("a runnery", "a nunnery"), ("a coment \"", "a convent \""), ("through a bole", "through a hole"), ("Cadv allon", "Cadwallon"), ("came to land at 'Talnus.", "came to land at Talnus."),
    ("to Ronme,", "to Rome,"), ("tribute to 'Ronie,", "tribute to Rome,"), ("(now Conisai/)", "(now Conway)"), ("Br Uain", "Britain"),
    ("the God Bil'rons.", "the God Bifrons."),
    ("I'has of '- Holdins,. prince", "That of Holdins, prince"), ("Laelius,.", "Laelius,"), ("Holdins,.", "Holdins,"),
    ("Sylvanus.y", "Sylvanus.)"), ("Edelfrid,- when", "Edelfrid, when"), ("north country,- \"", "north country, \""),
    ("Myrddin C 10.000 men", "myrdd-ddyn, (10.000 men"), ("Oxford;i \"", "Oxford; \""), ("Ewia=,", "Ewias,"),
    ("A. D. I36 There", "A. D. 136. There"), ("the apo 'the Peter", "the apostle Peter"), ("returned home/ and", "returned home; and"),
    # footnote numbers and marks read as quotes or signs
    ("heard' that", "heard that"), ("gold' curiously", "gold curiously"), ("the second' by", "the second by"),
    ("river Malva,'", "river Malva,"), ("\" Azara,'", "\" Azara,\""), ("Gibeonites,' besought", "Gibeonites besought"),
    ("Philistines.''", "Philistines."), ("consequence '' between", "consequence between"), ("a '' temple\"", "a \"temple\""),
    ("king''s", "king's"), ("followers,'\"", "followers,\""), ("Cornwall,'\"", "Cornwall,\""), ("wife, '\" for", "wife, \"for"),
    ("Gilafradric, '\" Gilasgyrwm", "Gilafradric, \"Gilasgyrwm"), ("Britain, '\"which", "Britain, \"which"), ("(now Harlech). ''", "(now Harlech)."),
    ("father\"'s respectively", "fathers' respectively"), ("wherefore 2 t in the third", "wherefore \"in the third"),
    ("themselves f \" as he", "themselves; \"as he"), ("succeeded, 6 (because", "succeeded, (because"), (" ® ", " "), ("® ", ""),
    ("collected. -v'", "collected."), ("the - eagle", "the eagle"), ("The\" kingdom", "The kingdom"),
    ("and armour.' \" The", "and armour. \"The"), ("Caer Vudau \"-(Cirencester)", "Caer Vudau (Cirencester)"),
]

BRUT_TYWYSOGION = [
    ("year of Christ c1and Cyngen", "year of Christ and Cyngen"), ("And, 2a year", "And, a year"), ("ahis ", "his "),
    ("the wife of fbfru fe?f Malcolm", "the wife of Malcolm"), ("Then the kingpwTth his retinue", "Then the king, with his retinue"),
    ("sons L&4cruj of Gruffudd", "sons of Gruffudd"), ("friendship witlTthe king", "friendship with the king"),
    ("an 1l (eclipse", "an eclipse"), ("Elgan b2on the", "Elgan on the"), ("fortify 5y, Howel", "fortify, Howel"),
    ("imprisoned anxTfor his", "imprisoned and for his"), ("on account 6y, of", "on account of"), ("immense 6o, armies", "immense armies"),
    ("nuptial 9y, festivities", "nuptial festivities"),
]
SAINTS = [("Leave oft' this", "Leave off this"), ("Avill be", "will be")]
MYDDFAI = [("goats'' dung", "goats' dung"), ("AVhich", "Which"), ("hcen tlie last", "been the last")]

# the same slips in every book: w read as Av, h read as li, and footnote numbers read as a quote mark after a word
GENERIC = [(r"\bAv(as|ith|hich|ho|hom|hose|hen|here|ere|ould|ill|ay|ent|hile|hat|ell|ife)\b", r"w\1"),
           (r"\bAV(as|ith|hich|ho|hom|hose|hen|here|ere|ould|ill|hat|hile)\b", r"W\1"),
           (r"\btlie\b", "the"), (r"\btbe\b", "the"), (r"\barid\b", "and"), (r"\bliim\b", "him"), (r"\bliis\b", "his"),
           (r"\bwliich\b", "which"), (r"\btliat\b", "that"), (r"\bwlio\b", "who")]
FOOTNOTE = re.compile(r"(?<=[a-rt-z]{3})'(?= [a-z])|(?<=[a-rt-z])''(?=[ ,.;])")

BOOKS = {"brut-tysilio": TYSILIO, "brut-tywysogion": BRUT_TYWYSOGION, "lives-of-the-saints": SAINTS, "meddygon-myddfai": MYDDFAI,
         "liber-landavensis": [], "seint-greal": [], "hanes-gruffudd-ap-cynan": [], "mabinogion": []}


def generic(p):
    n = 0
    for a, b in GENERIC:
        p, k = re.subn(a, b, p)
        n += k
    out, last = [], 0
    for m in FOOTNOTE.finditer(p):
        before = p[max(0, m.start() - 60):m.start()]
        if before.rfind("‘") > before.rfind("’") or p[max(0, m.start() - 4):m.start()].lower() == " tho":
            continue   # a real quotation, or tho'
        out.append(p[last:m.start()])
        last = m.end()
        n += 1
    return "".join(out) + p[last:], n


def main():
    for book, fixes in BOOKS.items():
        path = os.path.join(ROOT, "src", "library_texts", book + ".json")
        raw = open(path, encoding="utf-8").read()
        data = json.loads(raw)
        indent = 1 if raw.startswith('{\n ') else 0   # keep each file's own layout
        done = 0
        for ch in data["chapters"]:
            out = []
            for p in ch.get("english", []):
                for a, b in fixes:
                    if a in p:
                        done += p.count(a)
                        p = p.replace(a, b)
                p, k = generic(p)
                done += k
                if book == "brut-tysilio":   # Roberts's opening quote set apart from its first word by the scan
                    p, k = re.subn(r'(?:^|(?<=\s))" (?=\w)', '"', p)
                    done += k
                out.append(re.sub(r"  +", " ", p))
            if "english" in ch:
                ch["english"] = out
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=indent)
            if raw.endswith("\n"):
                f.write("\n")
        print(book, done, "mended")


if __name__ == "__main__":
    main()
