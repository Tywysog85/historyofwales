"""The Universities and Colleges of Wales, Prifysgolion a Cholegau Cymru: the section page (Ifan, 4 December 2026: "Add
pages for all the universities and colleges of Wales, from the first to todays"). Hub rule: the cards at the top, a
flowing story below. The page is universities.html (/en/universities, /cy/universities), in the Menu under Places and
Maps and in the footer. New college pages go in src/unis.py (their text in src/place_long_uni_<id>.py) and then into
GROUPS here. Every claim in the story carries a [[cite:...]] key that already exists on the site.
"""
g = {}


def setup(glob):
    g.update(glob)


# Pages that are not college place pages: (English title, Welsh title, English line, Welsh line, era)
OTHER = {
    "event-the-school-of-illtud.html": (
        "The School of Illtud at Llanilltud Fawr", "Ysgol Illtud yn Llanilltud Fawr",
        "The first great school of Wales, where Illtud taught saints, scholars and princes in the sixth century: the oldest place of learning in Britain we know by name.",
        "Ysgol fawr gyntaf Cymru, lle dysgodd Illtud seintiau, ysgolheigion a thywysogion yn y chweched ganrif: y man dysg hynaf ym Mhrydain y gwyddom ei enw.", "ancient"),
    "event-cadog-at-llancarfan.html": (
        "Cadog’s School at Llancarfan", "Ysgol Cadog yn Llancarfan",
        "The monastery and school Cadog founded in the Vale of Glamorgan, which kept learning alive for six hundred years.",
        "Y fynachlog a’r ysgol a sefydlodd Cadog ym Mro Morgannwg, a gadwodd ddysg yn fyw am chwe chan mlynedd.", "ancient"),
    "event-padarn-at-llanbadarn-fawr.html": (
        "Padarn’s Church at Llanbadarn Fawr", "Eglwys Padarn yn Llanbadarn Fawr",
        "The clas of Llanbadarn, home of Sulien and his sons, the finest scholars of eleventh-century Wales.",
        "Clas Llanbadarn, cartref Sulien a’i feibion, ysgolheigion gorau Cymru’r unfed ganrif ar ddeg.", "ancient"),
    "event-jesus-college-oxford.html": (
        "Jesus College, Oxford", "Coleg Iesu, Rhydychen",
        "The college founded in 1571 by Dr Hugh Price of Brecon, for centuries the university home of the young men of Wales.",
        "Y coleg a sefydlwyd yn 1571 gan Dr Hugh Price o Aberhonddu, cartref prifysgol gwŷr ifanc Cymru am ganrifoedd.", "industrial"),
    "event-the-family-at-trefeca.html": (
        "The Family and the College at Trefeca", "Y Teulu a’r Coleg yn Nhrefeca",
        "Howell Harris’s community at Trefeca near Talgarth, where the Countess of Huntingdon opened a college for preachers in 1768.",
        "Cymuned Hywel Harris yn Nhrefeca ger Talgarth, lle agorodd Iarlles Huntingdon goleg i bregethwyr yn 1768.", "industrial"),
    "event-a-university-for-wales.html": (
        "A University for Wales, 1872", "Prifysgol i Gymru, 1872",
        "How the people of Wales, chapel by chapel and penny by penny, built their own university college at Aberystwyth.",
        "Sut yr adeiladodd pobl Cymru, capel wrth gapel a cheiniog wrth geiniog, eu coleg prifysgol eu hunain yn Aberystwyth.", "industrial"),
    "event-colleges-at-cardiff-and-bangor.html": (
        "Colleges at Cardiff and Bangor, 1883–84", "Colegau yng Nghaerdydd a Bangor, 1883–84",
        "The two new colleges that followed the Aberdare Report and gave the south and the north their own university colleges.",
        "Y ddau goleg newydd a ddilynodd Adroddiad Aberdâr ac a roddodd eu colegau prifysgol eu hunain i’r de a’r gogledd.", "industrial"),
    "event-the-university-of-wales.html": (
        "The University of Wales, 1893", "Prifysgol Cymru, 1893",
        "The national university that joined the colleges of Wales together and gave the nation its own degrees.",
        "Y brifysgol genedlaethol a unodd golegau Cymru ac a roddodd ei graddau ei hun i’r genedl.", "industrial"),
    "story-llandovery-college.html": (
        "Llandovery College, 1848 to 2026", "Coleg Llanymddyfri, 1848 hyd 2026",
        "Thomas Phillips’s school for the children of Wales, with Cymraeg in the classroom: the cradle of Welsh rugby, which closed on 2 December 2026.",
        "Ysgol Thomas Phillips i blant Cymru, gyda’r Gymraeg yn yr ystafell ddosbarth: crud rygbi Cymru, a gaeodd ar 2 Rhagfyr 2026.", "industrial"),
    "story-pennal-letter.html": (
        "The Pennal Letter, 1406: Two Universities for Wales", "Llythyr Pennal, 1406: Dwy Brifysgol i Gymru",
        "Owain Glyndŵr’s letter to the King of France, which asked for two universities in Wales, one in the north and one in the south.",
        "Llythyr Owain Glyndŵr at Frenin Ffrainc, a ofynnodd am ddwy brifysgol yng Nghymru, un yn y gogledd ac un yn y de.", "medieval"),
}

# (heading EN, heading CY, [page, ...]); a "place-<id>" page takes its name, age and line from the place data
GROUPS = [
    ("The First Schools of Wales", "Ysgolion Cyntaf Cymru",
     ["event-the-school-of-illtud.html", "event-cadog-at-llancarfan.html", "place-school-of-dewi-at-st-davids.html",
      "event-padarn-at-llanbadarn-fawr.html", "story-pennal-letter.html"]),
    ("Colleges for the Cymry, 1571 to 1872", "Colegau i’r Cymry, 1571 hyd 1872",
     ["event-jesus-college-oxford.html", "place-brynllywarch-academy.html", "place-carmarthen-academy.html",
      "place-abergavenny-academy.html", "place-ystrad-meurig.html",
      "event-the-family-at-trefeca.html", "place-trefeca-college.html", "place-st-davids-college-lampeter.html", "story-llandovery-college.html"]),
    ("The Universities", "Y Prifysgolion",
     ["event-a-university-for-wales.html", "place-aberystwyth-university.html", "event-colleges-at-cardiff-and-bangor.html",
      "place-cardiff-university.html", "place-bangor-university.html", "event-the-university-of-wales.html",
      "place-welsh-national-school-of-medicine.html", "place-swansea-university.html"]),
    # (review list 9, no. 210) every university of today, the four older ones cross-linked here too (same addresses)
    ("The Universities and Colleges of Today", "Prifysgolion a Cholegau Heddiw",
     ["place-aberystwyth-university.html", "place-bangor-university.html", "place-cardiff-university.html",
      "place-swansea-university.html",
      "place-university-of-wales-trinity-saint-david.html", "place-university-of-south-wales.html",
      "place-cardiff-metropolitan-university.html", "place-wrexham-university.html",
      "place-royal-welsh-college-of-music-and-drama.html", "place-coleg-cymraeg-cenedlaethol.html"]),
    ("Colleges for Teachers", "Colegau i Athrawon",
     ["place-trinity-college-carmarthen.html", "place-bangor-normal-college.html", "place-swansea-training-college.html",
      "place-caerleon-training-college.html", "place-barry-training-college.html"]),
    ("Chapel Colleges", "Colegau’r Capeli",
     ["place-bala-college.html", "place-brecon-memorial-college.html", "place-bala-bangor-college.html",
      "place-south-wales-baptist-college.html", "place-north-wales-baptist-college.html", "place-st-michaels-college-llandaff.html"]),
    ("Colleges for All", "Colegau i Bawb",
     ["place-coleg-harlech.html", "place-farming-colleges-of-wales.html", "place-further-education-colleges-of-wales.html"]),
]

STORY_EN = [
    "## A Nation That Loved Learning",
    "Long before there were universities in England, there were schools in Wales. On this page I gather every university and college of Wales on the site, from the first schools of the saints to the universities of today, and below I tell how a small nation, again and again, built its own places of learning, often with the pennies of its own people.",
    "## The Schools of the Saints",
    "In the sixth century Illtud gathered a school at Llanilltud Fawr in the Vale of Glamorgan that is believed to be the earliest centre of learning in Britain. The saints who studied there carried the faith across Wales, Cornwall and Brittany.[[cite:g38-bbc-banwen,g08-dwb-illtud,ps-samson]] Cadog taught at Llancarfan a few miles away, and in the eleventh century the clas of Llanbadarn Fawr, home of Sulien and his sons, was the finest school in the land.[[cite:g28-rees-cadog,ki-sulien-dwb]] These were the first colleges of Wales.",
    "## The Welsh College at Oxford",
    "For hundreds of years after the conquest Wales had no university of its own, and its young scholars went to Oxford. In 1571 Dr Hugh Price of Brecon founded Jesus College there, and from 1571 to 1915 every principal but one came from Wales or was of Welsh descent. It is still called the Welsh college at Oxford, and it keeps St David’s Day every year.[[cite:g26-vch-jesus,g39-jesus-welsh,g26-jesus-about]]",
    "## Chapels, Academies and Trefeca",
    "At home, learning was kept alive by the chapels and the academies of the Dissenters. At Trefeca near Talgarth Howell Harris gathered a Christian community, Teulu Trefeca, the Trefeca Family, and there in 1768 the Countess of Huntingdon opened a college for preachers.[[cite:g12-cadw-trefeca,pv-harris-dwb,g02-trefeca]]",
    "## Lampeter, the First Degrees in Wales",
    "In 1822 Bishop Thomas Burgess laid the foundation of St David’s College at Lampeter, and it opened in 1827, the first university college founded in England and Wales since Oxford and Cambridge.[[cite:uni-lam-dwb-burgess,uni-lam-cadw]] It won the right to give the degree of Bachelor of Divinity in 1852 and degrees in Arts in 1865, the oldest degree-giving college in Wales.[[cite:uni-lam-hansard]]",
    "## The Pennies of the People",
    "Then the people of Wales built a university for themselves. The University College of Wales opened at Aberystwyth on 16 October 1872 in an unfinished hotel on the seafront, and it was kept alive by the Sunday collections of the chapels, when working men and women across Wales gave what they could to the people’s university.[[cite:uni-abr-hist,uni-abr-150,lr2-aber-sunday]] In 1883 a university college was founded at Cardiff, and in October 1884 another opened at Bangor.[[cite:g15-cardiffuni-milestones,g33-bangor140]]",
    "## A University for the Nation",
    "In 1893 a royal charter made the colleges of Aberystwyth, Bangor and Cardiff into one federal university: the University of Wales.[[cite:g33-uw-history,g21-swansea-goodbye,g33-bangor140]] Swansea joined it in 1920 and Lampeter in 1971, and from those roots grew the universities of Wales today.[[cite:g21-swansea-goodbye,g02-uwtsd-history]]",
    "Every university and college of Wales now has its own full page on the site, in English and Cymraeg: the school of Dewi at St Davids, Owain Glyndŵr’s plan for two universities, the academies, the chapel colleges, the teacher-training colleges, Coleg Harlech, the farming colleges, the further-education colleges and the universities of today. The cards at the top of this page lead to each one, from the sixth century to the twenty-first.",
]
STORY_CY = [
    "## Cenedl a Garai Ddysg",
    "Ymhell cyn bod prifysgolion yn Lloegr, roedd ysgolion yng Nghymru. Ar y dudalen hon rwy’n casglu pob prifysgol a choleg yng Nghymru ar y wefan, o ysgolion cyntaf y seintiau hyd brifysgolion heddiw, ac isod rwy’n adrodd sut yr adeiladodd cenedl fach, dro ar ôl tro, ei mannau dysg ei hun, yn aml â cheiniogau ei phobl ei hun.",
    "## Ysgolion y Seintiau",
    "Yn y chweched ganrif casglodd Illtud ysgol yn Llanilltud Fawr ym Mro Morgannwg y credir mai hi oedd canolfan ddysg gynharaf Prydain. Cariodd y seintiau a fu’n astudio yno’r ffydd ar draws Cymru, Cernyw a Llydaw.[[cite:g38-bbc-banwen,g08-dwb-illtud,ps-samson]] Dysgai Cadog yn Llancarfan ychydig filltiroedd i ffwrdd, ac yn yr unfed ganrif ar ddeg clas Llanbadarn Fawr, cartref Sulien a’i feibion, oedd ysgol orau’r wlad.[[cite:g28-rees-cadog,ki-sulien-dwb]] Dyma golegau cyntaf Cymru.",
    "## Coleg y Cymry yn Rhydychen",
    "Am gannoedd o flynyddoedd wedi’r goncwest nid oedd gan Gymru brifysgol ei hun, ac i Rydychen yr âi ei hysgolheigion ifanc. Yn 1571 sefydlodd Dr Hugh Price o Aberhonddu Goleg Iesu yno, ac o 1571 hyd 1915 roedd pob prifathro ond un yn dod o Gymru neu o dras Gymreig. Fe’i gelwir o hyd yn goleg y Cymry yn Rhydychen, ac mae’n cadw Gŵyl Ddewi bob blwyddyn.[[cite:g26-vch-jesus,g39-jesus-welsh,g26-jesus-about]]",
    "## Capeli, Academïau a Threfeca",
    "Gartref, cadwyd dysg yn fyw gan y capeli ac academïau’r Anghydffurfwyr. Yn Nhrefeca ger Talgarth casglodd Hywel Harris gymuned Gristnogol, Teulu Trefeca, ac yno yn 1768 agorodd Iarlles Huntingdon goleg i bregethwyr.[[cite:g12-cadw-trefeca,pv-harris-dwb,g02-trefeca]]",
    "## Llanbedr Pont Steffan, y Graddau Cyntaf yng Nghymru",
    "Yn 1822 gosododd yr Esgob Thomas Burgess sylfaen Coleg Dewi Sant yn Llanbedr Pont Steffan, ac agorodd yn 1827, y coleg prifysgol cyntaf a sefydlwyd yng Nghymru a Lloegr ers Rhydychen a Chaergrawnt.[[cite:uni-lam-dwb-burgess,uni-lam-cadw]] Enillodd yr hawl i roi gradd Baglor mewn Diwinyddiaeth yn 1852 a graddau yn y Celfyddydau yn 1865, y coleg hynaf i roi graddau yng Nghymru.[[cite:uni-lam-hansard]]",
    "## Ceiniogau’r Werin",
    "Yna adeiladodd pobl Cymru brifysgol iddynt eu hunain. Agorodd Coleg Prifysgol Cymru yn Aberystwyth ar 16 Hydref 1872 mewn gwesty anorffenedig ar lan y môr, ac fe’i cadwyd yn fyw gan gasgliadau Sul y capeli, pan roddodd gweithwyr ledled Cymru yr hyn a allent i brifysgol y werin.[[cite:uni-abr-hist,uni-abr-150,lr2-aber-sunday]] Yn 1883 sefydlwyd coleg prifysgol yng Nghaerdydd, ac ym mis Hydref 1884 agorodd un arall ym Mangor.[[cite:g15-cardiffuni-milestones,g33-bangor140]]",
    "## Prifysgol i’r Genedl",
    "Yn 1893 gwnaeth siarter frenhinol golegau Aberystwyth, Bangor a Chaerdydd yn un brifysgol ffederal: Prifysgol Cymru.[[cite:g33-uw-history,g21-swansea-goodbye,g33-bangor140]] Ymunodd Abertawe â hi yn 1920 a Llanbedr Pont Steffan yn 1971, ac o’r gwreiddiau hynny tyfodd prifysgolion Cymru heddiw.[[cite:g21-swansea-goodbye,g02-uwtsd-history]]",
    "Mae gan bob prifysgol a choleg yng Nghymru bellach ei thudalen lawn ei hun ar y wefan, yn Saesneg a Chymraeg: ysgol Dewi yn Nhyddewi, cynllun Owain Glyndŵr am ddwy brifysgol, yr academïau, colegau’r capeli, y colegau hyfforddi athrawon, Coleg Harlech, y colegau amaeth, y colegau addysg bellach a phrifysgolion heddiw. Mae’r cardiau ar frig y dudalen hon yn arwain at bob un, o’r chweched ganrif hyd yr unfed ganrif ar hugain.",
]


# (review list 9, no. 210) a short line under a group heading: the founding story above, the institutions of today below
NOTES = {
    "The Universities": (
        "How the university colleges were founded in the nineteenth century and joined in the University of Wales.",
        "Sut y sefydlwyd y colegau prifysgol yn y bedwaredd ganrif ar bymtheg a’u huno ym Mhrifysgol Cymru."),
    "The Universities and Colleges of Today": (
        "The universities of Wales as they stand today, with the national conservatoire and the national Welsh-medium body; "
        "the older universities also appear in the founding story above.",
        "Prifysgolion Cymru fel y maent heddiw, gyda’r conservatoire cenedlaethol a’r corff cenedlaethol addysg Gymraeg; "
        "mae’r prifysgolion hŷn hefyd yn hanes y sefydlu uchod."),
}
# (review list 9, no. 210) these two are not universities: a small label on the card says what they are
LABELS = {
    "place-royal-welsh-college-of-music-and-drama.html": ("Specialist college: the national conservatoire",
                                                          "Coleg arbenigol: y conservatoire cenedlaethol"),
    "place-coleg-cymraeg-cenedlaethol.html": ("National Welsh-medium body, working with the universities",
                                              "Corff cenedlaethol addysg Gymraeg, yn gweithio gyda’r prifysgolion"),
}


def _card(href):
    bi, PX = g["bi"], g["PX"]
    if href in OTHER:
        ten, tcy, den, dcy, era = OTHER[href]
    else:
        p = g["PLACE"][href[6:-5]]
        ten, tcy, den, dcy, era = p["en"], p["cy"], p.get("dEn", ""), p.get("dCy", ""), p["era"]
    lab = f'<p class="visit-status"><b>{bi(*LABELS[href])}</b></p>' if href in LABELS else ""
    return (f'<a class="s-card rv" href="{href}" data-era="{era}"><span class="art">{PX.card_img(href, era) or ""}</span>'
            f'<div class="txt"><h3>{bi(ten, tcy)}</h3>{lab}<p>{bi(den, dcy)}</p></div></a>')


def page():
    bi, section = g["bi"], g["section"]
    main = g["hero"]("industrial", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-places.html">{bi("Places", "Lleoedd")}</a>', "book",
                     "Places and Maps", "Lleoedd a Mapiau", "The Universities and Colleges of Wales", "Prifysgolion a Cholegau Cymru",
                     "Every university and college of Wales on the site, from the schools of Illtud and Cadog to Lampeter, Aberystwyth, Cardiff and the colleges of today, each with its full story, pictures and sources.",
                     "Pob prifysgol a choleg yng Nghymru ar y wefan, o ysgolion Illtud a Chadog hyd Lanbedr Pont Steffan, Aberystwyth, Caerdydd a cholegau heddiw, pob un â’i stori lawn, ei lluniau a’i ffynonellau.", art="book")
    for i, (hen, hcy, hrefs) in enumerate(GROUPS):
        hrefs = [h for h in hrefs if h in OTHER or h[6:-5] in g["PLACE"]]
        n = NOTES.get(hen)
        note = f'<p style="color:var(--muted);margin:0 0 1rem">{bi(*n)}</p>' if n else ""
        main += section(f'{note}<div class="s-grid">{"".join(_card(h) for h in hrefs)}</div>', hen, hcy, top=(i == 0))
    if STORY_EN:
        main += section(f'<div class="hub-read" id="read">{g["prose_bi"](STORY_EN, STORY_CY, "story prose")}</div>', "The Story", "Yr Hanes")
    return g["page"]("universities.html", "The Universities and Colleges of Wales · History of Wales",
                     "The universities and colleges of Wales and their history: Illtud’s school, Lampeter, Aberystwyth, Cardiff, Bangor, Swansea, the chapel colleges, Coleg Harlech and more.",
                     main, era="industrial", og_type="website",
                     ld=g["RP"].ld_article("The Universities and Colleges of Wales", "The universities and colleges of Wales and their history"),
                     track="page:universities")
