"""Seven shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b24:
Caer Castell above Rumney (new place "caer-castell"), Caer Licyn on the Wentwood ridge (new place "caer-licyn"),
Caerleon Castle (new place "caerleon-castle"; the Roman fortress keeps its own page "caerleon", which is only linked
here), Carreghofa Castle (new place "carreghofa-castle"), Castell Arnallt by Llanover (new place "castell-arnallt"),
Castell Caer Wedros (new place "castell-caer-wedros") and Castell Coch between the Llia and the Dringarth near
Ystradfellte (new place "castell-coch-ystradfellte"; not the Castell Coch near Cardiff, which has its own page
"castell-coch"). Same format as src/place_long_castle_b01.py. None of the seven had a place, a LONG, GROW or ADD entry
before, so nothing old was taken out.

New sources, prefix cb24-, each opened and read on 7 December 2026: Cadw's full reports on scheduled monuments Caer
Castell Camp, Caer Licyn, Caerleon Castle Mound, the Medieval Tower at Hanbury Arms, Carreghofa Castle, Castle Arnold,
Castell Caer Wedros and Castell Coch, Ystradfellte (report ids 3383, 594, 538, 2967, 160, 2380, 513 and 1023);
Brut y Tywysogion, ed. Williams ab Ithel (1860); J. E. Lloyd, A History of Wales (1911), vols. I and II; William Coxe,
An Historical Tour in Monmouthshire (1801); Gerald of Wales, The Itinerary through Wales (Everyman edition); G. T. Clark,
Mediaeval Military Architecture in England (1884), vol. I; Samuel Lewis, A Topographical Dictionary of Wales (1849,
British History Online: Llandysilio-Gogo, Ystrad-Velltey). Older keys reused for what their notes say (cb17-, cb18-,
cb21-, f8c-, f21a-, f22b-, f24a-, g1b-, g3a-, u0712a-, w3a-, sp-, st-, bk-, g31-).
Left out for want of a source that could be opened here: who raised Caer Castell, Caer Licyn and Castell Coch and when;
any excavation at Castell Arnallt beyond the geophysical survey Cadw mentions; the Montgomeryshire Collections history
of Carreghofa that Lloyd cites. Caer Castell, Caer Licyn and Castell Coch are each known from one or two records, so
those three pages stay close to the 1,150-word floor.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
         "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")
_BRUT = ("ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_GER = ("Giraldus Cambrensis, trans. Sir Richard Colt Hoare (Everyman’s Library, London: J. M. Dent); Internet Archive",
        "Giraldus Cambrensis, cyf. Syr Richard Colt Hoare (Everyman’s Library, Llundain: J. M. Dent); Internet Archive")
_L1 = _AO + "historyofwalesfr01lloyuoft"
_L2 = _AO + "historyofwalesfr02lloyuoft"
_BT = _AO + "brutytywysogiono00cara"
_CX = _AO + "historicaltourin00coxe"

# ---------- shared: Gwent and Gwynllŵg ----------
_s("cb24-lloyd-gwent", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. I, p. 278: Gwynllŵg and the two cantrefs of Gwent", *_LLOYD,
   "The remaining cantref of the old realm of King Glywys lay between the Rhymni and the Usk and took from his son "
   "Gwynllyw the name of Gwynllŵg, surviving as Wentloog; on a height near the mouth of the Usk, looking out over the "
   "marshy flats of the Severn estuary, was the church of Gwynllyw (St Woolos), served by a clas and honoured in the "
   "cantref by many stories of help given to the men of Gwynllŵg in their days of need; Bassaleg was the mother church of "
   "most of the land between the Rhymni and the Ebbw; the two cantrefs of Gwent lay between the Usk, the Wye, the Monnow "
   "and the sea, and a great forest, of which a large part still remains as Wentwood, divided the low land along the "
   "Bristol Channel from the northern uplands, parting the realm into Gwent Is Coed and Gwent Uwch Coed; the seaboard part, "
   "though much the smaller, was the more important and famed for its fertility.",
   "Gorweddai cantref olaf hen deyrnas y Brenin Glywys rhwng Rhymni ac Wysg, a chafodd yr enw Gwynllŵg oddi wrth ei fab "
   "Gwynllyw, enw sy’n aros fel Wentloog; ar fryn ger aber Wysg, yn edrych dros wastadeddau corsiog aber Hafren, safai "
   "eglwys Gwynllyw (St Woolos), a wasanaethid gan glas ac a anrhydeddid yn y cantref gan lawer stori am gymorth i wŷr "
   "Gwynllŵg yn eu dyddiau o angen; Basaleg oedd mameglwys y rhan fwyaf o’r tir rhwng Rhymni ac Ebwy; gorweddai dau "
   "gantref Gwent rhwng Wysg, Gwy, Mynwy a’r môr, a rhannai fforest fawr, y mae rhan helaeth ohoni’n aros fel Coed Gwent, "
   "y tir isel ar hyd Môr Hafren oddi wrth yr ucheldir i’r gogledd, gan rannu’r deyrnas yn Went Is Coed a Gwent Uwch Coed; "
   "y rhan ar lan y môr, er ei bod yn llawer llai, oedd y bwysicaf ac yn enwog am ei ffrwythlondeb.",
   _L1)

# ---------- Caer Castell ----------
_s("cb24-cadw-caercastell", "Cadw, Caer Castell Camp", "Cadw, Gwersyll Caer Castell",
   "Scheduled Monuments – Full Report: Caer Castell Camp (GM216)", *_CADW,
   "A motte and ditch of the medieval period in the community of Rumney, Cardiff; it stands on the edge of a south-east "
   "facing scarp overlooking the Levels and the Bristol Channel; a large circular mound about 3 m high, its top about 30 m "
   "across and slightly dished, with a bank on the north-east edge 2 m high inside, lowered a little at its north end by a "
   "footpath, and a very low bank on the south-west side; to the west the mound is on the very edge of a small ravine with "
   "a very steep drop; on the south there is level ground and no sign of an outer ditch; on the south-east an outer ditch "
   "begins, 3.5 m wide and 3 m deep, with a small outer bank at its southern end, and it continues along the north side, "
   "where the ground drops to 4 m below the top of the mound, ending at the ravine on the west; of national importance "
   "for what it can tell of medieval defence; well preserved, with a strong likelihood of buried structures and deposits.",
   "Mwnt a ffos o’r cyfnod canoloesol yng nghymuned Tredelerch, Caerdydd; saif ar ymyl llethr sy’n wynebu’r de-ddwyrain gan "
   "edrych dros y Gwastadeddau a Môr Hafren; twmpath crwn mawr tua 3 m o uchder, ei gopa tua 30 m ar draws ac ychydig yn "
   "bantiog, â chlawdd ar yr ymyl gogledd-ddwyreiniol 2 m o uchder y tu mewn, wedi’i ostwng ychydig yn ei ben gogleddol gan "
   "lwybr troed, a chlawdd isel iawn ar yr ochr dde-orllewinol; i’r gorllewin mae’r twmpath ar union ymyl ceunant bach â "
   "chwymp serth iawn; i’r de mae tir gwastad a dim ôl ffos allanol; i’r de-ddwyrain mae ffos allanol yn dechrau, 3.5 m o "
   "led a 3 m o ddyfnder, â chlawdd allanol bach yn ei phen deheuol, ac mae’n parhau ar hyd yr ochr ogleddol, lle mae’r tir "
   "yn disgyn i 4 m islaw copa’r twmpath, gan orffen wrth y ceunant i’r gorllewin; o bwys cenedlaethol am yr hyn a all ei "
   "ddweud am amddiffyn yn yr Oesoedd Canol; mewn cyflwr da, gyda phob tebygolrwydd o adeiladwaith a dyddodion dan y ddaear.",
   _SAM + "3383")
_s("cb24-coxe-rumney", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 8, pp. 61–64: St Melons, Rumney and Castleton", *_COXE,
   "The counties of Monmouth and Glamorgan are separated by the Rumney; three miles from St Melons, close to the high road "
   "from Newport to Cardiff, is Rumney church, dedicated to St Augustine, a very large building 180 feet long, granted by "
   "William, Earl of Gloucester, to the abbey of Bristol; it stands a quarter of a mile from the bridge over the Rumney, "
   "which is here a mountain torrent; in Welsh the river was anciently called the Elarch, or the Swan river; the road below "
   "overlooks the whole of the level of Wentloog, rescued by human industry from the sea; Castleton takes its name from an "
   "ancient castle probably built or held by the Normans to keep their conquest of Wentloog. In a note, two small "
   "encampments near Rumney described for Coxe by Mr Evans and surveyed by Mr Morris: one near Pen y Pil, between an oval "
   "and a polygon, on an abrupt eminence near a small stream that rises under its north-west side, scarcely 50 yards long "
   "and 40 broad, the entrenchments deep, the bank on the north and east about eleven yards high and the slope on the south "
   "and west much greater, thrown up on the edge of a deep dingle, its entrance on the south-east facing the lower road "
   "from St Melons to Rumney; the other on the steep banks of the Rumney a quarter of a mile above the bridge, almost "
   "D-shaped, meant to guard the crossing.",
   "Mae afon Rhymni yn gwahanu siroedd Mynwy a Morgannwg; dair milltir o Laneirwg, yn agos at y briffordd o Gasnewydd i "
   "Gaerdydd, mae eglwys Tredelerch, a gysegrwyd i Sant Awstin, adeilad mawr iawn 180 troedfedd o hyd, a roddwyd gan "
   "Wiliam, Iarll Caerloyw, i abaty Bryste; saif chwarter milltir o’r bont dros Rymni, sy’n llifeiriant mynydd yma; yn "
   "Gymraeg gelwid yr afon gynt yr Elarch, sef afon yr Alarch; mae’r ffordd islaw yn edrych dros holl wastadedd Gwynllŵg, "
   "a achubwyd o’r môr gan lafur dyn; cafodd Cas-bach ei enw oddi wrth hen gastell a godwyd neu a ddaliwyd gan y "
   "Normaniaid, yn ôl pob tebyg, i gadw eu goresgyniad ar Wynllŵg. Mewn nodyn, dau wersyll bach ger Tredelerch a "
   "ddisgrifiwyd i Coxe gan Mr Evans ac a fesurwyd gan Mr Morris: un ger Pen-y-pil, rhwng hirgrwn a pholygon, ar dwyn "
   "serth ger nant fach sy’n tarddu dan ei ochr ogledd-orllewinol, prin 50 llath o hyd a 40 o led, y ffosydd yn ddwfn, y "
   "clawdd ar y gogledd a’r dwyrain tua un llath ar ddeg o uchder a’r llethr ar y de a’r gorllewin yn llawer mwy, wedi’i "
   "godi ar ymyl pant dwfn, a’i fynedfa ar y de-ddwyrain yn wynebu’r ffordd isaf o Laneirwg i Dredelerch; y llall ar "
   "lannau serth Rhymni chwarter milltir uwchben y bont, bron ar ffurf D, i warchod y groesfan.",
   _CX)

# ---------- Caer Licyn ----------
_s("cb24-cadw-licyn", "Cadw, Caer Licyn", "Cadw, Caer Licyn",
   "Scheduled Monuments – Full Report: Caer Licyn (MM043)", *_CADW,
   "A medieval motte and bailey in the community of Langstone, Newport, on the top of the Wentwood ridge, overlooking the "
   "coastal plain to the south-east and the Usk valley to the north-west; the motte is a small stony mound 7 m across and "
   "up to 2.5 m high on the north-west side of the site beside the modern lane; the bailey is roughly circular and covers "
   "about 2 acres, a flat area bounded by a low bank, highest on the north-east side at up to 2.5 m and up to 2 m round "
   "the rest of the circuit, with a stretch of ditch on the north-east about 4 m wide and 1 m deep and an outer bank up to "
   "1.5 m high on the east; recent surveys have questioned this reading and proposed a Bronze Age cairn inside Iron Age "
   "ramparts, but no investigation has been done to confirm it; of national importance for what it can tell of medieval "
   "defence, and likely to hold evidence of its date, building and use.",
   "Mwnt a beili canoloesol yng nghymuned Langstone, Casnewydd, ar ben crib Coed Gwent, yn edrych dros wastatir yr arfordir "
   "i’r de-ddwyrain a dyffryn Wysg i’r gogledd-orllewin; twmpath bach caregog yw’r mwnt, 7 m ar draws a hyd at 2.5 m o "
   "uchder, ar ochr ogledd-orllewinol y safle wrth ymyl y lôn fodern; mae’r beili tua chrwn ac yn cwmpasu tua 2 erw, llecyn "
   "gwastad â chlawdd isel o’i gwmpas, ar ei uchaf ar yr ochr ogledd-ddwyreiniol hyd at 2.5 m a hyd at 2 m o gwmpas gweddill "
   "y cylch, gyda darn o ffos ar y gogledd-ddwyrain tua 4 m o led ac 1 m o ddyfnder a chlawdd allanol hyd at 1.5 m o uchder "
   "ar y dwyrain; mae arolygon diweddar wedi amau’r dehongliad hwn gan awgrymu carnedd o’r Oes Efydd o fewn rhagfuriau o "
   "Oes yr Haearn, ond ni wnaed gwaith ymchwil i gadarnhau hynny; o bwys cenedlaethol am yr hyn a all ei ddweud am amddiffyn "
   "canoloesol, ac yn debyg o gadw tystiolaeth am ei oed, ei adeiladu a’i ddefnydd.",
   _SAM + "594")
_s("cb24-coxe-caerlicyn", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, Appendix: addition to chapter 5 (Coed y Caerau, Kemeys Folly and Caerlicyn)", *_COXE,
   "After Coxe left Monmouthshire, Mr Evans visited at his request the chain of encampments on the summit of the ridge "
   "from near Cat’s Ash to the Pencamawr, which he supposed to mark a British or perhaps Roman road from the Julia Strata "
   "to Monmouth: Coed y Caerau, about two miles and a half from Caerleon, three circular camps joined together, two of them "
   "with a double rampart; half a mile further, at Kemeys Folly, an oblong camp of Roman character, three miles from "
   "Caerleon; and a quarter of a mile from Kemeys Folly, Caerlicyn, ‘a circular encampment, with a tumulus on its northern "
   "side’, which might have been an exploratory camp or used for guarding cattle, and is supposed to take its name from "
   "Lycyn, a British chieftain who posted himself there after the departure of the Romans; the camps are very strong and, "
   "though high, supplied with springs of water; the chain continued along central Monmouthshire towards Monmouth.",
   "Wedi i Coxe adael sir Fynwy, ymwelodd Mr Evans ar ei gais â’r gadwyn o wersylloedd ar ben y grib o ymyl Cat’s Ash i’r "
   "Pencamawr, a dybiai ef eu bod yn nodi ffordd Frythonig neu Rufeinig efallai o’r Julia Strata i Drefynwy: Coed y Caerau, "
   "tua dwy filltir a hanner o Gaerllion, tri gwersyll crwn ynghyd, dau ohonynt â rhagfur dwbl; hanner milltir ymhellach, "
   "yn Kemeys Folly, gwersyll hirsgwar o gymeriad Rhufeinig, dair milltir o Gaerllion; a chwarter milltir o Kemeys Folly, "
   "Caerlicyn, ‘gwersyll crwn, â thwmpath ar ei ochr ogleddol’, a allai fod yn wersyll gwylio neu’n lloc i warchod "
   "gwartheg, ac y tybir iddo gael ei enw oddi wrth Licyn, pennaeth Brythonig a ymsefydlodd yno wedi i’r Rhufeiniaid "
   "ymadael; mae’r gwersylloedd yn gryf iawn ac, er eu bod yn uchel, yn cael dŵr o ffynhonnau; parhâi’r gadwyn ar draws "
   "canol sir Fynwy tua Threfynwy.",
   _CX)
_s("cb24-coxe-pencamawr", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 5, pp. 35–36: Wentwood and the Pencamawr", *_COXE,
   "Wentwood, a large forest remarkable in the history of Monmouthshire, once of very considerable extent but now 2,170 "
   "acres, still a continued tract of forest with only a few cottages and the lodge; from the Pencamawr (Pen y cae mawr, "
   "the height of the great enclosure), a high point of the ridge which stretches from the Trelleck hills through "
   "mid-Monmouthshire and ends near Caerleon, Coxe looked down on the rich vales watered by the winding Usk, bounded to "
   "the west by the hills from Pontypool to the mountains above Abergavenny, and first saw the Sugar Loaf and Skirrid.",
   "Coed Gwent, fforest fawr nodedig yn hanes sir Fynwy, a fu unwaith yn eang iawn ond sydd bellach yn 2,170 erw, yn "
   "llain ddi-dor o fforest o hyd heb ond ychydig fythynnod a’r porthordy; o’r Pencamawr (Pen y cae mawr), man uchel ar y "
   "grib sy’n ymestyn o fryniau Tryleg drwy ganol sir Fynwy ac yn gorffen ger Caerllion, edrychodd Coxe i lawr ar y "
   "dyffrynnoedd cyfoethog a ddyfrheir gan yr Wysg droellog, wedi’u ffinio i’r gorllewin gan y bryniau o Bont-y-pŵl i’r "
   "mynyddoedd uwchben y Fenni, a gwelodd y Pen-y-fâl a’r Ysgyryd am y tro cyntaf.",
   _CX)
_s("cb24-coxe-wentwood", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 31: the castles round the chase of Wentwood", *_COXE,
   "The author of the Secret Memoirs of Monmouthshire says six castles compassed the forest or chase of Wentwood, Dinham, "
   "Penhow, Pencoed, Llanfaches, Llanfair and Castroggy, the seats of the principal tenants of Wentwood; Coxe thinks most "
   "were probably built by the family of Clare, who subdued this part of Monmouthshire, to curb the native people, ‘a "
   "bold and spirited race’, and to secure their conquests by a chain of small fortresses.",
   "Dywed awdur Secret Memoirs of Monmouthshire fod chwe chastell o amgylch fforest neu helfa Coed Gwent, Dinham, Pen-hw, "
   "Pencoed, Llanfaches, Llanfair a Chas-troggy, cartrefi prif denantiaid Coed Gwent; tybia Coxe i’r rhan fwyaf ohonynt "
   "gael eu codi gan deulu Clare, a oresgynnodd y rhan hon o sir Fynwy, i ffrwyno’r brodorion, ‘a bold and spirited "
   "race’, ac i ddiogelu eu concwest â chadwyn o amddiffynfeydd bychain.",
   _CX)
_s("cb24-lloyd-morgan", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 652–654, 674 and 712–713: Morgan ap Hywel of Caerleon", *_LLOYD,
   "In 1217 Llywelyn’s ally Morgan ap Hywel was attacked by the Earl Marshal and deprived of his ancestral seat of "
   "Caerleon; in the peace of March 1218 Llywelyn did not succeed in winning back Caerleon for him; Morgan sued the Earl "
   "Marshal for Caerleon in the king’s court in 1220, but despite threatening proceedings by the crown Caerleon was in "
   "the earl’s possession at his death; in 1231 Llywelyn came to Caerleon, a Marshal stronghold defended by Morgan ap "
   "Hywel, who hoped by the king’s favour to recover it for his house, and the town was destroyed but the castle resisted; "
   "Morgan of Caerleon, holding the commotes of Edlygion in Gwynllŵg and Llebenydd in Gwent, but not Caerleon itself, "
   "died a little before 15 March 1248.",
   "Yn 1217 ymosododd yr Iarll Marshal ar Forgan ap Hywel, cynghreiriad Llywelyn, a’i amddifadu o Gaerllion, eisteddfa ei "
   "hynafiaid; yn heddwch Mawrth 1218 methodd Llywelyn ag adennill Caerllion iddo; erlynodd Morgan yr Iarll Marshal am "
   "Gaerllion yn llys y brenin yn 1220, ond er gwaethaf bygythion y goron roedd Caerllion yn eiddo i’r iarll pan fu farw; "
   "yn 1231 daeth Llywelyn i Gaerllion, cadarnle i’r Marshal a amddiffynnid gan Forgan ap Hywel, a obeithiai ei adennill "
   "i’w dylwyth drwy ffafr y brenin, a dinistriwyd y dref ond safodd y castell; bu farw Morgan o Gaerllion, a ddaliai "
   "gymydau Edlygion yng Ngwynllŵg a Llebenydd yng Ngwent, ond nid Caerllion ei hun, ychydig cyn 15 Mawrth 1248.",
   _L2)

# ---------- Caerleon ----------
_s("cb24-cadw-caerleon", "Cadw, Caerleon Castle Mound", "Cadw, Twmpath Castell Caerllion",
   "Scheduled Monuments – Full Report: Caerleon Castle Mound (MM014)", *_CADW,
   "A motte and bailey castle built over the south-eastern corner of the Roman legionary fortress of Isca Silurium; it "
   "existed before 1086, when Domesday refers to land in the ‘castlery of Caerleon’, and was probably founded in the "
   "Norman advance from Chepstow led by William fitz Osbern and his son between 1067 and 1075; the enormous motte, known "
   "locally as ‘The Mynde’, rises some 10 m above its former bailey and more above the fall of ground to the north and "
   "east; it partly overlies the south-eastern wall of the fortress, found when a tunnel was dug into the motte in 1878, "
   "and the bailey, which reached south-west towards the Roman south-east gate and overlies a Roman bath house outside the "
   "walls found in 1848, was entered on the south where the medieval bridge over the Usk met its defences, beside a "
   "13th-century angle tower by the Hanbury Arms; the motte carried a massive stone building, probably a shell keep, "
   "recorded by several early antiquaries, which collapsed in the 18th century, all its stone being removed, when a "
   "spiral path was made to the lowered summit; stairs up the side of the motte were guarded by a twin-towered gatehouse, "
   "part of which survives in a garden feature; held early in the 12th century by Robert de Chandos, it later passed to "
   "the Welsh lord of Caerleon Iorwerth ab Owain, who held it, apart from 1171–73 when Henry II seized it, until his death; "
   "in 1217 William Marshal the Elder seized it from Iorwerth’s grandson Morgan ap Hywel, who sued for it in the king’s "
   "court and was found the rightful owner, and fought to regain it into the 1230s, but his family never recovered "
   "Caerleon; in 1245 it passed to the de Clares, then through Richard, Duke of York, to Elizabeth, wife of Henry VII, "
   "and was granted to William Herbert of Raglan; in 1622 it was ‘decayed and utterly ruinated’; one of the earliest and "
   "largest mottes in Wales and the Marches, of national importance.",
   "Castell mwnt a beili a godwyd dros gornel dde-ddwyreiniol caer y lleng Rufeinig, Isca Silurium; roedd yno cyn 1086, pan "
   "sonia Domesday am dir yn ‘castellaeth Caerllion’, ac fe’i sefydlwyd yn ôl pob tebyg yn ystod ymdaith y Normaniaid o "
   "Gas-gwent dan William fitz Osbern a’i fab rhwng 1067 a 1075; mae’r mwnt anferth, a elwir yn lleol ‘The Mynde’, yn codi "
   "tua 10 m uwchlaw ei hen feili a mwy na hynny uwchlaw’r tir sy’n disgyn i’r gogledd a’r dwyrain; mae’n gorwedd yn rhannol "
   "dros fur de-ddwyreiniol y gaer, a ganfuwyd pan dyllwyd twnnel i’r mwnt yn 1878, ac roedd mynedfa’r beili, a ymestynnai "
   "i’r de-orllewin tua phorth de-ddwyreiniol y Rhufeiniaid ac sy’n gorwedd dros faddondy Rhufeinig y tu allan i’r muriau a "
   "ganfuwyd yn 1848, ar y de lle cyfarfu’r bont ganoloesol dros Wysg â’i amddiffynfeydd, wrth ymyl tŵr cornel o’r 13eg "
   "ganrif ger yr Hanbury Arms; roedd adeilad carreg anferth ar y mwnt, gorthwr cragen yn ôl pob tebyg, a gofnodwyd gan "
   "sawl hynafiaethydd cynnar, a gwympodd yn y 18fed ganrif, a symudwyd ei holl gerrig, pan wnaed llwybr troellog i’r copa a "
   "ostyngwyd; gwarchodid y grisiau i fyny ochr y mwnt gan borthdy â dau dŵr, y mae rhan ohono’n aros mewn nodwedd gardd; "
   "fe’i daliwyd ar ddechrau’r 12fed ganrif gan Robert de Chandos, ac wedyn aeth i arglwydd Cymreig Caerllion, Iorwerth ab "
   "Owain, a’i daliodd, ac eithrio 1171–73 pan gipiodd Harri II ef, hyd ei farw; yn 1217 cipiodd William Marshal yr Hynaf "
   "ef oddi ar ŵyr Iorwerth, Morgan ap Hywel, a’i hawliodd yn llys y brenin, lle cafwyd mai ef oedd y perchennog cyfreithlon, "
   "ac a ymladdodd i’w adennill hyd y 1230au, ond nid adenillodd ei deulu Gaerllion byth; yn 1245 aeth i deulu Clare, wedyn "
   "drwy Richard, Dug Efrog, i Elisabeth, gwraig Harri VII, a rhoddwyd ef i William Herbert o Raglan; yn 1622 roedd ‘decayed "
   "and utterly ruinated’; un o’r mwntiau cynharaf a mwyaf yng Nghymru a’r Mers, o bwys cenedlaethol.",
   _SAM + "538")
_s("cb24-cadw-hanbury", "Cadw, Medieval Tower at Hanbury Arms", "Cadw, Tŵr Canoloesol yr Hanbury Arms",
   "Scheduled Monuments – Full Report: Medieval Tower at Hanbury Arms (MM037)", *_CADW,
   "A medieval tower that once capped the south-eastern corner of the bailey of Caerleon Castle, just above the western "
   "bank of the Usk and a former defended quay; round, of roughly squared sandstone rubble much patched with brick, it "
   "rises one storey above an unlit basement to 4.5 m; tall narrow splayed arrow loops with squared bases and yellowish "
   "Dundry limestone dressings face along the old curtain walls and probably date from the remodelling of the castle by "
   "the younger William Marshal early in the 13th century; a doorway through its base to the quay and a curving stair "
   "probably belong to its taking into the Hanbury Arms in the 17th or 18th century; a stub of curtain wall runs west; "
   "the chief surviving masonry of one of the largest and most important early castles of the region, sharing its arrow "
   "loops with other Marshal castles in south-east Wales such as Chepstow and Usk.",
   "Tŵr canoloesol a safai gynt ar gornel dde-ddwyreiniol beili Castell Caerllion, ychydig uwchlaw glan orllewinol Wysg a "
   "hen gei amddiffynedig; mae’n grwn, o rwbel tywodfaen wedi’i sgwario’n fras a’i glytio’n helaeth â brics, ac yn codi un "
   "llawr uwchlaw seler dywyll i 4.5 m; mae saethdyllau tal cul â gwaelodion sgwâr a thrimiau o galchfaen melynaidd Dundry "
   "yn wynebu ar hyd yr hen lenfuriau, o gyfnod ailwampio’r castell gan William Marshal yr Ieuaf ar ddechrau’r 13eg ganrif "
   "yn ôl pob tebyg; mae drws drwy ei waelod i’r cei a grisiau crwm yn perthyn, mae’n debyg, i’w gymryd i mewn i’r Hanbury "
   "Arms yn yr 17eg neu’r 18fed ganrif; mae darn o lenfur yn rhedeg tua’r gorllewin; prif waith maen sy’n aros o un o "
   "gestyll cynnar mwyaf a phwysicaf y rhanbarth, ac mae ei saethdyllau’n debyg i rai cestyll eraill y Marshal yn ne-ddwyrain "
   "Cymru, megis Cas-gwent a Brynbuga.",
   _SAM + "2967")
_s("cb24-lloyd-caerleon-early", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 395 and 443: the first Norman lords of Caerleon", *_LLOYD,
   "At the death of William I, Wigmore, Clifford, Ewias Harold and Caerleon were the westernmost outposts of Norman rule, "
   "and the conquest of Gwent beyond Earl William’s work was at most represented by Turstin fitz Rolf’s castle at Caerleon "
   "with a little tilled land around it; under Henry I Winibald held Caerleon as Turstin’s successor, holding it through "
   "the whole reign, and was succeeded there by his son Roger.",
   "Pan fu farw Gwilym I, Wigmore, Clifford, Ewias Harold a Chaerllion oedd allbyst mwyaf gorllewinol rheolaeth y "
   "Normaniaid, ac nid oedd y goncwest yng Ngwent y tu hwnt i waith Iarll William yn fwy na chastell Turstin fitz Rolf yng "
   "Nghaerllion a thipyn o dir âr o’i gwmpas; dan Harri I daliai Winibald Gaerllion yn olynydd i Turstin, drwy gydol y "
   "deyrnasiad, a’i fab Roger a’i dilynodd yno.",
   _L2)
_s("cb24-brut-1171", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, pp. 213–215: the year 1171 at Caerleon", "Brut y Tywysogion, " + _BRUT[0], "Brut y Tywysogion, " + _BRUT[1],
   "The king went into South Wales and came to Caerleon upon Usk and took the city; then Iorwerth son of Owain, with his "
   "sons Owain and Hywel, and Morgan son of Seisyll son of Dyfnwal, whose mother Angharad (Dyddgu in other texts) was "
   "Iorwerth’s sister, and many others, destroyed the town of Caerleon and burned all to the castle, and laid the country "
   "nearly waste.",
   "Aeth y brenin i Ddeheubarth a dod i Gaerllion ar Wysg a chipio’r ddinas; yna dinistriodd Iorwerth ab Owain, gyda’i "
   "feibion Owain a Hywel, a Morgan ap Seisyll ap Dyfnwal, yr oedd ei fam Angharad (Dyddgu mewn testunau eraill) yn chwaer i "
   "Iorwerth, a llawer eraill, dref Caerllion a llosgi’r cyfan hyd at y castell, a diffeithio’r wlad bron i gyd.",
   _BT)
_s("cb24-coxe-caerleon", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapters 10–11, pp. 82–83 and 97–99: the castle of Caerleon", *_COXE,
   "The castle works ran between the south side of the Roman wall and the Usk, beyond a round tower near the Hanbury "
   "Arms, which shows the early style of fortification in its round-arched doorway and embrasures; Domesday shows a castle "
   "at Caerleon at the Conquest; no remains are left of the tower Giraldus called gigantic, but its mound is entire, an "
   "artificial eminence 300 yards round at the base and 90 at the summit; Thomas Churchyard in Queen Elizabeth’s reign "
   "called it ‘A castle very old, / That may not be forgot, / It stands upon a forced hill, / Not far from flowing flood’; "
   "the walls of the tower were not less than forty feet high in the middle of the 18th century, but were loosened by "
   "the severe frost of 1739 and fell in huge fragments; the greater part of the stone was sold to a currier, who built a "
   "house with it; Coxe saw massive foundations near the summit, with slate, glazed tiles and charred wood. Before Newport "
   "castle was built there was no other strong fortress between Chepstow and Cardiff, so Caerleon was the object of "
   "contention between the English and the Welsh and gave its holder the rule of a wide region; for a time it was the seat "
   "of a line descended from Gruffudd, prince of South Wales, who styled themselves lords of Caerleon; Iorwerth and Morgan, "
   "the sons of Owain, recovered it from Robert de Chandos; Henry II seized and garrisoned it in 1171 on his way to "
   "Ireland; Iorwerth besieged and took it again, and his son Hywel reduced the greater part of Nether Went; after doing "
   "homage Iorwerth had livery of the castle and lordship of Caerleon.",
   "Rhedai gwaith y castell rhwng ochr ddeheuol y mur Rhufeinig ac Wysg, y tu hwnt i dŵr crwn ger yr Hanbury Arms, sy’n "
   "dangos dull cynnar o gaerog yn ei ddrws bwaog crwn a’i fylchau; dengys Domesday fod castell yng Nghaerllion adeg y "
   "Goncwest; nid oes olion o’r tŵr a alwodd Gerallt yn anferth, ond mae ei dwmpath yn gyfan, bryncyn o waith dyn 300 llath "
   "o gwmpas ei droed a 90 ar ei gopa; galwodd Thomas Churchyard ef yn nheyrnasiad Elisabeth ‘A castle very old, / That may "
   "not be forgot, / It stands upon a forced hill, / Not far from flowing flood’; roedd muriau’r tŵr o leiaf ddeugain "
   "troedfedd o uchder ganol y 18fed ganrif, ond fe’u llaciwyd gan rew caled 1739 a syrthiasant yn dalpiau mawr; gwerthwyd "
   "y rhan fwyaf o’r cerrig i grwyndwr, a gododd dŷ â hwy; gwelodd Coxe sylfeini anferth ger y copa, gyda llechi, teils "
   "gwydrog a choed golosgedig. Cyn codi castell Casnewydd nid oedd caer gref arall rhwng Cas-gwent a Chaerdydd, felly bu "
   "Caerllion yn asgwrn cynnen rhwng y Saeson a’r Cymry a rhoddai i’w deiliad reolaeth ar ardal eang; am gyfnod bu’n gartref "
   "i linach yn disgyn o Ruffudd, tywysog y De, a’u galwai eu hunain yn arglwyddi Caerllion; adenillodd Iorwerth a Morgan, "
   "meibion Owain, ef oddi ar Robert de Chandos; cipiodd Harri II ef a gosod garsiwn ynddo yn 1171 ar ei ffordd i "
   "Iwerddon; gwarchaeodd Iorwerth arno a’i gipio eto, a darostyngodd ei fab Hywel y rhan fwyaf o Went Is Coed; wedi talu "
   "gwrogaeth cafodd Iorwerth y castell ac arglwyddiaeth Caerllion.",
   _CX)
_s("cb24-gerald-caerleon", "Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerarium",
   "The Itinerary through Wales, book I, chapter V, pp. 50–51: Caerleon", *_GER,
   "In 1188 Gerald and Archbishop Baldwin passed from Usk through Caerleon to Newport, crossing the Usk three times; "
   "Caerleon means the city of the Legions, where the Roman legions used to winter; it was of undoubted antiquity, "
   "handsomely built of masonry with courses of brick by the Romans, and many signs of its old splendour could still be "
   "seen: immense palaces once with gilded roofs, ‘a tower of prodigious size’, remarkable hot baths, remains of temples "
   "and theatres, all within fine walls partly still standing, with buildings, aqueducts and passages underground, and "
   "stoves sending heat through narrow tubes up the walls; the martyrs Julius and Aaron were buried there, each with a "
   "church, and there had been three fine churches, the third the metropolitan church of Wales.",
   "Yn 1188 aeth Gerallt a’r Archesgob Baldwin o Frynbuga drwy Gaerllion i Gasnewydd, gan groesi Wysg deirgwaith; ystyr "
   "Caerllion yw dinas y Llengoedd, lle gaeafai’r llengoedd Rhufeinig; roedd yn hen iawn, wedi’i hadeiladu’n hardd o waith "
   "maen â rhesi o frics gan y Rhufeiniaid, a gellid gweld llawer o olion ei hen ysblander o hyd: palasau anferth a fu â "
   "thoeau goreurog, ‘tŵr o faint aruthrol’, baddonau poeth hynod, olion temlau a theatrau, i gyd o fewn muriau braf a "
   "rhannau ohonynt yn sefyll o hyd, ac adeiladau, traphontydd dŵr a llwybrau dan y ddaear, a ffwrneisi’n anfon gwres drwy "
   "bibellau cul i fyny’r muriau; claddwyd y merthyron Julius ac Aaron yno, a chanddynt eglwys yr un, a bu yno dair eglwys "
   "hardd, a’r drydedd oedd eglwys fetropolitan Cymru.",
   _AO + "itinerarythroug00girauoft")
_s("cb24-clark-caerleon", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 110–111 and 142: Caerleon", *_CLARK,
   "Caerleon, between Newport and Usk, though founded by a Norman on an earlier site connected with very celebrated Roman "
   "remains, ‘was the heritage of a Welsh family, and continued long in their occupation’; at Abergavenny Castle William "
   "de Braose slaughtered in 1175 a number of unarmed Welshmen in revenge for the death of his uncle, Henry of Hereford; "
   "at Caerleon, as at Wallingford, Hinckley and Leicester, the walls of the shell keep on the mound are gone.",
   "Er i Gaerllion, rhwng Casnewydd a Brynbuga, gael ei sefydlu gan Norman ar safle cynharach a gysylltir ag olion "
   "Rhufeinig enwog iawn, ‘was the heritage of a Welsh family, and continued long in their occupation’; yng nghastell y "
   "Fenni lladdodd William de Braose yn 1175 nifer o Gymry diarfog i ddial am farw ei ewythr, Harri o Henffordd; yng "
   "Nghaerllion, fel yn Wallingford, Hinckley a Chaerlŷr, mae muriau’r gorthwr ar y twmpath wedi mynd.",
   _AO + "medivalmilitarya01clar")

# ---------- Carreghofa ----------
_s("cb24-cadw-carreghofa", "Cadw, Carreghofa Castle", "Cadw, Castell Carreghwfa",
   "Scheduled Monuments – Full Report: Carreghofa Castle (MG214)", *_CADW,
   "A well-preserved castle ringwork of the medieval period in the community of Carreghofa, Powys, scheduled on 11 July "
   "1988; a promontory ringwork defined by a half-circle bank about 1.5 m high and 1–2 m wide with an outer ditch about "
   "4 m wide; the inside is about 30 m north to south and up to 15 m across, with no features except a small hollow, and "
   "no sign of an entrance; it is not certainly identified as Carreghofa Castle; of national importance for what it can "
   "tell of medieval settlement, organisation and defence, an important part of the medieval landscape, with considerable "
   "archaeological potential.",
   "Cylchfur castell o’r cyfnod canoloesol mewn cyflwr da yng nghymuned Carreghwfa, Powys, a gofrestrwyd ar 11 Gorffennaf "
   "1988; cylchfur pentir wedi’i ffurfio gan glawdd hanner cylch tua 1.5 m o uchder ac 1–2 m o led â ffos allanol tua 4 m o "
   "led; mae’r tu mewn tua 30 m o’r gogledd i’r de a hyd at 15 m ar draws, heb nodweddion ond pant bach, a dim ôl mynedfa; "
   "nid yw’n sicr mai Castell Carreghwfa ydyw; o bwys cenedlaethol am yr hyn a all ei ddweud am anheddu, trefn ac amddiffyn "
   "yn yr Oesoedd Canol, yn rhan bwysig o’r dirwedd ganoloesol, ac yn addawol iawn i archaeolegwyr.",
   _SAM + "160")
_s("cb24-lloyd-belleme", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 411–412: Robert of Bellême and Carreghofa", *_LLOYD,
   "In 1098 Robert of Bellême succeeded his brother as Earl of Shrewsbury; in his four years on the border the building of "
   "a new castle at Carreghofa, meant to command the valleys of the Tanat and the Vyrnwy, is the only measure against the "
   "Welsh of which there is specific record (Florence of Worcester, 1101: ‘he began also to build another stronghold in "
   "Wales, in a place called Caroclove’); Carreghofa is a township in the parish of Llanymynech; for the history of the "
   "castle Lloyd points to Montgomeryshire Collections vii, 377–88; in the summer of 1102 Robert rose against Henry I, "
   "and Cadwgan, Iorwerth and Maredudd ap Bleddyn were won to his side by gifts and promises of freedom; in this age "
   "fortune for a few years favoured Powys, ‘the land of Cadell and Tysilio’.",
   "Yn 1098 olynodd Robert o Bellême ei frawd yn Iarll Amwythig; yn ei bedair blynedd ar y ffin, codi castell newydd yng "
   "Ngharreghwfa, i reoli dyffrynnoedd Tanad ac Efyrnwy, yw’r unig gam yn erbyn y Cymry y mae cofnod penodol ohono (Florence "
   "o Gaerwrangon, 1101: ‘dechreuodd hefyd godi amddiffynfa arall yng Nghymru, mewn lle a elwir Caroclove’); trefgordd ym "
   "mhlwyf Llanymynech yw Carreghwfa; am hanes y castell cyfeiria Lloyd at Montgomeryshire Collections vii, 377–88; yn haf "
   "1102 cododd Robert yn erbyn Harri I, ac enillwyd Cadwgan, Iorwerth a Maredudd ap Bleddyn i’w ochr â rhoddion ac addewid "
   "o ryddid; yn yr oes hon ffafriodd ffawd Bowys am rai blynyddoedd, ‘gwlad Cadell a Thysilio’.",
   _L2)
_s("cb24-clark-carreg", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, p. 104: Carregchova", *_CLARK,
   "Robert de Bellême, son of Earl Roger and third Earl of Shrewsbury, built two castles that played a part in the "
   "struggles of the time: one, Carregchova, was in advance of the frontier, in Montgomery; it is said to have been "
   "built about 1101–2 in great haste; in 1160 it was held and garrisoned by Henry II; it has long been utterly "
   "destroyed; the other was Bridgnorth.",
   "Cododd Robert de Bellême, mab yr Iarll Roger a thrydydd Iarll Amwythig, ddau gastell a fu â rhan ym mrwydrau’r oes: un, "
   "Carregchova, o flaen y ffin, yn sir Drefaldwyn; dywedir iddo gael ei godi tua 1101–2 ar frys mawr; yn 1160 roedd yn "
   "nwylo Harri II, a garsiwn ynddo; mae wedi’i ddinistrio’n llwyr ers tro; Bridgnorth oedd y llall.",
   _AO + "medivalmilitarya01clar")
_s("cb24-brut-1163", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, p. 197: the year 1162 (1163)", "Brut y Tywysogion, " + _BRUT[0], "Brut y Tywysogion, " + _BRUT[1],
   "‘The ensuing year, Caer Offa fell before Owain, son of Gruffudd, son of Madog’, with Maredudd son of Hywel; other "
   "manuscripts name Owain son of Gruffudd and Owain son of Madog, and Maredudd and Hywel; manuscripts B, C, D and E read "
   "‘Karrekgoua’ for Caer Offa.",
   "‘Y ulwydyn rac wyneb y dygwydawd Kaer Offa y gan Owein ab Gruffud ab Owein ab Madawc’, gyda Maredudd ap Hywel; enwa "
   "llawysgrifau eraill Owain ap Gruffudd ac Owain ap Madog, a Maredudd a Hywel; darllena llawysgrifau B, C, D ac E "
   "‘Karrekgoua’ yn lle Kaer Offa.",
   _BT)
_s("cb24-brut-1187", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, p. 233: the year 1186 (1187)", "Brut y Tywysogion, " + _BRUT[0], "Brut y Tywysogion, " + _BRUT[1],
   "Owain son of Madog was slain, ‘a man of great celebrity; for he was powerful and comely and amiable and generous, and "
   "a pattern of good manners’, at Careghova, by the two sons of Owain Cyfeiliog, Gwenwynwyn and Cadwallon, by a night "
   "attack and plot.",
   "Lladdwyd Owain ap Madog, ‘gŵr o fri mawr; oherwydd yr oedd yn nerthol a theg a hawddgar a hael, ac yn batrwm o "
   "foesau da’, yng Ngharreghwfa, gan ddau fab Owain Cyfeiliog, Gwenwynwyn a Chadwallon, mewn ymosodiad a chynllwyn liw nos.",
   _BT)
_s("cb24-lloyd-1197", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 584–585 and 683–684: Gwenwynwyn and Carreg Hofa", *_LLOYD,
   "About 1197 Gwenwynwyn of Powys received the border castle of Carreg Hofa from the English in an exchange with the "
   "government (Annales Cambriae: ‘Regi pro Carrec Huwa dedit’), the castle having been in Welsh hands in 1187; by these "
   "early successes he was led to dream of greater conquests, aspiring, the Chronicle of the Princes says, ‘to restore to "
   "the Welsh their ancient and due rights, possessions, and boundaries’; later Madog ap Gruffydd, lord of northern Powys "
   "from the Tanat to the outskirts of Chester and founder of Valle Crucis, was unswervingly faithful to Llywelyn the "
   "Great, which with the friendship of the Earls of Chester put Llywelyn at ease about his eastern border ‘as far south "
   "as the rock of Carreghofa’.",
   "Tua 1197 cafodd Gwenwynwyn o Bowys gastell ffin Carreghwfa gan y Saeson mewn cyfnewid â’r llywodraeth (Annales "
   "Cambriae: ‘Regi pro Carrec Huwa dedit’), a’r castell wedi bod yn nwylo’r Cymry yn 1187; wedi’r llwyddiannau cynnar hyn "
   "dechreuodd freuddwydio am fwy, gan geisio, medd Brut y Tywysogion, ‘talu y hen deilygdawt yr kymry ae hen briodolder ae "
   "teruyneu’; yn ddiweddarach bu Madog ap Gruffudd, arglwydd gogledd Powys o Danad hyd gyrion Caer a sylfaenydd Glyn y "
   "Groes, yn gwbl ffyddlon i Lywelyn Fawr, a rhoddodd hynny, gyda chyfeillgarwch ieirll Caer, dawelwch meddwl i Lywelyn am "
   "ei ffin ddwyreiniol ‘cyn belled i’r de â chraig Carreghwfa’.",
   _L2)

# ---------- Castell Arnallt ----------
_s("cb24-cadw-arnallt", "Cadw, Castle Arnold", "Cadw, Castell Arnallt",
   "Scheduled Monuments – Full Report: Castle Arnold (MM086)", *_CADW,
   "Castell Arnallt, in the community of Llanover, scheduled on 20 June 1947, is the earthwork of a medieval defensive "
   "site: a large, long, oblong mound with fairly steep scarped sides and a flattish top divided into upper and lower "
   "enclosures, about 87 m east to west and 52 m north to south and up to 4 m high above the floodplain of the Usk; larger "
   "than a normal motte, it is likely to be formed from a natural feature; geophysical survey has found masonry "
   "buildings on the summit, and clear stone footings surround the lower enclosure; historical references show it was "
   "the fortified seat or llys of Seisyll ap Dyfnwal, the Welsh lord of Gwent Uwch Coed, recorded as destroyed by William "
   "de Braose in 1175 after his massacre of the Welsh leaders of Gwent Uwch Coed; of national importance and of "
   "exceptional significance in south-east Wales as the almost certain site of a documented princely llys of the kingdom "
   "of Gwent, of which no other examples survive in the region; the llys may sit on an earlier, equally rare early "
   "medieval site; it may hold a fixed date for its destruction.",
   "Mae Castell Arnallt, yng nghymuned Llanofer, a gofrestrwyd ar 20 Mehefin 1947, yn waith pridd safle amddiffynnol "
   "canoloesol: twmpath mawr, hir, hirsgwar ag ochrau serth wedi’u naddu a chopa go wastad wedi’i rannu’n glos uchaf ac isaf, "
   "tua 87 m o’r dwyrain i’r gorllewin a 52 m o’r gogledd i’r de a hyd at 4 m uwchlaw gorlifdir Wysg; mae’n fwy na mwnt "
   "arferol, ac yn debyg o fod wedi’i ffurfio o nodwedd naturiol; mae arolwg geoffisegol wedi canfod adeiladau o gerrig ar "
   "y copa, ac mae sylfeini cerrig clir o amgylch y clos isaf; dengys cyfeiriadau hanesyddol mai hwn oedd llys caerog "
   "Seisyll ap Dyfnwal, arglwydd Cymreig Gwent Uwch Coed, a gofnodir fel un a ddinistriwyd gan William de Braose yn 1175 "
   "wedi iddo ladd arweinwyr Cymreig Gwent Uwch Coed; o bwys cenedlaethol ac o arwyddocâd eithriadol yn ne-ddwyrain Cymru "
   "fel safle bron yn sicr llys tywysogaidd a gofnodwyd o deyrnas Gwent, heb enghraifft arall wedi goroesi yn y rhanbarth; "
   "gall fod y llys ar safle cynharach o’r Oesoedd Canol cynnar, yr un mor brin; gall gadw dyddiad pendant ei ddinistrio.",
   _SAM + "2380")
_s("cb24-lloyd-seisyll", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 544–545: the council of Gloucester, 1175", *_LLOYD,
   "At the council of Gloucester in 1175 the Lord Rhys brought the lesser princes of the South to the king; from Upper "
   "Gwent came Seisyll ap Dyfnwal, who had married Gwladus, Rhys’s sister, after the death of her first husband; Gerald "
   "confirms the tie between Seisyll and Rhys; Seisyll had been married before to Dyddgu, sister of Iorwerth ab Owain of "
   "Caerleon.",
   "Yng nghyngor Caerloyw yn 1175 daeth yr Arglwydd Rhys â mân dywysogion y De at y brenin; o Went Uwch Coed daeth Seisyll "
   "ap Dyfnwal, a oedd wedi priodi Gwladus, chwaer Rhys, wedi marw ei gŵr cyntaf; mae Gerallt yn cadarnhau’r cwlwm rhwng "
   "Seisyll a Rhys; bu Seisyll yn briod cyn hynny â Dyddgu, chwaer Iorwerth ab Owain o Gaerllion.",
   _L2)
_s("cb24-brut-1175", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, p. 227: the year 1175", "Brut y Tywysogion, " + _BRUT[0], "Brut y Tywysogion, " + _BRUT[1],
   "The Lord Rhys took the princes of the South to the king at Gloucester, among them Seisyll son of Dyfnwal, of Gwent "
   "Uwch Coed, ‘the man who was then married to Gwladus, sister of the lord Rhys’, and all returned peaceably; ‘immediately "
   "after that, Seisyll, son of Dyvnwal, was slain, through the treachery of the lord of Brecheiniog, in the castle of "
   "Abergavenny’, and with him Gruffudd his son and many of the chieftains of Gwent; the French went to Seisyll’s court, "
   "seized Gwladus his wife and killed his son Cadwaladr; ‘and on that day there was the most miserable slaughter of the "
   "good people of Gwent’, and after that open treachery none of the Welsh dared trust the French.",
   "Aeth yr Arglwydd Rhys â thywysogion y De at y brenin yng Nghaerloyw, yn eu plith Seisyll ap Dyfnwal o Went Uwch Coed, "
   "‘y gŵr a oedd yn briod bryd hynny â Gwladus, chwaer yr Arglwydd Rhys’, a dychwelasant oll mewn heddwch; ‘yn union wedi "
   "hynny lladdwyd Seisyll ap Dyfnwal drwy frad arglwydd Brycheiniog yng nghastell y Fenni’, a chydag ef Gruffudd ei fab a "
   "llawer o benaethiaid Gwent; aeth y Ffrancod i lys Seisyll, dal Gwladus ei wraig a lladd ei fab Cadwaladr; ‘ac ar y dydd "
   "hwnnw y bu’r lladdfa druenusaf ar bobl dda Gwent’, ac wedi’r brad agored hwnnw ni feiddiai’r un o’r Cymry ymddiried yn "
   "y Ffrancod.",
   _BT)
_s("cb24-gerald-abergavenny", "Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerarium",
   "The Itinerary through Wales, book I, chapter IV, pp. 46–47: Abergavenny", *_GER,
   "After seven years of peace the sons and grandsons of the slain, grown to manhood, took advantage of the lord’s absence "
   "and hid by night in the wooded ditch of Abergavenny castle; the day before, one of them, Sisillus (Seisyll) son of "
   "Eudaf, said jokingly to the constable ‘Here will we enter this night’, pointing to the lowest angle of the wall; the "
   "garrison watched all night, and when they lay down to rest at daybreak the Welsh climbed the walls with scaling "
   "ladders at that very place; the constable and his wife were taken with many others, a few escaping into the chief "
   "tower, and everything else was seized and burned, ‘and thus … the crime was punished in the very place where it "
   "had been committed’.",
   "Wedi saith mlynedd o heddwch manteisiodd meibion ac wyrion y rhai a laddwyd, wedi tyfu’n ddynion, ar absenoldeb yr "
   "arglwydd ac ymguddio liw nos yn ffos goediog castell y Fenni; y diwrnod cynt dywedodd un ohonynt, Sisillus (Seisyll) ab "
   "Euddaf, yn gellweirus wrth y cwnstabl ‘Yma y down i mewn heno’, gan bwyntio at gornel isaf y mur; gwyliodd y garsiwn "
   "drwy’r nos, a phan aethant i orffwys ar doriad dydd dringodd y Cymry’r muriau ag ysgolion yn yr union fan honno; daliwyd "
   "y cwnstabl a’i wraig gyda llawer eraill, ac ychydig yn dianc i’r prif dŵr, a chipiwyd a llosgwyd popeth arall, ‘ac felly "
   "… cosbwyd y drosedd yn yr union le y’i cyflawnwyd’.",
   _AO + "itinerarythroug00girauoft")
_s("cb24-lloyd-1182", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 568–569: the vengeance of Gwent, 1182", *_LLOYD,
   "The men of Gwent had never forgotten the massacre of 1175, and after seven years of waiting found in 1182 a chance of "
   "ample vengeance; with the kinsfolk of Seisyll at their head they beset the castle of Abergavenny, lurked in the "
   "overgrown brushwood of the ditches, outwearied the constable’s vigilance, broke in at early dawn and, holding all but "
   "the keep, gave it to the flames; a little later they fell at dawn on Ranulf Poer, sheriff of Herefordshire, who had "
   "taken a leading part in the massacre, while he helped William of Briouze build a fortress at Dingestow on the Trothy; "
   "Ranulf was slain and William barely escaped; though the justiciar Ranulf Glanville came with reinforcements, ‘the "
   "prestige and glory of the day remained with the Welsh’.",
   "Nid anghofiodd gwŷr Gwent laddfa 1175, ac wedi saith mlynedd o aros cawsant gyfle yn 1182 i ddial yn llawn; â thylwyth "
   "Seisyll ar eu blaen gwarchaeasant ar gastell y Fenni, llechu yn y prysgwydd yn y ffosydd, blino gwyliadwriaeth y "
   "cwnstabl, torri i mewn ar doriad gwawr a, chan ddal y cyfan ond y gorthwr, ei roi ar dân; ychydig wedyn ymosodasant ar "
   "doriad gwawr ar Ranulf Poer, siryf Henffordd, a fu â rhan flaenllaw yn y lladdfa, tra oedd yn helpu William de Braose i "
   "godi caer yn Llanddingad ar afon Troddi; lladdwyd Ranulf a phrin y dihangodd William; er i’r ustus Ranulf Glanville "
   "ddod ag atgyfnerthion, ‘arhosodd bri a gogoniant y dydd gyda’r Cymry’.",
   _L2)
_s("cb24-coxe-llanover", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 28, pp. 265–267: Llanover", *_COXE,
   "Llanover house stands nearly midway between Pontypool and Abergavenny; the parish stretches beyond Blaenavon and "
   "Pontypool and is the mother church of the chapels of Trevethin, Mamhilad and Capel Newydd; below the house the rich "
   "meadows sink into an oval vale crossed by the winding Usk, closed by the Clytha hills, with the Skirrid, the Black "
   "Mountains, the Sugar Loaf and the Blorenge all round; the church of Llanover stands in a romantic spot on the banks "
   "of the Usk, a handsome Gothic building with a high embattled tower; a tomb there names William and Matthew Prichard "
   "of Llanover, ‘lineally descended from the body of Cradocke Vraich vras, Earle of Hereford and Prince betweene Wye "
   "and Seaverne’, a sign of the Welsh pride of ancestry.",
   "Saif tŷ Llanofer bron hanner ffordd rhwng Pont-y-pŵl a’r Fenni; ymestynna’r plwyf y tu hwnt i Flaenafon a Phont-y-pŵl "
   "ac mae’n fameglwys i gapeli Trefddyn, Mamheilad a Chapel Newydd; islaw’r tŷ mae’r dolydd bras yn suddo i ddyffryn "
   "hirgrwn a groesir gan Wysg droellog, a’i gau gan fryniau Cleidda, gyda’r Ysgyryd, y Mynydd Du, Pen-y-fâl a’r Blorens o "
   "amgylch; saif eglwys Llanofer mewn llecyn rhamantus ar lannau Wysg, adeilad Gothig hardd â thŵr uchel bylchog; mae beddrod "
   "yno’n enwi William a Matthew Prichard o Lanofer, ‘lineally descended from the body of Cradocke Vraich vras, Earle of "
   "Hereford and Prince betweene Wye and Seaverne’, arwydd o falchder y Cymry yn eu tras.",
   _CX)

# ---------- Castell Caer Wedros ----------
_s("cb24-cadw-wedros", "Cadw, Castell Caer Wedros", "Cadw, Castell Caer Wedros",
   "Scheduled Monuments – Full Report: Castell Caer Wedros (CD087)", *_CADW,
   "A motte and ditch of the medieval period in the community of Llandysiliogogo, Ceredigion, scheduled on 15 September "
   "1949; the motte is about 5 m high and about 12 m across the top, surrounded by a rock-cut ditch and an outer bank about "
   "10 m wide standing 2.6–3.3 m above the ditch; the outer bank survives well on the west, south and east but is largely "
   "lost in gardens on the north; the ground falls away on the west and south, with slight traces of a further outer ditch "
   "on the south-east; the castle is recorded as an English foundation destroyed in 1137; well preserved, of national "
   "importance, with a strong likelihood of buried structures and deposits.",
   "Mwnt a ffos o’r cyfnod canoloesol yng nghymuned Llandysiliogogo, Ceredigion, a gofrestrwyd ar 15 Medi 1949; mae’r mwnt "
   "tua 5 m o uchder a thua 12 m ar draws ei gopa, â ffos wedi’i thorri yn y graig o’i gwmpas a chlawdd allanol tua 10 m o "
   "led sy’n codi 2.6–3.3 m uwchlaw’r ffos; mae’r clawdd allanol wedi goroesi’n dda ar y gorllewin, y de a’r dwyrain ond "
   "wedi’i golli i raddau helaeth mewn gerddi ar y gogledd; mae’r tir yn disgyn i’r gorllewin a’r de, gydag olion bach ffos "
   "allanol arall ar y de-ddwyrain; cofnodir y castell fel sylfaen Seisnig a ddinistriwyd yn 1137; mewn cyflwr da, o bwys "
   "cenedlaethol, gyda phob tebygolrwydd o adeiladwaith a dyddodion dan y ddaear.",
   _SAM + "513")
_s("cb24-brut-1136", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, pp. 158–159: the year 1135 (1136)", "Brut y Tywysogion, " + _BRUT[0], "Brut y Tywysogion, " + _BRUT[1],
   "Owain and Cadwaladr, sons of Gruffudd ap Cynan, led a large army into Ceredigion, hailed as ‘the ornament of all the "
   "Britons, their safety, their liberty, and their strength’, ‘two brave lions’, ‘protectors of the churches’ and "
   "‘the defenders of the poor’; they burned the castle of Walter de Bec and fought against and burned the castle of "
   "Aberystwyth; with Hywel son of Maredudd, Madog son of Idnerth and the two sons of Hywel, Maredudd and Rhys, they "
   "burned the castle of Richard de la Mare, the castle of Dinerth and ‘the castle of Caerwedros’ (Welsh text: ‘chastell "
   "Kaer Wedros’), and then returned home; at the end of the year they came again into Ceredigion with about six thousand "
   "foot and two thousand mailed horsemen.",
   "Arweiniodd Owain a Chadwaladr, meibion Gruffudd ap Cynan, lu mawr i Geredigion, a’u canmol fel ‘tegwch yr holl "
   "Frytaniaid, eu diogelwch, eu rhyddid a’u cadernid’, ‘dau lew dewr’, ‘diogelwyr yr eglwysi’ ac ‘amddiffynwyr y tlodion’; "
   "llosgasant gastell Walter de Bec, ac ymladd â chastell Aberystwyth a’i losgi; gyda Hywel ap Maredudd, Madog ab Idnerth "
   "a dau fab Hywel, Maredudd a Rhys, llosgasant gastell Richard de la Mare, castell Dinerth a ‘chastell Kaer Wedros’, ac "
   "yna dychwelyd adref; ar ddiwedd y flwyddyn daethant eilwaith i Geredigion gyda thua chwe mil o wŷr traed a dwy fil o "
   "farchogion mewn llurigau.",
   _BT)
_s("cb24-lloyd-caerwedros", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. I, p. 259, and vol. II, pp. 426–427 and 472", *_LLOYD,
   "Is Aeron, Ceredigion below the Aeron, had four commotes; of these Caerwedros was a coast region reaching to "
   "Llangrannog, and its castle stood, at any rate after the Norman Conquest, a short distance from Llwyn Dafydd; in the "
   "quarter of a century after Gilbert fitz Richard’s conquest no part of Wales more truly earned the title ‘a land of "
   "castles’ than Ceredigion: by the end of Henry I’s reign Walter de Bec had a castle in Geneu’r Glyn near Llanfihangel, Richard de la Mare another in the centre of the county, a Humphrey was settled in the valley of the Cletwr and a Stephen perhaps near Lampeter, and Peithyll, Ystrad Meurig and Blaen Porth were also fortified places; in 1136 Owain and Cadwaladr, marching south and joined by Hywel ap Maredudd of Cantref Bychan "
   "and Madog ab Idnerth of Rhwng Gwy a Hafren, took three more castles, that of Richard de la Mare, that of Dineirth and "
   "‘that of Caerwedros, at Llwyn Dafydd’, then went home with their plunder before returning about Michaelmas.",
   "Roedd gan Is Aeron, Ceredigion islaw Aeron, bedwar cwmwd; o’r rhain ardal ar yr arfordir oedd Caerwedros yn cyrraedd hyd "
   "Langrannog, a safai ei gastell, o leiaf wedi’r Goncwest Normanaidd, ychydig bellter o Lwyndafydd; yn y chwarter canrif "
   "wedi i Gilbert fitz Richard oresgyn y wlad, nid oedd rhan o Gymru a haeddai’r enw ‘gwlad y cestyll’ yn fwy na Cheredigion: erbyn diwedd teyrnasiad Harri I roedd gan Walter de Bec gastell yng Ngenau’r Glyn ger Llanfihangel, gan Richard de la Mare un arall yng nghanol y sir, roedd rhyw Humphrey wedi ymsefydlu yn nyffryn Cletwr a rhyw Stephen ger Llanbedr efallai, ac roedd Peithyll, Ystrad Meurig a Blaen-porth hefyd yn fannau caerog; "
   "yn 1136 cipiodd Owain a Chadwaladr, wrth ymdeithio tua’r de gyda Hywel ap Maredudd o’r Cantref Bychan a Madog ab Idnerth "
   "o Rwng Gwy a Hafren, dri chastell arall, castell Richard de la Mare, castell Dineirth a ‘chastell Caerwedros, yn "
   "Llwyndafydd’, ac yna mynd adref â’u hysbail cyn dychwelyd tua Gŵyl Fihangel.",
   _L1)
_s("cb24-lewis-llandysilio", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Llandysilio-Gogo", *_LEWIS,
   "A parish on the shore of Cardigan Bay, crossed by the road from Cardigan to Aberystwyth, named from the dedication of "
   "its church to St Tysilio, with ‘Gogo’, more properly ‘Gogofau’, from the many caves worn by the sea in the rocks of the "
   "coast; the Earl of Richmond, afterwards Henry VII, was entertained by Dafydd ab Ieuan at his mansion of Llwyn Dafydd "
   "in the parish on the first night after he reached Cardiganshire on his way to Bosworth Field; the parish comprises "
   "9,182 acres; a small haven at Cwm Tudu, where two or three small vessels carry limestone and culm; the living has "
   "Llangrannog annexed; not far from Llwyn Dafydd are the remains of a fortress called Castell Llwyn Dafydd, a circular area "
   "nearly 200 feet across, strongly defended by moats and ramparts, with what looks like a large tumulus inside; nothing is "
   "positively known of its origin or history, and some have thought it the castle of Mab Wynion, taken by Rhys ap Gruffudd in 1164.",
   "Plwyf ar lan Bae Ceredigion, y mae’r ffordd o Aberteifi i Aberystwyth yn ei groesi, ac a enwyd oddi wrth gysegru ei "
   "eglwys i Sant Tysilio, a ‘Gogo’, neu’n fwy cywir ‘Gogofau’, oddi wrth yr ogofâu niferus a dreuliodd y môr yng nghreigiau’r "
   "arfordir; croesawyd Iarll Richmond, Harri VII wedyn, gan Ddafydd ab Ieuan yn ei blasty yn Llwyndafydd yn y plwyf ar y "
   "noson gyntaf wedi iddo gyrraedd Ceredigion ar ei ffordd i Faes Bosworth; mae’r plwyf yn 9,182 erw; hafan fach yng Nghwm "
   "Tudu, lle mae dwy neu dair llong fach yn cario calchfaen a glo mân; mae Llangrannog ynghlwm wrth y fywoliaeth; heb fod "
   "ymhell o Lwyndafydd mae olion amddiffynfa a elwir Castell Llwyn Dafydd, man crwn bron 200 troedfedd ar draws, wedi’i "
   "amddiffyn yn gryf gan ffosydd a rhagfuriau, â’r hyn sy’n edrych fel tomen fawr y tu mewn; ni wyddys i sicrwydd ddim am ei "
   "darddiad na’i hanes, a thybiodd rhai mai castell Mab Wynion ydoedd, a gipiwyd gan Rys ap Gruffudd yn 1164.",
   _BHO + "pp536-559")

# ---------- Castell Coch, Ystradfellte ----------
_s("cb24-cadw-coch", "Cadw, Castell Coch, Ystradfellte", "Cadw, Castell Coch, Ystradfellte",
   "Scheduled Monuments – Full Report: Castell Coch (BR081)", *_CADW,
   "A motte and bailey castle in the community of Ystradfellte, Powys, on a high three-sided bluff between the rivers "
   "Llia and Dringarth just north of where they meet, a dramatic and strongly defended position with very steep natural "
   "slopes to the east and west; on the weakest, northern side, where the ground rises gently, a massive steep bank 3–4 m "
   "high inside and out, with a flat-bottomed ditch 1.5–1.8 m deep beyond it; at the narrow southern end of the bluff a "
   "roughly rectangular mound of stones 2.2 m high, with tumbled walls 1–1.6 m high round its top and an interior full of "
   "stones; a low stony bank to its north and along the scarp; south of it a small open area and, at the very end of the "
   "bluff, a roughly round mound 2.5–2.7 m high with ruined walls round its top; below the bluff a ditch 2–3 m deep cut "
   "east to west through the neck of land between the rivers; the only historical record is of 1239, when the castle was "
   "held by William de Braose; of national importance.",
   "Castell mwnt a beili yng nghymuned Ystradfellte, Powys, ar glogwyn uchel teirochrog rhwng afonydd Llia a Dringarth ychydig "
   "i’r gogledd o’u cymer, safle dramatig a chryf iawn â llethrau naturiol serth iawn i’r dwyrain a’r gorllewin; ar yr ochr "
   "wannaf, y gogledd, lle mae’r tir yn codi’n raddol, mae clawdd serth anferth 3–4 m o uchder y tu mewn a’r tu allan, â ffos "
   "waelod-wastad 1.5–1.8 m o ddyfnder y tu hwnt iddo; ym mhen deheuol cul y clogwyn mae twmpath tua phetryal o gerrig 2.2 m "
   "o uchder, â muriau wedi syrthio 1–1.6 m o uchder o amgylch ei gopa a’r tu mewn yn llawn cerrig; clawdd caregog isel i’r "
   "gogledd ohono ac ar hyd y llethr; i’r de ohono lecyn agored bach ac, ym mhen eithaf y clogwyn, dwmpath tua chrwn 2.5–2.7 "
   "m o uchder â muriau adfeiliedig o amgylch ei gopa; islaw’r clogwyn mae ffos 2–3 m o ddyfnder wedi’i thorri o’r dwyrain i’r "
   "gorllewin drwy’r gwddf o dir rhwng yr afonydd; yr unig gofnod hanesyddol yw un o 1239, pan oedd y castell yn nwylo "
   "William de Braose; o bwys cenedlaethol.",
   _SAM + "1023")
_s("cb24-lewis-ystradfellte", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Ystrad-Velltey", *_LEWIS,
   "A parish in the hundred of Devynock, Brecknockshire, 15 miles south-west of Brecon, in the secluded Vale of the "
   "Mellte, from which it takes its name, remarkable for the romantic beauty of its scenery and its natural wonders; "
   "7,033 acres, the people living mainly by farming and sheep-breeding; Pontneddfechan, on the Glamorgan border, is the "
   "head of the district; the church of St Mary is an ancient building with a square tower; the Sarn Lleon or Sarn Helen "
   "enters the parish at its north-east end and crosses the little Vale of the Mellte towards Blaen Nedd, and near it is "
   "an old stone with a much defaced inscription in Roman letters of which only ‘hic iacit’ can be read; close to the "
   "village is an artificial mound, ‘but nothing is recorded of its origin’; the Mellte disappears into the ground and "
   "flows through the cavern of Porth yr Ogof.",
   "Plwyf yng nghantref Defynnog, sir Frycheiniog, 15 milltir i’r de-orllewin o Aberhonddu, yn nyffryn diarffordd Mellte, "
   "y mae’n cael ei enw ohono, yn hynod am harddwch rhamantus ei olygfeydd a’i ryfeddodau naturiol; 7,033 erw, a’r bobl yn "
   "byw’n bennaf ar ffermio a magu defaid; Pontneddfechan, ar ffin Morgannwg, yw pen yr ardal; mae eglwys y Santes Fair yn "
   "adeilad hynafol â thŵr sgwâr; mae Sarn Lleon neu Sarn Helen yn dod i’r plwyf yn ei ben gogledd-ddwyreiniol ac yn croesi "
   "dyffryn bach Mellte tua Blaen Nedd, a gerllaw mae hen garreg ag arysgrif mewn llythrennau Rhufeinig wedi’i difwyno’n "
   "fawr, lle nad oes modd darllen ond ‘hic iacit’; yn agos i’r pentref mae twmpath o waith dyn, ‘but nothing is recorded "
   "of its origin’; mae Mellte yn diflannu i’r ddaear ac yn llifo drwy ogof Porth yr Ogof.",
   _BHO + "pp438-446")


LONG["caerleon-castle"] = dict(
    en=[
        "Caerleon Castle stood where the Usk bends below the walls of the Roman fortress of the legions. Its great mound, still called the Mynde, rises beside the river at the south-eastern corner of the old fortress, and for more than a century its keep was held by a line of Welsh lords who called themselves lords of Caerleon.[[cite:cb24-cadw-caerleon,cb24-coxe-caerleon]]",
        "|| Stands | At the south-eastern corner of the Roman fortress, by the Usk[[cite:cb24-cadw-caerleon]]",
        "|| Built | Before 1086, probably between 1067 and 1075[[cite:cb24-cadw-caerleon]]",
        "|| Welsh lords | Morgan ab Owain, Iorwerth ab Owain, Hywel ab Iorwerth, Morgan ap Hywel[[cite:f22b-lloyd2-caerleon,cb24-lloyd-morgan]]",
        "|| Lost to the Welsh | 1217, to William Marshal[[cite:cb24-cadw-caerleon]]",
        "|| Protected | Scheduled monuments: the castle mound and the tower at the Hanbury Arms[[cite:cb24-cadw-caerleon,cb24-cadw-hanbury]]",
        "## A Castle in the City of the Legions",
        "Gerald of Wales passed through Caerleon in 1188 and wrote that its name meant the city of the legions, for the Roman legions sent to this island used to spend the winter there.[[cite:cb24-gerald-caerleon]] He saw immense palaces that had once had gilded roofs, hot baths, the remains of temples and theatres, and fine walls still partly standing. Among them he saw ‘a tower of prodigious size’.[[cite:cb24-gerald-caerleon]] That tower was almost certainly the keep of the castle, for when William Coxe came in the 1790s he found no trace of the tower Gerald called gigantic, but its mound stood entire.[[cite:cb24-coxe-caerleon]]",
        "Gerald also remembered the city’s Christian past. The martyrs Julius and Aaron were buried there, each with a church of his own, and there had once been three fine churches in the city, the third of them the metropolitan church of Wales.[[cite:cb24-gerald-caerleon]]",
        "-> place-caerleon.html | The Roman fortress of Caerleon",
        "-> person-julius-and-aaron.html | Julius and Aaron",
        "## The Norman Mound",
        "The castle is older than the Domesday survey of 1086, which speaks of land in the ‘castlery of Caerleon’. Cadw thinks it was most likely raised in the Norman push west from Chepstow under William fitz Osbern and his son, between 1067 and 1075.[[cite:cb24-cadw-caerleon]] At the death of William I it was one of the westernmost outposts of Norman rule. J. E. Lloyd calls it Turstin fitz Rolf’s castle at Caerleon, ‘with a little tilled land around it’.[[cite:cb24-lloyd-caerleon-early]]",
        "The builders chose their ground with care. They raised the mound between the river crossing and the south-eastern wall of the Roman fortress, and it partly sits on that wall, as a tunnel dug into the mound in 1878 showed. The bailey reached south-west towards the Roman gate and covered a Roman bath house that stood outside the walls, found in 1848.[[cite:cb24-cadw-caerleon]] The entrance to the bailey was on the south, where the medieval bridge over the Usk met the castle’s defences.[[cite:cb24-cadw-caerleon]]",
        "The mound is huge. Cadw says it rises some 10 metres above the old bailey, and more above the ground that falls away to the north and east, and counts it among the earliest and largest mottes in Wales and the Marches.[[cite:cb24-cadw-caerleon]] Coxe measured it at 300 yards round the foot and 90 round the top.[[cite:cb24-coxe-caerleon]] Under Henry I a lord named Winibald held Caerleon after Turstin, and his son Roger followed him.[[cite:cb24-lloyd-caerleon-early]]",
        "## The Welsh Lords of Caerleon",
        "Caerleon did not stay Norman. Early in the twelfth century it was held by Robert de Chandos, the founder of Goldcliff Priory. It then passed to Welsh lords, and Coxe tells how Iorwerth and Morgan, the sons of Owain, won it back from him.[[cite:cb24-cadw-caerleon,cb24-coxe-caerleon]] They came of the old royal line of the South: Coxe writes that for a time Caerleon was the seat of a family descended from Gruffudd, prince of South Wales, who styled themselves lords of Caerleon.[[cite:cb24-coxe-caerleon]]",
        "The chance came after the death of Henry I in 1135, when the Cymry rose across the South. In the valley of the lower Usk, Lloyd writes, Morgan ab Owain was bold and active. He seized the castle of Usk and made himself lord of Caerleon.[[cite:f22b-lloyd2-caerleon,cb17-lloyd-usk]] In April 1136 the men of Gwent under his brother Iorwerth cut down Richard fitz Gilbert, lord of Ceredigion, in the woods of Coed Grwyne, and that blow was a signal to the whole of Wales.[[cite:cb18-lloyd-gwynllwg]]",
        "Morgan ab Owain held Gwynllŵg and Caerleon until he was killed in 1158, with his chief poet, Gwrgant ap Rhys. His brother Iorwerth followed him and held Caerleon under the protection of the king.[[cite:f22b-lloyd2-caerleon]] G. T. Clark, the great Victorian student of castles, summed it up in a sentence: Caerleon, though founded by a Norman, ‘was the heritage of a Welsh family, and continued long in their occupation’.[[cite:cb24-clark-caerleon]]",
        "-> battle-coed-grwyne.html | Coed Grwyne, 1136",
        "## Iorwerth Against the King",
        "In 1171 Henry II marched through South Wales on his way to Ireland, and took Caerleon from Iorwerth, a possession of the family since King Stephen’s day. Lloyd thought the king did not like to see a castle so close to the high road into South Wales in Welsh hands.[[cite:cb18-lloyd-caerleon]] Iorwerth waited until the royal army was far to the west. Then, with his sons Owain and Hywel and his nephew Morgan ap Seisyll ap Dyfnwal of Upper Gwent, he struck back. Brut y Tywysogion says they destroyed the town of Caerleon and burned everything up to the castle.[[cite:cb24-brut-1171,f22b-lloyd2-caerleon]]",
        "The castle held, and the king had it specially stocked to meet further attacks.[[cite:f22b-lloyd2-caerleon]] The next year, when Henry passed through Newport, he called Iorwerth to meet him and talk over his grievances. Before they could meet, the young Owain ab Iorwerth was killed on the road by men of the Earl of Gloucester from Cardiff, and Iorwerth, trusting the king no longer, went back to war.[[cite:cb18-lloyd-caerleon]]",
        "His chance came in 1173, when Henry’s own sons rose against him. On 21 July Iorwerth attacked Caerleon and took it by force. He captured the men who kept the outer court, and the castle was handed over to ransom them.[[cite:cb18-brut-caerleon,cb18-lloyd-caerleon]] A few weeks later his son Hywel swept through Gwent Is Coed in a single day, taking hostages from its chief men and carrying the war to the walls of Chepstow.[[cite:cb18-brut-caerleon,cb18-lloyd-caerleon]]",
        "Early in 1175 the French took Caerleon back in a sudden attack. Yet the same year the Lord Rhys, prince of Deheubarth and now the king’s chief friend in Wales, brought the princes of the South to Henry at Gloucester. Iorwerth ab Owain of Caerleon came with them, and they all went home in peace, ‘after restoring Caerleon back to Iorwerth’.[[cite:cb18-brut-caerleon,cb18-lloyd-caerleon]] Coxe adds that after doing homage Iorwerth had the castle and lordship of Caerleon once more.[[cite:cb24-coxe-caerleon]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "## Hywel ab Iorwerth and the Abbey",
        "Iorwerth’s son Hywel ruled Caerleon after him. Lloyd says he followed a policy of moderation, and in the rising in Glamorgan of 1184–85 he took the side of the English.[[cite:cb18-lloyd-caerleon,cb21-lloyd-1185]] His most lasting gift was a religious one. Monks from Strata Florida came to Nant Teyrnon, a couple of miles from Caerleon, and founded the house known as the abbey of Caerleon or of Llantarnam, set up about 1179 by the bounty of Hywel ab Iorwerth, ‘a further witness to the popularity of the Cistercian movement among the Welsh’.[[cite:f21a-lloyd2-llantarnam]]",
        "## The Marshals Take Caerleon",
        "The end came in the troubled years after King John died. In 1217 William Marshal the Elder, Earl of Pembroke, seized Caerleon from Hywel’s son Morgan ap Hywel, an ally of Llywelyn the Great.[[cite:cb24-cadw-caerleon,cb24-lloyd-morgan]] Brut y Tywysogion says the earl fought against Caerleon and took it, ‘for the Welsh had not consented to the above pacification’.[[cite:cb18-brut-caerleon]] Llywelyn made peace with the new king in 1218, but he could not win Caerleon back for his ally.[[cite:cb24-lloyd-morgan]]",
        "Morgan fought on in the courts. In 1220 he sued the Earl Marshal for Caerleon in the king’s court, and the court found that he was its rightful owner. Even so, he stood little chance of getting it back from so powerful a family, and Caerleon was still the earl’s when he died.[[cite:cb24-cadw-caerleon,cb24-lloyd-morgan]] In 1231, in the greatest campaign of his reign, Llywelyn came to Caerleon itself. The town was destroyed, but the castle held.[[cite:cb24-lloyd-morgan]]",
        "Morgan kept the Welsh lands of his house, the commotes of Edlygion in Gwynllŵg and Llebenydd in Gwent, until he died shortly before 15 March 1248, but never Caerleon itself.[[cite:cb24-lloyd-morgan]]",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "## The Marshal Towers",
        "The Marshals made the castle stronger. The best piece of it left standing today is a round tower at the south-eastern corner of the old bailey, built into the Hanbury Arms on the riverbank. Its tall, narrow arrow loops, dressed in yellowish Dundry stone, face along the line of the vanished curtain walls. Cadw dates them to the rebuilding of the castle by the younger William Marshal early in the thirteenth century, and finds the same loops at the Marshal castles of Chepstow and Usk.[[cite:cb24-cadw-hanbury]]",
        "Coxe saw this tower in the 1790s, with its round-arched doorway, and thought it showed the early style of building; some people of his day even took it for Roman work.[[cite:cb24-coxe-caerleon]] On the mound itself stood a great stone building, probably a shell keep, reached by stairs up the side of the mound, with a gatehouse of two towers guarding their foot.[[cite:cb24-cadw-caerleon]]",
        "-> place-usk-castle.html | Usk Castle",
        "## Into Ruin",
        "In 1245, after the death of William Marshal’s youngest son, Caerleon passed to the de Clares. Later it came through Richard, Duke of York, to the crown, and was granted to William Herbert of Raglan. In 1622 it was described as ‘decayed and utterly ruinated’.[[cite:cb24-cadw-caerleon]] The Elizabethan poet Thomas Churchyard still found something to praise: ‘A castle very old, / That may not be forgot, / It stands upon a forced hill, / Not far from flowing flood.’[[cite:cb24-coxe-caerleon]]",
        "The keep lasted longer than the walls. Coxe was told that in the middle of the eighteenth century its walls still stood at least forty feet high, until the hard frost of 1739 loosened them and they fell in huge pieces. Most of the stone was sold to a currier, who built himself a house with it.[[cite:cb24-coxe-caerleon]] When the last stone had gone, a spiral path was made to the lowered top of the mound, and it became a garden feature.[[cite:cb24-cadw-caerleon]]",
        "## Caerleon Castle Today",
        "The Mynde still rises among the trees beside the Usk, and the Marshal tower still stands by the river at the Hanbury Arms. Cadw holds that the mound may keep evidence of its lost stone keep, and perhaps a standing Roman bath house buried beneath it.[[cite:cb24-cadw-caerleon]] For me it is above all the castle of Morgan, Iorwerth, Hywel and Morgan ap Hywel, four Welsh lords who held the city of the legions for most of a century against the kings of England and the greatest barons of the March.[[cite:cb24-clark-caerleon,cb24-lloyd-morgan]]",
        "## More to Read",
        "-> place-caerleon.html | The Roman fortress of Caerleon",
        "-> place-newport-castle-gwent.html | Newport Castle",
        "-> place-castell-machen.html | Castell Machen, the later home of the lords of Caerleon",
        "-> person-gerallt-gymro.html | Gerald of Wales",
    ],
    cy=[
        "Safai Castell Caerllion lle mae Wysg yn troi islaw muriau caer Rufeinig y llengoedd. Mae ei dwmpath mawr, a elwir o hyd yn Mynde, yn codi wrth yr afon yng nghornel dde-ddwyreiniol yr hen gaer, ac am dros ganrif daliwyd ei orthwr gan linach o arglwyddi Cymreig a’u galwai eu hunain yn arglwyddi Caerllion.[[cite:cb24-cadw-caerleon,cb24-coxe-caerleon]]",
        "|| Lleoliad | Yng nghornel dde-ddwyreiniol y gaer Rufeinig, wrth Wysg[[cite:cb24-cadw-caerleon]]",
        "|| Codwyd | Cyn 1086, rhwng 1067 a 1075 yn ôl pob tebyg[[cite:cb24-cadw-caerleon]]",
        "|| Arglwyddi Cymreig | Morgan ab Owain, Iorwerth ab Owain, Hywel ab Iorwerth, Morgan ap Hywel[[cite:f22b-lloyd2-caerleon,cb24-lloyd-morgan]]",
        "|| Collwyd i’r Cymry | 1217, i William Marshal[[cite:cb24-cadw-caerleon]]",
        "|| Gwarchodaeth | Henebion cofrestredig: twmpath y castell a’r tŵr yn yr Hanbury Arms[[cite:cb24-cadw-caerleon,cb24-cadw-hanbury]]",
        "## Castell yn Ninas y Llengoedd",
        "Aeth Gerallt Gymro drwy Gaerllion yn 1188 ac ysgrifennu mai ystyr ei henw oedd dinas y llengoedd, oherwydd yno y treuliai’r llengoedd Rhufeinig a anfonwyd i’r ynys hon y gaeaf.[[cite:cb24-gerald-caerleon]] Gwelodd balasau anferth a fu unwaith â thoeau goreurog, baddonau poeth, olion temlau a theatrau, a muriau braf a rhannau ohonynt yn sefyll o hyd. Yn eu plith gwelodd ‘dŵr o faint aruthrol’.[[cite:cb24-gerald-caerleon]] Gorthwr y castell oedd y tŵr hwnnw bron yn sicr, oherwydd pan ddaeth William Coxe yn y 1790au ni chafodd unrhyw ôl o’r tŵr a alwodd Gerallt yn anferth, ond safai ei dwmpath yn gyfan.[[cite:cb24-coxe-caerleon]]",
        "Cofiai Gerallt hefyd orffennol Cristnogol y ddinas. Claddwyd y merthyron Julius ac Aaron yno, a chanddynt eglwys yr un, a bu yno unwaith dair eglwys hardd, a’r drydedd ohonynt oedd eglwys fetropolitan Cymru.[[cite:cb24-gerald-caerleon]]",
        "-> place-caerleon.html | Y gaer Rufeinig yng Nghaerllion",
        "-> person-julius-and-aaron.html | Julius ac Aaron",
        "## Y Twmpath Normanaidd",
        "Mae’r castell yn hŷn nag arolwg Domesday 1086, sy’n sôn am dir yn ‘castellaeth Caerllion’. Tybia Cadw iddo gael ei godi, yn fwyaf tebyg, pan wthiodd y Normaniaid tua’r gorllewin o Gas-gwent dan William fitz Osbern a’i fab, rhwng 1067 a 1075.[[cite:cb24-cadw-caerleon]] Pan fu farw Gwilym I roedd yn un o allbyst mwyaf gorllewinol rheolaeth y Normaniaid. Geilw J. E. Lloyd ef yn gastell Turstin fitz Rolf yng Nghaerllion, ‘gyda thipyn o dir âr o’i gwmpas’.[[cite:cb24-lloyd-caerleon-early]]",
        "Dewisodd yr adeiladwyr eu tir yn ofalus. Codasant y twmpath rhwng y groesfan dros yr afon a mur de-ddwyreiniol y gaer Rufeinig, ac mae’n gorwedd yn rhannol ar y mur hwnnw, fel y dangosodd twnnel a dyllwyd i’r twmpath yn 1878. Ymestynnai’r beili i’r de-orllewin tua’r porth Rhufeinig a gorchuddiai faddondy Rhufeinig a safai y tu allan i’r muriau, a ganfuwyd yn 1848.[[cite:cb24-cadw-caerleon]] Roedd mynedfa’r beili ar y de, lle cyfarfu’r bont ganoloesol dros Wysg ag amddiffynfeydd y castell.[[cite:cb24-cadw-caerleon]]",
        "Mae’r twmpath yn anferth. Dywed Cadw ei fod yn codi tua 10 metr uwchlaw’r hen feili, a mwy na hynny uwchlaw’r tir sy’n disgyn i’r gogledd a’r dwyrain, a’i gyfrif ymhlith y mwntiau cynharaf a mwyaf yng Nghymru a’r Mers.[[cite:cb24-cadw-caerleon]] Mesurodd Coxe ef yn 300 llath o gwmpas ei droed a 90 o gwmpas ei gopa.[[cite:cb24-coxe-caerleon]] Dan Harri I daliai arglwydd o’r enw Winibald Gaerllion ar ôl Turstin, a’i fab Roger a’i dilynodd.[[cite:cb24-lloyd-caerleon-early]]",
        "## Arglwyddi Cymreig Caerllion",
        "Nid arhosodd Caerllion yn Normanaidd. Ar ddechrau’r ddeuddegfed ganrif roedd yn nwylo Robert de Chandos, sylfaenydd Priordy Goldcliff. Yna aeth i ddwylo arglwyddi Cymreig, ac mae Coxe yn adrodd sut yr adenillodd Iorwerth a Morgan, meibion Owain, ef oddi arno.[[cite:cb24-cadw-caerleon,cb24-coxe-caerleon]] Roeddent o hen linach frenhinol y De: ysgrifenna Coxe fod Caerllion am gyfnod yn gartref i deulu a ddisgynnai o Ruffudd, tywysog y De, a’u galwai eu hunain yn arglwyddi Caerllion.[[cite:cb24-coxe-caerleon]]",
        "Daeth y cyfle wedi marw Harri I yn 1135, pan gododd y Cymry ar draws y De. Yn nyffryn Wysg isaf, medd Lloyd, roedd Morgan ab Owain yn eofn a phrysur. Cipiodd gastell Brynbuga a’i wneud ei hun yn arglwydd Caerllion.[[cite:f22b-lloyd2-caerleon,cb17-lloyd-usk]] Ym mis Ebrill 1136 trawodd gwŷr Gwent dan ei frawd Iorwerth Richard fitz Gilbert, arglwydd Ceredigion, i lawr yng nghoedydd Coed Grwyne, a bu’r ergyd honno’n arwydd i Gymru gyfan.[[cite:cb18-lloyd-gwynllwg]]",
        "Daliodd Morgan ab Owain Wynllŵg a Chaerllion nes ei ladd yn 1158, gyda’i brif fardd, Gwrgant ap Rhys. Ei frawd Iorwerth a’i dilynodd, a daliodd Gaerllion dan nawdd y brenin.[[cite:f22b-lloyd2-caerleon]] Crynhodd G. T. Clark, myfyriwr mawr cestyll oes Victoria, y cyfan mewn brawddeg: er i Gaerllion gael ei sefydlu gan Norman, ‘was the heritage of a Welsh family, and continued long in their occupation’.[[cite:cb24-clark-caerleon]]",
        "-> battle-coed-grwyne.html | Coed Grwyne, 1136",
        "## Iorwerth yn Erbyn y Brenin",
        "Yn 1171 ymdeithiodd Harri II drwy Ddeheubarth ar ei ffordd i Iwerddon, a chymryd Caerllion oddi ar Iorwerth, a fu’n eiddo i’r teulu ers dyddiau’r Brenin Steffan. Tybiai Lloyd nad oedd y brenin yn hoffi gweld castell mor agos at y briffordd i Ddeheubarth yn nwylo Cymro.[[cite:cb18-lloyd-caerleon]] Arhosodd Iorwerth nes bod llu’r brenin ymhell i’r gorllewin. Yna, gyda’i feibion Owain a Hywel a’i nai Morgan ap Seisyll ap Dyfnwal o Went Uwch Coed, trawodd yn ôl. Dywed Brut y Tywysogion iddynt ddinistrio tref Caerllion a llosgi’r cyfan hyd at y castell.[[cite:cb24-brut-1171,f22b-lloyd2-caerleon]]",
        "Safodd y castell, a pharodd y brenin ei lenwi’n arbennig â lluniaeth i wynebu ymosodiadau pellach.[[cite:f22b-lloyd2-caerleon]] Y flwyddyn ganlynol, pan aeth Harri drwy Gasnewydd, galwodd Iorwerth i’w gyfarfod a thrafod ei gwynion. Cyn iddynt gyfarfod, lladdwyd yr Owain ab Iorwerth ifanc ar y ffordd gan wŷr Iarll Caerloyw o Gaerdydd, ac aeth Iorwerth, heb ymddiried yn y brenin mwyach, yn ôl i ryfel.[[cite:cb18-lloyd-caerleon]]",
        "Daeth ei gyfle yn 1173, pan gododd meibion Harri ei hun yn ei erbyn. Ar 21 Gorffennaf ymosododd Iorwerth ar Gaerllion a’i chipio trwy rym. Daliodd y gwŷr a gadwai’r beili allanol, ac ildiwyd y castell yn bridwerth amdanynt.[[cite:cb18-brut-caerleon,cb18-lloyd-caerleon]] Ychydig wythnosau wedyn ysgubodd ei fab Hywel drwy Went Is Coed mewn un dydd, gan gymryd gwystlon gan ei phrif wŷr a dwyn y rhyfel hyd at furiau Cas-gwent.[[cite:cb18-brut-caerleon,cb18-lloyd-caerleon]]",
        "Yn gynnar yn 1175 adenillodd y Ffrancod Gaerllion mewn ymosodiad sydyn. Eto yr un flwyddyn daeth yr Arglwydd Rhys, tywysog Deheubarth a phennaf cyfaill y brenin yng Nghymru bellach, â thywysogion y De at Harri yng Nghaerloyw. Daeth Iorwerth ab Owain o Gaerllion gyda hwy, ac aethant oll adref mewn heddwch, ‘wedi rhoi Caerllion yn ôl i Iorwerth’.[[cite:cb18-brut-caerleon,cb18-lloyd-caerleon]] Ychwanega Coxe i Iorwerth, wedi talu gwrogaeth, gael castell ac arglwyddiaeth Caerllion unwaith eto.[[cite:cb24-coxe-caerleon]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "## Hywel ab Iorwerth a’r Abaty",
        "Mab Iorwerth, Hywel, a reolodd Gaerllion ar ei ôl. Dywed Lloyd iddo ddilyn polisi cymedrol, ac yng ngwrthryfel Morgannwg yn 1184–85 cymerodd ochr y Saeson.[[cite:cb18-lloyd-caerleon,cb21-lloyd-1185]] Crefyddol oedd ei rodd fwyaf parhaol. Daeth mynaich o Ystrad Fflur i Nant Teyrnon, ryw ddwy filltir o Gaerllion, a sefydlu’r tŷ a elwid yn abaty Caerllion neu Lantarnam, a godwyd tua 1179 trwy haelioni Hywel ab Iorwerth, ‘tystiolaeth bellach i boblogrwydd mudiad y Sistersiaid ymysg y Cymry’.[[cite:f21a-lloyd2-llantarnam]]",
        "## Y Marshaliaid yn Cipio Caerllion",
        "Daeth y diwedd yn y blynyddoedd cythryblus wedi marw’r Brenin John. Yn 1217 cipiodd William Marshal yr Hynaf, Iarll Penfro, Gaerllion oddi ar fab Hywel, Morgan ap Hywel, cynghreiriad Llywelyn Fawr.[[cite:cb24-cadw-caerleon,cb24-lloyd-morgan]] Dywed Brut y Tywysogion i’r iarll ymladd yn erbyn Caerllion a’i chipio, ‘am na chydsyniasai’r Cymry â’r cymod uchod’.[[cite:cb18-brut-caerleon]] Gwnaeth Llywelyn heddwch â’r brenin newydd yn 1218, ond methodd ag adennill Caerllion i’w gynghreiriad.[[cite:cb24-lloyd-morgan]]",
        "Ymladdodd Morgan ymlaen yn y llysoedd. Yn 1220 erlynodd yr Iarll Marshal am Gaerllion yn llys y brenin, a chafodd y llys mai ef oedd ei pherchennog cyfreithlon. Er hynny, prin oedd ei obaith o’i chael yn ôl gan deulu mor nerthol, ac roedd Caerllion yn eiddo i’r iarll o hyd pan fu farw.[[cite:cb24-cadw-caerleon,cb24-lloyd-morgan]] Yn 1231, yn ymgyrch fwyaf ei deyrnasiad, daeth Llywelyn i Gaerllion ei hun. Dinistriwyd y dref, ond safodd y castell.[[cite:cb24-lloyd-morgan]]",
        "Cadwodd Morgan diroedd Cymreig ei dylwyth, cymydau Edlygion yng Ngwynllŵg a Llebenydd yng Ngwent, nes iddo farw ychydig cyn 15 Mawrth 1248, ond nid Caerllion ei hun byth.[[cite:cb24-lloyd-morgan]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Tyrau’r Marshal",
        "Cryfhaodd y Marshaliaid y castell. Y darn gorau ohono sy’n sefyll heddiw yw tŵr crwn yng nghornel dde-ddwyreiniol yr hen feili, wedi’i gynnwys yn yr Hanbury Arms ar lan yr afon. Mae ei saethdyllau tal, cul, â thrimiau o garreg felynaidd Dundry, yn wynebu ar hyd llinell y llenfuriau a ddiflannodd. Dyddia Cadw hwy i ailgodi’r castell gan William Marshal yr Ieuaf ar ddechrau’r drydedd ganrif ar ddeg, a gwêl yr un saethdyllau yng nghestyll y Marshal yng Nghas-gwent a Brynbuga.[[cite:cb24-cadw-hanbury]]",
        "Gwelodd Coxe y tŵr hwn yn y 1790au, gyda’i ddrws bwaog crwn, a thybiai ei fod yn dangos dull cynnar o adeiladu; tybiai rhai yn ei ddydd mai gwaith Rhufeinig ydoedd hyd yn oed.[[cite:cb24-coxe-caerleon]] Ar y twmpath ei hun safai adeilad carreg mawr, gorthwr cragen yn ôl pob tebyg, a gyrhaeddid ar risiau i fyny ochr y twmpath, a phorthdy â dau dŵr yn gwarchod eu troed.[[cite:cb24-cadw-caerleon]]",
        "-> place-usk-castle.html | Castell Brynbuga",
        "## I Adfail",
        "Yn 1245, wedi marw mab ieuengaf William Marshal, aeth Caerllion i deulu Clare. Yn ddiweddarach daeth drwy Richard, Dug Efrog, i’r goron, a rhoddwyd ef i William Herbert o Raglan. Yn 1622 fe’i disgrifiwyd yn ‘decayed and utterly ruinated’.[[cite:cb24-cadw-caerleon]] Cafodd y bardd Elisabethaidd Thomas Churchyard rywbeth i’w ganmol o hyd: ‘A castle very old, / That may not be forgot, / It stands upon a forced hill, / Not far from flowing flood.’[[cite:cb24-coxe-caerleon]]",
        "Parhaodd y gorthwr yn hwy na’r muriau. Clywodd Coxe fod ei furiau’n sefyll o leiaf ddeugain troedfedd o uchder ganol y ddeunawfed ganrif, nes i rew caled 1739 eu llacio a syrthiasant yn dalpiau mawr. Gwerthwyd y rhan fwyaf o’r cerrig i grwyndwr, a gododd dŷ iddo’i hun â hwy.[[cite:cb24-coxe-caerleon]] Pan aeth y garreg olaf, gwnaed llwybr troellog i gopa is y twmpath, a daeth yn nodwedd gardd.[[cite:cb24-cadw-caerleon]]",
        "## Castell Caerllion Heddiw",
        "Mae’r Mynde yn codi o hyd ymhlith y coed wrth Wysg, ac mae tŵr y Marshal yn dal i sefyll wrth yr afon yn yr Hanbury Arms. Barn Cadw yw y gall y twmpath gadw tystiolaeth am ei orthwr carreg coll, ac efallai faddondy Rhufeinig sy’n sefyll o hyd wedi’i gladdu oddi tano.[[cite:cb24-cadw-caerleon]] I mi castell Morgan, Iorwerth, Hywel a Morgan ap Hywel ydyw yn anad dim, pedwar arglwydd Cymreig a ddaliodd ddinas y llengoedd am y rhan fwyaf o ganrif yn erbyn brenhinoedd Lloegr a barwniaid mwyaf y Mers.[[cite:cb24-clark-caerleon,cb24-lloyd-morgan]]",
        "## Rhagor i’w Ddarllen",
        "-> place-caerleon.html | Y gaer Rufeinig yng Nghaerllion",
        "-> place-newport-castle-gwent.html | Castell Casnewydd",
        "-> place-castell-machen.html | Castell Machen, cartref diweddarach arglwyddi Caerllion",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
    ])


LONG["castell-arnallt"] = dict(
    en=[
        "Castell Arnallt is a long, flat-topped mound on the meadows of the Usk near Llanover, between Abergavenny and Pontypool. It was the court of Seisyll ap Dyfnwal, the Welsh lord of Gwent Uwch Coed, and Cadw holds it to be almost certainly the site of a princely llys of the old kingdom of Gwent, the only one known to survive in the south-east of Wales.[[cite:cb24-cadw-arnallt]]",
        "|| Stands | On the floodplain of the Usk, in the community of Llanover[[cite:cb24-cadw-arnallt]]",
        "|| Lord | Seisyll ap Dyfnwal, lord of Gwent Uwch Coed[[cite:cb24-cadw-arnallt,cb24-lloyd-seisyll]]",
        "|| Destroyed | 1175, by William de Braose[[cite:cb24-cadw-arnallt]]",
        "|| Size | About 87 by 52 metres, up to 4 metres high[[cite:cb24-cadw-arnallt]]",
        "|| Protected | A scheduled monument since 20 June 1947[[cite:cb24-cadw-arnallt]]",
        "## A Court on the Usk",
        "The vale of the Usk below Abergavenny is wide and green. William Coxe stayed often at Llanover in the 1790s and loved the view from there: rich meadows sinking into an oval vale, crossed by the winding Usk, with the Skirrid, the Sugar Loaf, the Black Mountains and the Blorenge standing round.[[cite:cb24-coxe-llanover]] The church of Llanover stands on the bank of the river, and in it Coxe found the tomb of a family proud to be ‘lineally descended from the body of Cradocke Vraich vras, Earle of Hereford and Prince betweene Wye and Seaverne’.[[cite:cb24-coxe-llanover]]",
        "Castell Arnallt lies in those meadows. It is a large oblong mound with steep, cut-back sides and a fairly flat top, about 87 metres from east to west and 52 metres from north to south, standing up to 4 metres above the floodplain. Its top is divided into an upper and a lower enclosure.[[cite:cb24-cadw-arnallt]]",
        "It is far bigger than an ordinary castle mound, and Cadw thinks it was shaped out of a natural rise in the ground. A survey with instruments that see beneath the soil has found stone buildings on the summit, and clear stone footings run round the lower enclosure.[[cite:cb24-cadw-arnallt]] This was not a Norman motte but the walled home of a Welsh lord.",
        "-> town-llanover.html | Llanover",
        "## Seisyll ap Dyfnwal",
        "Seisyll ap Dyfnwal ruled Gwent Uwch Coed, the upland half of Gwent above the great forest of Wentwood.[[cite:cb24-cadw-arnallt,cb24-lloyd-gwent]] He was bound by marriage to the leading Welsh families of the South. His first wife was Dyddgu, sister of Iorwerth ab Owain of Caerleon, and his second was Gwladus, sister of the Lord Rhys, prince of Deheubarth.[[cite:cb24-lloyd-seisyll]]",
        "Those ties drew him into the wars of his kinsmen. In 1171, when Henry II took Caerleon from Iorwerth, Seisyll’s son Morgan rode with Iorwerth and his sons to burn the town of Caerleon up to the castle gate.[[cite:cb24-brut-1171]] Four years later Seisyll stood beside the Lord Rhys himself. In 1175 Rhys brought the princes of the South to the king at Gloucester, and among them, Brut y Tywysogion says, was ‘Seisyll, son of Dyvnwal, of Gwent Uchcoed, the man who was then married to Gwladus, sister of the lord Rhys’. They made their peace and all went home in quiet.[[cite:cb24-brut-1175,cb24-lloyd-seisyll]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> place-caerleon-castle.html | Caerleon Castle",
        "## The Year 1175",
        "That spring, before the council at Gloucester, there had been bloodshed on the border. On 12 April 1175 Henry of Hereford, lord of Brecknock and Upper Gwent, was slain in Gwent by Seisyll ap Dyfnwal.[[cite:g1b-ab-lloyd1175]] A record of the time of Edward I says it happened ‘iuxta castrum Arnaldi’, near Arnold’s Castle, south-east of Abergavenny. That is the first time the name of Castell Arnallt is written down.[[cite:g1b-ab-lloyd1175]]",
        "Henry’s lands passed through his sister Bertha to the house of Braose, and at the end of 1175 her son William de Braose took over Brecknock and Upper Gwent.[[cite:g1b-ab-lloyd1175]] He began his rule with revenge. Under the pretext of hearing a royal order about the bearing of arms, Seisyll, his son and other leading men of Gwent were called to the castle of Abergavenny, and there they were set upon and slain without warning.[[cite:g1b-ab-lloyd1175,cb24-brut-1175]]",
        "Brut y Tywysogion tells what came next. The French went to the court of Seisyll ap Dyfnwal, seized Gwladus his wife and killed his son Cadwaladr. ‘And on that day there was the most miserable slaughter of the good people of Gwent.’ After so open a betrayal, the chronicler adds, none of the Welsh dared trust the French.[[cite:cb24-brut-1175]] Lloyd adds that the boy Cadwaladr was seven years old.[[cite:g1b-ab-lloyd1175]]",
        "The court the raiders reached was Castell Arnallt. Cadw records the llys of Seisyll as destroyed by William de Braose in 1175, after the killing of the Welsh leaders of Gwent Uwch Coed.[[cite:cb24-cadw-arnallt]]",
        "## How Others Saw It",
        "The deed shocked men on both sides of the border. G. T. Clark, writing seven centuries later, still recorded that at Abergavenny Castle William de Braose ‘slaughtered, in 1175, a number of unarmed Welshmen’.[[cite:cb24-clark-caerleon]] Lloyd wrote that the border warfare was always harsh, but that it did not often witness treachery of so deep a dye, and that men thought it small wonder that misfortune should follow the lord of Abergavenny.[[cite:g1b-ab-lloyd1175]]",
        "-> battle-abergavenny.html | Abergavenny, 1175",
        "-> place-abergavenny-castle.html | Abergavenny Castle",
        "## Gwent Remembers",
        "Gwent did not forget. Lloyd writes that after seven years of waiting the men of Gwent found their chance in 1182, with the kinsfolk of Seisyll at their head.[[cite:cb24-lloyd-1182]] Gerald of Wales, who knew the story well, tells how the sons and grandsons of the slain, now grown to manhood, waited until the lord of Abergavenny was away. They hid by night in the wooded ditch of the castle.[[cite:cb24-gerald-abergavenny]]",
        "The day before, Gerald says, one of them, Seisyll ab Eudaf, said with a laugh to the constable, ‘Here will we enter this night’, and pointed to the lowest corner of the wall. The garrison stood guard all night. At daybreak, worn out, they lay down to rest, and the Welsh climbed the walls with ladders at the very place they had named.[[cite:cb24-gerald-abergavenny]]",
        "The constable and his wife were taken with many others, and only a few escaped into the great tower. Everything else in the castle was seized and burned. ‘And thus,’ Gerald wrote, ‘the crime was punished in the very place where it had been committed.’[[cite:cb24-gerald-abergavenny]]",
        "Nor did it end there. A little later the men of Gwent fell at dawn on Ranulf Poer, sheriff of Herefordshire, who had taken a leading part in the killings of 1175, while he was helping William de Braose to build a castle at Dingestow on the Trothy. Ranulf was killed and William barely escaped. Even when the justiciar of England came with fresh troops, Lloyd wrote, ‘the prestige and glory of the day remained with the Welsh’.[[cite:cb24-lloyd-1182]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## A Llys of Gwent",
        "So few Welsh courts of this age can still be pointed to on the ground that Castell Arnallt is precious. Cadw calls it of exceptional significance in south-east Wales, as the almost certain site of a documented princely llys of the kingdom of Gwent, of which no other example survives in the region.[[cite:cb24-cadw-arnallt]] It may even stand on an older site of the early Middle Ages, just as rare.[[cite:cb24-cadw-arnallt]]",
        "A llys was more than a fort. It was the place where a Welsh lord held court, heard his people, feasted his poets and gathered his men. The stone footings round the lower enclosure and the buildings found on the summit are the bones of such a place.[[cite:cb24-cadw-arnallt]]",
        "Because the chronicles give a year for its end, Cadw adds, the mound may also hold a fixed date for its destruction, a rare gift for anyone who digs there in future. It is likely to keep the remains of its buildings and the things its people used, and even traces of the land around it as it was.[[cite:cb24-cadw-arnallt]]",
        "## Castell Arnallt Today",
        "The mound still stands in the Usk meadows, a scheduled monument since 20 June 1947, its secrets still in the ground.[[cite:cb24-cadw-arnallt]] Coxe’s view still holds: the river, the meadows and the ring of mountains from the Skirrid to the Blorenge.[[cite:cb24-coxe-llanover]]",
        "For me the mound keeps the memory of Seisyll ap Dyfnwal, brother-in-law of the Lord Rhys, and of the good people of Gwent who died with him, and of the sons and grandsons who seven years later climbed the walls of Abergavenny to answer for them.[[cite:cb24-brut-1175,cb24-lloyd-1182]]",
        "## More to Read",
        "-> town-abergavenny.html | Abergavenny",
        "-> person-lady-llanover.html | Lady Llanover",
        "-> place-caerleon-castle.html | Caerleon Castle and the lords of Caerleon",
    ],
    cy=[
        "Twmpath hir, gwastad ei gopa ar ddolydd Wysg ger Llanofer, rhwng y Fenni a Phont-y-pŵl, yw Castell Arnallt. Hwn oedd llys Seisyll ap Dyfnwal, arglwydd Cymreig Gwent Uwch Coed, a barn Cadw yw ei fod bron yn sicr yn safle llys tywysogaidd o hen deyrnas Gwent, yr unig un y gwyddys iddo oroesi yn ne-ddwyrain Cymru.[[cite:cb24-cadw-arnallt]]",
        "|| Lleoliad | Ar orlifdir Wysg, yng nghymuned Llanofer[[cite:cb24-cadw-arnallt]]",
        "|| Arglwydd | Seisyll ap Dyfnwal, arglwydd Gwent Uwch Coed[[cite:cb24-cadw-arnallt,cb24-lloyd-seisyll]]",
        "|| Dinistriwyd | 1175, gan William de Braose[[cite:cb24-cadw-arnallt]]",
        "|| Maint | Tua 87 wrth 52 metr, hyd at 4 metr o uchder[[cite:cb24-cadw-arnallt]]",
        "|| Gwarchodaeth | Heneb gofrestredig ers 20 Mehefin 1947[[cite:cb24-cadw-arnallt]]",
        "## Llys ar Lan Wysg",
        "Mae dyffryn Wysg islaw’r Fenni yn llydan a gwyrdd. Arhosodd William Coxe yn aml yn Llanofer yn y 1790au a charu’r olygfa oddi yno: dolydd bras yn suddo i ddyffryn hirgrwn, a groesir gan Wysg droellog, gyda’r Ysgyryd, Pen-y-fâl, y Mynydd Du a’r Blorens yn sefyll o gwmpas.[[cite:cb24-coxe-llanover]] Saif eglwys Llanofer ar lan yr afon, ac ynddi cafodd Coxe feddrod teulu a ymfalchïai eu bod ‘lineally descended from the body of Cradocke Vraich vras, Earle of Hereford and Prince betweene Wye and Seaverne’.[[cite:cb24-coxe-llanover]]",
        "Yn y dolydd hynny y gorwedd Castell Arnallt. Twmpath mawr hirsgwar ydyw ag ochrau serth wedi’u naddu a chopa go wastad, tua 87 metr o’r dwyrain i’r gorllewin a 52 metr o’r gogledd i’r de, yn codi hyd at 4 metr uwchlaw’r gorlifdir. Rhennir ei gopa’n glos uchaf a chlos isaf.[[cite:cb24-cadw-arnallt]]",
        "Mae’n llawer mwy na thwmpath castell cyffredin, a thybia Cadw iddo gael ei lunio o godiad naturiol yn y tir. Mae arolwg ag offer sy’n gweld dan y pridd wedi canfod adeiladau carreg ar y copa, ac mae sylfeini cerrig clir yn rhedeg o amgylch y clos isaf.[[cite:cb24-cadw-arnallt]] Nid mwnt Normanaidd oedd hwn ond cartref caerog arglwydd Cymreig.",
        "-> town-llanover.html | Llanofer",
        "## Seisyll ap Dyfnwal",
        "Rheolai Seisyll ap Dyfnwal Went Uwch Coed, hanner ucheldirol Gwent uwchlaw fforest fawr Coed Gwent.[[cite:cb24-cadw-arnallt,cb24-lloyd-gwent]] Roedd ynghlwm drwy briodas wrth brif deuluoedd Cymreig y De. Ei wraig gyntaf oedd Dyddgu, chwaer Iorwerth ab Owain o Gaerllion, a’i ail oedd Gwladus, chwaer yr Arglwydd Rhys, tywysog Deheubarth.[[cite:cb24-lloyd-seisyll]]",
        "Tynnodd y clymau hynny ef i ryfeloedd ei geraint. Yn 1171, pan gymerodd Harri II Gaerllion oddi ar Iorwerth, marchogodd Morgan, mab Seisyll, gydag Iorwerth a’i feibion i losgi tref Caerllion hyd at borth y castell.[[cite:cb24-brut-1171]] Bedair blynedd wedyn safai Seisyll wrth ochr yr Arglwydd Rhys ei hun. Yn 1175 daeth Rhys â thywysogion y De at y brenin yng Nghaerloyw, ac yn eu plith, medd Brut y Tywysogion, roedd ‘Seisyll ap Dyfnwal o Went Uwch Coed, y gŵr a oedd yn briod bryd hynny â Gwladus, chwaer yr Arglwydd Rhys’. Gwnaethant eu heddwch ac aethant oll adref yn dawel.[[cite:cb24-brut-1175,cb24-lloyd-seisyll]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> place-caerleon-castle.html | Castell Caerllion",
        "## Y Flwyddyn 1175",
        "Y gwanwyn hwnnw, cyn y cyngor yng Nghaerloyw, bu tywallt gwaed ar y ffin. Ar 12 Ebrill 1175 lladdwyd Harri o Henffordd, arglwydd Brycheiniog a Gwent Uwch Coed, yng Ngwent gan Seisyll ap Dyfnwal.[[cite:g1b-ab-lloyd1175]] Dywed cofnod o amser Edward I i hynny ddigwydd ‘iuxta castrum Arnaldi’, ger Castell Arnallt, i’r de-ddwyrain o’r Fenni. Dyna’r tro cyntaf i enw Castell Arnallt gael ei ysgrifennu.[[cite:g1b-ab-lloyd1175]]",
        "Aeth tiroedd Harri drwy ei chwaer Bertha i dylwyth Braose, ac ar ddiwedd 1175 cymerodd ei mab William de Braose Frycheiniog a Gwent Uwch Coed.[[cite:g1b-ab-lloyd1175]] Dechreuodd ei reol â dial. Dan esgus clywed gorchymyn brenhinol am ddwyn arfau, galwyd Seisyll, ei fab a gwŷr blaenllaw eraill Gwent i gastell y Fenni, a dyna lle yr ymosodwyd arnynt a’u lladd yn ddirybudd.[[cite:g1b-ab-lloyd1175,cb24-brut-1175]]",
        "Mae Brut y Tywysogion yn adrodd beth a ddaeth wedyn. Aeth y Ffrancod i lys Seisyll ap Dyfnwal, dal Gwladus ei wraig a lladd ei fab Cadwaladr. ‘Ac ar y dydd hwnnw y bu’r lladdfa druenusaf ar bobl dda Gwent.’ Wedi brad mor agored, ychwanega’r croniclydd, ni feiddiai’r un o’r Cymry ymddiried yn y Ffrancod.[[cite:cb24-brut-1175]] Ychwanega Lloyd mai saith oed oedd y bachgen Cadwaladr.[[cite:g1b-ab-lloyd1175]]",
        "Y llys a gyrhaeddodd yr ysbeilwyr oedd Castell Arnallt. Mae Cadw yn cofnodi i lys Seisyll gael ei ddinistrio gan William de Braose yn 1175, wedi lladd arweinwyr Cymreig Gwent Uwch Coed.[[cite:cb24-cadw-arnallt]]",
        "## Sut y Gwelai Eraill Hyn",
        "Ysgydwodd y weithred ddynion ar ddwy ochr y ffin. Cofnododd G. T. Clark, yn ysgrifennu saith canrif yn ddiweddarach, fod William de Braose yng nghastell y Fenni ‘slaughtered, in 1175, a number of unarmed Welshmen’.[[cite:cb24-clark-caerleon]] Ysgrifennodd Lloyd fod rhyfela’r ffin bob amser yn galed, ond na welai’n aml frad mor ddu, ac na synnai neb pan ddilynodd anffawd arglwydd y Fenni.[[cite:g1b-ab-lloyd1175]]",
        "-> battle-abergavenny.html | Y Fenni, 1175",
        "-> place-abergavenny-castle.html | Castell y Fenni",
        "## Gwent yn Cofio",
        "Nid anghofiodd Gwent. Ysgrifenna Lloyd i wŷr Gwent, wedi saith mlynedd o aros, gael eu cyfle yn 1182, â thylwyth Seisyll ar eu blaen.[[cite:cb24-lloyd-1182]] Mae Gerallt Gymro, a wyddai’r hanes yn dda, yn adrodd sut yr arhosodd meibion ac wyrion y rhai a laddwyd, wedi tyfu’n ddynion, nes bod arglwydd y Fenni oddi cartref. Ymguddiasant liw nos yn ffos goediog y castell.[[cite:cb24-gerald-abergavenny]]",
        "Y diwrnod cynt, medd Gerallt, dywedodd un ohonynt, Seisyll ab Euddaf, dan chwerthin wrth y cwnstabl, ‘Yma y down i mewn heno’, a phwyntio at gornel isaf y mur. Bu’r garsiwn ar wyliadwriaeth drwy’r nos. Ar doriad dydd, wedi blino, aethant i orffwys, a dringodd y Cymry’r muriau ag ysgolion yn yr union fan a enwyd ganddynt.[[cite:cb24-gerald-abergavenny]]",
        "Daliwyd y cwnstabl a’i wraig gyda llawer eraill, ac ychydig yn unig a ddihangodd i’r tŵr mawr. Cipiwyd a llosgwyd popeth arall yn y castell. ‘Ac felly,’ ysgrifennodd Gerallt, ‘cosbwyd y drosedd yn yr union le y’i cyflawnwyd.’[[cite:cb24-gerald-abergavenny]]",
        "Ac nid dyna’r diwedd. Ychydig wedyn ymosododd gwŷr Gwent ar doriad gwawr ar Ranulf Poer, siryf Henffordd, a fu â rhan flaenllaw yn lladdfa 1175, tra oedd yn helpu William de Braose i godi castell yn Llanddingad ar afon Troddi. Lladdwyd Ranulf a phrin y dihangodd William. Hyd yn oed pan ddaeth ustus Lloegr ag atgyfnerthion, ysgrifennodd Lloyd, ‘arhosodd bri a gogoniant y dydd gyda’r Cymry’.[[cite:cb24-lloyd-1182]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Llys yng Ngwent",
        "Cyn lleied o lysoedd Cymreig yr oes hon y gellir pwyntio atynt ar y tir fel bod Castell Arnallt yn werthfawr. Geilw Cadw ef o arwyddocâd eithriadol yn ne-ddwyrain Cymru, fel safle bron yn sicr llys tywysogaidd a gofnodwyd o deyrnas Gwent, heb enghraifft arall wedi goroesi yn y rhanbarth.[[cite:cb24-cadw-arnallt]] Gall hyd yn oed sefyll ar safle hŷn o’r Oesoedd Canol cynnar, yr un mor brin.[[cite:cb24-cadw-arnallt]]",
        "Roedd llys yn fwy na chaer. Dyma’r lle y cynhaliai arglwydd Cymreig ei lys, y gwrandawai ar ei bobl, y gwleddai ei feirdd ac y casglai ei wŷr. Esgyrn lle o’r fath yw’r sylfeini cerrig o amgylch y clos isaf a’r adeiladau a ganfuwyd ar y copa.[[cite:cb24-cadw-arnallt]]",
        "Gan fod y croniclau’n rhoi blwyddyn ei ddiwedd, ychwanega Cadw, gall y twmpath hefyd gadw dyddiad pendant ei ddinistrio, rhodd brin i unrhyw un a fydd yn cloddio yno yn y dyfodol. Mae’n debyg o gadw olion ei adeiladau a’r pethau a ddefnyddiai ei bobl, a hyd yn oed olion y tir o’i gwmpas fel yr oedd.[[cite:cb24-cadw-arnallt]]",
        "## Castell Arnallt Heddiw",
        "Mae’r twmpath yn sefyll o hyd yn nolydd Wysg, yn heneb gofrestredig ers 20 Mehefin 1947, a’i gyfrinachau yn y ddaear o hyd.[[cite:cb24-cadw-arnallt]] Mae golygfa Coxe yno o hyd: yr afon, y dolydd a’r cylch o fynyddoedd o’r Ysgyryd i’r Blorens.[[cite:cb24-coxe-llanover]]",
        "I mi mae’r twmpath yn cadw cof Seisyll ap Dyfnwal, brawd-yng-nghyfraith yr Arglwydd Rhys, a phobl dda Gwent a fu farw gydag ef, a’r meibion a’r wyrion a ddringodd furiau’r Fenni saith mlynedd yn ddiweddarach i ateb drostynt.[[cite:cb24-brut-1175,cb24-lloyd-1182]]",
        "## Rhagor i’w Ddarllen",
        "-> town-abergavenny.html | Y Fenni",
        "-> person-lady-llanover.html | Arglwyddes Llanofer",
        "-> place-caerleon-castle.html | Castell Caerllion ac arglwyddi Caerllion",
    ])


LONG["carreghofa-castle"] = dict(
    en=[
        "Carreghofa Castle stood on the border of Powys at Llanymynech, where the Tanat meets the Vyrnwy. It was raised by a Norman earl in 1101, taken and destroyed by the princes of Powys in 1163, and held by Gwenwynwyn against the king’s men in 1213. Lloyd called it ‘the rock of Carreghofa’, the southern end of Llywelyn the Great’s safe eastern border.[[cite:cb24-lloyd-belleme,f8c-lloyd2-owainfychan,u0712a-lloyd-1212,cb24-lloyd-1197]]",
        "|| Stands | Carreghofa, a township in the parish of Llanymynech[[cite:cb24-lloyd-belleme]]",
        "|| Built | 1101–2, by Robert of Bellême, Earl of Shrewsbury[[cite:cb24-lloyd-belleme,cb24-clark-carreg]]",
        "|| Taken | 1163, by Owain Cyfeiliog and Owain Fychan[[cite:f8c-lloyd2-owainfychan,cb24-brut-1163]]",
        "|| Held | By Gwenwynwyn of Powys from about 1197[[cite:cb24-lloyd-1197]]",
        "|| Protected | A ringwork here is a scheduled monument[[cite:cb24-cadw-carreghofa]]",
        "## Where Two Rivers Meet",
        "Carreghofa is a township in the parish of Llanymynech, on the border between Powys and Shropshire.[[cite:cb24-lloyd-belleme]] The castle stood close to where the Tanat joins the Vyrnwy, and it was built to command both valleys, the roads into the heart of Powys.[[cite:cb24-lloyd-belleme]]",
        "In the age of the princes this was the heart of Powys. Lloyd calls it ‘the land of Cadell and Tysilio’, and writes that for a few years at the start of the twelfth century fortune favoured it.[[cite:cb24-lloyd-belleme]] The castle at Carreghofa was built to hold that land in check.",
        "-> person-tysilio.html | Tysilio, saint of Powys",
        "## Robert of Bellême’s Castle",
        "In 1098 Robert of Bellême became Earl of Shrewsbury. Lloyd says that in his four years on the border the only step he took against the Welsh of which there is a clear record was the building of a new castle at Carreghofa, ‘intended to command the valleys of the Tanat and Vyrnwy’.[[cite:cb24-lloyd-belleme]] The chronicler Florence of Worcester wrote under 1101 that the earl began to build another stronghold in Wales ‘in a place called Caroclove’.[[cite:cb24-lloyd-belleme]]",
        "G. T. Clark adds that it was said to have been built about 1101–2 in great haste, ‘in advance of the frontier’.[[cite:cb24-clark-carreg]] Haste was needed. In the summer of 1102 Robert rose against Henry I, and he won the sons of Bleddyn, Cadwgan, Iorwerth and Maredudd, to his side with gifts and promises of freedom.[[cite:cb24-lloyd-belleme]] Robert fell that same year, and his castle on the Tanat passed in time to the king.[[cite:cb24-lloyd-belleme,cb24-clark-carreg]]",
        "Clark says that in 1160 Henry II held it and kept a garrison in it.[[cite:cb24-clark-carreg]] By then it was a royal castle, standing on the edge of Powys under the eye of a strong English king. Clark counted it as one of the two castles of Robert of Bellême that played a real part in the struggles of the age, the other being Bridgnorth, and Carreghofa was the one thrust out ahead of the frontier, into Wales.[[cite:cb24-clark-carreg]]",
        "## The Two Owains, 1163",
        "Then came a change. Madog ap Maredudd, the last prince to rule the whole of Powys, died, and his land was shared among Owain Cyfeiliog, Iorwerth the Red and Madog’s sons Gruffudd, Owain Fychan and Owain Brogyntyn.[[cite:f8c-lloyd2-owainfychan,g3a-lloyd-powys]] The friendship with the English crown that Madog had kept came to an end.[[cite:g3a-lloyd-powys]]",
        "In 1163 two of the new rulers joined forces. Owain Cyfeiliog and his cousin Owain Fychan attacked the royal castle of Carreghofa and destroyed it. Lloyd saw in that blow a sign that one of the conditions that had given Henry II his early hold over the Welsh had gone.[[cite:f8c-lloyd2-owainfychan,g3a-lloyd-powys]]",
        "Brut y Tywysogion records it in a single line: ‘The ensuing year, Caer Offa fell before Owain, son of Gruffudd’, with Owain son of Madog and others. Most of the manuscripts give the true name of the place, ‘Karrekgoua’.[[cite:cb24-brut-1163]]",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd",
        "## Owain Fychan, Lord of Carreghofa",
        "Owain Fychan, son of Madog ap Maredudd, was lord of Mechain, Cynllaith and Mochnant Is Rhaeadr, the lands around the Tanat.[[cite:g3a-lloyd-powys]] Carreghofa became his. Lloyd calls it ‘his castle of Carreg Hofa’, a royal stronghold that the Welsh had taken in 1163.[[cite:f8c-lloyd2-owainfychan]]",
        "The great court poet of Powys, Cynddelw Brydydd Mawr, sang of him in battle: ‘Leading his host mid the uproar of battle, / A roar as of torrents falling into the full sea.’[[cite:f8c-lloyd2-owainfychan]] Cynddelw called him lord of Mochnant, ruler of Mechain and fair leader of Cynllaith.[[cite:g3a-lloyd-powys]]",
        "Owain Fychan died at Carreghofa in 1187, a little before Gerald of Wales passed that way. He fell at Gwern y Figyn, near his castle, in a night attack by his cousins Gwenwynwyn and Cadwallon, the sons of Owain Cyfeiliog.[[cite:f8c-lloyd2-owainfychan,cb24-brut-1187]] The chronicler wrote a fine farewell for him: ‘a man of great celebrity; for he was powerful and comely and amiable and generous, and a pattern of good manners’.[[cite:cb24-brut-1187]]",
        "-> text-cynddelw-englynion-owain-fychan.html | Cynddelw’s verses to Owain Fychan",
        "-> person-cynddelw.html | Cynddelw Brydydd Mawr",
        "## Gwenwynwyn’s Castle",
        "For a few years after 1187 the castle seems to have passed out of Welsh hands again. About 1197 Gwenwynwyn, now prince of southern Powys, won the border castle of Carreg Hofa back from the English in a bargain with the king’s government. The Welsh annals put it in four Latin words: ‘Regi pro Carrec Huwa dedit’.[[cite:cb24-lloyd-1197]]",
        "That success, Lloyd writes, led Gwenwynwyn to dream of greater things. He aspired, in the words of the Chronicle of the Princes, ‘to restore to the Welsh their ancient and due rights, possessions, and boundaries’.[[cite:cb24-lloyd-1197]] Carreghofa was the first step on that road, a Welsh castle on the very edge of Powys.",
        "Fifteen years later Gwenwynwyn stood with Llywelyn the Great. In 1212 the princes of Wales rose together against King John, and Gwenwynwyn joined them, for Robert of Vieuxpont, the king’s lieutenant in Powys, was edging him out of his lands.[[cite:u0712a-lloyd-1212]] Early in 1213 Llywelyn took Rhuddlan and Degannwy, the last royal castles in Gwynedd. At the same time Gwenwynwyn, in Lloyd’s words, ‘was able to keep Robert of Vieuxpont at bay at Carreghofa on the Tanat’.[[cite:u0712a-lloyd-1212]]",
        "-> person-gwenwynwyn.html | Gwenwynwyn",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "## The Rock of Carreghofa",
        "In the years of Llywelyn’s greatness the land north of Carreghofa was held for him by Madog ap Gruffudd, lord of northern Powys and founder of the abbey of Valle Crucis, whose lands stretched from the Tanat to the outskirts of Chester. Madog was faithful to Llywelyn to the end of his life, and Lloyd says his loyalty, with the friendship of the Earls of Chester, put Llywelyn at ease about his eastern border ‘as far south as the rock of Carreghofa’.[[cite:cb24-lloyd-1197]]",
        "After that the castle fades from the records. Clark, writing in 1884, said simply that it ‘has long been utterly destroyed’.[[cite:cb24-clark-carreg]] Lloyd pointed readers who wanted its full story to the Montgomeryshire Collections, the journal of the county’s antiquaries.[[cite:cb24-lloyd-belleme]]",
        "## The Ringwork Today",
        "On a promontory at Carreghofa there is a medieval ringwork, well preserved, that Cadw scheduled on 11 July 1988. A half-circle bank about 1.5 metres high, with a ditch about 4 metres wide outside it, closes off an inner space about 30 metres long and up to 15 metres wide. There is no sign of an entrance, and nothing shows inside except a small hollow.[[cite:cb24-cadw-carreghofa]]",
        "Cadw is careful to say that it is not certainly Carreghofa Castle.[[cite:cb24-cadw-carreghofa]] It may be the castle of Robert of Bellême, Owain Fychan and Gwenwynwyn, or the remains of some smaller work nearby. Either way Cadw holds it to be of national importance, an important part of the medieval landscape that may still keep evidence of its age, its plan and how it was built.[[cite:cb24-cadw-carreghofa]]",
        "For me the name is enough. Carreghofa was a castle built to hold Powys down, and the princes of Powys took it, held it and kept the king’s men at bay from it.[[cite:f8c-lloyd2-owainfychan,u0712a-lloyd-1212]]",
        "## More to Read",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> place-powis.html | Powis Castle, the red castle of the princes of Powys",
    ],
    cy=[
        "Safai Castell Carreghwfa ar ffin Powys yn Llanymynech, lle mae Tanad yn cwrdd ag Efyrnwy. Fe’i codwyd gan iarll Normanaidd yn 1101, fe’i cipiwyd a’i ddinistrio gan dywysogion Powys yn 1163, a’i ddal gan Wenwynwyn yn erbyn gwŷr y brenin yn 1213. Galwodd Lloyd ef yn ‘graig Carreghwfa’, pen deheuol ffin ddwyreiniol ddiogel Llywelyn Fawr.[[cite:cb24-lloyd-belleme,f8c-lloyd2-owainfychan,u0712a-lloyd-1212,cb24-lloyd-1197]]",
        "|| Lleoliad | Carreghwfa, trefgordd ym mhlwyf Llanymynech[[cite:cb24-lloyd-belleme]]",
        "|| Codwyd | 1101–2, gan Robert o Bellême, Iarll Amwythig[[cite:cb24-lloyd-belleme,cb24-clark-carreg]]",
        "|| Cipiwyd | 1163, gan Owain Cyfeiliog ac Owain Fychan[[cite:f8c-lloyd2-owainfychan,cb24-brut-1163]]",
        "|| Daliwyd | Gan Wenwynwyn o Bowys o tua 1197[[cite:cb24-lloyd-1197]]",
        "|| Gwarchodaeth | Mae cylchfur yma’n heneb gofrestredig[[cite:cb24-cadw-carreghofa]]",
        "## Lle Mae Dwy Afon yn Cwrdd",
        "Trefgordd ym mhlwyf Llanymynech yw Carreghwfa, ar y ffin rhwng Powys a swydd Amwythig.[[cite:cb24-lloyd-belleme]] Safai’r castell yn agos at y fan lle mae Tanad yn ymuno ag Efyrnwy, ac fe’i codwyd i reoli’r ddau ddyffryn, y ffyrdd i galon Powys.[[cite:cb24-lloyd-belleme]]",
        "Yn oes y tywysogion hwn oedd calon Powys. Geilw Lloyd hi’n ‘wlad Cadell a Thysilio’, ac ysgrifenna i ffawd ei ffafrio am rai blynyddoedd ar ddechrau’r ddeuddegfed ganrif.[[cite:cb24-lloyd-belleme]] Codwyd y castell yng Ngharreghwfa i gadw’r tir hwnnw dan reolaeth.",
        "-> person-tysilio.html | Tysilio, sant Powys",
        "## Castell Robert o Bellême",
        "Yn 1098 daeth Robert o Bellême yn Iarll Amwythig. Dywed Lloyd mai’r unig gam a gymerodd yn erbyn y Cymry yn ei bedair blynedd ar y ffin y mae cofnod clir ohono oedd codi castell newydd yng Ngharreghwfa, ‘i reoli dyffrynnoedd Tanad ac Efyrnwy’.[[cite:cb24-lloyd-belleme]] Ysgrifennodd y croniclydd Florence o Gaerwrangon dan 1101 i’r iarll ddechrau codi amddiffynfa arall yng Nghymru ‘mewn lle a elwir Caroclove’.[[cite:cb24-lloyd-belleme]]",
        "Ychwanega G. T. Clark y dywedid iddo gael ei godi tua 1101–2 ar frys mawr, ‘o flaen y ffin’.[[cite:cb24-clark-carreg]] Roedd angen brys. Yn haf 1102 cododd Robert yn erbyn Harri I, ac enillodd feibion Bleddyn, Cadwgan, Iorwerth a Maredudd, i’w ochr â rhoddion ac addewid o ryddid.[[cite:cb24-lloyd-belleme]] Syrthiodd Robert yr un flwyddyn, ac aeth ei gastell ar Danad ymhen amser i’r brenin.[[cite:cb24-lloyd-belleme,cb24-clark-carreg]]",
        "Dywed Clark fod Harri II yn ei ddal yn 1160 a’i fod yn cadw garsiwn ynddo.[[cite:cb24-clark-carreg]] Erbyn hynny castell brenhinol ydoedd, yn sefyll ar ymyl Powys dan lygad brenin cryf o Sais. Cyfrifai Clark ef yn un o ddau gastell Robert de Bellême a fu â rhan wirioneddol ym mrwydrau’r oes, a’r llall oedd Bridgnorth, a Charreghwfa oedd yr un a wthiwyd allan o flaen y ffin, i mewn i Gymru.[[cite:cb24-clark-carreg]]",
        "## Y Ddau Owain, 1163",
        "Yna daeth newid. Bu farw Madog ap Maredudd, y tywysog olaf i reoli Powys gyfan, a rhannwyd ei dir rhwng Owain Cyfeiliog, Iorwerth Goch a meibion Madog, Gruffudd, Owain Fychan ac Owain Brogyntyn.[[cite:f8c-lloyd2-owainfychan,g3a-lloyd-powys]] Daeth y cyfeillgarwch â choron Lloegr a gadwasai Madog i ben.[[cite:g3a-lloyd-powys]]",
        "Yn 1163 ymunodd dau o’r rheolwyr newydd. Ymosododd Owain Cyfeiliog a’i gefnder Owain Fychan ar gastell brenhinol Carreghwfa a’i ddinistrio. Gwelai Lloyd yn yr ergyd honno arwydd fod un o’r amodau a roesai i Harri II ei afael cynnar ar y Cymry wedi mynd.[[cite:f8c-lloyd2-owainfychan,g3a-lloyd-powys]]",
        "Mae Brut y Tywysogion yn ei gofnodi mewn un llinell: ‘Y ulwydyn rac wyneb y dygwydawd Kaer Offa y gan Owein ab Gruffud’, gydag Owain ap Madog ac eraill. Mae’r rhan fwyaf o’r llawysgrifau’n rhoi gwir enw’r lle, ‘Karrekgoua’.[[cite:cb24-brut-1163]]",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd",
        "## Owain Fychan, Arglwydd Carreghwfa",
        "Roedd Owain Fychan, mab Madog ap Maredudd, yn arglwydd Mechain, Cynllaith a Mochnant Is Rhaeadr, y tiroedd o amgylch Tanad.[[cite:g3a-lloyd-powys]] Daeth Carreghwfa yn eiddo iddo. Geilw Lloyd ef yn ‘ei gastell yng Ngharreg Hwfa’, cadarnle brenhinol a gipiwyd gan y Cymry yn 1163.[[cite:f8c-lloyd2-owainfychan]]",
        "Canodd prif fardd llys Powys, Cynddelw Brydydd Mawr, iddo mewn brwydr, yn ei arwain ei lu yng nghanol twrw’r gad fel rhuo llifeiriant yn syrthio i’r môr llawn.[[cite:f8c-lloyd2-owainfychan]] Galwodd Cynddelw ef yn arglwydd Mochnant, rheolwr Mechain a phennaeth teg Cynllaith.[[cite:g3a-lloyd-powys]]",
        "Bu farw Owain Fychan yng Ngharreghwfa yn 1187, ychydig cyn i Gerallt Gymro fynd y ffordd honno. Syrthiodd yng Ngwern y Figyn, ger ei gastell, mewn ymosodiad liw nos gan ei gefndryd Gwenwynwyn a Chadwallon, meibion Owain Cyfeiliog.[[cite:f8c-lloyd2-owainfychan,cb24-brut-1187]] Ysgrifennodd y croniclydd ffarwél hardd iddo: ‘gŵr o fri mawr; oherwydd yr oedd yn nerthol a theg a hawddgar a hael, ac yn batrwm o foesau da’.[[cite:cb24-brut-1187]]",
        "-> text-cynddelw-englynion-owain-fychan.html | Englynion Cynddelw i Owain Fychan",
        "-> person-cynddelw.html | Cynddelw Brydydd Mawr",
        "## Castell Gwenwynwyn",
        "Am rai blynyddoedd wedi 1187 mae’n ymddangos i’r castell fynd o ddwylo’r Cymry eto. Tua 1197 enillodd Gwenwynwyn, tywysog de Powys bellach, gastell ffin Carreghwfa yn ôl gan y Saeson mewn bargen â llywodraeth y brenin. Mae’r annalau Cymreig yn ei roi mewn pedwar gair Lladin: ‘Regi pro Carrec Huwa dedit’.[[cite:cb24-lloyd-1197]]",
        "Arweiniodd y llwyddiant hwnnw, medd Lloyd, i Wenwynwyn freuddwydio am bethau mwy. Ceisiai, yng ngeiriau Brut y Tywysogion, ‘talu y hen deilygdawt yr kymry ae hen briodolder ae teruyneu’, adfer i’r Cymry eu hen hawliau, eu heiddo a’u ffiniau.[[cite:cb24-lloyd-1197]] Carreghwfa oedd y cam cyntaf ar y ffordd honno, castell Cymreig ar union ymyl Powys.",
        "Bymtheng mlynedd wedyn safai Gwenwynwyn gyda Llywelyn Fawr. Yn 1212 cododd tywysogion Cymru ynghyd yn erbyn y Brenin John, ac ymunodd Gwenwynwyn â hwy, gan fod Robert o Vieuxpont, rhaglaw’r brenin ym Mhowys, yn ei wthio o’i diroedd.[[cite:u0712a-lloyd-1212]] Yn gynnar yn 1213 cipiodd Llywelyn Ruddlan a Degannwy, y cestyll brenhinol olaf yng Ngwynedd. Ar yr un pryd, yng ngeiriau Lloyd, ‘gallodd Gwenwynwyn gadw Robert o Vieuxpont draw yng Ngharreghwfa ar Danad’.[[cite:u0712a-lloyd-1212]]",
        "-> person-gwenwynwyn.html | Gwenwynwyn",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Craig Carreghwfa",
        "Ym mlynyddoedd mawredd Llywelyn daliwyd y tir i’r gogledd o Garreghwfa drosto gan Fadog ap Gruffudd, arglwydd gogledd Powys a sylfaenydd abaty Glyn y Groes, yr ymestynnai ei diroedd o Danad hyd gyrion Caer. Bu Madog yn ffyddlon i Lywelyn hyd ddiwedd ei oes, a dywed Lloyd i’w ffyddlondeb, gyda chyfeillgarwch ieirll Caer, roi tawelwch meddwl i Lywelyn am ei ffin ddwyreiniol ‘cyn belled i’r de â chraig Carreghwfa’.[[cite:cb24-lloyd-1197]]",
        "Wedi hynny mae’r castell yn diflannu o’r cofnodion. Dywedodd Clark, yn ysgrifennu yn 1884, yn syml ei fod ‘wedi’i ddinistrio’n llwyr ers tro’.[[cite:cb24-clark-carreg]] Cyfeiriodd Lloyd y rhai a fynnai’r hanes llawn at y Montgomeryshire Collections, cylchgrawn hynafiaethwyr y sir.[[cite:cb24-lloyd-belleme]]",
        "## Y Cylchfur Heddiw",
        "Ar bentir yng Ngharreghwfa mae cylchfur canoloesol, mewn cyflwr da, a gofrestrwyd gan Cadw ar 11 Gorffennaf 1988. Mae clawdd hanner cylch tua 1.5 metr o uchder, â ffos tua 4 metr o led y tu allan iddo, yn cau llecyn mewnol tua 30 metr o hyd a hyd at 15 metr o led. Nid oes ôl mynedfa, ac ni welir dim y tu mewn ond pant bach.[[cite:cb24-cadw-carreghofa]]",
        "Mae Cadw yn ofalus i ddweud nad yw’n sicr mai Castell Carreghwfa ydyw.[[cite:cb24-cadw-carreghofa]] Gall fod yn gastell Robert o Bellême, Owain Fychan a Gwenwynwyn, neu’n olion rhyw waith llai gerllaw. Y naill ffordd neu’r llall, barn Cadw yw ei fod o bwys cenedlaethol, yn rhan bwysig o’r dirwedd ganoloesol a all gadw tystiolaeth o hyd am ei oed, ei gynllun a sut y’i codwyd.[[cite:cb24-cadw-carreghofa]]",
        "I mi mae’r enw’n ddigon. Castell a godwyd i ddal Powys i lawr oedd Carreghwfa, a chipiodd tywysogion Powys ef, ei ddal, a chadw gwŷr y brenin draw ohono.[[cite:f8c-lloyd2-owainfychan,u0712a-lloyd-1212]]",
        "## Rhagor i’w Ddarllen",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "-> place-powis.html | Castell Powis, castell coch tywysogion Powys",
    ])


LONG["castell-caer-wedros"] = dict(
    en=[
        "Castell Caer Wedros is a castle mound near Llwyndafydd, a little way inland from the cliffs of Cardigan Bay between New Quay and Llangrannog. It was the castle of the commote of Caerwedros, and in 1136 Owain Gwynedd and his brother Cadwaladr burned it on their great march through Ceredigion.[[cite:cb24-lloyd-caerwedros,cb24-brut-1136]]",
        "|| Stands | In the community of Llandysiliogogo, Ceredigion[[cite:cb24-cadw-wedros]]",
        "|| Commote | Caerwedros, in Is Aeron[[cite:cb24-lloyd-caerwedros]]",
        "|| Destroyed | 1136, by Owain and Cadwaladr, sons of Gruffudd ap Cynan[[cite:cb24-brut-1136,cb24-lloyd-caerwedros]]",
        "|| Size | A mound about 5 metres high and 12 metres across the top[[cite:cb24-cadw-wedros]]",
        "|| Protected | A scheduled monument since 15 September 1949[[cite:cb24-cadw-wedros]]",
        "## The Commote of Caerwedros",
        "The old land of Ceredigion was split by the river Aeron. Below the Aeron, in Is Aeron, there were four commotes, and of these Caerwedros was the coast region, reaching as far as Llangrannog.[[cite:cb24-lloyd-caerwedros]] J. E. Lloyd wrote that its castle stood, at any rate after the Norman Conquest, a short distance from Llwyn Dafydd.[[cite:cb24-lloyd-caerwedros]]",
        "The castle took its name from the commote, and the commote from the caer. The mound stands in the parish of Llandysiliogogo. Samuel Lewis explained that the parish took its name from its church of St Tysilio, and that ‘Gogo’, more properly ‘Gogofau’, came from the many caves the sea had worn in the rocks along its shore.[[cite:cb24-lewis-llandysilio]] In his day small ships worked out of the little haven of Cwm Tudu, carrying limestone and culm.[[cite:cb24-lewis-llandysilio]]",
        "-> person-tysilio.html | Tysilio",
        "## Cynog and the Giant of Caer Wedros",
        "Caer Wedros had a name in Welsh poetry long before any castle stood there. A cywydd to St Cynog, son of Brychan, by Hywel ab Dafydd ab Ieuan ab Rhys, tells how Cynog came to Caer Wedros in Ceredigion and met a giant there who ate men.[[cite:sp-cynog-lbs]]",
        "To spare the giant’s victim, Cynog let the giant cut a slice from his own thigh, and over the wound grew ‘a sheep’s white wool’. When the giant came back for more, Cynog slew him with his ‘torque from heaven’, made of red-yellow metal without the hand of any smith.[[cite:sp-cynog-lbs]] The poet ends by asking Cynog to guard Brycheiniog, as its ‘head and protector’.[[cite:sp-cynog-lbs]]",
        "-> person-cynog.html | Cynog",
        "-> person-brychan.html | Brychan",
        "## A Land of Castles",
        "The Normans came into Ceredigion under Gilbert fitz Richard of Clare, and they ringed the land with castles. Lloyd wrote that in the quarter of a century after that conquest no part of Wales more truly earned the name ‘a land of castles’ than Ceredigion.[[cite:cb24-lloyd-caerwedros]] There were castles at Llanfihangel Geneu’r Glyn, in the centre of the county, in the valley of the Cletwr, at Ystrad Meurig, Peithyll and Blaenporth, and, on the coast of Is Aeron, at Caerwedros.[[cite:cb24-lloyd-caerwedros]]",
        "Cadw records Castell Caer Wedros as an English foundation.[[cite:cb24-cadw-wedros]] It was a motte: a tall mound of earth thrown up from a deep ditch, with a tower on top. From here a Norman lord could hold the coast commote and its people. It would not be for long.",
        "## The Rising of 1136",
        "Henry I died at the end of 1135, and across South Wales the Cymry rose. On 1 January 1136 they won a victory in Gower, and in April the lord of Ceredigion, Richard fitz Gilbert, was killed in the woods of Coed Grwyne in Gwent.[[cite:g3a-lloyd-1136,w3a-lloyd-1136]] The way into Ceredigion was open, and the princes of Gwynedd took it.",
        "Owain and Cadwaladr, the sons of Gruffudd ap Cynan, led a large army into Ceredigion. The chronicler of Llanbadarn greeted them with joy. He called them ‘the ornament of all the Britons, their safety, their liberty, and their strength’, ‘two brave lions’, ‘protectors of the churches’ and ‘the defenders of the poor’.[[cite:cb24-brut-1136]]",
        "They burned the castle of Walter de Bec at Llanfihangel and then fought against the castle of Aberystwyth and burned it too.[[cite:cb24-brut-1136]] Marching south, they were joined by Hywel ap Maredudd of Cantref Bychan and Madog ab Idnerth of Rhwng Gwy a Hafren, with the two sons of Hywel, Maredudd and Rhys.[[cite:cb24-brut-1136,cb24-lloyd-caerwedros]]",
        "Together they burned three more castles: the castle of Richard de la Mare, the castle of Dinerth, and the castle of Caerwedros, which Lloyd places at Llwyn Dafydd.[[cite:cb24-brut-1136,cb24-lloyd-caerwedros]] The Welsh text of Brut y Tywysogion names it ‘chastell Kaer Wedros’.[[cite:cb24-brut-1136]] Cadw gives the year of its destruction as 1137; the chronicles and Lloyd put it in the campaign of 1136.[[cite:cb24-cadw-wedros,cb24-lloyd-caerwedros]]",
        "Then, Lloyd writes, the princes had gathered so much plunder that they went home to dispose of it before doing anything more.[[cite:cb24-lloyd-caerwedros]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> person-cadwaladr.html | Cadwaladr ap Gruffudd",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, their father",
        "## Crug Mawr",
        "They did not stay away long. About Michaelmas they came back into Ceredigion with Gruffudd ap Rhys and many hundreds of well-armed horsemen.[[cite:w3a-lloyd-1136]] Brut y Tywysogion speaks of some six thousand fine foot soldiers and two thousand horsemen in mail.[[cite:cb24-brut-1136]]",
        "At Crug Mawr, two miles from Cardigan, they met the Norman lords of the South: Stephen the constable, Robert fitz Martin, and William and Maurice, sons of Gerald of Windsor. The Normans were driven back to the Teifi, the bridge broke under them and the river was choked with men and horses. Only the castle of Cardigan held out.[[cite:w3a-lloyd-1136]] After that great day the Norman hold on Ceredigion was broken, and I have found no record of the castle of Caerwedros after that year.[[cite:w3a-lloyd-1136]]",
        "-> battle-crug-mawr.html | The battle of Crug Mawr, 1136",
        "-> place-cardigan.html | Cardigan Castle",
        "## The Mound",
        "What is left is a good, clear motte. Cadw describes a mound about 5 metres high and about 12 metres across the top, ringed by a ditch cut down into the rock. Beyond the ditch is an outer bank about 10 metres wide, standing between 2.6 and 3.3 metres above the bottom of the ditch.[[cite:cb24-cadw-wedros]]",
        "The outer bank survives well on the west, south and east, but on the north it is mostly lost in gardens. The ground falls away on the west and south, and on the south-east there are faint traces of another ditch further out.[[cite:cb24-cadw-wedros]] Cadw scheduled it on 15 September 1949 and holds it to be well preserved and of national importance, with a strong chance that remains of its buildings and the layers left by its people still lie in the ground.[[cite:cb24-cadw-wedros]]",
        "Samuel Lewis knew the place in 1849 as Castell Llwyn Dafydd. He described a round space nearly 200 feet across, strongly guarded by moats and ramparts, with what looked like a large burial mound inside. Nothing, he wrote, was surely known of its origin or history, but some thought it was the castle of Mab Wynion, which the Lord Rhys took in 1164.[[cite:cb24-lewis-llandysilio]] If so, the mound fell to a Welsh prince not once but twice.[[cite:cb24-brut-1136,cb24-lewis-llandysilio]]",
        "## Llwyn Dafydd and Henry Tudor",
        "The name of Llwyn Dafydd, where the castle stood, came back into history three and a half centuries later. In 1485 Henry Tudor, Earl of Richmond, marched through Wales on his way to Bosworth Field.[[cite:cb24-lewis-llandysilio]] Lewis records that on the first night after he reached Cardiganshire he was the guest of Dafydd ab Ieuan at his house of Llwyn Dafydd, in this parish.[[cite:cb24-lewis-llandysilio]]",
        "So the commote that had seen Owain Gwynedd burn a Norman castle saw, in its turn, the welcome given to the young Welshman who would win the crown of England at Bosworth.[[cite:cb24-brut-1136,cb24-lewis-llandysilio]]",
        "-> person-harri-tudur.html | Henry Tudor",
        "## Castell Caer Wedros Today",
        "The mound stands among fields and gardens a short way from the sea. It is small beside the stone castles of Cardigan and Aberystwyth, but it is a true survivor of the first Norman years in Ceredigion, and of the year when the princes of Gwynedd swept them away.[[cite:cb24-cadw-wedros,cb24-lloyd-caerwedros]]",
        "## More to Read",
        "-> place-aberystwyth-castle.html | Aberystwyth Castle, burned the same year",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
    ],
    cy=[
        "Twmpath castell ger Llwyndafydd, ychydig i mewn i’r tir o glogwyni Bae Ceredigion rhwng Ceinewydd a Llangrannog, yw Castell Caer Wedros. Hwn oedd castell cwmwd Caerwedros, ac yn 1136 llosgodd Owain Gwynedd a’i frawd Cadwaladr ef ar eu hymdaith fawr drwy Geredigion.[[cite:cb24-lloyd-caerwedros,cb24-brut-1136]]",
        "|| Lleoliad | Yng nghymuned Llandysiliogogo, Ceredigion[[cite:cb24-cadw-wedros]]",
        "|| Cwmwd | Caerwedros, yn Is Aeron[[cite:cb24-lloyd-caerwedros]]",
        "|| Dinistriwyd | 1136, gan Owain a Chadwaladr, meibion Gruffudd ap Cynan[[cite:cb24-brut-1136,cb24-lloyd-caerwedros]]",
        "|| Maint | Twmpath tua 5 metr o uchder a 12 metr ar draws ei gopa[[cite:cb24-cadw-wedros]]",
        "|| Gwarchodaeth | Heneb gofrestredig ers 15 Medi 1949[[cite:cb24-cadw-wedros]]",
        "## Cwmwd Caerwedros",
        "Rhennid hen wlad Ceredigion gan afon Aeron. Islaw Aeron, yn Is Aeron, roedd pedwar cwmwd, ac o’r rhain Caerwedros oedd ardal yr arfordir, yn cyrraedd hyd Langrannog.[[cite:cb24-lloyd-caerwedros]] Ysgrifennodd J. E. Lloyd fod ei gastell, o leiaf wedi’r Goncwest Normanaidd, yn sefyll ychydig bellter o Lwyndafydd.[[cite:cb24-lloyd-caerwedros]]",
        "Cafodd y castell ei enw oddi wrth y cwmwd, a’r cwmwd oddi wrth y gaer. Saif y twmpath ym mhlwyf Llandysiliogogo. Esboniodd Samuel Lewis i’r plwyf gael ei enw oddi wrth ei eglwys i Sant Tysilio, ac mai o’r ogofâu niferus a dreuliodd y môr yn y creigiau ar hyd ei lan y daeth ‘Gogo’, neu’n fwy cywir ‘Gogofau’.[[cite:cb24-lewis-llandysilio]] Yn ei ddydd gweithiai llongau bach o hafan fechan Cwm Tudu, yn cario calchfaen a glo mân.[[cite:cb24-lewis-llandysilio]]",
        "-> person-tysilio.html | Tysilio",
        "## Cynog a Chawr Caer Wedros",
        "Roedd gan Gaer Wedros enw ym marddoniaeth Cymru ymhell cyn i’r un castell sefyll yno. Mae cywydd i Sant Cynog, mab Brychan, gan Hywel ab Dafydd ab Ieuan ab Rhys, yn adrodd sut y daeth Cynog i Gaer Wedros yng Ngheredigion a chyfarfod yno â chawr a fwytâi ddynion.[[cite:sp-cynog-lbs]]",
        "Er mwyn arbed ysglyfaeth y cawr, gadawodd Cynog i’r cawr dorri sleisen o’i forddwyd ei hun, a thros y clwyf tyfodd ‘gwlân gwyn dafad’. Pan ddaeth y cawr yn ei ôl am ragor, lladdodd Cynog ef â’i ‘dorch o’r nef’, a wnaed o fetel coch-felyn heb law yr un gof.[[cite:sp-cynog-lbs]] Mae’r bardd yn diweddu drwy ofyn i Gynog warchod Brycheiniog, fel ei ‘phen a’i hamddiffynnydd’.[[cite:sp-cynog-lbs]]",
        "-> person-cynog.html | Cynog",
        "-> person-brychan.html | Brychan",
        "## Gwlad y Cestyll",
        "Daeth y Normaniaid i Geredigion dan Gilbert fitz Richard o deulu Clare, a rhoesant gylch o gestyll am y wlad. Ysgrifennodd Lloyd nad oedd rhan o Gymru a haeddai’r enw ‘gwlad y cestyll’ yn fwy na Cheredigion yn y chwarter canrif wedi’r goncwest honno.[[cite:cb24-lloyd-caerwedros]] Roedd cestyll yn Llanfihangel Genau’r Glyn, yng nghanol y sir, yn nyffryn Cletwr, yn Ystrad Meurig, Peithyll a Blaen-porth, ac, ar arfordir Is Aeron, yng Nghaerwedros.[[cite:cb24-lloyd-caerwedros]]",
        "Mae Cadw yn cofnodi Castell Caer Wedros fel sylfaen Seisnig.[[cite:cb24-cadw-wedros]] Mwnt ydoedd: twmpath uchel o bridd a godwyd o ffos ddofn, a thŵr ar ei ben. Oddi yma gallai arglwydd Normanaidd ddal cwmwd yr arfordir a’i bobl. Ni fyddai hynny’n para’n hir.",
        "## Gwrthryfel 1136",
        "Bu farw Harri I ddiwedd 1135, a chododd y Cymry ar draws Deheubarth. Ar 1 Ionawr 1136 enillasant fuddugoliaeth yng Ngŵyr, ac ym mis Ebrill lladdwyd arglwydd Ceredigion, Richard fitz Gilbert, yng nghoedydd Coed Grwyne yng Ngwent.[[cite:g3a-lloyd-1136,w3a-lloyd-1136]] Roedd y ffordd i Geredigion ar agor, a chymerodd tywysogion Gwynedd hi.",
        "Arweiniodd Owain a Chadwaladr, meibion Gruffudd ap Cynan, lu mawr i Geredigion. Cyfarchodd croniclydd Llanbadarn hwy’n llawen. Galwodd hwy’n ‘degwch yr holl Frytaniaid, eu diogelwch, eu rhyddid a’u cadernid’, ‘dau lew dewr’, ‘diogelwyr yr eglwysi’ ac ‘amddiffynwyr y tlodion’.[[cite:cb24-brut-1136]]",
        "Llosgasant gastell Walter de Bec yn Llanfihangel ac yna ymladd â chastell Aberystwyth a’i losgi yntau.[[cite:cb24-brut-1136]] Wrth ymdeithio tua’r de, ymunodd Hywel ap Maredudd o’r Cantref Bychan a Madog ab Idnerth o Rwng Gwy a Hafren â hwy, gyda dau fab Hywel, Maredudd a Rhys.[[cite:cb24-brut-1136,cb24-lloyd-caerwedros]]",
        "Gyda’i gilydd llosgasant dri chastell arall: castell Richard de la Mare, castell Dinerth, a chastell Caerwedros, y mae Lloyd yn ei osod yn Llwyndafydd.[[cite:cb24-brut-1136,cb24-lloyd-caerwedros]] Mae testun Cymraeg Brut y Tywysogion yn ei enwi’n ‘chastell Kaer Wedros’.[[cite:cb24-brut-1136]] Rhydd Cadw 1137 yn flwyddyn ei ddinistrio; mae’r croniclau a Lloyd yn ei osod yn ymgyrch 1136.[[cite:cb24-cadw-wedros,cb24-lloyd-caerwedros]]",
        "Yna, medd Lloyd, roedd y tywysogion wedi casglu cymaint o ysbail nes iddynt fynd adref i’w drin cyn gwneud dim rhagor.[[cite:cb24-lloyd-caerwedros]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> person-cadwaladr.html | Cadwaladr ap Gruffudd",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, eu tad",
        "## Crug Mawr",
        "Nid arhosasant i ffwrdd yn hir. Tua Gŵyl Fihangel daethant yn ôl i Geredigion gyda Gruffudd ap Rhys a channoedd lawer o farchogion arfog.[[cite:w3a-lloyd-1136]] Mae Brut y Tywysogion yn sôn am ryw chwe mil o wŷr traed gwych a dwy fil o farchogion mewn llurigau.[[cite:cb24-brut-1136]]",
        "Yng Nghrug Mawr, ddwy filltir o Aberteifi, cyfarfuant ag arglwyddi Normanaidd y De: Stephen y cwnstabl, Robert fitz Martin, a William a Maurice, meibion Gerallt o Windsor. Gyrrwyd y Normaniaid yn ôl i Deifi, torrodd y bont dan eu pwysau a thagwyd yr afon gan wŷr a meirch. Dim ond castell Aberteifi a ddaliodd.[[cite:w3a-lloyd-1136]] Wedi’r dydd mawr hwnnw torrwyd gafael y Normaniaid ar Geredigion, ac nid wyf wedi canfod cofnod o gastell Caerwedros wedi’r flwyddyn honno.[[cite:w3a-lloyd-1136]]",
        "-> battle-crug-mawr.html | Brwydr Crug Mawr, 1136",
        "-> place-cardigan.html | Castell Aberteifi",
        "## Y Twmpath",
        "Yr hyn sy’n aros yw mwnt da, clir. Disgrifia Cadw dwmpath tua 5 metr o uchder a thua 12 metr ar draws ei gopa, â ffos wedi’i thorri i lawr i’r graig o’i amgylch. Y tu hwnt i’r ffos mae clawdd allanol tua 10 metr o led, yn codi rhwng 2.6 a 3.3 metr uwchlaw gwaelod y ffos.[[cite:cb24-cadw-wedros]]",
        "Mae’r clawdd allanol wedi goroesi’n dda ar y gorllewin, y de a’r dwyrain, ond ar y gogledd fe’i collwyd gan mwyaf mewn gerddi. Mae’r tir yn disgyn i’r gorllewin a’r de, ac ar y de-ddwyrain mae olion gwan ffos arall ymhellach allan.[[cite:cb24-cadw-wedros]] Cofrestrodd Cadw ef ar 15 Medi 1949, a’i farn yw ei fod mewn cyflwr da ac o bwys cenedlaethol, gyda phob tebygolrwydd fod olion ei adeiladau a’r haenau a adawodd ei bobl yn y ddaear o hyd.[[cite:cb24-cadw-wedros]]",
        "Roedd Samuel Lewis yn adnabod y lle yn 1849 fel Castell Llwyn Dafydd. Disgrifiodd fan crwn bron 200 troedfedd ar draws, wedi’i warchod yn gryf gan ffosydd a rhagfuriau, â’r hyn a edrychai fel tomen gladdu fawr y tu mewn. Ni wyddys i sicrwydd, ysgrifennodd, ddim am ei darddiad na’i hanes, ond tybiai rhai mai castell Mab Wynion ydoedd, a gipiodd yr Arglwydd Rhys yn 1164.[[cite:cb24-lewis-llandysilio]] Os felly, syrthiodd y twmpath i dywysog Cymreig nid unwaith ond dwywaith.[[cite:cb24-brut-1136,cb24-lewis-llandysilio]]",
        "## Llwyndafydd a Harri Tudur",
        "Daeth enw Llwyndafydd, lle safai’r castell, yn ôl i’r hanes dair canrif a hanner yn ddiweddarach. Yn 1485 ymdeithiodd Harri Tudur, Iarll Richmond, drwy Gymru ar ei ffordd i Faes Bosworth.[[cite:cb24-lewis-llandysilio]] Cofnoda Lewis iddo, ar y noson gyntaf wedi iddo gyrraedd Ceredigion, fod yn westai i Ddafydd ab Ieuan yn ei dŷ yn Llwyndafydd, yn y plwyf hwn.[[cite:cb24-lewis-llandysilio]]",
        "Felly gwelodd y cwmwd a welsai Owain Gwynedd yn llosgi castell Normanaidd, yn ei dro, y croeso a roddwyd i’r Cymro ifanc a fyddai’n ennill coron Lloegr yn Bosworth.[[cite:cb24-brut-1136,cb24-lewis-llandysilio]]",
        "-> person-harri-tudur.html | Harri Tudur",
        "## Castell Caer Wedros Heddiw",
        "Saif y twmpath ymhlith caeau a gerddi ychydig o’r môr. Mae’n fychan wrth ochr cestyll carreg Aberteifi ac Aberystwyth, ond mae’n oroeswr go iawn o flynyddoedd cyntaf y Normaniaid yng Ngheredigion, ac o’r flwyddyn pan ysgubodd tywysogion Gwynedd hwy ymaith.[[cite:cb24-cadw-wedros,cb24-lloyd-caerwedros]]",
        "## Rhagor i’w Ddarllen",
        "-> place-aberystwyth-castle.html | Castell Aberystwyth, a losgwyd yr un flwyddyn",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
    ])


LONG["caer-licyn"] = dict(
    en=[
        "Caer Licyn is a small castle mound with a wide round bailey on the top of the Wentwood ridge, east of Newport. From here a watcher could see the coastal plain and the Severn Sea to the south-east and the valley of the Usk to the north-west, and it stands in a chain of old camps that runs along the crest of the ridge above Caerleon.[[cite:cb24-cadw-licyn,cb24-coxe-caerlicyn]]",
        "|| Stands | On the Wentwood ridge, in the community of Langstone, Newport[[cite:cb24-cadw-licyn]]",
        "|| Kind | A motte and bailey, the bailey about 2 acres[[cite:cb24-cadw-licyn]]",
        "|| Named | By tradition after Licyn, a chieftain of the Britons[[cite:cb24-coxe-caerlicyn]]",
        "|| Protected | A scheduled monument[[cite:cb24-cadw-licyn]]",
        "## The Ridge Above the Usk",
        "The old kingdom of Gwent lay between the Usk, the Wye, the Monnow and the sea. Across the middle of it ran a great forest, of which a large part still remains under the name of Wentwood. J. E. Lloyd wrote that the forest parted the realm into two: Gwent Is Coed, the land below the wood along the Bristol Channel, and Gwent Uwch Coed, the uplands above it.[[cite:cb24-lloyd-gwent]]",
        "Of the two, the seaboard part, though much the smaller, was the more important, and it was famed for its fertility.[[cite:cb24-lloyd-gwent]] Caer Licyn stands on the edge of that divide. To the south-east it looks down on the rich land of Gwent Is Coed and the sea; to the north-west it looks over the Usk towards Caerleon.[[cite:cb24-cadw-licyn,cb24-lloyd-gwent]]",
        "-> place-caerleon.html | Caerleon",
        "## A Chain of Camps",
        "William Coxe toured Monmouthshire in the 1790s. After he had gone home, his friend Mr Evans walked the crest of this ridge for him, from near Cat’s Ash towards the Pencamawr, and sent him an account of the camps he found along it.[[cite:cb24-coxe-caerlicyn]] Mr Evans thought they marked the line of an old road, British or perhaps Roman, running from the Julia Strata, the Roman road, north towards Monmouth.[[cite:cb24-coxe-caerlicyn]]",
        "The first camp was Coed y Caerau, about two miles and a half from Caerleon, made of three round camps joined together, two of them with double ramparts. Half a mile further on, at Kemeys Folly, was an oblong camp which Mr Evans thought looked Roman, three miles from Caerleon.[[cite:cb24-coxe-caerlicyn]]",
        "A quarter of a mile from Kemeys Folly was Caerlicyn: ‘a circular encampment, with a tumulus on its northern side’. Mr Evans thought it might have been a look-out post or a place for guarding cattle. He noted how strong all these camps were, and that high as they stood, they had springs of water close by.[[cite:cb24-coxe-caerlicyn]]",
        "## The Name of Licyn",
        "Coxe also set down the story of the name. Caer Licyn, it was said, took its name from Licyn, a chieftain of the Britons who made his stand on this spot after the Romans had gone.[[cite:cb24-coxe-caerlicyn]] Caer means a fort, so Caer Licyn is Licyn’s fort.[[cite:cb24-coxe-caerlicyn]]",
        "No older record of Licyn is known to me, and I give the story as Coxe heard it. It was still told in Gwent in Coxe’s day, more than a thousand years after the Romans left.[[cite:cb24-coxe-caerlicyn]]",
        "## What Cadw Sees",
        "Cadw describes Caer Licyn as a medieval motte and bailey. The motte is a small stony mound, 7 metres across and up to 2.5 metres high, on the north-west side of the site beside the modern lane. That is the ‘tumulus on its northern side’ that Mr Evans saw.[[cite:cb24-cadw-licyn,cb24-coxe-caerlicyn]]",
        "The bailey is roughly round and covers about 2 acres. It is a flat space inside a low bank, which is highest on the north-east side, up to 2.5 metres, and up to 2 metres round the rest of the circuit. On the north-east there is a stretch of ditch about 4 metres wide and a metre deep, and on the east an outer bank up to 1.5 metres high.[[cite:cb24-cadw-licyn]]",
        "## Castle or Camp?",
        "Not everyone agrees on what Caer Licyn is. Cadw notes that recent surveys have questioned the reading of it as a castle, and suggested instead that the mound is a Bronze Age cairn, standing inside the ramparts of an Iron Age camp. No digging has yet been done to settle the question.[[cite:cb24-cadw-licyn]]",
        "That would fit Coxe’s account, which counts Caer Licyn among the old camps of the ridge.[[cite:cb24-coxe-caerlicyn]] Yet Cadw still lists it as a motte and bailey, and holds that the site may keep evidence of its date, the way it was built and what it was used for.[[cite:cb24-cadw-licyn]] Perhaps both are true: an old hilltop camp, taken over and refortified in the Middle Ages, as happened elsewhere in Wales. Only the spade will tell.",
        "## The View from the Pencamawr",
        "Coxe himself crossed Wentwood on his tour. He called it a large forest, remarkable in the history of Monmouthshire, once of very great extent but by his day shrunk to 2,170 acres, a dark tract of trees with only a few cottages and the keeper’s lodge.[[cite:cb24-coxe-pencamawr]]",
        "Coming out of the gloom of the wood, he climbed the Pencamawr, Pen y cae mawr, the height of the great enclosure, at the end of the same ridge that runs from the hills of Trelleck through the middle of the county to end near Caerleon. There, he wrote, ‘a glorious prospect suddenly burst upon my view’: the rich vales below, watered by the winding Usk and dotted with towns and villages, and far off to the west the hills above Pontypool and the mountains above Abergavenny, the Sugar Loaf and the Skirrid among them.[[cite:cb24-coxe-pencamawr]] Caer Licyn, further along that ridge, shares the same wide view.[[cite:cb24-cadw-licyn,cb24-coxe-caerlicyn]]",
        "## The Castles of Wentwood",
        "If Caer Licyn was a castle, it had neighbours. An old writer quoted by Coxe counted six castles round the forest or chase of Wentwood: Dinham, Penhow, Pencoed, Llanfaches, Llanfair and Castroggy, the homes of the chief tenants of the forest.[[cite:cb24-coxe-wentwood]]",
        "Coxe believed most of them were built by the family of Clare, who had conquered this part of Gwent, to hold down the native people, whom he called ‘a bold and spirited race’, and to guard their gains with a chain of small strongholds.[[cite:cb24-coxe-wentwood]]",
        "-> place-penhow-castle.html | Penhow Castle",
        "-> place-llanmelin.html | Llanmelin hillfort",
        "## The Welsh Lords Below the Wood",
        "The Welsh of Gwent Is Coed did not forget whose land it had been. In 1173 Hywel ab Iorwerth, son of the Welsh lord of Caerleon, rode out against Gwent Is Coed. In a single day, Brut y Tywysogion says, he subdued the whole country except the castles, and took hostages from its chief men.[[cite:cb18-brut-caerleon]] Lloyd adds that his raid carried him to the very walls of Chepstow.[[cite:cb18-lloyd-caerleon]]",
        "Hywel’s house held on to its lands below the wood for long after. When the Marshals took Caerleon itself in 1217, Hywel’s son Morgan kept the commotes of Edlygion in Gwynllŵg and Llebenydd in Gwent. He was still holding them when he died, shortly before 15 March 1248.[[cite:cb24-lloyd-morgan]] Whoever held the ridge at Caer Licyn looked down on lands that Welsh lords ruled for most of the twelfth and thirteenth centuries.[[cite:cb24-lloyd-morgan,cb24-cadw-licyn]]",
        "-> place-caerleon-castle.html | Caerleon Castle and its Welsh lords",
        "## Caer Licyn Today",
        "The mound sits beside a lane along the top of the ridge.[[cite:cb24-cadw-licyn]] Cadw protects the site as a scheduled monument, of national importance for what it may yet tell about defence in medieval Gwent.[[cite:cb24-cadw-licyn]]",
        "The view is still the reason to come. To one side lies the low, fertile land of Gwent Is Coed running down to the Severn; to the other the Usk winds past Caerleon, the city of the legions.[[cite:cb24-cadw-licyn,cb24-lloyd-gwent]] Whether Licyn of the Britons, an Iron Age people or a medieval lord first fortified this hilltop, they all chose it for the same reason.",
        "## More to Read",
        "-> place-caerwent.html | Caerwent, the Roman town of Gwent",
        "-> place-caerleon.html | The Roman fortress of Caerleon",
    ],
    cy=[
        "Twmpath castell bach â beili crwn llydan ar ben crib Coed Gwent, i’r dwyrain o Gasnewydd, yw Caer Licyn. Oddi yma gallai gwyliwr weld gwastatir yr arfordir a Môr Hafren i’r de-ddwyrain a dyffryn Wysg i’r gogledd-orllewin, ac mae’n sefyll mewn cadwyn o hen wersylloedd sy’n rhedeg ar hyd copa’r grib uwchben Caerllion.[[cite:cb24-cadw-licyn,cb24-coxe-caerlicyn]]",
        "|| Lleoliad | Ar grib Coed Gwent, yng nghymuned Langstone, Casnewydd[[cite:cb24-cadw-licyn]]",
        "|| Math | Mwnt a beili, y beili tua 2 erw[[cite:cb24-cadw-licyn]]",
        "|| Enw | Yn ôl traddodiad, ar ôl Licyn, pennaeth o blith y Brythoniaid[[cite:cb24-coxe-caerlicyn]]",
        "|| Gwarchodaeth | Heneb gofrestredig[[cite:cb24-cadw-licyn]]",
        "## Y Grib Uwchben Wysg",
        "Gorweddai hen deyrnas Gwent rhwng Wysg, Gwy, Mynwy a’r môr. Ar draws ei chanol rhedai fforest fawr, y mae rhan helaeth ohoni’n aros dan yr enw Coed Gwent. Ysgrifennodd J. E. Lloyd i’r fforest rannu’r deyrnas yn ddwy: Gwent Is Coed, y tir islaw’r coed ar hyd Môr Hafren, a Gwent Uwch Coed, yr ucheldir uwch ei ben.[[cite:cb24-lloyd-gwent]]",
        "O’r ddwy, y rhan ar lan y môr, er ei bod yn llawer llai, oedd y bwysicaf, ac roedd yn enwog am ei ffrwythlondeb.[[cite:cb24-lloyd-gwent]] Saif Caer Licyn ar ymyl y ffin honno. I’r de-ddwyrain mae’n edrych i lawr ar dir bras Gwent Is Coed a’r môr; i’r gogledd-orllewin mae’n edrych dros Wysg tua Chaerllion.[[cite:cb24-cadw-licyn,cb24-lloyd-gwent]]",
        "-> place-caerleon.html | Caerllion",
        "## Cadwyn o Wersylloedd",
        "Teithiodd William Coxe drwy sir Fynwy yn y 1790au. Wedi iddo fynd adref, cerddodd ei gyfaill Mr Evans gopa’r grib hon drosto, o ymyl Cat’s Ash tua’r Pencamawr, ac anfon hanes y gwersylloedd a gafodd ar ei hyd.[[cite:cb24-coxe-caerlicyn]] Tybiai Mr Evans eu bod yn nodi llinell hen ffordd, Frythonig neu Rufeinig efallai, yn rhedeg o’r Julia Strata, y ffordd Rufeinig, tua’r gogledd i gyfeiriad Trefynwy.[[cite:cb24-coxe-caerlicyn]]",
        "Y gwersyll cyntaf oedd Coed y Caerau, tua dwy filltir a hanner o Gaerllion, wedi’i wneud o dri gwersyll crwn ynghyd, dau ohonynt â rhagfuriau dwbl. Hanner milltir ymhellach, yn Kemeys Folly, roedd gwersyll hirsgwar a edrychai’n Rhufeinig i Mr Evans, dair milltir o Gaerllion.[[cite:cb24-coxe-caerlicyn]]",
        "Chwarter milltir o Kemeys Folly roedd Caerlicyn: ‘gwersyll crwn, â thwmpath ar ei ochr ogleddol’. Tybiai Mr Evans y gallai fod yn wylfa neu’n lle i warchod gwartheg. Nododd mor gryf oedd y gwersylloedd hyn i gyd, a bod ganddynt, er uched y safent, ffynhonnau dŵr gerllaw.[[cite:cb24-coxe-caerlicyn]]",
        "## Enw Licyn",
        "Cofnododd Coxe hefyd stori’r enw. Dywedid i Gaer Licyn gael ei henw oddi wrth Licyn, pennaeth o blith y Brythoniaid a safodd yn y fan hon wedi i’r Rhufeiniaid fynd.[[cite:cb24-coxe-caerlicyn]] Ystyr caer yw amddiffynfa, felly Caer Licyn yw amddiffynfa Licyn.[[cite:cb24-coxe-caerlicyn]]",
        "Ni wn i am gofnod hŷn o Licyn, ac rwy’n rhoi’r stori fel y’i clywodd Coxe. Roedd yn cael ei hadrodd yng Ngwent o hyd yn nydd Coxe, fwy na mil o flynyddoedd wedi i’r Rhufeiniaid fynd.[[cite:cb24-coxe-caerlicyn]]",
        "## Yr Hyn a Wêl Cadw",
        "Disgrifia Cadw Gaer Licyn fel mwnt a beili canoloesol. Twmpath bach caregog yw’r mwnt, 7 metr ar draws a hyd at 2.5 metr o uchder, ar ochr ogledd-orllewinol y safle wrth ymyl y lôn fodern. Dyna’r ‘twmpath ar ei ochr ogleddol’ a welodd Mr Evans.[[cite:cb24-cadw-licyn,cb24-coxe-caerlicyn]]",
        "Mae’r beili tua chrwn ac yn cwmpasu tua 2 erw. Llecyn gwastad ydyw y tu mewn i glawdd isel, sydd ar ei uchaf ar yr ochr ogledd-ddwyreiniol, hyd at 2.5 metr, a hyd at 2 fetr o amgylch gweddill y cylch. Ar y gogledd-ddwyrain mae darn o ffos tua 4 metr o led a metr o ddyfnder, ac ar y dwyrain glawdd allanol hyd at 1.5 metr o uchder.[[cite:cb24-cadw-licyn]]",
        "## Castell neu Wersyll?",
        "Nid yw pawb yn cytuno beth yw Caer Licyn. Noda Cadw fod arolygon diweddar wedi amau’r dehongliad ohono fel castell, gan awgrymu yn hytrach mai carnedd o’r Oes Efydd yw’r twmpath, yn sefyll o fewn rhagfuriau gwersyll o Oes yr Haearn. Ni chloddiwyd yno eto i setlo’r cwestiwn.[[cite:cb24-cadw-licyn]]",
        "Byddai hynny’n gweddu i hanes Coxe, sy’n cyfrif Caer Licyn ymhlith hen wersylloedd y grib.[[cite:cb24-coxe-caerlicyn]] Eto mae Cadw yn ei restru o hyd fel mwnt a beili, a’i farn yw y gall y safle gadw tystiolaeth am ei oed, y modd y’i codwyd a’r hyn y’i defnyddiwyd ar ei gyfer.[[cite:cb24-cadw-licyn]] Efallai fod y ddau’n wir: hen wersyll ar ben bryn, a gymerwyd drosodd a’i gaeru eto yn yr Oesoedd Canol, fel y digwyddodd mewn mannau eraill yng Nghymru. Dim ond y rhaw a ddengys.",
        "## Yr Olygfa o’r Pencamawr",
        "Croesodd Coxe ei hun Goed Gwent ar ei daith. Galwodd ef yn fforest fawr, nodedig yn hanes sir Fynwy, a fu unwaith yn eang iawn ond a grebachodd erbyn ei ddydd ef i 2,170 erw, llain dywyll o goed heb ond ychydig fythynnod a phorthordy’r ceidwad.[[cite:cb24-coxe-pencamawr]]",
        "Wedi dod allan o dywyllwch y coed, dringodd y Pencamawr, Pen y cae mawr, ar ben yr un grib sy’n rhedeg o fryniau Tryleg drwy ganol y sir i orffen ger Caerllion. Yno, ysgrifennodd, ‘a glorious prospect suddenly burst upon my view’: y dyffrynnoedd cyfoethog islaw, a ddyfrheir gan yr Wysg droellog ac a fritheir gan drefi a phentrefi, ac ymhell i’r gorllewin y bryniau uwchben Pont-y-pŵl a’r mynyddoedd uwchben y Fenni, y Pen-y-fâl a’r Ysgyryd yn eu plith.[[cite:cb24-coxe-pencamawr]] Mae Caer Licyn, ymhellach ar hyd y grib honno, yn rhannu’r un olygfa eang.[[cite:cb24-cadw-licyn,cb24-coxe-caerlicyn]]",
        "## Cestyll Coed Gwent",
        "Os castell oedd Caer Licyn, roedd ganddo gymdogion. Cyfrifai hen awdur a ddyfynnir gan Coxe chwe chastell o amgylch fforest neu helfa Coed Gwent: Dinham, Pen-hw, Pencoed, Llanfaches, Llanfair a Chas-troggy, cartrefi prif denantiaid y fforest.[[cite:cb24-coxe-wentwood]]",
        "Credai Coxe i’r rhan fwyaf ohonynt gael eu codi gan deulu Clare, a oresgynnodd y rhan hon o Went, i ddal y brodorion i lawr, a alwai ef yn ‘a bold and spirited race’, ac i warchod eu henillion â chadwyn o gaerau bychain.[[cite:cb24-coxe-wentwood]]",
        "-> place-penhow-castle.html | Castell Pen-hw",
        "-> place-llanmelin.html | Bryngaer Llanmelin",
        "## Yr Arglwyddi Cymreig Islaw’r Coed",
        "Nid anghofiodd Cymry Gwent Is Coed eiddo pwy fu’r tir. Yn 1173 marchogodd Hywel ab Iorwerth, mab arglwydd Cymreig Caerllion, yn erbyn Gwent Is Coed. Mewn un dydd, medd Brut y Tywysogion, darostyngodd y wlad gyfan ac eithrio’r cestyll, a chymryd gwystlon gan ei phrif wŷr.[[cite:cb18-brut-caerleon]] Ychwanega Lloyd i’w gyrch ei ddwyn hyd at furiau Cas-gwent.[[cite:cb18-lloyd-caerleon]]",
        "Daliodd tylwyth Hywel ei afael ar ei diroedd islaw’r coed am amser maith wedyn. Pan gipiodd y Marshaliaid Gaerllion ei hun yn 1217, cadwodd Morgan, mab Hywel, gymydau Edlygion yng Ngwynllŵg a Llebenydd yng Ngwent. Roedd yn eu dal o hyd pan fu farw, ychydig cyn 15 Mawrth 1248.[[cite:cb24-lloyd-morgan]] Edrychai pwy bynnag a ddaliai’r grib yng Nghaer Licyn i lawr ar diroedd a reolid gan arglwyddi Cymreig am y rhan fwyaf o’r ddeuddegfed a’r drydedd ganrif ar ddeg.[[cite:cb24-lloyd-morgan,cb24-cadw-licyn]]",
        "-> place-caerleon-castle.html | Castell Caerllion a’i arglwyddi Cymreig",
        "## Caer Licyn Heddiw",
        "Mae’r twmpath wrth ymyl lôn ar hyd pen y grib.[[cite:cb24-cadw-licyn]] Mae Cadw yn gwarchod y safle fel heneb gofrestredig, o bwys cenedlaethol am yr hyn y gall ei ddweud eto am amddiffyn yng Ngwent yr Oesoedd Canol.[[cite:cb24-cadw-licyn]]",
        "Yr olygfa yw’r rheswm dros ddod o hyd. Ar un ochr gorwedd tir isel, ffrwythlon Gwent Is Coed yn rhedeg i lawr i Hafren; ar y llall mae Wysg yn troelli heibio Caerllion, dinas y llengoedd.[[cite:cb24-cadw-licyn,cb24-lloyd-gwent]] Pwy bynnag a gaerodd y pen bryn hwn gyntaf, ai Licyn o’r Brythoniaid, pobl Oes yr Haearn neu arglwydd canoloesol, dewisasant ef i gyd am yr un rheswm.",
        "## Rhagor i’w Ddarllen",
        "-> place-caerwent.html | Caerwent, tref Rufeinig Gwent",
        "-> place-caerleon.html | Y gaer Rufeinig yng Nghaerllion",
        ])


LONG["caer-castell"] = dict(
    en=[
        "Caer Castell is a round castle mound on the edge of a steep slope above Rumney, on the eastern side of Cardiff. It looks south-east over the flat Levels of Wentloog to the Bristol Channel, and it is one of the castles that once watched over the cantref of Gwynllŵg, the land of St Gwynllyw between the Rhymni and the Usk.[[cite:cb24-cadw-caercastell,cb24-lloyd-gwent]]",
        "|| Stands | In the community of Rumney, Cardiff[[cite:cb24-cadw-caercastell]]",
        "|| Kind | A motte and ditch[[cite:cb24-cadw-caercastell]]",
        "|| Size | About 3 metres high, the top about 30 metres across[[cite:cb24-cadw-caercastell]]",
        "|| Cantref | Gwynllŵg, between the Rhymni and the Usk[[cite:cb24-lloyd-gwent]]",
        "|| Protected | A scheduled monument[[cite:cb24-cadw-caercastell]]",
        "## The Land of Gwynllyw",
        "Long before any castle, this was the land of a king and a saint. J. E. Lloyd wrote that the cantref between the Rhymni and the Usk took its name, Gwynllŵg, from Gwynllyw, son of King Glywys, and that the name still lives on in the English form Wentloog.[[cite:cb24-lloyd-gwent]]",
        "On a height near the mouth of the Usk, looking out over the marshy flats of the Severn, stood the church of Gwynllyw, now St Woolos in Newport. It was served by a clas of clergy, and the people of the cantref honoured it with many stories of the help the saint had given the men of Gwynllŵg in their days of need.[[cite:cb24-lloyd-gwent]] Another old church, Bassaleg, was the mother church of most of the land between the Rhymni and the Ebbw.[[cite:cb24-lloyd-gwent]]",
        "-> person-gwynllyw.html | Gwynllyw, king and saint",
        "## The Swan River",
        "Caer Castell stands near the western edge of that land, close to the river Rhymni. William Coxe, who toured these parts in the 1790s, noted that the Rhymni was the boundary between the counties of Monmouth and Glamorgan, and that in Welsh the river was anciently called the Elarch, the Swan river.[[cite:cb24-coxe-rumney]]",
        "He found the church of Rumney, dedicated to St Augustine, a very large building, 180 feet long, a quarter of a mile from the bridge over the river. It had been given by William, Earl of Gloucester, to the abbey of Bristol.[[cite:cb24-coxe-rumney]] Below the hills lay the level of Wentloog, the wide flat land that Coxe said had been rescued from the sea by human labour.[[cite:cb24-coxe-rumney]]",
        "## The Mound on the Scarp",
        "Caer Castell is a motte, a castle mound with a ditch. Cadw describes it standing on the edge of a scarp that faces south-east over the Levels and the Bristol Channel.[[cite:cb24-cadw-caercastell]] It is a large round mound about 3 metres high, but its top is unusually wide, about 30 metres across and slightly hollowed like a dish.[[cite:cb24-cadw-caercastell]]",
        "A bank runs along the north-east edge of the top, 2 metres high on the inside; at its north end a footpath has worn it down a little. On the south-west side of the top there is only a very low bank.[[cite:cb24-cadw-caercastell]]",
        "The builders made good use of the ground. To the west the mound stands on the very edge of a small ravine, with a very steep drop into it. On the south the ground is level and there is no sign of a ditch.[[cite:cb24-cadw-caercastell]] On the south-east an outer ditch begins, 3.5 metres wide and 3 metres deep, with a small outer bank at its southern end. It runs on round the north side, where the ground falls 4 metres below the top of the mound, and ends at the ravine on the west.[[cite:cb24-cadw-caercastell]]",
        "## What Coxe Was Told",
        "Coxe did not visit Caer Castell himself. After his tour he learned of two small camps near Rumney, and his friend Mr Evans described them for him while Mr Morris drew their plans.[[cite:cb24-coxe-rumney]]",
        "One stood near Pen y Pil: a small camp of irregular shape, somewhere between an oval and a many-sided figure, on a steep rise near a small stream that rose under its north-west side. It was scarcely 50 yards long and 40 broad, with deep ditches, and it was thrown up on the edge of a deep dingle. Its entrance was on the south-east, facing the lower road from St Melons to Rumney.[[cite:cb24-coxe-rumney]]",
        "Coxe gives this camp no name, and I cannot be certain it is Caer Castell. But a small, steep earthwork on the edge of a deep dingle near Rumney, with deep ditches and a steep fall on the south and west, is very like the mound that Cadw describes on the edge of its ravine.[[cite:cb24-coxe-rumney,cb24-cadw-caercastell]] The other camp Coxe heard of stood on the steep banks of the Rhymni a quarter of a mile above the bridge, shaped almost like a D, and meant to guard the crossing.[[cite:cb24-coxe-rumney]]",
        "## Norman Gwynllŵg",
        "After the Normans came, Gwynllŵg became a member of the lordship of Glamorgan. Lloyd wrote that it was held under Robert fitz Hamon by Robert of Hay, and afterwards kept by the chief lord himself. Its main castle was built below St Woolos, and the Welsh called it ‘Y Castell Newydd ar Wysg’, the new castle on the Usk.[[cite:cb18-lloyd-gwynllwg]]",
        "Smaller castles held the rest of the land. Coxe saw the remains of one at Castleton, on the road from Newport to Cardiff, which he believed the Normans had built or used to hold their conquest of Wentloog.[[cite:cb24-coxe-rumney]] Caer Castell, on its scarp above the Levels, is another such mound. Who raised it, and when, no record says.[[cite:cb24-cadw-caercastell]]",
        "-> place-newport-castle-gwent.html | Newport Castle",
        "## The Welsh Lords of Gwynllŵg",
        "The Welsh of Gwynllŵg did not accept the new lords for long. When Henry I died at the end of 1135 they rose. In April 1136 the men of Gwent under Iorwerth ab Owain, grandson of Caradog ap Gruffudd, cut down Richard fitz Gilbert, lord of Ceredigion, in Coed Grwyne.[[cite:cb18-lloyd-gwynllwg]] In the confusion of King Stephen’s reign Iorwerth’s brother Morgan ab Owain seized the castle of Usk and made himself lord of Caerleon.[[cite:cb18-lloyd-gwynllwg]]",
        "For more than twenty years Morgan ab Owain was lord of Gwynllŵg and Caerleon. When he died in 1158, killed together with his chief poet, Gwrgant ap Rhys, his brother Iorwerth succeeded him.[[cite:cb18-lloyd-gwynllwg]] Iorwerth’s grandson Morgan ap Hywel still held the commote of Edlygion in Gwynllŵg when he died in 1248.[[cite:cb24-lloyd-morgan]]",
        "-> battle-coed-grwyne.html | Coed Grwyne, 1136",
        "-> place-caerleon-castle.html | Caerleon Castle and its Welsh lords",
        "## The Castle of Rhymni",
        "Gwynllŵg was not always quiet. In 1184–85 there was a rising in Glamorgan, and the royal accounts show that much money was spent that year on keeping up the buildings and the garrisons of the castles of Newport, Rhymni and Newcastle.[[cite:cb21-lloyd-1185]] Lloyd thought Morgan ap Caradog ab Iestyn, lord of Afan, was most probably a leader of the rising.[[cite:cb21-lloyd-1185]]",
        "The accounts do not say where the castle of Rhymni stood, nor whether it was Caer Castell or another work nearby.[[cite:cb21-lloyd-1185,cb24-coxe-rumney]] What is clear is that this little stretch of river, between Glamorgan and Gwent, was worth guarding, and that more than one castle mound was raised above it.[[cite:cb24-coxe-rumney,cb24-cadw-caercastell]]",
        "-> person-ifor-bach.html | Ifor Bach, lord of Senghenydd across the Rhymni",
        "## Caer Castell Today",
        "Today the mound stands within Cardiff, and a footpath crosses its bank.[[cite:cb24-cadw-caercastell]] Cadw holds that it is well preserved and of national importance, and that there is a strong chance that remains of its buildings and the layers left by the people who used it still lie in the ground.[[cite:cb24-cadw-caercastell]]",
        "The view that made it worth building is still there. From the edge of the scarp the Levels of Wentloog stretch away to the Severn, the same flat land, won from the sea, that Coxe looked out over in the days of George III.[[cite:cb24-cadw-caercastell,cb24-coxe-rumney,cb24-lloyd-gwent]]",
        "## More to Read",
        "-> person-gwynllyw.html | Gwynllyw",
        "-> place-castell-machen.html | Castell Machen, in the hills of Gwynllŵg",
    ],
    cy=[
        "Twmpath castell crwn ar ymyl llethr serth uwchben Tredelerch, ar ochr ddwyreiniol Caerdydd, yw Caer Castell. Mae’n edrych i’r de-ddwyrain dros Wastadeddau gwastad Gwynllŵg i Fôr Hafren, ac mae’n un o’r cestyll a wyliai gynt dros gantref Gwynllŵg, gwlad Sant Gwynllyw rhwng Rhymni ac Wysg.[[cite:cb24-cadw-caercastell,cb24-lloyd-gwent]]",
        "|| Lleoliad | Yng nghymuned Tredelerch, Caerdydd[[cite:cb24-cadw-caercastell]]",
        "|| Math | Mwnt a ffos[[cite:cb24-cadw-caercastell]]",
        "|| Maint | Tua 3 metr o uchder, y copa tua 30 metr ar draws[[cite:cb24-cadw-caercastell]]",
        "|| Cantref | Gwynllŵg, rhwng Rhymni ac Wysg[[cite:cb24-lloyd-gwent]]",
        "|| Gwarchodaeth | Heneb gofrestredig[[cite:cb24-cadw-caercastell]]",
        "## Gwlad Gwynllyw",
        "Ymhell cyn yr un castell, gwlad brenin a sant oedd hon. Ysgrifennodd J. E. Lloyd i’r cantref rhwng Rhymni ac Wysg gael ei enw, Gwynllŵg, oddi wrth Wynllyw, mab y Brenin Glywys, a bod yr enw’n byw o hyd yn y ffurf Saesneg Wentloog.[[cite:cb24-lloyd-gwent]]",
        "Ar fryn ger aber Wysg, yn edrych dros wastadeddau corsiog Hafren, safai eglwys Gwynllyw, St Woolos yng Nghasnewydd heddiw. Fe’i gwasanaethid gan glas o glerigwyr, ac anrhydeddai pobl y cantref hi â llawer stori am y cymorth a roesai’r sant i wŷr Gwynllŵg yn eu dyddiau o angen.[[cite:cb24-lloyd-gwent]] Roedd hen eglwys arall, Basaleg, yn fameglwys i’r rhan fwyaf o’r tir rhwng Rhymni ac Ebwy.[[cite:cb24-lloyd-gwent]]",
        "-> person-gwynllyw.html | Gwynllyw, brenin a sant",
        "## Afon yr Alarch",
        "Saif Caer Castell ger ymyl orllewinol y wlad honno, yn agos at afon Rhymni. Nododd William Coxe, a deithiodd yr ardal hon yn y 1790au, mai Rhymni oedd y ffin rhwng siroedd Mynwy a Morgannwg, ac mai’r Elarch, afon yr Alarch, oedd hen enw Cymraeg yr afon.[[cite:cb24-coxe-rumney]]",
        "Cafodd eglwys Tredelerch, a gysegrwyd i Sant Awstin, yn adeilad mawr iawn, 180 troedfedd o hyd, chwarter milltir o’r bont dros yr afon. Fe’i rhoddwyd gan Wiliam, Iarll Caerloyw, i abaty Bryste.[[cite:cb24-coxe-rumney]] Islaw’r bryniau gorweddai gwastadedd Gwynllŵg, y tir llydan, gwastad a achubwyd o’r môr, medd Coxe, gan lafur dyn.[[cite:cb24-coxe-rumney]]",
        "## Y Twmpath ar y Llethr",
        "Mwnt yw Caer Castell, twmpath castell â ffos. Disgrifia Cadw ef yn sefyll ar ymyl llethr sy’n wynebu’r de-ddwyrain dros y Gwastadeddau a Môr Hafren.[[cite:cb24-cadw-caercastell]] Twmpath crwn mawr ydyw tua 3 metr o uchder, ond mae ei gopa’n anarferol o lydan, tua 30 metr ar draws ac ychydig yn bantiog fel dysgl.[[cite:cb24-cadw-caercastell]]",
        "Mae clawdd yn rhedeg ar hyd ymyl gogledd-ddwyreiniol y copa, 2 fetr o uchder ar y tu mewn; yn ei ben gogleddol mae llwybr troed wedi’i dreulio ychydig. Ar ochr dde-orllewinol y copa dim ond clawdd isel iawn sydd.[[cite:cb24-cadw-caercastell]]",
        "Gwnaeth yr adeiladwyr ddefnydd da o’r tir. I’r gorllewin saif y twmpath ar union ymyl ceunant bach, â chwymp serth iawn iddo. Ar y de mae’r tir yn wastad ac nid oes ôl ffos.[[cite:cb24-cadw-caercastell]] Ar y de-ddwyrain mae ffos allanol yn dechrau, 3.5 metr o led a 3 metr o ddyfnder, â chlawdd allanol bach yn ei phen deheuol. Mae’n rhedeg ymlaen o amgylch yr ochr ogleddol, lle mae’r tir yn disgyn 4 metr islaw copa’r twmpath, ac yn gorffen wrth y ceunant i’r gorllewin.[[cite:cb24-cadw-caercastell]]",
        "## Yr Hyn a Glywodd Coxe",
        "Nid ymwelodd Coxe â Chaer Castell ei hun. Wedi ei daith clywodd am ddau wersyll bach ger Tredelerch, a disgrifiodd ei gyfaill Mr Evans hwy iddo tra lluniodd Mr Morris eu cynlluniau.[[cite:cb24-coxe-rumney]]",
        "Safai un ger Pen-y-pil: gwersyll bach o siâp afreolaidd, rhywle rhwng hirgrwn a ffurf amlochrog, ar godiad serth ger nant fach a darddai dan ei ochr ogledd-orllewinol. Prin 50 llath o hyd a 40 o led ydoedd, â ffosydd dwfn, ac fe’i codwyd ar ymyl pant dwfn. Roedd ei fynedfa ar y de-ddwyrain, yn wynebu’r ffordd isaf o Laneirwg i Dredelerch.[[cite:cb24-coxe-rumney]]",
        "Nid yw Coxe yn rhoi enw i’r gwersyll hwn, ac ni allaf fod yn sicr mai Caer Castell ydyw. Ond mae gwaith pridd bach, serth ar ymyl pant dwfn ger Tredelerch, â ffosydd dwfn a chwymp serth ar y de a’r gorllewin, yn debyg iawn i’r twmpath a ddisgrifia Cadw ar ymyl ei geunant.[[cite:cb24-coxe-rumney,cb24-cadw-caercastell]] Safai’r gwersyll arall y clywodd Coxe amdano ar lannau serth Rhymni chwarter milltir uwchben y bont, bron ar ffurf D, i warchod y groesfan.[[cite:cb24-coxe-rumney]]",
        "## Gwynllŵg y Normaniaid",
        "Wedi i’r Normaniaid ddod, daeth Gwynllŵg yn rhan o arglwyddiaeth Morgannwg. Ysgrifennodd Lloyd iddi gael ei dal dan Robert fitz Hamon gan Robert o’r Gelli, ac wedyn ei chadw gan y prif arglwydd ei hun. Codwyd ei phrif gastell islaw St Woolos, a’r Cymry a’i galwai ‘Y Castell Newydd ar Wysg’.[[cite:cb18-lloyd-gwynllwg]]",
        "Daliai cestyll llai weddill y tir. Gwelodd Coxe olion un yng Nghas-bach, ar y ffordd o Gasnewydd i Gaerdydd, y credai i’r Normaniaid ei godi neu ei ddefnyddio i ddal eu goresgyniad ar Wynllŵg.[[cite:cb24-coxe-rumney]] Twmpath arall o’r fath yw Caer Castell, ar ei lethr uwchben y Gwastadeddau. Ni ddywed yr un cofnod pwy a’i cododd, na phryd.[[cite:cb24-cadw-caercastell]]",
        "-> place-newport-castle-gwent.html | Castell Casnewydd",
        "## Arglwyddi Cymreig Gwynllŵg",
        "Ni dderbyniodd Cymry Gwynllŵg yr arglwyddi newydd yn hir. Pan fu farw Harri I ddiwedd 1135 codasant. Ym mis Ebrill 1136 trawodd gwŷr Gwent dan Iorwerth ab Owain, ŵyr Caradog ap Gruffudd, Richard fitz Gilbert, arglwydd Ceredigion, i lawr yng Nghoed Grwyne.[[cite:cb18-lloyd-gwynllwg]] Yn nryswch teyrnasiad y Brenin Steffan cipiodd brawd Iorwerth, Morgan ab Owain, gastell Brynbuga a’i wneud ei hun yn arglwydd Caerllion.[[cite:cb18-lloyd-gwynllwg]]",
        "Am fwy nag ugain mlynedd Morgan ab Owain oedd arglwydd Gwynllŵg a Chaerllion. Pan fu farw yn 1158, wedi’i ladd ynghyd â’i brif fardd, Gwrgant ap Rhys, ei frawd Iorwerth a’i olynodd.[[cite:cb18-lloyd-gwynllwg]] Roedd ŵyr Iorwerth, Morgan ap Hywel, yn dal cwmwd Edlygion yng Ngwynllŵg o hyd pan fu farw yn 1248.[[cite:cb24-lloyd-morgan]]",
        "-> battle-coed-grwyne.html | Coed Grwyne, 1136",
        "-> place-caerleon-castle.html | Castell Caerllion a’i arglwyddi Cymreig",
        "## Castell Rhymni",
        "Nid oedd Gwynllŵg yn dawel bob amser. Yn 1184–85 bu gwrthryfel ym Morgannwg, a dengys cyfrifon y brenin i lawer o arian gael ei wario’r flwyddyn honno ar gynnal adeiladau a garsiynau cestyll Casnewydd, Rhymni a’r Castell Newydd.[[cite:cb21-lloyd-1185]] Tybiai Lloyd mai Morgan ap Caradog ab Iestyn, arglwydd Afan, oedd un o arweinwyr y gwrthryfel yn ôl pob tebyg.[[cite:cb21-lloyd-1185]]",
        "Nid yw’r cyfrifon yn dweud ble safai castell Rhymni, nac ai Caer Castell ydoedd neu waith arall gerllaw.[[cite:cb21-lloyd-1185,cb24-coxe-rumney]] Yr hyn sy’n glir yw bod y darn bach hwn o afon, rhwng Morgannwg a Gwent, yn werth ei warchod, ac i fwy nag un twmpath castell gael ei godi uwch ei ben.[[cite:cb24-coxe-rumney,cb24-cadw-caercastell]]",
        "-> person-ifor-bach.html | Ifor Bach, arglwydd Senghennydd dros afon Rhymni",
        "## Caer Castell Heddiw",
        "Heddiw mae’r twmpath o fewn Caerdydd, ac mae llwybr troed yn croesi ei glawdd.[[cite:cb24-cadw-caercastell]] Barn Cadw yw ei fod mewn cyflwr da ac o bwys cenedlaethol, a bod pob tebygolrwydd fod olion ei adeiladau a’r haenau a adawodd y bobl a’i defnyddiai yn y ddaear o hyd.[[cite:cb24-cadw-caercastell]]",
        "Mae’r olygfa a’i gwnaeth yn werth ei godi yno o hyd. O ymyl y llethr mae Gwastadeddau Gwynllŵg yn ymestyn hyd at Hafren, yr un tir gwastad, a enillwyd o’r môr, ag y syllodd Coxe drosto yn nyddiau Siôr III.[[cite:cb24-cadw-caercastell,cb24-coxe-rumney,cb24-lloyd-gwent]]",
        "## Rhagor i’w Ddarllen",
        "-> person-gwynllyw.html | Gwynllyw",
        "-> place-castell-machen.html | Castell Machen, ym mryniau Gwynllŵg",
    ])


LONG["castell-coch-ystradfellte"] = dict(
    en=[
        "This Castell Coch, the red castle, is not the fairy-tale castle above Cardiff but a lonely ruin high in the hills of the old Great Forest of Brecknock. It stands on a three-sided bluff between the rivers Llia and Dringarth, just above the point where they meet, in the parish of Ystradfellte.[[cite:cb24-cadw-coch,cb24-lewis-ystradfellte]]",
        "|| Stands | Between the Llia and the Dringarth, in the community of Ystradfellte[[cite:cb24-cadw-coch]]",
        "|| Kind | A motte and bailey with stone buildings[[cite:cb24-cadw-coch]]",
        "|| Recorded | 1239, held by William de Braose[[cite:cb24-cadw-coch]]",
        "|| Welsh lords | Perhaps the castle of the line of Trahaearn Fychan[[cite:bk-brycheiniog-holds-on-st-magnates]]",
        "|| Protected | A scheduled monument[[cite:cb24-cadw-coch]]",
        "## Where Two Rivers Meet",
        "Cadw calls the site dramatic, and so it is. The castle sits on a high bluff, shaped like a triangle, between two mountain rivers just north of where they join. On the east and west the ground falls away in steep natural slopes. Only to the north, where the land rises gently, is the bluff easy to reach.[[cite:cb24-cadw-coch]]",
        "The parish around it is wild and beautiful. Samuel Lewis wrote in 1849 that Ystradfellte lay in the quiet vale of the Mellte, from which it takes its name, and that it was remarkable for the romantic beauty of its scenery and its wonders of nature. Its people lived mainly by farming and keeping sheep.[[cite:cb24-lewis-ystradfellte]] Lower down, he noted, the Mellte vanishes into the ground and flows through the great cave of Porth yr Ogof.[[cite:cb24-lewis-ystradfellte]]",
        "## The Red Castle",
        "The builders closed off the open northern side with a massive, steep bank, 3 to 4 metres high on both faces, with a flat-bottomed ditch outside it. The bank curves south at its eastern end and stops just short of the slope.[[cite:cb24-cadw-coch]]",
        "The castle itself stood at the narrow southern end of the bluff. First comes a roughly oblong mound of stones, 2.2 metres high, its steep sides covered in fallen stone. Round its top run the tumbled remains of walls, up to 1.6 metres high, and the space inside is full of stones. A low stony bank runs along its north side and on along the top of the slope.[[cite:cb24-cadw-coch]]",
        "South of that is a small open space, and at the very tip of the bluff a second, roughly round mound, 2.5 to 2.7 metres high, again with ruined walls round its top. Below the bluff a ditch 2 to 3 metres deep was cut from east to west right across the neck of land between the rivers.[[cite:cb24-cadw-coch]] With walls of stone on both its mounds, this was more than a timber fort. It was a small stone castle, guarded by water on two sides and by bank and ditch on the others.[[cite:cb24-cadw-coch]]",
        "## The Great Forest",
        "Castell Coch stood in the Great Forest of Brecknock, Fforest Fawr. Ivan Price, following the work of William Rees, writes that in the twelfth century the forest covered the south-western border of the lordship of Brecknock, from the source of the Usk over the highlands of the Beacons, and was kept by the lords of Brecknock for game and fresh meat in winter.[[cite:bk-great-forest-of-brecknock-price]]",
        "In England a forest was a royal preserve, and lesser lords had only chases. The lords of Brecknock called theirs a forest, and in that one word, Price writes, they showed how they saw their own power.[[cite:bk-great-forest-of-brecknock-price]]",
        "## Sarn Helen and the Old Stones",
        "The hills around the castle were travelled long before it was built. Lewis wrote that the Roman road called Sarn Lleon or Sarn Helen enters the parish at its north-east end, crosses the little vale of the Mellte and goes on towards Blaen Nedd.[[cite:cb24-lewis-ystradfellte]]",
        "Near the road, he wrote, stands an old stone with a worn inscription in Roman letters, of which only the words ‘hic iacit’, here lies, could be read.[[cite:cb24-lewis-ystradfellte]] The stone known as Maen Madog stands beside Sarn Helen in this parish and carries the words DERVACI FILIVS IVSTI IC IACIT: Dervacus, son of Justus, lies here.[[cite:st-dervacus]] Maen Llia, which bears the name of the same river as one of the castle’s streams, is a slab of conglomerate 3.61 metres high and 2.75 metres wide.[[cite:st-maenllia]]",
        "## The Cave of the Mellte",
        "The river that gave the parish its name is one of the wonders of the region. Lewis wrote that in summer, when the water was low, the Mellte ran in a narrow rocky channel until it came nearly opposite the village, where it slipped into a small whirlpool and vanished. For nearly half a mile it ran hidden under the stones, until it reached the cavern called Porth yr Ogof, the mouth of the cave.[[cite:cb24-lewis-ystradfellte]]",
        "Inside, he wrote, the river rushes over fallen rocks and near the middle throws itself from a great height into a deep pit, where the roar of the water and the darkness of the cave fill the visitor with awe. A few hundred feet on it comes out again, and in flood it bursts forth in falls of uncommon grandeur.[[cite:cb24-lewis-ystradfellte]] The old church of the parish, dedicated to St Mary, stood in the middle of the small village, with a nave, a chancel and a square tower.[[cite:cb24-lewis-ystradfellte]]",
        "## The Welsh Lords of Ystradfellte",
        "Who built Castell Coch is not recorded. Cadw knows of only one written mention of it, from 1239, when the castle was held by William de Braose, of the great Marcher family that had held Brecknock.[[cite:cb24-cadw-coch]]",
        "Yet the Welsh lords of Brycheiniog had a strong hold on these hills. The historian David Stephenson has traced one of the leading Welsh families of the lordship: Trahaearn Fychan, a descendant of Maenyrch, whose sister married Rhys Gryg, son of the Lord Rhys.[[cite:bk-brycheiniog-holds-on-st-magnates]] The line of Trahaearn’s son Rhys held Ystradfellte, near Castell Coch, and Stephenson suggests that Castell Coch may have been their castle.[[cite:bk-brycheiniog-holds-on-st-magnates]]",
        "Stephenson also notes that the men of Brecknock attacked Margam in 1205, a sign that the southern uplands of the lordship were often their own masters.[[cite:bk-brycheiniog-holds-on-st-magnates]] A castle on a rock between two rivers, deep in the forest, would have suited such men well.",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "## Llywelyn Bren at Ystradfellte",
        "Ystradfellte has its own place in the story of Welsh resistance. In January 1316 Llywelyn Bren, a descendant of Ifor Bach, rose in Glamorgan and laid siege to Caerphilly Castle.[[cite:g31-ogs-bren]] When his rising could go no further, he is said to have given himself up at Ystradfellte, on condition that his men would be spared.[[cite:g31-coflein-ystradfellte]] He was put to death at Cardiff.[[cite:g31-coflein-ystradfellte]]",
        "-> person-llywelyn-bren.html | Llywelyn Bren",
        "## Longbowmen for Agincourt",
        "A century later the men of these hills went to war in France. Anne Curry and Adam Chapman have studied the muster held at Brecon on 26 June 1415, before the Agincourt campaign. The great forest of upland Brecon sent eighteen longbowmen, Ystradfellte ten and Llywel nine. Most of their names are Welsh, given to the third or fourth generation.[[cite:bk-great-forest-of-brecknock-curry]]",
        "## Castell Coch Today",
        "The ruin stands on its bluff above the meeting of the rivers, among the moors and sheepwalks of Fforest Fawr. Its two mounds of fallen stone, its great northern bank and the ditch across the neck of land can all still be traced.[[cite:cb24-cadw-coch]] Cadw holds it to be well preserved and of national importance, and likely to keep evidence of its date, its building and its use.[[cite:cb24-cadw-coch]]",
        "Lewis also noticed, close to the village of Ystradfellte, an artificial mound, ‘but nothing is recorded of its origin’.[[cite:cb24-lewis-ystradfellte]] The same could almost be said of Castell Coch. Only one line in the records names it, but the stones on the bluff speak of a strong place, built to hold the forest country, and perhaps once the home of Welsh lords of Brycheiniog.[[cite:cb24-cadw-coch,bk-brycheiniog-holds-on-st-magnates]]",
        "## More to Read",
        "-> place-castell-coch.html | Castell Coch near Cardiff",
        "-> person-ifor-bach.html | Ifor Bach",
    ],
    cy=[
        "Nid y castell tylwyth teg uwchben Caerdydd yw’r Castell Coch hwn ond adfail unig yn uchel ym mryniau hen Fforest Fawr Brycheiniog. Saif ar glogwyn teirochrog rhwng afonydd Llia a Dringarth, ychydig uwchlaw’r man lle maent yn cwrdd, ym mhlwyf Ystradfellte.[[cite:cb24-cadw-coch,cb24-lewis-ystradfellte]]",
        "|| Lleoliad | Rhwng Llia a Dringarth, yng nghymuned Ystradfellte[[cite:cb24-cadw-coch]]",
        "|| Math | Mwnt a beili ag adeiladau carreg[[cite:cb24-cadw-coch]]",
        "|| Cofnodwyd | 1239, yn nwylo William de Braose[[cite:cb24-cadw-coch]]",
        "|| Arglwyddi Cymreig | Castell llinach Trahaearn Fychan efallai[[cite:bk-brycheiniog-holds-on-st-magnates]]",
        "|| Gwarchodaeth | Heneb gofrestredig[[cite:cb24-cadw-coch]]",
        "## Lle Mae Dwy Afon yn Cwrdd",
        "Geilw Cadw’r safle’n ddramatig, ac felly y mae. Saif y castell ar glogwyn uchel, ar ffurf triongl, rhwng dwy afon fynydd ychydig i’r gogledd o’r fan lle maent yn ymuno. Ar y dwyrain a’r gorllewin mae’r tir yn disgyn mewn llethrau naturiol serth. Dim ond i’r gogledd, lle mae’r tir yn codi’n raddol, y mae’n hawdd cyrraedd y clogwyn.[[cite:cb24-cadw-coch]]",
        "Mae’r plwyf o’i amgylch yn wyllt a hardd. Ysgrifennodd Samuel Lewis yn 1849 fod Ystradfellte yn nyffryn tawel Mellte, y mae’n cael ei enw ohono, a’i fod yn hynod am harddwch rhamantus ei olygfeydd a’i ryfeddodau naturiol. Roedd ei bobl yn byw’n bennaf ar ffermio a chadw defaid.[[cite:cb24-lewis-ystradfellte]] Yn is i lawr, nododd, mae Mellte yn diflannu i’r ddaear ac yn llifo drwy ogof fawr Porth yr Ogof.[[cite:cb24-lewis-ystradfellte]]",
        "## Y Castell Coch",
        "Caeodd yr adeiladwyr yr ochr ogleddol agored â chlawdd anferth, serth, 3 i 4 metr o uchder ar y ddau wyneb, a ffos waelod-wastad y tu allan iddo. Mae’r clawdd yn troi tua’r de yn ei ben dwyreiniol ac yn aros ychydig yn fyr o’r llethr.[[cite:cb24-cadw-coch]]",
        "Safai’r castell ei hun ym mhen deheuol cul y clogwyn. Yn gyntaf daw twmpath tua hirsgwar o gerrig, 2.2 metr o uchder, a’i ochrau serth wedi’u gorchuddio â cherrig wedi syrthio. O amgylch ei gopa mae olion muriau wedi syrthio, hyd at 1.6 metr o uchder, ac mae’r tu mewn yn llawn cerrig. Mae clawdd caregog isel yn rhedeg ar hyd ei ochr ogleddol ac ymlaen ar hyd pen y llethr.[[cite:cb24-cadw-coch]]",
        "I’r de o hwnnw mae llecyn agored bach, ac ym mhen eithaf y clogwyn ail dwmpath, tua chrwn, 2.5 i 2.7 metr o uchder, eto â muriau adfeiliedig o amgylch ei gopa. Islaw’r clogwyn torrwyd ffos 2 i 3 metr o ddyfnder o’r dwyrain i’r gorllewin ar draws gwddf y tir rhwng yr afonydd.[[cite:cb24-cadw-coch]] Gyda muriau carreg ar ei ddau dwmpath, roedd hwn yn fwy na chaer bren. Castell carreg bach ydoedd, wedi’i warchod gan ddŵr ar ddwy ochr a chan glawdd a ffos ar y lleill.[[cite:cb24-cadw-coch]]",
        "## Y Fforest Fawr",
        "Safai Castell Coch yn Fforest Fawr Brycheiniog. Ysgrifenna Ivan Price, gan ddilyn gwaith William Rees, fod y fforest yn y ddeuddegfed ganrif yn gorchuddio ffin dde-orllewinol arglwyddiaeth Brycheiniog, o darddiad Wysg dros ucheldir y Bannau, a bod arglwyddi Brycheiniog yn ei chadw ar gyfer helgig a chig ffres dros y gaeaf.[[cite:bk-great-forest-of-brecknock-price]]",
        "Yn Lloegr gwarchodfa frenhinol oedd fforest, a dim ond helfeydd oedd gan arglwyddi llai. Galwai arglwyddi Brycheiniog eu tir hwy yn fforest, ac yn y gair hwnnw, medd Price, dangosent sut y gwelent eu grym eu hunain.[[cite:bk-great-forest-of-brecknock-price]]",
        "## Sarn Helen a’r Hen Feini",
        "Teithid y bryniau o amgylch y castell ymhell cyn ei godi. Ysgrifennodd Lewis fod y ffordd Rufeinig a elwir Sarn Lleon neu Sarn Helen yn dod i’r plwyf yn ei ben gogledd-ddwyreiniol, yn croesi dyffryn bach Mellte ac yn mynd ymlaen tua Blaen Nedd.[[cite:cb24-lewis-ystradfellte]]",
        "Ger y ffordd, ysgrifennodd, saif hen garreg ag arysgrif dreuliedig mewn llythrennau Rhufeinig, lle nad oedd modd darllen ond y geiriau ‘hic iacit’, yma y gorwedd.[[cite:cb24-lewis-ystradfellte]] Saif y garreg a elwir Maen Madog wrth Sarn Helen yn y plwyf hwn, ac arni’r geiriau DERVACI FILIVS IVSTI IC IACIT: yma y gorwedd Dervacus, mab Justus.[[cite:st-dervacus]] Mae Maen Llia, sy’n dwyn enw’r un afon ag un o nentydd y castell, yn slab o glymfaen 3.61 metr o uchder a 2.75 metr o led.[[cite:st-maenllia]]",
        "## Ogof y Mellte",
        "Mae’r afon a roddodd ei henw i’r plwyf yn un o ryfeddodau’r fro. Ysgrifennodd Lewis, yn yr haf, pan fyddai’r dŵr yn isel, fod y Mellte’n rhedeg mewn sianel greigiog gul nes cyrraedd bron gyferbyn â’r pentref, lle llithrai i drobwll bychan a diflannu. Am bron i hanner milltir rhedai o’r golwg dan y cerrig, nes cyrraedd yr ogof a elwir Porth yr Ogof.[[cite:cb24-lewis-ystradfellte]]",
        "Y tu mewn, ysgrifennodd, mae’r afon yn rhuthro dros greigiau syrthiedig ac yn agos i’r canol yn bwrw ei hun o uchder mawr i bwll dwfn, lle mae rhu’r dŵr a thywyllwch yr ogof yn llenwi’r ymwelydd ag arswyd. Ychydig gannoedd o droedfeddi ymlaen daw allan eto, ac mewn llif mae’n torri allan mewn rhaeadrau o fawredd anghyffredin.[[cite:cb24-lewis-ystradfellte]] Safai hen eglwys y plwyf, a gysegrwyd i Fair, yng nghanol y pentref bychan, gyda chorff, cangell a thŵr sgwâr.[[cite:cb24-lewis-ystradfellte]]",
        "## Arglwyddi Cymreig Ystradfellte",
        "Ni chofnodwyd pwy a gododd Castell Coch. Dim ond un sôn ysgrifenedig amdano a ŵyr Cadw, o 1239, pan oedd y castell yn nwylo William de Braose, o’r teulu mawr o arglwyddi’r Mers a fu’n dal Brycheiniog.[[cite:cb24-cadw-coch]]",
        "Eto roedd gan arglwyddi Cymreig Brycheiniog afael gref ar y bryniau hyn. Mae’r hanesydd David Stephenson wedi olrhain un o deuluoedd Cymreig blaenllaw’r arglwyddiaeth: Trahaearn Fychan, un o ddisgynyddion Maenyrch, y priododd ei chwaer â Rhys Gryg, mab yr Arglwydd Rhys.[[cite:bk-brycheiniog-holds-on-st-magnates]] Daliai llinach Rhys, mab Trahaearn, Ystradfellte, ger Castell Coch, ac awgryma Stephenson mai Castell Coch efallai oedd eu castell hwy.[[cite:bk-brycheiniog-holds-on-st-magnates]]",
        "Noda Stephenson hefyd i wŷr Brycheiniog ymosod ar Fargam yn 1205, arwydd fod ucheldir deheuol yr arglwyddiaeth yn aml yn feistr arno’i hun.[[cite:bk-brycheiniog-holds-on-st-magnates]] Byddai castell ar graig rhwng dwy afon, ym mherfedd y fforest, wedi gweddu’n dda i wŷr o’r fath.",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "## Llywelyn Bren yn Ystradfellte",
        "Mae gan Ystradfellte ei lle ei hun yn hanes gwrthsafiad y Cymry. Ym mis Ionawr 1316 cododd Llywelyn Bren, un o ddisgynyddion Ifor Bach, ym Morgannwg a gwarchae ar Gastell Caerffili.[[cite:g31-ogs-bren]] Pan na allai ei wrthryfel fynd ymhellach, dywedir iddo ildio yn Ystradfellte, ar yr amod y câi ei wŷr eu harbed.[[cite:g31-coflein-ystradfellte]] Fe’i dienyddiwyd yng Nghaerdydd.[[cite:g31-coflein-ystradfellte]]",
        "-> person-llywelyn-bren.html | Llywelyn Bren",
        "## Saethwyr Bwa Hir i Agincourt",
        "Ganrif yn ddiweddarach aeth gwŷr y bryniau hyn i ryfel yn Ffrainc. Mae Anne Curry ac Adam Chapman wedi astudio’r mwstwr a gynhaliwyd yn Aberhonddu ar 26 Mehefin 1415, cyn ymgyrch Agincourt. Anfonodd fforest fawr ucheldir Brycheiniog ddeunaw o saethwyr bwa hir, Ystradfellte ddeg a Llywel naw. Cymraeg yw’r rhan fwyaf o’u henwau, wedi’u rhoi i’r drydedd neu’r bedwaredd genhedlaeth.[[cite:bk-great-forest-of-brecknock-curry]]",
        "## Castell Coch Heddiw",
        "Saif yr adfail ar ei glogwyn uwchben cymer yr afonydd, ymhlith rhosydd a rhosfeydd defaid Fforest Fawr. Gellir olrhain o hyd ei ddau dwmpath o gerrig wedi syrthio, ei glawdd gogleddol mawr a’r ffos ar draws gwddf y tir.[[cite:cb24-cadw-coch]] Barn Cadw yw ei fod mewn cyflwr da ac o bwys cenedlaethol, ac yn debyg o gadw tystiolaeth am ei oed, ei adeiladu a’i ddefnydd.[[cite:cb24-cadw-coch]]",
        "Sylwodd Lewis hefyd, yn agos i bentref Ystradfellte, ar dwmpath o waith dyn, ‘but nothing is recorded of its origin’.[[cite:cb24-lewis-ystradfellte]] Gellid dweud bron yr un peth am Gastell Coch. Dim ond un llinell yn y cofnodion sy’n ei enwi, ond mae’r cerrig ar y clogwyn yn sôn am le cryf, a godwyd i ddal gwlad y fforest, ac efallai’n gartref unwaith i arglwyddi Cymreig Brycheiniog.[[cite:cb24-cadw-coch,bk-brycheiniog-holds-on-st-magnates]]",
        "## Rhagor i’w Ddarllen",
        "-> place-castell-coch.html | Castell Coch ger Caerdydd",
        "-> person-ifor-bach.html | Ifor Bach",
    ])


PLACES = [
    ("caerleon-castle", "Caerleon Castle", "Castell Caerllion", "medieval", 51.60979, -2.95079, "before 1086", "castle", "",
     "The great castle mound by the Usk at the corner of the Roman fortress, held by the Welsh lords of Caerleon from Morgan ab Owain to Morgan ap Hywel until 1217.",
     "Twmpath castell mawr ger yr Wysg ar gornel y gaer Rufeinig, a ddaliwyd gan arglwyddi Cymreig Caerllion o Forgan ab Owain hyd Forgan ap Hywel tan 1217."),
    ("castell-arnallt", "Castell Arnallt", "Castell Arnallt", "medieval", 51.78459, -2.98805, "1100s", "castle", "",
     "The moated court of Seisyll ap Dyfnwal, lord of Gwent Uwch Coed, on the Usk meadows near Llanover, destroyed by William de Braose in 1175.",
     "Llys ffosog Seisyll ap Dyfnwal, arglwydd Gwent Uwch Coed, ar ddolydd yr Wysg ger Llanofer, a ddinistriwyd gan William de Braose yn 1175."),
    ("carreghofa-castle", "Carreghofa Castle", "Castell Carreghwfa", "medieval", 52.79212, -3.10676, "1101", "castle", "",
     "A border castle of Powys near Llanymynech, raised by Robert of Bellême in 1101, taken by Owain Cyfeiliog and Owain Fychan in 1163 and held by Gwenwynwyn.",
     "Castell ar ffin Powys ger Llanymynech, a godwyd gan Robert de Bellême yn 1101, a gipiwyd gan Owain Cyfeiliog ac Owain Fychan yn 1163 ac a ddaliwyd gan Wenwynwyn."),
    ("castell-caer-wedros", "Castell Caer Wedros", "Castell Caer Wedros", "medieval", 52.17624, -4.37612, "before 1136", "castle", "",
     "The castle mound of the commote of Caerwedros near Llwyndafydd, burned by Owain Gwynedd and Cadwaladr in their great campaign of 1136.",
     "Twmpath castell cwmwd Caerwedros ger Llwyndafydd, a losgwyd gan Owain Gwynedd a Chadwaladr yn eu hymgyrch fawr yn 1136."),
    ("caer-licyn", "Caer Licyn", "Caer Licyn", "medieval", 51.63096, -2.883, "1100s", "castle", "",
     "A small castle mound with a wide round bailey on the Wentwood ridge above the Usk, named by tradition after Licyn, a chieftain of the Britons.",
     "Twmpath castell bychan â beili crwn llydan ar grib Coed Gwent uwchben yr Wysg, a enwyd yn ôl traddodiad ar ôl Licyn, pennaeth o’r Brythoniaid."),
    ("caer-castell", "Caer Castell", "Caer Castell", "medieval", 51.51669, -3.11566, "1100s", "castle", "",
     "A round castle mound above Rumney on the eastern edge of Cardiff, looking over the Wentloog Levels in the old cantref of Gwynllŵg.",
     "Twmpath castell crwn uwchben Tredelerch ar ymyl ddwyreiniol Caerdydd, yn edrych dros Wastadeddau Gwynllŵg yn yr hen gantref."),
    ("castell-coch-ystradfellte", "Castell Coch (Ystradfellte)", "Castell Coch (Ystradfellte)", "medieval", 51.81842, -3.54519, "by 1239", "castle", "",
     "A lonely castle of stone on a bluff between the Llia and the Dringarth in the old Great Forest of Brecknock, recorded in 1239.",
     "Castell carreg unig ar glogwyn rhwng Llia a Dringarth yn hen Fforest Fawr Brycheiniog, a gofnodwyd yn 1239."),
]

PHOTOS = {
    "caer-castell": ("Up Rumney Hill, Rumney, Cardiff - geograph.org.uk - 5462560.jpg", "Rumney Hill, where Caer Castell stands above the Rhymni",
                     "Bryn Tredelerch, lle saif Caer Castell uwchben afon Rhymni", "Jaggery, CC BY-SA 2.0"),
    "castell-caer-wedros": ("Lane down to Llwyndafydd - geograph.org.uk - 1809935.jpg", "The lane down to Llwyndafydd, near Castell Caer Wedros",
                            "Y lôn i lawr i Lwyndafydd, ger Castell Caer Wedros", "Anthony Parkes, CC BY-SA 2.0"),
    "caerleon-castle": ("Hanbury Tower, Caerleon - geograph.org.uk - 6142859.jpg",
                        "The round tower of Caerleon Castle by the Hanbury Arms", "Tŵr crwn Castell Caerllion ger yr Hanbury Arms", "Chris Andrews, CC BY-SA 2.0"),
    "castell-arnallt": ("Site of Castle Arnold - geograph.org.uk - 1288672.jpg",
                        "The site of Castell Arnallt on the Usk meadows", "Safle Castell Arnallt ar ddolydd yr Wysg", "Philip Halling, CC BY-SA 2.0"),
    "caer-licyn": ("Caer Licyn - geograph.org.uk - 1694472.jpg",
                   "Caer Licyn on the Wentwood ridge", "Caer Licyn ar grib Coed Gwent", "John Lord, CC BY-SA 2.0"),
    "carreghofa-castle": ("Carreghofa Hall farm buildings - geograph.org.uk - 578144.jpg",
                          "Carreghofa Hall, near the site of the castle", "Neuadd Carreghwfa, ger safle’r castell", "John Haynes, CC BY-SA 2.0"),
    "castell-coch-ystradfellte": ("Afon Llia - geograph.org.uk - 70773.jpg",
                                  "The Afon Llia, which runs below Castell Coch", "Afon Llia, sy’n llifo islaw Castell Coch", "Nigel Davies, CC BY-SA 2.0"),
}
