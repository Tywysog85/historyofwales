"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b32:
Roch Castle (new place "roch-castle", the de la Roche tower on its crag above St Brides Bay, Pembrokeshire), St Clears
Castle (new place "st-clears-castle", the mound and bailey by the Taf in Carmarthenshire; the town has its own page
"town-st-clears") and Rhayader Castle (new place "rhayader-castle", the Lord Rhys's castle of 1177 on the Wye; it
also has a short section on the shared page "southern-royal-seats", which is kept). Same format as
src/place_long_castle_b01.py, written as (English, Cymraeg) pairs. None of the three had a place, LONG, GROW or ADD
entry before, so nothing old was taken out.

New sources, prefix cb32-, each opened and read on 16 December 2026: Richard Fenton, A Historical Tour through
Pembrokeshire (1811), pp. 145-150 and 177-179; RCAHMW, Inventory VII: County of Pembroke (1925), pp. xlii-xliii, 47
and 310-311 (no. 900, quoting G. T. Clark in Archaeologia Cambrensis, 1865); J. R. Phillips, Memoirs of the Civil War
in Wales and the Marches (1874), vol. I pp. 205, 211 and 234, vol. II pp. 140-141, 145 and 190; J. E. Lloyd, A History
of Wales (1911), vol. II pp. 502, 553, 567, 576, 580, 591, 648, 670 and 719; Brut y Tywysogion (1860), pp. 231, 235,
241, 287 and 343; Gerald of Wales, Itinerary, book I chapters 1 and 10, with Hoare's notes (Everyman edition);
Jonathan Williams, The History of Radnorshire (1859), pp. 228-230 and 248-253; Samuel Lewis, A Topographical
Dictionary of Wales (1849, British History Online: Roch, St Clears, Rhayader). The Cadw keys give only what Cadw's own
list of scheduled monuments holds for each site (name, number, kind, period, community). Older keys reused for what
their notes say: cb12-fenton-benton, cb16-phil-hwest-1644, cb27-rcahmw-dale, cb05-lloyd-1192, t3b-morgan-stclears,
t3b-morgan-rhayader, rr-stclears, gl-ogs-french, srs-lloyd-gwerthrynion, srs-lloyd-gloucester-1175, srs-cw-rhayader.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_BRUT = ("Brut y Tywysogion, ed. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "Brut y Tywysogion, gol. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_FENTON = ("Richard Fenton (London: Longman, Hurst, Rees and Orme, 1811); Internet Archive",
           "Richard Fenton (Llundain: Longman, Hurst, Rees ac Orme, 1811); Internet Archive")
_RCP = ("Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1925); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1925); Internet Archive")
_PHIL = ("John Roland Phillips (London: Longmans, Green, 1874); Internet Archive",
         "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive")
_GIR = ("Gerald of Wales, translated by Sir Richard Colt Hoare (Everyman’s Library); Internet Archive",
        "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare (Everyman’s Library); Internet Archive")
_JWR = ("Jonathan Williams (Tenby: R. Mason, 1859); Internet Archive", "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859); Internet Archive")

_LLOYD_URL = _AO + "historyofwalesfr02lloyuoft"
_BRUT_URL = _AO + "brutytywysogiono00cara"
_GIR_URL = _AO + "itinerarythroug00girauoft"
_RCP_URL = _AO + "bwb_KV-186-425"

# ---------- Roch Castle ----------
_s("cb32-fenton-roch", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 145–150: Roch Castle and church", *_FENTON,
   "Roch Castle, ‘the Castle of the Rock’, is placed to command the widest view by sea and land, as a barrier fortress and "
   "look-out of the Normans or Flemings; it is named from its site, which probably gave a name to the first owner we hear "
   "of, Adam de Rupe, also founder of Pill Priory; it holds the south-west end of a rocky ridge running nearly east and "
   "west, a little north of the church of St Mary de Rupe, and the building embraces the broken points of the summit so "
   "that ‘the rock and the masonry seem thoroughly incorporated’; from afar it looks ‘a very inconsiderable turret’ but "
   "close to it is much larger, and no higher ground near could command it; its freestone window cases and spacious "
   "fireplaces show it was soon made a dwelling as well as a fortress; west side almost semicircular, north a plain "
   "front, east irregular with the main entrance, a square projection to the south; three storeys, each one large room, "
   "with smaller rooms in the southern projection with groined roofs and oriel windows, perhaps oratories; walls on "
   "average five feet ten inches thick; about the reign of Henry VI the great possessions of the de la Roche family, "
   "lords of the castle, fell between co-heiresses, one of whom married Lord Ferrers, the other a Longeville, who soon "
   "sold the property; the tradition that a de la Roche, foretold he would die by the bite of a viper, built the castle on "
   "a rock away from any growth and shut himself in for years, until a viper hidden in a faggot of wood was carried in "
   "and caused his death; at Langwm they show a crusader’s monument said to be his; an inquisition post mortem after the "
   "death of the last male, Thomas de la Roche, names the castle ‘ruinous and deserted’; in the civil wars it was "
   "garrisoned for the king and held out ‘a smart siege’ under Captain Francis Edwards of Summerhill; the tradition of "
   "a javelin thrown from the castle that cut the string of Cromwell’s helmet, and of a woman of Brawdy, about 110 in "
   "1745, who remembered seeing Roch castle on fire; Fenton’s note: it could not have been Cromwell, for the siege of "
   "Roch was in 1644 and Cromwell came to Pembrokeshire only in summer 1648; Edwards was later killed at a post in north "
   "Wales; after passing through several hands the castle is now the property of Rees Stokes, Esq.; the view reaches "
   "from the islands off St David’s round St Brides Bay to Gower on the horizon, and up to the Preseli mountains; the "
   "church is plain, with no steeple, which surprised Fenton, as steeples generally mark the churches of the settlers.",
   "Mae Castell y Garn, ‘Castell y Graig’, wedi’i osod i reoli’r olygfa ehangaf dros fôr a thir, yn gaer ffin ac yn wylfa "
   "i’r Normaniaid neu’r Ffleminiaid; fe’i henwir o’i safle, a roddodd ei enw yn ôl pob tebyg i’r perchennog cyntaf y "
   "clywn amdano, Adam de Rupe, sefydlydd Priordy Pill hefyd; saif ar ben de-orllewinol cefnen greigiog sy’n rhedeg bron "
   "o’r dwyrain i’r gorllewin, ychydig i’r gogledd o eglwys y Santes Fair de Rupe, ac mae’r adeilad yn cofleidio "
   "pigau toredig y copa fel bod ‘y graig a’r gwaith maen fel petaent wedi’u hasio’n llwyr’; o bell mae’n edrych yn "
   "‘dyred dibwys iawn’ ond o’i ymyl mae’n llawer mwy, ac ni allai unrhyw dir uwch gerllaw ei reoli; dengys ei fframiau "
   "ffenestri o garreg nadd a’i leoedd tân eang iddo gael ei droi’n annedd yn fuan, yn ogystal â chaer; ochr orllewinol "
   "bron yn hanner cylch, wyneb plaen i’r gogledd, y dwyrain yn afreolaidd gyda’r brif fynedfa, ac estyniad sgwâr i’r de; "
   "tri llawr, pob un yn un ystafell fawr, gydag ystafelloedd llai yn yr estyniad deheuol â thoeau cromennog a ffenestri "
   "oriel, efallai’n gapeli bach; muriau tua phum troedfedd a deg modfedd o drwch ar gyfartaledd; tua theyrnasiad Harri "
   "VI rhannwyd stadau mawr teulu de la Roche, arglwyddi’r castell, rhwng cyd-aeresau, ac un ohonynt yn priodi’r "
   "Arglwydd Ferrers, a’r llall un o deulu Longeville, a werthodd yr eiddo’n fuan; y traddodiad i un o’r teulu, a "
   "rybuddiwyd y byddai farw o frathiad gwiber, godi’r castell ar graig ymhell o bob tyfiant a’i gau ei hun ynddo am "
   "flynyddoedd, nes i wiber a guddiai mewn ffagod o goed gael ei chario i mewn a pheri ei farw; yn Llangwm dangosir "
   "cofeb croesgadwr y dywedir mai ef ydyw; mae cwest wedi marw’r gwryw olaf, Thomas de la Roche, yn galw’r castell yn "
   "‘adfeiliedig a gwag’; yn y rhyfeloedd cartref fe’i gwarchodwyd dros y brenin a gwrthsafodd ‘warchae llym’ dan y "
   "Capten Francis Edwards o Summerhill; y traddodiad am waywffon a daflwyd o’r castell a dorrodd linyn helm Cromwell, "
   "ac am wraig o Breudeth, tua 110 oed yn 1745, a gofiai weld Castell y Garn ar dân; nodyn Fenton: ni allai fod yn "
   "Cromwell, gan mai yn 1644 y bu’r gwarchae, ac ni ddaeth Cromwell i Sir Benfro tan haf 1648; lladdwyd Edwards wedyn "
   "mewn swydd yng ngogledd Cymru; wedi mynd drwy sawl llaw mae’r castell bellach yn eiddo i Rees Stokes, Ysw.; mae’r "
   "olygfa’n cyrraedd o’r ynysoedd ger Tyddewi o amgylch Bae Sain Ffraid i Ŵyr ar y gorwel, ac i fyny at fynyddoedd y "
   "Preseli; mae’r eglwys yn blaen, heb dŵr, a synnodd hynny Fenton, gan mai tyrau sy’n nodi eglwysi’r ymsefydlwyr fel "
   "rheol.",
   _AO + "b22013179")
_s("cb32-fenton-pill", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 177–179: Adam de Rupe and Pill Priory", *_FENTON,
   "Pill Priory owed its foundation to Adam de Rupe, or de la Roche, ‘who appears at that time to have had vast power and "
   "possessions in this part of the country’; he endowed it with lands in different parts of Rhos and the advowsons of "
   "the churches of his conquest, which reached as far as New Moat and Little Newcastle among the mountains; ‘at the head "
   "of his dotations stands the church of St. Mary of Roch, or the Rock, adjoining the castle of that name, from which, "
   "probably, the founder might have borrowed his addition’.",
   "Adam de Rupe, neu de la Roche, a sefydlodd Briordy Pill, ‘ac ymddengys fod ganddo bryd hynny rym a meddiannau mawr "
   "yn y rhan hon o’r wlad’; gwaddolodd ef â thiroedd mewn gwahanol rannau o Ros a nawdd eglwysi ei goncwest, a "
   "gyrhaeddai cyn belled â Threfelen (New Moat) a’r Casnewydd Bach ymhlith y mynyddoedd; ‘ar ben ei roddion saif eglwys "
   "y Santes Fair yn y Garn, neu’r Graig, gerllaw’r castell o’r un enw, ac ohono, yn ôl pob tebyg, y benthyciodd y "
   "sefydlydd ei gyfenw’.",
   _AO + "b22013179")
_s("cb32-lewis-roch", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Roch", *_LEWIS,
   "Roch, a parish in the hundred of Rhôs, 6 miles north-west by west of Haverfordwest, with 835 inhabitants, takes its "
   "name from a rocky ridge rising abruptly from the plain, whose summit holds an ancient castle; from its place near "
   "the edge of Rhôs it was probably built as a border fortress by early Norman invaders or by the Flemings who settled "
   "there under Henry I; the first known possessor was Adam de Rupe, or de la Roche, thought by some its founder, to whom "
   "the church and the priory of Hubberston Pill are also ascribed; it belonged to the de la Roches until Henry VI’s "
   "reign, when their estates were divided between two co-heiresses, and it is thought then to have been abandoned as a "
   "residence; garrisoned for the king in the civil war and taken in 1644 after a defence of two days; the parish lies "
   "on the eastern shore of St Bride’s bay; the church of St Mary is a plain building without a tower, with a monument "
   "to the Rev. John Grant; ruined chapels at Hilton and, at Trêvran, Caradoc’s chapel, probably built where the body of "
   "St Caradoc rested on its way to burial at St David’s; John, third son of the Rev. John Grant, left £500 for a free "
   "school; the castle was one stately tower of three storeys, each a large room with a smaller retiring-room with an "
   "arched roof and an oriel window; on the south the rock is built into the walls for nearly half their height and a "
   "huge mass juts into the lower room; the tower commands the whole of St Bride’s bay.",
   "Plwyf yng nghantref Rhos yw’r Garn, 6 milltir i’r gogledd-orllewin o Hwlffordd, gyda 835 o drigolion; cymer ei enw o "
   "gefnen greigiog sy’n codi’n sydyn o’r gwastadedd, a hen gastell ar ei chopa; o’i le ger ymyl Rhos fe’i codwyd, yn "
   "ôl pob tebyg, yn gaer ffin gan oresgynwyr Normanaidd cynnar neu gan y Ffleminiaid a ymsefydlodd yno dan Harri I; y "
   "perchennog cyntaf y gwyddys amdano oedd Adam de Rupe, neu de la Roche, a ystyrir gan rai yn sefydlydd iddo, ac "
   "iddo ef y priodolir yr eglwys a phriordy Pill hefyd; bu’n eiddo i deulu de la Roche hyd deyrnasiad Harri VI, pan "
   "rannwyd eu stadau rhwng dwy gyd-aeres, a thybir iddo gael ei adael yn annedd bryd hynny; fe’i gwarchodwyd dros y "
   "brenin yn y rhyfel cartref a’i gymryd yn 1644 wedi amddiffyn am ddeuddydd; mae’r plwyf ar lan ddwyreiniol Bae Sain "
   "Ffraid; adeilad plaen heb dŵr yw eglwys y Santes Fair, gyda chofeb i’r Parch. John Grant; capeli adfeiliedig yn "
   "Hilton ac, yn Nhrefran, capel Caradog, a godwyd yn ôl pob tebyg lle gorffwysodd corff Sant Caradog ar ei ffordd i’w "
   "gladdu yn Nhyddewi; gadawodd John, trydydd mab y Parch. John Grant, £500 i ysgol rad; un tŵr urddasol o dri llawr "
   "oedd y castell, pob un yn ystafell fawr gydag ystafell neilltuo lai â tho bwaog a ffenestr oriel; ar y de mae’r graig "
   "wedi’i hadeiladu i’r muriau am bron eu hanner uchder ac mae talp anferth yn ymwthio i’r ystafell isaf; mae’r tŵr "
   "yn edrych dros Fae Sain Ffraid i gyd.",
   _BHO + "pp356-368")
_s("cb32-rcahmw-roch", "RCAHMW, Pembrokeshire", "CBHC, Sir Benfro",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII: County of Pembroke, pp. 310–311, no. 900: Roch Castle", *_RCP,
   "Quoting G. T. Clark (Archaeologia Cambrensis, 1865): the castle is built on one horn of a double upburst of igneous "
   "rock and is a D-shaped tower with prolonged sides, ‘and may be of the reign of Henry III, or more probably early in "
   "the following one’; the lower floor was probably a barrack, though a quarter of it is filled by a mass of rock in "
   "situ; a straight stair led past a garderobe to the front door and the chapel; the main room filled the square part "
   "of the floor, with three large openings to the west, north and east; beyond a second room was an oratory, a small "
   "vaulted chamber in a projection from the south face, with another vaulted chamber above it; the floors were of "
   "timber and each stage had a fireplace; the outer door had no portcullis but was set some height above the ground; "
   "stones in the tower show it was once meant to enclose the rest of the rock in a court, never carried out; at the foot "
   "of the rock a double bank and ditch enclose a base-court; there are Tudor windows and later alterations. The present "
   "owners have turned ‘what was a 13th-century peel tower into a modern residence’; the chapel, now a boudoir, keeps its "
   "ribbed vaulting. Note: probably built by Adam de Rupe, founder of Pill Priory; Fenton’s inquisition of the estates of "
   "Thomas de la Roche names the castle as then in ruins; garrisoned for the king in the Civil War, ‘in 1644 it "
   "surrendered to the Parliamentary forces after a short siege’.",
   "Gan ddyfynnu G. T. Clark (Archaeologia Cambrensis, 1865): mae’r castell wedi’i godi ar un corn o ffrwydrad dwbl o "
   "graig igneaidd ac yn dŵr ar ffurf D â’i ochrau wedi’u hestyn, ‘a gall fod o deyrnasiad Harri III, neu’n fwy tebygol "
   "yn gynnar yn yr un dilynol’; barics oedd y llawr isaf yn ôl pob tebyg, er bod chwarter ohono’n llawn talp o graig "
   "naturiol; arweiniai grisiau syth heibio i dŷ bach at y drws blaen a’r capel; llenwai’r brif ystafell ran sgwâr y "
   "llawr, gyda thri agoriad mawr i’r gorllewin, y gogledd a’r dwyrain; y tu hwnt i ail ystafell roedd capel bach, "
   "siambr fechan gromennog mewn estyniad o’r wyneb deheuol, gyda siambr gromennog arall uwch ei phen; lloriau pren, a "
   "lle tân ar bob llawr; nid oedd porthcwlis i’r drws allanol ond roedd beth uchder uwchlaw’r ddaear; dengys rhai "
   "cerrig yn y tŵr y bwriedid unwaith amgáu gweddill y graig mewn cwrt, ond ni wnaed hynny; wrth droed y graig mae "
   "clawdd a ffos ddwbl yn amgáu cwrt isaf; mae ffenestri Tuduraidd a newidiadau diweddarach. Mae’r perchnogion "
   "presennol wedi troi ‘yr hyn a fu’n dŵr peel o’r 13eg ganrif yn annedd fodern’; mae’r capel, sy’n ystafell wraig "
   "bellach, yn cadw ei gromen asennog. Nodyn: Adam de Rupe, sefydlydd Priordy Pill, a’i cododd yn ôl pob tebyg; mae "
   "cwest Fenton ar stadau Thomas de la Roche yn ei alw’n adfail bryd hynny; fe’i gwarchodwyd dros y brenin yn y Rhyfel "
   "Cartref, ac ‘yn 1644 ildiodd i luoedd y Senedd wedi gwarchae byr’.",
   _RCP_URL)
_s("cb32-rcahmw-rhos", "RCAHMW, Pembrokeshire", "CBHC, Sir Benfro",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII: County of Pembroke, pp. xlii–xliii and 47", *_RCP,
   "Introduction (pp. xlii–xliii): in Strongbow’s time (1168–9) Ireland came into English politics and Pembroke became "
   "the point from which it was most easily reached; ‘Ponce de Laon, who had established himself at Puncheston, and de la "
   "Rupe, who had fixed his eyrie at Roch castle, were amongst this company’. Camros, The Causeway (p. 47): the old road "
   "from St Catherine’s Bridge on the Western Cleddau runs to the foot of Cuffern Mountain and then turns south-west, "
   "‘making directly for Roch Castle’, and ends at Nolton Haven; note: its course through the parishes of Roch and "
   "Nolton ‘constitutes the boundary between the Welsh and English parts of western Pembrokeshire. There are practically "
   "no Welsh place-names south of the Causeway, while to the north the English names are few’.",
   "Rhagymadrodd (tt. xlii–xliii): yn amser Strongbow (1168–9) daeth Iwerddon i wleidyddiaeth Lloegr a daeth Penfro’n "
   "fan hwylusaf i’w chyrraedd; ‘roedd Ponce de Laon, a ymsefydlodd yng Nghas-mael, a de la Rupe, a osododd ei nyth yng "
   "Nghastell y Garn, ymhlith y fintai hon’. Camros, The Causeway (t. 47): mae’r hen ffordd o Bont Sant Catrin ar "
   "Gleddau Wen yn rhedeg at droed Mynydd Cuffern ac yna’n troi i’r de-orllewin, ‘gan anelu’n syth am Gastell y Garn’, "
   "ac yn gorffen yn Nolton Haven; nodyn: mae ei llwybr drwy blwyfi’r Garn a Nolton ‘yn ffurfio’r ffin rhwng rhannau "
   "Cymraeg a Saesneg gorllewin Sir Benfro. Nid oes fawr ddim enwau lleoedd Cymraeg i’r de o’r Causeway, ac i’r gogledd "
   "ychydig yw’r enwau Saesneg’.",
   _RCP_URL)
_s("cb32-phil-roch", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I pp. 205 and 234; vol. II pp. 140–141, 145 and 190", *_PHIL,
   "Vol. I p. 205: to reduce Pembroke, the Earl of Carbery reinforced Haverfordwest and Tenby, guarded Carew Castle, and "
   "‘Roch Castle was placed in a posture of defence’. Vol. II pp. 140–141 (Simon Thelwall’s letter to the Speaker, "
   "1644): Carbery ‘garrisoned Tenby and Haverfordwest towns, with Carew and Roach Castles’. Vol. II p. 145 (the "
   "Parliament account): ‘Within two days Roach Castle, about two miles distant from Haverford, and a very considerable "
   "stronghold, had it water, was summoned, and delivered’. Vol. I p. 234: in Charles Gerard’s march of summer 1644, "
   "‘Laugharne Castle soon fell into his hands, and early in July Roch Castle also’. Vol. II p. 190 (Mercurius Aulicus, "
   "1644): ‘on Sunday was sennight he assaulted and took Roch Castle, a very considerable place, with a booty of 500 "
   "head of oxen and 2,000 sheep’.",
   "Cyf. I t. 205: i ddarostwng Penfro atgyfnerthodd Iarll Carbery Hwlffordd a Dinbych-y-pysgod, gwarchod Castell "
   "Caeriw, a ‘rhoddwyd Castell y Garn mewn cyflwr amddiffyn’. Cyf. II tt. 140–141 (llythyr Simon Thelwall at y "
   "Llefarydd, 1644): gosododd Carbery ‘warchodlu yn nhrefi Dinbych-y-pysgod a Hwlffordd, ac yng nghestyll Caeriw a’r "
   "Garn’. Cyf. II t. 145 (adroddiad y Senedd): ‘O fewn deuddydd galwyd ar Gastell y Garn, tua dwy filltir o Hwlffordd, "
   "cadarnle sylweddol iawn pe bai ganddo ddŵr, i ildio, ac fe’i ildiwyd’. Cyf. I t. 234: ar ymdaith Charles Gerard yn "
   "haf 1644, ‘syrthiodd Castell Talacharn i’w ddwylo’n fuan, ac yn gynnar ym mis Gorffennaf Gastell y Garn hefyd’. Cyf. "
   "II t. 190 (Mercurius Aulicus, 1644): ‘ddydd Sul wythnos i’r diwethaf ymosododd ar Gastell y Garn a’i gipio, lle "
   "sylweddol iawn, gydag ysbail o 500 o ychen a 2,000 o ddefaid’.",
   _AO + "memoirsofcivilwa01philiala")

# ---------- St Clears Castle ----------
_s("cb32-cadw-stclears", "Cadw", "Cadw", "St Clears Mound and Bailey Castle: scheduled monument CM095", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘St Clears Mound and Bailey Castle’, number CM095, as a medieval motte and "
   "bailey in the community of St Clears, Carmarthenshire. The same list holds ‘Claustral Buildings, St Clears Priory’, "
   "number CM290, a medieval priory in the same community.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘St Clears Mound and Bailey Castle’, rhif CM095, yn fwnt a beili "
   "canoloesol yng nghymuned Sanclêr, Sir Gaerfyrddin. Yn yr un rhestr mae ‘Claustral Buildings, St Clears Priory’, rhif "
   "CM290, priordy canoloesol yn yr un gymuned.",
   _SAM + "2773")
_s("cb32-cadw-stclears-priory", "Cadw: St Clears Priory (CM290)", "Cadw: Priordy Sanclêr (CM290)", "Claustral Buildings, St Clears Priory: scheduled monument CM290", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Claustral Buildings, St Clears Priory’, number CM290, designated on "
   "12 September 1997: the remains of the claustral buildings of the Cluniac priory at St Clears, founded between 1147 "
   "and 1184, showing as a rectangular platform in a small paddock south of the former priory church, now the parish "
   "church; one of only two Cluniac cells founded in Wales.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Claustral Buildings, St Clears Priory’, rhif CM290, a "
   "gofrestrwyd ar 12 Medi 1997: olion adeiladau clwystr priordy Clunaidd Sanclêr, a sefydlwyd rhwng 1147 a 1184, sy’n "
   "dangos fel llwyfan petryal mewn padog fach i’r de o gyn-eglwys y priordy, sydd bellach yn eglwys y plwyf; un o ddim "
   "ond dwy gell Glunaidd a sefydlwyd yng Nghymru.",
   _SAM + "3658")
_s("cb32-lewis-stclears", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Clear’s, St. (St. Clare’s)", *_LEWIS,
   "A parish in the Higher division of the hundred of Derllŷs, 9 miles west by south of Carmarthen on the road to "
   "Haverfordwest, with 1167 inhabitants; some held its name came from a lady named Clara who founded a church here, "
   "others from the assembly of the bards, ‘Clair’, held at a lofty tumulus; soon after the Norman invasion a castle was "
   "built here, whose ruins Leland noticed in Henry VIII’s time, ‘but have since entirely disappeared’; it is often "
   "named in the Welsh annals, and was taken and partly demolished by Llywelyn ab Iorwerth in 1215; a small Cluniac "
   "priory for a prior and two monks was founded before 1291 as a cell of St Martin des Champs in Paris, dissolved with "
   "the alien priories under Henry V, its possessions given by Henry VI to All Souls’ College, Oxford; the town stands "
   "where the Guinning meets the Tâf; it is a borough by prescription under three portreeves, a recorder and a "
   "town-clerk; the tumulus held to be the bards’ meeting place, now called Banc y Beili, is said to be the castle site, "
   "but is too small for the whole castle and is probably the mount on which the keep stood; near St Clears the Rebecca "
   "movement first began; the district yields corn and butter, shipped from here to Bristol, Cardiff, Bridgwater, "
   "Southampton and other ports; a new quay 150 yards long has been built.",
   "Plwyf yn rhan uchaf cantref Derllys, 9 milltir i’r gorllewin o Gaerfyrddin ar y ffordd i Hwlffordd, gyda 1167 o "
   "drigolion; daliai rhai i’w enw ddod o wraig o’r enw Clara a sefydlodd eglwys yma, eraill o gynulliad y beirdd, "
   "‘Clair’, a gynhelid ar dwmpath uchel; yn fuan wedi’r goresgyniad Normanaidd codwyd castell yma, a sylwodd Leland ar "
   "ei adfeilion yn amser Harri VIII, ‘ond maent wedi diflannu’n llwyr ers hynny’; fe’i henwir yn aml yn y cronicl "
   "Cymreig, ac fe’i cipiwyd a’i ddymchwel yn rhannol gan Lywelyn ab Iorwerth yn 1215; sefydlwyd priordy Clunaidd bach "
   "i brior a dau fynach cyn 1291 yn gell i St Martin des Champs ym Mharis, a’i ddiddymu gyda’r priordai estron dan "
   "Harri V, a rhoddodd Harri VI ei feddiannau i Goleg All Souls, Rhydychen; saif y dref lle mae’r Gynin yn cwrdd â’r "
   "Taf; mae’n fwrdeistref drwy arfer dan dri phorthfaer, cofiadur a chlerc tref; dywedir mai’r twmpath a gyfrifid yn "
   "fan cwrdd y beirdd, a elwir yn awr yn Banc y Beili, yw safle’r castell, ond mae’n rhy fach i’r castell cyfan ac yn "
   "ôl pob tebyg y mwnt y safai’r gorthwr arno ydyw; ger Sanclêr y dechreuodd mudiad Beca; mae’r ardal yn cynhyrchu ŷd a menyn, a gludir oddi yma i Fryste, "
   "Gaerdydd, Bridgwater, Southampton a phorthladdoedd eraill; codwyd cei newydd 150 llath o hyd.",
   _BHO + "pp241-248")
_s("cb32-brut-stclears", "Brut y Tywysogion", "Brut y Tywysogion",
   "The Chronicle of the Princes, pp. 235 and 287: the castle of St Clare, 1189 and 1215", *_BRUT,
   "1189 (p. 235): ‘In the ensuing year king Henry died; and after him Richard his son was crowned king … That year the "
   "lord Rhys took possession of the castles of St. Clare and Aber Corran and Llanstephan’. 1215 (p. 287): Llywelyn son "
   "of Iorwerth and the Welsh princes gathered a vast army to Carmarthen, and within five days obtained the castle and "
   "razed it; ‘and then they demolished the castles of Llanstephan and Talacharn and St. Clare’, and from there, on the "
   "eve of the feast of St Thomas the Apostle, went on to Ceredigion.",
   "1189 (t. 235): ‘Y flwyddyn wedyn bu farw’r brenin Harri; ac ar ei ôl coronwyd Rhisiart ei fab yn frenin … Y "
   "flwyddyn honno cymerodd yr arglwydd Rhys feddiant ar gestyll Sanclêr ac Abercorran a Llansteffan’. 1215 (t. 287): "
   "casglodd Llywelyn ab Iorwerth a thywysogion Cymru fyddin fawr i Gaerfyrddin, ac o fewn pum niwrnod cawsant y castell "
   "a’i fwrw i’r llawr; ‘ac yna dymchwelasant gestyll Llansteffan a Thalacharn a Sanclêr’, ac oddi yno, ar noswyl gŵyl "
   "Sant Tomos yr Apostol, aethant ymlaen i Geredigion.",
   _BRUT_URL)
_s("cb32-lloyd-stclears", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 502, 576, 580, 591, 647–648, 670 and 751: St Clears", *_LLOYD,
   "p. 502, note 64: ‘Willelmus filius Hay’ was a son of the famous Nest, and held St Clears. p. 576: before the end of "
   "1189 the Lord Rhys ‘was master of the castle of St. Clear’s, which he gave with the surrounding district to his son, "
   "Hywel Sais’; note: St Clears is named in the Itinerary (i. 10) as a castle held in 1188 by enemies of the Welsh, whose "
   "archers killed a young Welshman hastening to the archbishop to take the cross. p. 580: in 1195 William de Breos, "
   "‘employed as sheriff and as travelling justice, stormed St. Clear’s and captured within it a large number of the "
   "most trusty followers of Hywel Sais’. p. 591, note: the Cluniac priory of St Clears, a cell of St Martin des Champs "
   "in Paris, had in 1279 but two monks. p. 648: in December 1215 Llywelyn led ‘the whole chieftaincy of Wales’ in South "
   "Wales; on the 8th he attacked Carmarthen, which surrendered in five days, ‘after which with little ado he made himself "
   "master of the castles of Kidwelly, Llanstephan, St. Clear’s, Laugharne, Narberth, and Newport’; on the 26th Cardigan "
   "and Cilgerran fell, and ‘the Welsh returned joyfully to their homes’; with Llywelyn came Cynan, Gwenwynwyn, Maredudd ap Rhotpert, Rhys Gryg, Maelgwn, the sons of Gruffudd ap Rhys and those of Maelgwn ap Cadwallon; ‘Christmas was now approaching, but the mildness of the season encouraged the princes to persist in their campaign’. p. 751: a survey of Carmarthen made in 1275 shows knights doing feudal service to the lordship for holdings at St Clears, Laugharne, Llanstephan and Abercywyn. p. 670, note 86: when news of William de "
   "Breos’s imprisonment reached the king at Portsmouth on 20 April 1230, he arranged for the custody of his castles of "
   "Radnor, Brecon, Hay, Huntington, Abergavenny and St Clears.",
   "t. 502, nodyn 64: roedd ‘Willelmus filius Hay’ yn fab i Nest enwog, ac yn dal Sanclêr. t. 576: cyn diwedd 1189 roedd "
   "yr Arglwydd Rhys ‘yn feistr ar gastell Sanclêr, a’i rhoddodd gyda’r ardal o’i gwmpas i’w fab, Hywel Sais’; nodyn: "
   "enwir Sanclêr yn yr Itinerarium (i. 10) yn gastell a ddelid yn 1188 gan elynion y Cymry, a’i saethwyr a laddodd "
   "Gymro ifanc a frysiai at yr archesgob i gymryd y groes. t. 580: yn 1195 ymosododd William de Breos, ‘a gyflogid yn "
   "siryf ac yn ustus teithiol’, ar Sanclêr a dal ynddo nifer mawr o ddilynwyr ffyddlonaf Hywel Sais. t. 591, nodyn: "
   "dim ond dau fynach oedd ym mhriordy Clunaidd Sanclêr, cell i St Martin des Champs ym Mharis, yn 1279. t. 648: ym mis "
   "Rhagfyr 1215 arweiniodd Llywelyn ‘holl benaethiaid Cymru’ yn y De; ar yr 8fed ymosododd ar Gaerfyrddin, a ildiodd "
   "mewn pum niwrnod, ‘ac wedi hynny heb fawr o drafferth gwnaeth ei hun yn feistr ar gestyll Cydweli, Llansteffan, "
   "Sanclêr, Talacharn, Arberth a Threfdraeth’; ar y 26ain syrthiodd Aberteifi a Chilgerran, a ‘dychwelodd y Cymry’n "
   "llawen i’w cartrefi’; gyda Llywelyn daeth Cynan, Gwenwynwyn, Maredudd ap Rhotpert, Rhys Gryg, Maelgwn, meibion Gruffudd ap Rhys a meibion Maelgwn ap Cadwallon; ‘roedd y Nadolig yn nesáu, ond anogodd tynerwch y tymor y tywysogion i ddal ati â’u hymgyrch’. t. 751: dengys arolwg o Gaerfyrddin a wnaed yn 1275 farchogion yn gwneud gwasanaeth ffiwdal i’r arglwyddiaeth am diroedd yn Sanclêr, Talacharn, Llansteffan ac Abercywyn. t. 670, nodyn 86: pan gyrhaeddodd y newydd am garcharu William de Breos y brenin yn "
   "Portsmouth ar 20 Ebrill 1230, trefnodd i warchod ei gestyll yn Maesyfed, Aberhonddu, y Gelli, Huntington, "
   "y Fenni a Sanclêr.",
   _LLOYD_URL)
_s("cb32-gir-stclears", "Gerald of Wales, Itinerary", "Gerallt Gymro, Hanes y Daith",
   "The Itinerary through Wales, book I, chapter 10, pp. 75–76, with Hoare’s notes", *_GIR,
   "On the journey from Carmarthen towards the Cistercian monastery of Alba Domus (Whitland), the archbishop was told of "
   "the murder of a young Welshman who was ‘devoutly hastening to meet him’; turning out of the road, he had the body "
   "covered with his almoner’s cloak and commended the soul to heaven; ‘twelve archers of the adjacent castle of St. "
   "Clare, who had assassinated the young man, were on the following day signed with the cross at Alba Domus, as a "
   "punishment for their crime’. Hoare’s notes: Alba Domus was called in Welsh Ty Gwyn ar Daf; St Clears is a long "
   "village where the Cathgenny meets the Taf; on the bank of the Cathgenny stood the castle, ‘of which not one stone is "
   "left; but the artificial tumulus on which the citadel was placed, and other broken ground, mark its ancient site’.",
   "Ar y daith o Gaerfyrddin tua mynachlog Sistersaidd Alba Domus (Hendy-gwyn), clywodd yr archesgob am lofruddio Cymro "
   "ifanc a oedd ‘yn brysio’n ddefosiynol i’w gyfarfod’; gan droi o’r ffordd, rhoddodd orchuddio’r corff â mantell ei "
   "elusennwr a chyflwyno’r enaid i’r nef; ‘cafodd deuddeg saethwr o gastell Sanclêr gerllaw, a lofruddiasai’r llanc, eu "
   "nodi â’r groes yn Alba Domus drannoeth, yn gosb am eu trosedd’. Nodiadau Hoare: Ty Gwyn ar Daf oedd enw Cymraeg Alba "
   "Domus; pentref hir yw Sanclêr lle mae’r Gynin (Cathgenny) yn cwrdd â’r Taf; ar lan y Gynin safai’r castell, ‘nad oes "
   "un garreg ohono ar ôl; ond mae’r twmpath gwneud y gosodwyd y gorthwr arno, a thir drylliedig arall, yn nodi ei hen "
   "safle’.",
   _GIR_URL)

# ---------- Rhayader Castle ----------
_s("cb32-cadw-rhayader", "Cadw", "Cadw", "Rhayader Castle: scheduled monument RD132", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Rhayader Castle’, number RD132, as a medieval castle in the community of "
   "Rhayader, Powys.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Rhayader Castle’, rhif RD132, yn gastell canoloesol yng "
   "nghymuned Rhaeadr Gwy, Powys.",
   _SAM + "2610")
_s("cb32-brut-rhayader", "Brut y Tywysogion", "Brut y Tywysogion",
   "The Chronicle of the Princes, pp. 231, 241 and 343: Rhaiadr Gwy and Gwerthrynion", *_BRUT,
   "1177 (p. 231): ‘Einon Clud was slain; and Morgan, son of Maredudd, was slain. And then the lord Rhys erected the "
   "castle of Rhaiadr Gwy’. 1178: the sons of Cynan son of Owain Gwynedd ‘warred against the lord Rhys’. 1179: ‘And then "
   "Cadwallon was killed’. 1194 (p. 241): ‘the lord Rhys built the castle of Rhaiadr Gwy the second time. That year Rhys "
   "was seized by his sons and imprisoned; and Howel the Saxon released his father, by deceiving Maelgwn, son of Rhys. "
   "And then the sons of Cadwallon demolished the castle of Nyver, which was the property of Maelgwn, and the castle of "
   "Rhaiadr Gwy’ (another text: ‘burned the castle of Rhaiadr Gwy’). 1256 (p. 343): Llywelyn son of Gruffudd ‘wrested "
   "Gwerthrynion from Roger Mortimer, and held it in his own hand’.",
   "1177 (t. 231): ‘lladdwyd Einion Clud; a lladdwyd Morgan ap Maredudd. Ac yna cododd yr arglwydd Rhys gastell Rhaeadr "
   "Gwy’. 1178: bu meibion Cynan ab Owain Gwynedd ‘yn rhyfela yn erbyn yr arglwydd Rhys’. 1179: ‘Ac yna lladdwyd "
   "Cadwallon’. 1194 (t. 241): ‘adeiladodd yr arglwydd Rhys gastell Rhaeadr Gwy yr eilwaith. Y flwyddyn honno daliwyd "
   "Rhys gan ei feibion a’i garcharu; a rhyddhaodd Hywel Sais ei dad drwy dwyllo Maelgwn ap Rhys. Ac yna dymchwelodd "
   "meibion Cadwallon gastell Nyfer, a oedd yn eiddo i Faelgwn, a chastell Rhaeadr Gwy’ (testun arall: ‘llosgasant "
   "gastell Rhaeadr Gwy’). 1256 (t. 343): ‘dygodd’ Llywelyn ap Gruffudd Wrtheyrnion oddi ar Roger Mortimer, ‘a’i dal yn "
   "ei law ei hun’.",
   _BRUT_URL)
_s("cb32-lloyd-rhayader", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 553, 567, 580 and 719: Gwerthrynion and Maelienydd", *_LLOYD,
   "p. 553: at the council of 1177 Cadwallon ap Madog of Maelienydd came from the region between the Wye and the Severn; "
   "‘the death of his brother, Einion Clud, is recorded by the Welsh chronicles under this very year’. p. 567: Einion ab "
   "Einion Clud succeeded his father in Elfael in 1177; in Maelienydd, Cadwallon ap Madog was succeeded in 1179 by his "
   "son Maelgwn; Cadwallon ‘had been killed by certain followers of Roger, the heir to the Mortimer estates, as he was "
   "returning from the king’s presence under the protection of a royal safe-conduct’; some of the offenders were put to "
   "death and Roger himself was cast into prison. p. 580: in 1195 ‘Roger Mortimer, returned from his exile, attacked "
   "Maelienydd and rebuilt the castle of Cymaron’. p. 719: ‘The last conquest of the year [1256] was Gwerthrynion, taken "
   "from Roger Mortimer and retained by Llywelyn for himself’.",
   "t. 553: yng nghyngor 1177 daeth Cadwallon ap Madog o Faelienydd o’r tir rhwng Gwy a Hafren; ‘cofnodir marw ei frawd, "
   "Einion Clud, gan y croniclau Cymreig dan yr union flwyddyn hon’. t. 567: dilynodd Einion ab Einion Clud ei dad yn "
   "Elfael yn 1177; ym Maelienydd, dilynwyd Cadwallon ap Madog yn 1179 gan ei fab Maelgwn; ‘lladdwyd’ Cadwallon ‘gan rai "
   "o ddilynwyr Roger, etifedd stadau Mortimer, wrth iddo ddychwelyd o ŵydd y brenin dan nawdd gwarant diogelwch "
   "brenhinol’; dienyddiwyd rhai o’r troseddwyr a thaflwyd Roger ei hun i garchar. t. 580: yn 1195 ‘ymosododd Roger "
   "Mortimer, wedi dychwelyd o’i alltudiaeth, ar Faelienydd ac ailgodi castell Cymaron’. t. 719: ‘Concwest olaf y "
   "flwyddyn [1256] oedd Gwrtheyrnion, a gymerwyd oddi ar Roger Mortimer ac a gadwodd Llywelyn iddo’i hun’.",
   _LLOYD_URL)
_s("cb32-gir-rhayader", "Gerald of Wales, Itinerary", "Gerallt Gymro, Hanes y Daith",
   "The Itinerary through Wales, book I, chapter 1, pp. 15–16, with Hoare’s notes", *_GIR,
   "In the church of Glascum in Elfael is a portable bell called Bangu, said to have belonged to St David; ‘a certain "
   "woman secretly conveyed this bell to her husband, who was confined in the castle of Raidergwy, near Warthrenion "
   "(which Rhys, son of Gruffydd, had lately built) for the purpose of his deliverance’; the keepers would not free him "
   "but seized the bell, ‘and in the same night, by divine vengeance, the whole town, except the wall on which the bell "
   "hung, was consumed by fire’. Hoare’s notes: in 1174 Gwyrthrynion was held by Einion ap Rhys, son-in-law of Prince "
   "Rhys; the church of St Germanus is now St Harmon’s, three or four miles from Rhayader on the road to Llanidloes; at "
   "Rhayader ‘the site only of the castle, built by prince Rhys … now remains at a short distance from the village; it "
   "was strongly situated on a natural rock above the river Wye, which, below the bridge, forms a cataract’.",
   "Yn eglwys Glascwm yn Elfael mae cloch law o’r enw Bangu, y dywedir iddi fod yn eiddo i Ddewi Sant; ‘cludodd rhyw "
   "wraig y gloch hon yn ddirgel at ei gŵr, a oedd yn garcharor yng nghastell Rhaeadr Gwy, ger Gwrtheyrnion (a godasai "
   "Rhys fab Gruffudd yn ddiweddar), i’w ryddhau’; ni fynnai’r ceidwaid ei ollwng ond cipiasant y gloch, ‘a’r un noson, "
   "drwy ddialedd dwyfol, llosgwyd y dref gyfan, ond y mur yr hongiai’r gloch arno’. Nodiadau Hoare: yn 1174 Einion ap "
   "Rhys, mab-yng-nghyfraith y Tywysog Rhys, a ddaliai Wrtheyrnion; Llanarmon (St Harmon) yw eglwys Garmon bellach, dair "
   "neu bedair milltir o Raeadr ar y ffordd i Lanidloes; yn Rhaeadr ‘dim ond safle’r castell a gododd y tywysog Rhys sydd "
   "ar ôl, ychydig o’r pentref; safai’n gadarn ar graig naturiol uwchben afon Gwy, sydd, islaw’r bont, yn ffurfio "
   "rhaeadr’.",
   _GIR_URL)
_s("cb32-williams-rhayader", "Williams, History of Radnorshire", "Williams, Hanes Sir Faesyfed",
   "The History of Radnorshire, pp. 228–230 and 248–253: the hundred, town and castle of Rhayader", *_JWR,
   "pp. 229–230: the hundred was part of the land of the old lords of Maelienydd; the greatest of them was Elystan "
   "Glodrydd, and after him it passed to Cadwgan, Idnerth, Madog, Cadwallon the founder of Abbey Cwmhir, and Maelgwn; "
   "the hundred passed from the line of Elystan Glodrydd to the sons of Rhys ap Gruffudd, Prince of South "
   "Wales, ‘who erected the castle of Rhaiadrgwy, and endowed his abbey of Strata Florida with certain parcels of lands "
   "situated in the upper part of this hundred, and now denominated the Grainge of Cwmdauddwr’. p. 248: the place ‘was "
   "ever considered by the Princes of Wales, and by their enemies, as of great importance, the object of frequent "
   "contests’. pp. 251–253: the castle stood on a nook of the Wye a little above the present stone bridge, at the end of "
   "Maes-bach; no part of the superstructure remains, though Williams remembered large foundation stones on the spot; "
   "the only entrance is a narrow space on the north-east between two deep trenches cut in very solid rock, one leading "
   "to the river on the north, the other more to the east; along the south runs a ditch about 16 feet deep and 12 feet "
   "wide, down to a steep precipice from which a spring once supplied the garrison and now supplies the town; the three "
   "trenches form three sides of a hexagon; a barrow on the brow of the hill to the west served as a look-out post; "
   "Williams wrote that Einion Clud and Morgan ap Maredudd were killed on the hills of Cwmdauddwr as they returned from "
   "Aberteifi, and that Rhys built the castle to repel such raids; the sons of Cynan son of Owain Gwynedd besieged it for "
   "a long time and withdrew; after defeating Hubert de Burgh, Llywelyn ab Iorwerth laid siege to the castle, ‘which he "
   "took by assault and burned to the ground’, with Mortimer’s garrison.",
   "tt. 229–230: roedd y cantref yn rhan o dir hen arglwyddi Maelienydd; y mwyaf ohonynt oedd Elystan Glodrydd, ac ar "
   "ei ôl aeth i Gadwgan, Idnerth, Madog, Cadwallon sefydlydd Abaty Cwm-hir, a Maelgwn; aeth y cantref o linach Elystan Glodrydd i feibion Rhys ap Gruffudd, Tywysog y De, ‘a gododd gastell "
   "Rhaeadr Gwy, ac a waddolodd ei abaty yn Ystrad Fflur â rhai darnau o dir yn rhan uchaf y cantref hwn, a elwir yn awr "
   "yn Grange Cwmdeuddwr’. t. 248: ‘ystyriwyd y lle erioed gan Dywysogion Cymru, a chan eu gelynion, yn un o bwys mawr, "
   "ac yn achos ymryson mynych’. tt. 251–253: safai’r castell mewn cilfach o afon Gwy ychydig uwchlaw’r bont gerrig "
   "bresennol, ar ben Maes-bach; nid oes dim o’r adeilad ar ôl, er bod Williams yn cofio cerrig sylfaen mawr ar y fan; yr "
   "unig fynedfa yw llain gul ar y gogledd-ddwyrain rhwng dwy ffos ddofn wedi’u torri mewn craig galed iawn, un yn arwain "
   "at yr afon i’r gogledd, a’r llall yn fwy tua’r dwyrain; ar hyd y de rhed ffos tua 16 troedfedd o ddyfnder a 12 "
   "troedfedd o led, i lawr at ddibyn serth lle tarddai ffynnon a fu’n cyflenwi’r gwarchodlu ac sy’n cyflenwi’r dref "
   "bellach; mae’r tair ffos yn ffurfio tair ochr hecsagon; bu crug ar ael y bryn i’r gorllewin yn wylfa; ysgrifennodd "
   "Williams i Einion Clud a Morgan ap Maredudd gael eu lladd ar fryniau Cwmdeuddwr wrth ddychwelyd o Aberteifi, ac i Rys "
   "godi’r castell i wrthsefyll cyrchoedd o’r fath; bu meibion Cynan ab Owain Gwynedd yn gwarchae arno am amser hir cyn "
   "troi’n ôl; wedi trechu Hubert de Burgh, gwarchaeodd Llywelyn ab Iorwerth ar y castell, ‘a’i gipio drwy ymosod a’i "
   "losgi i’r llawr’, gyda gwarchodlu Mortimer.",
   _AO + "historyradnorsh00willgoog")
_s("cb32-lewis-rhayader", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Rhaiadr, Rhayader, or Rhayder", *_LEWIS,
   "The name signifies a cataract, and the Welsh call the town ‘Rhaiadr Gwy’ from the river; the Wye rushed over a ledge "
   "of rocks in a cataract whose roar could be heard far off, until the stone bridge of 1780 opened a wider channel by "
   "clearing the rocks; in 1231 Llywelyn, after taking the castle of Montgomery and burning the town, ‘advanced to this "
   "place, where he made similar devastations’; the town stands on the eastern bank of the Wye and has four streets "
   "running from the market-house in the centre nearly to the cardinal points.",
   "Ystyr yr enw yw rhaeadr, a Rhaeadr Gwy y geilw’r Cymry’r dref, o’r afon; rhuthrai Gwy dros silff o greigiau mewn "
   "rhaeadr y clywid ei rhu o bell, nes i’r bont gerrig a godwyd yn 1780 agor sianel ehangach drwy glirio’r creigiau; yn "
   "1231 daeth Llywelyn, wedi cipio castell Trefaldwyn a llosgi’r dref, ‘i’r lle hwn, a gwneud difrod tebyg’; saif y dref "
   "ar lan ddwyreiniol Gwy, gyda phedair stryd yn rhedeg o neuadd y farchnad yn y canol bron at bedwar pwynt y cwmpawd.",
   _BHO + "pp345-356")


LONG["roch-castle"] = _page([
    ("Roch Castle stands on a crag of bare rock in the parish of Roch, about six miles north-west of Haverfordwest, close to the shore of St Brides Bay.[[cite:cb32-lewis-roch]] It is one tall tower, built in the 13th century by the de la Roche family, who took their name from the rock itself.[[cite:cb32-rcahmw-roch,cb32-fenton-roch]] It was the seat of one of the great families of Rhos, and in 1644 it changed hands twice in the Civil War.[[cite:cb32-lewis-roch,cb32-phil-roch]]",
     "Saif Castell y Garn ar glogwyn o graig noeth ym mhlwyf y Garn, tua chwe milltir i’r gogledd-orllewin o Hwlffordd, yn agos at lan Bae Sain Ffraid.[[cite:cb32-lewis-roch]] Un tŵr tal ydyw, a godwyd yn y 13eg ganrif gan deulu de la Roche, a gymerodd eu henw o’r graig ei hun.[[cite:cb32-rcahmw-roch,cb32-fenton-roch]] Bu’n sedd i un o deuluoedd mawr Rhos, ac yn 1644 newidiodd ddwylo ddwywaith yn y Rhyfel Cartref.[[cite:cb32-lewis-roch,cb32-phil-roch]]"),
    ("|| Stands | On a rocky ridge above Roch, Pembrokeshire, about six miles north-west of Haverfordwest[[cite:cb32-lewis-roch]]",
     "|| Saif | Ar gefnen greigiog uwchben y Garn, Sir Benfro, tua chwe milltir i’r gogledd-orllewin o Hwlffordd[[cite:cb32-lewis-roch]]"),
    ("|| Kind | A D-shaped tower of three storeys on a crag[[cite:cb32-rcahmw-roch,cb32-fenton-roch]]",
     "|| Math | Tŵr tri llawr ar ffurf D ar glogwyn[[cite:cb32-rcahmw-roch,cb32-fenton-roch]]"),
    ("|| Built | 13th century, by the de la Roche family[[cite:cb32-rcahmw-roch]]",
     "|| Codwyd | 13eg ganrif, gan deulu de la Roche[[cite:cb32-rcahmw-roch]]"),
    ("|| Civil War | Surrendered to Parliament early in 1644; taken for the king in July 1644[[cite:cb32-phil-roch,cb16-phil-hwest-1644]]",
     "|| Rhyfel Cartref | Ildiodd i’r Senedd yn gynnar yn 1644; cipiwyd dros y brenin ym mis Gorffennaf 1644[[cite:cb32-phil-roch,cb16-phil-hwest-1644]]"),
    ("## A Rock on the Edge of Rhos",
     "## Craig ar Ymyl Rhos"),
    ("The parish takes its name from a rocky ridge that rises sharply out of the plain. The castle sits on its summit.[[cite:cb32-lewis-roch]] Samuel Lewis wrote that it stood near the very edge of the district of Rhos, and was raised as a border fortress by the early Norman invaders, or by the Flemings who settled in this corner of Pembrokeshire in the reign of Henry I.[[cite:cb32-lewis-roch]]",
     "Mae’r plwyf yn cael ei enw o gefnen greigiog sy’n codi’n sydyn o’r gwastadedd. Mae’r castell ar ei chopa.[[cite:cb32-lewis-roch]] Ysgrifennodd Samuel Lewis ei fod yn sefyll ar union ymyl ardal Rhos, ac iddo gael ei godi’n gaer ffin gan y goresgynwyr Normanaidd cynnar, neu gan y Ffleminiaid a ymsefydlodd yn y gornel hon o Sir Benfro yn nheyrnasiad Harri I.[[cite:cb32-lewis-roch]]"),
    ("The line it guarded can still be traced. An old road called the Causeway runs from St Catherine’s Bridge on the Western Cleddau, makes ‘directly for Roch Castle’, and ends at Nolton Haven.[[cite:cb32-rcahmw-rhos]] The Royal Commission found that its course through Roch and Nolton is the boundary between the Welsh and English parts of western Pembrokeshire. South of it there are hardly any Welsh place-names. North of it, the English names are few.[[cite:cb32-rcahmw-rhos]]",
     "Gellir olrhain y llinell a warchodai o hyd. Mae hen ffordd o’r enw’r Causeway yn rhedeg o Bont Sant Catrin ar Gleddau Wen, yn anelu ‘yn syth am Gastell y Garn’, ac yn gorffen yn Nolton Haven.[[cite:cb32-rcahmw-rhos]] Canfu’r Comisiwn Brenhinol mai ei llwybr drwy’r Garn a Nolton yw’r ffin rhwng rhannau Cymraeg a Saesneg gorllewin Sir Benfro. I’r de ohoni nid oes fawr ddim enwau lleoedd Cymraeg. I’r gogledd ohoni, ychydig yw’r enwau Saesneg.[[cite:cb32-rcahmw-rhos]]"),
    ("So the tower looks over two lands. To the north lay the country where the Cymry kept their language and their names, rising to the Preseli mountains. To the south lay the settlers’ Rhos. Richard Fenton, the Pembrokeshire historian, noticed the same line in the churches. The settlers’ churches, he wrote, were usually marked by steeples, and he was surprised that Roch church had none.[[cite:cb32-rcahmw-rhos,cb32-fenton-roch]]",
     "Felly mae’r tŵr yn edrych dros ddwy wlad. I’r gogledd roedd y wlad lle cadwodd y Cymry eu hiaith a’u henwau, yn codi at fynyddoedd y Preseli. I’r de roedd Rhos yr ymsefydlwyr. Sylwodd Richard Fenton, hanesydd Sir Benfro, ar yr un llinell yn yr eglwysi. Tyrau oedd nod eglwysi’r ymsefydlwyr fel rheol, meddai, a synnodd nad oedd un gan eglwys y Garn.[[cite:cb32-rcahmw-rhos,cb32-fenton-roch]]"),
    ("## Adam de Rupe and the de la Roche Family",
     "## Adam de Rupe a Theulu de la Roche"),
    ("Fenton called Roch ‘the Castle of the Rock’. He held that the rock gave its name to the first owner on record, Adam de Rupe, who also founded Pill Priory.[[cite:cb32-fenton-roch]] Lewis added that some writers thought Adam built the castle, and that the parish church was his work as well.[[cite:cb32-lewis-roch]] Adam had great power and lands in this part of Pembrokeshire. He gave Pill Priory lands across Rhos and the churches of his conquest, and at the head of his gifts stood the church of Saint Mary of Roch, beside the castle.[[cite:cb32-fenton-pill]]",
     "Galwodd Fenton y Garn yn ‘Gastell y Graig’. Daliai mai’r graig a roddodd ei enw i’r perchennog cyntaf y clywn amdano, Adam de Rupe, a sefydlodd Briordy Pill hefyd.[[cite:cb32-fenton-roch]] Ychwanegodd Lewis fod rhai awduron yn credu mai Adam a gododd y castell, ac mai ei waith ef oedd eglwys y plwyf hefyd.[[cite:cb32-lewis-roch]] Roedd gan Adam rym a thiroedd mawr yn y rhan hon o Sir Benfro. Rhoddodd i Briordy Pill diroedd ar draws Rhos ac eglwysi ei goncwest, ac ar ben ei roddion safai eglwys y Santes Fair yn y Garn, wrth ymyl y castell.[[cite:cb32-fenton-pill]]"),
    ("The family played its part beyond Wales too. The Royal Commission named ‘de la Rupe, who had fixed his eyrie at Roch castle’, among the men of Pembrokeshire who went to Ireland in the time of Strongbow, in 1168 and 1169.[[cite:cb32-rcahmw-rhos]]",
     "Chwaraeodd y teulu ei ran y tu hwnt i Gymru hefyd. Enwodd y Comisiwn Brenhinol ‘de la Rupe, a osododd ei nyth yng Nghastell y Garn’, ymhlith gwŷr Sir Benfro a aeth i Iwerddon yn amser Strongbow, yn 1168 a 1169.[[cite:cb32-rcahmw-rhos]]"),
    ("Fenton believed that the care of Rhos was given to one of the de la Roches, with Roch and Benton castles at the two ends of his charge, and that he lived in each by turns. An inquiry of Edward IV’s reign showed that the family lands ran almost from one castle to the other.[[cite:cb12-fenton-benton]] Fenton traced the line from Adam down to Thomas de la Roche, the last of the male line, whose two daughters shared the family lands.[[cite:cb12-fenton-benton]]",
     "Credai Fenton i ofal Rhos gael ei roi i un o deulu de la Roche, gyda chestyll y Garn a Benton ar ddau ben ei gyfrifoldeb, ac iddo fyw ym mhob un bob yn ail. Dangosodd ymchwiliad o deyrnasiad Edward IV fod tiroedd y teulu’n ymestyn bron o’r naill gastell i’r llall.[[cite:cb12-fenton-benton]] Olrheiniodd Fenton y llinach o Adam i lawr at Thomas de la Roche, yr olaf o’r llinach wrywaidd, a rannwyd tiroedd y teulu rhwng ei ddwy ferch.[[cite:cb12-fenton-benton]]"),
    ("## The Tower on the Crag",
     "## Y Tŵr ar y Clogwyn"),
    ("The castle holds the south-west end of a rocky ridge that runs nearly east and west, a little north of the church. The summit is broken into rough points, and the walls were built to wrap round them, so that ‘the rock and the masonry seem thoroughly incorporated’.[[cite:cb32-fenton-roch]] From far off it looks like a small turret, but close at hand it is much larger. No higher ground lay near enough for an enemy to fire down on it.[[cite:cb32-fenton-roch]]",
     "Mae’r castell ar ben de-orllewinol cefnen greigiog sy’n rhedeg bron o’r dwyrain i’r gorllewin, ychydig i’r gogledd o’r eglwys. Mae’r copa wedi’i dorri’n bigau garw, a chodwyd y muriau i lapio amdanynt, fel bod ‘y graig a’r gwaith maen fel petaent wedi’u hasio’n llwyr’.[[cite:cb32-fenton-roch]] O bell mae’n edrych fel tyred bach, ond o’i ymyl mae’n llawer mwy. Nid oedd tir uwch yn ddigon agos i elyn saethu i lawr arno.[[cite:cb32-fenton-roch]]"),
    ("G. T. Clark, the castle scholar, described it as a D-shaped tower set on one horn of a double outcrop of volcanic rock. He dated it to the reign of Henry III, or more likely to the early years of Edward I.[[cite:cb32-rcahmw-roch]] Clark took the lowest floor for the garrison’s quarters, though a mass of living rock filled a quarter of it.[[cite:cb32-rcahmw-roch]] Lewis wrote that on the south side the rock rises into the walls for nearly half their height.[[cite:cb32-lewis-roch]]",
     "Disgrifiodd G. T. Clark, ysgolhaig y cestyll, ef yn dŵr ar ffurf D ar un corn o frigiad dwbl o graig folcanig. Dyddiodd ef i deyrnasiad Harri III, neu’n fwy tebygol i flynyddoedd cynnar Edward I.[[cite:cb32-rcahmw-roch]] Barnodd Clark mai i’r gwarchodlu yr oedd y llawr isaf, er bod talp o graig fyw yn llenwi chwarter ohono.[[cite:cb32-rcahmw-roch]] Ysgrifennodd Lewis fod y graig ar yr ochr ddeheuol yn codi i’r muriau am bron eu hanner uchder.[[cite:cb32-lewis-roch]]"),
    ("A straight stair in the wall led up past a garderobe to the front door and the chapel. The door had no portcullis, but it was set well above the ground. The main room filled the square part of the tower, with three large windows facing west, north and east. Every floor had its own fireplace, and the floors were of timber.[[cite:cb32-rcahmw-roch]]",
     "Arweiniai grisiau syth yn y mur heibio i dŷ bach at y drws blaen a’r capel. Nid oedd porthcwlis i’r drws, ond roedd wedi’i osod yn uchel uwchlaw’r ddaear. Llenwai’r brif ystafell ran sgwâr y tŵr, gyda thair ffenestr fawr yn wynebu’r gorllewin, y gogledd a’r dwyrain. Roedd gan bob llawr ei le tân ei hun, a’r lloriau o bren.[[cite:cb32-rcahmw-roch]]"),
    ("In the projection on the south face was a small vaulted oratory, with another vaulted chamber above it.[[cite:cb32-rcahmw-roch]] Fenton saw groined roofs and oriel windows in these smaller rooms, looking out over the steep rock. The walls are on average five feet ten inches thick.[[cite:cb32-fenton-roch]] At the foot of the rock a double bank and ditch closed in a lower yard, and Clark found stones showing that a walled court was once planned around the rest of the crag.[[cite:cb32-rcahmw-roch]]",
     "Yn yr estyniad ar yr wyneb deheuol roedd capel bach cromennog, gyda siambr gromennog arall uwch ei ben.[[cite:cb32-rcahmw-roch]] Gwelodd Fenton doeau cromennog a ffenestri oriel yn yr ystafelloedd llai hyn, yn edrych dros y graig serth. Mae’r muriau tua phum troedfedd a deg modfedd o drwch ar gyfartaledd.[[cite:cb32-fenton-roch]] Wrth droed y graig roedd clawdd a ffos ddwbl yn cau cwrt isaf, a chafodd Clark gerrig yn dangos i gwrt caerog gael ei gynllunio unwaith o amgylch gweddill y clogwyn.[[cite:cb32-rcahmw-roch]]"),
    ("## The Story of the Viper",
     "## Hanes y Wiber"),
    ("Fenton wrote down the story that the district told of the tower. A lord of the de la Roche family had been warned that he would die from the bite of a viper. So he built his castle on a bare rock, far from any growth that might hide a snake, and shut himself inside for years. One day a bundle of firewood was carried in, and a viper hidden in it bit him, and he died.[[cite:cb32-fenton-roch]] At Langwm church, Fenton added, people showed a crusader’s tomb as his, with a strap winding round the leg that they took for the viper.[[cite:cb32-fenton-roch]]",
     "Cofnododd Fenton yr hanes a adroddai’r ardal am y tŵr. Roedd arglwydd o deulu de la Roche wedi’i rybuddio y byddai farw o frathiad gwiber. Felly cododd ei gastell ar graig noeth, ymhell o bob tyfiant a allai guddio neidr, a’i gau ei hun i mewn am flynyddoedd. Un diwrnod cariwyd ffagod o goed tân i mewn, a brathodd gwiber a guddiai ynddo ef, a bu farw.[[cite:cb32-fenton-roch]] Yn eglwys Llangwm, ychwanegodd Fenton, dangosai pobl fedd croesgadwr fel ei fedd ef, gyda strapen yn troelli am y goes a gymerent am y wiber.[[cite:cb32-fenton-roch]]"),
    ("## The Heiresses and the Walters",
     "## Yr Aeresau a Theulu Walter"),
    ("After the last male heir died, an inquiry into the family’s lands named the castle as ruinous and deserted.[[cite:cb32-fenton-roch,cb32-rcahmw-roch]] Fenton and Lewis both wrote that about the reign of Henry VI the great de la Roche estates were divided between two co-heiresses. One married Lord Ferrers, and the husband of the other soon sold his share.[[cite:cb32-fenton-roch,cb32-lewis-roch]]",
     "Wedi marw’r etifedd gwryw olaf, enwodd ymchwiliad i diroedd y teulu’r castell yn adfeiliedig a gwag.[[cite:cb32-fenton-roch,cb32-rcahmw-roch]] Ysgrifennodd Fenton a Lewis ill dau i stadau mawr de la Roche gael eu rhannu tua theyrnasiad Harri VI rhwng dwy gyd-aeres. Priododd un yr Arglwydd Ferrers, a gwerthodd gŵr y llall ei gyfran yn fuan.[[cite:cb32-fenton-roch,cb32-lewis-roch]]"),
    ("Later the Walter family were known as the Walters of Roch and Rosemarket. Lucy Walter, the mother of the Duke of Monmouth, was one of that family.[[cite:cb27-rcahmw-dale]]",
     "Yn ddiweddarach adwaenid teulu Walter fel teulu Walter o’r Garn a Rhosmarch. Roedd Lucy Walter, mam Dug Mynwy, yn un o’r teulu hwnnw.[[cite:cb27-rcahmw-dale]]"),
    ("## Roch in the Civil War, 1644",
     "## Y Garn yn y Rhyfel Cartref, 1644"),
    ("When the Civil War reached Pembrokeshire, the Earl of Carbery held the county for the king. To shut in the Parliament men at Pembroke he garrisoned Tenby and Haverfordwest, guarded Carew, and put Roch Castle ‘in a posture of defence’.[[cite:cb32-phil-roch]] Fenton named its commander as Captain Francis Edwards of Summerhill, a house in the neighbourhood.[[cite:cb32-fenton-roch]]",
     "Pan gyrhaeddodd y Rhyfel Cartref Sir Benfro, daliai Iarll Carbery y sir dros y brenin. I gau gwŷr y Senedd i mewn ym Mhenfro rhoddodd warchodlu yn Ninbych-y-pysgod a Hwlffordd, gwarchod Caeriw, a rhoi Castell y Garn ‘mewn cyflwr amddiffyn’.[[cite:cb32-phil-roch]] Enwodd Fenton ei gadlywydd fel y Capten Francis Edwards o Summerhill, tŷ yn y gymdogaeth.[[cite:cb32-fenton-roch]]"),
    ("Early in 1644 the tide turned. Parliament’s ships took the fort at Pill, the Royalists left Haverfordwest in haste, and Colonel Rowland Laugharne entered the town without a shot. Within two days Roch Castle surrendered.[[cite:cb16-phil-hwest-1644]] The Parliament account called it ‘a very considerable stronghold, had it water’.[[cite:cb32-phil-roch]] The Royal Commission records that it gave in after a short siege.[[cite:cb32-rcahmw-roch]]",
     "Yn gynnar yn 1644 trodd y llanw. Cipiodd llongau’r Senedd y gaer yn Pill, gadawodd y Brenhinwyr Hwlffordd ar frys, ac aeth y Cyrnol Rowland Laugharne i mewn i’r dref heb ergyd. O fewn deuddydd ildiodd Castell y Garn.[[cite:cb16-phil-hwest-1644]] Galwodd adroddiad y Senedd ef yn ‘gadarnle sylweddol iawn, pe bai ganddo ddŵr’.[[cite:cb32-phil-roch]] Mae’r Comisiwn Brenhinol yn cofnodi iddo ildio wedi gwarchae byr.[[cite:cb32-rcahmw-roch]]"),
    ("In the summer the king’s general Charles Gerard swept west through Cardigan, Newcastle Emlyn and Laugharne, and early in July Roch Castle fell to him as well.[[cite:cb32-phil-roch]] The Royalist newsbook Mercurius Aulicus reported that he stormed Roch, ‘a very considerable place’, and took a booty of 500 oxen and 2,000 sheep.[[cite:cb32-phil-roch]]",
     "Yn yr haf ysgubodd cadfridog y brenin, Charles Gerard, tua’r gorllewin drwy Aberteifi, Castellnewydd Emlyn a Thalacharn, ac yn gynnar ym mis Gorffennaf syrthiodd Castell y Garn iddo yntau.[[cite:cb32-phil-roch]] Adroddodd papur newydd y Brenhinwyr, Mercurius Aulicus, iddo ymosod ar y Garn, ‘lle sylweddol iawn’, a chymryd ysbail o 500 o ychen a 2,000 o ddefaid.[[cite:cb32-phil-roch]]"),
    ("The siege left its own story. The district told that Captain Edwards threw a javelin from a window of the tower that cut the string of Oliver Cromwell’s helmet, and that an old woman of Brawdy, about 110 years old in 1745, remembered seeing Roch castle on fire. Fenton himself pointed out that the rider could not have been Cromwell, who did not come to Pembrokeshire until the summer of 1648.[[cite:cb32-fenton-roch]]",
     "Gadawodd y gwarchae ei hanes ei hun. Adroddai’r ardal i’r Capten Edwards daflu gwaywffon o ffenestr yn y tŵr a dorrodd linyn helm Oliver Cromwell, a bod hen wraig o Breudeth, tua 110 oed yn 1745, yn cofio gweld Castell y Garn ar dân. Nododd Fenton ei hun na allai’r marchog fod yn Cromwell, na ddaeth i Sir Benfro tan haf 1648.[[cite:cb32-fenton-roch]]"),
    ("## Saint Mary’s Parish",
     "## Plwyf y Santes Fair"),
    ("Below the castle stands the church of Saint Mary, a plain building with no tower. The parish once had two chapels of ease, both in ruins by Lewis’s day. One stood at Hilton. The other, Caradoc’s chapel at Trefran near the bay, was built where the body of Saint Caradoc rested on its way to burial at St Davids.[[cite:cb32-lewis-roch]] John Grant, third son of the vicar John Grant, left £500 to found a free school in the parish.[[cite:cb32-lewis-roch]]",
     "Islaw’r castell saif eglwys y Santes Fair, adeilad plaen heb dŵr. Bu gan y plwyf ddau gapel anwes, y ddau’n adfeilion erbyn dydd Lewis. Safai un yn Hilton. Codwyd y llall, capel Caradog yn Nhrefran ger y bae, lle gorffwysodd corff Sant Caradog ar ei ffordd i’w gladdu yn Nhyddewi.[[cite:cb32-lewis-roch]] Gadawodd John Grant, trydydd mab y ficer John Grant, £500 i sefydlu ysgol rad yn y plwyf.[[cite:cb32-lewis-roch]]"),
    ("## Roch Today",
     "## Y Garn Heddiw"),
    ("By 1811 the castle had passed through several hands and belonged to Rees Stokes.[[cite:cb32-fenton-roch]] When the Royal Commission published its Pembrokeshire inventory in 1925, the owners had turned the old tower into a home again, and the chapel was in use as a private room, still under its ribbed stone vault.[[cite:cb32-rcahmw-roch]]",
     "Erbyn 1811 roedd y castell wedi mynd drwy sawl llaw ac yn eiddo i Rees Stokes.[[cite:cb32-fenton-roch]] Pan gyhoeddodd y Comisiwn Brenhinol ei restr o henebion Sir Benfro yn 1925, roedd y perchnogion wedi troi’r hen dŵr yn gartref unwaith eto, a’r capel yn ystafell breifat, o dan ei gromen garreg asennog o hyd.[[cite:cb32-rcahmw-roch]]"),
    ("The view from the top has not changed. Fenton described it reaching from the islands off St Davids, round the whole sweep of St Brides Bay, to Gower lost on the far horizon, and rising inland to the Preseli mountains.[[cite:cb32-fenton-roch]] Roch Castle still stands where it was built, on the rock that gave it its name, at the line where Welsh Pembrokeshire meets the land of Rhos.[[cite:cb32-fenton-roch,cb32-rcahmw-rhos]]",
     "Nid yw’r olygfa o’r copa wedi newid. Disgrifiodd Fenton hi’n ymestyn o’r ynysoedd ger Tyddewi, o amgylch holl dro Bae Sain Ffraid, i Ŵyr ar goll ar y gorwel pell, ac yn codi tua’r tir at fynyddoedd y Preseli.[[cite:cb32-fenton-roch]] Mae Castell y Garn yn dal i sefyll lle y’i codwyd, ar y graig a roddodd iddo ei enw, ar y llinell lle mae Sir Benfro Gymraeg yn cwrdd â gwlad Rhos.[[cite:cb32-fenton-roch,cb32-rcahmw-rhos]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-benton-castle.html | Benton Castle, the other end of the de la Roche lands",
     "-> place-benton-castle.html | Castell Benton, pen arall tiroedd de la Roche"),
    ("-> place-haverfordwest-castle.html | Haverfordwest Castle",
     "-> place-haverfordwest-castle.html | Castell Hwlffordd"),
    ("-> place-carew-castle.html | Carew Castle",
     "-> place-carew-castle.html | Castell Caeriw"),
])


LONG["st-clears-castle"] = _page([
    ("St Clears Castle is the great mound and bailey at the foot of the town of St Clears in Carmarthenshire, close to where the river Cynin meets the Taf.[[cite:cb32-cadw-stclears,cb32-gir-stclears]] In 1189 the Lord Rhys took it and gave it to his son Hywel Sais, and in 1215 Llywelyn ab Iorwerth won it again on his great winter march through the south.[[cite:cb32-lloyd-stclears,cb32-brut-stclears]]",
     "Castell Sanclêr yw’r mwnt a’r beili mawr wrth droed tref Sanclêr yn Sir Gaerfyrddin, yn agos at y fan lle mae afon Cynin yn cwrdd â’r Taf.[[cite:cb32-cadw-stclears,cb32-gir-stclears]] Yn 1189 cipiodd yr Arglwydd Rhys ef a’i roi i’w fab Hywel Sais, ac yn 1215 enillodd Llywelyn ab Iorwerth ef eto ar ei ymgyrch aeaf fawr drwy’r De.[[cite:cb32-lloyd-stclears,cb32-brut-stclears]]"),
    ("|| Stands | St Clears, Carmarthenshire, where the Cynin meets the Taf[[cite:cb32-lewis-stclears,cb32-gir-stclears]]",
     "|| Saif | Sanclêr, Sir Gaerfyrddin, lle mae’r Gynin yn cwrdd â’r Taf[[cite:cb32-lewis-stclears,cb32-gir-stclears]]"),
    ("|| Kind | Motte and bailey[[cite:cb32-cadw-stclears]]",
     "|| Math | Mwnt a beili[[cite:cb32-cadw-stclears]]"),
    ("|| Taken | By the Lord Rhys in 1189; by Llywelyn ab Iorwerth in 1215[[cite:cb32-brut-stclears]]",
     "|| Cipiwyd | Gan yr Arglwydd Rhys yn 1189; gan Lywelyn ab Iorwerth yn 1215[[cite:cb32-brut-stclears]]"),
    ("|| Protected | Scheduled monument CM095[[cite:cb32-cadw-stclears]]",
     "|| Gwarchodir | Heneb gofrestredig CM095[[cite:cb32-cadw-stclears]]"),
    ("## A Name from Normandy",
     "## Enw o Normandi"),
    ("St Clears lies nine miles west of Carmarthen, on the old road to Haverfordwest. In the Middle Ages it lay in the commote of Derllys.[[cite:cb32-lewis-stclears]] The Welsh form of its name is Sanclêr. Thomas Morgan, who studied the place-names of Wales, wrote that the Normans built both a castle and a church here soon after their conquest, and gave the church to a saint of their own, Saint Clar, who died a martyr in Normandy on 4 November 894. In old Welsh writings the place is called Sain Cler.[[cite:t3b-morgan-stclears]]",
     "Mae Sanclêr naw milltir i’r gorllewin o Gaerfyrddin, ar yr hen ffordd i Hwlffordd. Yn yr Oesoedd Canol roedd yng nghwmwd Derllys.[[cite:cb32-lewis-stclears]] Ysgrifennodd Thomas Morgan, a astudiodd enwau lleoedd Cymru, i’r Normaniaid godi castell ac eglwys yma’n fuan wedi’u concwest, a rhoi’r eglwys i un o’u seintiau eu hunain, Sant Clar, a fu farw’n ferthyr yn Normandi ar 4 Tachwedd 894. Yn yr hen ysgrifeniadau Cymraeg gelwir y lle yn Sain Cler.[[cite:t3b-morgan-stclears]]"),
    ("Older writers had other ideas. Samuel Lewis recorded that some traced the name to a holy woman called Clara, and others to an assembly of the bards that met on the high mound by the river.[[cite:cb32-lewis-stclears]]",
     "Roedd gan awduron hŷn syniadau eraill. Cofnododd Samuel Lewis fod rhai’n olrhain yr enw i wraig sanctaidd o’r enw Clara, ac eraill i gynulliad o’r beirdd a gyfarfu ar y twmpath uchel ger yr afon.[[cite:cb32-lewis-stclears]]"),
    ("## The Normans at St Clears",
     "## Y Normaniaid yn Sanclêr"),
    ("The castle was raised soon after the Normans came into this part of Wales.[[cite:cb32-lewis-stclears]] One of its early holders was William fitz Hay, a son of the famous Nest.[[cite:cb32-lloyd-stclears]]",
     "Codwyd y castell yn fuan wedi i’r Normaniaid ddod i’r rhan hon o Gymru.[[cite:cb32-lewis-stclears]] Un o’i ddeiliaid cynnar oedd William fitz Hay, mab i Nest enwog.[[cite:cb32-lloyd-stclears]]"),
    ("Beside the castle the Normans set a small priory of the Cluniac order. It was a cell of the abbey of Saint Martin des Champs in Paris, and Lewis wrote that it was made for a prior and two monks.[[cite:cb32-lewis-stclears]] J. E. Lloyd found that in 1279 it had only two monks.[[cite:cb32-lloyd-stclears]] It was closed with the other foreign priories under Henry V, and Henry VI gave its lands to All Souls College, Oxford.[[cite:cb32-lewis-stclears]] Cadw protects the remains of its cloister buildings as a scheduled monument.[[cite:cb32-cadw-stclears-priory]]",
     "Wrth ymyl y castell gosododd y Normaniaid briordy bach o urdd Cluny. Cell i abaty Saint Martin des Champs ym Mharis ydoedd, ac ysgrifennodd Lewis iddo gael ei wneud i brior a dau fynach.[[cite:cb32-lewis-stclears]] Canfu J. E. Lloyd mai dau fynach yn unig oedd ynddo yn 1279.[[cite:cb32-lloyd-stclears]] Fe’i caewyd gyda’r priordai estron eraill dan Harri V, a rhoddodd Harri VI ei diroedd i Goleg All Souls, Rhydychen.[[cite:cb32-lewis-stclears]] Mae Cadw yn gwarchod olion adeiladau ei glwystr yn heneb gofrestredig.[[cite:cb32-cadw-stclears-priory]]"),
    ("## Gerald of Wales Passes By, 1188",
     "## Gerallt Gymro’n Mynd Heibio, 1188"),
    ("In 1188 Archbishop Baldwin rode through Wales to raise men for the crusade, with Gerald of Wales beside him. On the road from Carmarthen to Whitland they heard that a young Welshman had been murdered as he hurried to meet them. The archbishop turned aside, had the body covered with his almoner’s cloak, and prayed for the young man’s soul.[[cite:cb32-gir-stclears]]",
     "Yn 1188 marchogodd yr Archesgob Baldwin drwy Gymru i godi gwŷr i’r groesgad, gyda Gerallt Gymro wrth ei ochr. Ar y ffordd o Gaerfyrddin i Hendy-gwyn clywsant fod Cymro ifanc wedi’i lofruddio wrth iddo frysio i’w cyfarfod. Trodd yr archesgob o’r neilltu a gorchmynnodd i’r corff gael ei orchuddio â mantell ei elusennwr. Yna gweddïodd dros enaid y llanc.[[cite:cb32-gir-stclears]]"),
    ("The killers were twelve bowmen from the castle of St Clears. The next day, at Whitland, they were made to take the cross themselves, as a punishment for their crime.[[cite:cb32-gir-stclears]] Lloyd noted that in that year St Clears was a castle held by the enemies of the Cymry.[[cite:cb32-lloyd-stclears]]",
     "Deuddeg saethwr o gastell Sanclêr oedd y llofruddion. Drannoeth, yn Hendy-gwyn, gorfodwyd hwy i gymryd y groes eu hunain, yn gosb am eu trosedd.[[cite:cb32-gir-stclears]] Nododd Lloyd mai castell yn nwylo gelynion y Cymry oedd Sanclêr y flwyddyn honno.[[cite:cb32-lloyd-stclears]]"),
    ("## The Lord Rhys Takes St Clears, 1189",
     "## Yr Arglwydd Rhys yn Cipio Sanclêr, 1189"),
    ("The next year brought the change. King Henry II died in 1189, and the Lord Rhys, prince of Deheubarth, struck at once. The chronicle of the princes records: ‘That year the lord Rhys took possession of the castles of St. Clare and Aber Corran and Llanstephan’.[[cite:cb32-brut-stclears]] Before the year was out, Lloyd wrote, Rhys ‘was master of the castle of St. Clear’s, which he gave with the surrounding district to his son, Hywel Sais’.[[cite:cb32-lloyd-stclears]]",
     "Daeth y newid y flwyddyn wedyn. Bu farw’r Brenin Harri II yn 1189, a tharodd yr Arglwydd Rhys, tywysog Deheubarth, ar unwaith. Mae cronicl y tywysogion yn cofnodi: ‘Y flwyddyn honno cymerodd yr arglwydd Rhys feddiant ar gestyll Sanclêr ac Abercorran a Llansteffan’.[[cite:cb32-brut-stclears]] Cyn diwedd y flwyddyn, ysgrifennodd Lloyd, roedd Rhys ‘yn feistr ar gastell Sanclêr, a’i rhoddodd gyda’r ardal o’i gwmpas i’w fab, Hywel Sais’.[[cite:cb32-lloyd-stclears]]"),
    ("St Clears was the first of a run of victories. In 1190 Rhys rebuilt the fortress of Kidwelly, in 1191 he took Nevern, and in 1193 Hywel Sais surprised Wiston and its lord.[[cite:cb05-lloyd-1192]] The Lord Rhys was winning back the south-west castle by castle.",
     "Sanclêr oedd y cyntaf mewn cyfres o fuddugoliaethau. Yn 1190 ailgododd Rhys gaer Cydweli, yn 1191 cipiodd Nanhyfer, ac yn 1193 rhuthrodd Hywel Sais ar Gas-wis a’i harglwydd.[[cite:cb05-lloyd-1192]] Roedd yr Arglwydd Rhys yn ennill y de-orllewin yn ôl, gastell wrth gastell."),
    ("## William de Breos Storms St Clears, 1195",
     "## William de Breos yn Ymosod ar Sanclêr, 1195"),
    ("In 1195 the Normans struck back. William de Breos, then high in the king’s favour and serving as sheriff and travelling justice, stormed St Clears and captured inside it a large number of Hywel Sais’s most trusted followers.[[cite:cb32-lloyd-stclears]] Hywel feared that the enemy would go on to win back Cemais, so he pulled down the defences of Nevern before they could be taken.[[cite:cb31-lloyd-1194]]",
     "Yn 1195 tarodd y Normaniaid yn ôl. Ymosododd William de Breos, a oedd yn uchel yn ffafr y brenin ac yn gwasanaethu’n siryf ac yn ustus teithiol, ar Sanclêr a dal ynddo nifer mawr o ddilynwyr ffyddlonaf Hywel Sais.[[cite:cb32-lloyd-stclears]] Ofnai Hywel y byddai’r gelyn yn mynd ymlaen i ailennill Cemais, felly tynnodd amddiffynfeydd Nanhyfer i lawr cyn y gellid eu cipio.[[cite:cb31-lloyd-1194]]"),
    ("## Llywelyn’s Winter March, 1215",
     "## Ymgyrch Aeaf Llywelyn, 1215"),
    ("Twenty years later the castle fell to the Cymry again. In December 1215 Llywelyn ab Iorwerth led the princes of all Wales into the south, the first time he had led the whole of them to battle. On 8 December he attacked Carmarthen, which surrendered in five days.[[cite:cb32-lloyd-stclears]] The chronicle records: ‘and then they demolished the castles of Llanstephan and Talacharn and St. Clare’.[[cite:cb32-brut-stclears]]",
     "Ugain mlynedd yn ddiweddarach syrthiodd y castell i’r Cymry eto. Ym mis Rhagfyr 1215 arweiniodd Llywelyn ab Iorwerth dywysogion Cymru gyfan i’r De, y tro cyntaf iddo eu harwain i gyd i ryfel. Ar 8 Rhagfyr ymosododd ar Gaerfyrddin, a ildiodd mewn pum niwrnod.[[cite:cb32-lloyd-stclears]] Mae’r cronicl yn cofnodi: ‘ac yna dymchwelasant gestyll Llansteffan a Thalacharn a Sanclêr’.[[cite:cb32-brut-stclears]]"),
    ("Lloyd wrote that Llywelyn took Kidwelly, Llansteffan, St Clears, Laugharne, Narberth and Newport ‘with little ado’. On 26 December Cardigan and Cilgerran fell too. Then, as the chronicler wrote with pride, ‘the Welsh returned joyfully to their homes’.[[cite:cb32-lloyd-stclears]]",
     "Ysgrifennodd Lloyd i Lywelyn gipio Cydweli, Llansteffan, Sanclêr, Talacharn, Arberth a Threfdraeth ‘heb fawr o drafferth’. Ar 26 Rhagfyr syrthiodd Aberteifi a Chilgerran hefyd. Yna, fel yr ysgrifennodd y croniclydd yn falch, ‘dychwelodd y Cymry’n llawen i’w cartrefi’.[[cite:cb32-lloyd-stclears]]"),
    ("Llywelyn did not come alone. With him rode Gwenwynwyn of Powys, Rhys Gryg and Maelgwn, sons of the Lord Rhys, and many other princes. Christmas was near, but the mild weather urged them to carry on.[[cite:cb32-lloyd-stclears]] On the eve of the feast of Saint Thomas the Apostle they turned north from the Taf into Ceredigion.[[cite:cb32-brut-stclears]]",
     "Ni ddaeth Llywelyn ar ei ben ei hun. Gydag ef marchogai Gwenwynwyn o Bowys, Rhys Gryg a Maelgwn, meibion yr Arglwydd Rhys, a llawer o dywysogion eraill. Roedd y Nadolig yn agos, ond anogodd y tywydd mwyn hwy i ddal ati.[[cite:cb32-lloyd-stclears]] Ar noswyl gŵyl Sant Tomos yr Apostol troesant tua’r gogledd o’r Taf i Geredigion.[[cite:cb32-brut-stclears]]"),
    ("## A Castle of the Breos Lords",
     "## Castell Arglwyddi Breos"),
    ("St Clears passed back to the Breos family. In April 1230 news reached King Henry III that Llywelyn had imprisoned William de Breos. The king at once arranged for the keeping of William’s castles: Radnor, Brecon, Hay, Huntington, Abergavenny and St Clears.[[cite:cb32-lloyd-stclears]]",
     "Aeth Sanclêr yn ôl i deulu Breos. Ym mis Ebrill 1230 cyrhaeddodd y newydd y Brenin Harri III fod Llywelyn wedi carcharu William de Breos. Trefnodd y brenin ar unwaith i warchod cestyll William: Maesyfed, Aberhonddu, y Gelli, Huntington, y Fenni a Sanclêr.[[cite:cb32-lloyd-stclears]]"),
    ("St Clears stayed a knightly holding of the royal lordship of Carmarthen. A survey of Carmarthen made in 1275 found knights holding land at St Clears, Laugharne, Llansteffan and Abercywyn in return for service to the lordship.[[cite:cb32-lloyd-stclears]]",
     "Arhosodd Sanclêr yn dir marchog i arglwyddiaeth frenhinol Caerfyrddin. Canfu arolwg o Gaerfyrddin a wnaed yn 1275 farchogion yn dal tir yn Sanclêr, Talacharn, Llansteffan ac Abercywyn am wasanaeth i’r arglwyddiaeth.[[cite:cb32-lloyd-stclears]]"),
    ("St Clears saw war once more in the days of Owain Glyndŵr. In August 1405 a French army landed at Milford and joined Owain’s men, and a French chronicler recorded that together they attacked Haverfordwest, Picton, Tenby, St Clears, Carmarthen and Cardigan in quick succession.[[cite:gl-ogs-french]]",
     "Gwelodd Sanclêr ryfel unwaith eto yn nyddiau Owain Glyndŵr. Ym mis Awst 1405 glaniodd byddin Ffrengig yn Aberdaugleddau ac ymuno â gwŷr Owain, a chofnododd croniclydd Ffrengig iddynt ymosod gyda’i gilydd ar Hwlffordd, Picton, Dinbych-y-pysgod, Sanclêr, Caerfyrddin ac Aberteifi y naill ar ôl y llall.[[cite:gl-ogs-french]]"),
    ("## The Mound by the River",
     "## Y Twmpath wrth yr Afon"),
    ("John Leland, the antiquary of Henry VIII, still saw ruins of the castle, but by the 19th century they had gone.[[cite:cb32-lewis-stclears]] Sir Richard Colt Hoare, who translated Gerald, wrote that not one stone was left, but that the raised mound on which the keep had stood, with other broken ground, still marked the site on the bank of the Cynin.[[cite:cb32-gir-stclears]]",
     "Gwelai John Leland, hynafiaethydd Harri VIII, adfeilion y castell o hyd, ond erbyn y 19eg ganrif roeddent wedi mynd.[[cite:cb32-lewis-stclears]] Ysgrifennodd Syr Richard Colt Hoare, a gyfieithodd Gerallt, nad oedd un garreg ar ôl, ond bod y twmpath y safai’r gorthwr arno, a thir drylliedig arall, yn dal i nodi’r safle ar lan y Gynin.[[cite:cb32-gir-stclears]]"),
    ("The mound is called Banc y Beili. Lewis judged it too small to have held the whole castle, and thought it was the mount on which the keep stood, with the rest of the castle in the yard below.[[cite:cb32-lewis-stclears]] Today Cadw protects the motte and its bailey as a scheduled monument.[[cite:cb32-cadw-stclears]]",
     "Banc y Beili yw enw’r twmpath. Barnai Lewis ei fod yn rhy fach i ddal y castell cyfan, a chredai mai’r mwnt y safai’r gorthwr arno ydoedd, gyda gweddill y castell yn y buarth islaw.[[cite:cb32-lewis-stclears]] Heddiw mae Cadw yn gwarchod y mwnt a’i feili yn heneb gofrestredig.[[cite:cb32-cadw-stclears]]"),
    ("The castle town lived on as a small borough. In Lewis’s day it was still governed by three portreeves, a recorder and a town clerk, chosen at its own courts.[[cite:cb32-lewis-stclears]] And it was here that Rebecca rose again, opening the great rising of 1842 and 1843. On 18 November 1842 a new tollgate near the Mermaid Tavern was pulled down within hours of going up, and when it was rebuilt, men dressed in women’s clothes smashed it again on 12 December.[[cite:rr-stclears]]",
     "Parhaodd tref y castell yn fwrdeistref fach. Yn nydd Lewis roedd yn dal dan lywodraeth tri phorthfaer, cofiadur a chlerc tref, a ddewisid yn ei llysoedd ei hun.[[cite:cb32-lewis-stclears]] Ac yma y cododd Beca eto, gan agor helynt fawr 1842 ac 1843. Ar 18 Tachwedd 1842 tynnwyd tollborth newydd ger tafarn y Mermaid i lawr o fewn oriau i’w godi, a phan ailgodwyd hi, maluriodd dynion mewn dillad merched hi eto ar 12 Rhagfyr.[[cite:rr-stclears]]"),
    ("The river that once fed the castle ditch also carried the town’s trade. Corn and butter from the farms around were shipped from St Clears to Bristol, Cardiff, Bridgwater and Southampton, and a new quay 150 yards long was built on the Taf.[[cite:cb32-lewis-stclears]]",
     "Cariai’r afon a fu’n llenwi ffos y castell fasnach y dref hefyd. Cludid ŷd a menyn o’r ffermydd o gwmpas o Sanclêr i Fryste, Caerdydd, Bridgwater a Southampton, a chodwyd cei newydd 150 llath o hyd ar y Taf.[[cite:cb32-lewis-stclears]]"),
    ("So the green mound by the Cynin holds a long story: a Norman castle, won by the Lord Rhys for his son, taken back, then won again by Llywelyn ab Iorwerth in the winter of 1215, and at its foot the town where Rebecca’s great rising of 1842 began.[[cite:cb32-brut-stclears,cb32-lloyd-stclears,rr-stclears]]",
     "Felly mae’r twmpath gwyrdd ger y Gynin yn dal hanes hir: castell Normanaidd, a enillwyd gan yr Arglwydd Rhys i’w fab, a gollwyd, ac a enillwyd eto gan Lywelyn ab Iorwerth yng ngaeaf 1215, ac wrth ei droed y dref lle dechreuodd helynt fawr Beca yn 1842.[[cite:cb32-brut-stclears,cb32-lloyd-stclears,rr-stclears]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-st-clears.html | St Clears, the town",
     "-> town-st-clears.html | Tref Sanclêr"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
    ("-> place-laugharne-castle.html | Laugharne Castle",
     "-> place-laugharne-castle.html | Castell Talacharn"),
    ("-> place-whitland-abbey.html | Whitland Abbey",
     "-> place-whitland-abbey.html | Abaty Hendy-gwyn"),
    ("-> battle-the-rebecca-riots.html | The Rebecca Riots",
     "-> battle-the-rebecca-riots.html | Helyntion Beca"),
])


LONG["rhayader-castle"] = _page([
    ("Rhayader Castle, Castell Rhaeadr Gwy, stood on a rock above the river Wye at Rhayader, in the heart of Wales.[[cite:cb32-cadw-rhayader,cb32-gir-rhayader]] The Lord Rhys, prince of Deheubarth, built it in 1177 and built it again in 1194. It guarded the commote of Gwerthrynion and one of the main roads between north and south.[[cite:cb32-brut-rhayader,cb32-williams-rhayader]]",
     "Safai Castell Rhaeadr Gwy ar graig uwchben afon Gwy yn Rhaeadr, yng nghanol Cymru.[[cite:cb32-cadw-rhayader,cb32-gir-rhayader]] Cododd yr Arglwydd Rhys, tywysog Deheubarth, ef yn 1177 a’i godi eto yn 1194. Gwarchodai gwmwd Gwrtheyrnion ac un o’r prif ffyrdd rhwng y gogledd a’r de.[[cite:cb32-brut-rhayader,cb32-williams-rhayader]]"),
    ("|| Stands | On a rock above the Wye, by the bridge at Rhayader, Powys[[cite:cb32-williams-rhayader,cb32-gir-rhayader]]",
     "|| Saif | Ar graig uwchben Gwy, ger y bont yn Rhaeadr, Powys[[cite:cb32-williams-rhayader,cb32-gir-rhayader]]"),
    ("|| Built | By the Lord Rhys in 1177; rebuilt by him in 1194[[cite:cb32-brut-rhayader]]",
     "|| Codwyd | Gan yr Arglwydd Rhys yn 1177; fe’i hailgododd yn 1194[[cite:cb32-brut-rhayader]]"),
    ("|| Kind | A rock platform cut off by rock-cut ditches[[cite:srs-cw-rhayader,cb32-williams-rhayader]]",
     "|| Math | Llwyfan o graig wedi’i dorri i ffwrdd gan ffosydd yn y graig[[cite:srs-cw-rhayader,cb32-williams-rhayader]]"),
    ("|| Protected | Scheduled monument RD132[[cite:cb32-cadw-rhayader]]",
     "|| Gwarchodir | Heneb gofrestredig RD132[[cite:cb32-cadw-rhayader]]"),
    ("## The Waterfall on the Wye",
     "## Y Rhaeadr ar Wy"),
    ("The town takes its name from a rhaeadr, a waterfall, on the Wye beside it. The Cymry called it Rhaeadr Gwy, from its place on the eastern bank of the river.[[cite:t3b-morgan-rhayader]] The water once rushed over a ledge of rocks with a roar that could be heard far away. When the stone bridge was built in 1780, the rocks were cleared and the river ran more quietly.[[cite:cb32-lewis-rhayader]]",
     "Mae’r dref yn cael ei henw o raeadr ar afon Gwy yn ei hymyl. Rhaeadr Gwy y’i galwai’r Cymry, o’i lle ar lan ddwyreiniol yr afon.[[cite:t3b-morgan-rhayader]] Ar un adeg rhuthrai’r dŵr dros silff o greigiau gyda rhu y gellid ei glywed o bell. Pan godwyd y bont gerrig yn 1780, cliriwyd y creigiau a rhedodd yr afon yn dawelach.[[cite:cb32-lewis-rhayader]]"),
    ("## The Land of Gwrtheyrn",
     "## Gwlad Gwrtheyrn"),
    ("Rhayader lay in the commote of Gwerthrynion, which took its name from Gwrtheyrn. Its early lords traced their line to Gwrtheyrn Gwrthenau himself. J. E. Lloyd held that ‘the castle of Gwerthrynion on the river Wye’, named in the old accounts of Gwrtheyrn’s last days, means Rhayader.[[cite:srs-lloyd-gwerthrynion]] A few miles to the north stood the old church of Saint Garmon at St Harmon, where a staff of Saint Curig, covered in gold and silver, was kept.[[cite:cb32-gir-rhayader,srs-lloyd-gwerthrynion]] Gerald of Wales wrote that the staff was shaped like a cross at the top, and that people who came to it with an offering of a penny were cured of swellings of the glands. Saint Harmon’s had once been a clas, a mother church of the old Welsh kind.[[cite:t3b-gerald-gwrthrynion,srs-lloyd-gwerthrynion]]",
     "Roedd Rhaeadr yng nghwmwd Gwrtheyrnion, a gafodd ei enw o Wrtheyrn. Olrheiniai ei arglwyddi cynnar eu tras i Wrtheyrn Gwrthenau ei hun. Daliai J. E. Lloyd fod ‘castell Gwrtheyrnion ar afon Gwy’, a enwir yn yr hen hanesion am ddyddiau olaf Gwrtheyrn, yn golygu Rhaeadr.[[cite:srs-lloyd-gwerthrynion]] Ychydig filltiroedd i’r gogledd safai hen eglwys Garmon yn Llanarmon, lle cedwid ffon Sant Curig, wedi’i gorchuddio ag aur ac arian.[[cite:cb32-gir-rhayader,srs-lloyd-gwerthrynion]] Ysgrifennodd Gerallt Gymro fod y ffon ar ffurf croes ar ei phen, a bod y rhai a ddôi ati gydag offrwm o geiniog yn cael eu hiacháu o chwyddiadau’r chwarennau. Bu Llanarmon unwaith yn glas, mam-eglwys o’r hen fath Gymreig.[[cite:t3b-gerald-gwrthrynion,srs-lloyd-gwerthrynion]]"),
    ("The Wye country around Rhayader belonged to the old lords of Maelienydd. Jonathan Williams named the greatest of them as Elystan Glodrydd, and traced the line after him through Cadwgan, Idnerth and Madog to Cadwallon, the founder of Abbey Cwmhir, and his son Maelgwn.[[cite:cb32-williams-rhayader]]",
     "Roedd gwlad Gwy o gwmpas Rhaeadr yn eiddo i hen arglwyddi Maelienydd. Enwodd Jonathan Williams y mwyaf ohonynt fel Elystan Glodrydd, ac olrhain y llinach ar ei ôl drwy Gadwgan, Idnerth a Madog at Gadwallon, sefydlydd Abaty Cwm-hir, a’i fab Maelgwn.[[cite:cb32-williams-rhayader]]"),
    ("In the days of the Lord Rhys, Gwerthrynion was held by Einion ap Rhys, who was married to one of Rhys’s daughters.[[cite:srs-lloyd-gloucester-1175,cb32-gir-rhayader]] At Gloucester in 1175 the Lord Rhys had come before the king at the head of the princes of the south, and Einion was among his kin.[[cite:srs-lloyd-gloucester-1175]]",
     "Yn nyddiau’r Arglwydd Rhys, Einion ap Rhys a ddaliai Wrtheyrnion, ac roedd yn briod ag un o ferched Rhys.[[cite:srs-lloyd-gloucester-1175,cb32-gir-rhayader]] Yng Nghaerloyw yn 1175 roedd yr Arglwydd Rhys wedi dod gerbron y brenin ar flaen tywysogion y De, ac roedd Einion ymhlith ei geraint.[[cite:srs-lloyd-gloucester-1175]]"),
    ("## The Lord Rhys Builds on the Wye, 1177",
     "## Yr Arglwydd Rhys yn Codi ar Wy, 1177"),
    ("The chronicle of the princes sets down the building in a few words. In 1177 ‘Einon Clud was slain; and Morgan, son of Maredudd, was slain. And then the lord Rhys erected the castle of Rhaiadr Gwy’.[[cite:cb32-brut-rhayader]] Einion Clud was lord of Elfael, a brother of Cadwallon of Maelienydd.[[cite:cb32-lloyd-rhayader]] Jonathan Williams, the historian of Radnorshire, wrote that Einion and Morgan were killed on the hills of Cwmdeuddwr on their way home from Cardigan, and that Rhys built the castle to guard the land against such raids.[[cite:cb32-williams-rhayader]]",
     "Mae cronicl y tywysogion yn cofnodi’r codi mewn ychydig eiriau. Yn 1177 ‘lladdwyd Einion Clud; a lladdwyd Morgan ap Maredudd. Ac yna cododd yr arglwydd Rhys gastell Rhaeadr Gwy’.[[cite:cb32-brut-rhayader]] Einion Clud oedd arglwydd Elfael, brawd i Gadwallon o Faelienydd.[[cite:cb32-lloyd-rhayader]] Ysgrifennodd Jonathan Williams, hanesydd Sir Faesyfed, i Einion a Morgan gael eu lladd ar fryniau Cwmdeuddwr ar eu ffordd adref o Aberteifi, ac i Rys godi’r castell i warchod y wlad rhag cyrchoedd o’r fath.[[cite:cb32-williams-rhayader]]"),
    ("Williams also wrote that the castle stood where it commanded the road between north and south Wales, and that the princes and their enemies alike held Rhayader to be a place of great importance.[[cite:cb32-williams-rhayader]] Rhys gave lands in the hills above the town to his abbey of Strata Florida, still known in Williams’s day as the Grange of Cwmdeuddwr.[[cite:cb32-williams-rhayader]]",
     "Ysgrifennodd Williams hefyd fod y castell yn sefyll lle y rheolai’r ffordd rhwng gogledd a de Cymru, a bod y tywysogion a’u gelynion fel ei gilydd yn cyfrif Rhaeadr yn lle o bwys mawr.[[cite:cb32-williams-rhayader]] Rhoddodd Rhys diroedd yn y bryniau uwchben y dref i’w abaty yn Ystrad Fflur, a elwid o hyd yn nydd Williams yn Grange Cwmdeuddwr.[[cite:cb32-williams-rhayader]]"),
    ("## A Castle Cut from the Rock",
     "## Castell wedi’i Dorri o’r Graig"),
    ("The castle stood on a bluff above the Wye, a little upstream of the bridge. Its rocky platform is about 50 metres by 40. The slope down to the river was quarried into a sheer cliff, and on the landward side a ditch about 10 metres wide was cut through the rock.[[cite:srs-cw-rhayader]] Sir Richard Colt Hoare described it as strongly placed on a natural rock above the river, which below the bridge formed the waterfall.[[cite:cb32-gir-rhayader]]",
     "Safai’r castell ar glogwyn uwchben Gwy, ychydig i fyny’r afon o’r bont. Mae ei lwyfan creigiog tua 50 metr wrth 40. Chwarelwyd y llethr at yr afon yn glogwyn syth, ac ar yr ochr tua’r tir torrwyd ffos tua 10 metr o led drwy’r graig.[[cite:srs-cw-rhayader]] Disgrifiodd Syr Richard Colt Hoare ef yn gadarn ar graig naturiol uwchben yr afon, a ffurfiai’r rhaeadr islaw’r bont.[[cite:cb32-gir-rhayader]]"),
    ("Jonathan Williams knew the site well. He remembered large foundation stones lying there, though nothing of the walls remained. The only way in was a narrow neck of rock on the north-east, between two deep trenches cut into very hard rock. Along the south ran a ditch about 16 feet deep and 12 feet wide, down to a steep drop where a spring rose. That spring had watered the garrison, and in Williams’s day it watered the town. The three trenches made three sides of a six-sided figure, the shape of the fortress, and a mound on the brow of the hill to the west served as a look-out post for the garrison.[[cite:cb32-williams-rhayader]]",
     "Roedd Jonathan Williams yn adnabod y safle’n dda. Cofiai gerrig sylfaen mawr yn gorwedd yno, er nad oedd dim o’r muriau ar ôl. Yr unig ffordd i mewn oedd gwddf cul o graig ar y gogledd-ddwyrain, rhwng dwy ffos ddofn wedi’u torri mewn craig galed iawn. Ar hyd y de rhedai ffos tua 16 troedfedd o ddyfnder a 12 troedfedd o led, i lawr at ddibyn serth lle codai ffynnon. Y ffynnon honno a roddai ddŵr i’r gwarchodlu, ac yn nydd Williams i’r dref. Ffurfiai’r tair ffos dair ochr i ffigur chweochrog, siâp y gaer, a bu twmpath ar ael y bryn i’r gorllewin yn wylfa i’r gwarchodlu.[[cite:cb32-williams-rhayader]]"),
    ("The same plan, high ground above a cliff cut off by rock-cut ditches, is found at the Lord Rhys’s castles at Cilgerran, Cardigan, Dinefwr and Nevern.[[cite:srs-cw-rhayader]]",
     "Ceir yr un cynllun, tir uchel uwchben clogwyn wedi’i dorri i ffwrdd gan ffosydd yn y graig, yng nghestyll yr Arglwydd Rhys yng Nghilgerran, Aberteifi, Dinefwr a Nanhyfer.[[cite:srs-cw-rhayader]]"),
    ("## The First Tests",
     "## Y Profion Cyntaf"),
    ("The new castle was soon tried. In 1178 the sons of Cynan ab Owain Gwynedd made war on the Lord Rhys.[[cite:cb32-brut-rhayader]] Williams wrote that they laid siege to Rhayader for a long time, but in the end gave up and went home.[[cite:cb32-williams-rhayader]]",
     "Profwyd y castell newydd yn fuan. Yn 1178 rhyfelodd meibion Cynan ab Owain Gwynedd yn erbyn yr Arglwydd Rhys.[[cite:cb32-brut-rhayader]] Ysgrifennodd Williams iddynt warchae ar Raeadr am amser hir, ond rhoi’r gorau iddi yn y diwedd a mynd adref.[[cite:cb32-williams-rhayader]]"),
    ("Gerald of Wales, writing about his journey of 1188, told a story of the castle ‘which Rhys, son of Gruffydd, had lately built’. A woman secretly carried Bangu, Saint David’s hand bell from Glascwm, to her husband, a prisoner in the castle, hoping it would set him free. The keepers kept the man and seized the bell. That same night, Gerald wrote, the whole town burned, all but the wall on which the bell hung.[[cite:cb32-gir-rhayader]]",
     "Adroddodd Gerallt Gymro, wrth ysgrifennu am ei daith yn 1188, hanes am y castell ‘a godasai Rhys fab Gruffudd yn ddiweddar’. Cariodd gwraig Bangu, cloch law Dewi Sant o Lascwm, yn ddirgel at ei gŵr, carcharor yn y castell, gan obeithio y byddai’n ei ryddhau. Cadwodd y ceidwaid y dyn a chipio’r gloch. Yr un noson, ysgrifennodd Gerallt, llosgodd y dref gyfan, ond y mur yr hongiai’r gloch arno.[[cite:cb32-gir-rhayader]]"),
    ("## Built a Second Time, 1194",
     "## Ei Godi’r Eilwaith, 1194"),
    ("The neighbouring land of Maelienydd was ruled by Rhys’s kinsman Cadwallon ap Madog. In 1179 Cadwallon was killed by followers of Roger Mortimer as he came home from the king’s court under a royal safe-conduct. The crown treated it as a grave crime: some of the killers were put to death, and Roger himself was thrown into prison. Maelgwn ap Cadwallon took his father’s place in Maelienydd.[[cite:cb32-lloyd-rhayader]]",
     "Câr i Rys, Cadwallon ap Madog, a lywodraethai wlad gyfagos Maelienydd. Yn 1179 lladdwyd Cadwallon gan ddilynwyr Roger Mortimer wrth iddo ddod adref o lys y brenin dan warant diogelwch brenhinol. Trinodd y goron hyn yn drosedd ddifrifol: dienyddiwyd rhai o’r lladdwyr, a thaflwyd Roger ei hun i garchar. Cymerodd Maelgwn ap Cadwallon le ei dad ym Maelienydd.[[cite:cb32-lloyd-rhayader]]"),
    ("In 1194, the chronicle says, ‘the lord Rhys built the castle of Rhaiadr Gwy the second time’. That year Rhys was seized by his sons and imprisoned, and Hywel Sais set his father free. Then the sons of Cadwallon pulled down the castle of Nevern and the castle of Rhaiadr Gwy.[[cite:cb32-brut-rhayader]] The next year Roger Mortimer marched into Maelienydd and rebuilt his castle at Cymaron.[[cite:cb32-lloyd-rhayader]]",
     "Yn 1194, medd y cronicl, ‘adeiladodd yr arglwydd Rhys gastell Rhaeadr Gwy yr eilwaith’. Y flwyddyn honno daliwyd Rhys gan ei feibion a’i garcharu, a rhyddhaodd Hywel Sais ei dad. Yna tynnodd meibion Cadwallon gastell Nanhyfer a chastell Rhaeadr Gwy i lawr.[[cite:cb32-brut-rhayader]] Y flwyddyn wedyn gorymdeithiodd Roger Mortimer i Faelienydd ac ailgodi ei gastell yng Nghymaron.[[cite:cb32-lloyd-rhayader]]"),
    ("## The Mortimers and the Princes of Gwynedd",
     "## Y Mortimeriaid a Thywysogion Gwynedd"),
    ("After the Lord Rhys died, the Mortimers rebuilt the castle about the year 1200.[[cite:srs-cw-rhayader]] In 1231 Llywelyn ab Iorwerth took Montgomery and burned the town, and then came on to Rhayader.[[cite:cb32-lewis-rhayader]] Williams wrote that he took the castle by storm from its Mortimer garrison and burned it to the ground.[[cite:cb32-williams-rhayader]] It was never raised again as a fortress, though it was still called a castle in 1316.[[cite:srs-cw-rhayader]]",
     "Wedi marw’r Arglwydd Rhys, ailgododd y Mortimeriaid y castell tua’r flwyddyn 1200.[[cite:srs-cw-rhayader]] Yn 1231 cipiodd Llywelyn ab Iorwerth Drefaldwyn a llosgi’r dref, ac yna daeth ymlaen i Raeadr.[[cite:cb32-lewis-rhayader]] Ysgrifennodd Williams iddo gipio’r castell drwy ymosod ar warchodlu Mortimer, a’i losgi i’r llawr.[[cite:cb32-williams-rhayader]] Ni chodwyd ef byth eto’n gaer, er y’i gelwid yn gastell o hyd yn 1316.[[cite:srs-cw-rhayader]]"),
    ("The land around it came back to the princes once more. In 1256 Llywelyn ap Gruffudd ‘wrested Gwerthrynion from Roger Mortimer, and held it in his own hand’.[[cite:cb32-brut-rhayader]] Lloyd noted that it was the last conquest of that year, and the one that Llywelyn kept for himself.[[cite:cb32-lloyd-rhayader]]",
     "Daeth y tir o’i gwmpas yn ôl i’r tywysogion unwaith eto. Yn 1256 ‘dygodd’ Llywelyn ap Gruffudd Wrtheyrnion oddi ar Roger Mortimer, ‘a’i dal yn ei law ei hun’.[[cite:cb32-brut-rhayader]] Nododd Lloyd mai hi oedd concwest olaf y flwyddyn honno, a’r un a gadwodd Llywelyn iddo’i hun.[[cite:cb32-lloyd-rhayader]]"),
    ("## Rhayader Castle Today",
     "## Castell Rhaeadr Heddiw"),
    ("Only the rock and its ditches remain. In 1998 the people of Rhayader cleared the site together and put up boards to tell its story.[[cite:srs-cw-rhayader]] Cadw protects it as a scheduled monument.[[cite:cb32-cadw-rhayader]]",
     "Dim ond y graig a’i ffosydd sydd ar ôl. Yn 1998 cliriodd pobl Rhaeadr y safle gyda’i gilydd a chodi byrddau i adrodd ei hanes.[[cite:srs-cw-rhayader]] Mae Cadw yn ei warchod yn heneb gofrestredig.[[cite:cb32-cadw-rhayader]]"),
    ("The rock above the Wye is the Lord Rhys’s castle in the heart of Wales. He built here twice, in the land of Gwrtheyrn, on the road that joined north and south, and nearly eighty years later Llywelyn ap Gruffudd won the same commote back for the princes of Wales.[[cite:cb32-brut-rhayader,srs-lloyd-gwerthrynion,cb32-williams-rhayader]]",
     "Y graig uwchben Gwy yw castell yr Arglwydd Rhys yng nghanol Cymru. Cododd yma ddwywaith, yng ngwlad Gwrtheyrn, ar y ffordd a gysylltai’r gogledd a’r de, a bron i bedwar ugain mlynedd yn ddiweddarach enillodd Llywelyn ap Gruffudd yr un cwmwd yn ôl i dywysogion Cymru.[[cite:cb32-brut-rhayader,srs-lloyd-gwerthrynion,cb32-williams-rhayader]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-rhayader.html | Rhayader, the town",
     "-> town-rhayader.html | Tref Rhaeadr Gwy"),
    ("-> place-southern-royal-seats.html | Royal Seats of Powys and the South",
     "-> place-southern-royal-seats.html | Llysoedd Brenhinol Powys a’r De"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> place-strataflorida.html | Strata Florida Abbey",
     "-> place-strataflorida.html | Abaty Ystrad Fflur"),
    ("-> place-cwmhir.html | Abbey Cwmhir",
     "-> place-cwmhir.html | Abaty Cwm-hir"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd"),
])


PLACES = [
    ("roch-castle", "Roch Castle", "Castell y Garn", "medieval", 51.84911, -5.0789, "1200s", "castle", "",
     "The tower of the de la Roche family on its crag above St Brides Bay, on the line between Welsh Pembrokeshire and Rhos.",
     "Tŵr teulu de la Roche ar ei glogwyn uwchben Bae Sain Ffraid, ar y llinell rhwng Sir Benfro Gymraeg a Rhos."),
    ("st-clears-castle", "St Clears Castle", "Castell Sanclêr", "medieval", 51.81069, -4.49489, "1100s", "castle", "",
     "The mound and bailey by the Taf, taken by the Lord Rhys in 1189 and by Llywelyn ab Iorwerth in 1215.",
     "Y mwnt a’r beili ger y Taf, a gipiwyd gan yr Arglwydd Rhys yn 1189 a chan Lywelyn ab Iorwerth yn 1215."),
    ("rhayader-castle", "Rhayader Castle", "Castell Rhaeadr Gwy", "medieval", 52.30072, -3.51451, "1177", "castle", "",
     "The Lord Rhys’s castle of 1177 on a rock above the Wye, guarding Gwerthrynion and the road between north and south.",
     "Castell yr Arglwydd Rhys o 1177 ar graig uwchben Gwy, yn gwarchod Gwrtheyrnion a’r ffordd rhwng y gogledd a’r de."),
]

PHOTOS = {
    "roch-castle": ("Roch Castle from the north - geograph.org.uk - 891290.jpg", "Roch Castle on its rock, seen from the north",
                    "Castell y Garn ar ei graig, o’r gogledd", "Deborah Tilley, CC BY-SA 2.0"),
    "st-clears-castle": ("St Clears Castle - geograph.org.uk - 7641647.jpg", "The castle mound at St Clears",
                         "Twmpath y castell yn Sanclêr", "Eirian Evans, CC BY-SA 2.0"),
    "rhayader-castle": ("Site of Rhayader Castle - geograph.org.uk - 3026491.jpg", "The site of the Lord Rhys’s castle above the Wye at Rhayader",
                        "Safle castell yr Arglwydd Rhys uwchben Gwy yn Rhaeadr", "Jim Barton, CC BY-SA 2.0"),
}
