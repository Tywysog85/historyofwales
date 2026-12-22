"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every castle to a ten-minute page). Group B, file b19:
Craig Ruperra Motte (new place "craig-ruperra-motte", on the hill above Ruperra Castle, which has its own page
"ruperra-castle" in place_long_castle_b11.py and is only linked here), Crickhowell Castle (new place "crickhowell-castle"),
Dyserth Castle (new place "dyserth-castle") and Fonmon Castle (new place "fonmon-castle"). Same format as
src/place_long_castle_b01.py. None of the four had a place, a LONG, GROW or ADD entry before, so nothing old was taken out
(the village page town-dyserth keeps its own ADD in five_tenp3a.py).

New sources, prefix cb19-, each opened and read on 7 December 2026: Cadw's full reports on scheduled monuments Dyserth
Castle, Crickhowell Castle and Ruperra Hillfort and Motte (SAM report ids 640, 1754 and 1488), and on listed buildings 7192
(Crickhowell Castle) and 13597 (Fonmon Castle); G. T. Clark, Mediaeval Military Architecture in England (1884), vols. I and
II, and The Land of Morgan (1883); J. E. Lloyd, A History of Wales (1911), vols. I and II; Thomas Pennant, Tours in Wales,
vol. II (1883 edition); Samuel Lewis, A Topographical Dictionary of Wales (1849, British History Online: Crickhowel,
Penmark, Ruddry); J. R. Phillips, Memoirs of the Civil War in Wales and the Marches (1874), vols. I and II; the Journal of
Charles Wesley (1849), vol. I. Older keys reused for what their notes say (rh-, cr-, b3g-, t3pa-, cb03-, cb09-, cb11-, cb14-,
cb17-, cb18-, db2-, g05-, f24a-, t3d-). Left out for want of a source that could be opened here: the 1912 survey of Dyserth
and any dig there; who raised the Craig Ruperra motte and when (no source names a builder or a date); the story in Lewis
that Crickhowell was stormed in 1172 (the Brut does not bear it out).
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_PHIL = ("John Roland Phillips (London: Longmans, Green, 1874); Internet Archive", "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive")

# ---------- Dyserth ----------
_s("cb19-cadw-dyserth", "Cadw, Dyserth Castle", "Cadw, Castell Diserth",
   "Scheduled Monuments – Full Report: Dyserth Castle", *_CADW,
   "The remains of the outer defences of an important but short-lived stone castle begun by Henry III in 1241, after a "
   "documented false start on nearby Graig Fawr, and comprehensively destroyed by Llywelyn ap Gruffudd in 1263; most of the "
   "inner ward and the rock below it were destroyed by quarrying during the First World War, but the layout is known from an "
   "antiquarian survey published in 1912; it stood on a towering limestone rock above the east bank of the lower Clwyd, with a "
   "compact irregular inner ward at the top, a rectangular outer ward on lower ground blocking the approach from the east and a "
   "smaller crescent-shaped outwork to the west, the other sides defended by steep slopes; the inner ward had an unusual "
   "west-facing gatehouse, apparently flanked by one round and one polygonal tower, and two large polygonal towers facing north "
   "opposite a domestic range, presumed to be a hall and chambers; the outer ward survives as a stony bank and rock-cut ditch to "
   "the north and east, entered by a causeway, with a tennis court inside; fragments of well-mortared limestone masonry lie "
   "round the base of the hill, but no stonework stands; with the rebuilding of Deganwy some 15 miles to the west it was one of "
   "just two new castles begun in Wales by Henry III, to support his invasion of Gwynedd and hold the Perfeddwlad between the "
   "Conwy and the Dee; building works are recorded into the 1250s, and the two castles spent most of that decade under siege "
   "until Llywelyn took and destroyed them; a forerunner of the great castles of Edward I; of national importance.",
   "Olion amddiffynfeydd allanol castell carreg pwysig ond byrhoedlog a ddechreuwyd gan Harri III yn 1241, wedi cychwyn ofer a "
   "gofnodwyd ar y Graig Fawr gerllaw, ac a ddinistriwyd yn llwyr gan Lywelyn ap Gruffudd yn 1263; dinistriwyd y rhan fwyaf o’r "
   "beili mewnol a’r graig oddi tano gan chwarela yn ystod y Rhyfel Byd Cyntaf, ond gwyddys ei gynllun o arolwg hynafiaethol a "
   "gyhoeddwyd yn 1912; safai ar graig galchfaen uchel uwchben glan ddwyreiniol Clwyd isaf, gyda beili mewnol bychan afreolaidd "
   "ar y copa, beili allanol petryal ar dir is yn cau’r ffordd o’r dwyrain, a gwaith allanol llai ar ffurf cilgant i’r "
   "gorllewin, a llethrau serth yn amddiffyn yr ochrau eraill; roedd gan y beili mewnol borthdy anarferol yn wynebu’r gorllewin, "
   "â thŵr crwn a thŵr amlochrog o boptu iddo yn ôl pob golwg, a dau dŵr amlochrog mawr yn wynebu’r gogledd gyferbyn â rhes o "
   "ystafelloedd byw, neuadd a siamberi yn ôl pob tebyg; mae’r beili allanol yn aros fel clawdd caregog a ffos wedi’i thorri yn "
   "y graig i’r gogledd a’r dwyrain, a sarn yn mynd ati, a chwrt tennis y tu mewn; mae darnau o waith maen calchfaen â morter da "
   "o amgylch troed y bryn, ond nid oes muriau’n sefyll; gydag ailgodi Degannwy tua 15 milltir i’r gorllewin, roedd yn un o ddim "
   "ond dau gastell newydd a ddechreuodd Harri III yng Nghymru, i gynnal ei ymosodiad ar Wynedd a dal y Berfeddwlad rhwng Conwy "
   "a Dyfrdwy; cofnodir gwaith adeiladu hyd y 1250au, a bu’r ddau gastell dan warchae y rhan fwyaf o’r degawd hwnnw nes i "
   "Lywelyn eu cipio a’u dinistrio; rhagflaenydd cestyll mawr Edward I; o bwys cenedlaethol.",
   _SAM + "640")
_s("cb19-pennant-dyserth", "Pennant, Tours in Wales", "Pennant, Teithiau yng Nghymru",
   "Tours in Wales, vol. II, pp. 112–114: Diserth church, Diserth Castle, Siamber Wen and Moel Hiraddug", *_PEN,
   "The road to Diserth runs pleasantly at the foot of hills rich in lead ore, the white rock conspicuous on the left, its sides "
   "trenched by miners; near here the Vale of Clwyd begins and the range of hills bounding it on the east ends; the church "
   "lies in a picturesque bottom beneath rude rocks, shaded by great yews; a waterfall in a hollow of the rock, darkened with "
   "ivy, once added to the scene, fed by a stream flowing chiefly from Ffynnon Asaph in a dingle in the parish of Cwm, about a "
   "mile away, enclosed in a polygonal stone basin; above the church, on a high rock, stand the remains of the castle, which "
   "went by the names of Din-colyn and Castell y Ffailon; Pennant could not trace its foundation, thought it probably Welsh, the "
   "last of the chain of British posts on the Clwydian hills; Henry III fortified it in 1241; at a siege of the place Einion "
   "son of Rhirid Flaidd was slain, and a cross called Croes Einion was set up where he fell, its carved shaft thought to form "
   "the stile into the churchyard; the castle took the summit of the rock, its sides cut steep, with a square outwork below the "
   "top and ditches cut partly through the solid limestone; the fragments show that its ruin was not the work of time, for they "
   "lie in vast masses overthrown by mining; in a field a little south is a ruin called Siamber Wen, said to be the seat of Sir "
   "Robert Pounderling, once constable of the castle, who lost an eye to a gentleman of Wales in a tournament and, asked to "
   "challenge him again at the English court, declined, saying he did not intend the Welshman should beat out his other eye; "
   "Moel Hiraddug, a British post on a steep rocky hill with a great rampart of loose stones, stands to the south, the next in "
   "the chain of fortresses.",
   "Mae’r ffordd i Ddiserth yn rhedeg yn ddymunol wrth droed bryniau cyfoethog mewn mwyn plwm, a’r graig wen yn amlwg ar y "
   "chwith, ei hochrau wedi’u ffosio gan fwynwyr; gerllaw mae Dyffryn Clwyd yn dechrau a’r gadwyn o fryniau sy’n ei ffinio i’r "
   "dwyrain yn darfod; mae’r eglwys mewn pant hardd dan greigiau garw, yng nghysgod ywen fawr; bu rhaeadr mewn pant yn y graig, "
   "yn dywyll gan eiddew, yn harddu’r lle unwaith, yn cael ei bwydo gan nant a ddaw’n bennaf o Ffynnon Asaph mewn pant ym mhlwyf "
   "Cwm, tua milltir i ffwrdd, mewn basn carreg amlochrog; uwchben yr eglwys, ar graig uchel, saif olion y castell, a elwid yn "
   "Din-colyn a Chastell y Ffailon; ni allai Pennant olrhain ei sefydlu, a thybiai ei fod yn Gymreig, yr olaf yng nghadwyn "
   "amddiffynfeydd y Brythoniaid ar fryniau Clwyd; cadarnhaodd Harri III ef yn 1241; mewn gwarchae ar y lle lladdwyd Einion ap "
   "Rhirid Flaidd, a chodwyd croes o’r enw Croes Einion lle syrthiodd, a chredir mai ei choes gerfiedig yw’r gamfa i’r fynwent; "
   "cymerai’r castell ben y graig, ei hochrau wedi’u torri’n serth, gyda gwaith allanol sgwâr islaw’r copa a ffosydd wedi’u "
   "torri’n rhannol drwy’r galchfaen solet; dengys y darnau nad amser a’i dinistriodd, oherwydd gorweddant yn dalpiau anferth a "
   "fwriwyd i lawr drwy gloddio dan y muriau; mewn cae ychydig i’r de mae adfail o’r enw Siambr Wen, a fu’n gartref, meddir, i "
   "Syr Robert Pounderling, cwnstabl y castell un tro, a gollodd lygad i ŵr bonheddig o Gymru mewn twrnamaint ac a wrthododd, "
   "pan ofynnwyd iddo ei herio eto yn llys Lloegr, gan ddweud nad oedd am i’r Cymro fwrw ei lygad arall allan; saif Moel "
   "Hiraddug, amddiffynfa’r Brythoniaid ar fryn creigiog serth â rhagfur mawr o gerrig rhydd, i’r de, y nesaf yn y gadwyn.",
   _AO + "toursinwales02penn")
_s("cb19-lloyd-diserth", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 698–703, 711, 721–723 and notes: the castle on the rock of Diserth, 1241–1258", *_LLOYD,
   "The site is called ‘forti rupe iuxta disserth’ in the Welsh annals and ‘castell y garrec yn ymyl y Disserth’ in Brut y "
   "Tywysogion; it is the ‘new place’ near Rhuddlan provided by Lestrange (letter of 3 September 1241) and appears for a while "
   "as ‘Castellum de Rupe’; the rock bore the names Dincolin and Carreg Faelan (note 35); before June 1245 Dafydd was in the "
   "field, stirring up war through the length and breadth of Wales; there were nightly raids on English land and Diserth was "
   "almost cut off from its base at Chester; the danger to Diserth led the king to plan an expedition to Degannwy; he reached "
   "Chester with a strong force on 13 August 1245 and camped on the banks of the Conwy on the 26th; afterwards Henry kept a firm "
   "hold of the Middle Country with its strong castles of Diserth and Degannwy; in 1257 Henry set out from Chester with a great "
   "host on 19 August and, with a naval force from the Cinque Ports, raised the siege of Diserth and of Degannwy, but went no "
   "further, and after waiting in vain for help from Ireland withdrew to Chester with Llywelyn on the skirts of his army: the "
   "king’s last invasion of Wales and the most unprofitable; in 1258 the abbot of Aberconwy won a truce of thirteen months which "
   "let Llywelyn keep all his conquests and allowed Henry only the right to revictual the hard-beset castles of Diserth and "
   "Degannwy.",
   "Gelwir y safle yn ‘forti rupe iuxta disserth’ yn yr annalau Cymreig ac yn ‘castell y garrec yn ymyl y Disserth’ ym Mrut y "
   "Tywysogion; dyma’r ‘lle newydd’ ger Rhuddlan a ddarparwyd gan Lestrange (llythyr 3 Medi 1241), ac fe’i gelwir am dro yn "
   "‘Castellum de Rupe’; dygai’r graig yr enwau Dincolin a Charreg Faelan (nodyn 35); cyn Mehefin 1245 roedd Dafydd yn y maes, "
   "yn codi rhyfel ar hyd a lled Cymru; bu cyrchoedd nos ar dir y Saeson a bu bron i Ddiserth gael ei thorri oddi wrth ei "
   "chanolfan yng Nghaer; arweiniodd y perygl i Ddiserth y brenin i drefnu ymgyrch i Ddegannwy; cyrhaeddodd Gaer gyda llu cryf "
   "ar 13 Awst 1245 a gwersyllu ar lan Conwy ar y 26ain; wedi hynny daliodd Harri’n dynn yn y Berfeddwlad gyda’i chestyll cryf "
   "Diserth a Degannwy; yn 1257 cychwynnodd Harri o Gaer gyda llu mawr ar 19 Awst a, gyda llynges o’r Cinque Ports, codi’r "
   "gwarchae ar Ddiserth a Degannwy, ond nid aeth ymhellach, ac wedi aros yn ofer am gymorth o Iwerddon ciliodd i Gaer a "
   "Llywelyn wrth gwt ei fyddin: ymgyrch olaf y brenin i Gymru a’r fwyaf ofer; yn 1258 enillodd abad Aberconwy gadoediad o dri "
   "mis ar ddeg a adawai i Lywelyn gadw ei holl goncwestau ac a roddai i Harri ddim ond yr hawl i ddanfon bwyd i gestyll Diserth "
   "a Degannwy dan warchae.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb19-lloyd-desert", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. I, p. 213 and note 103: the monastic ‘diserth’", *_LLOYD,
   "On the mainland many a monastic ‘Diserth’ or ‘desert’ arose in what was once a forest solitude, from the Latin desertum, "
   "a hermit’s retreat; three churches in Wales bore the name: Y Ddiserth yn Nhegeingl, Y Ddiserth yn Elfael and Y Ddiserth yn "
   "Rhos, now Llansanffraid Glan Conwy.",
   "Ar y tir mawr cododd llawer ‘Diserth’ neu ‘ddiffeithwch’ mynachaidd mewn lle a fu unwaith yn unigeddau’r goedwig, o’r "
   "Lladin desertum, encil meudwy; roedd tair eglwys yng Nghymru o’r enw: Y Ddiserth yn Nhegeingl, Y Ddiserth yn Elfael a’r "
   "Ddiserth yn Rhos, sef Llansanffraid Glan Conwy heddiw.",
   _AO + "historyofwalesfr01lloyuoft")

# ---------- Crickhowell ----------
_s("cb19-cadw-crick-sam", "Cadw, Crickhowell Castle", "Cadw, Castell Crucywel",
   "Scheduled Monuments – Full Report: Crickhowell Castle", *_CADW,
   "The castle, also known as Alisby’s Castle, has commanding views along the Usk valley; it began as a motte about 60 m "
   "across and 8 m high, with a bailey and timber buildings, probably built by the Turberville family in the 12th century; in "
   "1272 it was rebuilt in stone by Sir Grimbald Pauncefote, who married a Turberville heiress; a stone shell keep was built on "
   "the summit of the motte, and traces can still be seen; the foot of the motte was enclosed by a wall with two D-shaped "
   "towers on the south; the bailey, about 90 m by 65 m, was enclosed by a curtain wall, and a print by Samuel and Nathaniel "
   "Buck of 1741 shows it with at least three round towers; on the south-east side of the bailey stood a conjoined double "
   "tower, one round and one square, the square one crenellated; another tower was found on the west side of the bailey in a "
   "service trench; in the 14th century the castle was refortified by Sir John Pauncefote, great-grandson of Sir Grimbald, on "
   "royal command, but it could not withstand Owain Glyndŵr’s forces, who left it in ruins; it was never repaired and was "
   "uninhabited by the mid 16th century; the bailey is now a playground; of national importance.",
   "Mae gan y castell, a elwir hefyd yn Gastell Alisby, olygfeydd eang ar hyd dyffryn Wysg; dechreuodd fel mwnt tua 60 m ar "
   "draws ac 8 m o uchder, gyda beili ac adeiladau pren, a godwyd yn y 12fed ganrif gan deulu Turberville yn ôl pob tebyg; yn "
   "1272 fe’i hailgodwyd mewn carreg gan Syr Grimbald Pauncefote, a briododd aeres o deulu Turberville; codwyd gorthwr cragen "
   "o garreg ar ben y mwnt, ac mae olion ohono i’w gweld o hyd; amgaewyd troed y mwnt gan fur â dau dŵr ar ffurf D ar yr ochr "
   "ddeheuol; amgaewyd y beili, tua 90 m wrth 65 m, gan lenfur, ac mae print gan Samuel a Nathaniel Buck yn 1741 yn ei ddangos "
   "gydag o leiaf dri thŵr crwn; ar ochr dde-ddwyreiniol y beili safai tŵr dwbl cydiedig, un crwn ac un sgwâr, a bylchfur ar ben "
   "yr un sgwâr; cafwyd tŵr arall ar ochr orllewinol y beili wrth gloddio ffos gwasanaethau; yn y 14eg ganrif ailgadarnhawyd y "
   "castell gan Syr John Pauncefote, gor-ŵyr Syr Grimbald, ar orchymyn y brenin, ond ni allai wrthsefyll lluoedd Owain Glyndŵr, "
   "a’i gadawodd yn adfail; ni chafodd ei drwsio ac nid oedd neb yn byw ynddo erbyn canol yr 16eg ganrif; maes chwarae yw’r "
   "beili bellach; o bwys cenedlaethol.",
   _SAM + "1754")
_s("cb19-cadw-crick-lb", "Cadw, listed building 7192", "Cadw, adeilad rhestredig 7192",
   "Crickhowell Castle (remains of), listed building 7192", *_CADW,
   "Situated south-east of the High Street in the recreation ground between Castle Road and Beaufort Street; known as "
   "Alisby’s Castle after Gerald Alisby, its governor in the early to mid 14th century; formerly of Norman motte-and-bailey "
   "type, rebuilt in the late 13th or early 14th century by Sir Grimbald Pauncefote, disused in the 15th century and much "
   "pillaged since for local building; the masonry remains include an engaged round and rectangular tower of random coursed "
   "rubble, with a crenellated parapet, narrow openings and early 14th-century ogee lancets with worn cusping; splayed openings "
   "to three storeys and a basement inside, and a fireplace at first-floor level; a view of 1893 shows the tower more complete; "
   "part of the former circular gate tower to the motte remains in the slope to the north-west; also scheduled monument BR111.",
   "Saif i’r de-ddwyrain o’r Stryd Fawr yn y maes hamdden rhwng Castle Road a Beaufort Street; fe’i gelwir yn Gastell Alisby "
   "ar ôl Gerald Alisby, ei lywodraethwr ar ddechrau a chanol y 14eg ganrif; castell mwnt a beili Normanaidd gynt, a ailgodwyd "
   "ar ddiwedd y 13eg ganrif neu ddechrau’r 14eg gan Syr Grimbald Pauncefote, a aeth yn segur yn y 15fed ganrif ac a "
   "ysbeiliwyd yn helaeth ers hynny am gerrig i adeiladau lleol; mae’r gwaith maen yn cynnwys tŵr crwn a thŵr petryal "
   "cydiedig o rwbel mewn cyrsiau, gyda bylchfur, agoriadau cul a ffenestri lansed ogee o ddechrau’r 14eg ganrif â’u cylchwaith "
   "wedi treulio; agoriadau ar oledd i dri llawr a seler y tu mewn, a lle tân ar y llawr cyntaf; mae llun o 1893 yn dangos y tŵr "
   "yn fwy cyflawn; mae rhan o’r hen dŵr porth crwn i’r mwnt yn aros yn y llethr i’r gogledd-orllewin; heneb gofrestredig BR111 "
   "hefyd.",
   _LB + "7192")
_s("cb19-clark-crick", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 110 and 148, and vol. II, pp. 51 and 503–504: Crickhowel Castle", *_CLARK,
   "Vol. I, p. 110: Newmarch parcelled out Brecknock among about fifteen of his chief followers; next above Abergavenny was "
   "Crickhowell, of which the mound, ditches and a tower remain, the castle of the Turbervilles. Vol. II, p. 51: over all the "
   "country of the Upper Usk there is scarce a hill-top or point of vantage not occupied by some defensive earthwork. Vol. II, "
   "pp. 503–504: the castle stands in the suburb of the town, between it and the Usk, about a furlong from the parish church; "
   "its chief feature is a large conical mound, wholly artificial, about 50 feet high, its table top 60 feet across north and "
   "south and 50 feet east and west, once surrounded by a ditch, traces of which remain on the east, south and west, with a pond "
   "and cottages encroaching on the north; on its east side, outside its ditch, an enclosure of about two acres within a low "
   "scarped bank was the base-court or ward; on the south face of the ward are the remains of two conjoined towers, one "
   "rectangular and one round, whose loop-like windows are of Decorated date; on the north-east corner of the ward, on the "
   "counterscarp of the mound’s ditch, is part of a round tower, apparently the gatehouse of the keep, probably joined to a "
   "protected stair up the mound; Buck’s drawing of 1741 shows a curtain with three drum towers on its angles; the summit of "
   "the mound shows traces of buildings within a circular or polygonal shell; like Caerleon, Cardiff, Abergavenny, Brecon and "
   "Builth it was a moated mound with a base-court on which the Normans built a castle; the earliest masonry probably of the "
   "time of Henry II, enlarged and rebuilt under Henry III.",
   "Cyf. I, t. 110: rhannodd Newmarch Frycheiniog rhwng tua phymtheg o’i brif ddilynwyr; nesaf uwchlaw’r Fenni roedd "
   "Crucywel, lle mae’r twmpath, y ffosydd a thŵr yn aros, castell y Turbervilles. Cyf. II, t. 51: dros holl wlad Wysg Uchaf "
   "prin fod pen bryn neu fan manteisiol heb ryw amddiffynfa bridd arno. Cyf. II, tt. 503–504: saif y castell ym maestref y "
   "dref, rhyngddi ac Wysg, tua ffyrlong o eglwys y plwyf; ei brif nodwedd yw twmpath conigol mawr, wedi’i godi’n gyfan gan "
   "ddwylo dyn, tua 50 troedfedd o uchder, ei ben gwastad yn 60 troedfedd o’r gogledd i’r de a 50 troedfedd o’r dwyrain i’r "
   "gorllewin, a fu unwaith â ffos o’i amgylch, ac mae olion ohoni i’r dwyrain, y de a’r gorllewin, a phwll a bythynnod yn "
   "tresmasu ar y gogledd; ar ei ochr ddwyreiniol, y tu allan i’r ffos, roedd lloc o tua dwy erw o fewn clawdd isel serth yn "
   "gwrt allanol neu feili; ar wyneb deheuol y beili mae olion dau dŵr cydiedig, un petryal ac un crwn, a’u ffenestri fel "
   "saethdyllau o’r cyfnod Addurnedig; ar gornel ogledd-ddwyreiniol y beili, ar wrthsgarp ffos y twmpath, mae rhan o dŵr crwn, "
   "porthdy’r gorthwr yn ôl pob golwg, wedi’i gysylltu mae’n debyg â grisiau gwarchodedig i fyny’r twmpath; dengys llun Buck "
   "o 1741 lenfur â thri thŵr crwn ar ei gorneli; ar ben y twmpath mae olion adeiladau o fewn cragen gron neu amlochrog; fel "
   "Caerllion, Caerdydd, y Fenni, Aberhonddu a Llanfair-ym-Muallt roedd yn dwmpath â ffos a chwrt allanol y codwyd castell arno "
   "gan y Normaniaid; mae’r gwaith maen cynharaf o oes Harri II yn ôl pob tebyg, wedi’i helaethu a’i ailgodi dan Harri III.",
   _AO + "mediaevalmilitar02clar")
_s("cb19-lewis-crick", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Crickhowel", *_LEWIS,
   "The name comes from an ancient fortress called Crûg Hywel about two miles north-north-east of the town, on a bold knoll of "
   "the mountain; Leland calls it Cragus Hoelinus, an old survey of the manor Cae Crûgiau, and the English inhabitants the Table "
   "Hill; it is an irregular triangle with a rampart of loose stones, precipitous towards the vale, its only entrance from the "
   "north by a narrow way called Cefnffordd, the ridgeway, with a projection above called Disgwylfa, the look-out, and a beacon "
   "cairn on the summit; Bernard de Newmarch took Brycheiniog from Bleddyn ap Maenyrch in the reign of William II and divided "
   "it among his knights; the manor passed to the Turbervilles, descended from Sir Payn de Turberville of Coity; Sir Edmund "
   "Turberville was lord under Richard I and John; his grandson Hugh adhered to Henry III; under Edward I Sir Hugh, with Sir "
   "Grimbald de Pauncefote and Sir Roger de Bredwardine, raised troops in Wales for the king, and gave his daughter Sybil, with "
   "his Brecknock estates, to Sir Grimbald; Sir Grimbald, in the fourth year of Edward I, had the grant of a weekly market and "
   "a fair on 12 May, confirmed by Henry IV to Sir John de Pauncefote with free warren; in 1403 Henry IV ordered Sir John to "
   "fortify and defend his castle against Owain Glyndŵr, by whom it was in the end demolished with many others; the "
   "Pauncefotes held to Lancaster; in the 23rd year of Henry VI Hugh de Pauncefote settled the reversion of the manor on the "
   "king; Edward IV granted Crickhowell and Tretower to Sir William Herbert of Raglan, later Earl of Pembroke; his "
   "granddaughter Elizabeth Herbert carried them to Sir Charles Somerset, later Earl of Worcester, whence they came to the "
   "Duke of Beaufort; the town lies on the north-eastern bank of the Usk, on a slope falling gently to the river, sheltered on the north by the mountain and facing the escarpment above Llangattock to the south; a bridge of thirteen arches crosses the Usk; Lady Sybil de Pauncefote founded the church of St Edmund, "
   "consecrated in 1303 by David de Sancto Edmundo, Bishop of St Davids, and made the parish separate from Llangattock; in the "
   "chancel is the effigy of a cross-legged knight in chain mail with a shield of three lions rampant, the arms of the "
   "Pauncefotes, probably Sir Grimbald, and opposite a lady, thought to be Lady Sybil; the castle and its precincts took about "
   "eight acres, the castle with its bailey two acres, one rood and fourteen perches; the remains are small; the mount, called "
   "the Castle Tump, commands a fine view of the vale, and was the site of the keep; Gerald of Wales, as archdeacon of "
   "Brecknock, was cited to appear in the chapel of St Mary of Crucohel, at Llanfair about a mile and a half from the town; by the Brecon road stands an old gateway called Porth Mawr, wrongly thought to belong to the castle and said to have had an underground passage to it, but in fact the entrance to a mansion called Cwrt Carw built under Henry VII by a Herbert; Sir Hugh Turberville gave Sir Roger de Bredwardine the mesne manor of Gwernvale; before the union of Wales with England Crickhowell was a Marcher territory under the lordship of Blaenllyfni, within Ystrad Yw, whose name now survives only in Llanbedr Ystradwy; the Norman lords kept two courts, the Englishry for the freeholders and the Welshry for the customary tenants, the native people, whose old services became money payments still called cymmorth rents; the Duke of Beaufort, as lord, still appointed a coroner and held a court leet twice a year, and named a bailiff for the town, a borough by prescription; the church was once much larger, and in 1765 its two aisles were taken down; in each side wall of the chancel are two low arched recesses, probably meant by the foundress as burial places for the family; through the opening of Porth Mawr is a most delightful view of the vale and the Usk.",
   "Daw’r enw o hen gaer o’r enw Crug Hywel tua dwy filltir i’r gogledd-gogledd-ddwyrain o’r dref, ar drum amlwg ar y mynydd; "
   "geilw Leland hi’n Cragus Hoelinus, hen arolwg o’r faenor yn Cae Crugiau, a’r trigolion Saesneg yn Table Hill; mae’n "
   "driongl afreolaidd â rhagfur o gerrig rhydd, yn serth tua’r dyffryn, a’i hunig fynedfa o’r gogledd ar hyd llwybr cul o’r "
   "enw Cefnffordd, gyda thrum uwch ei phen o’r enw Disgwylfa, a charnedd goelcerth ar y copa; cymerodd Bernard de Newmarch "
   "Frycheiniog oddi ar Fleddyn ap Maenyrch yn nheyrnasiad Gwilym II a’i rhannu rhwng ei farchogion; aeth y faenor i’r "
   "Turbervilles, disgynyddion Syr Payn de Turberville o Goety; roedd Syr Edmund Turberville yn arglwydd dan Richard I a John; "
   "glynodd ei ŵyr Hugh wrth Harri III; dan Edward I cododd Syr Hugh, gyda Syr Grimbald de Pauncefote a Syr Roger de "
   "Bredwardine, filwyr yng Nghymru i’r brenin, a rhoi ei ferch Sybil, gyda’i stadau ym Mrycheiniog, i Syr Grimbald; cafodd Syr "
   "Grimbald, ym mhedwaredd flwyddyn Edward I, hawl i farchnad wythnosol a ffair ar 12 Mai, a gadarnhawyd gan Harri IV i Syr John "
   "de Pauncefote gyda hawl cwningar; yn 1403 gorchmynnodd Harri IV i Syr John gadarnhau ac amddiffyn ei gastell rhag Owain "
   "Glyndŵr, a’i dymchwelodd yn y diwedd gyda llawer eraill; glynai’r Pauncefotes wrth Lancaster; ym mlwyddyn 23 Harri VI "
   "trosglwyddodd Hugh de Pauncefote wrthdro’r faenor i’r brenin; rhoddodd Edward IV Grucywel a Thretŵr i Syr William Herbert "
   "o Raglan, Iarll Penfro wedyn; aeth ei wyres Elizabeth Herbert â hwy i Syr Charles Somerset, Iarll Caerwrangon wedyn, ac "
   "oddi wrtho i Ddug Beaufort; saif y dref ar lan ogledd-ddwyreiniol Wysg, ar lethr sy’n disgyn yn raddol at yr afon, wedi’i chysgodi i’r gogledd gan y mynydd ac yn wynebu’r clogwyn uwchben Llangatwg i’r de; mae pont o dri bwa ar ddeg dros Wysg; sefydlodd y Fonesig Sybil de Pauncefote eglwys Sant "
   "Edmwnd, a gysegrwyd yn 1303 gan Ddafydd de Sancto Edmundo, Esgob Tyddewi, a gwahanu’r plwyf oddi wrth Langatwg; yn y gangell "
   "mae delw marchog â’i goesau wedi’u croesi mewn llurig gadwyn a tharian â thri llew rhampant, arfau’r Pauncefotes, Syr "
   "Grimbald yn ôl pob tebyg, a gyferbyn ag ef wraig, y Fonesig Sybil yn ôl y gred; cymerai’r castell a’i gyffiniau tua wyth "
   "erw, y castell a’i feili ddwy erw, un rhwd a phedair clwyd ar ddeg; bach yw’r olion; mae’r twmpath, a elwir yn Castle Tump, "
   "yn rhoi golygfa hardd o’r dyffryn, a dyna safle’r gorthwr; gwysiwyd Gerallt Gymro, fel archddiacon Brycheiniog, i ymddangos "
   "yng nghapel y Santes Fair yng Nghrucywel, yn Llanfair tua milltir a hanner o’r dref; wrth ffordd Aberhonddu saif hen borth o’r enw Porth Mawr, y credid ar gam ei fod yn perthyn i’r castell a bod twnnel dan y ddaear rhyngddynt, ond mynedfa plasty o’r enw Cwrt Carw ydoedd mewn gwirionedd, a godwyd dan Harri VII gan un o’r Herbertiaid; rhoddodd Syr Hugh Turberville faenor Gwernfale i Syr Roger de Bredwardine; cyn uno Cymru a Lloegr roedd Crucywel yn diriogaeth yn y Mers dan arglwyddiaeth Blaenllyfni, o fewn Ystrad Yw, nad yw ei enw’n goroesi bellach ond yn Llanbedr Ystradyw; cadwai’r arglwyddi Normanaidd ddau lys, yr Englishry i’r rhydd-ddeiliaid a’r Welshry i’r tenantiaid wrth arfer, y brodorion, a throes eu hen wasanaethau’n daliadau arian a elwid o hyd yn rhenti cymorth; roedd Dug Beaufort, fel arglwydd, yn dal i benodi crwner a chynnal llys lît ddwywaith y flwyddyn, ac enwi beili i’r dref, bwrdeistref drwy arfer; bu’r eglwys unwaith yn llawer mwy, ac yn 1765 tynnwyd ei dwy ystlys i lawr; ym mhob mur ochr yn y gangell mae dwy gilfach fwaog isel, a fwriadwyd gan y sylfaenydd yn fannau claddu i’r teulu yn ôl pob tebyg; drwy agoriad Porth Mawr mae golygfa hyfryd o’r dyffryn ac Wysg.",
   _BHO + "pp262-273")
_s("cb19-lloyd-crick", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, p. 437 and note 132, p. 741 and p. 752: the Turbevilles of Crickhowell", *_LLOYD,
   "Picard held Ystrad Yw Uchaf and made his home at Tretower; Ystrad Yw Isaf seems to have been given to Robert of "
   "Turbeville, whose stronghold was at Crughywel, and Turbevilles were in authority there until the reign of Henry III; Robert "
   "appears as a principal tenant of Bernard’s in 1121; Theophilus Jones appears to be right that there is no historical "
   "evidence for the common statement that the Burghills preceded the Turbevilles at Crickhowell (p. 437, note 132); after "
   "1267 Llywelyn ap Gruffudd held a position along the southern March ‘from Kerry to Crickhowel’ such as Llywelyn the Great "
   "never had (p. 741); in 1273 Reginald fitz Peter of Dinas and Blaenllyfni and his vassal Hugh Turbeville of Crickhowell were "
   "rebuked by the king for throwing themselves into the fight between Humphrey de Bohun and Llywelyn over Brecknock, which "
   "Llywelyn held until 1277 (p. 752).",
   "Daliai Picard Ystrad Yw Uchaf a gwnaeth ei gartref yn Nhretŵr; rhoddwyd Ystrad Yw Isaf, mae’n debyg, i Robert of "
   "Turbeville, a’i amddiffynfa yng Nghrughywel, a bu Turbevilles mewn awdurdod yno hyd deyrnasiad Harri III; mae Robert yn "
   "ymddangos fel un o brif ddeiliaid Bernard yn 1121; mae’n ymddangos bod Theophilus Jones yn iawn nad oes tystiolaeth hanesyddol "
   "i’r honiad cyffredin mai’r Burghills a ddaeth o flaen y Turbevilles yng Nghrucywel (t. 437, nodyn 132); wedi 1267 daliai "
   "Llywelyn ap Gruffudd safle ar hyd y Mers deheuol ‘o Geri i Grucywel’ na fu gan Lywelyn Fawr erioed (t. 741); yn 1273 "
   "ceryddwyd Reginald fitz Peter o Ddinas a Blaenllyfni a’i ddeiliad Hugh Turbeville o Grucywel gan y brenin am ymdaflu i’r "
   "ymladd rhwng Humphrey de Bohun a Llywelyn dros Frycheiniog, a ddaliodd Llywelyn hyd 1277 (t. 752).",
   _AO + "historyofwalesfr02lloyuoft")

# ---------- Fonmon ----------
_s("cb19-cadw-fonmon", "Cadw, listed building 13597", "Cadw, adeilad rhestredig 13597",
   "Fonmon Castle, listed building 13597, Grade I", *_CADW,
   "North of the B4265, reached by a drive from Fonmon village, community of Rhoose; a timber castle may have stood on this "
   "easily defended site soon after the Norman conquest of South Wales; the first stone building, about 1200, is the "
   "east–west range left of the entrance court, about 8 m by 13 m, with the thickest walls, holding the Drawing Room in what was "
   "the castle’s first-floor hall; next came the east curtain to the edge of the ravine, turning the south-east corner to take "
   "in the south range, with square and rounded towers of fairly early in the 13th century; all probably built by the St John "
   "family, owners until 1656; the open quadrangle was never completed; a short north wing over a barrel-vaulted "
   "semi-basement was added in the 16th century; the castle came through the Civil War undamaged, the St Johns supporting "
   "Parliament, but they fell on hard times and in 1656 sold their whole Glamorgan estate to Colonel Philip Jones, whose "
   "successors still own it; the Colonel is said to have added the double-depth north wing and the rooms of the east range, and "
   "a new kitchen in the 1660s; he died in 1674, and Oliver Jones owned the castle 1678–85; Robert Jones III, great-grandson of "
   "Oliver, married Jane Seys of Boverton in 1762 and employed Thomas Paty of Bristol, who gave the castle its battlements and "
   "render and regular sash windows and remodelled the interior; the plasterer Thomas Stocking did the Rococo work; the Drawing "
   "Room and Library, mostly within the first-floor hall of the first stone building, is lit by a Venetian window at each end, "
   "with flattened arches with coffered soffits of plaster flowers and bearded heads, trophies of the chase, arabesques and a "
   "central head of Apollo in a sunburst; its gilt chimneypiece is copied from Thomas Johnson’s Collection of Designs of 1758; "
   "payments to Paty and Stocking for this room were made in 1766–7; a mural stair is one of the few medieval features still "
   "visible inside; there are six rooms with circular corbelled roofs at the tops of the two towers; the roof timbers are 17th "
   "century; the porch and south wing extension date from 1840–78; the castle passed by marriage to Sir Seymour Boothby in "
   "1917, and his grandson still lives there; listed and highly graded as a very unusual example of a medieval castle converted "
   "into a high-quality late 18th-century country house with important Rococo decoration; built of local limestone and blue lias rubble, with one arched doorway inside apparently of Sutton stone, the walls wholly covered in grey render that hides every building stage; Paty’s firm had made over the 16th-century Stoke Park north of Bristol in 1760–4 in the same way; the square corner tower soon fell from favour, as at Rochester, rebuilt round after the siege of 1216, while Grosmont and Skenfrith had all semicircular towers by about 1230; on the east front, over the ravine, a half-round tower has a port-hole window, possibly a gun-loop; from the 1760s the main door was on the south front, where a French door is now; several larger rooms of the north wing have full-height panelling and bolection-moulded fireplaces of the late 17th century; the first-floor room of the south-east tower, with walls dressed with blue lias, with a two-light window of Bath stone, may have been meant as a ‘medieval’ boudoir; the walls are of one height almost all round, castellated, with only the south-east corner tower rising as a look-out, and the roofs and chimneys are hidden behind the parapets; the Stairhall has a late 18th-century staircase with two turned balusters to each step, scrolled tread ends and a moulded pine handrail, under a Rococo ceiling, and was made by joining two rooms on each floor; the kitchen, built in the 1660s, keeps a dresser of the early 18th century and Victorian cooking ranges; the house runs over a sunken service court where a small wing holds the estate brewery; much of the order of building inside is still unclear.",
   "I’r gogledd o’r B4265, a rhodfa ato o bentref Ffwl-y-mwn, yng nghymuned y Rhws; efallai i gastell pren sefyll ar y safle "
   "hawdd ei amddiffyn hwn yn fuan wedi i’r Normaniaid oresgyn De Cymru; yr adeilad carreg cyntaf, tua 1200, yw’r rhes o’r "
   "dwyrain i’r gorllewin ar y chwith i’r cwrt mynediad, tua 8 m wrth 13 m, gyda’r muriau trwchusaf, lle mae’r Ystafell Groeso "
   "yn yr hyn a fu’n neuadd llawr cyntaf y castell; yna daeth y llenfur dwyreiniol hyd ymyl y ceunant, gan droi’r gornel "
   "dde-ddwyreiniol i gynnwys y rhes ddeheuol, gyda thyrau sgwâr a chrwn o ddechrau’r 13eg ganrif; teulu St John a’u cododd yn "
   "ôl pob tebyg, perchnogion hyd 1656; ni orffennwyd y pedrongl agored erioed; ychwanegwyd adain fer i’r gogledd dros seler "
   "â chromen faril yn yr 16eg ganrif; daeth y castell drwy’r Rhyfel Cartref heb niwed, a’r St Johns o blaid y Senedd, ond "
   "aethant i drafferthion ac yn 1656 gwerthu eu holl stad ym Morgannwg i’r Cyrnol Philip Jones, y mae ei olynwyr yn berchen arno "
   "o hyd; dywedir i’r Cyrnol ychwanegu’r adain ogleddol ddwbl a’r ystafelloedd yn y rhes ddwyreiniol, a chegin newydd yn y "
   "1660au; bu farw yn 1674, ac Oliver Jones oedd biau’r castell 1678–85; priododd Robert Jones III, gor-ŵyr Oliver, â Jane Seys "
   "o Drebefered yn 1762 a chyflogi Thomas Paty o Fryste, a roddodd i’r castell ei fylchfuriau a’i rendr a ffenestri codi "
   "rheolaidd ac ail-lunio’r tu mewn; y plastrwr Thomas Stocking a wnaeth y gwaith Rococo; goleuir yr Ystafell Groeso a’r "
   "Llyfrgell, o fewn neuadd llawr cyntaf yr adeilad carreg cyntaf yn bennaf, gan ffenestr Fenisaidd ym mhob pen, gyda bwâu "
   "gwastad a’u nenfydau o flodau plastr a phennau barfog, tlysau’r helfa, arabesgau a phen Apolo mewn pelydrau haul yn y canol; "
   "copïwyd y simnai euraid o Collection of Designs Thomas Johnson (1758); talwyd Paty a Stocking am yr ystafell hon yn 1766–7; "
   "mae grisiau yn y mur yn un o’r ychydig nodweddion canoloesol sydd i’w gweld y tu mewn o hyd; mae chwe ystafell â thoeau crwn "
   "ar gorbelau ar bennau’r ddau dŵr; o’r 17eg ganrif y daw coed y to; mae’r porth ac estyniad yr adain ddeheuol o 1840–78; aeth "
   "y castell drwy briodas i Syr Seymour Boothby yn 1917, ac mae ei ŵyr yn byw yno o hyd; fe’i rhestrwyd yn uchel fel enghraifft "
   "anarferol iawn o gastell canoloesol a drowyd yn blasty gwledig o safon uchel o ddiwedd y 18fed ganrif gydag addurn Rococo "
   "pwysig; fe’i codwyd o galchfaen leol a rwbel lias glas, ag un drws bwaog y tu mewn o garreg Sutton yn ôl pob golwg, a’r muriau i gyd dan rendr llwyd sy’n cuddio pob cyfnod adeiladu; roedd cwmni Paty wedi gweddnewid Stoke Park o’r 16eg ganrif i’r gogledd o Fryste yn yr un modd yn 1760–4; aeth y tŵr cornel sgwâr allan o ffasiwn yn fuan, fel yn Rochester, a ailgodwyd yn grwn wedi gwarchae 1216, a chafodd y Grysmwnt ac Ynysgynwraidd dyrau hanner crwn i gyd erbyn tua 1230; ar y ffrynt dwyreiniol, uwchben y ceunant, mae ffenestr gron mewn tŵr hanner crwn, twll gwn efallai; o’r 1760au roedd y prif ddrws ar y ffrynt deheuol, lle mae drws Ffrengig yn awr; mae gan sawl ystafell fwy yn yr adain ogleddol baneli hyd y nenfwd a lleoedd tân â mowldin bolection o ddiwedd yr 17eg ganrif; efallai i’r ystafell ar lawr cyntaf y tŵr de-ddwyreiniol, a’i muriau wedi’u gwisgo â lias glas, fod i fod yn ystafell ‘ganoloesol’ i foneddiges, gyda’i ffenestr ddeuol o garreg Caerfaddon; mae’r muriau o’r un uchder bron yr holl ffordd o amgylch, â bylchfur, a dim ond y tŵr cornel de-ddwyreiniol yn codi’n wylfa, a’r toeau a’r simneiau ynghudd y tu ôl i’r parapetau; mae gan y Neuadd Risiau risiau o ddiwedd y 18fed ganrif â dau falwster turn i bob gris, pennau gris sgrôl a chanllaw pinwydd mowldiog, dan nenfwd Rococo, ac fe’i gwnaed drwy uno dwy ystafell ar bob llawr; mae’r gegin, a godwyd yn y 1660au, yn cadw dresel o ddechrau’r 18fed ganrif a ffyrnau coginio o oes Victoria; saif y tŷ uwchben cwrt gwasanaeth suddedig lle mae adain fach yn dal bragdy’r stad; mae llawer o drefn yr adeiladu y tu mewn yn dal yn aneglur.",
   _LB + "13597")
_s("cb19-clark-fonmon", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 112–113 and 148, and vol. II, pp. 49–50 and 349: Fonmon and Penmark", *_CLARK,
   "Vol. I: west of Cardiff the nearest castles were Sully and Barry, held by families who took their names from the manors, Bonvilston or Tre-Simon of Sir Simon de Bonville, Wrinston of the de Reignys and Raleighs, Wenvoe of Le Fleming and St Fagans of the Le Sore family; Penmark was the seat of the Umfravilles and Fonmon, with its rectangular "
   "keep, of the St Johns (pp. 112–113); among the latest rectangular keeps are Penhow and Fonmon, ‘still inhabited’, small, "
   "without pilasters and with scarcely any Norman features (p. 148). Vol. II, pp. 49–50: Fonmon was no doubt built by Sir John "
   "de St John soon after the conquest of Glamorgan, and part of the present building is original; it rises from the western "
   "edge of a narrow, deep ravine carrying a stream from Fonmon village into the Kenson; to the north a steep bank falls to the "
   "Kenson across a meadow, in early days probably an impassable morass; on the west and south it stands on table land and was "
   "no doubt covered by a moat and outer wall; the keep, a rectangular building 45 feet high, 25 feet by 43 feet including "
   "walls 5 feet thick, appears late Norman; additions of early English and early Decorated date enclose it on the north, east "
   "and part of the south, with a square tower capping the south-east angle and two bow towers on the east front; the chief "
   "northern additions are 17th century; of the outworks one tower stands alone about 140 yards to the south-east; the St "
   "Johns lived at Fonmon until towards the 14th century, when by marriage with the heiresses of Paveley, Pawlet and Beauchamp "
   "of Bletsoe they became powerful English lords and moved to Bedfordshire, leaving Fonmon probably to a bailiff; cadets of "
   "the family settled at Highlight; the property was sold to Colonel Jones about 1655 and has been lived in by the Jones family "
   "since; the castle holds portraits of Cromwell and Ireton and a fine one of Robert Jones by Reynolds. Vol. II, p. 349: "
   "Penmark Castle is about a mile east of Fonmon.",
   "Cyf. I: i’r gorllewin o Gaerdydd y cestyll agosaf oedd Sili a’r Barri, yn eiddo i deuluoedd a gymerodd eu henwau o’r maenorau, Tresimwn Syr Simon de Bonville, Wrinston y de Reignys a’r Raleighs, Gwenfô Le Fleming a Sain Ffagan teulu Le Sore; Pen-marc oedd cartref yr Umfravilles a Ffwl-y-mwn, â’i orthwr "
   "petryal, cartref y St Johns (tt. 112–113); ymhlith y gorthyrau petryal diweddaraf mae Penhw a Ffwl-y-mwn, ‘y mae pobl yn "
   "byw ynddo o hyd’, rhai bychain heb bilastrau a heb fawr o nodweddion Normanaidd (t. 148). Cyf. II, tt. 49–50: Syr John de St "
   "John a gododd Ffwl-y-mwn yn ddiau, yn fuan wedi goresgyn Morgannwg, ac mae rhan o’r adeilad presennol yn wreiddiol; cyfyd "
   "o ymyl orllewinol ceunant cul, dwfn sy’n cario nant o bentref Ffwl-y-mwn i’r Kenson; i’r gogledd mae llethr serth yn disgyn "
   "i’r Kenson ar draws dôl, a fu’n gors amhosibl ei chroesi yn y dyddiau cynnar mae’n debyg; i’r gorllewin a’r de saif ar dir "
   "gwastad, ac roedd ffos a mur allanol yn ei gysgodi yn ddiau; mae’r gorthwr, adeilad petryal 45 troedfedd o uchder, 25 "
   "troedfedd wrth 43 gan gynnwys muriau 5 troedfedd o drwch, yn ymddangos yn Normanaidd diweddar; mae ychwanegiadau o’r "
   "cyfnodau Seisnig Cynnar ac Addurnedig Cynnar yn ei amgáu i’r gogledd, y dwyrain a rhan o’r de, gyda thŵr sgwâr ar y gornel "
   "dde-ddwyreiniol a dau dŵr bwa ar y ffrynt dwyreiniol; o’r 17eg ganrif y daw’r prif ychwanegiadau gogleddol; o’r "
   "amddiffynfeydd allanol saif un tŵr ar ei ben ei hun tua 140 llath i’r de-ddwyrain; bu’r St Johns yn byw yn Ffwl-y-mwn hyd "
   "tua’r 14eg ganrif, pan aethant, drwy briodi aeresau Paveley, Pawlet a Beauchamp o Bletsoe, yn arglwyddi grymus yn Lloegr "
   "a symud i Swydd Bedford, gan adael Ffwl-y-mwn i feili mae’n debyg; ymsefydlodd canghennau iau o’r teulu yn Highlight; "
   "gwerthwyd yr eiddo i’r Cyrnol Jones tua 1655 a bu teulu Jones yn byw yno byth ers hynny; yn y castell mae portreadau o "
   "Cromwell ac Ireton ac un hardd o Robert Jones gan Reynolds. Cyf. II, t. 349: saif Castell Pen-marc tua milltir i’r dwyrain "
   "o Ffwl-y-mwn.",
   _AO + "mediaevalmilitar02clar")
_s("cb19-clark-morgan", "Clark, The Land of Morgan", "Clark, The Land of Morgan",
   "The Land of Morgan: Being a Contribution towards the History of the Lordship of Glamorgan, pp. 14, 33 and 36",
   "G. T. Clark (London: Whiting and Co., 1883); Internet Archive", "G. T. Clark (Llundain: Whiting and Co., 1883); Internet Archive",
   "A modern writer likened the shape of Glamorgan to a porpoise in the act of diving: ‘Roath represents its mouth, Ruperra its "
   "prominent snout, Blaen-Rhymny and Waun-cae-Gerwin its dorsal fins, the peninsula of Gower its outstretched tail’ (p. 14); "
   "the Umfraviles built Penmark castle, and there is some reason to suppose that the St Johns, who married their heiress, held "
   "Fonmon manor under them (p. 33); of Early English castles in Glamorgan the rectangular keep at Fonmon, still inhabited, is "
   "the best and indeed the only tolerably perfect example (p. 36).",
   "Cymharodd awdur diweddar siâp Morgannwg â llamhidydd yn plymio: ‘Roath represents its mouth, Ruperra its prominent snout, "
   "Blaen-Rhymny and Waun-cae-Gerwin its dorsal fins, the peninsula of Gower its outstretched tail’ (t. 14); yr Umfravilles a "
   "gododd gastell Pen-marc, ac mae rhyw reswm dros gredu i’r St Johns, a briododd eu haeres, ddal maenor Ffwl-y-mwn danynt (t. "
   "33); o gestyll Seisnig Cynnar Morgannwg, gorthwr petryal Ffwl-y-mwn, y mae pobl yn byw ynddo o hyd, yw’r gorau a’r unig "
   "enghraifft weddol gyflawn (t. 36).",
   _AO + "landofmorganbein00clarrich")
_s("cb19-lewis-penmark", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Penmark", *_LEWIS,
   "The place was distinguished early by two castles, Penmark and Fonmon, both belonging to followers of Fitzhamon and built "
   "to protect part of the lands he divided among the knights of his expedition; Penmark Castle, the property of Gilbert "
   "Humphreville, stayed a place of strength until the reign of Henry IV, when it was destroyed by Owain Glyndŵr in one of his "
   "incursions, and is now in ruins; Fonmon Castle at first belonged to the St John family; the ancient building has undergone "
   "various repairs and alterations and now forms a venerable castellated mansion, the most conspicuous object in the views "
   "over the fertile country around.",
   "Roedd y lle’n hynod yn gynnar am ddau gastell, Pen-marc a Ffwl-y-mwn, y naill a’r llall yn eiddo i ddilynwyr Fitzhamon ac "
   "wedi’u codi i amddiffyn rhan o’r tiroedd a rannodd rhwng marchogion ei ymgyrch; arhosodd Castell Pen-marc, eiddo Gilbert "
   "Humphreville, yn gadarnle hyd deyrnasiad Harri IV, pan ddinistriwyd ef gan Owain Glyndŵr yn un o’i gyrchoedd, ac mae’n "
   "adfail bellach; teulu St John oedd biau Castell Ffwl-y-mwn ar y dechrau; cafodd yr hen adeilad ei drwsio a’i newid sawl tro "
   "a bellach mae’n blasty castellog hybarch, y peth amlycaf yn y golygfeydd dros y wlad ffrwythlon o’i amgylch.",
   _BHO + "pp308-318")
_s("cb19-phil-fonmon", "Phillips, Civil War in Wales", "Phillips, y Rhyfel Cartref yng Nghymru",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 404–405 and 418–419, and vol. II, pp. 361 and 365", *_PHIL,
   "Vol. I: on Friday 5 May 1648 Laugharne’s forces withdrew from St Nicholas and established themselves at Penmark, "
   "Llancarvan and Fonmon; on the Sunday they came back towards St Nicholas, and the battle of St Fagans followed at daybreak "
   "the next morning (pp. 404–405); Colonel Philip Jones, Governor of Swansea and a native of that place, had been a strenuous "
   "supporter of Parliament and showed great courage and military skill at St Fagans; Cromwell was his guest at Swansea on his "
   "way to Ireland in the spring of 1649; he sat for Monmouthshire in the Little Parliament of 1653 and again in 1654, and in "
   "1655 was elected both at Brecon and for Glamorgan; Cromwell raised him to his Upper House and made him Comptroller of his "
   "Household, which he held until Cromwell’s death; he bought large estates at Fonmon, where his descendants still live; "
   "Cromwell stood godfather to his eldest son, who was given the Protector’s name (pp. 418–419). Vol. II: Colonel Horton wrote "
   "that the enemy had drawn off from St Nicholas towards Penmark and Fonmon Castle (p. 361), and in his account of the battle "
   "near St Fagans that they had drawn off to Llancarvan, Penmark and Fonmon Castle on Friday 5 May (p. 365).",
   "Cyf. I: ddydd Gwener 5 Mai 1648 tynnodd lluoedd Laugharne yn ôl o Sain Nicolas a sefydlu ym Mhen-marc, Llancarfan a "
   "Ffwl-y-mwn; ar y Sul daethant yn ôl tua Sain Nicolas, a dilynodd brwydr Sain Ffagan ar doriad gwawr y bore wedyn (tt. "
   "404–405); roedd y Cyrnol Philip Jones, Llywodraethwr Abertawe ac un o blant y dref, wedi cefnogi’r Senedd yn egnïol a "
   "dangosodd ddewrder a medr milwrol mawr yn Sain Ffagan; bu Cromwell yn westai iddo yn Abertawe ar ei ffordd i Iwerddon yng "
   "ngwanwyn 1649; eisteddodd dros Sir Fynwy yn Senedd Fach 1653 ac eto yn 1654, ac yn 1655 fe’i hetholwyd yn Aberhonddu a "
   "thros Forgannwg; cododd Cromwell ef i’w Dŷ Uchaf a’i wneud yn Rheolwr ei Lys, swydd a ddaliodd hyd farw Cromwell; prynodd "
   "stadau mawr yn Ffwl-y-mwn, lle mae ei ddisgynyddion yn byw o hyd; safodd Cromwell yn dad bedydd i’w fab hynaf, a gafodd enw’r "
   "Amddiffynnydd (tt. 418–419). Cyf. II: ysgrifennodd y Cyrnol Horton fod y gelyn wedi tynnu’n ôl o Sain Nicolas tua Phen-marc "
   "a Chastell Ffwl-y-mwn (t. 361), ac yn ei hanes am y frwydr ger Sain Ffagan iddynt dynnu’n ôl i Lancarfan, Pen-marc a "
   "Chastell Ffwl-y-mwn ddydd Gwener 5 Mai (t. 365).",
   _AO + "memoirsofcivilwa01philiala")
_s("cb19-wesley-fonmon", "Charles Wesley, Journal", "Dyddiadur Charles Wesley",
   "The Journal of the Rev. Charles Wesley, vol. I, pp. 287–300 and 403–405 (1741 and 1745), and the entry for 11 August 1744",
   "Charles Wesley, ed. Thomas Jackson (London: John Mason, 1849); Internet Archive",
   "Charles Wesley, gol. Thomas Jackson (Llundain: John Mason, 1849); Internet Archive",
   "On 15 July 1741 Wesley rode five miles beyond Wenvoe to Fonmon Castle; Mr Jones, who had sent for him, received him very "
   "courteously, apologised for the questions he asked him as a magistrate, whether he was a Papist and whether a member of the "
   "Church of England, was fully satisfied, and found that they had been at the same college at the same time; after dinner he "
   "asked the minister of Porthkerry to lend Wesley his pulpit, and Wesley preached there on ‘God so loved the world’; in "
   "September 1741 he rode by Wenvoe to Fonmon and ‘rejoiced with that household of faith’, fetched the little society from "
   "Aberthaw and returned singing to the castle, preached at Fonmon on Sunday 13 September after Cardiff, Wenvoe and "
   "Porthkerry, and kept a watchnight there on the 16th, singing and rejoicing until two in the morning; on 14 September he rode on to a revel at Dinas Powys, once one of the greatest in the country, now dwindled almost to nothing, and preached there; on 11 August 1744 he "
   "sailed at six in a sloop that ‘our sister Jones’ had sent to fetch him to Fonmon, landed at noon near Aberthaw and went on "
   "singing to the castle; in August 1745 he was carried to Fonmon and ‘once more met the church in her house’, and, lame, went "
   "down to the chapel on crutches every evening to preach to the family; on 22 September 1745 he preached at Wenvoe and then "
   "at Fonmon.",
   "Ar 15 Gorffennaf 1741 marchogodd Wesley bum milltir y tu hwnt i Wenfô i Gastell Ffwl-y-mwn; derbyniodd Mr Jones, a anfonasai "
   "amdano, ef yn gwrtais iawn, ymddiheurodd am y cwestiynau a ofynnodd iddo fel ynad, ai Pabydd ydoedd ac ai aelod o Eglwys "
   "Loegr, a fodlonwyd yn llwyr, a chanfod iddynt fod yn yr un coleg yr un pryd; wedi cinio gofynnodd i weinidog Porthceri roi "
   "benthyg ei bulpud i Wesley, a phregethodd yntau yno ar ‘Felly y carodd Duw y byd’; ym Medi 1741 marchogodd heibio i Wenfô i "
   "Ffwl-y-mwn a ‘llawenhau gyda’r teulu ffydd hwnnw’, cyrchu’r seiat fechan o Aberddawan a dychwelyd dan ganu i’r castell, "
   "pregethu yn Ffwl-y-mwn ddydd Sul 13 Medi wedi Caerdydd, Gwenfô a Phorthceri, a chadw gwylnos yno ar yr 16eg, gan ganu a "
   "llawenhau tan ddau o’r gloch y bore; ar 14 Medi marchogodd ymlaen i wylmabsant yn Ninas Powys, un o’r mwyaf yn y wlad gynt, "
   "a oedd wedi crebachu i ddim bron, a phregethu yno; ar 11 Awst 1744 hwyliodd am chwech mewn slŵp a anfonasai ‘ein chwaer Jones’ i’w gyrchu "
   "i Ffwl-y-mwn, glanio ganol dydd ger Aberddawan a mynd ymlaen dan ganu i’r castell; yn Awst 1745 cariwyd ef i Ffwl-y-mwn a "
   "‘chyfarfod unwaith eto â’r eglwys yn ei thŷ hi’, ac, yn gloff, aeth i lawr i’r capel ar faglau bob nos i bregethu i’r teulu; "
   "ar 22 Medi 1745 pregethodd yng Ngwenfô ac yna yn Ffwl-y-mwn.",
   _AO + "journaletctowhi00weslgoog")

# ---------- Craig Ruperra ----------
_s("cb19-cadw-ruperra-motte", "Cadw, Ruperra Hillfort and Motte", "Cadw, Bryngaer a Mwnt Rhiwperra",
   "Scheduled Monuments – Full Report: Ruperra Hillfort and Motte", *_CADW,
   "Designated 3 December 1997, community of Rudry, Caerphilly; the remains of a medieval castle motte sitting within a much "
   "earlier Iron Age hillfort (about 800 BC to AD 74), on top of the Coed Craig Ruperra ridge, with commanding views; the "
   "hillfort has a steep scarp to the south and multivallate defences on the north slope and at either end; the motte is at "
   "the highest point of the ridge, 6 m high and 12 m across at the top; a dry-stone revetted ramp curves up its west side, "
   "and the top is perfectly level with a low parapet wall round it; these belong to the later re-use of the motte as the site "
   "of a two-storey summerhouse for Ruperra Castle in the 18th century; some cobbled paving and building foundations are "
   "visible; of national importance as a multi-period defensive site, with well-preserved remains of a hillfort, a motte and "
   "18th-century garden features, and considerable archaeological potential.",
   "Dynodwyd 3 Rhagfyr 1997, cymuned Rhydri, Caerffili; olion mwnt castell canoloesol o fewn bryngaer o Oes yr Haearn sy’n llawer "
   "hŷn (tua 800 CC hyd 74 OC), ar ben crib Coed Craig Rhiwperra, â golygfeydd eang; mae gan y fryngaer lethr serth i’r de ac "
   "amddiffynfeydd aml-glawdd ar y llethr gogleddol ac ym mhob pen; saif y mwnt ar bwynt uchaf y grib, 6 m o uchder a 12 m ar "
   "draws ar ei ben; mae ramp â wal gerrig sych yn crymu i fyny ei ochr orllewinol, ac mae’r copa’n berffaith wastad â mur "
   "parapet isel o’i amgylch; perthyn y rhain i ailddefnyddio’r mwnt yn safle tŷ haf deulawr i Gastell Rhiwperra yn y 18fed "
   "ganrif; mae peth palmant cobls a sylfeini adeiladau i’w gweld; o bwys cenedlaethol fel safle amddiffynnol o sawl cyfnod, "
   "gydag olion bryngaer, mwnt a nodweddion gardd o’r 18fed ganrif mewn cyflwr da, a photensial archaeolegol sylweddol.",
   _SAM + "1488")
_s("cb19-clark-ruperra", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, p. 112: the castles round Newport", *_CLARK,
   "Upon the Ebbw, west of Newport, stood the small castles of Greenfield and Rogeston, and at Castleton is a mound said once "
   "to have had masonry; ‘On the hill above Ruperra is a very large and very perfect moated mound, but without any trace or "
   "tradition of masonry’; beyond the Rhymney in Glamorgan the protection of the Norman valleys of the Wye and Usk ceased, and "
   "the hill country of Glamorgan held a native population ever ready to help their countrymen, who often invaded the lordship "
   "from the north-west; the Norman settlers all lived in the open, fertile strip, six to twelve miles wide, between the mountains and the sea, where their castles stand so close together as to raise the question how the people lived.",
   "Ar afon Ebwy, i’r gorllewin o Gasnewydd, safai cestyll bychain Greenfield a Rogeston, ac yng Nghas-bach mae twmpath y dywedir "
   "iddo unwaith fod â gwaith maen; ‘On the hill above Ruperra is a very large and very perfect moated mound, but without any "
   "trace or tradition of masonry’; y tu hwnt i afon Rhymni ym Morgannwg darfu gwarchodaeth dyffrynnoedd Normanaidd Gwy ac Wysg, "
   "ac roedd gwlad fryniog Morgannwg yn dal trigolion brodorol a oedd bob amser yn barod i helpu eu cydwladwyr, a ymosodai’n aml "
   "ar yr arglwyddiaeth o’r gogledd-orllewin; trigai’r gwladychwyr Normanaidd i gyd yn y llain agored, ffrwythlon rhwng y "
   "mynyddoedd a’r môr, rhwng chwech a deuddeg milltir o led, lle mae eu cestyll mor agos at ei gilydd nes codi’r cwestiwn sut yr oedd y bobl yn byw.",
   _AO + "mediaevalmilitar01claruoft")
_s("cb19-lewis-rudry", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Ruddry (Yr-Yw-Dre)", *_LEWIS,
   "A parish in the hundred of Caerphilly, 8 miles north by east of Cardiff, with 328 people; named from the many yew trees "
   "near the village; in a mountain valley in the east of the county, 2,040 acres, much of it unenclosed; the river Rhymney "
   "forms its eastern boundary, and from the higher ground are views over part of Monmouthshire; lead ore was found in the "
   "white limestone and a company formed in 1840 to work it, which gave up; much lime is burnt and coal raised for the "
   "neighbourhood; the church is dedicated to St James.",
   "Plwyf yng nghantref Caerffili, 8 milltir i’r gogledd wrth ddwyrain o Gaerdydd, â 328 o bobl; wedi’i enwi ar ôl yr ywennod "
   "niferus ger y pentref; mewn dyffryn mynyddig yn nwyrain y sir, 2,040 erw, llawer ohono heb ei gau; afon Rhymni yw ei ffin "
   "ddwyreiniol, ac o’r tir uwch mae golygfeydd dros ran o Sir Fynwy; cafwyd mwyn plwm yn y galchfaen wen a ffurfiwyd cwmni yn "
   "1840 i’w gloddio, a roes y gorau iddi; llosgir llawer o galch a chodir glo i’r gymdogaeth; cysegrwyd yr eglwys i Sant Iago.",
   _BHO + "pp356-368")


# =====================================================================================================================
LONG["dyserth-castle"] = dict(
    en=[
        "Dyserth Castle stood on a towering limestone rock above the village of Dyserth, looking west over the lower Clwyd towards the sea. Henry III began it in 1241 to hold the Perfeddwlad, the Middle Country between the Conwy and the Dee, and for twenty-two years it was one of the two royal strongholds of the north. Then, in the summer of 1263, Llywelyn ap Gruffudd took it by storm and threw it down so thoroughly that it was never built again.[[cite:cb19-cadw-dyserth,b3g-lloyd-1263]] Little stands today, for quarrying in the First World War carried away most of the rock on which its inner ward stood. Yet the chronicles, the old travellers and the ground itself still tell its story.[[cite:cb19-cadw-dyserth]]",
        "|| Stands | On a limestone rock about half a mile from Dyserth village[[cite:t3d-lewis-dyserth]]",
        "|| Built | From 1241, by order of Henry III[[cite:rh-lloyd2-1241,cr-brut-1241]]",
        "|| Taken | By Llywelyn ap Gruffudd on 4 August 1263, after a siege from about 1 July[[cite:b3g-lloyd-1263]]",
        "|| Old names | Castell y Garreg, Carreg Faelan, Caer Faelan, Dincolin, Castellum de Rupe[[cite:cb19-lloyd-diserth,b3g-brut-1263]]",
        "|| Protected | A scheduled monument[[cite:cb19-cadw-dyserth]]",
        "## A Rock Above the Church",
        "The rock rises sharply over the church of Dyserth, which sits in a hollow beneath rough crags, shaded by great yews.[[cite:cb19-pennant-dyserth]] Thomas Pennant came this way in the 1770s and found the road extremely pleasant, running at the foot of hills rich in lead ore, with the white rock standing out on the left. Here, he noted, the Vale of Clwyd begins, and the line of hills that bounds it on the east comes to an end.[[cite:cb19-pennant-dyserth]] A stream fed from Ffynnon Asaph, St Asaph’s Well in the parish of Cwm, once fell in a waterfall into an ivy-dark hollow below the church.[[cite:cb19-pennant-dyserth,t3d-lewis-dyserth]] From the top of the rock the eye runs over the Irish Sea and the whole Vale of Clwyd.[[cite:t3d-lewis-dyserth]]",
        "Pennant could not trace who first fortified the rock. He believed it had been a Welsh stronghold, the last in a chain of posts that ran along the Clwydian hills, with Moel Hiraddug, a hillfort with a great rampart of loose stones, standing next to it to the south.[[cite:cb19-pennant-dyserth]] The name of the place is old too. In the early days of the saints many a monastic ‘diserth’, from the Latin desertum, a hermit’s retreat, arose in what was then lonely forest, and this one was known as Y Ddiserth yn Nhegeingl, the Diserth in Tegeingl.[[cite:cb19-lloyd-desert]]",
        "The church below the rock has its own memorials of old Dyserth. Samuel Lewis noted gravestones said to be those of Knights Templars, and in the churchyard, among fine yews, two tombstones each carved with a bow, and an ancient pillar from which, it is said, the early princes gave judgement.[[cite:t3d-lewis-dyserth]] Nearby the archdeacons of St Asaph had an old house, rebuilt in 1799 as the parsonage, and the road from Holywell to Rhuddlan ran through the village.[[cite:t3d-lewis-dyserth]]",
        "-> town-dyserth.html | The village of Dyserth",
        "## Many Names for One Rock",
        "The rock has carried more names than most castles. The Welsh annals call the site ‘forti rupe iuxta disserth’, a strong rock beside Diserth, and Brut y Tywysogion calls the castle ‘castell y garrec yn ymyl y Disserth’, the castle of the rock beside Diserth.[[cite:cb19-lloyd-diserth]] For a while the king’s own clerks wrote of it simply as Castellum de Rupe, the castle of the rock.[[cite:cb19-lloyd-diserth]] Older still were the names of the rock itself, Dincolin and Carreg Faelan, and when the Brut tells of the castle’s fall it calls it Caer Faelan.[[cite:cb19-lloyd-diserth,b3g-brut-1263]] Pennant knew the place as Din-colyn and Castell y Ffailon.[[cite:cb19-pennant-dyserth]] J. E. Lloyd called it the rock of Maelan above the church of Diserth.[[cite:cb17-lloyd-1241]]",
        "## Henry III Comes to Tegeingl",
        "The castle was born of a war over Gwynedd. Llywelyn the Great had died in 1240, and his son Dafydd ap Llywelyn now held the north. In August 1241 Henry III moved out from Chester, invaded Tegeingl and by the end of the month was at Rhuddlan.[[cite:cb17-lloyd-1241]] That summer was one of great drought. The marshes dried up and the king’s troops crossed the great marsh of Rhuddlan so easily that Dafydd was in danger of being cut off from Eryri, and on 29 August he made terms with the king at Gwern Eigron on the Elwy.[[cite:rh-lloyd2-1241]]",
        "Brut y Tywysogion tells the same year in a few plain words. The king gathered an army to subdue the princes of Wales, fortified the castle of Diserth, took hostages from Dafydd and summoned him to London before the council, and Dafydd was to bring with him his brother Gruffudd and the other prisoners.[[cite:cr-brut-1241]] Lloyd wrote that a new castle, ‘to take the place of Rhuddlan’, was built by the king’s orders on the rock above the church of Diserth.[[cite:cb17-lloyd-1241]] It was the ‘new place’ near Rhuddlan named in a royal letter of 3 September 1241.[[cite:cb19-lloyd-diserth]] Cadw records that the work began only after a false start on Graig Fawr nearby.[[cite:cb19-cadw-dyserth]]",
        "The hostages and the summons were the king’s way of holding Gwynedd by the throat, and the castle on the rock was the hand that held it. Gruffudd, Dafydd’s brother, was handed over and taken to London. In 1244 he tried to escape from the Tower of London by a rope, which broke. In 1248 the abbots of Strata Florida and Aberconwy brought his body home from London to be buried at Aberconwy.[[cite:cr-brut-1241]]",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn",
        "-> place-rhuddlan.html | Rhuddlan Castle, close by",
        "## The Castle on the Rock",
        "The builders made the most of the rock. Its sides were cut steep to make the climb harder, and below the top was a square outwork with ditches cut partly through the solid limestone.[[cite:cb19-pennant-dyserth]] The inner ward sat at the highest point, small and irregular in shape. A rectangular outer ward on lower ground blocked the approach from the east, and a smaller outwork shaped like a crescent guarded the west. On the other sides the slopes fell away so sharply that no wall was needed.[[cite:cb19-cadw-dyserth]]",
        "Inside the inner ward stood an unusual gatehouse facing west, with what seem to have been one round and one many-sided tower beside it. Two large many-sided towers faced north, across from a range of rooms that was probably the hall and the private chambers. Slighter outworks and buildings stood to the west and south.[[cite:cb19-cadw-dyserth]] Building work is recorded into the 1250s.[[cite:cb19-cadw-dyserth]] Cadw counts Dyserth, with the rebuilding of Deganwy some 15 miles to the west, as one of just two new castles that Henry III began in Wales, and a forerunner of the great castles of his son Edward I.[[cite:cb19-cadw-dyserth]]",
        "## The Constable Who Lost an Eye",
        "In a field a little to the south of the castle stood a ruin called Siambr Wen, the White Chamber, and near it another called Eglwys Wen.[[cite:cb19-pennant-dyserth,t3d-lewis-dyserth]] It is told that Siambr Wen was the home of Sir Robert Pounderling, once constable of the castle, a knight both brave and wise. In the rough sport of a tournament a gentleman of Wales struck out one of his eyes. Later, when the two met at the English court, Sir Robert was urged to challenge the Welshman again to feats of arms. He declined, saying that he did not intend the Welshman should beat out his other eye.[[cite:cb19-pennant-dyserth]]",
        "## Seven Years an Island",
        "The castle had stood only four years when war came to its gates. Before June 1245 Dafydd ap Llywelyn was in the field, stirring up war through the length and breadth of Wales. There were raids by night on English land, and Dyserth was almost cut off from its base at Chester.[[cite:cb19-lloyd-diserth]] The danger to the castle led Henry III to plan a new campaign. He reached Chester on 13 August 1245 and pitched his camp on the banks of the Conwy on the 26th, where he set about fortifying Deganwy.[[cite:cb19-lloyd-diserth]] From then on he held the Middle Country by its two strong castles, Dyserth and Deganwy.[[cite:cb19-lloyd-diserth]]",
        "In 1254 Henry gave his son Edward Ireland, Gascony, Cheshire and Wales, and Wales took in the Middle Country with Dyserth and Deganwy.[[cite:cb03-lloyd-1254]] Edward came from Chester to see his two castles in the summer of 1256. Soon afterwards the men of the Four Cantrefs, weary of the exactions of his officer Geoffrey Langley, rose and called the prince of Gwynedd to their aid.[[cite:b3g-lloyd-1256]] Llywelyn ap Gruffudd crossed the Conwy about 1 November and within one week had extended Gwynedd to its old bounds. Dyserth and Deganwy were left islanded in what was now purely Welsh country, and he carried his arms almost to the gates of Chester.[[cite:rh-lloyd2-1256,b3g-lloyd-1256]]",
        "By then a new leader had risen in Gwynedd. In the summer of 1255 Llywelyn ap Gruffudd met the armies of his brothers Owain and Dafydd at Bryn Derwin, in the mountain pass from Arfon to Eifionydd, and in one hour defeated them. For the next twenty-six years, Lloyd wrote, the story of Wales centres on him, the foremost of the princes of Wales.[[cite:b3g-lloyd-1255]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> battle-the-perfeddwlad-won-back.html | The Perfeddwlad won back, 1256",
        "The next summer the king came again. On 19 August 1257 Henry set out from Chester with a great host and, helped by ships from the Cinque Ports, raised the siege of Dyserth and of Deganwy. He went no further. After waiting in vain for help from Ireland he drew back to Chester, with Llywelyn hanging on the skirts of his army. It was the king’s last invasion of Wales, and the most unprofitable.[[cite:cb19-lloyd-diserth]] In 1258 the abbot of Aberconwy won a truce of thirteen months for his prince. Llywelyn kept all his conquests, and the king was allowed only to send food to the hard-pressed castles of Dyserth and Deganwy.[[cite:cb19-lloyd-diserth]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau, 1257",
        "## Llywelyn Takes the Rock, 1263",
        "In April 1263 Edward led a force into North Wales, but he could do no more than bring brief relief to the two garrisons.[[cite:b3g-lloyd-1263]] That summer the barons of England rose against the king, and the Brut says that they rose together with the Welsh.[[cite:b3g-brut-1263]] About 1 July, with the goodwill of the barons, the prince of Wales laid siege to Dyserth, helped by Gruffudd ap Madog of northern Powys.[[cite:b3g-lloyd-1263,db2-lloyd-gruffudd]] The Chester annals say the siege was undertaken ‘de mandato baronum’, at the barons’ command.[[cite:t3pa-lloyd-1263]] On 4 August Llywelyn took the castle by storm and utterly destroyed it, closing its short history of twenty-two years.[[cite:b3g-lloyd-1263]]",
        "The Brut remembers that spring too. Edward, it says, went through Gwynedd burning some of the towns, and then went back to England.[[cite:b3g-brut-1263]] His raid changed nothing. The two castles were still islands, and the prince now had friends in England as well as at home.[[cite:b3g-lloyd-1263]]",
        "The Brut gives the deed in its own words: Llywelyn destroyed the castles that were in Gwynedd in his territory, namely Degannwy and Caer Faelan.[[cite:b3g-brut-1263]] The work was done with a will. Pennant saw that the castle’s fragments were not brought down by time, for they lay in vast masses, overthrown by mining beneath the walls.[[cite:cb19-pennant-dyserth]] It was at a siege of this place that Einion, son of Rhirid Flaidd, was slain, and a cross called Croes Einion was raised where he fell. Its carved shaft was later built into a stile of the churchyard.[[cite:cb19-pennant-dyserth,t3d-lewis-dyserth]]",
        "Deganwy held out a little longer. On 28 September its garrison, worn down by hunger, threw open the gates, and, in Lloyd’s words, not a foot of land remained to Edward any longer in North Wales.[[cite:b3g-lloyd-1263]] Four years later, at the ford of Montgomery, the crown acknowledged Llywelyn as Prince of Wales, and the Four Cantrefs of the Perfeddwlad were given up to him.[[cite:g05-lloyd-1267]]",
        "-> battle-degannwy-and-diserth-taken.html | Degannwy and Diserth taken, 1263",
        "-> battle-the-fall-of-degannwy.html | The fall of Degannwy",
        "-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267",
        "## After the Castle",
        "The castle was never raised again. When G. T. Clark listed the castles that once stood beyond the estuary of the Dee in advance of Chester, Hawarden, Ewloe, Halkyn, Flint, Dyserth, Rhuddlan and Deganwy, he found most of them mere ruins.[[cite:cb09-clark-hawarden]] By the time of Samuel Lewis, in 1849, only a few remains crowned the rock.[[cite:t3d-lewis-dyserth]] Lead now mattered more than war. The Talargoch mine yielded nearly a thousand tons of ore in 1847, carried to Rhuddlan to be shipped, and the turning of the stream to the mines had almost destroyed the waterfall by the church.[[cite:t3d-lewis-dyserth]]",
        "The greatest loss came in the twentieth century. During the First World War quarrying destroyed most of the inner ward and the rock beneath it. Its layout is known only from a survey published in 1912.[[cite:cb19-cadw-dyserth]]",
        "## Dyserth Castle Today",
        "What survives is the outer ward, a stony bank and a ditch cut into the rock on the north and east sides, crossed today by a causeway. A tennis court now lies inside it. Pieces of well-mortared limestone masonry lie round the foot of the hill, but no wall still stands.[[cite:cb19-cadw-dyserth]] The tip of the crescent-shaped outwork on the west remains, with its rock-cut defences, and the lowest parts of a square tower and a curtain wall shown on early plans may lie buried there.[[cite:cb19-cadw-dyserth]]",
        "Cadw holds the remains to be of national importance: a royal castle of a short and closely recorded life, likely to keep buried walls, floors and objects that could tell much more about how it was built and lived in.[[cite:cb19-cadw-dyserth]] The view from the rock is still the one that made it worth fighting for, over the Irish Sea and up the Vale of Clwyd, the land that Llywelyn ap Gruffudd won back for Gwynedd.[[cite:t3d-lewis-dyserth,rh-lloyd2-1256]]",
        "-> place-deganwy.html | Deganwy, its twin castle",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn, Dafydd’s brother",
    ],
    cy=[
        "Safai Castell Diserth ar graig galchfaen uchel uwchben pentref Diserth, yn edrych tua’r gorllewin dros Glwyd isaf at y môr. Dechreuodd Harri III ef yn 1241 i ddal y Berfeddwlad, y wlad rhwng Conwy a Dyfrdwy, ac am ddwy flynedd ar hugain roedd yn un o ddau gadarnle’r brenin yn y gogledd. Yna, yn haf 1263, cipiodd Llywelyn ap Gruffudd ef drwy ymosodiad a’i fwrw i lawr mor drwyadl fel na chodwyd ef byth eto.[[cite:cb19-cadw-dyserth,b3g-lloyd-1263]] Ychydig sy’n sefyll heddiw, oherwydd cariodd chwarela yn y Rhyfel Byd Cyntaf y rhan fwyaf o’r graig lle safai’r beili mewnol. Eto mae’r croniclau, yr hen deithwyr a’r tir ei hun yn dal i adrodd ei hanes.[[cite:cb19-cadw-dyserth]]",
        "|| Saif | Ar graig galchfaen tua hanner milltir o bentref Diserth[[cite:t3d-lewis-dyserth]]",
        "|| Codwyd | O 1241, ar orchymyn Harri III[[cite:rh-lloyd2-1241,cr-brut-1241]]",
        "|| Cipiwyd | Gan Lywelyn ap Gruffudd ar 4 Awst 1263, wedi gwarchae o tua 1 Gorffennaf[[cite:b3g-lloyd-1263]]",
        "|| Hen enwau | Castell y Garreg, Carreg Faelan, Caer Faelan, Dincolin, Castellum de Rupe[[cite:cb19-lloyd-diserth,b3g-brut-1263]]",
        "|| Gwarchodir | Heneb gofrestredig[[cite:cb19-cadw-dyserth]]",
        "## Craig uwchben yr Eglwys",
        "Cyfyd y graig yn serth uwchben eglwys Diserth, sydd mewn pant dan greigiau garw, yng nghysgod ywen fawr.[[cite:cb19-pennant-dyserth]] Daeth Thomas Pennant y ffordd hon yn y 1770au a chael y ffordd yn hyfryd dros ben, yn rhedeg wrth droed bryniau cyfoethog mewn mwyn plwm, a’r graig wen yn amlwg ar y chwith. Yma, meddai, mae Dyffryn Clwyd yn dechrau, ac mae’r gadwyn o fryniau sy’n ei ffinio i’r dwyrain yn darfod.[[cite:cb19-pennant-dyserth]] Bu nant o Ffynnon Asaph ym mhlwyf Cwm unwaith yn disgyn yn rhaeadr i bant tywyll gan eiddew islaw’r eglwys.[[cite:cb19-pennant-dyserth,t3d-lewis-dyserth]] O ben y graig mae’r llygad yn rhedeg dros Fôr Iwerddon a holl Ddyffryn Clwyd.[[cite:t3d-lewis-dyserth]]",
        "Ni allai Pennant olrhain pwy a gadarnhaodd y graig gyntaf. Credai mai cadarnle Cymreig ydoedd, yr olaf mewn cadwyn o amddiffynfeydd ar hyd bryniau Clwyd, a Moel Hiraddug, bryngaer â rhagfur mawr o gerrig rhydd, yn sefyll nesaf ati i’r de.[[cite:cb19-pennant-dyserth]] Mae enw’r lle yn hen hefyd. Yn oes gynnar y saint cododd llawer ‘diserth’ mynachaidd, o’r Lladin desertum, encil meudwy, yn yr hyn a oedd bryd hynny’n goedwig unig, a gelwid hon yn Y Ddiserth yn Nhegeingl.[[cite:cb19-lloyd-desert]]",
        "Mae gan yr eglwys dan y graig ei choffadwriaethau ei hun am hen Ddiserth. Nododd Samuel Lewis gerrig beddau y dywedid eu bod yn eiddo i Farchogion y Deml, ac yn y fynwent, ymhlith yr ywennod hardd, ddwy garreg fedd â bwa wedi’i gerfio ar bob un, a hen biler y dywedir i’r tywysogion cynnar roi barn oddi arno.[[cite:t3d-lewis-dyserth]] Gerllaw roedd gan archddiaconiaid Llanelwy hen dŷ, a ailgodwyd yn 1799 yn bersondy, a rhedai’r ffordd o Dreffynnon i Ruddlan drwy’r pentref.[[cite:t3d-lewis-dyserth]]",
        "-> town-dyserth.html | Pentref Diserth",
        "## Llawer Enw ar Un Graig",
        "Bu mwy o enwau ar y graig nag ar y rhan fwyaf o gestyll. Geilw’r annalau Cymreig y safle yn ‘forti rupe iuxta disserth’, craig gref ger Diserth, a geilw Brut y Tywysogion y castell yn ‘castell y garrec yn ymyl y Disserth’.[[cite:cb19-lloyd-diserth]] Am dro ysgrifennai clercod y brenin ei hun amdano’n syml fel Castellum de Rupe, castell y graig.[[cite:cb19-lloyd-diserth]] Hŷn eto oedd enwau’r graig ei hun, Dincolin a Charreg Faelan, a phan adrodda’r Brut gwymp y castell, Caer Faelan yw’r enw arno.[[cite:cb19-lloyd-diserth,b3g-brut-1263]] Din-colyn a Chastell y Ffailon oedd y lle i Pennant.[[cite:cb19-pennant-dyserth]] Craig Maelan uwchben eglwys Diserth oedd hi i J. E. Lloyd.[[cite:cb17-lloyd-1241]]",
        "## Harri III yn Dod i Degeingl",
        "Ganed y castell o ryfel dros Wynedd. Roedd Llywelyn Fawr wedi marw yn 1240, a’i fab Dafydd ap Llywelyn bellach yn dal y gogledd. Ym mis Awst 1241 symudodd Harri III allan o Gaer, goresgyn Tegeingl ac erbyn diwedd y mis roedd yn Rhuddlan.[[cite:cb17-lloyd-1241]] Haf o sychder mawr oedd hwnnw. Sychodd y corsydd a chroesodd milwyr y brenin gors fawr Rhuddlan mor rhwydd nes bod Dafydd mewn perygl o gael ei dorri oddi wrth Eryri, ac ar 29 Awst gwnaeth delerau â’r brenin yng Ngwern Eigron ar lan Elwy.[[cite:rh-lloyd2-1241]]",
        "Mae Brut y Tywysogion yn adrodd yr un flwyddyn mewn ychydig eiriau plaen. Casglodd y brenin lu i ddarostwng tywysogion Cymru, cadarnhaodd gastell Diserth, cymerodd wystlon gan Ddafydd a’i wysio i Lundain gerbron y cyngor, ac roedd Dafydd i ddod â’i frawd Gruffudd a’r carcharorion eraill gydag ef.[[cite:cr-brut-1241]] Ysgrifennodd Lloyd i gastell newydd, ‘yn lle Rhuddlan’, gael ei godi ar orchymyn y brenin ar y graig uwchben eglwys Diserth.[[cite:cb17-lloyd-1241]] Hwn oedd y ‘lle newydd’ ger Rhuddlan a enwir mewn llythyr brenhinol ar 3 Medi 1241.[[cite:cb19-lloyd-diserth]] Mae Cadw yn cofnodi mai dim ond wedi cychwyn ofer ar y Graig Fawr gerllaw y dechreuodd y gwaith.[[cite:cb19-cadw-dyserth]]",
        "Y gwystlon a’r wŷs oedd ffordd y brenin o ddal Gwynedd gerfydd ei gwddf, a’r castell ar y graig oedd y llaw a’i daliai. Rhoddwyd Gruffudd, brawd Dafydd, i fyny a’i ddwyn i Lundain. Yn 1244 ceisiodd ddianc o Dŵr Llundain ar raff, a dorrodd. Yn 1248 daeth abadau Ystrad Fflur ac Aberconwy â’i gorff adref o Lundain i’w gladdu yn Aberconwy.[[cite:cr-brut-1241]]",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn",
        "-> place-rhuddlan.html | Castell Rhuddlan, gerllaw",
        "## Y Castell ar y Graig",
        "Gwnaeth yr adeiladwyr y gorau o’r graig. Torrwyd ei hochrau’n serth i wneud y dringo’n anos, ac islaw’r copa roedd gwaith allanol sgwâr â ffosydd wedi’u torri’n rhannol drwy’r galchfaen solet.[[cite:cb19-pennant-dyserth]] Safai’r beili mewnol ar y pwynt uchaf, yn fach ac yn afreolaidd ei siâp. Caeai beili allanol petryal ar dir is y ffordd o’r dwyrain, ac roedd gwaith allanol llai ar ffurf cilgant yn gwarchod y gorllewin. Ar yr ochrau eraill disgynnai’r llethrau mor serth fel nad oedd angen mur.[[cite:cb19-cadw-dyserth]]",
        "O fewn y beili mewnol safai porthdy anarferol yn wynebu’r gorllewin, ac wrth ei ochr, yn ôl pob golwg, un tŵr crwn ac un amlochrog. Wynebai dau dŵr amlochrog mawr tua’r gogledd, gyferbyn â rhes o ystafelloedd a oedd yn neuadd a siamberi preifat yn ôl pob tebyg. Safai gweithfeydd allanol ac adeiladau ysgafnach i’r gorllewin a’r de.[[cite:cb19-cadw-dyserth]] Cofnodir gwaith adeiladu hyd y 1250au.[[cite:cb19-cadw-dyserth]] Mae Cadw yn cyfrif Diserth, gydag ailgodi Degannwy tua 15 milltir i’r gorllewin, yn un o ddim ond dau gastell newydd a ddechreuodd Harri III yng Nghymru, ac yn rhagflaenydd cestyll mawr ei fab Edward I.[[cite:cb19-cadw-dyserth]]",
        "## Y Cwnstabl a Gollodd Lygad",
        "Mewn cae ychydig i’r de o’r castell safai adfail o’r enw Siambr Wen, ac un arall gerllaw o’r enw Eglwys Wen.[[cite:cb19-pennant-dyserth,t3d-lewis-dyserth]] Dywedir mai Siambr Wen oedd cartref Syr Robert Pounderling, cwnstabl y castell un tro, marchog dewr a doeth. Yng nghampau garw twrnamaint trawodd gŵr bonheddig o Gymru un o’i lygaid allan. Yn ddiweddarach, pan gyfarfu’r ddau yn llys Lloegr, anogwyd Syr Robert i herio’r Cymro eto i gampau arfau. Gwrthododd, gan ddweud nad oedd am i’r Cymro fwrw ei lygad arall allan.[[cite:cb19-pennant-dyserth]]",
        "## Saith Mlynedd yn Ynys",
        "Nid oedd y castell wedi sefyll ond pedair blynedd pan ddaeth rhyfel at ei byrth. Cyn Mehefin 1245 roedd Dafydd ap Llywelyn yn y maes, yn codi rhyfel ar hyd a lled Cymru. Bu cyrchoedd nos ar dir y Saeson, a bu bron i Ddiserth gael ei thorri oddi wrth ei chanolfan yng Nghaer.[[cite:cb19-lloyd-diserth]] Arweiniodd y perygl i’r castell Harri III i drefnu ymgyrch newydd. Cyrhaeddodd Gaer ar 13 Awst 1245 a chodi ei wersyll ar lan Conwy ar y 26ain, lle aeth ati i gadarnhau Degannwy.[[cite:cb19-lloyd-diserth]] O hynny ymlaen daliai’r Berfeddwlad drwy ei dau gastell cryf, Diserth a Degannwy.[[cite:cb19-lloyd-diserth]]",
        "Yn 1254 rhoddodd Harri i’w fab Edward Iwerddon, Gasgwyn, Swydd Gaer a Chymru, ac roedd Cymru’n cynnwys y Berfeddwlad gyda Diserth a Degannwy.[[cite:cb03-lloyd-1254]] Daeth Edward o Gaer i weld ei ddau gastell yn haf 1256. Yn fuan wedyn cododd gwŷr y Pedwar Cantref, wedi blino ar drethi ei swyddog Geoffrey Langley, a galw tywysog Gwynedd i’w cynorthwyo.[[cite:b3g-lloyd-1256]] Croesodd Llywelyn ap Gruffudd Gonwy tua 1 Tachwedd ac o fewn wythnos roedd wedi estyn Gwynedd hyd ei hen ffiniau. Gadawyd Diserth a Degannwy fel ynysoedd yn yr hyn a oedd bellach yn wlad gwbl Gymreig, ac aeth ag arfau bron at byrth Caer.[[cite:rh-lloyd2-1256,b3g-lloyd-1256]]",
        "Erbyn hynny roedd arweinydd newydd wedi codi yng Ngwynedd. Yn haf 1255 cyfarfu Llywelyn ap Gruffudd â byddinoedd ei frodyr Owain a Dafydd ym Mryn Derwin, yn y bwlch mynydd o Arfon i Eifionydd, a’u trechu mewn awr. Am y chwe blynedd ar hugain nesaf, meddai Lloyd, mae hanes Cymru’n troi o’i gwmpas ef, y pennaf o dywysogion Cymru.[[cite:b3g-lloyd-1255]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> battle-the-perfeddwlad-won-back.html | Adennill y Berfeddwlad, 1256",
        "Yr haf wedyn daeth y brenin eto. Ar 19 Awst 1257 cychwynnodd Harri o Gaer gyda llu mawr ac, â chymorth llongau’r Cinque Ports, cododd y gwarchae ar Ddiserth a Degannwy. Nid aeth ymhellach. Wedi aros yn ofer am gymorth o Iwerddon ciliodd i Gaer, a Llywelyn wrth gwt ei fyddin. Dyna ymgyrch olaf y brenin i Gymru, a’r fwyaf ofer.[[cite:cb19-lloyd-diserth]] Yn 1258 enillodd abad Aberconwy gadoediad o dri mis ar ddeg i’w dywysog. Cadwodd Llywelyn ei holl goncwestau, a dim ond danfon bwyd i gestyll Diserth a Degannwy dan warchae a ganiatawyd i’r brenin.[[cite:cb19-lloyd-diserth]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau, 1257",
        "## Llywelyn yn Cipio’r Graig, 1263",
        "Ym mis Ebrill 1263 arweiniodd Edward lu i Ogledd Cymru, ond ni allai wneud mwy na rhoi ymwared byr i’r ddau warchodlu.[[cite:b3g-lloyd-1263]] Yr haf hwnnw cododd barwniaid Lloegr yn erbyn y brenin, a dywed y Brut iddynt godi ynghyd â’r Cymry.[[cite:b3g-brut-1263]] Tua 1 Gorffennaf, gydag ewyllys da’r barwniaid, gwarchaeodd tywysog Cymru ar Ddiserth, gyda chymorth Gruffudd ap Madog o ogledd Powys.[[cite:b3g-lloyd-1263,db2-lloyd-gruffudd]] Dywed annalau Caer i’r gwarchae gael ei gynnal ‘de mandato baronum’, ar orchymyn y barwniaid.[[cite:t3pa-lloyd-1263]] Ar 4 Awst cipiodd Llywelyn y castell drwy ymosodiad a’i ddinistrio’n llwyr, gan gau ei hanes byr o ddwy flynedd ar hugain.[[cite:b3g-lloyd-1263]]",
        "Mae’r Brut yn cofio’r gwanwyn hwnnw hefyd. Aeth Edward, meddai, drwy Wynedd gan losgi rhai o’r trefi, ac yna dychwelyd i Loegr.[[cite:b3g-brut-1263]] Ni newidiodd ei gyrch ddim. Ynysoedd oedd y ddau gastell o hyd, ac roedd gan y tywysog bellach gyfeillion yn Lloegr yn ogystal ag yn ei wlad ei hun.[[cite:b3g-lloyd-1263]]",
        "Mae’r Brut yn rhoi’r weithred yn ei eiriau ei hun: dinistriodd Llywelyn y cestyll a oedd yng Ngwynedd yn ei diriogaeth, sef Degannwy a Chaer Faelan.[[cite:b3g-brut-1263]] Gwnaed y gwaith yn drylwyr. Gwelodd Pennant nad amser a ddygodd ddarnau’r castell i lawr, oherwydd gorweddent yn dalpiau anferth, wedi’u bwrw drwy gloddio dan y muriau.[[cite:cb19-pennant-dyserth]] Mewn gwarchae ar y lle hwn y lladdwyd Einion ap Rhirid Flaidd, a chodwyd croes o’r enw Croes Einion lle syrthiodd. Yn ddiweddarach gosodwyd ei choes gerfiedig yn gamfa i’r fynwent.[[cite:cb19-pennant-dyserth,t3d-lewis-dyserth]]",
        "Daliodd Degannwy allan ychydig yn hwy. Ar 28 Medi agorodd ei gwarchodlu, wedi’i lethu gan newyn, y pyrth, ac, yng ngeiriau Lloyd, nid oedd troedfedd o dir yn aros i Edward mwyach yng Ngogledd Cymru.[[cite:b3g-lloyd-1263]] Bedair blynedd yn ddiweddarach, wrth ryd Trefaldwyn, cydnabu’r goron Lywelyn yn Dywysog Cymru, ac ildiwyd Pedwar Cantref y Berfeddwlad iddo.[[cite:g05-lloyd-1267]]",
        "-> battle-degannwy-and-diserth-taken.html | Cipio Degannwy a Diserth, 1263",
        "-> battle-the-fall-of-degannwy.html | Cwymp Degannwy",
        "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267",
        "## Wedi’r Castell",
        "Ni chodwyd y castell byth eto. Pan restrodd G. T. Clark y cestyll a safai gynt y tu hwnt i aber Dyfrdwy o flaen Caer, Penarlâg, Ewlo, Helygain, y Fflint, Diserth, Rhuddlan a Degannwy, cafodd mai adfeilion yn unig oedd y rhan fwyaf ohonynt.[[cite:cb09-clark-hawarden]] Erbyn dyddiau Samuel Lewis, yn 1849, dim ond ychydig olion a goronai’r graig.[[cite:t3d-lewis-dyserth]] Roedd plwm bellach yn bwysicach na rhyfel. Rhoddodd mwynglawdd Talargoch bron i fil o dunelli o fwyn yn 1847, a gludwyd i Ruddlan i’w gludo ar longau, ac roedd troi’r nant at y mwyngloddiau bron â dinistrio’r rhaeadr ger yr eglwys.[[cite:t3d-lewis-dyserth]]",
        "Daeth y golled fwyaf yn yr ugeinfed ganrif. Yn ystod y Rhyfel Byd Cyntaf dinistriodd chwarela y rhan fwyaf o’r beili mewnol a’r graig oddi tano. Dim ond o arolwg a gyhoeddwyd yn 1912 y gwyddys ei gynllun.[[cite:cb19-cadw-dyserth]]",
        "## Castell Diserth Heddiw",
        "Yr hyn sy’n aros yw’r beili allanol, clawdd caregog a ffos wedi’i thorri yn y graig ar yr ochrau gogleddol a dwyreiniol, a sarn yn ei chroesi heddiw. Mae cwrt tennis y tu mewn iddo bellach. Mae darnau o waith maen calchfaen â morter da o amgylch troed y bryn, ond nid oes mur yn sefyll.[[cite:cb19-cadw-dyserth]] Erys blaen y gwaith allanol ar ffurf cilgant ar y gorllewin, gyda’i amddiffynfeydd wedi’u torri yn y graig, ac efallai fod rhannau isaf tŵr sgwâr a llenfur a ddangosir ar hen gynlluniau wedi’u claddu yno.[[cite:cb19-cadw-dyserth]]",
        "Barn Cadw yw bod yr olion o bwys cenedlaethol: castell brenhinol â bywyd byr wedi’i gofnodi’n fanwl, sy’n debyg o gadw muriau, lloriau a gwrthrychau dan y ddaear a allai ddweud llawer mwy am sut y’i codwyd ac y bu pobl yn byw ynddo.[[cite:cb19-cadw-dyserth]] Yr olygfa o’r graig yw’r un a’i gwnaeth yn werth ymladd drosto o hyd, dros Fôr Iwerddon ac i fyny Dyffryn Clwyd, y wlad a adenillodd Llywelyn ap Gruffudd i Wynedd.[[cite:t3d-lewis-dyserth,rh-lloyd2-1256]]",
        "-> place-deganwy.html | Degannwy, ei efaill",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn, brawd Dafydd",
    ])


LONG["crickhowell-castle"] = dict(
    en=[
        "In the town of Crickhowell, between the High Street and the river Usk, a tall green mound and two broken towers stand in a park. This was the castle of the Turbervilles and the Pauncefotes, lords of Ystrad Yw Isaf, the lower part of the old Welsh land of Ystrad Yw.[[cite:cb19-lloyd-crick,cb19-cadw-crick-sam]] It grew from a mound of earth and timber into a castle of stone, faced the long struggle of the princes, and fell in the war of Owain Glyndŵr, who left it in ruins. It was never repaired.[[cite:cb19-cadw-crick-sam]]",
        "|| Stands | South-east of the High Street, in the recreation ground between Castle Road and Beaufort Street[[cite:cb19-cadw-crick-lb]]",
        "|| Built | As a motte and bailey, probably by the Turbervilles in the 12th century[[cite:cb19-cadw-crick-sam]]",
        "|| Rebuilt | In stone by Sir Grimbald Pauncefote, from about 1272[[cite:cb19-cadw-crick-sam,cb19-cadw-crick-lb]]",
        "|| Also called | Alisby’s Castle, after Gerald Alisby, its governor in the 14th century[[cite:cb19-cadw-crick-lb]]",
        "|| Protected | A scheduled monument and a listed building[[cite:cb19-cadw-crick-lb]]",
        "## Hywel’s Mound",
        "The town takes its name not from the castle but from a far older fortress on the mountain above it. Crug Hywel, Hywel’s mound, crowns a bold knoll about two miles to the north-north-east.[[cite:cb19-lewis-crick]] The antiquary John Leland called it Cragus Hoelinus, an old survey of the manor named it Cae Crugiau, the field of mounds, and the English-speaking people of the town called it the Table Hill. It is an irregular triangle ringed by a rampart of loose stones, sheer towards the vale, with its only way in from the north along a narrow path called Cefnffordd, the ridgeway. A spur above it bears the name Disgwylfa, the look-out, and on the summit is a beacon cairn.[[cite:cb19-lewis-crick]]",
        "This was hill country made for watching and holding. G. T. Clark, the great student of castles, wrote that over all the land of the upper Usk there was scarcely a hill-top or point of vantage without some defensive earthwork on it.[[cite:cb19-clark-crick]] The castle in the valley below was simply the newest of them.",
        "-> town-crickhowell.html | The town of Crickhowell",
        "## The Normans in Ystrad Yw",
        "In the reign of William II, Bernard de Neufmarché took the kingdom of Brycheiniog from Bleddyn ap Maenyrch and shared its lands among the knights who had come with him.[[cite:cb19-lewis-crick]] Clark counted about fifteen of these chief followers, some of whom built castles of their own.[[cite:cb19-clark-crick]] Ystrad Yw was split in two. Picard took the upper part and made his home at Tretower, and the lower part, Ystrad Yw Isaf, seems to have gone to Robert of Turbeville, whose stronghold was at Crickhowell.[[cite:cb19-lloyd-crick]] Robert appears as a leading tenant of Bernard’s in 1121, and Turbevilles kept their authority here until the reign of Henry III.[[cite:cb19-lloyd-crick]]",
        "An older story held that a family called Burghill came first, but Lloyd agreed with the Brecknock historian Theophilus Jones that there is no record to support it.[[cite:cb19-lloyd-crick]] The Turbervilles of Crickhowell were kin to Sir Payn de Turberville, who held Coity in Glamorgan, and Clark wrote that Sir Payn also held the manor and castle of Crickhowell.[[cite:cb19-lewis-crick,cb19-clark-crick]]",
        "The lands of Ystrad Yw were never simply swept away. Before the union of Wales with England, Crickhowell was a Marcher territory under the lordship of Blaenllyfni, within the old district of Ystrad Yw, whose name lives on today only in Llanbedr Ystradwy.[[cite:cb19-lewis-crick]] The Norman lords kept two courts here, the Englishry for the freeholders and the Welshry for the Welsh tenants of the land, and the old services of the Welsh became money payments still known, centuries later, as cymmorth rents.[[cite:cb19-lewis-crick]] Long after the castle fell, the lord of the manor still named a coroner for the hundred, held a court leet twice a year and appointed a bailiff for the town, which was a borough by ancient custom.[[cite:cb19-lewis-crick]]",
        "-> place-tretower.html | Tretower, the castle of the Picards",
        "-> place-coity-castle.html | Coity Castle, the Turbervilles’ home in Glamorgan",
        "## A Mound by the River",
        "The first castle was of earth and timber. Its heart was a great conical mound, raised wholly by hand, about 50 feet high, with a flat top about 60 feet across from north to south and 50 feet from east to west. A ditch once ran round it, and traces of it remain on the east, south and west.[[cite:cb19-clark-crick]] Cadw gives the mound as some 60 metres across at the base and 8 metres high, with a bailey and timber buildings beside it.[[cite:cb19-cadw-crick-sam]]",
        "On the east side of the mound, beyond its ditch, lay the bailey, an enclosure of about two acres within a low bank whose outer slope had been cut steep.[[cite:cb19-clark-crick]] Samuel Lewis, writing in 1849, reckoned that the castle and its grounds once took up about eight acres, running to a point on the road to Abergavenny, and the castle with its bailey two acres, one rood and fourteen perches.[[cite:cb19-lewis-crick]] Clark saw Crickhowell as one of a family of castles along the Usk, like Caerleon, Cardiff, Abergavenny, Brecon and Builth, each a moated mound with a court beside it on which the Normans built in stone. He judged the earliest masonry to belong to the reign of Henry II, enlarged and rebuilt under Henry III.[[cite:cb19-clark-crick]]",
        "## In the Age of the Princes",
        "The castle stood in a land that the princes of Wales fought for again and again. Sir Edmund Turberville was lord of Crickhowell under Richard I and John, and his grandson Hugh held to Henry III.[[cite:cb19-lewis-crick]] In 1262 and 1263 Llywelyn ap Gruffudd pushed into Brecknock and soon had the whole lordship at his feet.[[cite:g05-lloyd-1260]] After the peace of 1267 he held a line along the southern March ‘from Kerry to Crickhowel’, a position, Lloyd wrote, that even Llywelyn the Great had never had.[[cite:cb19-lloyd-crick]]",
        "The lords of the March did not take this quietly. In 1273 Reginald fitz Peter of Dinas and Blaenllyfni and his vassal Hugh Turbeville of Crickhowell were rebuked by the king for throwing themselves into the fight between Humphrey de Bohun and Llywelyn over Brecknock. Llywelyn held his ground at Brecon until 1277.[[cite:cb19-lloyd-crick]] With Tretower close by and Castell Dinas guarding the pass to the north, Crickhowell was one of the lesser posts that watched the roads of the Black Mountains.[[cite:cb18-clark-dinas]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267",
        "-> place-castell-dinas-talgarth.html | Castell Dinas, on the pass to Talgarth",
        "## Sir Grimbald and Lady Sybil",
        "The great change came with a marriage. In the reign of Edward I, Sir Hugh Turberville, with Sir Grimbald Pauncefote and Sir Roger de Bredwardine, raised men in Wales for the king. To Sir Grimbald he gave his daughter Sybil, with his Brecknock lands.[[cite:cb19-lewis-crick]] In the fourth year of Edward’s reign Sir Grimbald won the grant of a weekly market and a yearly fair on 12 May, and the town grew around his castle.[[cite:cb19-lewis-crick]]",
        "Sir Hugh rewarded his other companion too. To Sir Roger de Bredwardine he gave the manor of Gwernvale, on the edge of the town, with other lands in Crickhowell.[[cite:cb19-lewis-crick]] Henry IV later confirmed the market to Sir Grimbald’s descendant, Sir John Pauncefote, and added the right of free warren, the sole right to hunt small game, within the manor.[[cite:cb19-lewis-crick]]",
        "Sir Grimbald rebuilt the castle in stone, from about 1272.[[cite:cb19-cadw-crick-sam]] On the summit of the mound he raised a shell keep, a ring of stone walls, and traces of it can still be seen. The foot of the mound was closed in by a wall with two D-shaped towers on its south side, and the bailey was ringed by a curtain wall.[[cite:cb19-cadw-crick-sam]] At the north-east corner of the bailey, on the outer edge of the mound’s ditch, stood a round tower that seems to have been the gatehouse of the keep, probably linked to a covered stair up the mound.[[cite:cb19-clark-crick]] When Samuel and Nathaniel Buck drew the castle in 1741, the curtain still stood with at least three round towers on it.[[cite:cb19-cadw-crick-sam,cb19-clark-crick]]",
        "Lady Sybil left her own mark on the town. She founded the church of St Edmund, consecrated in 1303 by David, Bishop of St Davids, and made Crickhowell a parish of its own, apart from Llangattock.[[cite:cb19-lewis-crick]] In the chancel lies the stone figure of a cross-legged knight in chain mail, his shield carved with three lions rampant, the arms of the Pauncefotes. It is probably Sir Grimbald. Across from him lies a lady in the dress of her day, thought to be Sybil herself.[[cite:cb19-lewis-crick]]",
        "Her church was once much larger than it is now. By 1765 it had grown so worn that the churchwardens took down its two aisles and used the stone to mend the rest.[[cite:cb19-lewis-crick]] In each side wall of the chancel are two low arched recesses, probably meant by Lady Sybil as burial places for her family.[[cite:cb19-lewis-crick]]",
        "## Alisby’s Castle",
        "The castle is also known as Alisby’s Castle, after Gerald Alisby, who governed it in the early and middle years of the 14th century.[[cite:cb19-cadw-crick-lb]] The best of what remains comes from this time. On the south-east side of the bailey stand two towers joined together, one round and one square, built of rubble stone, with a battlemented top on the square tower.[[cite:cb19-cadw-crick-sam,cb19-cadw-crick-lb]] Their narrow windows have pointed ogee heads of the early 14th century, their carved cusps now worn, and inside there were three storeys over a basement, with a fireplace on the first floor.[[cite:cb19-cadw-crick-lb,cb19-clark-crick]]",
        "A drawing of 1893 shows the tower more complete than it is now. Part of the round gate tower that guarded the way up the mound still lies in the slope to the north-west.[[cite:cb19-cadw-crick-lb]] Another tower was found on the west side of the bailey when a trench was dug for services.[[cite:cb19-cadw-crick-sam]]",
        "## Owain Glyndŵr’s War",
        "In 1403 the rising of Owain Glyndŵr swept through Brycheiniog. That year the king’s castles in Wales and the March were strengthened and handed to keepers he could trust: Brecon to Sir Thomas Berkeley, Tretower to Sir James Berkeley, and Crickhowell to John Pauncefote.[[cite:cb18-jones-glyndwr]] Henry IV sent special orders to Sir John to fortify and defend his castle against the coming attack.[[cite:cb19-lewis-crick]] Sir John, great-grandson of Sir Grimbald, did as he was told, but the castle could not stand against Owain’s forces, who left it in ruins.[[cite:cb19-cadw-crick-sam]] Lewis wrote that it fell to Owain with many other castles in that part of the country.[[cite:cb19-lewis-crick]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## The Herberts and the Somersets",
        "The castle was never repaired. It fell out of use in the 15th century, and stone was taken from it for building in the town for long after.[[cite:cb19-cadw-crick-lb]] The Pauncefotes stood by the house of Lancaster in the Wars of the Roses. In the 23rd year of Henry VI, Hugh Pauncefote settled the manor on the king should his own line fail, and in time it did.[[cite:cb19-lewis-crick]] Edward IV granted the manors of Crickhowell and Tretower to his friend Sir William Herbert of Raglan, later Earl of Pembroke. Herbert’s granddaughter Elizabeth carried them by marriage to Sir Charles Somerset, later Earl of Worcester, and from him they came down to the Dukes of Beaufort.[[cite:cb19-lewis-crick]] By the middle of the 16th century nobody lived in the castle at all.[[cite:cb19-cadw-crick-sam]]",
        "-> town-abergavenny.html | Abergavenny, down the Usk",
        "## Gerald of Wales at Crickhowell",
        "Crickhowell had a church long before Lady Sybil’s. About a mile and a half from the town stood the chapel of St Mary, still known by its Welsh name, Llanfair. Gerald of Wales, as Archdeacon of Brecknock, was once summoned to appear there, in the chapel of St Mary of Crucohel, to answer questions put by the priors of Llanthony and Brecon.[[cite:cb19-lewis-crick]] The name he wrote shows that Crug Hywel had already given its name to the place.",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## The Great Gate",
        "Beside the road to Brecon stands an old gateway called Porth Mawr, the great gate, with a lovely view of the vale and the Usk through its arch. People long believed it belonged to the castle and even told of an underground passage between the two. In truth, Lewis wrote, it was the entrance to a mansion called Cwrt Carw, the Stag’s Court, built in the reign of Henry VII by one of the Herbert family.[[cite:cb19-lewis-crick]] So even the town’s old stories of its castle point to the Herberts, the family who came after the Pauncefotes.[[cite:cb19-lewis-crick]]",
        "## Crickhowell Castle Today",
        "By 1849 houses had been built over the lower part of the castle grounds, and the remains were small. Yet the mound, which the people of the town called the Castle Tump, still gave a fine view of the vale both up and down the river.[[cite:cb19-lewis-crick]] The town below it had grown famous for its bridge over the Usk, of thirteen arches, and for its trout and salmon fishing.[[cite:cb19-lewis-crick]]",
        "The setting is as fine as any castle in Wales. The town lies on the north-eastern bank of the Usk, on a slope falling gently to the river, sheltered on the north by the mountain and facing the steep escarpment above Llangattock across the water.[[cite:cb19-lewis-crick]]",
        "Today the mound, the D-shaped towers and the joined round and square towers still stand, and the bailey has become a children’s playground.[[cite:cb19-cadw-crick-sam]] Cadw holds the castle to be of national importance, well kept and likely to hide walls and floors beneath the grass that could tell much more about how it was built and lived in.[[cite:cb19-cadw-crick-sam]] From the top of the mound you can still look across the Usk to the mountains, and up to Crug Hywel, the old fort that gave the town its name.[[cite:cb19-lewis-crick]]",
    ],
    cy=[
        "Yn nhref Crucywel, rhwng y Stryd Fawr ac afon Wysg, saif twmpath glas uchel a dau dŵr drylliedig mewn parc. Dyma gastell y Turbervilles a’r Pauncefotes, arglwyddi Ystrad Yw Isaf, rhan isaf hen wlad Gymreig Ystrad Yw.[[cite:cb19-lloyd-crick,cb19-cadw-crick-sam]] Tyfodd o dwmpath pridd a phren yn gastell carreg, wynebodd frwydr hir y tywysogion, a syrthiodd yn rhyfel Owain Glyndŵr, a’i gadawodd yn adfail. Ni chafodd ei drwsio byth.[[cite:cb19-cadw-crick-sam]]",
        "|| Saif | I’r de-ddwyrain o’r Stryd Fawr, yn y maes hamdden rhwng Castle Road a Beaufort Street[[cite:cb19-cadw-crick-lb]]",
        "|| Codwyd | Yn fwnt a beili, gan y Turbervilles yn y 12fed ganrif yn ôl pob tebyg[[cite:cb19-cadw-crick-sam]]",
        "|| Ailgodwyd | Mewn carreg gan Syr Grimbald Pauncefote, o tua 1272[[cite:cb19-cadw-crick-sam,cb19-cadw-crick-lb]]",
        "|| Enw arall | Castell Alisby, ar ôl Gerald Alisby, ei lywodraethwr yn y 14eg ganrif[[cite:cb19-cadw-crick-lb]]",
        "|| Gwarchodir | Heneb gofrestredig ac adeilad rhestredig[[cite:cb19-cadw-crick-lb]]",
        "## Crug Hywel",
        "Nid o’r castell y daw enw’r dref ond o gaer lawer hŷn ar y mynydd uwch ei phen. Mae Crug Hywel yn coroni trum amlwg tua dwy filltir i’r gogledd-gogledd-ddwyrain.[[cite:cb19-lewis-crick]] Galwodd yr hynafiaethydd John Leland hi’n Cragus Hoelinus, enwodd hen arolwg o’r faenor hi’n Cae Crugiau, a galwai trigolion Saesneg y dref hi’n Table Hill. Triongl afreolaidd ydyw â rhagfur o gerrig rhydd o’i amgylch, yn serth tua’r dyffryn, a’r unig ffordd i mewn o’r gogledd ar hyd llwybr cul o’r enw Cefnffordd. Disgwylfa yw enw’r trum uwch ei phen, ac ar y copa mae carnedd goelcerth.[[cite:cb19-lewis-crick]]",
        "Gwlad fryniog i wylio ac i ddal oedd hon. Ysgrifennodd G. T. Clark, yr arbenigwr mawr ar gestyll, mai prin fod pen bryn na man manteisiol dros holl wlad Wysg Uchaf heb ryw amddiffynfa bridd arno.[[cite:cb19-clark-crick]] Nid oedd y castell yn y dyffryn islaw ond y diweddaraf ohonynt.",
        "-> town-crickhowell.html | Tref Crucywel",
        "## Y Normaniaid yn Ystrad Yw",
        "Yn nheyrnasiad Gwilym II cymerodd Bernard de Neufmarché deyrnas Brycheiniog oddi ar Fleddyn ap Maenyrch a rhannu ei thiroedd rhwng y marchogion a ddaeth gydag ef.[[cite:cb19-lewis-crick]] Cyfrifodd Clark tua phymtheg o’r prif ddilynwyr hyn, a chododd rhai ohonynt gestyll eu hunain.[[cite:cb19-clark-crick]] Rhannwyd Ystrad Yw yn ddwy. Cymerodd Picard y rhan uchaf a gwneud ei gartref yn Nhretŵr, ac aeth y rhan isaf, Ystrad Yw Isaf, mae’n debyg, i Robert of Turbeville, a’i amddiffynfa yng Nghrucywel.[[cite:cb19-lloyd-crick]] Mae Robert yn ymddangos fel un o brif ddeiliaid Bernard yn 1121, a chadwodd y Turbevilles eu hawdurdod yma hyd deyrnasiad Harri III.[[cite:cb19-lloyd-crick]]",
        "Mynnai hen stori mai teulu o’r enw Burghill a ddaeth gyntaf, ond cytunai Lloyd â hanesydd Brycheiniog, Theophilus Jones, nad oes cofnod i’w chynnal.[[cite:cb19-lloyd-crick]] Roedd Turbervilles Crucywel yn perthyn i Syr Payn de Turberville, a ddaliai Goety ym Morgannwg, ac ysgrifennodd Clark fod Syr Payn hefyd yn dal maenor a chastell Crucywel.[[cite:cb19-lewis-crick,cb19-clark-crick]]",
        "Ni ysgubwyd tiroedd Ystrad Yw ymaith yn llwyr. Cyn uno Cymru a Lloegr roedd Crucywel yn diriogaeth yn y Mers dan arglwyddiaeth Blaenllyfni, o fewn hen ardal Ystrad Yw, nad yw ei henw’n goroesi heddiw ond yn Llanbedr Ystradyw.[[cite:cb19-lewis-crick]] Cadwai’r arglwyddi Normanaidd ddau lys yma, yr Englishry i’r rhydd-ddeiliaid a’r Welshry i denantiaid Cymreig y tir, a throes hen wasanaethau’r Cymry’n daliadau arian a elwid o hyd, ganrifoedd yn ddiweddarach, yn rhenti cymorth.[[cite:cb19-lewis-crick]] Ymhell wedi i’r castell syrthio, roedd arglwydd y faenor yn dal i enwi crwner i’r cantref, cynnal llys lît ddwywaith y flwyddyn a phenodi beili i’r dref, a oedd yn fwrdeistref drwy hen arfer.[[cite:cb19-lewis-crick]]",
        "-> place-tretower.html | Tretŵr, castell y Picardiaid",
        "-> place-coity-castle.html | Castell Coety, cartref y Turbervilles ym Morgannwg",
        "## Twmpath ger yr Afon",
        "O bridd a phren y codwyd y castell cyntaf. Ei galon oedd twmpath conigol mawr, wedi’i godi’n gyfan gan ddwylo dyn, tua 50 troedfedd o uchder, a’i ben gwastad tua 60 troedfedd ar draws o’r gogledd i’r de a 50 troedfedd o’r dwyrain i’r gorllewin. Rhedai ffos o’i amgylch unwaith, ac mae olion ohoni i’r dwyrain, y de a’r gorllewin.[[cite:cb19-clark-crick]] Yn ôl Cadw mae’r mwnt tua 60 metr ar draws wrth ei droed ac 8 metr o uchder, gyda beili ac adeiladau pren wrth ei ochr.[[cite:cb19-cadw-crick-sam]]",
        "Ar ochr ddwyreiniol y twmpath, y tu hwnt i’w ffos, roedd y beili, lloc o tua dwy erw o fewn clawdd isel a’i lethr allanol wedi’i dorri’n serth.[[cite:cb19-clark-crick]] Barn Samuel Lewis, yn ysgrifennu yn 1849, oedd bod y castell a’i dir unwaith yn cymryd tua wyth erw, yn rhedeg i bwynt ar y ffordd i’r Fenni, a’r castell a’i feili ddwy erw, un rhwd a phedair clwyd ar ddeg.[[cite:cb19-lewis-crick]] Gwelai Clark Grucywel yn un o deulu o gestyll ar hyd Wysg, fel Caerllion, Caerdydd, y Fenni, Aberhonddu a Llanfair-ym-Muallt, pob un yn dwmpath â ffos a chwrt wrth ei ochr y cododd y Normaniaid mewn carreg arno. Barnai fod y gwaith maen cynharaf o deyrnasiad Harri II, wedi’i helaethu a’i ailgodi dan Harri III.[[cite:cb19-clark-crick]]",
        "## Yn Oes y Tywysogion",
        "Safai’r castell mewn gwlad y bu tywysogion Cymru’n ymladd drosti dro ar ôl tro. Roedd Syr Edmund Turberville yn arglwydd Crucywel dan Richard I a John, a glynodd ei ŵyr Hugh wrth Harri III.[[cite:cb19-lewis-crick]] Yn 1262 a 1263 gwthiodd Llywelyn ap Gruffudd i Frycheiniog a chyn hir roedd yr arglwyddiaeth gyfan wrth ei draed.[[cite:g05-lloyd-1260]] Wedi heddwch 1267 daliai linell ar hyd y Mers deheuol ‘o Geri i Grucywel’, safle, meddai Lloyd, na fu gan hyd yn oed Lywelyn Fawr erioed.[[cite:cb19-lloyd-crick]]",
        "Ni dderbyniodd arglwyddi’r Mers hyn yn dawel. Yn 1273 ceryddwyd Reginald fitz Peter o Ddinas a Blaenllyfni a’i ddeiliad Hugh Turbeville o Grucywel gan y brenin am ymdaflu i’r ymladd rhwng Humphrey de Bohun a Llywelyn dros Frycheiniog. Daliodd Llywelyn ei dir yn Aberhonddu hyd 1277.[[cite:cb19-lloyd-crick]] Gyda Thretŵr gerllaw a Chastell Dinas yn gwarchod y bwlch i’r gogledd, roedd Crucywel yn un o’r mân amddiffynfeydd a wyliai ffyrdd y Mynyddoedd Duon.[[cite:cb18-clark-dinas]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267",
        "-> place-castell-dinas-talgarth.html | Castell Dinas, ar y bwlch i Dalgarth",
        "## Syr Grimbald a’r Fonesig Sybil",
        "Daeth y newid mawr gyda phriodas. Yn nheyrnasiad Edward I cododd Syr Hugh Turberville, gyda Syr Grimbald Pauncefote a Syr Roger de Bredwardine, filwyr yng Nghymru i’r brenin. I Syr Grimbald rhoddodd ei ferch Sybil, gyda’i diroedd ym Mrycheiniog.[[cite:cb19-lewis-crick]] Ym mhedwaredd flwyddyn teyrnasiad Edward enillodd Syr Grimbald hawl i farchnad wythnosol a ffair flynyddol ar 12 Mai, a thyfodd y dref o amgylch ei gastell.[[cite:cb19-lewis-crick]]",
        "Gwobrwyodd Syr Hugh ei gydymaith arall hefyd. I Syr Roger de Bredwardine rhoddodd faenor Gwernfale, ar gyrion y dref, gyda thiroedd eraill yng Nghrucywel.[[cite:cb19-lewis-crick]] Yn ddiweddarach cadarnhaodd Harri IV y farchnad i ddisgynnydd Syr Grimbald, Syr John Pauncefote, ac ychwanegu hawl cwningar, yr unig hawl i hela mân helwriaeth, o fewn y faenor.[[cite:cb19-lewis-crick]]",
        "Ailgododd Syr Grimbald y castell mewn carreg, o tua 1272.[[cite:cb19-cadw-crick-sam]] Ar ben y twmpath cododd orthwr cragen, cylch o furiau carreg, ac mae olion ohono i’w gweld o hyd. Caewyd troed y twmpath gan fur â dau dŵr ar ffurf D ar ei ochr ddeheuol, ac amgylchynwyd y beili gan lenfur.[[cite:cb19-cadw-crick-sam]] Ar gornel ogledd-ddwyreiniol y beili, ar ymyl allanol ffos y twmpath, safai tŵr crwn a oedd yn borthdy i’r gorthwr yn ôl pob golwg, wedi’i gysylltu mae’n debyg â grisiau gorchuddiedig i fyny’r twmpath.[[cite:cb19-clark-crick]] Pan dynnodd Samuel a Nathaniel Buck lun o’r castell yn 1741, roedd y llenfur yn sefyll o hyd ag o leiaf dri thŵr crwn arno.[[cite:cb19-cadw-crick-sam,cb19-clark-crick]]",
        "Gadawodd y Fonesig Sybil ei hôl ei hun ar y dref. Sefydlodd eglwys Sant Edmwnd, a gysegrwyd yn 1303 gan Ddafydd, Esgob Tyddewi, a gwneud Crucywel yn blwyf ar ei ben ei hun, ar wahân i Langatwg.[[cite:cb19-lewis-crick]] Yn y gangell gorwedd delw garreg marchog â’i goesau wedi’u croesi mewn llurig gadwyn, a’i darian wedi’i cherfio â thri llew rhampant, arfau’r Pauncefotes. Syr Grimbald ydyw yn ôl pob tebyg. Gyferbyn ag ef gorwedd gwraig yng ngwisg ei hoes, a chredir mai Sybil ei hun ydyw.[[cite:cb19-lewis-crick]]",
        "Bu ei heglwys unwaith yn llawer mwy nag ydyw heddiw. Erbyn 1765 roedd wedi treulio cymaint nes i’r wardeniaid dynnu ei dwy ystlys i lawr a defnyddio’r cerrig i drwsio’r gweddill.[[cite:cb19-lewis-crick]] Ym mhob mur ochr yn y gangell mae dwy gilfach fwaog isel, a fwriadwyd gan y Fonesig Sybil yn fannau claddu i’w theulu yn ôl pob tebyg.[[cite:cb19-lewis-crick]]",
        "## Castell Alisby",
        "Gelwir y castell hefyd yn Gastell Alisby, ar ôl Gerald Alisby, a’i llywodraethodd ar ddechrau a chanol y 14eg ganrif.[[cite:cb19-cadw-crick-lb]] O’r cyfnod hwn y daw’r gorau o’r hyn sy’n aros. Ar ochr dde-ddwyreiniol y beili saif dau dŵr ynghlwm wrth ei gilydd, un crwn ac un sgwâr, o gerrig rwbel, a bylchfur ar ben y tŵr sgwâr.[[cite:cb19-cadw-crick-sam,cb19-cadw-crick-lb]] Mae gan eu ffenestri cul bennau ogee pigfain o ddechrau’r 14eg ganrif, a’u cylchwaith cerfiedig wedi treulio bellach, a thu mewn roedd tri llawr uwchben seler, gyda lle tân ar y llawr cyntaf.[[cite:cb19-cadw-crick-lb,cb19-clark-crick]]",
        "Mae llun o 1893 yn dangos y tŵr yn fwy cyflawn nag ydyw heddiw. Mae rhan o’r tŵr porth crwn a warchodai’r ffordd i fyny’r twmpath yn gorwedd o hyd yn y llethr i’r gogledd-orllewin.[[cite:cb19-cadw-crick-lb]] Cafwyd tŵr arall ar ochr orllewinol y beili pan gloddiwyd ffos ar gyfer gwasanaethau.[[cite:cb19-cadw-crick-sam]]",
        "## Rhyfel Owain Glyndŵr",
        "Yn 1403 ysgubodd gwrthryfel Owain Glyndŵr drwy Frycheiniog. Y flwyddyn honno cryfhawyd cestyll y brenin yng Nghymru a’r Mers a’u rhoi i geidwaid y gallai ymddiried ynddynt: Aberhonddu i Syr Thomas Berkeley, Tretŵr i Syr James Berkeley, a Chrucywel i John Pauncefote.[[cite:cb18-jones-glyndwr]] Anfonodd Harri IV orchmynion arbennig at Syr John i gadarnhau ac amddiffyn ei gastell rhag yr ymosodiad a oedd ar ddod.[[cite:cb19-lewis-crick]] Gwnaeth Syr John, gor-ŵyr Syr Grimbald, fel y gorchmynnwyd, ond ni allai’r castell sefyll yn erbyn lluoedd Owain, a’i gadawodd yn adfail.[[cite:cb19-cadw-crick-sam]] Ysgrifennodd Lewis iddo syrthio i Owain gyda llawer castell arall yn y rhan honno o’r wlad.[[cite:cb19-lewis-crick]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Yr Herbertiaid a’r Somersetiaid",
        "Ni thrwsiwyd y castell byth. Aeth yn segur yn y 15fed ganrif, a chymerwyd cerrig ohono i adeiladu yn y dref am amser hir wedyn.[[cite:cb19-cadw-crick-lb]] Safodd y Pauncefotes gyda thŷ Lancaster yn Rhyfeloedd y Rhosynnau. Ym mlwyddyn 23 Harri VI trosglwyddodd Hugh Pauncefote y faenor i’r brenin pe bai ei linach ei hun yn methu, ac yn y man methodd.[[cite:cb19-lewis-crick]] Rhoddodd Edward IV faenorau Crucywel a Thretŵr i’w gyfaill Syr William Herbert o Raglan, Iarll Penfro wedyn. Aeth wyres Herbert, Elizabeth, â hwy drwy briodas i Syr Charles Somerset, Iarll Caerwrangon wedyn, ac oddi wrtho daethant i lawr i Ddugiaid Beaufort.[[cite:cb19-lewis-crick]] Erbyn canol yr 16eg ganrif nid oedd neb yn byw yn y castell o gwbl.[[cite:cb19-cadw-crick-sam]]",
        "-> town-abergavenny.html | Y Fenni, i lawr Wysg",
        "## Gerallt Gymro yng Nghrucywel",
        "Roedd eglwys yng Nghrucywel ymhell cyn un y Fonesig Sybil. Tua milltir a hanner o’r dref safai capel y Santes Fair, a elwir o hyd wrth ei enw Cymraeg, Llanfair. Gwysiwyd Gerallt Gymro, fel Archddiacon Brycheiniog, i ymddangos yno unwaith, yng nghapel y Santes Fair yn Crucohel, i ateb cwestiynau gan briorion Llanddewi Nant Hodni ac Aberhonddu.[[cite:cb19-lewis-crick]] Mae’r enw a ysgrifennodd yn dangos bod Crug Hywel eisoes wedi rhoi ei enw i’r lle.",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Y Porth Mawr",
        "Wrth y ffordd i Aberhonddu saif hen borth o’r enw Porth Mawr, ac olygfa hyfryd o’r dyffryn ac Wysg drwy ei fwa. Am amser hir credai pobl ei fod yn perthyn i’r castell, a sonnid hyd yn oed am dwnnel dan y ddaear rhwng y ddau. Mewn gwirionedd, meddai Lewis, mynedfa plasty o’r enw Cwrt Carw ydoedd, a godwyd yn nheyrnasiad Harri VII gan un o deulu’r Herbertiaid.[[cite:cb19-lewis-crick]] Felly mae hyd yn oed hen straeon y dref am ei chastell yn cyfeirio at yr Herbertiaid, y teulu a ddaeth ar ôl y Pauncefotes.[[cite:cb19-lewis-crick]]",
        "## Castell Crucywel Heddiw",
        "Erbyn 1849 roedd tai wedi’u codi dros ran isaf tir y castell, a bach oedd yr olion. Eto roedd y twmpath, a alwai pobl y dref yn Castle Tump, yn dal i roi golygfa hardd o’r dyffryn i fyny ac i lawr yr afon.[[cite:cb19-lewis-crick]] Roedd y dref islaw wedi dod yn enwog am ei phont dros Wysg, o dri bwa ar ddeg, ac am bysgota brithyll ac eog.[[cite:cb19-lewis-crick]]",
        "Mae’r lleoliad cystal ag un castell yng Nghymru. Saif y dref ar lan ogledd-ddwyreiniol Wysg, ar lethr sy’n disgyn yn raddol at yr afon, wedi’i chysgodi i’r gogledd gan y mynydd ac yn wynebu’r clogwyn serth uwchben Llangatwg dros y dŵr.[[cite:cb19-lewis-crick]]",
        "Heddiw mae’r twmpath, y tyrau ar ffurf D a’r tyrau crwn a sgwâr cydiedig yn sefyll o hyd, ac mae’r beili wedi troi’n faes chwarae i blant.[[cite:cb19-cadw-crick-sam]] Barn Cadw yw bod y castell o bwys cenedlaethol, mewn cyflwr da ac yn debyg o guddio muriau a lloriau dan y glaswellt a allai ddweud llawer mwy am sut y’i codwyd ac y bu pobl yn byw ynddo.[[cite:cb19-cadw-crick-sam]] O ben y twmpath gallwch edrych o hyd ar draws Wysg at y mynyddoedd, ac i fyny at Grug Hywel, yr hen gaer a roddodd ei henw i’r dref.[[cite:cb19-lewis-crick]]",
    ])


LONG["fonmon-castle"] = dict(
    en=[
        "Fonmon Castle, near Rhoose in the Vale of Glamorgan, is a rare thing: a medieval castle that has never stopped being a home. The St John family built it and held it for centuries; Colonel Philip Jones bought it in 1656, and his successors held it until 2019.[[cite:cb19-cadw-fonmon,cb19-clark-fonmon]] Behind its grey render and battlements stand walls of about 1200, and inside are some of the finest Rococo rooms in Wales. Cadw lists it at Grade I as a very unusual example of a medieval castle turned into a country house of the highest quality.[[cite:cb19-cadw-fonmon]]",
        "|| Stands | On the west edge of a deep, narrow ravine above a stream running from Fonmon village to the Kenson[[cite:cb19-clark-fonmon]]",
        "|| Built | First stone building about 1200; towers and curtain wall early in the 13th century[[cite:cb19-cadw-fonmon]]",
        "|| Builders | The St John family[[cite:cb19-clark-fonmon,cb19-cadw-fonmon]]",
        "|| Remodelled | In the 1760s, by Thomas Paty of Bristol for Robert Jones[[cite:cb19-cadw-fonmon]]",
        "|| Listed | Grade I[[cite:cb19-cadw-fonmon]]",
        "## The Knights of Fitzhamon",
        "Fonmon belongs to the story of the Norman conquest of Glamorgan. Robert fitz Hamon kept the coast from the Rhymney to the Afan for himself and gave lordships to his followers: Payn of Turberville took Coity, William of London took Ogmore, and Robert of Humfreville took Penmark.[[cite:f24a-lloyd2-iestyn]] Two castles soon rose close together here, Penmark and Fonmon, both built by followers of Fitzhamon to guard the lands he had shared out.[[cite:cb19-lewis-penmark]]",
        "The Umfravilles built Penmark, about a mile to the east. Clark thought it likely that the St Johns, who married the Umfraville heiress, held the manor of Fonmon under them.[[cite:cb19-clark-morgan,cb19-clark-fonmon]] Penmark stayed a place of strength until the reign of Henry IV, when Owain Glyndŵr destroyed it in one of his raids into the south.[[cite:cb19-lewis-penmark]] Fonmon came through those years and went on being lived in.",
        "Fonmon was one of a whole ring of knights’ castles in the Vale. Clark named Sully and Barry, held by families who took their names from those manors, Bonvilston of Sir Simon de Bonville, Wrinston of the de Reignys and Raleighs, Wenvoe of Le Fleming and St Fagans of the Le Sore family.[[cite:cb19-clark-fonmon]] Fonmon, he noted, was still lived in, as it is today.[[cite:cb19-clark-fonmon,cb19-cadw-fonmon]]",
        "-> place-coity-castle.html | Coity Castle, another of Fitzhamon’s lordships",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, who took Penmark",
        "## A Keep by the Ravine",
        "The site was chosen well. The castle rises from the western edge of a narrow, deep ravine that carries a stream down from Fonmon village into the Kenson. To the north a steep bank falls away to the river across a meadow that in early days was probably an impassable marsh. On the west and south the castle stands on flat land, and there Clark believed it was guarded by a moat and an outer wall.[[cite:cb19-clark-fonmon]]",
        "Cadw thinks a timber castle may have stood here soon after the Normans came. The first stone building, of about 1200, is the range on the left of the entrance court, running east to west, about 8 metres by 13 metres. It has the thickest walls in the house, and on its first floor was the castle’s hall, now the Drawing Room.[[cite:cb19-cadw-fonmon]] Clark measured it as a rectangular keep 45 feet high, with walls 5 feet thick, and judged it late Norman, the work of Sir John de St John.[[cite:cb19-clark-fonmon]]",
        "Clark set great store by this tower. Of the castles of Glamorgan built in the Early English style, he wrote, the rectangular keep at Fonmon, still lived in, was the best and indeed the only fairly complete example.[[cite:cb19-clark-morgan]] He placed it among the last rectangular keeps built in Britain, small, plain and with scarcely any Norman features.[[cite:cb19-clark-fonmon]]",
        "## Towers of the Thirteenth Century",
        "Fairly early in the 13th century the castle grew. A curtain wall was carried east to the very edge of the ravine and then turned the south-east corner to take in a south range, with both square and rounded towers.[[cite:cb19-cadw-fonmon]] A square tower still caps the south-east corner and stands out in every view of the castle, and two bow-fronted towers push out from the east front.[[cite:cb19-clark-fonmon]] Oddly, the thickest walls face the ravine, where an attack was least likely.[[cite:cb19-cadw-fonmon]]",
        "The mix of square and round towers helps to date the work. Square corner towers soon fell out of favour, because they were easier to undermine: at Rochester a square tower was rebuilt round after the siege of 1216, and by about 1230 Grosmont and Skenfrith had been given towers that were all half-round.[[cite:cb19-cadw-fonmon]] On the east front, high above the ravine, a half-round tower still has a small round window low down that may once have been a gun-loop.[[cite:cb19-cadw-fonmon]]",
        "The plan was an open square of rooms set against a curtain wall, and it seems the builders meant to close it on all four sides, but it was never finished.[[cite:cb19-cadw-fonmon]] Of the outer defences only one tower still stands on its own, about 140 yards to the south-east, perhaps the end of the wall of the outer court.[[cite:cb19-clark-fonmon]] In the 16th century a short north wing was added over a barrel-vaulted cellar with a great fireplace, which was probably the kitchen of the castle for a hundred years and more.[[cite:cb19-cadw-fonmon]]",
        "## The St Johns",
        "The St Johns lived at Fonmon until about the 14th century. Then, by marrying the heiresses of the Paveley, Pawlet and Beauchamp of Bletsoe families, they became great English lords and moved their home to Bedfordshire. Fonmon was probably left in the care of a bailiff, though younger branches of the family settled at Highlight nearby.[[cite:cb19-clark-fonmon]]",
        "## The Civil War",
        "The castle came through the Civil War unharmed, and the St Johns took the side of Parliament.[[cite:cb19-cadw-fonmon]] In May 1648 the war came very close. On Friday 5 May the army that had risen under Major-General Rowland Laugharne drew back from St Nicholas and took up quarters at Penmark, Llancarfan and Fonmon.[[cite:cb19-phil-fonmon]] Colonel Horton, commanding for Parliament, wrote that the enemy had drawn off towards Penmark and Fonmon Castle.[[cite:cb19-phil-fonmon]] On the Sunday night they marched back towards St Nicholas, and at daybreak on the Monday the battle of St Fagans began, the greatest battle fought in Wales in that war.[[cite:cb19-phil-fonmon]]",
        "-> battle-st-fagans.html | The battle of St Fagans, 1648",
        "-> person-rowland-laugharne.html | Rowland Laugharne",
        "## Colonel Philip Jones",
        "One of the men who fought hardest that day for Parliament was a Welshman from Swansea, Colonel Philip Jones, the governor of the town. Horton freely owned how much he owed him at St Fagans.[[cite:cb19-phil-fonmon]] When Oliver Cromwell passed through Swansea on his way to Ireland in the spring of 1649, he was Jones’s guest. Jones sat in Parliament for Monmouthshire in 1653 and 1654, and in 1655 was elected both at Brecon and for Glamorgan. Cromwell raised him to his Upper House and made him Comptroller of his Household, an office he held until Cromwell died.[[cite:cb19-phil-fonmon]]",
        "The St Johns, meanwhile, had fallen on hard times, and in 1656 they sold their whole Glamorgan estate to Colonel Jones.[[cite:cb19-cadw-fonmon]] Cromwell stood godfather to the Colonel’s eldest son, who was given the Protector’s own name.[[cite:cb19-phil-fonmon]] Jones made Fonmon his family seat. He is said to have built the double-depth north wing and the rooms of the east range, and a new kitchen in the 1660s.[[cite:cb19-cadw-fonmon]] He died in 1674, and from 1678 to 1685 the castle belonged to Oliver Jones.[[cite:cb19-cadw-fonmon]] Portraits of Cromwell and of Henry Ireton still hung in the castle when Clark visited in the 1880s.[[cite:cb19-clark-fonmon]]",
        "The Colonel’s house was a comfortable one. Several of the larger rooms in the north wing still have panelling from floor to ceiling and fireplaces with heavy bolection mouldings, in the style of the later 17th century, and the roof timbers above them are of the same age.[[cite:cb19-cadw-fonmon]]",
        "## A Household of Faith",
        "In the summer of 1741 Fonmon became a home of the great revival. On 15 July Charles Wesley, the hymn writer, rode five miles beyond Wenvoe to the castle at the invitation of Robert Jones. Jones received him very courteously, and first asked him, as a magistrate must, whether he was a Papist and whether he belonged to the Church of England. Fully satisfied, he found that the two of them had been at the same college at the same time.[[cite:cb19-wesley-fonmon]] After dinner Jones asked the minister of Porthkerry to lend Wesley his pulpit, and Wesley preached there that day on the words ‘God so loved the world’.[[cite:cb19-wesley-fonmon]]",
        "Wesley came back again and again. In September 1741 he rejoiced, in his own words, ‘with that household of faith’, fetched the little society of believers from Aberthaw and returned to the castle singing. He kept a watchnight at Fonmon, and the company went on singing and rejoicing until two in the morning.[[cite:cb19-wesley-fonmon]] On 11 August 1744 he set sail at six in a sloop that ‘our sister Jones’ had sent across the Severn Sea to fetch him, landed at noon near Aberthaw and went on singing to the castle.[[cite:cb19-wesley-fonmon]] In August 1745, lame, he went down to the chapel at Fonmon on crutches every evening to preach to the family.[[cite:cb19-wesley-fonmon]]",
        "From Fonmon he carried his preaching round the Vale. On 14 September 1741, after singing through the night, he rode to the revel at Dinas Powys, once one of the greatest in the country but now dwindled almost to nothing, and preached there.[[cite:cb19-wesley-fonmon]] Fonmon had become a centre from which the revival reached Cardiff, Wenvoe, Porthkerry and Aberthaw.[[cite:cb19-wesley-fonmon]]",
        "-> event-the-methodist-revival.html | The Methodist revival",
        "## The Rococo Castle",
        "Fonmon owes its look today to Robert Jones III, great-grandson of Oliver Jones. In 1762 he married Jane Seys of Boverton, and he soon set Thomas Paty of Bristol to work on the castle.[[cite:cb19-cadw-fonmon]] Paty gave it battlements all round and a coat of grey render to make it look more of a castle, while he put in rows of sash windows to bring in the light, and broke through old walls to make larger rooms, among them the great Stairhall and the Drawing Room.[[cite:cb19-cadw-fonmon]]",
        "Paty had done the same for other houses: in 1760 to 1764 his firm had made over the 16th-century house of Stoke Park, north of Bristol, in much the same way.[[cite:cb19-cadw-fonmon]] At Fonmon the render hides walls of local limestone and blue lias rubble, so that every stage of building, from about 1200 to the 1760s, now wears the same grey coat.[[cite:cb19-cadw-fonmon]] The battlements run almost all the way round at one height, hiding the roofs and chimneys, with only the south-east tower rising higher as a look-out.[[cite:cb19-cadw-fonmon]] From the 1760s the main door was on the south front, where a French window is now.[[cite:cb19-cadw-fonmon]]",
        "The glory of the house is the Drawing Room and Library on the first floor, which runs right across the building, mostly inside the hall of the first stone tower of about 1200. A Venetian window lights it at each end, and wide flattened arches divide it into three. Their undersides are set with plaster flowers and bearded heads, and the ceiling carries trophies of the chase, wreaths and, in the centre, the head of Apollo in a burst of sunlight.[[cite:cb19-cadw-fonmon]] The plasterer was Thomas Stocking, and both he and Paty were paid for this room in 1766 and 1767. The gilded chimneypiece was copied from a plate in Thomas Johnson’s Collection of Designs, published in 1758.[[cite:cb19-cadw-fonmon]]",
        "The old castle still shows through in places. A stair climbs inside the thickness of a medieval wall, one of the few medieval features still to be seen indoors, and at the tops of the two towers are six small rooms with round roofs of corbelled stone.[[cite:cb19-cadw-fonmon]] Sir Joshua Reynolds painted Robert Jones, and his portrait hung in the castle in Clark’s time.[[cite:cb19-clark-fonmon]]",
        "Not every puzzle of the house is solved. On the first floor of the south-east tower is a room with walls dressed in blue lias and a two-light window of Bath stone, perhaps meant in Victorian times as a ‘medieval’ boudoir. Even now, Cadw says, the order in which the rooms were built and used is far from clear.[[cite:cb19-cadw-fonmon]]",
        "Other rooms show the everyday life of a great house. The Stairhall, made by joining two rooms on each floor, has a staircase of the late 18th century with two turned balusters to every step, scrolled ends to the treads and a moulded pine handrail, under a Rococo ceiling.[[cite:cb19-cadw-fonmon]] Down in the service end, the kitchen built in the 1660s still keeps a dresser of the early 18th century and Victorian cooking ranges, and a small wing on the sunken service court holds the estate brewery.[[cite:cb19-cadw-fonmon]] The castle was not a museum but a working home, and it shows.",
        "## Victorian Years and Today",
        "The 19th century was a quieter time for the estate. A porch was added on the entrance front and the south wing was lengthened, sometime between 1840 and 1878.[[cite:cb19-cadw-fonmon]] In 1849 Samuel Lewis wrote that the old building, after many repairs and changes, formed ‘a venerable castellated mansion’, the most striking sight in the views over the rich country round Penmark.[[cite:cb19-lewis-penmark]] In Clark’s day it was home to Robert Oliver Jones, a descendant of the Colonel.[[cite:cb19-clark-fonmon]]",
        "In 1917 the castle passed by marriage to Sir Seymour Boothby, and his grandson, Sir Brooke Boothby, lived there until he sold it in 2019.[[cite:cb19-cadw-fonmon]] So the walls that the St Johns raised about 1200 above the ravine have been lived in for more than eight hundred years.[[cite:cb19-cadw-fonmon]]",
        "-> town-barry.html | Barry, along the coast",
        "-> place-st-donats-castle.html | St Donat’s Castle, another lived-in castle of the Vale",
        "-> place-old-beaupre-castle.html | Old Beaupre Castle",
    ],
    cy=[
        "Mae Castell Ffwl-y-mwn, ger y Rhws ym Mro Morgannwg, yn beth prin: castell canoloesol na pheidiodd erioed â bod yn gartref. Teulu St John a’i cododd ac a’i daliodd am ganrifoedd; prynodd y Cyrnol Philip Jones ef yn 1656, a’i olynwyr ef a’i daliodd hyd 2019.[[cite:cb19-cadw-fonmon,cb19-clark-fonmon]] Y tu ôl i’w rendr llwyd a’i fylchfuriau saif muriau o tua 1200, a thu mewn mae rhai o’r ystafelloedd Rococo gorau yng Nghymru. Mae Cadw yn ei restru’n Radd I fel enghraifft anarferol iawn o gastell canoloesol a drowyd yn blasty gwledig o’r safon uchaf.[[cite:cb19-cadw-fonmon]]",
        "|| Saif | Ar ymyl orllewinol ceunant dwfn, cul uwchben nant sy’n rhedeg o bentref Ffwl-y-mwn i’r Kenson[[cite:cb19-clark-fonmon]]",
        "|| Codwyd | Yr adeilad carreg cyntaf tua 1200; tyrau a llenfur ar ddechrau’r 13eg ganrif[[cite:cb19-cadw-fonmon]]",
        "|| Adeiladwyr | Teulu St John[[cite:cb19-clark-fonmon,cb19-cadw-fonmon]]",
        "|| Ail-lunio | Yn y 1760au, gan Thomas Paty o Fryste i Robert Jones[[cite:cb19-cadw-fonmon]]",
        "|| Rhestredig | Gradd I[[cite:cb19-cadw-fonmon]]",
        "## Marchogion Fitzhamon",
        "Mae Ffwl-y-mwn yn perthyn i hanes y Normaniaid yn goresgyn Morgannwg. Cadwodd Robert fitz Hamon yr arfordir o Rymni i Afan iddo’i hun a rhoi arglwyddiaethau i’w ddilynwyr: cymerodd Payn of Turberville Goety, William of London Ogwr, a Robert of Humfreville Ben-marc.[[cite:f24a-lloyd2-iestyn]] Cododd dau gastell yn agos at ei gilydd yma cyn hir, Pen-marc a Ffwl-y-mwn, y naill a’r llall gan ddilynwyr Fitzhamon i warchod y tiroedd a rannodd.[[cite:cb19-lewis-penmark]]",
        "Yr Umfravilles a gododd Ben-marc, tua milltir i’r dwyrain. Credai Clark ei bod yn debyg i’r St Johns, a briododd aeres yr Umfravilles, ddal maenor Ffwl-y-mwn danynt.[[cite:cb19-clark-morgan,cb19-clark-fonmon]] Arhosodd Pen-marc yn gadarnle hyd deyrnasiad Harri IV, pan ddinistriodd Owain Glyndŵr ef yn un o’i gyrchoedd i’r de.[[cite:cb19-lewis-penmark]] Daeth Ffwl-y-mwn drwy’r blynyddoedd hynny a pharhau’n gartref.",
        "Roedd Ffwl-y-mwn yn un o gylch cyfan o gestyll marchogion yn y Fro. Enwodd Clark Sili a’r Barri, yn eiddo i deuluoedd a gymerodd eu henwau o’r maenorau hynny, Tresimwn Syr Simon de Bonville, Wrinston y de Reignys a’r Raleighs, Gwenfô Le Fleming a Sain Ffagan teulu Le Sore.[[cite:cb19-clark-fonmon]] Roedd pobl yn byw yn Ffwl-y-mwn o hyd, meddai, fel heddiw.[[cite:cb19-clark-fonmon,cb19-cadw-fonmon]]",
        "-> place-coity-castle.html | Castell Coety, un arall o arglwyddiaethau Fitzhamon",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, a gipiodd Ben-marc",
        "## Gorthwr ger y Ceunant",
        "Dewiswyd y safle’n dda. Cyfyd y castell o ymyl orllewinol ceunant cul, dwfn sy’n cario nant i lawr o bentref Ffwl-y-mwn i’r Kenson. I’r gogledd mae llethr serth yn disgyn at yr afon ar draws dôl a oedd yn gors amhosibl ei chroesi yn y dyddiau cynnar mae’n debyg. I’r gorllewin a’r de saif y castell ar dir gwastad, ac yno credai Clark fod ffos a mur allanol yn ei warchod.[[cite:cb19-clark-fonmon]]",
        "Tybia Cadw y gallai castell pren fod wedi sefyll yma yn fuan wedi dyfodiad y Normaniaid. Yr adeilad carreg cyntaf, o tua 1200, yw’r rhes ar y chwith i’r cwrt mynediad, yn rhedeg o’r dwyrain i’r gorllewin, tua 8 metr wrth 13 metr. Ganddo ef y mae’r muriau trwchusaf yn y tŷ, ac ar ei lawr cyntaf roedd neuadd y castell, yr Ystafell Groeso heddiw.[[cite:cb19-cadw-fonmon]] Mesurodd Clark ef fel gorthwr petryal 45 troedfedd o uchder, â muriau 5 troedfedd o drwch, a barnu ei fod yn Normanaidd diweddar, gwaith Syr John de St John.[[cite:cb19-clark-fonmon]]",
        "Rhoddai Clark bwys mawr ar y tŵr hwn. O gestyll Morgannwg a godwyd yn y dull Seisnig Cynnar, meddai, gorthwr petryal Ffwl-y-mwn, y mae pobl yn byw ynddo o hyd, oedd y gorau a’r unig enghraifft weddol gyflawn.[[cite:cb19-clark-morgan]] Gosododd ef ymhlith y gorthyrau petryal olaf a godwyd ym Mhrydain, yn fach, yn blaen a heb fawr o nodweddion Normanaidd.[[cite:cb19-clark-fonmon]]",
        "## Tyrau’r Drydedd Ganrif ar Ddeg",
        "Yn weddol gynnar yn y 13eg ganrif tyfodd y castell. Estynnwyd llenfur tua’r dwyrain hyd union ymyl y ceunant ac yna troi’r gornel dde-ddwyreiniol i gynnwys rhes ddeheuol, gyda thyrau sgwâr a chrwn.[[cite:cb19-cadw-fonmon]] Mae tŵr sgwâr yn coroni’r gornel dde-ddwyreiniol o hyd ac yn amlwg ym mhob golygfa o’r castell, a dau dŵr bwaog yn gwthio allan o’r ffrynt dwyreiniol.[[cite:cb19-clark-fonmon]] Yn rhyfedd, mae’r muriau trwchusaf yn wynebu’r ceunant, lle’r oedd ymosodiad leiaf tebygol.[[cite:cb19-cadw-fonmon]]",
        "Mae’r cymysgedd o dyrau sgwâr a chrwn yn helpu i ddyddio’r gwaith. Aeth tyrau cornel sgwâr allan o ffasiwn yn fuan, am eu bod yn haws eu tanseilio: yn Rochester ailgodwyd tŵr sgwâr yn grwn wedi gwarchae 1216, ac erbyn tua 1230 roedd y Grysmwnt ac Ynysgynwraidd wedi cael tyrau hanner crwn i gyd.[[cite:cb19-cadw-fonmon]] Ar y ffrynt dwyreiniol, yn uchel uwchben y ceunant, mae gan dŵr hanner crwn ffenestr fach gron yn isel o hyd a allai fod wedi bod yn dwll gwn unwaith.[[cite:cb19-cadw-fonmon]]",
        "Sgwâr agored o ystafelloedd yn erbyn llenfur oedd y cynllun, ac mae’n ymddangos bod yr adeiladwyr am ei gau ar bob ochr, ond ni orffennwyd ef erioed.[[cite:cb19-cadw-fonmon]] O’r amddiffynfeydd allanol dim ond un tŵr sy’n sefyll o hyd ar ei ben ei hun, tua 140 llath i’r de-ddwyrain, pen mur y cwrt allanol efallai.[[cite:cb19-clark-fonmon]] Yn yr 16eg ganrif ychwanegwyd adain fer i’r gogledd dros seler â chromen faril a lle tân mawr, a fu’n gegin i’r castell am dros ganrif mae’n debyg.[[cite:cb19-cadw-fonmon]]",
        "## Y St Johns",
        "Bu’r St Johns yn byw yn Ffwl-y-mwn hyd tua’r 14eg ganrif. Yna, drwy briodi aeresau teuluoedd Paveley, Pawlet a Beauchamp o Bletsoe, aethant yn arglwyddi mawr yn Lloegr a symud eu cartref i Swydd Bedford. Gadawyd Ffwl-y-mwn yng ngofal beili mae’n debyg, er i ganghennau iau o’r teulu ymsefydlu yn Highlight gerllaw.[[cite:cb19-clark-fonmon]]",
        "## Y Rhyfel Cartref",
        "Daeth y castell drwy’r Rhyfel Cartref heb niwed, ac ochrodd y St Johns gyda’r Senedd.[[cite:cb19-cadw-fonmon]] Ym mis Mai 1648 daeth y rhyfel yn agos iawn. Ddydd Gwener 5 Mai tynnodd y fyddin a gododd dan yr Uwchfrigadydd Rowland Laugharne yn ôl o Sain Nicolas a chymryd llety ym Mhen-marc, Llancarfan a Ffwl-y-mwn.[[cite:cb19-phil-fonmon]] Ysgrifennodd y Cyrnol Horton, a arweiniai dros y Senedd, fod y gelyn wedi tynnu’n ôl tua Phen-marc a Chastell Ffwl-y-mwn.[[cite:cb19-phil-fonmon]] Nos Sul aethant yn ôl tua Sain Nicolas, ac ar doriad gwawr ddydd Llun dechreuodd brwydr Sain Ffagan, y frwydr fwyaf a ymladdwyd yng Nghymru yn y rhyfel hwnnw.[[cite:cb19-phil-fonmon]]",
        "-> battle-st-fagans.html | Brwydr Sain Ffagan, 1648",
        "-> person-rowland-laugharne.html | Rowland Laugharne",
        "## Y Cyrnol Philip Jones",
        "Un o’r dynion a ymladdodd galetaf y diwrnod hwnnw dros y Senedd oedd Cymro o Abertawe, y Cyrnol Philip Jones, llywodraethwr y dref. Cyfaddefodd Horton yn rhwydd faint oedd ei ddyled iddo yn Sain Ffagan.[[cite:cb19-phil-fonmon]] Pan aeth Oliver Cromwell drwy Abertawe ar ei ffordd i Iwerddon yng ngwanwyn 1649, roedd yn westai i Jones. Eisteddodd Jones yn y Senedd dros Sir Fynwy yn 1653 a 1654, ac yn 1655 fe’i hetholwyd yn Aberhonddu a thros Forgannwg. Cododd Cromwell ef i’w Dŷ Uchaf a’i wneud yn Rheolwr ei Lys, swydd a ddaliodd hyd farw Cromwell.[[cite:cb19-phil-fonmon]]",
        "Yn y cyfamser roedd y St Johns wedi mynd i drafferthion, ac yn 1656 gwerthasant eu holl stad ym Morgannwg i’r Cyrnol Jones.[[cite:cb19-cadw-fonmon]] Safodd Cromwell yn dad bedydd i fab hynaf y Cyrnol, a gafodd enw’r Amddiffynnydd ei hun.[[cite:cb19-phil-fonmon]] Gwnaeth Jones Ffwl-y-mwn yn gartref i’w deulu. Dywedir iddo godi’r adain ogleddol ddwbl a’r ystafelloedd yn y rhes ddwyreiniol, a chegin newydd yn y 1660au.[[cite:cb19-cadw-fonmon]] Bu farw yn 1674, ac o 1678 hyd 1685 Oliver Jones oedd biau’r castell.[[cite:cb19-cadw-fonmon]] Roedd portreadau o Cromwell ac o Henry Ireton yn crogi yn y castell o hyd pan ymwelodd Clark yn y 1880au.[[cite:cb19-clark-fonmon]]",
        "Tŷ cyfforddus oedd tŷ’r Cyrnol. Mae gan sawl un o’r ystafelloedd mwy yn yr adain ogleddol o hyd baneli o’r llawr i’r nenfwd a lleoedd tân â mowldin bolection trwm, yn null diwedd yr 17eg ganrif, ac mae coed y to uwch eu pennau o’r un oes.[[cite:cb19-cadw-fonmon]]",
        "## Teulu Ffydd",
        "Yn haf 1741 daeth Ffwl-y-mwn yn gartref i’r diwygiad mawr. Ar 15 Gorffennaf marchogodd Charles Wesley, yr emynydd, bum milltir y tu hwnt i Wenfô i’r castell ar wahoddiad Robert Jones. Derbyniodd Jones ef yn gwrtais iawn, a gofyn iddo yn gyntaf, fel y dylai ynad, ai Pabydd ydoedd ac a berthynai i Eglwys Loegr. Wedi’i fodloni’n llwyr, cafodd fod y ddau ohonynt wedi bod yn yr un coleg yr un pryd.[[cite:cb19-wesley-fonmon]] Wedi cinio gofynnodd Jones i weinidog Porthceri roi benthyg ei bulpud i Wesley, a phregethodd Wesley yno’r diwrnod hwnnw ar y geiriau ‘Felly y carodd Duw y byd’.[[cite:cb19-wesley-fonmon]]",
        "Daeth Wesley yn ôl dro ar ôl tro. Ym Medi 1741 llawenhaodd, yn ei eiriau ei hun, ‘gyda’r teulu ffydd hwnnw’, cyrchodd y seiat fechan o gredinwyr o Aberddawan a dychwelyd i’r castell dan ganu. Cadwodd wylnos yn Ffwl-y-mwn, a daliodd y cwmni ati i ganu a llawenhau tan ddau o’r gloch y bore.[[cite:cb19-wesley-fonmon]] Ar 11 Awst 1744 hwyliodd am chwech mewn slŵp a anfonasai ‘ein chwaer Jones’ dros Fôr Hafren i’w gyrchu, glaniodd ganol dydd ger Aberddawan ac aeth ymlaen dan ganu i’r castell.[[cite:cb19-wesley-fonmon]] Yn Awst 1745, ac yntau’n gloff, aeth i lawr i’r capel yn Ffwl-y-mwn ar faglau bob nos i bregethu i’r teulu.[[cite:cb19-wesley-fonmon]]",
        "O Ffwl-y-mwn aeth â’i bregethu o amgylch y Fro. Ar 14 Medi 1741, wedi canu drwy’r nos, marchogodd i’r wylmabsant yn Ninas Powys, un o’r mwyaf yn y wlad gynt ond a oedd wedi crebachu i ddim bron, a phregethu yno.[[cite:cb19-wesley-fonmon]] Roedd Ffwl-y-mwn wedi dod yn ganolfan i’r diwygiad gyrraedd Caerdydd, Gwenfô, Porthceri ac Aberddawan ohoni.[[cite:cb19-wesley-fonmon]]",
        "-> event-the-methodist-revival.html | Y diwygiad Methodistaidd",
        "## Y Castell Rococo",
        "I Robert Jones III, gor-ŵyr Oliver Jones, y mae Ffwl-y-mwn yn ddyledus am ei olwg heddiw. Yn 1762 priododd Jane Seys o Drebefered, a chyn hir rhoddodd Thomas Paty o Fryste ar waith ar y castell.[[cite:cb19-cadw-fonmon]] Rhoddodd Paty fylchfuriau iddo drwyddo draw a chôt o rendr llwyd i wneud iddo edrych yn fwy fel castell, gan osod rhesi o ffenestri codi i ollwng y golau i mewn, a thorri drwy hen furiau i wneud ystafelloedd mwy, yn eu plith y Neuadd Risiau fawr a’r Ystafell Groeso.[[cite:cb19-cadw-fonmon]]",
        "Roedd Paty wedi gwneud yr un peth i dai eraill: yn 1760 i 1764 roedd ei gwmni wedi gweddnewid tŷ Stoke Park o’r 16eg ganrif, i’r gogledd o Fryste, mewn modd tebyg iawn.[[cite:cb19-cadw-fonmon]] Yn Ffwl-y-mwn mae’r rendr yn cuddio muriau o galchfaen leol a rwbel lias glas, fel bod pob cyfnod adeiladu, o tua 1200 hyd y 1760au, bellach yn gwisgo’r un gôt lwyd.[[cite:cb19-cadw-fonmon]] Rhed y bylchfuriau bron yr holl ffordd o amgylch ar yr un uchder, gan guddio’r toeau a’r simneiau, a dim ond y tŵr de-ddwyreiniol yn codi’n uwch yn wylfa.[[cite:cb19-cadw-fonmon]] O’r 1760au roedd y prif ddrws ar y ffrynt deheuol, lle mae ffenestr Ffrengig yn awr.[[cite:cb19-cadw-fonmon]]",
        "Gogoniant y tŷ yw’r Ystafell Groeso a’r Llyfrgell ar y llawr cyntaf, sy’n rhedeg yn union ar draws yr adeilad, o fewn neuadd y tŵr carreg cyntaf o tua 1200 yn bennaf. Goleuir hi gan ffenestr Fenisaidd ym mhob pen, ac mae bwâu llydan, gwastad yn ei rhannu’n dair. Mae blodau plastr a phennau barfog ar eu hochrau isaf, ac ar y nenfwd mae tlysau’r helfa, torchau ac, yn y canol, ben Apolo mewn pelydrau haul.[[cite:cb19-cadw-fonmon]] Thomas Stocking oedd y plastrwr, a thalwyd ef a Paty am yr ystafell hon yn 1766 a 1767. Copïwyd y simnai euraid o blât yn Collection of Designs Thomas Johnson, a gyhoeddwyd yn 1758.[[cite:cb19-cadw-fonmon]]",
        "Mae’r hen gastell yn dal i ddangos drwodd mewn mannau. Dringa grisiau o fewn trwch mur canoloesol, un o’r ychydig nodweddion canoloesol sydd i’w gweld dan do o hyd, ac ar bennau’r ddau dŵr mae chwe ystafell fach â thoeau crwn o gerrig ar gorbelau.[[cite:cb19-cadw-fonmon]] Paentiodd Syr Joshua Reynolds Robert Jones, ac roedd ei bortread yn crogi yn y castell yn nyddiau Clark.[[cite:cb19-clark-fonmon]]",
        "Nid yw pob dirgelwch yn y tŷ wedi’i ddatrys. Ar lawr cyntaf y tŵr de-ddwyreiniol mae ystafell â muriau wedi’u gwisgo â lias glas a ffenestr ddeuol o garreg Caerfaddon, a fwriadwyd efallai yn oes Victoria yn ystafell ‘ganoloesol’ i foneddiges. Hyd heddiw, medd Cadw, mae trefn codi a defnyddio’r ystafelloedd ymhell o fod yn glir.[[cite:cb19-cadw-fonmon]]",
        "Mae ystafelloedd eraill yn dangos bywyd bob dydd plasty mawr. Mae gan y Neuadd Risiau, a wnaed drwy uno dwy ystafell ar bob llawr, risiau o ddiwedd y 18fed ganrif â dau falwster turn i bob gris, pennau sgrôl i’r grisiau a chanllaw pinwydd mowldiog, dan nenfwd Rococo.[[cite:cb19-cadw-fonmon]] I lawr yn rhan y gweision, mae’r gegin a godwyd yn y 1660au yn cadw dresel o ddechrau’r 18fed ganrif a ffyrnau coginio o oes Victoria, ac mae adain fach ar y cwrt gwasanaeth suddedig yn dal bragdy’r stad.[[cite:cb19-cadw-fonmon]] Nid amgueddfa oedd y castell ond cartref prysur, ac mae hynny i’w weld.",
        "## Oes Victoria a Heddiw",
        "Cyfnod tawelach oedd y 19eg ganrif i’r stad. Ychwanegwyd porth ar y ffrynt mynediad ac estynnwyd yr adain ddeheuol, rywbryd rhwng 1840 a 1878.[[cite:cb19-cadw-fonmon]] Yn 1849 ysgrifennodd Samuel Lewis fod yr hen adeilad, wedi llawer o drwsio a newid, yn ‘blasty castellog hybarch’, y peth amlycaf yn y golygfeydd dros y wlad gyfoethog o amgylch Pen-marc.[[cite:cb19-lewis-penmark]] Yn nyddiau Clark roedd yn gartref i Robert Oliver Jones, un o ddisgynyddion y Cyrnol.[[cite:cb19-clark-fonmon]]",
        "Yn 1917 aeth y castell drwy briodas i Syr Seymour Boothby, a bu ei ŵyr, Syr Brooke Boothby, yn byw yno nes iddo ei werthu yn 2019.[[cite:cb19-cadw-fonmon]] Felly bu pobl yn byw o fewn y muriau a gododd y St Johns tua 1200 uwchben y ceunant am dros wyth gan mlynedd.[[cite:cb19-cadw-fonmon]]",
        "-> town-barry.html | Y Barri, ar hyd yr arfordir",
        "-> place-st-donats-castle.html | Castell Sain Dunwyd, castell arall y mae pobl yn byw ynddo yn y Fro",
        "-> place-old-beaupre-castle.html | Hen Gastell y Bewpyr",
    ])


LONG["craig-ruperra-motte"] = dict(
    en=[
        "High on the wooded ridge of Craig Ruperra, above Ruperra Castle, a great round mound of earth stands inside the banks of a hillfort far older than itself. This is Craig Ruperra Motte, a medieval castle mound raised on the highest point of the ridge, within an Iron Age fort, with wide views on every side.[[cite:cb19-cadw-ruperra-motte]] No chronicle names it and no stone tower ever stood on it, yet Cadw holds the hill to be of national importance as a defended site of many periods, a place that people chose to hold again and again over more than two thousand years.[[cite:cb19-cadw-ruperra-motte,cb19-clark-ruperra]]",
        "|| Stands | On the top of the Coed Craig Ruperra ridge, in the community of Rudry[[cite:cb19-cadw-ruperra-motte]]",
        "|| What it is | A medieval castle motte inside an Iron Age hillfort[[cite:cb19-cadw-ruperra-motte]]",
        "|| Size | 6 metres high and 12 metres across the top[[cite:cb19-cadw-ruperra-motte]]",
        "|| Protected | A scheduled monument since 3 December 1997[[cite:cb19-cadw-ruperra-motte]]",
        "## A Hill Above the Rhymney",
        "Craig Ruperra rises at the eastern edge of old Glamorgan, where the river Rhymney forms the boundary of the parish of Rudry and, beyond it, the land of Monmouthshire begins.[[cite:cb19-lewis-rudry]] Samuel Lewis described Rudry in 1849 as a parish in a mountain valley, much of it open and uncultivated, named for the many yew trees near its village, with wide views from its higher ground over part of Monmouthshire.[[cite:cb19-lewis-rudry]] Lead ore was found in its white limestone, and lime was burnt and coal dug for the people round about.[[cite:cb19-lewis-rudry]]",
        "The ridge is so much a part of the shape of the land that one writer used it to describe the whole county. Glamorgan, he said, was like a porpoise in the act of diving: Roath was its mouth, Ruperra its prominent snout, the uplands of Blaenrhymni and Waun Cae Gurwen its fins, and Gower its outstretched tail.[[cite:cb19-clark-morgan]] From the hillfort of Pen y Park Newydd in Monmouthshire, the traveller William Coxe looked north-west and saw ‘the castellated mansion and rich groves of Ruperra, connected with the chain of hills in Glamorganshire’.[[cite:cb11-coxe-ruperra]]",
        "## The Fort of the Britons",
        "Long before any castle, the Britons of the Iron Age made the ridge a fortress. Their hillfort dates from somewhere between about 800 BC and AD 74, the years before the Romans came.[[cite:cb19-cadw-ruperra-motte]] On the south side a steep natural slope was defence enough. On the gentler north slope and at both ends of the ridge they dug more than one line of banks and ditches, so that an enemy had to cross rampart after rampart to reach the top.[[cite:cb19-cadw-ruperra-motte]] From here they could watch the valley of the Rhymney and the lowlands running down to the sea.[[cite:cb19-cadw-ruperra-motte]]",
        "## The Mound on the Summit",
        "Centuries later new builders came to the same hilltop and raised a motte, a castle mound of earth, at the very highest point of the ridge, inside the old fort.[[cite:cb19-cadw-ruperra-motte]] It stands 6 metres high and 12 metres across the top.[[cite:cb19-cadw-ruperra-motte]] Such a mound would once have carried a tower of timber, with the old ramparts of the hillfort serving as an outer defence.",
        "G. T. Clark, who knew the castles of south-east Wales better than anyone in his day, was struck by it. ‘On the hill above Ruperra’, he wrote, ‘is a very large and very perfect moated mound, but without any trace or tradition of masonry.’[[cite:cb19-clark-ruperra]] He set it among the mounds and small castles that ringed Newport, Greenfield and Rogeston on the Ebbw and the mound at Castleton.[[cite:cb19-clark-ruperra]] He also noted what made this edge of the country so hard to hold. Beyond the Rhymney, the protection of the Norman valleys of the Usk and the Wye came to an end, and the hill country of Glamorgan held a Welsh people ever ready to help their own kin, who often came down into the lordship from the north-west.[[cite:cb19-clark-ruperra]]",
        "The Normans themselves, Clark wrote, all lived in the open and fertile strip of land between the mountains and the sea, and their castles there stand so close together that it is hard to see how the people around them lived.[[cite:cb19-clark-ruperra]] A mound on a high ridge like Craig Ruperra looked out from the edge of that strip towards the hills.",
        "## Between Two Welsh Lordships",
        "No record names the builder of the motte, or the year it was raised, and I will not guess. What the sources do show is the country it stood in. West of the Rhymney lay the hills of Senghennydd, held by Welsh lords long after the Normans took the coast. Ifor Bach, lord of Senghennydd, was short of stature but no man excelled him in daring, and in 1158 he carried off the Earl of Gloucester, his countess and their son from Cardiff Castle itself to make his own terms.[[cite:cb14-lloyd-senghenydd]] His line held Senghennydd until 1267, when Gruffudd ap Rhys, the last of his house, was taken prisoner at Cardiff, and the next year Gilbert de Clare began the great castle of Caerphilly.[[cite:cb14-lloyd-senghenydd]]",
        "East of the river lay Gwynllŵg, which stretched from the Rhymney to the Usk.[[cite:cb18-lloyd-gwynllwg]] Its Welsh lords, the line of Caerleon, kept a castle of their own at Machen, on twin rocks above the Rhymney under Mynydd Machen, within sight of Craig Ruperra. Welsh tradition holds that Maredudd Gethin built it before 1201.[[cite:cb18-cadw-machen]] Gilbert Marshal seized Morgan ap Hywel’s castle of Machen in 1236, but it was afterwards given back, and Morgan’s grandson Maredudd ap Gruffudd held it after him.[[cite:cb18-lloyd-machen]] Craig Ruperra stood on the border between these two Welsh lordships, and the mound on its summit watched over both.",
        "-> place-castell-machen.html | Castell Machen, across the Rhymney",
        "-> place-caerffili.html | Caerphilly, the great castle to the west",
        "-> place-senghennydd.html | Senghennydd",
        "## A Summerhouse for Ruperra",
        "The hilltop found a new use in the 18th century. Below it, Sir Thomas Morgan had built Ruperra Castle about 1626, a house in the form of a castle, where Charles I stayed in July 1645.[[cite:cb11-cadw-ruperra,cb11-phil-ruperra]] The Morgans of Machen and Tredegar later owned the house, and they turned the old motte into a garden feature.[[cite:cb11-cadw-ruperra,cb19-cadw-ruperra-motte]] They built a ramp up its west side, held in by a dry-stone wall, levelled its top perfectly and ringed it with a low parapet wall. On the summit they raised a two-storey summerhouse for Ruperra Castle.[[cite:cb19-cadw-ruperra-motte]] Some of its cobbled paving and the foundations of buildings can still be seen.[[cite:cb19-cadw-ruperra-motte]]",
        "So the mound that may once have carried a watchtower became a place to sit and look out over the woods and the Rhymney valley, with the Morgans’ great house below.",
        "The house itself had a long life after that, but not a happy end. Troops were billeted there after Dunkirk, and in December 1941 a fire gutted it. It has stood empty ever since.[[cite:cb11-cadw-ruperra]]",
        "-> place-ruperra-castle.html | Ruperra Castle, the house below the hill",
        "## Craig Ruperra Today",
        "Cadw scheduled the hillfort and motte on 3 December 1997. It holds them to be of national importance as a defended site of many periods, with well-kept remains of an Iron Age hillfort, a medieval motte and 18th-century garden features all on one hilltop.[[cite:cb19-cadw-ruperra-motte]] The site is in good condition and keeps great promise for the future: there is a strong chance that evidence of when and how each part was built, and of how it was used, still lies in the ground.[[cite:cb19-cadw-ruperra-motte]]",
        "Today the ridge is wooded, and the mound rises among the trees above the ruin of Ruperra Castle. It is worth the climb, for the view still shows why the Britons, the builders of the motte and the Morgans all wanted this hilltop.[[cite:cb19-cadw-ruperra-motte]]",
        "-> town-caerphilly.html | The town of Caerphilly",
    ],
    cy=[
        "Yn uchel ar grib goediog Craig Rhiwperra, uwchben Castell Rhiwperra, saif twmpath crwn mawr o bridd o fewn cloddiau bryngaer sy’n llawer hŷn nag ef. Dyma Fwnt Craig Rhiwperra, twmpath castell canoloesol a godwyd ar bwynt uchaf y grib, o fewn caer o Oes yr Haearn, â golygfeydd eang ar bob tu.[[cite:cb19-cadw-ruperra-motte]] Nid yw’r un cronicl yn ei enwi ac ni safodd tŵr carreg arno erioed, eto mae Cadw yn cyfrif y bryn o bwys cenedlaethol fel safle amddiffynnol o sawl cyfnod, lle y dewisodd pobl ei ddal dro ar ôl tro dros fwy na dwy fil o flynyddoedd.[[cite:cb19-cadw-ruperra-motte,cb19-clark-ruperra]]",
        "|| Saif | Ar ben crib Coed Craig Rhiwperra, yng nghymuned Rhydri[[cite:cb19-cadw-ruperra-motte]]",
        "|| Beth yw | Mwnt castell canoloesol o fewn bryngaer o Oes yr Haearn[[cite:cb19-cadw-ruperra-motte]]",
        "|| Maint | 6 metr o uchder a 12 metr ar draws ei ben[[cite:cb19-cadw-ruperra-motte]]",
        "|| Gwarchodir | Heneb gofrestredig ers 3 Rhagfyr 1997[[cite:cb19-cadw-ruperra-motte]]",
        "## Bryn uwchben Rhymni",
        "Cyfyd Craig Rhiwperra ar ymyl ddwyreiniol hen Forgannwg, lle mae afon Rhymni yn ffin i blwyf Rhydri a, thu hwnt iddi, mae tir Sir Fynwy yn dechrau.[[cite:cb19-lewis-rudry]] Disgrifiodd Samuel Lewis Rydri yn 1849 fel plwyf mewn dyffryn mynyddig, llawer ohono’n agored a heb ei drin, wedi’i enwi ar ôl yr ywennod niferus ger ei bentref, â golygfeydd eang o’i dir uwch dros ran o Sir Fynwy.[[cite:cb19-lewis-rudry]] Cafwyd mwyn plwm yn ei galchfaen wen, a llosgid calch a chloddio glo i’r bobl o amgylch.[[cite:cb19-lewis-rudry]]",
        "Mae’r grib yn gymaint rhan o siâp y tir fel y defnyddiodd un awdur hi i ddisgrifio’r sir gyfan. Roedd Morgannwg, meddai, fel llamhidydd yn plymio: y Rhath oedd ei geg, Rhiwperra ei drwyn amlwg, ucheldiroedd Blaenrhymni a Waun Cae Gurwen ei esgyll, a Gŵyr ei gynffon estynedig.[[cite:cb19-clark-morgan]] O fryngaer Pen y Park Newydd yn Sir Fynwy edrychodd y teithiwr William Coxe tua’r gogledd-orllewin a gweld ‘the castellated mansion and rich groves of Ruperra, connected with the chain of hills in Glamorganshire’.[[cite:cb11-coxe-ruperra]]",
        "## Caer y Brythoniaid",
        "Ymhell cyn unrhyw gastell, gwnaeth Brythoniaid Oes yr Haearn y grib yn gaer. Mae eu bryngaer yn dyddio o rywbryd rhwng tua 800 CC a 74 OC, y blynyddoedd cyn dyfodiad y Rhufeiniaid.[[cite:cb19-cadw-ruperra-motte]] Ar yr ochr ddeheuol roedd llethr serth naturiol yn ddigon o amddiffyn. Ar y llethr gogleddol mwy graddol ac ym mhob pen i’r grib cloddiasant fwy nag un llinell o gloddiau a ffosydd, fel bod rhaid i elyn groesi rhagfur ar ôl rhagfur i gyrraedd y copa.[[cite:cb19-cadw-ruperra-motte]] O’r fan hon gallent wylio dyffryn Rhymni a’r iseldir yn rhedeg i lawr at y môr.[[cite:cb19-cadw-ruperra-motte]]",
        "## Y Twmpath ar y Copa",
        "Ganrifoedd yn ddiweddarach daeth adeiladwyr newydd i’r un pen bryn a chodi mwnt, twmpath castell o bridd, ar union bwynt uchaf y grib, o fewn yr hen gaer.[[cite:cb19-cadw-ruperra-motte]] Saif 6 metr o uchder a 12 metr ar draws ei ben.[[cite:cb19-cadw-ruperra-motte]] Byddai twmpath fel hwn wedi cario tŵr pren unwaith, a hen ragfuriau’r fryngaer yn amddiffynfa allanol.",
        "Trawyd G. T. Clark, a adwaenai gestyll de-ddwyrain Cymru’n well na neb yn ei ddydd, ganddo. ‘On the hill above Ruperra’, ysgrifennodd, ‘is a very large and very perfect moated mound, but without any trace or tradition of masonry.’[[cite:cb19-clark-ruperra]] Gosododd ef ymhlith y twmpathau a’r cestyll bychain o amgylch Casnewydd, Greenfield a Rogeston ar Ebwy a’r twmpath yng Nghas-bach.[[cite:cb19-clark-ruperra]] Nododd hefyd beth a wnâi’r ymyl hon o’r wlad mor anodd ei dal. Y tu hwnt i Rymni darfu gwarchodaeth dyffrynnoedd Normanaidd Wysg a Gwy, ac roedd gwlad fryniog Morgannwg yn dal pobl Gymreig a oedd bob amser yn barod i helpu eu tylwyth, a ddeuai’n aml i lawr i’r arglwyddiaeth o’r gogledd-orllewin.[[cite:cb19-clark-ruperra]]",
        "Trigai’r Normaniaid eu hunain, meddai Clark, yn y llain agored, ffrwythlon o dir rhwng y mynyddoedd a’r môr, ac mae eu cestyll yno mor agos at ei gilydd fel ei bod yn anodd gweld sut y bu’r bobl o’u hamgylch yn byw.[[cite:cb19-clark-ruperra]] Edrychai twmpath ar grib uchel fel Craig Rhiwperra allan o ymyl y llain honno tua’r bryniau.",
        "## Rhwng Dwy Arglwyddiaeth Gymreig",
        "Nid oes cofnod yn enwi adeiladydd y mwnt, na’r flwyddyn y’i codwyd, ac ni fynnaf ddyfalu. Yr hyn a ddengys y ffynonellau yw’r wlad y safai ynddi. I’r gorllewin o Rymni roedd bryniau Senghennydd, a ddaliwyd gan arglwyddi Cymreig ymhell wedi i’r Normaniaid gymryd yr arfordir. Roedd Ifor Bach, arglwydd Senghennydd, yn fyr o gorff ond nid oedd neb yn rhagori arno mewn beiddgarwch, ac yn 1158 cipiodd Iarll Caerloyw, ei iarlles a’u mab o Gastell Caerdydd ei hun i wneud ei delerau ei hun.[[cite:cb14-lloyd-senghenydd]] Daliodd ei linach Senghennydd hyd 1267, pan ddaliwyd Gruffudd ap Rhys, yr olaf o’i dŷ, yn garcharor yng Nghaerdydd, a’r flwyddyn wedyn dechreuodd Gilbert de Clare gastell mawr Caerffili.[[cite:cb14-lloyd-senghenydd]]",
        "I’r dwyrain o’r afon roedd Gwynllŵg, a ymestynnai o Rymni i Wysg.[[cite:cb18-lloyd-gwynllwg]] Cadwai ei harglwyddi Cymreig, llinach Caerllion, gastell eu hunain ym Machen, ar ddwy graig uwchben Rhymni dan Fynydd Machen, o fewn golwg Craig Rhiwperra. Yn ôl traddodiad Cymru, Maredudd Gethin a’i cododd cyn 1201.[[cite:cb18-cadw-machen]] Cipiodd Gilbert Marshal gastell Machen Morgan ap Hywel yn 1236, ond fe’i rhoddwyd yn ôl wedyn, a daliodd Maredudd ap Gruffudd, ŵyr Morgan, ef ar ei ôl.[[cite:cb18-lloyd-machen]] Safai Craig Rhiwperra ar y ffin rhwng y ddwy arglwyddiaeth Gymreig hyn, a gwyliai’r twmpath ar ei chopa dros y ddwy.",
        "-> place-castell-machen.html | Castell Machen, dros afon Rhymni",
        "-> place-caerffili.html | Caerffili, y castell mawr i’r gorllewin",
        "-> place-senghennydd.html | Senghennydd",
        "## Tŷ Haf i Riwperra",
        "Cafodd pen y bryn ddefnydd newydd yn y 18fed ganrif. Islaw iddo roedd Syr Thomas Morgan wedi codi Castell Rhiwperra tua 1626, tŷ ar ffurf castell, lle’r arhosodd Siarl I ym mis Gorffennaf 1645.[[cite:cb11-cadw-ruperra,cb11-phil-ruperra]] Yn ddiweddarach Morganiaid Machen a Thredegar oedd biau’r tŷ, a throesant yr hen fwnt yn nodwedd gardd.[[cite:cb11-cadw-ruperra,cb19-cadw-ruperra-motte]] Codasant ramp i fyny ei ochr orllewinol, wedi’i ddal gan wal gerrig sych, gwastatáu ei ben yn berffaith a’i amgylchynu â mur parapet isel. Ar y copa codasant dŷ haf deulawr i Gastell Rhiwperra.[[cite:cb19-cadw-ruperra-motte]] Mae peth o’i balmant cobls a sylfeini adeiladau i’w gweld o hyd.[[cite:cb19-cadw-ruperra-motte]]",
        "Felly trodd y twmpath a fu efallai unwaith yn cario tŵr gwylio yn lle i eistedd ac edrych allan dros y coed a dyffryn Rhymni, a thŷ mawr y Morganiaid islaw.",
        "Cafodd y tŷ ei hun oes hir wedi hynny, ond nid diwedd hapus. Lletywyd milwyr yno wedi Dunkirk, ac ym mis Rhagfyr 1941 llosgwyd ei du mewn gan dân. Bu’n wag byth ers hynny.[[cite:cb11-cadw-ruperra]]",
        "-> place-ruperra-castle.html | Castell Rhiwperra, y tŷ dan y bryn",
        "## Craig Rhiwperra Heddiw",
        "Cofrestrodd Cadw y fryngaer a’r mwnt ar 3 Rhagfyr 1997. Barn Cadw yw eu bod o bwys cenedlaethol fel safle amddiffynnol o sawl cyfnod, gydag olion bryngaer o Oes yr Haearn, mwnt canoloesol a nodweddion gardd o’r 18fed ganrif mewn cyflwr da i gyd ar un pen bryn.[[cite:cb19-cadw-ruperra-motte]] Mae’r safle mewn cyflwr da ac yn addawol iawn at y dyfodol: mae’n debyg iawn fod tystiolaeth o bryd a sut y codwyd pob rhan, a sut y’i defnyddiwyd, yn gorwedd yn y ddaear o hyd.[[cite:cb19-cadw-ruperra-motte]]",
        "Heddiw mae’r grib yn goediog, a’r twmpath yn codi ymhlith y coed uwchben adfail Castell Rhiwperra. Mae’n werth y dringo, oherwydd mae’r olygfa’n dal i ddangos pam yr oedd y Brythoniaid, adeiladwyr y mwnt a’r Morganiaid i gyd am gael y pen bryn hwn.[[cite:cb19-cadw-ruperra-motte]]",
        "-> town-caerphilly.html | Tref Caerffili",
    ])


PLACES = [
    ("craig-ruperra-motte", "Craig Ruperra Motte", "Mwnt Craig Rhiwperra", "medieval", 51.5738, -3.12215, "medieval", "castle", "",
     "A medieval castle mound on the highest point of the Craig Ruperra ridge above the Rhymney, raised inside an Iron Age hillfort and later crowned with a summerhouse for Ruperra Castle.",
     "Twmpath castell canoloesol ar bwynt uchaf crib Craig Rhiwperra uwchben Rhymni, a godwyd o fewn bryngaer o Oes yr Haearn ac a goronwyd wedyn â thŷ haf i Gastell Rhiwperra."),
    ("crickhowell-castle", "Crickhowell Castle", "Castell Crucywel", "medieval", 51.85724, -3.13764, "12th century", "castle", "",
     "The castle of the Turbervilles and Pauncefotes by the Usk at Crickhowell, a great mound with a stone shell keep and joined round and square towers, left in ruins in the war of Owain Glyndŵr.",
     "Castell y Turbervilles a’r Pauncefotes ger Wysg yng Nghrucywel, twmpath mawr â gorthwr cragen o garreg a thyrau crwn a sgwâr cydiedig, a adawyd yn adfail yn rhyfel Owain Glyndŵr."),
    ("dyserth-castle", "Dyserth Castle", "Castell Diserth", "medieval", 53.30767, -3.41249, "1241", "castle", "",
     "Henry III’s castle on the rock above Dyserth church, built in 1241 to hold the Perfeddwlad, besieged for years and taken by storm and destroyed by Llywelyn ap Gruffudd on 4 August 1263.",
     "Castell Harri III ar y graig uwchben eglwys Diserth, a godwyd yn 1241 i ddal y Berfeddwlad, a fu dan warchae am flynyddoedd ac a gipiwyd ac a ddinistriwyd gan Lywelyn ap Gruffudd ar 4 Awst 1263."),
    ("fonmon-castle", "Fonmon Castle", "Castell Ffwl-y-mwn", "medieval", 51.4037, -3.3708, "c. 1200", "castle", "",
     "A castle of the St Johns near Rhoose, built about 1200 above a ravine and lived in ever since, bought by Colonel Philip Jones in 1656 and given fine Rococo rooms in the 1760s.",
     "Castell y St Johns ger y Rhws, a godwyd tua 1200 uwchben ceunant ac y bu pobl yn byw ynddo byth ers hynny, a brynwyd gan y Cyrnol Philip Jones yn 1656 ac a gafodd ystafelloedd Rococo hardd yn y 1760au."),
]

PHOTOS = {
    "craig-ruperra-motte": ("Old motte on Craig Ruperra (geograph 2833157).jpg", "The old motte on the summit of Craig Ruperra",
                            "Yr hen fwnt ar gopa Craig Rhiwperra", "Jeremy Bolwell, CC BY-SA 2.0"),
    "crickhowell-castle": ("Crickhowell Castle 01.jpg", "The joined towers and mound of Crickhowell Castle",
                           "Tyrau cydiedig a thwmpath Castell Crucywel", "Niki.L, CC BY-SA 4.0"),
    "dyserth-castle": ("Remains Of Dyserth Castle, Flintshire.jpeg", "The remains of Dyserth Castle on its rock, drawn by Henry Gastineau in 1831",
                       "Olion Castell Diserth ar ei graig, a dynnwyd gan Henry Gastineau yn 1831",
                       "Henry Gastineau and J. C. Varrall, 1831; National Library of Wales, public domain"),
    "fonmon-castle": ("Castell Ffwl-y-mwn.jpg", "Fonmon Castle, with its battlements and grey render",
                      "Castell Ffwl-y-mwn, â’i fylchfuriau a’i rendr llwyd", "Stewart Black, CC BY 2.0"),
}
