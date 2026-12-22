"""Five-minute top-ups, batch b10c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LEW = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
        "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_DWB = ("Dictionary of Welsh Biography, National Library of Wales",
        "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_GER = ("Gerald of Wales, The Itinerary through Wales and The Description of Wales, Everyman edition (1908)",
        "Gerallt Gymro, The Itinerary through Wales a The Description of Wales, argraffiad Everyman (1908)")
_GURL = "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt"

# ---------------------------------------------------------------- Samuel Lewis, 1849
_c("f10c-lewis-llanilar", ("Lewis", "Lewis"), "Llanilar, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Llanilar, 6 miles SSE of Aberystwyth, in the Upper division of the hundred of Ilar, with 1,010 people in its Upper "
    "and Lower divisions; it takes its name from the dedication of its church; on the south bank of the Ystwyth near the "
    "Aberystwyth–Cardigan road; hilly in part, part flat and liable to flood, the soil shallow and dry but giving good "
    "corn and hay; the seats of Birch Grove and Castle Hill; fairs on 14 March, 13 May, 8 July and 14 November; the "
    "church, dedicated to St Hilary, on the river bank, low and ancient, with a massive square west tower, nave and "
    "chancel once parted by an old carved screen of elegant design, since removed; a Calvinistic Methodist chapel; "
    "Richard Jones of St Clement Danes left £300 in 1792 for teaching six boys and six girls English, writing and "
    "arithmetic, the £9 interest paid to the master of a Church school; two Sunday schools. Mr Jones also left the interest of £100 yearly for the poor, and the Rev. Mr Edwards £40, its interest for poor tradesmen; the living a discharged vicarage, patron the Bishop of St Davids.",
    "Llanilar, 6 milltir i’r de-dde-ddwyrain o Aberystwyth, yn rhan uchaf cwmwd neu hwndrwd Ilar, gyda 1,010 o bobl yn "
    "ei rhannau Uchaf ac Isaf; daw’r enw o gysegriad yr eglwys; ar lan ddeheuol Ystwyth ger ffordd Aberystwyth–Aberteifi; "
    "bryniog mewn rhan, rhan yn wastad ac yn agored i lifogydd, y pridd yn fas ac yn sych ond yn rhoi ŷd a gwair da; plastai "
    "Birch Grove a Castle Hill; ffeiriau ar 14 Mawrth, 13 Mai, 8 Gorffennaf a 14 Tachwedd; yr eglwys, a gysegrwyd i St "
    "Hilary, ar lan yr afon, yn isel ac yn hynafol, gyda thŵr sgwâr cadarn yn y gorllewin, a chorff a changell a wahanwyd "
    "unwaith gan hen sgrîn gerfiedig gain, a dynnwyd ers hynny; capel y Methodistiaid Calfinaidd; gadawodd Richard Jones o "
    "St Clement Danes £300 yn 1792 i ddysgu Saesneg, ysgrifennu a rhifyddeg i chwe bachgen a chwe merch, a’r llog o £9 yn "
    "mynd i athro ysgol Eglwys; dwy ysgol Sul. Gadawodd Mr Jones hefyd log £100 bob blwyddyn i’r tlodion, a’r Parch. Mr Edwards £40, a’r llog i grefftwyr tlawd; y fywoliaeth yn ficeriaeth, a’r noddwr yn Esgob Tyddewi."),
   _BHO + "pp69-75")
_c("f10c-lewis-llannor", ("Lewis", "Lewis"), "Llannor, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Llannor, 2 miles NW of Pwllheli, a very extensive parish of 1,227 people, nearly in the centre of the promontory "
    "between Cardigan Bay and Caernarfon Bay; the village near the meeting of two small streams in a plain open to the "
    "sea and sheltered by mountains; Bodegroes, ancient seat of the Glynne family, sometimes the home of Bishop Glynne "
    "and of his brother Geoffrey, Dean of the Arches and founder of the free grammar school at Bangor; fairs on 12 April "
    "and 18 and 29 October; the church, dedicated to the Holy Cross, a long building with a small west tower and windows "
    "of good tracery; in a field called Maen Hir a grave was found with two covering slabs, head and foot stones and two "
    "side stones bearing inscriptions in rude Roman letters.",
    "Llannor, 2 filltir i’r gogledd-orllewin o Bwllheli, plwyf eang iawn o 1,227 o bobl, bron yng nghanol y penrhyn rhwng "
    "Bae Ceredigion a Bae Caernarfon; y pentref ger cymer dwy nant fechan mewn gwastadedd yn agored i’r môr ac yng nghysgod "
    "mynyddoedd; Bodegroes, hen gartref teulu Glynne, cartref weithiau i’r Esgob Glynne ac i’w frawd Geoffrey, Deon yr "
    "Arches a sylfaenydd ysgol ramadeg rad Bangor; ffeiriau ar 12 Ebrill a 18 a 29 Hydref; yr eglwys, a gysegrwyd i’r "
    "Groes Sanctaidd, yn adeilad hir gyda thŵr bach yn y gorllewin a ffenestri o rwyllwaith da; mewn cae o’r enw Maen Hir "
    "cafwyd bedd â dwy garreg gaead, cerrig pen a thraed a dwy garreg ochr ag arysgrifau mewn llythrennau Rhufeinig garw."),
   _BHO + "pp75-85")
_c("f10c-lewis-llandeilo", ("Lewis", "Lewis"), "Llandeilo Tal-y-bont, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("A parish of 1,410 people on the Loughor, which divides it from Llangennech and Llanedi and here parts Glamorgan from "
    "Carmarthenshire; eight miles long and between one and two broad, about 6,000 acres; within the coal basin, with "
    "bituminous coal in the south-west and a hard coal in the north-east, an extensive colliery towards Loughor and "
    "another towards Llangyfelach, and iron ore; the river navigable at high tides to the church, bringing limestone in "
    "small craft; the church of St Teilo, spacious but low, on the verge of the Loughor about a mile below the populous "
    "village of Pont-ar-Ddulas, among wet marshes flooded in winter so that even the footpaths to it are covered; "
    "chapels of Baptists, Independents, Wesleyans and Calvinistic Methodists; the mound of Banc Llwyn-y-domen, about 200 "
    "yards from the river, thought raised to guard its crossing, with a like mound opposite in Llanedi; a small "
    "monastery at Court-y-carw dependent on Neath abbey; at Glynloughor in the parish was born Ieuan Lawdden, the most "
    "celebrated poet of his time, for many years curate of Machynlleth, who retired to his native place at the end of his life. Handsome National schools for boys and girls lately built, a British school, and three Sunday schools.",
    "Plwyf o 1,410 o bobl ar Lwchwr, sy’n ei wahanu oddi wrth Langennech a Llanedi ac yn gwahanu Morgannwg a Sir Gaerfyrddin "
    "yma; wyth milltir o hyd a rhwng milltir a dwy o led, tua 6,000 erw; o fewn y maes glo, â glo rhwym yn y de-orllewin a "
    "glo caled yn y gogledd-ddwyrain, glofa fawr tua Chasllwchwr ac un arall tua Llangyfelach, a mwyn haearn; yr afon yn "
    "fordwyol ar lanw uchel hyd at yr eglwys, gan ddod â chalch mewn cychod bach; eglwys Teilo, yn eang ond yn isel, ar "
    "fin Llwchwr tua milltir islaw pentref poblog Pont-ar-Ddulas, ymysg corsydd gwlyb dan lifogydd yn y gaeaf fel bod hyd "
    "yn oed y llwybrau ati dan ddŵr; capeli’r Bedyddwyr, yr Annibynwyr, y Wesleaid a’r Methodistiaid Calfinaidd; twmpath "
    "Banc Llwyn-y-domen, tua 200 llath o’r afon, a godwyd efallai i warchod y groesfan, ac un tebyg gyferbyn yn Llanedi; "
    "mynachlog fach yng Nghwrt-y-carw dan abaty Nedd; yng Nglynllwchwr yn y plwyf y ganed Ieuan Lawdden, bardd enwocaf ei "
    "oes, curad Machynlleth am flynyddoedd, a ddychwelodd i’w fro ar ddiwedd ei oes. Ysgolion Cenedlaethol hardd i fechgyn a merched newydd eu codi, ysgol Frutanaidd, a thair ysgol Sul."),
   _BHO + "pp511-524")
_c("f10c-lewis-pencader", ("Lewis", "Lewis"), "Pencader, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("A chapelry in the parish of Llanfihangel-ar-Arth, 10¼ miles N by E of Carmarthen; its name means ‘the head chair’; "
    "in a vale on the banks of the Tâfwili stream, which falls into the Teifi, with the Carmarthen–Lampeter road through "
    "the village; Henry II came here with his army in 1163 against Rhys ap Gruffudd, and after a compromise returned to "
    "England with nephews of Rhys as hostages; the chapel had been in ruins for upwards of a century, but its graveyard "
    "was still kept; a Roman road from Carmarthen to Lampeter passed through the chapelry.",
    "Capelwriaeth ym mhlwyf Llanfihangel-ar-Arth, 10¼ milltir i’r gogledd o Gaerfyrddin; ystyr yr enw yw ‘pen y gadair’; "
    "mewn dyffryn ar lan nant Tâfwili, sy’n llifo i Deifi, a ffordd Caerfyrddin–Llanbedr drwy’r pentref; daeth Harri II "
    "yma gyda’i fyddin yn 1163 yn erbyn Rhys ap Gruffudd, ac wedi cyfaddawd aeth yn ôl i Loegr gyda neiaint Rhys yn "
    "wystlon; roedd y capel yn adfail ers dros ganrif, ond cedwid ei fynwent o hyd; roedd ffordd Rufeinig o Gaerfyrddin i "
    "Lanbedr yn mynd drwy’r gapelwriaeth."),
   _BHO + "pp299-308")
_c("f10c-lewis-llanfihangel", ("Lewis", "Lewis"), "Llanfihangel-ar-Arth, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("A parish of 1,993 people, 12 miles N by E of Carmarthen, on the Teifi, crossed by a handsome stone bridge on the "
    "Carmarthen–Aberystwyth road; nearly eight miles long and seven broad, 17,020 acres; fairs on 12 May and 10 October; "
    "the church of St Michael on an eminence on the south bank of the Teifi, with a fine view of the river; in the "
    "churchyard a monumental stone inscribed ‘Hic Jacet Ulcacinus Filius Senomacili’; chapels of Independents, Calvinistic Methodists and Particular Baptists; a British school at Pencader in "
    "1846 and five Sunday schools; near the village the remains of an ancient camp, probably thrown up by Hywel in his "
    "battle with Gruffudd ap Llywelyn. On the banks of the Teifi near the Llanllwni boundary a lofty embankment of unknown history, and three tumuli with no record; by Giraldus, the place of the battle between Hywel and Gruffudd ap Llywelyn and of Rhys ap Gruffudd’s meeting with Henry II.",
    "Plwyf o 1,993 o bobl, 12 milltir i’r gogledd o Gaerfyrddin, ar Deifi, gyda phont gerrig hardd ar ffordd "
    "Caerfyrddin–Aberystwyth; bron wyth milltir o hyd a saith o led, 17,020 erw; ffeiriau ar 12 Mai a 10 Hydref; eglwys "
    "Mihangel ar godiad tir ar lan ddeheuol Teifi, â golwg braf ar yr afon; yn y fynwent garreg ag arni’r geiriau "
    "‘Hic Jacet Ulcacinus Filius Senomacili’; capeli’r Annibynwyr, y Methodistiaid Calfinaidd "
    "a’r Bedyddwyr Neilltuol; ysgol Frutanaidd ym Mhencader yn 1846 a phum ysgol Sul; ger y pentref olion hen wersyll, a "
    "godwyd efallai gan Hywel yn ei frwydr â Gruffudd ap Llywelyn. Ar lan Teifi ger ffin Llanllwni glawdd uchel na wyddys ei hanes, a thri thwmpath heb gofnod; yn ôl Gerallt, lle’r frwydr rhwng Hywel a Gruffudd ap Llywelyn a chyfarfod Rhys ap Gruffudd â Harri II."),
   _BHO + "pp129-147")
_c("f10c-lewis-holyhead", ("Lewis", "Lewis"), "Holyhead, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Holy Island is parted from the mainland of Anglesey by a narrow strait, in some parts fordable at low water, over "
    "which the great Holyhead road is carried by an embankment about three-quarters of a mile long with an arch of "
    "nineteen feet span in the centre; the island holds the parishes of Holyhead and Rhoscolyn; being the nearest part "
    "to Ireland, Holyhead was the principal station for carrying the mails to Dublin; the Triumphal Arch marks the "
    "landing of George IV on 7 August 1821, after the royal squadron anchored in Holyhead bay the night before. A new line of road built along a lofty artificial embankment on the shore of the traeth for more than a mile, from the entrance of the town to the pier, with a swivel bridge over the Sound and the custom-house, harbourmaster’s offices and post office stores beyond; on 18 December 1790 the Charlemont packet, of Parkgate, was wrecked on Salt Island at the mouth of the harbour and 110 people perished.",
    "Mae Ynys Gybi wedi’i gwahanu oddi wrth dir mawr Môn gan gulfor, y gellir ei rydio mewn mannau ar drai, a ffordd fawr "
    "Caergybi yn ei groesi ar arglawdd tua thri chwarter milltir o hyd gyda bwa o bedair troedfedd ar bymtheg yn y canol; "
    "mae plwyfi Caergybi a Rhoscolyn ar yr ynys; gan mai dyma’r rhan agosaf at Iwerddon, Caergybi oedd prif orsaf y post "
    "i Ddulyn; mae’r Bwa Buddugoliaethus yn cofio glaniad Siôr IV ar 7 Awst 1821, wedi i’r llynges frenhinol fwrw angor ym "
    "mae Caergybi y noson cynt. Ffordd newydd ar arglawdd uchel ar lan y traeth am dros filltir, o fynedfa’r dref at y pier, gyda phont dro dros y Swnt a’r tollty, swyddfeydd meistr yr harbwr a stordy’r post y tu hwnt; ar 18 Rhagfyr 1790 drylliwyd llong bost y Charlemont, o Parkgate, ar Ynys Halen wrth geg yr harbwr a bu farw 110 o bobl."),
   _BHO + "pp418-430")
_c("f10c-lewis-gresford", ("Lewis", "Lewis"), "Gresford, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("A parish of 3,928 people, 3 miles NE of Wrexham, of more than 12,000 acres; the village on the west of the "
    "Wrexham–Chester road near the head of a beautiful valley opening into the Vale Royal of Cheshire; the little Vale of "
    "Gresford, watered by the Alyn, called one of the most lovely valleys in the principality, with the church standing "
    "conspicuously on a wooded rise; coal worked to a considerable extent in Gwersyllt township; the Chester and "
    "Shrewsbury railway along the vale with stations at Rossett and Gresford; All Saints church, spacious and elegant, "
    "its lofty tower adorned at the top with figures of the twelve apostles and with a statue of Henry VII, oak roofs "
    "carved with fruit and flowers, the rood screen entire, twelve old carved stalls and fine old stained glass. Gresford Lodge designed by Sir Jeffry Wyatville, Gwersyllt Park and Trevalyn Hall, the old mansion of the Trevors; cattle fairs on the second Monday in April, Easter Monday, 24 June, 21 August, the last Monday in August and 22 October.",
    "Plwyf o 3,928 o bobl, 3 milltir i’r gogledd-ddwyrain o Wrecsam, o dros 12,000 erw; y pentref ar ochr orllewinol "
    "ffordd Wrecsam–Caer ger pen dyffryn hardd sy’n agor i Ddyffryn Brenhinol Swydd Gaer; Dyffryn bach Gresffordd, ac "
    "Alun yn llifo drwyddo, yn un o’r dyffrynnoedd harddaf yn y dywysogaeth, a’r eglwys yn amlwg ar godiad coediog; "
    "gweithid glo yn helaeth yn nhrefgordd Gwersyllt; rheilffordd Caer ac Amwythig ar hyd y dyffryn, gyda gorsafoedd yn "
    "yr Orsedd a Gresffordd; eglwys yr Holl Saint, yn eang ac yn gain, ei thŵr uchel wedi’i addurno ar y brig â delwau’r "
    "deuddeg apostol ac â cherflun o Harri VII, toeau derw wedi’u cerfio â ffrwythau a blodau, y groglen yn gyfan, "
    "deuddeg hen sedd gerfiedig a hen wydr lliw braf. Gresford Lodge a gynlluniwyd gan Syr Jeffry Wyatville, Parc Gwersyllt a Neuadd Trefalun, hen blasty’r Treforiaid; ffeiriau gwartheg ar yr ail ddydd Llun yn Ebrill, Dydd Llun y Pasg, 24 Mehefin, 21 Awst, dydd Llun olaf Awst a 22 Hydref."),
   _BHO + "pp388-393")
_c("f10c-lewis-guilsfield", ("Lewis", "Lewis"), "Guilsfield, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Guilsfield, in Welsh Cegidfa, ‘a place abounding with hemlock’, 2¾ miles N of Welshpool, 2,577 people, bounded on "
    "the east by the Severn, about 16,000 acres, some 2,000 inclosed by an act of 1787; the mansion of Garth built by "
    "the Rev. Richard Mytton; a flannel manufactory at Pool Quay, to which the Severn was navigable; the Montgomeryshire "
    "canal through the east of the parish, with a branch made at a cost of £2,000 from near Tredderwen Fawr to within "
    "half a mile of the village, about three miles; petty sessions held here until 1830; the parish register begins in "
    "1573; twelve very fine yews in the churchyard said to have been planted in the reign of William and Mary; on the "
    "high hill called the Garva (Gaer Fawr) the remains of what Lewis took for a Roman camp, with a road traceable for "
    "nearly a mile, and near it gold ornaments, one in the shape of a wild boar about two inches long, thought to have "
    "decorated a helmet. The Welshpool–Oswestry turnpike crosses it in two branches, one through the village, the other, more frequented, beside the Severn between the river and the canal; the church with a nave and clerestory, north and south aisles each parted by four arches on massive pillars, a lofty square embattled tower with a shingled spire, galleries over the south aisle and at the west end, a carved panelled roof, a very old font and ancient stained glass; chapels of Calvinistic Methodists and Independents; a National school for fifty or sixty children on the north-east side of the churchyard, built by the chief landowners with a grant from the National Society; a British school lately established; five Calvinistic Methodist Sunday schools in their five chapels.",
    "Cegidfa, ‘lle yn llawn cegid’, 2¾ milltir i’r gogledd o’r Trallwng, 2,577 o bobl, Hafren ar ei ffin ddwyreiniol, "
    "tua 16,000 erw, tua 2,000 wedi’u cau dan ddeddf 1787; plasty’r Garth a godwyd gan y Parch. Richard Mytton; gwaith "
    "gwlanen yn y Cei, Pool Quay, lle roedd Hafren yn fordwyol; camlas Trefaldwyn drwy ddwyrain y plwyf, gyda changen a "
    "wnaed am £2,000 o ymyl Tredderwen Fawr hyd at hanner milltir o’r pentref, tua thair milltir; cynhelid y llys bach "
    "yma hyd 1830; mae cofrestr y plwyf yn dechrau yn 1573; deuddeg ywen braf iawn yn y fynwent, a blannwyd, meddid, yn "
    "nheyrnasiad William a Mary; ar y bryn uchel a elwir y Garva (Gaer Fawr) olion yr hyn a dybiai Lewis oedd gwersyll "
    "Rhufeinig, gyda ffordd i’w holrhain am bron filltir, a gerllaw addurniadau aur, un ar lun baedd gwyllt tua dwy "
    "fodfedd o hyd, a fu efallai ar helm. Croesai tyrpeg y Trallwng–Croesoswallt ef mewn dwy gangen, un drwy’r pentref, a’r llall, brysurach, wrth Hafren rhwng yr afon a’r gamlas; yr eglwys â chorff a chlerestori, dwy ystlys a phedwar bwa ar bileri cadarn yn gwahanu pob un, tŵr sgwâr uchel â murfylchau a meindwr estyll, orielau dros yr ystlys ddeheuol ac yn y gorllewin, to paneli cerfiedig, bedyddfaen hen iawn a hen wydr lliw; capeli’r Methodistiaid Calfinaidd a’r Annibynwyr; ysgol Genedlaethol i hanner cant neu drigain o blant ar ochr ogledd-ddwyreiniol y fynwent, a godwyd gan y prif dirfeddianwyr gyda grant y Gymdeithas Genedlaethol; ysgol Frutanaidd newydd; pum ysgol Sul y Methodistiaid Calfinaidd yn eu pum capel."),
   _BHO + "pp388-393")
_c("f10c-lewis-knighton", ("Lewis", "Lewis"), "Knighton, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("A borough, market town and parish of 1,404 people, 1,237 in the borough; the Welsh name Tref-y-clawdd, ‘the town "
    "upon the dyke’; on an eminence rising from the south bank of the Teme at the head of a deep vale; two principal "
    "streets crossing at right angles; 2,612 acres; wool once dressed and dyed here, given up as cheaper from Yorkshire; "
    "flannels and whittles brought from Newtown; a large woolstapling business failed in 1811; the Thursday market "
    "attended by dealers even from Birmingham, buying meat, poultry, eggs, butter and cheese; six fairs a year; the "
    "manor and borough under a bailiff, burgesses and constables; with Knucklas, Cefnllys, Rhayader and Presteigne "
    "contributing to the Radnor seat in Parliament; the church of St Edward on the bank of the Teme, comparatively "
    "modern; National and infant schools of 1846; six small almshouses whose founder is unknown; the poor-law union "
    "formed on 9 November 1836, 9,315 people, 6,484 of them in the Welsh part; vestiges of the castle site, two tumuli, "
    "and a very extensive camp on a steep hill about three miles away. The union took in Knighton, Beguildy, Bleddfa, Heyop, Llananno, Llanbadarn Fynydd, Llanbister, Llandewi Ystradenni, Llangunllo, Llanfihangel Rhydithon and Stanage in Radnorshire with parishes of Herefordshire and Shropshire, under twenty-three guardians; the petty sessions for the hundred held here, and a polling place for the county; a court for small debts once held every three weeks, discontinued, revived and finally discontinued in 1830.",
    "Bwrdeistref, tref farchnad a phlwyf o 1,404 o bobl, 1,237 yn y fwrdeistref; yr enw Cymraeg Tref-y-clawdd, ‘y dref "
    "ar y clawdd’; ar godiad tir o lan ddeheuol Tefeidiad ar ben dyffryn dwfn; dwy brif stryd yn croesi’n sgwâr; 2,612 "
    "erw; byddid yn trin a lliwio gwlân yma, ond rhoddwyd y gorau iddo am ei fod yn rhatach o Swydd Efrog; deuai gwlanen "
    "a siolau o’r Drenewydd; methodd busnes gwlân mawr yn 1811; marchnad ddydd Iau a ddenai brynwyr hyd yn oed o "
    "Birmingham, am gig, dofednod, wyau, menyn a chaws; chwe ffair y flwyddyn; y faenor a’r fwrdeistref dan feili, "
    "bwrdeisiaid a chwnstabliaid; gyda Chnwclas, Cefnllys, Rhaeadr a Llanandras yn rhannu sedd Maesyfed yn y Senedd; "
    "eglwys Edward ar lan Tefeidiad, yn gymharol newydd; ysgolion Cenedlaethol a babanod 1846; chwe elusendy bach na wyddys "
    "pwy a’u sefydlodd; undeb deddf y tlodion a ffurfiwyd ar 9 Tachwedd 1836, 9,315 o bobl, 6,484 ohonynt yn y rhan "
    "Gymreig; olion safle’r castell, dau dwmpath, a gwersyll eang iawn ar fryn serth tua thair milltir i ffwrdd. Cynhwysai’r undeb Dref-y-clawdd, Bugeildy, Bleddfa, Heyop, Llananno, Llanbadarn Fynydd, Llanbister, Llandewi Ystradenni, Llangynllo, Llanfihangel Rhydieithon a Stanage ym Maesyfed gyda phlwyfi o Swydd Henffordd a Swydd Amwythig, dan dri gwarcheidwad ar hugain; cynhelid llys bach y cantref yma, ac roedd yn fan pleidleisio i’r sir; llys mân ddyledion bob tair wythnos unwaith, a beidiodd, a adfywiwyd ac a ddaeth i ben yn 1830."),
   _BHO + "pp456-459")
_c("f10c-lewis-llansteffan", ("Lewis", "Lewis"), "Llanstephan, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Cadell, Maredudd and Rhys, sons of Gruffudd ap Rhys, having taken Carmarthen castle, came before Llansteffan, "
    "defeated a large Anglo-Norman force sent to relieve it and took the castle; Maredudd, left in charge, let the "
    "besiegers fix and man their scaling ladders and then, with engines he had made, threw them down from the "
    "battlements, and they raised the siege; in 1216 the castle was taken and destroyed by Llywelyn ab Iorwerth, and "
    "after rebuilding it was attacked again by Llywelyn ap Gruffudd; a parish of 1,253 people and 5,000 acres, the "
    "commons inclosed by an act of 1807; Llanstephan Place in a wooded demesne sloping to the Tywi, and Laques, the old "
    "seat of the Lloyd family; the village, away from any great thoroughfare, had more well-to-do families than any "
    "other near Carmarthen; a ferry across the Tywi to Ferryside in St Ishmael’s; the parish also holds the village of "
    "Llanybri, whose old chapel of ease, called in ancient records the Marble Church, served the Independents on "
    "Sundays and a Church day school in the week; about 1,000 tons of limestone burnt a year; the church of St Stephen "
    "about 120 feet long with a lofty tower; St Anthony’s well, once in high repute for cures under its patron saint. Llanstephan Cottage near the river, sheltered by rising ground with young plantations, with a view of the bay and grounds opening on the sands; Maesgwynne on an elevated site with a view of the hills; 2,500 acres arable, 2,000 pasture, the rest wood, rocks and waste; the living a perpetual curacy with Llangynog annexed; the scenery pleasing and in many parts beautiful, with wide views over the open bay and the Tywi with its wooded banks.",
    "Wedi i Gadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, gipio castell Caerfyrddin, daethant at Lansteffan, "
    "trechu llu mawr o Eingl-Normaniaid a ddaeth i’w achub, a chipio’r castell; gadawodd Maredudd, a oedd yn ei ofal, "
    "i’r gwarchaewyr osod a dringo eu hysgolion, ac yna â pheiriannau a wnaeth ei hun taflodd hwy i lawr o’r murfylchau, "
    "a chodasant y gwarchae; yn 1216 cipiwyd a dinistriwyd y castell gan Lywelyn ab Iorwerth, ac wedi’i ailgodi "
    "ymosodwyd arno eto gan Lywelyn ap Gruffudd; plwyf o 1,253 o bobl a 5,000 erw, a’r tir comin wedi’i gau dan ddeddf "
    "1807; Plas Llansteffan mewn parc coediog yn goleddfu at Dywi, a Laques, hen gartref teulu Lloyd; roedd gan y "
    "pentref, ymhell o unrhyw ffordd fawr, fwy o deuluoedd cefnog nag unrhyw un arall ger Caerfyrddin; fferi dros Dywi i "
    "Lansaint (Ferryside) ym mhlwyf Llanismel; mae pentref Llan-y-bri yn y plwyf hefyd, a’i hen gapel anwes, a elwir yn "
    "yr hen gofnodion yr Eglwys Farmor, yn gwasanaethu’r Annibynwyr ar y Sul ac ysgol ddyddiol yr Eglwys yn yr wythnos; "
    "llosgid tua 1,000 tunnell o galch y flwyddyn; eglwys Steffan tua 120 troedfedd o hyd gyda thŵr uchel; ffynnon "
    "Antwn, a fu unwaith yn enwog am wella dan ei nawddsant. Llanstephan Cottage ger yr afon, yng nghysgod tir yn codi â phlanhigfeydd ifanc, â golwg ar y bae a’i diroedd yn agor ar y tywod; Maesgwynne ar dir uchel â golwg ar y bryniau; 2,500 erw o dir âr, 2,000 o borfa, a’r gweddill yn goed, creigiau a thir diffaith; y fywoliaeth yn guradiaeth barhaol gyda Llangynog ynghlwm; y golygfeydd yn ddymunol ac yn hardd mewn llawer man, â golwg eang dros y bae agored a Thywi â’i glannau coediog."),
   _BHO + "pp98-111")
_c("f10c-lewis-llangeitho", ("Lewis", "Lewis"), "Llangeitho, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("A parish of 431 people, 8 miles N by E of Lampeter, bounded by the Aeron; about 3,000 acres, two-thirds arable, "
    "about 100 acres of oak and ash woodland; most of the farmers owned the land they farmed; barley and oats; the old "
    "mansions of Court Mawr and Parkea; the village sheltered nearly all round by hills, with a fine view of the Vale "
    "of Aeron; five fairs a year; the church of St Ceitho, rebuilt in 1819, on an isolated wooded spot separated from "
    "the village by the Aeron; a Church school newly built on the glebe; Daniel Rowland buried in the churchyard, with "
    "a plain stone monument to him on the outside wall of the church; in 1777 £600, believed given by Mary Griffiths of "
    "Talley, bought the farm of Gellyddewi, 133 acres, in Pencarreg, for the poor of the Calvinistic Methodists of "
    "Llangeitho, Talley, Llansawel, Caeo and Llanfynydd and for education, its income about £50 a year; the new "
    "meeting-house stood in the village of Llangeitho in the adjoining parish of Llanddewi Brefi. Fairs on 14 March, 7 May, 4 August, 9 October and the first Monday after 12 November; Llangeitho’s share of the Gellyddewi income usually about £15 or £20, divided by the number in need; the poorer members of the large congregation from Llangeitho and other parishes admissible to it.",
    "Plwyf o 431 o bobl, 8 milltir i’r gogledd o Lanbedr Pont Steffan, ac Aeron ar ei ffin; tua 3,000 erw, dwy ran o "
    "dair yn dir âr, tua 100 erw o goed derw ac onn; roedd y rhan fwyaf o’r ffermwyr yn berchen ar y tir a ffermient; "
    "haidd a cheirch; hen blastai Cwrt Mawr a Pharc-rhydderch (Parkea); y pentref yng nghysgod bryniau bron o bob tu, â "
    "golwg braf ar Ddyffryn Aeron; pum ffair y flwyddyn; eglwys Ceitho, a ailgodwyd yn 1819, mewn llecyn coediog ar "
    "wahân, ac Aeron rhyngddi a’r pentref; ysgol Eglwys newydd ar y tir glebe; claddwyd Daniel Rowland yn y fynwent, a "
    "chofeb garreg blaen iddo ar fur allanol yr eglwys; yn 1777 prynwyd fferm Gellidewi, 133 erw, ym Mhencarreg, â £600 "
    "a roddwyd, credir, gan Mary Griffiths o Dalyllychau, er budd tlodion y Methodistiaid Calfinaidd yn Llangeitho, "
    "Talyllychau, Llansawel, Caeo a Llanfynydd ac er addysg, a’i hincwm tua £50 y flwyddyn; safai’r tŷ cwrdd newydd ym "
    "mhentref Llangeitho ym mhlwyf cyfagos Llanddewi Brefi. Ffeiriau ar 14 Mawrth, 7 Mai, 4 Awst, 9 Hydref a’r dydd Llun cyntaf wedi 12 Tachwedd; cyfran Llangeitho o incwm Gellidewi fel arfer tua £15 neu £20, wedi’i rhannu yn ôl yr angen; tlodion y gynulleidfa fawr o Langeitho a phlwyfi eraill yn gymwys iddi."),
   _BHO + "pp24-36")
_c("f10c-lewis-britonferry", ("Lewis", "Lewis"), "Briton Ferry, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("A parish of 718 people, 2 miles SW of Neath, called in Welsh Llansawyl; named from an ancient ferry over the Neath "
    "kept from time immemorial, the fare a penny a man and a penny a horse, saving riders and walkers seven or eight "
    "miles on the way to Swansea; the river improved at a cost of over £4,000 raised by the owners of coal, copper and "
    "iron works so that ships of 350 tons could reach Neath at spring tides, with a further act in 1843; the Neath "
    "canal, about fourteen miles long, ends here, its wharfs at Giant’s Grave; powerful rolling mills built in 1847, "
    "with an engine of 300 horse power, turning iron of the Vale of Neath into bars; an act of 1847 for a branch of "
    "the South Wales railway to Briton Ferry; the arbutus, myrtle and magnolia grow in the open air; the Vernon Arms "
    "on the river bank; the mansion of Briton Ferry for many generations the home of the Mansels; the Briton Ferry "
    "estate, once nearly 40,000 acres in some forty parishes, passed to the Earl of Jersey, who reduced it to about "
    "8,000 acres and owned the whole parish; the church about sixty feet by twenty, its churchyard celebrated in an "
    "elegy by the poet Mason, who visited Baglan House with Gray. Other mansions Rock House, Craig Vawr House, Court Sart, Upper House and Baglan Bay; the mansion then occupied by George Frederic Muntz, MP for Birmingham; Lewis expected it to become a favourite resort for families; a bridge over the river and a road across the Burrows to Swansea were in contemplation, saving seven or eight miles on the coach route.",
    "Plwyf o 718 o bobl, 2 filltir i’r de-orllewin o Gastell-nedd, a elwir yn Gymraeg Llansawyl; daw’r enw o hen fferi "
    "dros afon Nedd a gadwyd er cyn cof, ceiniog i ddyn a cheiniog i geffyl, a arbedai saith neu wyth milltir i "
    "farchogion a cherddwyr ar y ffordd i Abertawe; gwellwyd yr afon am dros £4,000 a godwyd gan berchnogion gweithfeydd "
    "glo, copr a haearn fel y gallai llongau 350 tunnell gyrraedd Castell-nedd ar y llanw mawr, a deddf arall yn 1843; "
    "mae camlas Nedd, tua phedair milltir ar ddeg o hyd, yn gorffen yma, a’i glanfeydd yn Giant’s Grave; codwyd melinau "
    "rholio nerthol yn 1847, ag injan 300 marchnerth, i droi haearn Cwm Nedd yn fariau; deddf 1847 am gangen o "
    "reilffordd De Cymru i Lansawel; mae’r fefusen goed, y myrtwydd a’r fagnolia yn tyfu yn yr awyr agored; y Vernon "
    "Arms ar lan yr afon; plasty Llansawel yn gartref i’r Manseliaid am genedlaethau; aeth stad Llansawel, unwaith bron "
    "40,000 erw mewn tua deugain plwyf, i Iarll Jersey, a’i lleihaodd i tua 8,000 erw ac a oedd yn berchen ar yr holl "
    "blwyf; yr eglwys tua thrigain troedfedd wrth ugain, a’i mynwent wedi’i chanu mewn marwnad gan y bardd Mason, a "
    "ymwelai â Thŷ Baglan gyda Gray. Plastai eraill Rock House, Craig Fawr, Court Sart, Upper House a Bae Baglan; y plasty yn nwylo George Frederic Muntz, AS Birmingham; disgwyliai Lewis iddo ddod yn hoff gyrchfan teuluoedd; roedd sôn am bont dros yr afon a ffordd dros y Twyni i Abertawe, gan arbed saith neu wyth milltir ar ffordd y goets."),
   _BHO + "pp125-130")
_c("f10c-lewis-presteigne", ("Lewis", "Lewis"), "Presteign, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Charles I, retreating before Cromwell, passed two nights at the house of Nicholas Taylor at the Lower Heath, near "
    "‘the King’s Turning’, where he turned over the hills to Newtown; the town at the western end of a fertile vale, "
    "parted from Herefordshire by the Lug, crossed by an ancient bridge of three small arches; the High Street from "
    "Leominster towards Knighton and Rhayader, with Broad Street and St David’s Street; Warden, a low hill west of the "
    "town, once the site of a castle, given by the Earl of Oxford and laid out in walks; the Lug famed for trout and "
    "grayling; the woollen manufacture given up; trade chiefly in malt, with timber, and coal from the Clee Hill and by "
    "tramroad to Kington; a central depot for the shops of the country five miles round; the market moved from Saturday "
    "to Tuesday in May 1841; by a statute of 35 and 36 Henry VIII the assizes and quarter sessions were to be held "
    "alternately at New Radnor and Presteigne, and later the assizes were always held here; the church of St Andrew, "
    "spacious, with a square west tower, six pointed arches each side on octagonal pillars, and an altar-piece of "
    "tapestry of the Entry into Jerusalem given in 1737 by Richard Owen; an organ given in 1819 by Robert Edwards; the "
    "free grammar school founded in 1565 by John Beddoes, once a clothier of the town, endowed with houses and "
    "seventy-seven acres, teaching about sixty boys in St David’s Street. A borough by prescription, with a crown manor styled ‘the Lordship, Manor, and Borough of Presteign’, a bailiff and two constables appointed yearly at the court leet; the township in the wards of High Street, St David’s Street, Broad Street and Hereford Street; the suburb of Frog Street across the Lug; one of the new county debt courts fixed here in 1847; the south aisle forms a second chancel claimed by the parishioners; Richard Owen also gave two silver salvers for the communion bread; the school-house could hold ninety children.",
    "Treuliodd Siarl I, ar ffo rhag Cromwell, ddwy noson yn nhŷ Nicholas Taylor yn y Lower Heath, ger ‘the King’s "
    "Turning’, lle trodd dros y bryniau i’r Drenewydd; y dref ym mhen gorllewinol dyffryn ffrwythlon, a Llugwy rhyngddi "
    "a Swydd Henffordd, gyda hen bont o dri bwa bach; y Stryd Fawr o Lanllieni tua Thref-y-clawdd a Rhaeadr, gyda Broad "
    "Street a St David’s Street; Warden, bryn isel i’r gorllewin, lle bu castell, a roddwyd gan Iarll Rhydychen a’i "
    "osod yn rhodfeydd; Llugwy yn enwog am frithyll a glasgangen; rhoddwyd y gorau i’r gwaith gwlân; masnach yn bennaf "
    "mewn brag, gyda choed, a glo o’r Clee Hill ac ar dramffordd i Kington; canolfan i siopau’r wlad am bum milltir o "
    "gwmpas; symudwyd y farchnad o ddydd Sadwrn i ddydd Mawrth ym mis Mai 1841; dan statud 35 a 36 Harri VIII cynhelid y "
    "brawdlysoedd a’r sesiynau chwarter bob yn ail ym Maesyfed Newydd a Llanandras, ac yn ddiweddarach yma bob tro; "
    "eglwys Andras, yn eang, gyda thŵr sgwâr yn y gorllewin, chwe bwa pigfain bob ochr ar bileri wythochrog, a thapestri "
    "o’r Mynediad i Jerwsalem uwch yr allor a roddwyd yn 1737 gan Richard Owen; organ a roddwyd yn 1819 gan Robert "
    "Edwards; yr ysgol ramadeg rad a sefydlwyd yn 1565 gan John Beddoes, dilledydd o’r dref gynt, a’i gwaddoli â thai a "
    "saith deg saith erw, yn dysgu tua thrigain o fechgyn yn St David’s Street. Bwrdeistref drwy arfer, gyda maenor y goron a elwid ‘the Lordship, Manor, and Borough of Presteign’, beili a dau gwnstabl a benodid bob blwyddyn yn y llys lît; y drefgordd yn wardiau High Street, St David’s Street, Broad Street a Hereford Street; maestref Frog Street dros Llugwy; sefydlwyd un o’r llysoedd dyledion sirol newydd yma yn 1847; mae’r ystlys ddeheuol yn ail gangell a hawliai’r plwyfolion; rhoddodd Richard Owen hefyd ddwy ddysgl arian i fara’r cymun; gallai tŷ’r ysgol ddal naw deg o blant."),
   _BHO + "pp324-330")

# ---------------------------------------------------------------- Dictionary of Welsh Biography
_c("f10c-dwb-myfyr", ("DWB", "Y Bywgraffiadur"), "Jones, Owen (Owain Myfyr; 1741–1814)", _DWB,
   ("Born 3 September 1741 at Llanfihangel Glyn Myfyr; went to London as a young man as apprentice to a skinner and "
    "became wealthy; in 1768, with Robin Ddu o Fôn, copied the work of Dafydd ap Gwilym from the Morris brothers’ "
    "manuscripts; one of the editors of Dafydd ap Gwilym’s work in 1789; in 1801 two large volumes of The Myvyrian "
    "Archaiology of Wales appeared, with the works of the Cynfeirdd and the Gogynfeirdd and the Bruts, and a third in "
    "1807; he spent thousands of pounds supporting the poets and writers of Wales, and must be ranked among the chief "
    "benefactors of Welsh scholarship. His manuscripts and papers are in the British Library.",
    "Ganed 3 Medi 1741 yn Llanfihangel Glyn Myfyr; aeth i Lundain yn ŵr ifanc yn brentis i grwynwr a daeth yn gyfoethog; "
    "yn 1768, gyda Robin Ddu o Fôn, copïodd waith Dafydd ap Gwilym o lawysgrifau’r Morrisiaid; un o olygyddion gwaith "
    "Dafydd ap Gwilym yn 1789; yn 1801 ymddangosodd dwy gyfrol fawr The Myvyrian Archaiology of Wales, gyda gwaith y "
    "Cynfeirdd a’r Gogynfeirdd a’r Brutiau, a’r drydedd yn 1807; gwariodd filoedd o bunnoedd yn cynnal beirdd a llenorion "
    "Cymru, ac y mae ymhlith prif gymwynaswyr ysgolheictod Cymraeg. Mae ei lawysgrifau a’i bapurau yn y Llyfrgell Brydeinig."),
   "https://biography.wales/article/s-JONE-OWE-1741")
_c("f10c-dwb-rrees", ("DWB", "Y Bywgraffiadur"), "Rees, Rice (1804–1839), cleric and scholar", _DWB,
   ("Born 31 March 1804 at Ton near Llandovery; at Jesus College, Oxford, from 1822 and a Fellow in 1828; lecturer in "
    "Welsh and librarian at St David’s College, Lampeter; his book The Welsh Saints, called by J. E. Lloyd ‘full and "
    "illuminating’, remains the standard authority on the subject; it began as a prize essay at the Carmarthen "
    "eisteddfod of 1835 and was enlarged into a book in 1836, published by his brother William Rees; he died on 20 May "
    "1839 and was buried at Llandingad. Appointed bishop’s chaplain in 1838; he died suddenly at Newbridge on Wye on his way from Cascob to Lampeter.",
    "Ganed 31 Mawrth 1804 yn y Tonn ger Llanymddyfri; yng Ngholeg Iesu, Rhydychen, o 1822 ac yn Gymrawd yn 1828; "
    "darlithydd Cymraeg a llyfrgellydd yng Ngholeg Dewi Sant, Llanbedr; mae ei lyfr The Welsh Saints, ‘llawn a "
    "goleuedig’ yng ngeiriau J. E. Lloyd, yn awdurdod safonol ar y pwnc o hyd; traethawd buddugol yn eisteddfod "
    "Caerfyrddin 1835 ydoedd i ddechrau, a’i helaethu’n llyfr yn 1836, a gyhoeddwyd gan ei frawd William Rees; bu farw ar "
    "20 Mai 1839 a’i gladdu yn Llandingad. Penodwyd yn gaplan i’r esgob yn 1838; bu farw’n sydyn yn y Bont Newydd ar Wy ar ei ffordd o Gasgob i Lanbedr."),
   "https://biography.wales/article/s-REES-RIC-1804")
_c("f10c-dwb-taliesin", ("DWB", "Y Bywgraffiadur"), "Williams, Taliesin (Taliesin ab Iolo; 1787–1847)", _DWB,
   ("Son of Iolo Morganwg; he received his father’s manuscripts, spent years arranging and binding them into volumes, "
    "and made a selection from them, published by the Welsh MSS. Society in 1848 under the title Iolo Manuscripts; a "
    "prominent figure in the Welsh life of Merthyr Tydfil; he won the chair at the Cardiff eisteddfod of 1834.",
    "Mab Iolo Morganwg; derbyniodd lawysgrifau ei dad, treuliodd flynyddoedd yn eu trefnu a’u rhwymo’n gyfrolau, a "
    "gwnaeth ddetholiad ohonynt, a gyhoeddwyd gan Gymdeithas y Llawysgrifau Cymreig yn 1848 dan y teitl Iolo "
    "Manuscripts; ffigwr amlwg ym mywyd Cymraeg Merthyr Tudful; enillodd y gadair yn eisteddfod Caerdydd 1834."),
   "https://biography.wales/article/s-WILL-TAL-1787")
_c("f10c-dwb-telford", ("DWB", "Y Bywgraffiadur"), "Telford, Thomas (1757–1834), civil engineer", _DWB,
   ("Born on 9 August 1757 at Westerkirk in Dumfriesshire, a shepherd’s son, and began as apprentice to a stonemason; "
    "engineer to the Ellesmere Canal from 1793, building the aqueducts at Chirk and Pontcysyllte; asked by the "
    "Government to attend to the Shrewsbury–Holyhead road, the Irish mail route, and to a bridge over the Menai to "
    "replace the Bangor ferry; the Menai suspension bridge begun in August 1819 and practically complete by April 1825; "
    "a similar bridge at Conwy in 1822–26; he died in London on 2 September 1834 and was buried in Westminster Abbey. The Ellesmere Canal was intended to link the Mersey, Dee and Severn; Pontcysyllte occupied 1795–1805, and the aqueducts were described as ‘among the boldest efforts of human invention in modern times’.",
    "Ganed 9 Awst 1757 yn Westerkirk yn Swydd Dumfries, yn fab i fugail, a dechreuodd yn brentis i saer maen; peiriannydd "
    "Camlas Ellesmere o 1793, a gododd draphontydd dŵr y Waun a Phontcysyllte; gofynnodd y Llywodraeth iddo ofalu am "
    "ffordd Amwythig–Caergybi, llwybr post Iwerddon, ac am bont dros y Fenai yn lle fferi Bangor; dechreuwyd pont grog y "
    "Fenai ym mis Awst 1819 a bu bron yn gyflawn erbyn Ebrill 1825; pont debyg yng Nghonwy yn 1822–26; bu farw yn "
    "Llundain ar 2 Medi 1834 a’i gladdu yn Abaty Westminster. Bwriadwyd Camlas Ellesmere i gysylltu Merswy, Dyfrdwy a Hafren; bu Pontcysyllte ar waith 1795–1805, a disgrifiwyd y traphontydd fel ‘ymhlith ymdrechion mwyaf beiddgar dyfeisgarwch dyn yn yr oes fodern’."),
   "https://biography.wales/article/s-TELF-THO-1757")
_c("f10c-dwb-llawdden", ("DWB", "Y Bywgraffiadur"), "Llawdden or Ieuan Llawdden (fl. 1450)", _DWB,
   ("A cywyddwr who wrote between 1450 and 1480; his cywydd to Ieuan Gwyn ap Gwilym Fwyaf shows he was a native of "
    "Loughor, though he was known as ‘Llawdden of Machynlleth’; most of his poems were written for the families of "
    "Thomas ap Rhosier of Hergest and of Phylip ap Rhys and Maredudd Fychan of Maelienydd; he was at the Carmarthen "
    "eisteddfod of 1451; his works are in manuscripts of the 16th and 17th centuries; his burial place is traditionally "
    "believed to be Llanuwchllyn.",
    "Cywyddwr a ganai rhwng 1450 a 1480; dengys ei gywydd i Ieuan Gwyn ap Gwilym Fwyaf ei fod yn frodor o Gasllwchwr, er "
    "mai ‘Llawdden o Fachynlleth’ y’i gelwid; canodd y rhan fwyaf o’i gerddi i deuluoedd Thomas ap Rhosier o Hergest a "
    "Phylip ap Rhys a Maredudd Fychan o Faelienydd; bu yn eisteddfod Caerfyrddin 1451; mae ei waith mewn llawysgrifau o’r "
    "16eg a’r 17eg ganrif; yn ôl traddodiad fe’i claddwyd yn Llanuwchllyn."),
   "https://biography.wales/article/s-LLAW-DDE-1450")
_c("f10c-dwb-dmorg", ("DWB", "Y Bywgraffiadur"), "Jones, David Watkin (Dafydd Morganwg, 1832–1905)", _DWB,
   ("Born at Merthyr Tydfil on 14 February 1832; at work underground before he was ten; an underground fireman by 1859, "
    "the year of his first eisteddfod success; for thirty years coal inspector for the Compagnie Générale "
    "Transatlantique; his chief eisteddfod successes at Machynlleth 1870, Llanberis 1878 and Cardiff 1883; Hanes "
    "Morganwg, a history of Glamorgan, in 1874; his best-known work Yr Ysgol Farddol, a textbook of Welsh prosody, first "
    "published in 1869; also a Welsh grammar, Yr Ysgol Gymreig; first president of the Cardiff Cymmrodorion in 1888; "
    "died at Cardiff on 25 April 1905.",
    "Ganed ym Merthyr Tudful ar 14 Chwefror 1832; yn gweithio dan ddaear cyn ei fod yn ddeg oed; yn daniwr dan ddaear "
    "erbyn 1859, blwyddyn ei lwyddiant eisteddfodol cyntaf; am ddeng mlynedd ar hugain yn arolygydd glo i’r Compagnie "
    "Générale Transatlantique; ei brif lwyddiannau eisteddfodol ym Machynlleth 1870, Llanberis 1878 a Chaerdydd 1883; "
    "Hanes Morganwg yn 1874; ei waith enwocaf Yr Ysgol Farddol, gwerslyfr cerdd dafod, a gyhoeddwyd gyntaf yn 1869; "
    "hefyd gramadeg, Yr Ysgol Gymreig; llywydd cyntaf Cymmrodorion Caerdydd yn 1888; bu farw yng Nghaerdydd ar 25 "
    "Ebrill 1905."),
   "https://biography.wales/article/s-JONE-WAT-1832")
_c("f10c-dwb-rowland", ("DWB", "Y Bywgraffiadur"), "Rowland, Daniel (1713–1790), Methodist cleric", _DWB,
   ("Born at Pantybeudy, Nantcwnlle, son of Daniel and Janet Rowland, his father holding the living of Nantcwnlle and "
    "Llangeitho; by tradition educated at Hereford grammar school; deacon in 1734 and priest in 1735, curate to his "
    "brother John; in 1734 he married Eleanor Davies of Caer-llugest; on the advice of Philip Pugh he preached grace "
    "rather than the law, and began to travel up and down the country; in 1760 his son was given the living of "
    "Llangeitho and for a time he was his son’s curate, building a meeting-house near the parish church; in 1767 the "
    "parishioners of Nantcwnlle asked for his return; small books of his sermons in 1739, 1762, 1772 (two volumes) and "
    "1775, some translated into English in 1774, 1775 and 1788; hymns in Llwybur Hyffordd (1740), nineteen in Hymnau "
    "Duwiol (1744), his own small Hymnau Duwiol in 1745, and Pum Pregeth ac Amryw o Hymnau in 1772; he also translated "
    "Aceldama (1759), Wetherall’s Fifteen Sermons (1762) and Boston’s The Crook in the Lot (1769); he died on 16 "
    "October 1790 and was buried at Llangeitho on 20 October, aged 77 by the parish register.",
    "Ganed ym Mhantybeudy, Nantcwnlle, yn fab i Daniel a Janet Rowland, a’i dad yn dal bywoliaeth Nantcwnlle a "
    "Llangeitho; yn ôl traddodiad addysgwyd ef yn ysgol ramadeg Henffordd; yn ddiacon yn 1734 ac yn offeiriad yn 1735, "
    "yn gurad i’w frawd John; yn 1734 priododd Eleanor Davies o Gaer-llugest; ar gyngor Philip Pugh pregethai ras yn "
    "hytrach na’r ddeddf, a dechreuodd deithio’r wlad; yn 1760 rhoddwyd bywoliaeth Llangeitho i’w fab a bu’n gurad i’w "
    "fab am gyfnod, gan godi tŷ cwrdd ger eglwys y plwyf; yn 1767 gofynnodd plwyfolion Nantcwnlle am ei gael yn ôl; "
    "llyfrau bach o’i bregethau yn 1739, 1762, 1772 (dwy gyfrol) a 1775, rhai wedi’u cyfieithu i’r Saesneg yn 1774, 1775 "
    "a 1788; emynau yn Llwybur Hyffordd (1740), pedwar ar bymtheg yn Hymnau Duwiol (1744), ei Hymnau Duwiol bach ei hun "
    "yn 1745, a Pum Pregeth ac Amryw o Hymnau yn 1772; cyfieithodd hefyd Aceldama (1759), Pymtheg Pregeth Wetherall "
    "(1762) a The Crook in the Lot gan Boston (1769); bu farw ar 16 Hydref 1790 a’i gladdu yn Llangeitho ar 20 Hydref, "
    "yn 77 oed yn ôl cofrestr y plwyf."),
   "https://biography.wales/article/s-ROWL-DAN-1713")
_c("f10c-dwb-davis", ("DWB", "Y Bywgraffiadur"), "Davis family, of Hirwaun, Aberdare and Ferndale, coalowners", _DWB,
   ("David Davis, senior (1797–1866), born at Llanddeusant; apprenticed to his uncle Lewis Lewis, grocer and draper of "
    "Merthyr Tydfil, then opened his own shop at Hirwaun and married Mary Lewis; mainstays of the young Welsh Wesleyan "
    "cause at Hirwaun; opened a small coal level on Cefn Rhigos, with its wharf at Briton Ferry, sold in 1847; leased "
    "steam-coal seams on the Blaengwawr estate at Aberaman and began sinking there in 1843, sending coal to Cardiff by "
    "canal (1845) and by the Taff Vale Railway (1847); promoted the Welsh Wesleyan chapel at Aberdare in 1850; began a "
    "pit at Aber-cwmboi about 1851; then turned to the Rhondda Fach, unexploited and almost trackless, and after costly "
    "failures struck a good seam at Ferndale, the plant horse-hauled over the ridge from Aberdare; in 1865 with other "
    "coalowners opened a new dock at Penarth in protest at the Bute Docks charges; in 1866 took his sons David, Lewis, "
    "Frederick and William into partnership as Davis and Sons; died on 19 May 1866, aged 69, and was buried at St "
    "John’s, Aberdare; after his death the firm opened more pits at Ferndale; William retired in 1867 and Frederick died "
    "in 1876, and the two surviving brothers carried the business on.",
    "David Davis, yr hynaf (1797–1866), a aned yn Llanddeusant; yn brentis i’w ewythr Lewis Lewis, groser a dilledydd "
    "ym Merthyr Tudful, yna agorodd ei siop ei hun yn Hirwaun a phriodi Mary Lewis; colofnau’r achos Wesleaidd Cymraeg "
    "ifanc yn Hirwaun; agorodd lefel lo fach ar Gefn Rhigos, a’i glanfa yn Llansawel, a werthwyd yn 1847; cymerodd brydles "
    "ar wythiennau glo ager stad Blaengwawr yn Aberaman a dechrau suddo yno yn 1843, gan anfon glo i Gaerdydd ar y gamlas "
    "(1845) ac ar Reilffordd Cwm Taf (1847); hyrwyddodd gapel Wesleaidd Cymraeg Aberdâr yn 1850; dechreuodd bwll yn "
    "Aber-cwm-boi tua 1851; yna trodd at y Rhondda Fach, heb ei chyffwrdd a bron heb lwybr, ac wedi methiannau drud "
    "trawodd wythïen dda yng Nglynrhedynog, a’r peiriannau’n cael eu llusgo gan geffylau dros y grib o Aberdâr; yn 1865 "
    "agorodd ddoc newydd ym Mhenarth gyda pherchnogion glo eraill i brotestio yn erbyn prisiau Dociau Bute; yn 1866 "
    "cymerodd ei feibion David, Lewis, Frederick a William yn bartneriaid, Davis and Sons; bu farw ar 19 Mai 1866, yn 69 "
    "oed, a’i gladdu yn eglwys Sant Ioan, Aberdâr; wedi ei farw agorodd y cwmni ragor o byllau yng Nglynrhedynog; "
    "ymddeolodd William yn 1867 a bu farw Frederick yn 1876, a pharhaodd y ddau frawd arall â’r busnes."),
   "https://biography.wales/article/s1-DAVI-HIR-1797")

# ---------------------------------------------------------------- other sources
_c("f10c-lb-stanley", ("Cadw", "Cadw"), "Stanley Embankment, Valley (listed building 19231, Grade II)",
   ("Cadw listing description, on British Listed Buildings", "Disgrifiad rhestru Cadw, ar British Listed Buildings"),
   ("After the Act of Union of 1801 a programme was begun to improve the roads between London and Dublin; Telford was "
    "commissioned in 1811 to survey the London–Holyhead roads and began the northern stretch at Shrewsbury in 1817; the "
    "Stanley Embankment, designed by Telford and built by Gill and Hodges, was begun in 1815 and finished in 1822, "
    "carrying the new road across the strait to Holy Island; further work in the late 1840s carried the railway across "
    "it, the first trains running between Llanfairpwllgwyngyll and Holyhead in the summer of 1849; it is 1,189 m (1,300 "
    "yards) long and 4.87 m (16 ft) high, 34.75 m (114 ft) wide at the base tapering to 10.36 m (34 ft) at the top; the "
    "A5 runs along its east side and the Euston–Holyhead railway on the west, divided by a tall rubble wall; listed on "
    "19 January 1998 as a good example of Telford’s design work for the A5 and of immense local importance.",
    "Wedi Deddf Uno 1801 dechreuwyd rhaglen i wella’r ffyrdd rhwng Llundain a Dulyn; comisiynwyd Telford yn 1811 i "
    "arolygu ffyrdd Llundain–Caergybi a dechreuodd y rhan ogleddol yn Amwythig yn 1817; dechreuwyd y Cob, Arglawdd "
    "Stanley, a gynlluniwyd gan Telford ac a godwyd gan Gill a Hodges, yn 1815 a’i orffen yn 1822, i gludo’r ffordd "
    "newydd dros y culfor i Ynys Gybi; yn niwedd y 1840au aed â’r rheilffordd drosto, a’r trenau cyntaf yn rhedeg rhwng "
    "Llanfairpwllgwyngyll a Chaergybi yn haf 1849; mae’n 1,189 m (1,300 llath) o hyd a 4.87 m (16 troedfedd) o uchder, "
    "34.75 m (114 troedfedd) o led yn y gwaelod ac yn culhau i 10.36 m (34 troedfedd) ar y brig; mae’r A5 ar ei ochr "
    "ddwyreiniol a rheilffordd Euston–Caergybi ar y gorllewin, a mur rwbel uchel rhyngddynt; rhestrwyd ar 19 Ionawr 1998 "
    "yn enghraifft dda o waith dylunio Telford ar yr A5 ac o bwys lleol aruthrol."),
   "https://britishlistedbuildings.co.uk/300019231-stanley-embankment-valley")
_c("f10c-museum-teilo", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "St Teilo’s Church",
   ("Amgueddfa Cymru – Museum Wales, St Fagans National Museum of History",
    "Amgueddfa Cymru, Sain Ffagan Amgueddfa Werin Cymru"),
   ("Believed built in the late 12th or 13th century on the site of an earlier church; the nave and chancel are the "
    "oldest parts; small chapels added on the north and south of the chancel in the 14th century, and a south aisle "
    "in the late 14th or early 15th; roof timbers of early 15th-century design; the west wall altered in the early 18th "
    "century (datestone 1736) and box pews and a three-decker pulpit put in in 1810; the stone font, perhaps of the "
    "13th century or earlier, probably the oldest feature; refurbished as it may have looked about 1530, with rood "
    "screen and loft, altars, carvings and brightly coloured wall paintings; original location Llandeilo Tal-y-bont, "
    "near Pontarddulais; moved to St Fagans 1984–5 and opened to the public in 2007.",
    "Credir i’r eglwys gael ei chodi yn niwedd y 12fed ganrif neu’r 13eg ar safle eglwys gynharach; y corff a’r gangell "
    "yw’r rhannau hynaf; ychwanegwyd capeli bach i’r gogledd a’r de o’r gangell yn y 14eg ganrif, ac ystlys ddeheuol yn "
    "niwedd y 14eg neu ddechrau’r 15fed; coed to o gynllun dechrau’r 15fed ganrif; newidiwyd y mur gorllewinol yn "
    "nechrau’r 18fed ganrif (carreg ddyddiad 1736) a gosodwyd corau caeedig a phulpud trillawr yn 1810; y fedyddfaen "
    "garreg, o’r 13eg ganrif neu’n gynharach efallai, yw’r nodwedd hynaf yn ôl pob tebyg; fe’i hadferwyd fel yr oedd tua "
    "1530, gyda chroglen a llofft y grog, allorau, cerfiadau a phaentiadau lliwgar ar y muriau; y safle gwreiddiol oedd "
    "Llandeilo Tal-y-bont, ger Pontarddulais; symudwyd i Sain Ffagan yn 1984–5 ac agorwyd i’r cyhoedd yn 2007."),
   "https://museum.wales/stfagans/buildings/st_teilos_church/")
_c("f10c-rct-ferndale", ("RCT", "RhCT"), "Ferndale",
   ("Rhondda Cynon Taf Heritage Trail, Rhondda Cynon Taf County Borough Council",
    "Llwybr Treftadaeth Rhondda Cynon Taf, Cyngor Bwrdeistref Sirol Rhondda Cynon Taf"),
   ("After the death of David Davis senior in 1866 and the explosions of 1867 and 1869 the Ferndale concerns began to "
    "founder, many miners drifted away, and Lewis Davis moved to Ferndale, building Brynderwen House, to supervise the "
    "work himself; in the 1869 explosion it was the men of the Duffryn section who were killed, while those in the "
    "Rhondda and Glo-bach sections escaped; Ferndale was then the only colliery nearby working the Aberdare steam coal, "
    "known as a ‘fiery coal’; the pit was worked only with locked safety lamps and no shot-firing in working hours; "
    "the inspector thought the gas came from the unworked two-feet-nine seam some ten or twelve yards above the Four "
    "Feet, and recommended working the two seams together; in 1896 alone thirteen men died underground in separate "
    "accidents; a photograph shows a striker searching the tips for coal in the 1921 strike. The Merthyr Express described the crowds at the pithead identifying loved ones, the daily procession of bodies, and a girl who had followed one brother to the grave on Wednesday and another on Thursday while her father and third brother were still in the pit; the minute book of the Disaster Committee has been digitised and can be seen at the three main libraries.",
    "Wedi marw David Davis yr hynaf yn 1866 a ffrwydradau 1867 a 1869 dechreuodd gweithfeydd Glynrhedynog wanhau, aeth "
    "llawer o lowyr i ffwrdd, a symudodd Lewis Davis i Lynrhedynog, gan godi Tŷ Brynderwen, i oruchwylio’r gwaith ei "
    "hun; yn ffrwydrad 1869 dynion rhan y Duffryn a laddwyd, a dihangodd rhai rhannau’r Rhondda a’r Glo-bach; "
    "Glynrhedynog oedd yr unig lofa gerllaw a weithiai lo ager Aberdâr, a elwid yn ‘lo tanllyd’; gweithid y pwll â "
    "lampau diogel ar glo yn unig, heb danio ffrwydron yn oriau gwaith; tybiai’r arolygydd fod y nwy’n dod o wythïen "
    "dwy-droedfedd-naw heb ei gweithio rhyw ddeg neu ddeuddeg llath uwchben y Pedair Troedfedd, ac argymhellodd weithio’r "
    "ddwy wythïen gyda’i gilydd; yn 1896 yn unig bu farw tri ar ddeg o ddynion dan ddaear mewn damweiniau ar wahân; "
    "dengys llun streiciwr yn chwilio’r tomenni am lo yn streic 1921. Disgrifiodd y Merthyr Express y tyrfaoedd wrth ben y pwll yn adnabod eu hanwyliaid, gorymdaith feunyddiol y cyrff, a merch a ddilynodd un brawd i’r bedd ddydd Mercher ac un arall ddydd Iau tra oedd ei thad a’i thrydydd brawd yn y pwll o hyd; digidwyd llyfr cofnodion Pwyllgor y Trychineb a gellir ei weld yn y tair prif lyfrgell."),
   "https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/ferndale.html")
_c("f10c-wxm-gresford", ("Wrexham Council", "Cyngor Wrecsam"), "266 lives lost for coal – Gresford Colliery disaster 90 years on",
   ("Wrexham County Borough Council News, 20 September 2024", "Newyddion Cyngor Bwrdeistref Sirol Wrecsam, 20 Medi 2024"),
   ("On the evening of Friday 21 September 1934 miners went down into the Dennis section; it was particularly busy as "
    "many were ‘doubling up’ so as to be free to watch the Wrexham match on the Saturday afternoon; the explosion came "
    "at 2.08 am; Edward Williams, engine attendant at the Dennis, recalled: ‘It came nearer like thunder and then the "
    "place was all black. You couldn’t see anything.’; over 200 rescue workers went down, and recovered 11 bodies, three "
    "of them of the first rescue team; one rescuer described the mine as ‘just like hell’; crowds gathered at the mine; "
    "after 40 hours the shafts were closed at 6 pm on the Sunday; the explosion left 200 widowed, 800 fatherless and "
    "1,600 jobless; it was six months until the mine reopened; the King sent word, and a relief fund raised more than "
    "£550,000; almost every village in the county borough lost someone; the annual memorial service is held at the "
    "Miners’ Wheel Memorial, Bluebell Lane, Pandy.",
    "Nos Wener 21 Medi 1934 aeth glowyr i lawr i ran y Dennis; roedd hi’n arbennig o brysur gan fod llawer yn ‘dyblu’ er "
    "mwyn bod yn rhydd i wylio gêm Wrecsam brynhawn Sadwrn; daeth y ffrwydrad am 2.08 y bore; cofiai Edward Williams, "
    "gofalwr injan y Dennis: ‘It came nearer like thunder and then the place was all black. You couldn’t see "
    "anything.’; aeth dros 200 o achubwyr i lawr, a chael hyd i 11 corff, tri ohonynt o’r tîm achub cyntaf; disgrifiodd "
    "un achubwr y pwll fel ‘just like hell’; ymgasglodd tyrfaoedd wrth y pwll; wedi 40 awr caewyd y siafftiau am 6 yr "
    "hwyr ddydd Sul; gadawodd y ffrwydrad 200 o wragedd gweddw, 800 o blant heb dad a 1,600 heb waith; bu chwe mis cyn i’r "
    "pwll ailagor; anfonodd y Brenin air, a chododd cronfa gymorth dros £550,000; collodd bron pob pentref yn y "
    "fwrdeistref sirol rywun; cynhelir y gwasanaeth coffa blynyddol wrth Gofeb Olwyn y Glowyr, Bluebell Lane, Pandy."),
   "https://news.wrexham.gov.uk/266-lives-lost-for-coal-gresford-colliery-disaster-90-years-on/")
_c("f10c-gerald-neath", ("Gerald", "Gerallt"), "The Itinerary through Wales, book I, chapter VIII: the rivers Avon and Neath, Swansea and Gower, with Hoare’s notes", _GER,
   ("Not far from Margam they forded the Afan, and under the guidance of Morgan, eldest son of Caradog, went along the "
    "shore to the Neath, the most dangerous river in south Wales for its quicksands; Gerald’s own pack-horse, going by "
    "the lower way near the sea, alone sank into the quicksand and was pulled out with great difficulty, with some "
    "damage to the baggage and books; hurrying over the sands against the advice of their guide, they had severe falls; "
    "the fords change with every monthly tide, so they did not try the ford but crossed in a boat, leaving the "
    "monastery of Neath on their right; Hoare’s note: they were probably ferried over at the place now called Briton "
    "Ferry, then crossed the Tawe and spent the night at Swansea castle; Gerald then says that ‘a short time before "
    "our days’ a thing worthy of note had happened ‘in these parts’, which Elidorus, a priest, affirmed had befallen himself.",
    "Heb fod ymhell o Fargam rhydiasant Afan, a than arweiniad Morgan, mab hynaf Caradog, aethant ar hyd y traeth at "
    "afon Nedd, yr afon beryclaf yn ne Cymru oherwydd ei thywod sugn; suddodd ceffyl pwn Gerallt ei hun, a aeth ar hyd y "
    "ffordd isaf ger y môr, ar ei ben ei hun i’r tywod a’i dynnu allan ag anhawster mawr, gan niweidio peth ar y pac a’r "
    "llyfrau; wrth frysio dros y tywod yn groes i gyngor eu harweinydd cawsant godymau cas; mae’r rhydau’n newid gyda "
    "phob llanw misol, felly ni cheisiwyd y rhyd ond croesi mewn cwch, gan adael mynachlog Nedd ar y dde; nodyn Hoare: "
    "cawsant eu cludo drosodd, yn ôl pob tebyg, yn y fan a elwir bellach yn Llansawel (Briton Ferry), yna croesi Tawe a "
    "threulio’r nos yng nghastell Abertawe; yna dywed Gerallt fod peth gwerth sylw wedi digwydd ‘yn y parthau hyn’ "
    "ychydig cyn ei ddyddiau, a dystiai Elidorus, offeiriad, a ddigwyddodd iddo ef ei hun."),
   _GURL)
_c("f10c-gerald-elidyr", ("Gerald", "Gerallt"), "The Itinerary through Wales, book I, chapter VIII: Elidorus and the language of the little people", _GER,
   ("The words Elidyr remembered were, as Bishop David had often told Gerald, very like the Greek: Ydor ydorum, ‘bring "
    "water’, and Halgein ydorum, ‘bring salt’; Gerald adds that Dur in the British language signifies water and Halen "
    "salt, explaining the likeness by the long stay of the Britons, called Trojans and afterwards Britons from Brito "
    "their leader, in Greece after the fall of Troy; he counts seven or eight languages agreeing in the word for salt, "
    "among them the Greek, the British Halen, the Irish, the Latin Sal, the French Sel, the English Salt and the "
    "Teutonic Sout; asked for his own opinion, he answers with Augustine that ‘the divine miracles are to be admired, "
    "not discussed’, and quotes Jerome that ‘many things incredible and improbable’ are nevertheless true, placing such "
    "things among those neither to be affirmed nor too positively denied.",
    "Roedd y geiriau a gofiai Elidyr, fel y dywedodd yr Esgob Dafydd wrth Gerallt yn aml, yn debyg iawn i’r Roeg: Ydor "
    "ydorum, ‘dewch â dŵr’, a Halgein ydorum, ‘dewch â halen’; ychwanega Gerallt mai Dur yw dŵr yn yr iaith Frythoneg a "
    "Halen yw halen, gan esbonio’r tebygrwydd drwy arhosiad hir y Brythoniaid, a elwid yn Droeaid ac wedyn yn "
    "Frythoniaid ar ôl Brito eu harweinydd, yng Ngwlad Groeg wedi cwymp Caerdroea; cyfrifa saith neu wyth iaith yn "
    "cytuno yn y gair am halen, yn eu plith y Roeg, Halen y Frythoneg, y Wyddeleg, Sal y Lladin, Sel y Ffrangeg, Salt y "
    "Saesneg a Sout y Diwtoneg; o ofyn ei farn ei hun, ateba gydag Awstin fod ‘gwyrthiau Duw i’w rhyfeddu, nid i’w "
    "trafod’, a dyfynna Jerôm fod ‘llawer o bethau anghredadwy ac annhebygol’ yn wir serch hynny, gan osod y fath bethau "
    "ymhlith y rhai na ddylid na’u cadarnhau na’u gwadu’n rhy bendant."),
   _GURL)
_c("f10c-gerald-henry", ("Gerald", "Gerallt"), "The Itinerary through Wales, book II, chapter X: Henry II’s three expeditions", _GER,
   ("Henry II invaded Wales three times with an army: first North Wales; secondly South Wales, by the sea-coast of "
    "Glamorgan and Gower, as far as Carmarthen and Pencadair, returning by Elfael and Maelienydd; and thirdly Powys, "
    "near Oswestry; in all of them, Gerald says, the king was unsuccessful, because he did not trust the prudent and "
    "well-informed leaders of the country but was advised by people from far from the March who did not know its "
    "manners and customs.",
    "Ymosododd Harri II ar Gymru dair gwaith â byddin: yn gyntaf ar Ogledd Cymru; yn ail ar Dde Cymru, ar hyd glannau "
    "Morgannwg a Gŵyr, hyd at Gaerfyrddin a Phencader, gan ddychwelyd drwy Elfael a Maelienydd; ac yn drydydd ar Bowys, "
    "ger Croesoswallt; ym mhob un, medd Gerallt, methodd y brenin, am nad ymddiriedai yn arweinwyr call a gwybodus y wlad "
    "ond gwrando ar bobl ymhell o’r Mers nad adwaenent ei harferion."),
   _GURL)
_c("f10c-gerald-intro", ("Gerald", "Gerallt"), "Introduction by W. Llewelyn Williams to The Itinerary and Description of Wales, pp. viii–ix", _GER,
   ("Gerald knew Welsh and could appreciate the charm of cynghanedd; ‘he cannot conceal his sympathy with the "
    "imperishable determination of his countrymen to keep alive the language which is their differentia among the "
    "nations of the world’, and it is manifest in the story he tells at the end of the Description of Wales, of the old "
    "Welshman of Pencader in Carmarthenshire whom Henry II asked if the Welsh could resist his might.",
    "Gwyddai Gerallt Gymraeg a gallai werthfawrogi swyn y gynghanedd; ‘ni all guddio ei gydymdeimlad â phenderfyniad "
    "anniflanedig ei gydwladwyr i gadw’n fyw yr iaith sy’n eu gwahanu oddi wrth genhedloedd y byd’, ac y mae hynny’n "
    "amlwg yn yr hanes a adrodd ar ddiwedd y Disgrifiad o Gymru, am hen Gymro Pencader yn Sir Gaerfyrddin y gofynnodd "
    "Harri II iddo a allai’r Cymry wrthsefyll ei nerth."),
   "https://archive.org/details/itinerarythroug00girauoft")
_c("f10c-cl-hughes", ("Calon Lân Society", "Cymdeithas Calon Lân"), "History of John Hughes",
   ("The Calon Lân Society", "Cymdeithas Calon Lân"),
   ("John Hughes was born on 13 February 1872 in a small cottage at Penybryn, Pembrokeshire, and in 1874 moved with his "
    "parents to Landore; a pupil at Brynhyfryd School until 1884, when at twelve he went to work as office boy at the "
    "Dyffryn Steel and Tinplate Works in Morriston; in 1895 he married Mary Ann Rees, and they had three daughters, "
    "Elizabeth, May and Margaret; he became commercial manager of the Dyffryn works and precentor at Philadelphia "
    "Chapel, Hafod; he composed many hymn tunes and anthems sung at music festivals in England and Wales; his tune to "
    "the words of Calon Lân quickly swept into favour and became the tune chiefly associated with the song; he walked "
    "every day to the works; on 15 June 1914 he drove a wounded workman from Morriston to Swansea General Hospital; he "
    "died the next morning, 16 June 1914, aged forty-two, and was buried at Caersalem Newydd Welsh Baptist chapel, Treboeth. He lived at his modest house, 3 Stockwell Villas, Mount Pleasant.",
    "Ganed John Hughes ar 13 Chwefror 1872 mewn bwthyn bach ym Mhenybryn, Sir Benfro, ac yn 1874 symudodd gyda’i rieni i "
    "Lan-dŵr; yn ddisgybl yn Ysgol Brynhyfryd hyd 1884, pan aeth i weithio’n ddeuddeg oed yn fachgen swyddfa yng "
    "Ngwaith Dur a Thun y Dyffryn, Treforys; yn 1895 priododd Mary Ann Rees, a chawsant dair merch, Elizabeth, May a "
    "Margaret; daeth yn rheolwr masnachol gwaith y Dyffryn ac yn arweinydd y gân yng Nghapel Philadelphia, yr Hafod; "
    "cyfansoddodd lawer o donau emyn ac anthemau a genid mewn gwyliau cerdd yng Nghymru a Lloegr; daeth ei dôn i eiriau "
    "Calon Lân yn boblogaidd yn gyflym iawn a hi yw’r dôn a gysylltir â’r gân; cerddai bob dydd i’r gwaith; ar 15 "
    "Mehefin 1914 aeth â gweithiwr clwyfedig o Dreforys i Ysbyty Cyffredinol Abertawe; bu farw fore trannoeth, 16 "
    "Mehefin 1914, yn ddeugain a dwy oed, a’i gladdu ym mynwent Caersalem Newydd, capel y Bedyddwyr Cymraeg, Treboeth. Roedd yn byw yn ei dŷ diymhongar, 3 Stockwell Villas, Mount Pleasant."),
   None)   # calonlan.wales no longer has a website (404, domain not connected); kept without a link (audit 21 Dec 2026)
_c("f10c-cl-james", ("Calon Lân Society", "Cymdeithas Calon Lân"), "History of Daniel James Gwyrosydd",
   ("The Calon Lân Society", "Cymdeithas Calon Lân"),
   ("Daniel James received very little schooling, at a local circulating school, which ended when his father died; "
    "he married first in 1871 Ann Hopkin and then in 1888 Gwenllian Parry; the words of Calon Lân were written in 1891 "
    "while he lived at Blaengarw; they were first set to a tune by Thomas Bedford Richards, but the tune sung across "
    "the world was by John Hughes; in 1936 a bronze plaque was unveiled to him at Treboeth Public Hall; in 1953 "
    "Gwyrosydd Primary School was opened for 520 infant and junior pupils.",
    "Ychydig iawn o ysgol a gafodd Daniel James, mewn ysgol gylchynol leol, a daeth hynny i ben pan fu farw ei dad; "
    "priododd yn gyntaf yn 1871 ag Ann Hopkin ac yna yn 1888 â Gwenllian Parry; ysgrifennwyd geiriau Calon Lân yn 1891 "
    "pan oedd yn byw ym Mlaengarw; fe’u gosodwyd gyntaf ar dôn gan Thomas Bedford Richards, ond John Hughes a gyfansoddodd "
    "y dôn a genir drwy’r byd; yn 1936 dadorchuddiwyd plac efydd iddo yn Neuadd Gyhoeddus Treboeth; yn 1953 agorwyd "
    "Ysgol Gynradd Gwyrosydd i 520 o blant babanod ac iau."),
   None)   # calonlan.wales no longer has a website (404, domain not connected); kept without a link (audit 21 Dec 2026)
_c("f10c-pcw-calonlan", ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   "Biography of Daniel James (Gwyrosydd) 1848–1920 (illustrated document)",
   ("Garw Valley Heritage Society, People’s Collection Wales", "Cymdeithas Treftadaeth Cwm Garw, Casgliad y Werin Cymru"),
   ("Daniel James’s formal schooling was minimal, at a nearby ‘dame’ school, and it was cut short by the death of his "
    "father, when he had to become the family breadwinner; he married Ann Hopkin in 1871 and, after her death on "
    "Christmas Eve 1887, married Gwenllian Parry in 1888; the words of Calon Lân were first set to music by Tom "
    "Bedford-Richards, organist of Bethania chapel, Blaengarw, while James lived at 8 Herbert Street, but the tune now "
    "linked with the song is by his friend John Hughes, which very quickly swept into favour; John Hughes was born on 13 "
    "February 1872 in a small cottage at Penybryn, Pembrokeshire, moved with his parents to Landore in 1874, and at twelve "
    "became office boy at the Dyffryn Steel and Tinplate Works in Morriston, walking to work every day from his home at "
    "3 Stockwell Villas, Mount Pleasant; in 1895 he married Mary Ann Rees, and they had three daughters, Elizabeth, May "
    "and Margaret; he became commercial manager of the Dyffryn works and precentor at Philadelphia Chapel, Hafod, and "
    "composed many hymn tunes and anthems sung at music festivals in England and Wales; on 15 June 1914 he drove a "
    "wounded workman to Swansea General Hospital, died at 6.45 the next morning aged forty-two, and was buried at "
    "Caesalem Newydd Welsh Baptist chapel, Treboeth; in 1936 a bronze plaque to Daniel James was put up on Treboeth "
    "Public Hall, and in 1953 Gwyrosydd Primary School was opened for 520 infant and junior pupils.",
    "Ychydig iawn o ysgol a gafodd Daniel James, mewn ysgol ‘dame’ gerllaw, a daeth i ben pan fu farw ei dad a bu’n rhaid "
    "iddo ennill bara’r teulu; priododd Ann Hopkin yn 1871 ac, wedi iddi farw noswyl Nadolig 1887, priododd Gwenllian "
    "Parry yn 1888; gosodwyd geiriau Calon Lân ar gân gyntaf gan Tom Bedford-Richards, organydd capel Bethania, "
    "Blaengarw, pan oedd James yn byw yn 8 Herbert Street, ond tôn ei gyfaill John Hughes yw’r dôn a gysylltir â’r gân "
    "heddiw, a daeth hi’n boblogaidd yn gyflym iawn; ganed John Hughes ar 13 Chwefror 1872 mewn bwthyn bach ym "
    "Mhenybryn, Sir Benfro, symudodd gyda’i rieni i Lan-dŵr yn 1874, ac yn ddeuddeg oed aeth yn fachgen swyddfa yng "
    "Ngwaith Dur a Thun y Dyffryn, Treforys, gan gerdded i’r gwaith bob dydd o’i gartref yn 3 Stockwell Villas, Mount "
    "Pleasant; yn 1895 priododd Mary Ann Rees, a chawsant dair merch, Elizabeth, May a Margaret; daeth yn rheolwr "
    "masnachol gwaith y Dyffryn ac yn arweinydd y gân yng Nghapel Philadelphia, yr Hafod, a chyfansoddodd lawer o donau "
    "emyn ac anthemau a genid mewn gwyliau cerdd yng Nghymru a Lloegr; ar 15 Mehefin 1914 aeth â gweithiwr clwyfedig i "
    "Ysbyty Cyffredinol Abertawe, bu farw am 6.45 fore trannoeth yn ddeugain a dwy oed, a’i gladdu yng Nghaersalem "
    "Newydd, capel y Bedyddwyr Cymraeg, Treboeth; yn 1936 gosodwyd plac efydd i Daniel James ar Neuadd Gyhoeddus "
    "Treboeth, ac yn 1953 agorwyd Ysgol Gynradd Gwyrosydd i 520 o blant babanod ac iau."),
   "https://www.peoplescollection.wales/sites/default/files/documents/Daniel%20James%20FINAL%20-%20All%20Sections_compressed.pdf")
   # item page: https://www.peoplescollection.wales/items/2021661 (Garw Valley Heritage Society, uploaded 15 July 2023)
_c("f10c-clc-pike", ("Calon Lân Centre", "Canolfan Calon Lân"), "Calon Lân: Welsh Anthem and Revival Hymn",
   ("David Pike (first published on his Welldigger website, 14 August 2012), Calon Lân Centre, Mynyddbach Chapel, Treboeth",
    "David Pike (cyhoeddwyd gyntaf ar ei wefan Welldigger, 14 Awst 2012), Canolfan Calon Lân, Capel Mynyddbach, Treboeth"),
   ("Daniel James attended the local school in Treboeth for a while; at Mynyddbach chapel he studied Welsh prosody from "
    "the book David Watkin Jones published in 1869, and Jones suggested his bardic name, Gwyrosydd; he wrote the words of "
    "Calon Lân at Blaengarw, probably in 1891, and they were first sung to a tune by Thomas Bedford Richards at Bethania, "
    "Blaengarw, in 1892; the tune most closely linked with the words today is by John Hughes, born on 13 February 1872 "
    "at Pen-y-bryn in the parish of Bridell in north Pembrokeshire; the family moved to Landore in 1874, and after "
    "leaving school at Brynhyfryd in 1884 John started work as an office boy at the Duffryn tinplate works in Morriston; "
    "in 1936 a bronze memorial plaque to Daniel James was set up on Treboeth Public Hall.",
    "Bu Daniel James yn yr ysgol leol yn Nhreboeth am gyfnod; yng nghapel Mynyddbach astudiodd gerdd dafod o’r llyfr a "
    "gyhoeddodd David Watkin Jones yn 1869, ac awgrymodd Jones ei enw barddol, Gwyrosydd; ysgrifennodd eiriau Calon Lân "
    "ym Mlaengarw, yn 1891 yn ôl pob tebyg, a’u canu gyntaf ar dôn gan Thomas Bedford Richards ym Methania, Blaengarw, yn "
    "1892; tôn John Hughes yw’r un a gysylltir agosaf â’r geiriau heddiw, a aned ar 13 Chwefror 1872 ym Mhen-y-bryn ym "
    "mhlwyf Bridell yng ngogledd Sir Benfro; symudodd y teulu i Lan-dŵr yn 1874, ac wedi gadael yr ysgol ym Mrynhyfryd yn "
    "1884 dechreuodd John weithio’n fachgen swyddfa yng ngwaith tun y Dyffryn yn Nhreforys; yn 1936 gosodwyd plac coffa "
    "efydd i Daniel James ar Neuadd Gyhoeddus Treboeth."),
   "https://calonlancentre.info/calon-lan-welsh-anthem-and-revival-hymn/")
_c("f10c-coflein-gaer", ("Coflein", "Coflein"), "Gaer Fawr, Guilsfield (NPRN 306997)",
   ("Coflein, Royal Commission on the Ancient and Historical Monuments of Wales",
    "Coflein, Comisiwn Brenhinol Henebion Cymru"),
   ("A large Iron Age hillfort with several lines of ramparts crowning the summit of a prominent hill overlooking the "
    "Severn valley; roughly oval, enclosing some 5.8 hectares, of which the main summit interior is 1.26 hectares; it "
    "seems to have been built in at least two phases; it stands in woodland owned by the Woodland Trust; the Royal "
    "Commission made a detailed earthwork survey of it in January 2007.",
    "Bryngaer fawr o Oes yr Haearn â sawl llinell o ragfuriau ar gopa bryn amlwg uwch dyffryn Hafren; yn hirgrwn fras, yn "
    "amgáu tua 5.8 hectar, a’r prif gopa oddi mewn yn 1.26 hectar; ymddengys iddi gael ei chodi mewn o leiaf ddau gyfnod; "
    "saif mewn coedwig sy’n eiddo i Coed Cadw; gwnaeth y Comisiwn Brenhinol arolwg manwl o’i gwrthgloddiau ym mis Ionawr "
    "2007."),
   "https://coflein.gov.uk/en/site/306997/")


# ======================================================================== Ilar
ADD["person:ilar"] = dict(
    en=[
        "## The Parish by the Ystwyth",
        "The church the poets knew still stands in a parish that carries Ilar’s name. When Samuel Lewis described "
        "Llanilar in 1849, it lay six miles south-south-east of Aberystwyth, on the southern bank of the river Ystwyth "
        "and close to the high road from Aberystwyth to Cardigan, and 1,010 people (from the census of 1841) lived in its Upper and Lower "
        "divisions.[[cite:f10c-lewis-llanilar]]",
        "The saint’s name reached even further than his parish. Lewis placed Llanilar in the Upper division of the "
        "hundred of Ilar, so that a whole district of Ceredigion was known by the saint’s name, and he noted that the "
        "parish itself took its name from the dedication of its church.[[cite:f10c-lewis-llanilar]]",
        "Part of the land was hilly, and some lay flat beside the river and was liable to flood, but the shallow, dry "
        "soil gave good crops of corn and hay. The houses of Birch Grove and Castle Hill stood in the parish, and four "
        "fairs were held there every year, on 14 March, 13 May, 8 July and 14 November, so that the people of the "
        "valley met at Ilar’s llan through all the seasons.[[cite:f10c-lewis-llanilar]]",
        "## The Church on the River Bank",
        "Ilar’s church stood pleasantly on the bank of the river. Lewis, who gave its dedication as St Hilary, "
        "found it a low and ancient building in good "
        "repair, with a massive square tower at the west end, and a nave and chancel. The two had once been parted by "
        "an old carved screen of elegant design, though by his day it had been taken away.[[cite:f10c-lewis-llanilar]]",
        "The parish was a place of learning too. Richard Jones, of St Clement Danes in London, left £300 in 1792 so "
        "that six boys and six girls of Llanilar could be taught English, writing and arithmetic, and the interest, "
        "£9 a year, was paid to the master of a Church school. Two Sunday schools were held, one of the Church and one "
        "of the Calvinistic Methodists, who also had their own place of worship in the parish.[[cite:f10c-lewis-llanilar]]",
        'The care of the poor was remembered too. Mr Jones also left the interest of £100 to be given every year to the poor of the parish, and the Rev. Mr Edwards gave £40, the interest to be shared among poor tradesmen. The living was a vicarage in the gift of the Bishop of St Davids, so Ilar’s church stayed, as it had always been, a church of the old diocese of Dewi.[[cite:f10c-lewis-llanilar]]',
        "## With Cadfan from Llydaw",
        "The first Ilar of the old lists carries the story far beyond Ceredigion and the Ystwyth. He is the Ilar who, "
        "by the documents printed in the Iolo Manuscripts, came to this island with Saint Cadfan and was given a "
        "church in Glamorgan.[[cite:sp-ilar-lbs]]",
        "Cadfan, by tradition the son of Eneas the Breton, crossed from Brittany to Wales with other monks, many of "
        "them his own kin, bent on mission work. He is the patron of Llangadfan in Montgomeryshire, he is credited with "
        "founding the community of monks on Ynys Enlli, and his chief work was the clas of Tywyn in Meirionnydd, which "
        "still had an abbot in 1147 and was the mother church of all Meirionnydd south of the Dysynni.[[cite:ps-cadfan]]",
        "The company that came with him was a great one. The lists name Sulien, Tanwg, Tegai, Trillo, Llechid, Tegwyn, "
        "Baglan, Meilir, Gredifael, Lleuddad, Sadwrn, Gwyndaf, Cristiolus and Rhystyd, and Ilar is among them. So his "
        "name belongs to the age of the saints who came over the sea from Llydaw to found the churches of Wales.[[cite:sp-trillo-lbs-cadfan]]",
        "## The Book That Kept His Name",
        "It is in a great printed book that Ilar is called the Fisherman. The lists of the saints that name him Ilar "
        "Bysgotwr of Llanilar were printed in the Myvyrian Archaiology of Wales.[[cite:sp-ilar-lbs]]",
        "That book was the work of Owen Jones, Owain Myfyr, who was born in 1741 at Llanfihangel Glyn Myfyr in "
        "Denbighshire. He went to London as a young man to learn the trade of a skinner and became a wealthy man, and "
        "in 1768, with Robin Ddu o Fôn, he was copying the work of Dafydd ap Gwilym from the manuscripts of the Morris "
        "brothers. In 1801 he brought out two large volumes of the Myvyrian Archaiology, holding the works of the "
        "Cynfeirdd, the early poets, and of the Gogynfeirdd, the poets of the princes, with the Bruts, and a third "
        "volume followed in 1807.[[cite:f10c-dwb-myfyr]]",
        'He had already, in 1789, been one of the editors of the first printed edition of the work of Dafydd ap Gwilym, and his own manuscripts and papers are kept today in the British Library.[[cite:f10c-dwb-myfyr]]',
        "Owain Myfyr spent thousands of pounds on the poets and writers of Wales, and he is ranked among the chief "
        "benefactors of Welsh scholarship. Through his work the Fisherman of Llanilar was set in print beside the old "
        "poetry of Wales, and the saint whom the poets of the fifteenth century had called on by name could be found "
        "by every reader who opened those pages.[[cite:f10c-dwb-myfyr,sp-ilar-lbs]]",
    ],
    cy=[
        "## Y plwyf ar lan Ystwyth",
        "Mae’r eglwys a adwaenai’r beirdd yn sefyll o hyd mewn plwyf sy’n dwyn enw Ilar. Pan ddisgrifiodd Samuel Lewis "
        "Lanilar yn 1849, roedd chwe milltir i’r de-dde-ddwyrain o Aberystwyth, ar lan ddeheuol afon Ystwyth ac yn "
        "agos at y ffordd fawr o Aberystwyth i Aberteifi, ac roedd 1,010 o bobl (yn ôl cyfrifiad 1841) yn byw yn ei rhannau Uchaf ac "
        "Isaf.[[cite:f10c-lewis-llanilar]]",
        "Aeth enw’r sant ymhellach na’i blwyf hyd yn oed. Gosododd Lewis Lanilar yn rhan uchaf hwndrwd Ilar, fel bod "
        "ardal gyfan o Geredigion yn cael ei hadnabod wrth enw’r sant, a nododd fod y plwyf ei hun yn cael ei enw o "
        "gysegriad ei eglwys.[[cite:f10c-lewis-llanilar]]",
        "Roedd rhan o’r tir yn fryniog, a rhan yn wastad wrth yr afon ac yn agored i lifogydd, ond rhoddai’r pridd bas, "
        "sych gnydau da o ŷd a gwair. Safai tai Birch Grove a Castle Hill yn y plwyf, a chynhelid pedair ffair yno bob "
        "blwyddyn, ar 14 Mawrth, 13 Mai, 8 Gorffennaf a 14 Tachwedd, fel bod pobl y dyffryn yn cwrdd yn llan Ilar drwy "
        "gydol y tymhorau.[[cite:f10c-lewis-llanilar]]",
        "## Yr eglwys ar lan yr afon",
        "Safai eglwys Ilar yn braf ar lan yr afon. Cafodd Lewis, a roddodd ei chysegriad fel St Hilary, ei bod yn adeilad isel a hynafol mewn cyflwr da, gyda thŵr sgwâr "
        "cadarn yn y pen gorllewinol, a chorff a changell. Bu hen sgrîn gerfiedig o gynllun cain rhwng y ddau unwaith, "
        "ond erbyn ei ddydd ef roedd wedi’i thynnu.[[cite:f10c-lewis-llanilar]]",
        "Roedd y plwyf yn fan dysg hefyd. Gadawodd Richard Jones, o St Clement Danes yn Llundain, £300 yn 1792 er mwyn "
        "dysgu Saesneg, ysgrifennu a rhifyddeg i chwe bachgen a chwe merch o Lanilar, a thelid y llog, £9 y flwyddyn, i "
        "athro ysgol Eglwys. Cynhelid dwy ysgol Sul, un gan yr Eglwys ac un gan y Methodistiaid Calfinaidd, a oedd hefyd "
        "â’u haddoldy eu hunain yn y plwyf.[[cite:f10c-lewis-llanilar]]",
        'Cofid y tlodion hefyd. Gadawodd Mr Jones hefyd log £100 i’w roi bob blwyddyn i dlodion y plwyf, a rhoddodd y Parch. Mr Edwards £40, a’r llog i’w rannu ymhlith crefftwyr tlawd. Ficeriaeth yn rhodd Esgob Tyddewi oedd y fywoliaeth, felly arhosodd eglwys Ilar, fel y bu erioed, yn eglwys yn hen esgobaeth Dewi.[[cite:f10c-lewis-llanilar]]',
        "## Gyda Chadfan o Lydaw",
        "Mae’r Ilar cyntaf yn yr hen restrau yn mynd â’r hanes ymhell y tu hwnt i Geredigion ac Ystwyth. Ef yw’r Ilar a "
        "ddaeth i’r ynys hon gyda Sant Cadfan, yn ôl y dogfennau a argraffwyd yn Iolo Manuscripts, ac a gafodd eglwys "
        "ym Morgannwg.[[cite:sp-ilar-lbs]]",
        "Croesodd Cadfan, yn ôl traddodiad mab Eneas Lydaw, o Lydaw i Gymru gyda mynaich eraill, llawer ohonynt o’i dylwyth "
        "ei hun, â’u bryd ar genhadu. Ef yw nawddsant Llangadfan yn Sir Drefaldwyn, priodolir iddo sefydlu cymuned y "
        "mynaich ar Ynys Enlli, a’i brif waith oedd clas Tywyn ym Meirionnydd, a oedd ag abad o hyd yn 1147 ac a oedd "
        "yn fam-eglwys i holl Feirionnydd i’r de o Ddysynni.[[cite:ps-cadfan]]",
        "Roedd y cwmni a ddaeth gydag ef yn un mawr. Enwa’r rhestrau Sulien, Tanwg, Tegai, Trillo, Llechid, Tegwyn, "
        "Baglan, Meilir, Gredifael, Lleuddad, Sadwrn, Gwyndaf, Cristiolus a Rhystyd, ac y mae Ilar yn eu plith. Felly "
        "mae ei enw’n perthyn i oes y saint a ddaeth dros y môr o Lydaw i sefydlu eglwysi Cymru.[[cite:sp-trillo-lbs-cadfan]]",
        "## Y llyfr a gadwodd ei enw",
        "Mewn llyfr printiedig mawr y gelwir Ilar yn Bysgotwr. Argraffwyd y rhestrau o’r saint sy’n ei enwi’n Ilar "
        "Bysgotwr o Lanilar yn y Myvyrian Archaiology of Wales.[[cite:sp-ilar-lbs]]",
        "Gwaith Owen Jones, Owain Myfyr, oedd y llyfr hwnnw, a aned yn 1741 yn Llanfihangel Glyn Myfyr yn Sir Ddinbych. "
        "Aeth i Lundain yn ŵr ifanc i ddysgu crefft crwynwr a daeth yn ddyn cyfoethog, ac yn 1768, gyda Robin Ddu o "
        "Fôn, roedd yn copïo gwaith Dafydd ap Gwilym o lawysgrifau’r Morrisiaid. Yn 1801 cyhoeddodd ddwy gyfrol fawr y "
        "Myvyrian Archaiology, yn cynnwys gwaith y Cynfeirdd, y beirdd cynnar, a’r Gogynfeirdd, beirdd y tywysogion, "
        "gyda’r Brutiau, a daeth trydedd gyfrol yn 1807.[[cite:f10c-dwb-myfyr]]",
        'Roedd eisoes, yn 1789, wedi bod yn un o olygyddion yr argraffiad printiedig cyntaf o waith Dafydd ap Gwilym, a chedwir ei lawysgrifau a’i bapurau ei hun heddiw yn y Llyfrgell Brydeinig.[[cite:f10c-dwb-myfyr]]',
        "Gwariodd Owain Myfyr filoedd o bunnoedd ar feirdd a llenorion Cymru, ac y mae ymhlith prif gymwynaswyr "
        "ysgolheictod Cymraeg. Drwy ei waith ef rhoddwyd Pysgotwr Llanilar mewn print wrth ochr hen farddoniaeth Cymru, "
        "a gallai pob darllenydd a agorai’r tudalennau hynny ganfod y sant y bu beirdd y bymthegfed ganrif yn galw "
        "arno wrth ei enw.[[cite:f10c-dwb-myfyr,sp-ilar-lbs]]",
    ],
)

# ======================================================================== Mor
ADD["person:mor"] = dict(
    en=[
        "## The Laws and Their Editor",
        "Mor’s feast is known only because the old law books were printed, and that was the life’s work of one "
        "scholar. Aneurin Owen was born in London on 23 July 1792, the son of William Owen Pughe, and after the death "
        "of John Humffreys Parry in 1825 he was given the task of finishing an edition of the laws of Hywel Dda.[[cite:g05-dwb-aneurinowen]]",
        "The laws came out in 1841 as the Ancient Laws and Institutes of Wales, in two volumes, with an English "
        "translation. As J. E. Lloyd showed, it was a notable work for the care with which the manuscripts were "
        "copied, and because for the first time it told apart three versions of Hywel’s law, the dulliau of Gwynedd, "
        "Dyfed and Gwent. Owen also did most of the editing of Brut y Tywysogion, which appeared in 1860.[[cite:g05-dwb-aneurinowen]]",
        "It is among the later additions in that great edition that Gŵyl For, the feast of Mor, is named several "
        "times, so the saint who has no place in the surviving calendars kept his day in the law of Wales.[[cite:sp-mor-lbs,g05-dwb-aneurinowen]]",
        "## The Poet of Glyn Cothi",
        "The poet who called on Mor was one of the finest that Wales has had. Lewys Glyn Cothi took his bardic name "
        "from the forest of Glyn Cothi, where he was probably born, perhaps at Pwllcynbyd in the parish of "
        "Llanybydder. In the Wars of the Roses he stood with Lancaster, and Jasper Tudor was his hero.[[cite:pg-lewys-dwb]]",
        "Few poets spread their praise so widely over Wales. His best work is in his poems to the gentry of "
        "Carmarthenshire, south Ceredigion and Radnorshire, and about 230 of his poems survive, many of them in his "
        "own hand. He wrote a few columns of the Red Book of Hergest, and the White Book of Hergest, lost in a fire "
        "early in the nineteenth century, is said to have been largely written by him.[[cite:pg-lewys-dwb]]",
        "So the call to Mor comes from one of the greatest poets of Wales, whose own manuscripts kept so much of the "
        "poetry of his age.[[cite:pg-lewys-dwb]]",
        "## The Scholars Who Gathered the Saints",
        "The work of the poets and the lawyers was gathered up again in the nineteenth century by two scholars of "
        "Wales. Rice Rees was born on 31 March 1804 at Ton near Llandovery, became a Fellow of Jesus College, Oxford, "
        "and taught Cymraeg at St David’s College, Lampeter. His book The Welsh Saints began as a prize essay at the "
        "Carmarthen eisteddfod of 1835, was enlarged in 1836, and J. E. Lloyd called it ‘full and illuminating’; it "
        "remains the standard authority on its subject.[[cite:f10c-dwb-rrees]]",
        'Rees worked without rest. He was appointed chaplain to the bishop in 1838, but he died suddenly on 20 May 1839, at Newbridge on Wye, on his way from Cascob to Lampeter, and he was buried at Llandingad in his native Llandovery, only thirty-five years old.[[cite:f10c-dwb-rrees]]',
        "The genealogies that name the three men called Mor came through another road. Taliesin ab Iolo, the son of "
        "Iolo Morganwg, received his father’s papers, spent years arranging and binding them into volumes, and made a "
        "selection from them that the Welsh MSS. Society published in 1848 as the Iolo Manuscripts.[[cite:f10c-dwb-taliesin]]",
        "## Llannor of the Holy Cross",
        "Of the churches once given to Mor, Llannor in Llŷn shows how wide the ‘great church’ of its old name really "
        "was. In 1841 it was a very extensive parish of 1,227 people, two miles north-west of Pwllheli, nearly in the "
        "middle of the great promontory between Cardigan Bay and Caernarfon Bay. Its village stood near the meeting "
        "of two small streams, in a plain open to the sea and sheltered by mountains.[[cite:f10c-lewis-llannor]]",
        "Bodegroes in the parish was the old home of the Glynne family, where Bishop Glynne sometimes lived with his "
        "brother Geoffrey, Dean of the Arches and the founder of the free grammar school at Bangor. Fairs were held "
        "there in April and October.[[cite:f10c-lewis-llannor]]",
        "Its church, dedicated to the Holy Cross, is a long building with a small tower at the west end and windows "
        "of good tracery. In a field called Maen Hir a grave was found, closed with slabs and with two side stones "
        "bearing inscriptions in rough Roman letters. "
        "It was in country like this, among the old llannau of Wales, that the name of Mor was kept.[[cite:f10c-lewis-llannor]]",
    ],
    cy=[
        "## Y cyfreithiau a’u golygydd",
        "Dim ond am fod yr hen lyfrau cyfraith wedi’u hargraffu y gwyddys am ŵyl Mor, a gwaith oes un ysgolhaig oedd "
        "hynny. Ganed Aneurin Owen yn Llundain ar 23 Gorffennaf 1792, yn fab i William Owen Pughe, ac wedi marw John "
        "Humffreys Parry yn 1825 rhoddwyd iddo’r gwaith o orffen argraffiad o gyfreithiau Hywel Dda.[[cite:g05-dwb-aneurinowen]]",
        "Daeth y cyfreithiau allan yn 1841 fel Ancient Laws and Institutes of Wales, mewn dwy gyfrol, gyda chyfieithiad "
        "Saesneg. Fel y dangosodd J. E. Lloyd, roedd yn waith nodedig am y gofal wrth gopïo’r llawysgrifau, ac am mai "
        "dyma’r tro cyntaf y gwahaniaethwyd rhwng tair fersiwn o gyfraith Hywel, dulliau Gwynedd, Dyfed a Gwent. Owen "
        "hefyd a wnaeth y rhan fwyaf o olygu Brut y Tywysogion, a ymddangosodd yn 1860.[[cite:g05-dwb-aneurinowen]]",
        "Ymhlith yr ychwanegiadau diweddarach yn yr argraffiad mawr hwnnw yr enwir Gŵyl For sawl gwaith, felly cadwodd y "
        "sant nad oes iddo le yn y calendrau sydd wedi goroesi ei ddydd yng nghyfraith Cymru.[[cite:sp-mor-lbs,g05-dwb-aneurinowen]]",
        "## Bardd Glyn Cothi",
        "Roedd y bardd a alwodd ar Mor yn un o’r gorau a fu gan Gymru. Cymerodd Lewys Glyn Cothi ei enw barddol o "
        "fforest Glyn Cothi, lle y’i ganed yn ôl pob tebyg, efallai ym Mhwllcynbyd ym mhlwyf Llanybydder. Yn Rhyfeloedd y "
        "Rhosynnau safodd gyda Lancaster, a Siasbar Tudur oedd ei arwr.[[cite:pg-lewys-dwb]]",
        "Ychydig o feirdd a daenodd eu mawl mor eang dros Gymru. Mae ei waith gorau yn ei gerddi i uchelwyr Sir "
        "Gaerfyrddin, de Ceredigion a Maesyfed, ac mae tua 230 o’i gerddi wedi goroesi, llawer ohonynt yn ei law ei "
        "hun. Ysgrifennodd rai colofnau o Lyfr Coch Hergest, a dywedir mai ef a ysgrifennodd y rhan fwyaf o Lyfr Gwyn "
        "Hergest, a gollwyd mewn tân yn gynnar yn y bedwaredd ganrif ar bymtheg.[[cite:pg-lewys-dwb]]",
        "Felly daw’r alwad ar Mor gan un o feirdd mwyaf Cymru, a gadwodd ei lawysgrifau ei hun gymaint o farddoniaeth ei "
        "oes.[[cite:pg-lewys-dwb]]",
        "## Yr ysgolheigion a gasglodd y saint",
        "Casglwyd gwaith y beirdd a’r cyfreithwyr ynghyd eto yn y bedwaredd ganrif ar bymtheg gan ddau ysgolhaig o Gymru. "
        "Ganed Rice Rees ar 31 Mawrth 1804 yn y Tonn ger Llanymddyfri, daeth yn Gymrawd yng Ngholeg Iesu, Rhydychen, a "
        "dysgodd Gymraeg yng Ngholeg Dewi Sant, Llanbedr. Dechreuodd ei lyfr The Welsh Saints fel traethawd buddugol yn "
        "eisteddfod Caerfyrddin 1835, fe’i helaethwyd yn 1836, a’i alw gan J. E. Lloyd yn ‘llawn a goleuedig’; mae’n "
        "awdurdod safonol ar ei bwnc o hyd.[[cite:f10c-dwb-rrees]]",
        'Gweithiai Rees heb orffwys. Fe’i penodwyd yn gaplan i’r esgob yn 1838, ond bu farw’n sydyn ar 20 Mai 1839, yn y Bont Newydd ar Wy, ar ei ffordd o Gasgob i Lanbedr, a’i gladdu yn Llandingad yn ei Lanymddyfri enedigol, yn ddim ond pymtheg ar hugain oed.[[cite:f10c-dwb-rrees]]',
        "Daeth yr achau sy’n enwi’r tri gŵr o’r enw Mor ar hyd ffordd arall. Derbyniodd Taliesin ab Iolo, mab Iolo "
        "Morganwg, bapurau ei dad, treuliodd flynyddoedd yn eu trefnu a’u rhwymo’n gyfrolau, a gwnaeth ddetholiad ohonynt "
        "a gyhoeddwyd gan Gymdeithas y Llawysgrifau Cymreig yn 1848 fel Iolo Manuscripts.[[cite:f10c-dwb-taliesin]]",
        "## Llannor y Groes Sanctaidd",
        "O’r eglwysi a roddwyd i Mor unwaith, dengys Llannor yn Llŷn pa mor eang oedd ‘eglwys fawr’ ei hen enw. Yn 1841 "
        "roedd yn blwyf eang iawn o 1,227 o bobl, ddwy filltir i’r gogledd-orllewin o Bwllheli, bron yng nghanol y "
        "penrhyn mawr rhwng Bae Ceredigion a Bae Caernarfon. Safai’r pentref ger cymer dwy nant fechan, mewn gwastadedd "
        "yn agored i’r môr ac yng nghysgod mynyddoedd.[[cite:f10c-lewis-llannor]]",
        "Bodegroes yn y plwyf oedd hen gartref teulu Glynne, lle byddai’r Esgob Glynne yn byw weithiau gyda’i frawd "
        "Geoffrey, Deon yr Arches a sylfaenydd ysgol ramadeg rad Bangor. Cynhelid ffeiriau yno ym mis Ebrill a mis "
        "Hydref.[[cite:f10c-lewis-llannor]]",
        "Mae ei heglwys, a gysegrwyd i’r Groes Sanctaidd, yn adeilad hir gyda thŵr bach yn y pen gorllewinol a ffenestri "
        "o rwyllwaith da. Mewn cae o’r enw Maen Hir cafwyd bedd, wedi’i gau â llechfeini a dwy garreg ochr ag arysgrifau "
        "mewn llythrennau Rhufeinig garw arnynt. Mewn gwlad "
        "fel hon, ymhlith hen lannau Cymru, y cadwyd enw Mor.[[cite:f10c-lewis-llannor]]",
    ],
)

# ======================================================================== Tylwyth Teg
ADD["legend:tylwyth"] = dict(
    en=[
        "## On the Road to Swansea",
        "Gerald heard of Elidyr on the road, and the place where he set the story down tells us where it happened. "
        "In 1188 Gerald went through Wales with Archbishop Baldwin, and from Margam they forded the Afan and went along "
        "the shore to the Neath, guided by Morgan, the eldest son of Caradog.[[cite:g04-dwb-gerald,f10c-gerald-neath]]",
        "The Neath, Gerald wrote, was the most dangerous river in south Wales for its quicksands. His own pack-horse, "
        "going by the lower way near the sea, sank into the sand and was pulled out only with great difficulty, and "
        "some of his books were spoiled. The party crossed the river in a boat, leaving the monastery of Neath on their "
        "right, and spent the night at the castle of Swansea.[[cite:f10c-gerald-neath]]",
        "It was there, in the chapter on Swansea and Gower, that Gerald wrote that a thing worthy of note had happened "
        "‘in these parts’ a short time before his own days, which Elidorus, a priest, firmly declared had befallen "
        "himself. So Gerald set the boy’s river bank, and the path that led under the ground, in the country of "
        "Swansea and Gower, where he wrote of them.[[cite:f10c-gerald-neath]]",
        "## Dŵr and Halen",
        "What struck Gerald most was the speech of the little people. As Bishop David often told him, the words Elidyr "
        "remembered were very like the Greek: Ydor ydorum for ‘bring water’, and Halgein ydorum for ‘bring salt’. Gerald "
        "added that in the British tongue, the Cymraeg of his own day, water is Dur and salt is Halen.[[cite:f10c-gerald-elidyr]]",
        'The bishop who listened to the old priest was Gerald’s own uncle, David FitzGerald, bishop of St Davids, who had given Gerald his first schooling.[[cite:g04-dwb-gerald]]',
        "He explained the likeness by the long stay of the Britons in Greece after the fall of Troy, before they came "
        "to this island under Brito, their leader, from whom they took their name. Then, as a scholar, he set out the "
        "word for salt in seven or eight languages, from the Greek and the British Halen to the Latin Sal, the French "
        "Sel, the English Salt and the Teutonic Sout, and marvelled that so many tongues agreed in one word.[[cite:f10c-gerald-elidyr]]",
        "## Neither Affirmed Nor Denied",
        "Gerald knew that his readers would ask what he thought of Elidyr’s journey, and he gave them a careful "
        "answer. With Saint Augustine he said that ‘the divine miracles are to be admired, not discussed’, and with "
        "Saint Jerome that many things which seem incredible and improbable are nevertheless true.[[cite:f10c-gerald-elidyr]]",
        "So he placed the boy’s years among the little people with those things that should neither be affirmed nor "
        "too firmly denied. He would not set bounds to the power of God by denying it, nor stretch it beyond its "
        "measure by too ready a belief, and he left the priest’s own word to stand.[[cite:f10c-gerald-elidyr]]",
        "## The Lady of Llyn y Fan Fach",
        "Elidyr’s country under the ground was not the only meeting of this world and the other that the Cymry "
        "remembered. In the hills above Llanddeusant, a lady came up out of the lake of Llyn y Fan Fach and married a "
        "young man of Blaensawdde, and after the third causeless blow she went back into the water.[[cite:g44-mj-myddfai]]",
        "She still cared for her sons. She met the eldest, Rhiwallon, at the mountain gate still called Llidiad y "
        "Meddygon, the Physicians’ Gate, and gave him a bag of remedies, saying that he and his family would be the "
        "most skilful physicians in the country for many generations.[[cite:g44-mj-myddfai]]",
        "Here the old memory meets the record. Rhiwallon practised at Myddfai, and with his sons Cadwgan, Gruffudd and "
        "Einion he became physician to Rhys Gryg of the house of Dinefwr. In the fourteenth century some five hundred of "
        "their remedies were written into the Red Book of Hergest, and his descendants carried on the work until the "
        "eighteenth century. Like Elidyr’s golden ball, the lake lady’s gift came from the other country; unlike it, it "
        "stayed, and healed the people of Wales for five hundred years.[[cite:g06-nbgw-myddfai]]",
    ],
    cy=[
        "## Ar y ffordd i Abertawe",
        "Ar y ffordd y clywodd Gerallt am Elidyr, ac mae’r fan lle cofnododd yr hanes yn dweud wrthym ble y digwyddodd. "
        "Yn 1188 teithiodd Gerallt drwy Gymru gyda’r Archesgob Baldwin, ac o Fargam rhydiasant Afan a mynd ar hyd y traeth "
        "at afon Nedd, dan arweiniad Morgan, mab hynaf Caradog.[[cite:g04-dwb-gerald,f10c-gerald-neath]]",
        "Afon Nedd, ysgrifennodd Gerallt, oedd yr afon beryclaf yn ne Cymru oherwydd ei thywod sugn. Suddodd ei geffyl "
        "pwn ei hun, a aeth ar hyd y ffordd isaf ger y môr, i’r tywod, a dim ond ag anhawster mawr y’i tynnwyd allan, a "
        "difethwyd rhai o’i lyfrau. Croesodd y cwmni’r afon mewn cwch, gan adael mynachlog Nedd ar y dde, a threulio’r "
        "nos yng nghastell Abertawe.[[cite:f10c-gerald-neath]]",
        "Yno, yn y bennod ar Abertawe a Gŵyr, yr ysgrifennodd Gerallt fod peth gwerth sylw wedi digwydd ‘yn y parthau "
        "hyn’ ychydig cyn ei ddyddiau ef, a dystiai Elidorus, offeiriad, yn bendant a ddigwyddodd iddo ef ei hun. Felly "
        "gosododd Gerallt lan yr afon lle cuddiodd y bachgen, a’r llwybr a arweiniai dan y ddaear, yng ngwlad Abertawe a "
        "Gŵyr, lle yr ysgrifennodd amdanynt.[[cite:f10c-gerald-neath]]",
        "## Dŵr a halen",
        "Iaith y bobl fach a drawodd Gerallt fwyaf. Fel y dywedodd yr Esgob Dafydd wrtho’n aml, roedd y geiriau a gofiai "
        "Elidyr yn debyg iawn i’r Roeg: Ydor ydorum am ‘dewch â dŵr’, a Halgein ydorum am ‘dewch â halen’. Ychwanegodd "
        "Gerallt mai Dur yw dŵr a Halen yw halen yn yr iaith Frythoneg, Cymraeg ei oes ef.[[cite:f10c-gerald-elidyr]]",
        'Yr esgob a wrandawai ar yr hen offeiriad oedd ewythr Gerallt ei hun, Dafydd FitzGerald, esgob Tyddewi, a roddodd i Gerallt ei addysg gyntaf.[[cite:g04-dwb-gerald]]',
        "Esboniodd y tebygrwydd drwy arhosiad hir y Brythoniaid yng Ngwlad Groeg wedi cwymp Caerdroea, cyn iddynt ddod "
        "i’r ynys hon dan Brito, eu harweinydd, y cawsant eu henw ganddo. Yna, fel ysgolhaig, gosododd y gair am halen "
        "mewn saith neu wyth iaith, o’r Roeg a Halen y Frythoneg i Sal y Lladin, Sel y Ffrangeg, Salt y Saesneg a Sout y "
        "Diwtoneg, a rhyfeddu bod cynifer o ieithoedd yn cytuno mewn un gair.[[cite:f10c-gerald-elidyr]]",
        "## Na’i gadarnhau na’i wadu",
        "Gwyddai Gerallt y byddai ei ddarllenwyr yn gofyn beth a feddyliai am daith Elidyr, a rhoddodd ateb gofalus "
        "iddynt. Gyda Sant Awstin dywedodd fod ‘gwyrthiau Duw i’w rhyfeddu, nid i’w trafod’, a chyda Sant Jerôm fod "
        "llawer o bethau sy’n ymddangos yn anghredadwy ac yn annhebygol yn wir serch hynny.[[cite:f10c-gerald-elidyr]]",
        "Felly gosododd flynyddoedd y bachgen ymhlith y bobl fach gyda’r pethau na ddylid na’u cadarnhau na’u gwadu’n "
        "rhy bendant. Ni fynnai osod terfyn ar allu Duw drwy ei wadu, nac ymestyn y tu hwnt i’w fesur drwy gredu’n rhy "
        "barod, a gadawodd i air yr offeiriad ei hun sefyll.[[cite:f10c-gerald-elidyr]]",
        "## Arglwyddes Llyn y Fan Fach",
        "Nid gwlad Elidyr dan y ddaear oedd yr unig gyfarfod rhwng y byd hwn a’r llall a gofiai’r Cymry. Yn y bryniau uwch "
        "Llanddeusant, daeth arglwyddes i fyny o Lyn y Fan Fach a phriodi llanc o Flaensawdde, ac wedi’r drydedd ergyd "
        "ddiachos aeth yn ôl i’r dŵr.[[cite:g44-mj-myddfai]]",
        "Roedd hi’n dal i ofalu am ei meibion. Cyfarfu â’r hynaf, Rhiwallon, wrth adwy’r mynydd a elwir o hyd yn Llidiad y Meddygon, "
        "a rhoddodd iddo god o feddyginiaethau, gan ddweud mai ef a’i deulu fyddai meddygon medrusaf y wlad am lawer "
        "cenhedlaeth.[[cite:g44-mj-myddfai]]",
        "Yma mae’r hen gof yn cwrdd â’r cofnod. Bu Rhiwallon yn feddyg ym Myddfai, a chyda’i feibion Cadwgan, Gruffudd ac "
        "Einion daeth yn feddyg i Rys Gryg o dŷ Dinefwr. Yn y bedwaredd ganrif ar ddeg ysgrifennwyd tua phum cant o’u "
        "meddyginiaethau yn Llyfr Coch Hergest, a chariodd ei ddisgynyddion y gwaith ymlaen hyd y ddeunawfed ganrif. Fel "
        "pêl aur Elidyr, o’r wlad arall y daeth rhodd arglwyddes y llyn; yn wahanol iddi, fe arhosodd, ac iacháu pobl "
        "Cymru am bum can mlynedd.[[cite:g06-nbgw-myddfai]]",
    ],
)

# ======================================================================== Pontarddulais
ADD["town:town-pontarddulais"] = dict(
    en=[
        "## The Parish of Llandeilo Tal-y-bont",
        "Before the choir and the bridge made its name, Pontarddulais was a village in the old parish of Llandeilo "
        "Tal-y-bont. In 1841 that parish held 1,410 people and stretched for eight miles along the Loughor, the river "
        "that here divides Glamorgan from Carmarthenshire, over some 6,000 acres of field, pasture, common and "
        "wood.[[cite:f10c-lewis-llandeilo]]",
        "It lay within the great coal basin of the county. There was good bituminous coal in the south-west and a "
        "hard coal in the north-east, an extensive colliery towards Loughor and another towards Llangyfelach, and iron "
        "ore in quantity. At high tide the river could be sailed right up to the church, and small boats brought in "
        "limestone to be burnt for the farms.[[cite:f10c-lewis-llandeilo]]",
        "The parish kept much older marks too. About two hundred yards from the Loughor stood the mound the people "
        "called Banc Llwyn-y-domen, with a trench round it, thought to have been raised to guard the crossing of the "
        "river, with a like mound facing it across the water in Llanedi. At Court-y-carw there had been a small "
        "monastery belonging to the abbey of Neath.[[cite:f10c-lewis-llandeilo]]",
        'The village itself was busy with chapels and schools. There were places of worship for the Baptists, the Independents, the Wesleyans and the Calvinistic Methodists; handsome National schools for boys and girls had lately been built, there was a British school as well, and three Sunday schools were held.[[cite:f10c-lewis-llandeilo]]',
        "## St Teilo’s on the Marsh",
        "The church that gave the parish its name stood in a strange and lonely place. Lewis found St Teilo’s "
        "spacious but low, set right on the edge of the Loughor about a mile below the populous village of "
        "Pont-ar-Ddulas, among wet marshes so often flooded in winter that even the footpaths to it were under "
        "water.[[cite:f10c-lewis-llandeilo]]",
        "It was an old building. It is believed to have been built in the late twelfth or thirteenth century, with "
        "small chapels added beside the chancel in the fourteenth and an aisle on the south side about 1400. A "
        "datestone of 1736 marks work on the west wall, and box pews and a three-decker pulpit came in 1810. The stone "
        "font, perhaps of the thirteenth century or earlier, is probably the oldest thing in it.[[cite:f10c-museum-teilo]]",
        "In 1984 and 1985 the whole church was taken down, stone by stone, and carried to St Fagans National Museum of "
        "History, where it opened to the public in 2007. It has been made again as it may have looked about 1530, with "
        "its rood screen and loft, altars, carvings and brightly coloured paintings on every wall. The people of "
        "Pontarddulais still hold it dear: more than thirty of them have travelled to St Fagans to worship there on "
        "St Teilo’s Day, in the church that once stood in their town.[[cite:f10c-museum-teilo,g28-stteilo-stfagans]]",
        "## Llawdden of Loughor",
        "The parish gave Wales a poet as well as a church. Lewis wrote that at Glynloughor, a hamlet in the parish, was "
        "born Ieuan Llawdden, the most celebrated poet of his time, who was for many years curate of Machynlleth and "
        "who came home to his native place at the end of his life.[[cite:f10c-lewis-llandeilo]]",
        "Llawdden was a cywyddwr who sang between 1450 and 1480. His cywydd to Ieuan Gwyn ap Gwilym Fwyaf shows that "
        "he was a native of Loughor, though he was known as ‘Llawdden of Machynlleth’. Most of his poems were made for "
        "the families of Thomas ap Rhosier of Hergest and of Phylip ap Rhys and Maredudd Fychan of Maelienydd, and he "
        "was at the great eisteddfod held at Carmarthen in 1451. His poems survive in manuscripts of the sixteenth and "
        "seventeenth centuries, and tradition says he was buried at Llanuwchllyn.[[cite:f10c-dwb-llawdden]]",
        "So the song of Pontarddulais is older than its choir. From Llawdden in the fifteenth century to the male voice "
        "choir of today, the banks of the Loughor have sent the voices of Wales out to the world.[[cite:f10c-dwb-llawdden]]",
    ],
    cy=[
        "## Plwyf Llandeilo Tal-y-bont",
        "Cyn i’r côr a’r bont wneud ei henw, pentref yn hen blwyf Llandeilo Tal-y-bont oedd Pontarddulais. Yn 1841 roedd "
        "1,410 o bobl yn y plwyf hwnnw, ac ymestynnai am wyth milltir ar hyd Llwchwr, yr afon sy’n gwahanu Morgannwg a "
        "Sir Gaerfyrddin yma, dros ryw 6,000 erw o gaeau, porfa, tir comin a choed.[[cite:f10c-lewis-llandeilo]]",
        "Roedd o fewn maes glo mawr y sir. Roedd glo rhwym da yn y de-orllewin a glo caled yn y gogledd-ddwyrain, glofa "
        "fawr tua Chasllwchwr ac un arall tua Llangyfelach, a digon o fwyn haearn. Ar benllanw gellid hwylio’r afon hyd "
        "at yr eglwys, a deuai cychod bach â chalch i’w losgi ar gyfer y ffermydd.[[cite:f10c-lewis-llandeilo]]",
        "Cadwai’r plwyf olion hŷn o lawer hefyd. Tua dau gan llath o Lwchwr safai’r twmpath a elwid gan y bobl yn Fanc "
        "Llwyn-y-domen, â ffos o’i gwmpas, a godwyd efallai i warchod croesfan yr afon, ac un tebyg yn ei wynebu dros y "
        "dŵr yn Llanedi. Yng Nghwrt-y-carw bu mynachlog fach yn perthyn i abaty Nedd.[[cite:f10c-lewis-llandeilo]]",
        'Roedd y pentref ei hun yn brysur gan gapeli ac ysgolion. Roedd addoldai gan y Bedyddwyr, yr Annibynwyr, y Wesleaid a’r Methodistiaid Calfinaidd; codwyd ysgolion Cenedlaethol hardd i fechgyn a merched yn ddiweddar, roedd ysgol Frutanaidd hefyd, a chynhelid tair ysgol Sul.[[cite:f10c-lewis-llandeilo]]',
        "## Eglwys Teilo ar y gors",
        "Safai’r eglwys a roddodd ei henw i’r plwyf mewn lle rhyfedd ac unig. Cafodd Lewis eglwys Teilo yn eang ond yn "
        "isel, ar union fin Llwchwr tua milltir islaw pentref poblog Pont-ar-Ddulas, ymysg corsydd gwlyb a fyddai dan "
        "lifogydd mor aml yn y gaeaf fel bod hyd yn oed y llwybrau ati dan ddŵr.[[cite:f10c-lewis-llandeilo]]",
        "Roedd yn adeilad hen. Credir iddi gael ei chodi yn niwedd y ddeuddegfed ganrif neu’r drydedd ar ddeg, gyda "
        "chapeli bach wrth y gangell yn y bedwaredd ar ddeg ac ystlys ar yr ochr ddeheuol tua 1400. Mae carreg ddyddiad "
        "1736 yn nodi gwaith ar y mur gorllewinol, a daeth corau caeedig a phulpud trillawr yn 1810. Y fedyddfaen garreg, "
        "o’r drydedd ganrif ar ddeg neu’n gynharach efallai, yw’r peth hynaf ynddi yn ôl pob tebyg.[[cite:f10c-museum-teilo]]",
        "Yn 1984 a 1985 tynnwyd yr eglwys gyfan i lawr, garreg wrth garreg, a’i chario i Sain Ffagan Amgueddfa Werin "
        "Cymru, lle agorodd i’r cyhoedd yn 2007. Fe’i gwnaed eto fel yr oedd tua 1530, gyda’i chroglen a llofft y grog, "
        "allorau, cerfiadau a phaentiadau lliwgar ar bob mur. Mae pobl Pontarddulais yn dal i’w thrysori: mae dros "
        "ddeg ar hugain ohonynt wedi teithio i Sain Ffagan i addoli yno ar Ŵyl Teilo, yn yr eglwys a safai unwaith yn eu "
        "tref.[[cite:f10c-museum-teilo,g28-stteilo-stfagans]]",
        "## Llawdden o Gasllwchwr",
        "Rhoddodd y plwyf fardd i Gymru yn ogystal ag eglwys. Ysgrifennodd Lewis mai yng Nglynllwchwr, pentrefan yn y "
        "plwyf, y ganed Ieuan Llawdden, bardd enwocaf ei oes, a fu’n gurad Machynlleth am flynyddoedd ac a ddaeth adref "
        "i’w fro ar ddiwedd ei oes.[[cite:f10c-lewis-llandeilo]]",
        "Cywyddwr a ganai rhwng 1450 a 1480 oedd Llawdden. Dengys ei gywydd i Ieuan Gwyn ap Gwilym Fwyaf ei fod yn "
        "frodor o Gasllwchwr, er mai ‘Llawdden o Fachynlleth’ y’i gelwid. Canodd y rhan fwyaf o’i gerddi i deuluoedd "
        "Thomas ap Rhosier o Hergest a Phylip ap Rhys a Maredudd Fychan o Faelienydd, a bu yn yr eisteddfod fawr a "
        "gynhaliwyd yng Nghaerfyrddin yn 1451. Mae ei gerddi wedi goroesi mewn llawysgrifau o’r unfed ganrif ar bymtheg "
        "a’r ail ganrif ar bymtheg, ac yn ôl traddodiad fe’i claddwyd yn Llanuwchllyn.[[cite:f10c-dwb-llawdden]]",
        "Felly mae cân Pontarddulais yn hŷn na’i chôr. O Lawdden yn y bymthegfed ganrif hyd y côr meibion heddiw, mae "
        "glannau Llwchwr wedi anfon lleisiau Cymru allan i’r byd.[[cite:f10c-dwb-llawdden]]",
    ],
)

# ======================================================================== Valley
ADD["town:town-valley"] = dict(
    en=[
        "## Crossing to Holy Island",
        "Before the Cob was built, the way from Anglesey to Holy Island lay through the water. Samuel Lewis wrote in "
        "1849 that a narrow strait parts the island from the mainland of Anglesey, and that in some places it could be "
        "forded at low water. Over it the great Holyhead road was carried on an embankment about three-quarters of a "
        "mile long, with an arch of nineteen feet span in its centre.[[cite:f10c-lewis-holyhead]]",
        "The island beyond holds the parishes of Holyhead and Rhoscolyn. Because it is the part of Britain nearest to "
        "Ireland, Holyhead was the chief station for carrying the mails to Dublin, and it was over this strait that the road "
        "to the packet boats ran. In 1821 the royal squadron anchored in Holyhead bay on the night of 6 August and "
        "George IV landed the next day, and the Triumphal Arch in the town was raised to mark it.[[cite:f10c-lewis-holyhead]]",
        'Holyhead itself was growing fast because of the Irish traffic. A new line of road had been built along a lofty embankment on the shore of the sandy estuary for more than a mile, from the entrance of the town to the start of the pier, and a swivel bridge over the Sound joined the pier to the land, with the custom-house, the harbourmaster’s offices and the post office stores beyond it.[[cite:f10c-lewis-holyhead]]',
        'The sea crossing could be cruel. On 18 December 1790 the Charlemont packet, of Parkgate, was wrecked on Salt Island at the mouth of Holyhead harbour, and 110 people were lost.[[cite:f10c-lewis-holyhead]]',
        "## Telford’s Road",
        "The embankment was one link in one of the great roads of its age. After the Act of Union of 1801 a programme "
        "was begun to improve the roads between London and Dublin, and in 1811 Thomas Telford was commissioned to "
        "survey the roads from London to Holyhead. He began work on the northern stretch at Shrewsbury in 1817.[[cite:f10c-lb-stanley]]",
        "Telford was born in 1757 at Westerkirk in Dumfriesshire, a shepherd’s son, and began his working life as "
        "apprentice to a stonemason. In 1793 he became engineer to the Ellesmere Canal, which was meant to join the "
        "Mersey, the Dee and the Severn, and for it he built the aqueducts at Chirk and Pontcysyllte, and on the Holyhead road he went on to raise the suspension bridge over the Menai, begun in "
        "August 1819 and practically complete by April 1825, and a similar bridge at Conwy. He died in London in 1834 "
        "and was buried in Westminster Abbey.[[cite:f10c-dwb-telford]]",
        'His aqueduct at Pontcysyllte, built between 1795 and 1805, was hailed when it was finished as one of the boldest efforts of human invention in modern times.[[cite:f10c-dwb-telford]]',
        "The Stanley Embankment was his design. It was built by the contractors Gill and Hodges, beginning in 1815 and "
        "finishing in 1822, to carry the new road across the strait to Holy Island.[[cite:f10c-lb-stanley]]",
        "## The Railway on the Cob",
        "Within thirty years the embankment carried a second road. In the late 1840s more work was done so that "
        "the railway could cross it as well, and the first trains ran between Llanfairpwllgwyngyll and Holyhead in the "
        "summer of 1849.[[cite:f10c-lb-stanley]]",
        "The Cob is a great work to look at even now. It runs for 1,189 metres, about 1,300 yards, and stands 4.87 "
        "metres high. At its base it is 34.75 metres wide, tapering to 10.36 metres at the top. The A5 runs along its "
        "eastern side and the main railway from Euston to Holyhead along the west, with a tall wall of rubble stone "
        "between them, and it is faced with stone against the storms.[[cite:f10c-lb-stanley]]",
        "It was listed in 1998 as a fine example of Telford’s work on the A5, and as a structure of immense local "
        "importance for carrying the road and the railway between London and Dublin. Every day it still carries "
        "people across the strait that travellers once forded at low tide.[[cite:f10c-lb-stanley]]",
    ],
    cy=[
        "## Croesi i Ynys Gybi",
        "Cyn codi’r Cob, drwy’r dŵr yr âi’r ffordd o Fôn i Ynys Gybi. Ysgrifennodd Samuel Lewis yn 1849 fod culfor yn "
        "gwahanu’r ynys oddi wrth dir mawr Môn, ac y gellid ei rydio mewn mannau ar drai. Drosto yr âi ffordd fawr "
        "Caergybi ar arglawdd tua thri chwarter milltir o hyd, gyda bwa o bedair troedfedd ar bymtheg yn ei ganol.[[cite:f10c-lewis-holyhead]]",
        "Mae plwyfi Caergybi a Rhoscolyn ar yr ynys y tu hwnt. Gan mai dyma’r rhan o Brydain agosaf at Iwerddon, Caergybi "
        "oedd prif orsaf cludo’r post i Ddulyn, a dros y culfor hwn yr âi’r ffordd at y llongau post. Yn 1821 bwriodd y "
        "llynges frenhinol angor ym mae Caergybi ar noson 6 Awst a glaniodd Siôr IV drannoeth, a chodwyd y Bwa Buddugoliaethus yn y dref i gofio hynny.[[cite:f10c-lewis-holyhead]]",
        'Roedd Caergybi ei hun yn tyfu’n gyflym oherwydd y fasnach ag Iwerddon. Codwyd ffordd newydd ar arglawdd uchel ar lan y traeth am dros filltir, o fynedfa’r dref hyd at ddechrau’r pier, ac unai pont dro dros y Swnt y pier â’r tir, gyda’r tollty, swyddfeydd meistr yr harbwr a stordy’r swyddfa bost y tu hwnt iddi.[[cite:f10c-lewis-holyhead]]',
        'Gallai’r fordaith fod yn greulon. Ar 18 Rhagfyr 1790 drylliwyd llong bost y Charlemont, o Parkgate, ar Ynys Halen wrth geg harbwr Caergybi, a chollwyd 110 o bobl.[[cite:f10c-lewis-holyhead]]',
        "## Ffordd Telford",
        "Un ddolen oedd yr arglawdd yn un o ffyrdd mawr ei hoes. Wedi Deddf Uno 1801 dechreuwyd rhaglen i wella’r ffyrdd "
        "rhwng Llundain a Dulyn, ac yn 1811 comisiynwyd Thomas Telford i arolygu’r ffyrdd o Lundain i Gaergybi. "
        "Dechreuodd ar y rhan ogleddol yn Amwythig yn 1817.[[cite:f10c-lb-stanley]]",
        "Ganed Telford yn 1757 yn Westerkirk yn Swydd Dumfries, yn fab i fugail, a dechreuodd ei fywyd gwaith yn brentis "
        "i saer maen. Yn 1793 daeth yn beiriannydd Camlas Ellesmere, a fwriadwyd i gysylltu Merswy, Dyfrdwy a Hafren, ac iddi hi cododd draphontydd dŵr y Waun a Phontcysyllte, ac ar "
        "ffordd Caergybi aeth ymlaen i godi’r bont grog dros y Fenai, a ddechreuwyd ym mis Awst 1819 ac a oedd bron yn "
        "gyflawn erbyn Ebrill 1825, a phont debyg yng Nghonwy. Bu farw yn Llundain yn 1834 a’i gladdu yn Abaty "
        "Westminster.[[cite:f10c-dwb-telford]]",
        'Pan orffennwyd ei draphont ddŵr ym Mhontcysyllte, a godwyd rhwng 1795 a 1805, fe’i galwyd yn un o ymdrechion mwyaf beiddgar dyfeisgarwch dyn yn yr oes fodern.[[cite:f10c-dwb-telford]]',
        "Ei gynllun ef oedd Arglawdd Stanley. Fe’i codwyd gan y contractwyr Gill a Hodges, gan ddechrau yn 1815 a gorffen "
        "yn 1822, i gludo’r ffordd newydd dros y culfor i Ynys Gybi.[[cite:f10c-lb-stanley]]",
        "## Y rheilffordd ar y Cob",
        "O fewn deng mlynedd ar hugain roedd yr arglawdd yn cludo ail ffordd. Yn niwedd y 1840au gwnaed rhagor o waith fel y "
        "gallai’r rheilffordd ei groesi hefyd, a rhedodd y trenau cyntaf rhwng Llanfairpwllgwyngyll a Chaergybi yn haf 1849.[[cite:f10c-lb-stanley]]",
        "Mae’r Cob yn waith mawr i edrych arno hyd yn oed heddiw. Mae’n ymestyn am 1,189 metr, tua 1,300 llath, ac yn "
        "sefyll 4.87 metr o uchder. Yn ei waelod mae’n 34.75 metr o led, gan gulhau i 10.36 metr ar y brig. Mae’r A5 ar "
        "hyd ei ochr ddwyreiniol a’r brif reilffordd o Euston i Gaergybi ar hyd y gorllewin, gyda mur uchel o gerrig "
        "rwbel rhyngddynt, ac mae wedi’i wynebu â cherrig rhag y stormydd.[[cite:f10c-lb-stanley]]",
        "Fe’i rhestrwyd yn 1998 yn enghraifft wych o waith Telford ar yr A5, ac yn adeiladwaith o bwys lleol aruthrol am "
        "gludo’r ffordd a’r rheilffordd rhwng Llundain a Dulyn. Bob dydd mae’n dal i gludo pobl dros y culfor y bu "
        "teithwyr unwaith yn ei rydio ar drai.[[cite:f10c-lb-stanley]]",
    ],
)

# ======================================================================== Pencader
ADD["town:town-pencader"] = dict(
    en=[
        "## The Head of the Chair",
        "After the kings and the castles, Pencader became a quiet village of the Teifi country. Samuel Lewis described "
        "it in 1849 as a chapelry in the parish of Llanfihangel-ar-Arth, ten miles north of Carmarthen, whose name "
        "means ‘the head chair’. It lay in a vale on the banks of the Tâfwili stream, which falls into the Teifi, and "
        "the road from Carmarthen to Lampeter ran through the village.[[cite:f10c-lewis-pencader]]",
        "The road was far older than the village. A Roman road from Carmarthen to Lampeter had passed through the "
        "chapelry, so the way that brought Henry II and his army here had been trodden since Roman times.[[cite:f10c-lewis-pencader]]  Lewis also remembered that the king had come in 1163 against Rhys ap Gruffudd and, after the two came to "
        "terms, went back to England taking nephews of Rhys as hostages.[[cite:f10c-lewis-pencader]]",
        "The old chapel of Pencader had been in ruins for more than a century by Lewis’s day, but its graveyard was "
        "still kept with care. A British school was opened in the village in 1846.[[cite:f10c-lewis-pencader,f10c-lewis-llanfihangel]]",
        "## St Michael’s above the Teifi",
        "Pencader’s mother parish was a wide one. Llanfihangel-ar-Arth had 1,993 people in 1841 and stretched nearly "
        "eight miles from north to south and seven from east to west, over 17,020 acres. A handsome stone bridge "
        "carried the Carmarthen to Aberystwyth road over the Teifi, and fairs were held on 12 May and 10 October.[[cite:f10c-lewis-llanfihangel]]",
        "The church of St Michael stands on a rise on the south bank of the Teifi, with a wide view of the river and "
        "the country round. In its churchyard is an old memorial stone, carved in Latin: ‘Hic Jacet Ulcacinus Filius "
        "Senomacili’, here lies Ulcacinus son of Senomacilus. There were chapels of the Independents, the Calvinistic "
        "Methodists and the Particular Baptists, and five Sunday schools.[[cite:f10c-lewis-llanfihangel]]",
        "Lewis also recorded the battlefield. Near the village were the remains of an ancient camp, which he thought "
        "had probably been raised by Hywel in his struggle with Gruffudd ap Llywelyn, the battle with which the story "
        "of Pencader begins.[[cite:f10c-lewis-llanfihangel]]",
        'The parish held other marks of the distant past that no one could explain. On the banks of the Teifi, near the boundary with Llanllwni, was a lofty earthen bank whose history was unknown, and there were three burial mounds in the parish, of which nothing was on record. Lewis noted, too, that Gerald himself had placed both the battle between Hywel and Gruffudd and the meeting of Rhys ap Gruffudd with Henry II in this parish.[[cite:f10c-lewis-llanfihangel]]',
        "## Henry’s Three Roads into Wales",
        "Gerald of Wales knew why the king’s march to Pencader had come to nothing. Henry II, he wrote, invaded Wales "
        "three times with an army: first North Wales; then South Wales, along the sea-coast of Glamorgan and Gower as "
        "far as Carmarthen and Pencadair, coming home by Elfael and Maelienydd; and last Powys, near Oswestry.[[cite:f10c-gerald-henry]]",
        "In every one of them, Gerald said, the king failed, because he did not trust the wise and well-informed "
        "leaders of the country itself, but took his advice from men who lived far from the March and did not know "
        "the ways of its people.[[cite:f10c-gerald-henry]]",
        "## The Words That Lasted",
        "Of all those campaigns, it is one sentence spoken at Pencader that the world remembers. W. Llewelyn Williams, "
        "introducing Gerald’s books in 1908, wrote that Gerald knew Cymraeg and loved the music of cynghanedd, and "
        "that he could not hide his sympathy with the undying resolve of his countrymen to keep alive the language "
        "that marks them out among the nations of the world.[[cite:f10c-gerald-intro]]",
        "That sympathy, Williams said, is plain in the story Gerald chose to place at the very end of his Description "
        "of Wales: the old man of Pencader, whom Henry II asked whether the Welsh could stand against his might. So the "
        "village at the head of the chair gave the Cymry the words that have spoken for them ever since.[[cite:f10c-gerald-intro]]",
    ],
    cy=[
        "## Pen y gadair",
        "Wedi’r brenhinoedd a’r cestyll, daeth Pencader yn bentref tawel yng ngwlad Teifi. Disgrifiodd Samuel Lewis ef yn "
        "1849 fel capelwriaeth ym mhlwyf Llanfihangel-ar-Arth, ddeng milltir i’r gogledd o Gaerfyrddin, ac ystyr ei enw "
        "yw ‘pen y gadair’. Gorweddai mewn dyffryn ar lan nant Tâfwili, sy’n llifo i Deifi, ac âi’r ffordd o Gaerfyrddin "
        "i Lanbedr drwy’r pentref.[[cite:f10c-lewis-pencader]]",
        "Roedd y ffordd yn llawer hŷn na’r pentref. Aethai ffordd Rufeinig o Gaerfyrddin i Lanbedr drwy’r gapelwriaeth, "
        "felly roedd y ffordd a ddaeth â Harri II a’i fyddin yma wedi’i throedio ers oes y Rhufeiniaid.[[cite:f10c-lewis-pencader]]  Cofiai "
        "Lewis hefyd i’r brenin ddod yn 1163 yn erbyn Rhys ap Gruffudd ac, wedi i’r ddau gytuno, iddo fynd yn ôl i Loegr "
        "gan fynd â neiaint Rhys yn wystlon.[[cite:f10c-lewis-pencader]]",
        "Roedd hen gapel Pencader yn adfail ers dros ganrif erbyn dydd Lewis, ond cedwid ei fynwent yn ofalus o hyd. "
        "Agorwyd ysgol Frutanaidd yn y pentref yn 1846.[[cite:f10c-lewis-pencader,f10c-lewis-llanfihangel]]",
        "## Eglwys Mihangel uwch Teifi",
        "Roedd mam-blwyf Pencader yn un eang. Roedd 1,993 o bobl yn Llanfihangel-ar-Arth yn 1841, ac ymestynnai bron wyth "
        "milltir o’r gogledd i’r de a saith o’r dwyrain i’r gorllewin, dros 17,020 erw. Cludai pont gerrig hardd y "
        "ffordd o Gaerfyrddin i Aberystwyth dros Deifi, a chynhelid ffeiriau ar 12 Mai a 10 Hydref.[[cite:f10c-lewis-llanfihangel]]",
        "Saif eglwys Mihangel ar godiad tir ar lan ddeheuol Teifi, â golwg eang ar yr afon a’r wlad o gwmpas. Yn ei "
        "mynwent mae hen garreg goffa, wedi’i cherfio yn Lladin: ‘Hic Jacet Ulcacinus Filius Senomacili’, yma y gorwedd "
        "Ulcacinus fab Senomacilus. Roedd capeli gan yr Annibynwyr, y Methodistiaid Calfinaidd a’r Bedyddwyr Neilltuol, a "
        "phum ysgol Sul.[[cite:f10c-lewis-llanfihangel]]",
        "Cofnododd Lewis faes y frwydr hefyd. Ger y pentref roedd olion hen wersyll, a godwyd yn ôl pob tebyg, meddai, gan "
        "Hywel yn ei frwydr â Gruffudd ap Llywelyn, y frwydr y mae hanes Pencader yn dechrau â hi.[[cite:f10c-lewis-llanfihangel]]",
        'Roedd yn y plwyf olion eraill o’r gorffennol pell na allai neb eu hesbonio. Ar lan Teifi, ger y ffin â Llanllwni, roedd clawdd pridd uchel nad oedd neb yn gwybod ei hanes, ac roedd tri thwmpath claddu yn y plwyf heb ddim wedi’i gofnodi amdanynt. Nododd Lewis hefyd fod Gerallt ei hun wedi gosod y frwydr rhwng Hywel a Gruffudd a chyfarfod Rhys ap Gruffudd â Harri II yn y plwyf hwn.[[cite:f10c-lewis-llanfihangel]]',
        "## Tair ffordd Harri i Gymru",
        "Gwyddai Gerallt Gymro pam na ddaeth dim o ymdaith y brenin i Bencader. Ymosododd Harri II ar Gymru dair gwaith â "
        "byddin, meddai: yn gyntaf ar Ogledd Cymru; yna ar Dde Cymru, ar hyd glannau Morgannwg a Gŵyr hyd at Gaerfyrddin "
        "a Phencader, gan ddod adref drwy Elfael a Maelienydd; ac yn olaf ar Bowys, ger Croesoswallt.[[cite:f10c-gerald-henry]]",
        "Ym mhob un ohonynt, medd Gerallt, methodd y brenin, am nad ymddiriedai yn arweinwyr doeth a gwybodus y wlad ei "
        "hun, ond cymryd cyngor gan ddynion a oedd yn byw ymhell o’r Mers ac nad adwaenent ffyrdd ei phobl.[[cite:f10c-gerald-henry]]",
        "## Y geiriau a barhaodd",
        "O’r holl ymgyrchoedd hynny, un frawddeg a lefarwyd ym Mhencader a gofia’r byd. Ysgrifennodd W. Llewelyn Williams, "
        "wrth gyflwyno llyfrau Gerallt yn 1908, fod Gerallt yn gwybod Cymraeg ac yn caru miwsig y gynghanedd, ac na allai "
        "guddio ei gydymdeimlad â phenderfyniad di-ildio ei gydwladwyr i gadw’n fyw yr iaith sy’n eu gwahanu ymhlith "
        "cenhedloedd y byd.[[cite:f10c-gerald-intro]]",
        "Mae’r cydymdeimlad hwnnw, meddai Williams, yn amlwg yn yr hanes a ddewisodd Gerallt ei osod ar ddiwedd ei "
        "Ddisgrifiad o Gymru: hen ŵr Pencader, y gofynnodd Harri II iddo a allai’r Cymry sefyll yn erbyn ei nerth. Felly "
        "rhoddodd y pentref ar ben y gadair i’r Cymry y geiriau sydd wedi siarad drostynt byth oddi ar hynny.[[cite:f10c-gerald-intro]]",
    ],
)

# ======================================================================== Gresford
ADD["event:Gresford"] = dict(
    en=[
        "## The Friday Night Shift",
        "The men who died at Gresford had gone down on an ordinary Friday night. On the evening of 21 September 1934 "
        "the miners went down into the Dennis section to begin their shift, and it was a particularly busy one, because "
        "many of them were ‘doubling up’ so that they would be free to watch Wrexham play on the Saturday "
        "afternoon.[[cite:f10c-wxm-gresford]]",
        "At 2.08 on the Saturday morning the explosion tore through the pit. Edward Williams, the engine attendant at "
        "the Dennis, remembered how it came: ‘It came nearer like thunder and then the place was all black. You "
        "couldn’t see anything.’[[cite:f10c-wxm-gresford]]",
        "## The Rescue Men",
        "More than two hundred rescue workers went down into the workings. Of the eleven bodies they brought "
        "out, three were men of the first rescue team, who gave their own lives trying to reach their comrades. One of "
        "the rescuers said the mine was ‘just like hell’.[[cite:f10c-wxm-gresford]]",
        "As the news reached the town, crowds gathered round the pithead, women and children waiting for their loved "
        "ones. After forty hours of toil it was clear that there was no one left alive to save, and the "
        "shafts were closed at six o’clock on the Sunday evening.[[cite:f10c-wxm-gresford]]",
        "## Widows and Orphans",
        "The loss did not end when the shafts were sealed. The explosion left two hundred women widowed, eight hundred "
        "children without a father and sixteen hundred men without work. At that time a widow had few ways of earning "
        "a living, and the men of the pit had to look for work elsewhere, often in vain; it was six months before the "
        "mine opened again.[[cite:f10c-wxm-gresford]]",
        "The whole country answered. The disaster was national news, the King sent word, and a relief fund raised "
        "more than £550,000 for the families. Almost every village in what is now the county borough of Wrexham lost "
        "someone.[[cite:f10c-wxm-gresford]]",
        "## The Vale of Gresford",
        "The village that gave the pit its name had been known for its beauty long before the coal. In 1849 Samuel "
        "Lewis called the little Vale of Gresford, watered by the Alyn, one of the loveliest valleys in Wales, with "
        "the church standing high on a wooded rise. Coal was already being worked in Gwersyllt township, and the "
        "Chester and Shrewsbury railway ran along the vale with stations at Rossett and Gresford, and cattle fairs were held there six times a year, from Easter Monday to late October.[[cite:f10c-lewis-gresford]]",
        "All Saints church, he wrote, was spacious and elegant, its lofty tower crowned with figures of the twelve "
        "apostles and a statue of Henry VII, its oak roofs carved with fruit and flowers, with its rood screen still "
        "whole and fine old stained glass in its windows.[[cite:f10c-lewis-gresford]]",
        'The name of the village is older than any of this. Gresford means the ‘grass ford’, probably a crossing of the Alyn just below the church; it was written Gretford in 1086 and Gresford in 1273. Domesday Book records the manor with a church and a priest, and the list of the rectors of Gresford goes back to 1284.[[cite:g24-cpat-gresford]]',
        'Round the church the village kept its old buildings. Strode House, north of the churchyard, was built in 1725 as a school with almshouses, below the churchyard was a holy well, All Saints Well, and the base of a medieval cross still stands where two roads meet. In the parish too stood great houses: Gresford Lodge, designed by Sir Jeffry Wyatville, Gwersyllt Park, and Trevalyn Hall, the old home of the Trevors.[[cite:g24-cpat-gresford,f10c-lewis-gresford]]',
        "It is in that church, in the St Catherine’s or Trevor chapel, that the memorial book and fresco commemorating the 266 "
        "people who died in the disaster now rest, and its famous bells are counted among the Seven Wonders of Wales.[[cite:g24-nct-gresford]] "
        "Every year on 22 September the people of Wrexham gather at the Miners’ Wheel memorial in Bluebell Lane, Pandy, "
        "to remember the men and boys who still lie beneath the ground.[[cite:f10c-wxm-gresford]]",
    ],
    cy=[
        "## Shifft nos Wener",
        "Aethai’r dynion a fu farw yng Ngresffordd i lawr ar nos Wener gyffredin. Ar noson 21 Medi 1934 aeth y glowyr i lawr "
        "i ran y Dennis i ddechrau eu shifft, ac roedd hi’n un arbennig o brysur, am fod llawer ohonynt yn ‘dyblu’ er mwyn "
        "bod yn rhydd i wylio Wrecsam yn chwarae brynhawn Sadwrn.[[cite:f10c-wxm-gresford]]",
        "Am 2.08 fore Sadwrn rhwygodd y ffrwydrad drwy’r pwll. Cofiai Edward Williams, gofalwr yr injan yn y Dennis, sut y "
        "daeth: ‘It came nearer like thunder and then the place was all black. You couldn’t see anything.’[[cite:f10c-wxm-gresford]]",
        "## Yr achubwyr",
        "Aeth dros ddau gant o achubwyr i lawr i’r gweithfeydd. O’r un corff ar ddeg a ddaeth i fyny, roedd tri’n "
        "ddynion y tîm achub cyntaf, a roddodd eu bywydau eu hunain yn ceisio cyrraedd eu cyd-weithwyr. Dywedodd un o’r "
        "achubwyr fod y pwll ‘just like hell’.[[cite:f10c-wxm-gresford]]",
        "Wrth i’r newyddion gyrraedd y dref, ymgasglodd tyrfaoedd o gwmpas pen y pwll, gwragedd a phlant yn disgwyl am "
        "eu hanwyliaid. Wedi deugain awr o lafur roedd yn amlwg nad oedd neb ar ôl yn fyw i’w achub, a chaewyd y "
        "siafftiau am chwech o’r gloch nos Sul.[[cite:f10c-wxm-gresford]]",
        "## Gweddwon ac amddifaid",
        "Ni ddaeth y golled i ben pan seliwyd y siafftiau. Gadawodd y ffrwydrad ddau gant o wragedd yn weddwon, wyth cant o "
        "blant heb dad ac un cant ar bymtheg o ddynion heb waith. Bryd hynny ychydig o ffyrdd oedd gan weddw i ennill "
        "bywoliaeth, a bu’n rhaid i ddynion y pwll chwilio am waith yn rhywle arall, yn ofer yn aml; bu chwe mis cyn i’r "
        "pwll agor eto.[[cite:f10c-wxm-gresford]]",
        "Atebodd y wlad gyfan. Roedd y trychineb yn newyddion cenedlaethol, anfonodd y Brenin air, a chododd cronfa gymorth "
        "dros £550,000 i’r teuluoedd. Collodd bron pob pentref yn yr hyn sydd heddiw’n fwrdeistref sirol Wrecsam "
        "rywun.[[cite:f10c-wxm-gresford]]",
        "## Dyffryn Gresffordd",
        "Roedd y pentref a roddodd ei enw i’r pwll yn enwog am ei harddwch ymhell cyn y glo. Yn 1849 galwodd Samuel Lewis "
        "ddyffryn bach Gresffordd, ac Alun yn llifo drwyddo, yn un o ddyffrynnoedd harddaf Cymru, a’r eglwys yn sefyll yn "
        "uchel ar godiad coediog. Roedd glo’n cael ei weithio eisoes yn nhrefgordd Gwersyllt, a rhedai rheilffordd Caer "
        "ac Amwythig ar hyd y dyffryn gyda gorsafoedd yn yr Orsedd a Gresffordd, a chynhelid ffeiriau gwartheg yno chwe gwaith y flwyddyn, o Ddydd Llun y Pasg hyd ddiwedd mis Hydref.[[cite:f10c-lewis-gresford]]",
        "Roedd eglwys yr Holl Saint, meddai, yn eang ac yn gain, a’i thŵr uchel wedi’i goroni â delwau’r deuddeg apostol "
        "a cherflun o Harri VII, ei thoeau derw wedi’u cerfio â ffrwythau a blodau, a’i chroglen yn gyfan o hyd a hen wydr "
        "lliw braf yn ei ffenestri.[[cite:f10c-lewis-gresford]]",
        'Mae enw’r pentref yn hŷn na dim o hyn. Ystyr Gresffordd yw’r ‘rhyd wair’, croesfan dros Alun ychydig islaw’r eglwys yn ôl pob tebyg; fe’i hysgrifennwyd yn Gretford yn 1086 ac yn Gresford yn 1273. Mae Llyfr Domesday yn cofnodi’r faenor gydag eglwys ac offeiriad, ac mae rhestr rheithorion Gresffordd yn mynd yn ôl i 1284.[[cite:g24-cpat-gresford]]',
        'O gwmpas yr eglwys cadwodd y pentref ei hen adeiladau. Codwyd Tŷ Strode, i’r gogledd o’r fynwent, yn 1725 yn ysgol ac elusendai, islaw’r fynwent roedd ffynnon sanctaidd, Ffynnon yr Holl Saint, ac mae bôn croes ganoloesol yn sefyll o hyd lle mae dwy ffordd yn cwrdd. Yn y plwyf hefyd safai tai mawr: Gresford Lodge, a gynlluniwyd gan Syr Jeffry Wyatville, Parc Gwersyllt, a Neuadd Trefalun, hen gartref y Treforiaid.[[cite:g24-cpat-gresford,f10c-lewis-gresford]]',
        "Yn yr eglwys honno, yng nghapel Catrin neu gapel Trefor, y mae’r llyfr coffa a’r ffresgo sy’n coffáu’r 266 o bobl a fu farw yn y trychineb heddiw, "
        "a chyfrifir ei chlychau enwog ymhlith Saith Rhyfeddod Cymru.[[cite:g24-nct-gresford]] Bob blwyddyn ar 22 Medi daw "
        "pobl Wrecsam ynghyd wrth gofeb Olwyn y Glowyr yn Bluebell Lane, Pandy, i gofio’r dynion a’r bechgyn sy’n gorwedd "
        "dan y ddaear o hyd.[[cite:f10c-wxm-gresford]]",
    ],
)

# ======================================================================== Knighton
ADD["town:town-knighton"] = dict(
    en=[
        "## The Town on the Hill",
        "When the wars of the March were over, Tref-y-clawdd settled into the life of a border market town. Samuel "
        "Lewis found it in 1849 on a rise above the southern bank of the Teme, at the head of a deep vale sheltered on "
        "every side by high, wooded hills. Its two main streets crossed at right angles, and because they ran down the "
        "slope they were always clean, which gave the whole town a neat look.[[cite:f10c-lewis-knighton]]",
        "Knighton had 1,404 people, 1,237 of them in the borough, and a parish of 2,612 acres. Lewis also kept its Welsh "
        "name, Tref-y-clawdd, the town upon the dyke, raised by Offa between his own lands and those of the princes of "
        "Wales.[[cite:f10c-lewis-knighton]]",
        "## Wool and the Thursday Market",
        "The town had once worked the wool of its own hills. The wool that the country people spun in their homes used "
        "to be dressed and dyed in Knighton, and a large woolstapling business was kept up here until 1811; by Lewis’s "
        "time it was cheaper to bring wool from Yorkshire, and flannels and shawls came in from Newtown.[[cite:f10c-lewis-knighton]]",
        "Its market, though, was famous. Every Thursday it was well supplied, and dealers came even from Birmingham "
        "to buy meat, poultry, eggs, butter and cheese. Fairs were held six times a year, in March, May, June, "
        "August, October and November, and the town stood on the high road from Builth and Presteigne to "
        "Shrewsbury.[[cite:f10c-lewis-knighton]]",
        "## Manor, Borough and Church",
        "Knighton was a borough, ‘the Manor and Borough of Knighton’, under a bailiff, burgesses and constables, and "
        "with Knucklas, Cefnllys, Rhayader and Presteigne it shared in sending the member for Radnor to Parliament. "
        "The poor-law union of which it was the head was formed on 9 November 1836, and of its 9,315 people, 6,484 "
        "lived on the Welsh side of the line.[[cite:f10c-lewis-knighton]]",
        'The union reached deep into the hills round about. It took in Knighton, Beguildy, Bleddfa, Heyop, Llananno, Llanbadarn Fynydd, Llanbister, Llandewi Ystradenni, Llangunllo, Llanfihangel Rhydithon and Stanage in Radnorshire, with parishes over the border in Herefordshire and Shropshire, under twenty-three guardians. The petty sessions for the hundred were held in the town, and it was a polling place in the election of the county member.[[cite:f10c-lewis-knighton]]',
        "The church of St Edward stood pleasantly on the bank of the Teme. Schools were opened in 1846, and six small "
        "almshouses, whose founder no one could name, gave a home to the poor. Of the castle that once commanded the "
        "town only the outline of its site could still be traced, and three miles away the remains of a great camp "
        "crowned a steep hill.[[cite:f10c-lewis-knighton]]",
        'A court for the recovery of small debts had once sat here every three weeks; it lapsed for some years, was revived, and finally ended in 1830.[[cite:f10c-lewis-knighton]]',
        "## The Path along the Dyke",
        "In the twentieth century the dyke that named the town brought walkers from all over the world. The Offa’s "
        "Dyke Path, a National Trail of 177 miles named after the dyke and often following it, was opened in the "
        "summer of 1971, running from Sedbury Cliffs near Chepstow, on the Severn estuary, to Prestatyn on the coast "
        "of the north.[[cite:g11-nt-offa]]",
        "Knighton stands on it, at the meeting of two great walks, for here too the Town Clock marks the "
        "start of Glyndŵr’s Way.[[cite:g11-nt-offa,g02-nt-glyndwrsway]]",
        'Glyndŵr’s Way, a National Trail of 135 miles named after Owain Glyndŵr, Prince of Wales, runs from the Town Clock through the hills of mid Wales, reaching its highest point at Foel Fadian, and ends at the canal in Welshpool. Between the two trails, a walker can set out from Knighton along the old border of Offa or into the heart of the country that Owain led. So the town on the dyke, which grew up as a crossing place on the border, is still a place where the roads of Wales meet.[[cite:g02-nt-glyndwrsway,g02-powys-knighton]]',
    ],
    cy=[
        "## Y dref ar y bryn",
        "Wedi i ryfeloedd y Mers ddod i ben, ymdawelodd Tref-y-clawdd i fywyd tref farchnad ar y ffin. Cafodd Samuel "
        "Lewis hi yn 1849 ar godiad tir uwch glan ddeheuol Tefeidiad, ar ben dyffryn dwfn yng nghysgod bryniau uchel, "
        "coediog o bob tu. Croesai ei dwy brif stryd yn sgwâr, a chan eu bod yn rhedeg i lawr y llethr roeddent yn lân "
        "bob amser, a rhoddai hynny olwg daclus i’r dref i gyd.[[cite:f10c-lewis-knighton]]",
        "Roedd 1,404 o bobl yn Nhref-y-clawdd, 1,237 ohonynt yn y fwrdeistref, a phlwyf o 2,612 erw. Cadwodd Lewis ei "
        "henw Cymraeg hefyd, Tref-y-clawdd, y dref ar y clawdd, a godwyd gan Offa rhwng ei diroedd ei hun a rhai "
        "tywysogion Cymru.[[cite:f10c-lewis-knighton]]",
        "## Gwlân a marchnad ddydd Iau",
        "Bu’r dref unwaith yn trin gwlân ei bryniau ei hun. Byddai’r gwlân a nyddai pobl y wlad yn eu cartrefi yn cael ei "
        "drin a’i liwio yn Nhref-y-clawdd, a chadwyd busnes gwlân mawr yma hyd 1811; erbyn amser Lewis roedd yn rhatach dod "
        "â gwlân o Swydd Efrog, a deuai gwlanen a siolau o’r Drenewydd.[[cite:f10c-lewis-knighton]]",
        "Roedd ei marchnad, fodd bynnag, yn enwog. Bob dydd Iau roedd digon ynddi, a deuai prynwyr hyd yn oed o Birmingham i "
        "brynu cig, dofednod, wyau, menyn a chaws. Cynhelid ffeiriau chwe gwaith y flwyddyn, ym mis Mawrth, Mai, Mehefin, "
        "Awst, Hydref a Thachwedd, a safai’r dref ar y ffordd fawr o Lanfair-ym-Muallt a Llanandras i "
        "Amwythig.[[cite:f10c-lewis-knighton]]",
        "## Maenor, bwrdeistref ac eglwys",
        "Bwrdeistref oedd Tref-y-clawdd, ‘Maenor a Bwrdeistref Tref-y-clawdd’, dan feili, bwrdeisiaid a chwnstabliaid, a "
        "chyda Chnwclas, Cefnllys, Rhaeadr a Llanandras rhannai yn y gwaith o anfon aelod Maesyfed i’r Senedd. Ffurfiwyd "
        "undeb deddf y tlodion, a hithau’n ben arno, ar 9 Tachwedd 1836, ac o’i 9,315 o bobl roedd 6,484 yn byw ar ochr "
        "Gymreig y ffin.[[cite:f10c-lewis-knighton]]",
        'Ymestynnai’r undeb yn ddwfn i’r bryniau o gwmpas. Cynhwysai Dref-y-clawdd, Bugeildy, Bleddfa, Heyop, Llananno, Llanbadarn Fynydd, Llanbister, Llandewi Ystradenni, Llangynllo, Llanfihangel Rhydieithon a Stanage ym Maesyfed, gyda phlwyfi dros y ffin yn Swydd Henffordd a Swydd Amwythig, dan dri gwarcheidwad ar hugain. Cynhelid llys bach y cantref yn y dref, ac roedd yn fan pleidleisio yn etholiad aelod y sir.[[cite:f10c-lewis-knighton]]',
        "Safai eglwys Edward yn braf ar lan Tefeidiad. Agorwyd ysgolion yn 1846, a rhoddai chwe elusendy bach, na allai neb "
        "enwi eu sylfaenydd, gartref i’r tlodion. O’r castell a fu unwaith yn rheoli’r dref dim ond amlinell ei safle y "
        "gellid ei holrhain o hyd, a thair milltir i ffwrdd coronai olion gwersyll mawr fryn serth.[[cite:f10c-lewis-knighton]]",
        'Bu llys i adennill mân ddyledion yn eistedd yma bob tair wythnos unwaith; peidiodd am rai blynyddoedd, fe’i hadfywiwyd, a daeth i ben o’r diwedd yn 1830.[[cite:f10c-lewis-knighton]]',
        "## Y llwybr ar hyd y clawdd",
        "Yn yr ugeinfed ganrif daeth y clawdd a enwodd y dref â cherddwyr o bob rhan o’r byd. Agorwyd Llwybr Clawdd Offa, "
        "Llwybr Cenedlaethol 177 milltir a enwyd ar ôl y clawdd ac sy’n ei ddilyn yn aml, yn haf 1971, gan redeg o "
        "Glogwyni Sedbury ger Cas-gwent, ar aber Hafren, i Brestatyn ar arfordir y gogledd.[[cite:g11-nt-offa]]",
        "Saif Tref-y-clawdd arno, lle mae dwy daith fawr yn cwrdd, oherwydd yma hefyd mae Cloc y Dref yn "
        "nodi dechrau Llwybr Glyndŵr.[[cite:g11-nt-offa,g02-nt-glyndwrsway]]",
        'Mae Llwybr Glyndŵr, Llwybr Cenedlaethol 135 milltir a enwyd ar ôl Owain Glyndŵr, Tywysog Cymru, yn rhedeg o Gloc y Dref drwy fryniau canolbarth Cymru, gan gyrraedd ei fan uchaf ar Foel Fadian, ac yn gorffen wrth y gamlas yn y Trallwng. Rhwng y ddau lwybr, gall cerddwr gychwyn o Dref-y-clawdd ar hyd hen ffin Offa neu i galon y wlad a arweiniodd Owain. Felly mae’r dref ar y clawdd, a dyfodd yn fan croesi ar y ffin, yn lle o hyd lle mae ffyrdd Cymru yn cwrdd.[[cite:g02-nt-glyndwrsway,g02-powys-knighton]]',
    ],
)


# ======================================================================== Ferndale
ADD["town:town-ferndale"] = dict(
    en=[
        "## David Davis of Hirwaun",
        "The man who opened the Rhondda Fach to coal began his working life behind a shop counter. David Davis was "
        "born in 1797 at Llanddeusant in Carmarthenshire, and after serving as apprentice to his uncle Lewis Lewis, a "
        "grocer and draper at Merthyr Tydfil, he opened a shop of his own at Hirwaun. He and his wife Mary did well, "
        "brought up five sons and five daughters, and were the mainstays of the young Welsh Wesleyan cause in the "
        "village.[[cite:f10c-dwb-davis]]",
        "From the shop he turned to coal. He opened a small level on Cefn Rhigos, with its wharf at Briton Ferry, and "
        "then took a lease of the steam-coal seams on the Blaengwawr estate at Aberaman, where he began sinking in "
        "1843, sending his coal down to Cardiff first by canal and then by the new Taff Vale Railway. About 1851 he "
        "began another pit at Aber-cwmboi, lower down the Aberdare valley.[[cite:f10c-dwb-davis]]",
        "Then he looked over the mountain to the Rhondda Fach, a valley not only unworked but almost without a track. "
        "After costly sinkings that at first failed, he struck a good seam at the place now called Ferndale, and all "
        "the plant and machinery had to be hauled by horses over the ridge from Aberdare. In 1865, with other "
        "coalowners, he opened the new dock at Penarth, and early in 1866 he took his sons David, Lewis, Frederick and "
        "William into partnership as Davis and Sons. He died on 19 May 1866, aged sixty-nine, and was buried at St "
        "John’s, Aberdare.[[cite:f10c-dwb-davis]]",
        "## Lewis Davis Comes to Ferndale",
        "After his death the sons opened more pits at Ferndale, but the next years were hard ones. With the loss of "
        "the founder and the explosions of 1867 and 1869 the business began to falter, and many miners drifted away "
        "to find work elsewhere.[[cite:f10c-dwb-davis,f10c-rct-ferndale]]",
        "Lewis Davis answered by coming to live among his men. He moved to Ferndale, where he built Brynderwen House, "
        "to oversee the work himself. William Davis retired in 1867 and Frederick died in 1876, and the two surviving "
        "brothers carried the business on.[[cite:f10c-rct-ferndale,f10c-dwb-davis]]",
        'The sorrow of 1867 was felt in every street. The Merthyr Express told of the crowds at the pithead waiting to know their own, and of the bodies brought up day after day, and of one girl who had followed one brother to the grave on the Wednesday and another on the Thursday, while her father and her third brother still lay in the pit. The minute book of the committee that ran the fund for the widows and orphans has been copied so that it can be read today in the three main libraries of Rhondda Cynon Taf.[[cite:f10c-rct-ferndale]]',
        "## A Fiery Coal",
        "The coal that made Ferndale was also what made it dangerous. In the explosion of 10 June 1869 it was the "
        "men of the Duffryn section who were killed, while those working in the Rhondda and Glo-bach sections "
        "escaped. Ferndale was then the only colliery close by working the Aberdare steam coal, known as "
        "a ‘fiery coal’, and great quantities of gas found their way out through its workings.[[cite:f10c-rct-ferndale]]",
        "The pit was worked only with locked safety lamps, and no shots were fired during working hours. The inspector "
        "believed the gas came from an unworked seam, the two-feet-nine, some ten or twelve yards above the Four Feet, "
        "and he urged that the two seams be worked together so that the gas could be carried away by the "
        "ventilation.[[cite:f10c-rct-ferndale]]",
        "The everyday danger never went away: in 1896 alone thirteen men died underground at Ferndale in separate "
        "accidents. In the strike of 1921 the camera caught a striker searching the tips for coal. "
        "That is why the memorial beside the old No. 1 and No. 5 pits remembers not only the dead of 1867 and 1869, but "
        "everyone who worked in the four Ferndale pits.[[cite:f10c-rct-ferndale]]",
    ],
    cy=[
        "## David Davis o Hirwaun",
        "Y tu ôl i gownter siop y dechreuodd y gŵr a agorodd y Rhondda Fach i’r glo ei fywyd gwaith. Ganed David Davis yn "
        "1797 yn Llanddeusant yn Sir Gaerfyrddin, ac wedi bwrw ei brentisiaeth gyda’i ewythr Lewis Lewis, groser a "
        "dilledydd ym Merthyr Tudful, agorodd siop ei hun yn Hirwaun. Llwyddodd ef a’i wraig Mary, magasant bum mab a "
        "phum merch, ac roeddent yn golofnau’r achos Wesleaidd Cymraeg ifanc yn y pentref.[[cite:f10c-dwb-davis]]",
        "O’r siop trodd at y glo. Agorodd lefel fach ar Gefn Rhigos, a’i glanfa yn Llansawel, ac yna cymerodd brydles ar "
        "wythiennau glo ager stad Blaengwawr yn Aberaman, lle dechreuodd suddo yn 1843, gan anfon ei lo i Gaerdydd yn "
        "gyntaf ar y gamlas ac yna ar Reilffordd newydd Cwm Taf. Tua 1851 dechreuodd bwll arall yn Aber-cwm-boi, yn is i "
        "lawr Cwm Cynon.[[cite:f10c-dwb-davis]]",
        "Yna edrychodd dros y mynydd i’r Rhondda Fach, cwm nid yn unig heb ei weithio ond bron heb lwybr. Wedi suddo’n "
        "ddrud a methu i ddechrau, trawodd wythïen dda yn y fan a elwir heddiw’n Lynrhedynog, a bu’n rhaid i geffylau "
        "lusgo’r holl offer a’r peiriannau dros y grib o Aberdâr. Yn 1865, gyda pherchnogion glo eraill, agorodd y doc "
        "newydd ym Mhenarth, ac yn gynnar yn 1866 cymerodd ei feibion David, Lewis, Frederick a William yn bartneriaid, "
        "Davis and Sons. Bu farw ar 19 Mai 1866, yn naw a thrigain oed, a’i gladdu yn eglwys Sant Ioan, "
        "Aberdâr.[[cite:f10c-dwb-davis]]",
        "## Lewis Davis yn dod i Lynrhedynog",
        "Wedi ei farw agorodd y meibion ragor o byllau yng Nglynrhedynog, ond roedd y blynyddoedd nesaf yn rhai caled. Gyda "
        "cholli’r sylfaenydd a ffrwydradau 1867 a 1869 dechreuodd y busnes simsanu, ac aeth llawer o lowyr i ffwrdd i "
        "chwilio am waith mewn mannau eraill.[[cite:f10c-dwb-davis,f10c-rct-ferndale]]",
        "Atebodd Lewis Davis drwy ddod i fyw ymhlith ei ddynion. Symudodd i Lynrhedynog, lle cododd Dŷ Brynderwen, i "
        "oruchwylio’r gwaith ei hun. Ymddeolodd William Davis yn 1867 a bu farw Frederick yn 1876, a chariodd y ddau frawd "
        "arall y busnes ymlaen.[[cite:f10c-rct-ferndale,f10c-dwb-davis]]",
        'Teimlid tristwch 1867 ym mhob stryd. Adroddodd y Merthyr Express am y tyrfaoedd wrth ben y pwll yn disgwyl gwybod am eu hanwyliaid, am y cyrff a godwyd ddydd ar ôl dydd, ac am un ferch a ddilynodd un brawd i’r bedd ddydd Mercher ac un arall ddydd Iau, tra oedd ei thad a’i thrydydd brawd yn dal yn y pwll. Copïwyd llyfr cofnodion y pwyllgor a redai’r gronfa i’r gweddwon a’r amddifaid fel y gellir ei ddarllen heddiw yn nhair prif lyfrgell Rhondda Cynon Taf.[[cite:f10c-rct-ferndale]]',
        "## Glo tanllyd",
        "Y glo a wnaeth Lynrhedynog oedd hefyd yr hyn a’i gwnaeth yn beryglus. Yn ffrwydrad 10 Mehefin 1869 dynion rhan y "
        "Duffryn a laddwyd, a dihangodd y rhai a weithiai yn rhannau’r Rhondda a’r Glo-bach. Glynrhedynog oedd yr unig "
        "lofa gerllaw a weithiai lo ager Aberdâr bryd hynny, a elwid yn ‘lo tanllyd’, a deuai llawer iawn "
        "o nwy allan drwy ei gweithfeydd.[[cite:f10c-rct-ferndale]]",
        "Gweithid y pwll â lampau diogel ar glo yn unig, ac ni thaniwyd ffrwydron yn ystod oriau gwaith. Credai’r "
        "arolygydd fod y nwy’n dod o wythïen heb ei gweithio, y ddwy-droedfedd-naw, rhyw ddeg neu ddeuddeg llath uwchben "
        "y Pedair Troedfedd, ac anogodd weithio’r ddwy wythïen gyda’i gilydd fel y gallai’r awyriad gario’r nwy "
        "ymaith.[[cite:f10c-rct-ferndale]]",
        "Ni chiliodd y perygl beunyddiol: yn 1896 yn unig bu farw tri ar ddeg o ddynion dan ddaear yng Nglynrhedynog mewn "
        "damweiniau ar wahân. Yn streic 1921 daliodd y camera streiciwr yn chwilio’r tomenni am lo. "
        "Dyna pam mae’r gofeb wrth ymyl hen byllau Rhif 1 a Rhif 5 yn cofio nid yn unig meirw 1867 a 1869, ond pawb a "
        "weithiodd ym mhedwar pwll Glynrhedynog.[[cite:f10c-rct-ferndale]]",
    ],
)

# ======================================================================== Gwyrosydd
ADD["person:daniel-james-gwyrosydd"] = dict(
    en=[
        "## The Master of the School of Verse",
        "The young puddler of Treboeth learned his craft from a book, and the man who wrote it had started life "
        "underground as he had. Daniel James had very little schooling, at a local circulating school, and it came to "
        "an end when his father died; the strict metres of Welsh poetry he mastered for himself from the textbook of "
        "Dafydd Morgannwg.[[cite:f10c-cl-james,pi-gwyr-dwb,f10c-pcw-calonlan,f10c-clc-pike]]",
        "Dafydd Morgannwg was David Watkin Jones, born at Merthyr Tydfil on 14 February 1832. He was at work under the "
        "ground before he was ten, and by 1859 he had risen to be an underground fireman, the same year that he won his "
        "first eisteddfod prize. For thirty years he was coal inspector for the French shipping line, the Compagnie "
        "Générale Transatlantique.[[cite:f10c-dwb-dmorg]]",
        "His best-known work was Yr Ysgol Farddol, The Bardic School, a textbook of Welsh prosody first published in "
        "1869, and he also wrote a history of Glamorgan, Hanes Morganwg, in 1874, and a Welsh grammar. In 1888 he became "
        "the first president of the Cardiff Cymmrodorion, and he died at Cardiff in 1905. It was this self-taught "
        "miner who suggested to Daniel James the bardic name of Gwyrosydd.[[cite:f10c-dwb-dmorg,pi-gwyr-dwb]]",
        'Gwyrosydd’s own verse was plain and unassuming, and that was why the people loved it. It appeared first in magazines and newspapers, and then in his three books, printed close to home: Caneuon Gwyrosydd at Plasmarl in 1885, Caniadau Gwyrosydd at Cwmafan in 1892, the book that held Calon Lân, and Aeron Awen Gwyrosydd at Mountain Ash in 1898. He was twice married, first to Ann Hopkin and then, in 1888, to Gwenllian Parry, and he left two sons and two daughters.[[cite:pi-gwyr-dwb]]',
        "## The Boy from Penybryn",
        "The tune that carried Calon Lân round the world was the work of another working man of Swansea. John Hughes "
        "was born on 13 February 1872 in a small cottage at Penybryn in Pembrokeshire, and in 1874 his parents brought "
        "him to Landore. He went to Brynhyfryd School until 1884, when, at twelve years old, he went to work as an "
        "office boy at the Dyffryn Steel and Tinplate Works in Morriston.[[cite:f10c-cl-hughes,f10c-pcw-calonlan,f10c-clc-pike]]",
        "He rose to be commercial manager of the Dyffryn works, and every day he walked to Morriston and home again to his modest house at 3 Stockwell Villas, Mount Pleasant. "
        "In 1895 he married Mary Ann Rees, and they had three daughters, Elizabeth, May and Margaret. On Sundays he led "
        "the singing as precentor of Philadelphia Chapel in the Hafod, and he wrote many hymn tunes and anthems that "
        "were sung at music festivals in Wales and England.[[cite:f10c-cl-hughes,f10c-pcw-calonlan]]",
        "His kindness was remembered as well as his music. On 15 June 1914, instead of walking home, he drove a workman "
        "who had been hurt at the works to Swansea General Hospital. He died the next morning, aged only forty-two, and "
        "was buried at Caersalem Newydd, the Welsh Baptist chapel at Treboeth, where the poet whose words he had "
        "set had been born.[[cite:pi-gwyr-dwb]] [[cite:f10c-cl-hughes,f10c-pcw-calonlan]]",
        "## Two Tunes and a School",
        "Calon Lân did not find its music all at once. Daniel James wrote the words in 1891 while he lived at "
        "Blaengarw, and they were first set to a tune by Thomas Bedford Richards. It was the tune by John Hughes, "
        "the boy from Penybryn, though, that the people took to their hearts, and it is his tune that is sung across the world.[[cite:f10c-cl-james,f10c-cl-hughes,f10c-pcw-calonlan,f10c-clc-pike]]",
        "Treboeth went on honouring its poet. In 1936 a bronze plaque to him was unveiled at the Treboeth Public Hall, "
        "and in 1953 Gwyrosydd Primary School was opened, with room for 520 infant and junior pupils. So the children "
        "of the place where he was born learn in a school that bears his bardic name, and sing the hymn of the pure "
        "heart that he gave to Wales.[[cite:f10c-cl-james,f10c-pcw-calonlan]]",
    ],
    cy=[
        "## Meistr yr Ysgol Farddol",
        "O lyfr y dysgodd pwdlwr ifanc Treboeth ei grefft, ac roedd y gŵr a’i hysgrifennodd wedi dechrau ei fywyd dan "
        "ddaear fel yntau. Ychydig iawn o ysgol a gafodd Daniel James, mewn ysgol gylchynol leol, a daeth i ben pan fu "
        "farw ei dad; meistrolodd fesurau caeth barddoniaeth Gymraeg ei hun o werslyfr Dafydd Morgannwg.[[cite:f10c-cl-james,pi-gwyr-dwb,f10c-pcw-calonlan,f10c-clc-pike]]",
        "Dafydd Morgannwg oedd David Watkin Jones, a aned ym Merthyr Tudful ar 14 Chwefror 1832. Roedd yn gweithio dan "
        "ddaear cyn ei fod yn ddeg oed, ac erbyn 1859 roedd wedi codi’n daniwr dan ddaear, yr un flwyddyn ag yr enillodd "
        "ei wobr eisteddfodol gyntaf. Am ddeng mlynedd ar hugain bu’n arolygydd glo i’r cwmni llongau Ffrengig, y "
        "Compagnie Générale Transatlantique.[[cite:f10c-dwb-dmorg]]",
        "Ei waith enwocaf oedd Yr Ysgol Farddol, gwerslyfr cerdd dafod a gyhoeddwyd gyntaf yn 1869, ac ysgrifennodd hefyd "
        "hanes Morgannwg, Hanes Morganwg, yn 1874, a gramadeg Cymraeg. Yn 1888 daeth yn llywydd cyntaf Cymmrodorion "
        "Caerdydd, a bu farw yng Nghaerdydd yn 1905. Y glöwr hunanddysgedig hwn a awgrymodd i Daniel James yr enw barddol "
        "Gwyrosydd.[[cite:f10c-dwb-dmorg,pi-gwyr-dwb]]",
        'Roedd barddoniaeth Gwyrosydd ei hun yn blaen ac yn ddiymhongar, a dyna pam y carai’r bobl hi. Ymddangosodd gyntaf mewn cylchgronau a phapurau newydd, ac yna yn ei dri llyfr, a argraffwyd yn agos at gartref: Caneuon Gwyrosydd ym Mhlas-marl yn 1885, Caniadau Gwyrosydd yng Nghwmafan yn 1892, y llyfr a gynhwysai Calon Lân, ac Aeron Awen Gwyrosydd yn Aberpennar yn 1898. Bu’n briod ddwywaith, yn gyntaf ag Ann Hopkin ac yna, yn 1888, â Gwenllian Parry, a gadawodd ddau fab a dwy ferch.[[cite:pi-gwyr-dwb]]',
        "## Y bachgen o Benybryn",
        "Gwaith gŵr arall o weithiwr o Abertawe oedd y dôn a gariodd Calon Lân o gwmpas y byd. Ganed John Hughes ar 13 "
        "Chwefror 1872 mewn bwthyn bach ym Mhenybryn yn Sir Benfro, ac yn 1874 daeth ei rieni ag ef i Lan-dŵr. Bu yn "
        "Ysgol Brynhyfryd hyd 1884, pan aeth, yn ddeuddeg oed, i weithio’n fachgen swyddfa yng Ngwaith Dur a Thun y "
        "Dyffryn yn Nhreforys.[[cite:f10c-cl-hughes,f10c-pcw-calonlan,f10c-clc-pike]]",
        "Cododd yn rheolwr masnachol gwaith y Dyffryn, a bob dydd cerddai i Dreforys ac adref eto i’w dŷ diymhongar yn 3 Stockwell Villas, Mount Pleasant. Yn 1895 priododd Mary "
        "Ann Rees, a chawsant dair merch, Elizabeth, May a Margaret. Ar y Sul arweiniai’r canu yng Nghapel Philadelphia "
        "yn yr Hafod, ac ysgrifennodd lawer o donau emyn ac anthemau a genid mewn gwyliau cerdd yng Nghymru a "
        "Lloegr.[[cite:f10c-cl-hughes,f10c-pcw-calonlan]]",
        "Cofid ei garedigrwydd yn ogystal â’i gerddoriaeth. Ar 15 Mehefin 1914, yn lle cerdded adref, aeth â gweithiwr a "
        "anafwyd yn y gwaith i Ysbyty Cyffredinol Abertawe. Bu farw fore trannoeth, yn ddim ond deugain a dwy oed, a’i "
        "gladdu yng Nghaersalem Newydd, capel y Bedyddwyr Cymraeg yn Nhreboeth, lle y ganed y bardd y rhoddodd ei "
        "eiriau ar gân.[[cite:pi-gwyr-dwb]] [[cite:f10c-cl-hughes,f10c-pcw-calonlan]]",
        "## Dwy dôn ac ysgol",
        "Ni chafodd Calon Lân ei miwsig ar unwaith. Ysgrifennodd Daniel James y geiriau yn 1891 pan oedd yn byw ym "
        "Mlaengarw, ac fe’u gosodwyd gyntaf ar dôn gan Thomas Bedford Richards. Ond tôn John Hughes a gymerodd y bobl at "
        "eu calon, a’i dôn ef a genir drwy’r byd.[[cite:f10c-cl-james,f10c-cl-hughes,f10c-pcw-calonlan,f10c-clc-pike]]",
        "Aeth Treboeth ymlaen i anrhydeddu ei bardd. Yn 1936 dadorchuddiwyd plac efydd iddo yn Neuadd Gyhoeddus Treboeth, "
        "ac yn 1953 agorwyd Ysgol Gynradd Gwyrosydd, â lle i 520 o blant babanod ac iau. Felly mae plant y fro lle y’i "
        "ganed yn dysgu mewn ysgol sy’n dwyn ei enw barddol, ac yn canu emyn y galon lân a roddodd i Gymru.[[cite:f10c-cl-james,f10c-pcw-calonlan]]",
    ],
)

# ======================================================================== Llansteffan
ADD["town:town-llansteffan"] = dict(
    en=[
        "## The Siege of the Ladders",
        "Of all the times the princes won Llansteffan back, one siege was remembered for the skill of its defender. "
        "Samuel Lewis told how Cadell, Maredudd and Rhys, the sons of Gruffudd ap Rhys, after taking the castle of "
        "Carmarthen, came before Llansteffan, beat the large Anglo-Norman force that marched to relieve it, and took "
        "the fortress.[[cite:f10c-lewis-llansteffan]]",
        "Maredudd was left to hold it, and the Normans soon came back to besiege him. He let them finish all their "
        "preparations: the scaling ladders were set against the walls and the men began to climb. Then, just as they "
        "were reaching the battlements, he brought to bear engines he had made for the purpose and threw the attackers "
        "to the ground, and the Normans raised the siege and went away.[[cite:f10c-lewis-llansteffan]]",
        "The headland changed hands many times after that. In 1216 Llywelyn ab Iorwerth took the castle and destroyed "
        "it, and when it had been rebuilt Llywelyn ap Gruffudd attacked it again. When Lewis wrote, the shell of the "
        "castle was still fairly whole, above all its main gateway, and from the towers, reached by the old stair, there "
        "was a fine view over the sea to the coasts of Glamorgan and Pembrokeshire.[[cite:f10c-lewis-llansteffan]]",
        "## A Village by the Sands",
        "Below the castle lay one of the most pleasant villages of the county. In 1841 the parish had 1,253 people and "
        "5,000 acres, half of them ploughland, and its commons had been inclosed under an act of 1807. Llanstephan Place "
        "stood in a richly wooded park with a lawn sloping down to the Tywi, and in a quiet corner of the parish was "
        "Laques, the old home of the Lloyd family.[[cite:f10c-lewis-llansteffan]]",
        'The scenery, Lewis wrote, was pleasing everywhere and in many places beautiful: the views over the open bay were wide, and the Tywi, winding between its wooded banks, gave the whole prospect life and variety.[[cite:f10c-lewis-llansteffan]]',
        "Because it lay far from any great road, Llansteffan was not much visited, yet Lewis found more well-to-do "
        "families living there than in any other village near Carmarthen, drawn by its mix of sea and quiet country. "
        "The sands were especially fine and made a promenade in summer, a ferry crossed the Tywi to Ferryside, and "
        "about a thousand tons of limestone were quarried and burnt every year.[[cite:f10c-lewis-llansteffan]]",
        'Other good houses stood round the village. Llanstephan Cottage, near the river, was sheltered behind by rising ground planted with young trees and looked out over the bay, its grounds opening straight on to the sands, and Maesgwynne stood high, with a wide view of the hills. The land of the parish was divided between 2,500 acres of ploughland, 2,000 of pasture, and the rest wood, rock and waste, and the old church was served with that of Llangynog.[[cite:f10c-lewis-llansteffan]]',
        "## St Anthony’s Well and the Marble Church",
        "The parish kept old holy places of its own besides Ystyffan’s church. St Anthony’s well was once in very high "
        "repute for the cures said to come from its water under its patron saint, though by Lewis’s time it had been "
        "left alone.[[cite:f10c-lewis-llansteffan]]",
        "The parish also took in the village of Llanybri, where there had been a chapel of ease that the old records "
        "called the Marble Church. In Lewis’s day it served two congregations at once: the Independents worshipped "
        "there on Sundays, and during the week it was a day school of the Church. There were also chapels of the "
        "Calvinistic Methodists, the Wesleyans and the Baptists, and six Sunday schools.[[cite:f10c-lewis-llansteffan]]",
        "The church of St Ystyffan itself, which Lewis knew as St Stephen’s, was about 120 feet long, with a lofty "
        "tower. So from the Iron Age fort to the castle, and from the well to the chapels, the headland over the Tywi "
        "has been a place where the people of Wales have gathered for more than two and a half thousand years.[[cite:t3e-cadw-llansteffan-visit]] [[cite:f10c-lewis-llansteffan]]",
    ],
    cy=[
        "## Gwarchae’r ysgolion",
        "O’r holl adegau yr enillodd y tywysogion Lansteffan yn ôl, cofid un gwarchae am fedr ei amddiffynnwr. Adroddodd "
        "Samuel Lewis sut y daeth Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, wedi cipio castell Caerfyrddin, at "
        "Lansteffan, trechu’r llu mawr o Eingl-Normaniaid a ddaeth i’w achub, a chipio’r gaer.[[cite:f10c-lewis-llansteffan]]",
        "Gadawyd Maredudd i’w dal, a buan y daeth y Normaniaid yn ôl i warchae arno. Gadawodd iddynt orffen eu holl "
        "baratoadau: gosodwyd yr ysgolion yn erbyn y muriau a dechreuodd y dynion ddringo. Yna, a hwythau’n cyrraedd y "
        "murfylchau, trodd beiriannau a wnaeth i’r diben arnynt a thaflu’r ymosodwyr i’r llawr, a chododd y Normaniaid y "
        "gwarchae a mynd ymaith.[[cite:f10c-lewis-llansteffan]]",
        "Newidiodd y pentir ddwylo lawer gwaith wedi hynny. Yn 1216 cipiodd Llywelyn ab Iorwerth y castell a’i ddinistrio, "
        "ac wedi’i ailgodi ymosododd Llywelyn ap Gruffudd arno eto. Pan ysgrifennai Lewis, roedd cragen y castell yn weddol "
        "gyfan o hyd, yn enwedig y brif fynedfa, ac o’r tyrau, a gyrhaeddid ar yr hen risiau, roedd golwg braf dros y môr "
        "at arfordir Morgannwg a Sir Benfro.[[cite:f10c-lewis-llansteffan]]",
        "## Pentref wrth y traeth",
        "Islaw’r castell gorweddai un o bentrefi mwyaf dymunol y sir. Yn 1841 roedd 1,253 o bobl a 5,000 erw yn y plwyf, "
        "hanner ohonynt yn dir âr, ac roedd ei diroedd comin wedi’u cau dan ddeddf 1807. Safai Plas Llansteffan mewn parc "
        "coediog cyfoethog â lawnt yn goleddfu i lawr at Dywi, ac mewn cornel dawel o’r plwyf roedd Laques, hen gartref "
        "teulu Lloyd.[[cite:f10c-lewis-llansteffan]]",
        'Roedd y golygfeydd, ysgrifennodd Lewis, yn ddymunol ym mhobman ac yn hardd mewn llawer man: roedd y golwg dros y bae agored yn eang, a rhoddai Tywi, yn ymdroelli rhwng ei glannau coediog, fywyd ac amrywiaeth i’r olygfa gyfan.[[cite:f10c-lewis-llansteffan]]',
        "Gan ei fod ymhell o unrhyw ffordd fawr, ni ddeuai llawer o ymwelwyr i Lansteffan, ond cafodd Lewis fwy o "
        "deuluoedd cefnog yn byw yno nag mewn unrhyw bentref arall ger Caerfyrddin, wedi’u denu gan ei gyfuniad o fôr a "
        "gwlad dawel. Roedd y tywod yn arbennig o braf ac yn rhodfa yn yr haf, croesai fferi dros Dywi i Lansaint, a "
        "chloddid a llosgid tua mil o dunelli o galch bob blwyddyn.[[cite:f10c-lewis-llansteffan]]",
        'Safai tai da eraill o gwmpas y pentref. Roedd Llanstephan Cottage, ger yr afon, yng nghysgod tir yn codi y tu ôl iddo wedi’i blannu â choed ifanc, ac edrychai allan dros y bae, a’i diroedd yn agor yn syth ar y tywod, a safai Maesgwynne yn uchel, â golwg eang ar y bryniau. Rhennid tir y plwyf rhwng 2,500 erw o dir âr, 2,000 o borfa, a’r gweddill yn goed, craig a thir diffaith, a gwasanaethid yr hen eglwys gyda’r un yn Llangynog.[[cite:f10c-lewis-llansteffan]]',
        "## Ffynnon Antwn a’r Eglwys Farmor",
        "Cadwai’r plwyf hen fannau sanctaidd ei hun heblaw eglwys Ystyffan. Bu Ffynnon Antwn unwaith yn enwog iawn am y "
        "gwellhad a ddeuai, meddid, o’i dŵr dan ei nawddsant, er bod pobl wedi cefnu arni erbyn amser Lewis.[[cite:f10c-lewis-llansteffan]]",
        "Roedd pentref Llan-y-bri yn y plwyf hefyd, lle bu capel anwes a elwid yn yr hen gofnodion yr Eglwys Farmor. Yn "
        "nydd Lewis gwasanaethai ddwy gynulleidfa ar unwaith: addolai’r Annibynwyr yno ar y Sul, ac yn ystod yr wythnos "
        "roedd yn ysgol ddyddiol yr Eglwys. Roedd hefyd gapeli gan y Methodistiaid Calfinaidd, y Wesleaid a’r Bedyddwyr, a "
        "chwe ysgol Sul.[[cite:f10c-lewis-llansteffan]]",
        "Roedd eglwys Ystyffan ei hun, eglwys St Stephen i Lewis, tua 120 troedfedd o hyd, gyda thŵr uchel. Felly o’r "
        "gaer o Oes yr Haearn i’r castell, ac o’r ffynnon i’r capeli, mae’r pentir uwch Tywi wedi bod yn fan lle daeth "
        "pobl Cymru ynghyd am dros ddwy fil a hanner o flynyddoedd.[[cite:t3e-cadw-llansteffan-visit]] [[cite:f10c-lewis-llansteffan]]",
    ],
)

# ======================================================================== Llangeitho
ADD["town:town-llangeitho"] = dict(
    en=[
        "## The Making of a Preacher",
        "The preacher who drew all Wales to Llangeitho was a son of the parish. Daniel Rowland was born at "
        "Pantybeudy in Nantcwnlle, the son of Daniel and Janet Rowland, and his father held the livings of "
        "Nantcwnlle and Llangeitho. By tradition he was schooled at Hereford grammar school. He was made deacon in "
        "1734 and priest in 1735, and served as curate to his brother John in the two parishes; in 1734 he married "
        "Eleanor Davies of Caer-llugest.[[cite:f10c-dwb-rowland]]",
        "After his conversion he at first thundered against the sins of the people. On the advice of Philip Pugh he "
        "changed his style and preached grace rather than the law, and he began to travel up and down the country, "
        "and that is the voice that Wales came to hear.[[cite:f10c-dwb-rowland]]",
        "In 1760 his son was given the living of Llangeitho, and for a time Rowland served as his own son’s curate, "
        "building a meeting-house near the parish church for his own services. When he left the parish church, the "
        "people of Nantcwnlle asked in 1767 for him to come back to them, but he stayed at Llangeitho.[[cite:f10c-dwb-rowland]]",
        "## Hymns, Sermons and Books",
        "Rowland preached through print as well as from the pulpit. Small books of his sermons came out in 1739, 1762, "
        "1772 and 1775, and some were put into English in 1774, 1775 and 1788, so that his words reached readers far "
        "beyond Wales.[[cite:f10c-dwb-rowland]]",
        "He wrote hymns for the early Methodist collections: Llwybur Hyffordd in 1740, nineteen of his in Hymnau Duwiol "
        "in 1744, and a small Hymnau Duwiol of his own in 1745. His last collection, Pum Pregeth ac Amryw o Hymnau, "
        "appeared in 1772. He also translated books into Cymraeg, among them Aceldama in 1759, Wetherall’s Fifteen "
        "Sermons in 1762 and Thomas Boston’s The Crook in the Lot in 1769.[[cite:f10c-dwb-rowland]]",
        "He died on 16 October 1790 and was buried at Llangeitho on 20 October, aged seventy-seven by the parish "
        "register. A plain stone to his memory was fixed to the outside wall of the church where he lies.[[cite:f10c-dwb-rowland,f10c-lewis-llangeitho]]",
        "## The Parish by the Aeron",
        "The village that Rowland made famous was a farming parish in a lovely valley. In 1841 Llangeitho had 431 "
        "people and about 3,000 acres, two-thirds of them ploughland, with oak and ash woods, and most of its farmers "
        "owned the land they worked. Barley and oats were the chief crops, and fairs were held five times a year.[[cite:f10c-lewis-llangeitho]]",
        'The fairs fell on 14 March, 7 May, 4 August and 9 October, and on the first Monday after 12 November, and the old mansions of Cwrt Mawr and Parkea stood in the parish.[[cite:f10c-lewis-llangeitho]]',
        "The village was sheltered on almost every side by hills, some wooded and some green, and where they opened "
        "it looked out over the Vale of Aeron. The church of St Ceitho, rebuilt in 1819, stood on a lonely wooded spot "
        "with the river Aeron between it and the village, and a Church school had lately been built near it. The new "
        "meeting-house of Rowland’s people stood in the village itself, which lay just over the boundary in the parish "
        "of Llanddewi Brefi.[[cite:f10c-lewis-llangeitho]]",
        "## The Gift of Gellidewi",
        "Rowland’s people looked after their own. In 1777 £600, believed to have been given by Mary Griffiths of "
        "Talley, bought the farm of Gellidewi, 133 acres in the parish of Pencarreg. Its rent was for relieving "
        "distress among the Calvinistic Methodists of Llangeitho, Talley, Llansawel, Caeo and Llanfynydd, and for "
        "education.[[cite:f10c-lewis-llangeitho]]",
        "In Lewis’s time it brought in about £50 a year, and Llangeitho’s share was usually fifteen or twenty pounds, "
        "shared out by need. The poorer members of the great congregation that still came to Llangeitho from many "
        "parishes could all be helped by it, so that Rowland’s chapel cared for the body as well as the soul.[[cite:f10c-lewis-llangeitho]]",
    ],
    cy=[
        "## Gwneud pregethwr",
        "Mab i’r plwyf oedd y pregethwr a dynnodd Gymru gyfan i Langeitho. Ganed Daniel Rowland ym Mhantybeudy yn "
        "Nantcwnlle, yn fab i Daniel a Janet Rowland, ac roedd ei dad yn dal bywoliaethau Nantcwnlle a Llangeitho. Yn ôl "
        "traddodiad cafodd ei addysg yn ysgol ramadeg Henffordd. Fe’i gwnaed yn ddiacon yn 1734 ac yn offeiriad yn 1735, a "
        "bu’n gurad i’w frawd John yn y ddau blwyf; yn 1734 priododd Eleanor Davies o Gaer-llugest.[[cite:f10c-dwb-rowland]]",
        "Wedi ei dröedigaeth taranai ar y dechrau yn erbyn pechodau’r bobl. Ar gyngor Philip Pugh newidiodd ei ddull a "
        "phregethu gras yn hytrach na’r ddeddf, a dechreuodd deithio’r wlad, a dyna’r llais y daeth Cymru i’w "
        "glywed.[[cite:f10c-dwb-rowland]]",
        "Yn 1760 rhoddwyd bywoliaeth Llangeitho i’w fab, ac am gyfnod bu Rowland yn gurad i’w fab ei hun, gan godi tŷ "
        "cwrdd ger eglwys y plwyf i’w wasanaethau ei hun. Pan adawodd eglwys y plwyf, gofynnodd pobl Nantcwnlle yn 1767 "
        "iddo ddod yn ôl atynt, ond yn Llangeitho yr arhosodd.[[cite:f10c-dwb-rowland]]",
        "## Emynau, pregethau a llyfrau",
        "Pregethai Rowland drwy brint yn ogystal ag o’r pulpud. Daeth llyfrau bach o’i bregethau allan yn 1739, 1762, 1772 "
        "a 1775, a throswyd rhai i’r Saesneg yn 1774, 1775 a 1788, fel bod ei eiriau’n cyrraedd darllenwyr ymhell y tu "
        "hwnt i Gymru.[[cite:f10c-dwb-rowland]]",
        "Ysgrifennodd emynau ar gyfer casgliadau cynnar y Methodistiaid: Llwybur Hyffordd yn 1740, pedwar ar bymtheg o’i "
        "emynau yn Hymnau Duwiol yn 1744, a Hymnau Duwiol bach o’i eiddo ei hun yn 1745. Ymddangosodd ei gasgliad olaf, "
        "Pum Pregeth ac Amryw o Hymnau, yn 1772. Cyfieithodd lyfrau i’r Gymraeg hefyd, yn eu plith Aceldama yn 1759, "
        "Pymtheg Pregeth Wetherall yn 1762 a The Crook in the Lot gan Thomas Boston yn 1769.[[cite:f10c-dwb-rowland]]",
        "Bu farw ar 16 Hydref 1790 a’i gladdu yn Llangeitho ar 20 Hydref, yn saith deg saith oed yn ôl cofrestr y plwyf. "
        "Gosodwyd carreg blaen er cof amdano ar fur allanol yr eglwys lle mae’n gorwedd.[[cite:f10c-dwb-rowland,f10c-lewis-llangeitho]]",
        "## Y plwyf ar lan Aeron",
        "Plwyf ffermio mewn dyffryn hyfryd oedd y pentref a wnaeth Rowland yn enwog. Yn 1841 roedd 431 o bobl a thua 3,000 "
        "erw yn Llangeitho, dwy ran o dair yn dir âr, gyda choed derw ac onn, ac roedd y rhan fwyaf o’i ffermwyr yn berchen "
        "ar y tir a weithient. Haidd a cheirch oedd y prif gnydau, a chynhelid ffeiriau bum gwaith y flwyddyn.[[cite:f10c-lewis-llangeitho]]",
        'Cynhelid y ffeiriau ar 14 Mawrth, 7 Mai, 4 Awst a 9 Hydref, ac ar y dydd Llun cyntaf wedi 12 Tachwedd, a safai hen blastai Cwrt Mawr a Parkea yn y plwyf.[[cite:f10c-lewis-llangeitho]]',
        "Roedd y pentref yng nghysgod bryniau bron o bob tu, rhai’n goediog a rhai’n wyrdd, a lle roeddent yn agor edrychai "
        "allan dros Ddyffryn Aeron. Safai eglwys Ceitho, a ailgodwyd yn 1819, mewn llecyn coediog unig ac afon Aeron "
        "rhyngddi a’r pentref, ac roedd ysgol Eglwys newydd ei chodi gerllaw. Safai tŷ cwrdd newydd pobl Rowland yn y "
        "pentref ei hun, a oedd ychydig dros y ffin ym mhlwyf Llanddewi Brefi.[[cite:f10c-lewis-llangeitho]]",
        "## Rhodd Gellidewi",
        "Gofalai pobl Rowland am eu pobl eu hunain. Yn 1777 prynwyd fferm Gellidewi, 133 erw ym mhlwyf Pencarreg, â £600 "
        "a roddwyd, credir, gan Mary Griffiths o Dalyllychau. Roedd ei rhent i leddfu cyni ymhlith Methodistiaid "
        "Calfinaidd Llangeitho, Talyllychau, Llansawel, Caeo a Llanfynydd, ac er addysg.[[cite:f10c-lewis-llangeitho]]",
        "Yn amser Lewis deuai â thua £50 y flwyddyn, a chyfran Llangeitho fel arfer oedd pymtheg neu ugain punt, wedi’i "
        "rhannu yn ôl yr angen. Gellid helpu tlodion y gynulleidfa fawr a ddeuai i Langeitho o hyd o lawer plwyf, fel bod "
        "capel Rowland yn gofalu am y corff yn ogystal â’r enaid.[[cite:f10c-lewis-llangeitho]]",
    ],
)

# ======================================================================== Briton Ferry
ADD["town:town-briton-ferry"] = dict(
    en=[
        "## Gerald at the Ferry",
        "The crossing that gave Briton Ferry its name was already known, and feared, in 1188. When Gerald of Wales "
        "came this way with Archbishop Baldwin, they forded the Afan near Margam and went along the shore towards the "
        "Neath under the guidance of Morgan, the eldest son of Caradog, prince of that country.[[cite:f10c-gerald-neath,g04-dwb-gerald]]",
        "Gerald called the Neath the most dangerous river in south Wales for its quicksands. His own pack-horse sank "
        "into them and was dragged out with great difficulty, with damage to his books, and the party, hurrying over "
        "the sands against their guide’s advice, had some hard falls. Because the fords changed with every monthly "
        "tide, they did not try them, but crossed in a boat, leaving the monastery of Neath on their right.[[cite:f10c-gerald-neath]]",
        "Gerald’s translator, Sir Richard Colt Hoare, believed that they were ferried over at the place now called "
        "Briton Ferry, before crossing more sands and the Tawe to spend the night at Swansea castle.[[cite:f10c-gerald-neath]]",
        "## The Penny Ferry and the Port",
        "Six and a half centuries later the boat still ran. Samuel Lewis wrote in 1849 that the ferry over the Neath "
        "had been kept here from time beyond memory, and that the fare was one penny for each man and one penny for "
        "each horse. Riders and walkers going from the east of Glamorgan to Swansea saved seven or eight miles by "
        "crossing it and riding over Crymlyn Burrows.[[cite:f10c-lewis-britonferry]]",
        "By then the river had become a road for industry. The owners of the coal, copper and iron works had raised "
        "more than £4,000 to improve it, so that ships of 350 tons could reach Neath at spring tides, and a further act "
        "was passed in 1843. The Neath canal, about fourteen miles long, ended here, with its wharfs at a place called "
        "Giant’s Grave, and in 1847 powerful rolling mills, with an engine of 300 horse power, were built to turn the "
        "iron of the Vale of Neath into bars. That same year an act was passed for a branch of the South Wales railway "
        "to Briton Ferry.[[cite:f10c-lewis-britonferry]]",
        "## The Mansels and the Earls of Jersey",
        "Behind the works lay one of the great estates of south Wales. The mansion of Briton Ferry had been for many "
        "generations the home of the Mansels, one of the oldest families of Glamorgan. The Briton Ferry estate once "
        "held nearly forty thousand acres in some forty parishes, and in Lewis’s day it had passed to the Earl of "
        "Jersey, who kept about eight thousand acres round the town and owned the whole parish.[[cite:f10c-lewis-britonferry]]",
        'Round the old mansion stood other good houses, Rock House, Craig Fawr House, Court Sart, Upper House and Baglan Bay, and in Lewis’s day the mansion itself was the home of George Frederic Muntz, member of Parliament for Birmingham. Lewis was sure that the mild air and the sea-bathing would one day make Briton Ferry a favourite place for families, and the Vernon Arms on the river bank already took in visitors on very fair terms.[[cite:f10c-lewis-britonferry]]',
        'There were plans already for a road to change the town. A bridge over the river was being talked of, with a road across the Burrows to Swansea, which would save seven or eight miles on the coach road.[[cite:f10c-lewis-britonferry]]',
        "It was a place of rare beauty, sheltered by hills and woods, with views of the sea, and so mild that the "
        "arbutus, the myrtle and the magnolia grew in the open air. Its churchyard had been praised in an elegy by the "
        "poet William Mason, who came to Baglan House with Thomas Gray.[[cite:f10c-lewis-britonferry]]",
        "The Jersey name lives on in the town’s great park. Jersey Park, opened in 1925 near the ferry that Gerald "
        "crossed, is one of the best-kept town parks in Wales, its first layout of formal and informal grounds and "
        "places for sport still complete.[[cite:f10c-lewis-britonferry,g08-pg-jersey]]",
    ],
    cy=[
        "## Gerallt wrth y fferi",
        "Roedd y groesfan a roddodd ei henw i Lansawel yn hysbys, ac yn codi ofn, yn 1188 eisoes. Pan ddaeth Gerallt Gymro "
        "y ffordd hon gyda’r Archesgob Baldwin, rhydiasant Afan ger Margam a mynd ar hyd y traeth tuag at afon Nedd dan "
        "arweiniad Morgan, mab hynaf Caradog, tywysog y wlad honno.[[cite:f10c-gerald-neath,g04-dwb-gerald]]",
        "Galwodd Gerallt afon Nedd yr afon beryclaf yn ne Cymru oherwydd ei thywod sugn. Suddodd ei geffyl pwn ei hun "
        "iddynt a’i lusgo allan ag anhawster mawr, gan niweidio’i lyfrau, a chafodd y cwmni, wrth frysio dros y tywod yn "
        "groes i gyngor eu harweinydd, godymau cas. Gan fod y rhydau’n newid gyda phob llanw misol, ni roddwyd cynnig "
        "arnynt, ond croesi mewn cwch, gan adael mynachlog Nedd ar y dde.[[cite:f10c-gerald-neath]]",
        "Credai cyfieithydd Gerallt, Syr Richard Colt Hoare, iddynt gael eu cludo drosodd yn y fan a elwir heddiw’n "
        "Llansawel, cyn croesi rhagor o dywod a Thawe i dreulio’r nos yng nghastell Abertawe.[[cite:f10c-gerald-neath]]",
        "## Y fferi geiniog a’r porthladd",
        "Chwe chanrif a hanner yn ddiweddarach roedd y cwch yn dal i redeg. Ysgrifennodd Samuel Lewis yn 1849 fod y fferi "
        "dros afon Nedd wedi’i chadw yma er cyn cof, a mai ceiniog i bob dyn a cheiniog i bob ceffyl oedd y pris. Arbedai "
        "marchogion a cherddwyr o ddwyrain Morgannwg ar eu ffordd i Abertawe saith neu wyth milltir drwy ei chroesi a "
        "marchogaeth dros Dwyni Crymlyn.[[cite:f10c-lewis-britonferry]]",
        "Erbyn hynny roedd yr afon wedi troi’n ffordd i ddiwydiant. Roedd perchnogion y gweithfeydd glo, copr a haearn wedi "
        "codi dros £4,000 i’w gwella, fel y gallai llongau 350 tunnell gyrraedd Castell-nedd ar y llanw mawr, a phasiwyd "
        "deddf arall yn 1843. Gorffennai camlas Nedd, tua phedair milltir ar ddeg o hyd, yma, a’i glanfeydd mewn lle o’r "
        "enw Giant’s Grave, ac yn 1847 codwyd melinau rholio nerthol, ag injan 300 marchnerth, i droi haearn Cwm Nedd yn "
        "fariau. Yr un flwyddyn pasiwyd deddf am gangen o reilffordd De Cymru i Lansawel.[[cite:f10c-lewis-britonferry]]",
        "## Y Manseliaid ac ieirll Jersey",
        "Y tu ôl i’r gweithfeydd gorweddai un o stadau mawr de Cymru. Bu plasty Llansawel am genedlaethau’n gartref i’r "
        "Manseliaid, un o deuluoedd hynaf Morgannwg. Roedd stad Llansawel unwaith yn dal bron deugain mil o erwau mewn "
        "rhyw ddeugain plwyf, ac yn nydd Lewis roedd wedi mynd i Iarll Jersey, a gadwai tua wyth mil o erwau o gwmpas y "
        "dref ac a oedd yn berchen ar yr holl blwyf.[[cite:f10c-lewis-britonferry]]",
        'O gwmpas yr hen blasty safai tai da eraill, Rock House, Craig Fawr, Court Sart, Upper House a Bae Baglan, ac yn nydd Lewis roedd y plasty ei hun yn gartref i George Frederic Muntz, aelod seneddol Birmingham. Roedd Lewis yn sicr y byddai’r awyr dyner a’r ymdrochi yn y môr ryw ddydd yn gwneud Llansawel yn hoff le i deuluoedd, ac roedd y Vernon Arms ar lan yr afon eisoes yn croesawu ymwelwyr ar delerau teg iawn.[[cite:f10c-lewis-britonferry]]',
        'Roedd cynlluniau eisoes am ffordd a fyddai’n newid y dref. Soniwyd am bont dros yr afon, gyda ffordd dros y Twyni i Abertawe, a fyddai’n arbed saith neu wyth milltir ar ffordd y goets fawr.[[cite:f10c-lewis-britonferry]]',
        "Roedd yn lle o harddwch prin, yng nghysgod bryniau a choed, â golygfeydd o’r môr, ac mor dyner fel bod y fefusen "
        "goed, y myrtwydd a’r fagnolia yn tyfu yn yr awyr agored. Canmolwyd ei mynwent mewn marwnad gan y bardd William "
        "Mason, a ddeuai i Dŷ Baglan gyda Thomas Gray.[[cite:f10c-lewis-britonferry]]",
        "Mae enw Jersey’n fyw o hyd ym mharc mawr y dref. Mae Parc Jersey, a agorwyd yn 1925 ger y fferi a groesodd "
        "Gerallt, yn un o barciau tref gorau Cymru, a’i gynllun cyntaf o diroedd ffurfiol ac anffurfiol a mannau "
        "chwaraeon yn gyfan o hyd.[[cite:f10c-lewis-britonferry,g08-pg-jersey]]",
    ],
)

# ======================================================================== Presteigne
ADD["town:town-presteigne"] = dict(
    en=[
        "## The Town by the Lug",
        "The county town that the judges came to was a small and handsome place. Samuel Lewis found Presteigne in 1849 "
        "at the western end of a fertile vale ringed by hills, some richly wooded, parted from Herefordshire only by "
        "the river Lug, which was crossed by an ancient bridge of three small arches.[[cite:f10c-lewis-presteigne]]",
        "Its High Street ran north-west through the town from Leominster towards Knighton and Rhayader, with Broad "
        "Street and St David’s Street branching off towards the river. Lewis thought it neater and more respectable "
        "than most towns in that part of Wales. West of the town rose the low hill of Warden, where a castle had once "
        "stood; the Earl of Oxford gave it to the people, and it was laid out in walks with fine views. The Lug was "
        "famous for its trout and grayling.[[cite:f10c-lewis-presteigne]]",
        "## Malt, Timber and the King’s Turning",
        "The town lived by its trade. Its woollen manufacture had long been given up, but a great deal of malt was made, "
        "for the soil round about was good for barley, and there was business in timber from Herefordshire and "
        "Radnorshire and in coal, brought from the Clee Hill in Shropshire and from Monmouthshire by tramroad to "
        "Kington. The country for five miles round bought its groceries, cloth and ironwork in Presteigne, and in May "
        "1841 the market day was moved from Saturday to Tuesday.[[cite:f10c-lewis-presteigne]]",
        "The town had once sheltered a king. In the Civil War, Charles I, retreating before Cromwell, spent two nights at "
        "the house of Nicholas Taylor at the Lower Heath, near a place still called ‘the King’s Turning’, where he "
        "turned over the hills towards Newtown on his way to Chester.[[cite:f10c-lewis-presteigne]]",
        "## How the Courts Came",
        "Presteigne won the courts by an act of Parliament. Under a statute of the thirty-fifth and thirty-sixth years "
        "of Henry VIII, the assizes and quarter sessions of Radnorshire, which had been held by turns at New Radnor and "
        "Rhayader, were to be held by turns at New Radnor and Presteigne, and later it was settled that the assizes "
        "would always sit here.[[cite:f10c-lewis-presteigne]]",
        'The town governed itself in an old way. It was a borough by long custom, with a crown manor styled ‘the Lordship, Manor and Borough of Presteign’ and a bailiff and two constables chosen each year at the court leet. The township was divided into the four wards of High Street, St David’s Street, Broad Street and Hereford Street, and across the Lug lay the small suburb of Frog Street. In 1847 one of the new county courts for debts was fixed here too.[[cite:f10c-lewis-presteigne]]',
        "## St Andrew’s and Its Tapestry",
        "The church that gave the town its Cymraeg name, Llanandras, is a spacious and handsome one. Lewis described "
        "its square western tower, strengthened with buttresses and topped with a turret and pinnacles, and the six "
        "pointed arches on each side of the nave, resting on eight-sided pillars. The south aisle runs the whole length "
        "of the church and forms a second chancel, which the parishioners claimed as their own.[[cite:f10c-lewis-presteigne]]",
        "Above the altar hung a fine old tapestry of the Entry of Christ into Jerusalem, its colours soft but in good "
        "condition, given in 1737 by Richard Owen, who also gave two silver dishes for the communion bread. An organ was "
        "given in 1819 by Robert Edwards of the town.[[cite:f10c-lewis-presteigne]]",
        "## John Beddoes’s School",
        "Presteigne was a town of learning as well as of law. In 1565, in the reign of Elizabeth, John Beddoes, who had "
        "been a clothier in the town, founded a free grammar school and gave it houses and seventy-seven acres of land. "
        "Its school-house stood in St David’s Street, with room for ninety children, and in Lewis’s day about sixty boys "
        "were taught there, so that the young of Radnorshire came to Presteigne for their schooling as their elders came "
        "for justice.[[cite:f10c-lewis-presteigne]]",
    ],
    cy=[
        "## Y dref ar lan Llugwy",
        "Lle bach a hardd oedd y dref sirol y deuai’r barnwyr iddi. Cafodd Samuel Lewis Lanandras yn 1849 ym mhen "
        "gorllewinol dyffryn ffrwythlon a bryniau o’i gwmpas, rhai’n goediog iawn, a dim ond afon Llugwy rhyngddi a Swydd "
        "Henffordd, a hen bont o dri bwa bach yn ei chroesi.[[cite:f10c-lewis-presteigne]]",
        "Rhedai ei Stryd Fawr tua’r gogledd-orllewin drwy’r dref o Lanllieni tuag at Dref-y-clawdd a Rhaeadr, gyda Broad "
        "Street a St David’s Street yn troi oddi arni tua’r afon. Tybiai Lewis ei bod yn dwtiach ac yn fwy parchus na’r "
        "rhan fwyaf o drefi’r rhan honno o Gymru. I’r gorllewin o’r dref codai bryn isel Warden, lle safai castell unwaith; "
        "rhoddodd Iarll Rhydychen ef i’r bobl, a’i osod yn rhodfeydd â golygfeydd braf. Roedd Llugwy’n enwog am ei "
        "brithyll a’i glasgangen.[[cite:f10c-lewis-presteigne]]",
        "## Brag, coed a throad y brenin",
        "Byw ar ei masnach a wnâi’r dref. Rhoddwyd y gorau i’r gwaith gwlân ers tro, ond gwneid llawer iawn o frag, gan fod "
        "y pridd o gwmpas yn dda i haidd, ac roedd busnes mewn coed o Swydd Henffordd a Maesyfed ac mewn glo, a ddeuai o’r "
        "Clee Hill yn Swydd Amwythig ac o Sir Fynwy ar dramffordd i Kington. Prynai’r wlad am bum milltir o gwmpas ei "
        "nwyddau groser, ei brethyn a’i gwaith haearn yn Llanandras, ac ym mis Mai 1841 symudwyd diwrnod marchnad o ddydd "
        "Sadwrn i ddydd Mawrth.[[cite:f10c-lewis-presteigne]]",
        "Bu’r dref unwaith yn lloches i frenin. Yn y Rhyfel Cartref treuliodd Siarl I, ar ffo rhag Cromwell, ddwy noson yn "
        "nhŷ Nicholas Taylor yn y Lower Heath, ger lle a elwir o hyd yn ‘the King’s Turning’, lle trodd dros y bryniau tua’r "
        "Drenewydd ar ei ffordd i Gaer.[[cite:f10c-lewis-presteigne]]",
        "## Sut y daeth y llysoedd",
        "Drwy ddeddf Seneddol yr enillodd Llanandras y llysoedd. Dan statud yn y bymthegfed flwyddyn ar hugain a’r "
        "unfed ar bymtheg ar hugain o deyrnasiad Harri VIII, roedd brawdlysoedd a sesiynau chwarter Maesyfed, a "
        "gynhelid bob yn ail ym Maesyfed Newydd a Rhaeadr, i’w cynnal bob yn ail ym Maesyfed Newydd a Llanandras, ac yn "
        "ddiweddarach penderfynwyd y byddai’r brawdlys yn eistedd yma bob tro.[[cite:f10c-lewis-presteigne]]",
        'Llywodraethai’r dref ei hun mewn hen ffordd. Roedd yn fwrdeistref drwy hen arfer, gyda maenor y goron a elwid ‘the Lordship, Manor and Borough of Presteign’ a beili a dau gwnstabl a ddewisid bob blwyddyn yn y llys lît. Rhennid y drefgordd yn bedair ward, High Street, St David’s Street, Broad Street a Hereford Street, a thros Llugwy gorweddai maestref fach Frog Street. Yn 1847 sefydlwyd un o’r llysoedd sirol newydd ar gyfer dyledion yma hefyd.[[cite:f10c-lewis-presteigne]]',
        "## Eglwys Andras a’i thapestri",
        "Mae’r eglwys a roddodd i’r dref ei henw Cymraeg, Llanandras, yn un eang a hardd. Disgrifiodd Lewis ei thŵr sgwâr "
        "gorllewinol, wedi’i gryfhau â bwtresi a’i goroni â thyred a phinaclau, a’r chwe bwa pigfain bob ochr i gorff yr "
        "eglwys, yn pwyso ar bileri wythochrog. Mae’r ystlys ddeheuol yn rhedeg ar hyd yr eglwys gyfan ac yn ffurfio ail "
        "gangell, a hawliai’r plwyfolion yn eiddo iddynt eu hunain.[[cite:f10c-lewis-presteigne]]",
        "Uwchben yr allor crogai hen dapestri braf o Fynediad Crist i Jerwsalem, ei liwiau’n dyner ond mewn cyflwr da, a "
        "roddwyd yn 1737 gan Richard Owen, a roddodd hefyd ddwy ddysgl arian i ddal bara’r cymun. Rhoddwyd organ yn 1819 gan "
        "Robert Edwards o’r dref.[[cite:f10c-lewis-presteigne]]",
        "## Ysgol John Beddoes",
        "Roedd Llanandras yn dref dysg yn ogystal â chyfraith. Yn 1565, yn nheyrnasiad Elisabeth, sefydlodd John Beddoes, "
        "a fu’n ddilledydd yn y dref, ysgol ramadeg rad a rhoi iddi dai a saith deg saith erw o dir. Safai tŷ’r ysgol yn "
        "St David’s Street, â lle i naw deg o blant, ac yn nydd Lewis dysgid tua thrigain o fechgyn yno, fel bod ieuenctid "
        "Maesyfed yn dod i Lanandras am eu haddysg fel y deuai eu henuriaid am gyfiawnder.[[cite:f10c-lewis-presteigne]]",
    ],
)

# ======================================================================== Guilsfield
ADD["town:town-guilsfield"] = dict(
    en=[
        "## Cegidfa in 1849",
        "After the monks of Ystrad Marchell, the story of Guilsfield passes to the farms and great houses of the parish. "
        "Samuel Lewis explained in 1849 that its Welsh name, Cegidfa, means a place full of hemlock. The parish was a "
        "large one of about 16,000 acres, with 2,577 people, bounded on the east by the Severn, and about two thousand "
        "acres of it had been inclosed under an act of 1787.[[cite:f10c-lewis-guilsfield]]",
        'The turnpike road from Welshpool to Oswestry crossed the parish in two branches, one running through the village and the other, the busier, running beside the Severn, between the river and the Montgomeryshire canal.[[cite:f10c-lewis-guilsfield]]',
        "Near the village stood several fine houses, above all the splendid mansion of Garth, built in the decorated "
        "style by the Rev. Richard Mytton. The petty sessions for the hundred were held at Guilsfield until 1830, when "
        "they moved to Welshpool, and the parish register goes back to 1573. Lewis counted twelve fine yews in the "
        "churchyard, said to have been planted in the reign of William and Mary.[[cite:f10c-lewis-guilsfield]]",
        'Lewis admired the church greatly. He described its nave with a clerestory and its two aisles, each parted from the nave by four arches on massive pillars, its lofty square embattled tower topped by a shingled spire, and its roof divided into panels richly adorned with carving. The font was of great age, there was old stained glass in the windows, and over the south aisle and at the west end ran galleries.[[cite:f10c-lewis-guilsfield]]',
        'The parish was full of schools and chapels. There were chapels of the Calvinistic Methodists and the Independents, and a National school for boys and girls, where fifty or sixty children were taught, stood on the north-east side of the churchyard, built by the chief landowners with help from the National Society. A British school had lately been opened, and the Calvinistic Methodists kept five Sunday schools in their five chapels in the parish.[[cite:f10c-lewis-guilsfield]]',
        "The parish was remembered by the poets too. The earliest poem by Lewys Glyn Cothi that can be dated is his "
        "elegy for Sir Gruffudd Fychan of Guilsfield, in 1447, the first known work of one of the greatest poets of "
        "fifteenth-century Wales.[[cite:pg-lewys-dwb]]",
        "## Pool Quay and the Canal",
        "The eastern edge of the parish was a place of boats. The Severn could be sailed as far as the hamlet of Pool "
        "Quay, where there was a flannel manufactory, and the Montgomeryshire canal ran through the eastern part of the "
        "parish.[[cite:f10c-lewis-guilsfield]]",
        "Guilsfield even had a canal of its own. A branch, made at a cost of £2,000, ran for about three miles from near "
        "Tredderwen Fawr to within half a mile of the village.[[cite:f10c-lewis-guilsfield]]",
        "## Gaer Fawr",
        "Above the village rises the hill that holds the oldest stronghold of Cegidfa. Gaer Fawr is a large Iron Age "
        "hillfort, with several lines of ramparts, crowning the top of a prominent hill that looks out over the valley "
        "of the Severn. It is roughly oval and encloses some 5.8 hectares, and it seems to have been built in at least "
        "two phases. It stands today in woodland owned by the Woodland Trust, and the Royal Commission made a detailed "
        "survey of its earthworks in January 2007.[[cite:f10c-coflein-gaer]]",
        "Lewis knew it as the Garva, and took it for a Roman camp. Near it, he wrote, ornaments of gold had been found, "
        "one in the shape of a wild boar about two inches long and one inch high, which had probably decorated a "
        "helmet, and beyond the hill an old road could be traced for nearly a mile.[[cite:f10c-lewis-guilsfield]]",
        "So the gold of Gaer Fawr joins the bronze of the Guilsfield hoard in telling how long people have lived and "
        "worked in this corner of Powys, from the Bronze Age smiths to the monks of Ystrad Marchell and the farmers of "
        "Cegidfa.[[cite:f10c-lewis-guilsfield,f10c-coflein-gaer]]",
    ],
    cy=[
        "## Cegidfa yn 1849",
        "Wedi mynaich Ystrad Marchell, mae hanes Cegidfa’n symud at ffermydd a thai mawr y plwyf. Esboniodd Samuel Lewis "
        "yn 1849 fod yr enw Cegidfa’n golygu lle yn llawn cegid. Roedd yn blwyf mawr o tua 16,000 erw, gyda 2,577 o bobl, "
        "a Hafren ar ei ffin ddwyreiniol, ac roedd tua dwy fil erw ohono wedi’u cau dan ddeddf 1787.[[cite:f10c-lewis-guilsfield]]",
        'Croesai’r ffordd dyrpeg o’r Trallwng i Groesoswallt y plwyf mewn dwy gangen, un yn rhedeg drwy’r pentref a’r llall, y brysuraf, yn rhedeg wrth ymyl Hafren, rhwng yr afon a chamlas Trefaldwyn.[[cite:f10c-lewis-guilsfield]]',
        "Ger y pentref safai sawl tŷ braf, yn enwedig plasty gwych y Garth, a godwyd yn yr arddull addurnedig gan y Parch. "
        "Richard Mytton. Cynhelid llys bach y cantref yng Nghegidfa hyd 1830, pan symudodd i’r Trallwng, ac mae cofrestr y "
        "plwyf yn mynd yn ôl i 1573. Cyfrifodd Lewis ddeuddeg ywen braf yn y fynwent, a blannwyd, meddid, yn nheyrnasiad "
        "William a Mary.[[cite:f10c-lewis-guilsfield]]",
        'Edmygai Lewis yr eglwys yn fawr. Disgrifiodd ei chorff â chlerestori a’i dwy ystlys, pob un wedi’i gwahanu oddi wrth y corff gan bedwar bwa ar bileri cadarn, ei thŵr sgwâr uchel â murfylchau a meindwr o estyll ar ei ben, a’i tho wedi’i rannu’n baneli wedi’u haddurno’n gyfoethog â cherfiadau. Roedd y fedyddfaen yn hen iawn, roedd hen wydr lliw yn y ffenestri, ac roedd orielau dros yr ystlys ddeheuol ac yn y pen gorllewinol.[[cite:f10c-lewis-guilsfield]]',
        'Roedd y plwyf yn llawn ysgolion a chapeli. Roedd capeli gan y Methodistiaid Calfinaidd a’r Annibynwyr, a safai ysgol Genedlaethol i fechgyn a merched, lle dysgid hanner cant neu drigain o blant, ar ochr ogledd-ddwyreiniol y fynwent, wedi’i chodi gan y prif dirfeddianwyr gyda help y Gymdeithas Genedlaethol. Agorwyd ysgol Frutanaidd yn ddiweddar, a chadwai’r Methodistiaid Calfinaidd bum ysgol Sul yn eu pum capel yn y plwyf.[[cite:f10c-lewis-guilsfield]]',
        "Cofiai’r beirdd y plwyf hefyd. Y gerdd gynharaf gan Lewys Glyn Cothi y gellir ei dyddio yw ei farwnad i Syr "
        "Gruffudd Fychan o Gegidfa, yn 1447, gwaith cyntaf y gwyddys amdano gan un o feirdd mwyaf Cymru’r bymthegfed "
        "ganrif.[[cite:pg-lewys-dwb]]",
        "## Y Cei a’r gamlas",
        "Roedd ymyl ddwyreiniol y plwyf yn lle cychod. Gellid hwylio Hafren hyd at bentrefan y Cei, Pool Quay, lle roedd "
        "gwaith gwlanen, a rhedai camlas Trefaldwyn drwy ran ddwyreiniol y plwyf.[[cite:f10c-lewis-guilsfield]]",
        "Roedd gan Gegidfa hyd yn oed ei chamlas ei hun. Rhedai cangen, a wnaed am £2,000, am tua thair milltir o ymyl "
        "Tredderwen Fawr hyd at hanner milltir o’r pentref.[[cite:f10c-lewis-guilsfield]]",
        "## Gaer Fawr",
        "Uwchben y pentref cyfyd y bryn sy’n dal amddiffynfa hynaf Cegidfa. Bryngaer fawr o Oes yr Haearn yw Gaer Fawr, â "
        "sawl llinell o ragfuriau, yn coroni copa bryn amlwg sy’n edrych allan dros ddyffryn Hafren. Mae’n hirgrwn fras ac "
        "yn amgáu tua 5.8 hectar, ac ymddengys iddi gael ei chodi mewn o leiaf ddau gyfnod. Saif heddiw mewn coedwig sy’n "
        "eiddo i Coed Cadw, a gwnaeth y Comisiwn Brenhinol arolwg manwl o’i gwrthgloddiau ym mis Ionawr 2007.[[cite:f10c-coflein-gaer]]",
        "Y Garva oedd hi i Lewis, a thybiai mai gwersyll Rhufeinig ydoedd. Gerllaw, meddai, cafwyd addurniadau aur, un ar "
        "lun baedd gwyllt tua dwy fodfedd o hyd a modfedd o uchder, a fu ar helm yn ôl pob tebyg, a thu hwnt i’r bryn "
        "gellid olrhain hen ffordd am bron filltir.[[cite:f10c-lewis-guilsfield]]",
        "Felly mae aur Gaer Fawr yn ymuno ag efydd celc Cegidfa i ddweud am ba hyd y bu pobl yn byw ac yn gweithio yn y "
        "gornel hon o Bowys, o ofaint yr Oes Efydd hyd fynaich Ystrad Marchell a ffermwyr Cegidfa.[[cite:f10c-lewis-guilsfield,f10c-coflein-gaer]]",
    ],
)
