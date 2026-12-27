"""Seven group C castles, one shorter (five-minute) page each (Ifan, 7 December 2026: yes to the ~100 group C castles).
File b28: Dixton Motte by the Wye near Monmouth (new place "dixton-motte"), Domen Castell, the castle mound by the station at
Welshpool (new place "domen-castell-welshpool"; Q13131955, NOT the other Domen Castell near Llanfechain, Q20591617), Domen
Fawr, Owain Cyfeiliog's castle of Tafolwern at Llanbrynmair (new place "domen-fawr-tafolwern"), East Orchard Castle, the
manor of the Berkerolles and the Stradlings above the Thaw at St Athan (new place "east-orchard-castle"), Erddig Castle,
the motte and bailey above the Clywedog in Erddig Park (new place "erddig-castle"; the place "erddig" is the house, which
keeps its own page), Gaer Penrhôs, the hillfort and ringwork of Cadwaladr ap Gruffudd above Llanrhystud (new place
"gaer-penrhos") and Green Castle, Castell Moel, by the Tywi at Llangain (new place "green-castle-llangain"). Same format as
src/place_long_castle_b01.py. None of the seven had a place, a LONG, a GROW or a five-minute ADD before, so nothing was taken
out of other files.

Shared names: Cadwaladr ap Gruffudd (brother of Owain Gwynedd) is NOT Cadwaladr of person-cadwaladr.html, so he is not
linked. The Athrwys of the Dixton grant is King Ithael's son, not linked to person-arthur.html. Hywel ab Owain is the
poet-prince of person-hywel-ab-owain.html (Hywel ab Owain Gwynedd). Links are only in the "More to Read" lines.

New sources, prefix cb28-, each opened and read on 9 December 2026: Cadw's scheduled-monument reports (records 2374 MM125,
3903 MM308, 305 MM195, 2616 MG019, 2626 MG065, 988 GM082, 2922 DE017, 3792 DE152, 1865 CD094) and full listed-building
reports 83125 and 83118 (East Orchard); the Gatehouse gazetteer records 562, 654, 655, 391, 275, 128, 203 and 204 (which
quote Coflein, the Welsh archaeological trusts, Cadw and the Royal Commission's Carmarthenshire inventory of 1917); the
Royal Commission's Inventory of Montgomeryshire (1911); J. E. Lloyd, A History of Wales (1911), vols. I and II; Brut y
Tywysogion, ed. John Williams ab Ithel (1860; its year numbers often run one or two years behind the true year, so the page
gives Lloyd's and Cadw's years); the Liber Landavensis, ed. W. J. Rees (1840) and the index of J. Gwenogvryn Evans and John
Rhys, The Text of the Book of Llan Dav (1893); William Coxe, An Historical Tour in Monmouthshire (1801); Thomas Pennant,
Tours in Wales, vol. I (1883 edition); The Itinerary in Wales of John Leland, ed. Lucy Toulmin Smith (1906); Stradling
Correspondence, ed. J. M. Traherne (1840); Samuel Lewis, A Topographical Dictionary of Wales (1849) on British History
Online. Older keys (d1r-, pm-, dwb-, cb08-, cb23-, g55-) are reused for what their notes say.

Left out for want of a source that could be opened: the Royal Commission's Denbighshire (1914) and Carmarthenshire (1917)
inventories directly (the Carmarthenshire text is read through Gatehouse's quotation), G. T. Clark's paper on East Orchard
(1869), Francis Jones's 'Annals of an old manor house: Green Castle' (1991), Neil Phillips's thesis on the earthwork castles
of Gwent, and the 1274 fall of 'Pool Castle', which may be Powis Castle rather than Domen Castell, so it is not told here.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_GH = "https://www.gatehouse-gazetteer.info/Welshsites/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_GHB = ("Philip Davis, The Gatehouse gazetteer of medieval fortifications, quoting Coflein, Cadw and the Welsh archaeological trusts",
        "Philip Davis, gasetïr cestyll Gatehouse, yn dyfynnu Coflein, Cadw ac ymddiriedolaethau archaeolegol Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_BRUT = ("ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_RCMO = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1911); Internet Archive",
         "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1911); Internet Archive")

_L1 = _AO + "historyofwalesfr01lloyuoft"
_L2 = _AO + "historyofwalesfr02lloyuoft"
_BT = _AO + "brutytywysogiono00cara"
_RCMOU = _AO + "inventoryofancie00roya"

# ---------- Dixton ----------
_s("cb28-cadw-dixton", "Cadw, Dixton Mound", "Cadw, Tomen Llandidiwg", "Dixton Mound (scheduled monument MM125, record 2374)", *_CADW,
   "In the community of Monmouth: the remains of a very low ditched motte or moated platform of the medieval period "
   "(c. 1066–1540); a low oblong mound 2 m high, 40 m east–west by 18 m north–south, with steep sides and a convex summit, "
   "in a ditch 1.5 m deep, about 3 m wide on the north, south and east sides and up to 12 m wide on the west, with a slight "
   "outer bank on the south; Roman pottery of the 2nd century AD and sherds of medieval pottery of the 11th and 12th "
   "centuries AD have been found in erosion scars on the site; of national importance, well preserved and an important "
   "relic of the medieval landscape.",
   "Yng nghymuned Trefynwy: olion mwnt isel iawn â ffos neu lwyfan â ffos o’r cyfnod canoloesol (tua 1066–1540); twmpath "
   "hirgul isel 2 m o uchder, 40 m o’r dwyrain i’r gorllewin a 18 m o’r gogledd i’r de, gydag ochrau serth a chopa crwm, "
   "mewn ffos 1.5 m o ddyfnder, tua 3 m o led ar yr ochrau gogleddol, deheuol a dwyreiniol a hyd at 12 m o led ar y "
   "gorllewin, gyda chlawdd allanol bach ar y de; cafwyd crochenwaith Rhufeinig o’r 2il ganrif OC a darnau o grochenwaith "
   "canoloesol o’r 11eg a’r 12fed ganrif mewn creithiau erydu ar y safle; o bwys cenedlaethol, wedi’i gadw’n dda ac yn "
   "grair pwysig o’r dirwedd ganoloesol.",
   _SAM + "2374")
_s("cb28-gh-dixton", "Gatehouse, Dixton", "Gatehouse, Llandidiwg", "Dixton Motte (The Gatehouse Record, no. 562)", *_GHB,
   "Coflein: a sub-rectangular or oval mound about 30 m by 40 m and 2 m high, ditched and counterscarped; an excavation in "
   "1849 produced 11th–12th-century material; pottery from cattle-tread erosion on the counterscarp is thought to show "
   "occupation in the late 11th to early 12th century (Wilson and Clarke 1997), and the Roman sherds from the same place "
   "were mostly of the mid to late 2nd century; Neil Phillips resurveyed it and found ‘a low rectangular mound surrounded "
   "by a … small stream-fed moat’ with no sign of a bailey. Gatehouse’s comment: the 11th–12th-century pottery may suggest "
   "a motte, perhaps later adapted into a moated site. Coflein number 306512; Cadw MM125.",
   "Coflein: twmpath lled-betryal neu hirgrwn tua 30 m wrth 40 m a 2 m o uchder, gyda ffos a chlawdd allanol; cafwyd "
   "deunydd o’r 11eg–12fed ganrif mewn cloddiad yn 1849; credir bod crochenwaith o erydiad gan draed gwartheg ar y clawdd "
   "allanol yn dangos byw yno ddiwedd yr 11eg ganrif a dechrau’r 12fed (Wilson a Clarke 1997), ac roedd y darnau "
   "Rhufeinig o’r un man o ganol i ddiwedd yr 2il ganrif gan mwyaf; ail-fesurodd Neil Phillips y safle a chael ‘twmpath "
   "petryal isel â ffos fach yn cael ei bwydo gan nant o’i amgylch’ heb ôl beili. Sylw Gatehouse: gall crochenwaith yr "
   "11eg–12fed ganrif awgrymu mwnt, a addaswyd efallai yn safle â ffos yn ddiweddarach. Rhif Coflein 306512; Cadw MM125.",
   _GH + "562.html")
_s("cb28-cadw-dixtoncross", "Cadw, Dixton cross", "Cadw, croes Llandidiwg", "St Peter’s Churchyard Cross, Dixton (scheduled monument MM308, record 3903)", *_CADW,
   "A free-standing medieval cross in the churchyard of St Peter’s church, Dixton, about 4 m west of the west tower: a "
   "single step 1.35 m square, an octagonal socket-stone about 0.75 m wide with large pyramid stops at the corners, and the "
   "original octagonal shaft surviving to 0.95 m; recorded in its present position in 1893; scheduled on 31 October 2002.",
   "Croes ganoloesol ar ei phen ei hun ym mynwent eglwys Sant Pedr, Llandidiwg, tua 4 m i’r gorllewin o’r tŵr gorllewinol: "
   "un gris 1.35 m wrth 1.35 m, carreg soced wythochrog tua 0.75 m o led gyda phennau pyramid mawr ar y corneli, a’r siafft "
   "wythochrog wreiddiol yn goroesi i 0.95 m; fe’i cofnodwyd yn ei lle presennol yn 1893; fe’i cofrestrwyd ar 31 Hydref 2002.",
   _SAM + "3903")
_s("cb28-cadw-hadnock", "Cadw, Little Hadnock", "Cadw, Little Hadnock", "Little Hadnock Roman Villa, Dixton Newtown (scheduled monument MM195, record 305)", *_CADW,
   "In the community of Monmouth: the remains of a building of the Romano-British period (c. AD 70–410), found when "
   "ploughing brought up a massive Roman sill stone; trial trenches showed a doorway flanked by a wall carrying bases for a "
   "colonnade; Roman pottery confirms the date; likely a rural villa of high status; nothing shows above the ploughed field; "
   "scheduled on 10 July 1976.",
   "Yng nghymuned Trefynwy: olion adeilad o’r cyfnod Brythonig-Rufeinig (tua 70–410 OC), a gafwyd pan gododd yr aradr garreg "
   "sil Rufeinig enfawr; dangosodd ffosydd prawf ddrws a mur bob ochr iddo yn dal seiliau colofnres; mae crochenwaith "
   "Rhufeinig yn cadarnhau’r dyddiad; fila wledig o statws uchel yn ôl pob tebyg; nid oes dim i’w weld uwchben y cae "
   "aredig; cofrestrwyd ar 10 Gorffennaf 1976.",
   _SAM + "305")
_s("cb28-llandav-tituuc", "Liber Landavensis (1840)", "Liber Landavensis (1840)",
   "The Liber Landavensis, Llyfr Teilo, pp. 432–433: ‘The Church of Tituuc, on the banks of the Wye’",
   "Ed. and trans. W. J. Rees (Llandovery: Welsh MSS Society, 1840); Internet Archive",
   "Gol. a chyf. W. J. Rees (Llanymddyfri: Cymdeithas Llawysgrifau Cymreig, 1840); Internet Archive",
   "‘Be it known that Ithael gave the mansion Henllan, on the banks of the Wye, with four modii of land around it, to God, "
   "and to St. Dubricius, St. Teilo, and St. Oudoceus, and in the hand of Bishop Berthgwyn’, with commonage in field and "
   "waters, wood and pastures, and its weirs for fisheries; ‘King Ithael and his son Meurig gave that alms … for the soul "
   "of his son Athrwys’; the bounds run between the two brooks Irgudin as far as the Wye; witnesses Bishop Berthgwyn and "
   "his clergy, and of the laity King Ithael.",
   "‘Bydded hysbys i Ithael roi’r plas Henllan, ar lan Gwy, gyda phedwar modius o dir o’i gwmpas, i Dduw, ac i Sant Dyfrig, "
   "Sant Teilo a Sant Euddogwy, ac i law’r Esgob Berthgwyn’, gyda hawl comin mewn maes a dyfroedd, coed a phorfeydd, a’i "
   "goredau pysgota; ‘rhoddodd y Brenin Ithael a’i fab Meurig y rhodd honno … er enaid ei fab Athrwys’; mae’r ffiniau "
   "rhwng y ddwy nant Irgudin hyd afon Gwy; tystion yr Esgob Berthgwyn a’i glerigwyr, ac o’r lleygwyr y Brenin Ithael.",
   _AO + "liberlandavensi00reesgoog")
_s("cb28-evans-titiuc", "Evans and Rhys, Book of Llan Dâv", "Evans a Rhys, Llyfr Llandaf",
   "The Text of the Book of Llan Dâv, index of places, p. 404: ‘Hennlann Titiuc’",
   "J. Gwenogvryn Evans and John Rhys (Oxford, 1893); Internet Archive",
   "J. Gwenogvryn Evans a John Rhys (Rhydychen, 1893); Internet Archive",
   "The index of the Book of Llandaff names ‘Hennlann Titiuc’, with ‘Lann Tidiuc’, at pages 80, 183, 231, 275–6 and 359 of "
   "the text, and identifies it as Dixton, Monmouthshire.",
   "Mae mynegai Llyfr Llandaf yn enwi ‘Hennlann Titiuc’, gyda ‘Lann Tidiuc’, ar dudalennau 80, 183, 231, 275–6 a 359 o’r "
   "testun, ac yn ei uniaethu â Llandidiwg (Dixton), sir Fynwy.",
   _AO + "textofbookofllan00evan")
_s("cb28-coxe-dixton", "Coxe, Monmouthshire", "Coxe, Sir Fynwy", "An Historical Tour in Monmouthshire, Introduction p. 2 and p. 348",
   "William Coxe (London: T. Cadell, 1801); Internet Archive", "William Coxe (Llundain: T. Cadell, 1801); Internet Archive",
   "P. 2: Monmouthshire is in the diocese of Llandaff, except Dixton, Welsh Bicknor and St Mary’s church in Monmouth, which "
   "belong to the diocese of Hereford. P. 348: going by boat down the Wye towards Monmouth, past a chain of wooded heights "
   "from Hadnock to the Kymin and a run of rich meadows, ‘with the small but sequestered church of Dixon, standing near the "
   "margin of the river’.",
   "T. 2: mae sir Fynwy yn esgobaeth Llandaf, ac eithrio Llandidiwg, Welsh Bicknor ac eglwys y Santes Fair yn Nhrefynwy, "
   "sy’n perthyn i esgobaeth Henffordd. T. 348: wrth fynd mewn cwch i lawr afon Gwy tua Threfynwy, heibio i gadwyn o fryniau "
   "coediog o Hadnock i’r Kymin a rhes o ddolydd breision, ‘gydag eglwys fach ond ddiarffordd Dixon, yn sefyll ger ymyl yr "
   "afon’.",
   _AO + "historicaltourin00coxe")
_s("cb28-lloyd2-monmouth", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 375 and 396", *_LLOYD,
   "P. 375: William fitz Osbern, Earl of Hereford, guarded his earldom by building strong castles along the border, at "
   "Wigmore, Clifford, Ewias Harold, Monmouth and Chepstow, each the centre of a Norman settlement, and from his bases at "
   "Monmouth and Chepstow he pushed on to the Usk. P. 396: in the angle where the Monnow meets the Wye a Norman settlement had "
   "taken root, with Earl William’s castle of Monmouth as its centre; after 1075 the king put it in the charge of the Breton "
   "Wihenoc, who became a monk and passed it to his brother’s son, William fitz Baderon, ancestor of the later lords of "
   "Monmouth; the Book of Llandaff (pp. 276–8) tells this early history of Monmouth.",
   "T. 375: gwarchododd William fitz Osbern, Iarll Henffordd, ei iarllaeth drwy godi cestyll cryfion ar hyd y ffin, yn "
   "Wigmore, Clifford, Ewias Harold, Trefynwy a Chas-gwent, pob un yn ganolfan i anheddiad Normanaidd, ac o’i ganolfannau "
   "yn Nhrefynwy a Chas-gwent gwthiodd ymlaen at afon Wysg. T. 396: yn yr ongl lle mae Mynwy yn cwrdd â Gwy roedd anheddiad "
   "Normanaidd wedi gwreiddio, gyda chastell yr Iarll William yn Nhrefynwy yn ganolfan iddo; wedi 1075 rhoddodd y brenin ef "
   "yng ngofal y Llydawr Wihenoc, a aeth yn fynach a’i drosglwyddo i fab ei frawd, William fitz Baderon, cyndad arglwyddi "
   "diweddarach Trefynwy; mae Llyfr Llandaf (tt. 276–8) yn adrodd hanes cynnar Trefynwy.",
   _L2)

# ---------- Domen Castell, Welshpool ----------
_s("cb28-cadw-domencastell", "Cadw, Domen Castell", "Cadw, Domen Castell", "Domen Castell Mound and Bailey Castle (scheduled monument MG019, record 2616)", *_CADW,
   "In the community of Welshpool: the earthworks of a medieval motte and bailey on low, naturally boggy ground to the east "
   "of the later planned borough of Welshpool, adapted in the early 19th century to form the Victoria Crown Bowling Green; a "
   "steep-sided motte about 6 m high, which once carried a timber tower or palisade, with the raised oval bailey beside it "
   "to the north; a substantial ditch survives on three sides of the bailey but has been filled towards the old railway "
   "sidings; a raised, flat-topped walk round the green may hold the old bailey rampart; the brick clubhouse and gate "
   "passage are of the mid to later 19th century, resting on an older stone basement; the site is walled, with original "
   "wrought-iron gates to the north-west; ‘as a strong contender for the castle of Cadwgan ap Bleddyn of Powys recorded by "
   "the Brut y Tywysogion in 1111, it is of great archaeological and historical importance as potentially the first "
   "documented native Welsh castle’; the crown bowling green is one of the earliest and most complete of its kind in Wales.",
   "Yng nghymuned y Trallwng: gwrthgloddiau mwnt a beili canoloesol ar dir isel, corsiog wrth natur i’r dwyrain o "
   "fwrdeistref gynlluniedig ddiweddarach y Trallwng, a addaswyd ddechrau’r 19eg ganrif yn Lawnt Fowlio Goron Victoria; "
   "mwnt serth tua 6 m o uchder, a fu’n dal tŵr pren neu balis, gyda’r beili hirgrwn uchel wrth ei ymyl i’r gogledd; mae "
   "ffos sylweddol yn goroesi ar dair ochr i’r beili ond wedi’i llenwi tua hen seidins y rheilffordd; efallai fod llwybr "
   "uchel, gwastad o gwmpas y lawnt yn dal hen ragfur y beili; mae’r clwb brics a’r porth o ganol i ddiwedd y 19eg ganrif, "
   "ar islawr carreg hŷn; mae mur o gwmpas y safle, gyda’r gatiau haearn gyr gwreiddiol i’r gogledd-orllewin; ‘fel ymgeisydd "
   "cryf am gastell Cadwgan ap Bleddyn o Bowys a gofnodir gan Frut y Tywysogion yn 1111, mae o bwys archaeolegol a hanesyddol "
   "mawr fel y castell Cymreig brodorol cyntaf a gofnodwyd, o bosibl’; mae’r lawnt fowlio goron yn un o’r rhai cynharaf a "
   "mwyaf cyflawn o’i bath yng Nghymru.",
   _SAM + "2616")
_s("cb28-gh-domencastell", "Gatehouse, Domen Castell", "Gatehouse, Domen Castell", "Domen Castell, Welshpool (The Gatehouse Record, no. 654)", *_GHB,
   "Coflein: an oval enclosure about 60 m east–west by 44 m, with a bank up to 2 m high, and on the south a rather irregular "
   "motte about 25–30 m across and 6.1 m high; much altered by its place in the civic landscape of Welshpool, losing its "
   "ditches; the interior levelled as a bowling green, with trees on the bank; possibly a predecessor of Powis Castle. "
   "Clwyd-Powys Archaeological Trust: the tail of the motte was cut back on the south and east for a railway siding; when the "
   "retaining wall on the eastern side was replaced for the Welshpool relief road, the ground behind it proved to be 19th-"
   "century infill over the clay bank of the medieval bailey, whose profile was steeper than today’s. Coflein 306957; Cadw "
   "MG019. Daniel Mersey (Castles of Wales), quoted: probably the seat of Powys before Powis Castle was built; Domen Castell may be the site built in 1111 by Cadwgan ap Bleddyn, and if so it is probably the castle taken by the Anglo-Normans about 1190 and won back soon after by Gwenwynwyn.",
   "Coflein: lloc hirgrwn tua 60 m o’r dwyrain i’r gorllewin wrth 44 m, gyda chlawdd hyd at 2 m o uchder, ac ar y de fwnt "
   "go afreolaidd tua 25–30 m ar draws a 6.1 m o uchder; wedi’i newid yn fawr gan ei le yn nhirwedd ddinesig y Trallwng, gan "
   "golli ei ffosydd; tu mewn wedi’i lefelu’n lawnt fowlio, gyda choed ar y clawdd; rhagflaenydd Castell Powys o bosibl. "
   "Ymddiriedolaeth Archaeolegol Clwyd-Powys: torrwyd cynffon y mwnt yn ôl ar y de a’r dwyrain ar gyfer seidin rheilffordd; "
   "pan amnewidiwyd y mur cynnal ar yr ochr ddwyreiniol ar gyfer ffordd liniaru’r Trallwng, gwelwyd mai mewnlenwad o’r 19eg "
   "ganrif oedd y tir y tu ôl iddo, dros glawdd clai’r beili canoloesol, a’i broffil yn fwy serth nag yn awr. Coflein "
   "306957; Cadw MG019. Daniel Mersey (Castles of Wales), a ddyfynnir: sedd Powys cyn codi Castell Powys yn ôl pob tebyg; efallai mai Domen Castell yw’r safle a gododd Cadwgan ap Bleddyn yn 1111, ac os felly dyma’r castell a gipiwyd gan yr Eingl-Normaniaid tua 1190 ac a adenillwyd yn fuan wedyn gan Wenwynwyn, yn ôl pob tebyg.",
   _GH + "654.html")
_s("cb28-gh-stationmound", "Gatehouse, Welshpool Station Mound", "Gatehouse, Twmpath Gorsaf y Trallwng", "Welshpool Station Mound (The Gatehouse Record, no. 1076)", *_GHB,
   "Clwyd-Powys Archaeological Trust record of 2001, quoted: ‘Site of mound, removed before 1910, Area now under building "
   "development. No further details.’ Gatehouse lists it as a possible siege work but doubts that it was one.",
   "Cofnod Ymddiriedolaeth Archaeolegol Clwyd-Powys 2001, a ddyfynnir: ‘Safle twmpath, a symudwyd cyn 1910, yr ardal dan "
   "ddatblygiad adeiladu bellach. Dim manylion pellach.’ Mae Gatehouse yn ei restru fel gwaith gwarchae posibl ond yn amau mai dyna ydoedd.",
   _GH + "1076.html")
_s("cb28-rcmont-welshpool", "RCAHMW, Montgomery (1911)", "CBHC, Trefaldwyn (1911)",
   "An Inventory of the Ancient and Historical Monuments of the County of Montgomery, p. 182, no. 931: ‘The Domen, or Domen Gastell’", *_RCMO,
   "Owner the Earl of Powis, lessees the Welshpool Bowling Club; ‘the remains of what must have been a good example of the "
   "mound-and-bailey castle, a few yards from the railway station’; part of the mound remains, and the enclosure, ‘now used "
   "for bowling and other games, doubtless follows the line of the original bailey’; the outer ditch has almost gone and the "
   "ditch round the mound has been filled in; visited 29 July 1909; in an inquisition of 1299 service is said to be due ‘ad "
   "motam de Pola’; on a map of 1629 the site is called ‘Domine [Domen] Castell’. No. 930 on the same page: the Lady’s Mount "
   "in Powis Castle Park, ‘a quite unmistakable mound-and-bailey’ about 300 yards west of the stone castle; ‘there can, however, be little doubt that the site … is that of the residence of the Welsh princes of Powys in the 12th century’; visited 18 June 1910.",
   "Perchennog Iarll Powys, prydleswyr Clwb Bowlio’r Trallwng; ‘olion yr hyn a fu’n enghraifft dda o gastell mwnt a beili, "
   "ychydig lathenni o orsaf y rheilffordd’; mae rhan o’r mwnt ar ôl, ac mae’r lloc, ‘a ddefnyddir bellach i fowlio a "
   "gemau eraill, yn ddiau’n dilyn llinell y beili gwreiddiol’; mae’r ffos allanol bron wedi diflannu a’r ffos o gwmpas y "
   "mwnt wedi’i llenwi; ymwelwyd 29 Gorffennaf 1909; mewn ymchwiliad yn 1299 dywedir bod gwasanaeth yn ddyledus ‘ad motam "
   "de Pola’; ar fap o 1629 gelwir y safle’n ‘Domine [Domen] Castell’. Rhif 930 ar yr un dudalen: Twmpath yr Arglwyddes ym "
   "Mharc Castell Powys, ‘mwnt a beili digamsyniol’ tua 300 llath i’r gorllewin o’r castell carreg; ‘ni all fod fawr o amheuaeth, fodd bynnag, mai’r safle … yw cartref tywysogion Cymreig Powys yn y 12fed ganrif’; ymwelwyd 18 Mehefin 1910.",
   _RCMOU)
_s("cb28-brut-cadwgan", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or The Chronicle of the Princes, p. 109", *_BRUT,
   "When King Henry heard that Iorwerth had been slain, he gave Powys to Cadwgan son of Bleddyn; ‘And Cadwgan, without "
   "intending to injure any one, as was his disposition, came to Trallwng Llywelyn, with the design of staying there, and "
   "dwelling where it was convenient’; Madog sent spies, came upon him with his men, and Cadwgan, ‘not imagining any "
   "mischief’, was found alone and put to death. (The edition files this under the year it numbers 1108; the true year is "
   "1111.)",
   "Pan glywodd y Brenin Harri fod Iorwerth wedi’i ladd, rhoddodd Bowys i Gadwgan fab Bleddyn; ‘A Chadwgan, heb fwriadu "
   "niwed i neb, fel yr oedd ei natur, a ddaeth i Drallwng Llywelyn, gyda’r bwriad o aros yno, a thrigo lle byddai’n "
   "gyfleus’; anfonodd Madog ysbïwyr, daeth ar ei warthaf gyda’i wŷr, a chafwyd Cadwgan, ‘heb dybio dim drwg’, ar ei ben ei "
   "hun a’i ladd. (Mae’r argraffiad yn ei osod dan y flwyddyn a rifa’n 1108; 1111 yw’r gwir flwyddyn.)",
   _BT)
_s("cb28-lloyd1-trallwng", "Lloyd, History of Wales, i", "Lloyd, Hanes Cymru, i",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 248–249", *_LLOYD,
   "Small commotes lined the Severn from Melverley to Berriew: Deuddwr, Ystrad Marchell and Llannerch Hudol, a small tract "
   "south and west of Welshpool; their people, keepers of the fords of the Severn, faced the Mercian villages on the Long "
   "Mountain; Pool, called Welsh Pool to tell it from Poole in Dorset, may have begun as an English settlement guarding a "
   "ford, though on the hillside close by was a Welsh church foundation ‘known to the natives as Trallwng Llywelyn, or "
   "Llywelyn’s Bog’ (Trallwng is now said Trallwm); a little further south was the strong post of Castell Coch, later "
   "Powis Castle, the chief fortress of southern Powys; the old royal seat of the region was Mathrafal, above Meifod.",
   "Roedd cymydau bach ar hyd Hafren o Felverley i Aberriw: Deuddwr, Ystrad Marchell a Llannerch Hudol, darn bach i’r de "
   "a’r gorllewin o’r Trallwng; wynebai eu pobl, ceidwaid rhydau Hafren, bentrefi Mersia ar y Cefn Digoll; efallai i Pool, "
   "a elwid Welsh Pool i’w wahaniaethu oddi wrth Poole yn Dorset, ddechrau fel anheddiad Seisnig yn gwarchod rhyd, er bod "
   "sefydliad eglwysig Cymreig ar y llethr gerllaw ‘a adwaenid gan y brodorion fel Trallwng Llywelyn, neu Gors Llywelyn’ "
   "(dywedir Trallwm yn awr); ychydig ymhellach i’r de roedd amddiffynfa gref Castell Coch, Castell Powys wedyn, prif gaer "
   "de Powys; hen sedd frenhinol y rhanbarth oedd Mathrafal, uwchben Meifod.",
   _L1)
_s("cb28-lloyd2-cadwgan", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 420–421", *_LLOYD,
   "After the killing of Iorwerth the government reinstated Cadwgan in the valley of the Severn and let him recall his son "
   "Owain; but he had scarcely tasted recovered power before he was struck down by Madog ‘at Trallwng Llywelyn, the modern "
   "Welshpool’; Owain succeeded to the rest of his lands, returning from Ireland, and held them until his death in 1116.",
   "Wedi lladd Iorwerth adferodd y llywodraeth Gadwgan yn nyffryn Hafren a chaniatáu iddo alw’i fab Owain yn ôl; ond prin "
   "y profodd rym adferedig cyn i Fadog ei daro i lawr ‘yn Nhrallwng Llywelyn, y Trallwng heddiw’; olynodd Owain i weddill "
   "ei diroedd, gan ddychwelyd o Iwerddon, a’u dal hyd ei farw yn 1116.",
   _L2)
_s("cb28-lloyd2-1196", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 583 and note 43", *_LLOYD,
   "Owain Cyfeiliog seems to have laid down rule about 1195 and retired to Ystrad Marchell, the Cistercian abbey of his own "
   "foundation, where he died and was buried in 1197; Gwenwynwyn, who followed him, struck at the English border so hard "
   "that in September 1196 the justiciar, Archbishop Hubert, came in person; a large army besieged ‘Gwenwynwyn’s castle of "
   "Trallwng, known to the English as Pool’, failed to scale the walls and got in by undermining them, and let the garrison "
   "go with the honours of war; before the end of the year Gwenwynwyn had his castle back and in his turn let the enemy "
   "leave unharmed in battle array. Note 43: the old belief, since Camden, that the early castle of Trallwng stood where "
   "Powis Castle stands ‘appears to be without foundation’; Y Castell Coch lies not in the old townships of Pool but in "
   "Trallwm Gollen.",
   "Ymddengys i Owain Cyfeiliog roi’r gorau i lywodraethu tua 1195 ac ymneilltuo i Ystrad Marchell, yr abaty Sistersaidd a "
   "sefydlodd ei hun, lle bu farw a’i gladdu yn 1197; trawodd Gwenwynwyn, a’i dilynodd, mor galed ar y ffin Seisnig nes i’r "
   "ustus, yr Archesgob Hubert, ddod ei hun ym Medi 1196; gwarchaeodd byddin fawr ar ‘gastell Gwenwynwyn yn y Trallwng, a "
   "elwid Pool gan y Saeson’, methu dringo’r muriau a mynd i mewn drwy eu tanseilio, a gadael i’r gwarchodlu ymadael ag "
   "anrhydeddau rhyfel; cyn diwedd y flwyddyn roedd Gwenwynwyn wedi adennill ei gastell a gadael i’r gelyn yn ei dro ymadael "
   "yn ddianaf yn rhengoedd brwydr. Nodyn 43: mae’r hen gred, ers Camden, mai ar safle Castell Powys y safai castell cynnar "
   "y Trallwng ‘fel pe bai heb sail’; nid yn hen drefgorddau Pool y mae’r Castell Coch ond yn Nhrallwm Gollen.",
   _L2)

# ---------- Domen Fawr, Tafolwern ----------
_s("cb28-cadw-domenfawr", "Cadw, Domen Fawr", "Cadw, Domen Fawr", "Domen Fawr Castle Mound, Tafolwern (scheduled monument MG065, record 2626)", *_CADW,
   "In the community of Llanbrynmair: the remains of a motte and bailey castle; ‘Domen Fawr Tafolwern was the castle of the "
   "Welsh prince and poet Owain Cyfeiliog (d. AD1197)’; the motte stands at the meeting of two rivers, with roads running "
   "round its base on the north-west and south-east; about 6 m high, 40 m across at the base and 19 m across the summit; "
   "Mill Cottage has been built within the bailey and the line of the ditch is now hidden; of national importance and well "
   "preserved.",
   "Yng nghymuned Llanbrynmair: olion castell mwnt a beili; ‘Domen Fawr Tafolwern oedd castell y tywysog a’r bardd Cymreig "
   "Owain Cyfeiliog (bu f. 1197 OC)’; saif y mwnt lle mae dwy afon yn cwrdd, gyda ffyrdd yn rhedeg o gwmpas ei droed ar y "
   "gogledd-orllewin a’r de-ddwyrain; tua 6 m o uchder, 40 m ar draws yn ei waelod a 19 m ar draws y copa; codwyd Mill "
   "Cottage o fewn y beili ac mae llinell y ffos ynghudd bellach; o bwys cenedlaethol ac wedi’i gadw’n dda.",
   _SAM + "2626")
_s("cb28-gh-domenfawr", "Gatehouse, Domen Fawr", "Gatehouse, Domen Fawr", "Domen Fawr, Tafolwern (The Gatehouse Record, no. 655)", *_GHB,
   "Clwyd-Powys Archaeological Trust: a motte 6 m high at the meeting of the rivers Iaen and Twymyn, with the bailey on the "
   "spit of land between them, about 65 m by 50 m; now damaged by a modern road; first named in 1149, when it was granted to "
   "Owain Cyfeiliog, and last in 1244. Salter: a low-lying motte between the Twymyn and the Rhiw Saeson, which may have been "
   "dammed to make moats, probably built by Owain Cyfeiliog, who was granted the commote of Cyfeiliog in 1149 by his uncle "
   "Madog ap Maredudd; when Madog died in 1160 his kin quarrelled and in the confusion Cyfeiliog was taken over by Owain Gwynedd; it was the chief seat of the commote; taken in 1162 by Hywel ab Ieuaf, lord of Arwystli; held by "
   "Owain’s son Gwenwynwyn in the later 12th century; last mentioned in 1244, when Owain’s grandson Gruffudd was shut in "
   "there by a Welsh army for his support of Henry III, and John le Strange wrote to the king urging help. Coflein 303321; "
   "Cadw MG065; Brut y Tywysogion 1162 and 1167.",
   "Ymddiriedolaeth Archaeolegol Clwyd-Powys: mwnt 6 m o uchder lle mae afonydd Iaen a Thwymyn yn cwrdd, gyda’r beili ar y "
   "llain o dir rhyngddynt, tua 65 m wrth 50 m; wedi’i ddifrodi gan ffordd fodern bellach; fe’i henwir gyntaf yn 1149, pan "
   "roddwyd ef i Owain Cyfeiliog, ac olaf yn 1244. Salter: mwnt isel rhwng Twymyn a Rhiw Saeson, a argaewyd efallai i wneud "
   "ffosydd, a godwyd yn ôl pob tebyg gan Owain Cyfeiliog, a gafodd gwmwd Cyfeiliog yn 1149 gan ei ewythr Madog ap "
   "Maredudd; pan fu farw Madog yn 1160 cwerylodd ei deulu ac yn y dryswch aeth Cyfeiliog i ddwylo Owain Gwynedd; hwn oedd prif sedd y cwmwd; fe’i cipiwyd yn 1162 gan Hywel ab Ieuaf, arglwydd Arwystli; fe’i daliwyd gan "
   "Wenwynwyn fab Owain ddiwedd y 12fed ganrif; fe’i crybwyllir olaf yn 1244, pan gaewyd Gruffudd, ŵyr Owain, i mewn yno gan "
   "fyddin Gymreig am iddo gefnogi Harri III, ac ysgrifennodd John le Strange at y brenin yn annog cymorth. Coflein 303321; "
   "Cadw MG065; Brut y Tywysogion 1162 a 1167.",
   _GH + "655.html")
_s("cb28-rcmont-tafolwern", "RCAHMW, Montgomery (1911)", "CBHC, Trefaldwyn (1911)",
   "An Inventory of the Ancient and Historical Monuments of the County of Montgomery, p. 65, no. 311: ‘Tafolwern’", *_RCMO,
   "Marked on the 6-inch Ordnance map as ‘Domen Fawr, tumulus’; owner Sir Watkin Williams Wynn, Bart., of Ruabon, occupier "
   "Mr Rufus Owen, The Mill; the mound-and-bailey castle of Owain Cyfeiliog (died 1197); the mound fills the promontory "
   "where the streams Iaen and Twymyn meet, about 50 feet high from the water on either side, with a flat, almost circular "
   "summit of 49 feet average diameter; the enclosure took the little spit of land between the streams, north of the mound; "
   "a cottage built in it and the corn mill beside it have hidden the line of the ditch; "
   "though ‘the mound is insignificant and the artificial defences are weak’, the position is naturally strong, standing about a mile out from the hills behind; visited 20 September 1909. No. 312 on the same page, the parish church: the townships of Llanbrynmair are Dolgadfan, Pennant, Rhiwsaeson, Tafolwern and Tirymynech.",
   "Wedi’i nodi ar fap 6 modfedd yr Arolwg Ordnans fel ‘Domen Fawr, tumulus’; perchennog Syr Watkin Williams Wynn, "
   "Barwnig, o Riwabon, deiliad Mr Rufus Owen, The Mill; castell mwnt a beili Owain Cyfeiliog (bu f. 1197); mae’r mwnt yn "
   "llenwi’r penrhyn lle mae nentydd Iaen a Thwymyn yn cwrdd, tua 50 troedfedd o uchder o’r dŵr ar y naill ochr, gyda chopa "
   "gwastad, bron yn grwn, 49 troedfedd ar draws ar gyfartaledd; roedd y lloc ar y llain fach o dir rhwng y nentydd, i’r "
   "gogledd o’r mwnt; mae bwthyn a godwyd ynddo a’r felin ŷd wrth ei ymyl wedi cuddio llinell y ffos; mae’r safle’n gryf "
   "wrth natur, er bod ‘y mwnt yn ddi-nod a’r amddiffynfeydd gwneud yn wan’, yn sefyll tua milltir allan o’r bryniau y tu ôl; ymwelwyd 20 Medi 1909. Rhif 312 ar yr un dudalen, eglwys y plwyf: trefgorddau Llanbrynmair yw Dolgadfan, Pennant, Rhiwsaeson, Tafolwern a Thirymynech.",
   _RCMOU)
_s("cb28-lloyd1-cyfeiliog", "Lloyd, History of Wales, i", "Lloyd, Hanes Cymru, i",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, p. 250", *_LLOYD,
   "Beyond Arwystli was Cyfeiliog, the westernmost of the commotes of Powys proper, which just touched the sea at the head of "
   "the tidal estuary of the Dyfi; its place on the borders of Gwynedd, Powys and Deheubarth made it the scene of many a "
   "conflict, ‘and often did war rage around the stronghold of the chief at Tafolwern’; its sister commote Mawddwy was "
   "sheltered by the crags of Aran Fawddwy.",
   "Y tu hwnt i Arwystli roedd Cyfeiliog, y mwyaf gorllewinol o gymydau Powys ei hun, a gyffyrddai â’r môr ym mhen aber "
   "lanwol Dyfi; gwnaeth ei le ar ffiniau Gwynedd, Powys a Deheubarth ef yn faes llawer brwydr, ‘ac yn aml y rhuai rhyfel "
   "o gwmpas cadarnle’r pennaeth yn Nhafolwern’; cysgodid ei chwaer gwmwd Mawddwy gan glogwyni Aran Fawddwy.",
   _L1)
_s("cb28-lloyd2-tafolwern", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 493, 510 and note 58, 701 and note 46", *_LLOYD,
   "P. 493: Madog ap Maredudd gave Cyfeiliog in 1149 to his nephews Owain and Meurig, sons of Gruffudd ap Maredudd, yet was "
   "reckoned overlord of all Powys. P. 510: in 1162 Owain Gwynedd held Cyfeiliog and its castle of Tafolwern; Hywel ab "
   "Ieuaf of Arwystli took the castle by surprise, but was driven out by the prince of Gwynedd, who ravaged Hywel’s lands as "
   "far as Llandinam, beat him in a pitched battle and refortified the stronghold. Note 58: some annals have ‘Walwern’, the "
   "Red Book has ‘daualuern’, which becomes Tafolwern, and the poet Cynddelw has ‘dywalwern’. P. 701: in 1244 Dafydd ap "
   "Llywelyn’s war brought an invasion of Cyfeiliog against Gruffudd ap Gwenwynwyn; note 46: the ‘Walwar’ of the royal "
   "letters is Tafolwern.",
   "T. 493: rhoddodd Madog ap Maredudd Gyfeiliog yn 1149 i’w neiaint Owain a Meurig, meibion Gruffudd ap Maredudd, ac eto "
   "fe’i cyfrifid yn arglwydd ar Bowys gyfan. T. 510: yn 1162 roedd Cyfeiliog a’i gastell Tafolwern gan Owain Gwynedd; "
   "cipiodd Hywel ab Ieuaf o Arwystli’r castell yn ddirybudd, ond gyrrwyd ef allan gan dywysog Gwynedd, a anrheithiodd "
   "diroedd Hywel hyd Landinam, ei drechu mewn brwydr agored ac ailgadarnhau’r gaer. Nodyn 58: mae gan rai blwyddnodion "
   "‘Walwern’, mae gan y Llyfr Coch ‘daualuern’, sy’n troi’n Tafolwern, ac mae gan y bardd Cynddelw ‘dywalwern’. T. 701: "
   "yn 1244 daeth rhyfel Dafydd ap Llywelyn â goresgyniad ar Gyfeiliog yn erbyn Gruffudd ap Gwenwynwyn; nodyn 46: Tafolwern "
   "yw ‘Walwar’ y llythyrau brenhinol.",
   _L2)
_s("cb28-lloyd2-owainpoet", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 533–534", *_LLOYD,
   "The poetic movement of the age reached beyond the professional bards to men of action: Hywel ab Owain Gwynedd and Owain "
   "Cyfeiliog were among its singers; Owain was a man of keen intelligence and resourceful wit, and his ‘Hirlas Owain’ (The "
   "Drinking-horn of Owain) is well conceived and skilfully carried out: he bids his cupbearer fill and carry to each brave "
   "comrade in turn the royal drinking-horn, ‘The long, blue buffalo-horn of high privilege, set with old silver’, and "
   "recounts the deeds of each.",
   "Cyrhaeddodd mudiad barddol yr oes y tu hwnt i’r beirdd proffesiynol at wŷr y cledd: roedd Hywel ab Owain Gwynedd ac "
   "Owain Cyfeiliog ymhlith ei gantorion; roedd Owain yn ŵr craff ei ddeall a dyfeisgar ei ffraethineb, ac mae ei ‘Hirlas "
   "Owain’ (Corn Yfed Owain) wedi’i lunio’n dda a’i weithio’n fedrus: mae’n gofyn i’w fenestr lenwi a chario’r corn yfed "
   "brenhinol i bob cydymaith dewr yn ei dro, ‘y corn byfflo hir, glas, o fraint uchel, ag arian hen arno’, ac yn adrodd "
   "gorchestion pob un.",
   _L2)
_s("cb28-brut-tafolwern", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or The Chronicle of the Princes, pp. 177, 197 and 205", *_BRUT,
   "P. 177: Madog son of Maredudd built the castle of Oswestry ‘and gave Cyveiliog to his nephews, Owain and Meurug, the "
   "sons of Gruffudd, son of Maredudd’. P. 197: Hywel son of Ieuav ‘got possession of the castle of Tavalwern in Cyveiliog "
   "through treachery’, and Owain Gwynedd fell into such grief ‘that neither the splendour of a kingdom, nor the "
   "consolation of any thing else, could assuage’ it; Owain led an army into Arwystli as far as Llandinam, where the men of "
   "Arwystli, about three hundred, gathered against him. P. 205: Owain and Cadwaladr, sons of Gruffudd ap Cynan, and Rhys ap "
   "Gruffudd ‘united against Owain Cyveiliog’, took Caereinion from him and ‘won Tavalwern; and that was given to the lord "
   "Rhys, as it was said to have appertained to his dominion’. (The edition numbers these years 1148, 1161 and 1166; Lloyd "
   "and Cadw give 1149, 1162 and 1167.)",
   "T. 177: cododd Madog fab Maredudd gastell Croesoswallt ‘a rhoi Cyfeiliog i’w neiaint, Owain a Meurig, meibion Gruffudd "
   "fab Maredudd’. T. 197: ‘cafodd Hywel fab Ieuaf gastell Tafolwern yng Nghyfeiliog drwy frad’, a syrthiodd Owain Gwynedd i "
   "y fath alar ‘na allai na gogoniant teyrnas na chysur dim arall’ ei leddfu; arweiniodd Owain fyddin i Arwystli hyd "
   "Landinam, lle casglodd gwŷr Arwystli, tua thri chant, yn ei erbyn. T. 205: ‘ymunodd’ Owain a Chadwaladr, meibion "
   "Gruffudd ap Cynan, a Rhys ap Gruffudd ‘yn erbyn Owain Cyfeiliog’, cymryd Caereinion oddi arno ac ‘ennill Tafolwern; a "
   "rhoddwyd hwnnw i’r Arglwydd Rhys, gan y dywedid ei fod yn perthyn i’w arglwyddiaeth’. (Mae’r argraffiad yn rhifo’r "
   "blynyddoedd hyn yn 1148, 1161 a 1166; mae Lloyd a Cadw yn rhoi 1149, 1162 a 1167.)",
   _BT)
_s("cb28-lewis-llanbrynmair", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanbrynmair", *_LEWIS,
   "A parish in the union and hundred of Machynlleth, 10 miles east of Machynlleth, with 2019 inhabitants; more than eleven "
   "miles long and seven broad, some 19,000 acres, much of it mountain pasture for sheep and young cattle in summer; flannel "
   "was made in the parish, the western end of the Montgomeryshire flannel district, and peat was the chief fuel; in the hamlet of Tir-y-mynach, near Talerddig, is the waterfall of Nant Ysgolion, and at Talerddig was a chapel of ease, now quite gone; in the "
   "hamlet of Pennant are two waterfalls, the greater, Ffrwd Fawr, falling more than 130 feet; the church of St Mary is ‘an "
   "ancient structure, ornamented in the interior with some beautiful specimens of old carving in oak’, with yews of great "
   "age in the churchyard; there were chapels of the Independents, Calvinistic Methodists and Baptists.",
   "Plwyf yn undeb a chantref Machynlleth, 10 milltir i’r dwyrain o Fachynlleth, gyda 2019 o drigolion; dros un filltir ar "
   "ddeg o hyd a saith o led, tua 19,000 erw, llawer ohono’n borfa fynydd i ddefaid a gwartheg ifanc yn yr haf; gwneid "
   "gwlanen yn y plwyf, pen gorllewinol ardal wlanen sir Drefaldwyn, a mawn oedd y prif danwydd; ym mhentrefan Tir-y-mynach, ger Talerddig, mae rhaeadr Nant Ysgolion, ac yn Nhalerddig bu capel anwes, sydd wedi diflannu’n llwyr; ym mhentrefan Pennant mae "
   "dwy raeadr, a’r fwyaf, Ffrwd Fawr, yn disgyn dros 130 troedfedd; mae eglwys y Santes Fair yn ‘adeilad hynafol, wedi’i "
   "harddu y tu mewn â rhai enghreifftiau hardd o hen gerfiadau derw’, gydag ywen hen iawn yn y fynwent; roedd capeli gan yr "
   "Annibynwyr, y Methodistiaid Calfinaidd a’r Bedyddwyr.",
   _BHO + "pp493-505")

_s("cb28-lloyd2-stratamarcella", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 599", *_LLOYD,
   "Under the patronage of the Lord Rhys the Cistercians spread fast in the later twelfth century; on 22 July 1170 a colony "
   "from Whitland was settled in North Wales; ‘The bounty of Owain Cyfeiliog provided a site in the commote of Ystrad "
   "Marchell’, and the new abbey was known as Strata Marcella; it received lands in Penllyn, Edeirnion and Cyfeiliog, "
   "‘where the grange of Talerddig was set in the midst of the broad grazing-grounds which lie around the head waters of "
   "the Severn’; its first abbot, Enoch, was no doubt a Welshman.",
   "Dan nawdd yr Arglwydd Rhys lledaenodd y Sistersiaid yn gyflym ddiwedd y ddeuddegfed ganrif; ar 22 Gorffennaf 1170 "
   "sefydlwyd trefedigaeth o Hendy-gwyn yng Ngogledd Cymru; ‘rhoddodd haelioni Owain Cyfeiliog safle yng nghwmwd Ystrad "
   "Marchell’, ac adwaenid yr abaty newydd fel Ystrad Marchell; cafodd diroedd ym Mhenllyn, Edeirnion a Chyfeiliog, ‘lle "
   "gosodwyd maenordy Talerddig yng nghanol y tiroedd pori eang sydd o gwmpas blaenddyfroedd Hafren’; Cymro, yn ddiau, oedd "
   "ei abad cyntaf, Enoch.",
   _L2)

# ---------- East Orchard ----------
_s("cb28-cadw-eastorchard", "Cadw, East Orchard", "Cadw, East Orchard", "East Orchard Manor House (scheduled monument GM082, record 988)", *_CADW,
   "In the community of St Athan, scheduled on 3 May 1935: the remains of a medieval manor house, a complex of ruined "
   "buildings on an east-facing slope above the small valley of the River Thaw: the main building on level ground, a small "
   "rectangular building and the chapel beside it, a barn above, and the dovecot above that; the main building, of roughly "
   "coursed grey stone, has walls about 0.7 m thick and up to 6 m high, small square holes and window openings, much plaster "
   "still on the walls and some fireplaces and chimneys in the upper storeys; the chapel is a simple rectangle with walls up "
   "to 4 m high; the barn rises to 4 m at its gables; of national importance for medieval secular architecture.",
   "Yng nghymuned Sain Tathan, cofrestrwyd 3 Mai 1935: olion maenordy canoloesol, clwstwr o adeiladau adfeiliedig ar lethr "
   "yn wynebu’r dwyrain uwchben dyffryn bach afon Ddawan: y prif adeilad ar dir gwastad, adeilad petryal bach a’r capel wrth "
   "ei ymyl, ysgubor uwchben, a’r colomendy uwchben hwnnw; mae gan y prif adeilad, o garreg lwyd mewn haenau bras, furiau "
   "tua 0.7 m o drwch a hyd at 6 m o uchder, tyllau sgwâr bach ac agoriadau ffenestri, llawer o blastr ar y muriau o hyd a "
   "rhai lleoedd tân a simneiau yn y lloriau uchaf; petryal syml yw’r capel gyda muriau hyd at 4 m o uchder; mae’r ysgubor "
   "yn codi i 4 m wrth ei thalcenni; o bwys cenedlaethol i bensaernïaeth seciwlar ganoloesol.",
   _SAM + "988")
_s("cb28-gh-eastorchard", "Gatehouse, East Orchard", "Gatehouse, East Orchard", "East Orchard Castle (The Gatehouse Record, no. 391)", *_GHB,
   "Coflein: a manorial complex loosely set out round two courts over an area about 75 m square; the main range is a hall "
   "with ranges of two or three storeys at either end; there are remains of a kitchen, a large barn, a chapel and a "
   "dovecote; the main fabric is thought to be of the 14th century with later additions, and the house was dismantled from "
   "1756. Glamorgan-Gwent Archaeological Trust: when a partition wall fell, the sealed debris gave a large crested ridge "
   "tile, green window glass, an ornamented bronze buckle, iron scissors and a few medieval sherds. Gatehouse: said to be a "
   "possibly fortified manor house of the Berkerolles; D. J. C. King and C. J. Spurgeon class it as a house, not a castle. "
   "Coflein 18619; Cadw GM082; listed buildings 83125 and 83118.",
   "Coflein: clwstwr maenoraidd wedi’i osod yn llac o gwmpas dau gwrt dros ardal tua 75 m wrth 75 m; neuadd yw’r brif res gyda "
   "rhesi dau neu dri llawr bob pen; mae olion cegin, ysgubor fawr, capel a cholomendy; credir bod y prif adeiladwaith o’r "
   "14eg ganrif gydag ychwanegiadau diweddarach, a datgymalwyd y tŷ o 1756 ymlaen. Ymddiriedolaeth Archaeolegol "
   "Morgannwg-Gwent: pan syrthiodd mur pared, rhoddodd y rwbel caeedig deilsen grib fawr, gwydr ffenestr gwyrdd, bwcl efydd "
   "addurnedig, siswrn haearn ac ychydig o ddarnau o grochenwaith canoloesol. Gatehouse: dywedir ei fod yn faenordy caerog "
   "o bosibl i’r Berkerolles; mae D. J. C. King a C. J. Spurgeon yn ei gyfrif yn dŷ, nid castell. Coflein 18619; Cadw "
   "GM082; adeiladau rhestredig 83125 ac 83118.",
   _GH + "391.html")
_s("cb28-cadw-retainers", "Cadw, East Orchard", "Cadw, East Orchard", "Retainers’ Hall at East Orchard (listed building 83125, Grade II)", *_CADW,
   "About 1,100 m east of the church of St Athan, on the low cliff on the west side of the River Thaw, reached through the "
   "lands of Rock Farm; probably a hall for the East Orchard retainers, later a barn; one of the two most complete "
   "survivals of the East Orchard great house, ‘owned by the Stradlings of St. Donat’s Castle from 1411–1756 and was probably "
   "built by them in the early C16’; the new owners, the Jones family of Fonmon Castle, let East Orchard fall into ruin, but "
   "a later owner re-roofed this building as a barn in the 19th century; shown in use on the tithe map of 1839; of local "
   "lias limestone rubble, a long single-storey range dividing the upper and lower courtyards, with opposed doorways, the "
   "east one with a pointed head, and a window recorded in 1869 with a trefoil head; listed on 22 February 1963.",
   "Tua 1,100 m i’r dwyrain o eglwys Sain Tathan, ar y clogwyn isel ar ochr orllewinol afon Ddawan, a’r ffordd ato drwy "
   "diroedd Rock Farm; neuadd i wŷr East Orchard yn ôl pob tebyg, ysgubor wedyn; un o’r ddau weddillion mwyaf cyflawn o "
   "dŷ mawr East Orchard, ‘a oedd yn eiddo i Stradlingiaid Castell Sain Dunwyd o 1411 hyd 1756 ac a godwyd ganddynt, yn ôl "
   "pob tebyg, ddechrau’r 16eg ganrif’; gadawodd y perchnogion newydd, teulu Jones o Gastell Ffwl-y-mwn, i East Orchard "
   "adfeilio, ond rhoddodd perchennog diweddarach do newydd ar yr adeilad hwn fel ysgubor yn y 19eg ganrif; fe’i dangosir yn "
   "cael ei ddefnyddio ar fap y degwm yn 1839; o rwbel calchfaen lias lleol, rhes hir unllawr yn rhannu’r cwrt uchaf a’r "
   "isaf, gyda drysau gyferbyn â’i gilydd, a phen pigfain i’r un dwyreiniol, a ffenestr a gofnodwyd yn 1869 â phen "
   "trideilen; rhestrwyd 22 Chwefror 1963.",
   _LB + "83125")
_s("cb28-cadw-dovecote", "Cadw, East Orchard", "Cadw, East Orchard", "Dovecote at East Orchard (listed building 83118, Grade II)", *_CADW,
   "The dovecote probably dates from the 16th century and was perhaps turned into a granary in the mid 19th century; a "
   "free-standing gabled building about 4 m square of local lias limestone rubble with dressed quoins, a small south doorway "
   "with a segmental head, low-pitched gables with some crow-steps, and walls lined inside with nesting boxes; one of the "
   "two most complete survivals of the East Orchard great house.",
   "Mae’r colomendy yn dyddio o’r 16eg ganrif yn ôl pob tebyg, ac fe’i troswyd efallai’n ysgubor ŷd ganol y 19eg ganrif; "
   "adeilad talcennog ar ei ben ei hun tua 4 m wrth 4 m o rwbel calchfaen lias lleol gyda chonglfeini nadd, drws bach ar y de "
   "â phen bwaog, talcenni isel â rhai grisiau brain, a muriau wedi’u leinio y tu mewn â thyllau nythu; un o’r ddau "
   "weddillion mwyaf cyflawn o dŷ mawr East Orchard.",
   _LB + "83118")
_s("cb28-lewis-stathan", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Athan, St.", *_LEWIS,
   "A parish in the hundred of Cowbridge, 5 miles south-south-east of Cowbridge, with 379 inhabitants; by Dr Malkin it takes "
   "its name from St Tathan, a nephew and disciple of St Illtud, who lived here in retirement about the beginning of the "
   "sixth century, founded the church and was buried in it; it lies in the most fertile part of the Vale of Glamorgan, near "
   "the small port of Aberthaw, a creek of the port of Cardiff; the limestone of the neighbourhood was burned for manure; the church holds two monuments of the Berkerolles family; ‘On the edge of an abrupt "
   "acclivity, in the parish, are the venerable remains of East Orchard Castle, erected by Roger Berkrolles, or Berclos’, "
   "one of the twelve knights who came with Fitz-Hamon; a small stream winds round the rise on which it stands, and the "
   "ruined walls are mantled with ivy; ‘Berclos is said to have divided his lands with the original proprietor, and out of "
   "his reserved moiety to have afforded subsistence to other families who had been dispossessed of their property by the "
   "Normans’.",
   "Plwyf yng nghantref y Bont-faen, 5 milltir i’r de-de-ddwyrain o’r Bont-faen, gyda 379 o drigolion; yn ôl Dr Malkin "
   "mae’n cymryd ei enw o Sant Tathan, nai a disgybl i Sant Illtud, a fu’n byw yma o’r neilltu tua dechrau’r chweched "
   "ganrif, a sefydlodd yr eglwys ac a gladdwyd ynddi; saif yn rhan fwyaf ffrwythlon Bro Morgannwg, ger porthladd bach "
   "Aberddawan, cilfach i borthladd Caerdydd; llosgid calchfaen yr ardal yn wrtaith; mae dwy gofeb i deulu Berkerolles yn yr eglwys; ‘Ar ymyl llethr serth, yn y plwyf, mae olion hybarch "
   "Castell East Orchard, a godwyd gan Roger Berkrolles, neu Berclos’, un o’r deuddeg marchog a ddaeth gyda Fitzhamon; mae "
   "nant fach yn troelli o gwmpas y codiad tir y saif arno, a’r muriau adfeiliedig dan eiddew; ‘dywedir i Berclos rannu ei "
   "diroedd â’r perchennog gwreiddiol, ac o’r hanner a gadwodd iddo’i hun roi cynhaliaeth i deuluoedd eraill a "
   "ddifeddiannwyd gan y Normaniaid’.",
   _BHO + "pp25-52")
_s("cb28-strad-aberthaw", "Stradling Correspondence (1840)", "Stradling Correspondence (1840)",
   "Stradling Correspondence, letter CI, pp. 122–123: Sir Edward Stradling to Lord St John of Bletsoe",
   "Ed. John Montgomery Traherne (London, 1840); Internet Archive",
   "Gol. John Montgomery Traherne (Llundain, 1840); Internet Archive",
   "Sir Edward Stradling answers a letter about ‘my haven of Aberthawe’: ‘I and my ancestors, ever since the conquest of the "
   "county of Glamorgan lords of the manor of East Orchard, have been the only lords and possessioners of the whole haven of "
   "Aberthawe’, with the government and appointing of all boats using it, the granting of cockets, and the money for "
   "keelage, ship money and all customs and royalties within it.",
   "Mae Syr Edward Stradling yn ateb llythyr am ‘fy hafan yn Aberddawan’: ‘Myfi a’m hynafiaid, byth er goresgyn sir "
   "Forgannwg yn arglwyddi maenor East Orchard, a fu’n unig arglwyddi a pherchnogion holl hafan Aberddawan’, gyda "
   "llywodraeth a phenodi pob cwch a’i defnyddiai, caniatáu dogfennau tollau, a’r arian am geilaeth, arian llongau a phob "
   "toll a breindal o’i mewn.",
   _AO + "stradlingcorresp00trahuoft")

# ---------- Erddig ----------
_s("cb28-cadw-erddig", "Cadw, Erddig", "Cadw, Erddig", "Erddig Mound and Bailey Castle (scheduled monument DE017, record 2922)", *_CADW,
   "In the community of Marchwiel: an earthen motte and bailey on the plateau of a glacial spur above the floor of the "
   "Clywedog valley; the motte is at the end of the spur and the bailey on a level area to the south, both protected by deep "
   "ditches cut across the promontory, and on the west by the line of the earlier Wat’s Dyke along a natural break of slope; "
   "‘It is suggested that the motte and bailey may have been constructed by Hugh Avranches in the late 11th century’; of "
   "national importance and well preserved.",
   "Yng nghymuned Marchwiail: mwnt a beili pridd ar wastadedd esgair rewlifol uwchben llawr dyffryn Clywedog; mae’r mwnt ym "
   "mhen yr esgair a’r beili ar dir gwastad i’r de, y ddau wedi’u gwarchod gan ffosydd dwfn ar draws y penrhyn, ac ar y "
   "gorllewin gan linell Clawdd Wat, sy’n hŷn, ar hyd toriad naturiol yn y llethr; ‘awgrymir efallai mai Hugh d’Avranches a "
   "gododd y mwnt a’r beili ddiwedd yr 11eg ganrif’; o bwys cenedlaethol ac wedi’i gadw’n dda.",
   _SAM + "2922")
_s("cb28-gh-erddig", "Gatehouse, Erddig", "Gatehouse, Erddig", "Erddig Castle, Wrexham (The Gatehouse Record, no. 275)", *_GHB,
   "Coflein: an earthwork castle on the end of a promontory above the meeting of the Clywedog on the east and the Black "
   "Brook on the west and north, with Wat’s Dyke along its west side; an oval motte to the north, about 38 m by 30 m, and a "
   "sub-rectangular bailey, about 78 m by 72 m, to the south; ‘Thought to be “the castle of Wristleham”, mentioned 1161’; "
   "altered by the landscaping of Erddig Park. Clwyd-Powys Archaeological Trust: named in the Pipe Rolls of 1161–62 as "
   "Wristleham castle; partly landscaped in the 18th century; two broad, dry ditches 25–35 m wide; a bank on the western "
   "brink may be the altered counterscarp of Wat’s Dyke; the motte, now little higher than its bailey, has a surprisingly "
   "large platform; may be the castle of Bromfield (King); in 1999 the Trust made a contour survey for the National Trust.",
   "Coflein: castell gwrthglawdd ar ben penrhyn uwchben cymer afon Clywedog ar y dwyrain a’r Black Brook ar y gorllewin a’r "
   "gogledd, gyda Chlawdd Wat ar hyd ei ochr orllewinol; mwnt hirgrwn i’r gogledd, tua 38 m wrth 30 m, a beili lled-betryal, "
   "tua 78 m wrth 72 m, i’r de; ‘credir mai “castell Wristleham” ydyw, a grybwyllir yn 1161’; wedi’i newid gan dirlunio "
   "Parc Erddig. Ymddiriedolaeth Archaeolegol Clwyd-Powys: fe’i henwir yn Rholiau’r Pib 1161–62 fel castell Wristleham; "
   "tirluniwyd rhan ohono yn y 18fed ganrif; dwy ffos lydan, sych 25–35 m o led; efallai mai gwrthglawdd Clawdd Wat, wedi’i "
   "newid, yw clawdd ar yr ymyl orllewinol; mae gan y mwnt, prin yn uwch na’i feili bellach, lwyfan rhyfeddol o fawr; efallai "
   "mai castell Maelor ydyw (King); yn 1999 gwnaeth yr Ymddiriedolaeth arolwg cyfuchlin i’r Ymddiriedolaeth Genedlaethol.",
   _GH + "275.html")
_s("cb28-cadw-watsdyke", "Cadw, Wat’s Dyke", "Cadw, Clawdd Wat", "Wat’s Dyke: Section extending from Erddig Park to Middle Sontley (scheduled monument DE152, record 3792)", *_CADW,
   "Scheduled on 13 February 1958, in the community of Marchwiel: a stretch of Wat’s Dyke, an early historic boundary probably "
   "linked with the border of the kingdom of Mercia; Offa’s Dyke and Wat’s Dyke probably represent separate attempts in the "
   "8th century to fix the boundary between the kingdoms within Wales and Mercia to the east; Wat’s Dyke runs south from "
   "Holywell to the Morda valley near Maesbury, mostly an earthen bank fronted by a ditch on the west; the southern section "
   "runs for about 1,160 m round The Lodge and Bryn Goleu within Erddig Park, and another 200 m lies south-west of Erddig "
   "Mound and Bailey Castle.",
   "Cofrestrwyd 13 Chwefror 1958, yng nghymuned Marchwiail: darn o Glawdd Wat, ffin hanesyddol gynnar sy’n gysylltiedig, yn "
   "ôl pob tebyg, â ffin teyrnas Mersia; mae Clawdd Offa a Chlawdd Wat yn ôl pob tebyg yn ddau ymgais ar wahân yn yr 8fed "
   "ganrif i bennu’r ffin rhwng y teyrnasoedd o fewn Cymru a Mersia i’r dwyrain; mae Clawdd Wat yn rhedeg i’r de o "
   "Dreffynnon i ddyffryn Morda ger Maesbury, clawdd pridd gan mwyaf gyda ffos o’i flaen ar y gorllewin; mae’r darn deheuol "
   "yn rhedeg am tua 1,160 m o gwmpas The Lodge a Bryn Goleu ym Mharc Erddig, ac mae 200 m arall i’r de-orllewin o Fwnt a "
   "Beili Erddig.",
   _SAM + "3792")
_s("cb28-pennant-erddig", "Pennant, Tours in Wales", "Pennant, Teithiau yng Nghymru", "Tours in Wales, vol. I, pp. 331–332 and 374–375",
   "Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
   "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive",
   "Pp. 331–332: Wat’s Dyke, ‘equal in depth, though not in extent, to that of Offa’, runs through Wynnstay park ‘to Erddig, "
   "the seat of Philip Yorke esq. where there was another strong fort on its course’, and from Erddig above Wrexham. Pp. "
   "374–375: Erddig, ‘a place where nature has been lavish of beauties’; two little vales bound the lands, watered by a "
   "stream and bordered with hanging woods; along one side runs the dyke, and at the end between the two vales are ‘small but "
   "strong intrenchments’: one surrounds a work of a pentagon form, beyond which, at the very verge, is a mount that seems to "
   "have been ‘a dernier ressort to the garrison’; these make what is called the Roman fort, but nothing confirms it; ‘A "
   "fragment of wall cemented with mortar is all that remains of this castelet’; Erddig first belonged to an old Welsh "
   "family of the same name, descended, Pennant thought, from Tudur Trefor; John Edisbury bought it and his son Joshua "
   "built the house in 1678; it was sold in 1715 to John Meller, who left it to his nephew Simon Yorke.",
   "Tt. 331–332: mae Clawdd Wat, ‘cyfuwch ei ddyfnder, er nad ei hyd, â chlawdd Offa’, yn rhedeg drwy barc Wynnstay ‘i "
   "Erddig, cartref Philip Yorke, Ysw., lle roedd caer gref arall ar ei hynt’, ac o Erddig uwchben Wrecsam. Tt. 374–375: "
   "Erddig, ‘lle bu natur yn hael ei harddwch’; mae dau gwm bach yn ffinio’r tir, a nant yn eu dyfrhau a llethrau coediog "
   "o’u hamgylch; ar hyd un ochr mae’r clawdd yn rhedeg, ac yn y pen rhwng y ddau gwm mae ‘gwrthgloddiau bach ond cryf’: mae "
   "un yn amgylchynu gwaith pumochrog, a thu hwnt iddo, ar yr union ymyl, mae twmpath a fu, mae’n debyg, yn ‘lloches olaf i’r "
   "gwarchodlu’; dyma’r hyn a elwir y gaer Rufeinig, ond nid oes dim yn cadarnhau hynny; ‘darn o fur wedi’i smentio â morter "
   "yw’r cyfan sydd ar ôl o’r castell bach hwn’; perthynai Erddig gyntaf i hen deulu Cymreig o’r un enw, yn disgyn, yn nhyb "
   "Pennant, o Dudur Trefor; prynodd John Edisbury ef a chododd ei fab Joshua y tŷ yn 1678; fe’i gwerthwyd yn 1715 i John "
   "Meller, a’i gadawodd i’w nai Simon Yorke.",
   _AO + "toursinwales01penn")
_s("cb28-lewis-wrexham", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Wrexham", *_LEWIS,
   "Lewis lists Erddig among the townships of the parish of Gresford (in the Wrexham union); Wat’s Dyke passes along the western edge of the town of "
   "Wrexham and runs on north through Stansty to the river Alyn; among the seats near the town is Erddig: ‘The hanging woods "
   "in the domain of Erddig are deservedly the theme of general admiration’; the mansion, approached from the Ruabon road, "
   "had been enlarged, and ‘the library contains a large number of Welsh manuscripts, including the valuable Seabright "
   "collection’.",
   "Mae Lewis yn rhestru Erddig ymhlith trefgorddau plwyf Gresffordd (yn undeb Wrecsam); mae Clawdd Wat yn mynd ar hyd ymyl orllewinol tref Wrecsam ac yn rhedeg "
   "ymlaen i’r gogledd drwy Stansti at afon Alun; ymhlith y plastai ger y dref mae Erddig: ‘mae llethrau coediog tir Erddig "
   "yn haeddiannol yn destun edmygedd cyffredinol’; roedd y plasty, a’r ffordd ato o ffordd Rhiwabon, wedi’i helaethu, ac "
   "‘mae’r llyfrgell yn cynnwys nifer fawr o lawysgrifau Cymraeg, gan gynnwys casgliad gwerthfawr Seabright’.",
   _BHO + "pp419-438")
_s("cb28-lloyd-bromfield", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, p. 244, and vol. II, p. 477 and note 77", *_LLOYD,
   "Vol. I, p. 244: Offa’s Dyke cut through the commotes later called Ystrad Alun, Yr Hob ‘and of Maelor, the English "
   "Bromfield’, leaving little to the Welsh save moor and mountain; the old home of the kings of Powys in this part was the "
   "commote of Iâl. Vol. II, p. 477: the annals of Chester relate that on 3 March 1140 ‘the castle of Bromfeld, which "
   "probably stood at Marford or Wrexham, was burnt’, no doubt by the men of Powys, in the great Welsh rising of those years; "
   "note 77: Marford and Wrexham were the heads of the two commotes into which Bromfield, or Maelor, was divided when it "
   "came under Welsh rule.",
   "Cyf. I, t. 244: torrai Clawdd Offa drwy’r cymydau a elwid wedyn yn Ystrad Alun, Yr Hob ‘a Maelor, y Bromfield "
   "Seisnig’, gan adael fawr ddim i’r Cymry ond rhos a mynydd; hen gartref brenhinoedd Powys yn y rhan hon oedd cwmwd Iâl. "
   "Cyf. II, t. 477: mae blwyddnodion Caer yn adrodd i ‘gastell Bromfeld, a safai yn ôl pob tebyg ym Merffordd neu "
   "Wrecsam’, gael ei losgi ar 3 Mawrth 1140, gan wŷr Powys yn ddiau, yng nghyfodiad mawr y Cymry yn y blynyddoedd hynny; "
   "nodyn 77: Merffordd a Wrecsam oedd pennau’r ddau gwmwd y rhannwyd Maelor iddynt pan ddaeth dan lywodraeth Gymreig.",
   _L2)

# ---------- Gaer Penrhôs ----------
_s("cb28-cadw-penrhos", "Cadw, Caer Penrhos", "Cadw, Caer Penrhos", "Caer Penrhos (scheduled monument CD094, record 1865)", *_CADW,
   "In the community of Llanrhystud, scheduled on 16 September 1949: a very fine hillfort, probably of the Iron Age (c. 800 "
   "BC – AD 74), on a prominent hilltop with wide views, above all to the west and south; defended mostly by a single bank up "
   "to 4 m high outside and 2 m above the interior, with the hillslope alone on the north-west; inside, at the south-east "
   "end, ‘a probable medieval ringwork measuring c.40m east-west by c.25m north-south’, its bank up to 1.5 m inside and 3.5 "
   "m outside above a ditch up to 2 m deep, with its entrance on the south; the fort’s entrance is at the north-east; the "
   "fort may have been used as a bailey to the ringwork, ‘which probably represents the remains of the castle founded by the "
   "Welsh Cadwaladr ap Gruffudd in 1148 and last mentioned in 1157’.",
   "Yng nghymuned Llanrhystud, cofrestrwyd 16 Medi 1949: bryngaer wych iawn, o Oes yr Haearn yn ôl pob tebyg (tua 800 CC – "
   "74 OC), ar ben bryn amlwg gyda golygfeydd eang, yn enwedig i’r gorllewin a’r de; wedi’i hamddiffyn gan fwyaf gan un "
   "clawdd hyd at 4 m o uchder y tu allan a 2 m uwchben y tu mewn, gyda llethr y bryn yn unig ar y gogledd-orllewin; y tu "
   "mewn, yn y pen de-ddwyreiniol, ‘cylchwaith canoloesol tebygol tua 40m o’r dwyrain i’r gorllewin wrth tua 25m o’r gogledd "
   "i’r de’, a’i glawdd hyd at 1.5 m y tu mewn a 3.5 m y tu allan uwchben ffos hyd at 2 m o ddyfnder, gyda’i fynedfa ar y de; "
   "mae mynedfa’r gaer yn y gogledd-ddwyrain; efallai i’r gaer gael ei defnyddio’n feili i’r cylchwaith, ‘sydd yn ôl pob "
   "tebyg yn cynrychioli olion y castell a sefydlwyd gan y Cymro Cadwaladr ap Gruffudd yn 1148 ac a grybwyllir olaf yn "
   "1157’.",
   _SAM + "1865")
_s("cb28-gh-penrhos", "Gatehouse, Caer Penrhos", "Gatehouse, Caer Penrhos", "Castell Cadwaladr, Caer Penrhos (The Gatehouse Record, no. 128)", *_GHB,
   "Coflein: a triangular or boomerang-shaped hillfort, some 258 m north–south by 142 m, with its entrance at the north-east "
   "end and its strongest defences facing east; a medieval ringwork, some 67 m by 48 m, set on its eastern side, ‘probably "
   "the castle recorded as having been built by Cadwaladr ap Gruffydd … in 1148’; RCAHMW air photography found two ditches "
   "about 40 m apart across the neck of the promontory outside the north-east entrance. RCAHMW: the earthworks of Gaer "
   "Penrhôs crown the summit of a steep hill above the meeting of the Wyre Fawr and Wyre Fach, a mile east of Llanrhystud, "
   "‘a vantage point looking deep into the mountains about the head of the Ystwyth valley and westwards and southwards over "
   "Cardigan Bay’; the Iron Age rampart, up to 25 feet high outside, encloses a kidney-shaped area about 800 feet by 400; "
   "the massive ring motte projects from the south-west side, its rampart 8 feet above its interior and 15 to 25 feet above "
   "a rock-cut ditch, its entrance on the south opening outside the hillfort; ‘It is stated that Cadwallader built a castle "
   "at Llanrhystyd in 1149 and handed it over with a neighbouring portion of Ceredigion to his son Cadfan’; Hywel seized his "
   "cousin and, in 1150, the land and castle. Cadw CD094; Brut y Tywysogion 1149, 1150, 1151, 1158.",
   "Coflein: bryngaer drionglog neu siâp bwmerang, tua 258 m o’r gogledd i’r de wrth 142 m, a’i mynedfa yn y pen gogledd-"
   "ddwyreiniol a’i hamddiffynfeydd cryfaf yn wynebu’r dwyrain; cylchwaith canoloesol, tua 67 m wrth 48 m, ar ei hochr "
   "ddwyreiniol, ‘y castell a gofnodir yn ôl pob tebyg fel un a godwyd gan Gadwaladr ap Gruffudd … yn 1148’; cafodd "
   "awyrluniau CBHC ddwy ffos tua 40 m oddi wrth ei gilydd ar draws gwddf y penrhyn y tu allan i’r fynedfa ogledd-"
   "ddwyreiniol. CBHC: mae gwrthgloddiau Gaer Penrhôs yn coroni copa bryn serth uwchben cymer Gwyre Fawr a Gwyre Fach, "
   "filltir i’r dwyrain o Lanrhystud, ‘man gwylio sy’n edrych yn ddwfn i’r mynyddoedd o gwmpas pen dyffryn Ystwyth ac i’r "
   "gorllewin a’r de dros Fae Ceredigion’; mae rhagfur Oes yr Haearn, hyd at 25 troedfedd o uchder y tu allan, yn amgáu "
   "ardal siâp aren tua 800 troedfedd wrth 400; mae’r cylchfwnt enfawr yn ymestyn allan o’r ochr dde-orllewinol, ei ragfur "
   "8 troedfedd uwchben ei du mewn a 15 i 25 troedfedd uwchben ffos wedi’i thorri yn y graig, a’i fynedfa ar y de yn agor "
   "y tu allan i’r fryngaer; ‘dywedir i Gadwaladr godi castell yn Llanrhystud yn 1149 a’i drosglwyddo gyda rhan gyfagos o "
   "Geredigion i’w fab Cadfan’; daliodd Hywel ei gefnder ac, yn 1150, y tir a’r castell. Cadw CD094; Brut y Tywysogion 1149, "
   "1150, 1151, 1158.",
   _GH + "128.html")
_s("cb28-brut-llanrhystud", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or The Chronicle of the Princes, pp. 177, 179 and 191", *_BRUT,
   "P. 177: ‘Cadwalader, son of Gruffudd, constructed a castle at Llanrhystud entirely, and gave his share of Ceredigion to "
   "his son’. P. 179: ‘Howel, son of Owain, captured his cousin, Cadvan, son of Cadwalader, and seized his land and castle’; "
   "the sons of Gruffudd ap Rhys, Cadell, Maredudd and Rhys, came with an army into Ceredigion and won it as far as Aeron; "
   "the next year they took the whole of Ceredigion from Hywel except one castle at Pengwern in Llanfihangel, ‘And after that "
   "they conquered the castle of Llanrhystud, after long fighting with it’; then Hywel ab Owain won the castle back by force "
   "and burned it. P. 191: on the day after the calends of June Roger, earl of Clare, ‘stored that castle, the castle of "
   "Humfrey, the castle of Aberdovey, the castle of Dineir, and the castle of Rhystud’. (The edition numbers the years 1148, "
   "1149, 1150 and 1157; Lloyd gives 1149, 1150, 1151 and 1158.)",
   "T. 177: ‘Cododd Cadwaladr fab Gruffudd gastell yn Llanrhystud yn gyfan, a rhoi ei ran o Geredigion i’w fab’. T. 179: "
   "‘Daliodd Hywel fab Owain ei gefnder, Cadfan fab Cadwaladr, a chipio’i dir a’i gastell’; daeth meibion Gruffudd ap Rhys, "
   "Cadell, Maredudd a Rhys, gyda byddin i Geredigion a’i hennill hyd Aeron; y flwyddyn wedyn cymerasant Geredigion gyfan "
   "oddi ar Hywel ac eithrio un castell ym Mhengwern yn Llanfihangel, ‘ac wedi hynny goresgynasant gastell Llanrhystud o hir "
   "ymladd ag ef’; yna enillodd Hywel ab Owain y castell yn ôl drwy rym a’i losgi. T. 191: drannoeth calan Mehefin "
   "‘cadarnhaodd’ Roger, iarll Clare, ‘y castell hwnnw, castell Hwmffre, castell Aberdyfi, castell Dineirth a chastell "
   "Rhystud’. (Mae’r argraffiad yn rhifo’r blynyddoedd 1148, 1149, 1150 a 1157; mae Lloyd yn rhoi 1149, 1150, 1151 a 1158.)",
   _BT)
_s("cb28-lloyd2-llanrhystud", "Lloyd, History of Wales, ii", "Lloyd, Hanes Cymru, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 504", *_LLOYD,
   "The conquests of Owain and Cadwaladr had left Ceredigion with the house of Gwynedd: Cadwaladr held the part between the "
   "Aeron and the Dyfi, and Hywel ab Owain the part between the Aeron and the Teifi; in 1149 Cadwaladr, ‘having built a "
   "castle at Llanrhystud, handed it over with his portion of Ceredigion to his son Cadfan’; Hywel seized his cousin and "
   "in 1150 took his land and castle, and was now lord of the whole province; then Cadell, Maredudd and Rhys, ‘vindicating "
   "the ancient territorial rights of their house’, took from Hywel all he held south of the Aeron, and in 1151 won most of "
   "northern Ceredigion, rebuilding Ystrad Meurig; their conquest of Llanrhystud was only for a time, for Hywel recovered it "
   "before the end of the year.",
   "Roedd concwestau Owain a Chadwaladr wedi gadael Ceredigion gyda thŷ Gwynedd: daliai Cadwaladr y rhan rhwng Aeron a "
   "Dyfi, a Hywel ab Owain y rhan rhwng Aeron a Theifi; yn 1149 ‘wedi codi castell yn Llanrhystud, trosglwyddodd’ "
   "Cadwaladr ‘ef gyda’i ran o Geredigion i’w fab Cadfan’; daliodd Hywel ei gefnder ac yn 1150 cymerodd ei dir a’i gastell, "
   "ac roedd bellach yn arglwydd ar y dalaith gyfan; yna cymerodd Cadell, Maredudd a Rhys, ‘gan amddiffyn hawliau tiriogaethol "
   "hynafol eu tŷ’, y cyfan a ddaliai Hywel i’r de o Aeron oddi arno, ac yn 1151 enillasant y rhan fwyaf o ogledd "
   "Ceredigion, gan ailgodi Ystrad Meurig; dros dro yn unig y bu eu gafael ar Lanrhystud, oherwydd adenillodd Hywel ef cyn "
   "diwedd y flwyddyn.",
   _L2)
_s("cb28-lewis-llanrhystyd", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanrhŷstid", *_LEWIS,
   "A parish 9 miles south by west of Aberystwyth, on the road to Cardigan, made up of the townships of Llanrhystud-"
   "Hamminiog and Llanrhystud-Mefenydd, with 1608 inhabitants; on the shore of Cardigan Bay, 8650 acres, watered by the "
   "Wyre and several other streams; the village stands near the mouth of the Wyre; the church, dedicated to St Rhystud, "
   "stands high above the village and is of considerable age; there were chapels of the Calvinistic Methodists and "
   "Baptists.",
   "Plwyf 9 milltir i’r de wrth orllewin o Aberystwyth, ar y ffordd i Aberteifi, yn cynnwys trefgorddau Llanrhystud-"
   "Haminiog a Llanrhystud-Mefenydd, gyda 1608 o drigolion; ar lan Bae Ceredigion, 8650 erw, a’r Wyre a nentydd eraill yn ei "
   "ddyfrhau; saif y pentref ger aber y Wyre; mae’r eglwys, a gysegrwyd i Sant Rhystud, yn sefyll yn uchel uwchben y pentref "
   "ac yn hen iawn; roedd capeli gan y Methodistiaid Calfinaidd a’r Bedyddwyr.",
   _BHO + "pp85-98")

# ---------- Green Castle ----------
_s("cb28-gh-greencastle", "Gatehouse, Castell Moel", "Gatehouse, Castell Moel", "Castell Moel Manor House, Llangain (The Gatehouse Record, no. 203)", *_GHB,
   "Coflein: the shattered ruins of a possibly 16th but probably 17th-century house; an early wing was taken into a large "
   "cross-shaped Renaissance house; John Leland (1538) noted only ‘small tokens’ of a house or castle, presumably an earlier "
   "house on the site; an engraving of 1740 shows the house ruined much as it is now. Salter: an L-planned medieval house that "
   "once belonged to the Rede family, now overgrown and on private land; the most prominent remains are a large part of the "
   "eastern tower and part of the northern tower, with windows, doorways and fireplaces still to be seen; it may once have "
   "had mock battlements; the worn motte and bailey also called Castell Moel lies about 550 m to the south. Gatehouse’s comment: the standing remains "
   "appear early modern rather than medieval, though a late medieval house stood here. Also recorded as Greencastle, Green "
   "Castle, Humphreys Castle and Castle Mole. Coflein 17403.",
   "Coflein: adfeilion drylliog tŷ o’r 16eg ganrif o bosibl ond o’r 17eg yn ôl pob tebyg; ymgorfforwyd adain gynnar mewn tŷ "
   "Dadeni mawr ar ffurf croes; nododd John Leland (1538) ‘arwyddion bach’ yn unig o dŷ neu gastell, tŷ cynharach ar y safle "
   "mae’n debyg; mae engrafiad o 1740 yn dangos y tŷ yn adfail yn debyg i’w gyflwr heddiw. Salter: tŷ canoloesol ar ffurf L "
   "a fu’n eiddo i deulu Rede, wedi tyfu’n wyllt bellach ac ar dir preifat; y gweddillion amlycaf yw rhan fawr o’r tŵr "
   "dwyreiniol a rhan o’r tŵr gogleddol, gyda ffenestri, drysau a lleoedd tân i’w gweld o hyd; efallai fod ganddo fylchfuriau "
   "ffug ar un adeg; saif y mwnt a beili treuliedig a elwir hefyd yn Gastell Moel tua 550 m i’r de. Sylw Gatehouse: mae’r "
   "gweddillion sy’n sefyll yn edrych yn fodern gynnar yn hytrach na chanoloesol, er i dŷ o ddiwedd yr oesoedd canol sefyll "
   "yma. Fe’i cofnodir hefyd fel Greencastle, Green Castle, Humphreys Castle a Castle Mole. Coflein 17403.",
   _GH + "203.html")
_s("cb28-gh-castellmoel", "Gatehouse, Castell Moel", "Gatehouse, Castell Moel", "Castell Moel Motte, Llangain (The Gatehouse Record, no. 204), quoting the Royal Commission’s Carmarthenshire inventory (1917), p. 149, no. 443", *_GHB,
   "RCAHMW 1917: there was an earlier Green Castle about 600 yards south of the present one, on a knoll with a far wider "
   "view, where the lines of what was ‘doubtless a mound-and-bailey castle’ can still faintly be traced; in the times of the "
   "Welsh princes the parish of Llangain was, or held, a tract called Maenor Gain; this part of the county passed early to "
   "the Normans, and one of them, Alfred Drue (or Dryve), during the episcopate of Bishop Bernard of St Davids (1115–1147), "
   "granted the prior and convent of St Peter, Carmarthen, a carucate of land in ‘Egliskein’ with the chapel on it, and a "
   "carucate at ‘Pentewey’ (Pen Tywi), likely the rising ground between the mound and the Tywi; Maenor Gain became Manor "
   "Gain, and the mound castle on the hill above the Tywi was doubtless the head of the manor; about the 15th century the "
   "small lordship passed to an English family called Rede, or Read, one of whom built the new castle; the name Green Castle "
   "went on, and the first site became ‘the old castle’, a name the farm beside it still bears. Gatehouse’s comment: the "
   "Dyfed trust and D. J. C. King report no traces, but a photograph and air photos suggest a circle about 20 m across on the "
   "knoll some 50 m north of the farm. Dyfed HER 2149.",
   "CBHC 1917: roedd Castell Moel cynharach tua 600 llath i’r de o’r un presennol, ar fryncyn â golygfa lawer ehangach, lle "
   "gellir olrhain yn wan linellau’r hyn a oedd ‘yn ddiau yn gastell mwnt a beili’; yn oes y tywysogion Cymreig roedd plwyf "
   "Llan-gain yn ddarn o dir a elwid Maenor Gain, neu’n ei gynnwys; aeth y rhan hon o’r sir yn gynnar i’r Normaniaid, a "
   "rhoddodd un ohonynt, Alfred Drue (neu Dryve), yn ystod esgobaeth yr Esgob Bernard o Dyddewi (1115–1147), garucad o dir yn "
   "‘Egliskein’ gyda’r capel arno i briordy Sant Pedr, Caerfyrddin, a charucad ym ‘Mhentewey’ (Pen Tywi), y codiad tir rhwng "
   "y twmpath a Thywi yn ôl pob tebyg; aeth Maenor Gain yn Manor Gain, ac yn ddiau y castell twmpath ar y bryn uwchben Tywi "
   "oedd pen y faenor; tua’r 15fed ganrif aeth yr arglwyddiaeth fach i deulu Seisnig o’r enw Rede, neu Read, a chododd un "
   "ohonynt y castell newydd; parhaodd yr enw Green Castle, ac aeth y safle cyntaf yn ‘yr hen gastell’, enw a ddwg y fferm "
   "gerllaw o hyd. Sylw Gatehouse: nid yw ymddiriedolaeth Dyfed na D. J. C. King yn cofnodi olion, ond mae ffotograff ac "
   "awyrluniau’n awgrymu cylch tua 20 m ar draws ar y bryncyn tua 50 m i’r gogledd o’r fferm. Cofnod Amgylchedd Hanesyddol "
   "Dyfed 2149.",
   _GH + "204.html")
_s("cb28-leland-green", "Leland, Itinerary in Wales", "Leland, Teithlyfr yng Nghymru", "The Itinerary in Wales of John Leland in or about the years 1536–1539, p. 61",
   "Ed. Lucy Toulmin Smith (London: George Bell, 1906); Internet Archive", "Gol. Lucy Toulmin Smith (Llundain: George Bell, 1906); Internet Archive",
   "The Tywi meets the sea three miles below Llansteffan castle; ‘Llanstufan is v. miles from Cairmardine, and about a iiii. "
   "miles above Llanstufan on the same ri[pe] is a place or clif caullid Grene Castel, wher that shippes use to ly at ancre. "
   "Smaul balinggers ot[her]wise cum to Cairmardine.’",
   "Mae Tywi yn cwrdd â’r môr dair milltir islaw castell Llansteffan; ‘Llanstufan is v. miles from Cairmardine, and about a "
   "iiii. miles above Llanstufan on the same ri[pe] is a place or clif caullid Grene Castel, wher that shippes use to ly at "
   "ancre. Smaul balinggers ot[her]wise cum to Cairmardine.’ (Mae Llansteffan bum milltir o Gaerfyrddin, a thua phedair "
   "milltir uwchben Llansteffan ar yr un lan mae lle neu glogwyn a elwir Green Castle, lle’r arferai llongau orwedd wrth "
   "angor; fel arall mae llongau bach yn dod i Gaerfyrddin.)",
   _AO + "itineraryinwales00lelauoft")
_s("cb28-lewis-llangain", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llangain", *_LEWIS,
   "A parish in the hundred of Derllys, 4 miles south-south-west of Carmarthen, with 403 inhabitants, on the north bank of "
   "the Tywi, ‘which is here navigable for vessels of considerable burthen’; good corn land; the views take in part of the "
   "Vale of Tywi ‘with the ivy-mantled ruins of Green Castle overhanging the river’; the church, dedicated to St Synin, stands "
   "on the summit of a lofty rise looking over the country and the bay of Carmarthen; Leland’s words on Green Castle are "
   "quoted, and Camden adds that ‘it is also called Castle Mole, and supposed to be the Humphreys Castle of Dr. Powel, and "
   "built by Uchtred, Prince of Merioneth, A. D. 1138’.",
   "Plwyf yng nghwmwd Derllys, 4 milltir i’r de-de-orllewin o Gaerfyrddin, gyda 403 o drigolion, ar lan ogleddol Tywi, ‘sy "
   "yma’n fordwyol i longau o gryn faint’; tir ŷd da; mae’r golygfeydd yn cynnwys rhan o Ddyffryn Tywi ‘gydag adfeilion "
   "Castell Moel dan eiddew yn crogi uwchben yr afon’; saif yr eglwys, a gysegrwyd i Sant Sinin, ar gopa codiad uchel yn "
   "edrych dros y wlad a bae Caerfyrddin; dyfynnir geiriau Leland am Green Castle, ac ychwanega Camden ‘y’i gelwir hefyd yn "
   "Castle Mole, a thybir mai Castell Hwmffre Dr Powel ydyw, a godwyd gan Uchtryd, Tywysog Meirionnydd, 1138 OC’.",
   _BHO + "pp14-24")


# =====================================================================
LONG["dixton-motte"] = dict(
    en=[
        "Dixton Motte is a low castle mound in its own moat in the meadows of the Wye, just north-east of Monmouth and close to the old church of Dixton. It is small and quiet, but it holds a long story. Pottery found in its banks shows people living on the mound in the late eleventh and early twelfth centuries, the first years of the Norman castles on the border of Gwent. With them came Roman sherds of the second century AD.[[cite:cb28-cadw-dixton,cb28-gh-dixton]]",
        "|| Stands | In the meadows of the Wye near St Peter’s church, Dixton, in the community of Monmouth[[cite:cb28-cadw-dixton,cb28-cadw-dixtoncross]]",
        "|| Kind | A very low ditched motte or moated platform[[cite:cb28-cadw-dixton]]",
        "|| Size | 40 metres east–west by 18 metres north–south, 2 metres high[[cite:cb28-cadw-dixton]]",
        "|| Finds | Roman pottery of the 2nd century AD; medieval pottery of the 11th and 12th centuries[[cite:cb28-cadw-dixton,cb28-gh-dixton]]",
        "|| Protected | Scheduled monument MM125[[cite:cb28-cadw-dixton]]",
        "## A Mound in the Meadows",
        "Cadw describes the site as a very low ditched motte, or a moated platform, of the Middle Ages. It is a low oblong mound, 40 metres long from east to west and 18 metres wide, and 2 metres high, with steep sides and a rounded top.[[cite:cb28-cadw-dixton]] A ditch 1.5 metres deep runs right round it. On the north, south and east the ditch is about 3 metres wide, but on the west it widens to 12 metres, and a slight outer bank runs along the south side.[[cite:cb28-cadw-dixton]]",
        "The Royal Commission’s record, Coflein, measures the mound at about 30 by 40 metres, ditched and with an outer bank.[[cite:cb28-gh-dixton]] When the archaeologist Neil Phillips surveyed it again, he found ‘a low rectangular mound surrounded by a … small stream-fed moat’, with no sign of a bailey beside it.[[cite:cb28-gh-dixton]] The water that filled the moat came from a little stream, and the Wye itself flows close by.[[cite:cb28-gh-dixton,cb28-coxe-dixton]]",
        "Cadw counts the mound of national importance. It is well preserved, it is an important relic of the medieval landscape, and Cadw expects the ground in and around it to hold the remains of its buildings and the layers of its use.[[cite:cb28-cadw-dixton]]",
        "## What the Pottery Tells",
        "Digging at Dixton began early. An excavation in 1849 brought up material of the eleventh and twelfth centuries.[[cite:cb28-gh-dixton]] In more recent years, cattle treading the outer bank wore away the turf, and in those scars more pottery came to light. The medieval sherds point to people living on the site in the late eleventh and early twelfth centuries.[[cite:cb28-gh-dixton,cb28-cadw-dixton]]",
        "The Roman sherds from the same place were mostly of the middle and later second century AD, with one older piece among them.[[cite:cb28-gh-dixton]] So the meadow by the church was in use long before any castle was raised there.[[cite:cb28-cadw-dixton,cb28-gh-dixton]]",
        "Gatehouse, the national gazetteer of castles, reads the evidence this way: the pottery of the eleventh and twelfth centuries may show that the site began as a motte, a castle mound, which was later turned into a moated site, a house platform inside a wet ditch.[[cite:cb28-gh-dixton]]",
        "## Roman Neighbours at Hadnock",
        "The Roman finds are not alone. A little way up the valley, at Little Hadnock in Dixton Newtown, the plough once brought up a massive Roman sill stone, the threshold of a great doorway.[[cite:cb28-cadw-hadnock]] Trial trenches then found the foundations of a building, with a doorway flanked by a wall that carried the bases of a colonnade.[[cite:cb28-cadw-hadnock]]",
        "Roman pottery confirms its date, between about AD 70 and 410, and Cadw judges it to have been a rural villa of high status. Nothing of it shows above the ploughed field today.[[cite:cb28-cadw-hadnock]] The second-century sherds in the banks of Dixton Motte belong to the same Roman countryside along the Wye.[[cite:cb28-cadw-dixton,cb28-cadw-hadnock]]",
        "## Llandidiwg in the Book of Llandaff",
        "Dixton has a Welsh name, Llandidiwg, and the Book of Llandaff carries its story back to the age of the kings of Gwent. The index of the Book, made by J. Gwenogvryn Evans and John Rhys in 1893, names ‘Hennlann Titiuc’, the old church of Tydiwg, and identifies it as Dixton in Monmouthshire.[[cite:cb28-evans-titiuc]]",
        "One of the grants in the Book is headed ‘The Church of Tituuc, on the banks of the Wye’. It tells that King Ithael gave the mansion of Henllan on the banks of the Wye, with four modii of land around it, to God and to St Dyfrig, St Teilo and St Euddogwy, into the hand of Bishop Berthgwyn.[[cite:cb28-llandav-tituuc]]",
        "The gift came with all its freedom: common rights in field and water, in wood and pasture, and its weirs for fishing, free of any payment to anyone except the church of Llandaff. ‘King Ithael and his son Meurig gave that alms … for the soul of his son Athrwys’, and the bounds ran between the two brooks called Irgudin as far as the Wye.[[cite:cb28-llandav-tituuc]]",
        "The witnesses were Bishop Berthgwyn and his clergy, and of the laity King Ithael himself.[[cite:cb28-llandav-tituuc]] So the church beside the mound stood on land that a king of Gwent gave to the saints of Llandaff, long before any Norman came to the Wye.[[cite:cb28-llandav-tituuc,cb28-evans-titiuc]]",
        "## The Normans at Monmouth",
        "After 1066 the Normans came quickly to this corner of Wales. William fitz Osbern, Earl of Hereford, guarded his earldom by building strong castles along the border, at Wigmore, Clifford, Ewias Harold, Monmouth and Chepstow, each the centre of a Norman settlement.[[cite:cb28-lloyd2-monmouth]] From his two bases at Monmouth and Chepstow he pushed on as far as the Usk.[[cite:cb28-lloyd2-monmouth]]",
        "In the angle where the Monnow meets the Wye, a Norman settlement took root around Earl William’s castle of Monmouth. After 1075 the king gave it into the charge of the Breton Wihenoc, who became a monk and passed it to his brother’s son, William fitz Baderon, the ancestor of the later lords of Monmouth.[[cite:cb28-lloyd2-monmouth]] The Book of Llandaff itself tells this early history of Monmouth and its castle.[[cite:cb28-lloyd2-monmouth]]",
        "Dixton lies just up the Wye from that castle. The pottery of the late eleventh and early twelfth centuries from the mound belongs to exactly these years, when the lords of Monmouth were settling the land around their new town.[[cite:cb28-gh-dixton,cb28-lloyd2-monmouth]] No record names the man who raised the mound, and Cadw dates it only broadly, to the Middle Ages between 1066 and 1540.[[cite:cb28-cadw-dixton]]",
        "## The Church by the River",
        "Dixton church kept an old link across the border. When William Coxe wrote his Historical Tour in Monmouthshire, published in 1801, he noted that the whole county lay in the diocese of Llandaff, except Dixton, Welsh Bicknor and St Mary’s church in Monmouth, which belonged to the diocese of Hereford.[[cite:cb28-coxe-dixton]]",
        "Coxe came down the Wye by boat towards Monmouth. He passed a chain of wooded heights from Hadnock to the Kymin and a run of rich meadows, ‘with the small but sequestered church of Dixon, standing near the margin of the river’.[[cite:cb28-coxe-dixton]]",
        "In the churchyard of St Peter’s still stands a medieval cross, about 4 metres west of the tower. Its base is a single step 1.35 metres square. On it sits an eight-sided socket stone with large pyramid stops at the corners, and the original eight-sided shaft survives to a height of 0.95 metres.[[cite:cb28-cadw-dixtoncross]] It was recorded in its present place in 1893 and was scheduled in 2002.[[cite:cb28-cadw-dixtoncross]]",
        "## Visiting Dixton",
        "The church, the cross and the mound lie together in the river meadows just outside Monmouth.[[cite:cb28-cadw-dixton,cb28-cadw-dixtoncross]] The mound is a scheduled monument, and Gatehouse reminds visitors that most such sites are on private land: ask the landowner’s leave, and never disturb a scheduled monument.[[cite:cb28-gh-dixton]]",
        "Three layers of history meet in this one meadow: a Roman countryside of the second century, a church given by a king of Gwent to the saints of Llandaff, and a mound of the first Norman years on the Wye.[[cite:cb28-cadw-dixton,cb28-llandav-tituuc,cb28-gh-dixton]]",
        "## More to Read",
        "-> place-monmouth-castle.html | Monmouth Castle",
        "-> town-monmouth.html | Monmouth",
        "-> person-teilo.html | Saint Teilo",
        "-> person-dyfrig.html | Saint Dyfrig",
        "-> kings-gwent.html | The kings of Gwent",
    ],
    cy=[
        "Twmpath castell isel yn ei ffos ei hun yn nolydd Gwy yw Tomen Llandidiwg, ychydig i’r gogledd-ddwyrain o Drefynwy ac yn agos at hen eglwys Llandidiwg (Dixton). Mae’n fach ac yn dawel, ond mae’n cadw stori hir. Dengys crochenwaith a gafwyd yn ei gloddiau fod pobl yn byw ar y twmpath ddiwedd yr unfed ganrif ar ddeg a dechrau’r ddeuddegfed, blynyddoedd cyntaf y cestyll Normanaidd ar ffin Gwent. Gyda hwnnw cafwyd darnau Rhufeinig o’r ail ganrif OC.[[cite:cb28-cadw-dixton,cb28-gh-dixton]]",
        "|| Lleoliad | Yn nolydd Gwy ger eglwys Sant Pedr, Llandidiwg, yng nghymuned Trefynwy[[cite:cb28-cadw-dixton,cb28-cadw-dixtoncross]]",
        "|| Math | Mwnt isel iawn â ffos, neu lwyfan â ffos[[cite:cb28-cadw-dixton]]",
        "|| Maint | 40 metr o’r dwyrain i’r gorllewin wrth 18 metr o’r gogledd i’r de, 2 fetr o uchder[[cite:cb28-cadw-dixton]]",
        "|| Darganfyddiadau | Crochenwaith Rhufeinig o’r 2il ganrif OC; crochenwaith canoloesol o’r 11eg a’r 12fed ganrif[[cite:cb28-cadw-dixton,cb28-gh-dixton]]",
        "|| Gwarchodaeth | Heneb gofrestredig MM125[[cite:cb28-cadw-dixton]]",
        "## Twmpath yn y Dolydd",
        "Mae Cadw yn disgrifio’r safle fel mwnt isel iawn â ffos, neu lwyfan â ffos, o’r Oesoedd Canol. Twmpath hirgul isel ydyw, 40 metr o hyd o’r dwyrain i’r gorllewin a 18 metr o led, a 2 fetr o uchder, gydag ochrau serth a chopa crwn.[[cite:cb28-cadw-dixton]] Mae ffos 1.5 metr o ddyfnder yn rhedeg o’i amgylch yn gyfan. Ar y gogledd, y de a’r dwyrain mae’r ffos tua 3 metr o led, ond ar y gorllewin mae’n lledu i 12 metr, ac mae clawdd allanol bach ar hyd yr ochr ddeheuol.[[cite:cb28-cadw-dixton]]",
        "Mae cofnod y Comisiwn Brenhinol, Coflein, yn mesur y twmpath yn tua 30 wrth 40 metr, gyda ffos a chlawdd allanol.[[cite:cb28-gh-dixton]] Pan arolygodd yr archaeolegydd Neil Phillips ef eto, cafodd ‘dwmpath petryal isel â ffos fach yn cael ei bwydo gan nant o’i amgylch’, heb ôl beili wrth ei ymyl.[[cite:cb28-gh-dixton]] O nant fach y deuai’r dŵr a lenwai’r ffos, ac mae afon Gwy ei hun yn llifo gerllaw.[[cite:cb28-gh-dixton,cb28-coxe-dixton]]",
        "Mae Cadw yn cyfrif y twmpath o bwys cenedlaethol. Mae wedi’i gadw’n dda, mae’n grair pwysig o’r dirwedd ganoloesol, ac mae Cadw yn disgwyl i’r tir ynddo ac o’i gwmpas ddal olion ei adeiladau a haenau ei ddefnydd o hyd.[[cite:cb28-cadw-dixton]]",
        "## Yr Hyn a Ddywed y Crochenwaith",
        "Dechreuodd cloddio yn Llandidiwg yn gynnar. Cododd cloddiad yn 1849 ddeunydd o’r unfed ganrif ar ddeg a’r ddeuddegfed.[[cite:cb28-gh-dixton]] Mewn blynyddoedd mwy diweddar, treuliodd gwartheg y dywarchen wrth sathru’r clawdd allanol, ac yn y creithiau hynny daeth rhagor o grochenwaith i’r golwg. Mae’r darnau canoloesol yn dangos pobl yn byw ar y safle ddiwedd yr unfed ganrif ar ddeg a dechrau’r ddeuddegfed.[[cite:cb28-gh-dixton,cb28-cadw-dixton]]",
        "Roedd y darnau Rhufeinig o’r un man gan mwyaf o ganol a diwedd yr ail ganrif OC, gydag un darn hŷn yn eu plith.[[cite:cb28-gh-dixton]] Felly roedd y ddôl wrth yr eglwys yn cael ei defnyddio ymhell cyn codi unrhyw gastell yno.[[cite:cb28-cadw-dixton,cb28-gh-dixton]]",
        "Mae Gatehouse, gasetïr cenedlaethol y cestyll, yn darllen y dystiolaeth fel hyn: gall crochenwaith yr unfed ganrif ar ddeg a’r ddeuddegfed ddangos i’r safle ddechrau fel mwnt, twmpath castell, a drowyd wedyn yn safle â ffos, llwyfan tŷ o fewn ffos wlyb.[[cite:cb28-gh-dixton]]",
        "## Cymdogion Rhufeinig yn Hadnock",
        "Nid yw’r darganfyddiadau Rhufeinig ar eu pen eu hunain. Ychydig i fyny’r dyffryn, yn Little Hadnock yn Dixton Newtown, cododd yr aradr unwaith garreg sil Rufeinig enfawr, trothwy drws mawr.[[cite:cb28-cadw-hadnock]] Yna cafodd ffosydd prawf seiliau adeilad, gyda drws a mur bob ochr iddo a ddaliai seiliau colofnres.[[cite:cb28-cadw-hadnock]]",
        "Mae crochenwaith Rhufeinig yn cadarnhau ei ddyddiad, rhwng tua 70 a 410 OC, ac mae Cadw yn barnu mai fila wledig o statws uchel ydoedd. Nid oes dim ohoni i’w weld uwchben y cae aredig heddiw.[[cite:cb28-cadw-hadnock]] Mae darnau’r ail ganrif yng nghloddiau Tomen Llandidiwg yn perthyn i’r un cefn gwlad Rhufeinig ar hyd afon Gwy.[[cite:cb28-cadw-dixton,cb28-cadw-hadnock]]",
        "## Llandidiwg yn Llyfr Llandaf",
        "Mae gan Dixton enw Cymraeg, Llandidiwg, ac mae Llyfr Llandaf yn mynd â’i stori’n ôl i oes brenhinoedd Gwent. Mae mynegai’r Llyfr, a wnaed gan J. Gwenogvryn Evans a John Rhys yn 1893, yn enwi ‘Hennlann Titiuc’, hen eglwys Tydiwg, ac yn ei uniaethu â Dixton yn sir Fynwy.[[cite:cb28-evans-titiuc]]",
        "Pennawd un o’r grantiau yn y Llyfr yw ‘Eglwys Tituuc, ar lan Gwy’. Mae’n adrodd i’r Brenin Ithael roi plas Henllan ar lan Gwy, gyda phedwar modius o dir o’i gwmpas, i Dduw ac i Sant Dyfrig, Sant Teilo a Sant Euddogwy, i law’r Esgob Berthgwyn.[[cite:cb28-llandav-tituuc]]",
        "Daeth y rhodd gyda’i holl ryddid: hawliau comin mewn maes a dŵr, mewn coed a phorfa, a’i goredau pysgota, yn rhydd o unrhyw daliad i neb ond eglwys Llandaf. ‘Rhoddodd y Brenin Ithael a’i fab Meurig y rhodd honno … er enaid ei fab Athrwys’, ac roedd y ffiniau rhwng y ddwy nant a elwid Irgudin hyd afon Gwy.[[cite:cb28-llandav-tituuc]]",
        "Y tystion oedd yr Esgob Berthgwyn a’i glerigwyr, ac o’r lleygwyr y Brenin Ithael ei hun.[[cite:cb28-llandav-tituuc]] Felly safai’r eglwys wrth y twmpath ar dir a roddodd un o frenhinoedd Gwent i saint Llandaf, ymhell cyn i’r un Norman ddod at afon Gwy.[[cite:cb28-llandav-tituuc,cb28-evans-titiuc]]",
        "## Y Normaniaid yn Nhrefynwy",
        "Wedi 1066 daeth y Normaniaid yn gyflym i’r gornel hon o Gymru. Gwarchododd William fitz Osbern, Iarll Henffordd, ei iarllaeth drwy godi cestyll cryfion ar hyd y ffin, yn Wigmore, Clifford, Ewias Harold, Trefynwy a Chas-gwent, pob un yn ganolfan i anheddiad Normanaidd.[[cite:cb28-lloyd2-monmouth]] O’i ddwy ganolfan yn Nhrefynwy a Chas-gwent gwthiodd ymlaen hyd afon Wysg.[[cite:cb28-lloyd2-monmouth]]",
        "Yn yr ongl lle mae Mynwy yn cwrdd â Gwy, gwreiddiodd anheddiad Normanaidd o gwmpas castell yr Iarll William yn Nhrefynwy. Wedi 1075 rhoddodd y brenin ef yng ngofal y Llydawr Wihenoc, a aeth yn fynach a’i drosglwyddo i fab ei frawd, William fitz Baderon, cyndad arglwyddi diweddarach Trefynwy.[[cite:cb28-lloyd2-monmouth]] Mae Llyfr Llandaf ei hun yn adrodd hanes cynnar Trefynwy a’i chastell.[[cite:cb28-lloyd2-monmouth]]",
        "Saif Llandidiwg ychydig i fyny afon Gwy o’r castell hwnnw. Mae crochenwaith diwedd yr unfed ganrif ar ddeg a dechrau’r ddeuddegfed o’r twmpath yn perthyn i’r union flynyddoedd hyn, pan oedd arglwyddi Trefynwy yn gwladychu’r tir o gwmpas eu tref newydd.[[cite:cb28-gh-dixton,cb28-lloyd2-monmouth]] Nid oes cofnod yn enwi’r gŵr a gododd y twmpath, a dim ond yn fras y mae Cadw yn ei ddyddio, i’r Oesoedd Canol rhwng 1066 a 1540.[[cite:cb28-cadw-dixton]]",
        "## Yr Eglwys wrth yr Afon",
        "Cadwodd eglwys Llandidiwg hen gyswllt dros y ffin. Pan ysgrifennodd William Coxe ei Historical Tour in Monmouthshire, a gyhoeddwyd yn 1801, nododd fod y sir gyfan yn esgobaeth Llandaf, ac eithrio Llandidiwg, Welsh Bicknor ac eglwys y Santes Fair yn Nhrefynwy, a berthynai i esgobaeth Henffordd.[[cite:cb28-coxe-dixton]]",
        "Daeth Coxe i lawr afon Gwy mewn cwch tua Threfynwy. Aeth heibio i gadwyn o fryniau coediog o Hadnock i’r Kymin a rhes o ddolydd breision, ‘gydag eglwys fach ond ddiarffordd Dixon, yn sefyll ger ymyl yr afon’.[[cite:cb28-coxe-dixton]]",
        "Ym mynwent Sant Pedr mae croes ganoloesol yn sefyll o hyd, tua 4 metr i’r gorllewin o’r tŵr. Un gris 1.35 metr wrth 1.35 metr yw ei sylfaen. Arni mae carreg soced wythochrog gyda phennau pyramid mawr ar y corneli, ac mae’r siafft wythochrog wreiddiol yn goroesi i uchder o 0.95 metr.[[cite:cb28-cadw-dixtoncross]] Fe’i cofnodwyd yn ei lle presennol yn 1893 ac fe’i cofrestrwyd yn 2002.[[cite:cb28-cadw-dixtoncross]]",
        "## Ymweld â Llandidiwg",
        "Mae’r eglwys, y groes a’r twmpath gyda’i gilydd yn nolydd yr afon ychydig y tu allan i Drefynwy.[[cite:cb28-cadw-dixton,cb28-cadw-dixtoncross]] Heneb gofrestredig yw’r twmpath, ac mae Gatehouse yn atgoffa ymwelwyr fod y rhan fwyaf o safleoedd o’r fath ar dir preifat: gofynnwch ganiatâd y tirfeddiannwr, a pheidiwch byth ag aflonyddu ar heneb gofrestredig.[[cite:cb28-gh-dixton]]",
        "Mae tair haen o hanes yn cwrdd yn y ddôl hon: cefn gwlad Rhufeinig yr ail ganrif, eglwys a roddodd un o frenhinoedd Gwent i saint Llandaf, a thwmpath o flynyddoedd cyntaf y Normaniaid ar afon Gwy.[[cite:cb28-cadw-dixton,cb28-llandav-tituuc,cb28-gh-dixton]]",
        "## Rhagor i’w Ddarllen",
        "-> place-monmouth-castle.html | Castell Trefynwy",
        "-> town-monmouth.html | Trefynwy",
        "-> person-teilo.html | Sant Teilo",
        "-> person-dyfrig.html | Sant Dyfrig",
        "-> kings-gwent.html | Brenhinoedd Gwent",
    ],
)


# =====================================================================
LONG["domen-castell-welshpool"] = dict(
    en=[
        "Domen Castell is the castle mound beside the old railway station in Welshpool, with a bowling green in its bailey. Cadw names it a strong contender for the castle that Cadwgan ap Bleddyn, king of Powys, was planning at Welshpool when he was killed there in 1111, and so ‘potentially the first documented native Welsh castle’.[[cite:cb28-cadw-domencastell,d1r-cadwgan-dwb]]",
        "|| Stands | On low ground east of the old town of Welshpool, by the former railway sidings[[cite:cb28-cadw-domencastell,cb28-rcmont-welshpool]]",
        "|| Kind | A motte and bailey castle, its bailey now a crown bowling green[[cite:cb28-cadw-domencastell]]",
        "|| Size | Motte about 6 metres high; oval bailey about 60 by 44 metres[[cite:cb28-cadw-domencastell,cb28-gh-domencastell]]",
        "|| First named | Probably 1111, Cadwgan ap Bleddyn at Trallwng Llywelyn[[cite:cb28-cadw-domencastell,cb28-brut-cadwgan]]",
        "|| Protected | Scheduled monument MG019[[cite:cb28-cadw-domencastell]]",
        "## A Mound by the Station",
        "The castle stands on low ground that was once naturally boggy, to the east of the later planned borough of Welshpool.[[cite:cb28-cadw-domencastell]] Its motte is a steep-sided mound about 6 metres high, which once carried a timber tower or a palisade. Beside it to the north is the raised oval bailey, which would have been fenced with timber too and would have held the halls, workshops and stores of the garrison or household.[[cite:cb28-cadw-domencastell]]",
        "The Royal Commission’s record, Coflein, measures the bailey at about 60 metres from east to west by 44 metres, with a bank up to 2 metres high, and the motte on its south side at about 25 to 30 metres across and 6.1 metres high.[[cite:cb28-gh-domencastell]] A great ditch once ran round both. It survives on three sides of the bailey, but it was filled in towards the old railway sidings on the west and south.[[cite:cb28-cadw-domencastell]]",
        "The railway took its own bite. The tail of the motte was cut back on the south and east for a railway siding.[[cite:cb28-gh-domencastell]] When the Royal Commission’s men visited on 29 July 1909, they found ‘the remains of what must have been a good example of the mound-and-bailey castle, a few yards from the railway station’, with the outer ditch almost gone and the ditch round the mound filled in.[[cite:cb28-rcmont-welshpool]]",
        "## Trallwng Llywelyn",
        "The Welsh name of the town is Y Trallwng. J. E. Lloyd explained that on the hillside near the English settlement of Pool there was a Welsh church foundation, ‘known to the natives as Trallwng Llywelyn, or Llywelyn’s Bog’.[[cite:cb28-lloyd1-trallwng]] Pool was called Welsh Pool to tell it apart from Poole in Dorset.[[cite:cb28-lloyd1-trallwng]]",
        "Welshpool stood among a string of small commotes along the Severn: Deuddwr, Ystrad Marchell and Llannerch Hudol. Their people kept the fords of the river and faced the Mercian villages on the Long Mountain.[[cite:cb28-lloyd1-trallwng]] The ancient royal seat of southern Powys lay further west at Mathrafal, above Meifod, in the heart of the land.[[cite:cb28-lloyd1-trallwng]]",
        "## Cadwgan ap Bleddyn",
        "Cadwgan ap Bleddyn was the second son of Bleddyn ap Cynfyn, king of Powys. He beat the Normans at Coed Yspwys in 1094, and he stood with Gruffudd ap Cynan in the defence of Anglesey in 1098.[[cite:d1r-cadwgan-dwb]] In 1111, when his brother Iorwerth was killed, King Henry gave southern Powys back to him.[[cite:d1r-cadwgan-dwb,cb28-brut-cadwgan]]",
        "Brut y Tywysogion tells what followed. ‘And Cadwgan, without intending to injure any one, as was his disposition, came to Trallwng Llywelyn, with the design of staying there, and dwelling where it was convenient.’[[cite:cb28-brut-cadwgan]] His nephew Madog ap Rhiryd sent spies to find him and came upon him with his men. Cadwgan, ‘not imagining any mischief’, was found alone and was killed.[[cite:cb28-brut-cadwgan,d1r-cadwgan-dwb]]",
        "The Dictionary of Welsh Biography says that he was killed at Welshpool while he was planning a castle there.[[cite:d1r-cadwgan-dwb]] J. E. Lloyd places the killing ‘at Trallwng Llywelyn, the modern Welshpool’. Cadwgan’s son Owain came home from Ireland and held the rest of his father’s lands until his own death in 1116.[[cite:cb28-lloyd2-cadwgan]]",
        "## The First Castle of Welshpool",
        "For a long time it was thought that the early castle of Welshpool stood where Powis Castle stands. Lloyd showed that this old belief ‘appears to be without foundation’, for Y Castell Coch lies not in the old townships of Pool but in the township of Trallwm Gollen.[[cite:cb28-lloyd2-1196]] Coflein suggests that Domen Castell may have been the forerunner of Powis Castle.[[cite:cb28-gh-domencastell]]",
        "Two old records point to the mound. An inquisition of 1299 says that service was due ‘ad motam de Pola’, to the motte of Pool. A map of 1629 calls the site ‘Domine [Domen] Castell’.[[cite:cb28-rcmont-welshpool]] Cadw names Domen Castell as the strong contender for the castle of Cadwgan recorded by the Brut in 1111.[[cite:cb28-cadw-domencastell]]",
        "Welshpool had other mounds too. In Powis Castle Park, about 300 yards west of the stone castle, stands the Lady’s Mount, a second mound-and-bailey, which the Royal Commission described in 1910 as almost certainly the seat of the Welsh princes of Powys in the twelfth century.[[cite:cb28-rcmont-welshpool]] A third mound stood near the station, but it was removed before 1910 and its ground is now built over.[[cite:cb28-gh-stationmound]] Of the three, only Domen Castell still shows its motte and its bailey side by side in the heart of the town.[[cite:cb28-cadw-domencastell,cb28-gh-domencastell]]",
        "## Gwenwynwyn’s Castle and the Siege of 1196",
        "Eighty-five years later the castle of Welshpool was the stronghold of Gwenwynwyn, son of Owain Cyfeiliog. He followed his father as lord of southern Powys about 1195, and the land he ruled came to be called Powys Wenwynwyn after him.[[cite:pm-gwenwynwyn-dwb,cb28-lloyd2-1196]] Gwenwynwyn struck at the English border so hard that in September 1196 the justiciar, Archbishop Hubert, came against him in person.[[cite:cb28-lloyd2-1196]]",
        "A large army laid siege to ‘Gwenwynwyn’s castle of Trallwng, known to the English as Pool’. It failed to climb the walls and got in only by undermining them, and the justiciar let the garrison march out with the honours of war.[[cite:cb28-lloyd2-1196]] Before the end of the year Gwenwynwyn had his castle back, and in his turn he let the English garrison leave unharmed in battle array.[[cite:cb28-lloyd2-1196]]",
        "Since the early castle of Trallwng was not on the site of Powis Castle, Domen Castell is the likeliest place for this siege.[[cite:cb28-lloyd2-1196,cb28-cadw-domencastell,cb28-gh-domencastell]] Gwenwynwyn went on to make the boldest bid for the leadership of Wales ever made by a prince of the royal house of Powys.[[cite:pm-gwenwynwyn-dwb]]",
        "## Bailey into Bowling Green",
        "In the early nineteenth century the earthworks were turned into the Victoria Crown Bowling Green.[[cite:cb28-cadw-domencastell]] The interior of the bailey was levelled for the green, and a raised, flat-topped walk round it may still hold the old bailey rampart. Conifers and limes were planted along it, with three sets of matching steps.[[cite:cb28-cadw-domencastell]]",
        "A brick clubhouse and gate passage of the mid to later nineteenth century rest on the rough stone walls of an older basement. There are signs that the motte too was landscaped, with a pavilion on its summit reached by steps or a spiral path.[[cite:cb28-cadw-domencastell]] A stone wall runs round the whole site, with its original wrought-iron gates still in place to the north-west.[[cite:cb28-cadw-domencastell]]",
        "In 1909 the land belonged to the Earl of Powis, and the Welshpool Bowling Club held it on lease.[[cite:cb28-rcmont-welshpool]] Cadw counts the green, the clubhouse and their planting as one of the earliest and most complete bowling greens of their kind in Wales.[[cite:cb28-cadw-domencastell]]",
        "## What the Digging Found",
        "When the retaining wall on the eastern side was replaced for the Welshpool relief road, archaeologists of the Clwyd-Powys Archaeological Trust watched the work. Behind the wall they found nineteenth-century infill lying over the clay bank of the medieval bailey, and its profile was steeper than the bank seen today.[[cite:cb28-gh-domencastell]]",
        "So under the bowling club’s lawn the bank of the castle of the princes of Powys still survives.[[cite:cb28-gh-domencastell,cb28-cadw-domencastell]] Cadw values the site both for what it can teach about early earth-and-timber castles and for its place in the story of Wales.[[cite:cb28-cadw-domencastell]]",
        "## More to Read",
        "-> place-powis.html | Powis Castle",
        "-> place-mathrafal.html | Mathrafal",
        "-> town-welshpool.html | Welshpool",
        "-> person-cadwgan-ap-bleddyn.html | Cadwgan ap Bleddyn",
        "-> person-gwenwynwyn.html | Gwenwynwyn",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> kings-powys.html | The kings of Powys",
    ],
    cy=[
        "Domen Castell yw’r twmpath castell wrth hen orsaf y rheilffordd yn y Trallwng, gyda lawnt fowlio yn ei feili. Mae Cadw yn ei enwi’n ymgeisydd cryf am y castell yr oedd Cadwgan ap Bleddyn, brenin Powys, yn ei gynllunio yn y Trallwng pan laddwyd ef yno yn 1111, ac felly ‘y castell Cymreig brodorol cyntaf a gofnodwyd, o bosibl’.[[cite:cb28-cadw-domencastell,d1r-cadwgan-dwb]]",
        "|| Lleoliad | Ar dir isel i’r dwyrain o hen dref y Trallwng, wrth hen seidins y rheilffordd[[cite:cb28-cadw-domencastell,cb28-rcmont-welshpool]]",
        "|| Math | Castell mwnt a beili, a’i feili’n lawnt fowlio goron bellach[[cite:cb28-cadw-domencastell]]",
        "|| Maint | Mwnt tua 6 metr o uchder; beili hirgrwn tua 60 wrth 44 metr[[cite:cb28-cadw-domencastell,cb28-gh-domencastell]]",
        "|| Enwi cyntaf | 1111 yn ôl pob tebyg, Cadwgan ap Bleddyn yn Nhrallwng Llywelyn[[cite:cb28-cadw-domencastell,cb28-brut-cadwgan]]",
        "|| Gwarchodaeth | Heneb gofrestredig MG019[[cite:cb28-cadw-domencastell]]",
        "## Twmpath wrth yr Orsaf",
        "Saif y castell ar dir isel a fu unwaith yn gorsiog wrth natur, i’r dwyrain o fwrdeistref gynlluniedig ddiweddarach y Trallwng.[[cite:cb28-cadw-domencastell]] Twmpath serth tua 6 metr o uchder yw ei fwnt, a fu unwaith yn dal tŵr pren neu balis. Wrth ei ymyl i’r gogledd mae’r beili hirgrwn uchel, a fyddai hefyd wedi’i amgáu â phren ac wedi dal neuaddau, gweithdai a storfeydd y gwarchodlu neu’r teulu.[[cite:cb28-cadw-domencastell]]",
        "Mae cofnod y Comisiwn Brenhinol, Coflein, yn mesur y beili’n tua 60 metr o’r dwyrain i’r gorllewin wrth 44 metr, gyda chlawdd hyd at 2 fetr o uchder, a’r mwnt ar ei ochr ddeheuol yn tua 25 i 30 metr ar draws a 6.1 metr o uchder.[[cite:cb28-gh-domencastell]] Rhedai ffos fawr unwaith o gwmpas y ddau. Mae’n goroesi ar dair ochr i’r beili, ond fe’i llenwyd tua hen seidins y rheilffordd ar y gorllewin a’r de.[[cite:cb28-cadw-domencastell]]",
        "Cymerodd y rheilffordd ei thamaid ei hun. Torrwyd cynffon y mwnt yn ôl ar y de a’r dwyrain ar gyfer seidin rheilffordd.[[cite:cb28-gh-domencastell]] Pan ymwelodd gwŷr y Comisiwn Brenhinol ar 29 Gorffennaf 1909, cawsant ‘olion yr hyn a fu’n enghraifft dda o gastell mwnt a beili, ychydig lathenni o orsaf y rheilffordd’, gyda’r ffos allanol bron wedi diflannu a’r ffos o gwmpas y mwnt wedi’i llenwi.[[cite:cb28-rcmont-welshpool]]",
        "## Trallwng Llywelyn",
        "Enw Cymraeg y dref yw Y Trallwng. Esboniodd J. E. Lloyd fod sefydliad eglwysig Cymreig ar y llethr ger anheddiad Seisnig Pool, ‘a adwaenid gan y brodorion fel Trallwng Llywelyn, neu Gors Llywelyn’.[[cite:cb28-lloyd1-trallwng]] Gelwid Pool yn Welsh Pool i’w wahaniaethu oddi wrth Poole yn Dorset.[[cite:cb28-lloyd1-trallwng]]",
        "Safai’r Trallwng ymhlith rhes o gymydau bach ar hyd Hafren: Deuddwr, Ystrad Marchell a Llannerch Hudol. Cadwai eu pobl rydau’r afon ac wynebent bentrefi Mersia ar y Cefn Digoll.[[cite:cb28-lloyd1-trallwng]] Roedd hen sedd frenhinol de Powys ymhellach i’r gorllewin ym Mathrafal, uwchben Meifod, yng nghalon y wlad.[[cite:cb28-lloyd1-trallwng]]",
        "## Cadwgan ap Bleddyn",
        "Cadwgan ap Bleddyn oedd ail fab Bleddyn ap Cynfyn, brenin Powys. Trechodd y Normaniaid yng Nghoed Yspwys yn 1094, a safodd gyda Gruffudd ap Cynan i amddiffyn Môn yn 1098.[[cite:d1r-cadwgan-dwb]] Yn 1111, pan laddwyd ei frawd Iorwerth, rhoddodd y Brenin Harri dde Powys yn ôl iddo.[[cite:d1r-cadwgan-dwb,cb28-brut-cadwgan]]",
        "Mae Brut y Tywysogion yn adrodd yr hyn a ddilynodd. ‘A Chadwgan, heb fwriadu niwed i neb, fel yr oedd ei natur, a ddaeth i Drallwng Llywelyn, gyda’r bwriad o aros yno, a thrigo lle byddai’n gyfleus.’[[cite:cb28-brut-cadwgan]] Anfonodd ei nai Madog ap Rhiryd ysbïwyr i’w gael a daeth ar ei warthaf gyda’i wŷr. Cafwyd Cadwgan, ‘heb dybio dim drwg’, ar ei ben ei hun, a lladdwyd ef.[[cite:cb28-brut-cadwgan,d1r-cadwgan-dwb]]",
        "Dywed y Bywgraffiadur Cymreig iddo gael ei ladd yn y Trallwng tra oedd yn cynllunio castell yno.[[cite:d1r-cadwgan-dwb]] Mae J. E. Lloyd yn gosod y lladd ‘yn Nhrallwng Llywelyn, y Trallwng heddiw’. Daeth Owain fab Cadwgan adref o Iwerddon a dal gweddill tiroedd ei dad hyd ei farw ei hun yn 1116.[[cite:cb28-lloyd2-cadwgan]]",
        "## Castell Cyntaf y Trallwng",
        "Am amser hir credid mai ar safle Castell Powys y safai castell cynnar y Trallwng. Dangosodd Lloyd fod yr hen gred hon ‘fel pe bai heb sail’, gan nad yn hen drefgorddau Pool y mae’r Castell Coch ond yn nhrefgordd Trallwm Gollen.[[cite:cb28-lloyd2-1196]] Mae Coflein yn awgrymu efallai mai Domen Castell oedd rhagflaenydd Castell Powys.[[cite:cb28-gh-domencastell]]",
        "Mae dau hen gofnod yn pwyntio at y twmpath. Dywed ymchwiliad o 1299 fod gwasanaeth yn ddyledus ‘ad motam de Pola’, i fwnt Pool. Mae map o 1629 yn galw’r safle’n ‘Domine [Domen] Castell’.[[cite:cb28-rcmont-welshpool]] Mae Cadw yn enwi Domen Castell fel yr ymgeisydd cryf am gastell Cadwgan a gofnodir gan y Brut yn 1111.[[cite:cb28-cadw-domencastell]]",
        "Roedd twmpathau eraill yn y Trallwng hefyd. Ym Mharc Castell Powys, tua 300 llath i’r gorllewin o’r castell carreg, saif Twmpath yr Arglwyddes, ail fwnt a beili, a ddisgrifiodd y Comisiwn Brenhinol yn 1910 fel sedd tywysogion Cymreig Powys yn y ddeuddegfed ganrif, bron yn sicr.[[cite:cb28-rcmont-welshpool]] Safai trydydd twmpath ger yr orsaf, ond fe’i symudwyd cyn 1910 ac mae adeiladau ar ei dir bellach.[[cite:cb28-gh-stationmound]] O’r tri, dim ond Domen Castell sy’n dal i ddangos ei fwnt a’i feili ochr yn ochr yng nghanol y dref.[[cite:cb28-cadw-domencastell,cb28-gh-domencastell]]",
        "## Castell Gwenwynwyn a Gwarchae 1196",
        "Bum mlynedd a phedwar ugain yn ddiweddarach castell y Trallwng oedd cadarnle Gwenwynwyn, mab Owain Cyfeiliog. Dilynodd ei dad yn arglwydd de Powys tua 1195, ac fe alwyd y wlad a reolai yn Bowys Wenwynwyn ar ei ôl.[[cite:pm-gwenwynwyn-dwb,cb28-lloyd2-1196]] Trawodd Gwenwynwyn mor galed ar y ffin Seisnig nes i’r ustus, yr Archesgob Hubert, ddod yn ei erbyn ei hun ym Medi 1196.[[cite:cb28-lloyd2-1196]]",
        "Gwarchaeodd byddin fawr ar ‘gastell Gwenwynwyn yn y Trallwng, a elwid Pool gan y Saeson’. Methodd ddringo’r muriau a mynd i mewn yn unig drwy eu tanseilio, a gadawodd yr ustus i’r gwarchodlu ymadael ag anrhydeddau rhyfel.[[cite:cb28-lloyd2-1196]] Cyn diwedd y flwyddyn roedd Gwenwynwyn wedi adennill ei gastell, ac yn ei dro gadawodd i’r gwarchodlu Seisnig ymadael yn ddianaf yn rhengoedd brwydr.[[cite:cb28-lloyd2-1196]]",
        "Gan nad ar safle Castell Powys y safai castell cynnar y Trallwng, Domen Castell yw’r lle mwyaf tebygol i’r gwarchae hwn.[[cite:cb28-lloyd2-1196,cb28-cadw-domencastell,cb28-gh-domencastell]] Aeth Gwenwynwyn ymlaen i wneud y cais mwyaf beiddgar am arweinyddiaeth Cymru a wnaed erioed gan dywysog o dŷ brenhinol Powys.[[cite:pm-gwenwynwyn-dwb]]",
        "## Beili yn Lawnt Fowlio",
        "Ddechrau’r bedwaredd ganrif ar bymtheg trowyd y gwrthgloddiau’n Lawnt Fowlio Goron Victoria.[[cite:cb28-cadw-domencastell]] Lefelwyd tu mewn y beili ar gyfer y lawnt, ac efallai fod llwybr uchel, gwastad o’i gwmpas yn dal hen ragfur y beili. Plannwyd conwydd a phisgwydd ar ei hyd, gyda thair set o risiau cyfatebol.[[cite:cb28-cadw-domencastell]]",
        "Mae clwb brics a phorth o ganol i ddiwedd y bedwaredd ganrif ar bymtheg yn gorffwys ar furiau carreg garw islawr hŷn. Mae arwyddion i’r mwnt hefyd gael ei dirlunio, gyda phafiliwn ar ei gopa a grisiau neu lwybr troellog ato.[[cite:cb28-cadw-domencastell]] Mae mur carreg yn rhedeg o gwmpas y safle cyfan, gyda’i gatiau haearn gyr gwreiddiol yn eu lle o hyd i’r gogledd-orllewin.[[cite:cb28-cadw-domencastell]]",
        "Yn 1909 roedd y tir yn eiddo i Iarll Powys, a Chlwb Bowlio’r Trallwng yn ei ddal ar brydles.[[cite:cb28-rcmont-welshpool]] Mae Cadw yn cyfrif y lawnt, y clwb a’u plannu yn un o’r lawntiau bowlio cynharaf a mwyaf cyflawn o’u bath yng Nghymru.[[cite:cb28-cadw-domencastell]]",
        "## Yr Hyn a Gafwyd wrth Gloddio",
        "Pan amnewidiwyd y mur cynnal ar yr ochr ddwyreiniol ar gyfer ffordd liniaru’r Trallwng, gwyliodd archaeolegwyr Ymddiriedolaeth Archaeolegol Clwyd-Powys y gwaith. Y tu ôl i’r mur cawsant fewnlenwad o’r bedwaredd ganrif ar bymtheg yn gorwedd dros glawdd clai’r beili canoloesol, a’i broffil yn fwy serth na’r clawdd a welir heddiw.[[cite:cb28-gh-domencastell]]",
        "Felly o dan lawnt y clwb bowlio mae clawdd castell tywysogion Powys yn goroesi o hyd.[[cite:cb28-gh-domencastell,cb28-cadw-domencastell]] Mae Cadw yn gwerthfawrogi’r safle am yr hyn y gall ei ddysgu am gestyll pridd a phren cynnar ac am ei le yn stori Cymru.[[cite:cb28-cadw-domencastell]]",
        "## Rhagor i’w Ddarllen",
        "-> place-powis.html | Castell Powys",
        "-> place-mathrafal.html | Mathrafal",
        "-> town-welshpool.html | Y Trallwng",
        "-> person-cadwgan-ap-bleddyn.html | Cadwgan ap Bleddyn",
        "-> person-gwenwynwyn.html | Gwenwynwyn",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> kings-powys.html | Brenhinoedd Powys",
    ],
)


# =====================================================================
LONG["domen-fawr-tafolwern"] = dict(
    en=[
        "Domen Fawr, the great mound at Tafolwern near Llanbrynmair, was the castle of Owain Cyfeiliog, prince and poet of Powys, who died in 1197. It stands where the Iaen meets the Twymyn, and it was the chief stronghold of the commote of Cyfeiliog. Princes of Gwynedd, Powys and Deheubarth all fought for it, and it was handed from hand to hand for almost a hundred years.[[cite:cb28-cadw-domenfawr,cb28-rcmont-tafolwern,cb28-gh-domenfawr]]",
        "|| Stands | Where the Iaen and the Twymyn meet, at Tafolwern, in the community of Llanbrynmair[[cite:cb28-cadw-domenfawr,cb28-rcmont-tafolwern]]",
        "|| Kind | A motte and bailey castle[[cite:cb28-cadw-domenfawr]]",
        "|| Size | About 6 metres high, 40 metres across at the base, 19 metres across the top[[cite:cb28-cadw-domenfawr]]",
        "|| Held by | Owain Cyfeiliog; Owain Gwynedd; the Lord Rhys; Gwenwynwyn and his line[[cite:cb28-lloyd2-tafolwern,cb28-brut-tafolwern,cb28-gh-domenfawr]]",
        "|| Protected | Scheduled monument MG065[[cite:cb28-cadw-domenfawr]]",
        "## Between Two Rivers",
        "The mound fills the point of land where two streams, the Iaen and the Twymyn, flow together.[[cite:cb28-rcmont-tafolwern]] Cadw measures it at about 6 metres high, 40 metres across at its foot and 19 metres across its summit, with roads running round its base on the north-west and south-east.[[cite:cb28-cadw-domenfawr]] The Royal Commission, which visited on 20 September 1909, found the top flat and almost round, and the mound about 50 feet above the water on either side.[[cite:cb28-rcmont-tafolwern]]",
        "The bailey filled the little spit of land between the streams, to the north of the mound. A cottage was built inside it, Mill Cottage, and with the corn mill beside it the cottage has hidden the line of the old ditch.[[cite:cb28-rcmont-tafolwern,cb28-cadw-domenfawr]] The Clwyd-Powys Archaeological Trust gives the bailey as about 65 by 50 metres.[[cite:cb28-gh-domenfawr]]",
        "The Royal Commission judged the earthworks themselves modest, but the place strong by nature. It stands about a mile out from the hills behind, with water on two sides.[[cite:cb28-rcmont-tafolwern]] On the 6-inch Ordnance map it was marked simply as ‘Domen Fawr, tumulus’.[[cite:cb28-rcmont-tafolwern]]",
        "## The Commote of Cyfeiliog",
        "Cyfeiliog was the westernmost commote of Powys, and it just touched the sea at the head of the tidal Dyfi estuary. J. E. Lloyd wrote that its place on the borders of Gwynedd, Powys and Deheubarth made it the scene of many a conflict, ‘and often did war rage around the stronghold of the chief at Tafolwern’.[[cite:cb28-lloyd1-cyfeiliog]]",
        "The name itself has come down in several forms. Some annals write ‘Walwern’, the Red Book text of the chronicle has ‘daualuern’, which becomes Tafolwern today, and the poet Cynddelw wrote ‘dywalwern’.[[cite:cb28-lloyd2-tafolwern]]",
        "## Owain Cyfeiliog Receives His Land",
        "In 1149 Madog ap Maredudd, the last king of all Powys, built a castle at Oswestry ‘and gave Cyveiliog to his nephews, Owain and Meurug, the sons of Gruffudd, son of Maredudd’.[[cite:cb28-brut-tafolwern,cb28-lloyd2-tafolwern]] So Owain, son of Gruffudd ap Maredudd, became Owain Cyfeiliog, named after the commote he ruled.[[cite:dwb-owain-cyfeiliog,cb28-gh-domenfawr]]",
        "The Clwyd-Powys Archaeological Trust takes this grant of 1149 as the first mention of Tafolwern in history, and Owain is thought to have raised the mound.[[cite:cb28-gh-domenfawr]] Cadw calls Domen Fawr simply ‘the castle of the Welsh prince and poet Owain Cyfeiliog’.[[cite:cb28-cadw-domenfawr]]",
        "## Owain Gwynedd and Hywel ab Ieuaf, 1162",
        "When Madog died in 1160 his kin fell out among themselves, and in the confusion Cyfeiliog passed to Owain Gwynedd. By 1162 he held the commote and its castle of Tafolwern.[[cite:cb28-gh-domenfawr,cb28-lloyd2-tafolwern]] That year Hywel ab Ieuaf, lord of the neighbouring cantref of Arwystli, took the castle by surprise.[[cite:cb28-lloyd2-tafolwern,cb28-brut-tafolwern]]",
        "Brut y Tywysogion says that Owain Gwynedd fell into such grief ‘that neither the splendour of a kingdom, nor the consolation of any thing else, could assuage’ it. Then he led an army into Arwystli as far as Llandinam, where the men of Arwystli, about three hundred of them, gathered against him.[[cite:cb28-brut-tafolwern]]",
        "Owain beat Hywel in a pitched battle, drove him out of Tafolwern and fortified the castle again.[[cite:cb28-lloyd2-tafolwern]] Hywel kept his own lordship of Arwystli, and when he died in 1185 his son Owain o’r Brithdir followed him.[[cite:cb23-lloyd2-arwystli]]",
        "## The Lord Rhys at Tafolwern, 1167",
        "Five years later the great princes of the north and south joined forces. In 1167 Owain Gwynedd and his brother Cadwaladr, with Rhys ap Gruffudd of Deheubarth, ‘united against Owain Cyveiliog’ and took Caereinion from him.[[cite:cb28-brut-tafolwern]]",
        "Then they ‘won Tavalwern; and that was given to the lord Rhys, as it was said to have appertained to his dominion’.[[cite:cb28-brut-tafolwern]] For a time the castle at the meeting of the rivers was in the hands of the Lord Rhys, prince of Deheubarth.[[cite:cb28-brut-tafolwern,cb28-gh-domenfawr]]",
        "## The Prince Who Was a Poet",
        "Owain Cyfeiliog was more than a soldier. Gerald of Wales named him among three princes famed for justice, wisdom and moderation, and in 1165 he stood with Owain Gwynedd against Henry II.[[cite:dwb-owain-cyfeiliog]] In 1170 he founded the Cistercian abbey of Strata Marcella, Ystrad Marchell, by Welshpool.[[cite:dwb-owain-cyfeiliog]] On 22 July 1170 monks from Whitland settled there on land his bounty gave them.[[cite:cb28-lloyd2-stratamarcella]]",
        "He was also one of the poets of his age. J. E. Lloyd counts him, with Hywel ab Owain Gwynedd, among the princes who were true poets.[[cite:cb28-lloyd2-owainpoet]] His poem ‘Hirlas Owain’, the Drinking-horn of Owain, bids his cupbearer carry the royal horn to each brave comrade in turn: ‘The long, blue buffalo-horn of high privilege, set with old silver’. As each drinks, Owain tells of his deeds.[[cite:cb28-lloyd2-owainpoet]]",
        "About 1195 Owain laid down his rule and retired to Strata Marcella, the abbey of his own founding, where he died and was buried in 1197.[[cite:cb28-lloyd2-1196,dwb-owain-cyfeiliog]] His son Gwenwynwyn held Tafolwern after him, and the lands he ruled came to be called Powys Wenwynwyn.[[cite:cb28-gh-domenfawr,pm-gwenwynwyn-dwb]]",
        "Owain’s abbey reached back into his own commote. Strata Marcella was given lands in Penllyn, Edeirnion and Cyfeiliog, and in Cyfeiliog the monks kept the grange of Talerddig, ‘set in the midst of the broad grazing-grounds which lie around the head waters of the Severn’.[[cite:cb28-lloyd2-stratamarcella]] Talerddig lies in the parish of Llanbrynmair, a few miles up the valley from Tafolwern, and in 1849 Samuel Lewis still named the hamlet of Tir-y-mynach, the monks’ land, near Talerddig.[[cite:cb28-lewis-llanbrynmair]] The prince’s castle and the monks’ farm stood in the same upland country.[[cite:cb28-lloyd2-stratamarcella,cb28-cadw-domenfawr]]",
        "## The Last Record, 1244",
        "Tafolwern is last heard of in 1244. In the war of Dafydd ap Llywelyn that year, Cyfeiliog was invaded, and the royal letters name its castle ‘Walwar’, which Lloyd shows is Tafolwern.[[cite:cb28-lloyd2-tafolwern]] Owain’s grandson, Gruffudd ap Gwenwynwyn, was shut in there by a Welsh army, and John le Strange wrote to Henry III urging him to send help.[[cite:cb28-gh-domenfawr]] After that the old castle drops out of the records.[[cite:cb28-gh-domenfawr]]",
        "## Llanbrynmair",
        "Tafolwern was one of the townships of the parish of Llanbrynmair.[[cite:cb28-rcmont-tafolwern]] When Samuel Lewis described it in 1849, the parish was more than eleven miles long and seven broad, about 19,000 acres, with 2,019 people (from the census of 1841).[[cite:cb28-lewis-llanbrynmair]] Its hills gave summer pasture to sheep and young cattle, flannel was woven there, and peat from the parish was the people’s chief fuel.[[cite:cb28-lewis-llanbrynmair]]",
        "In the hamlet of Pennant the waterfall of Ffrwd Fawr drops more than 130 feet. The church of St Mary was ‘an ancient structure, ornamented in the interior with some beautiful specimens of old carving in oak’, with yews of great age in its churchyard.[[cite:cb28-lewis-llanbrynmair]] When the Royal Commission came in 1909, the mound belonged to Sir Watkin Williams Wynn, and Mr Rufus Owen of The Mill was its occupier.[[cite:cb28-rcmont-tafolwern]]",
        "## Visiting",
        "The mound is beside the roads at Tafolwern, just south of Llanbrynmair, with Mill Cottage in its bailey.[[cite:cb28-cadw-domenfawr]] It stands on private land: Gatehouse asks visitors to seek the landowner’s leave, and never to disturb a scheduled monument.[[cite:cb28-gh-domenfawr]]",
        "## More to Read",
        "-> place-southern-royal-seats.html | Royal seats of Powys and the South",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd",
        "-> person-gwenwynwyn.html | Gwenwynwyn",
        "-> place-domen-castell-welshpool.html | Domen Castell, Welshpool",
    ],
    cy=[
        "Domen Fawr, y twmpath mawr yn Nhafolwern ger Llanbrynmair, oedd castell Owain Cyfeiliog, tywysog a bardd Powys, a fu farw yn 1197. Saif lle mae Iaen yn cwrdd â Thwymyn, a hon oedd prif gadarnle cwmwd Cyfeiliog. Ymladdodd tywysogion Gwynedd, Powys a Deheubarth amdani, ac aeth o law i law am bron i gan mlynedd.[[cite:cb28-cadw-domenfawr,cb28-rcmont-tafolwern,cb28-gh-domenfawr]]",
        "|| Lleoliad | Lle mae Iaen a Thwymyn yn cwrdd, yn Nhafolwern, yng nghymuned Llanbrynmair[[cite:cb28-cadw-domenfawr,cb28-rcmont-tafolwern]]",
        "|| Math | Castell mwnt a beili[[cite:cb28-cadw-domenfawr]]",
        "|| Maint | Tua 6 metr o uchder, 40 metr ar draws yn ei waelod, 19 metr ar draws y copa[[cite:cb28-cadw-domenfawr]]",
        "|| Yn nwylo | Owain Cyfeiliog; Owain Gwynedd; yr Arglwydd Rhys; Gwenwynwyn a’i linach[[cite:cb28-lloyd2-tafolwern,cb28-brut-tafolwern,cb28-gh-domenfawr]]",
        "|| Gwarchodaeth | Heneb gofrestredig MG065[[cite:cb28-cadw-domenfawr]]",
        "## Rhwng Dwy Afon",
        "Mae’r twmpath yn llenwi’r penrhyn o dir lle mae dwy nant, Iaen a Thwymyn, yn llifo ynghyd.[[cite:cb28-rcmont-tafolwern]] Mae Cadw yn ei fesur yn tua 6 metr o uchder, 40 metr ar draws wrth ei droed a 19 metr ar draws ei gopa, gyda ffyrdd yn rhedeg o gwmpas ei waelod ar y gogledd-orllewin a’r de-ddwyrain.[[cite:cb28-cadw-domenfawr]] Cafodd y Comisiwn Brenhinol, a ymwelodd ar 20 Medi 1909, y copa’n wastad a bron yn grwn, a’r twmpath tua 50 troedfedd uwchben y dŵr ar y naill ochr.[[cite:cb28-rcmont-tafolwern]]",
        "Llenwai’r beili’r llain fach o dir rhwng y nentydd, i’r gogledd o’r twmpath. Codwyd bwthyn ynddo, Mill Cottage, a chyda’r felin ŷd wrth ei ymyl mae’r bwthyn wedi cuddio llinell yr hen ffos.[[cite:cb28-rcmont-tafolwern,cb28-cadw-domenfawr]] Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys yn rhoi’r beili’n tua 65 wrth 50 metr.[[cite:cb28-gh-domenfawr]]",
        "Barnodd y Comisiwn Brenhinol fod y gwrthgloddiau eu hunain yn gymedrol, ond bod y lle’n gryf wrth natur. Saif tua milltir allan o’r bryniau y tu ôl, gyda dŵr ar ddwy ochr.[[cite:cb28-rcmont-tafolwern]] Ar fap 6 modfedd yr Arolwg Ordnans fe’i nodwyd yn syml fel ‘Domen Fawr, tumulus’.[[cite:cb28-rcmont-tafolwern]]",
        "## Cwmwd Cyfeiliog",
        "Cyfeiliog oedd cwmwd mwyaf gorllewinol Powys, ac roedd yn cyffwrdd â’r môr ym mhen aber lanwol Dyfi. Ysgrifennodd J. E. Lloyd fod ei le ar ffiniau Gwynedd, Powys a Deheubarth wedi’i wneud yn faes llawer brwydr, ‘ac yn aml y rhuai rhyfel o gwmpas cadarnle’r pennaeth yn Nhafolwern’.[[cite:cb28-lloyd1-cyfeiliog]]",
        "Mae’r enw ei hun wedi dod i lawr mewn sawl ffurf. Mae rhai blwyddnodion yn ysgrifennu ‘Walwern’, mae gan destun y Llyfr Coch o’r cronicl ‘daualuern’, sy’n troi’n Tafolwern heddiw, ac ysgrifennodd y bardd Cynddelw ‘dywalwern’.[[cite:cb28-lloyd2-tafolwern]]",
        "## Owain Cyfeiliog yn Derbyn ei Dir",
        "Yn 1149 cododd Madog ap Maredudd, brenin olaf Powys gyfan, gastell yng Nghroesoswallt ‘a rhoi Cyfeiliog i’w neiaint, Owain a Meurig, meibion Gruffudd fab Maredudd’.[[cite:cb28-brut-tafolwern,cb28-lloyd2-tafolwern]] Felly daeth Owain, mab Gruffudd ap Maredudd, yn Owain Cyfeiliog, a enwyd ar ôl y cwmwd a reolai.[[cite:dwb-owain-cyfeiliog,cb28-gh-domenfawr]]",
        "Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys yn cymryd y rhodd hon yn 1149 fel y sôn cyntaf am Dafolwern mewn hanes, a chredir mai Owain a gododd y twmpath.[[cite:cb28-gh-domenfawr]] Mae Cadw yn galw Domen Fawr yn syml yn ‘gastell y tywysog a’r bardd Cymreig Owain Cyfeiliog’.[[cite:cb28-cadw-domenfawr]]",
        "## Owain Gwynedd a Hywel ab Ieuaf, 1162",
        "Pan fu farw Madog yn 1160 cwerylodd ei deulu ymhlith ei gilydd, ac yn y dryswch aeth Cyfeiliog i Owain Gwynedd. Erbyn 1162 roedd y cwmwd a’i gastell Tafolwern ganddo.[[cite:cb28-gh-domenfawr,cb28-lloyd2-tafolwern]] Y flwyddyn honno cipiodd Hywel ab Ieuaf, arglwydd cantref cyfagos Arwystli, y castell yn ddirybudd.[[cite:cb28-lloyd2-tafolwern,cb28-brut-tafolwern]]",
        "Dywed Brut y Tywysogion i Owain Gwynedd syrthio i’r fath alar ‘na allai na gogoniant teyrnas na chysur dim arall’ ei leddfu. Yna arweiniodd fyddin i Arwystli hyd Landinam, lle casglodd gwŷr Arwystli, tua thri chant ohonynt, yn ei erbyn.[[cite:cb28-brut-tafolwern]]",
        "Trechodd Owain Hywel mewn brwydr agored, ei yrru o Dafolwern a chadarnhau’r castell eto.[[cite:cb28-lloyd2-tafolwern]] Cadwodd Hywel ei arglwyddiaeth ei hun yn Arwystli, a phan fu farw yn 1185 dilynwyd ef gan ei fab Owain o’r Brithdir.[[cite:cb23-lloyd2-arwystli]]",
        "## Yr Arglwydd Rhys yn Nhafolwern, 1167",
        "Bum mlynedd yn ddiweddarach unodd tywysogion mawr y gogledd a’r de. Yn 1167 ‘ymunodd’ Owain Gwynedd a’i frawd Cadwaladr, gyda Rhys ap Gruffudd o Ddeheubarth, ‘yn erbyn Owain Cyfeiliog’ a chymryd Caereinion oddi arno.[[cite:cb28-brut-tafolwern]]",
        "Yna ‘enillasant Dafolwern; a rhoddwyd hwnnw i’r Arglwydd Rhys, gan y dywedid ei fod yn perthyn i’w arglwyddiaeth’.[[cite:cb28-brut-tafolwern]] Am gyfnod roedd y castell lle mae’r afonydd yn cwrdd yn nwylo’r Arglwydd Rhys, tywysog Deheubarth.[[cite:cb28-brut-tafolwern,cb28-gh-domenfawr]]",
        "## Y Tywysog a Fu’n Fardd",
        "Roedd Owain Cyfeiliog yn fwy na milwr. Enwodd Gerallt Gymro ef ymhlith tri thywysog enwog am gyfiawnder, doethineb a chymedroldeb, ac yn 1165 safodd gydag Owain Gwynedd yn erbyn Harri II.[[cite:dwb-owain-cyfeiliog]] Yn 1170 sefydlodd abaty Sistersaidd Ystrad Marchell ger y Trallwng.[[cite:dwb-owain-cyfeiliog]] Ar 22 Gorffennaf 1170 ymsefydlodd mynaich o Hendy-gwyn yno ar dir a roddodd ei haelioni iddynt.[[cite:cb28-lloyd2-stratamarcella]]",
        "Roedd hefyd yn un o feirdd ei oes. Mae J. E. Lloyd yn ei gyfrif, gyda Hywel ab Owain Gwynedd, ymhlith y tywysogion a oedd yn wir feirdd.[[cite:cb28-lloyd2-owainpoet]] Mae ei gerdd ‘Hirlas Owain’, Corn Yfed Owain, yn gofyn i’w fenestr gario’r corn brenhinol i bob cydymaith dewr yn ei dro: ‘y corn byfflo hir, glas, o fraint uchel, ag arian hen arno’. Wrth i bob un yfed, mae Owain yn adrodd ei orchestion.[[cite:cb28-lloyd2-owainpoet]]",
        "Tua 1195 rhoddodd Owain y gorau i lywodraethu ac ymneilltuo i Ystrad Marchell, yr abaty a sefydlodd ei hun, lle bu farw a’i gladdu yn 1197.[[cite:cb28-lloyd2-1196,dwb-owain-cyfeiliog]] Daliodd ei fab Gwenwynwyn Dafolwern ar ei ôl, ac fe alwyd y wlad a reolai yn Bowys Wenwynwyn.[[cite:cb28-gh-domenfawr,pm-gwenwynwyn-dwb]]",
        "Ymestynnai abaty Owain yn ôl i’w gwmwd ei hun. Cafodd Ystrad Marchell diroedd ym Mhenllyn, Edeirnion a Chyfeiliog, ac yng Nghyfeiliog cadwai’r mynaich faenordy Talerddig, ‘yng nghanol y tiroedd pori eang sydd o gwmpas blaenddyfroedd Hafren’.[[cite:cb28-lloyd2-stratamarcella]] Mae Talerddig ym mhlwyf Llanbrynmair, ychydig filltiroedd i fyny’r dyffryn o Dafolwern, ac yn 1849 enwodd Samuel Lewis o hyd bentrefan Tir-y-mynach, tir y mynaich, ger Talerddig.[[cite:cb28-lewis-llanbrynmair]] Safai castell y tywysog a fferm y mynaich yn yr un wlad uchel.[[cite:cb28-lloyd2-stratamarcella,cb28-cadw-domenfawr]]",
        "## Y Cofnod Olaf, 1244",
        "Clywir am Dafolwern am y tro olaf yn 1244. Yn rhyfel Dafydd ap Llywelyn y flwyddyn honno goresgynnwyd Cyfeiliog, ac mae’r llythyrau brenhinol yn enwi ei gastell yn ‘Walwar’, sef Tafolwern, fel y dengys Lloyd.[[cite:cb28-lloyd2-tafolwern]] Caewyd ŵyr Owain, Gruffudd ap Gwenwynwyn, i mewn yno gan fyddin Gymreig, ac ysgrifennodd John le Strange at Harri III yn ei annog i anfon cymorth.[[cite:cb28-gh-domenfawr]] Wedi hynny mae’r hen gastell yn diflannu o’r cofnodion.[[cite:cb28-gh-domenfawr]]",
        "## Llanbrynmair",
        "Roedd Tafolwern yn un o drefgorddau plwyf Llanbrynmair.[[cite:cb28-rcmont-tafolwern]] Pan ddisgrifiodd Samuel Lewis y plwyf yn 1849, roedd dros un filltir ar ddeg o hyd a saith o led, tua 19,000 erw, gyda 2,019 o bobl (yn ôl cyfrifiad 1841).[[cite:cb28-lewis-llanbrynmair]] Rhoddai ei fryniau borfa haf i ddefaid a gwartheg ifanc, gwehyddid gwlanen yno, a mawn o’r plwyf oedd prif danwydd y bobl.[[cite:cb28-lewis-llanbrynmair]]",
        "Ym mhentrefan Pennant mae rhaeadr Ffrwd Fawr yn disgyn dros 130 troedfedd. Roedd eglwys y Santes Fair yn ‘adeilad hynafol, wedi’i harddu y tu mewn â rhai enghreifftiau hardd o hen gerfiadau derw’, gydag ywen hen iawn yn ei mynwent.[[cite:cb28-lewis-llanbrynmair]] Pan ddaeth y Comisiwn Brenhinol yn 1909, roedd y twmpath yn eiddo i Syr Watkin Williams Wynn, ac roedd Mr Rufus Owen o’r Felin yn ddeiliad arno.[[cite:cb28-rcmont-tafolwern]]",
        "## Ymweld",
        "Mae’r twmpath wrth y ffyrdd yn Nhafolwern, ychydig i’r de o Lanbrynmair, gyda Mill Cottage yn ei feili.[[cite:cb28-cadw-domenfawr]] Mae ar dir preifat: mae Gatehouse yn gofyn i ymwelwyr geisio caniatâd y tirfeddiannwr, a pheidio byth ag aflonyddu ar heneb gofrestredig.[[cite:cb28-gh-domenfawr]]",
        "## Rhagor i’w Ddarllen",
        "-> place-southern-royal-seats.html | Llysoedd brenhinol Powys a’r De",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd",
        "-> person-gwenwynwyn.html | Gwenwynwyn",
        "-> place-domen-castell-welshpool.html | Domen Castell, y Trallwng",
    ],
)


# =====================================================================
LONG["east-orchard-castle"] = dict(
    en=[
        "East Orchard Castle is the ruin of a great medieval manor house on a low cliff above the River Thaw, a little east of St Athan in the Vale of Glamorgan. Samuel Lewis called it ‘the venerable remains of East Orchard Castle’, raised by the Berkerolles family. From 1411 to 1756 it belonged to the Stradlings of St Donat’s, and its hall, chapel, barn and dovecote still stand in the trees.[[cite:cb28-lewis-stathan,cb28-cadw-retainers,cb28-cadw-eastorchard]]",
        "|| Stands | On the low cliff west of the River Thaw, about 1,100 metres east of St Athan church[[cite:cb28-cadw-retainers]]",
        "|| Kind | A medieval manor house with hall, chapel, barn and dovecote, around two courts[[cite:cb28-cadw-eastorchard,cb28-gh-eastorchard]]",
        "|| Built | Main fabric thought to be of the 14th century, with 16th-century additions[[cite:cb28-gh-eastorchard,cb28-cadw-retainers]]",
        "|| Owners | The Berkerolles; the Stradlings of St Donat’s, 1411–1756; the Jones family of Fonmon[[cite:cb28-lewis-stathan,cb28-cadw-retainers]]",
        "|| Protected | Scheduled monument GM082; listed buildings 83125 and 83118[[cite:cb28-cadw-eastorchard,cb28-gh-eastorchard]]",
        "## A Manor above the Thaw",
        "The ruins stand on an east-facing slope above the small valley of the River Thaw, reached through the lands of Rock Farm.[[cite:cb28-cadw-eastorchard,cb28-cadw-retainers]] Lewis saw them ‘on the edge of an abrupt acclivity’, with a little stream winding round the rise on which they stood and the broken walls mantled with ivy.[[cite:cb28-lewis-stathan]]",
        "The Royal Commission’s record, Coflein, describes a manorial complex loosely set out round two courts, over an area about 75 metres square.[[cite:cb28-gh-eastorchard]] The main range was a hall with ranges of two or three storeys at either end. There are remains too of a kitchen, a large barn, a free-standing chapel and a dovecote.[[cite:cb28-gh-eastorchard]] The main fabric is thought to be of the fourteenth century, with later additions.[[cite:cb28-gh-eastorchard]]",
        "## The Main Building",
        "Cadw describes the main building as standing on level ground and looking over the river valley. It is built of roughly coursed grey stone, with walls about 0.7 metres thick and up to 6 metres high, and it has no roof.[[cite:cb28-cadw-eastorchard]]",
        "The north wall still stands to 6 metres, with a gable at its east end, small square holes and one high window. The east wall is as tall, with window openings and a blocked doorway at ground level. Inside, plaster still clings to the walls, especially high up, and fireplaces and chimneys remain in the upper storeys.[[cite:cb28-cadw-eastorchard]]",
        "Beside it are the ruins of a small gabled building, and then the chapel, a simple rectangle whose walls rise to about 4 metres. Higher up the slope stands a gabled barn, and above that the dovecote.[[cite:cb28-cadw-eastorchard]] Cadw counts the whole group of national importance for what it can teach about the houses of medieval lords.[[cite:cb28-cadw-eastorchard]]",
        "## Finds in the Rubble",
        "When a partition wall fell, the debris that had been sealed beneath it was examined by the Glamorgan-Gwent Archaeological Trust. It gave a large crested ridge tile from a roof, fragments of green window glass, an ornamented bronze buckle, a pair of iron scissors and a few medieval sherds.[[cite:cb28-gh-eastorchard]] They are small things, but they show a house of glazed windows and good dress.[[cite:cb28-gh-eastorchard]]",
        "## The Berkerolles",
        "Lewis tells that the castle was built by Roger Berkerolles, or Berclos, who was given this lordship at the Norman conquest of Glamorgan as one of the twelve knights who came with Robert Fitzhamon.[[cite:cb28-lewis-stathan]] Lewis tells of the same twelve knights at St Donat’s, which Fitzhamon gave to the Stradlings.[[cite:cb08-lewis-stdonats]]",
        "Lewis adds a story told of Berkerolles. ‘Berclos is said to have divided his lands with the original proprietor, and out of his reserved moiety to have afforded subsistence to other families who had been dispossessed of their property by the Normans.’[[cite:cb28-lewis-stathan]] The church of St Athan still holds two monuments of the Berkerolles family.[[cite:cb28-lewis-stathan]]",
        "Gatehouse, the national gazetteer of castles, notes that East Orchard is said to be a possibly fortified manor house of the Berkerolles. The castle scholars D. J. C. King and C. J. Spurgeon class it as a house rather than a castle, for its chapel and other buildings were never enclosed by a wall.[[cite:cb28-gh-eastorchard]] Its walls are strong all the same, and the name East Orchard Castle has stayed with it.[[cite:cb28-gh-eastorchard,cb28-lewis-stathan]]",
        "## The Stradlings and the Haven of Aberthaw",
        "From 1411 to 1756 East Orchard was owned by the Stradlings of St Donat’s Castle.[[cite:cb28-cadw-retainers,cb28-cadw-dovecote]] The Stradlings held St Donat’s for more than six hundred years, by Lewis’s reckoning, until Sir Edward Stradling died at Montpellier in 1738.[[cite:cb08-lewis-stdonats]]",
        "East Orchard carried a valuable right with it. In a letter to Lord St John of Bletsoe, Sir Edward Stradling of the reign of Elizabeth wrote of ‘my haven of Aberthawe’.[[cite:cb28-strad-aberthaw]] ‘I and my ancestors, ever since the conquest of the county of Glamorgan lords of the manor of East Orchard, have been the only lords and possessioners of the whole haven of Aberthawe’, he wrote.[[cite:cb28-strad-aberthaw]]",
        "With the haven went the government and appointing of every boat that used it, the granting of cockets, the customs papers for cargoes, and the money for keelage, ship money and all other customs and royalties within it.[[cite:cb28-strad-aberthaw]] So the manor above the Thaw was also the key to the little port of Aberthaw, near the mouth of the same river.[[cite:cb28-strad-aberthaw,cb28-lewis-stathan]]",
        "## The Hall of the Retainers",
        "Cadw thinks the Stradlings built new parts of the house in the early sixteenth century. One is a long single-storey range, probably a hall for the East Orchard retainers, which divided the upper and lower courtyards.[[cite:cb28-cadw-retainers]] It is built of local lias limestone rubble, with a battered base to its walls. Its two doorways face each other, and the east one still has its pointed head.[[cite:cb28-cadw-retainers]]",
        "A window above, recorded in 1869, had a trefoil head. The range was later turned into a barn and given a new roof in the nineteenth century, and it is shown in use on the tithe map of 1839.[[cite:cb28-cadw-retainers]]",
        "The dovecote is a free-standing gabled building about 4 metres square, probably of the sixteenth century, with some crow-steps still on its low gables. Inside, its walls are lined with nesting boxes. It was perhaps turned into a granary in the nineteenth century.[[cite:cb28-cadw-dovecote]] The hall and the dovecote are the two most complete survivals of the East Orchard great house.[[cite:cb28-cadw-retainers,cb28-cadw-dovecote]]",
        "## Into Ruin",
        "After the Stradlings, East Orchard passed to new owners, the Jones family of Fonmon Castle, and they let it fall into ruin.[[cite:cb28-cadw-retainers]] Coflein records that the house was dismantled from 1756 onwards.[[cite:cb28-gh-eastorchard]] A later owner made the retainers’ hall into a barn and probably turned the dovecote into a granary, and both have long stood empty.[[cite:cb28-cadw-retainers,cb28-cadw-dovecote]]",
        "The ruins were scheduled as an ancient monument on 3 May 1935, and the hall and dovecote were listed in 1963.[[cite:cb28-cadw-eastorchard,cb28-cadw-retainers]]",
        "## St Athan",
        "The parish takes its name from St Tathan. Lewis, following Dr Malkin, tells that Tathan was a nephew and disciple of St Illtud, who lived here in retirement about the beginning of the sixth century, founded the church and was buried in it.[[cite:cb28-lewis-stathan]]",
        "In 1841 St Athan had 379 people. It lay five miles south-south-east of Cowbridge, in what Lewis called the most fertile part of the Vale of Glamorgan, near the small port of Aberthaw, which Lewis counted a creek of the port of Cardiff. The good limestone of the district was quarried and burned for manure, and gave work to the people who were not on the farms.[[cite:cb28-lewis-stathan]]",
        "## Visiting",
        "The ruins lie on private farmland near the River Thaw. Gatehouse reminds visitors to ask the landowner’s leave, and never to disturb a scheduled monument.[[cite:cb28-gh-eastorchard]]",
        "## More to Read",
        "-> place-st-donats-castle.html | St Donat’s Castle",
        "-> place-fonmon-castle.html | Fonmon Castle",
        "-> place-barry-castle.html | Barry Castle",
        "-> person-tathan.html | Saint Tathan",
        "-> person-illtud.html | Saint Illtud",
        "-> town-cowbridge.html | Cowbridge",
    ],
    cy=[
        "Adfail maenordy canoloesol mawr ar glogwyn isel uwchben afon Ddawan, ychydig i’r dwyrain o Sain Tathan ym Mro Morgannwg, yw Castell East Orchard. Galwodd Samuel Lewis ef yn ‘olion hybarch Castell East Orchard’, a godwyd gan deulu Berkerolles. O 1411 hyd 1756 roedd yn eiddo i Stradlingiaid Sain Dunwyd, ac mae ei neuadd, ei gapel, ei ysgubor a’i golomendy yn sefyll yn y coed o hyd.[[cite:cb28-lewis-stathan,cb28-cadw-retainers,cb28-cadw-eastorchard]]",
        "|| Lleoliad | Ar y clogwyn isel i’r gorllewin o afon Ddawan, tua 1,100 metr i’r dwyrain o eglwys Sain Tathan[[cite:cb28-cadw-retainers]]",
        "|| Math | Maenordy canoloesol gyda neuadd, capel, ysgubor a cholomendy, o gwmpas dau gwrt[[cite:cb28-cadw-eastorchard,cb28-gh-eastorchard]]",
        "|| Codwyd | Credir bod y prif adeiladwaith o’r 14eg ganrif, gydag ychwanegiadau o’r 16eg ganrif[[cite:cb28-gh-eastorchard,cb28-cadw-retainers]]",
        "|| Perchnogion | Y Berkerolles; Stradlingiaid Sain Dunwyd, 1411–1756; teulu Jones o Ffwl-y-mwn[[cite:cb28-lewis-stathan,cb28-cadw-retainers]]",
        "|| Gwarchodaeth | Heneb gofrestredig GM082; adeiladau rhestredig 83125 ac 83118[[cite:cb28-cadw-eastorchard,cb28-gh-eastorchard]]",
        "## Maenor uwchben Ddawan",
        "Saif yr adfeilion ar lethr yn wynebu’r dwyrain uwchben dyffryn bach afon Ddawan, a’r ffordd atynt drwy diroedd Rock Farm.[[cite:cb28-cadw-eastorchard,cb28-cadw-retainers]] Gwelodd Lewis hwy ‘ar ymyl llethr serth’, gyda nant fach yn troelli o gwmpas y codiad tir y safent arno a’r muriau drylliedig dan eiddew.[[cite:cb28-lewis-stathan]]",
        "Mae cofnod y Comisiwn Brenhinol, Coflein, yn disgrifio clwstwr maenoraidd wedi’i osod yn llac o gwmpas dau gwrt, dros ardal tua 75 metr wrth 75 metr.[[cite:cb28-gh-eastorchard]] Neuadd oedd y brif res, gyda rhesi dau neu dri llawr bob pen. Mae olion hefyd o gegin, ysgubor fawr, capel ar ei ben ei hun a cholomendy.[[cite:cb28-gh-eastorchard]] Credir bod y prif adeiladwaith o’r bedwaredd ganrif ar ddeg, gydag ychwanegiadau diweddarach.[[cite:cb28-gh-eastorchard]]",
        "## Y Prif Adeilad",
        "Mae Cadw yn disgrifio’r prif adeilad yn sefyll ar dir gwastad ac yn edrych dros ddyffryn yr afon. Fe’i codwyd o garreg lwyd mewn haenau bras, gyda muriau tua 0.7 metr o drwch a hyd at 6 metr o uchder, ac nid oes to arno.[[cite:cb28-cadw-eastorchard]]",
        "Mae’r mur gogleddol yn sefyll i 6 metr o hyd, gyda thalcen yn ei ben dwyreiniol, tyllau sgwâr bach ac un ffenestr uchel. Mae’r mur dwyreiniol cyn daled, gydag agoriadau ffenestri a drws wedi’i gau ar lefel y llawr. Y tu mewn, mae plastr yn glynu wrth y muriau o hyd, yn enwedig yn uchel, ac mae lleoedd tân a simneiau ar ôl yn y lloriau uchaf.[[cite:cb28-cadw-eastorchard]]",
        "Wrth ei ymyl mae adfeilion adeilad talcennog bach, ac yna’r capel, petryal syml a’i furiau’n codi i tua 4 metr. Yn uwch i fyny’r llethr saif ysgubor dalcennog, ac uwchben honno y colomendy.[[cite:cb28-cadw-eastorchard]] Mae Cadw yn cyfrif y grŵp cyfan o bwys cenedlaethol am yr hyn y gall ei ddysgu am dai arglwyddi’r Oesoedd Canol.[[cite:cb28-cadw-eastorchard]]",
        "## Darganfyddiadau yn y Rwbel",
        "Pan syrthiodd mur pared, archwiliwyd y rwbel a fu’n gaeedig oddi tano gan Ymddiriedolaeth Archaeolegol Morgannwg-Gwent. Rhoddodd deilsen grib fawr o do, darnau o wydr ffenestr gwyrdd, bwcl efydd addurnedig, siswrn haearn ac ychydig o ddarnau o grochenwaith canoloesol.[[cite:cb28-gh-eastorchard]] Pethau bach ydynt, ond maent yn dangos tŷ â ffenestri gwydr a gwisg dda.[[cite:cb28-gh-eastorchard]]",
        "## Y Berkerolles",
        "Dywed Lewis mai Roger Berkerolles, neu Berclos, a gododd y castell, a gafodd yr arglwyddiaeth hon pan oresgynnwyd Morgannwg gan y Normaniaid fel un o’r deuddeg marchog a ddaeth gyda Robert Fitzhamon.[[cite:cb28-lewis-stathan]] Mae Lewis yn sôn am yr un deuddeg marchog yn Sain Dunwyd, a roddodd Fitzhamon i’r Stradlingiaid.[[cite:cb08-lewis-stdonats]]",
        "Mae Lewis yn ychwanegu stori a adroddir am Berkerolles. ‘Dywedir i Berclos rannu ei diroedd â’r perchennog gwreiddiol, ac o’r hanner a gadwodd iddo’i hun roi cynhaliaeth i deuluoedd eraill a ddifeddiannwyd gan y Normaniaid.’[[cite:cb28-lewis-stathan]] Mae dwy gofeb i deulu Berkerolles yn eglwys Sain Tathan o hyd.[[cite:cb28-lewis-stathan]]",
        "Mae Gatehouse, gasetïr cenedlaethol y cestyll, yn nodi y dywedir bod East Orchard yn faenordy caerog o bosibl i’r Berkerolles. Mae ysgolheigion y cestyll D. J. C. King a C. J. Spurgeon yn ei gyfrif yn dŷ yn hytrach na chastell, gan na amgaewyd ei gapel a’i adeiladau eraill erioed gan fur.[[cite:cb28-gh-eastorchard]] Mae ei furiau’n gryf er hynny, ac mae’r enw Castell East Orchard wedi aros gydag ef.[[cite:cb28-gh-eastorchard,cb28-lewis-stathan]]",
        "## Y Stradlingiaid a Hafan Aberddawan",
        "O 1411 hyd 1756 roedd East Orchard yn eiddo i Stradlingiaid Castell Sain Dunwyd.[[cite:cb28-cadw-retainers,cb28-cadw-dovecote]] Daliodd y Stradlingiaid Sain Dunwyd am fwy na chwe chan mlynedd, yn ôl cyfrif Lewis, nes i Syr Edward Stradling farw yn Montpellier yn 1738.[[cite:cb08-lewis-stdonats]]",
        "Roedd hawl werthfawr yn dod gydag East Orchard. Mewn llythyr at yr Arglwydd St John o Bletsoe, ysgrifennodd Syr Edward Stradling yn oes Elisabeth am ‘fy hafan yn Aberddawan’.[[cite:cb28-strad-aberthaw]] ‘Myfi a’m hynafiaid, byth er goresgyn sir Forgannwg yn arglwyddi maenor East Orchard, a fu’n unig arglwyddi a pherchnogion holl hafan Aberddawan’, meddai.[[cite:cb28-strad-aberthaw]]",
        "Gyda’r hafan deuai llywodraeth a phenodi pob cwch a’i defnyddiai, caniatáu dogfennau tollau ar gyfer cargo, a’r arian am geilaeth, arian llongau a phob toll a breindal arall o’i mewn.[[cite:cb28-strad-aberthaw]] Felly roedd y faenor uwchben Ddawan hefyd yn allwedd i borthladd bach Aberddawan, ger aber yr un afon.[[cite:cb28-strad-aberthaw,cb28-lewis-stathan]]",
        "## Neuadd y Gwŷr",
        "Cred Cadw i’r Stradlingiaid godi rhannau newydd o’r tŷ ddechrau’r unfed ganrif ar bymtheg. Un yw rhes hir unllawr, neuadd i wŷr East Orchard yn ôl pob tebyg, a rannai’r cwrt uchaf a’r isaf.[[cite:cb28-cadw-retainers]] Fe’i codwyd o rwbel calchfaen lias lleol, gyda gwaelod goleddol i’w muriau. Mae ei dau ddrws gyferbyn â’i gilydd, ac mae pen pigfain gan yr un dwyreiniol o hyd.[[cite:cb28-cadw-retainers]]",
        "Roedd gan ffenestr uwchben, a gofnodwyd yn 1869, ben trideilen. Trowyd y rhes yn ysgubor wedyn a chafodd do newydd yn y bedwaredd ganrif ar bymtheg, ac fe’i dangosir yn cael ei defnyddio ar fap y degwm yn 1839.[[cite:cb28-cadw-retainers]]",
        "Adeilad talcennog ar ei ben ei hun tua 4 metr wrth 4 metr yw’r colomendy, o’r unfed ganrif ar bymtheg yn ôl pob tebyg, gyda rhai grisiau brain ar ei dalcenni isel o hyd. Y tu mewn, mae ei furiau wedi’u leinio â thyllau nythu. Efallai iddo gael ei droi’n ysgubor ŷd yn y bedwaredd ganrif ar bymtheg.[[cite:cb28-cadw-dovecote]] Y neuadd a’r colomendy yw’r ddau weddillion mwyaf cyflawn o dŷ mawr East Orchard.[[cite:cb28-cadw-retainers,cb28-cadw-dovecote]]",
        "## Yn Adfail",
        "Ar ôl y Stradlingiaid aeth East Orchard i berchnogion newydd, teulu Jones o Gastell Ffwl-y-mwn, a gadawsant iddo adfeilio.[[cite:cb28-cadw-retainers]] Mae Coflein yn cofnodi i’r tŷ gael ei ddatgymalu o 1756 ymlaen.[[cite:cb28-gh-eastorchard]] Gwnaeth perchennog diweddarach y neuadd yn ysgubor a’r colomendy yn ysgubor ŷd yn ôl pob tebyg, ac mae’r ddau wedi sefyll yn wag ers amser hir.[[cite:cb28-cadw-retainers,cb28-cadw-dovecote]]",
        "Cofrestrwyd yr adfeilion yn heneb ar 3 Mai 1935, a rhestrwyd y neuadd a’r colomendy yn 1963.[[cite:cb28-cadw-eastorchard,cb28-cadw-retainers]]",
        "## Sain Tathan",
        "Mae’r plwyf yn cymryd ei enw o Sant Tathan. Dywed Lewis, gan ddilyn Dr Malkin, fod Tathan yn nai ac yn ddisgybl i Sant Illtud, a fu’n byw yma o’r neilltu tua dechrau’r chweched ganrif, a sefydlodd yr eglwys ac a gladdwyd ynddi.[[cite:cb28-lewis-stathan]]",
        "Yn 1841 roedd gan Sain Tathan 379 o bobl. Safai bum milltir i’r de-de-ddwyrain o’r Bont-faen, yn yr hyn a alwai Lewis yn rhan fwyaf ffrwythlon Bro Morgannwg, ger porthladd bach Aberddawan, a gyfrifai Lewis yn gilfach i borthladd Caerdydd. Câi calchfaen da’r ardal ei gloddio a’i losgi’n wrtaith, a rhoddai waith i’r bobl nad oeddent ar y ffermydd.[[cite:cb28-lewis-stathan]]",
        "## Ymweld",
        "Mae’r adfeilion ar dir fferm preifat ger afon Ddawan. Mae Gatehouse yn atgoffa ymwelwyr i ofyn caniatâd y tirfeddiannwr, a pheidio byth ag aflonyddu ar heneb gofrestredig.[[cite:cb28-gh-eastorchard]]",
        "## Rhagor i’w Ddarllen",
        "-> place-st-donats-castle.html | Castell Sain Dunwyd",
        "-> place-fonmon-castle.html | Castell Ffwl-y-mwn",
        "-> place-barry-castle.html | Castell y Barri",
        "-> person-tathan.html | Sant Tathan",
        "-> person-illtud.html | Sant Illtud",
        "-> town-cowbridge.html | Y Bont-faen",
    ],
)


# =====================================================================
LONG["erddig-castle"] = dict(
    en=[
        "Erddig Castle is a great earthwork motte and bailey in the woods of Erddig Park, south of Wrexham, on a spur high above the Clywedog. Its builders used Wat’s Dyke, the old boundary bank of the eighth century, as part of its defences. It is thought to be ‘the castle of Wristleham’ named in the royal Pipe Rolls of 1161–62.[[cite:cb28-cadw-erddig,cb28-gh-erddig,cb28-cadw-watsdyke]]",
        "|| Stands | On a spur above the Clywedog in Erddig Park, in the community of Marchwiel[[cite:cb28-cadw-erddig,cb28-gh-erddig]]",
        "|| Kind | An earthwork motte and bailey, with Wat’s Dyke on its west side[[cite:cb28-cadw-erddig]]",
        "|| Size | Motte about 38 by 30 metres; bailey about 78 by 72 metres; ditches 25–35 metres wide[[cite:cb28-gh-erddig]]",
        "|| First named | Probably the castle of Wristleham, Pipe Rolls 1161–62[[cite:cb28-gh-erddig]]",
        "|| Protected | Scheduled monument DE017[[cite:cb28-cadw-erddig]]",
        "## A Castle on a Spur",
        "The castle stands on the plateau of a glacial spur above the floor of the Clywedog valley.[[cite:cb28-cadw-erddig]] The Clywedog runs below it on the east, and the Black Brook below it on the west and north, so the castle sits on the end of a promontory between two streams.[[cite:cb28-gh-erddig]]",
        "The motte takes the very end of the spur, and the bailey lies on level ground to the south. Deep ditches cut across the promontory guard them both.[[cite:cb28-cadw-erddig]] Coflein, the Royal Commission’s record, gives the motte as an oval about 38 metres by 30, and the bailey as about 78 metres by 72.[[cite:cb28-gh-erddig]]",
        "The Clwyd-Powys Archaeological Trust describes two broad, dry ditches, 25 to 35 metres wide, cut to form the motte and the bailey. The motte is now little higher than its bailey, but it has a surprisingly large platform on top.[[cite:cb28-gh-erddig]] The Trust’s record calls it ‘a very large and impressive motte and bailey built on a scarp high above the river’.[[cite:cb28-gh-erddig]]",
        "## Wat’s Dyke",
        "On the west the castle needed no new rampart. The line of Wat’s Dyke runs along the natural break of slope there, and the builders took it into their defences.[[cite:cb28-cadw-erddig]] A bank along the western brink, with a ditch inside it, may be the altered outer bank of the Dyke itself.[[cite:cb28-gh-erddig]]",
        "Wat’s Dyke is older than the castle by three centuries or more. Cadw explains that both Offa’s Dyke and Wat’s Dyke probably represent separate attempts in the eighth century to fix the boundary between the kingdoms of Wales and the Mercian kingdom to the east.[[cite:cb28-cadw-watsdyke]] Wat’s Dyke runs south from Holywell to the Morda valley near Maesbury, mostly an earthen bank with a ditch in front of it on the west.[[cite:cb28-cadw-watsdyke]]",
        "In Erddig Park a stretch of about 1,160 metres survives round the houses called The Lodge and Bryn Goleu, and another 200 metres lies just south-west of the castle. This stretch of the Dyke was scheduled as a monument on 13 February 1958, so the boundary bank and the castle beside it are both protected by law.[[cite:cb28-cadw-watsdyke]] Thomas Pennant traced the Dyke in the eighteenth century. He judged it ‘equal in depth, though not in extent, to that of Offa’, and followed it through Wynnstay park ‘to Erddig, the seat of Philip Yorke esq. where there was another strong fort on its course’.[[cite:cb28-pennant-erddig]]",
        "## Hugh of Avranches and the Castle of Wristleham",
        "Cadw suggests that the motte and bailey may have been built by Hugh of Avranches, the Norman Earl of Chester, in the late eleventh century.[[cite:cb28-cadw-erddig]] The first written record comes later. The Clwyd-Powys Archaeological Trust and Coflein take Erddig to be ‘the castle of Wristleham’, which appears in the royal Pipe Rolls of 1161–62. Coflein’s own record puts it simply: ‘Thought to be “the castle of Wristleham”, mentioned 1161’.[[cite:cb28-gh-erddig]]",
        "The castle scholar D. J. C. King put it forward as the castle of Bromfield.[[cite:cb28-gh-erddig]] Bromfield was the English name of Maelor, the land around Wrexham.[[cite:cb28-lloyd-bromfield]]",
        "## Maelor and the Men of Powys",
        "In the age of Offa, J. E. Lloyd wrote, the line of Offa’s Dyke cut through the commotes later known as Ystrad Alun, Yr Hob and Maelor, ‘the English Bromfield’, and left little to the Cymry save moor and mountain.[[cite:cb28-lloyd-bromfield]] But the Cymry won this land back. When Maelor came under Welsh rule, it was divided into two commotes, with their heads at Marford and at Wrexham. Lloyd also noted that the old home of the kings of Powys in this part of the country was the commote of Iâl, to the west.[[cite:cb28-lloyd-bromfield]]",
        "In the great Welsh rising after the death of Henry I, the men of Powys struck here. The annals of Chester record that on 3 March 1140 ‘the castle of Bromfeld’ was burned, a castle which, Lloyd thought, probably stood at Marford or Wrexham.[[cite:cb28-lloyd-bromfield]] If King was right that Erddig was the castle of Bromfield, these earthworks saw the princes of Powys win back their land.[[cite:cb28-gh-erddig,cb28-lloyd-bromfield]]",
        "## Pennant’s Roman Fort",
        "In Pennant’s day the earthworks went by the name of the Roman fort. Pennant described Erddig as ‘a place where nature has been lavish of beauties’. Two little vales bound the lands, watered by a pretty stream and bordered with hanging woods, and along one side runs the Dyke.[[cite:cb28-pennant-erddig]]",
        "At the end between the two vales, Pennant wrote, are ‘small but strong intrenchments’. One surrounds a work of a pentagon form, and beyond it, at the very edge, is a mount that seems to have been ‘a dernier ressort to the garrison’, a last refuge if they were driven from the outer work.[[cite:cb28-pennant-erddig]]",
        "He found no coins or anything else to show it was Roman. ‘A fragment of wall cemented with mortar is all that remains of this castelet.’[[cite:cb28-pennant-erddig]] What Pennant saw was the motte and its bailey, the castle that Cadw now protects.[[cite:cb28-pennant-erddig,cb28-cadw-erddig]]",
        "## The Old Welsh Family of Erddig",
        "Pennant also told the story of the estate. Erddig first belonged to an old Welsh family of the same name, descended, he thought, from Tudur Trefor.[[cite:cb28-pennant-erddig]] John Edisbury of Pentre Clawdd bought it, and his son Joshua built the present house in 1678. In 1715 it was sold to John Meller, who left it to his nephew Simon Yorke.[[cite:cb28-pennant-erddig]]",
        "The Yorkes kept the treasures of Wales there. Samuel Lewis wrote in 1849 that the library at Erddig held ‘a large number of Welsh manuscripts, including the valuable Seabright collection’.[[cite:cb28-lewis-wrexham]] He also praised the estate: ‘The hanging woods in the domain of Erddig are deservedly the theme of general admiration.’[[cite:cb28-lewis-wrexham]]",
        "## Erddig Park Today",
        "In the eighteenth century the castle was partly landscaped as part of Erddig Park, and the paths cut into its earthworks may come from that time. Coflein records that the landscaping of the park altered the earthworks. The oval motte lies to the north, and the roughly four-sided bailey to the south.[[cite:cb28-gh-erddig]] The whole castle now lies in the planted woods of the park.[[cite:cb28-gh-erddig]] In 1999 the Clwyd-Powys Archaeological Trust made a detailed contour survey of it for the National Trust, to help care for it and explain it to visitors.[[cite:cb28-gh-erddig]]",
        "Cadw counts it of national importance. It is well preserved, and it is likely to hold both the remains of its buildings and undisturbed layers of its use.[[cite:cb28-cadw-erddig]] Lewis counted Erddig among the townships of the parish of Gresford, and he traced the Dyke along the western edge of Wrexham and on north through Stansty towards the river Alun. In Lewis’s day the house of Erddig, reached from the Ruabon road, had been enlarged.[[cite:cb28-lewis-wrexham]]",
        "## More to Read",
        "-> place-erddig.html | Erddig, the house",
        "-> town-wrexham.html | Wrexham",
        "-> place-offasdyke.html | Offa’s Dyke",
        "-> place-holt-castle.html | Holt Castle",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> kings-powys.html | The kings of Powys",
    ],
    cy=[
        "Mwnt a beili gwrthglawdd mawr yng nghoed Parc Erddig, i’r de o Wrecsam, ar esgair uchel uwchben afon Clywedog, yw Castell Erddig. Defnyddiodd ei adeiladwyr Glawdd Wat, hen glawdd terfyn yr wythfed ganrif, yn rhan o’i amddiffynfeydd. Credir mai ‘castell Wristleham’ ydyw, a enwir yn Rholiau’r Pib brenhinol yn 1161–62.[[cite:cb28-cadw-erddig,cb28-gh-erddig,cb28-cadw-watsdyke]]",
        "|| Lleoliad | Ar esgair uwchben Clywedog ym Mharc Erddig, yng nghymuned Marchwiail[[cite:cb28-cadw-erddig,cb28-gh-erddig]]",
        "|| Math | Mwnt a beili gwrthglawdd, gyda Chlawdd Wat ar ei ochr orllewinol[[cite:cb28-cadw-erddig]]",
        "|| Maint | Mwnt tua 38 wrth 30 metr; beili tua 78 wrth 72 metr; ffosydd 25–35 metr o led[[cite:cb28-gh-erddig]]",
        "|| Enwi cyntaf | Castell Wristleham yn ôl pob tebyg, Rholiau’r Pib 1161–62[[cite:cb28-gh-erddig]]",
        "|| Gwarchodaeth | Heneb gofrestredig DE017[[cite:cb28-cadw-erddig]]",
        "## Castell ar Esgair",
        "Saif y castell ar wastadedd esgair rewlifol uwchben llawr dyffryn Clywedog.[[cite:cb28-cadw-erddig]] Mae Clywedog yn rhedeg oddi tano ar y dwyrain, a’r Black Brook oddi tano ar y gorllewin a’r gogledd, felly saif y castell ar ben penrhyn rhwng dwy nant.[[cite:cb28-gh-erddig]]",
        "Mae’r mwnt ar union ben yr esgair, a’r beili ar dir gwastad i’r de. Mae ffosydd dwfn ar draws y penrhyn yn gwarchod y ddau.[[cite:cb28-cadw-erddig]] Mae Coflein, cofnod y Comisiwn Brenhinol, yn rhoi’r mwnt yn hirgrwn tua 38 metr wrth 30, a’r beili’n tua 78 metr wrth 72.[[cite:cb28-gh-erddig]]",
        "Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys yn disgrifio dwy ffos lydan, sych, 25 i 35 metr o led, a dorrwyd i ffurfio’r mwnt a’r beili. Prin fod y mwnt yn uwch na’i feili bellach, ond mae ganddo lwyfan rhyfeddol o fawr ar ei ben.[[cite:cb28-gh-erddig]] Mae cofnod yr Ymddiriedolaeth yn ei alw’n ‘fwnt a beili mawr iawn a thrawiadol a godwyd ar sgarp uchel uwchben yr afon’.[[cite:cb28-gh-erddig]]",
        "## Clawdd Wat",
        "Ar y gorllewin nid oedd angen rhagfur newydd ar y castell. Mae llinell Clawdd Wat yn rhedeg ar hyd y toriad naturiol yn y llethr yno, a chymerodd yr adeiladwyr hi i mewn i’w hamddiffynfeydd.[[cite:cb28-cadw-erddig]] Efallai mai clawdd allanol y Clawdd ei hun, wedi’i newid, yw clawdd ar hyd yr ymyl orllewinol, gyda ffos y tu mewn iddo.[[cite:cb28-gh-erddig]]",
        "Mae Clawdd Wat yn hŷn na’r castell o dair canrif neu ragor. Esbonia Cadw fod Clawdd Offa a Chlawdd Wat yn ôl pob tebyg yn ddau ymgais ar wahân yn yr wythfed ganrif i bennu’r ffin rhwng teyrnasoedd Cymru a theyrnas Mersia i’r dwyrain.[[cite:cb28-cadw-watsdyke]] Mae Clawdd Wat yn rhedeg i’r de o Dreffynnon i ddyffryn Morda ger Maesbury, clawdd pridd gan mwyaf gyda ffos o’i flaen ar y gorllewin.[[cite:cb28-cadw-watsdyke]]",
        "Ym Mharc Erddig mae darn o tua 1,160 metr yn goroesi o gwmpas y tai a elwir The Lodge a Bryn Goleu, ac mae 200 metr arall ychydig i’r de-orllewin o’r castell. Cofrestrwyd y darn hwn o’r Clawdd yn heneb ar 13 Chwefror 1958, felly mae’r clawdd terfyn a’r castell wrth ei ochr ill dau dan warchodaeth y gyfraith.[[cite:cb28-cadw-watsdyke]] Olrheiniodd Thomas Pennant y Clawdd yn y ddeunawfed ganrif. Barnodd ei fod ‘cyfuwch ei ddyfnder, er nad ei hyd, â chlawdd Offa’, a’i ddilyn drwy barc Wynnstay ‘i Erddig, cartref Philip Yorke, Ysw., lle roedd caer gref arall ar ei hynt’.[[cite:cb28-pennant-erddig]]",
        "## Hugh d’Avranches a Chastell Wristleham",
        "Mae Cadw yn awgrymu efallai mai Hugh d’Avranches, Iarll Normanaidd Caer, a gododd y mwnt a’r beili ddiwedd yr unfed ganrif ar ddeg.[[cite:cb28-cadw-erddig]] Daw’r cofnod ysgrifenedig cyntaf yn ddiweddarach. Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys a Coflein yn cymryd mai Erddig yw ‘castell Wristleham’, sy’n ymddangos yn Rholiau’r Pib brenhinol yn 1161–62. Dywed cofnod Coflein ei hun yn syml: ‘credir mai “castell Wristleham” ydyw, a grybwyllir yn 1161’.[[cite:cb28-gh-erddig]]",
        "Cynigiodd ysgolhaig y cestyll D. J. C. King mai castell Bromfield ydoedd.[[cite:cb28-gh-erddig]] Bromfield oedd enw Saesneg Maelor, y wlad o gwmpas Wrecsam.[[cite:cb28-lloyd-bromfield]]",
        "## Maelor a Gwŷr Powys",
        "Yn oes Offa, ysgrifennodd J. E. Lloyd, torrai llinell Clawdd Offa drwy’r cymydau a adwaenid wedyn fel Ystrad Alun, Yr Hob a Maelor, ‘y Bromfield Seisnig’, gan adael fawr ddim i’r Cymry ond rhos a mynydd.[[cite:cb28-lloyd-bromfield]] Ond enillodd y Cymry’r tir hwn yn ôl. Pan ddaeth Maelor dan lywodraeth Gymreig, fe’i rhannwyd yn ddau gwmwd, a’u pennau ym Merffordd ac yn Wrecsam. Nododd Lloyd hefyd mai hen gartref brenhinoedd Powys yn y rhan hon o’r wlad oedd cwmwd Iâl, i’r gorllewin.[[cite:cb28-lloyd-bromfield]]",
        "Yng nghyfodiad mawr y Cymry wedi marw Harri I, trawodd gwŷr Powys yma. Mae blwyddnodion Caer yn cofnodi i ‘gastell Bromfeld’ gael ei losgi ar 3 Mawrth 1140, castell a safai, yn nhyb Lloyd, ym Merffordd neu Wrecsam yn ôl pob tebyg.[[cite:cb28-lloyd-bromfield]] Os oedd King yn iawn mai Erddig oedd castell Bromfield, gwelodd y gwrthgloddiau hyn dywysogion Powys yn ennill eu tir yn ôl.[[cite:cb28-gh-erddig,cb28-lloyd-bromfield]]",
        "## Caer Rufeinig Pennant",
        "Yn oes Pennant y gaer Rufeinig oedd yr enw ar y gwrthgloddiau. Disgrifiodd Pennant Erddig fel ‘lle bu natur yn hael ei harddwch’. Mae dau gwm bach yn ffinio’r tir, a nant hardd yn eu dyfrhau a llethrau coediog o’u hamgylch, ac ar hyd un ochr mae’r Clawdd yn rhedeg.[[cite:cb28-pennant-erddig]]",
        "Yn y pen rhwng y ddau gwm, ysgrifennodd Pennant, mae ‘gwrthgloddiau bach ond cryf’. Mae un yn amgylchynu gwaith pumochrog, a thu hwnt iddo, ar yr union ymyl, mae twmpath a fu, mae’n debyg, yn ‘lloches olaf i’r gwarchodlu’, pe baent yn cael eu gyrru o’r gwaith allanol.[[cite:cb28-pennant-erddig]]",
        "Ni chafodd ddarnau arian na dim arall i ddangos ei bod yn Rhufeinig. ‘Darn o fur wedi’i smentio â morter yw’r cyfan sydd ar ôl o’r castell bach hwn.’[[cite:cb28-pennant-erddig]] Yr hyn a welodd Pennant oedd y mwnt a’i feili, y castell y mae Cadw yn ei warchod heddiw.[[cite:cb28-pennant-erddig,cb28-cadw-erddig]]",
        "## Hen Deulu Cymreig Erddig",
        "Adroddodd Pennant hefyd hanes yr ystad. Perthynai Erddig gyntaf i hen deulu Cymreig o’r un enw, yn disgyn, yn ei dyb ef, o Dudur Trefor.[[cite:cb28-pennant-erddig]] Prynodd John Edisbury o Bentre Clawdd ef, a chododd ei fab Joshua y tŷ presennol yn 1678. Yn 1715 fe’i gwerthwyd i John Meller, a’i gadawodd i’w nai Simon Yorke.[[cite:cb28-pennant-erddig]]",
        "Cadwodd teulu Yorke drysorau Cymru yno. Ysgrifennodd Samuel Lewis yn 1849 fod llyfrgell Erddig yn cynnwys ‘nifer fawr o lawysgrifau Cymraeg, gan gynnwys casgliad gwerthfawr Seabright’.[[cite:cb28-lewis-wrexham]] Canmolodd yr ystad hefyd: ‘Mae llethrau coediog tir Erddig yn haeddiannol yn destun edmygedd cyffredinol.’[[cite:cb28-lewis-wrexham]]",
        "## Parc Erddig Heddiw",
        "Yn y ddeunawfed ganrif tirluniwyd rhan o’r castell yn rhan o Barc Erddig, ac efallai mai o’r cyfnod hwnnw y daw’r llwybrau a dorrwyd i’w wrthgloddiau. Mae Coflein yn cofnodi bod tirlunio’r parc wedi newid y gwrthgloddiau. Mae’r mwnt hirgrwn i’r gogledd, a’r beili lled-betryal i’r de.[[cite:cb28-gh-erddig]] Mae’r castell cyfan bellach yng nghoed plannedig y parc.[[cite:cb28-gh-erddig]] Yn 1999 gwnaeth Ymddiriedolaeth Archaeolegol Clwyd-Powys arolwg cyfuchlin manwl ohono i’r Ymddiriedolaeth Genedlaethol, i helpu i ofalu amdano a’i esbonio i ymwelwyr.[[cite:cb28-gh-erddig]]",
        "Mae Cadw yn ei gyfrif o bwys cenedlaethol. Mae wedi’i gadw’n dda, ac mae’n debygol o ddal olion ei adeiladau a haenau di-darfu o’i ddefnydd.[[cite:cb28-cadw-erddig]] Rhestrodd Lewis Erddig ymhlith trefgorddau plwyf Gresffordd, ac olrheiniodd y Clawdd ar hyd ymyl orllewinol Wrecsam ac ymlaen tua’r gogledd drwy Stansti at afon Alun. Yn nyddiau Lewis roedd tŷ Erddig, a’r ffordd ato o ffordd Rhiwabon, wedi’i helaethu.[[cite:cb28-lewis-wrexham]]",
        "## Rhagor i’w Ddarllen",
        "-> place-erddig.html | Erddig, y tŷ",
        "-> town-wrexham.html | Wrecsam",
        "-> place-offasdyke.html | Clawdd Offa",
        "-> place-holt-castle.html | Castell Holt",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> kings-powys.html | Brenhinoedd Powys",
    ],
)

LONG["gaer-penrhos"] = dict(
    en=[
        'Gaer Penrhôs is an Iron Age hillfort on a steep hilltop a mile east of Llanrhystud in Ceredigion, with a medieval ringwork castle built inside it. Cadw takes the ringwork to be the castle that the Welsh prince Cadwaladr ap Gruffudd, brother of Owain Gwynedd, raised here in the 1140s.[[cite:cb28-cadw-penrhos,cb28-gh-penrhos]]',
        '|| Stands | On a hilltop above the meeting of the Wyre Fawr and Wyre Fach, a mile east of Llanrhystud[[cite:cb28-gh-penrhos]]',
        '|| Kind | An Iron Age hillfort with a medieval ringwork castle inside it[[cite:cb28-cadw-penrhos]]',
        '|| Size | Hillfort about 258 by 142 metres; ringwork about 40 by 25 metres[[cite:cb28-gh-penrhos,cb28-cadw-penrhos]]',
        '|| Castle built | 1149, by Cadwaladr ap Gruffudd[[cite:cb28-lloyd2-llanrhystud]]',
        '|| Protected | Scheduled monument CD094, since 16 September 1949[[cite:cb28-cadw-penrhos]]',
        '## A Hill Above the Wyre',
        'The Royal Commission describes the earthworks of Gaer Penrhôs crowning the summit of a steep hill above the meeting of two streams, the Wyre Fawr and the Wyre Fach. It calls the hill ‘a vantage point looking deep into the mountains about the head of the Ystwyth valley and westwards and southwards over Cardigan Bay’.[[cite:cb28-gh-penrhos]]',
        'Cadw calls it a very fine hillfort on a prominent hilltop, with wide views above all to the west and the south.[[cite:cb28-cadw-penrhos]]',
        'Samuel Lewis described Llanrhystud in 1849 as a parish nine miles south by west of Aberystwyth, on the road to Cardigan. It lies on the shore of Cardigan Bay and is watered by the Wyre, and the village stands near the mouth of that river.[[cite:cb28-lewis-llanrhystyd]] The church, dedicated to Saint Rhystud, stands high above the village and is of considerable age.[[cite:cb28-lewis-llanrhystyd]]',
        '## The Iron Age Fort',
        'The hillfort is far older than the castle. Cadw dates it to the Iron Age, the long age from about 800 BC to AD 74.[[cite:cb28-cadw-penrhos]] It is defended mostly by a single bank, up to 4 metres high on the outside and 2 metres above the interior. On the north-west the steep hillslope alone was enough.[[cite:cb28-cadw-penrhos]]',
        'Coflein, the Royal Commission’s record, gives the fort a triangular or boomerang shape, some 258 metres from north to south and 142 metres across. Its entrance is at the north-east end, and its strongest defences face east.[[cite:cb28-gh-penrhos]]',
        'The Royal Commission’s aircraft photographed two more ditches, about 40 metres apart, cut across the neck of the promontory outside that north-east entrance. Its older survey gave the main rampart as up to 25 feet high on the outside, round a kidney-shaped area about 800 feet by 400.[[cite:cb28-gh-penrhos]]',
        '## The Ringwork Castle',
        'Inside the fort, at its south-east end, is the ringwork, about 40 metres from east to west and 25 metres from north to south. Its bank stands up to 1.5 metres above its interior and 3.5 metres above a ditch up to 2 metres deep, and its entrance is on the south.[[cite:cb28-cadw-penrhos]]',
        'The Royal Commission called it a ‘massive ring motte’, with a rampart 8 feet above its interior and 15 to 25 feet above a ditch cut in the rock. Its southern gate opens outside the hillfort.[[cite:cb28-gh-penrhos]]',
        'Cadw suggests that the old fort served the castle as its bailey. So the builders of the twelfth century took a stronghold of the Iron Age, already many centuries old, and made it the outer court of a new Welsh castle.[[cite:cb28-cadw-penrhos]]',
        '## Cadwaladr ap Gruffudd',
        'Cadwaladr was the third son of Gruffudd ap Cynan, king of Gwynedd, and of Angharad. In 1136 he and his elder brother Owain Gwynedd marched into Ceredigion and took its five northern castles, Aberystwyth among them.[[cite:g04-dwb-cadwaladr]]',
        'At the end of that year the brothers came back with a great force of mail-clad knights and foot soldiers and beat the foreign settlers at Crug Mawr, not far from Cardigan. In 1137 they took the castles in the east and south of Ceredigion, and Carmarthen too.[[cite:g04-dwb-cadwaladr]] Cadwaladr stood beside his brother at Corwen in 1165 and helped him take Rhuddlan and Prestatyn in 1167. He died on 29 February 1172 and was buried in Bangor cathedral, where Gerald of Wales saw the double tomb of the two brothers in 1188, near the high altar.[[cite:g04-dwb-cadwaladr]]',
        'These conquests left Ceredigion in the hands of the house of Gwynedd. J. E. Lloyd explains that Cadwaladr held the part between the Aeron and the Dyfi, and his nephew Hywel ab Owain the part between the Aeron and the Teifi.[[cite:cb28-lloyd2-llanrhystud]] Lloyd shows that the castle Cadwaladr built at Llanrhystud, nine miles south of Aberystwyth, went with his portion of Ceredigion.[[cite:cb28-lloyd2-llanrhystud,cb28-lewis-llanrhystyd]]',
        '## The Castle of 1149',
        'In 1149 Cadwaladr built his castle at Llanrhystud. Brut y Tywysogion, the Chronicle of the Princes, records that he ‘constructed a castle at Llanrhystud entirely, and gave his share of Ceredigion to his son’.[[cite:cb28-brut-llanrhystud,cb28-lloyd2-llanrhystud]]',
        'Lloyd tells it in the same way: Cadwaladr, ‘having built a castle at Llanrhystud, handed it over with his portion of Ceredigion to his son Cadfan’.[[cite:cb28-lloyd2-llanrhystud]] Cadw’s report calls the ringwork ‘the castle founded by the Welsh Cadwaladr ap Gruffudd’, giving the chronicle’s year numbers of 1148 and 1157 where Lloyd gives 1149 and 1158.[[cite:cb28-cadw-penrhos,cb28-brut-llanrhystud]]',
        'The Gatehouse gazetteer of castles lists the site as Castell Cadwaladr, Caer Penrhos, so the prince’s name is still joined to the hill.[[cite:cb28-gh-penrhos]]',
        '## Hywel ab Owain Takes the Castle',
        'Hywel ab Owain was Owain Gwynedd’s son. He had been given southern Ceredigion in 1139 and fought for it through the 1140s and the early 1150s. He was also the foremost lyric poet of his day, who sang of love and of the beauty of Gwynedd. Eight of his poems survive.[[cite:g1a-dwb-hywel-owain]]',
        'In 1150 Hywel struck north. The chronicle records that ‘Howel, son of Owain, captured his cousin, Cadvan, son of Cadwalader, and seized his land and castle’.[[cite:cb28-brut-llanrhystud]] With Llanrhystud in his hands, Lloyd writes, Hywel was now lord of the whole province of Ceredigion.[[cite:cb28-lloyd2-llanrhystud]]',
        '## The Sons of Gruffudd ap Rhys',
        'Then the princes of Deheubarth came north. Cadell, Maredudd and Rhys, the sons of Gruffudd ap Rhys, were ‘vindicating the ancient territorial rights of their house’, in Lloyd’s words, and took from Hywel everything he held south of the Aeron.[[cite:cb28-lloyd2-llanrhystud]] Cadell, the eldest, made Carmarthen the capital of his growing realm.[[cite:cb22-lloyd-cadell]]',
        'In 1151 the brothers won most of northern Ceredigion and rebuilt the castle of Ystrad Meurig.[[cite:cb28-lloyd2-llanrhystud]] The chronicle says they took the whole of Ceredigion from Hywel except one castle at Pengwern in Llanfihangel, ‘And after that they conquered the castle of Llanrhystud, after long fighting with it’.[[cite:cb28-brut-llanrhystud]]',
        'Hywel answered at once. Before the end of the year he won the castle back by force and burned it.[[cite:cb28-brut-llanrhystud,cb28-lloyd2-llanrhystud]]',
        '## The Castle of Rhystud, 1158',
        'By 1158 the castle at Llanrhystud was among the castles of Ceredigion held by Rhys ap Gruffudd. In June that year Earl Roger of Clare garrisoned the castles ‘so lately held by Rhys’ at Ystrad Meurig, Castell Hywel, Aberdyfi, Dineirth and Llanrhystud.[[cite:cb27-lloyd-dinerth]]',
        'The chronicle dates this to the day after the first of June, when the earl ‘stored that castle, the castle of Humfrey, the castle of Aberdovey, the castle of Dineir, and the castle of Rhystud’.[[cite:cb28-brut-llanrhystud]] It is the last time the castle on the hill is named.[[cite:cb28-cadw-penrhos]]',
        '## Gaer Penrhôs Today',
        'Gaer Penrhôs was scheduled on 16 September 1949, in the community of Llanrhystud.[[cite:cb28-cadw-penrhos]] The fort and the ringwork stand together on the hilltop, the work of the Iron Age and of the Welsh princes on the same ground.[[cite:cb28-cadw-penrhos,cb28-gh-penrhos]]',
        'In Lewis’s day the parish below held 1,608 people across 8,650 acres, in the two townships of Llanrhystud-Hamminiog and Llanrhystud-Mefenydd.[[cite:cb28-lewis-llanrhystyd]]',
        '## More to Read',
        '-> person-hywel-ab-owain.html | Hywel ab Owain',
        '-> person-owain-gwynedd.html | Owain Gwynedd',
        '-> person-yr-arglwydd-rhys.html | The Lord Rhys',
        '-> place-ystrad-meurig.html | Ystrad Meurig',
        '-> place-dinerth-castle.html | Dinerth Castle',
        '-> town-aberystwyth.html | Aberystwyth',
        '-> kings-ceredigion.html | The kings of Ceredigion',
    ],
    cy=[
        'Bryngaer o Oes yr Haearn ar ben bryn serth filltir i’r dwyrain o Lanrhystud yng Ngheredigion yw Caer Penrhos, gyda chastell cylchwaith canoloesol wedi’i godi y tu mewn iddi. Mae Cadw yn cymryd mai’r cylchwaith yw’r castell a gododd y tywysog Cadwaladr ap Gruffudd, brawd Owain Gwynedd, yma yn y 1140au.[[cite:cb28-cadw-penrhos,cb28-gh-penrhos]]',
        '|| Lleoliad | Ar ben bryn uwchben cymer Gwyre Fawr a Gwyre Fach, filltir i’r dwyrain o Lanrhystud[[cite:cb28-gh-penrhos]]',
        '|| Math | Bryngaer o Oes yr Haearn gyda chastell cylchwaith canoloesol y tu mewn iddi[[cite:cb28-cadw-penrhos]]',
        '|| Maint | Y fryngaer tua 258 wrth 142 metr; y cylchwaith tua 40 wrth 25 metr[[cite:cb28-gh-penrhos,cb28-cadw-penrhos]]',
        '|| Codi’r castell | 1149, gan Gadwaladr ap Gruffudd[[cite:cb28-lloyd2-llanrhystud]]',
        '|| Gwarchodaeth | Heneb gofrestredig CD094, er 16 Medi 1949[[cite:cb28-cadw-penrhos]]',
        '## Bryn uwchben Gwyre',
        'Mae’r Comisiwn Brenhinol yn disgrifio gwrthgloddiau Caer Penrhos yn coroni copa bryn serth uwchben cymer dwy nant, Gwyre Fawr a Gwyre Fach. Geilw’r bryn yn ‘fan gwylio sy’n edrych yn ddwfn i’r mynyddoedd o gwmpas pen dyffryn Ystwyth ac i’r gorllewin a’r de dros Fae Ceredigion’.[[cite:cb28-gh-penrhos]]',
        'Mae Cadw yn ei galw’n fryngaer wych iawn ar ben bryn amlwg, gyda golygfeydd eang yn enwedig i’r gorllewin a’r de.[[cite:cb28-cadw-penrhos]]',
        'Disgrifiodd Samuel Lewis Lanrhystud yn 1849 fel plwyf naw milltir i’r de wrth orllewin o Aberystwyth, ar y ffordd i Aberteifi. Saif ar lan Bae Ceredigion a’r Wyre yn ei ddyfrhau, a saif y pentref ger aber yr afon honno.[[cite:cb28-lewis-llanrhystyd]] Mae’r eglwys, a gysegrwyd i Sant Rhystud, yn sefyll yn uchel uwchben y pentref ac yn hen iawn.[[cite:cb28-lewis-llanrhystyd]]',
        '## Y Gaer o Oes yr Haearn',
        'Mae’r fryngaer yn llawer hŷn na’r castell. Mae Cadw yn ei dyddio i Oes yr Haearn, yr oes hir o tua 800 CC hyd 74 OC.[[cite:cb28-cadw-penrhos]] Fe’i hamddiffynnir gan fwyaf gan un clawdd, hyd at 4 metr o uchder ar y tu allan a 2 fetr uwchben y tu mewn. Ar y gogledd-orllewin roedd llethr serth y bryn ei hun yn ddigon.[[cite:cb28-cadw-penrhos]]',
        'Mae Coflein, cofnod y Comisiwn Brenhinol, yn rhoi i’r gaer ffurf drionglog neu siâp bwmerang, tua 258 metr o’r gogledd i’r de a 142 metr ar draws. Mae ei mynedfa yn y pen gogledd-ddwyreiniol, ac mae ei hamddiffynfeydd cryfaf yn wynebu’r dwyrain.[[cite:cb28-gh-penrhos]]',
        'Tynnodd awyrennau’r Comisiwn Brenhinol luniau o ddwy ffos arall, tua 40 metr oddi wrth ei gilydd, ar draws gwddf y penrhyn y tu allan i’r fynedfa ogledd-ddwyreiniol honno. Rhoddodd ei arolwg hŷn y prif ragfur hyd at 25 troedfedd o uchder ar y tu allan, o gwmpas ardal siâp aren tua 800 troedfedd wrth 400.[[cite:cb28-gh-penrhos]]',
        '## Y Castell Cylchwaith',
        'Y tu mewn i’r gaer, yn ei phen de-ddwyreiniol, mae’r cylchwaith, tua 40 metr o’r dwyrain i’r gorllewin a 25 metr o’r gogledd i’r de. Mae ei glawdd hyd at 1.5 metr uwchben ei du mewn a 3.5 metr uwchben ffos hyd at 2 fetr o ddyfnder, ac mae ei fynedfa ar y de.[[cite:cb28-cadw-penrhos]]',
        'Galwodd y Comisiwn Brenhinol ef yn ‘gylchfwnt enfawr’, gyda rhagfur 8 troedfedd uwchben ei du mewn a 15 i 25 troedfedd uwchben ffos wedi’i thorri yn y graig. Mae ei borth deheuol yn agor y tu allan i’r fryngaer.[[cite:cb28-gh-penrhos]]',
        'Awgryma Cadw i’r hen gaer wasanaethu’r castell yn feili. Felly cymerodd adeiladwyr y ddeuddegfed ganrif gadarnle o Oes yr Haearn, a oedd eisoes ganrifoedd lawer oed, a’i wneud yn gwrt allanol castell Cymreig newydd.[[cite:cb28-cadw-penrhos]]',
        '## Cadwaladr ap Gruffudd',
        'Cadwaladr oedd trydydd mab Gruffudd ap Cynan, brenin Gwynedd, ac Angharad. Yn 1136 gorymdeithiodd ef a’i frawd hŷn Owain Gwynedd i Geredigion a chipio’i phum castell gogleddol, Aberystwyth yn eu plith.[[cite:g04-dwb-cadwaladr]]',
        'Ar ddiwedd y flwyddyn honno daeth y brodyr yn ôl gyda llu mawr o farchogion mewn llurigau a gwŷr traed a threchu’r gwladychwyr estron yng Nghrug Mawr, heb fod ymhell o Aberteifi. Yn 1137 cipiasant gestyll dwyrain a de Ceredigion, a Chaerfyrddin hefyd.[[cite:g04-dwb-cadwaladr]] Safodd Cadwaladr wrth ochr ei frawd yng Nghorwen yn 1165 a’i helpu i gipio Rhuddlan a Phrestatyn yn 1167. Bu farw ar 29 Chwefror 1172 a’i gladdu yn eglwys gadeiriol Bangor, lle gwelodd Gerallt Gymro feddrod dwbl y ddau frawd yn 1188, ger yr allor fawr.[[cite:g04-dwb-cadwaladr]]',
        'Gadawodd y concwestau hyn Geredigion yn nwylo tŷ Gwynedd. Esbonia J. E. Lloyd fod Cadwaladr yn dal y rhan rhwng Aeron a Dyfi, a’i nai Hywel ab Owain y rhan rhwng Aeron a Theifi.[[cite:cb28-lloyd2-llanrhystud]] Dengys Lloyd fod y castell a gododd Cadwaladr yn Llanrhystud, naw milltir i’r de o Aberystwyth, yn mynd gyda’i ran ef o Geredigion.[[cite:cb28-lloyd2-llanrhystud,cb28-lewis-llanrhystyd]]',
        '## Castell 1149',
        'Yn 1149 cododd Cadwaladr ei gastell yn Llanrhystud. Mae Brut y Tywysogion yn cofnodi iddo ‘godi castell yn Llanrhystud yn gyfan, a rhoi ei ran o Geredigion i’w fab’.[[cite:cb28-brut-llanrhystud,cb28-lloyd2-llanrhystud]]',
        'Mae Lloyd yn ei adrodd yn yr un modd: ‘wedi codi castell yn Llanrhystud, trosglwyddodd’ Cadwaladr ‘ef gyda’i ran o Geredigion i’w fab Cadfan’.[[cite:cb28-lloyd2-llanrhystud]] Mae adroddiad Cadw yn galw’r cylchwaith yn ‘gastell a sefydlwyd gan y Cymro Cadwaladr ap Gruffudd’, gan roi rhifau blynyddoedd y cronicl, 1148 a 1157, lle mae Lloyd yn rhoi 1149 a 1158.[[cite:cb28-cadw-penrhos,cb28-brut-llanrhystud]]',
        'Mae gasetïr cestyll Gatehouse yn rhestru’r safle fel Castell Cadwaladr, Caer Penrhos, felly mae enw’r tywysog ynghlwm wrth y bryn o hyd.[[cite:cb28-gh-penrhos]]',
        '## Hywel ab Owain yn Cipio’r Castell',
        'Mab Owain Gwynedd oedd Hywel ab Owain. Rhoddwyd de Ceredigion iddo yn 1139 a bu’n ymladd drosto drwy’r 1140au a dechrau’r 1150au. Ef hefyd oedd prif fardd telynegol ei oes, a ganai am serch ac am harddwch Gwynedd. Mae wyth o’i gerddi wedi goroesi.[[cite:g1a-dwb-hywel-owain]]',
        'Yn 1150 trawodd Hywel tua’r gogledd. Mae’r cronicl yn cofnodi i ‘Hywel fab Owain ddal ei gefnder, Cadfan fab Cadwaladr, a chipio’i dir a’i gastell’.[[cite:cb28-brut-llanrhystud]] Gyda Llanrhystud yn ei ddwylo, ysgrifenna Lloyd, roedd Hywel bellach yn arglwydd ar dalaith Ceredigion gyfan.[[cite:cb28-lloyd2-llanrhystud]]',
        '## Meibion Gruffudd ap Rhys',
        'Yna daeth tywysogion Deheubarth tua’r gogledd. Roedd Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, ‘yn amddiffyn hawliau tiriogaethol hynafol eu tŷ’, yng ngeiriau Lloyd, a chymerasant oddi ar Hywel y cyfan a ddaliai i’r de o Aeron.[[cite:cb28-lloyd2-llanrhystud]] Gwnaeth Cadell, yr hynaf, Gaerfyrddin yn brifddinas ei deyrnas a oedd yn tyfu.[[cite:cb22-lloyd-cadell]]',
        'Yn 1151 enillodd y brodyr y rhan fwyaf o ogledd Ceredigion ac ailgodi castell Ystrad Meurig.[[cite:cb28-lloyd2-llanrhystud]] Dywed y cronicl iddynt gymryd Ceredigion gyfan oddi ar Hywel ac eithrio un castell ym Mhengwern yn Llanfihangel, ‘ac wedi hynny goresgynasant gastell Llanrhystud o hir ymladd ag ef’.[[cite:cb28-brut-llanrhystud]]',
        'Atebodd Hywel ar unwaith. Cyn diwedd y flwyddyn enillodd y castell yn ôl drwy rym a’i losgi.[[cite:cb28-brut-llanrhystud,cb28-lloyd2-llanrhystud]]',
        '## Castell Rhystud, 1158',
        'Erbyn 1158 roedd castell Llanrhystud ymhlith cestyll Ceredigion a ddaliai Rhys ap Gruffudd. Ym Mehefin y flwyddyn honno rhoddodd yr Iarll Roger o Clare wŷr yn y cestyll ‘a ddaliwyd mor ddiweddar gan Rys’ yn Ystrad Meurig, Castell Hywel, Aberdyfi, Dineirth a Llanrhystud.[[cite:cb27-lloyd-dinerth]]',
        'Mae’r cronicl yn dyddio hyn i drannoeth y cyntaf o Fehefin, pan ‘gadarnhaodd’ yr iarll ‘y castell hwnnw, castell Hwmffre, castell Aberdyfi, castell Dineirth a chastell Rhystud’.[[cite:cb28-brut-llanrhystud]] Dyma’r tro olaf yr enwir y castell ar y bryn.[[cite:cb28-cadw-penrhos]]',
        '## Caer Penrhos Heddiw',
        'Cofrestrwyd Gaer Penrhos ar 16 Medi 1949, yng nghymuned Llanrhystud.[[cite:cb28-cadw-penrhos]] Saif y gaer a’r cylchwaith gyda’i gilydd ar ben y bryn, gwaith Oes yr Haearn a gwaith y tywysogion Cymreig ar yr un tir.[[cite:cb28-cadw-penrhos,cb28-gh-penrhos]]',
        'Yn nyddiau Lewis roedd 1,608 o bobl yn y plwyf islaw, ar draws 8,650 erw, yn nwy drefgordd Llanrhystud-Haminiog a Llanrhystud-Mefenydd.[[cite:cb28-lewis-llanrhystyd]]',
        '## Rhagor i’w Ddarllen',
        '-> person-hywel-ab-owain.html | Hywel ab Owain',
        '-> person-owain-gwynedd.html | Owain Gwynedd',
        '-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys',
        '-> place-ystrad-meurig.html | Ystrad Meurig',
        '-> place-dinerth-castle.html | Castell Dinerth',
        '-> town-aberystwyth.html | Aberystwyth',
        '-> kings-ceredigion.html | Brenhinoedd Ceredigion',
    ],
)

LONG["green-castle-llangain"] = dict(
    en=[
        'Green Castle, Castell Moel, stands above the Tywi in the parish of Llangain, four miles south-south-west of Carmarthen. Two castles share the name: a worn motte and bailey on a knoll, the first castle and head of the old Maenor Gain, and the ruined manor house built later by the Rede family about 550 metres to the north.[[cite:cb28-gh-castellmoel,cb28-gh-greencastle,cb28-lewis-llangain]]',
        '|| Stands | Above the north bank of the Tywi at Llangain, four miles south-south-west of Carmarthen[[cite:cb28-lewis-llangain,cb28-gh-greencastle]]',
        '|| Kind | A worn motte and bailey, and the ruins of a later manor house[[cite:cb28-gh-castellmoel,cb28-gh-greencastle]]',
        '|| Names | Green Castle, Castell Moel, Castle Mole[[cite:cb28-gh-greencastle,cb28-lewis-llangain]]',
        '|| Built | The motte first; the house of the Rede family from about the fifteenth century[[cite:cb28-gh-castellmoel]]',
        '|| Recorded | Coflein 17403 (the house); Dyfed record 2149 (the motte)[[cite:cb28-gh-greencastle,cb28-gh-castellmoel]]',
        '## Maenor Gain',
        'The Royal Commission’s inventory of Carmarthenshire, published in 1917, tells the early story. In the times of the Welsh princes the parish of Llangain was, or held, a tract of land called Maenor Gain.[[cite:cb28-gh-castellmoel]]',
        'This part of the county passed early into Norman hands. One of the newcomers, Alfred Drue, also written Dryve, granted land here to the prior and convent of St Peter at Carmarthen in the time of Bishop Bernard of St Davids, between 1115 and 1147.[[cite:cb28-gh-castellmoel]] St Peter’s church in Carmarthen is recorded from the twelfth century. It was first granted to Battle Abbey but was under the bishop of St Davids by 1125, and the tomb of Sir Rhys ap Thomas lies there today.[[cite:g03-cadw-stpeter-carm]]',
        'His gift was a carucate of land in ‘Egliskein’ with the chapel standing on it, and another carucate at ‘Pentewey’, Pen Tywi. The Commission took Pen Tywi to be the rising ground between the castle mound and the river.[[cite:cb28-gh-castellmoel]]',
        'Bernard himself was an energetic champion of the rights of his see. He struggled against Canterbury to have St Davids recognised as the mother church of Wales, and Gerald of Wales says he sometimes had an archbishop’s cross carried before him on his journeys through the country.[[cite:g28-dwb-bernard]]',
        'Maenor Gain became Manor Gain, and in the Commission’s judgement the mound castle on the hill above the Tywi was the head of the manor.[[cite:cb28-gh-castellmoel]]',
        '## The First Castle',
        'The first Green Castle stood about 600 yards south of the later one, on a knoll with a far wider view. There, the Commission wrote, the lines of a mound-and-bailey castle could still faintly be traced.[[cite:cb28-gh-castellmoel]]',
        'When the new house was built, the name Green Castle went with it, and the first site became ‘the old castle’. The farm beside the knoll still bears that name.[[cite:cb28-gh-castellmoel]]',
        'Later surveyors found the earthwork hard to see. The Dyfed Archaeological Trust and the castle scholar D. J. C. King recorded no traces, but Gatehouse found in a photograph and in air photographs a circle about 20 metres across on the knoll, some 50 metres north of the farm.[[cite:cb28-gh-castellmoel]] Mike Salter describes the worn motte and bailey lying about 550 metres south of the later house.[[cite:cb28-gh-greencastle]]',
        '## Where the Ships Lay',
        'The castle looked over a working river. Samuel Lewis wrote in 1849 that Llangain lies on the north bank of the Tywi, ‘which is here navigable for vessels of considerable burthen’, and that the parish was good corn land.[[cite:cb28-lewis-llangain]]',
        'John Leland came this way in the reign of Henry VIII. He noted that the Tywi meets the sea three miles below Llansteffan castle, and that Llansteffan is five miles from Carmarthen.[[cite:cb28-leland-green]]',
        '‘About a iiii. miles above Llanstufan on the same ri[pe]’, he wrote, ‘is a place or clif caullid Grene Castel, wher that shippes use to ly at ancre.’ Only small boats called balingers went on up to Carmarthen.[[cite:cb28-leland-green]] So Green Castle marked the anchorage where the larger ships bound for Carmarthen lay in the river.[[cite:cb28-leland-green]]',
        '## Llansteffan and Carmarthen',
        'Down the river stands Llansteffan, whose castle controlled an important crossing of the Tywi. Its stone walls of the late twelfth century enclose an Iron Age promontory fort, and its great twin-towered gatehouse was built about 1280.[[cite:f23a-cadw-llansteffan]] In Lewis’s day a ferry still crossed the Tywi from Llansteffan to Ferryside, and the views took in the open bay and the river with its wooded banks.[[cite:f10c-lewis-llansteffan]]',
        'These were contested lands in the twelfth century, and the Welsh princes won them back. In 1146 the sons of Gruffudd ap Rhys, with Hywel ab Owain, captured Carmarthen, and Llansteffan fell into their hands too, leaving the Cymry masters of eastern Dyfed.[[cite:t3e-lloyd-llansteffan-1146]] Samuel Lewis tells how the brothers beat a large force sent to relieve Llansteffan. Maredudd, left in charge, let the besiegers set up their scaling ladders and then, with engines he had made, threw them down from the battlements, and they raised the siege.[[cite:f10c-lewis-llansteffan]] Cadell, the eldest of the brothers, then made Carmarthen the capital of his growing realm.[[cite:cb22-lloyd-cadell]]',
        '## The Rede Family and the New Castle',
        'About the fifteenth century, the Commission wrote, the small lordship passed to an English family called Rede, or Read, and one of them built the new castle.[[cite:cb28-gh-castellmoel]] Mike Salter describes it as an L-shaped medieval house that once belonged to the Rede family.[[cite:cb28-gh-greencastle]]',
        'The house was rebuilt and enlarged. Coflein describes the shattered ruins of a house of the sixteenth or, more likely, the seventeenth century, in which an early wing was taken into a large cross-shaped Renaissance house.[[cite:cb28-gh-greencastle]]',
        'Gatehouse judges that the walls standing now are early modern rather than medieval, though a late medieval house stood on the spot before them.[[cite:cb28-gh-greencastle]]',
        '## Small Tokens and Ivy-Mantled Ruins',
        'Leland, in 1538, saw only ‘small tokens’ of a house or castle at Green Castle, which Coflein takes to be an earlier house on the site.[[cite:cb28-gh-greencastle]] An engraving of 1740 already shows the later house in ruins, much as it is today.[[cite:cb28-gh-greencastle]]',
        'A century on, Lewis found the ruins a fine sight from the parish. The views, he wrote, take in part of the Vale of Tywi, ‘with the ivy-mantled ruins of Green Castle overhanging the river’.[[cite:cb28-lewis-llangain]] He also quoted the antiquary William Camden: ‘it is also called Castle Mole’, the English spelling of Castell Moel.[[cite:cb28-lewis-llangain]]',
        '## What Remains',
        'The ruins are now much overgrown and stand on private land. The largest remains are a great part of the eastern tower and part of the northern tower.[[cite:cb28-gh-greencastle]] Windows, doorways and fireplaces can still be seen in the standing walls.[[cite:cb28-gh-greencastle]]',
        'The records keep the place’s many names: Greencastle, Green Castle, Castle Mole, and Humphreys Castle.[[cite:cb28-gh-greencastle]]',
        '## The Parish of Llangain',
        'In Lewis’s day Llangain was a parish in the hundred of Derllys, with 403 people. Its church, dedicated to Saint Synin, stands on the top of a high rise, looking out over the country and the bay of Carmarthen.[[cite:cb28-lewis-llangain]]',
        'Near Llangain lies Fern Hill, the farm of Dylan Thomas’s aunt Annie and her husband Jim. As a boy Dylan often stayed there in the school holidays, and the farm gave him ‘Fern Hill’, one of his best-loved poems. It also lies behind ‘After the funeral (in memory of Ann Jones)’ and ‘The Peaches’, the first story in Portrait of the Artist as a Young Dog. Ann and her husband lie at Capel Newydd, Llanybri.[[cite:g55-dt-fernhill]]',
        'Llanybri, a village in the neighbouring parish of Llansteffan, had its own poet.[[cite:f10c-lewis-llansteffan]] Lynette Roberts married the poet and editor Keidrych Rhys at Llansteffan in October 1939, with Dylan Thomas as best man. They rented Tŷ Gwyn at Llanybri, and Faber published her Poems, with ‘Poem from Llanybri’, in 1944.[[cite:lr-dwb-llanybri]]',
        '## More to Read',
        '-> place-llansteffan-castle.html | Llansteffan Castle',
        '-> place-carmarthen-castle.html | Carmarthen Castle',
        '-> town-carmarthen.html | Carmarthen',
        '-> person-hywel-ab-owain.html | Hywel ab Owain',
        '-> person-dylan-thomas.html | Dylan Thomas',
        '-> kings-deheubarth.html | The kings of Deheubarth',
    ],
    cy=[
        'Saif Castell Moel, Green Castle, uwchben afon Tywi ym mhlwyf Llan-gain, bedair milltir i’r de-de-orllewin o Gaerfyrddin. Mae dau gastell yn rhannu’r enw: mwnt a beili treuliedig ar fryncyn, y castell cyntaf a phen yr hen Faenor Gain, a’r plasty adfeiliedig a gododd teulu Rede yn ddiweddarach tua 550 metr i’r gogledd.[[cite:cb28-gh-castellmoel,cb28-gh-greencastle,cb28-lewis-llangain]]',
        '|| Lleoliad | Uwchben glan ogleddol Tywi yn Llan-gain, bedair milltir i’r de-de-orllewin o Gaerfyrddin[[cite:cb28-lewis-llangain,cb28-gh-greencastle]]',
        '|| Math | Mwnt a beili treuliedig, ac adfeilion plasty diweddarach[[cite:cb28-gh-castellmoel,cb28-gh-greencastle]]',
        '|| Enwau | Castell Moel, Green Castle, Castle Mole[[cite:cb28-gh-greencastle,cb28-lewis-llangain]]',
        '|| Codi | Y mwnt yn gyntaf; tŷ teulu Rede o tua’r bymthegfed ganrif[[cite:cb28-gh-castellmoel]]',
        '|| Cofnod | Coflein 17403 (y tŷ); cofnod Dyfed 2149 (y mwnt)[[cite:cb28-gh-greencastle,cb28-gh-castellmoel]]',
        '## Maenor Gain',
        'Mae rhestr Comisiwn Brenhinol Sir Gaerfyrddin, a gyhoeddwyd yn 1917, yn adrodd yr hanes cynnar. Yn oes y tywysogion Cymreig roedd plwyf Llan-gain yn ddarn o dir a elwid Maenor Gain, neu’n ei gynnwys.[[cite:cb28-gh-castellmoel]]',
        'Aeth y rhan hon o’r sir yn gynnar i ddwylo’r Normaniaid. Rhoddodd un o’r dyfodiaid, Alfred Drue, a ysgrifennir hefyd Dryve, dir yma i briordy Sant Pedr yng Nghaerfyrddin yn oes yr Esgob Bernard o Dyddewi, rhwng 1115 a 1147.[[cite:cb28-gh-castellmoel]] Cofnodir eglwys Sant Pedr yng Nghaerfyrddin o’r ddeuddegfed ganrif. Fe’i rhoddwyd gyntaf i Abaty Battle ond roedd dan esgob Tyddewi erbyn 1125, ac mae beddrod Syr Rhys ap Thomas yno heddiw.[[cite:g03-cadw-stpeter-carm]]',
        'Ei rodd oedd carucad o dir yn ‘Egliskein’ gyda’r capel yn sefyll arno, a charucad arall ym ‘Mhentewey’, Pen Tywi. Cymerai’r Comisiwn mai Pen Tywi oedd y codiad tir rhwng twmpath y castell a’r afon.[[cite:cb28-gh-castellmoel]]',
        'Roedd Bernard ei hun yn amddiffynnwr egnïol hawliau ei esgobaeth. Brwydrodd yn erbyn Caergaint i gael cydnabod Tyddewi yn fam-eglwys Cymru, a dywed Gerallt Gymro iddo weithiau gael croes archesgob wedi’i chario o’i flaen ar ei deithiau drwy’r wlad.[[cite:g28-dwb-bernard]]',
        'Aeth Maenor Gain yn Manor Gain, ac ym marn y Comisiwn y castell twmpath ar y bryn uwchben Tywi oedd pen y faenor.[[cite:cb28-gh-castellmoel]]',
        '## Y Castell Cyntaf',
        'Safai’r Castell Moel cyntaf tua 600 llath i’r de o’r un diweddarach, ar fryncyn â golygfa lawer ehangach. Yno, ysgrifennodd y Comisiwn, gellid olrhain yn wan linellau castell mwnt a beili o hyd.[[cite:cb28-gh-castellmoel]]',
        'Pan godwyd y tŷ newydd, aeth yr enw Green Castle gydag ef, ac aeth y safle cyntaf yn ‘yr hen gastell’. Mae’r fferm wrth ymyl y bryncyn yn dwyn yr enw hwnnw o hyd.[[cite:cb28-gh-castellmoel]]',
        'Cafodd arolygwyr diweddarach y gwrthglawdd yn anodd ei weld. Ni chofnododd Ymddiriedolaeth Archaeolegol Dyfed na’r ysgolhaig cestyll D. J. C. King olion, ond gwelodd Gatehouse mewn ffotograff ac mewn awyrluniau gylch tua 20 metr ar draws ar y bryncyn, tua 50 metr i’r gogledd o’r fferm.[[cite:cb28-gh-castellmoel]] Mae Mike Salter yn disgrifio’r mwnt a beili treuliedig tua 550 metr i’r de o’r tŷ diweddarach.[[cite:cb28-gh-greencastle]]',
        '## Lle Gorweddai’r Llongau',
        'Edrychai’r castell dros afon brysur. Ysgrifennodd Samuel Lewis yn 1849 fod Llan-gain ar lan ogleddol Tywi, ‘sydd yma’n fordwyol i longau o gryn faint’, a bod y plwyf yn dir ŷd da.[[cite:cb28-lewis-llangain]]',
        'Daeth John Leland y ffordd hon yn oes Harri VIII. Nododd fod Tywi yn cwrdd â’r môr dair milltir islaw castell Llansteffan, a bod Llansteffan bum milltir o Gaerfyrddin.[[cite:cb28-leland-green]]',
        '‘About a iiii. miles above Llanstufan on the same ri[pe]’, ysgrifennodd, ‘is a place or clif caullid Grene Castel, wher that shippes use to ly at ancre.’ Dim ond cychod bach o’r enw balingers a âi ymlaen i Gaerfyrddin.[[cite:cb28-leland-green]] Felly Castell Moel oedd yr angorfa lle gorweddai’r llongau mwy ar eu ffordd i Gaerfyrddin yn yr afon.[[cite:cb28-leland-green]]',
        '## Llansteffan a Chaerfyrddin',
        'I lawr yr afon saif Llansteffan, a’i gastell yn rheoli croesfan bwysig dros Dywi. Mae ei furiau cerrig o ddiwedd y ddeuddegfed ganrif yn amgáu caer bentir o Oes yr Haearn, a chodwyd ei borthdy mawr â dau dŵr tua 1280.[[cite:f23a-cadw-llansteffan]] Yn nyddiau Lewis roedd fferi’n dal i groesi Tywi o Lansteffan i Lan-y-fferi, ac roedd y golygfeydd yn cynnwys y bae agored a’r afon a’i glannau coediog.[[cite:f10c-lewis-llansteffan]]',
        'Tiroedd y bu ymryson drostynt oedd y rhain yn y ddeuddegfed ganrif, ac enillodd y tywysogion Cymreig hwy yn ôl. Yn 1146 cipiodd meibion Gruffudd ap Rhys, gyda Hywel ab Owain, Gaerfyrddin, a syrthiodd Llansteffan i’w dwylo hefyd, gan adael y Cymry yn feistri ar ddwyrain Dyfed.[[cite:t3e-lloyd-llansteffan-1146]] Mae Samuel Lewis yn adrodd sut y trechodd y brodyr lu mawr a anfonwyd i achub Llansteffan. Gadawodd Maredudd, a oedd wrth y llyw, i’r gwarchaewyr osod eu hysgolion dringo, ac yna, â pheiriannau a wnaethai, taflodd hwy i lawr o’r bylchfuriau, a chodasant y gwarchae.[[cite:f10c-lewis-llansteffan]] Yna gwnaeth Cadell, yr hynaf o’r brodyr, Gaerfyrddin yn brifddinas ei deyrnas a oedd yn tyfu.[[cite:cb22-lloyd-cadell]]',
        '## Teulu Rede a’r Castell Newydd',
        'Tua’r bymthegfed ganrif, ysgrifennodd y Comisiwn, aeth yr arglwyddiaeth fach i deulu Seisnig o’r enw Rede, neu Read, a chododd un ohonynt y castell newydd.[[cite:cb28-gh-castellmoel]] Mae Mike Salter yn ei ddisgrifio fel tŷ canoloesol ar ffurf L a fu’n eiddo i deulu Rede.[[cite:cb28-gh-greencastle]]',
        'Ailgodwyd a helaethwyd y tŷ. Mae Coflein yn disgrifio adfeilion drylliog tŷ o’r unfed ganrif ar bymtheg neu, yn fwy tebygol, o’r ail ganrif ar bymtheg, lle’r ymgorfforwyd adain gynnar mewn tŷ Dadeni mawr ar ffurf croes.[[cite:cb28-gh-greencastle]]',
        'Barn Gatehouse yw bod y muriau sy’n sefyll heddiw yn fodern gynnar yn hytrach na chanoloesol, er i dŷ o ddiwedd yr oesoedd canol sefyll ar y fan o’u blaen.[[cite:cb28-gh-greencastle]]',
        '## Arwyddion Bach ac Adfeilion dan Eiddew',
        'Yn 1538 ni welodd Leland ond ‘arwyddion bach’ o dŷ neu gastell yng Nghastell Moel, a chymer Coflein mai tŷ cynharach ar y safle oedd hwnnw.[[cite:cb28-gh-greencastle]] Mae engrafiad o 1740 eisoes yn dangos y tŷ diweddarach yn adfail, yn debyg i’w gyflwr heddiw.[[cite:cb28-gh-greencastle]]',
        'Ganrif yn ddiweddarach, roedd Lewis yn gweld yr adfeilion yn olygfa wych o’r plwyf. Mae’r golygfeydd, ysgrifennodd, yn cynnwys rhan o Ddyffryn Tywi, ‘gydag adfeilion Castell Moel dan eiddew yn crogi uwchben yr afon’.[[cite:cb28-lewis-llangain]] Dyfynnodd hefyd yr hynafiaethydd William Camden: ‘y’i gelwir hefyd yn Castle Mole’, sef y sillafiad Saesneg o Gastell Moel.[[cite:cb28-lewis-llangain]]',
        '## Yr Hyn sy’n Aros',
        'Mae’r adfeilion bellach wedi tyfu’n wyllt ac ar dir preifat. Y gweddillion mwyaf yw rhan fawr o’r tŵr dwyreiniol a rhan o’r tŵr gogleddol.[[cite:cb28-gh-greencastle]] Gellir gweld ffenestri, drysau a lleoedd tân yn y muriau sy’n sefyll o hyd.[[cite:cb28-gh-greencastle]]',
        'Mae’r cofnodion yn cadw enwau niferus y lle: Greencastle, Green Castle, Castle Mole, a Humphreys Castle.[[cite:cb28-gh-greencastle]]',
        '## Plwyf Llan-gain',
        'Yn nyddiau Lewis roedd Llan-gain yn blwyf yn hwndrwd Derllys, gyda 403 o bobl. Saif ei eglwys, a gysegrwyd i Sant Sinin, ar gopa codiad uchel, yn edrych dros y wlad a bae Caerfyrddin.[[cite:cb28-lewis-llangain]]',
        'Ger Llan-gain mae Fern Hill, fferm modryb Dylan Thomas, Annie, a’i gŵr Jim. Yn fachgen arhosai Dylan yno’n aml yng ngwyliau’r ysgol, a rhoddodd y fferm iddo ‘Fern Hill’, un o’i gerddi mwyaf annwyl. Mae hefyd y tu ôl i ‘After the funeral (in memory of Ann Jones)’ a ‘The Peaches’, y stori gyntaf yn Portrait of the Artist as a Young Dog. Gorwedd Ann a’i gŵr yng Nghapel Newydd, Llanybri.[[cite:g55-dt-fernhill]]',
        'Roedd gan Lanybri, pentref ym mhlwyf cyfagos Llansteffan, ei bardd ei hun.[[cite:f10c-lewis-llansteffan]] Priododd Lynette Roberts y bardd a’r golygydd Keidrych Rhys yn Llansteffan ym mis Hydref 1939, gyda Dylan Thomas yn was priodas. Rhentiasant Dŷ Gwyn yn Llanybri, a chyhoeddodd Faber ei Poems, gyda ‘Poem from Llanybri’, yn 1944.[[cite:lr-dwb-llanybri]]',
        '## Rhagor i’w Ddarllen',
        '-> place-llansteffan-castle.html | Castell Llansteffan',
        '-> place-carmarthen-castle.html | Castell Caerfyrddin',
        '-> town-carmarthen.html | Caerfyrddin',
        '-> person-hywel-ab-owain.html | Hywel ab Owain',
        '-> person-dylan-thomas.html | Dylan Thomas',
        '-> kings-deheubarth.html | Brenhinoedd Deheubarth',
    ],
)

PLACES = [
    ("dixton-motte", "Dixton Motte", "Tomen Llandidiwg", "medieval", 51.82005, -2.70072, "medieval", "castle", "",
     "A low moated castle mound in the meadows of the Wye at Dixton, just north-east of Monmouth.",
     "Twmpath castell isel â ffos yn nolydd Gwy yn Llandidiwg, ychydig i’r gogledd-ddwyrain o Drefynwy."),
    ("domen-castell-welshpool", "Domen Castell, Welshpool", "Domen Castell, y Trallwng", "medieval", 52.65883, -3.13983, "1111", "castle", "",
     "The castle mound by the old station in Welshpool, with a bowling green in its bailey, linked with Cadwgan ap Bleddyn of Powys.",
     "Twmpath y castell ger yr hen orsaf yn y Trallwng, gyda lawnt fowlio yn ei feili, a gysylltir â Chadwgan ap Bleddyn o Bowys."),
    ("domen-fawr-tafolwern", "Domen Fawr, Tafolwern", "Domen Fawr, Tafolwern", "medieval", 52.61009, -3.63923, "by 1149", "castle", "",
     "The motte of Owain Cyfeiliog’s court at Tafolwern, where the Iaen meets the Twymyn near Llanbrynmair.",
     "Mwnt llys Owain Cyfeiliog yn Nhafolwern, lle mae Iaen yn cwrdd â Thwymyn ger Llanbryn-mair."),
    ("east-orchard-castle", "East Orchard Castle", "Castell East Orchard", "medieval", 51.40312, -3.39773, "1300s", "castle", "",
     "The ruined manor house of the Berkerolles and the Stradlings above the Thaw near St Athan.",
     "Plasty adfeiliedig teuluoedd Berkerolles a Stradling uwchben afon Ddawan ger Sain Tathan."),
    ("erddig-castle", "Erddig Castle", "Castell Erddig", "medieval", 53.03088, -3.00468, "by 1161", "castle", "",
     "A great motte and bailey on a spur above the Clywedog in Erddig Park, using Wat’s Dyke as its western defence.",
     "Mwnt a beili mawr ar esgair uwchben Clywedog ym Mharc Erddig, gyda Chlawdd Wat yn amddiffynfa orllewinol iddo."),
    ("gaer-penrhos", "Gaer Penrhôs", "Caer Penrhos", "medieval", 52.30492, -4.12517, "1149", "castle", "",
     "An Iron Age hillfort above Llanrhystud with the ringwork castle built inside it by Cadwaladr ap Gruffudd in 1149.",
     "Bryngaer o Oes yr Haearn uwchben Llanrhystud gyda’r castell cylchwaith a gododd Cadwaladr ap Gruffudd y tu mewn iddi yn 1149."),
    ("green-castle-llangain", "Green Castle, Llangain", "Castell Moel, Llan-gain", "medieval", 51.82485, -4.32845, "1100s and later", "castle", "",
     "The old motte of Maenor Gain and the ruined house of the Rede family above the Tywi at Llangain.",
     "Hen fwnt Maenor Gain ac adfail tŷ teulu Rede uwchben Tywi yn Llan-gain."),
]

PHOTOS = {
    "dixton-motte": ("Mound at Dixton, Monmouth - geograph.org.uk - 305745.jpg", "The mound at Dixton, near Monmouth",
                     "Y twmpath yn Llandidiwg, ger Trefynwy", "Philip Halling, CC BY-SA 2.0"),
    "domen-castell-welshpool": ("Steps up to the motte - geograph.org.uk - 6958204.jpg", "The steps up to Domen Castell, Welshpool",
                                "Y grisiau i fyny Domen Castell, y Trallwng", "Penny Mayes, CC BY-SA 2.0"),
    "domen-fawr-tafolwern": ("Part of the Afon Iaen on the edge of Lanbrynmair - geograph.org.uk - 7728548.jpg",
                             "The Afon Iaen near Llanbrynmair, which guarded the court of Tafolwern",
                             "Afon Iaen ger Llanbryn-mair, a warchodai lys Tafolwern", "Jeremy Bolwell, CC BY-SA 2.0"),
    "east-orchard-castle": ("Ruins of East Orchard Castle - geograph.org.uk - 161954.jpg", "The ruins of East Orchard Castle",
                            "Adfeilion Castell East Orchard", "Nigel Homer, CC BY-SA 2.0"),
    "erddig-castle": ("The Motte at Erddig Motte and Bailey Castle - geograph.org.uk - 6086694.jpg", "The motte of Erddig Castle",
                      "Mwnt Castell Erddig", "Jeff Buck, CC BY-SA 2.0"),
    "gaer-penrhos": ("Cwm Wyre - geograph.org.uk - 4185987.jpg", "Cwm Wyre, below Gaer Penrhôs",
                     "Cwm Gwyre, islaw Caer Penrhos", "Ian Medcalf, CC BY-SA 2.0"),
    "green-castle-llangain": ("Castell Moel (Green Castle) - geograph.org.uk - 1771617.jpg", "The ruins of Green Castle, Castell Moel",
                              "Adfeilion Castell Moel, Green Castle", "John Duckfield, CC BY-SA 2.0"),
}
