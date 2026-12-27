"""Royal Seats of Powys and the South: one shared ten-minute page for eight smaller seats of the kings and princes of Powys,
Deheubarth and Morgannwg, each too little recorded for a page of its own (Ifan, 7 December 2026: "Add the royal palaces",
then "Write 1 royal homes page, such as Llys Nefyn"). Same format as src/place_long_palace_llys_nefyn.py; the place id is
"southern-royal-seats", so the page is place-southern-royal-seats.html.

New sources, prefix srs-, each opened and read on 7 December 2026: J. E. Lloyd, A History of Wales (1911), vols. I and II,
the Internet Archive text (vol. I pp. 250, 254; vol. II pp. 426, 434, 440, 476, 487–488, 492–493, 503–505, 510, 520, 545,
533, 553, 572, 578, 581, 599, 617, 621, 674, 700, 703, 712); Brut y Tywysogion, ed. John Williams ab Ithel (1860), the
Internet Archive text (English pp. 163, 175, 181, 183, 189, 191–193, 197, 199, 205, 231, 241); Gerald of Wales, The
Itinerary through Wales, Hoare's translation (Project Gutenberg 1148), Book I chs. 1 and 8 and Hoare's notes; the
Historia Brittonum, J. A. Giles's translation (Project Gutenberg 1972), §§ 47–48 and notes; the Gatehouse gazetteer
records for Domen Fawr, Tafolwern (655), Ystrad Meurig Castle (178), Castell Hywel (139) and Plas Baglan (458), which
quote Coflein, the CPAT and Dyfed HERs, Cadw's scheduling reports and RCAHMW's Glamorgan inventory (1991); Castles of
Wales (castlewales.com) pages for Tomen y Rhodwydd, Talfolwern Castle and Rhayader Castle; Cadw's full scheduling report
CM023 for Craig Gwrtheyrn; Calon Afan, Princes of Afan, chapters 4 and 6; the Dictionary of Welsh Biography on Owain
Cyfeiliog and on Morgan Gam. Older keys reused: nfy-lloyd-llys (how a llys worked), p3-wcd-gwrtheyrn (Bartrum on
Gwrtheyrn's places, including Craig Gwrtheyrn on the Teifi).
Left out, or kept short, for want of a source that could be opened here: Coflein (every record refused the fetch), the
Dyfed and Clwyd-Powys HER pages themselves, any medieval record of Craig Gwrtheyrn as a court (only the tradition of
Gwrtheyrn's stronghold on the Teifi and the hillfort itself are written up), and the Calon Afan chapter on the
Aberafan charter of about 1306. None of the eight seats had to be left out entirely.
House rules (EDITORIAL.md): proud of the princes; Gwrtheyrn told proudly as a king of the Britons; the Cymry,
Cymraeg; English place names on English pages; miles, not km; evidence labels only "early chronicle", "archaeology",
"recorded".
"""
from person_long_common import src

LONG, CITES = {}, {}

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_V2 = "https://archive.org/details/historyofwalesfr02lloyuoft"


def _l(key, vol, pages, url, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. {vol}, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=url)


_BRUT_T = "Brut y Tywysogion, or The Chronicle of the Princes"
_BRUT_BY = ("ed. and trans. John Williams ab Ithel (London: Rolls Series, 1860); Internet Archive",
            "gol. a chyf. John Williams ab Ithel (Llundain: Rolls Series, 1860); Internet Archive")
_BRUT_URL = "https://archive.org/details/brutytywysogiono00cara"


def _b(key, pages, note_en, note_cy):
    CITES[key] = src("Brut y Tywysogion", "Brut y Tywysogion", f"{_BRUT_T}, {pages}", _BRUT_BY[0], _BRUT_BY[1],
                     note_en, note_cy, url=_BRUT_URL)


_GH_BY = ("Philip Davis, The Gatehouse Record (gatehouse-gazetteer.info)", "Philip Davis, The Gatehouse Record (gatehouse-gazetteer.info)")


def _g(key, num, title, note_en, note_cy):
    CITES[key] = src("Gatehouse", "Gatehouse", title, _GH_BY[0], _GH_BY[1], note_en, note_cy,
                     url=f"https://gatehouse-gazetteer.info/Welshsites/{num}.html")


_CW_BY = ("Jeffrey L. Thomas, Castles of Wales (castlewales.com)", "Jeffrey L. Thomas, Castles of Wales (castlewales.com)")


def _cw(key, page, title, note_en, note_cy):
    CITES[key] = src("Castles of Wales", "Castles of Wales", title, _CW_BY[0], _CW_BY[1], note_en, note_cy,
                     url=f"https://www.castlewales.com/{page}.html")


# ------------------------------------------------------------------ Lloyd
_l("srs-lloyd-cyfeiliog-land", "I", "p. 250", _V1,
   "Beyond Arwystli was Cyfeiliog, the westernmost of the commotes of Powys proper, which just touched the sea at the head "
   "of the tidal estuary of the Dovey; lying where Gwynedd, Powys and Deheubarth met, it was the scene of many conflicts, "
   "and war often raged around the stronghold of its chief at Tafolwern.",
   "Y tu hwnt i Arwystli roedd Cyfeiliog, y mwyaf gorllewinol o gymydau Powys ei hun, a gyffyrddai â’r môr ym mhen aber "
   "Dyfi; gan ei fod lle cyfarfyddai Gwynedd, Powys a Deheubarth, bu’n faes llawer brwydr, ac yn aml y bu rhyfel o "
   "gwmpas cadarnle ei bennaeth yn Nhafolwern.")
_l("srs-lloyd-gwerthrynion", "I", "p. 254", _V1,
   "Gwerthrynion took its name from Gwrtheyrn; its people told that after his day his descendants were settled in the "
   "commote as its rulers, and it is certain that the early princes of Gwerthrynion traced their origin to Gwrtheyrn "
   "Gwrthenau; ‘the castle of Gwerthrynion on the river Wye’, named in the old accounts of his last days, probably means "
   "Rhayader; St Harmon’s, under the patronage of Germanus, had a clas.",
   "Cafodd Gwerthrynion ei enw o Wrtheyrn; dywedai ei bobl i’w ddisgynyddion, wedi ei ddydd ef, gael eu gosod yn y cwmwd "
   "yn llywodraethwyr arno, ac mae’n sicr fod tywysogion cynnar Gwerthrynion yn olrhain eu tras i Wrtheyrn Gwrthenau; "
   "mae ‘castell Gwerthrynion ar afon Gwy’, a enwir yn yr hen hanesion am ei ddyddiau olaf, yn golygu Rhaeadr yn ôl pob "
   "tebyg; roedd clas yn Llanarmon (St Harmon’s), dan nawdd Garmon.")
_l("srs-lloyd-ceredigion-castles", "II", "p. 426 and note", _V2,
   "In the quarter-century after Gilbert fitz Richard took Ceredigion, a certain Humphrey was settled in the valley of the "
   "Cletwr, and Peithyll, Ystrad Meurig and Blaenporth were also fortified places; note: the ‘castellum Hunfredi’ of 1137 "
   "was rebuilt in 1151 by Hywel ab Owain Gwynedd and so gained its more familiar name of Castell Hywel.",
   "Yn y chwarter canrif wedi i Gilbert fitz Richard gipio Ceredigion, gosodwyd rhyw Humphrey yn nyffryn Cletwr, ac roedd "
   "Peithyll, Ystrad Meurig a Blaenporth hefyd yn lleoedd caerog; nodyn: ailgodwyd ‘castellum Hunfredi’ 1137 yn 1151 gan "
   "Hywel ab Owain Gwynedd, ac felly y cafodd ei enw mwy cyfarwydd, Castell Hywel.")
_l("srs-lloyd-afan", "II", "p. 440", _V2,
   "The land between the Neath and the Afan was, with wise generosity, left to the dynasty that Robert fitz Hamon had "
   "displaced; Caradog son of Iestyn ap Gwrgant became lord of Rhwng Nedd ac Afan, the first of a line who long held the "
   "district and its castle and borough of Aberafan.",
   "Gadawyd y tir rhwng Nedd ac Afan, yn hael a doeth, i’r llinach a ddisodlwyd gan Robert fitz Hamon; daeth Caradog fab "
   "Iestyn ap Gwrgant yn arglwydd Rhwng Nedd ac Afan, y cyntaf o linach a ddaliodd yr ardal, a’i chastell a’i bwrdeistref "
   "yn Aberafan, am amser hir.")
_l("srs-lloyd-1136", "II", "p. 476", _V2,
   "On their third campaign in Ceredigion the sons of Gruffudd ap Cynan took the eastern route and destroyed in turn the "
   "castles of Ystrad Meurig, Lampeter and Castell Hywel, then known as Humphrey’s Castle, and went on to take Carmarthen.",
   "Ar eu trydedd ymgyrch yng Ngheredigion cymerodd meibion Gruffudd ap Cynan y ffordd ddwyreiniol a dinistrio yn eu tro "
   "gestyll Ystrad Meurig, Llanbedr a Chastell Hywel, a elwid bryd hynny yn Gastell Humphrey, ac aethant ymlaen i gipio "
   "Caerfyrddin.")
_l("srs-lloyd-owain-cyfeiliog", "II", "pp. 487–488, 493", _V2,
   "To tell the two Owains apart, territorial titles were given them: Owain of Gwynedd, and Owain of Cyfeiliog, from the "
   "commote in which his uncle Madog ap Maredudd settled him in 1149; Madog gave Cyfeiliog in 1149 to his nephews Owain "
   "and Meurig, sons of Gruffudd ap Maredudd, yet was reckoned overlord of all Powys.",
   "I wahaniaethu rhwng y ddau Owain, rhoddwyd teitlau tiriogaethol iddynt: Owain Gwynedd, ac Owain Cyfeiliog, o’r cwmwd "
   "y gosododd ei ewythr Madog ap Maredudd ef ynddo yn 1149; rhoddodd Madog Gyfeiliog yn 1149 i’w neiaint Owain a "
   "Meurig, meibion Gruffudd ap Maredudd, ond fe’i cyfrifid yn arglwydd ar Bowys gyfan.")
_l("srs-lloyd-rhodwydd", "II", "p. 492 and note 23", _V2,
   "In 1149 Owain Gwynedd showed his resolve to add Iâl to his lands by building a castle at Buddugre within its borders, "
   "commanding the pass from Dyffryn Clwyd; note: this was the well-known Castell (or Tomen) y Rhodwydd, in the township "
   "of Bodigre’r Iarll and the parish of Llanarmon; in Leland’s day it was a sheepfold, which he knew as Castell Cefn Du; "
   "‘Y Rhodwydd’ is explained as ‘the mound’; Buddugre was later divided between the lord of the commote and Valle "
   "Crucis Abbey.",
   "Yn 1149 dangosodd Owain Gwynedd ei fwriad i ychwanegu Iâl at ei diroedd drwy godi castell ym Muddugre o fewn ei "
   "ffiniau, yn rheoli’r bwlch o Ddyffryn Clwyd; nodyn: dyma’r Castell (neu’r Domen) y Rhodwydd adnabyddus, yn nhrefgordd "
   "Bodigre’r Iarll ym mhlwyf Llanarmon; yn nydd Leland gorlan ddefaid ydoedd, a adwaenai ef fel Castell Cefn Du; "
   "esbonnir ‘Y Rhodwydd’ fel ‘y domen’; rhannwyd Buddugre wedyn rhwng arglwydd y cwmwd ac Abaty Glyn y Groes.")
_l("srs-lloyd-1151", "II", "pp. 503–505", _V2,
   "In 1153 Maredudd and Rhys, sons of Gruffudd ap Rhys, destroyed the castle of Aberafan, held then, it seems likely, by "
   "Caradog ab Iestyn under the earl; in 1151 the sons of Gruffudd ap Rhys won most of northern Ceredigion and secured it "
   "by rebuilding the Clare stronghold of Ystrad Meurig, Hywel ab Owain having ruled between the Aeron and the Teifi; in 1158 Earl Roger of Clare garrisoned the castles lately held by "
   "Rhys at Ystrad Meurig, Castell Hywel, Aberdyfi, Dineirth and Llanrhystud.",
   "Yn 1153 dinistriodd Maredudd a Rhys, meibion Gruffudd ap Rhys, gastell Aberafan, a ddelid bryd hynny, mae’n debyg, gan "
   "Garadog ab Iestyn dan yr iarll; yn 1151 enillodd meibion Gruffudd ap Rhys y rhan fwyaf o ogledd Ceredigion a’i "
   "diogelu drwy ailgodi cadarnle’r Clariaid yn Ystrad Meurig, wedi i Hywel ab Owain lywodraethu rhwng Aeron a Theifi; yn 1158 gosododd yr Iarll Roger de Clare filwyr yn y "
   "cestyll a fu’n ddiweddar gan Rys yn Ystrad Meurig, Castell Hywel, Aberdyfi, Dineirth a Llanrhystud.")
_l("srs-lloyd-1162", "II", "p. 510 and note 58", _V2,
   "In 1162 Owain Gwynedd held Cyfeiliog and its castle of Tafolwern; Hywel ab Ieuaf of Arwystli took the castle by "
   "surprise but was driven out by Owain, who ravaged his lands as far as Llandinam, defeated him in a pitched battle and "
   "refortified the stronghold; note: the chronicles write ‘castellum de Walwern’ or ‘Dafalwern’, in modern form "
   "Tafolwern, and the true form may be the ‘dywalwern’ of the poet Cynddelw.",
   "Yn 1162 roedd Owain Gwynedd yn dal Cyfeiliog a’i gastell yn Nhafolwern; cipiodd Hywel ab Ieuaf o Arwystli y castell "
   "yn ddirybudd ond fe’i gyrrwyd allan gan Owain, a anrheithiodd ei diroedd hyd Landinam, ei orchfygu mewn brwydr a "
   "chryfhau’r cadarnle eto; nodyn: mae’r croniclau’n ysgrifennu ‘castellum de Walwern’ neu ‘Dafalwern’, Tafolwern heddiw, "
   "ac efallai mai’r ffurf gywir yw ‘dywalwern’ y bardd Cynddelw.")
_l("srs-lloyd-mochnant", "II", "pp. 520, 553", _V2,
   "In 1166 Owain ap Madog and Owain Cyfeiliog drove Iorwerth Goch out of Mochnant and divided it between them along the "
   "Rhaeadr, a line that became the lasting border between northern and southern Powys; at the council of Oxford in 1177 "
   "Owain Cyfeiliog was well known at the English court for his ready wit and highly esteemed by his people as a just and "
   "enlightened ruler; Gruffudd of Bromfield was then ruler of Maelor and Iâl.",
   "Yn 1166 gyrrodd Owain ap Madog ac Owain Cyfeiliog Iorwerth Goch o Fochnant a’i rannu rhyngddynt ar hyd y Rhaeadr, "
   "llinell a ddaeth yn ffin barhaol rhwng gogledd a de Powys; yng nghyngor Rhydychen yn 1177 roedd Owain Cyfeiliog yn "
   "adnabyddus yn llys Lloegr am ei ffraethineb parod ac yn uchel ei barch gan ei bobl fel rheolwr cyfiawn a goleuedig; "
   "Gruffudd o Faelor oedd rheolwr Maelor ac Iâl bryd hynny.")
_l("srs-lloyd-gloucester-1175", "II", "p. 545", _V2,
   "At the council of Gloucester on 29 June 1175 the Lord Rhys came at the head of the princes of the South, most of them "
   "his kin; from Morgannwg came Morgan ap Caradog ab Iestyn, who had succeeded his father at Aberafan and was the son of "
   "Rhys’s sister Gwladus, and Gruffudd of Senghenydd, son of Ifor Bach; Einion ap Rhys of Gwerthrynion was Rhys’s "
   "son-in-law.",
   "Yng nghyngor Caerloyw ar 29 Mehefin 1175 daeth yr Arglwydd Rhys ar flaen tywysogion y De, y rhan fwyaf ohonynt yn "
   "perthyn iddo; o Forgannwg daeth Morgan ap Caradog ab Iestyn, a ddilynodd ei dad yn Aberafan ac a oedd yn fab i "
   "Wladus chwaer Rhys, a Gruffudd o Senghennydd, mab Ifor Bach; roedd Einion ap Rhys o Wrtheyrnion yn fab-yng-nghyfraith "
   "i Rys.")
_l("srs-lloyd-1183", "II", "p. 572", _V2,
   "In the rising in Glamorgan after the death of Earl William in 1183, Morgan ap Caradog ab Iestyn, lord of Rhwng Nedd "
   "ac Afan in 1188, was most probably a prime mover, to judge from the danger to which the castle of Neath was brought.",
   "Yn y gwrthryfel ym Morgannwg wedi marw’r Iarll William yn 1183, Morgan ap Caradog ab Iestyn, arglwydd Rhwng Nedd ac "
   "Afan yn 1188, oedd un o’r prif symbylwyr yn ôl pob tebyg, a barnu wrth y perygl y daeth castell Castell-nedd iddo.")
_l("srs-lloyd-1193", "II", "pp. 578, 581", _V2,
   "On Christmas night 1193 the household troops of Maelgwn ap Rhys took the castle of Ystrad Meurig by assault with "
   "catapults; in 1195 the Lord Rhys, by stratagem, laid hold of his sons Rhys and Maredudd and held them in Ystrad Meurig "
   "castle; the next year he burned Carmarthen, took Colwyn and Radnor and forced Painscastle to surrender.",
   "Ar nos Nadolig 1193 cipiodd milwyr teulu Maelgwn ap Rhys gastell Ystrad Meurig â pheiriannau tafl; yn 1195 daliodd yr "
   "Arglwydd Rhys, drwy ystryw, ei feibion Rhys a Maredudd a’u cadw yng nghastell Ystrad Meurig; y flwyddyn wedyn llosgodd "
   "Gaerfyrddin, cipio Colwyn a Maesyfed a gorfodi Castell Paen i ildio.")
_l("srs-lloyd-strata-marcella", "II", "p. 599", _V2,
   "On 22 July 1170 a colony from Whitland was set up in the north; the bounty of Owain Cyfeiliog gave it a site in the "
   "commote of Ystrad Marchell, and the abbey, Strata Marcella, received lands in Penllyn, Edeyrnion and Cyfeiliog, where "
   "the grange of Talerddig stood among the broad grazing grounds around the head waters of the Severn.",
   "Ar 22 Gorffennaf 1170 sefydlwyd cangen o Hendy-gwyn yn y gogledd; rhoddodd haelioni Owain Cyfeiliog safle iddi yng "
   "nghwmwd Ystrad Marchell, a derbyniodd yr abaty, Ystrad Marchell, diroedd ym Mhenllyn, Edeirnion a Chyfeiliog, lle "
   "safai maenor Talerddig ymhlith y porfeydd eang o gwmpas blaenau Hafren.")
_l("srs-lloyd-1199-1208", "II", "pp. 617, 621", _V2,
   "By the end of 1198 Gruffudd ap Rhys had won all Ceredigion from Maelgwn except the castles of Cardigan and Ystrad "
   "Meurig; in 1208, when Llywelyn ab Iorwerth came into southern Powys, Maelgwn dismantled the castles of Aberystwyth, "
   "Ystrad Meurig and Dineirth so that an invader could not hold the north of the province against him.",
   "Erbyn diwedd 1198 roedd Gruffudd ap Rhys wedi ennill Ceredigion gyfan oddi ar Faelgwn ac eithrio cestyll Aberteifi ac "
   "Ystrad Meurig; yn 1208, pan ddaeth Llywelyn ab Iorwerth i dde Powys, datgymalodd Maelgwn gestyll Aberystwyth, Ystrad "
   "Meurig a Dineirth fel na allai goresgynnwr ddal gogledd y dalaith yn ei erbyn.")
_l("srs-lloyd-afan-later", "II", "pp. 674, 700, 703, 712", _V2,
   "Morgan Gam inherited Rhwng Nedd ac Afan from his father, Morgan ap Caradog ab Iestyn; in 1244 Gruffudd ap Gwenwynwyn’s "
   "English leanings brought an invasion of Cyfeiliog, and a royal letter names Tafolwern (‘Walwar’); on 5 February 1245 "
   "Herbert fitz Matthew was struck by a stone in a pass between Margam and Aberavon and fell to the warriors of Rhwng Nedd "
   "ac Afan; Morgan Gam (died 1241) left two sons, Lleision ap Morgan and Morgan Fychan "
   "(died 1288), who followed him in turn (Lloyd’s footnote; the Dictionary of Welsh Biography calls Morgan Fychan son of Morgan Gam) in the Welsh lordship of Afan.",
   "Etifeddodd Morgan Gam Rwng Nedd ac Afan gan ei dad, Morgan ap Caradog ab Iestyn; yn 1244 daeth goresgyniad ar "
   "Gyfeiliog oherwydd tueddiadau Seisnig Gruffudd ap Gwenwynwyn, ac mae llythyr brenhinol yn enwi Tafolwern (‘Walwar’); "
   "ar 5 Chwefror 1245 trawyd Herbert fitz Matthew gan garreg mewn bwlch rhwng Margam ac Aberafan a syrthiodd i ryfelwyr "
   "Rhwng Nedd ac Afan; gadawodd Morgan Gam (bu farw 1241) ddau fab, Lleision ap Morgan a Morgan "
   "Fychan (bu farw 1288), a’i dilynodd yn eu tro yn arglwyddiaeth Gymreig Afan.")

_l("srs-lloyd-1116", "II", "p. 434", _V2,
   "In the rising of Gruffudd ap Rhys in 1116, Razo, the castellan at Aberystwyth, drew reinforcements by night from the "
   "neighbouring castle of Ystrad Meurig before Gruffudd’s attack on Aberystwyth.",
   "Yng ngwrthryfel Gruffudd ap Rhys yn 1116, cafodd Razo, ceidwad castell Aberystwyth, atgyfnerthion liw nos o gastell "
   "cyfagos Ystrad Meurig cyn ymosodiad Gruffudd ar Aberystwyth.")
_l("srs-lloyd-poets", "II", "p. 533", _V2,
   "Skill on the harp was widely spread in Wales in this age, and poetry was not confined to the professional bards: Hywel "
   "ab Owain Gwynedd and Owain Cyfeiliog are found among the singers of the age.",
   "Roedd medr ar y delyn yn gyffredin yng Nghymru yn yr oes hon, ac nid i’r beirdd proffesiynol yn unig y perthynai "
   "barddoniaeth: ceir Hywel ab Owain Gwynedd ac Owain Cyfeiliog ymhlith cantorion yr oes.")

# ------------------------------------------------------------------ Brut y Tywysogion
_b("srs-brut-1136", "p. 163 (the year 1136)",
   "The sons of Gruffudd ap Cynan came the third time into Ceredigion and burned the castle of Ystrad Meurig, the castle of "
   "Llansteffan, the castle of Humphrey and Carmarthen.",
   "Daeth meibion Gruffudd ap Cynan y drydedd waith i Geredigion a llosgi castell Ystrad Meurig, castell Llansteffan, "
   "castell Humphrey a Chaerfyrddin.")
_b("srs-brut-1148", "pp. 175, 189 (the years 1148 and 1156)",
   "Owain son of Gruffudd ap Cynan built a castle in Iâl (‘Yale’); about the close of that year Madog ap Maredudd built "
   "the castle of Oswestry and gave Cyfeiliog to his nephews Owain and Meurig, sons of Gruffudd ap Maredudd; later, when "
   "the king had made peace with Owain, Iorwerth Goch son of Maredudd came to the castle of Iâl and burned it.",
   "Cododd Owain fab Gruffudd ap Cynan gastell yn Iâl; tua diwedd y flwyddyn honno cododd Madog ap Maredudd gastell "
   "Croesoswallt a rhoi Cyfeiliog i’w neiaint Owain a Meurig, meibion Gruffudd ap Maredudd; yn ddiweddarach, wedi i’r "
   "brenin wneud heddwch ag Owain, daeth Iorwerth Goch fab Maredudd i gastell Iâl a’i losgi.")
_b("srs-brut-1150", "pp. 181, 183 (the years 1150 and 1152)",
   "Cadell, Maredudd and Rhys, sons of Gruffudd ap Rhys, repaired the castle of Ystrad Meurig; the same year Hywel ab Owain "
   "repaired the castle of the son of Humphrey in the vale of Calettwr; in May of a later year Maredudd and Rhys together "
   "attacked the castle of Aberafan (‘Aber Avyn’), killed the garrison, burned the castle and carried off immense spoil "
   "and countless riches.",
   "Atgyweiriodd Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, gastell Ystrad Meurig; yr un flwyddyn atgyweiriodd "
   "Hywel ab Owain gastell mab Humphrey yn nyffryn Clettwr; ym mis Mai blwyddyn ddiweddarach ymosododd Maredudd a Rhys "
   "gyda’i gilydd ar gastell Aberafan (‘Aber Avyn’), lladd y garsiwn, llosgi’r castell a dwyn ysbail enfawr a golud "
   "dirifedi.")
_b("srs-brut-1158", "pp. 191–193 (the years 1157–1158)",
   "Earl Roger of Clare came to Ystrad Meurig about the calends of June and stocked that castle, the castle of Humphrey, "
   "Aberdyfi, Dineirth and Llanrhystud; then Einion son of Anarawd, the Lord Rhys’s young nephew, ‘lamenting the "
   "subjection of his own nation’, attacked the castle of Humphrey, slew its bravest knights and the whole garrison and "
   "carried off all its spoil; Rhys then attacked the castles of the earls and barons in Ceredigion and burned them.",
   "Daeth yr Iarll Roger de Clare i Ystrad Meurig tua chalan Mehefin a llenwi’r castell hwnnw, castell Humphrey, "
   "Aberdyfi, Dineirth a Llanrhystud; yna ymosododd Einion fab Anarawd, nai ifanc yr Arglwydd Rhys, ‘gan alaru dros "
   "ddarostyngiad ei genedl ei hun’, ar gastell Humphrey, lladd ei farchogion dewraf a’r holl garsiwn a dwyn ei holl "
   "ysbail; yna ymosododd Rhys ar gestyll yr ieirll a’r barwniaid yng Ngheredigion a’u llosgi.")
_b("srs-brut-1161", "p. 197 (the year 1161)",
   "Hywel son of Ieuaf got possession of the castle of Tafolwern in Cyfeiliog through treachery, and Owain Gwynedd fell "
   "into such grief that nothing could console him; then Owain led an army into Arwystli as far as Llandinam, and when "
   "about three hundred men of Arwystli under Hywel pursued the booty to the bank of the Severn he turned on them, so that "
   "scarcely a third escaped home; released from his sorrow, he repaired the castle.",
   "Cafodd Hywel fab Ieuaf gastell Tafolwern yng Nghyfeiliog drwy frad, a syrthiodd Owain Gwynedd i’r fath dristwch na "
   "allai dim ei gysuro; yna arweiniodd Owain fyddin i Arwystli hyd at Landinam, a phan erlidiodd tua thri chant o wŷr "
   "Arwystli dan Hywel yr ysbail hyd lan Hafren trodd arnynt, fel mai prin draean a ddihangodd adref; yn rhydd o’i dristwch, "
   "atgyweiriodd y castell.")
_b("srs-brut-1163", "p. 199 (the year 1163)",
   "When Rhys son of Gruffudd saw that the king kept nothing of what he had promised, he manfully entered the land of Earl "
   "Roger of Clare, burned the castle of Aber Rheidol and the castle of the son of Gwynion, and reconquered the whole of "
   "Ceredigion a second time; after that all the Welsh combined to drive out the French garrisons.",
   "Pan welodd Rhys fab Gruffudd nad oedd y brenin yn cadw dim o’r hyn a addawsai, aeth yn wrol i dir yr Iarll Roger de "
   "Clare, llosgi castell Aber Rheidol a chastell mab Gwynion, ac adennill Ceredigion gyfan yr eilwaith; wedi hynny unodd "
   "yr holl Gymry i yrru garsiynau’r Ffrancod allan.")
_b("srs-brut-1166", "p. 205 (the year 1166)",
   "Owain and Cadwaladr, sons of Gruffudd ap Cynan, and Rhys son of Gruffudd ap Rhys united against Owain Cyfeiliog, took "
   "Caereinion from him and gave it to Owain Fychan; from there they won Tafolwern, ‘and that was given to the lord Rhys, "
   "as it was said to have appertained to his dominion’.",
   "Unodd Owain a Chadwaladr, meibion Gruffudd ap Cynan, a Rhys fab Gruffudd ap Rhys yn erbyn Owain Cyfeiliog, cymryd "
   "Caereinion oddi arno a’i roi i Owain Fychan; oddi yno enillasant Dafolwern, ‘a rhoddwyd hwnnw i’r arglwydd Rhys, gan "
   "y dywedid ei fod yn perthyn i’w arglwyddiaeth ef’.")
_b("srs-brut-1177", "pp. 231, 241 (the years 1177, 1194 and 1195)",
   "In 1177 ‘the lord Rhys erected the castle of Rhaiadr Gwy’; in 1194 ‘the lord Rhys built the castle of Rhaiadr Gwy "
   "the second time’, and the same year the sons of Cadwallon demolished (or burned) it; in 1195 the Lord Rhys seized "
   "his sons Rhys and Maredudd at Ystrad Meurig and imprisoned them.",
   "Yn 1177 ‘cododd yr arglwydd Rhys gastell Rhaeadr Gwy’; yn 1194 ‘adeiladodd yr arglwydd Rhys gastell Rhaeadr Gwy yr "
   "eilwaith’, a’r un flwyddyn dymchwelodd (neu losgodd) meibion Cadwallon ef; yn 1195 daliodd yr Arglwydd Rhys ei "
   "feibion Rhys a Maredudd yn Ystrad Meurig a’u carcharu.")

# ------------------------------------------------------------------ Gerald, Nennius, DWB, Cadw
_GER_T = "The Itinerary through Wales"
_GER_BY = ("Gerald of Wales, translated by Sir Richard Colt Hoare (1806); Project Gutenberg",
           "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare (1806); Project Gutenberg")
CITES["srs-gerald-rhayader"] = src(
    "Gerald, Itinerary", "Gerallt, Hynt", f"{_GER_T}, Book I, chapter 1, with Hoare’s notes", _GER_BY[0], _GER_BY[1],
    "In the province of Warthrenion (Gwerthrynion), whose lord Einion was son-in-law to Prince Rhys, stood the church of "
    "St Germanus with the gold- and silver-covered staff of St Curig; Gerald names the castle of Raidergwy ‘which Rhys, son "
    "of Gruffydd, had lately built’; Hoare’s note: only the site of the castle built by Prince Rhys remains near the village, "
    "strongly placed on a natural rock above the Wye, which below the bridge forms a cataract.",
    "Yn nhalaith Gwrtheyrnion, yr oedd ei harglwydd Einion yn fab-yng-nghyfraith i’r Tywysog Rhys, safai eglwys Garmon "
    "gyda ffon Curig wedi’i gorchuddio ag aur ac arian; mae Gerallt yn enwi castell Rhaeadr Gwy ‘a godasai Rhys fab "
    "Gruffudd yn ddiweddar’; nodyn Hoare: dim ond safle’r castell a gododd y Tywysog Rhys sydd ar ôl ger y pentref, yn "
    "gadarn ar graig naturiol uwchben Gwy, sy’n ffurfio rhaeadr islaw’r bont.",
    url="https://www.gutenberg.org/ebooks/1148")
CITES["srs-gerald-morgan"] = src(
    "Gerald, Itinerary", "Gerallt, Hynt", f"{_GER_T}, Book I, chapters 7–8", _GER_BY[0], _GER_BY[1],
    "Near Margam the travellers forded the river Afan and, under the guidance of Morgan, eldest son of Caradog, went along "
    "the shore to the river Neath, the most dangerous river in south Wales for its quicksands; ‘we had Morgan, the prince of "
    "that country, as our conductor’; Gerald also names the four sons of Caradog son of Iestyn, nephews of Prince Rhys by "
    "his sister, Morgan, Maredudd, Owain and Cadwallon, who ruled in those parts for their father.",
    "Ger Margam rhydiodd y teithwyr afon Afan ac, o dan arweiniad Morgan, mab hynaf Caradog, aethant ar hyd y traeth i "
    "afon Nedd, afon fwyaf peryglus de Cymru oherwydd ei thywod sugno; ‘roedd gennym Forgan, tywysog y wlad honno, yn "
    "dywysydd’; mae Gerallt hefyd yn enwi pedwar mab Caradog fab Iestyn, neiaint y Tywysog Rhys drwy ei chwaer, Morgan, "
    "Maredudd, Owain a Chadwallon, a lywodraethai yn y parthau hynny dros eu tad.",
    url="https://www.gutenberg.org/ebooks/1148")
CITES["srs-historia"] = src(
    "Historia Brittonum", "Historia Brittonum", "History of the Britons (Historia Brittonum), §§ 47–48 and notes",
    "attributed to Nennius, translated by J. A. Giles; Project Gutenberg", "priodolir i Nennius, cyfieithiad J. A. Giles; Project Gutenberg",
    "Gwrtheyrn (Vortigern) reigned in Britain; the translator’s note says he is said to have been sovereign of the Dimetae, "
    "‘entirely a Briton’ and naturally supported by the native Britons; the Historia records that he built a stronghold in "
    "the kingdom of the Dimetae which he named Cair Guorthigirn, and that his son Pascent reigned in Builth and "
    "Guorthegirnaim, granted him by Ambrosius; Guorthegirnaim is glossed as the district around Rhayader.",
    "Teyrnasai Gwrtheyrn ym Mhrydain; dywed nodyn y cyfieithydd y dywedir iddo fod yn frenin y Demetae, ‘yn Frython yn "
    "llwyr’ ac yn naturiol â’r Brythoniaid brodorol o’i blaid; dywed yr Historia iddo godi cadarnle yn nheyrnas y Demetae "
    "a’i alw’n Gaer Wrtheyrn, ac i’w fab Pasgen deyrnasu ar Fuellt a Gwrtheyrnion, a roddwyd iddo gan Emrys; esbonnir "
    "Gwrtheyrnion fel yr ardal o gwmpas Rhaeadr.",
    url="https://www.gutenberg.org/ebooks/1972")
CITES["srs-cadw-craig"] = src(
    "Cadw", "Cadw", "Scheduled Monument Full Report: CM023, Craig-Gwrtheyrn",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "A hillfort in the community of Llanfihangel-ar-Arth, Carmarthenshire, probably of the Iron Age, covering 5½ acres; "
    "a rough stone enclosure with traces of hut circles in the rampart and circular hollows inside; the entrance on the "
    "gentlest slope to the south-west, covered by two additional ramparts, sunken below the ditch and walled on either "
    "side, with traces of a cobbled floor; of national importance.",
    "Bryngaer yng nghymuned Llanfihangel-ar-Arth, Sir Gaerfyrddin, o Oes yr Haearn yn ôl pob tebyg, yn cwmpasu 5½ erw; "
    "clostir o gerrig garw gydag olion cylchoedd cytiau yn y rhagfur a phantiau crwn y tu mewn; y fynedfa ar y llethr "
    "esmwythaf i’r de-orllewin, wedi’i gwarchod gan ddau ragfur ychwanegol, yn suddo islaw’r ffos ac wedi’i walio ar y "
    "naill ochr, gydag olion llawr cerrig crynion; o bwys cenedlaethol.",
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=2097")
CITES["srs-dwb-owain"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "OWAIN CYFEILIOG (c. 1130–1197), prince and poet",
    "David Myrddin Lloyd, Dictionary of Welsh Biography", "David Myrddin Lloyd, Y Bywgraffiadur Cymreig",
    "In 1149 Madog made him under-lord of Cyfeiliog; after Madog’s death in 1160 he held it in his own right; in 1170 he "
    "founded Strata Marcella; he handed rule to his son Gwenwynwyn about 1195, retired to Strata Marcella and died there in "
    "1197; Gerald counted him one of three Welsh princes conspicuous for the justice, wisdom and moderation of their rule; "
    "his poem the ‘Hirlas of Owain’, on the drinking horn passed round his war band, is the best picture of the campaigning "
    "life of a Welsh prince.",
    "Yn 1149 gwnaeth Madog ef yn is-arglwydd Cyfeiliog; wedi marw Madog yn 1160 daliodd ef yn ei hawl ei hun; yn 1170 "
    "sefydlodd Ystrad Marchell; trosglwyddodd yr awenau i’w fab Gwenwynwyn tua 1195, ymneilltuo i Ystrad Marchell a marw "
    "yno yn 1197; cyfrifai Gerallt ef yn un o dri thywysog yng Nghymru a oedd yn amlwg am gyfiawnder, doethineb a "
    "chymedroldeb eu llywodraeth; ei gerdd ‘Hirlas Owain’, am y corn yfed a âi o gwmpas ei osgordd, yw’r darlun gorau o "
    "fywyd ymgyrchu tywysog Cymreig.",
    url="https://biography.wales/article/s-OWAI-CYF-1130")
CITES["srs-dwb-morgan-gam"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "MORGAN GAM (died 1241), lord of Afan Wallia",
    "Thomas Jones Pierce, Dictionary of Welsh Biography", "Thomas Jones Pierce, Y Bywgraffiadur Cymreig",
    "Son of Morgan ap Caradog ap Iestyn, probably by Gwenllian daughter of Ifor Bach; he succeeded his elder brother "
    "Lleision about 1213 and, returning to his father’s policy of alliance with the Welsh princes, served Llywelyn ab "
    "Iorwerth well by harassing the Clare lords of Glamorgan; he died in February 1241 and was buried at Margam.",
    "Mab Morgan ap Caradog ap Iestyn, gan Wenllian ferch Ifor Bach yn ôl pob tebyg; dilynodd ei frawd hŷn Lleision tua "
    "1213 ac, gan ddychwelyd at bolisi ei dad o gynghrair â’r tywysogion Cymreig, gwasanaethodd Llywelyn ab Iorwerth yn dda "
    "drwy flino arglwyddi Clare Morgannwg; bu farw ym mis Chwefror 1241 a’i gladdu ym Margam.",
    url="https://biography.wales/article/s-MORG-GAM-1241")

# ------------------------------------------------------------------ Gatehouse, Castles of Wales, Calon Afan
_g("srs-gh-tafolwern", 655, "Domen Fawr, Tafolwern",
   "Grid reference SH89100263; recorded as Walwern, Waluernia, Walwar; motte 6 m high and 40 m across at the base, at the "
   "meeting of the Iaen and the Twymyn, with a bailey of 65 m by 50 m on the spit between the rivers, now damaged by a road; "
   "first named in 1149 when granted to Owain Cyfeiliog, last in 1244; after Madog ap Maredudd died in 1160 Cyfeiliog was taken over by Owain Gwynedd; the scheduling report calls it the castle of the "
   "Welsh prince and poet Owain Cyfeiliog (died 1197); Cadw scheduled monument MG065; Mill Cottage stands in the bailey.",
   "Cyfeirnod grid SH89100263; cofnodir fel Walwern, Waluernia, Walwar; tomen 6 m o uchder a 40 m ar draws ei gwaelod, "
   "lle mae Iaen a Thwymyn yn cwrdd, gyda beili 65 m wrth 50 m ar y tafod tir rhwng yr afonydd, a ddifrodwyd gan ffordd; "
   "enwir gyntaf yn 1149 pan roddwyd ef i Owain Cyfeiliog, ac olaf yn 1244; wedi marw Madog ap Maredudd yn 1160 cymerwyd Cyfeiliog gan Owain Gwynedd; mae’r adroddiad cofrestru’n ei alw’n gastell "
   "y tywysog a’r bardd Owain Cyfeiliog (bu farw 1197); heneb gofrestredig Cadw MG065; saif Mill Cottage yn y beili.")
_g("srs-gh-ystradmeurig", 178, "Ystrad Meurig Castle",
   "Grid reference SN70256750; an angular enclosure about 100 m by 82 m on the southern tip of a spur, with the "
   "foundations of a massive rectangular stone tower 18–20 m across, part of a complex at least 30 m across, and an inner "
   "oval enclosure; established about 1110, destroyed 1137, rebuilt and besieged in the later twelfth century, last "
   "recorded 1208; Cadw CD032; David Austin suggests that the site was once the royal llys or hall complex of the kings "
   "and princes of Ceredigion, centre of the estates that later formed the first grants to Strata Florida.",
   "Cyfeirnod grid SN70256750; clostir onglog tua 100 m wrth 82 m ar flaen deheuol trwyn o dir, gyda sylfeini tŵr "
   "petryal mawr o gerrig 18–20 m ar draws, rhan o gasgliad o adeiladau o leiaf 30 m ar draws, a chlostir hirgrwn mewnol; "
   "sefydlwyd tua 1110, dinistriwyd 1137, ailgodwyd a gwarchaewyd yn niwedd y ddeuddegfed ganrif, cofnodwyd olaf 1208; "
   "Cadw CD032; awgryma David Austin mai yma unwaith yr oedd llys brenhinol neu neuadd brenhinoedd a thywysogion "
   "Ceredigion, canolfan yr ystadau a ddaeth yn rhoddion cyntaf i Ystrad Fflur.")
_g("srs-gh-castellhywel", 139, "Castell Hywel, Llandysul",
   "Grid reference SN44044765; also recorded as Humphrey Castle and Castell Wmffre; a steep sub-circular mound on the "
   "western point of a spur above the valley of the Clettwr Fach, about 40 m across and 9.5 m high, with a level summit "
   "18 m across; ditched except on the west, where it rests on a 12 m scarp; identified with Humphrey’s Castle; Cadw CD084.",
   "Cyfeirnod grid SN44044765; cofnodir hefyd fel Castell Humphrey a Chastell Wmffre; tomen serth, led-gron ar bwynt "
   "gorllewinol trwyn o dir uwchben dyffryn Clettwr Fach, tua 40 m ar draws a 9.5 m o uchder, a’i phen gwastad 18 m ar "
   "draws; ffos o’i chwmpas heblaw ar y gorllewin, lle mae’n gorwedd ar lethr 12 m; fe’i cysylltir â Chastell Humphrey; "
   "Cadw CD084.")
_g("srs-gh-baglan", 458, "Plas Baglan",
   "Quoting RCAHMW (1991): a Welsh masonry castle that existed by the thirteenth century and was probably founded in the "
   "twelfth, on the edge of the ravine of Cwm Baglan, about 1.4 miles north-north-west of Aberavon castle and near St "
   "Baglan’s church; a ditched platform about 21 m square with a mortared wall and a tower or first-floor hall 17.37 m by "
   "10.06 m with walls 1.52 m thick; crude fan-tooling on some ashlar might suggest a twelfth-century date; named Bagelan in the Extent of 1262, when Morgan Fychan owed only a heriot of a horse "
   "and arms; probably the lords of Afan ruled from here before founding their borough at Aberavon about 1304; two "
   "branches of the family, descended from Rhys, younger brother of Lleision ap Morgan Fychan, stayed at Baglan after the lordship passed to Edward Despenser between 1359 and 1373, Plas "
   "Baglan represented in the fifteenth century by the poet Ieuan Gethin; the ‘Courte Baglan’ of 1570, abandoned early "
   "in the seventeenth century; if founded before 1200, its builder may have been Morgan ap Caradog, lord of Afan.",
   "Gan ddyfynnu’r Comisiwn Brenhinol (1991): castell carreg Cymreig a oedd yn bod erbyn y drydedd ganrif ar ddeg ac a "
   "sefydlwyd yn y ddeuddegfed yn ôl pob tebyg, ar ymyl ceunant Cwm Baglan, tua milltir a hanner i’r gogledd-ogledd-"
   "orllewin o gastell Aberafan a ger eglwys Sant Baglan; llwyfan tua 21 m wrth 21 m â ffos, gyda mur morter a thŵr neu "
   "neuadd llawr cyntaf 17.37 m wrth 10.06 m a’i muriau 1.52 m o drwch; gallai naddu garw ar rai o’r cerrig nadd awgrymu’r ddeuddegfed ganrif; enwir yn Bagelan yn Arolwg 1262, pan nad oedd "
   "Morgan Fychan yn ddyledus ond ebediw o farch ac arfau; o’r fan hon, mae’n debyg, y llywodraethai arglwyddi Afan cyn "
   "sefydlu eu bwrdeistref yn Aberafan tua 1304; arhosodd dwy gangen o’r teulu, yn disgyn o Rys, brawd iau Lleision ap Morgan Fychan, ym Maglan wedi i’r arglwyddiaeth fynd i "
   "Edward Despenser rhwng 1359 a 1373, a’r bardd Ieuan Gethin yn cynrychioli Plas Baglan yn y bymthegfed ganrif; ‘Courte "
   "Baglan’ 1570, a adawyd yn gynnar yn yr ail ganrif ar bymtheg; os fe’i sefydlwyd cyn 1200, efallai mai Morgan ap "
   "Caradog, arglwydd Afan, a’i cododd.")
_cw("srs-cw-rhodwydd", "tomen", "Tomen y Rhodwydd",
    "Built by Owain Gwynedd in 1149 with his taking of part of Powys, a very fine motte and bailey with wide views, near "
    "where the Nant y Garth pass (now the A525) and the Horseshoe Pass meet; burned in 1157 by Iorwerth Goch ap Maredudd of "
    "Powys; restored by King John’s forces in 1212; the motte is 20 m across the top and 7.8 m above its ditch; the bailey "
    "about 40 m across inside.",
    "Codwyd gan Owain Gwynedd yn 1149 pan gipiodd ran o Bowys, tomen a beili gwych gyda golygfeydd eang, ger lle mae "
    "bwlch Nant y Garth (yr A525 heddiw) a Bwlch yr Oernant yn cwrdd; llosgwyd yn 1157 gan Iorwerth Goch ap Maredudd o "
    "Bowys; adferwyd gan luoedd y Brenin John yn 1212; mae’r domen 20 m ar draws ei phen a 7.8 m uwchben ei ffos; mae’r "
    "beili tua 40 m ar draws y tu mewn.")
_cw("srs-cw-tafolwern", "talforn", "Talfolwern Castle",
    "Quoting Mike Salter: the low-lying motte between the Twymyn and the Rhiw Saeson, which may have been dammed to form "
    "moats, was probably built by Owain Cyfeiliog; it was the chief seat of the commote; by 1165 Owain Gwynedd had returned "
    "it to Owain Cyfeiliog; it was briefly held by Rhys ap Gruffudd and recovered by Owain Cyfeiliog, then held by his son "
    "Gwenwynwyn in the later twelfth century.",
    "Gan ddyfynnu Mike Salter: codwyd y domen isel rhwng Twymyn a Rhiw Saeson, a allai fod wedi’u cronni’n ffosydd dŵr, "
    "gan Owain Cyfeiliog yn ôl pob tebyg; prif sedd y cwmwd ydoedd; erbyn 1165 roedd Owain Gwynedd wedi’i dychwelyd i Owain "
    "Cyfeiliog; daliwyd hi am ychydig gan Rys ap Gruffudd ac fe’i hadenillwyd gan Owain Cyfeiliog, yna’i dal gan ei fab "
    "Gwenwynwyn yn niwedd y ddeuddegfed ganrif.")
_cw("srs-cw-rhayader", "rhayader", "Rhayader Castle",
    "John Northall: Rhaeadr Gwy sits on a low escarpment east of the Wye; the castle was on a bluff above the river, on a "
    "main route into Wales; the Lord Rhys is thought to have built it in 1177 to secure his border; the rocky platform is "
    "about 50 m by 40 m, with the river slope quarried into a sheer cliff and a rock-cut ditch, 10 m wide and at least 4 m "
    "deep near the probable gatehouse; like Rhys’s castles at Cilgerran, Cardigan, Dinefwr and Nevern it stands on high "
    "ground by cliffs, cut off by rock-cut ditches; rebuilt by the Mortimers about 1200; finally destroyed in 1231 by Llywelyn ab Iorwerth; still called a "
    "castle in 1316; cleared by a community effort in 1998, with information boards.",
    "John Northall: saif Rhaeadr Gwy ar sgarp isel i’r dwyrain o Wy; roedd y castell ar glogwyn uwchben yr afon, ar un o’r "
    "prif ffyrdd i Gymru; credir i’r Arglwydd Rhys ei godi yn 1177 i ddiogelu ei ffin; mae’r llwyfan creigiog tua 50 m wrth "
    "40 m, gyda llethr yr afon wedi’i chwarela’n glogwyn syth a ffos wedi’i thorri yn y graig, 10 m o led ac o leiaf 4 m o "
    "ddyfnder ger y porthdy tebygol; fel cestyll Rhys yng Nghilgerran, Aberteifi, Dinefwr a Nanhyfer saif ar dir uchel wrth "
    "glogwyni, wedi’i dorri i ffwrdd gan ffosydd yn y graig; ailgodwyd gan y Mortimeriaid tua 1200; dinistriwyd yn derfynol yn 1231 gan Lywelyn ab Iorwerth; fe’i "
    "gelwid yn gastell o hyd yn 1316; cliriwyd gan ymdrech gymunedol yn 1998, gyda byrddau gwybodaeth.")
CITES["srs-calon-afan"] = src(
    "Calon Afan", "Calon Afan", "Princes of Afan, chapters 4 (Where They Lived) and 6 (Other Local Sites)",
    "Calon Afan heritage project (calonafan.org)", "Prosiect treftadaeth Calon Afan (calonafan.org)",
    "In 1175 Morgan ap Caradog granted Margam Abbey grazing between the Afan and the Neath; Leland in the 1530s called Plas "
    "Baglan ‘an ancient house … where Ieuan Gethin ap Ieuan ap Leision dwelt’; fields across the ravine were called Gadlish "
    "Fach and Gadlish Isaf; Plas Baglan was left for Baglan Hall in the early 1600s; the castle of Aberavon stood just "
    "beside St Mary’s church, shown on the 1876 map as a rectangle about 55 m by 46 m inside a ditch about 13.5 m wide, and "
    "its last traces went in 1895 under Castle Street and Bailey Street; the borough kept a Constable of the castle and "
    "its civic ceremonies there until the nineteenth century; an anonymous Welsh englyn mourns its fallen walls.",
    "Yn 1175 rhoddodd Morgan ap Caradog hawl pori i Abaty Margam rhwng Afan a Nedd; galwodd Leland Blas Baglan yn y 1530au "
    "yn ‘hen dŷ … lle trigai Ieuan Gethin ap Ieuan ap Lleision’; gelwid caeau dros y ceunant yn Gadlys Fach a Gadlys Isaf; "
    "gadawyd Plas Baglan am Neuadd Baglan yn nechrau’r 1600au; safai castell Aberafan wrth ymyl eglwys y Santes Fair, a "
    "dengys map 1876 betryal tua 55 m wrth 46 m o fewn ffos tua 13.5 m o led, ac aeth ei olion olaf yn 1895 dan Castle "
    "Street a Bailey Street; cadwai’r fwrdeistref Gwnstabl y castell a’i seremonïau dinesig yno hyd y bedwaredd ganrif ar "
    "bymtheg; mae englyn Cymraeg dienw yn galaru am ei furiau syrthiedig.",
    url="https://calonafan.org/en/our-projects/princes-of-afan/chapter-4-where-they-lived")

LONG["southern-royal-seats"] = dict(
    en=[
        "The great courts of Wales are well known: Aberffraw in Gwynedd, Mathrafal in Powys, Dinefwr in Deheubarth. But no "
        "king or prince ruled from one place alone. Every kingdom was a web of smaller seats, each the centre of a commote, "
        "where the ruler came with his household, did justice and took in the dues of the land. Most of these lesser seats "
        "left little in writing, too little for a page of their own. So here are eight of them together, from the upper "
        "Dovey to the shore of Swansea Bay, each a place where the princes of Powys, Deheubarth and Morgannwg once held "
        "court or kept their land.[[cite:nfy-lloyd-llys,srs-gh-ystradmeurig]]",
        "|| Powys | Tafolwern in Cyfeiliog; Tomen y Rhodwydd in Iâl[[cite:srs-lloyd-cyfeiliog-land,srs-lloyd-rhodwydd]]",
        "|| Deheubarth | Ystrad Meurig, Castell Hywel, Craig Gwrtheyrn and Rhayader[[cite:srs-gh-ystradmeurig,srs-brut-1177]]",
        "|| Morgannwg | Aberavon and Plas Baglan, seats of the lords of Afan[[cite:srs-lloyd-afan,srs-gh-baglan]]",
        "|| Builders | Owain Cyfeiliog, Owain Gwynedd, Hywel ab Owain, the Lord Rhys, Morgan ap Caradog[[cite:srs-dwb-owain,srs-brut-1150]]",
        "## Every Kingdom Had Its Courts",
        "In the old laws of Wales a kingdom was made of cantrefs, and every cantref of commotes. Each commote had its llys, "
        "the ruler’s court. Twice a year the free trefs of the land brought food to keep the king’s household. Round the "
        "court lay the king’s own pastures and the board land that fed his table, and at its gates stood the maerdref, the "
        "hamlet of the men who worked that land. The court itself was a group of timber buildings inside a strong wall. "
        "A porter kept the gate, a watchman stood guard through the night, and the hall rested on great wooden posts, with "
        "the door between them.[[cite:nfy-lloyd-llys]]",
        "When the Normans came, many of these courts took on a new look. A prince who meant to hold his land now needed a "
        "mound, a ditch and a tower, and the old court and the new castle often stood on the same spot or close by. So the "
        "royal seats on this page are a mix: a hillfort that kept the name of a king of the Britons, earthen mounds raised "
        "by the princes, a castle that the Lord Rhys cut into the rock above the Wye, and a stone tower hidden in a wooded "
        "ravine above Swansea Bay. At Ystrad Meurig the archaeologist David Austin has gone further, and suggests that the "
        "earthworks there were once the royal hall of the kings of Ceredigion themselves.[[cite:srs-gh-ystradmeurig]]",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> place-llys-nefyn.html | Llys Nefyn, a royal court of Gwynedd",
        "## Powys: Tafolwern, the Seat of Owain Cyfeiliog",
        "Cyfeiliog was the westernmost commote of Powys. It ran down the upper Dovey until it just touched the sea at the "
        "head of the estuary. Because it lay where Gwynedd, Powys and Deheubarth met, it was fought over again and again, "
        "and its chief stronghold was at Tafolwern, near Llanbrynmair.[[cite:srs-lloyd-cyfeiliog-land]] The "
        "chronicles write the name as Walwern or Dafalwern, and the poet Cynddelw may have kept its oldest form, "
        "Dywalwern.[[cite:srs-lloyd-1162]]",
        "In 1149 Madog ap Maredudd, the last king of all Powys, gave Cyfeiliog to his nephews Owain and Meurig, the sons of "
        "his brother Gruffudd.[[cite:srs-brut-1148,srs-lloyd-owain-cyfeiliog]] There were two famous Owains in Wales at "
        "that time, and so people named them by their lands: one was Owain of Gwynedd, the other Owain of Cyfeiliog. The "
        "name stuck. Owain Cyfeiliog became one of the great princes of his age, a warrior and a poet.[[cite:srs-lloyd-poets]] Gerald of Wales "
        "counted him among the three princes of Wales most famous for the justice, wisdom and moderation of their rule, "
        "and his own poem, the Hirlas of Owain, about the long blue drinking horn passed round his war band, is the best "
        "picture that has come down of a Welsh prince and his men on campaign.[[cite:srs-dwb-owain]] At the English court he was "
        "known for his quick wit, and at home his people held him in high esteem as a just and enlightened "
        "ruler.[[cite:srs-lloyd-mochnant]]",
        "Tafolwern sits low, where two little rivers meet, the Twymyn and the Iaen, and the streams may once have been "
        "dammed to fill its moats. The mound is about 6 metres high and 40 metres across at the base, with its bailey on "
        "the spit of land between the waters. Today a road runs round it and a cottage stands in the bailey, but the mound "
        "is protected by law as the castle of the prince and poet.[[cite:srs-gh-tafolwern,srs-cw-tafolwern]]",
        "Its story is full of change. After Madog died in 1160 Owain Gwynedd took Cyfeiliog. In 1162 Hywel ab Ieuaf, lord "
        "of Arwystli, seized the castle by a trick, and the chronicle says Owain Gwynedd fell into such grief that nothing "
        "could comfort him. He led an army into Arwystli as far as Llandinam, turned on the three hundred men of Arwystli who "
        "pursued him to the banks of the Severn, and came home and rebuilt the castle.[[cite:srs-brut-1161,srs-lloyd-1162]] "
        "By 1165 it was back in the hands of Owain Cyfeiliog. In 1167 Owain Gwynedd and the Lord Rhys won it again, and "
        "Tafolwern was given to Rhys, ‘as it was said to have appertained to his dominion’, a sign of how the old borders "
        "of Deheubarth reached up towards the Dovey. Owain Cyfeiliog soon won his lands back.[[cite:srs-brut-1166,srs-cw-tafolwern]]",
        "The prince who ruled from here also gave to the Church. In 1170 Owain Cyfeiliog gave the site of the abbey of "
        "Strata Marcella beside the Severn, and the monks were given the grange of Talerddig in Cyfeiliog, among the wide "
        "grazing grounds near the head of the Severn. Around 1195 he handed his rule to his son Gwenwynwyn, retired to his "
        "abbey and died there in 1197.[[cite:srs-lloyd-strata-marcella,srs-dwb-owain]] Tafolwern stayed a seat of his "
        "line: Gwenwynwyn held it after him, and it is last heard of in 1244, when Owain’s grandson Gruffudd ap Gwenwynwyn was "
        "shut up there.[[cite:srs-gh-tafolwern,srs-lloyd-afan-later]]",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog, prince and poet of Powys",
        "-> place-mathrafal.html | Mathrafal, the chief court of Powys",
        "-> person-gwenwynwyn.html | Gwenwynwyn, prince of Powys",
        "## Powys: Tomen y Rhodwydd in Iâl",
        "Iâl is the high country south of the Vale of Clwyd, around Llandegla and Llanarmon. It was a land of Powys, and "
        "later Gruffudd of Bromfield, son of Madog ap Maredudd, ruled it with Maelor.[[cite:srs-lloyd-mochnant]] In 1149 "
        "Owain Gwynedd, pushing his borders east, built a castle at Buddugre inside Iâl, where it commanded the pass from "
        "Dyffryn Clwyd. That castle is the great mound now called Tomen y Rhodwydd, in the township of Bodigre’r Iarll in "
        "the parish of Llanarmon.[[cite:srs-brut-1148,srs-lloyd-rhodwydd]]",
        "The name means ‘the mound of the mound’, for ‘y rhodwydd’ itself seems to have meant a mound. In Leland’s day, in "
        "the sixteenth century, the place was a sheepfold, and he knew it as Castell Cefn Du. Later Buddugre was divided "
        "between the lord of the commote and the monks of Valle Crucis, which is why the names Bodigre’r Iarll, the earl’s "
        "part, and Bodigre’r Abad, the abbot’s part, are still found there.[[cite:srs-lloyd-rhodwydd]]",
        "It is still one of the finest mottes in Wales. The mound stands 7.8 metres above the bottom of its ditch and is "
        "20 metres across the top, and the bailey beside it is about 40 metres across. It looks out over the meeting of two "
        "old roads into the hills, the pass of Nant y Garth, now the A525, and the way over from the Dee valley by the "
        "Horseshoe Pass.[[cite:srs-cw-rhodwydd]] The men of Powys did not leave it to Gwynedd for long: a few years later "
        "Iorwerth Goch son of Maredudd came to the castle of Iâl and burned it.[[cite:srs-brut-1148]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, king of Gwynedd",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, the last king of all Powys",
        "## Deheubarth: Ystrad Meurig, a Royal Seat of Ceredigion",
        "Ystrad Meurig lies in the hills of north Ceredigion, close to Strata Florida. The castle earthworks sit on the "
        "southern tip of a spur: an angular enclosure about 100 metres long and 82 metres wide, with the foundations of a "
        "great rectangular stone tower, 18 to 20 metres across, inside it, part of a group of buildings at least 30 metres "
        "across. Usually the place has been called a castle of the Clare lords who seized Ceredigion. But when David "
        "Austin looked closely, he found the site far more complex, and he suggests that here was once the llys, the royal "
        "hall, of the kings and princes of Ceredigion, the centre of the estates that later went to Strata Florida as its "
        "first gifts.[[cite:srs-gh-ystradmeurig]]",
        "The written story begins with the Normans. Gilbert fitz Richard built a castle at Ystrad Meurig after he took "
        "Ceredigion, and in 1116 its garrison rode by night to help Aberystwyth against Gruffudd ap Rhys.[[cite:srs-lloyd-ceredigion-castles,srs-lloyd-1116]] "
        "In 1136, the year the Cymry rose across the south, the sons of Gruffudd ap Cynan came into Ceredigion for the "
        "third time and burned Ystrad Meurig, Humphrey’s Castle and Carmarthen.[[cite:srs-brut-1136,srs-lloyd-1136]]",
        "Then Deheubarth took it back. In 1151 the young sons of Gruffudd ap Rhys, Cadell, Maredudd and Rhys, won northern "
        "Ceredigion and secured it by rebuilding the stronghold of Ystrad Meurig.[[cite:srs-brut-1150,srs-lloyd-1151]] "
        "Rhys, the youngest, would become the Lord Rhys. In 1158 the king forced him to give up Ceredigion, and Earl Roger "
        "of Clare garrisoned Ystrad Meurig and the other castles.[[cite:srs-brut-1158,srs-lloyd-1151]] It did not last. "
        "In 1163 Rhys rose again and won back the whole of Ceredigion a second time, and all the Welsh joined together to drive out the foreign garrisons.[[cite:srs-brut-1163]]",
        "In the last years of the Lord Rhys his sons began to strive among themselves for the inheritance. On Christmas "
        "night in 1193 Maelgwn’s men took Ystrad Meurig with catapults, and in 1195 the old prince, by a stratagem, took "
        "his sons Rhys and Maredudd and held them safe in Ystrad Meurig, before leading his last great campaign of "
        "1196.[[cite:srs-lloyd-1193,srs-brut-1177]] After his death, when Gruffudd ap Rhys won the rest of Ceredigion, Ystrad Meurig held out with "
        "Cardigan, and in 1208, when Llywelyn ab Iorwerth came south, Maelgwn took it down so that no one "
        "could use it against him.[[cite:srs-lloyd-1199-1208]] That is the last the chronicle says of it.",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "-> place-strataflorida.html | Strata Florida, the abbey of the princes",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## Deheubarth: Castell Hywel in the Vale of the Cletwr",
        "In the green country north of Llandysul, above the valley of the Clettwr Fach, stands a steep round mound. It is "
        "about 40 metres across and 9.5 metres high, with a flat top 18 metres wide, and on the west it rests on a scarp "
        "12 metres above the valley floor.[[cite:srs-gh-castellhywel]] It began as the castle of a Norman called Humphrey, "
        "set up in the valley of the Cletwr after Ceredigion was taken.[[cite:srs-lloyd-ceredigion-castles]] In 1136 the "
        "sons of Gruffudd ap Cynan burned it.[[cite:srs-brut-1136]]",
        "Its name comes from the man who made it Welsh. In 1151 Hywel ab Owain Gwynedd, the warrior poet who then held "
        "southern Ceredigion for Gwynedd,[[cite:srs-lloyd-1151,srs-lloyd-poets]] repaired ‘the castle of the son of Humphrey in the vale of Calettwr’, and from "
        "then on it was Castell Hywel, Hywel’s castle.[[cite:srs-brut-1150,srs-lloyd-ceredigion-castles]] Hywel was one "
        "of the princes who were poets as well as warriors, and the mound above the Cletwr is a quiet monument to "
        "him.[[cite:srs-lloyd-poets]]",
        "When Earl Roger of Clare came into Ceredigion in 1158 he stocked Castell Hywel with his men. The answer came from "
        "the house of Dinefwr. Einion son of Anarawd, the Lord Rhys’s young nephew, ‘lamenting the subjection of his own "
        "nation’, fell on the castle of Humphrey, overcame its bravest knights and all the garrison, and carried away its "
        "spoil. After that Rhys himself went through Ceredigion and burned the castles of the earls and "
        "barons.[[cite:srs-brut-1158,srs-lloyd-1151]]",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, poet and prince",
        "## Deheubarth: Craig Gwrtheyrn, the Fort of Gwrtheyrn",
        "About four miles south of Castell Hywel, beside the Teifi near Llandysul, rises a steep hill called Craig "
        "Gwrtheyrn, Gwrtheyrn’s rock. It carries the name of one of the first great kings of the Britons after Rome. "
        "Gwrtheyrn Gwrthenau, whom the English call Vortigern, began his reign, by the reckoning of the Historia "
        "Brittonum, in AD 425.[[cite:p3-wcd-gwrtheyrn]] He was, says the translator of the Historia, said to have been "
        "king of the Dimetae, the people of Dyfed, ‘entirely a Briton’, and the native Britons stood behind "
        "him.[[cite:srs-historia]]",
        "The Historia, written about AD 830, records that he built a stronghold of his own in the kingdom of the Dimetae and "
        "named it Cair Guorthigirn, Gwrtheyrn’s fortress.[[cite:srs-historia]] An older book that the Historia draws on, "
        "the Book of Saint Garmon, puts his citadel on the river Teifi, and the scholar Peter Bartrum took that to be Craig "
        "Gwrtheyrn, in the parish of Llanfihangel-ar-Arth, with Ffynnon Armon, Garmon’s well, at its "
        "foot.[[cite:p3-wcd-gwrtheyrn]]",
        "The hill is a true fortress. Cadw protects it as a hillfort of national importance, probably first built in the "
        "Iron Age. Its rough stone wall encloses five and a half acres, with traces of round huts in the rampart and round "
        "hollows inside. The entrance climbs the gentlest slope, on the south-west, where two extra ramparts guard the "
        "road up, and the way in is sunk below the ditch, walled on both sides and once paved with "
        "cobbles.[[cite:srs-cadw-craig]] No charter tells us who held it in the age of the princes. What the name keeps is "
        "the memory, handed down in Dyfed, that a king of the Britons once made this hill his seat.",
        "-> person-gwrtheyrn.html | Gwrtheyrn, king of the Britons",
        "-> place-nant-gwrtheyrn.html | Nant Gwrtheyrn, Gwrtheyrn’s valley in Llŷn",
        "## Deheubarth: Rhayader, the Lord Rhys’s Castle on the Wye",
        "Rhayader takes its name from the waterfall on the Wye, Rhaeadr Gwy. The commote around it was Gwerthrynion, the "
        "land of Gwrtheyrn, and its early lords traced their line to Gwrtheyrn Gwrthenau himself.[[cite:srs-lloyd-gwerthrynion]] "
        "The Historia says that his son Pascent reigned over Builth and Gwerthrynion, granted to him by "
        "Ambrosius.[[cite:srs-historia]] So the Lord Rhys, when he built here, was building in one of the oldest royal "
        "lands of the Britons.",
        "In 1177, says the chronicle, ‘the lord Rhys erected the castle of Rhaiadr Gwy’.[[cite:srs-brut-1177]] It was the "
        "height of his power. Two years before, at Gloucester, he had led all the princes of the south before the king, and "
        "the lord of Gwerthrynion, Einion ap Rhys, was his son-in-law.[[cite:srs-lloyd-gloucester-1175]] When Gerald of "
        "Wales came this way in 1188 he called it the castle ‘which Rhys, son of Gruffydd, had lately built’, close to the "
        "church of Saint Garmon at St Harmon, where the gold- and silver-covered staff of Saint Curig was kept.[[cite:srs-gerald-rhayader]]",
        "The castle stood on a bluff above the river, on one of the main roads into Wales. Its rocky platform is about 50 "
        "metres by 40. The slope to the river was quarried into a sheer cliff, and a deep ditch, 10 metres wide and at "
        "least 4 metres deep near the gate, was cut through the solid rock. The same plan, high ground by a cliff cut off "
        "by a rock-cut ditch, is found at the Lord Rhys’s other castles at Cilgerran, Cardigan, Dinefwr and "
        "Nevern.[[cite:srs-cw-rhayader]]",
        "In 1194 Rhys built the castle of Rhaiadr Gwy ‘the second time’, though the same year the sons of Cadwallon of "
        "Maelienydd pulled it down.[[cite:srs-brut-1177]] The Mortimers held it later, and Llywelyn ab Iorwerth destroyed it "
        "for good in 1231. In 1998 the people of the town cleared the site of undergrowth and put up boards to tell its "
        "story.[[cite:srs-cw-rhayader]]",
        "-> place-dinefwr.html | Dinefwr, the chief court of Deheubarth",
        "-> place-cardigan.html | Cardigan, where the Lord Rhys held the first Eisteddfod",
        "## Morgannwg: Aberavon and the Lords of Afan",
        "When Robert fitz Hamon took the lowlands of Morgannwg, the land between the rivers Neath and Afan was left to the "
        "old royal line. Caradog, son of Iestyn ap Gwrgant, the last king of Morgannwg, became lord of Rhwng Nedd ac Afan, "
        "and he was the first of a line who long held the district with its castle and borough of "
        "Aberavon.[[cite:srs-lloyd-afan]] Caradog married Gwladus, sister of the Lord Rhys, and so the lords of Afan were "
        "kin to the house of Dinefwr.[[cite:srs-lloyd-gloucester-1175,srs-gerald-morgan]]",
        "In May 1153 Maredudd and Rhys, sons of Gruffudd ap Rhys, attacked the castle of Aberavon, killed the garrison, "
        "burned the castle and carried off great spoil.[[cite:srs-brut-1150]] J. E. Lloyd thought it was then held by "
        "Caradog under the Earl of Gloucester; others think it was a Norman post, which would explain why Rhys and his "
        "brother struck it while their own sister’s family held the land around.[[cite:srs-lloyd-1151,srs-calon-afan]]",
        "Caradog’s son Morgan ap Caradog was the greatest of the lords of Afan. He stood beside his uncle the Lord Rhys at "
        "Gloucester in 1175.[[cite:srs-lloyd-gloucester-1175]] He gave the monks of Margam grazing on his land between the "
        "Afan and the Neath.[[cite:srs-calon-afan]] When the lowland of Glamorgan rose in 1183, Morgan was most likely one "
        "of its leaders, and the castle of Neath was brought into great danger.[[cite:srs-lloyd-1183]] In 1188, when "
        "Gerald of Wales and Archbishop Baldwin came along the coast, they forded the Afan near Margam and went on ‘under "
        "the guidance of Morgan, eldest son of Caradoc’ across the treacherous sands to the Neath: ‘we had Morgan, the "
        "prince of that country, as our conductor’.[[cite:srs-gerald-morgan]]",
        "His son Morgan Gam went back to his father’s way of standing with the Welsh princes, and served Llywelyn ab "
        "Iorwerth well against the Clare lords of Glamorgan. He died in 1241 and was buried at Margam.[[cite:srs-dwb-morgan-gam]] "
        "In 1245 the warriors of Rhwng Nedd ac Afan caught the English knight Herbert fitz Matthew in a pass between "
        "Margam and Aberavon, and he fell to a stone.[[cite:srs-lloyd-afan-later]] Morgan Gam’s line went on through his "
        "two sons, Lleision and Morgan Fychan, who held Afan in turn.[[cite:srs-lloyd-afan-later]]",
        "The castle of Aberavon stood beside St Mary’s church. The map of 1876 still showed it as a great rectangle about "
        "55 metres by 46 inside a ditch some 13.5 metres wide, larger than Plas Baglan. Its last traces went in 1895 under "
        "new terraces, and the streets were named for it, Castle Street and Bailey Street. Long after the lords were gone "
        "the town kept a Constable of the castle and held its civic ceremonies there, and an unknown Cymraeg poet mourned "
        "its fallen walls, ‘once so strong’.[[cite:srs-calon-afan]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last king of Morgannwg",
        "-> place-margam.html | Margam, the abbey of the lords of Afan",
        "-> place-neath-castle.html | Neath Castle",
        "## Morgannwg: Plas Baglan, the Hidden Court",
        "About a mile and a half north of old Aberavon, on the edge of the steep ravine of Cwm Baglan and close to the old "
        "church of Saint Baglan, are the ruins of Plas Baglan. For a long time it was taken for a gentleman’s house. The "
        "Royal Commission showed it was a strong Welsh castle of stone, standing by the thirteenth century and probably "
        "founded in the twelfth. A ditch cut off a platform about 21 metres square, and in its north-west corner stood a "
        "great tower or first-floor hall, 17 metres long and 10 wide, with walls a metre and a half thick. Some of its dressed "
        "stones carry a rough tooling that may point to the twelfth century.[[cite:srs-gh-baglan]]",
        "No chronicle names it. But in the survey of 1262 the lord’s place is called Bagelan, and the Commission thought "
        "the lords of Afan most likely ruled their land from here, deep in the woods, before they founded their borough at "
        "Aberavon around 1304. If it was built before 1200, its builder may well have been Morgan ap Caradog "
        "himself.[[cite:srs-gh-baglan]] Across the ravine two fields were still called Gadlish Fach and Gadlish Isaf, and "
        "the ‘lis’ in such names often stands for llys, the court.[[cite:srs-calon-afan,nfy-castleguide]]",
        "When the main line of the lords ended, two branches of the family stayed on at Baglan, descended from Rhys, a "
        "younger brother of Lleision ap Morgan Fychan. Plas Baglan became a house of Welsh poetry. In the fifteenth century "
        "it was the home of the gentleman poet Ieuan Gethin ab Ifan ap Lleision, and when Leland came by in the 1530s he "
        "called it ‘an ancient house … where Ieuan Gethin ap Ieuan ap Leision dwelt’.[[cite:srs-gh-baglan,srs-calon-afan]] "
        "The family moved to Baglan Hall early in the seventeenth century, and the old court was left to the "
        "trees.[[cite:srs-calon-afan]]",
        "## What These Seats Tell Us",
        "Put these eight places side by side and a picture of Welsh rule appears. A prince of Powys kept his seat on a "
        "mound where two rivers meet below the Dovey hills. A king of Gwynedd raised a great earthwork to hold a mountain "
        "pass in Iâl. The sons of Gruffudd ap Rhys won back the old royal centre of Ceredigion at Ystrad Meurig, and a poet "
        "prince gave his own name to a Norman mound on the Cletwr. The Lord Rhys cut his castle into the rock above the "
        "Wye in the land of Gwrtheyrn, whose name was still on a hill above the Teifi. And on the coast of Morgannwg the "
        "heirs of the last king of Glamorgan held their land for two centuries more from their castles at Aberavon and "
        "Baglan.[[cite:srs-gh-ystradmeurig,srs-brut-1177,srs-lloyd-afan]]",
        "None of these places has a hall standing today. Most are grassy mounds, a few stones, a hilltop wall or a "
        "street name. Yet each was a working centre of Welsh rule, where the dues of a commote came in, where a prince’s "
        "household ate and slept, and where his men gathered before they rode out. They show that the kingdoms of Wales "
        "were not held from one great palace but from a whole countryside of courts, and that the princes kept them, "
        "rebuilt them and won them back again and again.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> place-llys-nefyn.html | Llys Nefyn, a royal court of Gwynedd",
        "-> place-mathrafal.html | Mathrafal, the chief court of Powys",
        "-> place-dinefwr.html | Dinefwr, the chief court of Deheubarth",
        "-> place-castell-dinas-talgarth.html | Castell Dinas, Talgarth",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-gwrtheyrn.html | Gwrtheyrn, king of the Britons",
    ],
    cy=[
        "Mae llysoedd mawr Cymru’n adnabyddus: Aberffraw yng Ngwynedd, Mathrafal ym Mhowys, Dinefwr yn Neheubarth. Ond "
        "ni lywodraethodd yr un brenin na thywysog o un lle yn unig. Gwe o seddau llai oedd pob teyrnas, pob un yn ganolfan "
        "cwmwd, lle deuai’r rheolwr gyda’i lys i weinyddu cyfiawnder a derbyn dyledion y wlad. Ychydig iawn a ysgrifennwyd am "
        "y rhan fwyaf o’r seddau llai hyn, rhy ychydig i dudalen yr un. Felly dyma wyth ohonynt gyda’i gilydd, o flaenau "
        "Dyfi hyd lan Bae Abertawe, pob un yn lle y bu tywysogion Powys, Deheubarth a Morgannwg unwaith yn cynnal llys neu’n "
        "dal eu tir.[[cite:nfy-lloyd-llys,srs-gh-ystradmeurig]]",
        "|| Powys | Tafolwern yng Nghyfeiliog; Tomen y Rhodwydd yn Iâl[[cite:srs-lloyd-cyfeiliog-land,srs-lloyd-rhodwydd]]",
        "|| Deheubarth | Ystrad Meurig, Castell Hywel, Craig Gwrtheyrn a Rhaeadr[[cite:srs-gh-ystradmeurig,srs-brut-1177]]",
        "|| Morgannwg | Aberafan a Phlas Baglan, seddau arglwyddi Afan[[cite:srs-lloyd-afan,srs-gh-baglan]]",
        "|| Adeiladwyr | Owain Cyfeiliog, Owain Gwynedd, Hywel ab Owain, yr Arglwydd Rhys, Morgan ap Caradog[[cite:srs-dwb-owain,srs-brut-1150]]",
        "## Roedd Llysoedd gan Bob Teyrnas",
        "Yn hen gyfreithiau Cymru roedd teyrnas wedi’i gwneud o gantrefi, a phob cantref o gymydau. Roedd gan bob cwmwd ei "
        "lys, llys y rheolwr. Ddwywaith y flwyddyn dôi trefi rhydd y wlad â bwyd i gynnal llys y brenin. O gwmpas y llys "
        "roedd porfeydd y brenin ei hun a’r tir bwrdd a fwydai ei fwrdd, ac wrth y pyrth safai’r faerdref, pentref y dynion "
        "a weithiai’r tir hwnnw. Casgliad o adeiladau pren o fewn mur cryf oedd y llys ei hun. Cadwai porthor y porth, "
        "safai gwyliwr ar ddyletswydd drwy’r nos, a gorffwysai’r neuadd ar byst pren mawr, a’r drws rhyngddynt.[[cite:nfy-lloyd-llys]]",
        "Pan ddaeth y Normaniaid, cafodd llawer o’r llysoedd hyn wedd newydd. Roedd ar dywysog a fynnai ddal ei dir angen "
        "tomen, ffos a thŵr bellach, ac yn aml safai’r hen lys a’r castell newydd ar yr un fan neu’n agos. Felly cymysgedd "
        "yw’r seddau brenhinol ar y dudalen hon: bryngaer a gadwodd enw brenin y Brythoniaid, tomenni pridd a godwyd gan y "
        "tywysogion, castell a dorrodd yr Arglwydd Rhys i’r graig uwchben Gwy, a thŵr carreg ynghudd mewn ceunant coediog "
        "uwchben Bae Abertawe. Yn Ystrad Meurig mae’r archaeolegydd David Austin wedi mynd ymhellach, gan awgrymu mai neuadd "
        "frenhinol brenhinoedd Ceredigion eu hunain oedd yno unwaith.[[cite:srs-gh-ystradmeurig]]",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> place-llys-nefyn.html | Llys Nefyn, un o lysoedd brenhinol Gwynedd",
        "## Powys: Tafolwern, Sedd Owain Cyfeiliog",
        "Cyfeiliog oedd cwmwd mwyaf gorllewinol Powys. Rhedai i lawr Dyfi uchaf nes cyffwrdd â’r môr ym mhen yr aber. Gan "
        "ei fod lle cyfarfyddai Gwynedd, Powys a Deheubarth, ymladdwyd drosto dro ar ôl tro, ac roedd ei brif gadarnle yn "
        "Nhafolwern, ger Llanbryn-mair.[[cite:srs-lloyd-cyfeiliog-land]] Mae’r croniclau’n ysgrifennu’r enw "
        "fel Walwern neu Dafalwern, ac efallai i’r bardd Cynddelw gadw’r ffurf hynaf, Dywalwern.[[cite:srs-lloyd-1162]]",
        "Yn 1149 rhoddodd Madog ap Maredudd, brenin olaf Powys gyfan, Gyfeiliog i’w neiaint Owain a Meurig, meibion ei "
        "frawd Gruffudd.[[cite:srs-brut-1148,srs-lloyd-owain-cyfeiliog]] Roedd dau Owain enwog yng Nghymru bryd hynny, ac "
        "felly enwyd hwy wrth eu tiroedd: un oedd Owain Gwynedd, a’r llall Owain Cyfeiliog. Glynodd yr enw. Daeth Owain "
        "Cyfeiliog yn un o dywysogion mawr ei oes, yn rhyfelwr ac yn fardd.[[cite:srs-lloyd-poets]] Cyfrifai Gerallt Gymro ef ymhlith tri "
        "thywysog Cymru a oedd enwocaf am gyfiawnder, doethineb a chymedroldeb eu llywodraeth, a’i gerdd ei hun, Hirlas "
        "Owain, am y corn yfed hir glas a âi o gwmpas ei osgordd, yw’r darlun gorau sydd gennym o dywysog Cymreig a’i wŷr "
        "ar ymgyrch.[[cite:srs-dwb-owain]] Yn llys Lloegr roedd yn adnabyddus am ei ffraethineb, a gartref roedd ei bobl yn "
        "uchel eu parch iddo fel rheolwr cyfiawn a goleuedig.[[cite:srs-lloyd-mochnant]]",
        "Saif Tafolwern yn isel, lle mae dwy afon fach yn cwrdd, Twymyn ac Iaen, ac efallai i’r nentydd gael eu cronni "
        "unwaith i lenwi ei ffosydd. Mae’r domen tua 6 metr o uchder a 40 metr ar draws ei gwaelod, a’i beili ar y tafod tir "
        "rhwng y dyfroedd. Heddiw mae ffordd yn rhedeg o’i chwmpas a bwthyn yn sefyll yn y beili, ond diogelir y domen gan "
        "y gyfraith fel castell y tywysog a’r bardd.[[cite:srs-gh-tafolwern,srs-cw-tafolwern]]",
        "Mae ei hanes yn llawn newid. Wedi marw Madog yn 1160 cymerodd Owain Gwynedd Gyfeiliog. Yn 1162 cipiodd Hywel ab "
        "Ieuaf, arglwydd Arwystli, y castell drwy ystryw, a dywed y cronicl i Owain Gwynedd syrthio i’r fath dristwch na "
        "allai dim ei gysuro. Arweiniodd fyddin i Arwystli hyd at Landinam, troi ar y tri chant o wŷr Arwystli a’i hymlidiodd hyd lannau "
        "Hafren, a dod adref ac ailgodi’r castell.[[cite:srs-brut-1161,srs-lloyd-1162]] Erbyn 1165 roedd yn ôl yn nwylo "
        "Owain Cyfeiliog. Yn 1167 enillodd Owain Gwynedd a’r Arglwydd Rhys ef eto, a rhoddwyd Tafolwern i Rys, ‘gan y "
        "dywedid ei fod yn perthyn i’w arglwyddiaeth ef’, arwydd o sut yr estynnai hen ffiniau Deheubarth i fyny tua Dyfi. "
        "Cyn hir enillodd Owain Cyfeiliog ei diroedd yn ôl.[[cite:srs-brut-1166,srs-cw-tafolwern]]",
        "Rhoddodd y tywysog a lywodraethai o’r fan hon i’r Eglwys hefyd. Yn 1170 rhoddodd Owain Cyfeiliog safle abaty "
        "Ystrad Marchell ger Hafren, a chafodd y mynaich faenor Talerddig yng Nghyfeiliog, ymhlith y porfeydd eang ger "
        "blaenau Hafren. Tua 1195 trosglwyddodd ei lywodraeth i’w fab Gwenwynwyn, ymneilltuo i’w abaty a marw yno yn "
        "1197.[[cite:srs-lloyd-strata-marcella,srs-dwb-owain]] Arhosodd Tafolwern yn sedd i’w linach: Gwenwynwyn a’i daliodd "
        "ar ei ôl, a chlywir amdano olaf yn 1244, pan gaewyd ŵyr Owain, Gruffudd ap Gwenwynwyn, i mewn yno.[[cite:srs-gh-tafolwern,srs-lloyd-afan-later]]",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog, tywysog a bardd Powys",
        "-> place-mathrafal.html | Mathrafal, prif lys Powys",
        "-> person-gwenwynwyn.html | Gwenwynwyn, tywysog Powys",
        "## Powys: Tomen y Rhodwydd yn Iâl",
        "Iâl yw’r wlad uchel i’r de o Ddyffryn Clwyd, o gwmpas Llandegla a Llanarmon. Tir Powys ydoedd, ac yn ddiweddarach "
        "Gruffudd o Faelor, mab Madog ap Maredudd, a’i llywodraethai ynghyd â Maelor.[[cite:srs-lloyd-mochnant]] Yn 1149 "
        "cododd Owain Gwynedd, wrth wthio’i ffiniau tua’r dwyrain, gastell ym Muddugre yn Iâl, lle rheolai’r bwlch o "
        "Ddyffryn Clwyd. Y castell hwnnw yw’r domen fawr a elwir heddiw yn Domen y Rhodwydd, yn nhrefgordd Bodigre’r Iarll "
        "ym mhlwyf Llanarmon.[[cite:srs-brut-1148,srs-lloyd-rhodwydd]]",
        "Ystyr yr enw yw ‘tomen y domen’, oherwydd mae’n ymddangos mai tomen oedd ystyr ‘y rhodwydd’ ei hun. Yn nydd Leland, "
        "yn yr unfed ganrif ar bymtheg, gorlan ddefaid oedd y lle, a’i enw iddo ef oedd Castell Cefn Du. Yn ddiweddarach "
        "rhannwyd Buddugre rhwng arglwydd y cwmwd a mynaich Glyn y Groes, a dyna pam y ceir yr enwau Bodigre’r Iarll a "
        "Bodigre’r Abad yno o hyd.[[cite:srs-lloyd-rhodwydd]]",
        "Mae’n dal yn un o’r tomenni gorau yng Nghymru. Saif y domen 7.8 metr uwchben gwaelod ei ffos ac mae’n 20 metr ar "
        "draws ei phen, ac mae’r beili wrth ei hochr tua 40 metr ar draws. Mae’n edrych dros fan cyfarfod dwy hen ffordd i’r "
        "bryniau, bwlch Nant y Garth, yr A525 heddiw, a’r ffordd drosodd o ddyffryn Dyfrdwy ar hyd Bwlch yr "
        "Oernant.[[cite:srs-cw-rhodwydd]] Ni adawodd gwŷr Powys hi i Wynedd yn hir: ychydig flynyddoedd wedyn daeth Iorwerth "
        "Goch fab Maredudd i gastell Iâl a’i losgi.[[cite:srs-brut-1148]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, brenin Gwynedd",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, brenin olaf Powys gyfan",
        "## Deheubarth: Ystrad Meurig, Sedd Frenhinol yng Ngheredigion",
        "Mae Ystrad Meurig ym mryniau gogledd Ceredigion, yn agos at Ystrad Fflur. Saif gwrthgloddiau’r castell ar flaen "
        "deheuol trwyn o dir: clostir onglog tua 100 metr o hyd ac 82 metr o led, gyda sylfeini tŵr carreg petryal mawr, 18 "
        "i 20 metr ar draws, y tu mewn iddo, yn rhan o gasgliad o adeiladau o leiaf 30 metr ar draws. Fel arfer gelwid y lle "
        "yn gastell arglwyddi Clare a gipiodd Geredigion. Ond pan edrychodd David Austin yn fanwl, gwelodd fod y safle’n "
        "llawer mwy cymhleth, ac awgryma mai yma unwaith yr oedd y llys, y neuadd frenhinol, i frenhinoedd a thywysogion "
        "Ceredigion, canolfan yr ystadau a aeth wedyn i Ystrad Fflur yn rhoddion cyntaf iddi.[[cite:srs-gh-ystradmeurig]]",
        "Mae’r hanes ysgrifenedig yn dechrau gyda’r Normaniaid. Cododd Gilbert fitz Richard gastell yn Ystrad Meurig wedi "
        "iddo gipio Ceredigion, ac yn 1116 marchogodd ei garsiwn liw nos i helpu Aberystwyth yn erbyn Gruffudd ap "
        "Rhys.[[cite:srs-lloyd-ceredigion-castles,srs-lloyd-1116]] Yn 1136, blwyddyn codi’r Cymry ar draws y de, daeth meibion Gruffudd ap "
        "Cynan i Geredigion am y drydedd waith a llosgi Ystrad Meurig, Castell Humphrey a Chaerfyrddin.[[cite:srs-brut-1136,srs-lloyd-1136]]",
        "Yna cymerodd Deheubarth ef yn ôl. Yn 1151 enillodd meibion ifanc Gruffudd ap Rhys, Cadell, Maredudd a Rhys, ogledd "
        "Ceredigion a’i ddiogelu drwy ailgodi cadarnle Ystrad Meurig.[[cite:srs-brut-1150,srs-lloyd-1151]] Byddai Rhys, yr "
        "ieuengaf, yn dod yn Arglwydd Rhys. Yn 1158 gorfododd y brenin ef i ildio Ceredigion, a gosododd yr Iarll Roger de "
        "Clare filwyr yn Ystrad Meurig a’r cestyll eraill.[[cite:srs-brut-1158,srs-lloyd-1151]] Ni pharhaodd hynny. Cododd "
        "Rhys eto yn 1163 ac ennill Ceredigion gyfan yn ôl yr eilwaith, ac unodd yr holl Gymry i yrru’r garsiynau estron allan.[[cite:srs-brut-1163]]",
        "Ym mlynyddoedd olaf yr Arglwydd Rhys dechreuodd ei feibion ymgiprys am yr etifeddiaeth. Ar nos Nadolig 1193 "
        "cipiodd gwŷr Maelgwn Ystrad Meurig â pheiriannau tafl, ac yn 1195 daliodd yr hen dywysog, drwy ystryw, ei feibion "
        "Rhys a Maredudd a’u cadw’n ddiogel yn Ystrad Meurig, cyn arwain ei ymgyrch fawr olaf yn 1196.[[cite:srs-lloyd-1193,srs-brut-1177]] "
        "Wedi ei farw, pan enillodd Gruffudd ap Rhys weddill Ceredigion, daliodd Ystrad Meurig allan gydag Aberteifi, ac yn 1208, pan ddaeth Llywelyn "
        "ab Iorwerth tua’r de, datgymalodd Maelgwn ef fel na allai neb ei ddefnyddio yn ei erbyn.[[cite:srs-lloyd-1199-1208]] "
        "Dyna’r olaf a glywn amdano.",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "-> place-strataflorida.html | Ystrad Fflur, abaty’r tywysogion",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## Deheubarth: Castell Hywel yn Nyffryn Cletwr",
        "Yn y wlad las i’r gogledd o Landysul, uwchben dyffryn Clettwr Fach, saif tomen gron serth. Mae tua 40 metr ar draws "
        "a 9.5 metr o uchder, a’i phen gwastad 18 metr o led, ac ar y gorllewin mae’n gorwedd ar lethr 12 metr uwchben "
        "gwaelod y dyffryn.[[cite:srs-gh-castellhywel]] Dechreuodd fel castell Norman o’r enw Humphrey, a osodwyd yn "
        "nyffryn Cletwr wedi cipio Ceredigion.[[cite:srs-lloyd-ceredigion-castles]] Yn 1136 llosgodd meibion Gruffudd ap "
        "Cynan ef.[[cite:srs-brut-1136]]",
        "Daw ei enw o’r gŵr a’i gwnaeth yn Gymreig. Yn 1151 atgyweiriodd Hywel ab Owain Gwynedd, y bardd rhyfelgar a ddaliai "
        "dde Ceredigion dros Wynedd bryd hynny,[[cite:srs-lloyd-1151,srs-lloyd-poets]] ‘gastell mab Humphrey yn nyffryn Clettwr’, ac o hynny ymlaen Castell Hywel "
        "ydoedd.[[cite:srs-brut-1150,srs-lloyd-ceredigion-castles]] Roedd Hywel yn un o’r tywysogion a oedd yn feirdd yn "
        "ogystal â rhyfelwyr, ac mae’r domen uwchben Cletwr yn gofeb dawel iddo.[[cite:srs-lloyd-poets]]",
        "Pan ddaeth yr Iarll Roger de Clare i Geredigion yn 1158 llanwodd Gastell Hywel â’i wŷr. Daeth yr ateb o dŷ "
        "Dinefwr. Ymosododd Einion fab Anarawd, nai ifanc yr Arglwydd Rhys, ‘gan alaru dros ddarostyngiad ei genedl ei "
        "hun’, ar gastell Humphrey, trechu ei farchogion dewraf a’r holl garsiwn, a dwyn ei ysbail. Wedi hynny aeth Rhys ei "
        "hun drwy Geredigion a llosgi cestyll yr ieirll a’r barwniaid.[[cite:srs-brut-1158,srs-lloyd-1151]]",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, bardd a thywysog",
        "## Deheubarth: Craig Gwrtheyrn, Caer Gwrtheyrn",
        "Tua phedair milltir i’r de o Gastell Hywel, ger Teifi wrth Landysul, cyfyd bryn serth a elwir Craig "
        "Gwrtheyrn. Mae’n dwyn enw un o frenhinoedd mawr cyntaf y Brythoniaid wedi Rhufain. Dechreuodd Gwrtheyrn Gwrthenau "
        "ei deyrnasiad, yn ôl cyfrif yr Historia Brittonum, yn 425 OC.[[cite:p3-wcd-gwrtheyrn]] Dywedid, medd cyfieithydd yr "
        "Historia, ei fod yn frenin y Demetae, pobl Dyfed, ‘yn Frython yn llwyr’, a safai’r Brythoniaid brodorol y tu ôl "
        "iddo.[[cite:srs-historia]]",
        "Mae’r Historia, a ysgrifennwyd tua 830 OC, yn dweud iddo godi cadarnle iddo’i hun yn nheyrnas y Demetae a’i alw’n "
        "Gaer Wrtheyrn.[[cite:srs-historia]] Mae llyfr hŷn y mae’r Historia yn tynnu arno, Llyfr Sant Garmon, yn gosod ei "
        "gaer ar afon Teifi, a chymerodd yr ysgolhaig Peter Bartrum mai Craig Gwrtheyrn oedd honno, ym mhlwyf "
        "Llanfihangel-ar-Arth, gyda Ffynnon Armon, ffynnon Garmon, wrth ei throed.[[cite:p3-wcd-gwrtheyrn]]",
        "Mae’r bryn yn gaer go iawn. Mae Cadw yn ei diogelu fel bryngaer o bwys cenedlaethol, a godwyd gyntaf yn Oes yr "
        "Haearn yn ôl pob tebyg. Mae ei mur o gerrig garw yn cwmpasu pum erw a hanner, gydag olion cytiau crwn yn y rhagfur "
        "a phantiau crwn y tu mewn. Mae’r fynedfa’n dringo’r llethr esmwythaf, ar y de-orllewin, lle mae dau ragfur "
        "ychwanegol yn gwarchod y ffordd i fyny, ac mae’r ffordd i mewn yn suddo islaw’r ffos, wedi’i walio ar y ddwy ochr "
        "ac wedi’i phalmantu unwaith â cherrig crynion.[[cite:srs-cadw-craig]] Ni ddywed unrhyw siarter pwy a’i daliai yn "
        "oes y tywysogion. Yr hyn a geidw’r enw yw’r cof, a drosglwyddwyd yn Nyfed, i frenin y Brythoniaid unwaith wneud y "
        "bryn hwn yn sedd iddo.",
        "-> person-gwrtheyrn.html | Gwrtheyrn, brenin y Brythoniaid",
        "-> place-nant-gwrtheyrn.html | Nant Gwrtheyrn, cwm Gwrtheyrn yn Llŷn",
        "## Deheubarth: Rhaeadr, Castell yr Arglwydd Rhys ar Wy",
        "Mae Rhaeadr yn cael ei enw o’r rhaeadr ar afon Gwy, Rhaeadr Gwy. Y cwmwd o’i gwmpas oedd Gwrtheyrnion, gwlad "
        "Gwrtheyrn, ac roedd ei arglwyddi cynnar yn olrhain eu llinach i Wrtheyrn Gwrthenau ei hun.[[cite:srs-lloyd-gwerthrynion]] "
        "Dywed yr Historia i’w fab Pasgen deyrnasu ar Fuellt a Gwrtheyrnion, a roddwyd iddo gan Emrys.[[cite:srs-historia]] "
        "Felly pan gododd yr Arglwydd Rhys yma, roedd yn codi yn un o diroedd brenhinol hynaf y Brythoniaid.",
        "Yn 1177, medd y cronicl, ‘cododd yr arglwydd Rhys gastell Rhaeadr Gwy’.[[cite:srs-brut-1177]] Dyna anterth ei "
        "rym. Ddwy flynedd ynghynt, yng Nghaerloyw, roedd wedi arwain holl dywysogion y de gerbron y brenin, ac roedd "
        "arglwydd Gwrtheyrnion, Einion ap Rhys, yn fab-yng-nghyfraith iddo.[[cite:srs-lloyd-gloucester-1175]] Pan ddaeth "
        "Gerallt Gymro heibio yn 1188 galwodd ef yn gastell ‘a godasai Rhys fab Gruffudd yn ddiweddar’, yn agos at eglwys "
        "Sant Garmon yn Llanarmon, lle cedwid ffon Sant Curig wedi’i gorchuddio ag aur ac arian.[[cite:srs-gerald-rhayader]]",
        "Safai’r castell ar glogwyn uwchben yr afon, ar un o’r prif ffyrdd i Gymru. Mae ei lwyfan creigiog tua 50 metr wrth "
        "40. Chwarelwyd y llethr i’r afon yn glogwyn syth, a thorrwyd ffos ddofn, 10 metr o led ac o leiaf 4 metr o ddyfnder "
        "ger y porth, drwy’r graig solet. Ceir yr un cynllun, tir uchel wrth glogwyn wedi’i dorri i ffwrdd gan ffos yn y "
        "graig, yng nghestyll eraill yr Arglwydd Rhys yng Nghilgerran, Aberteifi, Dinefwr a Nanhyfer.[[cite:srs-cw-rhayader]]",
        "Yn 1194 cododd Rhys gastell Rhaeadr Gwy ‘yr eilwaith’, er i feibion Cadwallon o Faelienydd ei dynnu i lawr yr un "
        "flwyddyn.[[cite:srs-brut-1177]] Daliodd y Mortimeriaid ef yn ddiweddarach, a dinistriodd Llywelyn ab Iorwerth ef "
        "am byth yn 1231. Yn 1998 cliriodd pobl y dref y prysgwydd oddi ar y safle a gosod byrddau i adrodd ei "
        "hanes.[[cite:srs-cw-rhayader]]",
        "-> place-dinefwr.html | Dinefwr, prif lys Deheubarth",
        "-> place-cardigan.html | Aberteifi, lle cynhaliodd yr Arglwydd Rhys yr Eisteddfod gyntaf",
        "## Morgannwg: Aberafan ac Arglwyddi Afan",
        "Pan gipiodd Robert fitz Hamon iseldir Morgannwg, gadawyd y tir rhwng afonydd Nedd ac Afan i’r hen linach "
        "frenhinol. Daeth Caradog, mab Iestyn ap Gwrgant, brenin olaf Morgannwg, yn arglwydd Rhwng Nedd ac Afan, ac ef oedd y "
        "cyntaf o linach a ddaliodd yr ardal, a’i chastell a’i bwrdeistref yn Aberafan, am amser hir.[[cite:srs-lloyd-afan]] "
        "Priododd Caradog â Gwladus, chwaer yr Arglwydd Rhys, ac felly roedd arglwyddi Afan yn perthyn i dŷ "
        "Dinefwr.[[cite:srs-lloyd-gloucester-1175,srs-gerald-morgan]]",
        "Ym mis Mai 1153 ymosododd Maredudd a Rhys, meibion Gruffudd ap Rhys, ar gastell Aberafan, lladd y garsiwn, llosgi’r "
        "castell a dwyn ysbail fawr.[[cite:srs-brut-1150]] Credai J. E. Lloyd mai Caradog a’i daliai bryd hynny dan Iarll "
        "Caerloyw; mae eraill yn credu mai gwersyll Normanaidd ydoedd, a fyddai’n egluro pam y trawodd Rhys a’i frawd ef tra "
        "oedd teulu eu chwaer eu hunain yn dal y tir o’i gwmpas.[[cite:srs-lloyd-1151,srs-calon-afan]]",
        "Mab Caradog, Morgan ap Caradog, oedd y mwyaf o arglwyddi Afan. Safodd wrth ochr ei ewythr yr Arglwydd Rhys yng "
        "Nghaerloyw yn 1175.[[cite:srs-lloyd-gloucester-1175]] Rhoddodd hawl pori i fynaich Margam ar ei dir rhwng Afan a "
        "Nedd.[[cite:srs-calon-afan]] Pan gododd iseldir Morgannwg yn 1183, roedd Morgan yn fwyaf tebyg yn un o’i arweinwyr, "
        "a daethpwyd â chastell Castell-nedd i berygl mawr.[[cite:srs-lloyd-1183]] Yn 1188, pan ddaeth Gerallt Gymro a’r "
        "Archesgob Baldwin ar hyd yr arfordir, rhydiasant afon Afan ger Margam a mynd ymlaen ‘o dan arweiniad Morgan, mab "
        "hynaf Caradog’ dros y tywod peryglus at afon Nedd: ‘roedd gennym Forgan, tywysog y wlad honno, yn "
        "dywysydd’.[[cite:srs-gerald-morgan]]",
        "Dychwelodd ei fab Morgan Gam at ffordd ei dad o sefyll gyda’r tywysogion Cymreig, a gwasanaethodd Lywelyn ab "
        "Iorwerth yn dda yn erbyn arglwyddi Clare Morgannwg. Bu farw yn 1241 a’i gladdu ym Margam.[[cite:srs-dwb-morgan-gam]] "
        "Yn 1245 daliodd rhyfelwyr Rhwng Nedd ac Afan y marchog Seisnig Herbert fitz Matthew mewn bwlch rhwng Margam ac "
        "Aberafan, a syrthiodd dan garreg.[[cite:srs-lloyd-afan-later]] Aeth llinach Morgan Gam ymlaen drwy ei ddau "
        "fab, Lleision a Morgan Fychan, a ddaliodd Afan y naill ar ôl y llall.[[cite:srs-lloyd-afan-later]]",
        "Safai castell Aberafan wrth ymyl eglwys y Santes Fair. Dangosai map 1876 ef o hyd fel petryal mawr tua 55 metr wrth "
        "46 o fewn ffos tua 13.5 metr o led, yn fwy na Phlas Baglan. Aeth ei olion olaf yn 1895 dan derasau newydd, ac "
        "enwyd y strydoedd ar ei ôl, Castle Street a Bailey Street. Ymhell wedi i’r arglwyddi fynd cadwai’r dref Gwnstabl y "
        "castell a chynnal ei seremonïau dinesig yno, a galarodd bardd Cymraeg dienw am ei furiau syrthiedig, ‘wnaed yn fawr "
        "eu nerth’.[[cite:srs-calon-afan]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "-> place-margam.html | Margam, abaty arglwyddi Afan",
        "-> place-neath-castle.html | Castell Castell-nedd",
        "## Morgannwg: Plas Baglan, y Llys Cudd",
        "Tua milltir a hanner i’r gogledd o hen Aberafan, ar ymyl ceunant serth Cwm Baglan ac yn agos at hen eglwys Sant "
        "Baglan, mae adfeilion Plas Baglan. Am amser hir fe’i cymerwyd yn dŷ bonheddwr. Dangosodd y Comisiwn Brenhinol mai "
        "castell carreg Cymreig cryf ydoedd, yn sefyll erbyn y drydedd ganrif ar ddeg ac wedi’i sefydlu yn y ddeuddegfed yn "
        "ôl pob tebyg. Torrai ffos lwyfan tua 21 metr wrth 21 metr, ac yn ei gornel ogledd-orllewinol safai tŵr mawr neu neuadd "
        "llawr cyntaf, 17 metr o hyd a 10 o led, a’i muriau fetr a hanner o drwch. Mae ôl naddu garw ar rai "
        "o’i gerrig nadd a allai bwyntio at y ddeuddegfed ganrif.[[cite:srs-gh-baglan]]",
        "Nid yw’r un cronicl yn ei enwi. Ond yn arolwg 1262 gelwir lle’r arglwydd yn Bagelan, a chredai’r Comisiwn mai o’r "
        "fan hon, yn ddwfn yn y coed, y llywodraethai arglwyddi Afan eu tir, cyn iddynt sefydlu eu bwrdeistref yn Aberafan "
        "tua 1304. Os fe’i codwyd cyn 1200, efallai mai Morgan ap Caradog ei hun a’i cododd.[[cite:srs-gh-baglan]] Dros y "
        "ceunant gelwid dau gae o hyd yn Gadlish Fach a Gadlish Isaf, ac mae’r ‘lis’ mewn enwau o’r fath yn aml yn golygu "
        "llys.[[cite:srs-calon-afan,nfy-castleguide]]",
        "Pan ddaeth prif linach yr arglwyddi i ben, arhosodd dwy gangen o’r teulu ym Maglan, yn disgyn o Rys, brawd iau "
        "Lleision ap Morgan Fychan. Daeth Plas Baglan yn dŷ barddoniaeth Gymraeg. Yn y bymthegfed ganrif roedd yn gartref i’r "
        "bardd bonheddig Ieuan Gethin ab Ifan ap Lleision, a phan ddaeth Leland heibio yn y 1530au galwodd ef yn ‘hen dŷ … "
        "lle trigai Ieuan Gethin ap Ieuan ap Lleision’.[[cite:srs-gh-baglan,srs-calon-afan]] Symudodd y teulu i Neuadd "
        "Baglan yn gynnar yn yr ail ganrif ar bymtheg, a gadawyd yr hen lys i’r coed.[[cite:srs-calon-afan]]",
        "## Yr Hyn a Ddywed y Seddau Hyn Wrthym",
        "Rhowch yr wyth lle hyn ochr yn ochr ac mae darlun o lywodraeth Gymreig yn ymddangos. Cadwai tywysog Powys ei sedd ar "
        "domen lle mae dwy afon yn cwrdd islaw bryniau Dyfi. Cododd brenin Gwynedd wrthglawdd mawr i ddal bwlch mynydd yn "
        "Iâl. Enillodd meibion Gruffudd ap Rhys hen ganolfan frenhinol Ceredigion yn ôl yn Ystrad Meurig, a rhoddodd tywysog "
        "o fardd ei enw ei hun i domen Normanaidd ar Gletwr. Torrodd yr Arglwydd Rhys ei gastell i’r graig uwchben Gwy yng "
        "ngwlad Gwrtheyrn, yr oedd ei enw o hyd ar fryn uwchben Teifi. Ac ar arfordir Morgannwg daliodd etifeddion brenin "
        "olaf Morgannwg eu tir am ddwy ganrif arall o’u cestyll yn Aberafan a Baglan.[[cite:srs-gh-ystradmeurig,srs-brut-1177,srs-lloyd-afan]]",
        "Nid oes neuadd yn sefyll yn yr un o’r lleoedd hyn heddiw. Tomenni glaswelltog yw’r rhan fwyaf, ychydig gerrig, mur "
        "ar ben bryn neu enw stryd. Eto roedd pob un yn ganolfan weithgar i lywodraeth Gymreig, lle dôi dyledion cwmwd i "
        "mewn, lle bwytâi a chysgai llys tywysog, a lle casglai ei wŷr cyn marchogaeth allan. Maent yn dangos na ddelid "
        "teyrnasoedd Cymru o un palas mawr ond o wlad gyfan o lysoedd, ac i’r tywysogion eu cadw, eu hailgodi a’u hennill yn "
        "ôl dro ar ôl tro.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> place-llys-nefyn.html | Llys Nefyn, un o lysoedd brenhinol Gwynedd",
        "-> place-mathrafal.html | Mathrafal, prif lys Powys",
        "-> place-dinefwr.html | Dinefwr, prif lys Deheubarth",
        "-> place-castell-dinas-talgarth.html | Castell Dinas, Talgarth",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-gwrtheyrn.html | Gwrtheyrn, brenin y Brythoniaid",
    ],
)
