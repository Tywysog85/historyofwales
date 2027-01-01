"""Laws Made for Wales (Ifan, 14 December 2026: "a page for each law"): the hub page laws-of-wales.html
(/en/laws-of-wales, /cy/laws-of-wales). The laws Parliament at Westminster made for Wales alone, and the Measures and
Acts of the Senedd, as cards at the top, the story of Welsh law-making below (hub rule: cards at top, story below).
Each night's new or grown law page joins by adding a card to GROUPS (only pages already 10+ minutes get a card).
The pages still to write, and their night order, are in /mnt/project-files/laws/list.md.
Cites below are the pages' own (lr-gowa98-, lw17-) and the Laws in Wales Acts long read's.
"""
g = {}


def setup(build_globals):
    g.update(build_globals)


GROUPS = [  # (heading EN, heading CY, cards: (page, title EN, title CY, year, line EN, line CY)), in date order
    # (review list 9, no. 209) Rhuddlan was issued by Edward I at Rhuddlan, not made at Westminster: the group is the King
    # and Parliament; the 1997 vote and the 1999 election have their own group, and every card carries a small kind label
    ("Laws Made for Wales by the King and Parliament", "Cyfreithiau a Wnaed i Gymru gan y Brenin a’r Senedd yn Llundain", [
        ("event-statute-of-rhuddlan.html", "The Statute of Rhuddlan", "Statud Rhuddlan", "1284",
         "Edward I’s law for the lands of the princes after 1282, which kept Welsh law for land and family.",
         "Cyfraith Edward I i diroedd y tywysogion wedi 1282, a gadwodd gyfraith Cymru ar gyfer tir a theulu."),
        ("story-penal-laws-1402.html", "The Penal Laws Against the Welsh", "Y Deddfau Penyd yn Erbyn y Cymry", "1401–1402",
         "The laws Henry IV’s Parliaments made against the Welsh during Owain Glyndŵr’s war, which stood on the statute book until 1624.",
         "Y deddfau a wnaeth Seneddau Harri IV yn erbyn y Cymry yn ystod rhyfel Owain Glyndŵr, a safodd ar lyfr y statudau hyd 1624."),
        ("story-laws-in-wales-acts.html", "The Laws in Wales Acts", "Y Deddfau Cyfreithiau yng Nghymru", "1535 and 1542",
         "The Acts that made the shires of Wales, sent Welsh members to Parliament and set up the Great Sessions.",
         "Y Deddfau a greodd siroedd Cymru, a anfonodd aelodau o Gymru i’r Senedd ac a sefydlodd y Sesiwn Fawr."),
        ("event-sunday-closing-act.html", "The Sunday Closing (Wales) Act", "Deddf Cau ar y Sul (Cymru)", "1881",
         "The first law in modern times made for Wales alone, carried by the chapels and the temperance movement.",
         "Y gyfraith gyntaf yn yr oes fodern a wnaed i Gymru’n unig, wedi’i chario gan y capeli a’r mudiad dirwest."),
        ("event-the-church-in-wales.html", "The Welsh Church Act", "Deddf yr Eglwys yng Nghymru", "1914",
         "The Act that made the Church in Wales a church of its own, in force from 1920.",
         "Y Ddeddf a wnaeth yr Eglwys yng Nghymru’n eglwys ar ei phen ei hun, mewn grym o 1920."),
        ("event-the-tryweryn-act.html", "The Liverpool Corporation Act (Tryweryn)", "Deddf Corfforaeth Lerpwl (Tryweryn)", "1957",
         "The private Act that drowned Capel Celyn, passed although not one member for Wales voted for it.",
         "Y Ddeddf breifat a foddodd Gapel Celyn, a basiwyd er na phleidleisiodd yr un aelod dros Gymru drosti."),
        ("event-welsh-in-the-courts.html", "The Welsh Courts Act", "Deddf Llysoedd Cymru", "1942",
         "The Act, won by a national petition, that let Cymraeg be spoken in the courts of Wales and repealed the language clause of 1535.",
         "Y Ddeddf, a enillwyd gan ddeiseb genedlaethol, a ganiataodd siarad Cymraeg yn llysoedd Cymru ac a ddiddymodd gymal iaith 1535."),
        ("event-welsh-language-act.html", "The Welsh Language Act", "Deddf yr Iaith Gymraeg", "1967",
         "The Act that gave Cymraeg equal validity in the courts and on official forms, after Tynged yr Iaith and Trefechan.",
         "Y Ddeddf a roddodd ddilysrwydd cyfartal i’r Gymraeg yn y llysoedd ac ar ffurflenni swyddogol, wedi Tynged yr Iaith a Threfechan."),
        ("event-welsh-language-act-1993.html", "The Welsh Language Act 1993", "Deddf yr Iaith Gymraeg 1993", "1993",
         "The Act that set up the Welsh Language Board and bound public bodies to treat Cymraeg and English on the basis of equality.",
         "Y Ddeddf a sefydlodd Fwrdd yr Iaith Gymraeg ac a rwymodd gyrff cyhoeddus i drin y Gymraeg a’r Saesneg ar sail cydraddoldeb."),
        ("story-government-of-wales-act-1998.html", "The Government of Wales Act 1998", "Deddf Llywodraeth Cymru 1998", "1998",
         "The Act that created the National Assembly for Wales, the first elected body to govern Wales.",
         "Y Ddeddf a greodd Gynulliad Cenedlaethol Cymru, y corff etholedig cyntaf i lywodraethu Cymru."),
        ("story-government-of-wales-act-2006.html", "The Government of Wales Act 2006", "Deddf Llywodraeth Cymru 2006", "2006",
         "The Act that split the Assembly from the Welsh Government, gave Wales Measures, and opened the road to full law-making in 2011.",
         "Y Ddeddf a wahanodd y Cynulliad oddi wrth Lywodraeth Cymru, a roddodd Fesurau i Gymru, ac a agorodd y ffordd i bwerau deddfu llawn yn 2011."),
        ("story-wales-act-2014.html", "The Wales Act 2014", "Deddf Cymru 2014", "2014",
         "The Act that gave Wales its first tax powers, borrowing powers, and the name Welsh Government in law.",
         "Y Ddeddf a roddodd i Gymru ei phwerau trethu cyntaf, pwerau benthyca, a’r enw Llywodraeth Cymru yn y gyfraith."),
        ("story-wales-act-2017.html", "The Wales Act 2017", "Deddf Cymru 2017", "2017",
         "The Act that made the Assembly and Welsh Government a permanent part of the UK’s constitution and moved Wales to reserved powers.",
         "Y Ddeddf a wnaeth y Cynulliad a Llywodraeth Cymru’n rhan barhaol o gyfansoddiad y DU ac a symudodd Gymru at fodel cadw pwerau."),
    ]),
    ("The Votes That Built the Senedd", "Y Pleidleisiau a Adeiladodd y Senedd", [
        ("event-yes-to-devolution.html", "The Vote for Devolution", "Y Bleidlais dros Ddatganoli", "1997",
         "The referendum of 18 September 1997 that opened the way for the National Assembly.",
         "Refferendwm 18 Medi 1997 a agorodd y ffordd i’r Cynulliad Cenedlaethol."),
        ("event-the-first-assembly-election.html", "The First Assembly Election", "Etholiad Cyntaf y Cynulliad", "1999",
         "The 60 members chosen on 6 May 1999, who met for the first time six days later.",
         "Y 60 aelod a etholwyd ar 6 Mai 1999, a gyfarfu am y tro cyntaf chwe diwrnod wedyn."),
        ("story-long-road-to-the-senedd.html", "The Long Road to the Senedd", "Y Ffordd Hir i’r Senedd", "1880s–2020",
         "From Cymru Fydd to Senedd Cymru: the whole story of Wales winning back its own parliament.",
         "O Gymru Fydd i Senedd Cymru: hanes cyfan Cymru’n ennill ei senedd ei hun yn ôl."),
    ]),
    ("The Senedd and Its Laws", "Y Senedd a’i Chyfreithiau", [
        ("event-welsh-made-official.html", "The Welsh Language Measure", "Mesur y Gymraeg", "2011",
         "The Assembly Measure that gave Cymraeg official status in Wales and created the Welsh Language Commissioner.",
         "Mesur y Cynulliad a roddodd statws swyddogol i’r Gymraeg yng Nghymru ac a greodd Gomisiynydd y Gymraeg."),
        ("story-organ-donation-act-2013.html", "The Organ Donation Act", "Deddf Rhoi Organau", "2013",
         "The Human Transplantation (Wales) Act, which made Wales the first country of the UK to bring in deemed consent for organ donation.",
         "Deddf Trawsblannu Dynol (Cymru), a wnaeth Gymru’r wlad gyntaf yn y DU i gyflwyno cydsyniad tybiedig i roi organau."),
        ("story-future-generations-act-2015.html", "The Future Generations Act", "Deddf Cenedlaethau’r Dyfodol", "2015",
         "The Senedd law that binds public bodies in Wales to think of the people not yet born, with seven well-being goals.",
         "Cyfraith y Senedd sy’n rhwymo cyrff cyhoeddus Cymru i feddwl am y bobl sydd heb eu geni eto, gyda saith nod llesiant."),
        ("event-senedd-cymru.html", "The Senedd and Elections (Wales) Act", "Deddf Senedd ac Etholiadau (Cymru)", "2020",
         "The Senedd’s own law that renamed the Assembly Senedd Cymru, the Welsh Parliament, from 6 May 2020.",
         "Cyfraith y Senedd ei hun a ailenwodd y Cynulliad yn Senedd Cymru o 6 Mai 2020."),
        ("event-votes-at-sixteen.html", "Votes at Sixteen", "Pleidlais yn Un ar Bymtheg", "2021",
         "The same Act gave 16- and 17-year-olds the vote, and they first used it at the Senedd election of 6 May 2021.",
         "Rhoddodd yr un Ddeddf y bleidlais i bobl 16 a 17 oed, a’i defnyddio gyntaf yn etholiad y Senedd ar 6 Mai 2021."),
        ("story-smacking-ban-act-2020.html", "Ending Physical Punishment of Children", "Rhoi Terfyn ar Gosbi Plant yn Gorfforol", "2020",
         "The Senedd law that ended the defence of reasonable punishment, so that from 21 March 2022 all physical punishment of children is against the law in Wales.",
         "Cyfraith y Senedd a ddiddymodd amddiffyniad cosb resymol, fel bod pob cosb gorfforol ar blant yn erbyn y gyfraith yng Nghymru o 21 Mawrth 2022."),
        ("event-the-curriculum-for-wales.html", "The Curriculum and Assessment Act", "Deddf Cwricwlwm ac Asesu", "2021",
         "The Senedd law behind the Curriculum for Wales, with the history of Wales in all its diversity taught in every school from 2022.",
         "Cyfraith y Senedd y tu ôl i Gwricwlwm i Gymru, gyda hanes Cymru yn ei holl amrywiaeth yn cael ei ddysgu ym mhob ysgol o 2022."),
    ]),
]

READS = [  # (link, label EN, label CY, title EN, title CY, line EN, line CY)
    ("laws.html", "The old law", "Yr hen gyfraith", "The Laws of Hywel Dda", "Cyfreithiau Hywel Dda",
     "The law Wales made for itself, gathered at Whitland in the 900s.",
     "Y gyfraith a wnaeth Cymru iddi’i hun, a gasglwyd yn Hendy-gwyn yn y 900au."),
    ("story-hywel.html", "Long read", "Erthygl", "Hywel Dda", "Hywel Dda",
     "The king who gave Wales one law.", "Y brenin a roddodd un gyfraith i Gymru."),
]

STORY_EN = [
    "## Wales and Its Own Laws",
    "Wales had its own law long before it had English law. Hywel Dda gathered the laws of Wales at Whitland in the 900s, and Cyfraith Hywel shaped Welsh life for centuries. After 1282 the Statute of Rhuddlan brought English criminal law into the lands of the princes, and the Laws in Wales Acts of 1535 and 1542 joined Wales to the English realm in law and gave it shires, justices of the peace and members of Parliament.[[cite:lw-oxref-union,lw-wjec-acts]]",
    "## A Nation in Law Again",
    "In 1881 the Sunday Closing (Wales) Act became the first law in modern times made for Wales alone. In the Commons John Roberts, the member for Flint Boroughs, set out the earnest wish of the people of Wales for it, and his Bill passed its second reading by 163 votes to 17.[[cite:lw17-hansard-1880]] The Welsh Intermediate Education Act followed in 1889 and the Welsh Church Act in 1914, each treating Wales as a nation with needs of its own.",
    "## The Senedd Makes the Laws of Wales",
    "On 18 September 1997 Wales voted for an assembly of its own, and the Government of Wales Act received the royal assent on 31 July 1998.[[cite:lr-gowa98-act]] The National Assembly for Wales met for the first time on 12 May 1999. Since then the Senedd has grown into a full parliament, and its own Measures and Acts now set the law of Wales on health, schools, homes, the land and the Cymraeg (Welsh) language.",
    "## A Page for Every Law",
    "I am adding a page for each of these laws, in English and Cymraeg: the laws made for Wales at Westminster, the great Acts of the Senedd one by one, and shared pages for the smaller laws on health, schools, homes, the land, elections and work. Each new page joins the cards above as it is finished.",
]

STORY_CY = [
    "## Cymru a’i Chyfreithiau ei Hun",
    "Roedd gan Gymru ei chyfraith ei hun ymhell cyn iddi gael cyfraith Lloegr. Casglodd Hywel Dda gyfreithiau Cymru yn Hendy-gwyn yn y 900au, a bu Cyfraith Hywel yn llunio bywyd Cymru am ganrifoedd. Wedi 1282 daeth Statud Rhuddlan â chyfraith droseddol Lloegr i diroedd y tywysogion, ac unodd Deddfau Cyfreithiau yng Nghymru 1535 a 1542 Gymru â Lloegr yn y gyfraith gan roi iddi siroedd, ynadon heddwch ac aelodau seneddol.[[cite:lw-oxref-union,lw-wjec-acts]]",
    "## Cenedl yn y Gyfraith Eto",
    "Yn 1881 Deddf Cau ar y Sul (Cymru) oedd y gyfraith gyntaf yn yr oes fodern a wnaed i Gymru’n unig. Yn Nhŷ’r Cyffredin gosododd John Roberts, yr aelod dros Fwrdeistrefi’r Fflint, ddymuniad taer pobl Cymru amdani, a phasiodd ei Fesur ei ail ddarlleniad o 163 pleidlais i 17.[[cite:lw17-hansard-1880]] Dilynodd Deddf Addysg Ganolraddol Cymru yn 1889 a Deddf yr Eglwys yng Nghymru yn 1914, pob un yn trin Cymru fel cenedl â’i hanghenion ei hun.",
    "## Y Senedd yn Gwneud Cyfreithiau Cymru",
    "Ar 18 Medi 1997 pleidleisiodd Cymru dros gynulliad ei hun, a chafodd Deddf Llywodraeth Cymru gydsyniad brenhinol ar 31 Gorffennaf 1998.[[cite:lr-gowa98-act]] Cyfarfu Cynulliad Cenedlaethol Cymru am y tro cyntaf ar 12 Mai 1999. Ers hynny mae’r Senedd wedi tyfu’n senedd lawn, ac mae ei Mesurau a’i Deddfau ei hun bellach yn gosod cyfraith Cymru ar iechyd, ysgolion, cartrefi, y tir a’r Gymraeg.",
    "## Tudalen i Bob Deddf",
    "Rwy’n ychwanegu tudalen i bob un o’r cyfreithiau hyn, yn Saesneg a Chymraeg: y cyfreithiau a wnaed i Gymru yn San Steffan, Deddfau mawr y Senedd fesul un, a thudalennau ar y cyd i’r cyfreithiau llai ar iechyd, ysgolion, cartrefi, y tir, etholiadau a gwaith. Mae pob tudalen newydd yn ymuno â’r cardiau uchod pan fydd yn barod.",
]


# (review list 9, no. 209) a small label beside each card's date: what kind of law or vote it is
KIND = {
    "event-statute-of-rhuddlan.html": ("Medieval statute", "Statud ganoloesol"),
    "story-penal-laws-1402.html": ("Medieval statutes", "Statudau canoloesol"),
    "story-wales-act-2014.html": ("Act of Parliament", "Deddf Seneddol"),
    "story-laws-in-wales-acts.html": ("Acts of Parliament", "Deddfau Seneddol"),
    "event-sunday-closing-act.html": ("Act of Parliament", "Deddf Seneddol"),
    "event-the-church-in-wales.html": ("Act of Parliament", "Deddf Seneddol"),
    "event-the-tryweryn-act.html": ("Private Act", "Deddf breifat"),
    "event-welsh-language-act.html": ("Act of Parliament", "Deddf Seneddol"),
    "story-government-of-wales-act-1998.html": ("Act of Parliament", "Deddf Seneddol"),
    "event-yes-to-devolution.html": ("Referendum", "Refferendwm"),
    "event-the-first-assembly-election.html": ("Election", "Etholiad"),
    "story-long-road-to-the-senedd.html": ("Long read", "Erthygl"),
    "story-government-of-wales-act-2006.html": ("Act of Parliament", "Deddf Seneddol"),
    "story-organ-donation-act-2013.html": ("Assembly Act", "Deddf y Cynulliad"),
    "event-welsh-language-act-1993.html": ("Act of Parliament", "Deddf Seneddol"),
    "event-welsh-made-official.html": ("Assembly Measure", "Mesur y Cynulliad"),
    "story-smacking-ban-act-2020.html": ("Senedd Act", "Deddf y Senedd"),
    "event-welsh-in-the-courts.html": ("Act of Parliament", "Deddf Seneddol"),
    "story-wales-act-2017.html": ("Act of Parliament", "Deddf Seneddol"),
    "event-the-curriculum-for-wales.html": ("Senedd Act", "Deddf y Senedd"),
    "story-future-generations-act-2015.html": ("Senedd Act", "Deddf y Senedd"),
    "event-senedd-cymru.html": ("Senedd Act", "Deddf y Senedd"),
    "event-votes-at-sixteen.html": ("Senedd Act", "Deddf y Senedd"),
}


def _cards(cards):
    bi, e = g["bi"], g["e"]
    out = []
    for href, te, tc, yr, de, dc in cards:
        k = KIND.get(href)
        kind = f' · {bi(*k)}' if k else ""
        out.append(f'<a href="{href}" data-era="modern">{g["see_pic"]([href])}<b>{bi(te, tc)}</b>'
                   f'<span class="dt">{e(yr)}{kind}</span><span class="d">{bi(de, dc)}</span></a>')
    return f'<div class="tp-people">{"".join(out)}</div>'


def page():
    bi, section = g["bi"], g["section"]
    reads = "".join(f'<a href="{h}"><span class="n">{bi(le, lc)}</span><b>{bi(te, tc)}</b><span class="d">{bi(de, dc)}</span></a>'
                    for h, le, lc, te, tc, de, dc in READS)
    groups = "".join(section(_cards(cards), he, hc, top=(i == 0)) for i, (he, hc, cards) in enumerate(GROUPS))
    main = (g["hero"]("modern", f'<a href="index.html">{g["SITE"]}</a> / <a href="topics.html">{bi("Topics", "Pynciau")}</a>', "book",
                      "Topics", "Pynciau", "Laws Made for Wales", "Deddfau a Wnaed i Gymru",
                      "The laws Parliament made for Wales alone, from the Sunday Closing Act of 1881 to the Government of Wales Act, and the Measures and Acts of the Senedd, each with its own story.",
                      "Y cyfreithiau a wnaeth y Senedd yn Llundain i Gymru’n unig, o Ddeddf Cau ar y Sul 1881 i Ddeddf Llywodraeth Cymru, a Mesurau a Deddfau Senedd Cymru, pob un â’i stori ei hun.", art="arches")
            + groups
            + section(f'<div class="ref-desk tp-reads">{reads}</div>', "Before the Acts: Welsh Law", "Cyn y Deddfau: Cyfraith Cymru")
            + section(g["prose_bi"](STORY_EN, STORY_CY, "story prose"), "The Story of Welsh Law-Making", "Hanes Gwneud Cyfreithiau Cymru"))
    return g["page"]("laws-of-wales.html", "Laws Made for Wales: Westminster Acts and Senedd laws · History of Wales",
                     "Every law made for Wales: the Sunday Closing Act 1881, the Welsh Church Act, Tryweryn, the Government of Wales Acts and the Measures and Acts of the Senedd, each with its own page.",
                     main, era="modern", og_type="website", ld=g["RP"].ld_article("Laws Made for Wales", "The laws made for Wales at Westminster and by the Senedd"),
                     track="page:laws-of-wales")
