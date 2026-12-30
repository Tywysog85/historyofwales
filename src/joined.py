"""Thin sections joined into full chapters (Ifan, 29 Dec 2026: "i dont want pages broken up so much ... fix this page and
all other pages like this"). No text is written here: a plan only says which of a page's own sections stand together.

JOIN["<kind>:<key>"] = (n, plan)   n = how many sections the page had, the opening included (it is section 0; each "## "
heading starts the next). plan = [(head, [sections]), ...] in reading order: head is the section whose heading is kept
(usually one of the group), None for the opening. Every section must be used once. The same plan serves English and Cymraeg.
A top-up added later (sections after n) stays at the end under its own heading.
FIX["<kind>:<key>"] = [(old, new), ...]: a few words mended where a sentence has a new neighbour, in either language.
See the sections of a page, numbered:  python3 src/joined.py event "The Penrhyn lockout"
Called at the end of five.weave() (person, event, town, battle) and by place_long.py and welshtexts.py.
"""
JOIN = {
    # 30 Dec 2026
    "person:morgan-hen": (15, [(None, [0, 1]), (2, [2, 6, 7]), (8, [3, 8]), (9, [9]), (10, [10]), (11, [11]), (12, [12]),
                               (13, [13]), (14, [4, 5, 14])]),
    "person:morgan-mwynfawr": (18, [(None, [0, 1]), (2, [2, 10, 11, 5]), (3, [3, 8, 9]), (12, [12]), (4, [4, 7]),
                                    (13, [6, 13]), (14, [14]), (15, [15, 16]), (17, [17])]),
    "person:hopcyn-ap-tomos": (15, [(None, [0]), (1, [1, 3, 6]), (2, [2, 7, 8]), (9, [9]), (10, [4, 10]), (11, [11]), (12, [12]),
                                    (13, [13, 5, 14])]),
    "event:Wales beat the All Blacks, 1953": (18, [(None, [0, 1]), (10, [9, 10]), (4, [3, 4]), (5, [2, 5, 6, 7, 8]),
                                                   (11, [12, 11, 13]), (14, [14]), (15, [15]), (16, [16]), (17, [17])]),
    "event:Glyndŵr’s rising": (21, [(None, [0, 1, 4]), (2, [2, 5, 3, 8]), (6, [6, 7]), (11, [11]), (16, [16]), (17, [17]), (18, [18]),
                                    (19, [19]), (20, [20]), (12, [12]), (13, [13, 14, 9]), (15, [15, 10])]),
    "event:The Book of Aneirin": (18, [(None, [0, 1, 2]), (9, [5, 6, 9]), (4, [4]), (8, [8]), (3, [3, 10, 7]), (12, [12, 11]),
                                       (13, [13]), (14, [14]), (15, [15]), (16, [16]), (17, [17])]),
    "event:Wales and France make a treaty": (26, [(None, [0, 1]), (12, [12, 10, 13]), (1, [7, 9]), (14, [4, 11, 5, 14]), (16, [16, 15]),
                                                  (20, [20]), (21, [21, 22]), (6, [3, 6, 17, 18]), (23, [8, 2, 23]), (25, [24, 19, 25])]),
    "event:Victory at Moel-y-don": (20, [(None, [0, 1, 6, 2, 8, 3]), (4, [4, 10, 7]), (11, [11, 12]), (15, [15]), (16, [16]), (17, [17, 5]),
                                         (13, [9, 13]), (14, [14]), (18, [18, 19])]),
    "event:The Penrhyn lockout": (18, [(None, [0, 1]), (10, [10]), (2, [3, 2, 4]), (5, [5, 6, 8]), (11, [7, 11]), (12, [12]), (9, [9, 13]),
                                       (14, [14]), (15, [15]), (16, [16]), (17, [17])]),
    "text:benfras-mab-duw": (9, [(None, [0]), (1, [1]), (2, [2]), (3, [3, 7]), (4, [4, 5, 6]), (8, [8])]),
}
# MOVE["<kind>:<key>"] = [(start of an English paragraph, "before" or "after", start of the English line it goes beside)]:
# the Cymraeg paragraph in the same place moves with it.
MOVE = {
    "event:Glyndŵr’s rising": [("Ruthin takes its name", "after", "On 18 September they fell on Ruthin")],
    "event:Wales beat the All Blacks, 1953": [("The captain that day", "before", "## Cardiff first, 21 November")],
    "text:benfras-mab-duw": [("The awdl sets an order", "before", "## The text on this page")],
    "event:The Penrhyn lockout": [("When the quarry reopened on 11 June 1901", "after", "## Bethesda Before Parliament")],
    "event:Wales and France make a treaty": [("Young was probably behind", "after", "In return he asked the French king"),
                                             ("Owain’s later letter to the French king", "after", "Young was probably behind"),
                                             ("!! seal", "after", "Owain’s later letter to the French king")],
    "event:Victory at Moel-y-don": [("> ‘With a great flow", "after", "The turning tide left the English")],
    "person:morgan-hen": [("Like his great contemporary Hywel Dda", "before", "## Gwlad Morgan")],
}
FIX = {
    "event:Glyndŵr’s rising": [
        ("Fifteen leading men met at his home that day and decided", "Fifteen leading men met at Owain’s home on the day he was proclaimed, and decided"),
        ("Cyfarfu pymtheg o wŷr blaenllaw yn ei gartref y diwrnod hwnnw a phenderfynu", "Cyfarfu pymtheg o wŷr blaenllaw yng nghartref Owain ar ddiwrnod ei gyhoeddi’n Dywysog, a phenderfynu"),
        ("On 18 September they fell on Ruthin", "On 18 September Owain and his men fell on Ruthin"),
        ("Ar 18 Medi ymosodasant ar Ruthun, cartref cymydog a gelyn Owain, yr arglwydd Grey", "Ar 18 Medi ymosododd Owain a’i wŷr ar Ruthun, cartref ei gymydog a’i elyn, yr arglwydd Grey"),
        ("Gruffudd and Philip Hanmer, his brothers-in-law, were", "The two Hanmer brothers were"),
        ("Roedd Gruffudd a Philip Hanmer, ei frodyr-yng-nghyfraith, yn feibion", "Roedd y ddau frawd Hanmer yn feibion"),
        ("Cyfarfuant ym Mhilalé", "Cyfarfuant ym Mhyllalai"),
    ],
    "event:Wales beat the All Blacks, 1953": [
        ("had already been beaten once in Cardiff on that tour, 8–3 by the Cardiff club, and five of Cardiff’s backs were in the Welsh side.", "came to the December match already beaten once in Cardiff."),
        ("It did not go to plan at first.", "It did not go to plan for Wales at first."),
        ("Roedd Crysau Duon Bob Stuart eisoes wedi’u curo unwaith yng Nghaerdydd ar y daith honno, 8–3 gan glwb Caerdydd, ac roedd pump o olwyr Caerdydd yn nhîm Cymru.", "Daeth Crysau Duon Bob Stuart i gêm mis Rhagfyr wedi’u curo unwaith yng Nghaerdydd eisoes."),
        ("Nid aeth pethau yn ôl y bwriad i ddechrau.", "Nid aeth pethau yn ôl y bwriad i Gymru i ddechrau."),
    ],
    "event:The Penrhyn lockout": [
        ("By the spring of 1903 the quarrymen’s cause had reached the floor of the House of Commons.", "The next month the House debated the quarrymen’s cause again."),
        ("Erbyn gwanwyn 1903 roedd achos y chwarelwyr wedi cyrraedd llawr Tŷ’r Cyffredin.", "Y mis canlynol bu’r Tŷ’n trafod achos y chwarelwyr eto."),
    ],
    "event:Wales and France make a treaty": [
        ("The help came. On 22 July", "On 22 July"), ("Daeth y cymorth. Ar 22 Gorffennaf", "Ar 22 Gorffennaf"),
        ("The help the treaty promised came with the summer of 1405. Command", "Command"),
        ("Daeth y cymorth a addawyd yn y cytundeb gyda haf 1405. Rhoddwyd", "Rhoddwyd"),
        ("Young was probably behind", "Gruffudd Young was probably behind"), ("mai Young oedd", "mai Gruffudd Young oedd"),
        ("is still kept among the archives of the French government in Paris.", "is still kept in Paris."),
        ("ymhlith archifau llywodraeth Ffrainc ym Mharis o hyd", "ym Mharis o hyd"),
        ("Charles VI received Owain’s envoys, and the treaty was made", "The treaty was made"),
        ("Croesawodd Siarl VI lysgenhadon Owain, a gwnaed", "Gwnaed"),
        ("at Bened XIII", "at Fenedict XIII"),
        ("a chwech a phedwar ugain o gynrychiolwyr", "ac un ar bymtheg a phedwar ugain o gynrychiolwyr"),
        ("ac ac yntau eisoes â chefnogaeth dawel yr Albanwyr, fod", "a chan fod ganddo eisoes gefnogaeth dawel yr Albanwyr, fod"),
    ],
    "event:Victory at Moel-y-don": [
        ("The victory on the Menai gave strength to the answers that the Welsh sent that November to Archbishop John Peckham, who had come offering terms.",
         "Archbishop John Peckham had come that November offering terms, and the victory on the Menai gave strength to the answers the Welsh sent him."),
        ("Rhoddodd y fuddugoliaeth ar y Fenai nerth i’r atebion a anfonodd y Cymry y mis Tachwedd hwnnw at yr Archesgob John Peckham, a oedd wedi dod i gynnig telerau.",
         "Roedd yr Archesgob John Peckham wedi dod y mis Tachwedd hwnnw i gynnig telerau, a rhoddodd y fuddugoliaeth ar y Fenai nerth i’r atebion a anfonodd y Cymry ato."),
        ("Eto trinia Edward", "Eto triniai Edward"),
    ],
    "person:morgan-hen": [
        ("Ystradyw and Ewias, carried the line on; his son Hywel", "Ystradyw and Ewias, had a son of his own to follow him; Hywel"),
        ("a ddygodd y llinach ymlaen; bu farw ei fab Hywel", "oedd tad Hywel; bu farw Hywel"),
        ("His kingdom passed to the sons", "Morgan’s kingdom passed to the sons"), ("Aeth ei deyrnas i’r", "Aeth teyrnas Morgan i’r"),
    ],
    "person:morgan-mwynfawr": [
        ("## Y Rhoddwr", "## Y Noddwr"), ("Mae ei geraint Arthfael", "Mae ei gâr Arthfael"),
        ("The chariot of Morgan Mwynfawr keeps fine company in the list of the Thirteen Treasures of the Island of Britain, which were in the North.", "The chariot keeps fine company in that list of treasures, which were in the North."),
        ("Mae cerbyd Morgan Mwynfawr mewn cwmni da yn rhestr Tri Thlws ar Ddeg Ynys Prydain, a oedd yn y Gogledd.", "Mae’r cerbyd mewn cwmni da yn y rhestr honno o dlysau, a oedd yn y Gogledd."),
    ],
    "person:hopcyn-ap-tomos": [
        ("was one of the five poets whose awdlau to Hopcyn are in the Red Book, with Dafydd y Coed, Madog Dwygraig, Meurig ab Iorwerth and Ieuan Llwyd ab y Gargam.", "was one of those five poets."),
        ("yn un o’r pum bardd y mae eu hawdlau i Hopcyn yn y Llyfr Coch, gyda Dafydd y Coed, Madog Dwygraig, Meurig ab Iorwerth ac Ieuan Llwyd ab y Gargam.", "yn un o’r pum bardd hynny."),
        ("It was while he lay at Carmarthen that Owain sent for Hopcyn. ", ""), ("Tra oedd yng Nghaerfyrddin yr anfonodd Owain am Hopcyn. ", ""),
    ],
    "event:The Book of Aneirin": [
        ("It was written on vellum by monks", "This is the book written on vellum by monks"), ("Fe’i hysgrifennwyd ar femrwn", "Dyma’r llyfr a ysgrifennwyd ar femrwn"),
        ("yn cael ei chadw yn y Llyfrgell Genedlaethol", "yn cael ei gadw yn y Llyfrgell Genedlaethol"),
        ("Y Gododdin oedd y Brython a drigai", "Y Gododdin oedd y Brythoniaid a drigai"),
        ("yn dangos y bu’r Gymraeg unwaith yn cael ei siarad", "yn dangos i’r Gymraeg unwaith gael ei siarad"),
        ("droi ei thudalennau ar-lein", "droi tudalennau’r llyfr ar-lein"),
    ],
}

def sections(lines):
    out = [[]]
    for a in lines:
        if a.startswith("## "):
            out.append([])
        out[-1].append(a)
    return out


def _lines(k, lines, n, plan):
    ss = sections(lines)
    if len(ss) < n:
        raise SystemExit(f"src/joined.py: '{k}' has {len(ss)} sections, its plan was made for {n}: look at the page again (python3 src/joined.py)")
    out = []
    for head, group in plan:
        if head is not None:
            out.append(ss[head][0])
        for i in group:
            out += ss[i][1:] if i else ss[0]
    for s in ss[n:]:
        out += s
    return out


def apply(longs, kind, en="en", cy="cy"):
    """longs = the kind's own store of pages, or a list of stores (places have two)."""
    for k, (n, plan) in JOIN.items():
        if not k.startswith(kind + ":"):
            continue
        key = k[len(kind) + 1:]
        used = sorted(i for _h, g in plan for i in g)
        heads = [h for h, _g in plan if h is not None]
        if used != list(range(n)) or len(set(heads)) != len(heads) or not all(0 < h < n for h in heads):
            raise SystemExit(f"src/joined.py: the plan for '{k}' must use each of its {n} sections once, and no heading twice")
        long = next((d for d in (longs if isinstance(longs, list) else [longs]) if key in d), None)
        if long is None:
            raise SystemExit(f"src/joined.py: no {kind} page '{key}'")
        x = {en: _lines(k, long[key][en], n, plan), cy: _lines(k, long[key][cy], n, plan)}
        for what, side, where in MOVE.get(k, []):
            at = [[i for i, a in enumerate(x[en]) if a.startswith(b)] for b in (what, where)]
            if len(x[en]) != len(x[cy]) or [len(a) for a in at] != [1, 1]:
                raise SystemExit(f"src/joined.py: cannot move a paragraph on '{k}': {what[:40]} ({at}, {len(x[en])}/{len(x[cy])} lines)")
            (f,), (t,) = at
            for l in x:
                a = x[l].pop(f)
                x[l].insert(t - (t > f) + (side == "after"), a)
        bad = []
        for old, new in FIX.get(k, []):
            hits = [(l, i) for l in x for i, a in enumerate(x[l]) if old in a]
            if len(hits) != 1:
                bad.append(f"{len(hits)} times: {old[:80]}")
                continue
            l, i = hits[0]
            x[l][i] = x[l][i].replace(old, new)
        if bad:
            raise SystemExit(f"src/joined.py: words to mend on '{k}' not there exactly once:\n  " + "\n  ".join(bad))
        long[key] = dict(long[key], **x)


if __name__ == "__main__":
    import importlib
    import re
    import sys
    _k, _key = sys.argv[1:3]
    _m = importlib.import_module({"text": "welshtexts"}.get(_k, _k + "_long"))
    if _k == "person":
        import data
        import long as _l
        _m.grow(lambda k: _l.PEOPLE_LONG.get(k) or data.PEOPLE_EXTRA_LONG.get(k))
    _x = (_m.PAGES if _k == "text" else _m.LONG)[_key]
    _e, _c = (sections(_x[f]) for f in (("pEn", "pCy") if _k == "text" else ("en", "cy")))
    print(f"{_k}:{_key}: {len(_e)} sections in English, {len(_c)} in Cymraeg" + ("" if not f"{_k}:{_key}" in JOIN else " (already joined: these are the joined ones)"))
    for _i, _s in enumerate(_e):
        print(f"\n[{_i}]", *(re.sub(r"\[\[cite:[^]]*\]\]", "§", a) for a in _s), sep="\n")
