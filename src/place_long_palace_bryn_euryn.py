"""Bryn Euryn and Llys Euryn, Rhos-on-Sea: the ten-minute page (royal homes series, December 2026: "All the homes and
palaces of the Kings and princes need pages"). Same format as src/place_long_palace_llys_nefyn.py; the place id is
"bryn-euryn", so the page is place-bryn-euryn.html.

New sources, prefix bre-, each opened and read on 7 December 2026: Gildas, De Excidio Britanniae, ch. 32, in Hugh
Williams's edition and translation (Cymmrodorion Record Series, 1899), with his notes on the name Cuneglasus and the
pedigree (Internet Archive full text); J. E. Lloyd, A History of Wales (1911), vol. I pp. 129-130, 133, 184, 202, 237,
239-240 and vol. II pp. 469 and 684-685 (Internet Archive text); the Dictionary of Welsh Biography article on Ednyfed
Fychan and his descendants (Glyn Roberts); Samuel Lewis, A Topographical Dictionary of Wales (1849), Llandrillo-yn-Rhos
(British History Online); Clwyd-Powys Archaeological Trust, Historic Settlement Survey, eastern Conwy (2014),
Llandrillo-yn-Rhos; Conwy County Borough Council, the Bryn Euryn Local Nature Reserve leaflet and web page; the Cadw
listing text for the remains of Llys Euryn (listed building 147, read on British Listed Buildings); the Gatehouse
gazetteer entry for Llys Euryn.
Left out for want of a source that could be opened here: the Coflein records (93326, 27463; the site refused the
fetch), the Cadw scheduling text for the hill fort (DE071), the 1997 Gwynedd Archaeological Trust excavation report and
the British Archaeology news item about it (so the size of the summit wall found in 1997 is not given), and the
bardic poems on Llys Euryn that the council leaflet mentions.
House rules (EDITORIAL.md): proud of Cynlas and of Ednyfed; Gildas quoted only where his words tell us something about
the king, and never his insults; the Cymry, Cymraeg; English place names on English pages; miles, not km.
"""
from person_long_common import src

LONG, CITES = {}, {}

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_V2 = "https://archive.org/details/historyofwalesfr02lloyuoft"


def _l(key, vol, pages, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. {vol}, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=_V1 if vol == "I" else _V2)


_l("bre-lloyd-maelgwn", "I", "pp. 129–130",
   "Maelgwn’s especial home seems to have been the Creuddyn peninsula, where on the rock of Degannwy, the ancient hold of "
   "the Decanti, was the ‘court of Rhos’ in which, by the popular saying ‘Hir hun Faelgwn yn Llys Rhos’ (the long sleep of "
   "Maelgwn in the court of Rhos), he slept to wake no more; Bryn Maelgwn near Degannwy keeps his name.",
   "Ymddengys mai gorynys Creuddyn oedd cartref arbennig Maelgwn, lle’r oedd ‘llys Rhos’ ar graig Degannwy, hen amddiffynfa’r "
   "Decanti; yn ôl y dywediad ‘Hir hun Faelgwn yn Llys Rhos’ yno y cysgodd heb ddeffro mwy; mae Bryn Maelgwn ger Degannwy yn "
   "cadw ei enw.")
_l("bre-lloyd-cynlas", "I", "p. 133",
   "Cuneglasus of Gildas (c. 32) was no doubt one of the rulers of Wales: the pedigrees include Cinglas, in modern Welsh "
   "Cynlas, son of Owain the White-toothed, son of Einion, son of Cunedda, and so of the same generation as Maelgwn; the "
   "seat of his power is nowhere stated, but probably lay in North Wales between Powys and Maelgwn’s own lands; his brothers "
   "Engan and Seiriol founded churches in north-west Wales (Llanengan and Penmon); Caradog, king of Gwynedd, who died in "
   "798, appears to have been his descendant.",
   "Diau fod Cuneglasus Gildas (pen. 32) yn un o reolwyr Cymru: mae’r achau yn cynnwys Cinglas, Cynlas mewn Cymraeg diweddar, "
   "mab Owain Danwyn fab Einion fab Cunedda, ac felly o’r un genhedlaeth â Maelgwn; ni ddywedir yn unman lle’r oedd sedd "
   "ei rym, ond yng ngogledd Cymru rhwng Powys a thiroedd Maelgwn ei hun yn ôl pob tebyg; sefydlodd ei frodyr Einion a "
   "Seiriol eglwysi yn y gogledd-orllewin (Llanengan a Phenmon); ymddengys fod Caradog, brenin Gwynedd, a fu farw yn 798, "
   "yn ddisgynnydd iddo.")
_l("bre-lloyd-belyn", "I", "pp. 184–185",
   "When Edwin of Northumbria invaded, tradition remembers the valour of Belyn of Llŷn, who fought him with his teulu or "
   "warband at ‘Bryn Edwin’ in Rhos and at Erethlyn near Eglwysfach; Rhos, between the Clwyd and the Conwy, was just the "
   "region in which to oppose any army making for Anglesey.",
   "Pan ymosododd Edwin o Northumbria, mae’r traddodiad yn cofio dewrder Belyn o Lŷn, a ymladdodd ag ef gyda’i deulu neu ei "
   "osgordd ym ‘Mryn Edwin’ yn Rhos ac yn Erethlyn ger Eglwys-fach; Rhos, rhwng Clwyd a Chonwy, oedd yr union ardal i "
   "wrthsefyll unrhyw fyddin a anelai am Fôn.")
_l("bre-lloyd-822", "I", "p. 202",
   "In 822 the Welsh fortress of Degannwy, once the secure stronghold of Maelgwn Gwynedd, was destroyed by the English, and "
   "Powys was overrun.",
   "Yn 822 dinistriwyd caer Gymreig Degannwy, a fu unwaith yn gadarnle diogel Maelgwn Gwynedd, gan y Saeson, a goresgynnwyd "
   "Powys.")
_l("bre-lloyd-caradog", "I", "p. 237",
   "Harl. MS. 3859 names a King Caradog of Gwynedd slain by the English in 798, and gives the pedigree of Hywel ap Caradog, "
   "which goes back to Cynlas, ‘no doubt the Cuneglasus of Gildas’, cousin of Maelgwn Gwynedd and great-grandson of "
   "Cunedda; Lloyd suggests it was the royal line of Arfon, Llŷn and Arllechwedd until the early ninth century.",
   "Mae Llsgr. Harl. 3859 yn enwi Caradog, brenin Gwynedd, a laddwyd gan y Saeson yn 798, ac yn rhoi ach Hywel ap Caradog, "
   "sy’n mynd yn ôl at Gynlas, ‘Cuneglasus Gildas yn ddiau’, cefnder Maelgwn Gwynedd a gor-ŵyr Cunedda; awgryma Lloyd mai "
   "dyna linach frenhinol Arfon, Llŷn ac Arllechwedd hyd ddechrau’r nawfed ganrif.")
_l("bre-lloyd-rhos", "I", "pp. 239–240",
   "The four cantrefs of the Middle Country (Y Berfeddwlad) were Rhos, Rhufoniog, Dyffryn Clwyd and Tegeingl; Rhos was "
   "bounded by the Clwyd, the Elwy, the Conwy and the sea, took in the Creuddyn peninsula, and may take its name from Eglwys "
   "Rhos; Degannwy was its chief royal manor; its churches included Abergele, once a mother church, and ‘Llandrillo or "
   "Dinerth, a church of similar standing’; no list survives of the princes of Rhos before the district was taken into "
   "Gwynedd.",
   "Pedwar cantref y Berfeddwlad oedd Rhos, Rhufoniog, Dyffryn Clwyd a Thegeingl; ffiniau Rhos oedd Clwyd, Elwy, Conwy a’r "
   "môr, roedd gorynys Creuddyn ynddo, ac efallai mai o Eglwys Rhos y daw ei enw; Degannwy oedd ei brif faenor frenhinol; "
   "ymhlith ei eglwysi roedd Abergele, a fu’n fam-eglwys, a ‘Llandrillo neu Ddinerth, eglwys o statws tebyg’; ni chadwyd "
   "rhestr o dywysogion Rhos cyn i’r ardal gael ei llyncu i Wynedd.")
_l("bre-lloyd-1137", "II", "p. 469 and note 26",
   "On his deathbed in 1137 Gruffudd ap Cynan left sums of money for his soul to many notable churches; the list includes "
   "Dublin, Chester, St Davids, Bangor, Holyhead, Penmon, Clynnog, Bardsey, Meifod, Llanarmon and ‘Dineirth (Llandrillo in "
   "Rhos)’, most of them ancient mother churches with a clas.",
   "Ar ei wely angau yn 1137 gadawodd Gruffudd ap Cynan arian er lles ei enaid i lawer o eglwysi nodedig; mae’r rhestr yn "
   "cynnwys Dulyn, Caer, Tyddewi, Bangor, Caergybi, Penmon, Clynnog, Enlli, Meifod, Llanarmon a ‘Dineirth (Llandrillo yn "
   "Rhos)’, y rhan fwyaf ohonynt yn hen fam-eglwysi â chlas.")
_l("bre-lloyd-ednyfed", "II", "pp. 684–685",
   "Ednyfed Fychan succeeded Gwyn ab Ednywain about 1215 as distain or seneschal and took first place among Llywelyn’s "
   "counsellors and envoys until his death in 1246, serving two lords of Aberffraw; his wife Gwenllian, daughter of the Lord "
   "Rhys, died in 1236; he had estates at Rhos Fyneich near Colwyn Bay (Llywelyn confirmed his purchase of ‘Ros Veneych’ at "
   "Ystrad near Denbigh on 1 May 1230), at Llansadwrn and Llanrhystud; from him sprang the House of Tudor, so that his stock "
   "might say ‘Not we from kings, but kings from us’.",
   "Olynodd Ednyfed Fychan Wyn ab Ednywain tua 1215 yn ddistain a chafodd y lle blaenaf ymhlith cynghorwyr a negeswyr "
   "Llywelyn hyd ei farw yn 1246, gan wasanaethu dau arglwydd Aberffraw; bu farw ei wraig Gwenllian, merch yr Arglwydd Rhys, "
   "yn 1236; roedd ganddo stadau yn Rhos Fyneich ger Bae Colwyn (cadarnhaodd Llywelyn ei bryniant o ‘Ros Veneych’ yn Ystrad "
   "ger Dinbych ar 1 Mai 1230), yn Llansadwrn ac yn Llanrhystud; ohono ef y daeth Tŷ Tudur, fel y gallai ei hil ddweud ‘Nid "
   "ni o frenhinoedd, ond brenhinoedd ohonom ni’.")

_G_BY = ("Gildas, edited and translated by Hugh Williams (Cymmrodorion Record Series, 1899); Internet Archive",
         "Gildas, golygwyd a chyfieithwyd gan Hugh Williams (Cyfres Gofnodion y Cymmrodorion, 1899); Internet Archive")
_G_URL = "https://archive.org/details/gildaedeexcidiob00gilduoft"
CITES["bre-gildas-32"] = src(
    "Gildas, De Excidio, ch. 32", "Gildas, De Excidio, pen. 32",
    "De Excidio Britanniae (The Ruin of Britain), chapter 32, Latin text and translation, pp. 72–75", _G_BY[0], _G_BY[1],
    "Gildas addresses Cuneglasus: ‘from the years of thy youth, thou bear, rider of many, and driver of a chariot belonging to "
    "a bear’s den’ (Latin ‘aurigaque currus receptaculi ursi’), ‘despiser of God and contemner of His decree’; he asks why "
    "the king makes war ‘against men, thine own countrymen, to wit, by arms special to thyself’, and urges him to change his "
    "life so that the saints may pray for him.",
    "Mae Gildas yn cyfarch Cuneglasus: ‘o flynyddoedd dy ieuenctid, ti arth, marchog llawer, a gyrrwr cerbyd yn perthyn i "
    "ffau’r arth’ (Lladin ‘aurigaque currus receptaculi ursi’); mae’n gofyn pam y mae’r brenin yn rhyfela ‘yn erbyn dynion, "
    "dy gyd-wladwyr, ag arfau sy’n eiddo i ti dy hun’, ac yn ei annog i newid ei fywyd fel y gweddïai’r saint drosto.",
    url=_G_URL)
CITES["bre-gildas-williams"] = src(
    "Williams, notes to Gildas", "Williams, nodiadau ar Gildas",
    "De Excidio Britanniae, notes to chapter 32, pp. 72–75", _G_BY[0], _G_BY[1],
    "Williams notes that the first part of the name Cune-glasus (older Cuno-glasus) may mean ‘high or noble’ (as in cun, a "
    "summit) or come from cu, a dog, and thinks Gildas ‘must have fallen into a mistake, in the heat of his desire to fasten "
    "an ugly nickname upon Cuneglasus’; later forms are Cunglas, Conglas, and in the Genealogies Cinglas: ‘Cinglas map Eugein "
    "dant gwin, map Enniaun girt, map Cuneda’, so that Cinglas and Mailcun (Maelgwn) were both grandsons of Einion and "
    "great-grandsons of Cunedda, and their kingdoms were probably neighbours; the chariot ‘describes, probably, well-known "
    "habits of this prince; he drives a chariot’, and Gildas calls it the appanage of a bear’s den, ‘his place of retreat’; "
    "an attempt had been made to connect the bear (ursus) with arth in the Welsh name Arthur.",
    "Noda Williams y gall rhan gyntaf yr enw Cune-glasus (Cuno-glasus gynt) olygu ‘uchel neu fonheddig’ (fel cun, copa) neu "
    "ddod o ci, ac mae’n credu bod Gildas ‘wedi syrthio i gamgymeriad’ yn ei frys i roi llysenw hyll ar y brenin; ffurfiau "
    "diweddarach yw Cunglas, Conglas, ac yn yr Achau Cinglas: ‘Cinglas map Eugein dant gwin, map Enniaun girt, map Cuneda’, "
    "fel bod Cinglas a Mailcun (Maelgwn) ill dau yn wyrion i Einion ac yn or-wyrion i Gunedda, a’u teyrnasoedd yn gymdogion "
    "yn ôl pob tebyg; mae’r cerbyd ‘yn disgrifio, mae’n debyg, arferion adnabyddus y tywysog hwn; mae’n gyrru cerbyd’, a "
    "geilw Gildas ef yn eiddo i ffau’r arth, ‘ei loches’; ceisiwyd cysylltu’r arth (ursus) ag arth yn yr enw Arthur.",
    url=_G_URL)
CITES["bre-dwb-ednyfed"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "EDNYFED FYCHAN (EDNYFED ap CYNWRIG) and his descendants, noble family of Gwynedd",
    "Glyn Roberts, Dictionary of Welsh Biography (National Library of Wales)", "Glyn Roberts, Y Bywgraffiadur Cymreig (Llyfrgell Genedlaethol Cymru)",
    "Ednyfed ap Cynwrig (died 1246), claiming descent from Marchudd, belonged to a group of kindreds long settled in Rhos "
    "and Rhufoniog; as seneschal of Gwynedd c. 1215–1246 he was rewarded by Llywelyn the Great with bond vills, and all the "
    "descendants of his grandfather Iorwerth ap Gwrgan were granted their lands free of all dues but military service in "
    "war (the tenure of ‘Wyrion Eden’); his sons Goronwy (died 1268) and Tudur (died 1278) were seneschals to Llywelyn ap "
    "Gruffudd, and Hywel was bishop of St Asaph 1240–1247; from Goronwy came the Tudors of Penmynydd, and Maredudd ap Tudur "
    "was father of Owain Tudur and great-grandfather of Henry VII; his wives were Tangwystl daughter of Llywarch ap Brân and "
    "Gwenllian daughter of the Lord Rhys.",
    "Roedd Ednyfed ap Cynwrig (bu farw 1246), a hawliai ei fod yn disgyn o Farchudd, yn perthyn i grŵp o dylwythau a fu’n "
    "byw yn hir yn Rhos a Rhufoniog; fel distain Gwynedd tua 1215–1246 fe’i gwobrwywyd gan Lywelyn Fawr â threfi caeth, a "
    "chafodd holl ddisgynyddion ei daid Iorwerth ap Gwrgan ddal eu tir yn rhydd o bob dyled ond gwasanaeth milwrol adeg "
    "rhyfel (daliadaeth ‘Wyrion Eden’); bu ei feibion Goronwy (bu farw 1268) a Thudur (bu farw 1278) yn ddisteiniaid i "
    "Lywelyn ap Gruffudd, a Hywel yn esgob Llanelwy 1240–1247; o Oronwy y daeth Tuduriaid Penmynydd, ac roedd Maredudd ap "
    "Tudur yn dad i Owain Tudur ac yn hen daid i Harri VII; ei wragedd oedd Tangwystl ferch Llywarch ap Brân a Gwenllian "
    "ferch yr Arglwydd Rhys.",
    url="https://biography.wales/article/s-EDNY-FYC-1246")
CITES["bre-lewis-llandrillo"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "A Topographical Dictionary of Wales (1849): Llandrillo-yn-Rhôs",
    "Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online",
    "The church of St Trillo stands on a rock of limestone; its east window shows the head of Marchudd, founder of one of the "
    "fifteen noble tribes of North Wales, with the arms of Ednyfed Fychan above; Ednyfed had a licence from the pope to build "
    "a chapel, of which two old arches remain in the north wall; a quarter of a mile south of the church is ‘a strongly "
    "fortified hill, called Bryn Euryn’, at the foot of which are the ruins of a large building built by Ednyfed as a home "
    "for himself and his descendants; it was burned in 1409 in the time of Owain Glyndŵr, restored, and lived in by "
    "descendants of Sir Tudur ab Ednyfed until the reign of Charles II, who paid towards the tower and south aisle of the "
    "church; on the shore stands the little chapel of St Trillo over a well; Bryndinerth was a gentleman’s seat in the parish.",
    "Saif eglwys Sant Trillo ar graig galch; yn ei ffenestr ddwyreiniol mae pen Marchudd, sylfaenydd un o bymtheg llwyth "
    "bonheddig Gwynedd, ac arfau Ednyfed Fychan uwch ei ben; cafodd Ednyfed drwydded gan y pab i godi capel, a erys dau hen "
    "fwa ohono yn y mur gogleddol; chwarter milltir i’r de o’r eglwys mae ‘bryn caerog cryf, o’r enw Bryn Euryn’, ac wrth ei "
    "droed adfeilion adeilad mawr a gododd Ednyfed yn gartref iddo’i hun a’i ddisgynyddion; llosgwyd ef yn 1409 yn amser "
    "Owain Glyndŵr, fe’i hadferwyd, a bu disgynyddion Syr Tudur ab Ednyfed yn byw ynddo hyd deyrnasiad Siarl II, gan dalu "
    "tuag at dŵr ac ystlys ddeheuol yr eglwys; ar y lan saif capel bach Sant Trillo dros ffynnon; roedd Bryndinerth yn un o "
    "blastai’r plwyf.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp536-559")
CITES["bre-cpat-llandrillo"] = src(
    "CPAT, Llandrillo-yn-Rhos", "CPAT, Llandrillo-yn-Rhos",
    "Historic Settlement Survey, eastern Conwy (2014): Llandrillo-yn-Rhos",
    "Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys",
    "The old core of Llandrillo-yn-Rhos is built round a limestone spur running out from the more prominent hill of Bryn "
    "Euryn; the place had a secular name, Dinerth or Dineirth, found as Dynardh in 1270 and Dynerth’ in 1291, and the church "
    "is called Dinerth in the Norwich taxation of 1254; it was the mother church of one of the most ancient and extensive "
    "parochiae in North Wales; a tradition, doubted by Archdeacon Thomas, held that the first church stood in part of Dinerth "
    "later drowned by the sea; St Trillo’s church is double-naved, with a 13th-century font; Llys Euryn, at the north end of "
    "Bryn Euryn, is the ruin of an elaborate winged hall-house of the 15th century, altered in the 16th, in decline in the "
    "17th and partly pulled down in the 18th; Ednyfed Fychan is said to have had a court here in the 13th century; the word "
    "llys was added only in the 19th century, the place before that being called Bryn Euryn; ‘Bryn Euryn itself may have "
    "been fortified in the 5th or 6th century AD, a stronghold in the cantref of Rhos and a centre of power and status.’",
    "Mae hen graidd Llandrillo-yn-Rhos wedi’i adeiladu o gwmpas trwyn calchfaen sy’n ymestyn o fryn amlycach Bryn Euryn; "
    "roedd gan y lle enw seciwlar, Dinerth neu Ddineirth, a geir fel Dynardh yn 1270 a Dynerth’ yn 1291, a gelwir yr eglwys "
    "yn Ddinerth yn nhrethiad Norwich 1254; hi oedd mam-eglwys un o blwyfi hynaf ac ehangaf gogledd Cymru; yn ôl traddodiad, "
    "a amheuwyd gan yr Archddiacon Thomas, safai’r eglwys gyntaf mewn rhan o Ddinerth a foddwyd wedyn gan y môr; mae gan "
    "eglwys Sant Trillo ddau gorff, a bedyddfaen o’r 13eg ganrif; Llys Euryn, ym mhen gogleddol Bryn Euryn, yw adfail neuadd-dŷ "
    "adeiniog cywrain o’r 15fed ganrif, a newidiwyd yn yr 16eg, a ddirywiodd yn yr 17eg ac a dynnwyd i lawr yn rhannol yn y "
    "18fed; dywedir bod gan Ednyfed Fychan lys yma yn y 13eg ganrif; dim ond yn y 19eg ganrif yr ychwanegwyd y gair llys, a "
    "Bryn Euryn oedd enw’r lle cyn hynny; ‘efallai i Fryn Euryn ei hun gael ei gadarnhau yn y 5ed neu’r 6ed ganrif OC, yn "
    "gadarnle yng nghantref Rhos ac yn ganolfan grym a statws.’",
    url="https://heneb.org.uk/archive/cpat/ycom/conwy/llandrilloynrhos.pdf")
CITES["bre-conwy-leaflet"] = src(
    "Conwy Countryside Service", "Gwasanaeth Cefn Gwlad Conwy",
    "Bryn Euryn Local Nature Reserve (bilingual leaflet)",
    "Conwy County Borough Council", "Cyngor Bwrdeistref Sirol Conwy",
    "The Summit Trail, about a mile long, passes the ruined mansion of Llys Euryn, ‘once celebrated in bardic verse’, and "
    "climbs to the sixth-century hillfort on the summit with its panoramic views; the summit was used by the RAF in the war; "
    "two hundred years ago the hill stood in open country with small hamlets at Mochdre, Rhos, Llysfaen and Colwyn, but is "
    "now an island among houses; the summit was clear of scrub in 1948 and is now covered in blackthorn; the grassland is a "
    "Site of Special Scientific Interest and the whole hill a Local Nature Reserve; a painting is captioned ‘Dineirth – the "
    "fort as it may have looked in the sixth century’; a Woodland Trail of about 1.5 miles also starts from the car park.",
    "Mae Llwybr y Copa, tua milltir o hyd, yn mynd heibio i adfeilion plasty Llys Euryn, ‘llys a fu unwaith yn destun cerddi "
    "beirdd’, ac yn dringo i’r fryngaer o’r chweched ganrif ar y copa a’i golygfeydd panoramig; defnyddiwyd y copa gan yr "
    "Awyrlu yn ystod y rhyfel; ddau gan mlynedd yn ôl roedd y bryn yng nghanol cefn gwlad gyda phentrefannau bach ym Mochdre, "
    "Rhos, Llysfaen a Cholwyn, ond erbyn hyn mae’n ynys ymysg tai; roedd y copa’n glir o brysgwydd yn 1948 ond mae’n awr dan "
    "ddrain duon; mae’r tir glas yn Safle o Ddiddordeb Gwyddonol Arbennig a’r bryn cyfan yn Warchodfa Natur Leol; mae llun "
    "dan y pennawd ‘Dineirth – y gaer fel yr oedd, o bosib, yn y chweched ganrif’; mae Llwybr y Goedwig, tua milltir a hanner, "
    "hefyd yn cychwyn o’r maes parcio.",
    url="https://www.conwy.gov.uk/cy/Resident/Leisure-sport-and-health/Coast-and-Countryside/Assets/documents/Bryn-Eruryn.pdf")
CITES["bre-conwy-web"] = src(
    "Conwy County Borough Council", "Cyngor Bwrdeistref Sirol Conwy", "Bryn Euryn Local Nature Reserve",
    "Conwy County Borough Council website", "Gwefan Cyngor Bwrdeistref Sirol Conwy",
    "Bryn Euryn is a prominent limestone hill overlooking Rhos-on-Sea, a mixture of grassland and woodland, part of it a Site "
    "of Special Scientific Interest; it has Llys Euryn, ‘a house dating from the 15th century’, and ‘a hilltop fort from the "
    "6th century’, linked by the Summit Trail; there is a waymarked circular walk through the woods.",
    "Mae Bryn Euryn yn fryn calchfaen amlwg uwchben Llandrillo-yn-Rhos, yn gymysgedd o dir glas a choetir, a rhan ohono’n "
    "Safle o Ddiddordeb Gwyddonol Arbennig; arno mae Llys Euryn, ‘tŷ o’r 15fed ganrif’, a ‘chaer ar gopa’r bryn o’r 6ed "
    "ganrif’, wedi’u cysylltu gan Lwybr y Copa; mae llwybr cylch wedi’i arwyddo drwy’r coed.",
    url="https://www.conwy.gov.uk/en/Resident/Leisure-sport-and-health/Coast-and-Countryside/Nature-Reserves/Woodland-Nature-Reserves/Bryn-Euryn-Local-Nature-Reserve.aspx")
CITES["bre-cadw-llys"] = src(
    "Cadw listing, Llys Euryn", "Rhestriad Cadw, Llys Euryn",
    "Remains of Llys Euryn, Rhos-on-Sea (listed building 147, Grade II, listed 21 June 1950)",
    "Cadw listing text, read on British Listed Buildings", "Testun rhestru Cadw, ar British Listed Buildings",
    "The fragmentary remains of a manor house which was the home of the Conways until the later 17th century; late 15th or "
    "early 16th century, replacing the 13th-century palace of Ednyfed Fychan; the outside walls of three ranges round a "
    "courtyard survive, with footings of a probable fourth; the outer wings have narrow splayed windows; the west range has "
    "a fireplace and chimney, and both wings have garderobe towers in their gables next to the cross range, which has a "
    "central shallow-arched fireplace with a tall chimney; at SH 832 802.",
    "Gweddillion darniog maenordy a fu’n gartref i’r Conwyaid hyd ddiwedd yr 17eg ganrif; diwedd y 15fed neu ddechrau’r "
    "16eg ganrif, yn lle palas Ednyfed Fychan o’r 13eg ganrif; erys muriau allanol tair rhes o gwmpas cwrt, a sylfeini "
    "pedwaredd yn ôl pob tebyg; mae ffenestri cul ar oledd yn yr adenydd allanol; mae lle tân a simnai yn y rhes orllewinol, "
    "a thŵr geudy yn nhalcen y ddwy adain wrth y rhes groes, sydd â lle tân bwaog isel a simnai uchel yn ei chanol; yn SH 832 802.",
    url="https://britishlistedbuildings.co.uk/300000147-remains-of-llys-euryn-rhos-on-sea")
CITES["bre-gatehouse"] = src(
    "Gatehouse gazetteer", "Gatehouse gazetteer", "Llys Euryn",
    "Philip Davis, The Gatehouse gazetteer of medieval fortified sites", "Philip Davis, The Gatehouse gazetteer o safleoedd caerog canoloesol",
    "The standing ruins are mostly of the Tudor period, late 15th to 16th century, with a doorway of probable 14th-century "
    "date, replacing a 13th-century house of Ednyfed Fychan, which may have been a castle, possibly at the nearby hill fort "
    "of Bryn Euryn; some sources link the site with a palace of Maelgwn Gwynedd; home of the Conway family until the later "
    "17th century, then largely pulled down in the first half of the 18th; excavated by Norman Tucker in 1949–50, surveyed "
    "by the Gwynedd Archaeological Trust in 1997 and excavated in 1998, then consolidated; SH 83298 80224.",
    "Adfeilion o gyfnod y Tuduriaid yw’r rhan fwyaf o’r hyn sy’n sefyll, diwedd y 15fed i’r 16eg ganrif, gyda drws o’r 14eg "
    "ganrif yn ôl pob tebyg, yn lle tŷ Ednyfed Fychan o’r 13eg ganrif, a allai fod yn gastell, efallai ar fryngaer gyfagos "
    "Bryn Euryn; mae rhai ffynonellau’n cysylltu’r safle â phalas Maelgwn Gwynedd; cartref teulu Conwy hyd ddiwedd yr 17eg "
    "ganrif, ac yna fe’i tynnwyd i lawr i raddau helaeth yn hanner cyntaf y 18fed; cloddiwyd gan Norman Tucker yn 1949–50, "
    "arolygwyd gan Ymddiriedolaeth Archaeolegol Gwynedd yn 1997 a chloddiwyd yn 1998, ac yna fe’i cadarnhawyd; SH 83298 80224.",
    url="https://gatehouse-gazetteer.info/Welshsites/1164.html")


LONG["bryn-euryn"] = dict(
    en=[
        "Above the seaside houses of Rhos-on-Sea, between Colwyn Bay and the Little Orme, rises a green limestone hill crowned "
        "with blackthorn. From its top you can see the whole coast of Rhos, the mountains of Eryri to the west and the hills "
        "of the Vale of Clwyd to the east. This is Bryn Euryn. On its summit stood Din Eirth, the ‘fortress of the bear’, which "
        "is held to have been the stronghold of Cynlas, king of Rhos in the sixth century, cousin of the great Maelgwn "
        "Gwynedd.[[cite:bre-cpat-llandrillo,bre-conwy-leaflet,bre-lloyd-cynlas]] At its foot stand the walls of Llys Euryn, "
        "the house linked with Ednyfed Fychan, the chief minister of Llywelyn the Great, whose family gave England its Tudor "
        "kings.[[cite:bre-lewis-llandrillo,bre-cadw-llys]] Few hills in Wales hold so much royal history in so small a space.",
        "|| The fort | Din Eirth or Dinerth, ‘the fort of the bear’, thought to have been fortified in the 5th or 6th century[[cite:bre-cpat-llandrillo,bre-conwy-leaflet]]",
        "|| The king | Cynlas son of Owain Ddantgwyn, great-grandson of Cunedda[[cite:bre-lloyd-cynlas,bre-gildas-williams]]",
        "|| The house | Llys Euryn, built where Ednyfed Fychan’s court is said to have stood[[cite:bre-cadw-llys,bre-lewis-llandrillo]]",
        "|| Today | A Local Nature Reserve with a summit trail of about a mile[[cite:bre-conwy-leaflet]]",
        "## The Land of Rhos",
        "In the age of the princes, north Wales east of the River Conwy was called the Middle Country, Y Berfeddwlad. It was "
        "made up of four cantrefs: Rhos, Rhufoniog, Dyffryn Clwyd and Tegeingl. Rhos was the most westerly. Its borders were "
        "the River Clwyd, the River Elwy, the River Conwy and the sea, and it took in the Creuddyn peninsula with the Great "
        "Orme and the rock of Deganwy.[[cite:bre-lloyd-rhos]] It was rich land, with good soil on limestone and a long coast "
        "for fishing.",
        "Rhos had its own kings before it became part of Gwynedd. No list of them has come down to us, and the old chronicles "
        "say little about them.[[cite:bre-lloyd-rhos]] But one king of Rhos stands out clearly from the shadows of the sixth "
        "century, because a monk named Gildas wrote to him. His name was Cynlas, and Bryn Euryn is held to have been his "
        "fortress.[[cite:bre-cpat-llandrillo,bre-lloyd-cynlas]]",
        "Rhos was a gateway. Any army marching along the coast from Chester towards Anglesey had to cross it. When Edwin of "
        "Northumbria invaded in the seventh century, tradition remembers how Belyn of Llŷn and his warband stood against him "
        "at ‘Bryn Edwin’ in Rhos and at Erethlyn near Eglwysfach. As J. E. Lloyd put it, Rhos ‘was just the region in which "
        "to oppose the progress of any expedition making its way to Anglesey’.[[cite:bre-lloyd-belyn]] A king who held the "
        "high ground at Bryn Euryn could watch the whole of that road.",
        "-> place-deganwy.html | Deganwy, the court of Maelgwn in Rhos",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, the great king of the sixth century",
        "## Cynlas, King of Rhos",
        "Cynlas came from the greatest family in north Wales. The old pedigrees, written down in a manuscript now in the "
        "British Library, call him ‘Cinglas map Eugein dant gwin, map Enniaun girt, map Cuneda’: Cynlas son of Owain "
        "Ddantgwyn (Owain White-tooth), son of Einion Yrth, son of Cunedda.[[cite:bre-gildas-williams]] Cunedda was the "
        "founder of the royal house of Gwynedd. So Cynlas was his great-grandson, and a first cousin of Maelgwn Gwynedd, "
        "the most powerful king in Britain in his day.[[cite:bre-lloyd-cynlas,bre-lloyd-caradog]]",
        "His family were builders of churches as well as kingdoms. Two of his brothers are remembered as saints. Einion "
        "founded the church of Llanengan in Llŷn, and Seiriol founded the church and monastery at Penmon in "
        "Anglesey.[[cite:bre-lloyd-cynlas]] Seiriol’s island, Ynys Seiriol, still carries his name off the eastern tip of "
        "Anglesey, within sight of Bryn Euryn across the bay.",
        "His line lasted. Lloyd traced the pedigree of a later king, Hywel ap Caradog, back to Cynlas. Hywel’s father "
        "Caradog was king of Gwynedd and was killed fighting the English in 798, and the family seems to have ruled in Arfon, "
        "Llŷn and Arllechwedd into the ninth century.[[cite:bre-lloyd-caradog]] For more than two hundred years after "
        "Cynlas, his descendants were still kings.",
        "-> person-cunedda.html | Cunedda, founder of the royal house of Gwynedd",
        "-> person-seiriol.html | Saint Seiriol of Penmon, brother of Cynlas",
        "-> person-einion-frenin.html | Saint Einion Frenin of Llanengan, brother of Cynlas",
        "## What Gildas Tells Us",
        "Around the middle of the sixth century Gildas, a learned monk of the Britons, wrote a long letter called The Ruin of "
        "Britain. In it he called on five kings of his day to change their ways, among them Vortipor of Dyfed, Maelgwn, and "
        "Cynlas, whom he wrote in Latin as Cuneglasus.[[cite:bre-gildas-32,bre-lloyd-cynlas]] "
        "Gildas was a preacher, and a stern one, and he wrote to rebuke, not to praise. Yet his words, read the other way, "
        "show us a strong and active king.",
        "Gildas speaks to Cynlas as a man who had led since ‘the years of thy youth’. He calls him the ‘driver of a chariot "
        "belonging to a bear’s den’.[[cite:bre-gildas-32]] Hugh Williams, who edited Gildas for the Honourable Society of "
        "Cymmrodorion, thought this ‘describes, probably, well-known habits of this prince; he drives a chariot’, and that "
        "the bear’s den was ‘his place of retreat’, his stronghold.[[cite:bre-gildas-williams]] Here, in a single line, is "
        "a king of Rhos riding to war in a chariot from his fortress on the hill, in the old way of the Britons.",
        "Gildas also tells us that Cynlas fought ‘by arms special to thyself’: he had his own warriors and his own weapons, "
        "and he used them.[[cite:bre-gildas-32]] In the sixth century, when the kingdoms of the Britons were being made and "
        "unmade, that was what a king had to be. Gildas wanted him to make peace with the Church, and urged him to change "
        "his life so that holy men would pray for him. He never says that Cynlas was weak, or that his kingdom was poor.",
        "Even the bear may be a compliment. Gildas played on the king’s name to mock him, and Williams believed he ‘must have "
        "fallen into a mistake, in the heat of his desire to fasten an ugly nickname upon Cuneglasus’. The first part of the "
        "name, Williams noted, may come from a word meaning high or noble.[[cite:bre-gildas-williams]] As for the bear, Williams "
        "recorded that scholars had tried to link it with arth, the Cymraeg (Welsh) word for a bear that is heard in the name "
        "Arthur.[[cite:bre-gildas-williams]] To the Cymry, a bear was a beast of strength, and a king who lived in the "
        "fortress of the bear had nothing to be ashamed of.",
        "-> person-gildas.html | Gildas, the monk who wrote The Ruin of Britain",
        "## Din Eirth: The Fortress of the Bear",
        "Where was the bear’s den? Lloyd, writing in 1911, said there was ‘nowhere any indication of the seat of his power’, "
        "though it lay in north Wales.[[cite:bre-lloyd-cynlas]] The answer lies in an old name. The parish at the foot of "
        "Bryn Euryn, now Llandrillo-yn-Rhos, had another name in the Middle Ages: Dinerth or Dineirth. It is written "
        "‘Dynardh’ in 1270 and ‘Dynerth’ in 1291, and the church itself was called Dinerth in the great church taxation of "
        "1254.[[cite:bre-cpat-llandrillo]] Din means a fort; arth is a bear and eirth is bears. Dineirth is the fort of the "
        "bear, the very ‘bear’s den’ of Gildas.",
        "The archaeologists of Clwyd-Powys Archaeological Trust write that Bryn Euryn ‘may have been fortified in the 5th or "
        "6th century AD, a stronghold in the cantref of Rhos and a centre of power and status’.[[cite:bre-cpat-llandrillo]] "
        "Conwy Council describes the fort on the summit as a hillfort ‘from the 6th century’, and on its leaflet for walkers "
        "has drawn ‘Dineirth – the fort as it may have looked in the sixth century’.[[cite:bre-conwy-web,bre-conwy-leaflet]] "
        "That is the age of Cynlas and Maelgwn.",
        "The hill suits a king. It is a steep mass of limestone standing alone above the coastal plain, with wide views in every "
        "direction. A wall round the summit would have made it hard to take, and from "
        "the top the watchmen could see ships on the bay and armies on the coast road long before they arrived. Below lay "
        "good farmland and the sea, enough to feed a royal household and a warband.",
        "Bryn Euryn and Deganwy stand only about three miles apart, with the Little Orme and the Creuddyn peninsula between them. "
        "Deganwy was Maelgwn’s ‘court of Rhos’, where by the old saying ‘Hir hun Faelgwn yn Llys Rhos’ (the long sleep of "
        "Maelgwn in the court of Rhos) the great king died.[[cite:bre-lloyd-maelgwn]] The two cousins, Maelgwn and Cynlas, "
        "held their fortresses within a morning’s ride of each other. When the English destroyed Deganwy in 822, Rhos lost "
        "its chief stronghold.[[cite:bre-lloyd-822]] But the old fort on Bryn Euryn had already given its name to the land "
        "around it, and that name lasted for another eight hundred years.",
        "-> place-orme.html | The Great Orme, across the bay from Bryn Euryn",
        "## The Mother Church of Dinerth",
        "Below the fort grew one of the great churches of the north. The church of Llandrillo, or Dinerth, was the mother "
        "church of one of the most ancient and extensive parishes in north Wales.[[cite:bre-cpat-llandrillo]] Lloyd counted "
        "it, with Abergele, among the chief churches of Rhos, ‘a church of similar standing’.[[cite:bre-lloyd-rhos]] It is "
        "dedicated to Saint Trillo, and the curved line of its old churchyard may point to a very early religious site.[[cite:bre-cpat-llandrillo]]",
        "Its standing was recognised by the greatest king of Gwynedd in the twelfth century. When Gruffudd ap Cynan lay "
        "dying in 1137, he left money for his soul to the most famous churches he knew: Dublin, where he had worshipped as a "
        "boy, Chester, St Davids, Bangor, Holyhead, Penmon, Clynnog, Bardsey, Meifod, and ‘Dineirth (Llandrillo in Rhos)’. "
        "Most of these, as Lloyd noted, were ancient mother churches with a clas, a community of clergy.[[cite:bre-lloyd-1137]] "
        "The church at the foot of the bear’s hill stood in that company.",
        "An old story says that the first church stood in part of the township of Dinerth that was later swallowed by the "
        "sea.[[cite:bre-cpat-llandrillo]] On the shore, a mile from the church, there is still a tiny chapel of Saint "
        "Trillo, built over a well, where prayers were said for the fish weir beside it.[[cite:bre-lewis-llandrillo]]",
        "-> person-trillo.html | Saint Trillo, saint of the two Llandrillos",
        "## Ednyfed Fychan Comes to Rhos",
        "Six hundred years after Cynlas, Rhos produced another great man. Ednyfed Fychan belonged to a group of families who "
        "had lived in Rhos and Rhufoniog for generations and who traced their descent from Marchudd, the founder of one of "
        "the noble tribes of Gwynedd.[[cite:bre-dwb-ednyfed,bre-lewis-llandrillo]] About 1215 he became distain, or "
        "seneschal, of Gwynedd: the chief minister of Llywelyn the Great.[[cite:bre-lloyd-ednyfed]]",
        "For more than thirty years Ednyfed was the prince’s right hand. He first appears in the records at the Peace of Worcester in 1218, "
        "he witnessed Llywelyn’s agreements with the Earl of Chester, and from 1229 he was constantly at work on the "
        "prince’s business. Lloyd wrote that ‘it cannot be doubted that the part he played in shaping the policy of Gwynedd "
        "was substantial’.[[cite:bre-lloyd-ednyfed]] He served two lords of Aberffraw, Llywelyn and his son Dafydd, until "
        "his death in 1246.[[cite:bre-lloyd-ednyfed,bre-dwb-ednyfed]]",
        "Llywelyn rewarded him well. Ednyfed received lands in Anglesey, Nant Conwy, Arllechwedd and Creuddyn, and all the "
        "descendants of his grandfather were given the right to hold their lands free of every due except service in war. "
        "This special tenure was remembered for centuries as the tenure of ‘Wyrion Eden’, the grandsons of "
        "Ednyfed.[[cite:bre-dwb-ednyfed]]",
        "Ednyfed also bought land close to Bryn Euryn. On 1 May 1230, at Ystrad near Denbigh, Llywelyn confirmed the "
        "purchase by ‘Idneved Vachan Senescallus noster’, ‘our seneschal Ednyfed Fychan’, of ‘Ros Veneych’, Rhos Fyneich "
        "near Colwyn Bay.[[cite:bre-lloyd-ednyfed]] His second wife was Gwenllian, daughter of the Lord Rhys of Deheubarth, "
        "so that in his household the royal blood of north and south Wales met.[[cite:bre-lloyd-ednyfed,bre-dwb-ednyfed]]",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan, seneschal of Gwynedd",
        "-> person-gwenllian-ferch-rhys.html | Gwenllian ferch Rhys, his wife",
        "-> person-llywelyn-fawr.html | Llywelyn the Great, the prince he served",
        "## Llys Euryn, the Seneschal’s Court",
        "At the northern foot of Bryn Euryn stand the ruins of Llys Euryn. Welsh tradition holds that this was where Ednyfed "
        "built a home for himself and his family. Samuel Lewis, writing in the 1840s, said the house was ‘erected as a "
        "residence for himself and his descendants by Ednyved Vychan’, who also had a licence from the pope to build a chapel "
        "near it.[[cite:bre-lewis-llandrillo]] Cadw’s listing of the ruins says the house replaced ‘the C13 palace of Ednyfed "
        "Fychan’.[[cite:bre-cadw-llys]]",
        "The archaeologists are more careful. They point out that no trace of a thirteenth-century building has yet been "
        "found on this spot, and that the name Llys Euryn was only given to the ruins in the nineteenth century; before that "
        "the whole place was simply called Bryn Euryn.[[cite:bre-cpat-llandrillo]] The Gatehouse gazetteer suggests that "
        "Ednyfed’s court may instead have stood on the hill itself, inside the old fort.[[cite:bre-gatehouse]] Either way, "
        "the seneschal of Gwynedd made his home on the hill of the kings of Rhos.",
        "In the church of Llandrillo below, his memory was kept in glass. The east window showed the head of Marchudd, the "
        "founder of his tribe, with the arms of Ednyfed Fychan above it.[[cite:bre-lewis-llandrillo]] Two old arches in the "
        "north wall of the church were said to be all that remained of the chapel Ednyfed built with the pope’s "
        "leave.[[cite:bre-lewis-llandrillo]]",
        "## The Family That Gave England Its Kings",
        "Ednyfed’s sons served the princes as faithfully as he had. Goronwy ab Ednyfed was seneschal to Llywelyn ap "
        "Gruffudd, the last prince, until 1268, and his brother Tudur followed him in the office and stayed loyal to "
        "Llywelyn until his death in 1278. Another son, Hywel, was bishop of St Asaph.[[cite:bre-dwb-ednyfed]] The family "
        "became, in the words of the Dictionary of Welsh Biography, a ‘ministerial aristocracy’ of great wealth, and the "
        "forerunners of the Welsh gentry.[[cite:bre-dwb-ednyfed]]",
        "From Goronwy came the Tudors of Penmynydd in Anglesey. Goronwy’s descendant Maredudd ap Tudur was the father of "
        "Owain Tudur, and Owain’s grandson was Henry VII, Harri Tudur, who won the crown of England at Bosworth in "
        "1485.[[cite:bre-dwb-ednyfed]] Lloyd thought Ednyfed’s family could have used, better than any, the proud motto ‘Not "
        "we from kings, but kings from us’.[[cite:bre-lloyd-ednyfed]] The Tudor kings and queens of England, Henry VIII and "
        "Elizabeth I among them, were the descendants of the seneschal of Gwynedd whose name is tied to this hill.",
        "-> place-penmynydd.html | Penmynydd, home of the Tudors in Anglesey",
        "-> person-owain-tudur.html | Owain Tudur, grandfather of a king",
        "-> person-harri-tudur.html | Harri Tudur, Henry VII",
        "## The House After the Princes",
        "After the conquest of 1282, Ednyfed’s descendants kept their place in Rhos. Lewis writes that the house at Bryn Euryn "
        "was burned in 1409, in the years of the rising of Owain Glyndŵr, and then restored, and that it was lived in by the "
        "descendants of Sir Tudur ab Ednyfed until the reign of Charles II.[[cite:bre-lewis-llandrillo]] They gave money "
        "towards the tower and the south aisle of Llandrillo church, which still stand.[[cite:bre-lewis-llandrillo]] Cadw’s "
        "listing calls it the home of the Conways, who lived here until the later seventeenth century.[[cite:bre-cadw-llys]]",
        "What you see today belongs mostly to that later house. It was an elaborate hall-house with wings, built in the "
        "fifteenth century and altered in the sixteenth.[[cite:bre-cpat-llandrillo]] The walls of three ranges still stand "
        "round a courtyard, with the footings of a fourth. The outer wings have narrow, splayed windows. The west range has "
        "a fireplace and chimney, both wings had garderobe towers (the medieval privies) in their gables, and the cross range "
        "between them has a wide, shallow-arched fireplace under a tall chimney.[[cite:bre-cadw-llys]] One doorway may be "
        "older still, from the fourteenth century.[[cite:bre-gatehouse]]",
        "The house fell into decay in the seventeenth century and was largely pulled down in the first half of the "
        "eighteenth.[[cite:bre-cpat-llandrillo,bre-gatehouse]] Conwy Council’s leaflet calls it a mansion ‘once celebrated "
        "in bardic verse’: the poets of Wales came here to praise its owners, as they did at every great Welsh house.[[cite:bre-conwy-leaflet]] "
        "The ruins were dug by Norman Tucker in 1949 and 1950, surveyed by the Gwynedd Archaeological Trust in 1997, dug "
        "again in 1998, and then made safe.[[cite:bre-gatehouse]] They are a listed building and stand open to "
        "walkers.[[cite:bre-cadw-llys]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## Bryn Euryn Today",
        "Two hundred years ago Bryn Euryn stood in open country, with small hamlets at Mochdre, Rhos, Llysfaen and Colwyn. "
        "Today it is an island of green among the houses of Colwyn Bay and Rhos-on-Sea.[[cite:bre-conwy-leaflet]] Conwy "
        "Council owns the hill and looks after it as a Local Nature Reserve. Its grassland, rich in wild flowers that love "
        "the lime in the soil, is a Site of Special Scientific Interest.[[cite:bre-conwy-leaflet,bre-conwy-web]]",
        "In the Second World War the summit was used by the RAF.[[cite:bre-conwy-leaflet]] In 1948 the top of the hill "
        "was still clear of scrub, but blackthorn has since grown over much of it, so the line of the old fort is now "
        "harder to follow among the bushes.[[cite:bre-conwy-leaflet]]",
        "The best way to see it all is the Summit Trail. It is about a mile long and starts from the car park, passes the "
        "ruins of Llys Euryn, climbs through woodland and grassland to the old fort on the top, and comes back down again. "
        "Some of the slopes are steep and slippery after rain, so wear stout shoes. A longer Woodland Trail of about a mile "
        "and a half goes on through the trees.[[cite:bre-conwy-leaflet,bre-conwy-web]] Boards on the hill tell the story of "
        "the fort and the house.[[cite:bre-conwy-leaflet]]",
        "Stand on the summit and look around. To the west is the Little Orme and the rock of Deganwy, where Maelgwn held his "
        "court. Across the bay is Anglesey and Penmon, where Cynlas’s brother Seiriol prayed. Below you is the church of "
        "Dinerth, which Gruffudd ap Cynan remembered on his deathbed, and the walls of the house of the family that gave "
        "England its Tudor kings. And under your feet is the fortress of the bear, where a king of Rhos once kept his "
        "chariot, his warband and his court.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> place-deganwy.html | Deganwy, Maelgwn’s court of Rhos",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan",
        "-> place-llys-nefyn.html | Llys Nefyn, another royal court of Gwynedd",
        "-> place-penmynydd.html | Penmynydd and the Tudors",
    ],
    cy=[
        "Uwchben tai glan môr Llandrillo-yn-Rhos, rhwng Bae Colwyn a’r Gogarth Bach, mae bryn calchfaen gwyrdd â drain duon "
        "ar ei gopa. O’i ben gwelir holl arfordir Rhos, mynyddoedd Eryri i’r gorllewin a bryniau Dyffryn Clwyd i’r dwyrain. "
        "Dyma Fryn Euryn. Ar ei gopa safai Din Eirth, ‘caer yr arth’, y credir mai cadarnle Cynlas ydoedd, brenin Rhos yn y "
        "chweched ganrif a chefnder i Faelgwn Gwynedd fawr.[[cite:bre-cpat-llandrillo,bre-conwy-leaflet,bre-lloyd-cynlas]] "
        "Wrth ei droed saif muriau Llys Euryn, y tŷ sy’n gysylltiedig ag Ednyfed Fychan, prif weinidog Llywelyn Fawr, y rhoes "
        "ei deulu frenhinoedd y Tuduriaid i Loegr.[[cite:bre-lewis-llandrillo,bre-cadw-llys]] Prin fod bryn arall yng "
        "Nghymru sy’n dal cymaint o hanes brenhinol mewn lle mor fach.",
        "|| Y gaer | Din Eirth neu Ddinerth, ‘caer yr arth’, y credir iddi gael ei chadarnhau yn y 5ed neu’r 6ed ganrif[[cite:bre-cpat-llandrillo,bre-conwy-leaflet]]",
        "|| Y brenin | Cynlas fab Owain Danwyn, gor-ŵyr Cunedda[[cite:bre-lloyd-cynlas,bre-gildas-williams]]",
        "|| Y tŷ | Llys Euryn, a godwyd lle dywedir i lys Ednyfed Fychan sefyll[[cite:bre-cadw-llys,bre-lewis-llandrillo]]",
        "|| Heddiw | Gwarchodfa Natur Leol gyda llwybr i’r copa tua milltir o hyd[[cite:bre-conwy-leaflet]]",
        "## Gwlad Rhos",
        "Yn oes y tywysogion, gelwid gogledd Cymru i’r dwyrain o afon Conwy yn Berfeddwlad. Roedd ynddi bedwar cantref: Rhos, "
        "Rhufoniog, Dyffryn Clwyd a Thegeingl. Rhos oedd y mwyaf gorllewinol. Ei ffiniau oedd afon Clwyd, afon Elwy, afon "
        "Conwy a’r môr, ac roedd gorynys Creuddyn ynddo, gyda’r Gogarth a chraig Degannwy.[[cite:bre-lloyd-rhos]] Tir cyfoethog "
        "ydoedd, â phridd da ar galchfaen ac arfordir hir i bysgota.",
        "Roedd gan Rhos ei brenhinoedd ei hun cyn iddi ddod yn rhan o Wynedd. Ni ddaeth rhestr ohonynt i lawr atom, ac ychydig "
        "a ddywed yr hen gronicl amdanynt.[[cite:bre-lloyd-rhos]] Ond mae un brenin Rhos yn sefyll allan yn glir o gysgodion "
        "y chweched ganrif, am i fynach o’r enw Gildas ysgrifennu ato. Cynlas oedd ei enw, a chredir mai Bryn Euryn oedd ei "
        "gaer.[[cite:bre-cpat-llandrillo,bre-lloyd-cynlas]]",
        "Porth oedd Rhos. Roedd yn rhaid i bob byddin a gerddai ar hyd yr arfordir o Gaer tua Môn ei chroesi. Pan ymosododd "
        "Edwin o Northumbria yn y seithfed ganrif, mae’r traddodiad yn cofio sut y safodd Belyn o Lŷn a’i osgordd yn ei erbyn "
        "ym ‘Mryn Edwin’ yn Rhos ac yn Erethlyn ger Eglwys-fach. Yng ngeiriau J. E. Lloyd, Rhos oedd ‘yr union ardal i "
        "wrthsefyll unrhyw fyddin ar ei ffordd i Fôn’.[[cite:bre-lloyd-belyn]] Gallai brenin a ddaliai’r tir uchel ym Mryn "
        "Euryn wylio’r ffordd honno i gyd.",
        "-> place-deganwy.html | Degannwy, llys Maelgwn yn Rhos",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, brenin mawr y chweched ganrif",
        "## Cynlas, Brenin Rhos",
        "O deulu mwyaf gogledd Cymru y daeth Cynlas. Mae’r hen achau, a ysgrifennwyd mewn llawysgrif sydd heddiw yn y Llyfrgell "
        "Brydeinig, yn ei alw’n ‘Cinglas map Eugein dant gwin, map Enniaun girt, map Cuneda’: Cynlas fab Owain Danwyn, fab "
        "Einion Yrth, fab Cunedda.[[cite:bre-gildas-williams]] Cunedda oedd sylfaenydd tŷ brenhinol Gwynedd. Felly roedd "
        "Cynlas yn or-ŵyr iddo, ac yn gefnder cyfan i Faelgwn Gwynedd, brenin cryfaf Prydain yn ei ddydd.[[cite:bre-lloyd-cynlas,bre-lloyd-caradog]]",
        "Codai ei deulu eglwysi yn ogystal â theyrnasoedd. Cofir dau o’i frodyr fel saint. Sefydlodd Einion eglwys Llanengan "
        "yn Llŷn, a sefydlodd Seiriol yr eglwys a’r fynachlog ym Mhenmon ym Môn.[[cite:bre-lloyd-cynlas]] Mae Ynys Seiriol "
        "yn dal i gario ei enw oddi ar benrhyn dwyreiniol Môn, o fewn golwg i Fryn Euryn ar draws y bae.",
        "Parhaodd ei linach. Olrheiniodd Lloyd ach brenin diweddarach, Hywel ap Caradog, yn ôl at Gynlas. Roedd Caradog, tad "
        "Hywel, yn frenin Gwynedd a lladdwyd ef yn ymladd yn erbyn y Saeson yn 798, ac ymddengys i’r teulu deyrnasu yn Arfon, "
        "Llŷn ac Arllechwedd hyd y nawfed ganrif.[[cite:bre-lloyd-caradog]] Am fwy na dau gan mlynedd ar ôl Cynlas, roedd ei "
        "ddisgynyddion yn frenhinoedd o hyd.",
        "-> person-cunedda.html | Cunedda, sylfaenydd tŷ brenhinol Gwynedd",
        "-> person-seiriol.html | Sant Seiriol o Benmon, brawd Cynlas",
        "-> person-einion-frenin.html | Sant Einion Frenin o Lanengan, brawd Cynlas",
        "## Yr Hyn a Ddywed Gildas",
        "Tua chanol y chweched ganrif ysgrifennodd Gildas, mynach dysgedig o blith y Brythoniaid, lythyr hir o’r enw Dinistr "
        "Prydain. Ynddo galwodd ar bum brenin ei ddydd i newid eu ffyrdd, yn eu plith Gwrthefyr o Ddyfed, Maelgwn, a Chynlas, "
        "a ysgrifennodd yn Lladin fel Cuneglasus.[[cite:bre-gildas-32,bre-lloyd-cynlas]] "
        "Pregethwr oedd Gildas, a phregethwr llym, ac ysgrifennai i geryddu, nid i ganmol. Eto, o ddarllen ei eiriau o’r "
        "ochr arall, maent yn dangos brenin cryf a bywiog.",
        "Mae Gildas yn siarad â Chynlas fel gŵr a fu’n arwain ers ‘blynyddoedd dy ieuenctid’. Geilw ef yn ‘yrrwr cerbyd yn "
        "perthyn i ffau’r arth’.[[cite:bre-gildas-32]] Credai Hugh Williams, a olygodd Gildas i Anrhydeddus Gymdeithas y "
        "Cymmrodorion, fod hyn ‘yn disgrifio, mae’n debyg, arferion adnabyddus y tywysog hwn; mae’n gyrru cerbyd’, ac mai "
        "ffau’r arth oedd ‘ei loches’, ei gadarnle.[[cite:bre-gildas-williams]] Dyma, mewn un llinell, frenin Rhos yn mynd i "
        "ryfel mewn cerbyd o’i gaer ar y bryn, yn hen ddull y Brythoniaid.",
        "Dywed Gildas hefyd fod Cynlas yn ymladd ‘ag arfau sy’n eiddo i ti dy hun’: roedd ganddo ei ryfelwyr a’i arfau ei "
        "hun, ac fe’u defnyddiai.[[cite:bre-gildas-32]] Yn y chweched ganrif, pan oedd teyrnasoedd y Brythoniaid yn cael eu "
        "gwneud a’u dadwneud, dyna’r hyn yr oedd rhaid i frenin fod. Roedd Gildas am iddo heddychu â’r Eglwys, a’i annog i "
        "newid ei fywyd fel y gweddïai gwŷr sanctaidd drosto. Nid yw byth yn dweud bod Cynlas yn wan, na bod ei deyrnas yn dlawd.",
        "Gall hyd yn oed yr arth fod yn ganmoliaeth. Chwaraeodd Gildas ar enw’r brenin i’w watwar, a chredai Williams ei fod "
        "‘wedi syrthio i gamgymeriad’ yn ei frys i roi llysenw hyll arno. Gall rhan gyntaf yr enw, nododd Williams, ddod o air "
        "sy’n golygu uchel neu fonheddig.[[cite:bre-gildas-williams]] Am yr arth, cofnododd Williams i ysgolheigion geisio’i "
        "chysylltu ag arth, y gair Cymraeg a glywir yn yr enw Arthur.[[cite:bre-gildas-williams]] I’r Cymry, anifail cryfder "
        "oedd yr arth, ac nid oedd gan frenin a drigai yng nghaer yr arth ddim i gywilyddio o’i blegid.",
        "-> person-gildas.html | Gildas, y mynach a ysgrifennodd Ddinistr Prydain",
        "## Din Eirth: Caer yr Arth",
        "Ble roedd ffau’r arth? Dywedodd Lloyd yn 1911 nad oedd ‘arwydd yn unman o sedd ei rym’, er ei bod yng ngogledd "
        "Cymru.[[cite:bre-lloyd-cynlas]] Mae’r ateb mewn hen enw. Roedd gan y plwyf wrth droed Bryn Euryn, Llandrillo-yn-Rhos "
        "heddiw, enw arall yn yr Oesoedd Canol: Dinerth neu Ddineirth. Fe’i ceir fel ‘Dynardh’ yn 1270 a ‘Dynerth’ yn 1291, a "
        "gelwid yr eglwys ei hun yn Ddinerth yn nhrethiad mawr yr eglwysi yn 1254.[[cite:bre-cpat-llandrillo]] Ystyr din yw "
        "caer; arth yw’r anifail ac eirth yw’r lluosog. Dineirth yw caer yr arth, union ‘ffau’r arth’ Gildas.",
        "Mae archaeolegwyr Ymddiriedolaeth Archaeolegol Clwyd-Powys yn ysgrifennu y gallai Bryn Euryn fod ‘wedi’i gadarnhau yn "
        "y 5ed neu’r 6ed ganrif OC, yn gadarnle yng nghantref Rhos ac yn ganolfan grym a statws’.[[cite:bre-cpat-llandrillo]] "
        "Mae Cyngor Conwy yn disgrifio’r gaer ar y copa fel bryngaer ‘o’r 6ed ganrif’, ac ar ei daflen i gerddwyr mae llun "
        "o ‘Dineirth – y gaer fel yr oedd, o bosib, yn y chweched ganrif’.[[cite:bre-conwy-web,bre-conwy-leaflet]] Dyna oes "
        "Cynlas a Maelgwn.",
        "Mae’r bryn yn gweddu i frenin. Mae’n dalp serth o galchfaen yn sefyll ar ei ben ei hun uwchben y gwastadedd arfordirol, "
        "gyda golygfeydd eang i bob cyfeiriad. Byddai mur o amgylch y copa wedi’i wneud yn "
        "anodd ei gipio, ac o’r copa gallai’r gwylwyr weld llongau ar y bae a byddinoedd ar ffordd yr arfordir ymhell cyn iddynt "
        "gyrraedd. Islaw roedd tir ffermio da a’r môr, digon i fwydo llys brenhinol ac osgordd.",
        "Dim ond tua thair milltir sydd rhwng Bryn Euryn a Degannwy, gyda’r Gogarth Bach a gorynys Creuddyn rhyngddynt. Degannwy "
        "oedd ‘llys Rhos’ Maelgwn, lle bu farw’r brenin mawr yn ôl yr hen ddywediad ‘Hir hun Faelgwn yn Llys "
        "Rhos’.[[cite:bre-lloyd-maelgwn]] Daliai’r ddau gefnder, Maelgwn a Chynlas, eu caerau o fewn bore o farchogaeth i’w "
        "gilydd. Pan ddinistriodd y Saeson Ddegannwy yn 822, collodd Rhos ei phrif gadarnle.[[cite:bre-lloyd-822]] Ond roedd "
        "yr hen gaer ar Fryn Euryn eisoes wedi rhoi ei henw i’r wlad o’i chwmpas, a pharhaodd yr enw hwnnw am wyth can mlynedd arall.",
        "-> place-orme.html | Y Gogarth, ar draws y bae o Fryn Euryn",
        "## Mam-Eglwys Dinerth",
        "Islaw’r gaer tyfodd un o eglwysi mawr y gogledd. Eglwys Llandrillo, neu Ddinerth, oedd mam-eglwys un o blwyfi hynaf "
        "ac ehangaf gogledd Cymru.[[cite:bre-cpat-llandrillo]] Cyfrifai Lloyd hi, gydag Abergele, ymhlith prif eglwysi Rhos, "
        "‘eglwys o statws tebyg’.[[cite:bre-lloyd-rhos]] Fe’i cysegrwyd i Sant Trillo, a gall llinell grom yr hen fynwent "
        "awgrymu safle crefyddol cynnar iawn.[[cite:bre-cpat-llandrillo]]",
        "Cydnabu brenin mwyaf Gwynedd yn y ddeuddegfed ganrif ei statws. Pan oedd Gruffudd ap Cynan ar ei wely angau yn 1137, "
        "gadawodd arian er lles ei enaid i’r eglwysi enwocaf a adwaenai: Dulyn, lle bu’n addoli’n fachgen, Caer, Tyddewi, "
        "Bangor, Caergybi, Penmon, Clynnog, Enlli, Meifod, a ‘Dineirth (Llandrillo yn Rhos)’. Hen fam-eglwysi â chlas, sef "
        "cymuned o glerigwyr, oedd y rhan fwyaf o’r rhain, fel y nododd Lloyd.[[cite:bre-lloyd-1137]] Safai’r eglwys wrth "
        "droed bryn yr arth yn y cwmni hwnnw.",
        "Dywed hen stori fod yr eglwys gyntaf yn sefyll mewn rhan o drefgordd Dinerth a lyncwyd wedyn gan y môr.[[cite:bre-cpat-llandrillo]] "
        "Ar y lan, filltir o’r eglwys, mae capel bach Sant Trillo o hyd, wedi’i godi dros ffynnon, lle gweddïid dros y gored "
        "bysgod gerllaw.[[cite:bre-lewis-llandrillo]]",
        "-> person-trillo.html | Sant Trillo, sant y ddau Landrillo",
        "## Ednyfed Fychan yn Dod i Rhos",
        "Chwe chan mlynedd ar ôl Cynlas, magodd Rhos ŵr mawr arall. Roedd Ednyfed Fychan yn perthyn i grŵp o deuluoedd a fu’n "
        "byw yn Rhos a Rhufoniog ers cenedlaethau ac a olrheiniai eu tras i Farchudd, sylfaenydd un o lwythau bonheddig "
        "Gwynedd.[[cite:bre-dwb-ednyfed,bre-lewis-llandrillo]] Tua 1215 daeth yn ddistain Gwynedd: prif weinidog Llywelyn Fawr.[[cite:bre-lloyd-ednyfed]]",
        "Am fwy na deng mlynedd ar hugain Ednyfed oedd llaw dde’r tywysog. Mae’n ymddangos gyntaf yn y cofnodion adeg Heddwch Caerwrangon yn 1218, bu’n "
        "dyst i gytundebau Llywelyn ag Iarll Caer, ac o 1229 ymlaen roedd wrthi’n gyson ar fusnes y tywysog. Ysgrifennodd Lloyd "
        "‘na ellir amau bod ei ran yn llunio polisi Gwynedd yn sylweddol’.[[cite:bre-lloyd-ednyfed]] Gwasanaethodd ddau "
        "arglwydd Aberffraw, Llywelyn a’i fab Dafydd, hyd ei farw yn 1246.[[cite:bre-lloyd-ednyfed,bre-dwb-ednyfed]]",
        "Gwobrwyodd Llywelyn ef yn hael. Cafodd Ednyfed diroedd ym Môn, Nant Conwy, Arllechwedd a Chreuddyn, a chafodd holl "
        "ddisgynyddion ei daid yr hawl i ddal eu tiroedd yn rhydd o bob dyled ond gwasanaeth mewn rhyfel. Cofiwyd y "
        "ddaliadaeth arbennig hon am ganrifoedd fel daliadaeth ‘Wyrion Eden’, wyrion Ednyfed.[[cite:bre-dwb-ednyfed]]",
        "Prynodd Ednyfed dir yn agos at Fryn Euryn hefyd. Ar 1 Mai 1230, yn Ystrad ger Dinbych, cadarnhaodd Llywelyn bryniant "
        "‘Idneved Vachan Senescallus noster’, ‘ein distain Ednyfed Fychan’, o ‘Ros Veneych’, Rhos Fyneich ger Bae "
        "Colwyn.[[cite:bre-lloyd-ednyfed]] Ei ail wraig oedd Gwenllian, merch yr Arglwydd Rhys o Ddeheubarth, fel bod gwaed "
        "brenhinol gogledd a de Cymru yn cyfarfod yn ei aelwyd.[[cite:bre-lloyd-ednyfed,bre-dwb-ednyfed]]",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan, distain Gwynedd",
        "-> person-gwenllian-ferch-rhys.html | Gwenllian ferch Rhys, ei wraig",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, y tywysog a wasanaethodd",
        "## Llys Euryn, Llys y Distain",
        "Wrth droed gogleddol Bryn Euryn saif adfeilion Llys Euryn. Yn ôl traddodiad Cymreig, yma y cododd Ednyfed gartref "
        "iddo’i hun a’i deulu. Dywedodd Samuel Lewis yn y 1840au i’r tŷ gael ei godi gan Ednyfed Fychan yn gartref iddo’i hun "
        "a’i ddisgynyddion, a bod ganddo hefyd drwydded gan y pab i godi capel gerllaw.[[cite:bre-lewis-llandrillo]] Dywed "
        "rhestriad Cadw o’r adfeilion i’r tŷ gymryd lle ‘palas Ednyfed Fychan o’r 13eg ganrif’.[[cite:bre-cadw-llys]]",
        "Mae’r archaeolegwyr yn fwy gofalus. Maent yn nodi na chafwyd eto unrhyw ôl o adeilad o’r drydedd ganrif ar ddeg ar y "
        "fan hon, ac mai dim ond yn y bedwaredd ganrif ar bymtheg y rhoddwyd yr enw Llys Euryn ar yr adfeilion; cyn hynny Bryn "
        "Euryn oedd enw’r lle i gyd.[[cite:bre-cpat-llandrillo]] Awgryma gazetteer Gatehouse efallai mai ar y bryn ei hun, y "
        "tu mewn i’r hen gaer, y safai llys Ednyfed.[[cite:bre-gatehouse]] Y naill ffordd neu’r llall, gwnaeth distain Gwynedd "
        "ei gartref ar fryn brenhinoedd Rhos.",
        "Yn eglwys Llandrillo islaw, cadwyd ei gof mewn gwydr. Dangosai’r ffenestr ddwyreiniol ben Marchudd, sylfaenydd ei "
        "lwyth, gydag arfau Ednyfed Fychan uwch ei ben.[[cite:bre-lewis-llandrillo]] Dywedid mai dau hen fwa ym mur gogleddol "
        "yr eglwys oedd y cyfan a oedd ar ôl o’r capel a gododd Ednyfed â chaniatâd y pab.[[cite:bre-lewis-llandrillo]]",
        "## Y Teulu a Roes Frenhinoedd i Loegr",
        "Gwasanaethodd meibion Ednyfed y tywysogion mor ffyddlon ag y gwnaeth ef. Bu Goronwy ab Ednyfed yn ddistain i Lywelyn "
        "ap Gruffudd, y tywysog olaf, hyd 1268, a dilynodd ei frawd Tudur ef yn y swydd ac aros yn ffyddlon i Lywelyn hyd ei "
        "farw yn 1278. Roedd mab arall, Hywel, yn esgob Llanelwy.[[cite:bre-dwb-ednyfed]] Daeth y teulu, yng ngeiriau’r "
        "Bywgraffiadur, yn ‘bendefigaeth weinyddol’ gyfoethog, ac yn rhagflaenwyr bonedd Cymru.[[cite:bre-dwb-ednyfed]]",
        "O Oronwy y daeth Tuduriaid Penmynydd ym Môn. Roedd Maredudd ap Tudur, un o ddisgynyddion Goronwy, yn dad i Owain "
        "Tudur, ac ŵyr Owain oedd Harri Tudur, Harri VII, a enillodd goron Lloegr ym Mosworth yn 1485.[[cite:bre-dwb-ednyfed]] "
        "Credai Lloyd y gallai teulu Ednyfed, yn well na neb, fod wedi defnyddio’r arwyddair balch ‘Nid ni o frenhinoedd, ond "
        "brenhinoedd ohonom ni’.[[cite:bre-lloyd-ednyfed]] Roedd brenhinoedd a breninesau Tuduraidd Lloegr, Harri VIII ac "
        "Elisabeth I yn eu plith, yn ddisgynyddion i ddistain Gwynedd y mae ei enw ynghlwm wrth y bryn hwn.",
        "-> place-penmynydd.html | Penmynydd, cartref y Tuduriaid ym Môn",
        "-> person-owain-tudur.html | Owain Tudur, taid brenin",
        "-> person-harri-tudur.html | Harri Tudur, Harri VII",
        "## Y Tŷ ar Ôl y Tywysogion",
        "Wedi’r goncwest yn 1282, cadwodd disgynyddion Ednyfed eu lle yn Rhos. Dywed Lewis i’r tŷ ym Mryn Euryn gael ei losgi "
        "yn 1409, ym mlynyddoedd gwrthryfel Owain Glyndŵr, ac yna ei adfer, a bod disgynyddion Syr Tudur ab Ednyfed yn byw "
        "ynddo hyd deyrnasiad Siarl II.[[cite:bre-lewis-llandrillo]] Rhoesant arian at dŵr ac ystlys ddeheuol eglwys "
        "Llandrillo, sy’n sefyll o hyd.[[cite:bre-lewis-llandrillo]] Geilw rhestriad Cadw ef yn gartref i’r Conwyaid, a fu’n "
        "byw yma hyd ddiwedd yr ail ganrif ar bymtheg.[[cite:bre-cadw-llys]]",
        "I’r tŷ diweddarach hwnnw y perthyn y rhan fwyaf o’r hyn a welir heddiw. Neuadd-dŷ cywrain ag adenydd ydoedd, a godwyd "
        "yn y bymthegfed ganrif ac a newidiwyd yn yr unfed ganrif ar bymtheg.[[cite:bre-cpat-llandrillo]] Mae muriau tair rhes "
        "yn dal i sefyll o gwmpas cwrt, gyda sylfeini pedwaredd. Mae ffenestri cul ar oledd yn yr adenydd allanol. Mae lle tân "
        "a simnai yn y rhes orllewinol, roedd tŵr geudy (tŷ bach yr Oesoedd Canol) yn nhalcen y ddwy adain, ac yn y rhes groes "
        "rhyngddynt mae lle tân llydan bwaog isel dan simnai uchel.[[cite:bre-cadw-llys]] Efallai fod un drws yn hŷn eto, o’r "
        "bedwaredd ganrif ar ddeg.[[cite:bre-gatehouse]]",
        "Dirywiodd y tŷ yn yr ail ganrif ar bymtheg a thynnwyd y rhan fwyaf ohono i lawr yn hanner cyntaf y ddeunawfed "
        "ganrif.[[cite:bre-cpat-llandrillo,bre-gatehouse]] Mae taflen Cyngor Conwy yn ei alw’n llys ‘a fu unwaith yn destun "
        "cerddi beirdd’: deuai beirdd Cymru yma i foli ei berchnogion, fel y gwnaent ym mhob plasty Cymreig mawr.[[cite:bre-conwy-leaflet]] "
        "Cloddiwyd yr adfeilion gan Norman Tucker yn 1949 a 1950, fe’u harolygwyd gan Ymddiriedolaeth Archaeolegol Gwynedd "
        "yn 1997, fe’u cloddiwyd eto yn 1998, ac yna fe’u gwnaed yn ddiogel.[[cite:bre-gatehouse]] Maent yn adeilad rhestredig "
        "ac yn agored i gerddwyr.[[cite:bre-cadw-llys]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Bryn Euryn Heddiw",
        "Ddau gan mlynedd yn ôl safai Bryn Euryn yng nghanol cefn gwlad, gyda phentrefannau bach ym Mochdre, Rhos, Llysfaen a "
        "Cholwyn. Heddiw mae’n ynys werdd ymysg tai Bae Colwyn a Llandrillo-yn-Rhos.[[cite:bre-conwy-leaflet]] Cyngor Conwy "
        "biau’r bryn, ac mae’n gofalu amdano fel Gwarchodfa Natur Leol. Mae ei dir glas, sy’n llawn blodau gwyllt sy’n hoff o’r "
        "calch yn y pridd, yn Safle o Ddiddordeb Gwyddonol Arbennig.[[cite:bre-conwy-leaflet,bre-conwy-web]]",
        "Yn yr Ail Ryfel Byd defnyddiwyd y copa gan yr Awyrlu.[[cite:bre-conwy-leaflet]] Yn 1948 roedd pen y bryn yn dal yn "
        "glir o brysgwydd, ond ers hynny mae drain duon wedi tyfu dros lawer ohono, felly mae llinell yr hen gaer yn anos ei "
        "dilyn ymysg y llwyni.[[cite:bre-conwy-leaflet]]",
        "Y ffordd orau o weld y cyfan yw Llwybr y Copa. Mae tua milltir o hyd ac yn cychwyn o’r maes parcio, yn mynd heibio i "
        "adfeilion Llys Euryn, yn dringo drwy goetir a thir glas i’r hen gaer ar y copa, ac yn dod yn ôl i lawr. Mae rhai o’r "
        "llethrau’n serth ac yn llithrig ar ôl glaw, felly gwisgwch esgidiau cryf. Mae Llwybr y Goedwig, sy’n hwy, tua milltir "
        "a hanner, yn mynd ymlaen drwy’r coed.[[cite:bre-conwy-leaflet,bre-conwy-web]] Mae byrddau ar y bryn yn adrodd hanes "
        "y gaer a’r tŷ.[[cite:bre-conwy-leaflet]]",
        "Sefwch ar y copa ac edrych o’ch cwmpas. I’r gorllewin mae’r Gogarth Bach a chraig Degannwy, lle cadwai Maelgwn ei "
        "lys. Ar draws y bae mae Môn a Phenmon, lle gweddïai Seiriol, brawd Cynlas. Islaw mae eglwys Dinerth, a gofiodd "
        "Gruffudd ap Cynan ar ei wely angau, a muriau tŷ’r teulu a roes frenhinoedd y Tuduriaid i Loegr. A than eich traed "
        "mae caer yr arth, lle cadwai brenin Rhos ei gerbyd, ei osgordd a’i lys.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> place-deganwy.html | Degannwy, llys Rhos Maelgwn",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan",
        "-> place-llys-nefyn.html | Llys Nefyn, llys brenhinol arall yng Ngwynedd",
        "-> place-penmynydd.html | Penmynydd a’r Tuduriaid",
    ],
)
