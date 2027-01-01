"""Cathedrals, Abbeys and Churches, Eglwysi Cadeiriol, Abatai ac Eglwysi: the section page (Ifan, 28 November 2026:
"Yes Add - Cathedrals Abbeys and churches", title "Cathedrals Abbeys and Churches"; comma added after the site review, 4 Dec 2026). Hub rule: the cards at the
top, a flowing story below. The page is churches.html (/en/churches, /cy/churches), in the Menu under Places and Maps.
Add each new cathedral, abbey, priory or church page to GROUPS as it goes on (notes/cathedrals-abbeys-todo.md).
Every claim in the story carries a [[cite:...]] key that already exists in src/cites.py (or the files it gathers)."""

g = {}


def setup(glob):
    g.update(glob)


# (heading EN, heading CY, [page, ...]); a "place-<id>" page takes its name, age and line from src/data.py
GROUPS = [
    ("Cathedrals", "Eglwysi Cadeiriol", ["place-stdavids.html", "place-llandaf.html", "place-llanelwy.html", "place-bangor.html",
                                         "place-brecon-cathedral.html", "place-newport-cathedral.html",
                                         "place-cardiff-rc-cathedral.html", "place-wrexham-rc-cathedral.html",
                                         "place-swansea-rc-cathedral.html"]),
    ("Abbeys", "Abatai", ["place-strataflorida.html", "place-tintern.html", "place-vallecrucis.html", "place-neathabbey.html",
                          "place-margam.html", "place-basingwerk.html", "place-cymer.html", "place-cwmhir.html", "place-talley.html",
                          "place-st-dogmaels-abbey.html", "place-enlli.html",
                          "place-whitland-abbey.html", "place-strata-marcella.html",
                          "place-aberconwy-abbey.html", "place-llantarnam-abbey.html",
                          "place-caldey-island.html", "place-llanllugan-llanllyr.html",
                          "place-beddgelert-priory.html", "place-ynys-seiriol.html"]),
    ("Priories", "Priordai", ["place-ewenny-priory.html", "place-llanthony.html", "place-penmon.html",
                              "place-abergavenny-priory.html", "place-usk-priory.html", "place-monmouth-priory.html",
                              "place-haverfordwest-priory.html", "place-llangennith-priory.html", "place-carmarthen-priory.html", "place-friaries-of-wales.html"]),
    ("Churches and Chapels", "Eglwysi a Chapeli", ["place-stilltud-church.html", "place-llanbedr-mynydd.html", "story-first-home.html", "story-old-churches.html", "story-chapels.html"]),
]

STORY_EN = [
    "## The Oldest Church in Britain",
    "The story of the churches of Wales is the story of the oldest Christian people in Britain. In the Welsh tradition "
    "Lleurwg, king of the Britons in the second century, asked Rome for teachers of the faith, and Elfan, Medwy, Dyfan and "
    "Ffagan came; an old Welsh chronicle says that Lleurwg raised a church at Llandaf, the first of the churches of the "
    "Cymry (the Welsh), and old churches of three of those four teachers still stand near Llandaf.[[cite:g80-lbs-lucius]] "
    "Long before the Saxons were Christian, the Britons of the west had their bishops, their schools and their saints.",
    "The age of the saints filled the land with churches. Dyfrig, grandson of a king of Ergyng, ordained Samson at the house "
    "of Illtud and ended his days on Ynys Enlli, the island of the saints.[[cite:g28-dyfrig-life]] Teilo of Penally led his "
    "monks to Brittany in the yellow plague and came home again.[[cite:ps-teilo]] Dewi founded his monastery at Mynyw, where "
    "his monks ploughed the fields with their own hands, and his last words, ‘do the small things’, are still the best-known "
    "words of any Welsh saint.[[cite:g11-wade-dewi,g11-rees-dewi]] Every llan on the map of Wales, every Llanddewi, Llandeilo "
    "and Llanilltud, carries the name of one of them.",
    "## The Four Ancient Sees",
    "From those saints grew the four ancient cathedrals of Wales: St Davids in the far west, Llandaf by the Taf, Bangor in "
    "Gwynedd and St Asaph in the north-east. For centuries the bishop of St Davids stood at their head. Gerald of Wales wrote "
    "that until Henry I conquered Wales the Welsh bishops were always consecrated by the bishop of St Davids, and Samuel "
    "Lewis that its bishops kept the power of consecrating the bishops of Llandaf, St Asaph and Bangor until that reign.[[cite:g02-gerald-menevia,f23c-lewis-stdavids]]",
    "These were houses of learning as much as of prayer. Asser of St Davids was called to the court of King Alfred to bring "
    "learning back to Wessex.[[cite:g10-dwb-asser]] At Llandaf, Bishop Bledri the Wise set up schools in every church of "
    "his diocese, and his successor Joseph bade the clergy teach the people to read the scriptures without payment.[[cite:f16b-lewis-llandaf]] "
    "In the twelfth century the Book of Llandaf was written there, holding the Lives of its saints and the charters of the "
    "old kings of Gwent and Ergyng.[[cite:llandav-nlw]]",
    "## The Great Pilgrimages",
    "The shrines of the saints drew pilgrims from across Europe. In the twelfth century Pope Calixtus II held that two "
    "pilgrimages to St Davids were worth one to Rome, and three one to Jerusalem.[[cite:g29-stdavids-shrine]] Kings came "
    "with the poor: William the Conqueror, Henry II and Edward I all prayed at the shrine of Dewi.[[cite:f23c-lewis-stdavids]] "
    "The great churches that stand today were built from the gifts the pilgrims left, among them Peter de Leia’s nave at St "
    "Davids, begun in 1180, and Bishop Urban’s church at Llandaf, begun in 1120.[[cite:sdc-cadw-full,lld-cadw-full]]",
    "## The White Monks",
    "In the same century a new order came to Wales, the Cistercians, the ‘white monks’ in their habits of undyed wool, who "
    "sought out places far from other men.[[cite:g78-lloyd2-cistercians]] Tintern, founded on 9 May 1131, was the first "
    "Cistercian house in Wales.[[cite:g04-cadw-tintern]] Soon the Welsh princes took the white monks to their hearts. The Lord "
    "Rhys made Strata Florida his own, and it became the burial place of his sons and grandsons; there Llywelyn the Great "
    "gathered the lords of Wales in 1238 to swear loyalty to his son Dafydd, and there, most likely, the royal annals were "
    "written.[[cite:g07-cadw-strata]] Cwm Hir was restored in 1176, Cymer founded from it at the meeting of the Mawddach and "
    "the Wnion, and on 28 January 1201 Madog ap Gruffydd brought monks to Glyn y Groes, Valle Crucis, named after the pillar "
    "of King Elisedd.[[cite:g78-lloyd2-cistercians]] Valle Crucis was praised by the poets for its hospitality, and when the "
    "abbeys were closed only Tintern was richer.[[cite:g70-cadw-vallecrucis]]",
    "The abbeys were the guardians of the Welsh past. A chronicle compiled at Whitland Abbey in the late thirteenth century, "
    "the Cronica de Wallia, records the years from 1190 to 1266.[[cite:g10-mw-whitland]] In the abbeys the princes were "
    "buried, the poets were welcomed and the books of Wales were copied and kept.",
    "## Fall and Rising Again",
    "The Dissolution brought the abbeys down. Tintern closed on 8 September 1536, and the roofs of the white monks’ churches "
    "fell in across Wales.[[cite:g04-cadw-tintern]] The cathedrals survived, though often in a sorry state. At Llandaf the "
    "south-west tower fell through the roof of the nave in 1722, and for a century services were held in a temple built "
    "inside the ruins, until John Prichard, the son of one of its vicars choral, rebuilt it.[[cite:lld-cadw-full]] At St "
    "Davids Sir George Gilbert Scott strengthened Peter de Leia’s nave between 1862 and 1878.[[cite:sdc-cadw-full]] In 1941 a "
    "land-mine tore the roofs off Llandaf, and again it rose, crowned by Epstein’s Christ in Majesty.[[cite:g80-llandaff-blitz]]",
    "## What You Will Find Here",
    "On this page I am gathering every cathedral, abbey, priory and great church of Wales, each with its own full story, "
    "its pictures and its sources. The cathedrals come first, then the abbeys and priories, and then the old parish churches "
    "and chapels where the faith of the Cymry was kept from one generation to the next. Pick a card above to begin.",
]

STORY_CY = [
    "## Yr Eglwys Hynaf ym Mhrydain",
    "Hanes eglwysi Cymru yw hanes y bobl Gristnogol hynaf ym Mhrydain. Yn y traddodiad Cymreig gofynnodd Lleurwg, brenin y "
    "Brythoniaid yn yr ail ganrif, i Rufain am athrawon y ffydd, a daeth Elfan, Medwy, Dyfan a Ffagan; dywed hen gronicl "
    "Cymraeg i Leurwg godi eglwys yn Llandaf, y gyntaf o eglwysi’r Cymry, ac mae hen eglwysi tri o’r pedwar athro hynny’n "
    "dal i sefyll ger Llandaf.[[cite:g80-lbs-lucius]] Ymhell cyn i’r Saeson fod yn Gristnogion, roedd gan Frythoniaid y "
    "gorllewin eu hesgobion, eu hysgolion a’u saint.",
    "Llanwodd oes y saint y wlad ag eglwysi. Ordeiniodd Dyfrig, ŵyr i frenin Ergyng, Samson yn nhŷ Illtud a gorffen ei "
    "ddyddiau ar Ynys Enlli, ynys y saint.[[cite:g28-dyfrig-life]] Arweiniodd Teilo o Benalun ei fynachod i Lydaw yn y fad "
    "felen a dod adref eto.[[cite:ps-teilo]] Sefydlodd Dewi ei fynachlog ym Mynyw, lle’r arddai ei fynachod y caeau â’u "
    "dwylo eu hunain, a’i eiriau olaf, ‘gwnewch y pethau bychain’, yw geiriau enwocaf unrhyw sant Cymreig o hyd.[[cite:g11-wade-dewi,g11-rees-dewi]] "
    "Mae pob llan ar fap Cymru, pob Llanddewi, Llandeilo a Llanilltud, yn dwyn enw un ohonynt.",
    "## Y Pedair Hen Esgobaeth",
    "O’r saint hynny y tyfodd pedair hen eglwys gadeiriol Cymru: Tyddewi yn y gorllewin pell, Llandaf wrth y Taf, Bangor yng "
    "Ngwynedd a Llanelwy yn y gogledd-ddwyrain. Am ganrifoedd esgob Tyddewi oedd ar eu pen. Ysgrifennodd Gerallt Gymro mai "
    "esgob Tyddewi a gysegrai esgobion Cymru bob amser hyd nes i Harri I oresgyn Cymru, a Samuel Lewis i’w esgobion gadw’r "
    "hawl i gysegru esgobion Llandaf, Llanelwy a Bangor hyd y teyrnasiad hwnnw.[[cite:g02-gerald-menevia,f23c-lewis-stdavids]]",
    "Tai dysg oedd y rhain gymaint â thai gweddi. Galwyd Asser o Dyddewi i lys y Brenin Alfred i ddod â dysg yn ôl i "
    "Wessex.[[cite:g10-dwb-asser]] Yn Llandaf sefydlodd yr Esgob Bledri Ddoeth ysgolion ym mhob eglwys yn ei esgobaeth, a "
    "gorchmynnodd ei olynydd Joseff i’r clerigwyr ddysgu’r bobl i ddarllen yr ysgrythurau heb dâl.[[cite:f16b-lewis-llandaf]] "
    "Yn y ddeuddegfed ganrif ysgrifennwyd Llyfr Llandaf yno, yn dal Bucheddau ei saint a siarteri hen frenhinoedd Gwent ac "
    "Ergyng.[[cite:llandav-nlw]]",
    "## Y Pererindodau Mawr",
    "Denodd creirfeydd y saint bererinion o bob rhan o Ewrop. Yn y ddeuddegfed ganrif daliai’r Pab Calistus II fod dwy "
    "bererindod i Dyddewi gystal ag un i Rufain, a thair gystal ag un i Jeriwsalem.[[cite:g29-stdavids-shrine]] Daeth "
    "brenhinoedd gyda’r tlodion: gweddïodd Gwilym Goncwerwr, Harri II ac Edward I i gyd wrth greirfa Dewi.[[cite:f23c-lewis-stdavids]] "
    "Codwyd yr eglwysi mawr sy’n sefyll heddiw o’r rhoddion a adawodd y pererinion, yn eu plith corff eglwys Peter de Leia "
    "yn Nhyddewi, a ddechreuwyd yn 1180, ac eglwys yr Esgob Urban yn Llandaf, a ddechreuwyd yn 1120.[[cite:sdc-cadw-full,lld-cadw-full]]",
    "## Y Mynachod Gwyn",
    "Yn yr un ganrif daeth urdd newydd i Gymru, y Sistersiaid, y ‘mynachod gwyn’ yn eu gwisgoedd o wlân heb ei liwio, a "
    "geisiai leoedd ymhell oddi wrth ddynion eraill.[[cite:g78-lloyd2-cistercians]] Tyndyrn, a sefydlwyd ar 9 Mai 1131, oedd "
    "tŷ Sistersaidd cyntaf Cymru.[[cite:g04-cadw-tintern]] Cyn hir cymerodd tywysogion Cymru’r mynachod gwyn i’w calonnau. "
    "Gwnaeth yr Arglwydd Rhys Ystrad Fflur yn eiddo iddo’i hun, a daeth yn fan claddu ei feibion a’i wyrion; yno y galwodd "
    "Llywelyn Fawr arglwyddi Cymru ynghyd yn 1238 i dyngu teyrngarwch i’w fab Dafydd, ac yno, yn ôl pob tebyg, yr "
    "ysgrifennwyd y cronicl brenhinol.[[cite:g07-cadw-strata]] Adferwyd Cwm Hir yn 1176, sefydlwyd Cymer ohono lle cwrdd "
    "Mawddach a Wnion, ac ar 28 Ionawr 1201 dygodd Madog ap Gruffudd fynachod i Lyn y Groes, a enwyd ar ôl colofn y Brenin "
    "Elisedd.[[cite:g78-lloyd2-cistercians]] Canmolwyd Glyn y Groes gan y beirdd am ei lletygarwch, a phan gaewyd yr abatai "
    "dim ond Tyndyrn oedd yn gyfoethocach.[[cite:g70-cadw-vallecrucis]]",
    "Yr abatai oedd ceidwaid gorffennol Cymru. Mae cronicl a luniwyd yn Abaty Hendy-gwyn ar ddiwedd y drydedd ganrif ar "
    "ddeg, y Cronica de Wallia, yn cofnodi’r blynyddoedd o 1190 hyd 1266.[[cite:g10-mw-whitland]] Yn yr abatai y claddwyd "
    "y tywysogion, y croesawyd y beirdd ac y copïwyd ac y cadwyd llyfrau Cymru.",
    "## Cwympo a Chodi Eto",
    "Daeth y Diddymu â’r abatai i lawr. Caeodd Tyndyrn ar 8 Medi 1536, a syrthiodd toeau eglwysi’r mynachod gwyn ar draws "
    "Cymru.[[cite:g04-cadw-tintern]] Goroesodd yr eglwysi cadeiriol, er yn aml mewn cyflwr truenus. Yn Llandaf syrthiodd y "
    "tŵr de-orllewinol drwy do corff yr eglwys yn 1722, ac am ganrif cynhaliwyd gwasanaethau mewn teml a godwyd y tu mewn "
    "i’r adfeilion, nes i John Prichard, mab un o’i ficeriaid corawl, ei hailgodi.[[cite:lld-cadw-full]] Yn Nhyddewi "
    "cryfhaodd Syr George Gilbert Scott gorff eglwys Peter de Leia rhwng 1862 a 1878.[[cite:sdc-cadw-full]] Yn 1941 rhwygodd "
    "ffrwydryn tir y toeau oddi ar Landaf, a chododd eto, wedi’i choroni â Christ mewn Mawrhydi gan Epstein.[[cite:g80-llandaff-blitz]]",
    "## Beth Sydd Yma",
    "Ar y dudalen hon rwy’n casglu pob eglwys gadeiriol, abaty, priordy ac eglwys fawr yng Nghymru, pob un â’i stori lawn "
    "ei hun, ei lluniau a’i ffynonellau. Daw’r eglwysi cadeiriol yn gyntaf, yna’r abatai a’r priordai, ac yna’r hen eglwysi "
    "plwyf a’r capeli lle cadwyd ffydd y Cymry o un genhedlaeth i’r llall. Dewiswch gerdyn uchod i ddechrau.",
]


def _card(href):
    bi, e, PX = g["bi"], g["e"], g["PX"]
    if href.startswith("place-"):
        p = g["PLACE"][href[6:-5]]
        t, d, era = (p["en"], p["cy"]), (p.get("dEn", ""), p.get("dCy", "")), p["era"]
    else:
        s = {x["id"]: x for x in g["F"].STORIES}[href[6:-5]]
        t, d, era = (s["en"], s["cy"]), (s["sumEn"], s["sumCy"]), s["era"]
    return (f'<a class="s-card rv" href="{href}" data-era="{era}"><span class="art">{PX.card_img(href, era) or ""}</span>'
            f'<div class="txt"><h3>{bi(*t)}</h3><p>{bi(*d)}</p></div></a>')


def page():
    bi, section = g["bi"], g["section"]
    main = g["hero"]("medieval", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-places.html">{bi("Places", "Lleoedd")}</a>', "book",
                     "Places and Maps", "Lleoedd a Mapiau",
                     "Cathedrals, Abbeys and Churches", "Eglwysi Cadeiriol, Abatai ac Eglwysi",
                     "The holy places of the oldest Christian people in Britain: the cathedrals of the saints, the abbeys of the white monks, and the old churches of Wales.",
                     "Lleoedd sanctaidd y bobl Gristnogol hynaf ym Mhrydain: eglwysi cadeiriol y saint, abatai’r mynachod gwyn, a hen eglwysi Cymru.", art="cross")
    for i, (hen, hcy, hrefs) in enumerate(GROUPS):
        main += section(f'<div class="s-grid">{"".join(_card(h) for h in hrefs)}</div>', hen, hcy, top=(i == 0))
    main += section(f'<div class="hub-read" id="read">{g["prose_bi"](STORY_EN, STORY_CY, "story prose")}</div>', "The Story", "Yr Hanes")
    return g["page"]("churches.html", "Welsh Cathedrals, Abbeys and Churches · History of Wales",
                     "Every cathedral, abbey, priory and great church of Wales, from St Davids and Llandaf to Tintern and Strata Florida, each with its full story, pictures and sources.",
                     main, era="medieval", og_type="website",
                     ld=g["RP"].ld_article("Cathedrals, Abbeys and Churches", "The cathedrals, abbeys, priories and churches of Wales"),
                     track="page:churches")
