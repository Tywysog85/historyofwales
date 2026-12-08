"""Caerau Hillfort: Six Thousand Years on a Hill in West Cardiff, a ten-minute long read
(story-caerau-hillfort.html, /en/long-reads/caerau-hillfort, /cy/erthyglau/bryngaer-caerau).

Read for this page: the CAER Heritage pages (caerheritage.org: About us, Neolithic, Iron Age, Roman period, Medieval),
Cadw's listed building report 13406 (St Mary's church), Davis and Sharples in the Antiquaries Journal 97 (2017, abstract
on Cambridge Core), Wessex Archaeology's Time Team report, Wheeler in the Journal of Roman Studies 11 (1921, first page),
Roman-Britain.co.uk on the Ely villa, Archaeology magazine (2019) and the PA report of 22 June 2023. Cardiff University
press releases (2013, 2015, 2019, 2021), the Coflein record NPRN 94517 and the Heritage Fund release were seen through
search summaries only (the pages are blocked from the cloud). Facts in my own words.
Not used (unconfirmed or conflicting): the year St Mary's closed; the Friends of St Mary's; the count of roundhouses in
2013 (three in the first release, five in later ones); "a hundred years of use" for the enclosure; any ranking of size
beyond Coflein's "third largest in Glamorgan".
House rules (EDITORIAL.md): proud; voice "I"; Britons and Silures; English place names (Cardiff, Ely); miles.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_C = "https://creativecommons.org/"
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "ch-fort": _f("Caerau Fort and St. Mary's - geograph.org.uk - 2435273.jpg", "Gareth James", _SA2,
        "Caerau hillfort and the ruined church of St Mary, on the hill above Ely in west Cardiff",
        "Bryngaer Caerau ac adfail eglwys y Santes Fair, ar y bryn uwchben Trelái yng ngorllewin Caerdydd", 2816, 2112),
    "ch-meadow": _f("Meadow at Caerau hillfort - geograph.org.uk - 5768219.jpg", "Alan Hughes", _SA2,
        "A meadow inside Caerau hillfort: under this grass lie the ditches of an enclosure dug about 3600 BC",
        "Dôl o fewn bryngaer Caerau: dan y glaswellt hwn mae ffosydd lloc a gloddiwyd tua 3600 CC", 3264, 2448),
    "ch-round": _f("Castell Henllys Reconstructed Roundhouse - geograph.org.uk - 6740800.jpg", "Sandy Gerrard", _SA2,
        "A roundhouse rebuilt at Castell Henllys in Pembrokeshire: the homes of the Silures inside Caerau were of this kind",
        "Tŷ crwn a ailgodwyd yng Nghastell Henllys yn Sir Benfro: o’r math hwn oedd cartrefi’r Silwriaid o fewn Caerau", 1600, 1059),
    "ch-church": _f("St Mary the Virgin Church, Caerau, Sep 2023 01.jpg", "Dominic Nelson", _SA4,
        "The ruined church of St Mary the Virgin, Caerau, in September 2023: its west tower still stands inside the ramparts",
        "Adfail eglwys y Santes Fair Forwyn, Caerau, ym Medi 2023: mae ei thŵr gorllewinol yn dal i sefyll o fewn y rhagfuriau", 6000, 4000),
    "ch-bank": _f("Embankment of the Iron Age fort, Caerau, Cardiff.jpg", "John Lord", _SA2,
        "One of the great banks of the Iron Age fort at Caerau, now under trees",
        "Un o gloddiau mawr y gaer o Oes yr Haearn yng Nghaerau, dan goed heddiw", 3296, 2472),
}

_ABOUT = "https://caerheritage.org/about-us"
_NEO = "https://caerheritage.org/neolithic"
_IRON = "https://caerheritage.org/iron-age"
_ROM = "https://caerheritage.org/roman-period"
_MED = "https://caerheritage.org/medieval-period"
_COF = "https://coflein.gov.uk/en/site/94517"
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13406"
_ANTIQ = "https://www.cambridge.org/core/product/3B31FA1AC027580F4EF3882E57D9ED0A"
_CU13 = "https://www.cardiff.ac.uk/news/view/36736-revealing-cardiffs-hidden-powerhouse"
_CU15 = "https://www.cardiff.ac.uk/news/view/125376-most-compelling-evidence-yet-of-cardiffs-6,000-year-old-origins"
_CU19 = "https://www.cardiff.ac.uk/news/view/1463026-1.65m-community-project-to-reveal-6,000-year-old-hidden-historic-site-in-cardiff"
_CU21 = "https://www.cardiff.ac.uk/news/view/2571756-new-heritage-centre-showcases-6,000-years-of-west-cardiff-history"
_WESSEX = "https://www.wessexarch.co.uk/our-work/caerau"
_ARCH = "https://archaeology.org/?p=8585"
_PA = "https://uk.news.yahoo.com/oldest-house-cardiff-excavated-under-093304476.html"
_WHEEL = "https://www.cambridge.org/core/journals/journal-of-roman-studies/article/roman-fortified-house-near-cardiff/5742F6EDF621C0AE42545074F1A397EF"
_RBV = "https://www.roman-britain.co.uk/places/cardiff-roman-villa"

_K = "lr-ch-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(k if k in _OWN else _K + k for k in keys) + "]]"


_OWN = {"b3a-tac12-silures", "b3a-guest-silures", "g43-ggat-cardiffcastle"}

CITES = dict([
    _src("about", "CAER Heritage, About us", "CAER Heritage, Amdanom ni",
         "About us", "CAER Heritage (Action in Caerau and Ely with Cardiff University)",
         "CAER Heritage (Action in Caerau and Ely gyda Phrifysgol Caerdydd)",
         "The CAER Heritage project was established in 2011 by Action in Caerau and Ely (ACE), Cardiff University, local schools, residents and community groups, working at Caerau Hillfort and Trelai Park in west Cardiff; Time Team dug in 2012; a dig across the hillfort ramparts in June and July 2019; the Heritage Centre on Church Road, Caerau, opened in 2021; geophysics and digs in Trelai Park began in summer 2022; the project actively involves community members in co-producing research.",
         "Sefydlwyd prosiect CAER Heritage yn 2011 gan Action in Caerau and Ely (ACE), Prifysgol Caerdydd, ysgolion lleol, trigolion a grwpiau cymunedol, yn gweithio ym Mryngaer Caerau a Pharc Trelái yng ngorllewin Caerdydd; cloddiodd Time Team yn 2012; cloddiad ar draws rhagfuriau’r fryngaer ym Mehefin a Gorffennaf 2019; agorodd y Ganolfan Dreftadaeth ar Heol yr Eglwys, Caerau, yn 2021; dechreuodd geoffiseg a chloddio ym Mharc Trelái yn haf 2022; mae’r prosiect yn cynnwys aelodau’r gymuned yn y gwaith ymchwil.",
         _ABOUT),
    _src("neo", "CAER Heritage, Neolithic", "CAER Heritage, Neolithig",
         "Neolithic", "CAER Heritage", "CAER Heritage",
         "The causewayed enclosure at Caerau was built about 3600 BC, the earliest evidence of organised human activity there and ‘600 years older than Stonehenge’; it is made of short segments of ditch dug in rings around the hilltop; such places were probably used for gatherings, worship, festivals or trade, and people from across the Cardiff area would have come together to build it with stone tools.",
         "Codwyd y lloc sarnog yng Nghaerau tua 3600 CC, y dystiolaeth gynharaf o weithgarwch trefnus yno a ‘600 mlynedd yn hŷn na Chôr y Cewri’; fe’i gwnaed o ddarnau byr o ffos a gloddiwyd yn gylchoedd o amgylch pen y bryn; mae’n debyg y defnyddid lleoedd fel hyn i ymgynnull, i addoli, i wledda neu i fasnachu, a byddai pobl o bob rhan o ardal Caerdydd wedi dod ynghyd i’w godi ag offer carreg.",
         _NEO),
    _src("iron", "CAER Heritage, Iron Age", "CAER Heritage, Oes yr Haearn",
         "Iron Age", "CAER Heritage", "CAER Heritage",
         "About 600 BC the whole hill was enclosed by a timber fence; about 400 BC this was replaced by a timber-fronted earth rampart, and two more ramparts were added later; the inside was crowded with roundhouses and square storehouses, probably raised granaries; perhaps 100 to 200 people lived there, in a major settlement controlling the Cardiff region; the roundhouses had a ring ditch, a doorway facing south-east, posts about a metre high joined by wattle hurdles and daubed, and a cone-shaped thatched roof.",
         "Tua 600 CC caewyd y bryn cyfan gan ffens bren; tua 400 CC rhoddwyd rhagfur pridd â wyneb pren yn ei lle, ac ychwanegwyd dau ragfur arall yn ddiweddarach; roedd y tu mewn yn llawn tai crwn a storfeydd sgwâr, ysguboriau ar bolion mae’n debyg; efallai fod 100 i 200 o bobl yn byw yno, mewn anheddiad mawr a reolai ardal Caerdydd; roedd gan y tai crwn ffos gylch, drws yn wynebu’r de-ddwyrain, pyst tua metr o uchder wedi’u huno â phlethwaith a’u dwbio, a tho gwellt ar ffurf côn.",
         _IRON),
    _src("roman", "CAER Heritage, Roman period", "CAER Heritage, y cyfnod Rhufeinig",
         "Roman period", "CAER Heritage", "CAER Heritage",
         "Rome conquered south-east Wales in AD 73 or 74; by about AD 120 the land was largely at peace and ruled through local self-government, so long as taxes were paid; digs inside the hillfort found features from the first to the late fourth century AD, including a midden built up over a cobbled yard on the south side, with pottery of several centuries, and a possible rectangular building beside it; the Ely villa in Trelai Park, in sight of the hilltop, was in use at the same time, probably by descendants of a leading family of the late Iron Age; Roman rule ended in AD 410.",
         "Gorchfygodd Rhufain dde-ddwyrain Cymru yn 73 neu 74 OC; erbyn tua 120 OC roedd y wlad yn heddychlon gan mwyaf ac yn cael ei llywodraethu’n lleol, cyhyd ag y telid y trethi; cafodd cloddiadau o fewn y fryngaer olion o’r ganrif gyntaf hyd ddiwedd y bedwaredd ganrif OC, gan gynnwys tomen sbwriel a gododd dros fuarth cobls ar yr ochr ddeheuol, â chrochenwaith sawl canrif, ac adeilad petryal posibl wrth ei hymyl; roedd fila Trelái ym Mharc Trelái, o fewn golwg i ben y bryn, yn cael ei defnyddio yr un pryd, gan ddisgynyddion un o deuluoedd blaenllaw diwedd Oes yr Haearn mae’n debyg; daeth rheolaeth Rhufain i ben yn 410 OC.",
         _ROM),
    _src("med", "CAER Heritage, Medieval", "CAER Heritage, yr Oesoedd Canol",
         "Medieval period", "CAER Heritage", "CAER Heritage",
         "A corn-drying oven at Caerau dates from about AD 500; the ringwork castle inside the hillfort was probably founded in the late eleventh century by an Anglo-Norman lord, one of a ring of such sites around Cardiff; St Mary’s church on top of the hillfort was probably founded with it; conservation work on the church was done with the Society for the Protection of Ancient Buildings (SPAB) in summer 2022.",
         "Mae odyn sychu ŷd yng Nghaerau yn dyddio o tua 500 OC; mae’n debyg i’r castell cylchfur o fewn y fryngaer gael ei sefydlu ddiwedd yr unfed ganrif ar ddeg gan arglwydd Eingl-Normanaidd, un o gylch o safleoedd tebyg o amgylch Caerdydd; mae’n debyg i eglwys y Santes Fair ar ben y fryngaer gael ei sefydlu gydag ef; gwnaed gwaith cadwraeth ar yr eglwys gyda’r Society for the Protection of Ancient Buildings (SPAB) yn haf 2022.",
         _MED),
    _src("cof", "Coflein, Caerau Hillfort", "Coflein, Bryngaer Caerau",
         "Caerau Hillfort; Caerau Camp; Caerau Ely (NPRN 94517)", "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
         "Comisiwn Brenhinol Henebion Cymru, Coflein",
         "A scheduled ancient monument: a triangular enclosed area of 5.1 hectares, about 400 metres east to west and 250 metres across at its base, at the western tip of a long ridge; three earthwork ramparts with ditches, mostly wooded, with pasture inside; the third largest Iron Age hillfort in Glamorgan; a lidar survey of 2011 showed the triangular inside and the steep north and south slopes, each defended by three massive ramparts; within it a medieval church and ringwork. (Seen through a search summary: the page is blocked from the cloud.)",
         "Heneb gofrestredig: lloc trionglog o 5.1 hectar, tua 400 metr o’r dwyrain i’r gorllewin a 250 metr ar draws ei waelod, ar ben gorllewinol cefnen hir; tri rhagfur pridd â ffosydd, coediog gan mwyaf, â phorfa y tu mewn; y drydedd fryngaer fwyaf o Oes yr Haearn ym Morgannwg; dangosodd arolwg lidar yn 2011 y tu mewn trionglog a’r llethrau serth i’r gogledd a’r de, pob un wedi’i amddiffyn gan dri rhagfur anferth; o’i mewn eglwys a chylchfur canoloesol.",
         _COF),
    _src("cadw", "Cadw, St Mary’s Church, Caerau", "Cadw, Eglwys y Santes Fair, Caerau",
         "Church of St Mary, Caerau (listed building 13406)", "Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig",
         "Grade II, designated 8 August 1980; in the north-east corner of Caerau Camp hillfort; the present building is said to date from the thirteenth century; restored about 1885 by John Prichard, Llandaff diocesan architect, who rebuilt the chancel; a vestry added about 1920; once in an oval churchyard; now largely ruined and unroofed, with only the west tower nearly complete; listed as an important medieval site within the ringwork of Caerau Camp.",
         "Gradd II, dynodwyd 8 Awst 1980; yng nghornel ogledd-ddwyreiniol bryngaer Caerau Camp; dywedir bod yr adeilad presennol yn dyddio o’r drydedd ganrif ar ddeg; adferwyd tua 1885 gan John Prichard, pensaer esgobaeth Llandaf, a ailgododd y gangell; ychwanegwyd festri tua 1920; bu unwaith mewn mynwent hirgron; yn adfail heb do bellach, a dim ond y tŵr gorllewinol bron yn gyflawn; fe’i rhestrwyd fel safle canoloesol pwysig o fewn cylchfur Caerau Camp.",
         _CADW),
    _src("antiq", "Davis and Sharples, Antiquaries Journal (2017)", "Davis a Sharples, Antiquaries Journal (2017)",
         "Early Neolithic enclosures in Wales: a review of the evidence in light of recent discoveries at Caerau, Cardiff",
         "Oliver Davis and Niall Sharples, The Antiquaries Journal 97 (2017), pp. 1–26",
         "Oliver Davis a Niall Sharples, The Antiquaries Journal 97 (2017), tt. 1–26",
         "Work at the Iron Age hillfort of Caerau, Cardiff, confirmed a large Early Neolithic causewayed enclosure; before it only two Welsh enclosures, Banc Du in Pembrokeshire and Womaston in Powys, had been confirmed as Neolithic, and both gave very little material; the Caerau ditches gave a large collection of bowl pottery, comparable with the best-known enclosures in England, and ten radiocarbon dates.",
         "Cadarnhaodd y gwaith ym mryngaer Caerau, Caerdydd, o Oes yr Haearn, lloc sarnog mawr o ddechrau’r Oes Neolithig; cyn hynny dim ond dau loc yng Nghymru, Banc Du yn Sir Benfro a Womaston ym Mhowys, a gadarnhawyd yn Neolithig, a phrin iawn oedd y deunydd o’r ddau; rhoddodd ffosydd Caerau gasgliad mawr o grochenwaith powlen, i’w gymharu â’r llociau enwocaf yn Lloegr, a deg dyddiad radiocarbon.",
         _ANTIQ),
    _src("cu13", "Cardiff University (2013)", "Prifysgol Caerdydd (2013)",
         "Revealing Cardiff’s hidden powerhouse", "Cardiff University, news, 24 July 2013", "Prifysgol Caerdydd, newyddion, 24 Gorffennaf 2013",
         "The community dig of July 2013 found Iron Age roundhouses and a stone-built path running round the edge of the hillfort; the results suggested that Caerau was the political and power centre of the whole Cardiff region, and that people lived there until at least the third century AD; no archaeologist had explored the hillfort before. (Seen through a search summary.)",
         "Cafodd cloddiad cymunedol Gorffennaf 2013 dai crwn o Oes yr Haearn a llwybr carreg yn rhedeg o amgylch ymyl y fryngaer; awgrymai’r canlyniadau mai Caerau oedd canolfan wleidyddol a grym holl ardal Caerdydd, a bod pobl yn byw yno hyd y drydedd ganrif OC o leiaf; nid oedd yr un archaeolegydd wedi archwilio’r fryngaer o’r blaen.",
         _CU13),
    _src("cu15", "Cardiff University (2015)", "Prifysgol Caerdydd (2015)",
         "Most compelling evidence yet of Cardiff’s 6,000-year-old origins", "Cardiff University, news, 27 July 2015",
         "Prifysgol Caerdydd, newyddion, 27 Gorffennaf 2015",
         "A four-week dig at Caerau Hillfort on the western edge of Cardiff revealed a huge Neolithic causewayed enclosure, a monument of which only a handful are known in Wales; the site is more than 3 hectares; it gave the largest collection of early Neolithic pottery ever found in Wales, with polished stone axes, flint tools, animal bones and a Roman brooch. (Seen through a search summary.)",
         "Datgelodd cloddiad pedair wythnos ym Mryngaer Caerau ar ymyl orllewinol Caerdydd lloc sarnog Neolithig anferth, heneb na wyddys ond am lond llaw ohonynt yng Nghymru; mae’r safle dros 3 hectar; rhoddodd y casgliad mwyaf o grochenwaith Neolithig cynnar a gafwyd erioed yng Nghymru, gyda bwyeill carreg caboledig, offer fflint, esgyrn anifeiliaid a thlws Rhufeinig.",
         _CU15),
    _src("cu19", "Cardiff University (2019)", "Prifysgol Caerdydd (2019)",
         "£1.65m community project to reveal 6,000-year-old ‘hidden’ historic site in Cardiff", "Cardiff University, news, 22 March 2019",
         "Prifysgol Caerdydd, newyddion, 22 Mawrth 2019",
         "The National Lottery Heritage Fund gave £829,000 to the Hidden Hillfort project of CAER Heritage, a project costing £1.65m in all, launched in April 2019. (Seen through a search summary.)",
         "Rhoddodd Cronfa Dreftadaeth y Loteri Genedlaethol £829,000 i brosiect Hidden Hillfort CAER Heritage, prosiect gwerth £1.65m i gyd, a lansiwyd yn Ebrill 2019.",
         _CU19),
    _src("cu21", "Cardiff University (2021)", "Prifysgol Caerdydd (2021)",
         "New heritage centre showcases 6,000 years of West Cardiff history", "Cardiff University, news, September 2021",
         "Prifysgol Caerdydd, newyddion, Medi 2021",
         "A new £650,000 community heritage centre, a former gospel hall on Church Road made into a gateway to the hillfort, was opened in late September 2021 with Mark Drakeford, First Minister and Member of the Senedd for Cardiff West; it crowned ten years of community work by the CAER Heritage Project, a partnership of Cardiff University and Action in Caerau and Ely. (Seen through a search summary.)",
         "Agorwyd canolfan dreftadaeth gymunedol newydd gwerth £650,000, hen neuadd efengylaidd ar Heol yr Eglwys a wnaed yn borth i’r fryngaer, ddiwedd Medi 2021 gyda Mark Drakeford, y Prif Weinidog ac Aelod o’r Senedd dros Orllewin Caerdydd; coronodd ddeng mlynedd o waith cymunedol gan brosiect CAER Heritage, partneriaeth rhwng Prifysgol Caerdydd ac Action in Caerau and Ely.",
         _CU21),
    _src("wessex", "Wessex Archaeology, Time Team at Caerau", "Wessex Archaeology, Time Team yng Nghaerau",
         "Caerau, Cardiff, South Wales: archaeological evaluation", "Wessex Archaeology, for Channel 4’s Time Team, broadcast 13 January 2013",
         "Wessex Archaeology, ar gyfer Time Team Channel 4, darlledwyd 13 Ionawr 2013",
         "Time Team’s evaluation of Caerau hillfort found a small pit and post-holes of the late Bronze Age or Iron Age, perhaps part of a roundhouse; two Romano-British enclosures with small-scale iron smithing and a possible four-post building; geophysics showed several possible roundhouses; an old ploughsoil showed that the inside of the fort was farmed in the Middle Ages.",
         "Cafodd gwerthusiad Time Team o fryngaer Caerau bydew bach a thyllau pyst o ddiwedd Oes yr Efydd neu Oes yr Haearn, rhan o dŷ crwn efallai; dau loc Brythonig-Rufeinig â gwaith gof haearn ar raddfa fach ac adeilad pedwar postyn posibl; dangosodd geoffiseg sawl tŷ crwn posibl; dangosodd hen bridd aredig fod tu mewn y gaer wedi’i ffermio yn yr Oesoedd Canol.",
         _WESSEX),
    _src("arch", "Archaeology magazine (2019)", "Cylchgrawn Archaeology (2019)",
         "New Discoveries at Welsh Hillfort", "Archaeology (Archaeological Institute of America), 19 August 2019",
         "Archaeology (Archaeological Institute of America), 19 Awst 2019",
         "Recent digs at Caerau, an Iron Age hillfort on the outskirts of Cardiff where people began living about 600 BC, led by Oliver Davis of Cardiff University, found a glass bead and shale bracelets of the Iron Age and an enamelled Roman brooch.",
         "Cafodd cloddiadau diweddar yng Nghaerau, bryngaer o Oes yr Haearn ar gyrion Caerdydd lle dechreuodd pobl fyw tua 600 CC, dan arweiniad Oliver Davis o Brifysgol Caerdydd, lain wydr a breichledau siâl o Oes yr Haearn a thlws Rhufeinig wedi’i enamlo.",
         _ARCH),
    _src("pa", "PA Media (2023)", "PA Media (2023)",
         "Oldest house in Cardiff excavated under city park", "Bronwen Weatherby, PA Media, 22 June 2023",
         "Bronwen Weatherby, PA Media, 22 Mehefin 2023",
         "A roundhouse found in Trelai Park in 2022, half a mile from Caerau hillfort, was most likely built in the Bronze Age, about 1500 BC; finds include a Bronze Age arrowhead; the Ely Roman villa, uncovered about a century ago, is close by; the dig was run by CAER, Cardiff University and Action in Caerau and Ely with about 100 volunteers and 200 school pupils; Dr Oliver Davis, co-director of CAER Heritage, called it ‘a very rare opportunity for archaeologists’.",
         "Roedd tŷ crwn a gafwyd ym Mharc Trelái yn 2022, hanner milltir o fryngaer Caerau, wedi’i godi yn Oes yr Efydd tua 1500 CC yn fwyaf tebyg; ymhlith y darganfyddiadau mae pen saeth o Oes yr Efydd; mae fila Rufeinig Trelái, a ddatgelwyd tua chanrif yn ôl, gerllaw; trefnwyd y cloddiad gan CAER, Prifysgol Caerdydd ac Action in Caerau and Ely gyda thua 100 o wirfoddolwyr a 200 o ddisgyblion ysgol; galwodd Dr Oliver Davis, cyd-gyfarwyddwr CAER Heritage, ef yn ‘gyfle prin iawn i archaeolegwyr’.",
         _PA),
    _src("wheeler", "Wheeler, Journal of Roman Studies (1921)", "Wheeler, Journal of Roman Studies (1921)",
         "A Roman Fortified House near Cardiff", "R. E. M. Wheeler, The Journal of Roman Studies 11 (1921), pp. 67–85",
         "R. E. M. Wheeler, The Journal of Roman Studies 11 (1921), tt. 67–85",
         "Wheeler’s report of his digging at the Roman house at Ely, west of Cardiff.",
         "Adroddiad Wheeler am ei gloddio yn y tŷ Rhufeinig yn Nhrelái, i’r gorllewin o Gaerdydd.",
         _WHEEL),
    _src("gpc", "Geiriadur Prifysgol Cymru, caer", "Geiriadur Prifysgol Cymru, caer",
         "caer", "Geiriadur Prifysgol Cymru (University of Wales Dictionary of the Welsh Language)",
         "Geiriadur Prifysgol Cymru",
         "caer, feminine noun, plural caerau, caeroedd, ceyrydd: a fort, fortress, enclosed stronghold, castle, citadel, fortified town or city; also a wall or rampart; very common as an element in place names.",
         "caer, enw benywaidd, lluosog caerau, caeroedd, ceyrydd: amddiffynfa, lle cadarn wedi ei amgáu, castell, dinas gadarn neu gaerog; hefyd mur neu ragfur; cyffredin iawn fel elfen mewn enwau lleoedd.",
         "https://geiriadur.ac.uk/gpc/servlet?func=entry&id=18801"),
    _src("rbv", "Roman-Britain.co.uk, Cardiff Roman villa", "Roman-Britain.co.uk, fila Rufeinig Caerdydd",
         "Cardiff Roman Villa", "Roman-Britain.co.uk", "Roman-Britain.co.uk",
         "The villa in Trelai Park, Ely, on the valley floor of the River Ely, was dug by John Storrie in 1894 and by Mortimer Wheeler of the National Museum of Wales in 1922; it was lived in from about AD 120 until after AD 325 (a coin of Constantine I of AD 320–324 was found in it); its main house, about 20 metres by 18 metres, had a veranda on its south front; banks and ditches surrounded it, some perhaps an older Iron Age enclosure; there were abundant traces of iron working; finds included coins, samian ware and pottery mended with rivets.",
         "Cloddiwyd y fila ym Mharc Trelái, ar lawr dyffryn afon Elái, gan John Storrie yn 1894 a chan Mortimer Wheeler o Amgueddfa Genedlaethol Cymru yn 1922; bu pobl yn byw ynddi o tua 120 OC hyd ar ôl 325 OC (cafwyd darn arian Cystennin I o 320–324 OC ynddi); roedd gan ei phrif dŷ, tua 20 metr wrth 18 metr, feranda ar ei du blaen deheuol; roedd cloddiau a ffosydd o’i hamgylch, rhai efallai’n hŷn, o Oes yr Haearn; roedd digonedd o olion gweithio haearn; ymhlith y darganfyddiadau roedd darnau arian, llestri samian a chrochenwaith wedi’i drwsio â rhybedion.",
         _RBV),
])

TITLE = "Caerau Hillfort: Six Thousand Years on a Hill in West Cardiff"
TITLE_CY = "Bryngaer Caerau: Chwe Mil o Flynyddoedd ar Fryn yng Nghaerdydd"

P_EN = [
    "On the western edge of Cardiff, above the houses of Caerau and Ely, a long green hill rises out of the city. Its slopes are wrapped in trees, and under the trees run three great banks of earth, one above the other. On the top, inside the banks, stand the broken walls and the grey tower of a little church. Buses pass below it and children play in its fields, and for years many people in the city hardly knew it was there.",
    "It is one of the most important places in the history of Cardiff. People first gathered on this hill nearly six thousand years ago. The Silures, the Britons of south-east Wales, made it a fortress and a town. Under Rome its people farmed and traded, and after Rome a Norman lord and a medieval parish made it their own. And in our own century the people who live around it, working with archaeologists from Cardiff University, have dug up its story with their own hands. This is that story.",
    "|| What | An Iron Age hillfort with three ramparts, a Neolithic enclosure beneath it, and a medieval castle and church inside",
    "|| When | From about 3600 BC; the fort from about 600 BC; in use through the Roman centuries and after",
    "|| Where | Caerau, west Cardiff, on the hill above Ely and Trelai Park",
    "|| Size | About twelve and a half acres inside the ramparts",
    "|| Dug by | The CAER Heritage Project, founded in 2011: Cardiff University with Action in Caerau and Ely and local people",
    "|| Now | A scheduled monument; the CAER Heritage Centre on Church Road, Caerau",
    "|| How we know | Archaeology: the digs of 2012 to 2023; recorded: Cadw and Coflein",
    "!! ch-fort",
    "## A Hill Above the River Ely",
    "The hill of Caerau stands at the western tip of a long ridge, with the valley of the River Ely below it. Its top is shaped like a triangle, about a quarter of a mile from east to west, and its north and south sides fall away steeply. Round the edge run three banks of earth with ditches between them, each one a rampart built by hand. Today they are mostly under trees, and the fields inside are pasture.[[cite:" + _K + "cof]]",
    "The space inside the ramparts is about twelve and a half acres. The Royal Commission counts Caerau as the third largest hillfort of the Iron Age in all Glamorgan, and it is a scheduled ancient monument, protected by law.[[cite:" + _K + "cof]] In 2011 a lidar survey, which reads the shape of the ground from the air through the trees, showed its triangle and its steep north and south slopes, each guarded by three massive banks.[[cite:" + _K + "cof]]",
    "The name says what the hill is. Caerau means ‘forts’ in Cymraeg (Welsh), the plural of caer, a fort or enclosed stronghold,[[cite:" + _K + "gpc]] and the people who named it knew the banks for what they were long before any archaeologist came. In the north-east corner of the old fort stand the ruins of the church of St Mary, inside a smaller ring of bank and ditch that was once a medieval castle.[[cite:" + _K + "cadw," + _K + "cof]] So one hill holds a Stone Age meeting place, an Iron Age town, a Roman farmstead, a Norman castle and a parish church. Few places in Wales hold so much in so small a space.",
    "Yet until our own century no archaeologist had ever dug inside it.[[cite:" + _K + "cu13]] That changed because of the people who live below it.",
    "## Older than Stonehenge",
    "The first people to leave their mark on the hill came about 3600 BC, in the Neolithic, the age when farming first came to Britain. They dug short lengths of ditch in rings around the hilltop, with gaps of solid ground between them. Archaeologists call a monument of this kind a causewayed enclosure, because of those gaps, or causeways. The one at Caerau is about six hundred years older than Stonehenge.[[cite:" + _K + "neo]]",
    "Nobody lived inside such an enclosure. It was a place to gather: for worship, for feasts, perhaps for trade and for meeting neighbours from far away. To dig its ditches with tools of stone took the work of many hands, and people from across the Cardiff area would have come together to make it.[[cite:" + _K + "neo]] Here, on this hill, the people of the Cardiff area first came together to build something that would outlast them.",
    "!! ch-meadow",
    "The CAER Heritage diggers first found the ditches in 2014. In the summer of 2015 they came back for four weeks and opened them up. The enclosure covers more than seven acres. Out of its ditches came the largest collection of early Neolithic pottery ever found in Wales, with polished stone axes, flint tools and the bones of animals.[[cite:" + _K + "cu15]]",
    "It was a discovery of real weight for the whole of Britain. Causewayed enclosures are well known in southern England, but before Caerau only two in Wales had been proved to be Neolithic, Banc Du in Pembrokeshire and Womaston in Powys, and both had given up very little. Caerau gave a great store of bowl pottery, as rich as the best-known enclosures in England, and ten radiocarbon dates. Oliver Davis and Niall Sharples of Cardiff University published it in the Antiquaries Journal in 2017.[[cite:" + _K + "antiq]] When the people of west Cardiff say that their city began on their hill, six thousand years ago, they have the archaeology behind them.[[cite:" + _K + "cu15]]",
    "## The Fort of the Silures",
    "The great fort came much later. About 600 BC the people of the Iron Age put a timber fence right round the hill. About 400 BC they replaced it with a rampart of earth faced with timber, and later they added two more ramparts outside it, so that anyone coming up the slope had to cross bank after bank and ditch after ditch.[[cite:" + _K + "iron"  + "]]",
    "Inside, the hilltop was crowded. Roundhouses stood close together, with square storehouses among them, most likely granaries raised on posts. Perhaps a hundred to two hundred people lived there, in what was a major settlement for the whole Cardiff region.[[cite:" + _K + "iron]]",
    "A typical house at Caerau was built like this. A circular ditch marked its edge. Its walls were of timber posts about a metre high, joined with woven hurdles and plastered with daub, and over them rose a tall cone of thatch. The doorway faced south-east, towards the morning sun.[[cite:" + _K + "iron]] Houses like these have been built again at Castell Henllys in Pembrokeshire, and to step inside one is to step into the world of the Britons.",
    "!! ch-round",
    "The community dig of the summer of 2013 found Iron Age roundhouses and a stone-built path running round the edge of the fort. The results showed that Caerau was no small outpost. It was the seat of power for the whole Cardiff region.[[cite:" + _K + "cu13]] Later digs found a glass bead and bracelets of shale from the Iron Age, the jewellery of the people of the fort.[[cite:" + _K + "arch]]",
    "The people of Caerau were Silures. The Silures held the hills and valleys of what are now Gwent and Glamorgan, and no people in Britain held on to their freedom more stubbornly.[[cite:b3a-guest-silures]] From a hilltop like Caerau a lord of the Silures could look out over the mouth of the Taff and the Ely, across the Severn Sea and along the coast. Whoever held this hill held the Cardiff region.",
    "## The Silures Against Rome",
    "When Rome came west, the Silures fought her harder and longer than almost any people in Britain. They first met the Roman army as early as AD 47 or 48, when the legions were hunting Caradog, and for a generation after that they refused to be beaten.[[cite:b3a-guest-silures]] Tacitus, the Roman historian, could not hide his respect for them.",
    "> Conspicuous above all in stubborn resistance were the Silures. | Tacitus, Annals, book XII, chapter 39, translated by A. J. Church and W. J. Brodribb",
    "After Caradog was taken, the Silures cut down a Roman camp-prefect with eight centurions, routed the cavalry, cut off two cohorts and, in the end, beat a Roman legion in the field.[[cite:b3a-tac12-silures]] A Roman general said that their very name should be blotted out. They outlived him.[[cite:b3a-tac12-silures]]",
    "-> event-the-silures-defeat-a-legion.html | The Silures defeat a legion: the story of their war against Rome",
    "Rome built forts to hold them down. One stood at Cardiff, beside the Taff, where Cardiff Castle stands today, and soldiers had been posted there for up to twenty years by the time the governor Frontinus came in AD 73 or 74 to finish the war.[[cite:b3a-guest-silures,g43-ggat-cardiffcastle]] Then the legion built its great fortress at Caerleon, about AD 74 or 75.[[cite:b3a-guest-silures]] The Silures were conquered at last in the years around AD 74.[[cite:" + _K + "roman]]",
    "But they were not wiped out, and neither was Caerau. Within a few decades the Silures were governing themselves again, as a people with their own council and their own town at Caerwent, Venta Silurum, where they raised a forum and basilica about AD 115 to 120.[[cite:b3a-guest-silures]] By about AD 120 the land was at peace, and the Silures ran their own affairs so long as the taxes were paid.[[cite:" + _K + "roman]]",
    "## The Roman Centuries on the Hill",
    "Life went on inside the old ramparts. The digs found traces of people from the first century AD to the end of the fourth. On the south side of the fort a great midden, a heap of household rubbish, built up over a cobbled yard. Its pottery spans several centuries, a sign that many people lived there for a long time, and beside it may have stood a rectangular building.[[cite:" + _K + "roman]]",
    "Time Team came to Caerau in 2012, and their programme went out on Channel 4 on 13 January 2013. Their trenches found two enclosures of the Roman period, where smiths had worked iron on a small scale, and a building of four posts that may belong to the same age.[[cite:" + _K + "about," + _K + "wessex]] The 2015 dig found a Roman brooch, and a later season another, decorated with enamel.[[cite:" + _K + "cu15," + _K + "arch]] The people of Caerau were Britons still, but they wore the fashions of the Roman world.",
    "## The Villa in the Valley",
    "Down in the valley below the hill, in what is now Trelai Park, stood a Roman villa. It was built about AD 120 and was lived in until after AD 325; a coin of the emperor Constantine, struck between AD 320 and 324, was found inside it.[[cite:" + _K + "rbv]] From the hilltop you can see the place where it stood.[[cite:" + _K + "roman]]",
    "The villa was first dug in 1894 by John Storrie, a local antiquary, on the old Ely racecourse. Mortimer Wheeler of the National Museum of Wales dug it again in the early 1920s.[[cite:" + _K + "rbv]] Wheeler called it ‘A Roman Fortified House near Cardiff’ in the report he wrote for the Journal of Roman Studies.[[cite:" + _K + "wheeler]] Its main house was about 20 metres by 18 metres, with a veranda along its south front, and banks and ditches ringed it round. There were abundant traces of iron working, and the finds included coins, fine red samian ware and pots mended with rivets.[[cite:" + _K + "rbv]]",
    "The villa and the hillfort were in use at the same time. The family in the villa were most likely the descendants of a leading family of the late Iron Age, Silures who built in the new Roman way, while people went on living in the old fort above them.[[cite:" + _K + "roman]] Some of the banks round the villa may be an older enclosure of the Iron Age, from the same time as the late Iron Age fort on the hill.[[cite:" + _K + "rbv]] Hill and valley belonged to the same people.",
    "## After Rome: a Corn Drier, a Castle and a Church",
    "Rome’s rule in Britain ended in AD 410.[[cite:" + _K + "roman]] The hill was not forgotten. About AD 500, in the age of the first Welsh kingdoms, someone at Caerau was drying corn in an oven: farming on the hill went on.[[cite:" + _K + "med]] Through the Middle Ages the inside of the fort was ploughed, and Time Team found the old ploughsoil.[[cite:" + _K + "wessex]]",
    "In the late eleventh century the Normans came to Glamorgan. A Norman lord threw up a small castle, a ringwork of bank and ditch, in the north-east corner of the old fort, one of a ring of such strongholds around Cardiff. The church of St Mary was most likely founded with it.[[cite:" + _K + "med]]",
    "!! ch-church",
    "The church that stands there now is said to date from the thirteenth century. It once stood in an oval churchyard, inside the ringwork. In about 1885 John Prichard, the architect of the diocese of Llandaff, restored it and rebuilt its chancel, and a vestry was added about 1920.[[cite:" + _K + "cadw"  + "]] For centuries the people of the parish climbed the hill to worship where the Silures had lived.",
    "Today the church is a ruin without a roof. Its west tower still stands almost whole, and its nave, porch and chancel are broken walls of stone rubble. Cadw listed it at Grade II in 1980 as an important medieval site within the ringwork of Caerau.[[cite:" + _K + "cadw]] In the summer of 2022 work was done to care for it, with the Society for the Protection of Ancient Buildings.[[cite:" + _K + "med]]",
    "## The People of Caerau and Ely Dig Their Own Past",
    "The finest part of the story of Caerau belongs to our own time. In 2011 Action in Caerau and Ely, a community group known as ACE, and Cardiff University started the CAER Heritage Project together, with local schools, residents and community groups.[[cite:" + _K + "about]] From the first it was a partnership. The people of the area would not simply watch archaeologists at work: they would plan the research, dig the trenches and tell the story themselves.[[cite:" + _K + "about]]",
    "The digs that followed were dug by local people of every age, alongside the archaeologists Oliver Davis and Niall Sharples.[[cite:" + _K + "cu13," + _K + "antiq]] It was their trowels that found the roundhouses in 2013 and the Neolithic ditches in 2014 and 2015.[[cite:" + _K + "cu13," + _K + "cu15]]",
    "!! ch-bank",
    "In March 2019 the National Lottery Heritage Fund gave £829,000 to the Hidden Hillfort project, a plan for the hill worth £1.65 million in all.[[cite:" + _K + "cu19]] That summer, in June and July, the diggers cut a trench across the ramparts themselves.[[cite:" + _K + "about]]",
    "In late September 2021 the CAER Heritage Centre opened on Church Road, in a former gospel hall made new as a gateway to the hillfort, at a cost of £650,000. Mark Drakeford, First Minister of Wales and Member of the Senedd for Cardiff West, came to see it open. It crowned ten years of work by the people of Caerau and Ely.[[cite:" + _K + "cu21," + _K + "about]]",
    "The work did not stop there. In 2022 the diggers moved down into Trelai Park, half a mile from the hillfort, and found the floor of a roundhouse built in the Bronze Age, about 1500 BC, with a Bronze Age arrowhead: the oldest house yet found in Cardiff. When they returned in 2023, about a hundred volunteers and two hundred school pupils took part. Oliver Davis called it ‘a very rare opportunity for archaeologists’.[[cite:" + _K + "pa]]",
    "## A Monument of National Importance",
    "Caerau tells the whole story of the land in one place. The farmers of the Neolithic gathered here to build. The Silures made it their fortress and their town, and from hills like this they fought Rome for a generation. Their children lived on under Rome, in the fort and in the villa below. After them came the corn driers of the age of the first Welsh kingdoms, the Norman ringwork and the parish church.[[cite:" + _K + "neo," + _K + "iron," + _K + "roman," + _K + "med]]",
    "And Caerau shows something more. The history of Wales does not belong only to museums and universities. It belongs to the people who live beside it. On this hill in west Cardiff, the people of Caerau and Ely have shown how much a community can find when it digs its own past with pride.",
    "To visit, start at the CAER Heritage Centre on Church Road, Caerau, and follow the path up the hill.[[cite:" + _K + "about]] Walk the inner bank, look down over Trelai Park where the villa stood, and look east to Cardiff, where the Romans built their fort beside the Taff. Then stand by the tower of St Mary’s and think of the six thousand years beneath your feet.",
    "## Further Reading",
    "The CAER Heritage website has short, clear pages on each age of the hill, and Cardiff University’s news pages tell the story of each dig. The full account of the Neolithic enclosure is Oliver Davis and Niall Sharples, ‘Early Neolithic enclosures in Wales: a review of the evidence in light of recent discoveries at Caerau, Cardiff’, in the Antiquaries Journal 97 (2017). Cadw’s record of St Mary’s church and the Royal Commission’s Coflein record of the hillfort are free to read online.",
]

P_CY = [
    "Ar ymyl orllewinol Caerdydd, uwchben tai Caerau a Threlái, mae bryn hir gwyrdd yn codi o’r ddinas. Mae coed dros ei lethrau, a than y coed mae tri chlawdd mawr o bridd yn rhedeg, un uwchben y llall. Ar y copa, o fewn y cloddiau, saif muriau drylliedig a thŵr llwyd eglwys fach. Mae bysiau’n mynd heibio oddi tano a phlant yn chwarae yn ei gaeau, ac am flynyddoedd prin y gwyddai llawer yn y ddinas ei fod yno.",
    "Mae’n un o’r lleoedd pwysicaf yn hanes Caerdydd. Daeth pobl ynghyd ar y bryn hwn gyntaf bron chwe mil o flynyddoedd yn ôl. Gwnaeth y Silwriaid, Brythoniaid de-ddwyrain Cymru, gaer a thref ohono. Dan Rufain bu ei bobl yn ffermio ac yn masnachu, ac wedi Rhufain gwnaeth arglwydd Normanaidd a phlwyf canoloesol ef yn eiddo iddynt. Ac yn ein canrif ni mae’r bobl sy’n byw o’i amgylch, gan gydweithio ag archaeolegwyr o Brifysgol Caerdydd, wedi codi ei hanes â’u dwylo eu hunain. Dyma’r hanes hwnnw.",
    "|| Beth | Bryngaer o Oes yr Haearn â thri rhagfur, lloc Neolithig oddi tani, a chastell ac eglwys ganoloesol o’i mewn",
    "|| Pryd | O tua 3600 CC; y gaer o tua 600 CC; yn cael ei defnyddio drwy’r canrifoedd Rhufeinig ac wedyn",
    "|| Ble | Caerau, gorllewin Caerdydd, ar y bryn uwchben Trelái a Pharc Trelái",
    "|| Maint | Tua deuddeg erw a hanner o fewn y rhagfuriau",
    "|| Cloddiwyd gan | Prosiect CAER Heritage, a sefydlwyd yn 2011: Prifysgol Caerdydd gydag Action in Caerau and Ely a phobl leol",
    "|| Heddiw | Heneb gofrestredig; Canolfan Dreftadaeth CAER ar Heol yr Eglwys, Caerau",
    "|| Sut y gwyddom | Archaeoleg: cloddiadau 2012 hyd 2023; wedi’i gofnodi: Cadw a Coflein",
    "!! ch-fort",
    "## Bryn uwchben Afon Elái",
    "Saif bryn Caerau ar ben gorllewinol cefnen hir, a dyffryn afon Elái oddi tano. Mae ei gopa ar ffurf triongl, tua chwarter milltir o’r dwyrain i’r gorllewin, ac mae ei ochrau gogleddol a deheuol yn disgyn yn serth. O amgylch yr ymyl rhed tri chlawdd o bridd â ffosydd rhyngddynt, pob un yn rhagfur a godwyd â llaw. Heddiw maent dan goed gan mwyaf, a phorfa yw’r caeau y tu mewn.[[cite:" + _K + "cof]]",
    "Mae’r tir o fewn y rhagfuriau tua deuddeg erw a hanner. Mae’r Comisiwn Brenhinol yn cyfrif Caerau yn drydedd fryngaer fwyaf Oes yr Haearn ym Morgannwg gyfan, ac mae’n heneb gofrestredig, wedi’i diogelu gan y gyfraith.[[cite:" + _K + "cof]] Yn 2011 dangosodd arolwg lidar, sy’n darllen siâp y tir o’r awyr drwy’r coed, ei thriongl a’i llethrau serth i’r gogledd a’r de, pob un wedi’i warchod gan dri chlawdd anferth.[[cite:" + _K + "cof]]",
    "Mae’r enw’n dweud beth yw’r bryn. Ystyr Caerau yw ‘amddiffynfeydd’, lluosog caer, amddiffynfa neu le cadarn wedi’i amgáu,[[cite:" + _K + "gpc]] a gwyddai’r bobl a’i henwodd beth oedd y cloddiau ymhell cyn i unrhyw archaeolegydd ddod. Yng nghornel ogledd-ddwyreiniol yr hen gaer saif adfeilion eglwys y Santes Fair, o fewn cylch llai o glawdd a ffos a fu unwaith yn gastell canoloesol.[[cite:" + _K + "cadw," + _K + "cof]] Felly mae un bryn yn dal man cyfarfod o Oes y Cerrig, tref o Oes yr Haearn, fferm Rufeinig, castell Normanaidd ac eglwys blwyf. Prin yw’r lleoedd yng Nghymru sy’n dal cymaint mewn lle mor fach.",
    "Eto hyd ein canrif ni nid oedd yr un archaeolegydd erioed wedi cloddio o’i fewn.[[cite:" + _K + "cu13]] Newidiodd hynny oherwydd y bobl sy’n byw oddi tano.",
    "## Hŷn na Chôr y Cewri",
    "Daeth y bobl gyntaf i adael eu hôl ar y bryn tua 3600 CC, yn yr Oes Neolithig, yr oes pan ddaeth ffermio gyntaf i Brydain. Cloddiasant ddarnau byr o ffos yn gylchoedd o amgylch pen y bryn, â bylchau o dir cadarn rhyngddynt. Lloc sarnog yw enw’r archaeolegwyr ar heneb o’r math hwn, oherwydd y bylchau hynny, neu sarnau. Mae’r un yng Nghaerau tua chwe chan mlynedd yn hŷn na Chôr y Cewri.[[cite:" + _K + "neo]]",
    "Nid oedd neb yn byw o fewn lloc o’r fath. Lle i ymgynnull ydoedd: i addoli, i wledda, efallai i fasnachu ac i gwrdd â chymdogion o bell. Roedd cloddio ei ffosydd ag offer carreg yn waith i lawer o ddwylo, a byddai pobl o bob rhan o ardal Caerdydd wedi dod ynghyd i’w wneud.[[cite:" + _K + "neo]] Yma, ar y bryn hwn, y daeth pobl ardal Caerdydd ynghyd gyntaf i godi rhywbeth a fyddai’n para’n hwy na hwy.",
    "!! ch-meadow",
    "Cafodd cloddwyr CAER Heritage y ffosydd gyntaf yn 2014. Yn haf 2015 daethant yn ôl am bedair wythnos a’u hagor. Mae’r lloc dros saith erw. O’i ffosydd daeth y casgliad mwyaf o grochenwaith Neolithig cynnar a gafwyd erioed yng Nghymru, gyda bwyeill carreg caboledig, offer fflint ac esgyrn anifeiliaid.[[cite:" + _K + "cu15]]",
    "Roedd yn ddarganfyddiad o bwys gwirioneddol i Brydain gyfan. Mae llociau sarnog yn adnabyddus yn ne Lloegr, ond cyn Caerau dim ond dau yng Nghymru a brofwyd yn Neolithig, Banc Du yn Sir Benfro a Womaston ym Mhowys, a phrin iawn oedd yr hyn a gafwyd o’r ddau. Rhoddodd Caerau gyfoeth o grochenwaith powlen, cyn gyfoethoced â’r llociau enwocaf yn Lloegr, a deg dyddiad radiocarbon. Cyhoeddodd Oliver Davis a Niall Sharples o Brifysgol Caerdydd y gwaith yn yr Antiquaries Journal yn 2017.[[cite:" + _K + "antiq]] Pan ddywed pobl gorllewin Caerdydd mai ar eu bryn hwy y dechreuodd eu dinas, chwe mil o flynyddoedd yn ôl, mae’r archaeoleg o’u plaid.[[cite:" + _K + "cu15]]",
    "## Caer y Silwriaid",
    "Daeth y gaer fawr yn llawer diweddarach. Tua 600 CC rhoddodd pobl Oes yr Haearn ffens bren yr holl ffordd o amgylch y bryn. Tua 400 CC rhoesant ragfur o bridd â wyneb pren yn ei lle, ac yn ddiweddarach ychwanegasant ddau ragfur arall y tu allan iddo, fel bod rhaid i bwy bynnag a ddôi i fyny’r llethr groesi clawdd ar ôl clawdd a ffos ar ôl ffos.[[cite:" + _K + "iron"  + "]]",
    "O fewn y gaer roedd pen y bryn yn llawn. Safai tai crwn yn agos at ei gilydd, â storfeydd sgwâr yn eu plith, ysguboriau ar bolion yn fwyaf tebyg. Efallai fod rhwng cant a dau gant o bobl yn byw yno, mewn anheddiad mawr i holl ardal Caerdydd.[[cite:" + _K + "iron]]",
    "Fel hyn y codwyd tŷ nodweddiadol yng Nghaerau. Nodai ffos gron ei ymyl. Pyst pren tua metr o uchder oedd ei furiau, wedi’u huno â phlethwaith a’u plastro â dwb, ac uwch eu pennau codai côn uchel o wellt. Wynebai’r drws y de-ddwyrain, tua haul y bore.[[cite:" + _K + "iron]] Ailgodwyd tai fel hyn yng Nghastell Henllys yn Sir Benfro, a chamu i mewn i un yw camu i fyd y Brythoniaid.",
    "!! ch-round",
    "Cafodd cloddiad cymunedol haf 2013 dai crwn o Oes yr Haearn a llwybr carreg yn rhedeg o amgylch ymyl y gaer. Dangosodd y canlyniadau nad gwersyll bach mo Caerau. Hon oedd canolfan grym holl ardal Caerdydd.[[cite:" + _K + "cu13]] Cafodd cloddiadau diweddarach lain wydr a breichledau siâl o Oes yr Haearn, gemwaith pobl y gaer.[[cite:" + _K + "arch]]",
    "Silwriaid oedd pobl Caerau. Daliai’r Silwriaid fryniau a chymoedd yr hyn sydd heddiw’n Went a Morgannwg, ac ni ddaliodd yr un bobl ym Mhrydain at eu rhyddid yn fwy ystyfnig.[[cite:b3a-guest-silures]] O ben bryn fel Caerau gallai arglwydd o’r Silwriaid edrych dros aberoedd Taf ac Elái, ar draws Môr Hafren ac ar hyd yr arfordir. Pwy bynnag a ddaliai’r bryn hwn a ddaliai ardal Caerdydd.",
    "## Y Silwriaid yn Erbyn Rhufain",
    "Pan ddaeth Rhufain i’r gorllewin, ymladdodd y Silwriaid yn ei herbyn yn galetach ac yn hwy na bron unrhyw bobl ym Mhrydain. Daethant ar draws y fyddin Rufeinig gyntaf mor gynnar â 47 neu 48 OC, pan oedd y llengoedd yn ymlid Caradog, ac am genhedlaeth wedyn gwrthodasant gael eu trechu.[[cite:b3a-guest-silures]] Ni allai Tacitus, yr hanesydd Rhufeinig, guddio ei barch atynt.",
    "> Amlycaf oll eu gwrthsafiad ystyfnig oedd y Silwriaid. | Tacitus, Annales, llyfr XII, pennod 39, o gyfieithiad Saesneg A. J. Church a W. J. Brodribb",
    "Wedi dal Caradog, lladdodd y Silwriaid brefect gwersyll Rhufeinig gydag wyth canwriad, chwalu’r gwŷr meirch, torri ymaith ddwy garfan ac, yn y diwedd, trechu lleng Rufeinig yn y maes.[[cite:b3a-tac12-silures]] Dywedodd cadfridog Rhufeinig y dylid dileu eu henw hyd yn oed. Fe’u goroesasant ef.[[cite:b3a-tac12-silures]]",
    "-> event-the-silures-defeat-a-legion.html | Y Silwriaid yn trechu lleng: hanes eu rhyfel yn erbyn Rhufain",
    "Cododd Rhufain gaerau i’w dal i lawr. Safai un yng Nghaerdydd, ar lan Taf, lle saif Castell Caerdydd heddiw, ac roedd milwyr wedi’u lleoli yno ers hyd at ugain mlynedd erbyn i’r llywodraethwr Frontinus ddod yn 73 neu 74 OC i orffen y rhyfel.[[cite:b3a-guest-silures,g43-ggat-cardiffcastle]] Yna cododd y lleng ei chaer fawr yng Nghaerllion, tua 74 neu 75 OC.[[cite:b3a-guest-silures]] Gorchfygwyd y Silwriaid o’r diwedd yn y blynyddoedd o amgylch 74 OC.[[cite:" + _K + "roman]]",
    "Ond ni chawsant eu dileu, na Chaerau chwaith. O fewn ychydig ddegawdau roedd y Silwriaid yn eu llywodraethu eu hunain eto, yn bobl â’u cyngor eu hunain a’u tref eu hunain yng Nghaer-went, Venta Silurum, lle codasant fforwm a basilica tua 115 i 120 OC.[[cite:b3a-guest-silures]] Erbyn tua 120 OC roedd heddwch yn y wlad, a’r Silwriaid yn trefnu eu materion eu hunain cyhyd ag y telid y trethi.[[cite:" + _K + "roman]]",
    "## Y Canrifoedd Rhufeinig ar y Bryn",
    "Aeth bywyd yn ei flaen o fewn yr hen ragfuriau. Cafodd y cloddiadau olion pobl o’r ganrif gyntaf OC hyd ddiwedd y bedwaredd. Ar ochr ddeheuol y gaer cododd tomen fawr, pentwr o sbwriel y tai, dros fuarth cobls. Mae ei chrochenwaith yn rhychwantu sawl canrif, arwydd fod llawer o bobl wedi byw yno am amser maith, ac efallai fod adeilad petryal wedi sefyll wrth ei hymyl.[[cite:" + _K + "roman]]",
    "Daeth Time Team i Gaerau yn 2012, a darlledwyd eu rhaglen ar Channel 4 ar 13 Ionawr 2013. Cafodd eu ffosydd ddau loc o’r cyfnod Rhufeinig, lle bu gofaint yn gweithio haearn ar raddfa fach, ac adeilad pedwar postyn a all berthyn i’r un oes.[[cite:" + _K + "about," + _K + "wessex]] Cafodd cloddiad 2015 dlws Rhufeinig, a thymor diweddarach un arall, wedi’i addurno ag enamel.[[cite:" + _K + "cu15," + _K + "arch]] Brythoniaid oedd pobl Caerau o hyd, ond gwisgent ffasiynau’r byd Rhufeinig.",
    "## Y Fila yn y Dyffryn",
    "I lawr yn y dyffryn islaw’r bryn, yn yr hyn sydd heddiw’n Barc Trelái, safai fila Rufeinig. Fe’i codwyd tua 120 OC a bu pobl yn byw ynddi hyd ar ôl 325 OC; cafwyd darn arian yr ymerawdwr Cystennin, a drawyd rhwng 320 a 324 OC, y tu mewn iddi.[[cite:" + _K + "rbv]] O ben y bryn gallwch weld y man lle safai.[[cite:" + _K + "roman]]",
    "Cloddiwyd y fila gyntaf yn 1894 gan John Storrie, hynafiaethydd lleol, ar hen gae rasio Trelái. Cloddiodd Mortimer Wheeler o Amgueddfa Genedlaethol Cymru hi eto ar ddechrau’r 1920au.[[cite:" + _K + "rbv]] ‘A Roman Fortified House near Cardiff’ oedd teitl yr adroddiad a ysgrifennodd Wheeler amdani i’r Journal of Roman Studies.[[cite:" + _K + "wheeler]] Roedd ei phrif dŷ tua 20 metr wrth 18 metr, â feranda ar hyd ei du blaen deheuol, a chloddiau a ffosydd o’i amgylch. Roedd digonedd o olion gweithio haearn, ac ymhlith y darganfyddiadau roedd darnau arian, llestri samian coch cain a photiau wedi’u trwsio â rhybedion.[[cite:" + _K + "rbv]]",
    "Roedd y fila a’r fryngaer yn cael eu defnyddio yr un pryd. Disgynyddion un o deuluoedd blaenllaw diwedd Oes yr Haearn oedd y teulu yn y fila yn fwyaf tebyg, Silwriaid a adeiladodd yn y dull Rhufeinig newydd, tra bu pobl yn dal i fyw yn yr hen gaer uwch eu pennau.[[cite:" + _K + "roman]] Efallai fod rhai o’r cloddiau o amgylch y fila yn lloc hŷn o Oes yr Haearn, o’r un cyfnod â’r gaer ar y bryn ddiwedd Oes yr Haearn.[[cite:" + _K + "rbv]] I’r un bobl y perthynai’r bryn a’r dyffryn.",
    "## Wedi Rhufain: Odyn Ŷd, Castell ac Eglwys",
    "Daeth rheolaeth Rhufain ym Mhrydain i ben yn 410 OC.[[cite:" + _K + "roman]] Nid anghofiwyd y bryn. Tua 500 OC, yn oes y teyrnasoedd Cymreig cyntaf, roedd rhywun yng Nghaerau yn sychu ŷd mewn odyn: aeth ffermio ar y bryn yn ei flaen.[[cite:" + _K + "med]] Drwy’r Oesoedd Canol arddwyd tu mewn y gaer, a chafodd Time Team yr hen bridd aredig.[[cite:" + _K + "wessex]]",
    "Ddiwedd yr unfed ganrif ar ddeg daeth y Normaniaid i Forgannwg. Cododd arglwydd Normanaidd gastell bach, cylchfur o glawdd a ffos, yng nghornel ogledd-ddwyreiniol yr hen gaer, un o gylch o gadarnleoedd tebyg o amgylch Caerdydd. Mae’n debyg i eglwys y Santes Fair gael ei sefydlu gydag ef.[[cite:" + _K + "med]]",
    "!! ch-church",
    "Dywedir bod yr eglwys sy’n sefyll yno heddiw yn dyddio o’r drydedd ganrif ar ddeg. Safai unwaith mewn mynwent hirgron, o fewn y cylchfur. Tua 1885 adferodd John Prichard, pensaer esgobaeth Llandaf, hi ac ailgodi ei changell, ac ychwanegwyd festri tua 1920.[[cite:" + _K + "cadw"  + "]] Am ganrifoedd dringodd pobl y plwyf y bryn i addoli lle bu’r Silwriaid yn byw.",
    "Heddiw mae’r eglwys yn adfail heb do. Mae ei thŵr gorllewinol yn dal i sefyll bron yn gyfan, a’i chorff, ei chyntedd a’i changell yn furiau drylliedig o rwbel carreg. Rhestrodd Cadw hi yn Radd II yn 1980 fel safle canoloesol pwysig o fewn cylchfur Caerau.[[cite:" + _K + "cadw]] Yn haf 2022 gwnaed gwaith i ofalu amdani, gyda’r Society for the Protection of Ancient Buildings.[[cite:" + _K + "med]]",
    "## Pobl Caerau a Threlái yn Cloddio eu Gorffennol eu Hunain",
    "Mae rhan orau hanes Caerau yn perthyn i’n hoes ni. Yn 2011 dechreuodd Action in Caerau and Ely, grŵp cymunedol a elwir yn ACE, a Phrifysgol Caerdydd brosiect CAER Heritage gyda’i gilydd, gydag ysgolion lleol, trigolion a grwpiau cymunedol.[[cite:" + _K + "about]] O’r dechrau roedd yn bartneriaeth. Ni fyddai pobl yr ardal yn gwylio archaeolegwyr wrth eu gwaith yn unig: byddent yn cynllunio’r ymchwil, yn cloddio’r ffosydd ac yn adrodd yr hanes eu hunain.[[cite:" + _K + "about]]",
    "Cloddiwyd y cloddiadau a ddilynodd gan bobl leol o bob oed, ochr yn ochr â’r archaeolegwyr Oliver Davis a Niall Sharples.[[cite:" + _K + "cu13," + _K + "antiq]] Eu trywelion hwy a gafodd y tai crwn yn 2013 a’r ffosydd Neolithig yn 2014 a 2015.[[cite:" + _K + "cu13," + _K + "cu15]]",
    "!! ch-bank",
    "Ym Mawrth 2019 rhoddodd Cronfa Dreftadaeth y Loteri Genedlaethol £829,000 i brosiect Hidden Hillfort, cynllun ar gyfer y bryn gwerth £1.65 miliwn i gyd.[[cite:" + _K + "cu19]] Yr haf hwnnw, ym Mehefin a Gorffennaf, torrodd y cloddwyr ffos ar draws y rhagfuriau eu hunain.[[cite:" + _K + "about]]",
    "Ddiwedd Medi 2021 agorodd Canolfan Dreftadaeth CAER ar Heol yr Eglwys, mewn hen neuadd efengylaidd a wnaed o’r newydd yn borth i’r fryngaer, am £650,000. Daeth Mark Drakeford, Prif Weinidog Cymru ac Aelod o’r Senedd dros Orllewin Caerdydd, i’w gweld yn agor. Coronodd ddeng mlynedd o waith gan bobl Caerau a Threlái.[[cite:" + _K + "cu21," + _K + "about]]",
    "Ni ddaeth y gwaith i ben yno. Yn 2022 symudodd y cloddwyr i lawr i Barc Trelái, hanner milltir o’r fryngaer, a chael llawr tŷ crwn a godwyd yn Oes yr Efydd, tua 1500 CC, gyda phen saeth o Oes yr Efydd: y tŷ hynaf a gafwyd eto yng Nghaerdydd. Pan ddaethant yn ôl yn 2023, cymerodd tua chant o wirfoddolwyr a dau gant o ddisgyblion ysgol ran. Galwodd Oliver Davis ef yn ‘gyfle prin iawn i archaeolegwyr’.[[cite:" + _K + "pa]]",
    "## Heneb o Bwys Cenedlaethol",
    "Mae Caerau yn adrodd holl hanes y wlad mewn un lle. Daeth ffermwyr yr Oes Neolithig ynghyd yma i adeiladu. Gwnaeth y Silwriaid ef yn gaer ac yn dref iddynt, ac o fryniau fel hwn yr ymladdasant yn erbyn Rhufain am genhedlaeth. Bu eu plant fyw ymlaen dan Rufain, yn y gaer ac yn y fila islaw. Ar eu hôl daeth sychwyr ŷd oes y teyrnasoedd Cymreig cyntaf, y cylchfur Normanaidd a’r eglwys blwyf.[[cite:" + _K + "neo," + _K + "iron," + _K + "roman," + _K + "med]]",
    "Ac mae Caerau yn dangos rhywbeth mwy. Nid i amgueddfeydd a phrifysgolion yn unig y perthyn hanes Cymru. Mae’n perthyn i’r bobl sy’n byw wrth ei ymyl. Ar y bryn hwn yng ngorllewin Caerdydd, mae pobl Caerau a Threlái wedi dangos faint y gall cymuned ei gael pan fydd yn cloddio ei gorffennol ei hun â balchder.",
    "I ymweld, dechreuwch yng Nghanolfan Dreftadaeth CAER ar Heol yr Eglwys, Caerau, a dilynwch y llwybr i fyny’r bryn.[[cite:" + _K + "about]] Cerddwch y clawdd mewnol, edrychwch i lawr dros Barc Trelái lle safai’r fila, ac edrychwch tua’r dwyrain at Gaerdydd, lle cododd y Rhufeiniaid eu caer ar lan Taf. Yna safwch wrth dŵr y Santes Fair a meddyliwch am y chwe mil o flynyddoedd dan eich traed.",
    "## Darllen Rhagor",
    "Mae gan wefan CAER Heritage dudalennau byr, clir am bob oes ar y bryn, ac mae tudalennau newyddion Prifysgol Caerdydd yn adrodd hanes pob cloddiad. Yr hanes llawn am y lloc Neolithig yw Oliver Davis a Niall Sharples, ‘Early Neolithic enclosures in Wales: a review of the evidence in light of recent discoveries at Caerau, Cardiff’, yn yr Antiquaries Journal 97 (2017). Mae cofnod Cadw am eglwys y Santes Fair a chofnod Coflein y Comisiwn Brenhinol am y fryngaer i’w darllen am ddim ar-lein.",
]

STORY = dict(id="caerau-hillfort", era="britons", art="book", mins=11, figs=FIGS,
  people=[],
  places=["cardiff-castle", "caerleon", "caerwent"],
  links=[("town-cardiff.html", "Cardiff", "Caerdydd"),
         ("place-cardiff-castle.html", "Cardiff Castle", "Castell Caerdydd"),
         ("event-a-fort-at-cardiff.html", "A Fort at Cardiff", "Caer yng Nghaerdydd"),
         ("place-caerleon.html", "Caerleon", "Caerllion"),
         ("place-caerwent.html", "Caerwent", "Caer-went")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On a hill above Ely in west Cardiff, people first gathered about 3600 BC; the Silures made it a fort with three ramparts; it was lived in through the Roman centuries, and a Norman castle and the church of St Mary followed. Since 2011 the people of Caerau and Ely, with Cardiff University, have dug its story themselves.",
  sumCy="Ar fryn uwchben Trelái yng ngorllewin Caerdydd, daeth pobl ynghyd gyntaf tua 3600 CC; gwnaeth y Silwriaid gaer o dri rhagfur ohono; bu pobl yn byw yno drwy’r canrifoedd Rhufeinig, a dilynodd castell Normanaidd ac eglwys y Santes Fair. Ers 2011 mae pobl Caerau a Threlái, gyda Phrifysgol Caerdydd, wedi cloddio ei hanes eu hunain.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "caerau-hillfort": dict(cy_slug="bryngaer-caerau", picture="c:Caerau Fort and St. Mary's - geograph.org.uk - 2435273.jpg",
        related=["hillforts", "wales-against-rome", "wealth-of-the-west"],
        subjects=["britons"], dwb=[],
        refs=[(_W, "CAER Heritage", "Heritage: Neolithic, Iron Age, Roman and medieval pages", "caerheritage.org",
               "Short pages on each age of Caerau hillfort.", "Tudalennau byr am bob oes ym mryngaer Caerau.", "https://caerheritage.org/heritage"),
              (_B, "Oliver Davis and Niall Sharples", "Early Neolithic enclosures in Wales: a review of the evidence in light of recent discoveries at Caerau, Cardiff",
               "The Antiquaries Journal 97 (2017), pp. 1–26",
               "The scholarly account of the Neolithic enclosure.", "Yr hanes ysgolheigaidd am y lloc Neolithig.", _ANTIQ),
              (_W, "Cadw", "Church of St Mary, Caerau (listed building 13406)", "listed building report",
               "The ruined church inside the ringwork.", "Yr eglwys adfeiliedig o fewn y cylchfur.", _CADW),
              (_W, "RCAHMW", "Caerau Hillfort (NPRN 94517)", "Coflein",
               "The national record of the hillfort.", "Cofnod cenedlaethol y fryngaer.", _COF),
              (_W, "Cardiff University", "Most compelling evidence yet of Cardiff’s 6,000-year-old origins", "news, 27 July 2015",
               "The Neolithic enclosure found by the community dig.", "Y lloc Neolithig a gafwyd gan y cloddiad cymunedol.", _CU15),
              (_B, "R. E. M. Wheeler", "A Roman Fortified House near Cardiff", "The Journal of Roman Studies 11 (1921), pp. 67–85",
               "The Ely Roman villa below the hill.", "Fila Rufeinig Trelái islaw’r bryn.", _WHEEL)]),
}
