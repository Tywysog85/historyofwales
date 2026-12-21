"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b20:
Llangynwyd Castle (new place "llangynwyd-castle"), Llantrisant Castle (new place "llantrisant-castle"), Mathrafal, the royal
seat of the princes of Powys (place id "mathrafal", place-mathrafal.html) and Mold Castle on Bailey Hill (new place
"mold-castle"; the older place "mold" is Bryn yr Ellyllon and the gold cape). Same format as src/place_long.py. The old
LONG/GROW/ADD text for Mathrafal was rewritten whole here and taken out of place_long_kings.py, place_grow_kings.py and
five_b31a.py (their CITES stay). The short place text in places3.py stays.

New sources, prefix cb20-, each opened and read on 7 December 2026: T. C. Evans (Cadrawd), History of Llangynwyd Parish
(1887); G. T. Clark, The Land of Morgan (1883); J. E. Lloyd, A History of Wales (1911), vols. I and II; Thomas Pennant,
Tours in Wales (1883 edition), vols. I, II and III; Samuel Lewis, A Topographical Dictionary of Wales (1849, British
History Online: Llantrissent, Meivod, Llanvair, Mold); the Gatehouse gazetteer records for Llangynwyd (416), Llantrisant
(419) and Bailey Hill, Mold (334), which quote the Coflein, Heneb (Glamorgan-Gwent and Clwyd-Powys trusts) and Cadw
scheduling texts. Older keys (cb16-, g1b-, g11-, b3f-, cp-, e2-, g08- ...) are reused for what their notes say.
Left out for want of a source that could be opened: the 1906 dig at Llangynwyd (only its year is known), any modern
excavation report for Llantrisant, and the Mold castle dates in Lewis that Lloyd places at another Gwyddgrug.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_GH = "https://www.gatehouse-gazetteer.info/Welshsites/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_CLARK = ("G. T. Clark (London: Whiting, 1883); Internet Archive", "G. T. Clark (Llundain: Whiting, 1883); Internet Archive")
_CAD = ("T. C. Evans (Cadrawd) (Llanelly, 1887); Internet Archive", "T. C. Evans (Cadrawd) (Llanelli, 1887); Internet Archive")
_GHBY = ("Philip Davis, The Gatehouse gazetteer of medieval castles", "Philip Davis, gasetïr cestyll canoloesol Gatehouse")

# ---------- Llangynwyd ----------
_s("cb20-gh-llangynwyd", "Gatehouse, Llangynwyd", "Gatehouse, Llangynwyd", "Llangynwyd Castle (The Gatehouse Record, no. 416)", *_GHBY,
   "Quoting Coflein (RCAHMW 1991), the Glamorgan-Gwent Archaeological Trust and Cadw’s scheduling report (GM085): the centre "
   "of the upland lordship of the lords of Glamorgan in the cantref of Gorfynydd, thought to have been annexed by 1147; first "
   "mentioned in 1246 but thought to be a twelfth-century foundation; devastated in 1257 and rebuilt; burned in the risings of "
   "1294–5 and apparently not restored; partly excavated in 1906; on the tip of a steep-sided spur between two streams; a "
   "heart-shaped walled inner court some 35–37 m across with a mighty rock-cut ditch and a great counterscarp bank on the west and "
   "south; an outer court 80–90 m deep closed by a 120 m arc of rampart and ditch; the inner wall poorly built and perhaps older "
   "than 1257; a great twin-towered gatehouse, probably of about 1262–3, compared to the great gatehouse of Caerphilly; a "
   "D-shaped tower in the same style just north of it; perhaps first a ringwork; some courses of the gatehouse towers survive.",
   "Gan ddyfynnu Coflein (CBHC 1991), Ymddiriedolaeth Archaeolegol Morgannwg-Gwent ac adroddiad cofrestru Cadw (GM085): canolfan "
   "arglwyddiaeth ucheldir arglwyddi Morgannwg yng nghantref Gorfynydd, a gipiwyd erbyn 1147 yn ôl pob tebyg; fe’i crybwyllir "
   "gyntaf yn 1246 ond credir ei fod o’r ddeuddegfed ganrif; fe’i difrodwyd yn 1257 a’i ailgodi; fe’i llosgwyd yng ngwrthryfeloedd "
   "1294–5 ac nid ymddengys iddo gael ei adfer; cloddiwyd rhan ohono yn 1906; ar flaen esgair serth rhwng dwy nant; cwrt mewnol "
   "â mur ar ffurf calon, rhyw 35–37 m ar draws, gyda ffos fawr wedi’i thorri yn y graig a chlawdd allanol mawr ar y gorllewin a’r "
   "de; cwrt allanol 80–90 m o ddyfnder wedi’i gau gan fwa 120 m o ragfur a ffos; mur y cwrt mewnol wedi’i godi’n wael, ac efallai’n "
   "hŷn na 1257; porthdy mawr â dau dŵr, tua 1262–3 yn ôl pob tebyg, a gymharwyd â phorthdy mawr Caerffili; tŵr siâp D yn yr un "
   "dull ychydig i’r gogledd ohono; cylchfur efallai i ddechrau; mae rhai cyrsiau o dyrau’r porthdy’n aros.",
   _GH + "416.html")
_s("cb20-cadrawd-castle", "Cadrawd, Llangynwyd", "Cadrawd, Llangynwyd", "History of Llangynwyd Parish, pp. 34–35: The Old Castle", *_CAD,
   "The castle stood in one of the most secluded spots in the parish, a little over a quarter of a mile from the church, hardly "
   "seen from any road; in a deep glen with a stream on each side, uniting below the castle ground, which fed a deep moat round "
   "the whole; about two acres, more with the entrenched field beside it; Rice Merrick (1578) named seven castles on the "
   "mountains of Glamorgan, Llangynwyd among them, called Castell Coch; some held it was built on an older camp by the Welsh of "
   "these hills; built of stone found on the spot, with little lime; a single court flanked by towers, the hall and rooms against "
   "the outer walls, a wet and a dry moat, a drawbridge and a barbican on the field to the west; tradition of a passage to "
   "Pontrhydycyff about two miles away and of an iron chest of treasure guarded by a spirit that blew out the seeker’s light; "
   "the ruin clothed with ferns, wild raspberry, mountain ash, angelica and other plants.",
   "Safai’r castell yn un o’r mannau mwyaf diarffordd yn y plwyf, ychydig dros chwarter milltir o’r eglwys, prin i’w weld o unrhyw "
   "ffordd; mewn glyn dwfn gyda nant bob ochr, yn uno islaw tir y castell, a fwydai ffos ddofn o’i amgylch; tua dwy erw, mwy gyda’r "
   "cae caerog wrth ei ymyl; enwodd Rhys Meurug (1578) saith castell ar fynyddoedd Morgannwg, Llangynwyd yn eu plith, a elwid "
   "Castell Coch; tybiai rhai iddo gael ei godi ar wersyll hŷn gan Gymry’r bryniau hyn; wedi’i godi o gerrig y fan, heb fawr o "
   "galch; un cwrt â thyrau o boptu, y neuadd a’r ystafelloedd yn erbyn y muriau allanol, ffos wlyb a ffos sych, pont godi a "
   "barbican ar y cae i’r gorllewin; traddodiad am dwnnel i Bontrhydycyff tua dwy filltir i ffwrdd ac am gist haearn o drysor dan "
   "warchod ysbryd a chwythodd gannwyll y ceisiwr; yr adfail dan redyn, mafon gwyllt, cerddin, llysiau’r angel a phlanhigion eraill.",
   _AO + "historyllangynw00evangoog")
_s("cb20-cadrawd-lordship", "Cadrawd, Llangynwyd", "Cadrawd, Llangynwyd", "History of Llangynwyd Parish, pp. 4–7: The Lordship of Llangynwyd, or Tir Iarll", *_CAD,
   "The parish was once as wide as the lordship of Llangynwyd, whose popular name was Tir Iarll, taking in Margam, Pyle, Kenfig "
   "and Betws; Fitzhamon kept it for himself; Robert, Earl of Gloucester, cut it down by his great grant to Margam Abbey, and "
   "Tir Iarll, the Earl’s Land, shrank to the parishes of Llangynwyd and Betws; the earliest inquisition, of 1262 (46 Henry III), "
   "the ‘Extent de Langunite’, was sworn by twelve jurors, Gruffudd ap Rhys, William ab Iorwerth, Roger ap Gruffudd, Owain ab "
   "Iorwerth, Llywelyn ab Ifor, Tudur ap Rhys, Rhys ab Owain, Owain ap Rhys, Caradog ap Gwallter, Madog Fychan, Iorwerth ap "
   "Goronwy and Hywel ap Phylip, and found eighty houses destroyed in the war; the earls let the men of the hills keep their own "
   "customs and the de Clares endowed the bardic chair of Tir Iarll; in the account of Bartholomew de Badlesmere for 2 Edward II "
   "the men of Tir Iarll were fined 200 marks and the men of Neath 400 for rising against the king; the survey of 8 September "
   "1650, under Philip, Earl of Pembroke, found two courts leet a year, on 1 May and 29 September, common of pasture for the "
   "tenants on Forest Fawr of about 500 acres, the tenants mustering in arms before Sir Thomas Mansel, and a ruined wall said "
   "to have been a castle.",
   "Bu’r plwyf unwaith mor eang ag arglwyddiaeth Llangynwyd, a’i henw cyffredin oedd Tir Iarll, gan gynnwys Margam, y Pîl, Cynffig "
   "a Betws; cadwodd Fitzhamon hi iddo’i hun; torrodd Robert, Iarll Caerloyw, hi i lawr â’i rodd fawr i Abaty Margam, a chrebachodd "
   "Tir Iarll i blwyfi Llangynwyd a Betws; tyngwyd yr arolwg cynharaf, ‘Extent de Langunite’ 1262 (46 Harri III), gan ddeuddeg "
   "rheithiwr, Gruffudd ap Rhys, William ab Iorwerth, Roger ap Gruffudd, Owain ab Iorwerth, Llywelyn ab Ifor, Tudur ap Rhys, Rhys "
   "ab Owain, Owain ap Rhys, Caradog ap Gwallter, Madog Fychan, Iorwerth ap Goronwy a Hywel ap Phylip, a chafwyd bod pedwar ugain "
   "o dai wedi’u dinistrio yn y rhyfel; gadawodd yr ieirll i wŷr y bryniau gadw eu harferion eu hunain a gwaddolodd y de Clares "
   "gadair farddol Tir Iarll; yng nghyfrif Bartholomew de Badlesmere am 2 Edward II dirwywyd gwŷr Tir Iarll 200 marc a gwŷr "
   "Castell-nedd 400 am godi yn erbyn y brenin; cafodd arolwg 8 Medi 1650, dan Philip, Iarll Penfro, ddau lys lît y flwyddyn, ar 1 "
   "Mai a 29 Medi, hawl pori i’r tenantiaid ar Fforest Fawr o tua 500 erw, y tenantiaid yn ymgynnull dan arfau gerbron Syr Thomas "
   "Mansel, a mur adfeiliedig y dywedid ei fod yn gastell.",
   _AO + "historyllangynw00evangoog")
_s("cb20-cadrawd-chair", "Cadrawd, Llangynwyd", "Cadrawd, Llangynwyd", "History of Llangynwyd Parish, pp. 68–69: The Chair of Tir Iarll", *_CAD,
   "Cadrawd prints the account in the Iolo Manuscripts: the Chair of Tir Iarll was set up by Morgan, lord of Aberavon; ‘the last "
   "Earl of Clare but one’ endowed it with plough land in Betws, Llangynwyd and Llangeinor and summer grazing from 1 May to 1 "
   "November; it was held by turns at the churches of Betws and Llangynwyd, most often on the green of Betws, the mound of Crug y "
   "Diwlith and the green of Baiden; it was under the protection of Gilbert de Clare, who renewed the old privileges of the "
   "bards and poets of Wales; every bard and minstrel skilled in the nine rules of verse who came before it had the lord’s "
   "protection. Elsewhere (p. 47) Cadrawd describes Crug y Diwlith, a great mound on Margam mountain about two and a half "
   "miles west of Llangynwyd church, counted one of the seven wonders of Glamorgan, where by tradition no dew was ever seen, and "
   "where the bards of Tir Iarll met on 24 June.",
   "Mae Cadrawd yn argraffu’r hanes yn Llawysgrifau Iolo: sefydlwyd Cadair Tir Iarll gan Forgan, arglwydd Aberafan; gwaddolodd "
   "‘yr Iarll Clare olaf ond un’ hi â thir âr ym Metws, Llangynwyd a Llangeinwyr a phori haf o 1 Mai hyd 1 Tachwedd; fe’i cynhelid "
   "bob yn ail yn eglwysi Betws a Llangynwyd, gan amlaf ar lawnt Betws, twmpath Crug y Diwlith a lawnt y Baidan; roedd dan nawdd "
   "Gilbert de Clare, a adnewyddodd hen freintiau beirdd a phrydyddion Cymru; câi pob bardd a cherddor a fedrai naw rheol cerdd "
   "dafod ac a ddeuai ger ei bron nawdd yr arglwydd. Mewn man arall (t. 47) mae Cadrawd yn disgrifio Crug y Diwlith, twmpath mawr ar "
   "fynydd Margam tua dwy filltir a hanner i’r gorllewin o eglwys Llangynwyd, a gyfrifid yn un o saith rhyfeddod Morgannwg, lle na "
   "welwyd gwlith erioed yn ôl traddodiad, a lle cyfarfyddai beirdd Tir Iarll ar 24 Mehefin.",
   _AO + "historyllangynw00evangoog")
_s("cb20-clark-tiriarll", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 32, 34, 123–124, 148 and 156–157: Tir Iarll", *_CLARK,
   "Fitzhamon’s own share of the conquered land is said to have included as demesne Miskin, Glynrhondda, Tir Iarll and Boverton; "
   "in the inquests of the mid-thirteenth century the jurors at Cardiff were all English, but ‘At Llantrissent and at "
   "Llangonydd all are Welsh’, which shows ‘how completely the Welsh were trusted with the ordinary duties of free-tenants’; in "
   "1262, the young earl being under age, the king committed to Humphrey de Bohun the castles of Usk, Newport, Cardiff, "
   "‘Lantrissan, Langenyth’, Neath and the rest; in July 1297 the men of ‘Tyriarth (Tir-y-iarll)’ had been fined 100 marks with "
   "Countess Joan ‘to be secured in their ancient customs’; in 8 Edward II eleven men of Tir Iarll were let off 50 marks of "
   "their fine for rising.",
   "Dywedir bod cyfran Fitzhamon ei hun o’r tir a gipiwyd yn cynnwys Meisgyn, Glynrhondda, Tir Iarll a Threbefered yn dir "
   "demên; yn arolygon canol y drydedd ganrif ar ddeg Saeson oedd y rheithwyr i gyd yng Nghaerdydd, ond ‘Yn Llantrisant ac yn "
   "Llangynwyd Cymry ydynt i gyd’, sy’n dangos mor llwyr yr ymddiriedid i’r Cymry ddyletswyddau arferol rhydd-ddeiliaid; yn 1262, "
   "a’r iarll ifanc dan oed, rhoddodd y brenin i Humphrey de Bohun gestyll Brynbuga, Casnewydd, Caerdydd, ‘Lantrissan, "
   "Langenyth’, Castell-nedd a’r lleill; yng Ngorffennaf 1297 roedd gwŷr ‘Tyriarth (Tir-y-iarll)’ wedi talu dirwy o 100 marc gyda’r "
   "Iarlles Joan ‘er mwyn sicrhau eu hen arferion’; yn 8 Edward II rhyddhawyd un ar ddeg o wŷr Tir Iarll o 50 marc o’u dirwy am "
   "godi.",
   _AO + "landofmorganbein00clarrich")
_s("cb20-clark-1294", "Clark, Land of Morgan", "Clark, Land of Morgan", "The Land of Morgan, pp. 144–145: the rising of 1294–5", *_CLARK,
   "In 1294 the troubles were great, especially in South Wales; in the spring of 1295 was a general rising, when Madog came down "
   "from Snowdon and burned Caernarfon, another Madog overran Pembroke and Carmarthen, ‘and Morgan of Avan seems at one time to "
   "have gained complete mastery in Glamorgan’; Edward I came south from Conwy in May and June 1295.",
   "Yn 1294 roedd yr helyntion yn fawr, yn enwedig yn y De; yng ngwanwyn 1295 bu gwrthryfel cyffredinol, pan ddaeth Madog i lawr "
   "o Eryri a llosgi Caernarfon, pan oresgynnodd Madog arall Benfro a Chaerfyrddin, ‘ac ymddengys i Forgan o Afan ennill meistrolaeth "
   "lwyr ar Forgannwg ar un adeg’; daeth Edward I i’r de o Gonwy ym Mai a Mehefin 1295.",
   _AO + "landofmorganbein00clarrich")
_s("cb20-lloyd-tiriarll", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 440 note 147 and pp. 721–722 with note 29", *_LLOYD,
   "After the great grants to the Cistercians of Margam, the region around Llangynwyd was cut off from the rest of the lord’s "
   "demesne and came to be known as ‘Tir yr Iarll’, ‘The Earl’s Land’; for the castle destroyed in July 1257 Brut y Tywysogion "
   "has ‘Llan geneu’, but there is no place of that name in Glamorgan, while Llangynwyd, in the lordship of Tir yr Iarll, ‘was "
   "the seat of a castle in 1246’ and is mentioned about 1262 as a manor of the chief lord ‘much injured by war’.",
   "Wedi’r rhoddion mawr i Sistersiaid Margam, torrwyd y fro o amgylch Llangynwyd i ffwrdd o weddill tir demên yr arglwydd a daeth "
   "i’w hadnabod fel ‘Tir yr Iarll’; am y castell a ddinistriwyd yng Ngorffennaf 1257 mae gan Frut y Tywysogion ‘Llan geneu’, ond nid "
   "oes lle o’r enw ym Morgannwg, tra ‘roedd castell’ yn Llangynwyd, yn arglwyddiaeth Tir yr Iarll, yn 1246, a sonnir amdano tua "
   "1262 fel maenor y prif arglwydd ‘a niweidiwyd yn fawr gan ryfel’.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

# ---------- Llantrisant ----------
_s("cb20-gh-llantrisant", "Gatehouse, Llantrisant", "Gatehouse, Llantrisant", "Llantrisant Castle (The Gatehouse Record, no. 419)", *_GHBY,
   "Quoting Coflein (RCAHMW 2000), the Glamorgan-Gwent Archaeological Trust, Whittle (1992) and Cadw’s scheduling report "
   "(GM074): with the church and borough set in a saddle between two hills on the escarpment at the southern edge of the "
   "Glamorgan uplands; a Norman earth and timber castle may have stood on the spur beside the twelfth-century church, but the "
   "present castle was built in 1246, or about 1250, by Richard de Clare, lord of Glamorgan, to hold the hill district of "
   "Meisgyn which he had just won from its Welsh lords; the centre of Meisgyn and Glynrhondda; the borough first mentioned in "
   "1262; captured and despoiled in the wars and risings of the late thirteenth and early fourteenth centuries; repaired and "
   "kept into the fifteenth century, ruinous by the early sixteenth; a small oval court about 30 m by 25 m with great round "
   "towers at north and south; a single 13 m fragment survives of the 14.2 m north tower, probably the ‘Gilguran’ tower, once "
   "called the Raven (Gigfran); traces of the 10–11 m south tower; a doorway half-way up points to a mid-thirteenth-century "
   "date and the height of the wall-walk; the green to the north the probable outer court; the Guildhall may first have been "
   "a medieval court house; guarding the route from the uplands to the lowlands; the church to the west was an aisled Norman church before its "
   "nineteenth-century rebuilding.",
   "Gan ddyfynnu Coflein (CBHC 2000), Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, Whittle (1992) ac adroddiad cofrestru Cadw "
   "(GM074): gyda’r eglwys a’r fwrdeistref mewn bwlch rhwng dau fryn ar y sgarp ar ymyl ddeheuol ucheldir Morgannwg; efallai i "
   "gastell pridd a phren Normanaidd sefyll ar yr esgair wrth yr eglwys o’r ddeuddegfed ganrif, ond codwyd y castell presennol yn "
   "1246, neu tua 1250, gan Richard de Clare, arglwydd Morgannwg, i ddal bro fryniog Meisgyn a enillasai newydd gan ei harglwyddi "
   "Cymreig; canolfan Meisgyn a Glynrhondda; sonnir am y fwrdeistref gyntaf yn 1262; fe’i cipiwyd a’i ysbeilio yn rhyfeloedd a "
   "gwrthryfeloedd diwedd y drydedd ganrif ar ddeg a dechrau’r bedwaredd ar ddeg; fe’i trwsiwyd a’i gadw i’r bymthegfed ganrif, "
   "yn adfail erbyn dechrau’r unfed ganrif ar bymtheg; cwrt hirgrwn bach tua 30 m wrth 25 m gyda thyrau crwn mawr yn y gogledd a’r "
   "de; erys un darn 13 m o’r tŵr gogleddol 14.2 m, y tŵr ‘Gilguran’ yn ôl pob tebyg, a elwid unwaith y Gigfran; olion y tŵr deheuol "
   "10–11 m; mae drws hanner ffordd i fyny yn awgrymu dyddiad canol y drydedd ganrif ar ddeg ac uchder y rhodfa; y llain las i’r "
   "gogledd yw’r cwrt allanol tebygol; efallai mai llys canoloesol oedd Neuadd y Dref i ddechrau; yn gwarchod y ffordd o’r "
   "ucheldir i’r iseldir; eglwys Normanaidd ag eiliau oedd yr eglwys i’r gorllewin cyn ei hailgodi yn y bedwaredd ganrif ar bymtheg.",
   _GH + "419.html")
_s("cb20-lewis-llantrisant", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llantrissent (Llan-tri-sant)", *_LEWIS,
   "Named from the dedication of its church to three saints; when or by whom the castle was first built ‘is not accurately "
   "known’, but it is among those for which Gilbert de Clare, ‘the Red’, did homage to Edward I; Edward II and the younger "
   "Despenser were taken prisoner at or near the town by the queen’s forces; the town in a pass between two high hills, its "
   "whitewashed houses and ‘the dismantled tower of its castle’ conspicuous in the scenery; from the brow of the hill the whole "
   "Vale of Glamorgan is seen; a charter of 20 Edward III; the corporation of the constable of the castle, a steward, a "
   "portreeve, twelve aldermen and the burgesses; the constable chose the portreeve and other officers at the courts leet; the "
   "castle ‘originally comprised two wards, and appears to have been a place of great strength’; in 1829 workmen clearing "
   "rubbish about its foundations found the dungeon which, according to Leland, was once the prison for Miskin and Glynrhondda; "
   "Castella, the old Traherne house, may have been an outpost of the castle; the vicinity ‘indescribably beautiful’, with "
   "the woods of Hensol, Glanelay and Llanharan, the Bristol Channel and ‘the distant hills on the English coast’.",
   "Wedi’i enwi am fod ei eglwys wedi’i chysegru i dri sant; ‘nid yw’n hysbys yn fanwl’ pryd na chan bwy y codwyd y castell gyntaf, "
   "ond mae ymhlith y rhai y gwnaeth Gilbert de Clare, ‘y Coch’, wrogaeth amdanynt i Edward I; daliwyd Edward II a’r Despenser "
   "ieuengaf yn garcharorion yn y dref neu gerllaw gan luoedd y frenhines; y dref mewn bwlch rhwng dau fryn uchel, ei thai gwyngalch "
   "a ‘thŵr datgymaledig ei chastell’ yn amlwg yn y golygfeydd; o ael y bryn gwelir Bro Morgannwg gyfan; siarter 20 Edward III; y "
   "gorfforaeth o gwnstabl y castell, stiward, porthfaer, deuddeg henadur a’r bwrdeisiaid; dewisai’r cwnstabl y porthfaer a "
   "swyddogion eraill yn y llysoedd lît; ‘roedd i’r castell yn wreiddiol ddwy ward, ac ymddengys iddo fod yn lle cadarn iawn’; yn "
   "1829 cafodd gweithwyr a gliriai rwbel o amgylch ei sylfeini y daeargell a fu, yn ôl Leland, yn garchar Meisgyn a Glynrhondda; "
   "efallai mai allbost i’r castell oedd Castella, hen dŷ teulu Traherne; yr ardal yn ‘anhraethol hardd’, gyda choedydd "
   "yr Hensol, Glanelái a Llanharan, Môr Hafren a ‘bryniau pell arfordir Lloegr’.",
   _BHO + "pp98-111")
_s("cb20-clark-llantrisant", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 22, 36, 112, 123–126, 133, 148 and 155–159: Llantrisant", *_CLARK,
   "Llantrisant was one of the six boroughs of Glamorgan, with Cardiff, Cowbridge, Kenfig, Aberavon and Neath; the fragment at "
   "Llantrisant is probably of the reign of Henry III or Edward I, a great age of castle building; at Christmas 1252 a daughter "
   "was born to the Earl of Gloucester at Llantrisant, ‘probably within the castle’; in July 1262 the king committed the "
   "castles, Llantrisant among them, to Humphrey de Bohun, and Philip Basset was to move John de Breos to deliver up Llantrisant "
   "castle to him; in August 1263 the young earl Gilbert had livery of the castles of Cardiff, Newport and Llantrisant; "
   "Llantrisant was among the castles meant to guard private domains rather than the main passes; on 15 July 1297 Walter de "
   "Hacklut, custos, was ordered to complete the gate of the castle of Llantrisant, which he had begun, and the men of Miskin "
   "and Glynrhondda had been fined 500 marks ‘to be secured in their ancient customs’; after 1314 the constable of Llantrisant "
   "castle was paid £13 6s. 8d. a year; in 1316 William Fleming was given the keeping of Llantrisant castle and of the forest of "
   "Miskin as bailiff, and afterwards ‘was executed at Cardiff for treason’; Llywelyn Bren, ‘a landowner on the left bank of "
   "the Taff, within the hill country’, led the rising of 1316, and bail was taken for his wife Llewelina, his sons "
   "and neighbours, among them Goronwy ap Rhys and ‘Res Miskyn’; in July 1242 a quarrel between Hywel ap Maredudd, Rhys ap "
   "Gruffudd and Gilbert de Turberville over a breach of the truce in Miskin and Senghenydd was settled by the earl’s friends, "
   "who held a county court at Cardiff on 28 July and took hostages from the Welshmen.",
   "Roedd Llantrisant yn un o chwe bwrdeistref Morgannwg, gyda Chaerdydd, y Bont-faen, Cynffig, Aberafan a Chastell-nedd; mae’r "
   "darn yn Llantrisant o deyrnasiad Harri III neu Edward I yn ôl pob tebyg, oes fawr codi cestyll; adeg Nadolig 1252 ganed merch i "
   "Iarll Caerloyw yn Llantrisant, ‘yn y castell yn ôl pob tebyg’; yng Ngorffennaf 1262 rhoddodd y brenin y cestyll, Llantrisant yn "
   "eu plith, i Humphrey de Bohun, ac roedd Philip Basset i berswadio John de Breos i drosglwyddo castell Llantrisant iddo; ym mis "
   "Awst 1263 cafodd yr iarll ifanc Gilbert gestyll Caerdydd, Casnewydd a Llantrisant; roedd Llantrisant ymhlith y cestyll a "
   "fwriadwyd i warchod tiroedd preifat yn hytrach na’r prif fylchau; ar 15 Gorffennaf 1297 gorchmynnwyd Walter de Hacklut, y "
   "ceidwad, i orffen porth castell Llantrisant, a ddechreuasai, ac roedd gwŷr Meisgyn a Glynrhondda wedi talu dirwy o 500 marc ‘er "
   "mwyn sicrhau eu hen arferion’; wedi 1314 telid £13 6s. 8c. y flwyddyn i gwnstabl castell Llantrisant; yn 1316 rhoddwyd castell "
   "Llantrisant a fforest Meisgyn i ofal William Fleming yn feili, ac wedyn ‘fe’i dienyddiwyd yng Nghaerdydd am frad’; arweiniodd Llywelyn Bren, ‘tirfeddiannwr ar lan chwith afon Taf, yn y "
   "wlad fryniog’, wrthryfel 1316, a chymerwyd meichiau dros ei wraig Llewelina, ei feibion a’i gymdogion, yn eu plith Goronwy ap "
   "Rhys a ‘Res Miskyn’; yng Ngorffennaf 1242 setlwyd ffrae rhwng Hywel ap Maredudd, Rhys ap Gruffudd a Gilbert de Turberville am "
   "dorri’r cadoediad ym Meisgyn a Senghennydd gan gyfeillion yr iarll, a gynhaliodd lys sir yng Nghaerdydd ar 28 Gorffennaf a "
   "chymryd gwystlon gan y Cymry.",
   _AO + "landofmorganbein00clarrich")
_s("cb20-lloyd-miskin", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 441 and 712 with note 111: Meisgyn", *_LLOYD,
   "After the Norman conquest of Glamorgan the regions of Meisgyn, Glynrhondda and Senghenydd were left in the hands of the "
   "Welsh, who ranged over the wide moorlands with their sheep and cattle; Richard de Clare, ruling Glamorgan since 1240, "
   "expelled Hywel ap Maredudd from Miskin in 1246, ‘so that he was forced to take refuge in Gwynedd and abandon his territory to "
   "the chief lord’; the conquest of Miskin was final, ‘and the earl built there the castle of Llantrisant’.",
   "Wedi i’r Normaniaid oresgyn Morgannwg gadawyd Meisgyn, Glynrhondda a Senghennydd yn nwylo’r Cymry, a grwydrai’r rhosydd eang "
   "gyda’u defaid a’u gwartheg; gyrrodd Richard de Clare, a reolai Forgannwg ers 1240, Hywel ap Maredudd o Feisgyn yn 1246, ‘fel y "
   "gorfu iddo ffoi i Wynedd a gadael ei diriogaeth i’r prif arglwydd’; roedd concwest Meisgyn yn derfynol, ‘a chododd yr iarll yno "
   "gastell Llantrisant’.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

# ---------- Mathrafal ----------
_s("cb20-lloyd1-mathrafal", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. I, p. 249: Mathrafal and Caereinion", *_LLOYD,
   "The castle of Castell Coch, later called Powis Castle, became the principal fortress of southern Powys, but its ancient "
   "capital was in a remoter and safer quarter: ‘Mathrafal, regarded in Welsh mediaeval literature as the “principal seat” of "
   "Powys and one of the three royal residences of Wales, stood on the banks of a tributary of the Vyrnwy, a little above "
   "Meifod. In front was a fertile plain, yielding the necessary produce for the royal kitchen and stable; behind stretched in "
   "wave after wave the rolling hills of the great commote of Caereinion. This was the heart of Southern Powys, where its "
   "princes might hope to find in their direst extremity a refuge from English or Norman attack.’",
   "Daeth Castell Coch, a elwid wedyn yn Gastell Powys, yn brif amddiffynfa de Powys, ond roedd ei hen brifddinas mewn lle mwy "
   "anghysbell a diogel: ‘Safai Mathrafal, a ystyrid yn llenyddiaeth Gymraeg yr Oesoedd Canol yn “brif eisteddfa” Powys ac yn un o "
   "dri llys brenhinol Cymru, ar lan un o lednentydd Efyrnwy, ychydig uwchlaw Meifod. O’i flaen roedd gwastadedd ffrwythlon, yn "
   "rhoi’r cynnyrch angenrheidiol i’r gegin a’r stabl frenhinol; y tu ôl iddo ymestynnai fryniau tonnog cwmwd mawr Caereinion, ton "
   "ar ôl ton. Dyma galon De Powys, lle gallai ei thywysogion obeithio cael noddfa rhag ymosod Saeson neu Normaniaid yn eu cyfyngder "
   "mwyaf.’",
   "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")
_s("cb20-pennant-mathrafal", "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. III, pp. 172–173: Mathrafal", *_PEN,
   "Not far above Meifod two rivers meet, both large streams, ‘in many places black and deep’; soon beyond their junction the "
   "ground rises, and ‘On a steep bank, above one of the rivers, stood Mathrafal, once the seat of the princes of Powys; the "
   "name at present preserved only by a farm-house’; Pennant traced the site of the castle, about two acres, one side guarded "
   "by the steep over the river, the other three by ‘a vast rampart of stone and earth, and a very deep foss’, with ‘a high "
   "exploratory mount’ in one corner, ‘from which is a clear view of all that passes up and down the vale’; after the princes "
   "left it the castle was held, or as Powel says built, by Robert de Vieuxpont, whom Pennant thought had only restored and "
   "strengthened it; Llywelyn ab Iorwerth besieged it, the king came with a great army, and afterwards had the castle "
   "demolished (Pennant prints the year as 1112); in Gwern Ddu, a wood across the river, is a circular entrenchment, and beyond "
   "the other branch a round mount, both linked in early times with the fortress.",
   "Heb fod ymhell uwchlaw Meifod mae dwy afon yn cwrdd, y ddwy’n ffrydiau mawr, ‘yn ddu a dwfn mewn llawer man’; yn fuan wedi’r "
   "cymer mae’r tir yn codi, ac ‘Ar lan serth, uwchben un o’r afonydd, safai Mathrafal, unwaith yn llys tywysogion Powys; nid yw’r "
   "enw ar gadw bellach ond gan ffermdy’; olrheiniodd Pennant safle’r castell, tua dwy erw, un ochr wedi’i gwarchod gan y llethr "
   "serth uwch yr afon, a’r tair arall gan ‘ragfur anferth o gerrig a phridd, a ffos ddofn iawn’, gyda ‘thwmpath gwylio uchel’ "
   "mewn un gornel, ‘lle ceir golwg glir ar bopeth sy’n mynd i fyny ac i lawr y dyffryn’; wedi i’r tywysogion ei adael daliwyd y "
   "castell, neu fe’i codwyd yn ôl Powel, gan Robert de Vieuxpont, a dybiai Pennant iddo ddim ond ei adfer a’i gryfhau; gwarchaeodd "
   "Llywelyn ab Iorwerth arno, daeth y brenin â byddin fawr, ac wedyn chwalwyd y castell (argraffa Pennant y flwyddyn fel 1112); "
   "yng Ngwern Ddu, coedwig dros yr afon, mae ffos gron, a thu hwnt i’r gangen arall dwmpath crwn, y ddau’n gysylltiedig gynt â’r "
   "amddiffynfa.",
   _AO + "toursinwales03penn")
_s("cb20-pennant-powys", "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. I, pp. 262–263: Powysland", *_PEN,
   "After long warfare Offa crossed the Severn with a mighty force and reduced the kingdom of Powys to the western side of his "
   "dyke; ‘The princes of Powys were then constrained to quit their antient residence at Pengwern, or Shrewsbury, and remove it "
   "to one not less fertile, to Mathraval in the beautiful vale of Meivod. From this period, their kingdom was called "
   "indifferently, that of Powys, or of Mathraval.’ Pennant cites Powel’s notes on Gerald’s Itinerary.",
   "Wedi rhyfela hir croesodd Offa afon Hafren â llu mawr a chyfyngu teyrnas Powys i ochr orllewinol ei glawdd; ‘Gorfu i "
   "dywysogion Powys wedyn adael eu hen lys ym Mhengwern, neu Amwythig, a’i symud i un nid llai ffrwythlon, i Fathrafal yn nyffryn "
   "hardd Meifod. O’r cyfnod hwn gelwid eu teyrnas yn ddiwahân yn deyrnas Powys neu deyrnas Mathrafal.’ Mae Pennant yn dyfynnu "
   "nodiadau Powel ar Hynt Gerallt.",
   _AO + "toursinwales01penn")
_s("cb20-lewis-meifod", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Meivod; Llanvair (Caereinion)", *_LEWIS,
   "Meifod lay in Powys Wenwynwyn and was ‘remarkable only as the place of sepulture of several of the Princes of Powys’; the "
   "Vyrnwy forms here by the meeting of the Banwy and Afon Llanwddyn; the first church was of St Gwyddfarch, an anchorite who "
   "lived on Gallt yr Ancr, from whose voice, telling the builders where to build and heard at midnight saying ‘Yma i vod’, some "
   "derive the parish name; the second of Tysilio, son of Brochwel Ysgythrog; Madog ap Maredudd, Prince of Powys, was buried ‘yn "
   "Eglwys Tysilio yn Meivod’, and Gruffudd Maelor after him; St Mary’s, the church still standing, was consecrated in 1155 "
   "(Lewis’s date); Tysilio’s church had been the burial place of most of the princes of the lines of Merfyn and Cynfyn. "
   "Llanfair Caereinion lay in the Lower division of the hundred of Mathraval, its name taken from an encampment said to have "
   "been made by Einion Yrth, son of Cunedda.",
   "Roedd Meifod ym Mhowys Wenwynwyn ac yn ‘nodedig yn unig fel man claddu nifer o Dywysogion Powys’; ffurfir Efyrnwy yma gan "
   "gymer Banwy ac afon Llanwddyn; eglwys Sant Gwyddfarch oedd y gyntaf, meudwy a drigai ar Allt yr Ancr, ac o’i lais, yn dweud wrth "
   "yr adeiladwyr ble i godi ac a glywid ganol nos yn dweud ‘Yma i fod’, y tardd enw’r plwyf yn ôl rhai; yr ail oedd eglwys Tysilio, "
   "mab Brochwel Ysgythrog; claddwyd Madog ap Maredudd, Tywysog Powys, ‘yn Eglwys Tysilio yn Meivod’, a Gruffudd Maelor ar ei ôl; "
   "cysegrwyd eglwys Fair, sy’n sefyll o hyd, yn 1155 (dyddiad Lewis); bu eglwys Tysilio’n fan claddu’r rhan fwyaf o dywysogion "
   "llinach Merfyn a Chynfyn. Roedd Llanfair Caereinion yn Rhan Isaf cantref Mathrafal, a daw ei henw o wersyll y dywedir i Einion "
   "Yrth, mab Cunedda, ei godi.",
   _BHO + "pp186-196")

# ---------- Mold ----------
_s("cb20-gh-mold", "Gatehouse, Mold", "Gatehouse, Mold", "Mold; The Bailey Hill (The Gatehouse Record, no. 334)", *_GHBY,
   "Quoting Coflein, the Clwyd-Powys Archaeological Trust and Cadw’s scheduling report (FL014): Mold Castle is first mentioned "
   "in 1146; an earthwork castle set upon and formed from a natural hillock; on the north a motte about 57–62 m across and "
   "10–14 m high, with a summit about 20 m across where traces of masonry have been noted, perhaps a shell keep; to the south two "
   "rectangular enclosures defined by scarps about 10 m high, about 64 m by 52 m and 32 m by 30 m; a counterscarp only on the "
   "north-west; built by Robert de Montalt and already standing in 1147; used as a recreation garden since 1792 and altered by "
   "a bowling green, tennis courts and a Gorsedd circle; Hogg and King held that thirteenth-century references to Gwyddgrug may "
   "belong to another site.",
   "Gan ddyfynnu Coflein, Ymddiriedolaeth Archaeolegol Clwyd-Powys ac adroddiad cofrestru Cadw (FL014): sonnir am Gastell yr "
   "Wyddgrug gyntaf yn 1146; castell pridd ar fryncyn naturiol ac wedi’i lunio ohono; ar y gogledd mwnt tua 57–62 m ar draws a "
   "10–14 m o uchder, gyda chopa tua 20 m ar draws lle gwelwyd olion gwaith maen, gorthwr cragen efallai; i’r de ddau glos "
   "petryal wedi’u diffinio gan lethrau tua 10 m o uchder, tua 64 m wrth 52 m a 32 m wrth 30 m; gwrthglawdd ar y gogledd-orllewin "
   "yn unig; codwyd gan Robert de Montalt ac roedd yn sefyll yn 1147; yn ardd hamdden ers 1792 ac wedi’i newid gan lawnt fowlio, "
   "cyrtiau tennis a chylch yr Orsedd; daliai Hogg a King y gall cyfeiriadau’r drydedd ganrif ar ddeg at Wyddgrug berthyn i safle "
   "arall.",
   _GH + "334.html")
_s("cb20-pennant-mold", "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. II, pp. 35–40: Mold", *_PEN,
   "Mold is one broad street rising gently in a small but rich plain, the church on an eminence; at the north end of the town stands the mount, Bailey Hill, from which come the names Yr Wyddgrug and Mons Altus, ‘the lofty "
   "or conspicuous mount’, partly natural, partly artificial; a gold coin of Vespasian was found there; it is divided into three "
   "parts, the lower ballium or yard, the upper, and the keep or donjon, all separated by deep fosses; round the keep’s edge "
   "a few stones are the only relics; on one side of the upper yard many bones have been found, of people and of oxen, sheep, "
   "horses, hogs, stags and roe-bucks; from the top a view of the vale and of Moel Famau; Robert, called de Montalt from his home "
   "here, steward of Chester, held it; the Welsh under Owain Gwynedd took it by storm after a long defence (Pennant’s year 1144) "
   "and razed it; it was taken again by Llywelyn ab Iorwerth; the gentry of Ystrad Alun complained before Edward I’s conquest of "
   "wrongs by Roger de Clifford, justiciar of Chester, and his deputy: lands taken, heavy fines on trivial occasions, and trial "
   "by twelve men after paying to be exempt from English law, ‘contrary to the usage of their country’; in 1322 Sir Gruffudd "
   "Llwyd seized the castle; in 1302 the Montalt heir did homage for it; in 1327 the last baron conveyed it to Queen Isabel and "
   "then to John of Eltham; Henry IV granted it to the Stanleys (an editor’s note: Henry VI granted Mold with Hawarden to Sir Thomas Stanley in 1443); "
   "the Stanley arms are carved in the parish church; Edward I had a passage cut through the woods between Mold and Siverdewood, "
   "and the next year two hundred cutters and colliers were summoned from the Forest of Dean and Herefordshire.",
   "Un stryd lydan yw’r Wyddgrug yn codi’n raddol mewn gwastadedd bach ond bras, a’r eglwys ar fryncyn; ym mhen gogleddol y dref saif y twmpath, Bryn y Beili, a roes yr enwau Yr Wyddgrug a Mons Altus, ‘y twmpath uchel neu amlwg’, "
   "yn rhannol naturiol, yn rhannol wedi’i wneud; cafwyd darn aur o amser Vespasian yno; mae wedi’i rannu’n dair rhan, y beili "
   "isaf, yr uchaf, a’r gorthwr, wedi’u gwahanu i gyd gan ffosydd dwfn; o amgylch ymyl y gorthwr ychydig gerrig yw’r unig olion; ar "
   "un ochr i’r beili uchaf cafwyd llawer o esgyrn, o bobl ac o ychen, defaid, ceffylau, moch, ceirw a iyrchod; o’r copa golygfa "
   "o’r dyffryn ac o Foel Famau; daliai Robert, a elwid de Montalt o’i gartref yma, stiward Caer, ef; cipiodd y Cymry dan Owain "
   "Gwynedd ef ar ruthr wedi amddiffyn hir (blwyddyn Pennant yw 1144) a’i chwalu; fe’i cipiwyd eto gan Lywelyn ab Iorwerth; cwynodd "
   "uchelwyr Ystrad Alun cyn concwest Edward I am gamweddau Roger de Clifford, ustus Caer, a’i ddirprwy: tiroedd wedi’u dwyn, "
   "dirwyon trwm am fân bethau, a phrawf gan ddeuddeg dyn wedi talu i gael eu rhyddhau o gyfraith Lloegr, ‘yn groes i arfer eu "
   "gwlad’; yn 1322 cipiodd Syr Gruffudd Llwyd y castell; yn 1302 gwnaeth etifedd Montalt wrogaeth amdano; yn 1327 trosglwyddodd y "
   "barwn olaf ef i’r Frenhines Isabel ac wedyn i John o Eltham; rhoddodd Harri IV ef i’r Stanleys (nodyn golygydd: rhoddodd Harri VI yr Wyddgrug a Phenarlâg i Syr Thomas Stanley yn 1443); mae "
   "arfau’r Stanleys wedi’u cerfio yn eglwys y plwyf; peri Edward I dorri ffordd drwy’r coed rhwng yr Wyddgrug a Siverdewood, a’r "
   "flwyddyn wedyn gwysiwyd dau gant o goedwigwyr a glowyr o Fforest y Ddena a Swydd Henffordd.",
   _AO + "toursinwales02penn")
_s("cb20-lewis-mold", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Mold, the castle", *_LEWIS,
   "Under Henry I, Robert, seneschal of Chester, called de Montalt from his home here, held Mold; the castle withstood many "
   "attacks, ‘so strongly fortified, both by nature and by art’; Owain Gwynedd besieged it in person and took it by storm (Lewis’s "
   "year 1144); in 1198 it was taken again by the Welsh under Llywelyn ab Iorwerth, ‘who kept possession of it for some time’; "
   "after the peace of 1240 Dafydd ap Llywelyn kept Mold, under a treaty he had made earlier with the seneschal of Chester, but in 1241 he was made to give up to Roger de Montalt the whole of his lands in the lordship with the castle; in 1245 "
   "Dafydd took it by storm, Roger being away; the people of Ystrad Alun complained of the tyranny of Roger de Clifford and his "
   "deputy shortly before Edward I’s conquest; its final destruction is attributed to Owain Glyndŵr in the reign of Henry IV; "
   "the three fosses are still traceable, upper and lower ballium and a raised keep, with strong ramparts and a deep moat; the "
   "site covered with plantations; skeletons and old relics found on the hill; a fine view of the vale and of Moel Famau.",
   "Dan Harri I daliai Robert, stiward Caer, a elwid de Montalt o’i gartref yma, yr Wyddgrug; gwrthsafodd y castell lawer ymosodiad, "
   "‘wedi’i gadarnhau mor gryf, gan natur a chan gelfyddyd’; gwarchaeodd Owain Gwynedd arno ei hun a’i gipio ar ruthr (blwyddyn "
   "Lewis yw 1144); yn 1198 cipiwyd ef eto gan y Cymry dan Lywelyn ab Iorwerth, ‘a’i cadwodd am beth amser’; wedi heddwch 1240 "
   "cadwodd Dafydd ap Llywelyn yr Wyddgrug, dan gytundeb a wnaethai’n gynharach â stiward Caer, ond yn 1241 gorfu iddo ildio i Roger de Montalt ei holl diroedd yn yr arglwyddiaeth gyda’r castell; yn 1245 cipiodd Dafydd ef ar ruthr, "
   "a Roger oddi cartref; cwynodd pobl Ystrad Alun am ormes Roger de Clifford a’i ddirprwy ychydig cyn concwest Edward I; priodolir "
   "ei ddinistr terfynol i Owain Glyndŵr yn nheyrnasiad Harri IV; gellir olrhain y tair ffos o hyd, y beili uchaf ac isaf a gorthwr "
   "uchel, gyda rhagfuriau cryf a ffos ddofn; y safle dan blanhigfeydd; cafwyd ysgerbydau a hen greiriau ar y bryn; golygfa braf o’r "
   "dyffryn ac o Foel Famau.",
   _BHO + "pp213-223")
_s("cb20-lloyd-mold", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 492 and notes; p. 654; p. 734 note; p. 758", *_LLOYD,
   "Robert, hereditary steward of the earldom of Chester, was nephew of Hugh fitz Norman, who held half of Bistre and other "
   "lands in the Mold district in 1086; Mold is ‘Mons Altus’, which, like the Welsh ‘Y Wyddgrug’ (the burial mound), refers to "
   "the great barrow known as the Bailey Hill, the site of the keep of the medieval castle; ‘There is nothing to support "
   "Powel’s view that under Rufus one “Eustace Cruer” did homage for Mold and Hopedale’; Owain Gwynedd had been overcome with "
   "grief at the death that year of his young son Rhun, until news of the capture of the long-coveted fortress reminded him "
   "that he had still a country for which to live; Owain no doubt gave up Mold in 1157; in 1218 Earl Ranulf of Chester came to "
   "terms with Llywelyn, ‘leaving to him his acquisition of Mold’; the Gwyddgrug taken in 1263 was not Mold, out of Gruffudd ap "
   "Gwenwynwyn’s reach, but a castle of that name in Gorddwr; in 1276–7 the force from Chester recovered Mold and northern Powys.",
   "Roedd Robert, stiward etifeddol iarllaeth Caer, yn nai i Hugh fitz Norman, a ddaliai hanner Bistre a thiroedd eraill yn ardal yr "
   "Wyddgrug yn 1086; ‘Mons Altus’ yw’r Wyddgrug, sydd, fel ‘Yr Wyddgrug’ (y crug claddu), yn cyfeirio at y crug mawr a elwir Bryn "
   "y Beili, safle gorthwr y castell canoloesol; ‘Nid oes dim i gefnogi barn Powel fod un “Eustace Cruer” wedi gwneud gwrogaeth am "
   "yr Wyddgrug a’r Hob dan Wilym Goch’; roedd Owain Gwynedd wedi’i lethu gan alar am farw ei fab ifanc Rhun y flwyddyn honno, nes i "
   "newydd cipio’r gaer hir-chwenychedig ei atgoffa fod ganddo wlad i fyw er ei mwyn o hyd; diau i Owain ildio’r Wyddgrug yn 1157; "
   "yn 1218 daeth Iarll Ranulf o Gaer i gytundeb â Llywelyn, ‘gan adael iddo’r Wyddgrug a enillasai’; nid yr Wyddgrug oedd y "
   "Wyddgrug a gipiwyd yn 1263, gan ei bod y tu hwnt i gyrraedd Gruffudd ap Gwenwynwyn, ond castell o’r un enw yng Ngorddwr; yn "
   "1276–7 adenillodd y llu o Gaer yr Wyddgrug a gogledd Powys.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

_s("cb20-lloyd-mold41", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, p. 699: the settlement of 1241", *_LLOYD,
   "After the peace of 1241, ‘rightly regarded by Henry as a great triumph for the royal authority’, the new order was firmly "
   "established in Wales: ‘Roger of Montalt was in possession of his fortress of Mold’, Gruffudd ap Gwenwynwyn ruled peacefully "
   "in southern Powys, Degannwy was in the charge of the justiciar of Ireland, and a new castle was built at Diserth.",
   "Wedi heddwch 1241, ‘a ystyriai Harri’n gywir yn fuddugoliaeth fawr i awdurdod y brenin’, sefydlwyd y drefn newydd yn gadarn "
   "yng Nghymru: ‘roedd Roger o Montalt yn meddu ar ei gaer yn yr Wyddgrug’, rheolai Gruffudd ap Gwenwynwyn yn heddychlon yn ne "
   "Powys, roedd Degannwy yng ngofal ustus Iwerddon, a chodwyd castell newydd yn Diserth.",
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

PLACES = [
    ("llangynwyd-castle", "Llangynwyd Castle", "Castell Llangynwyd", "medieval", 51.58511, -3.65879, "by 1246", "castle", "",
     "The castle of Tir Iarll in a hidden glen near Llangynwyd church: struck by Llywelyn ap Gruffudd in 1257, rebuilt with a "
     "great twin-towered gatehouse, and burned in the rising of 1294–5.",
     "Castell Tir Iarll mewn glyn cudd ger eglwys Llangynwyd: a drawyd gan Lywelyn ap Gruffudd yn 1257, a ailgodwyd â phorthdy "
     "mawr dau dŵr, ac a losgwyd yng ngwrthryfel 1294–5."),
    ("llantrisant-castle", "Llantrisant Castle", "Castell Llantrisant", "medieval", 51.54163, -3.37471, "c. 1246", "castle", "",
     "The broken Raven tower on the hilltop of Llantrisant: the castle that held the hill lordship of Meisgyn, where Edward II "
     "was first brought after his capture in 1326.",
     "Tŵr drylliedig y Gigfran ar ben bryn Llantrisant: y castell a ddaliai arglwyddiaeth fryniog Meisgyn, lle daethpwyd ag "
     "Edward II gyntaf wedi’i ddal yn 1326."),
    ("mold-castle", "Mold Castle (Bailey Hill)", "Castell yr Wyddgrug (Bryn y Beili)", "medieval", 53.17095, -3.14512, "by 1146",
     "castle", "",
     "The great mound of Bailey Hill that gave Yr Wyddgrug its name: taken by Owain Gwynedd in 1146, by Llywelyn Fawr in 1199 "
     "and by Dafydd ap Llywelyn in 1245.",
     "Twmpath mawr Bryn y Beili a roes ei henw i’r Wyddgrug: a gipiwyd gan Owain Gwynedd yn 1146, gan Lywelyn Fawr yn 1199 a chan "
     "Ddafydd ap Llywelyn yn 1245."),
]

PHOTOS = {
    "llangynwyd-castle": ("Llangynwyd Castle gateway.jpg", "The gateway of Llangynwyd Castle in its hidden glen",
                          "Porth Castell Llangynwyd yn ei lyn cudd", "FruitMonkey, CC BY-SA 4.0"),
    "llantrisant-castle": ("Llantrisant Castle - geograph.org.uk - 6329169.jpg", "The Raven tower of Llantrisant Castle",
                           "Tŵr y Gigfran, Castell Llantrisant", "Alan Hughes, CC BY-SA 2.0"),
    "mold-castle": ("Bryn y Beili (Castell yr Wyddgrug) yr Wyddgrug - Bailey Hill - Mold Castle, yr Wyddgrug (Mold), Cymru 01.jpg",
                    "Bailey Hill, the castle mound of Mold, from the air", "Bryn y Beili, twmpath castell yr Wyddgrug, o’r awyr",
                    "Llywelyn2000, CC BY-SA 4.0"),
}


LONG["llangynwyd-castle"] = dict(
    en=[
        "Llangynwyd Castle hides in a deep glen in the hills above the Llynfi valley, north of Bridgend, a little over a quarter of a mile from the old church of Llangynwyd, and so tucked away that it can hardly be seen from any road.[[cite:cb20-cadrawd-castle]] It was the castle of Tir Iarll, the Earl’s Land, the head of an upland lordship of the lords of Glamorgan. It was struck down by Llywelyn ap Gruffudd in 1257, rebuilt with a great twin-towered gatehouse, and burned again in the rising of 1294–5.[[cite:cb20-gh-llangynwyd,cb20-lloyd-tiriarll]] Its story is short and stormy, but the hills around it kept something rarer than stone: their own customs, their own juries and their own bardic chair.",
        "|| Stands | On a steep spur between two streams, near Llangynwyd church[[cite:cb20-gh-llangynwyd,cb20-cadrawd-castle]]",
        "|| Lordship | Tir Iarll, the Earl’s Land, in the cantref of Gorfynydd[[cite:cb20-gh-llangynwyd,cb20-lloyd-tiriarll]]",
        "|| First named | 1246[[cite:cb20-lloyd-tiriarll,cb20-gh-llangynwyd]]",
        "|| Taken | July 1257, by Llywelyn ap Gruffudd[[cite:cb16-lloyd-1257]]",
        "|| Other name | Castell Coch, the red castle[[cite:cb20-cadrawd-castle]]",
        "|| Protected | Scheduled monument GM085[[cite:cb20-gh-llangynwyd]]",
        "## The Earl’s Land",
        "When the Normans won the lowlands of Glamorgan, their leader Robert Fitzhamon is said to have kept Tir Iarll for himself, with Miskin, Glynrhondda and Boverton, as part of his own demesne.[[cite:cb20-clark-tiriarll]] At first it was a wide lordship. T. C. Evans, the folklorist known as Cadrawd, who wrote the history of his own parish in 1887, showed that it once took in Margam, Pyle, Kenfig and Betws as well as Llangynwyd.[[cite:cb20-cadrawd-lordship]]",
        "Then Robert, Earl of Gloucester, founded the abbey of Margam and gave it great tracts of land, and the lordship shrank. J. E. Lloyd explained what followed. After those gifts to the white monks, the country around Llangynwyd was left cut off from the rest of the lord’s own land, and it came to be known as Tir yr Iarll, ‘the Earl’s Land’.[[cite:cb20-lloyd-tiriarll,cb20-cadrawd-lordship]] In the end Tir Iarll was little more than the parishes of Llangynwyd and Betws, a compact hill lordship that reached into no other.[[cite:cb20-cadrawd-lordship]]",
        "The lordship lay in the old cantref of Gorfynydd, and the lords of Glamorgan are thought to have taken it by 1147.[[cite:cb20-gh-llangynwyd]] Its people were Cymry of the hills. Cadrawd wrote that the earls tried hard to win them with popular grants: the men of the hills were left to keep their own customs, and the poetry and bardic contests they loved were given the lord’s protection.[[cite:cb20-cadrawd-lordship]]",
        "The first record of the castle, in 1246, comes at a telling moment. Richard de Clare, Earl of Gloucester, had ruled Glamorgan since 1240, and in 1246 he drove Hywel ap Maredudd out of the hill lordship of Miskin, so that Hywel had to take refuge in Gwynedd.[[cite:cb20-lloyd-miskin]] For a century and more the hill lordships had been left in Welsh hands, while the Cymry ranged over the wide moorlands with their sheep and cattle.[[cite:cb20-lloyd-miskin]] Now the earl was tightening his hold on the uplands, and castles such as Llangynwyd and Llantrisant were how he did it.[[cite:cb20-lloyd-miskin,cb20-lloyd-tiriarll]]",
        "## A Castle in a Hidden Glen",
        "The castle stands at the tip of a steep-sided spur, between two streams that join below it.[[cite:cb20-gh-llangynwyd,cb20-cadrawd-castle]] In its day those streams fed a deep moat that ran round the whole building. Cadrawd measured the castle ground at about two acres, and more if the entrenched field beside it is counted.[[cite:cb20-cadrawd-castle]]",
        "Archaeologists describe two parts. The inner court is heart-shaped and walled, some 35 to 37 metres across, at the south-east end of the spur. A mighty ditch was cut into the rock around it on every side but the north-east, with a great bank beyond it on the west and south. The outer court, 80 to 90 metres deep, was closed by a curving rampart and ditch about 120 metres long.[[cite:cb20-gh-llangynwyd]]",
        "The first castle here may have been a ringwork, a ring of bank and ditch, and the castle is first named in a record of 1246, although it is thought to be a foundation of the twelfth century.[[cite:cb20-gh-llangynwyd,cb20-lloyd-tiriarll]] Some in the parish believed it was raised on an older camp, by the Welsh of these hills who ‘gave such good account of themselves’ against those who came into the country.[[cite:cb20-cadrawd-castle]]",
        "The old Glamorgan historian Rice Merrick, writing in 1578, listed seven castles in the mountains of the county. Llangynwyd was one of them, and its name, he said, was Castell Coch, the red castle.[[cite:cb20-cadrawd-castle]]",
        "## Jurors of Tir Iarll",
        "The records of the thirteenth century show how Welsh this lordship was. When the lords of Glamorgan held inquests into their lands, the jurors at Cardiff were all English. But, G. T. Clark wrote, ‘At Llantrissent and at Llangonydd all are Welsh’, and this showed ‘how completely the Welsh were trusted with the ordinary duties of free-tenants’.[[cite:cb20-clark-tiriarll]]",
        "Cadrawd printed one of these inquests, the survey of Llangynwyd made in 1262. Its twelve jurors were all men of the country: Gruffudd ap Rhys, William ab Iorwerth, Roger ap Gruffudd, Owain ab Iorwerth, Llywelyn ab Ifor, Tudur ap Rhys, Rhys ab Owain, Owain ap Rhys, Caradog ap Gwallter, Madog Fychan, Iorwerth ap Goronwy and Hywel ap Phylip.[[cite:cb20-cadrawd-lordship]] Their names still read like a roll call of the hill farms. These were the men the earl trusted to swear to the worth of his own manor, its rents, its mill and its fields, and they gave their answers in his court as free men of Tir Iarll.[[cite:cb20-cadrawd-lordship,cb20-clark-tiriarll]]",
        "## Llywelyn Comes South, 1257",
        "In the middle of the thirteenth century all of Wales was stirring. In 1256 Llywelyn ap Gruffudd won back the Middle Country, the Perfeddwlad, and Matthew Paris, an English monk, held up the Welsh as a noble example for their fight for their ancestral laws and liberties.[[cite:t2b-lloyd-1256]] In June 1257 the princes of the south broke a royal army at Cymerau, and the castles of Laugharne, Llansteffan and Narberth were carried by storm.[[cite:f23a-lloyd2-1257,cb16-lloyd-1257]]",
        "At midsummer Llywelyn came south again to lead the war himself. With the two Maredudds and Rhys Fychan beside him he ravaged Cemais and took its castle of Newport, raided Rhos and threatened Haverford, and then, in the middle of July, he attacked Glamorgan and destroyed Earl Richard’s castle of Llangynwyd.[[cite:cb16-lloyd-1257]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau, 1257",
        "-> battle-newport-castle-broken.html | Newport Castle broken, 1257",
        "Brut y Tywysogion, the Chronicle of the Princes, calls the castle ‘Llan geneu’, and the name puzzled readers for a long time. Lloyd pointed out that there is no place of that name in Glamorgan, while Llangynwyd, in the lordship of Tir yr Iarll, was the seat of a castle in 1246. So the castle the prince destroyed in 1257 was this one.[[cite:cb20-lloyd-tiriarll]] Earl Richard de Clare was the most powerful lord in the south, and to strike his castle in the heart of his own hill lordship was a bold blow.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Survey of 1262",
        "The damage was still plain five years later. When Earl Richard died in 1262, his heir was under age, and the king gave the castles of Glamorgan, among them ‘Lantrissan’ and ‘Langenyth’, into the keeping of Humphrey de Bohun.[[cite:cb20-clark-tiriarll]] The survey of that year named Llangynwyd a manor of the chief lord, ‘much injured by war’.[[cite:cb20-lloyd-tiriarll]] Its jurors reported that eighty houses in the lordship had been destroyed in the war.[[cite:cb20-cadrawd-lordship]]",
        "## The Great Gatehouse",
        "The lords of Glamorgan did not give up their castle. It was rebuilt after 1257, and the new work was grand.[[cite:cb20-gh-llangynwyd]] A great gatehouse with two towers was raised facing into the outer court, probably in about 1262–3, in the years when the young Gilbert de Clare was taking up his lands. It has been compared to the great gatehouse of Caerphilly Castle, which the same Gilbert began a few years later, and a D-shaped tower in the same style was added a little to the north of it.[[cite:cb20-gh-llangynwyd]]",
        "The wall of the inner court is more roughly built, and it may be older than the damage of 1257.[[cite:cb20-gh-llangynwyd]] Cadrawd saw that the builders used the stones found on the spot, with little lime. He described a single court with towers on its sides, the great hall and the rooms built against the outer walls and looking into the court, a wet and a dry moat, and a drawbridge with a barbican on the field to the west.[[cite:cb20-cadrawd-castle]]",
        "-> place-caerffili.html | Caerphilly Castle",
        "## Fire in 1294–5",
        "The castle stood for barely thirty years more. In 1294 there was great unrest across south Wales, and in the spring of 1295 the whole country rose. Madog came down from Eryri and burned Caernarfon, another leader overran Pembroke and Carmarthen, ‘and Morgan of Avan seems at one time to have gained complete mastery in Glamorgan’.[[cite:cb20-clark-1294]] In that rising Llangynwyd Castle was burned, and it does not seem ever to have been restored.[[cite:cb20-gh-llangynwyd]]",
        "-> event-madog-ap-llywelyns-revolt.html | The rising of Madog ap Llywelyn, 1294–5",
        "The men of Tir Iarll had not forgotten their rights. Two years later, in July 1297, they paid a fine of a hundred marks with the Countess Joan, the widow of Earl Gilbert, ‘to be secured in their ancient customs’.[[cite:cb20-clark-tiriarll]] They rose again in the troubled years after 1307, and the men of Tir Iarll were fined two hundred marks for rising against the king, while the men of Neath were fined four hundred.[[cite:cb20-cadrawd-lordship]] Later some of the fine was let off: in 1315 eleven men of Tir Iarll were spared fifty marks of what they owed.[[cite:cb20-clark-tiriarll]]",
        "## The Chair of Tir Iarll",
        "Tir Iarll is best remembered in Wales for its poets. The Iolo Manuscripts, printed by Cadrawd, tell that the Chair of Tir Iarll was set up by Morgan, lord of Aberavon, and that ‘the last Earl of Clare but one’ gave it plough land in Betws, Llangynwyd and Llangeinor, with grazing for the six summer months.[[cite:cb20-cadrawd-chair]]",
        "In this account the chair met by turns at the churches of Betws and Llangynwyd, most often on the green of Betws, the mound of Crug y Diwlith and the green of Baiden. Gilbert de Clare is said to have taken it under his protection and renewed the old rights of the bards and poets of Wales, so that any bard or minstrel who knew the nine rules of verse could come before it safely.[[cite:cb20-cadrawd-chair]] In a lordship where the castle burned and was left, the bards’ chair lasted.",
        "Crug y Diwlith, ‘the dewless mound’, is a great mound on Margam mountain about two and a half miles west of Llangynwyd church. It was counted one of the seven wonders of Glamorgan, for tradition held that no dew was ever seen on it, and the bards of Tir Iarll were said to gather there on 24 June, Midsummer Day.[[cite:cb20-cadrawd-chair]]",
        "## The Parish of Saint Cynwyd",
        "The castle took its name from the parish, and the parish from its saint. The church of Llangynwyd is held to be dedicated to Cynwyd Cynwydion, one of the Men of the North, and Ffynnon Gynwyd, his well, is near the church.[[cite:sp-cynwyd-lbs]] Llangynwyd was once a vast upland parish of more than 15,000 acres, rich in coal and iron ore, and the town of Maesteg grew up inside it.[[cite:f16a-lewis-llangynwyd]]",
        "The parish keeps old stories of its own. One says that Edward II, after he left Caerphilly Castle in 1326, found shelter in this parish at Gelli Lenor Fawr, and that an oak in which he used to sit, called Cadair Edward, stood until a few years before 1849.[[cite:f16a-lewis-llangynwyd]] And Llangynwyd keeps the Mari Lwyd in its purest form, every New Year’s Day, with the old verses sung at the door before the Mari is let in.[[cite:lr-mari-folk]]",
        "-> story-mari-lwyd.html | The Mari Lwyd",
        "-> event-the-capture-of-edward-ii-in-wales.html | The capture of Edward II in Wales",
        "Long after the castle fell, the lordship kept its old courts. A survey made on 8 September 1650 found two courts leet held every year, on 1 May and on Michaelmas, 29 September. The tenants had common of pasture on Forest Fawr, about 500 acres of the lord’s land, and they mustered in arms before Sir Thomas Mansel, the lieutenant of the hundred. The same survey noted a ruined wall that was said to have been a castle.[[cite:cb20-cadrawd-lordship]]",
        "## Llangynwyd Castle Today",
        "Little of the castle can be seen above ground. Some courses of the gatehouse towers still stand, with parts of the curtain wall and the footings of buildings inside the court; the uneven ground in the court hides fallen stonework.[[cite:cb20-gh-llangynwyd]] Part of the site was dug in 1906, and it is now a scheduled monument, protected by law.[[cite:cb20-gh-llangynwyd]]",
        "When Cadrawd visited, the ruin was clothed in green. Ferns grew in the moat with marsh thistle and hart’s tongue, wild raspberry and mountain ash grew on the walls, and oak and ash trees looked down on a forest of angelica in the main building.[[cite:cb20-cadrawd-castle]] People in the parish told of a passage under the ground to Pontrhydycyff, two miles away, and of an iron chest of treasure hidden in a secret room of the castle, guarded by a spirit that blew out the light of anyone who came near it.[[cite:cb20-cadrawd-castle]] Today the glen is quiet, but the two streams still meet below the castle, as they did when the princes came, and the old church of Saint Cynwyd still stands a short walk away across the fields.[[cite:cb20-cadrawd-castle]]",
        "## More to Read",
        "-> place-kenfig-castle.html | Kenfig Castle, in the old lordship",
        "-> place-margam.html | Margam Abbey",
        "-> place-llantrisant-castle.html | Llantrisant Castle, built for the hill lordship of Meisgyn",
        "-> town-maesteg.html | Maesteg",
        "-> town-bridgend.html | Bridgend",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Mae Castell Llangynwyd yn cuddio mewn glyn dwfn yn y bryniau uwchben cwm Llynfi, i’r gogledd o Ben-y-bont ar Ogwr, ychydig dros chwarter milltir o hen eglwys Llangynwyd, ac mor ddiarffordd fel mai prin y gellir ei weld o unrhyw ffordd.[[cite:cb20-cadrawd-castle]] Hwn oedd castell Tir Iarll, pen arglwyddiaeth ucheldir arglwyddi Morgannwg. Fe’i trawyd i lawr gan Lywelyn ap Gruffudd yn 1257, fe’i hailgodwyd â phorthdy mawr dau dŵr, ac fe’i llosgwyd eto yng ngwrthryfel 1294–5.[[cite:cb20-gh-llangynwyd,cb20-lloyd-tiriarll]] Mae ei stori’n fer a thymhestlog, ond cadwodd y bryniau o’i gwmpas rywbeth prinnach na cherrig: eu harferion eu hunain, eu rheithwyr eu hunain a’u cadair farddol eu hunain.",
        "|| Saif | Ar esgair serth rhwng dwy nant, ger eglwys Llangynwyd[[cite:cb20-gh-llangynwyd,cb20-cadrawd-castle]]",
        "|| Arglwyddiaeth | Tir Iarll, yng nghantref Gorfynydd[[cite:cb20-gh-llangynwyd,cb20-lloyd-tiriarll]]",
        "|| Enwir gyntaf | 1246[[cite:cb20-lloyd-tiriarll,cb20-gh-llangynwyd]]",
        "|| Cipiwyd | Gorffennaf 1257, gan Lywelyn ap Gruffudd[[cite:cb16-lloyd-1257]]",
        "|| Enw arall | Castell Coch[[cite:cb20-cadrawd-castle]]",
        "|| Gwarchodir | Heneb gofrestredig GM085[[cite:cb20-gh-llangynwyd]]",
        "## Tir yr Iarll",
        "Pan enillodd y Normaniaid iseldir Morgannwg, dywedir i’w harweinydd Robert Fitzhamon gadw Tir Iarll iddo’i hun, gyda Meisgyn, Glynrhondda a Threbefered, yn rhan o’i dir demên ei hun.[[cite:cb20-clark-tiriarll]] Arglwyddiaeth eang oedd hi i ddechrau. Dangosodd T. C. Evans, y llên-gwerinwr a adwaenid fel Cadrawd, a ysgrifennodd hanes ei blwyf ei hun yn 1887, ei bod unwaith yn cynnwys Margam, y Pîl, Cynffig a Betws yn ogystal â Llangynwyd.[[cite:cb20-cadrawd-lordship]]",
        "Yna sefydlodd Robert, Iarll Caerloyw, abaty Margam a rhoi darnau mawr o dir iddo, a chrebachodd yr arglwyddiaeth. Esboniodd J. E. Lloyd beth a ddilynodd. Wedi’r rhoddion hynny i’r mynaich gwynion, gadawyd y wlad o amgylch Llangynwyd ar wahân i weddill tir yr arglwydd ei hun, a daeth i’w hadnabod fel Tir yr Iarll.[[cite:cb20-lloyd-tiriarll,cb20-cadrawd-lordship]] Yn y diwedd nid oedd Tir Iarll fawr mwy na phlwyfi Llangynwyd a Betws, arglwyddiaeth fryniog gryno nad estynnai i’r un arall.[[cite:cb20-cadrawd-lordship]]",
        "Gorweddai’r arglwyddiaeth yn hen gantref Gorfynydd, a chredir i arglwyddi Morgannwg ei chipio erbyn 1147.[[cite:cb20-gh-llangynwyd]] Cymry’r bryniau oedd ei phobl. Ysgrifennodd Cadrawd i’r ieirll ymdrechu’n galed i’w hennill â rhoddion poblogaidd: gadawyd i wŷr y bryniau gadw eu harferion eu hunain, a rhoddwyd nawdd yr arglwydd i’r farddoniaeth a’r ymrysonau barddol a garent.[[cite:cb20-cadrawd-lordship]]",
        "Daw cofnod cyntaf y castell, yn 1246, ar adeg arwyddocaol. Roedd Richard de Clare, Iarll Caerloyw, wedi rheoli Morgannwg ers 1240, ac yn 1246 gyrrodd Hywel ap Maredudd allan o arglwyddiaeth fryniog Meisgyn, fel y gorfu i Hywel ffoi i Wynedd.[[cite:cb20-lloyd-miskin]] Am ganrif a mwy gadawyd yr arglwyddiaethau bryniog yn nwylo’r Cymry, a grwydrai’r rhosydd eang gyda’u defaid a’u gwartheg.[[cite:cb20-lloyd-miskin]] Bellach roedd yr iarll yn tynhau ei afael ar yr ucheldir, a chestyll fel Llangynwyd a Llantrisant oedd ei ffordd o wneud hynny.[[cite:cb20-lloyd-miskin,cb20-lloyd-tiriarll]]",
        "## Castell mewn Glyn Cudd",
        "Saif y castell ar flaen esgair serth, rhwng dwy nant sy’n uno islaw iddo.[[cite:cb20-gh-llangynwyd,cb20-cadrawd-castle]] Yn ei ddydd bwydai’r nentydd hynny ffos ddofn a redai o amgylch yr adeilad i gyd. Mesurodd Cadrawd dir y castell yn tua dwy erw, a mwy os cyfrifir y cae caerog wrth ei ymyl.[[cite:cb20-cadrawd-castle]]",
        "Mae archaeolegwyr yn disgrifio dwy ran. Mae’r cwrt mewnol ar ffurf calon ac wedi’i amgylchynu â mur, rhyw 35 i 37 metr ar draws, ym mhen de-ddwyreiniol yr esgair. Torrwyd ffos fawr i’r graig o’i amgylch ar bob ochr ond y gogledd-ddwyrain, gyda chlawdd mawr y tu hwnt iddi ar y gorllewin a’r de. Caewyd y cwrt allanol, 80 i 90 metr o ddyfnder, gan ragfur a ffos grwm tua 120 metr o hyd.[[cite:cb20-gh-llangynwyd]]",
        "Efallai mai cylchfur, cylch o glawdd a ffos, oedd y castell cyntaf yma, ac enwir y castell gyntaf mewn cofnod o 1246, er y credir ei fod wedi’i sefydlu yn y ddeuddegfed ganrif.[[cite:cb20-gh-llangynwyd,cb20-lloyd-tiriarll]] Credai rhai yn y plwyf iddo gael ei godi ar wersyll hŷn, gan Gymry’r bryniau hyn a ‘roes gystal cyfrif ohonynt eu hunain’ yn erbyn y rhai a ddaeth i’r wlad.[[cite:cb20-cadrawd-castle]]",
        "Rhestrodd hen hanesydd Morgannwg, Rhys Meurug, wrth ysgrifennu yn 1578, saith castell ym mynyddoedd y sir. Roedd Llangynwyd yn un ohonynt, a’i enw, meddai, oedd Castell Coch.[[cite:cb20-cadrawd-castle]]",
        "## Rheithwyr Tir Iarll",
        "Dengys cofnodion y drydedd ganrif ar ddeg mor Gymreig oedd yr arglwyddiaeth hon. Pan gynhaliai arglwyddi Morgannwg arolygon o’u tiroedd, Saeson oedd y rheithwyr i gyd yng Nghaerdydd. Ond, ysgrifennodd G. T. Clark, ‘Yn Llantrisant ac yn Llangynwyd Cymry ydynt i gyd’, a dangosai hyn mor llwyr yr ymddiriedid i’r Cymry ddyletswyddau arferol rhydd-ddeiliaid.[[cite:cb20-clark-tiriarll]]",
        "Argraffodd Cadrawd un o’r arolygon hyn, arolwg Llangynwyd a wnaed yn 1262. Gwŷr y fro oedd ei ddeuddeg rheithiwr i gyd: Gruffudd ap Rhys, William ab Iorwerth, Roger ap Gruffudd, Owain ab Iorwerth, Llywelyn ab Ifor, Tudur ap Rhys, Rhys ab Owain, Owain ap Rhys, Caradog ap Gwallter, Madog Fychan, Iorwerth ap Goronwy a Hywel ap Phylip.[[cite:cb20-cadrawd-lordship]] Mae eu henwau’n dal i ddarllen fel rhestr o ffermydd y bryniau. Dyma’r dynion yr ymddiriedai’r iarll ynddynt i dyngu i werth ei faenor ei hun, ei rhenti, ei melin a’i chaeau, a rhoesant eu hatebion yn ei lys fel gwŷr rhydd Tir Iarll.[[cite:cb20-cadrawd-lordship,cb20-clark-tiriarll]]",
        "## Llywelyn yn Dod i’r De, 1257",
        "Yng nghanol y drydedd ganrif ar ddeg roedd Cymru gyfan yn cyffroi. Yn 1256 enillodd Llywelyn ap Gruffudd y Berfeddwlad yn ôl, a daliodd Matthew Paris, mynach o Sais, y Cymry i fyny’n esiampl fonheddig am eu brwydr dros gyfreithiau a rhyddid eu hynafiaid.[[cite:t2b-lloyd-1256]] Ym Mehefin 1257 drylliodd tywysogion y de fyddin frenhinol yng Nghymerau, a chipiwyd cestyll Talacharn, Llansteffan ac Arberth ar ruthr.[[cite:f23a-lloyd2-1257,cb16-lloyd-1257]]",
        "Ganol haf daeth Llywelyn i’r de eto i arwain y rhyfel ei hun. Gyda’r ddau Faredudd a Rhys Fychan wrth ei ochr anrheithiodd Gemais a chipio’i gastell yn Nhrefdraeth, ysbeiliodd y Rhos a bygwth Hwlffordd, ac yna, ganol Gorffennaf, ymosododd ar Forgannwg a dinistrio castell Llangynwyd yr Iarll Richard.[[cite:cb16-lloyd-1257]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau, 1257",
        "-> battle-newport-castle-broken.html | Torri castell Trefdraeth, 1257",
        "Mae Brut y Tywysogion yn galw’r castell yn ‘Llan geneu’, a bu’r enw’n dipyn o benbleth i ddarllenwyr am amser hir. Nododd Lloyd nad oes lle o’r enw ym Morgannwg, tra bod castell yn Llangynwyd, yn arglwyddiaeth Tir yr Iarll, yn 1246. Felly hwn oedd y castell a ddinistriodd y tywysog yn 1257.[[cite:cb20-lloyd-tiriarll]] Yr Iarll Richard de Clare oedd yr arglwydd cryfaf yn y de, ac roedd taro’i gastell yng nghalon ei arglwyddiaeth fryniog ei hun yn ergyd hy.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Arolwg 1262",
        "Roedd y difrod yn dal yn amlwg bum mlynedd yn ddiweddarach. Pan fu farw’r Iarll Richard yn 1262, roedd ei etifedd dan oed, a rhoddodd y brenin gestyll Morgannwg, ‘Lantrissan’ a ‘Langenyth’ yn eu plith, i ofal Humphrey de Bohun.[[cite:cb20-clark-tiriarll]] Enwodd arolwg y flwyddyn honno Langynwyd yn faenor y prif arglwydd ‘a niweidiwyd yn fawr gan ryfel’.[[cite:cb20-lloyd-tiriarll]] Adroddodd ei reithwyr fod pedwar ugain o dai yn yr arglwyddiaeth wedi’u dinistrio yn y rhyfel.[[cite:cb20-cadrawd-lordship]]",
        "## Y Porthdy Mawr",
        "Ni roddodd arglwyddi Morgannwg eu castell i fyny. Fe’i hailgodwyd wedi 1257, ac roedd y gwaith newydd yn fawreddog.[[cite:cb20-gh-llangynwyd]] Codwyd porthdy mawr â dau dŵr yn wynebu’r cwrt allanol, tua 1262–3 yn ôl pob tebyg, yn y blynyddoedd pan oedd y Gilbert de Clare ifanc yn cymryd ei diroedd. Fe’i cymharwyd â phorthdy mawr Castell Caerffili, a ddechreuodd yr un Gilbert ychydig flynyddoedd wedyn, ac ychwanegwyd tŵr siâp D yn yr un dull ychydig i’r gogledd ohono.[[cite:cb20-gh-llangynwyd]]",
        "Mae mur y cwrt mewnol wedi’i godi’n fwy garw, ac efallai ei fod yn hŷn na difrod 1257.[[cite:cb20-gh-llangynwyd]] Gwelodd Cadrawd i’r adeiladwyr ddefnyddio’r cerrig a gafwyd yn y fan, heb fawr o galch. Disgrifiodd un cwrt â thyrau ar ei ochrau, y neuadd fawr a’r ystafelloedd wedi’u codi yn erbyn y muriau allanol ac yn edrych i’r cwrt, ffos wlyb a ffos sych, a phont godi gyda barbican ar y cae i’r gorllewin.[[cite:cb20-cadrawd-castle]]",
        "-> place-caerffili.html | Castell Caerffili",
        "## Tân yn 1294–5",
        "Prin y safodd y castell ddeng mlynedd ar hugain arall. Yn 1294 roedd aflonyddwch mawr ar draws y de, ac yng ngwanwyn 1295 cododd y wlad gyfan. Daeth Madog i lawr o Eryri a llosgi Caernarfon, goresgynnodd arweinydd arall Benfro a Chaerfyrddin, ‘ac ymddengys i Forgan o Afan ennill meistrolaeth lwyr ar Forgannwg ar un adeg’.[[cite:cb20-clark-1294]] Yn y gwrthryfel hwnnw llosgwyd Castell Llangynwyd, ac nid ymddengys iddo gael ei adfer byth.[[cite:cb20-gh-llangynwyd]]",
        "-> event-madog-ap-llywelyns-revolt.html | Gwrthryfel Madog ap Llywelyn, 1294–5",
        "Nid oedd gwŷr Tir Iarll wedi anghofio’u hawliau. Ddwy flynedd yn ddiweddarach, yng Ngorffennaf 1297, talasant ddirwy o gan marc gyda’r Iarlles Joan, gweddw’r Iarll Gilbert, ‘er mwyn sicrhau eu hen arferion’.[[cite:cb20-clark-tiriarll]] Codasant eto yn y blynyddoedd cythryblus wedi 1307, a dirwywyd gwŷr Tir Iarll ddau gan marc am godi yn erbyn y brenin, a gwŷr Castell-nedd bedwar cant.[[cite:cb20-cadrawd-lordship]] Yn ddiweddarach maddeuwyd peth o’r ddirwy: yn 1315 arbedwyd un ar ddeg o wŷr Tir Iarll rhag talu hanner can marc o’r hyn a oedd arnynt.[[cite:cb20-clark-tiriarll]]",
        "## Cadair Tir Iarll",
        "Am ei beirdd y cofir Tir Iarll orau yng Nghymru. Mae Llawysgrifau Iolo, a argraffwyd gan Gadrawd, yn adrodd i Gadair Tir Iarll gael ei sefydlu gan Forgan, arglwydd Aberafan, ac i ‘yr Iarll Clare olaf ond un’ roi iddi dir âr ym Metws, Llangynwyd a Llangeinwyr, gyda phori am chwe mis yr haf.[[cite:cb20-cadrawd-chair]]",
        "Yn yr hanes hwn cyfarfu’r gadair bob yn ail yn eglwysi Betws a Llangynwyd, gan amlaf ar lawnt Betws, twmpath Crug y Diwlith a lawnt y Baidan. Dywedir i Gilbert de Clare ei chymryd dan ei nawdd ac adnewyddu hen hawliau beirdd a phrydyddion Cymru, fel y gallai unrhyw fardd neu gerddor a wyddai naw rheol cerdd dafod ddod ger ei bron yn ddiogel.[[cite:cb20-cadrawd-chair]] Mewn arglwyddiaeth lle llosgwyd y castell a’i adael, parhaodd cadair y beirdd.",
        "Twmpath mawr ar fynydd Margam yw Crug y Diwlith, tua dwy filltir a hanner i’r gorllewin o eglwys Llangynwyd. Fe’i cyfrifid yn un o saith rhyfeddod Morgannwg, oherwydd yn ôl traddodiad ni welwyd gwlith arno erioed, a dywedid bod beirdd Tir Iarll yn ymgynnull yno ar 24 Mehefin, Gŵyl Ifan.[[cite:cb20-cadrawd-chair]]",
        "## Plwyf Sant Cynwyd",
        "Cymerodd y castell ei enw o’r plwyf, a’r plwyf o’i sant. Ystyrir bod eglwys Llangynwyd wedi’i chysegru i Gynwyd Cynwydion, un o Wŷr y Gogledd, ac mae Ffynnon Gynwyd, ei ffynnon, ger yr eglwys.[[cite:sp-cynwyd-lbs]] Bu Llangynwyd unwaith yn blwyf ucheldir eang o fwy na 15,000 o erwau, yn gyfoethog mewn glo a mwyn haearn, a thyfodd tref Maesteg o’i fewn.[[cite:f16a-lewis-llangynwyd]]",
        "Mae’r plwyf yn cadw hen straeon ei hun. Mae un yn dweud i Edward II, wedi iddo adael Castell Caerffili yn 1326, gael lloches yn y plwyf hwn yng Ngelli Lenor Fawr, ac i dderwen yr eisteddai ynddi, a elwid Cadair Edward, sefyll hyd ychydig flynyddoedd cyn 1849.[[cite:f16a-lewis-llangynwyd]] Ac mae Llangynwyd yn cadw’r Fari Lwyd yn ei ffurf buraf, bob Dydd Calan, gyda’r hen benillion yn cael eu canu wrth y drws cyn gadael y Fari i mewn.[[cite:lr-mari-folk]]",
        "-> story-mari-lwyd.html | Y Fari Lwyd",
        "-> event-the-capture-of-edward-ii-in-wales.html | Dal Edward II yng Nghymru",
        "Ymhell wedi i’r castell syrthio, cadwodd yr arglwyddiaeth ei hen lysoedd. Cafodd arolwg a wnaed ar 8 Medi 1650 fod dau lys lît yn cael eu cynnal bob blwyddyn, ar 1 Mai ac ar Ŵyl Fihangel, 29 Medi. Roedd gan y tenantiaid hawl pori ar Fforest Fawr, tua 500 erw o dir yr arglwydd, ac ymgynullent dan arfau gerbron Syr Thomas Mansel, rhaglaw’r cantref. Nododd yr un arolwg fur adfeiliedig y dywedid ei fod yn gastell.[[cite:cb20-cadrawd-lordship]]",
        "## Castell Llangynwyd Heddiw",
        "Ychydig o’r castell sydd i’w weld uwchben y ddaear. Mae rhai cyrsiau o dyrau’r porthdy’n sefyll o hyd, gyda rhannau o’r llenfur a sylfeini adeiladau yn y cwrt; mae’r tir anwastad yn y cwrt yn cuddio gwaith maen a syrthiodd.[[cite:cb20-gh-llangynwyd]] Cloddiwyd rhan o’r safle yn 1906, ac mae’n heneb gofrestredig bellach, wedi’i gwarchod gan y gyfraith.[[cite:cb20-gh-llangynwyd]]",
        "Pan ymwelodd Cadrawd, roedd yr adfail dan wisg werdd. Tyfai rhedyn yn y ffos gydag ysgall y gors a thafod yr hydd, tyfai mafon gwyllt a cherddin ar y muriau, ac edrychai coed derw ac ynn i lawr ar fforest o lysiau’r angel yn y prif adeilad.[[cite:cb20-cadrawd-castle]] Soniai pobl y plwyf am dwnnel dan y ddaear i Bontrhydycyff, ddwy filltir i ffwrdd, ac am gist haearn o drysor wedi’i chuddio mewn ystafell ddirgel yn y castell, dan warchod ysbryd a chwythai gannwyll unrhyw un a ddeuai’n agos ati.[[cite:cb20-cadrawd-castle]] Heddiw mae’r glyn yn dawel, ond mae’r ddwy nant yn dal i gwrdd islaw’r castell, fel y gwnaent pan ddaeth y tywysogion, ac mae hen eglwys Sant Cynwyd yn dal i sefyll dafliad carreg i ffwrdd dros y caeau.[[cite:cb20-cadrawd-castle]]",
        "## Rhagor i’w Ddarllen",
        "-> place-kenfig-castle.html | Castell Cynffig, yn yr hen arglwyddiaeth",
        "-> place-margam.html | Abaty Margam",
        "-> place-llantrisant-castle.html | Castell Llantrisant, a godwyd i arglwyddiaeth fryniog Meisgyn",
        "-> town-maesteg.html | Maesteg",
        "-> town-bridgend.html | Pen-y-bont ar Ogwr",
        "-> castles.html | Cestyll Cymru",
    ],
)


LONG["llantrisant-castle"] = dict(
    en=[
        "On the hilltop of Llantrisant, beside the church of the three saints, a single broken tower stands against the sky. It is the last high piece of Llantrisant Castle, built in the 1240s to hold the hill lordship of Meisgyn, and it looks out over the whole Vale of Glamorgan to the Bristol Channel.[[cite:cb20-gh-llantrisant,cb20-lewis-llantrisant]] The castle was small, but it stood at the gate between the uplands and the lowlands, and it saw great days: an earl’s daughter born within its walls, a captured king brought to its door, and a borough of freemen who still walk their bounds.[[cite:cb20-clark-llantrisant,e2-notes,g08-bbc-bounds2010]]",
        "|| Stands | On a spur beside the parish church, in a pass between two hills[[cite:cb20-gh-llantrisant,cb20-lewis-llantrisant]]",
        "|| Built | About 1246, by Richard de Clare, lord of Glamorgan[[cite:cb20-gh-llantrisant,cb20-lloyd-miskin]]",
        "|| Lordship | Meisgyn and Glynrhondda[[cite:cb20-gh-llantrisant]]",
        "|| Main remain | The north tower, called the Raven (Y Gigfran)[[cite:cb20-gh-llantrisant]]",
        "|| Protected | Scheduled monument GM074[[cite:cb20-gh-llantrisant]]",
        "## The Hill of the Three Saints",
        "Llantrisant means the church of the three saints. They are Illtud, Gwyno and Tyfodwg, and the parish was once so large that three of its five old chapels were Llantwit Fardre, Ystradyfodwg and Llanwonno.[[cite:cf-cr-llantrisant,sp-tyfodwg-lbs]] The church stands on the summit of the hill, and the castle was built on a small steep spur right beside it.[[cite:cb20-gh-llantrisant]]",
        "The place was made for a stronghold. Town, church and castle sit in a saddle between two hills, on the edge of the escarpment that marks the southern side of the Glamorgan uplands.[[cite:cb20-gh-llantrisant]] Samuel Lewis wrote in 1849 that the town lay in a pass over a mountain ridge, and that from the brow of the hill the whole Vale of Glamorgan could be seen, from its eastern end to the mouth of the Ogmore.[[cite:cb20-lewis-llantrisant]] Whoever held this hill held the road from the hills to the sea.",
        "## Meisgyn and Its Welsh Lords",
        "When the Normans took the lowlands of Glamorgan, they did not take everything. J. E. Lloyd wrote that the hill regions of Meisgyn, Glynrhondda and Senghenydd were left in the hands of the Welsh, who ranged over the wide moorlands with their sheep and cattle.[[cite:cb20-lloyd-miskin]] For more than a century Meisgyn was ruled by its own Welsh lords.",
        "The last of them was Hywel ap Maredudd. In 1242 there was a quarrel between Hywel ap Maredudd, lord of Miskin, Rhys ap Gruffudd, lord of Senghenydd, and Gilbert de Turberville of Coety, which the earl’s friends came down to settle at Cardiff. They held a county court there on 28 July 1242 and took hostages from the Welshmen.[[cite:cb20-clark-llantrisant]] The new lord of Glamorgan, Richard de Clare, had other plans for the hills.",
        "## Richard de Clare’s Castle",
        "Richard de Clare, Earl of Gloucester and Hertford, had ruled Glamorgan since 1240. In 1246, Lloyd writes, he drove Hywel ap Maredudd out of Miskin, ‘so that he was forced to take refuge in Gwynedd and abandon his territory to the chief lord’. The conquest of Miskin was final, ‘and the earl built there the castle of Llantrisant’.[[cite:cb20-lloyd-miskin]]",
        "The sources do not quite agree on the year. A history of the Cowbridge charters puts the seizure of Miskin and Glynrhondda in 1245, and says that in Miskin the earl founded both the castle and the town of Llantrisant; the castle surveys give 1246, or about 1250.[[cite:g08-pcw-cowcharters,cb20-gh-llantrisant]] A Norman castle of earth and timber may have stood on the spur before, beside the great twelfth-century church, but the stone castle was the earl’s.[[cite:cb20-gh-llantrisant]]",
        "It was the head of the two lordships of Meisgyn and Glynrhondda, the place where their courts were held and their prisoners kept.[[cite:cb20-gh-llantrisant,cb20-lewis-llantrisant]] Yet the people of these hills were still Welsh, and the earls knew it. In the inquests of the thirteenth century the jurors at Cardiff were all English, but G. T. Clark found that ‘At Llantrissent and at Llangonydd all are Welsh’.[[cite:cb20-clark-tiriarll]]",
        "## A Small Castle of Great Strength",
        "The castle was not large. It had a small, roughly oval court about 30 metres from north to south and 25 metres across, closed by a stout wall with great round towers at its north and south ends. The north tower was some 14 metres across; the south tower was smaller, about 10 or 11 metres. There may have been at least one more tower.[[cite:cb20-gh-llantrisant]]",
        "The ground falls steeply away on every side but the north. There lay a curving outer court, the open green of today, which was probably walled too.[[cite:cb20-gh-llantrisant]] Lewis wrote that the castle ‘originally comprised two wards, and appears to have been a place of great strength’.[[cite:cb20-lewis-llantrisant]] Parts of the stone facing of the spur can still be seen, and ditches cut it off from the rest of the ridge on the east and west.[[cite:cb20-gh-llantrisant]]",
        "The great north tower had a name. It was called the Raven, Y Gigfran in Cymraeg, and in the early sixteenth century the ‘Gilguran’ tower.[[cite:cb20-gh-llantrisant]] A doorway half-way up its wall points to the middle of the thirteenth century, and it shows how high the curtain wall stood, for it once opened onto the wall-walk.[[cite:cb20-gh-llantrisant]] G. T. Clark thought the fragment belonged to the great age of castle building under Henry III or Edward I.[[cite:cb20-clark-llantrisant]]",
        "## An Earl’s Household",
        "The castle was more than a garrison. At Christmas 1252, Clark records, a daughter was born to the Earl of Gloucester at Llantrisant, ‘probably within the castle’.[[cite:cb20-clark-llantrisant]] The lords of Glamorgan moved about their lands with their households, and for that Christmas the court of the most powerful lord in south Wales was here on the hill.",
        "When Earl Richard died in July 1262, his son was still under age. The king gave the castles of Glamorgan, Llantrisant and Llangynwyd among them, into the keeping of Humphrey de Bohun, and Philip Basset the justiciar was told to make John de Breos hand Llantrisant Castle over to him.[[cite:cb20-clark-llantrisant,cb20-clark-tiriarll]] The next summer the young earl, Gilbert de Clare, came of age, did homage, and was given the castles of Cardiff, Newport and Llantrisant.[[cite:cb20-clark-llantrisant]] Lewis notes that Gilbert ‘the Red’ did homage for Llantrisant to Edward I.[[cite:cb20-lewis-llantrisant]]",
        "-> place-llangynwyd-castle.html | Llangynwyd Castle, in the neighbouring lordship of Tir Iarll",
        "-> place-caerffili.html | Caerphilly Castle, built by Gilbert de Clare",
        "## The Gate of 1297",
        "The late thirteenth century was a time of risings in the hills. The castle was captured and despoiled in the wars and risings of those years and the early fourteenth century.[[cite:cb20-gh-llantrisant]] After Earl Gilbert died in 1295, the men of the lordships bargained hard for their rights. In July 1297 the men of Miskin and Glynrhondda were said to owe five hundred marks, paid ‘to be secured in their ancient customs’.[[cite:cb20-clark-llantrisant]]",
        "In the same month, on 15 July 1297, Walter de Hacklut, the keeper of Glamorgan, was ordered to finish the gate of the castle of Llantrisant, which he had begun.[[cite:cb20-clark-llantrisant]] The castle was being made ready for whatever came next.",
        "## Keepers of the Castle",
        "In the fourteenth century Llantrisant had its own constable, paid thirteen pounds, six shillings and eightpence a year, while the constable of the far greater Caerphilly had forty pounds.[[cite:cb20-clark-llantrisant]] In 1316, the year of the rising of Llywelyn Bren in the hills of Glamorgan, the king gave the keeping of Llantrisant Castle and of the forest of Miskin to William Fleming. Fleming afterwards fell from favour and ‘was executed at Cardiff for treason’.[[cite:cb20-clark-llantrisant]]",
        "The hill country stood behind Llywelyn Bren. Clark calls him ‘a landowner on the left bank of the Taff, within the hill country’, and when his rising of 1316 was over, those who had to give bail included his wife Llewelina, his sons and his neighbours. One of them was named simply ‘Res Miskyn’, Rhys of Meisgyn, the lordship that Llantrisant Castle was built to hold.[[cite:cb20-clark-llantrisant]] The men of these hills had not forgotten their own lords.",
        "-> person-llywelyn-bren.html | Llywelyn Bren, lord of Senghenydd",
        "## A King Comes to Llantrisant",
        "The most famous days in the castle’s story came in the autumn of 1326. Queen Isabella and Roger Mortimer had risen against Edward II, and the king fled west into Wales with his favourite, Hugh Despenser the younger, lord of Glamorgan.[[cite:g08-cadw-caerphilly,e2-murimuth]] He moved from Chepstow to Cardiff and Caerphilly, then to Margam and Neath.[[cite:cp-cpr-1326]]",
        "In those days the king put his trust in the men of Glamorgan. From Caerphilly and Neath he gave the keeping of Llantrisant Castle to three Welshmen: Dafydd ap Meurig, Hywel Sais and Gruffudd ap Ieuan.[[cite:cp-cpr-1326]] Welshmen were named to raise the people of Miskin and Glynrhondda, with the other hill lordships, against the queen’s forces.[[cite:cp-cpr-1326]] Men were pardoned on condition that they went to Caerphilly Castle and stayed there in its defence at the king’s wages, and the merchants of Glamorgan were told to bring corn, bread, ale, meat and fish to the castle ‘where the king is staying’.[[cite:cp-cpr-1326]] Caerphilly held out for him long after he was taken, until well into 1327.[[cite:cp-cpr-1326,cp-cpr-1327]]",
        "It was not enough. The queen sent Master Rhys ap Hywel, a Welshman ‘very well known in all that country’, with the Earl of Leicester to find the king.[[cite:e2-baker]] On 16 November 1326, says a London chronicle written at the time, ‘the lord king Edward, fleeing into Wales, was taken by the Welsh and led to the castle of Lantrosin near Neath’, that is, to Llantrisant.[[cite:e2-notes]] Despenser was taken nearby ‘in a certain wood’.[[cite:e2-notes]] In 1909 a marble stone was set in a wall at Pant-y-Brâd, on the old road between Tonyrefail and Llantrisant, to mark where it happened.[[cite:e2-plaque]]",
        "From Llantrisant the king was taken out of Wales. The Earl of Lancaster led him ‘by Monmouth and Ledbury and other places’ to his castle of Kenilworth.[[cite:e2-murimuth]] He never ruled again. On 20 November, at Hereford, the great seal of England was taken from him, and Parliament met on 7 January 1327.[[cite:e2-notes]]",
        "-> event-the-capture-of-edward-ii-in-wales.html | The capture of Edward II in Wales",
        "## Glyndŵr and the End of the Castle",
        "The castle stood through the fourteenth century. Then came the rising of Owain Glyndŵr. The Cardiff Records, the great printed collection of that city’s archives, say that Llantrisant Castle was destroyed by Owain Glyndŵr in 1404 and probably never rebuilt.[[cite:cf-cr-llantrisant]] The castle survey gives a gentler account, that it was repaired and kept into the fifteenth century and was in ruins by the early sixteenth.[[cite:cb20-gh-llantrisant]] Either way, the prince’s war of 1404 swept through Glamorgan, and the castle’s days of strength were over.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "Its prison was remembered longer than its walls. In 1829, Lewis wrote, workmen clearing the rubbish around the foundations found the dungeon which, according to John Leland, the Tudor traveller, had once been the prison for the lordships of Miskin and Glynrhondda.[[cite:cb20-lewis-llantrisant]] Castella, the old house of the Traherne family nearby, took its name, Lewis thought, from an outpost of the castle.[[cite:cb20-lewis-llantrisant]]",
        "## The Borough Under the Castle",
        "The town grew up beside the castle. The borough is first named in 1262, and Clark counted it one of the six boroughs of Glamorgan, with Cardiff, Cowbridge, Kenfig, Aberavon and Neath.[[cite:cb20-gh-llantrisant,cb20-clark-llantrisant]] Its royal charter came in 1346. The townsfolk are said to have won their freedom for their part at the battle of Crécy that year, for Llantrisant was known for its longbowmen.[[cite:g08-bbc-bounds2010,g08-bbc-freemen2024]]",
        "The castle stayed at the heart of the town’s government long after it fell. Under the old charter, Lewis wrote, the corporation was made up of the constable of the castle, a steward, a portreeve, twelve aldermen and the burgesses. Twice a year the courts leet met before the constable of the castle, the steward and the portreeve, and it was the constable who chose the portreeve and the overseers of the markets and the commons.[[cite:cb20-lewis-llantrisant]]",
        "The freemen still keep their rights. Every seven years they walk the seven-mile boundary of the borough, led by the bearer of the town’s mace of 1633, and the sons and grandsons of freemen are bounced on the boundary stone.[[cite:g08-bbc-bounds2010]] In June 2024 women walked the bounds as freemen for the first time.[[cite:g08-bbc-freemen2024]] On the green where the outer court of the castle lay stands the Guildhall, rebuilt in 1773, which may stand on the site of a medieval court house.[[cite:g08-cadw-llguildhall,cb20-gh-llantrisant]] A plaque on its porch remembers Sir David Evans, born at Glanmychydd Farm in the parish, who became Lord Mayor of London in 1891.[[cite:g08-cadw-llguildhall]]",
        "## Llantrisant Castle Today",
        "Little is left. The north side of the Raven tower rises about 13 metres, dark and ivy-covered, and on the south-west flank there is the overgrown base of a half-round tower. The rest of the curtain wall has almost gone.[[cite:cb20-gh-llantrisant]] The site is a public green, and the castle is a scheduled monument, protected by law.[[cite:cb20-gh-llantrisant]] To the west the church of the three saints still keeps its place beside the castle. It was an aisled Norman church before it was rebuilt in the nineteenth century, and it was already old when the earl’s masons came to build the tower.[[cite:cb20-gh-llantrisant]]",
        "Stand by the tower and look south. Lewis called the view from this hill ‘indescribably beautiful’: the woods of the Vale below, the Bristol Channel beyond, and the hills of England in the distance.[[cite:cb20-lewis-llantrisant]] It is the same view the constables watched over, and the same road from the hills that the castle was built to guard.[[cite:cb20-gh-llantrisant]]",
        "## More to Read",
        "-> town-llantrisant.html | Llantrisant",
        "-> person-william-price.html | Dr William Price of Llantrisant",
        "-> place-llangynwyd-castle.html | Llangynwyd Castle",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Ar ben bryn Llantrisant, wrth eglwys y tri sant, saif un tŵr drylliedig yn erbyn yr awyr. Dyma’r darn uchel olaf o Gastell Llantrisant, a godwyd yn y 1240au i ddal arglwyddiaeth fryniog Meisgyn, ac mae’n edrych dros Fro Morgannwg gyfan at Fôr Hafren.[[cite:cb20-gh-llantrisant,cb20-lewis-llantrisant]] Castell bach oedd hwn, ond safai yn y porth rhwng yr ucheldir a’r iseldir, a gwelodd ddyddiau mawr: merch iarll yn cael ei geni o fewn ei furiau, brenin a ddaliwyd yn cael ei ddwyn at ei ddrws, a bwrdeistref o ryddfreinwyr sy’n dal i gerdded eu ffiniau.[[cite:cb20-clark-llantrisant,e2-notes,g08-bbc-bounds2010]]",
        "|| Saif | Ar esgair wrth eglwys y plwyf, mewn bwlch rhwng dau fryn[[cite:cb20-gh-llantrisant,cb20-lewis-llantrisant]]",
        "|| Codwyd | Tua 1246, gan Richard de Clare, arglwydd Morgannwg[[cite:cb20-gh-llantrisant,cb20-lloyd-miskin]]",
        "|| Arglwyddiaeth | Meisgyn a Glynrhondda[[cite:cb20-gh-llantrisant]]",
        "|| Prif olion | Y tŵr gogleddol, a elwid y Gigfran[[cite:cb20-gh-llantrisant]]",
        "|| Gwarchodir | Heneb gofrestredig GM074[[cite:cb20-gh-llantrisant]]",
        "## Bryn y Tri Sant",
        "Ystyr Llantrisant yw eglwys y tri sant. Y rhain yw Illtud, Gwyno a Thyfodwg, a bu’r plwyf unwaith mor fawr fel mai Llanilltud Faerdref, Ystradyfodwg a Llanwynno oedd tri o’i bum hen gapel.[[cite:cf-cr-llantrisant,sp-tyfodwg-lbs]] Saif yr eglwys ar gopa’r bryn, a chodwyd y castell ar esgair fach serth wrth ei hymyl.[[cite:cb20-gh-llantrisant]]",
        "Roedd y lle wedi’i lunio ar gyfer caer. Mae’r dref, yr eglwys a’r castell mewn bwlch rhwng dau fryn, ar ymyl y sgarp sy’n nodi ochr ddeheuol ucheldir Morgannwg.[[cite:cb20-gh-llantrisant]] Ysgrifennodd Samuel Lewis yn 1849 fod y dref mewn bwlch dros grib fynyddig, ac y gellid gweld o ael y bryn Fro Morgannwg gyfan, o’i phen dwyreiniol hyd aber Ogwr.[[cite:cb20-lewis-llantrisant]] Pwy bynnag a ddaliai’r bryn hwn a ddaliai’r ffordd o’r bryniau i’r môr.",
        "## Meisgyn a’i Harglwyddi Cymreig",
        "Pan gipiodd y Normaniaid iseldir Morgannwg, ni chymerasant bopeth. Ysgrifennodd J. E. Lloyd i froydd bryniog Meisgyn, Glynrhondda a Senghennydd gael eu gadael yn nwylo’r Cymry, a grwydrai’r rhosydd eang gyda’u defaid a’u gwartheg.[[cite:cb20-lloyd-miskin]] Am fwy na chanrif rheolid Meisgyn gan ei harglwyddi Cymreig ei hun.",
        "Yr olaf ohonynt oedd Hywel ap Maredudd. Yn 1242 bu ffrae rhwng Hywel ap Maredudd, arglwydd Meisgyn, Rhys ap Gruffudd, arglwydd Senghennydd, a Gilbert de Turberville o Goety, y daeth cyfeillion yr iarll i lawr i’w setlo yng Nghaerdydd. Cynhaliasant lys sir yno ar 28 Gorffennaf 1242 a chymryd gwystlon gan y Cymry.[[cite:cb20-clark-llantrisant]] Roedd gan arglwydd newydd Morgannwg, Richard de Clare, gynlluniau eraill ar gyfer y bryniau.",
        "## Castell Richard de Clare",
        "Roedd Richard de Clare, Iarll Caerloyw a Hertford, wedi rheoli Morgannwg ers 1240. Yn 1246, medd Lloyd, gyrrodd Hywel ap Maredudd allan o Feisgyn, ‘fel y gorfu iddo ffoi i Wynedd a gadael ei diriogaeth i’r prif arglwydd’. Roedd concwest Meisgyn yn derfynol, ‘a chododd yr iarll yno gastell Llantrisant’.[[cite:cb20-lloyd-miskin]]",
        "Nid yw’r ffynonellau’n cytuno’n llwyr ar y flwyddyn. Mae hanes siarteri’r Bont-faen yn rhoi cipio Meisgyn a Glynrhondda yn 1245, ac yn dweud i’r iarll sefydlu castell a thref Llantrisant ym Meisgyn; mae arolygon y castell yn rhoi 1246, neu tua 1250.[[cite:g08-pcw-cowcharters,cb20-gh-llantrisant]] Efallai i gastell pridd a phren Normanaidd sefyll ar yr esgair o’r blaen, wrth yr eglwys fawr o’r ddeuddegfed ganrif, ond yr iarll biau’r castell carreg.[[cite:cb20-gh-llantrisant]]",
        "Hwn oedd pen dwy arglwyddiaeth Meisgyn a Glynrhondda, y man lle cynhelid eu llysoedd ac y cedwid eu carcharorion.[[cite:cb20-gh-llantrisant,cb20-lewis-llantrisant]] Eto Cymry oedd pobl y bryniau hyn o hyd, a gwyddai’r ieirll hynny. Yn arolygon y drydedd ganrif ar ddeg Saeson oedd y rheithwyr i gyd yng Nghaerdydd, ond cafodd G. T. Clark mai ‘Yn Llantrisant ac yn Llangynwyd Cymry ydynt i gyd’.[[cite:cb20-clark-tiriarll]]",
        "## Castell Bach Cadarn Iawn",
        "Nid oedd y castell yn fawr. Roedd ganddo gwrt bach, hirgrwn yn fras, tua 30 metr o’r gogledd i’r de a 25 metr ar draws, wedi’i gau gan fur cadarn gyda thyrau crwn mawr yn ei ben gogleddol a’i ben deheuol. Roedd y tŵr gogleddol tua 14 metr ar draws; roedd y tŵr deheuol yn llai, tua 10 neu 11 metr. Efallai fod o leiaf un tŵr arall.[[cite:cb20-gh-llantrisant]]",
        "Mae’r tir yn disgyn yn serth ar bob ochr ond y gogledd. Yno gorweddai cwrt allanol crwm, llain las heddiw, a oedd â mur o’i amgylch hefyd yn ôl pob tebyg.[[cite:cb20-gh-llantrisant]] Ysgrifennodd Lewis ‘fod i’r castell yn wreiddiol ddwy ward, ac ymddengys iddo fod yn lle cadarn iawn’.[[cite:cb20-lewis-llantrisant]] Gellir gweld rhannau o wyneb carreg yr esgair o hyd, ac mae ffosydd yn ei thorri i ffwrdd o weddill y grib ar y dwyrain a’r gorllewin.[[cite:cb20-gh-llantrisant]]",
        "Roedd gan y tŵr gogleddol mawr enw. Fe’i gelwid y Gigfran, ac yn gynnar yn yr unfed ganrif ar bymtheg y tŵr ‘Gilguran’.[[cite:cb20-gh-llantrisant]] Mae drws hanner ffordd i fyny ei fur yn awgrymu canol y drydedd ganrif ar ddeg, ac mae’n dangos pa mor uchel y safai’r llenfur, oherwydd agorai unwaith i’r rhodfa.[[cite:cb20-gh-llantrisant]] Tybiai G. T. Clark fod y darn yn perthyn i oes fawr codi cestyll dan Harri III neu Edward I.[[cite:cb20-clark-llantrisant]]",
        "## Teulu Iarll",
        "Roedd y castell yn fwy na garsiwn. Adeg Nadolig 1252, medd Clark, ganed merch i Iarll Caerloyw yn Llantrisant, ‘yn y castell yn ôl pob tebyg’.[[cite:cb20-clark-llantrisant]] Symudai arglwyddi Morgannwg o gwmpas eu tiroedd gyda’u teuluoedd, ac am y Nadolig hwnnw roedd llys arglwydd cryfaf de Cymru yma ar y bryn.",
        "Pan fu farw’r Iarll Richard yng Ngorffennaf 1262, roedd ei fab dan oed o hyd. Rhoddodd y brenin gestyll Morgannwg, Llantrisant a Llangynwyd yn eu plith, i ofal Humphrey de Bohun, a dywedwyd wrth Philip Basset yr ustus am beri i John de Breos drosglwyddo Castell Llantrisant iddo.[[cite:cb20-clark-llantrisant,cb20-clark-tiriarll]] Yr haf nesaf daeth yr iarll ifanc, Gilbert de Clare, i’w oed, gwnaeth wrogaeth, a chafodd gestyll Caerdydd, Casnewydd a Llantrisant.[[cite:cb20-clark-llantrisant]] Noda Lewis i Gilbert ‘y Coch’ wneud gwrogaeth am Lantrisant i Edward I.[[cite:cb20-lewis-llantrisant]]",
        "-> place-llangynwyd-castle.html | Castell Llangynwyd, yn arglwyddiaeth gyfagos Tir Iarll",
        "-> place-caerffili.html | Castell Caerffili, a godwyd gan Gilbert de Clare",
        "## Porth 1297",
        "Roedd diwedd y drydedd ganrif ar ddeg yn gyfnod o wrthryfeloedd yn y bryniau. Cipiwyd ac ysbeiliwyd y castell yn rhyfeloedd a gwrthryfeloedd y blynyddoedd hynny a dechrau’r bedwaredd ganrif ar ddeg.[[cite:cb20-gh-llantrisant]] Wedi marw’r Iarll Gilbert yn 1295, bargeiniodd gwŷr yr arglwyddiaethau’n galed am eu hawliau. Yng Ngorffennaf 1297 dywedid bod gwŷr Meisgyn a Glynrhondda’n talu pum can marc ‘er mwyn sicrhau eu hen arferion’.[[cite:cb20-clark-llantrisant]]",
        "Yn yr un mis, ar 15 Gorffennaf 1297, gorchmynnwyd Walter de Hacklut, ceidwad Morgannwg, i orffen porth castell Llantrisant, a ddechreuasai.[[cite:cb20-clark-llantrisant]] Roedd y castell yn cael ei baratoi ar gyfer beth bynnag a ddeuai nesaf.",
        "## Ceidwaid y Castell",
        "Yn y bedwaredd ganrif ar ddeg roedd gan Lantrisant ei gwnstabl ei hun, a delid tair punt ar ddeg, chwe swllt ac wyth geiniog y flwyddyn, tra cai cwnstabl Caerffili, castell llawer mwy, ddeugain punt.[[cite:cb20-clark-llantrisant]] Yn 1316, blwyddyn gwrthryfel Llywelyn Bren ym mryniau Morgannwg, rhoddodd y brenin Gastell Llantrisant a fforest Meisgyn i ofal William Fleming. Wedyn collodd Fleming ffafr ac ‘fe’i dienyddiwyd yng Nghaerdydd am frad’.[[cite:cb20-clark-llantrisant]]",
        "Safai’r wlad fryniog y tu ôl i Lywelyn Bren. Geilw Clark ef yn ‘dirfeddiannwr ar lan chwith afon Taf, yn y wlad fryniog’, a phan ddaeth ei wrthryfel yn 1316 i ben, roedd ei wraig Llewelina, ei feibion a’i gymdogion ymhlith y rhai a fu’n gorfod rhoi meichiau. Galwyd un ohonynt yn syml yn ‘Res Miskyn’, Rhys o Feisgyn, yr arglwyddiaeth y codwyd Castell Llantrisant i’w dal.[[cite:cb20-clark-llantrisant]] Nid oedd gwŷr y bryniau hyn wedi anghofio’u harglwyddi eu hunain.",
        "-> person-llywelyn-bren.html | Llywelyn Bren, arglwydd Senghennydd",
        "## Brenin yn Dod i Lantrisant",
        "Daeth dyddiau enwocaf hanes y castell yn hydref 1326. Roedd y Frenhines Isabella a Roger Mortimer wedi codi yn erbyn Edward II, a ffodd y brenin tua’r gorllewin i Gymru gyda’i ffefryn, Hugh Despenser yr ieuengaf, arglwydd Morgannwg.[[cite:g08-cadw-caerphilly,e2-murimuth]] Symudodd o Gas-gwent i Gaerdydd a Chaerffili, ac yna i Fargam a Chastell-nedd.[[cite:cp-cpr-1326]]",
        "Yn y dyddiau hynny rhoddodd y brenin ei ffydd yng ngwŷr Morgannwg. O Gaerffili a Chastell-nedd rhoddodd Gastell Llantrisant i ofal tri Chymro: Dafydd ap Meurig, Hywel Sais a Gruffudd ap Ieuan.[[cite:cp-cpr-1326]] Enwyd Cymry i godi pobl Meisgyn a Glynrhondda, gyda’r arglwyddiaethau bryniog eraill, yn erbyn lluoedd y frenhines.[[cite:cp-cpr-1326]] Cafodd dynion bardwn ar yr amod eu bod yn mynd i Gastell Caerffili ac yn aros yno i’w amddiffyn ar gyflog y brenin, a dywedwyd wrth fasnachwyr Morgannwg am ddod ag ŷd, bara, cwrw, cig a physgod i’r castell ‘lle mae’r brenin yn aros’.[[cite:cp-cpr-1326]] Daliodd Caerffili allan drosto ymhell wedi iddo gael ei ddal, hyd ymhell i 1327.[[cite:cp-cpr-1326,cp-cpr-1327]]",
        "Nid oedd hynny’n ddigon. Anfonodd y frenhines Feistr Rhys ap Hywel, Cymro ‘adnabyddus iawn yn yr holl wlad honno’, gydag Iarll Caerlŷr i ddod o hyd i’r brenin.[[cite:e2-baker]] Ar 16 Tachwedd 1326, medd cronicl o Lundain a ysgrifennwyd ar y pryd, ‘daliwyd yr arglwydd frenin Edward, wrth ffoi i Gymru, gan y Cymry a’i arwain i gastell Lantrosin ger Castell-nedd’, hynny yw, i Lantrisant.[[cite:e2-notes]] Daliwyd Despenser gerllaw ‘mewn rhyw goedwig’.[[cite:e2-notes]] Yn 1909 gosodwyd carreg farmor mewn wal ym Mhant-y-Brâd, ar yr hen ffordd rhwng Tonyrefail a Llantrisant, i nodi’r fan.[[cite:e2-plaque]]",
        "O Lantrisant aethpwyd â’r brenin allan o Gymru. Arweiniodd Iarll Lancaster ef ‘trwy Drefynwy a Ledbury a lleoedd eraill’ i’w gastell yn Kenilworth.[[cite:e2-murimuth]] Ni theyrnasodd byth eto. Ar 20 Tachwedd, yn Henffordd, cymerwyd sêl fawr Lloegr oddi arno, a chyfarfu’r Senedd ar 7 Ionawr 1327.[[cite:e2-notes]]",
        "-> event-the-capture-of-edward-ii-in-wales.html | Dal Edward II yng Nghymru",
        "## Glyndŵr a Diwedd y Castell",
        "Safodd y castell drwy’r bedwaredd ganrif ar ddeg. Yna daeth gwrthryfel Owain Glyndŵr. Dywed Cofnodion Caerdydd, y casgliad printiedig mawr o archifau’r ddinas honno, i Gastell Llantrisant gael ei ddinistrio gan Owain Glyndŵr yn 1404 ac na chafodd ei ailgodi yn ôl pob tebyg.[[cite:cf-cr-llantrisant]] Mae arolwg y castell yn rhoi hanes tynerach, iddo gael ei drwsio a’i gadw i’r bymthegfed ganrif a’i fod yn adfail erbyn dechrau’r unfed ganrif ar bymtheg.[[cite:cb20-gh-llantrisant]] Y naill ffordd neu’r llall, ysgubodd rhyfel y tywysog yn 1404 drwy Forgannwg, ac roedd dyddiau cryfder y castell drosodd.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "Cofiwyd ei garchar yn hwy na’i furiau. Yn 1829, ysgrifennodd Lewis, cafodd gweithwyr a gliriai’r rwbel o amgylch y sylfeini y daeargell a fu, yn ôl John Leland, y teithiwr Tuduraidd, unwaith yn garchar arglwyddiaethau Meisgyn a Glynrhondda.[[cite:cb20-lewis-llantrisant]] Cafodd Castella, hen dŷ teulu Traherne gerllaw, ei enw, tybiai Lewis, o allbost i’r castell.[[cite:cb20-lewis-llantrisant]]",
        "## Y Fwrdeistref dan y Castell",
        "Tyfodd y dref wrth ochr y castell. Enwir y fwrdeistref gyntaf yn 1262, ac fe’i cyfrifai Clark yn un o chwe bwrdeistref Morgannwg, gyda Chaerdydd, y Bont-faen, Cynffig, Aberafan a Chastell-nedd.[[cite:cb20-gh-llantrisant,cb20-clark-llantrisant]] Daeth ei siarter frenhinol yn 1346. Dywedir i’r trefwyr ennill eu rhyddid am eu rhan ym mrwydr Crécy y flwyddyn honno, oherwydd roedd Llantrisant yn enwog am ei saethwyr bwa hir.[[cite:g08-bbc-bounds2010,g08-bbc-freemen2024]]",
        "Arhosodd y castell yng nghalon llywodraeth y dref ymhell wedi iddo syrthio. Dan yr hen siarter, ysgrifennodd Lewis, roedd y gorfforaeth yn cynnwys cwnstabl y castell, stiward, porthfaer, deuddeg henadur a’r bwrdeisiaid. Ddwywaith y flwyddyn cyfarfyddai’r llysoedd lît gerbron cwnstabl y castell, y stiward a’r porthfaer, a’r cwnstabl a ddewisai’r porthfaer a goruchwylwyr y marchnadoedd a’r tiroedd comin.[[cite:cb20-lewis-llantrisant]]",
        "Mae’r rhyddfreinwyr yn cadw eu hawliau o hyd. Bob saith mlynedd cerddant ffin saith milltir y fwrdeistref, dan arweiniad cludwr byrllysg y dref o 1633, a chaiff meibion ac wyrion rhyddfreinwyr eu bownsio ar y garreg ffin.[[cite:g08-bbc-bounds2010]] Ym Mehefin 2024 cerddodd menywod y ffiniau fel rhyddfreinwyr am y tro cyntaf.[[cite:g08-bbc-freemen2024]] Ar y llain las lle gorweddai cwrt allanol y castell saif Neuadd y Dref, a ailgodwyd yn 1773, ac efallai ei bod ar safle llys canoloesol.[[cite:g08-cadw-llguildhall,cb20-gh-llantrisant]] Mae plac ar ei chyntedd yn cofio Syr David Evans, a aned ar fferm Glanmychydd yn y plwyf, a ddaeth yn Arglwydd Faer Llundain yn 1891.[[cite:g08-cadw-llguildhall]]",
        "## Castell Llantrisant Heddiw",
        "Ychydig sydd ar ôl. Mae ochr ogleddol tŵr y Gigfran yn codi tua 13 metr, yn dywyll a than iorwg, ac ar yr ystlys de-orllewinol mae sylfaen tŵr hanner crwn wedi tyfu’n wyllt. Mae gweddill y llenfur bron wedi diflannu.[[cite:cb20-gh-llantrisant]] Llain gyhoeddus yw’r safle, ac mae’r castell yn heneb gofrestredig, wedi’i gwarchod gan y gyfraith.[[cite:cb20-gh-llantrisant]] I’r gorllewin mae eglwys y tri sant yn dal ei lle wrth ochr y castell. Eglwys Normanaidd ag eiliau oedd hi cyn ei hailgodi yn y bedwaredd ganrif ar bymtheg, ac roedd eisoes yn hen pan ddaeth seiri maen yr iarll i godi’r tŵr.[[cite:cb20-gh-llantrisant]]",
        "Sefwch wrth y tŵr ac edrych tua’r de. Galwodd Lewis yr olygfa o’r bryn hwn yn ‘anhraethol hardd’: coedydd y Fro islaw, Môr Hafren y tu hwnt, a bryniau Lloegr yn y pellter.[[cite:cb20-lewis-llantrisant]] Dyma’r un olygfa y bu’r cwnstabliaid yn ei gwylio, a’r un ffordd o’r bryniau y codwyd y castell i’w gwarchod.[[cite:cb20-gh-llantrisant]]",
        "## Rhagor i’w Ddarllen",
        "-> town-llantrisant.html | Llantrisant",
        "-> person-william-price.html | Dr William Price o Lantrisant",
        "-> place-llangynwyd-castle.html | Castell Llangynwyd",
        "-> castles.html | Cestyll Cymru",
    ],
)


LONG["mathrafal"] = dict(
    en=[
        "Mathrafal was the royal seat of Powys. On a bank above the River Banwy, close to where it meets the Vyrnwy a few miles above Meifod, the kings and princes of Powys held their court. The writers of medieval Wales counted it the ‘principal seat’ of Powys and one of the three royal seats of Wales, standing beside Aberffraw in Gwynedd and Dinefwr in Deheubarth.[[cite:cb20-lloyd1-mathrafal,g06-castlewales-mathrafal]] Today a farm keeps its name, but its great square of banks and its castle mound still mark the place where Powys was ruled, praised by its poets and fought for to the last.[[cite:cb20-pennant-mathrafal,lp-mathrafal-coflein]]",
        "|| Stands | Above the Banwy near its meeting with the Vyrnwy, about 6 miles west-north-west of Welshpool[[cite:g06-castlewales-mathrafal,cb20-pennant-mathrafal]]",
        "|| Royal seat | Of the kings and princes of Powys[[cite:g06-castlewales-mathrafal,g11-cadw-meifod]]",
        "|| Commote | Caereinion[[cite:t3b-lloyd-caereinion,cb20-lloyd1-mathrafal]]",
        "|| Earthworks | About 100 metres square, with a mound in one corner[[cite:lp-mathrafal-coflein]]",
        "|| Castle of 1212 | Besieged by the Welsh princes and burned[[cite:b3f-brut-1212,g11-lloyd-john]]",
        "|| Protected | Scheduled monument MG044[[cite:g11-gatehouse-mathrafal]]",
        "## The Heart of Powys",
        "Powys was an old land with an old people. J. E. Lloyd wrote that the men of Powys ‘were of ancient standing in the land and must have been already in possession when the Romans appeared on the banks of the Severn and the Dee’, and he called their country ‘well fitted to be the nurse of a race of hardy, independent’ men.[[cite:g10-lloyd-tribal]] At the heart of that country lay Mathrafal.",
        "Lloyd drew the place in a few lines. In front of it lay a fertile plain, ‘yielding the necessary produce for the royal kitchen and stable’; behind it ‘stretched in wave after wave the rolling hills of the great commote of Caereinion’. This was the heart of southern Powys, ‘where its princes might hope to find in their direst extremity a refuge from English or Norman attack’.[[cite:cb20-lloyd1-mathrafal]]",
        "Thomas Pennant rode this way in the 1770s. Not far above Meifod, he wrote, two rivers meet, both large streams, ‘in many places black and deep’. Soon beyond the meeting the ground rises, and ‘On a steep bank, above one of the rivers, stood Mathrafal, once the seat of the princes of Powys; the name at present preserved only by a farm-house’.[[cite:cb20-pennant-mathrafal]]",
        "## From Pengwern to Mathrafal",
        "Powys had an older court still. By the old Welsh poems, its first great seat was Pengwern, the court of Cynddylan, whose fall his sister Heledd mourns in the englynion: ‘The Court of Pengwern is a raging fire.’ From early times Pengwern was taken to be Shrewsbury, and Gerald of Wales named it among the three royal courts of old.[[cite:g76-wcd-pengwern,g10-echard-heledd]]",
        "-> place-pengwern.html | Pengwern, the older royal seat of Powys",
        "-> person-heledd.html | Heledd, who mourned the court of Pengwern",
        "Welsh writers from David Powel in 1584 onwards told how the court came to the Banwy. In Pennant’s words, when Offa crossed the Severn with a mighty force, ‘The princes of Powys were then constrained to quit their antient residence at Pengwern, or Shrewsbury, and remove it to one not less fertile, to Mathraval in the beautiful vale of Meivod. From this period, their kingdom was called indifferently, that of Powys, or of Mathraval.’[[cite:cb20-pennant-powys,g10-lloyd-tribal]] Later the royal seat of Powys was said to be at Mathrafal, a township in the parish of Llangyniew.[[cite:g76-wcd-pengwern]]",
        "Welsh tradition gives Mathrafal a royal founder too. In the usual Welsh account, found in a poem by Dafydd Nanmor in the fifteenth century, Rhodri Mawr shared his kingdom among his sons: Deheubarth to Cadell at Dinefwr, the north to Anarawd at Aberffraw, and Powys to Merfyn at Mathrafal.[[cite:b3b-wcd-rhodri-sons]] So the three royal seats of Wales were tied to the three sons of one great king.",
        "-> person-rhodri-mawr.html | Rhodri Mawr, King of the Britons",
        "-> place-aberffraw.html | Aberffraw, the royal seat of Gwynedd",
        "-> place-dinefwr.html | Dinefwr, the royal seat of Deheubarth",
        "## The Mother Church of Powys",
        "Two miles down the valley lies Meifod, the mother church of Powys. Its story begins with Saint Gwyddfarch, about 550, and later with Saint Tysilio, son of Brochwel Ysgythrog, king of Powys, ‘whose royal seat lay in the immediate locality’.[[cite:g11-cadw-meifod,g06-cadw-lb-meifod]] Tysilio fled from his father’s court to Gwyddfarch at Meifod, spent seven years on an island in the Menai Strait, and came back to succeed Gwyddfarch as abbot.[[cite:g64-lbs-tysilio]]",
        "Samuel Lewis heard the old story of how Meifod got its name. Gwyddfarch, the hermit of Gallt yr Ancr, is said to have called down to the builders where the church must stand, and his voice was heard in the valley at midnight saying ‘Yma i fod’, ‘here it is to be’.[[cite:cb20-lewis-meifod]] Meifod became the burial place of the princes of Powys. The church of Tysilio, Lewis wrote, was the resting place of most of the princes of the lines of Merfyn and Cynfyn.[[cite:cb20-lewis-meifod]]",
        "-> town-meifod.html | Meifod",
        "## Madog ap Maredudd, King of All Powys",
        "Mathrafal’s greatest days came under Madog ap Maredudd, a grandson of Bleddyn ap Cynfyn. He became ruler of Powys in 1132, and he was the last of his line to rule as king over the whole of it.[[cite:pm-madogm-dwb,g50-lloyd2-madogm]] His lands were said to run from Pulford near Chester to the far point of Arwystli.[[cite:g50-lloyd2-madogm]] The Dream of Rhonabwy, one of the great Welsh stories of the Middle Ages, is set in his reign, and opens: ‘Madawc the son of Maredudd possessed Powys within its boundaries, from Porfoed to Gwauan in the uplands of Arwystli.’[[cite:g50-mj-rhonabwy]]",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, king of Powys",
        "-> mabinogi-rhonabwy.html | The Dream of Rhonabwy",
        "Madog was a king on the stage of Britain. On 2 February 1141 he led a great host of Welshmen, with Cadwaladr ap Gruffudd, at the battle of Lincoln, where King Stephen was taken prisoner.[[cite:g50-lloyd2-madogm]] He married Susanna, daughter of Gruffudd ap Cynan, and their daughter Marared married Iorwerth Drwyndwn: their son was Llywelyn ab Iorwerth, Llywelyn Fawr.[[cite:g50-lloyd2-gcynan-family,g04-dwb-iorwerth]] So the blood of the kings of Mathrafal ran in the greatest prince of Gwynedd.",
        "His hardest task was to guard Powys against his own brother-in-law, Owain Gwynedd, above all between 1149 and 1157. He lost his lands in Iâl for a time, but he won them back in 1157.[[cite:pm-madogm-dwb]] Through it all Powys stood whole under one king. When Henry II came into north Wales in 1157, Madog stood with him, and his lands were restored; his praises were sung by the leading poets of the day.[[cite:pm-madogm-dwb]]",
        "## Madog’s Castle and Church",
        "In 1156 Madog built anew. Ann Parry Owen, who edited the poem to Tysilio, writes that he rebuilt the church at Meifod in the newest style, with a new dedication to the Virgin Mary, and built a castle at Mathrafal nearby, perhaps to make Meifod and Mathrafal a centre of power for his son Llywelyn.[[cite:g1a-saints-tysilio]] Brut y Tywysogion records the consecration of the new church in 1156.[[cite:g06-cadw-lb-meifod]]",
        "His chief poet, Cynddelw Brydydd Mawr, made his great Song to Tysilio in the last years of Madog’s reign, about 1156 to 1160, probably at the king’s wish. In it Cynddelw calls the graveyard of Meifod the burial place of kings.[[cite:g1a-saints-tysilio]] The churchyard is still unusually large, nine acres, and it is said to hold the royal tombs of Madog and of his son Gruffudd Maelor.[[cite:g06-cadw-lb-meifod]]",
        "## The Poet of Powys",
        "Cynddelw was the court poet of Powys in this age, ‘the Great Bard’, who sang to princes all over Wales but gave his heart above all to ‘the land of Tysilio, its warriors, its saints and its peculiar privileges’.[[cite:g50-lloyd2-cynddelw]] He had no poets among his forebears. When he competed with Seisyll Bryffwrch to be pencerdd, chief poet, to Madog, his rival taunted him: ‘From yon stock no bards have sprung’. Yet Cynddelw seems to have won.[[cite:g50-lloyd2-cynddelw,pm-cynddelw-dwb]]",
        "-> person-cynddelw.html | Cynddelw Brydydd Mawr",
        "Madog died in February 1160. Cynddelw mourned him as ‘a stedfast anchor in the waste of the wide sea’: ‘If hearts can break for weight of sorrow, Mine will be rent in twain’, for while Madog lived no man dared ravage his borders.[[cite:g50-lloyd2-cynddelw]] The Chronicle of the Princes remembered him as a man of extraordinary renown, endowed with beauty, confidence, bravery and fame, humble and kind and generous to the poor, and honourably buried at Meifod.[[cite:t3e-brut-madog-meifod]]",
        "## Powys Divided",
        "After Madog, Powys was shared among his sons and nephews and was never again one kingdom.[[cite:pm-madogm-dwb]] In time it became two: Powys Fadog in the north and Powys Wenwynwyn in the south, and Mathrafal and Meifod lay in Powys Wenwynwyn.[[cite:cb20-lewis-meifod,pm-madogm-dwb]]",
        "The kings of the two halves still came home to Meifod. Under 1191 the Chronicle of the Princes records: ‘Gruffudd Maelor, king of Powys, died, the most generous of all the princes of Wales, and was honourably buried in Meivod.’ In 1197 Owain Cyfeiliog, prince and poet, died at Ystrad Marchell, ‘the monastery which he himself had founded’.[[cite:db2-brut-maelor]]",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog, prince and poet of Powys",
        "## The Siege of 1212",
        "Owain’s son Gwenwynwyn was a bold prince who meant Powys to stand first in Wales, and King John set out to break him. The king’s lieutenant in Powys, Robert de Vieuxpont, built a new castle at Mathrafal, on the old royal seat itself.[[cite:f23c-lloyd2-1212,b3f-brut-1212]] Pennant thought he did not so much build it as restore it and strengthen it with new works.[[cite:cb20-pennant-mathrafal]]",
        "In the summer of 1212 the princes of Wales rose together. Llywelyn ab Iorwerth, Gwenwynwyn, Maelgwn ap Rhys and Rhys Gryg joined ‘the new league which was being formed in Wales for the destruction of the recently built castles’, and the revolt broke out at the end of June. The Pope released them from their oath to John and urged them to resist.[[cite:td2611d-lloyd-1212,f23c-lloyd2-1212]]",
        "The Chronicle of the Princes tells it plainly. Llywelyn ‘could not brook the many insults done to him by the men of the king’, so he joined with the Welsh princes ‘and rose against the king, subduing all the castles which he had made in Gwynedd, except Dyganwy and Rhuddlan’. Then they besieged Mathrafal, the castle Robert de Vieuxpont had built.[[cite:b3f-brut-1212]] Gwenwynwyn himself pressed the siege of the castle on his own ancestral seat.[[cite:g11-lloyd-john,td2611d-lloyd-1212]]",
        "The king had meant to invade France that summer. Instead, about 1 August, he hurried to the border and carried Robert de Vieuxpont off ‘from his perilous position at Mathrafal’.[[cite:aib-ll2-1212a]] The Brut says that the king came and burned the castle himself.[[cite:b3f-brut-1212]] The princes had won. Llywelyn recovered the whole of the Perfeddwlad except Rhuddlan and Degannwy, and Rhys Gryg burned Swansea.[[cite:td2611d-lloyd-1212]]",
        "-> battle-llywelyns-rising-of-1212.html | Llywelyn’s rising of 1212",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-gwenwynwyn.html | Gwenwynwyn, prince of Powys",
        "## From Mathrafal to Welshpool",
        "The castle was never built again. Early in the thirteenth century the princes of southern Powys made their chief seat at Welshpool instead.[[cite:g11-gatehouse-mathrafal]] There Castell Coch, the red castle, later called Powis Castle, became the principal fortress of southern Powys.[[cite:cb20-lloyd1-mathrafal]] Yet the hills behind Mathrafal stayed the refuge of the princes. When Llywelyn ap Gruffudd won the land of Gruffudd ap Gwenwynwyn in 1256, only the castle of Welshpool, part of the Vale of Severn and a little of Caereinion escaped him.[[cite:t3b-brut-caereinion]]",
        "-> place-powis.html | Powis Castle, the red castle of the princes of Powys",
        "The old name lived on in the land. In later centuries the district around was the hundred of Mathrafal, and the town of Llanfair Caereinion lay in its lower division.[[cite:cb20-lewis-meifod]] The name Caereinion itself is said to come from a camp made by Einion Yrth, son of Cunedda, and part of an old encampment about three miles from Llanfair can still be seen.[[cite:cb20-lewis-meifod,t3b-morgan-llanfair]]",
        "## What the Ground Shows",
        "Pennant walked the site and found it easy to trace. The castle, he wrote, ‘occupied the space of about two acres. One side was guarded by the steep over the river; the other three sides by a vast rampart of stone and earth, and a very deep foss; a high exploratory mount, on which perhaps had been a castelet, fills one corner; from which is a clear view of all that passes up and down the vale.’[[cite:cb20-pennant-mathrafal]]",
        "Modern surveys tell the same story in figures. The banks and ditch enclose a square of about 100 metres, resting on the River Banwy on the south-east, and the mound in the north-east corner is 35 metres by 24 and 4.7 metres high.[[cite:lp-mathrafal-coflein]] The ramparts may belong to the tenth or eleventh century, and the mound to about 1170 or 1212.[[cite:g06-castlewales-mathrafal]] A dig in 1989 found that the square enclosure itself was raised after about 1200.[[cite:g11-gatehouse-mathrafal]] In the north-west corner a line of buildings stood one after another, ending as a farm in the nineteenth century.[[cite:lp-mathrafal-coflein]]",
        "The court did not stand alone. In Gwern Ddu, a wood across the river, Pennant found a circular entrenchment, and in a field beyond the other branch a round mound, both of which, he thought, belonged in early times to the fortress at Mathrafal.[[cite:cb20-pennant-mathrafal]]",
        "## Mathrafal Today",
        "Today Mathrafal is a quiet farm in the green valley of the Banwy, and the earthworks are a scheduled monument, protected by law.[[cite:g11-gatehouse-mathrafal]] From the mound you can still look up and down the vale as Pennant did. Two miles away, in the great churchyard at Meifod, an important carved slab of about the ninth century lies at the west end of the south aisle of the church; it was found in the foundations of the chancel arch and may have marked a princely grave.[[cite:g06-cadw-lb-meifod]] In the summer of 2015 the National Eisteddfod came to Meifod, and the voice of Wales was heard again in the valley of the kings of Powys.[[cite:g06-dailypost-eist2015]] It was the festival’s fifth visit to Montgomeryshire, and it was held a short walk from the old royal seat.[[cite:g06-dailypost-eist2015,g06-castlewales-mathrafal]]",
        "## More to Read",
        "-> person-bleddyn-ap-cynfyn.html | Bleddyn ap Cynfyn, King of Gwynedd and Powys",
        "-> place-sycharth.html | Sycharth, the court of Owain Glyndŵr",
        "-> town-welshpool.html | Welshpool",
        "-> royal-palaces.html | The royal courts of Wales",
    ],
    cy=[
        "Mathrafal oedd llys brenhinol Powys. Ar lan uwchben afon Banwy, yn ymyl y man lle mae’n cwrdd ag Efyrnwy ychydig filltiroedd uwchlaw Meifod, y cadwai brenhinoedd a thywysogion Powys eu llys. Cyfrifai awduron Cymru’r Oesoedd Canol ef yn ‘brif eisteddfa’ Powys ac yn un o dri llys brenhinol Cymru, ochr yn ochr ag Aberffraw yng Ngwynedd a Dinefwr yn Neheubarth.[[cite:cb20-lloyd1-mathrafal,g06-castlewales-mathrafal]] Heddiw mae fferm yn cadw’r enw, ond mae ei sgwâr mawr o gloddiau a thwmpath ei gastell yn dal i nodi’r fan lle rheolid Powys, lle canai ei beirdd, ac y brwydrwyd drosto hyd y diwedd.[[cite:cb20-pennant-mathrafal,lp-mathrafal-coflein]]",
        "|| Saif | Uwchben afon Banwy ger ei chymer ag Efyrnwy, tua 6 milltir i’r gorllewin-ogledd-orllewin o’r Trallwng[[cite:g06-castlewales-mathrafal,cb20-pennant-mathrafal]]",
        "|| Llys brenhinol | Brenhinoedd a thywysogion Powys[[cite:g06-castlewales-mathrafal,g11-cadw-meifod]]",
        "|| Cwmwd | Caereinion[[cite:t3b-lloyd-caereinion,cb20-lloyd1-mathrafal]]",
        "|| Gwrthgloddiau | Tua 100 metr wrth 100 metr, gyda thwmpath mewn un gornel[[cite:lp-mathrafal-coflein]]",
        "|| Castell 1212 | Gwarchaewyd gan dywysogion Cymru a’i losgi[[cite:b3f-brut-1212,g11-lloyd-john]]",
        "|| Gwarchodir | Heneb gofrestredig MG044[[cite:g11-gatehouse-mathrafal]]",
        "## Calon Powys",
        "Hen wlad â hen bobl oedd Powys. Ysgrifennodd J. E. Lloyd fod gwŷr Powys ‘yn hen yn y tir ac yn sicr yn ei feddiannu eisoes pan ymddangosodd y Rhufeiniaid ar lannau Hafren a Dyfrdwy’, a galwodd eu gwlad yn ‘addas iawn i fagu hil wydn, annibynnol’.[[cite:g10-lloyd-tribal]] Yng nghalon y wlad honno gorweddai Mathrafal.",
        "Darluniodd Lloyd y lle mewn ychydig linellau. O’i flaen roedd gwastadedd ffrwythlon, ‘yn rhoi’r cynnyrch angenrheidiol i’r gegin a’r stabl frenhinol’; y tu ôl iddo ‘ymestynnai, ton ar ôl ton, fryniau tonnog cwmwd mawr Caereinion’. Dyma galon de Powys, ‘lle gallai ei thywysogion obeithio cael noddfa rhag ymosod Saeson neu Normaniaid yn eu cyfyngder mwyaf’.[[cite:cb20-lloyd1-mathrafal]]",
        "Marchogodd Thomas Pennant y ffordd hon yn y 1770au. Heb fod ymhell uwchlaw Meifod, ysgrifennodd, mae dwy afon yn cwrdd, y ddwy’n ffrydiau mawr, ‘yn ddu a dwfn mewn llawer man’. Yn fuan wedi’r cymer mae’r tir yn codi, ac ‘Ar lan serth, uwchben un o’r afonydd, safai Mathrafal, unwaith yn llys tywysogion Powys; nid yw’r enw ar gadw bellach ond gan ffermdy’.[[cite:cb20-pennant-mathrafal]]",
        "## O Bengwern i Fathrafal",
        "Roedd gan Bowys lys hŷn eto. Yn ôl yr hen gerddi Cymraeg, ei phrif lys cyntaf oedd Pengwern, llys Cynddylan, y mae ei chwaer Heledd yn galaru am ei gwymp yn yr englynion: ‘Llys Pengwern sy’n dân yn ffaglu.’ O’r dyddiau cynnar credid mai Amwythig oedd Pengwern, ac enwodd Gerallt Gymro ef ymhlith tri llys brenhinol yr hen amser.[[cite:g76-wcd-pengwern,g10-echard-heledd]]",
        "-> place-pengwern.html | Pengwern, hen lys brenhinol Powys",
        "-> person-heledd.html | Heledd, a alarodd am lys Pengwern",
        "Adroddodd awduron Cymreig o David Powel yn 1584 ymlaen sut y daeth y llys i lan Banwy. Yng ngeiriau Pennant, pan groesodd Offa afon Hafren â llu mawr, ‘Gorfu i dywysogion Powys wedyn adael eu hen lys ym Mhengwern, neu Amwythig, a’i symud i un nid llai ffrwythlon, i Fathrafal yn nyffryn hardd Meifod. O’r cyfnod hwn gelwid eu teyrnas yn ddiwahân yn deyrnas Powys neu deyrnas Mathrafal.’[[cite:cb20-pennant-powys,g10-lloyd-tribal]] Yn ddiweddarach dywedid bod llys brenhinol Powys ym Mathrafal, trefgordd ym mhlwyf Llangynyw.[[cite:g76-wcd-pengwern]]",
        "Mae traddodiad Cymru’n rhoi sylfaenydd brenhinol i Fathrafal hefyd. Yn yr hanes Cymreig arferol, a geir mewn cerdd gan Ddafydd Nanmor yn y bymthegfed ganrif, rhannodd Rhodri Mawr ei deyrnas rhwng ei feibion: Deheubarth i Gadell yn Ninefwr, y gogledd i Anarawd yn Aberffraw, a Phowys i Ferfyn ym Mathrafal.[[cite:b3b-wcd-rhodri-sons]] Felly clymwyd tri llys brenhinol Cymru wrth dri mab un brenin mawr.",
        "-> person-rhodri-mawr.html | Rhodri Mawr, Brenin y Brythoniaid",
        "-> place-aberffraw.html | Aberffraw, llys brenhinol Gwynedd",
        "-> place-dinefwr.html | Dinefwr, llys brenhinol Deheubarth",
        "## Mam-eglwys Powys",
        "Ddwy filltir i lawr y dyffryn mae Meifod, mam-eglwys Powys. Mae ei stori’n dechrau gyda Sant Gwyddfarch, tua 550, ac wedyn gyda Sant Tysilio, mab Brochwel Ysgythrog, brenin Powys, ‘yr oedd ei lys brenhinol yn y cyffiniau agos’.[[cite:g11-cadw-meifod,g06-cadw-lb-meifod]] Ffodd Tysilio o lys ei dad at Wyddfarch ym Meifod, treuliodd saith mlynedd ar ynys yn y Fenai, a daeth yn ôl i ddilyn Gwyddfarch yn abad.[[cite:g64-lbs-tysilio]]",
        "Clywodd Samuel Lewis yr hen stori am sut y cafodd Meifod ei henw. Dywedir i Wyddfarch, meudwy Allt yr Ancr, alw i lawr ar yr adeiladwyr ble roedd rhaid i’r eglwys sefyll, ac i’w lais gael ei glywed yn y dyffryn ganol nos yn dweud ‘Yma i fod’.[[cite:cb20-lewis-meifod]] Daeth Meifod yn fan claddu tywysogion Powys. Eglwys Tysilio, ysgrifennodd Lewis, oedd man gorffwys y rhan fwyaf o dywysogion llinach Merfyn a Chynfyn.[[cite:cb20-lewis-meifod]]",
        "-> town-meifod.html | Meifod",
        "## Madog ap Maredudd, Brenin Powys Gyfan",
        "Daeth dyddiau mwyaf Mathrafal dan Fadog ap Maredudd, ŵyr i Fleddyn ap Cynfyn. Daeth yn rheolwr Powys yn 1132, a fe oedd yr olaf o’i linach i deyrnasu’n frenin ar y cyfan ohoni.[[cite:pm-madogm-dwb,g50-lloyd2-madogm]] Dywedid bod ei diroedd yn ymestyn o Bulford ger Caer hyd eithaf Arwystli.[[cite:g50-lloyd2-madogm]] Mae Breuddwyd Rhonabwy, un o straeon mawr Cymraeg yr Oesoedd Canol, wedi’i gosod yn ei deyrnasiad, ac mae’n agor: ‘Madawg fab Maredudd a feddai Bowys o’i therfyn i’w therfyn, sef o Borffordd hyd yng Ngwafan yng ngwarthaf Arwystli.’[[cite:g50-mj-rhonabwy]]",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, brenin Powys",
        "-> mabinogi-rhonabwy.html | Breuddwyd Rhonabwy",
        "Roedd Madog yn frenin ar lwyfan Prydain. Ar 2 Chwefror 1141 arweiniodd lu mawr o Gymry, gyda Chadwaladr ap Gruffudd, ym mrwydr Lincoln, lle daliwyd y Brenin Steffan yn garcharor.[[cite:g50-lloyd2-madogm]] Priododd Susanna, merch Gruffudd ap Cynan, a phriododd eu merch Marared ag Iorwerth Drwyndwn: eu mab hwy oedd Llywelyn ab Iorwerth, Llywelyn Fawr.[[cite:g50-lloyd2-gcynan-family,g04-dwb-iorwerth]] Felly rhedai gwaed brenhinoedd Mathrafal yng ngwythiennau tywysog mwyaf Gwynedd.",
        "Ei dasg galetaf oedd gwarchod Powys rhag ei frawd-yng-nghyfraith ei hun, Owain Gwynedd, yn enwedig rhwng 1149 a 1157. Collodd ei diroedd yn Iâl am gyfnod, ond enillodd hwy’n ôl yn 1157.[[cite:pm-madogm-dwb]] Drwy’r cyfan safodd Powys yn gyfan dan un brenin. Pan ddaeth Harri II i ogledd Cymru yn 1157, safodd Madog gydag ef, ac adferwyd ei diroedd; canwyd ei glod gan feirdd blaenaf y dydd.[[cite:pm-madogm-dwb]]",
        "## Castell ac Eglwys Madog",
        "Yn 1156 adeiladodd Madog o’r newydd. Mae Ann Parry Owen, a olygodd y gerdd i Dysilio, yn ysgrifennu iddo ailgodi eglwys Meifod yn y dull diweddaraf, gyda chysegriad newydd i’r Forwyn Fair, a chodi castell ym Mathrafal gerllaw, efallai i wneud Meifod a Mathrafal yn ganolfan grym i’w fab Llywelyn.[[cite:g1a-saints-tysilio]] Mae Brut y Tywysogion yn cofnodi cysegru’r eglwys newydd yn 1156.[[cite:g06-cadw-lb-meifod]]",
        "Lluniodd ei brif fardd, Cynddelw Brydydd Mawr, ei Ganu mawr i Dysilio ym mlynyddoedd olaf teyrnasiad Madog, tua 1156 i 1160, ar gais y brenin yn ôl pob tebyg. Ynddo mae Cynddelw’n galw mynwent Meifod yn gladdfa brenhinoedd.[[cite:g1a-saints-tysilio]] Mae’r fynwent yn anarferol o fawr o hyd, naw erw, a dywedir ei bod yn dal beddau brenhinol Madog a’i fab Gruffudd Maelor.[[cite:g06-cadw-lb-meifod]]",
        "## Bardd Powys",
        "Cynddelw oedd bardd llys Powys yn yr oes hon, ‘y Prydydd Mawr’, a ganai i dywysogion ledled Cymru ond a roes ei galon yn anad dim i ‘wlad Tysilio, ei rhyfelwyr, ei saint a’i breintiau arbennig’.[[cite:g50-lloyd2-cynddelw]] Nid oedd beirdd ymhlith ei hynafiaid. Pan ymrysonodd â Seisyll Bryffwrch am swydd pencerdd i Fadog, gwawdiodd ei wrthwynebydd ef: ‘O’r cyff hwnnw ni tharddodd beirdd’. Eto ymddengys mai Cynddelw a enillodd.[[cite:g50-lloyd2-cynddelw,pm-cynddelw-dwb]]",
        "-> person-cynddelw.html | Cynddelw Brydydd Mawr",
        "Bu farw Madog yn Chwefror 1160. Galarodd Cynddelw amdano fel ‘angor diysgog yn niffeithwch y môr mawr’: ‘Os gall calonnau dorri dan bwysau galar, rhwygir fy un i yn ddwy’, oherwydd tra bu Madog fyw ni feiddiai neb anrheithio’i ffiniau.[[cite:g50-lloyd2-cynddelw]] Cofiai Brut y Tywysogion ef fel gŵr o glod rhyfeddol, a gafodd harddwch, hyder, dewrder ac enwogrwydd, yn ostyngedig a charedig a hael wrth y tlodion, ac a gladdwyd yn anrhydeddus ym Meifod.[[cite:t3e-brut-madog-meifod]]",
        "## Rhannu Powys",
        "Wedi Madog, rhannwyd Powys rhwng ei feibion a’i neiaint ac ni fu’n un deyrnas byth wedyn.[[cite:pm-madogm-dwb]] Ymhen amser daeth yn ddwy: Powys Fadog yn y gogledd a Phowys Wenwynwyn yn y de, ac roedd Mathrafal a Meifod ym Mhowys Wenwynwyn.[[cite:cb20-lewis-meifod,pm-madogm-dwb]]",
        "Deuai brenhinoedd y ddau hanner adref i Feifod o hyd. Dan 1191 mae Brut y Tywysogion yn cofnodi: ‘Bu farw Gruffudd Maelor, brenin Powys, y mwyaf hael o holl dywysogion Cymru, ac fe’i claddwyd yn anrhydeddus ym Meifod.’ Yn 1197 bu farw Owain Cyfeiliog, tywysog a bardd, yn Ystrad Marchell, ‘y fynachlog a sefydlasai ef ei hun’.[[cite:db2-brut-maelor]]",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog, tywysog a bardd Powys",
        "## Gwarchae 1212",
        "Roedd mab Owain, Gwenwynwyn, yn dywysog hy a fynnai i Bowys sefyll yn gyntaf yng Nghymru, a mynnodd y Brenin John ei dorri. Cododd rhaglaw’r brenin ym Mhowys, Robert de Vieuxpont, gastell newydd ym Mathrafal, ar yr hen lys brenhinol ei hun.[[cite:f23c-lloyd2-1212,b3f-brut-1212]] Tybiai Pennant nad ei godi a wnaeth gymaint â’i adfer a’i gryfhau â gwaith newydd.[[cite:cb20-pennant-mathrafal]]",
        "Yn haf 1212 cododd tywysogion Cymru gyda’i gilydd. Ymunodd Llywelyn ab Iorwerth, Gwenwynwyn, Maelgwn ap Rhys a Rhys Gryg â’r ‘gynghrair newydd a oedd yn cael ei ffurfio yng Nghymru i ddinistrio’r cestyll a godwyd yn ddiweddar’, a thorrodd y gwrthryfel allan ddiwedd Mehefin. Rhyddhaodd y Pab hwy o’u llw i John a’u hannog i wrthsefyll.[[cite:td2611d-lloyd-1212,f23c-lloyd2-1212]]",
        "Mae Brut y Tywysogion yn ei hadrodd yn blaen. Ni allai Llywelyn ‘oddef y sarhad lawer a wnaed iddo gan wŷr y brenin’, felly ymunodd â thywysogion Cymru ‘a chodi yn erbyn y brenin, gan oresgyn yr holl gestyll a wnaethai yng Ngwynedd, ond Degannwy a Rhuddlan’. Yna gwarchaeasant ar Fathrafal, y castell a godasai Robert de Vieuxpont.[[cite:b3f-brut-1212]] Gwenwynwyn ei hun a bwysodd y gwarchae ar y castell ar lys ei hynafiaid.[[cite:g11-lloyd-john,td2611d-lloyd-1212]]",
        "Bwriadai’r brenin oresgyn Ffrainc yr haf hwnnw. Yn hytrach, tua 1 Awst, brysiodd i’r ffin a chipio Robert de Vieuxpont ymaith ‘o’i safle peryglus ym Mathrafal’.[[cite:aib-ll2-1212a]] Dywed y Brut i’r brenin ddod a llosgi’r castell ei hun.[[cite:b3f-brut-1212]] Y tywysogion a orfu. Adenillodd Llywelyn y Berfeddwlad gyfan ond Rhuddlan a Degannwy, a llosgodd Rhys Gryg Abertawe.[[cite:td2611d-lloyd-1212]]",
        "-> battle-llywelyns-rising-of-1212.html | Gwrthryfel Llywelyn yn 1212",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-gwenwynwyn.html | Gwenwynwyn, tywysog Powys",
        "## O Fathrafal i’r Trallwng",
        "Ni chodwyd y castell byth eto. Yn gynnar yn y drydedd ganrif ar ddeg gwnaeth tywysogion de Powys eu prif lys yn y Trallwng yn lle hynny.[[cite:g11-gatehouse-mathrafal]] Yno daeth Castell Coch, a elwid wedyn yn Gastell Powys, yn brif amddiffynfa de Powys.[[cite:cb20-lloyd1-mathrafal]] Eto arhosodd y bryniau y tu ôl i Fathrafal yn noddfa i’r tywysogion. Pan enillodd Llywelyn ap Gruffudd dir Gruffudd ap Gwenwynwyn yn 1256, dim ond castell y Trallwng, rhan o Ddyffryn Hafren ac ychydig o Gaereinion a ddihangodd rhagddo.[[cite:t3b-brut-caereinion]]",
        "-> place-powis.html | Castell Powys, castell coch tywysogion Powys",
        "Bu’r hen enw fyw yn y tir. Mewn canrifoedd diweddarach cantref Mathrafal oedd yr ardal o gwmpas, ac roedd tref Llanfair Caereinion yn ei rhan isaf.[[cite:cb20-lewis-meifod]] Dywedir bod yr enw Caereinion ei hun yn dod o wersyll a godwyd gan Einion Yrth, mab Cunedda, a gellir gweld rhan o hen wersyll tua thair milltir o Lanfair o hyd.[[cite:cb20-lewis-meifod,t3b-morgan-llanfair]]",
        "## Yr Hyn a Ddengys y Tir",
        "Cerddodd Pennant y safle a chael ei fod yn hawdd ei olrhain. Roedd y castell, ysgrifennodd, ‘yn cymryd tua dwy erw. Gwarchodid un ochr gan y llethr serth uwch yr afon; y tair ochr arall gan ragfur anferth o gerrig a phridd, a ffos ddofn iawn; mae twmpath gwylio uchel, y bu castell bychan arno efallai, yn llenwi un gornel; ohono ceir golwg glir ar bopeth sy’n mynd i fyny ac i lawr y dyffryn.’[[cite:cb20-pennant-mathrafal]]",
        "Mae arolygon modern yn adrodd yr un stori mewn ffigurau. Mae’r cloddiau a’r ffos yn amgáu sgwâr tua 100 metr, yn pwyso ar afon Banwy ar y de-ddwyrain, ac mae’r twmpath yn y gornel ogledd-ddwyreiniol yn 35 metr wrth 24 a 4.7 metr o uchder.[[cite:lp-mathrafal-coflein]] Efallai fod y rhagfuriau o’r ddegfed neu’r unfed ganrif ar ddeg, a’r twmpath o tua 1170 neu 1212.[[cite:g06-castlewales-mathrafal]] Cafodd cloddio yn 1989 fod y clos sgwâr ei hun wedi’i godi wedi tua 1200.[[cite:g11-gatehouse-mathrafal]] Yn y gornel ogledd-orllewinol safai cyfres o adeiladau y naill ar ôl y llall, gan orffen yn fferm yn y bedwaredd ganrif ar bymtheg.[[cite:lp-mathrafal-coflein]]",
        "Nid ar ei ben ei hun y safai’r llys. Yng Ngwern Ddu, coedwig dros yr afon, cafodd Pennant ffos gron, ac mewn cae y tu hwnt i’r gangen arall dwmpath crwn, a pherthynai’r ddau, tybiai, yn y dyddiau cynnar i’r amddiffynfa ym Mathrafal.[[cite:cb20-pennant-mathrafal]]",
        "## Mathrafal Heddiw",
        "Heddiw fferm dawel yn nyffryn gwyrdd Banwy yw Mathrafal, ac mae’r gwrthgloddiau’n heneb gofrestredig, wedi’i gwarchod gan y gyfraith.[[cite:g11-gatehouse-mathrafal]] O’r twmpath gallwch edrych i fyny ac i lawr y dyffryn fel y gwnaeth Pennant. Ddwy filltir i ffwrdd, ym mynwent fawr Meifod, mae slab cerfiedig pwysig o tua’r nawfed ganrif ym mhen gorllewinol eil ddeheuol yr eglwys; fe’i cafwyd yn sylfeini bwa’r gangell ac efallai iddo nodi bedd tywysog.[[cite:g06-cadw-lb-meifod]] Yn haf 2015 daeth yr Eisteddfod Genedlaethol i Feifod, a chlywyd llais Cymru eto yn nyffryn brenhinoedd Powys.[[cite:g06-dailypost-eist2015]] Dyma bumed ymweliad yr ŵyl â Sir Drefaldwyn, a chynhaliwyd hi dafliad carreg o’r hen lys brenhinol.[[cite:g06-dailypost-eist2015,g06-castlewales-mathrafal]]",
        "## Rhagor i’w Ddarllen",
        "-> person-bleddyn-ap-cynfyn.html | Bleddyn ap Cynfyn, Brenin Gwynedd a Phowys",
        "-> place-sycharth.html | Sycharth, llys Owain Glyndŵr",
        "-> town-welshpool.html | Y Trallwng",
        "-> royal-palaces.html | Llysoedd brenhinol Cymru",
    ],
)


LONG["mold-castle"] = dict(
    en=[
        "At the north end of the town of Mold rises Bailey Hill, a great green mound with deep ditches round its flanks. It is all that is left of Mold Castle, and it gave the town both its names: Yr Wyddgrug in Cymraeg, and Mold, from the Norman Montault, the high hill.[[cite:cb20-pennant-mold,cb20-lewis-mold,cb20-lloyd-mold]] For a hundred and fifty years this was a border fortress fought over again and again. Owain Gwynedd won it in 1146, Llywelyn Fawr in 1199, and his son Dafydd in 1245, and each time the Cymry took it back, the poets sang.[[cite:g1b-mo-lloyd492,g1b-mo-lloyd590,g1b-mo-lloyd703]]",
        "|| Stands | Bailey Hill, at the north-west end of the town of Mold[[cite:cb20-lewis-mold,cb20-pennant-mold]]",
        "|| Built | Before 1146, by the Montalt stewards of Chester[[cite:cb20-gh-mold,g24-cpat-mold]]",
        "|| Plan | A motte and two baileys, cut from a natural hill[[cite:cb20-gh-mold]]",
        "|| Taken | By Owain Gwynedd (1146), Llywelyn ab Iorwerth (1199) and Dafydd ap Llywelyn (1245)[[cite:g1b-mo-lloyd492,g1b-mo-lloyd590,g1b-mo-lloyd703]]",
        "|| Protected | Scheduled monument FL014[[cite:cb20-gh-mold]]",
        "## The Hill That Named a Town",
        "Bailey Hill is partly natural and partly made by hand. Thomas Pennant, who knew it well, wrote that people long ago took advantage of ‘so defencible an eminence’, cut it into shape, and set a castle on it.[[cite:cb20-pennant-mold]] Its Latin name was Mons Altus and its Norman name Montault, both meaning the high hill, and from Montault came ‘Mold’.[[cite:cb20-lewis-mold,f15b-lewis-mold-castle]]",
        "The Cymraeg name is older and deeper. Lewis gave Yr Wyddgrug the meaning ‘a lofty and conspicuous hill’. J. E. Lloyd read it as ‘the burial mound’, and he thought both names pointed to the great barrow known as the Bailey Hill, where the keep of the medieval castle stood. Later writers suggest ‘high hill’ or ‘prominent mound’.[[cite:cb20-lewis-mold,cb20-lloyd-mold,g24-cpat-mold]]",
        "The hill may have been a stronghold long before the Normans. A gold coin of the Roman emperor Vespasian was found on it, and Pennant and Lewis both wondered whether the Romans had used it, for Mold lies close to some of their old mines.[[cite:cb20-pennant-mold,cb20-lewis-mold]] Within a mile of the town lies Maes Garmon, where, it is told, Bishop Germanus led the newly baptised Britons against the Saxons and Picts, who fled at the shout of ‘Alleluia’. A pillar was raised there in 1730.[[cite:g24-lewis-mold,g1b-mo-lewis]]",
        "-> event-the-alleluia-victory.html | The Alleluia Victory",
        "## The Stewards of Chester",
        "After the Norman conquest of England, the earls of Chester pushed west along the coast of north Wales. David Powel, writing in 1584, said that under William Rufus a man called Eustace de Cruer did homage for Mold and Hopedale, and Pennant and Lewis followed him. Lloyd found nothing in the records to support it.[[cite:cb20-pennant-mold,cb20-lewis-mold,cb20-lloyd-mold]]",
        "The castle’s real builders were the Montalts, the hereditary stewards of the earldom of Chester. Robert, called ‘de Montalt’ from his home on this hill, was the nephew of Hugh fitz Norman, who held half of Bistre and other lands in the Mold district in 1086.[[cite:cb20-lloyd-mold,cb20-pennant-mold]] The Montalts built the earthwork castle, probably in the earlier twelfth century, and laid out a town below it.[[cite:g24-cpat-mold]]",
        "The castle protected Hawarden and Chester from the Welsh, and it was the seat of the steward of the earldom.[[cite:g1b-mo-lloyd590]] Lewis wrote that it was ‘so strongly fortified, both by nature and by art’ that it withstood many attacks, and that its garrison made raid after raid into the lands of their Welsh neighbours.[[cite:cb20-lewis-mold]]",
        "## Owain Gwynedd’s Christmas Gift, 1146",
        "In 1146 the struggle for the border came to a head. The men of Powys crossed the Dee and ravaged Maelor Saesneg, and on 3 September they were met and beaten at Wich by Robert of Mold.[[cite:g1b-mo-lloyd492]] But while Robert was away, his own castle at Mold was closely besieged by the men of Gwynedd, and before the end of the year it fell into their hands.[[cite:g1b-mo-lloyd492]]",
        "Lloyd tells what the news meant to their prince. That year Owain Gwynedd had lost his young son Rhun, a fair-haired, blue-eyed boy he loved, and no one could comfort him. Then came the news that the long-coveted fortress of Mold was taken, and it woke him from his grief and reminded him that he had still a country for which to live. ‘No more acceptable Christmas gift’, Lloyd wrote, ‘was it possible for them to bestow upon their lord’.[[cite:cb20-lloyd-mold,g1b-mo-lloyd492]]",
        "Pennant and Lewis tell the story with a different year, 1144, and say that after a long defence the castle was taken by storm, part of its garrison killed and the rest taken prisoner, and the fortress razed to the ground. Lewis adds that Owain came in person with a large army, to answer the raids the garrison had made on his people.[[cite:cb20-pennant-mold,cb20-lewis-mold]] With Mold won, Owain held the valley of the Alun, Ystrad Alun, and in 1149 he went on to build a castle of his own at Buddugre in Iâl.[[cite:g1b-mo-lloyd492]]",
        "-> battle-mold-castle-taken.html | Mold Castle taken, 1146",
        "-> person-owain-gwynedd.html | Owain Gwynedd, Prince of Gwynedd",
        "Owain held Mold for about ten years. He gave it up, no doubt, in 1157, when Henry II came into north Wales with a great army, and the barons of Montalt came back to their hill.[[cite:cb20-lloyd-mold]]",
        "## ‘Alun Ran Red’: Llywelyn Fawr, 1199",
        "The next great day belonged to the young Llywelyn ab Iorwerth. On 6 January 1199 he captured the castle of Mold, which shielded Hawarden and Chester from the Welsh and was the seat of Robert of Montalt, the steward of the earldom.[[cite:g1b-mo-lloyd590]]",
        "Lloyd saw it as a turning point. The deed recalled the glories of Owain Gwynedd, Llywelyn’s grandfather, and from that winter day, Lloyd wrote, Llywelyn’s power began to be felt, when, as the poet Cynddelw sang, ‘Alun ran red’ with the blood of the foes of the ‘terror and torment of England’.[[cite:g1b-mo-lloyd590,cb20-lloyd-mold]] In Cynddelw’s own Cymraeg the line runs ‘Alun rac hil Run bu rudd’.[[cite:cb20-lloyd-mold]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-cynddelw.html | Cynddelw Brydydd Mawr",
        "Llywelyn kept Mold for the rest of his long reign. When peace was made in 1218, Earl Ranulf of Chester came to terms with him, ‘leaving to him his acquisition of Mold’.[[cite:cb20-lloyd-mold]] By 1240 the barons of Montalt had been kept out of Mold for more than forty years.[[cite:aib-ll2-moldforty]]",
        "## Dafydd ap Llywelyn, 1245",
        "When Llywelyn died in 1240, the English crown moved fast against his son. On 15 May 1240 Dafydd ap Llywelyn did homage for Gwynedd at Gloucester and wore the talaith, the coronet of his rank, but the king did not mean him to keep his father’s conquests. By the peace of 1241 Mold, with southern Powys and Meirionnydd, was to be given up.[[cite:aib-ll2-moldforty]] Lewis adds that at first, in the peace of 1240, Dafydd was allowed to keep Mold, under an agreement he had already made with the steward of Chester, but in 1241 the king set it aside and made him hand the castle and all his lands in the lordship to Roger of Montalt.[[cite:cb20-lewis-mold]] Roger came back into his fortress, and Lloyd counts it among the signs that royal power stood firm in Wales that year.[[cite:cb20-lloyd-mold41]]",
        "Dafydd did not leave it there. On 28 March 1245 he took Mold back from Roger of Montalt.[[cite:g1b-mo-lloyd703]] Lewis says the castle was stormed and its garrison put to the sword, and that Roger escaped only because he was away from home.[[cite:cb20-lewis-mold]] For Lloyd, the fall of Mold that spring outweighed an English victory near Montgomery, and it pushed the king into a full campaign against Dafydd.[[cite:g1b-mo-lloyd703]]",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, Prince of Wales",
        "Dafydd died the next year. Under the terms agreed at Woodstock in 1247 his nephews gave up the Four Cantrefs, and Mold too was finally resigned.[[cite:g1b-mo-lloyd703]]",
        "## Llywelyn ap Gruffudd and the Mold Valley",
        "Twenty years later Mold was Welsh again. In September 1265 Llywelyn ap Gruffudd captured the castle of Hawarden and destroyed it completely ‘for the protection of the Mold valley’.[[cite:g1b-mo-lloyd738]] By the Treaty of Montgomery of 1267 Robert of Montalt was set free and given back Hawarden, but no castle was to be built there for thirty years.[[cite:g1b-mo-lloyd738]] Llywelyn seems to have kept Mold itself, for he dated a letter there on 1 May 1269, the day of the agreement known as the convention of Mold.[[cite:g1b-mo-lloyd738]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> battle-hawarden.html | Hawarden",
        "Lewis wrote that in 1263 Gruffudd ap Gwenwynwyn of Powys took Mold Castle and razed it to the ground. Lloyd, who went back to the chronicles, thought the ‘Gwyddgrug’ taken that year was not Mold at all, which was out of Gruffudd’s reach, but a castle of the same name in Gorddwr, near the Severn.[[cite:cb20-lewis-mold,cb20-lloyd-mold,cb20-gh-mold]]",
        "## The Complaint of Ystrad Alun",
        "In the war of 1276–7 the force that marched out of Chester recovered Mold and northern Powys for Edward I.[[cite:cb20-lloyd-mold]] The castle was put in the keeping of Roger de Clifford, the justiciar of Chester. The people of Ystrad Alun, the Mold valley, soon had much to say about him.[[cite:cb20-lewis-mold,cb20-pennant-mold]] The country was still so thick with woods that Edward had to cut a road through them between Mold and a place called Siverdewood, and the next year two hundred woodcutters and charcoal burners were summoned from the Forest of Dean and Herefordshire to do the work.[[cite:cb20-pennant-mold]]",
        "Pennant read their complaint. The gentry of Ystrad Alun were among the chief complainants against Clifford and his deputy just before Edward’s final conquest. Their lands were taken from them, they said; they were fined heavily and unjustly for trivial things; and after paying a sum to be free of the English laws, they were still forced to stand trial by a jury of twelve men, ‘contrary to the usage of their country’.[[cite:cb20-pennant-mold]] They asked for nothing more than the usage of their own country.",
        "## Sir Gruffudd Llwyd, 1322",
        "Mold Castle had one more Welsh captain. Sir Gruffudd Llwyd had been knighted by Edward I for bringing him the news of the birth of his son at Caernarfon, and he served Edward II faithfully for years. Then, in 1322, ‘finding the English yoke no longer tolerable’, he took up arms, overran north Wales and the March, and seized the castle of Mold.[[cite:g1b-mo-lewis,cb20-pennant-mold]] He held it only a short time, and his rising failed.[[cite:cb20-lewis-mold]]",
        "## The End of the Castle",
        "After that, Pennant wrote, ‘we hear no more of it as a place of defence’.[[cite:cb20-pennant-mold]] The heir of the Montalts did homage for Mold at Chester in 1302 to Edward, Prince of Wales. In 1327 the last baron, with no son to follow him, granted it to Queen Isabella for her life, and then to John of Eltham, the brother of Edward III; when John died without children it went back to the crown.[[cite:cb20-pennant-mold,cb20-lewis-mold]]",
        "Henry IV gave the castle and lordship to the Stanleys, later the earls of Derby, and in 1443 Henry VI granted Mold, with Hawarden, to Sir Thomas Stanley.[[cite:cb20-lewis-mold,cb20-pennant-mold]] Lewis believed that its final destruction came in the same reign, in the rising of Owain Glyndŵr, who struck at the lands of the king’s friends all over Wales.[[cite:cb20-lewis-mold]] The Stanleys’ arms are still carved many times over in the fine church of Mold below the hill.[[cite:cb20-pennant-mold]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## What the Ground Shows",
        "The castle was built of earth and timber on a natural hillock, shaped by hand. On the north stands the motte, about 57 to 62 metres across and between 10 and 14 metres high, with a flat top some 20 metres across. Traces of stone have been noted on its summit, so it may once have carried a stone shell keep.[[cite:cb20-gh-mold]] To the south lie two baileys, one about 64 metres by 52, the other about 32 metres by 30, marked out by slopes some 10 metres high.[[cite:cb20-gh-mold]]",
        "Pennant described three parts, the lower yard, the upper yard and the keep, all divided by deep ditches, and only a few stones left round the edge of the keep. On one side of the upper yard great quantities of bones had been found, some human, and others of oxen, sheep, horses and pigs, with a few horns of stags and roe deer.[[cite:cb20-pennant-mold]] Lewis added that skeletons and old relics had been found on the hill.[[cite:cb20-lewis-mold]] Not every old record of a ‘Gwyddgrug’ belongs here: the castle historians Hogg and King held that some thirteenth-century mentions of the name refer to another site, so the story of Bailey Hill is told here from the records that surely name it.[[cite:cb20-gh-mold,cb20-lloyd-mold]]",
        "## Bailey Hill Today",
        "Bailey Hill has been a public garden since 1792. Over the years it has been changed by a bowling green and tennis courts, and a Gorsedd circle stands on it.[[cite:cb20-gh-mold]] Already in 1849 Lewis found the whole site covered with thriving plantations, though the three ditches could still be traced.[[cite:cb20-lewis-mold]] The earthworks are a scheduled monument, protected by law.[[cite:cb20-gh-mold]] Below the hill runs the town’s broad main street, which Pennant saw rising gently in the middle of a small but rich plain, with the church on its own rise nearby.[[cite:cb20-pennant-mold]]",
        "Climb to the top of the motte and look west. Pennant called the view ‘limited but most exquisite’: the vale of the Alun spread below, and Moel Famau rising above the Clwydian hills.[[cite:cb20-pennant-mold,cb20-lewis-mold]] From this mound the stewards of Chester watched for the men of Gwynedd, and from it Owain, Llywelyn and Dafydd looked out over a valley they had won.",
        "## More to Read",
        "-> town-mold.html | Mold",
        "-> place-mold.html | Bryn yr Ellyllon and the Mold gold cape",
        "-> place-hawarden-old-castle.html | Hawarden Old Castle",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Ym mhen gogleddol tref yr Wyddgrug cyfyd Bryn y Beili, twmpath gwyrdd mawr gyda ffosydd dwfn o amgylch ei lethrau. Dyma’r cyfan sydd ar ôl o Gastell yr Wyddgrug, a rhoes i’r dref ei dau enw: Yr Wyddgrug yn Gymraeg, a Mold, o’r Normaneg Montault, y bryn uchel.[[cite:cb20-pennant-mold,cb20-lewis-mold,cb20-lloyd-mold]] Am gant a hanner o flynyddoedd bu’n gaer ar y ffin yr ymladdwyd drosti dro ar ôl tro. Enillodd Owain Gwynedd hi yn 1146, Llywelyn Fawr yn 1199, a’i fab Dafydd yn 1245, a bob tro yr adenillodd y Cymry hi, canodd y beirdd.[[cite:g1b-mo-lloyd492,g1b-mo-lloyd590,g1b-mo-lloyd703]]",
        "|| Saif | Bryn y Beili, ym mhen gogledd-orllewinol tref yr Wyddgrug[[cite:cb20-lewis-mold,cb20-pennant-mold]]",
        "|| Codwyd | Cyn 1146, gan stiwardiaid Montalt o Gaer[[cite:cb20-gh-mold,g24-cpat-mold]]",
        "|| Cynllun | Mwnt a dau feili, wedi’u torri o fryn naturiol[[cite:cb20-gh-mold]]",
        "|| Cipiwyd | Gan Owain Gwynedd (1146), Llywelyn ab Iorwerth (1199) a Dafydd ap Llywelyn (1245)[[cite:g1b-mo-lloyd492,g1b-mo-lloyd590,g1b-mo-lloyd703]]",
        "|| Gwarchodir | Heneb gofrestredig FL014[[cite:cb20-gh-mold]]",
        "## Y Bryn a Enwodd Dref",
        "Mae Bryn y Beili’n rhannol naturiol ac yn rhannol wedi’i wneud â llaw. Ysgrifennodd Thomas Pennant, a’i hadwaenai’n dda, i bobl gynt fanteisio ar ‘fryncyn mor hawdd ei amddiffyn’, ei dorri i siâp, a gosod castell arno.[[cite:cb20-pennant-mold]] Ei enw Lladin oedd Mons Altus a’i enw Normanaidd Montault, y ddau’n golygu’r bryn uchel, ac o Montault y daeth ‘Mold’.[[cite:cb20-lewis-mold,f15b-lewis-mold-castle]]",
        "Mae’r enw Cymraeg yn hŷn ac yn ddyfnach. Rhoes Lewis i’r Wyddgrug yr ystyr ‘bryn uchel ac amlwg’. Darllenodd J. E. Lloyd ef fel ‘y crug claddu’, a thybiai fod y ddau enw’n cyfeirio at y crug mawr a elwir Bryn y Beili, lle safai gorthwr y castell canoloesol. Mae awduron diweddarach yn awgrymu ‘bryn uchel’ neu ‘dwmpath amlwg’.[[cite:cb20-lewis-mold,cb20-lloyd-mold,g24-cpat-mold]]",
        "Efallai fod y bryn yn gadarnle ymhell cyn y Normaniaid. Cafwyd darn aur o amser yr ymerawdwr Rhufeinig Vespasian arno, a dyfalai Pennant a Lewis ill dau a fu’r Rhufeiniaid yn ei ddefnyddio, gan fod yr Wyddgrug yn agos at rai o’u hen weithfeydd mwyn.[[cite:cb20-pennant-mold,cb20-lewis-mold]] O fewn milltir i’r dref mae Maes Garmon, lle, yn ôl yr hanes, yr arweiniodd yr Esgob Garmon y Brythoniaid newydd eu bedyddio yn erbyn y Sacsoniaid a’r Pictiaid, a ffodd wrth y floedd ‘Haleliwia’. Codwyd colofn yno yn 1730.[[cite:g24-lewis-mold,g1b-mo-lewis]]",
        "-> event-the-alleluia-victory.html | Buddugoliaeth yr Haleliwia",
        "## Stiwardiaid Caer",
        "Wedi i’r Normaniaid oresgyn Lloegr, gwthiodd ieirll Caer tua’r gorllewin ar hyd arfordir gogledd Cymru. Dywedodd David Powel, wrth ysgrifennu yn 1584, i ŵr o’r enw Eustace de Cruer wneud gwrogaeth am yr Wyddgrug a’r Hob dan Wilym Goch, a dilynodd Pennant a Lewis ef. Ni chafodd Lloyd ddim yn y cofnodion i gefnogi hynny.[[cite:cb20-pennant-mold,cb20-lewis-mold,cb20-lloyd-mold]]",
        "Adeiladwyr go iawn y castell oedd teulu Montalt, stiwardiaid etifeddol iarllaeth Caer. Roedd Robert, a elwid ‘de Montalt’ o’i gartref ar y bryn hwn, yn nai i Hugh fitz Norman, a ddaliai hanner Bistre a thiroedd eraill yn ardal yr Wyddgrug yn 1086.[[cite:cb20-lloyd-mold,cb20-pennant-mold]] Codwyd y castell pridd gan deulu Montalt, yn gynnar yn y ddeuddegfed ganrif yn ôl pob tebyg, a chynlluniasant dref islaw iddo.[[cite:g24-cpat-mold]]",
        "Gwarchodai’r castell Benarlâg a Chaer rhag y Cymry, a hwn oedd llys stiward yr iarllaeth.[[cite:g1b-mo-lloyd590]] Ysgrifennodd Lewis ei fod ‘wedi’i gadarnhau mor gryf, gan natur a chan gelfyddyd’ fel y gwrthsafodd lawer ymosodiad, ac i’w garsiwn wneud cyrch ar ôl cyrch i diroedd eu cymdogion Cymreig.[[cite:cb20-lewis-mold]]",
        "## Rhodd Nadolig Owain Gwynedd, 1146",
        "Yn 1146 daeth y frwydr am y ffin i’w phen. Croesodd gwŷr Powys afon Dyfrdwy ac anrheithio Maelor Saesneg, ac ar 3 Medi cawsant eu cyfarfod a’u curo yn Wich gan Robert o’r Wyddgrug.[[cite:g1b-mo-lloyd492]] Ond tra oedd Robert i ffwrdd, gwarchaewyd yn glos ar ei gastell ei hun yn yr Wyddgrug gan wŷr Gwynedd, a chyn diwedd y flwyddyn syrthiodd i’w dwylo.[[cite:g1b-mo-lloyd492]]",
        "Mae Lloyd yn adrodd beth a olygai’r newydd i’w tywysog. Y flwyddyn honno collasai Owain Gwynedd ei fab ifanc Rhun, bachgen golau ei wallt, glas ei lygaid, a garai, ac ni allai neb ei gysuro. Yna daeth y newydd fod caer hir-chwenychedig yr Wyddgrug wedi’i chipio, a deffrôdd hynny ef o’i alar a’i atgoffa fod ganddo wlad i fyw er ei mwyn o hyd. ‘Ni allent roi i’w harglwydd’, ysgrifennodd Lloyd, ‘rodd Nadolig fwy derbyniol’.[[cite:cb20-lloyd-mold,g1b-mo-lloyd492]]",
        "Mae Pennant a Lewis yn adrodd y stori gyda blwyddyn wahanol, 1144, ac yn dweud i’r castell, wedi amddiffyn hir, gael ei gipio ar ruthr, i ran o’r garsiwn gael ei lladd a’r gweddill eu dal, ac i’r gaer gael ei chwalu i’r llawr. Ychwanega Lewis i Owain ddod ei hun â byddin fawr, i ateb y cyrchoedd a wnaethai’r garsiwn ar ei bobl.[[cite:cb20-pennant-mold,cb20-lewis-mold]] Gyda’r Wyddgrug wedi’i hennill, daliai Owain ddyffryn Alun, Ystrad Alun, ac yn 1149 aeth yn ei flaen i godi castell ei hun ym Muddugre yn Iâl.[[cite:g1b-mo-lloyd492]]",
        "-> battle-mold-castle-taken.html | Cipio Castell yr Wyddgrug, 1146",
        "-> person-owain-gwynedd.html | Owain Gwynedd, Tywysog Gwynedd",
        "Daliodd Owain yr Wyddgrug am tua deng mlynedd. Ildiodd hi, mae’n siŵr, yn 1157, pan ddaeth Harri II i ogledd Cymru â byddin fawr, a daeth barwniaid Montalt yn ôl i’w bryn.[[cite:cb20-lloyd-mold]]",
        "## ‘Alun Rac Hil Run Bu Rudd’: Llywelyn Fawr, 1199",
        "Perthynai’r dydd mawr nesaf i’r Llywelyn ab Iorwerth ifanc. Ar 6 Ionawr 1199 cipiodd gastell yr Wyddgrug, a gysgodai Benarlâg a Chaer rhag y Cymry ac a oedd yn llys Robert o Montalt, stiward yr iarllaeth.[[cite:g1b-mo-lloyd590]]",
        "Gwelai Lloyd hyn fel trobwynt. Galwai’r weithred i gof ogoniannau Owain Gwynedd, taid Llywelyn, ac o’r dydd gaeaf hwnnw, ysgrifennodd Lloyd, dechreuwyd teimlo grym Llywelyn, pan aeth Alun yn goch, fel y canodd Cynddelw, â gwaed gelynion ‘pryder Lloegr a’i cythrudd’.[[cite:g1b-mo-lloyd590,cb20-lloyd-mold]] Yng Nghymraeg Cynddelw ei hun mae’r llinell yn darllen ‘Alun rac hil Run bu rudd’.[[cite:cb20-lloyd-mold]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-cynddelw.html | Cynddelw Brydydd Mawr",
        "Cadwodd Llywelyn yr Wyddgrug am weddill ei deyrnasiad hir. Pan wnaed heddwch yn 1218, daeth Iarll Ranulf o Gaer i gytundeb ag ef, ‘gan adael iddo’r Wyddgrug a enillasai’.[[cite:cb20-lloyd-mold]] Erbyn 1240 roedd barwniaid Montalt wedi’u cadw allan o’r Wyddgrug ers mwy na deugain mlynedd.[[cite:aib-ll2-moldforty]]",
        "## Dafydd ap Llywelyn, 1245",
        "Pan fu farw Llywelyn yn 1240, symudodd coron Lloegr yn gyflym yn erbyn ei fab. Ar 15 Mai 1240 gwnaeth Dafydd ap Llywelyn wrogaeth am Wynedd yng Nghaerloyw a gwisgo’r talaith, coronig ei radd, ond ni fwriadai’r brenin iddo gadw concwestau ei dad. Yn ôl heddwch 1241 roedd yr Wyddgrug, gyda de Powys a Meirionnydd, i’w hildio.[[cite:aib-ll2-moldforty]] Ychwanega Lewis i Ddafydd, ar y dechrau, yn heddwch 1240, gael cadw’r Wyddgrug, dan gytundeb a wnaethai eisoes â stiward Caer, ond yn 1241 rhoddodd y brenin hwnnw o’r neilltu a pheri iddo drosglwyddo’r castell a’i holl diroedd yn yr arglwyddiaeth i Roger o Montalt.[[cite:cb20-lewis-mold]] Daeth Roger yn ôl i’w gaer, ac mae Lloyd yn cyfrif hynny ymhlith yr arwyddion fod grym y brenin yn sefyll yn gadarn yng Nghymru’r flwyddyn honno.[[cite:cb20-lloyd-mold41]]",
        "Ni adawodd Dafydd bethau felly. Ar 28 Mawrth 1245 cipiodd yr Wyddgrug yn ôl oddi ar Roger o Montalt.[[cite:g1b-mo-lloyd703]] Dywed Lewis i’r castell gael ei gipio ar ruthr a’i garsiwn ei roi i’r cleddyf, ac i Roger ddianc dim ond am ei fod oddi cartref.[[cite:cb20-lewis-mold]] I Lloyd, roedd cwymp yr Wyddgrug y gwanwyn hwnnw’n drech na buddugoliaeth Seisnig ger Trefaldwyn, a gwthiodd y brenin i ymgyrch lawn yn erbyn Dafydd.[[cite:g1b-mo-lloyd703]]",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, Tywysog Cymru",
        "Bu farw Dafydd y flwyddyn ganlynol. Dan y telerau a gytunwyd yn Woodstock yn 1247 ildiodd ei neiaint y Pedwar Cantref, ac ildiwyd yr Wyddgrug hefyd yn derfynol.[[cite:g1b-mo-lloyd703]]",
        "## Llywelyn ap Gruffudd a Dyffryn yr Wyddgrug",
        "Ugain mlynedd yn ddiweddarach roedd yr Wyddgrug yn Gymreig eto. Ym Medi 1265 cipiodd Llywelyn ap Gruffudd gastell Penarlâg a’i ddinistrio’n llwyr ‘er mwyn diogelu dyffryn yr Wyddgrug’.[[cite:g1b-mo-lloyd738]] Yn ôl Cytundeb Trefaldwyn 1267 rhyddhawyd Robert o Montalt a rhoi Penarlâg yn ôl iddo, ond nid oedd castell i’w godi yno am ddeng mlynedd ar hugain.[[cite:g1b-mo-lloyd738]] Ymddengys i Lywelyn gadw’r Wyddgrug ei hun, oherwydd dyddiodd lythyr yno ar 1 Mai 1269, dydd y cytundeb a elwir cytundeb yr Wyddgrug.[[cite:g1b-mo-lloyd738]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> battle-hawarden.html | Penarlâg",
        "Ysgrifennodd Lewis i Ruffudd ap Gwenwynwyn o Bowys gipio Castell yr Wyddgrug yn 1263 a’i chwalu i’r llawr. Tybiai Lloyd, a aeth yn ôl at y croniclau, nad yr Wyddgrug o gwbl oedd y ‘Gwyddgrug’ a gipiwyd y flwyddyn honno, gan ei bod y tu hwnt i gyrraedd Gruffudd, ond castell o’r un enw yng Ngorddwr, ger Hafren.[[cite:cb20-lewis-mold,cb20-lloyd-mold,cb20-gh-mold]]",
        "## Cwyn Ystrad Alun",
        "Yn rhyfel 1276–7 adenillodd y llu a gychwynnodd o Gaer yr Wyddgrug a gogledd Powys i Edward I.[[cite:cb20-lloyd-mold]] Rhoddwyd y castell yng ngofal Roger de Clifford, ustus Caer. Cyn hir roedd gan bobl Ystrad Alun, dyffryn yr Wyddgrug, lawer i’w ddweud amdano.[[cite:cb20-lewis-mold,cb20-pennant-mold]] Roedd y wlad mor drwchus o goed o hyd fel y bu raid i Edward dorri ffordd drwyddynt rhwng yr Wyddgrug a lle o’r enw Siverdewood, a’r flwyddyn wedyn gwysiwyd dau gant o goedwigwyr a llosgwyr golosg o Fforest y Ddena a Swydd Henffordd i wneud y gwaith.[[cite:cb20-pennant-mold]]",
        "Darllenodd Pennant eu cwyn. Roedd uchelwyr Ystrad Alun ymhlith prif achwynwyr Clifford a’i ddirprwy ychydig cyn concwest derfynol Edward. Dygwyd eu tiroedd oddi arnynt, meddent; dirwywyd hwy’n drwm ac yn anghyfiawn am fân bethau; ac wedi talu swm i fod yn rhydd o gyfreithiau Lloegr, fe’u gorfodwyd o hyd i sefyll prawf gerbron rheithgor o ddeuddeg dyn, ‘yn groes i arfer eu gwlad’.[[cite:cb20-pennant-mold]] Nid oeddent yn gofyn am ddim mwy nag arfer eu gwlad eu hunain.",
        "## Syr Gruffudd Llwyd, 1322",
        "Cafodd Castell yr Wyddgrug un capten Cymreig arall. Roedd Syr Gruffudd Llwyd wedi’i urddo’n farchog gan Edward I am ddod â newydd geni ei fab yng Nghaernarfon iddo, a gwasanaethodd Edward II yn ffyddlon am flynyddoedd. Yna, yn 1322, ‘gan gael iau Lloegr yn annioddefol mwyach’, cododd arfau, goresgynnodd ogledd Cymru a’r Mers, a chipio castell yr Wyddgrug.[[cite:g1b-mo-lewis,cb20-pennant-mold]] Dim ond am ychydig y daliodd ef, a methodd ei wrthryfel.[[cite:cb20-lewis-mold]]",
        "## Diwedd y Castell",
        "Wedi hynny, ysgrifennodd Pennant, ‘ni chlywn ragor amdano fel lle i amddiffyn’.[[cite:cb20-pennant-mold]] Gwnaeth etifedd teulu Montalt wrogaeth am yr Wyddgrug yng Nghaer yn 1302 i Edward, Tywysog Cymru. Yn 1327 rhoddodd y barwn olaf, heb fab i’w ddilyn, hi i’r Frenhines Isabella am ei hoes, ac wedyn i John o Eltham, brawd Edward III; pan fu John farw’n ddi-blant aeth yn ôl i’r goron.[[cite:cb20-pennant-mold,cb20-lewis-mold]]",
        "Rhoddodd Harri IV y castell a’r arglwyddiaeth i’r Stanleys, ieirll Derby yn ddiweddarach, ac yn 1443 rhoddodd Harri VI yr Wyddgrug, gyda Phenarlâg, i Syr Thomas Stanley.[[cite:cb20-lewis-mold,cb20-pennant-mold]] Credai Lewis i’w ddinistr terfynol ddod yn yr un teyrnasiad, yng ngwrthryfel Owain Glyndŵr, a drawodd diroedd cyfeillion y brenin ledled Cymru.[[cite:cb20-lewis-mold]] Mae arfau’r Stanleys wedi’u cerfio dro ar ôl tro o hyd yn eglwys hardd yr Wyddgrug islaw’r bryn.[[cite:cb20-pennant-mold]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Yr Hyn a Ddengys y Tir",
        "Codwyd y castell o bridd a phren ar fryncyn naturiol, wedi’i lunio â llaw. Ar y gogledd saif y mwnt, tua 57 i 62 metr ar draws a rhwng 10 a 14 metr o uchder, gyda chopa gwastad rhyw 20 metr ar draws. Gwelwyd olion cerrig ar ei gopa, felly efallai iddo gario gorthwr cragen o gerrig unwaith.[[cite:cb20-gh-mold]] I’r de mae dau feili, un tua 64 metr wrth 52, a’r llall tua 32 metr wrth 30, wedi’u nodi gan lethrau tua 10 metr o uchder.[[cite:cb20-gh-mold]]",
        "Disgrifiodd Pennant dair rhan, y beili isaf, y beili uchaf a’r gorthwr, wedi’u gwahanu i gyd gan ffosydd dwfn, a dim ond ychydig gerrig ar ôl o amgylch ymyl y gorthwr. Ar un ochr i’r beili uchaf cafwyd llawer iawn o esgyrn, rhai’n ddynol, ac eraill o ychen, defaid, ceffylau a moch, gydag ychydig gyrn ceirw a iyrchod.[[cite:cb20-pennant-mold]] Ychwanegodd Lewis i ysgerbydau a hen greiriau gael eu canfod ar y bryn.[[cite:cb20-lewis-mold]] Nid yw pob hen gofnod o ‘Wyddgrug’ yn perthyn yma: daliai haneswyr y cestyll Hogg a King fod rhai o gyfeiriadau’r drydedd ganrif ar ddeg at yr enw’n cyfeirio at safle arall, felly adroddir stori Bryn y Beili yma o’r cofnodion sy’n sicr yn ei enwi.[[cite:cb20-gh-mold,cb20-lloyd-mold]]",
        "## Bryn y Beili Heddiw",
        "Bu Bryn y Beili’n ardd gyhoeddus ers 1792. Dros y blynyddoedd fe’i newidiwyd gan lawnt fowlio a chyrtiau tennis, ac mae cylch yr Orsedd arno.[[cite:cb20-gh-mold]] Eisoes yn 1849 cafodd Lewis y safle cyfan dan blanhigfeydd ffyniannus, er y gellid olrhain y tair ffos o hyd.[[cite:cb20-lewis-mold]] Mae’r gwrthgloddiau’n heneb gofrestredig, wedi’i gwarchod gan y gyfraith.[[cite:cb20-gh-mold]] Islaw’r bryn rhed stryd fawr lydan y dref, a welodd Pennant yn codi’n raddol yng nghanol gwastadedd bach ond bras, gyda’r eglwys ar ei chodiad tir ei hun gerllaw.[[cite:cb20-pennant-mold]]",
        "Dringwch i ben y mwnt ac edrych tua’r gorllewin. Galwodd Pennant yr olygfa yn ‘gyfyng ond tra rhagorol’: dyffryn Alun ar led islaw, a Moel Famau’n codi uwchben bryniau Clwyd.[[cite:cb20-pennant-mold,cb20-lewis-mold]] O’r twmpath hwn gwyliai stiwardiaid Caer am wŷr Gwynedd, ac ohono edrychodd Owain, Llywelyn a Dafydd allan dros ddyffryn a enillasant.",
        "## Rhagor i’w Ddarllen",
        "-> town-mold.html | Yr Wyddgrug",
        "-> place-mold.html | Bryn yr Ellyllon a mantell aur yr Wyddgrug",
        "-> place-hawarden-old-castle.html | Hen Gastell Penarlâg",
        "-> castles.html | Cestyll Cymru",
    ],
)
