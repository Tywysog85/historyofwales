"""Castell Caerffili: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "caerffili"
(places2.py), so the page is place-caerffili.html. The town has its own page, town-caerphilly.html, linked below.

The new sources for the whole Caerffili set (the castle, Llywelyn Bren, his rising of 1316, Llywelyn ap Gruffudd's
attacks of 1270-1271 and the siege of 1326-1327) are all kept here, prefix cp-. Each was opened and read on 23 November
2026: Cadw's listed-building report and visitor page, Clark's Mediaeval Military Architecture (1884) and The Land of
Morgan (1883), J. E. Lloyd's History of Wales (1911), Morris's Welsh Wars of Edward I (1901), Brut y Tywysogion (the
site's own library copy), Henry III's letter of 1272 (Royal Letters, Rolls Series 1866), the Vita Edwardi Secundi and the
Gesta Edwardi de Carnarvan (Chronicles of the Reigns of Edward I and II, vol. II, Rolls Series 1883), the Calendars of
the Patent Rolls (1313-1317, 1324-1327, 1327-1330) and of the Close Rolls (1327-1330), Lewis's Topographical Dictionary
of Wales (1834) and Enwogion Cymru (1852). The older keys (lp-, g09-, g19-, g31-, pg-, t3c- ...) stay where they were.
Left out for want of a source that could be opened: the books Llywelyn Bren owned, and any detail of Owain Glyndwr's men
at Caerffili beyond Lewis's one line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_HW, _HW_CY = "https://historyofwales.cymru/en/library/", "https://historyofwales.cymru/cy/llyfrgell/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_s("cp-cadw-lb", "Cadw, listed building 13539", "Cadw, adeilad rhestredig 13539", "Caerphilly Castle: full report for listed buildings",
   "Cadw", "Cadw",
   "Grade I. Two streams, the Nant Gledyr and Nant yr Aber, were dammed to make the moat and great lakes. Built between "
   "1268 and 1271 by Gilbert de Clare (1245–95) in response to the advances of Llywelyn ap Gruffudd, who was a few miles "
   "away; in 1276–7, when war broke out, the south and west sides were further fortified, and before Llywelyn’s death in "
   "1282 major works were done to the east in a different style. In 1295 half the town was burnt but the castle was "
   "unharmed; in 1316 Llywelyn Bren’s attack did minor damage, mostly to the south gatehouse, but the town and mills were "
   "destroyed. Hugh Despenser the Younger remodelled the great hall in 1320 (craftsmen William de Hurley and Thomas de la "
   "Botaille); Edward II and Despenser took refuge here, were captured at Llantrisant and killed while the castle was "
   "still besieged by Isabella’s forces under William Zouche; the lordship went back to Eleanor de Clare. Disused by the "
   "mid 14th century, repaired in 1428–9; Leland in 1539 saw ‘ruinus waulles of a wonderful thiknes with just a single "
   "toure kept up for prisoners’; leased to Thomas Lewis of the Van, who used its stone dressings; bought by the Bute "
   "family in 1776; the 3rd Marquess reroofed the great hall and had it measured, the 4th restored it fully under J. P. D. "
   "Grant with materials that can be told from the old; state ownership 1950, lakes reflooded by the late 1960s. The "
   "hall’s corbels end in three heads (the king and his courtiers); the east gatehouse is the strongest part, its upper "
   "floors thought to be the constable’s rooms; the south-east tower leans outwards about 10° and was not restored; a "
   "kitchen block closed the south side of the middle ward at the outbreak of war between Llywelyn and Edward I; Felton’s "
   "Tower on the south dam; a corn mill on the south dam; the north gate was the cavalry entrance. Its concentric plan was "
   "the precursor of the great Edwardian castles of north Wales.",
   "Gradd I. Codwyd argae ar ddwy nant, Nant Gledyr a Nant yr Aber, i wneud y ffos a’r llynnoedd mawr. Fe’i codwyd rhwng "
   "1268 a 1271 gan Gilbert de Clare (1245–95) mewn ymateb i ymdaith Llywelyn ap Gruffudd, a oedd ychydig filltiroedd i "
   "ffwrdd; yn 1276–7, pan dorrodd rhyfel, cryfhawyd yr ochrau deheuol a gorllewinol, a chyn marw Llywelyn yn 1282 "
   "gwnaed gwaith mawr i’r dwyrain mewn arddull wahanol. Yn 1295 llosgwyd hanner y dref ond ni niweidiwyd y castell; yn "
   "1316 gwnaeth ymosodiad Llywelyn Bren fân niwed, yn bennaf i’r porthdy deheuol, ond dinistriwyd y dref a’r melinau. "
   "Ail-luniodd Hugh Despenser yr Ieuengaf y neuadd fawr yn 1320 (y crefftwyr William de Hurley a Thomas de la Botaille); "
   "llochesodd Edward II a Despenser yma, fe’u daliwyd yn Llantrisant a’u lladd tra oedd lluoedd Isabella dan William "
   "Zouche yn dal i warchae ar y castell; aeth yr arglwyddiaeth yn ôl i Eleanor de Clare. Segur erbyn canol y 14eg ganrif, "
   "atgyweiriwyd yn 1428–9; gwelodd Leland yn 1539 ‘ruinus waulles of a wonderful thiknes with just a single toure kept "
   "up for prisoners’; prydleswyd i Thomas Lewis o’r Fan, a ddefnyddiodd ei gerrig nadd; prynwyd gan deulu Bute yn 1776; "
   "rhoddodd y 3ydd Ardalydd do newydd ar y neuadd a’i mesur, ac adferodd y 4ydd ef yn llawn dan J. P. D. Grant â "
   "defnyddiau y gellir eu gwahaniaethu oddi wrth yr hen; i’r wladwriaeth 1950, llynnoedd wedi’u llenwi eto erbyn diwedd "
   "y 1960au. Daw corbelau’r neuadd i ben mewn tri phen (y brenin a’i lys); y porthdy dwyreiniol yw’r rhan gryfaf, a’i "
   "loriau uchaf yn ystafelloedd y cwnstabl yn ôl pob tebyg; mae’r tŵr de-ddwyreiniol yn gwyro tuag allan tua 10° ac ni "
   "chafodd ei adfer; caeodd bloc cegin ochr ddeheuol y ward ganol pan dorrodd rhyfel rhwng Llywelyn ac Edward I; Tŵr "
   "Felton ar yr argae deheuol; melin ŷd ar yr argae deheuol; y porth gogleddol oedd mynedfa’r marchogion. Ei gynllun "
   "consentrig oedd rhagflaenydd cestyll mawr Edward yng ngogledd Cymru.",
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13539")

_s("cp-cadw-visit", "Cadw", "Cadw", "Caerphilly Castle (visitor page, read November 2026)", "Cadw", "Cadw",
   "‘Fear of a Welsh prince inspired the mightiest medieval castle in Wales’: the rise of Llywelyn persuaded de Clare ‘that he needed a fortress in double-quick time’; Llywelyn ap Gruffudd ‘twice tried to knock "
   "it down before it was finished’; from 1268 de Clare built ‘the biggest castle in Wales — second only to Windsor’, 30 "
   "acres in all, three times the size of the Principality Stadium; on Llywelyn’s death it became a palatial home with a "
   "hunting park and northern lake, and Hugh Despenser revamped the great hall; the leaning tower, ‘even wonkier than that "
   "of Pisa’, is probably its best-loved feature. Closed from 30 November 2026 to Easter 2027 while the wooden access "
   "bridge is replaced; postcode CF83 1JD; Welsh-language calls welcome; a CGI film shows the castle in the early 1300s, "
   "when it could withstand an attack from 10,000 Welsh rebels; Senghenydd was a park and hunting ground of the lords of "
   "Caerphilly.",
   "‘Ofn tywysog Cymreig a ysbrydolodd gastell canoloesol nerthol Cymru’: argyhoeddodd twf Llywelyn de Clare ‘fod arno angen caer ar fyrder’; ceisiodd Llywelyn ap Gruffudd ‘ddwywaith ei "
   "chwalu cyn ei orffen’; o 1268 cododd de Clare ‘gastell mwyaf Cymru — yn ail yn unig i Windsor’, 30 erw i gyd, tair "
   "gwaith maint Stadiwm Principality; wedi marw Llywelyn aeth yn gartref moethus gyda pharc hela a llyn gogleddol, ac "
   "adnewyddodd Hugh Despenser y neuadd fawr; y tŵr cam, ‘yn gamach hyd yn oed na thŵr Pisa’, yw’r nodwedd fwyaf hoff "
   "mae’n debyg. Ar gau o 30 Tachwedd 2026 hyd y Pasg 2027 tra caiff y bont bren ei hadnewyddu; cod post CF83 1JD; "
   "croesewir galwadau yn Gymraeg; mae ffilm CGI yn dangos y castell yn y 1300au cynnar, pan allai wrthsefyll ymosodiad "
   "gan 10,000 o wrthryfelwyr Cymreig; parc a thir hela arglwyddi Caerffili oedd Senghennydd.",
   "https://cadw.gov.wales/visit/places-to-visit/caerphilly-castle")

_s("cp-clark-mma", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I (1884), pp. 315–335: Caerphilly Castle, Glamorgan",
   "G. T. Clark, Wyman & Sons, 1884", "G. T. Clark, Wyman & Sons, 1884",
   "By far the most extensive castle in Wales, reputed with its outworks to cover about thirty acres; its real merit is "
   "‘the great military skill exhibited in its design’; one ‘falling sovereign’ is known to have visited it. Cardiff was always the chief residence of the lords of Glamorgan, and Caerphilly was counted only its dependency. Its concentric defences resemble those of Harlech and Beaumaris. Senghenydd "
   "was held by Welsh lords, Ifor Bach among them; his son Gruffudd married a sister of Rhys, prince of South Wales; "
   "Llywelyn could burst into Gwent ‘across the unguarded pass of Senghenydd’, and Gilbert de Clare barred it by building "
   "Caerphilly; its architect is unknown. The streams were dammed to make lakes, the southern of about 13 acres; the "
   "eastern ‘grand front’ is about 250 yards long and 20 to 60 feet high. Records of 1272 speak of it as lately built by "
   "Earl Gilbert; the castle of Senghenydd, often taken and destroyed before, is never mentioned after. The four towers of "
   "the inner ward were mined and blown up with gunpowder, ‘no doubt’ by the Parliament; the south-east tower ‘overhangs "
   "its base, towards the south-west, nine feet’, its parapet the only perfect one left. The Lewis family of the Van, heirs "
   "of Ifor Bach, used its dressed stone for their house: ‘none had a better moral right’.",
   "O bell y castell helaethaf yng Nghymru, a ddywedir ei fod gyda’i allfuriau yn gorchuddio tua deg erw ar hugain; ei "
   "wir rinwedd yw ‘y fedr filwrol fawr a ddangosir yn ei gynllun’; gwyddys i un ‘brenin ar ei gwymp’ ymweld ag ef. Caerdydd oedd prif gartref arglwyddi Morgannwg bob amser, a chyfrifid Caerffili yn ddim ond rhan ohoni. Mae ei amddiffynfeydd consentrig yn debyg i rai Harlech a Biwmares. "
   "Arglwyddi Cymreig a ddaliai Senghennydd, Ifor Bach yn eu plith; priododd ei fab Gruffudd chwaer i Rys, tywysog y "
   "Deheubarth; gallai Llywelyn ruthro i Went ‘ar draws bwlch diamddiffyn Senghennydd’, a’i gau a wnaeth Gilbert de Clare "
   "drwy godi Caerffili; ni wyddys pwy oedd ei bensaer. Codwyd argae ar y nentydd i wneud llynnoedd, y deheuol tua 13 "
   "erw; mae’r ‘ffrynt mawr’ dwyreiniol tua 250 llath o hyd a rhwng 20 a 60 troedfedd o uchder. Mae cofnodion 1272 yn "
   "sôn amdano fel castell newydd ei godi gan yr Iarll Gilbert; ni sonnir byth wedyn am gastell Senghennydd, a gymerwyd ac "
   "a ddinistriwyd lawer gwaith cyn hynny. Tanseiliwyd a chwythwyd pedwar tŵr y ward fewnol â phowdr gwn, gan y Senedd "
   "‘heb amheuaeth’; mae’r tŵr de-ddwyreiniol ‘yn crogi dros ei sylfaen, tua’r de-orllewin, naw troedfedd’, a’i barapet "
   "yw’r unig un cyfan. Defnyddiodd teulu Lewis y Fan, etifeddion Ifor Bach, ei gerrig nadd i’w tŷ: ‘nid oedd gan neb "
   "well hawl foesol’.",
   _AO + "mediaevalmilitar01claruoft")

_s("cp-lom-130", "Clark, The Land of Morgan", "Clark, The Land of Morgan",
   "The Land of Morgan: being a contribution towards the history of the lordship of Glamorgan (1883), pp. 130–135",
   "G. T. Clark, Whiting & Co., 1883", "G. T. Clark, Whiting & Co., 1883",
   "On 14 March 1267 Roger de Somery and Hugh de Turberville were sent to inquire into the quarrel between Llywelyn ap Gruffudd and the Earl of Gloucester, Llywelyn’s complaint being that the earl would not restore the lands of his men as agreed; a compromise was reached at Michaelmas 1268 but lasted only a short time; the "
   "trouble lay chiefly in Senghenydd, Glyn Rhondda and Miskin, ‘too strong and too near Cardiff to be left in native "
   "hands’; the final result was the building of Caerphilly. The earl excused himself from the crusade because his lands "
   "bordering Wales were ‘strongly attacked by the Welsh, the provinces laid waste and the castles levelled with the "
   "ground’. Caerphilly was placed in the marshy basin on the Welsh bank of the Rhymni, about six miles from Cardiff, on "
   "the route by which the Welsh advanced on Gwent; the most complete concentric fortress in Britain, ‘in area and "
   "accommodation second only to Windsor’; much of it bears signs of having been built in haste. The earl also built "
   "Castell Coch, Morlais and a round tower at Whitchurch; in Edward II’s reign Llywelyn ap Gruffudd, ‘representative of "
   "the celebrated Ivor Bach’ and ancestor of the Lewises of the Van, claimed and was allowed the fortlet on his ground at "
   "Whitchurch, and the site of Morlais had been taken from him. The castle was defensible by 1270, when Llywelyn attacked "
   "it; a truce left it with the Bishops of Lichfield and Worcester; on 2 February 1271 de Clare had leave to put a ditch "
   "round it; on 3 November 1271 the Archbishop of York wrote that ‘Llewelyn had come down upon Caerphilly, and laid siege "
   "to it with a considerable force’, and that the earl called for aid, but the king was ill and the scarcity of the past year had left them without funds.",
   "Ar 14 Mawrth 1267 anfonwyd Roger de Somery a Hugh de Turberville i holi i’r cweryl rhwng Llywelyn ap Gruffudd ac Iarll Caerloyw, a chŵyn Llywelyn oedd na fynnai’r iarll roi’n ôl diroedd ei wŷr fel y cytunwyd; cafwyd cyfaddawd ar Ŵyl Fihangel 1268 ond byr fu ei barhad; yn Senghennydd, Glynrhondda "
   "a Meisgyn yn bennaf yr oedd yr helynt, tiroedd ‘rhy gryf a rhy agos at Gaerdydd i’w gadael yn nwylo’r brodorion’; y "
   "canlyniad yn y diwedd oedd codi Caerffili. Esgusododd yr iarll ei hun rhag y groesgad am fod ei diroedd ar y ffin â "
   "Chymru ‘dan ymosodiad cryf gan y Cymry, y taleithiau wedi’u diboblogi a’r cestyll wedi’u gwastatáu â’r llawr’. Rhoddwyd "
   "Caerffili yn y pant corsiog ar lan Gymreig afon Rhymni, tua chwe milltir o Gaerdydd, ar y llwybr y deuai’r Cymry ar "
   "hyd-ddo i Went; y gaer gonsentrig fwyaf cyflawn ym Mhrydain, ‘yn ail yn unig i Windsor o ran arwynebedd a lle’; mae "
   "llawer ohoni’n dangos iddi gael ei chodi ar frys. Cododd yr iarll hefyd Gastell Coch, Morlais a thŵr crwn yn yr "
   "Eglwys Newydd; yn oes Edward II hawliodd Llywelyn ap Gruffudd, ‘cynrychiolydd yr enwog Ifor Bach’ a chyndad teulu "
   "Lewis y Fan, y gaer fechan ar ei dir yn yr Eglwys Newydd a’i chael, ac roedd safle Morlais wedi’i gymryd oddi arno. "
   "Roedd y castell yn amddiffynadwy erbyn 1270, pan ymosododd Llywelyn arno; gadawodd cadoediad ef yng ngofal Esgobion "
   "Caerlwytgoed a Chaerwrangon; ar 2 Chwefror 1271 cafodd de Clare ganiatâd i dorri ffos o’i amgylch; ar 3 Tachwedd 1271 "
   "ysgrifennodd Archesgob Efrog fod ‘Llywelyn wedi disgyn ar Gaerffili a gwarchae arno â llu sylweddol’, a bod yr iarll yn galw am gymorth, ond bod y brenin yn sâl a phrinder y flwyddyn cynt wedi’u gadael heb arian.",
   _AO + "landofmorganbein00clarrich")

_s("cp-lom-157", "Clark, The Land of Morgan", "Clark, The Land of Morgan",
   "The Land of Morgan (1883), pp. 157–160: the rising of 1316 and the de Clare heiresses",
   "G. T. Clark, Whiting & Co., 1883", "G. T. Clark, Whiting & Co., 1883",
   "Of the king’s decisions in these local matters, ‘a mild and just policy marks all’; the men of Senghenydd complained that the rights of wood they had under the earl were taken away and the wood sold, and were to have satisfaction; on "
   "1 December 1315 Turberville was made keeper of Glamorgan with charge of the castles; Robert de Grendon was made sheriff of the lands the earl had held of the king, and had £10 for his expenses against the Welsh; in 1316 discontent broke out in "
   "east Glamorgan under Llywelyn Bren, ‘a landowner on the left bank of the Taff, within the hill country’; on 9 February "
   "the sheriffs of Gloucester and Somerset were to find men and victuals, and on 13 February Humphrey de Bohun was to "
   "command; on 23 March Bohun was ordered to send Llywelyn Bren, his wife and his sons Gruffudd and Ieuan to the Tower, "
   "where they still were on 17 June 1317; fines were taken, and bail for Lleucu his wife, for Dafydd, Meurig and Rhun ap "
   "Llywelyn, Hywel and Ieuan ap Ifor, Llywelyn ap Madog, Madog Fychan, Goronwy ap Rhys and Rhys Meisgyn, ‘all probably relations or neighbours of Llywelyn Bren’; the Prior of Goldcliff was long in "
   "arrears ‘on account of Llewelyn Bren’s excesses’. The three sisters’ husbands pressed for the division; Eleanor, eldest of the three de Clare heiresses (with Margaret and Elizabeth), married Hugh le "
   "Despenser in 1312 and, after his death, William la Zouche; the lordship of Glamorgan with the castles of Cardiff and "
   "Caerphilly fell to her.",
   "Am benderfyniadau’r brenin yn y materion lleol hyn, ‘mae polisi mwyn a chyfiawn yn nodi’r cyfan’; cwynodd gwŷr Senghennydd fod yr hawliau ar y coed a gawsent dan yr iarll wedi’u cymryd a’r coed wedi’u gwerthu, a chawsant iawn; ar 1 Rhagfyr 1315 gwnaed "
   "Turberville yn geidwad Morgannwg â gofal y cestyll; gwnaed Robert de Grendon yn siryf y tiroedd a ddaliai’r iarll gan y brenin, a chafodd £10 am ei gostau yn erbyn y Cymry; yn 1316 torrodd anfodlonrwydd allan yn nwyrain Morgannwg dan "
   "Lywelyn Bren, ‘tirfeddiannwr ar lan chwith afon Taf, yn y blaenau’; ar 9 Chwefror roedd siryfion Caerloyw a Gwlad yr "
   "Haf i ddarparu gwŷr a bwyd, ac ar 13 Chwefror roedd Humphrey de Bohun i arwain; ar 23 Mawrth gorchmynnwyd Bohun i "
   "anfon Llywelyn Bren, ei wraig a’i feibion Gruffudd ac Ieuan i’r Tŵr, lle’r oeddent o hyd ar 17 Mehefin 1317; codwyd "
   "dirwyon, a mechnïaeth i Leucu ei wraig, i Ddafydd, Meurig a Rhun ap Llywelyn, Hywel ac Ieuan ab Ifor, Llywelyn ap Madog, Madog Fychan, Goronwy ap Rhys a Rhys Meisgyn, ‘perthnasau neu gymdogion i "
   "Lywelyn Bren, mae’n debyg’; bu Prior Allteuryn mewn dyled yn hir ‘oherwydd gormodedd Llywelyn Bren’. "
   "Pwysai gwŷr y tair chwaer am y rhaniad; priododd Eleanor, yr hynaf o dair aeres de Clare (gyda Margaret ac Elizabeth), â Hugh le Despenser yn 1312 ac, wedi ei farw, â William la Zouche; "
   "iddi hi y daeth arglwyddiaeth Morgannwg gyda chestyll Caerdydd a Chaerffili.",
   _AO + "landofmorganbein00clarrich")

_LL = _AO + "historyofwalesfr02lloyuoft"
_LLBY = ("J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911")
_s("cp-lloyd-ifor", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 507–508, 545, 637, 674, 700, 713",
   *_LLBY,
   "The hills of Senghenydd, between the Rhymni and the Taff, were held in 1158 by Ifor ap Meurig, ‘Ifor Bach’, whose wife "
   "Nest was a sister of Rhys ap Gruffudd; ‘no man excelled him in daring and resource’; having a quarrel with Earl "
   "William over his holding, he carried off the earl, the countess and their heir from Cardiff castle to Senghenydd. "
   "Gruffudd of Senghenydd, son of Ifor Bach and nephew of the Lord Rhys, was one of the lords who came with Rhys to "
   "Henry II in 1175; in 1211 Cadwallon ab Ifor Bach of Senghenydd rose and ravaged the lowlands of Glamorgan; Gruffudd ab "
   "Ifor died in 1211 and his son Rhys was lord of Senghenydd, quarrelling with his neighbours in 1242; Rhys was followed "
   "in Senghenydd by his son Gruffudd.",
   "Yn 1158 daliai Ifor ap Meurig, ‘Ifor Bach’, fryniau Senghennydd rhwng afonydd Rhymni a Thaf, a’i wraig Nest yn chwaer i "
   "Rys ap Gruffudd; ‘nid oedd neb a’i curai am feiddgarwch a dyfeisgarwch’; ac yntau mewn cweryl â’r Iarll William am ei "
   "dir, cipiodd yr iarll, yr iarlles a’u hetifedd o gastell Caerdydd i Senghennydd. Roedd Gruffudd o Senghennydd, mab "
   "Ifor Bach a nai i’r Arglwydd Rhys, yn un o’r arglwyddi a ddaeth gyda Rhys at Harri II yn 1175; yn 1211 cododd "
   "Cadwallon ab Ifor Bach o Senghennydd ac anrheithio iseldir Morgannwg; bu farw Gruffudd ab Ifor yn 1211 a’i fab Rhys "
   "oedd arglwydd Senghennydd, a fu mewn cweryl â’i gymdogion yn 1242; dilynwyd Rhys yn Senghennydd gan ei fab Gruffudd.",
   _LL)

_s("cp-lloyd-753", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 742, 748, 752–754", *_LLBY,
   "Llywelyn’s hold on Brecknock brought him into touch with Glamorgan, and in the barons’ wars he had encroached on its borders and won over the lords of the upper Taff; Gruffudd ap Rhys, ‘last of the ruling house of Senghenydd’, was taken prisoner at Cardiff early in 1267, perhaps for "
   "undue favour to Llywelyn, and sent across the sea to Kilkenny; early in 1268 Gilbert began ‘that elaborate fortress "
   "at Caerphilly’ to stand sentinel at the mouth of the Rhymni valley; about then Llywelyn fought the knights of "
   "Glamorgan and a son of the lord of Penmark was slain; in September 1268, after royal commissioners led by the Bishop of Exeter met at Montgomery on the 14th, the two agreed on the 27th at Gwenddwr in Cantref Selyf to put their claims to four Welsh and four English arbiters, and Llywelyn kept Senghenydd north of the Caeach and Miskin north of Pontypridd; in October 1270 (13 October, by one annal) war broke out again and Llywelyn destroyed the castle, ‘the rising towers of which he had watched with so jealous an eye’; next "
   "year Gilbert built again, ‘the last word in the science of fortification’; Llywelyn brought a formidable army and was "
   "about to repeat his exploit when on 2 November 1271 the Bishops of Lichfield and Worcester pledged that the castle "
   "would be held by the crown with no more building; by carelessness or treachery it soon fell back to the earl. His "
   "brother Dafydd was with him at the siege of Caerphilly in November 1271, and Gruffudd ap Gwenwynwyn joined the "
   "campaign. ‘Without Caerphilly, a most potent lord’: as his poet Bleddyn says, his power ran from the Taff to the coasts "
   "of Anglesey.",
   "Daeth gafael Llywelyn ar Frycheiniog ag ef i gyffyrddiad â Morgannwg, ac yn rhyfeloedd y barwniaid roedd wedi ymestyn dros ei ffiniau ac ennill arglwyddi blaenau Taf; cymerwyd Gruffudd ap Rhys, ‘yr olaf o deulu llywodraethol Senghennydd’, yn garcharor yng Nghaerdydd yn gynnar yn 1267, "
   "efallai am ffafrio Llywelyn, a’i anfon dros y môr i Kilkenny; yn gynnar yn 1268 dechreuodd Gilbert ‘y gaer gywrain "
   "honno yng Nghaerffili’ i sefyll yn wyliwr wrth enau cwm Rhymni; tua’r un pryd ymladdodd Llywelyn farchogion Morgannwg "
   "a lladdwyd mab i arglwydd Pen-marc; ym Medi 1268, wedi i gomisiynwyr y brenin dan Esgob Caerwysg gyfarfod yn Nhrefaldwyn ar y 14eg, cytunodd y ddau ar y 27ain yng Ngwenddwr yng Nghantref Selyf i roi eu hawliau gerbron pedwar cyflafareddwr Cymreig a phedwar Seisnig, a chadwodd "
   "Llywelyn Senghennydd i’r gogledd o’r Caeach a Meisgyn i’r gogledd o Bontypridd; ym mis Hydref 1270 (13 Hydref, yn ôl un cronicl) torrodd rhyfel eto "
   "a dinistriodd Llywelyn y castell, ‘y gwyliasai ei dyrau’n codi â llygad mor eiddigus’; y flwyddyn wedyn adeiladodd "
   "Gilbert eto, ‘y gair olaf yng ngwyddor amddiffynfeydd’; daeth Llywelyn â byddin fawr ac roedd ar fin gwneud yr un "
   "gamp eto pan addawodd Esgobion Caerlwytgoed a Chaerwrangon ar 2 Tachwedd 1271 y câi’r castell ei ddal gan y goron heb "
   "ragor o adeiladu; drwy esgeulustod neu frad aeth yn ôl i’r iarll yn fuan. Roedd ei frawd Dafydd gydag ef yng ngwarchae "
   "Caerffili ym mis Tachwedd 1271, ac ymunodd Gruffudd ap Gwenwynwyn â’r ymgyrch. ‘Heb Gaerffili, arglwydd nerthol "
   "iawn’: fel y dywed ei fardd Bleddyn, ymestynnai ei rym o Daf hyd at draethau Môn.",
   _LL)

CITES["cp-brut-1270"] = dict(
    short=("Brut y Tywysogion", "Brut y Tywysogion"), t="Brut y Tywysogion (the year 1270)",
    by=("The Red Book of Hergest text with John Williams ab Ithel’s translation (1860); History of Wales library",
        "Testun Llyfr Coch Hergest gyda chyfieithiad John Williams ab Ithel (1860); llyfrgell History of Wales"),
    note=("1270: ‘That year, in the month of October Llywelyn, son of Gruffudd, possessed himself of the castle of "
          "Caerphili.’",
          "1270: ‘Y flwyddyn honno, ym mis Hydref, y cafodd Llywelyn ap Gruffudd gastell Caerffili.’"),
    url=_HW + "brut-tywysogion-1241-1282", url_cy=_HW_CY + "brut-tywysogion-1241-1282", lang="en")

_MO = _AO + "welshwarsofedwar00morr"
_MOBY = ("J. E. Morris, Clarendon Press, 1901", "J. E. Morris, Clarendon Press, 1901")
_s("cp-morris-1270", "Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I",
   "The Welsh Wars of Edward I, pp. 112–113 and 312–313", *_MOBY,
   "Llywelyn’s invasion of Glamorgan in 1270 was ‘in connexion with the construction of Caerphilly castle’; its rings of "
   "walls and towers ‘argue the greatest skill on the part of the architect; more than that, they argue fear of "
   "Llewelyn’; ‘Llewelyn showed that his power was not to be despised even by an Earl of Gloucester, for on the occasion "
   "of his incursion he refused to retire except on conditions’: Caerphilly was to be held for a time by the Bishops of "
   "Lichfield and Worcester in the king’s name, with a settlement at the ford of Montgomery the next year. Appendix: "
   "‘grim, gigantic … yet a monument of engineering genius’, ‘a square within a square, with an enormous additional "
   "outwork’.",
   "Roedd ymosodiad Llywelyn ar Forgannwg yn 1270 ‘yn gysylltiedig â chodi castell Caerffili’; mae ei gylchoedd o furiau a "
   "thyrau ‘yn dangos y fedr fwyaf yn y pensaer; yn fwy na hynny, yn dangos ofn Llywelyn’; ‘dangosodd Llywelyn nad oedd "
   "hyd yn oed Iarll Caerloyw i ddiystyru ei rym, oherwydd gwrthododd encilio ond ar amodau’: roedd Esgobion Caerlwytgoed "
   "a Chaerwrangon i ddal Caerffili am dro yn enw’r brenin, â setliad wrth ryd Trefaldwyn y flwyddyn wedyn. Atodiad: "
   "‘llym, anferth … ond cofeb i athrylith peirianneg’, ‘sgwâr o fewn sgwâr, gydag allfur ychwanegol enfawr’.",
   _MO)

_s("cp-morris-1294", "Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I",
   "The Welsh Wars of Edward I, pp. 251–252 and 265", *_MOBY,
   "In the rising of 1294 Glamorgan, quiet in all earlier wars, rose under Morgan, ‘whose ancestors had been dispossessed "
   "by the Clares’; he declared he was in arms only against the Earl of Gloucester, not the king; he is said to have "
   "driven the earl completely out of his lands and taken Morlais castle; in June 1295 Edward took Glamorgan into his own "
   "hands and accepted the submission of the men who had risen, against the earl’s wishes.",
   "Yng ngwrthryfel 1294 cododd Morgannwg, a fu’n dawel ym mhob rhyfel cynt, dan Forgan, ‘yr oedd ei hynafiaid wedi’u "
   "difeddiannu gan y Clariaid’; datganodd mai yn erbyn Iarll Caerloyw yn unig yr oedd dan arfau, nid yn erbyn y brenin; "
   "dywedir iddo yrru’r iarll yn llwyr o’i diroedd a chipio castell Morlais; ym Mehefin 1295 cymerodd Edward Forgannwg i’w "
   "law ei hun a derbyn ymostyngiad y gwŷr a gododd, yn groes i ddymuniad yr iarll.",
   _MO)

_s("cp-henry-1272", "Royal Letters of Henry III", "Llythyrau Harri III",
   "Royal and other Historical Letters illustrative of the Reign of Henry III, vol. II (Rolls Series, 1866), pp. 342–344: "
   "Henry III to Llywelyn ap Gruffudd, 22 February 1272",
   "ed. W. W. Shirley", "gol. W. W. Shirley",
   "Henry writes to ‘his beloved and faithful Llywelyn son of Gruffudd, prince of Wales’: the Bishops of Coventry and "
   "Lichfield and of Worcester had been sent to take the castle of Caerphilly into the king’s hand, and ‘at the time when "
   "you were at the siege of the same castle’ they made a truce with Llywelyn until the fortnight after Midsummer, the "
   "castle to stay in the king’s hand and the bishops’ keeping, unchanged in walls, ditches and defences; the earl "
   "answered that the bishops could not make such a truce without him, and that he had never meant to give the castle up "
   "into Llywelyn’s hand; the king summons Llywelyn, in person or by envoys, to the ford of Montgomery at the fortnight "
   "after Easter for full justice between him and the earl.",
   "Mae Harri’n ysgrifennu at ‘ei annwyl a’i ffyddlon Lywelyn fab Gruffudd, tywysog Cymru’: anfonwyd Esgobion Coventry a "
   "Chaerlwytgoed a Chaerwrangon i gymryd castell Caerffili i law’r brenin, ac ‘ar yr adeg yr oeddech yng ngwarchae’r "
   "castell hwnnw’ gwnaethant gadoediad â Llywelyn hyd bythefnos wedi Gŵyl Ifan, y castell i aros yn llaw’r brenin ac yng "
   "ngofal yr esgobion, heb newid yn ei furiau, ei ffosydd a’i amddiffynfeydd; atebodd yr iarll na allai’r esgobion wneud "
   "cadoediad o’r fath hebddo, ac na fwriadodd erioed ildio’r castell i law Llywelyn; mae’r brenin yn galw Llywelyn, yn "
   "bersonol neu drwy ei negeswyr, i ryd Trefaldwyn bythefnos wedi’r Pasg i gael cyfiawnder llawn rhyngddo a’r iarll.",
   _AO + "royalandotherhi00shirgoog")

_CHRON = _AO + "chronicles-of-the-reigns-of-edward-i-ii"
_s("cp-vita", "Vita Edwardi Secundi", "Vita Edwardi Secundi",
   "Vita Edwardi Secundi, by a monk of Malmesbury, in Chronicles of the Reigns of Edward I and Edward II, vol. II (Rolls "
   "Series, 1883), pp. 215–218 (Latin)",
   "ed. William Stubbs", "gol. William Stubbs",
   "Payn de Turberville took charge of Glamorgan and began to replace the old officers, so that Llywelyn Bren, ‘a great "
   "man and powerful in his own parts’, who had held high office under the Earl of Gloucester, could not speak peaceably "
   "with him, and said before many: ‘The day will come when I will make Payn’s pride cease.’ Accused before the king, he "
   "came to court; the king spurned him, swore he would die if the charge were proved, and ordered him to Lincoln; he went "
   "home secretly. One day, while the keeper of Caerphilly held his court outside the castle, Llywelyn came with his sons "
   "and followers, carried off the constable, killed some officers, attacked the castle but could not enter for the "
   "defenders, and burned the whole of the outer ward (ulteriorem custodiam totam incendit); he had about ten thousand "
   "Welshmen, who took their oxen, cows and goods to the caves of the hills and the hiding places of the woods. The king "
   "said, ‘Go quickly … lest all Wales rise against us’, and sent the Earl of Hereford, both Roger Mortimers, William de "
   "Montacute, John Giffard and Henry of Lancaster; the earl took the lead because his land of Brecon bordered Glamorgan, and, in the poet’s words, ‘it is your affair when your neighbour’s wall is burning’. Llywelyn offered to yield if he kept life, limb, lands and goods, and "
   "offered a great sum of silver; the earl would take him only without terms. Then he said to his men: ‘It is not safe to "
   "fight the English; I gave cause to this business; I will give myself up for the whole people, for it is better that "
   "one man die than that the whole nation be exiled or put to the sword.’ He came down from the hills and gave himself "
   "up, and the earl sent him to the king to await mercy or law; the parliament at Lincoln dealt with few matters ‘because of the war of Llywelyn Bren’.",
   "Cymerodd Payn de Turberville ofal Morgannwg a dechrau disodli’r hen swyddogion, fel na allai Llywelyn Bren, ‘gŵr mawr "
   "a nerthol yn ei barthau ei hun’, a ddaliasai swydd fawr dan Iarll Caerloyw, siarad yn heddychlon ag ef, a dywedodd "
   "gerbron llawer: ‘Fe ddaw dydd y gwnaf i falchder Payn beidio.’ Wedi’i gyhuddo gerbron y brenin, daeth i’r llys; "
   "diystyrodd y brenin ef, tyngodd y byddai farw pe profid y cyhuddiad, a’i orchymyn i Lincoln; aeth adref yn ddirgel. Un "
   "diwrnod, tra cynhaliai ceidwad Caerffili ei lys y tu allan i’r castell, daeth Llywelyn gyda’i feibion a’i ddilynwyr, "
   "cipio’r cwnstabl, lladd rhai swyddogion, ymosod ar y castell ond methu mynd i mewn o achos yr amddiffynwyr, a llosgi’r "
   "ward allanol i gyd (ulteriorem custodiam totam incendit); roedd ganddo tua deng mil o Gymry, a aeth â’u hychen, eu "
   "gwartheg a’u heiddo i ogofâu’r bryniau a chuddfannau’r coed. Meddai’r brenin, ‘Ewch yn gyflym … rhag i Gymru gyfan "
   "godi yn ein herbyn’, ac anfon Iarll Henffordd, y ddau Roger Mortimer, William de Montacute, John Giffard a Harri o "
   "Gaerhirfryn; arweiniodd yr iarll am fod ei dir ym Mrycheiniog yn ffinio â Morgannwg, ac, yng ngeiriau’r bardd, ‘mae’n fater i ti pan fo mur dy gymydog ar dân’. Cynigiodd Llywelyn ildio pe cadwai ei fywyd, ei aelodau, ei diroedd a’i eiddo, a chynigiodd swm mawr o "
   "arian; mynnai’r iarll ei gael heb amodau. Yna meddai wrth ei wŷr: ‘Nid yw’n ddiogel ymladd â’r Saeson; myfi a roddodd "
   "achos i’r helynt; rhoddaf fy hun i fyny dros yr holl bobl, oherwydd gwell yw i un farw nag i’r genedl gyfan gael ei "
   "halltudio neu ei rhoi i’r cleddyf.’ Daeth i lawr o’r bryniau ac ildio, ac anfonodd yr iarll ef at y brenin i ddisgwyl trugaredd neu gyfraith; ychydig o faterion a drafododd senedd Lincoln "
   "‘oherwydd rhyfel Llywelyn Bren’.",
   _CHRON)

_s("cp-gesta-1321", "Gesta Edwardi de Carnarvan", "Gesta Edwardi de Carnarvan",
   "Gesta Edwardi de Carnarvan, by a canon of Bridlington, in Chronicles of the Reigns of Edward I and Edward II, vol. II "
   "(Rolls Series, 1883), pp. 67–68 (Latin): the charges against the Despensers, 1321",
   "ed. William Stubbs", "gol. William Stubbs",
   "Among the charges against the two Despensers in 1321: the Earl of Hereford and Roger Mortimer of Wigmore had been sent "
   "against Llywelyn Bren while Glamorgan was in the king’s hands; Llywelyn gave himself up to them and to the king’s "
   "grace, and they, promising him grace, handed him to the king, who received him on the same terms; yet the Despensers, "
   "father and son, ‘drawing royal power to themselves’, took him to Cardiff after Hugh had been given his share of the "
   "lands, and there, where they had no lawful jurisdiction, had him drawn, hanged, beheaded and quartered, to the "
   "disinheritance of the king and the crown and the reproach of those lords.",
   "Ymhlith y cyhuddiadau yn erbyn y ddau Despenser yn 1321: anfonwyd Iarll Henffordd a Roger Mortimer o Wigmore yn erbyn "
   "Llywelyn Bren tra oedd Morgannwg yn llaw’r brenin; rhoddodd Llywelyn ei hun i fyny iddynt ac i ras y brenin, a hwythau, "
   "gan addo gras iddo, a’i rhoddodd i’r brenin, a’i derbyniodd ar yr un telerau; ac eto aeth y Despenseriaid, tad a mab, "
   "‘gan dynnu grym brenhinol atynt eu hunain’, ag ef i Gaerdydd wedi i Hugh gael ei gyfran o’r tiroedd, ac yno, lle nad "
   "oedd ganddynt awdurdod cyfreithlon, peri ei lusgo, ei grogi, ei dorri’n ben a’i chwarteru, er difeddiannu’r brenin a’r "
   "goron ac er cywilydd i’r arglwyddi hynny.",
   _CHRON)

_s("cp-cpr-1316", "Calendar of Patent Rolls, 1313–1317", "Calendar of Patent Rolls, 1313–1317",
   "Calendar of the Patent Rolls, Edward II, vol. II, 1313–1317 (1898), pp. 432–433 and later entries",
   "Public Record Office", "Swyddfa’r Cofnodion Cyhoeddus",
   "February 1316: Hugh de Audley and William de Montacute to command men-at-arms against ‘Llewellyn ap Rees (Lewelin "
   "Bren), a Welshman of the land of Morganno’; 11 February, at Lincoln: Humphrey de Bohun, Earl of Hereford, made captain "
   "of the forces against Llywelyn Bren; men of South and West Wales who offered to serve against him at their own cost "
   "until Easter; Payn Turberville, constable of Cardiff, to hand the castle to John Giffard; 1,000 foot to be raised in "
   "the Forest of Dean; Rhys ap Gruffudd to raise men in Cardigan, Carmarthen, Cantref Mawr, Emlyn and Builth. 26 March: "
   "William de Montacute, Henry de Pembridge and Robert de Grendon named to inquire, since Llywelyn Bren and his fellows ‘have now surrendered themselves to the king’s peace and will’, an inquiry, on the "
   "oath of English and Welsh alike, into who had helped them. Later: John Odyn, burgess of Cardiff, held in Cardiff gaol on "
   "a charge of supplying corn, wine and victuals to Llywelyn Bren; men who had risen with him received into the king’s "
   "peace; Ieuan Goch ap Ieuan given back his goods; Rhys ap Goronwy, freed on bail, to hold his lands in peace. At the parliament of Lincoln a "
   "grant was made upon the petition of men of West and South Wales for the removal of grievances by the king’s "
   "ministers, touching amobr, the seizure of free men’s goods, blodwyte and suits between Welshman and Welshman.",
   "Chwefror 1316: Hugh de Audley a William de Montacute i arwain gwŷr arfog yn erbyn ‘Llewellyn ap Rees (Lewelin Bren), "
   "Cymro o wlad Morgannwg’; 11 Chwefror, yn Lincoln: gwnaed Humphrey de Bohun, Iarll Henffordd, yn gapten y lluoedd yn "
   "erbyn Llywelyn Bren; gwŷr De a Gorllewin Cymru a gynigiodd wasanaethu yn ei erbyn ar eu cost eu hunain hyd y Pasg; "
   "Payn Turberville, cwnstabl Caerdydd, i roi’r castell i John Giffard; 1,000 o wŷr traed i’w codi yn Fforest y Ddena; "
   "Rhys ap Gruffudd i godi gwŷr yng Ngheredigion, Caerfyrddin, y Cantref Mawr, Emlyn a Buellt. 26 Mawrth: enwi William de Montacute, Henry de Pembridge a Robert de Grendon i holi, gan fod "
   "Llywelyn Bren a’i gymdeithion ‘yn awr wedi ildio i heddwch ac ewyllys y brenin’, ymholiad, ar lw Saeson a Chymry fel "
   "ei gilydd, i bwy a’u cynorthwyodd. Wedyn: John Odyn, bwrdais o Gaerdydd, yng ngharchar Caerdydd ar gyhuddiad o roi "
   "ŷd, gwin a bwyd i Lywelyn Bren; derbyn gwŷr a gododd gydag ef i heddwch y brenin; rhoi ei eiddo’n ôl i Ieuan Goch ap "
   "Ieuan; Rhys ap Goronwy, a ryddhawyd ar fechnïaeth, i ddal ei diroedd mewn heddwch. Yn senedd Lincoln gwnaed grant ar ddeiseb gwŷr Gorllewin a De "
   "Cymru i ddileu camweddau swyddogion y brenin, ynghylch amobr, cipio eiddo gwŷr rhydd, blodwyte ac achosion rhwng "
   "Cymro a Chymro.",
   _AO + "calendarofpatent02grea_0")

_s("cp-cpr-1326", "Calendar of Patent Rolls, 1324–1327", "Calendar of Patent Rolls, 1324–1327",
   "Calendar of the Patent Rolls, Edward II, vol. V, 1324–1327 (1904), pp. 333–337 and 341",
   "Public Record Office", "Swyddfa’r Cofnodion Cyhoeddus",
   "The king’s letters in his flight of 1326 are dated at Gloucester (11 October), Tintern (14 October), Chepstow (20 "
   "October), Cardiff (27–28 October), Caerphilly (29 October to 2 November), Margam (4 November) and Neath (5–10 November). "
   "From Cardiff and Caerphilly Welshmen were named to raise the people of Machen and Gwynllŵg, Senghenydd, Usk, Miskin, "
   "Glyn Rhondda and other lands ‘against the invaders’, and Rhys ap Gruffudd the forces of Pembroke; men were pardoned "
   "on condition that they go to the castle of Caerphilly and stay there at the king’s wages in its defence; merchants of "
   "Glamorgan were ordered to bring corn, bread, ale, meat and fish ‘to the castle of Kerfilly, where the king is staying’; "
   "the abbot of Neath and Rhys ap Gruffudd were among those sent to Queen Isabella. 1 December 1326, at Ledbury, by the "
   "queen and the king’s son: Roger de Chaundos made keeper of Glamorgan, ‘to cause the siege of the castle of Kerfily, "
   "which still holds out against him, to be diligently kept up’. In the same days at Caerphilly and Neath: David ap Meurig, Hywel Sais and Gruffudd ap Ieuan were given the keeping of Llantrisant castle; Adam le Walsh was to choose 400 footmen in Glamorgan and lead them to Cardiff; men were set to guard the coast between Taff and Tawe; Roger Graunt, constable of Cardiff, was told to give that castle up to no one without the word of the king or Hugh le Despenser, the king’s nephew, lord of Glamorgan; among those pardoned on condition of defending Caerphilly was John Cole of Licham. On St Cecilia’s day (22 November) William la Zouche and two other knights brought to Queen Isabella, in the Bishop of Hereford’s palace, four bags of Chancery rolls taken in Swansea castle.",
   "Dyddiwyd llythyrau’r brenin ar ei ffoad yn 1326 yng Nghaerloyw (11 Hydref), Tyndyrn (14 Hydref), Cas-gwent (20 Hydref), "
   "Caerdydd (27–28 Hydref), Caerffili (29 Hydref hyd 2 Tachwedd), Margam (4 Tachwedd) a Chastell-nedd (5–10 Tachwedd). O "
   "Gaerdydd a Chaerffili enwyd Cymry i godi pobl Machen a Gwynllŵg, Senghennydd, Brynbuga, Meisgyn, Glynrhondda a "
   "thiroedd eraill ‘yn erbyn y goresgynwyr’, a Rhys ap Gruffudd i godi lluoedd Penfro; cafodd gwŷr bardwn ar yr amod eu "
   "bod yn mynd i gastell Caerffili ac aros yno ar gyflog y brenin i’w amddiffyn; gorchmynnwyd marsiandwyr Morgannwg i "
   "ddod ag ŷd, bara, cwrw, cig a physgod ‘i gastell Kerfilly, lle mae’r brenin yn aros’; roedd abad Castell-nedd a Rhys "
   "ap Gruffudd ymhlith y rhai a anfonwyd at y Frenhines Isabella. 1 Rhagfyr 1326, yn Ledbury, gan y frenhines a mab y "
   "brenin: gwnaed Roger de Chaundos yn geidwad Morgannwg, ‘i beri bod gwarchae castell Kerfily, sy’n dal allan yn ei "
   "erbyn o hyd, yn cael ei gadw’n ddyfal’. Yn yr un dyddiau yng Nghaerffili a Chastell-nedd: rhoddwyd castell Llantrisant yng ngofal Dafydd ap Meurig, Hywel Sais a Gruffudd ap Ieuan; roedd Adam le Walsh i ddewis 400 o wŷr traed ym Morgannwg a’u harwain i Gaerdydd; gosodwyd gwŷr i warchod yr arfordir rhwng Taf a Thawe; dywedwyd wrth Roger Graunt, cwnstabl Caerdydd, am beidio ag ildio’r castell hwnnw i neb heb air y brenin neu Hugh le Despenser, nai’r brenin, arglwydd Morgannwg; ymhlith y rhai a gafodd bardwn ar yr amod eu bod yn amddiffyn Caerffili roedd John Cole o Licham. Ar ddydd Gŵyl Cecilia (22 Tachwedd) daeth William la Zouche a dau farchog arall â phedair cod o roliau’r Siawnsri, a gymerwyd yng nghastell Abertawe, at y Frenhines Isabella ym mhalas Esgob Henffordd.",
   _AO + "calendarofpatent05grea")

_s("cp-cpr-1327", "Calendar of Patent Rolls, 1327–1330", "Calendar of Patent Rolls, 1327–1330",
   "Calendar of the Patent Rolls, Edward III, vol. I, 1327–1330 (1891), pp. 10–20, 37, 341, 360–361 and 375",
   "Public Record Office", "Swyddfa’r Cofnodion Cyhoeddus",
   "February 1327: William la Zouche of Ashby appointed, with Roger, Bishop of Coventry and Lichfield, and John de "
   "Langton, king’s clerk, to take into the king’s hands the castle of Caerphilly and keep it with all the goods in it, and John de Felton was ordered to deliver it to them with all the arms, victuals and goods in it; "
   "pardons to John de Felton, knight, to John Cole, Thomas Lovel, knight, William de Chisenhal and others ‘for holding "
   "Kaerfilly Castle against the king and queen Isabella’; on 20 March a further pardon to Felton with the return of any "
   "of his lands taken for that trespass; a pardon of 30 June 1327 to John de Bergholte for the same. Early in 1329 Roger Mortimer, Earl of March, justice of Wales, was ordered to provide for the safety of Caerphilly castle, ‘now besieged by William la Zousche of Mortimer’, and later to raise the siege; John de Gynes was to bring that William to the king ‘with Eleanor la Despenser, the king’s kinswoman, who is in his company’.",
   "Chwefror 1327: penodi William la Zouche o Ashby, gyda Roger, Esgob Coventry a Chaerlwytgoed, a John de Langton, clerc "
   "y brenin, i gymryd castell Caerffili i law’r brenin a’i gadw gyda’r holl eiddo ynddo, a gorchmynnwyd John de Felton i’w drosglwyddo iddynt gyda’r holl arfau, bwydydd ac eiddo ynddo; pardwn i John de Felton, "
   "marchog, i John Cole, Thomas Lovel, marchog, William de Chisenhal ac eraill ‘am ddal Castell Kaerfilly yn erbyn y "
   "brenin a’r frenhines Isabella’; ar 20 Mawrth pardwn arall i Felton gan roi’n ôl unrhyw dir a gymerwyd am y trosedd "
   "hwnnw; pardwn ar 30 Mehefin 1327 i John de Bergholte am yr un peth. Yn gynnar yn 1329 gorchmynnwyd Roger Mortimer, Iarll y Mers, ustus Cymru, i ofalu am ddiogelwch castell Caerffili, ‘sydd yn awr dan warchae gan William la Zousche o Mortimer’, ac wedyn i godi’r gwarchae; roedd John de Gynes i ddod â’r William hwnnw at y brenin ‘gydag Eleanor la Despenser, perthynas i’r brenin, sydd yn ei gwmni’.",
   _AO + "calendarofpate01grea")

_s("cp-ccr-1327", "Calendar of Close Rolls, 1327–1330", "Calendar of Close Rolls, 1327–1330",
   "Calendar of the Close Rolls, Edward III, vol. I, 1327–1330 (1896)", "Public Record Office", "Swyddfa’r Cofnodion Cyhoeddus",
   "The treasurer and barons of the exchequer are to account with John de Langton, king’s clerk, ‘whom the king lately "
   "sent to Kaerfilly castle to receive his treasure and other things therein’; Langton is ordered to pay Thomas de "
   "Berkeley, ‘out of the king’s money lately found in Kaerfilli castle’, £500 towards the expenses of the late king.",
   "Mae trysorydd a barwniaid y siecr i gyfrif â John de Langton, clerc y brenin, ‘a anfonodd y brenin yn ddiweddar i "
   "gastell Kaerfilly i dderbyn ei drysor a phethau eraill yno’; gorchmynnir Langton i dalu i Thomas de Berkeley, ‘o "
   "arian y brenin a gafwyd yn ddiweddar yng nghastell Kaerfilli’, £500 tuag at gostau’r diweddar frenin.",
   _AO + "calendarofclose01grea")

_s("cp-lewis", "Lewis, Topographical Dictionary of Wales", "Lewis, Topographical Dictionary of Wales",
   "A Topographical Dictionary of Wales, vol. I (1834): Caerphilly", "Samuel Lewis, S. Lewis & Co., 1834",
   "Samuel Lewis, S. Lewis & Co., 1834",
   "Quotes the chronicle ‘of Caradoc of Llancarvan’: ‘in the year 831, the Saxons of Mercia came unexpectedly in the "
   "night, and burnt the monastery of Senghenydd, which stood on a spot where there is now a castle’. Llywelyn Bren, ‘a "
   "descendant of the native lords of Senghenydd’, ‘is said to have mustered a force of ten thousand men’ and attacked "
   "Caerphilly, ‘of which his ancestors had been dispossessed by the Normans’. In 1326 the king, with the younger Despenser, came to Caerphilly "
   "and issued commissions dated 29 October calling his tenants to arms, then went on to Neath; the queen’s forces "
   "pressed the siege with great vigour and made a breach in the walls; he thought the damage of this siege was probably never repaired, Cardiff being the chief residence. Lewis tells a story that a furnace for melting iron under one tower burst when water was poured in, "
   "leaving the tower more than eleven feet out of true, and gives the much-copied list of the stores found in the castle "
   "(2,000 fat oxen, 12,000 cows, 30,000 sheep, 200 tons of French wine …), which he says ‘altogether surpasses belief’. "
   "He writes that in 1400 Owain Glyndŵr gained possession of the castle and garrisoned it for some time. He also says that Despenser greatly enlarged the castle and strengthened it at great expense, and repeats a tale that the younger Despenser rallied the garrison and won terms that kept the castle for his son, though ‘it is difficult to reconcile the contradictory accounts of this siege’.",
   "Mae’n dyfynnu cronicl ‘Caradog o Lancarfan’: ‘yn y flwyddyn 831 daeth Saeson Mersia yn ddirybudd liw nos a llosgi "
   "mynachlog Senghennydd, a safai lle mae castell yn awr’. ‘Dywedir’ i Lywelyn Bren, ‘un o ddisgynyddion arglwyddi brodorol Senghennydd’, gasglu llu o ddeng mil o wŷr ac ymosod ar Gaerffili, ‘y difeddiannwyd ei hynafiaid ohono gan y Normaniaid’. Yn "
   "1326 daeth y brenin, gyda’r Despenser ieuengaf, i Gaerffili a chyhoeddi comisiynau dyddiedig 29 Hydref yn galw ei "
   "ddeiliaid i’r gad, cyn mynd ymlaen i Gastell-nedd; pwysodd lluoedd y frenhines ar y gwarchae yn egnïol a gwneud bwlch yn y muriau; tybiai na thrwsiwyd difrod y gwarchae hwn fwy na thebyg, gan mai Caerdydd oedd y prif breswylfod. Mae Lewis yn adrodd "
   "stori fod ffwrnais i doddi haearn dan un tŵr wedi ffrwydro pan dywalltwyd dŵr iddi, gan adael y tŵr dros un droedfedd "
   "ar ddeg allan o’i le, ac yn rhoi’r rhestr a gopïwyd yn aml o’r stôr a gafwyd yn y castell (2,000 o ychen tew, 12,000 o "
   "wartheg, 30,000 o ddefaid, 200 tunnell o win Ffrainc …), sydd, meddai, ‘y tu hwnt i bob coel’. Mae’n ysgrifennu i "
   "Owain Glyndŵr feddiannu’r castell yn 1400 a chadw gwarchodlu ynddo am beth amser. Dywed hefyd i Despenser helaethu’r castell yn fawr a’i gryfhau ar gost fawr, ac mae’n ailadrodd stori i’r Despenser ieuengaf ralïo’r gwarchodlu ac ennill telerau a gadwodd y castell i’w fab, er ei bod ‘yn anodd cysoni adroddiadau croes y gwarchae hwn’.",
   _AO + "topographicaldic11lewi")

CITES["cp-enwogion-edwards"] = dict(
    short=("Enwogion Cymru, 1852", "Enwogion Cymru, 1852"),
    t="Robert Williams, A Biographical Dictionary of Eminent Welshmen (Enwogion Cymru), 1852: Edwards, William",
    by=("History of Wales library", "Llyfrgell History of Wales"),
    note=("William Edwards (1719–1789), builder of the bridge over the Taff, lived near ‘Caerphili castle’ and ‘constantly "
          "visited that noble ruin, to study the principles of its excellent masonry’; his way of dressing stones ‘was "
          "exactly that of the old castle masons’.",
          "Roedd William Edwards (1719–1789), adeiladydd y bont dros afon Taf, yn byw ger ‘castell Caerphili’ ac ‘yn ymweld "
          "yn gyson â’r adfail urddasol hwnnw i astudio egwyddorion ei waith maen rhagorol’; roedd ei ffordd o naddu cerrig "
          "‘yn union fel eiddo hen seiri’r castell’."),
    url=_HW + "enwogion-cymru-part-8", url_cy=_HW_CY + "enwogion-cymru-part-8", lang="en")


LONG["caerffili"] = dict(
    en=[
        "Castell Caerffili lies in a wide, green bowl among the hills north of Cardiff, mirrored in its own lakes. It is the largest castle in Wales, and in all Britain only Windsor covers more ground. It was raised in a hurry from 1268 for one reason: fear of a Welsh prince, Llywelyn ap Gruffudd. This is its story, from the Roman fort that stood here first to the day the Welsh lord Llywelyn Bren brought his men to its gates, and on to the restored castle we can walk through today.[[cite:cp-cadw-visit,g09-cadw-caerphilly-visit]]",
        "|| Begun | 1268, by Gilbert de Clare, lord of Glamorgan[[cite:cp-cadw-lb,cp-lloyd-753]]",
        "|| Built against | Llywelyn ap Gruffudd, Prince of Wales[[cite:cp-cadw-visit]]",
        "|| Size | About 30 acres with its lakes and outworks[[cite:cp-cadw-visit,cp-clark-mma]]",
        "|| Attacked or besieged | 1270 and 1271 by Llywelyn ap Gruffudd; 1316 by Llywelyn Bren; 1326–1327 by Queen Isabella’s forces[[cite:cp-brut-1270,cp-lloyd-753,cp-vita,cp-cpr-1326]]",
        "|| Leaning tower | About 10 degrees out of true[[cite:cp-cadw-lb]]",
        "## Before the castle",
        "The spot was chosen long before the castle. The Romans built an auxiliary fort here as early as AD 75, and the Roman road from Brecon over Gelligaer Common ran down through Caerffili to Cardiff.[[cite:lp-caerffili-coflein,vl-gelligaer-hlc]] The name itself is taken to mean the caer, the fort, of Ffili. By tradition Cenydd founded a school of learning here and left it to his son Ffili, who built a wall around it.[[cite:g09-morgan-handbook]]",
        "Samuel Lewis, writing in 1834, quoted an old chronicle that told how in the year 831 the Saxons of Mercia came by night and burned the monastery of Senghennydd, ‘which stood on a spot where there is now a castle’.[[cite:cp-lewis]] The church and its learning were here before the stones of the great castle.",
        "## Senghennydd and its Welsh lords",
        "The castle stands in Senghennydd, the hill country between the Rhymni and the Taff. For more than a century after the Normans came to Glamorgan, these hills were still ruled by Welsh lords. The greatest of them was Ifor ap Meurig, called Ifor Bach for his short height. His wife Nest was a sister of Rhys ap Gruffudd, the Lord Rhys of Deheubarth, and in J. E. Lloyd’s words ‘no man excelled him in daring and resource’.[[cite:cp-lloyd-ifor]]",
        "In 1158 Ifor had a quarrel with his overlord, William, Earl of Gloucester, over his land. He climbed the high walls of Cardiff castle at dead of night, though a hundred and twenty men-at-arms guarded it, and carried off the earl, the countess and their son into the woods. He let them go only when all that had been taken from him was given back.[[cite:g08-gerald-cardiff,cp-lloyd-ifor]]",
        "His family held Senghennydd after him. His son Gruffudd, a nephew of the Lord Rhys, was one of the lords who went with Rhys to meet Henry II in 1175. Another son, Cadwallon, rose in 1211 and carried the war into the lowlands of Glamorgan. Gruffudd’s son Rhys was lord of Senghennydd in the 1240s, and after him came his son, Gruffudd ap Rhys.[[cite:cp-lloyd-ifor]]",
        "Gruffudd ap Rhys was the last of his house to rule. Early in 1267 he was seized at Cardiff, perhaps for favouring Llywelyn ap Gruffudd, and sent across the sea to Kilkenny in Ireland. The lords of Glamorgan took the uplands of Senghennydd, and the next year they began to build Caerffili there.[[cite:cp-lloyd-753,lp-caerffili-coflein]]",
        "## Built against Llywelyn",
        "By then Llywelyn ap Gruffudd ruled most of Wales as its prince. His power reached down the valleys to the edge of Glamorgan, and the Welsh of the hills looked to him. The Norman lords of the vale knew that his men could come down from Brecon and burst into Gwent ‘across the unguarded pass of Senghenydd’.[[cite:cp-clark-mma,cp-lom-130]]",
        "Gilbert de Clare, Earl of Gloucester and lord of Glamorgan, set out to close that pass. Early in 1268 he began a fortress to stand guard at the mouth of the Rhymni valley, about six miles from Cardiff, on the road the Welsh took into Gwent.[[cite:cp-lloyd-753,cp-lom-130]] Cadw puts it plainly: Llywelyn ‘didn’t build Caerphilly Castle’, but ‘he was certainly its inspiration’.[[cite:cp-cadw-visit]]",
        "Caerffili was the heart of a whole chain of new works. Gilbert also built the small but strong Castell Coch to guard the lowest pass of the Taff, a round tower at Whitchurch on the plain below it, and, a few years later, Morlais near the head of the Taff. Clark found that much of Caerffili shows signs of having been built in haste.[[cite:cp-lom-130]] In September 1268 the earl and the prince agreed to put their quarrel to arbitration, and meanwhile Llywelyn kept Senghennydd north of the Caeach and Meisgyn north of Pontypridd.[[cite:cp-lloyd-753]]",
        "Llywelyn did not stand by and watch it rise. In October 1270, Brut y Tywysogion says, ‘Llywelyn, son of Gruffudd, possessed himself of the castle of Caerphili’, and he pulled down the new works.[[cite:cp-brut-1270,cp-lloyd-753]] When the earl built again in 1271, the prince came back with a great army, and the earl kept his castle only because the king sent two bishops to take it into royal hands. As Cadw says, he twice tried to knock it down before it was finished.[[cite:cp-lloyd-753,cp-henry-1272,cp-cadw-visit]] That story has its own page.",
        "## Rings of stone and water",
        "What Gilbert built was something new in Britain. Caerffili is the earliest concentric castle in the island: a castle inside a castle. At its heart is a walled inner court with tall round towers at each corner and great twin-towered gatehouses to east and west. Around it runs a lower ring of walls, set within the lakes.[[cite:lp-caerffili-coflein,cp-cadw-lb]] Morris called it ‘a square within a square, with an enormous additional outwork’.[[cite:cp-morris-1270]]",
        "Then came the water. Two streams, the Nant Gledyr and the Nant yr Aber, were dammed, and the marshy ground around the castle became lakes. The southern lake alone covered about thirteen acres.[[cite:cp-cadw-lb,cp-clark-mma]] To the west an island outwork guarded the approach, and to the east a long front of dams, towers and buttresses, about 250 yards long and up to sixty feet high, held the lakes back and faced the town.[[cite:cp-clark-mma,lp-caerffili-coflein]]",
        "The strongest part of all was the inner east gatehouse, three storeys high between its round towers, and its upper rooms were most likely the home of the earl’s constable.[[cite:cp-cadw-lb]] The name of the master who planned it all is lost, but G. T. Clark, who studied every wall, wrote that its real merit lay in ‘the great military skill exhibited in its design’. Morris added that its rings of walls ‘argue fear of Llewelyn’.[[cite:cp-clark-mma,cp-morris-1270]]",
        "When war broke out between Llywelyn and Edward I in 1276–1277, the south and west sides were made stronger still, and a large kitchen block closed the south side of the middle court. The great eastern works were finished before Llywelyn fell in 1282.[[cite:cp-cadw-lb]] Cadw calls its plan the precursor of the great Edwardian castles of north Wales, and Clark saw the same plan of walls within walls at Harlech and Beaumaris.[[cite:cp-cadw-lb,cp-clark-mma]]",
        "## After the princes",
        "When Llywelyn was killed in 1282, Caerffili was no longer in the front line, but it stayed the centre of the de Clares’ rule in the hills. The frontline fortress became a palatial home, with a hunting park and a new lake to the north.[[cite:cp-cadw-lb,cp-cadw-visit]] The hills of Senghennydd beyond became the lords’ park and hunting ground.[[cite:cp-cadw-visit]]",
        "The Welsh of Glamorgan had not forgotten whose land it was. In the great rising of 1294–1295 the men of Glamorgan rose under Morgan, whose forefathers had been put out of their lands by the de Clares. He said that he was in arms against the earl, not the king, and he is said to have driven the earl out of his lands.[[cite:cp-morris-1294]] Half of the town of Caerffili was burnt, though the castle itself was not harmed.[[cite:cp-cadw-lb]]",
        "## Llywelyn Bren, 1316",
        "The castle’s most famous Welsh attack came in 1316. Gilbert’s son, the young earl, was killed at Bannockburn in 1314, and the king’s keeper Payn de Turberville ruled Glamorgan harshly in a year of famine. Llywelyn Bren, lord in Senghennydd and great-grandson of Ifor Bach, rose against him.[[cite:pg-bren-dwb,g19-cardiffcastle-bren]] On 28 January 1316 he laid siege to Caerffili. His men seized the constable while he held court outside the walls and burned the outer ward.[[cite:g19-cardiffcastle-bren,cp-vita]]",
        "The castle held. Cadw’s record says the damage was slight, mostly to the south gatehouse, though the town and its mills were destroyed.[[cite:cp-cadw-lb]] When the armies of the March closed in, Llywelyn gave himself up to save his men. He has a page of his own, and so does his rising.[[cite:cp-vita,g31-coflein-ystradfellte]]",
        "## Despenser’s great hall",
        "The de Clare lands were later shared among the young earl’s three sisters, and Glamorgan, with the castles of Cardiff and Caerffili, went to the eldest, Eleanor, and her husband Hugh Despenser the Younger, the favourite of Edward II.[[cite:cp-lom-157]] It was Despenser who had Llywelyn Bren put to death at Cardiff, and the deed was one of the charges the barons brought against him in 1321.[[cite:cp-gesta-1321]]",
        "Despenser rebuilt the great hall in 1320 to hold lavish feasts, using two of the king’s leading craftsmen, William de Hurley and Thomas de la Botaille. Its tall windows are framed in ball-flower carving, and the old roof corbels still end in three carved heads, thought to be the king and his courtiers.[[cite:cp-cadw-lb]]",
        "## The king who fled",
        "In the autumn of 1326 Queen Isabella and Roger Mortimer rose against the king. Edward II and Despenser fled west, and from 29 October to 2 November the king’s letters were dated at Caerffili, calling on the Welsh of Glamorgan and Gwent to rise for him.[[cite:cp-cadw-lb,cp-cpr-1326]] Clark noted that this ‘falling sovereign’ is the one king certainly known to have stayed here.[[cite:cp-clark-mma]]",
        "The king and Despenser went on to Neath and were taken near Llantrisant, but the garrison of Caerffili held out into 1327, with the king’s treasure inside its walls. That siege has its own page too.[[cite:cp-cadw-lb,cp-cpr-1326,cp-ccr-1327]]",
        "## Ruin",
        "Afterwards Glamorgan went back to Eleanor de Clare, and the lords lived at Cardiff. By the middle of the fourteenth century Caerffili was little used, though it was still kept up, and in 1428–1429 its main outer gatehouse was repaired.[[cite:cp-cadw-lb,cp-clark-mma]] Lewis wrote that Owain Glyndŵr’s men held the castle for a time in his rising.[[cite:cp-lewis]]",
        "From the reign of Henry VII the castle fell into ruin. John Leland saw it in 1539 and found ‘ruinus waulles of a wonderful thiknes’, with a single tower kept up as a prison.[[cite:cp-cadw-lb]] Late in the sixteenth century Thomas Lewis of the Van leased it and took its dressed stone for his house nearby.[[cite:cp-cadw-lb,g72-coflein-van]] Clark, who found carved stones from the castle in the walls of the Van, did not blame him. The Lewis family were heirs of Ifor Bach, on whose land the castle was built, and ‘none had a better moral right to help themselves from that source’.[[cite:cp-clark-mma]]",
        "## The leaning tower",
        "Caerffili’s best-loved sight is its leaning tower. When Clark studied the ruins he found that all four corner towers of the inner court had been mined and blown up with gunpowder, and he had no doubt that the blowing up was the work of Parliament’s men in the Civil War, so that the castle could never be held again.[[cite:cp-clark-mma]] Cadw agrees that Civil War gunpowder left the south-east tower at its ‘precarious angle’.[[cite:cp-cadw-visit]]",
        "The blast threw the inner half of that tower into the court and left the outer half leaning outwards, about ten degrees out of true. Clark measured it overhanging its base by nine feet, with the only perfect parapet left in the castle still on its top.[[cite:cp-cadw-lb,cp-clark-mma]] Lewis told an older story, that the tower cracked when the besiegers of 1326 let water into a furnace of molten iron beneath it.[[cite:cp-lewis]] Either way, it still stands, ‘even wonkier than that of Pisa’: Wales’s own leaning tower.[[cite:cp-cadw-visit]]",
        "## Saved and restored",
        "In the age of the Romantic travellers, Caerffili was often the first great castle ruin they met on coming into Wales.[[cite:lp-caerffili-coflein]] The bridge builder William Edwards, who lived nearby, studied its stonework again and again, and dressed his own stones exactly as the old castle masons had done.[[cite:cp-enwogion-edwards]]",
        "The Bute family bought the castle in 1776. The third Marquess of Bute put a new roof on the great hall and had every part measured and drawn. The fourth Marquess restored it in full under his architect J. P. D. Grant, copying the old masons’ ways but using materials that can be told from the medieval work, and the houses that crowded against the walls were taken down as their leases ran out.[[cite:cp-cadw-lb]]",
        "The castle passed to the state in 1950, and by the late 1960s the lakes were full of water once more.[[cite:cp-cadw-lb]] The leaning tower was left exactly as it was, because it is stable enough to stand.[[cite:lp-caerffili-coflein]] More recently Cadw has reopened the great hall and inner court after two years of work, with new displays that bring them back to life.[[cite:t3c-cadw-caerphilly-reopen]]",
        "-> town-caerphilly.html | The town of Caerffili",
        "## Visiting today",
        "Cadw cares for the castle, in the middle of the town at postcode CF83 1JD, and welcomes calls in Welsh. It is closed from 30 November 2026 until Easter 2027 while the old wooden bridge into the castle is replaced, and opens again in the spring.[[cite:cp-cadw-visit]] From the dams you can look across the lakes to the leaning tower, pass through the gatehouses where the constable lived, and stand in Despenser’s great hall.[[cite:cp-cadw-lb,cp-cadw-visit]]",
        "## More on Caerffili",
        "-> event-llywelyn-ap-gruffudd-at-caerphilly.html | Llywelyn ap Gruffudd at Caerffili, 1270–1271",
        "-> person-llywelyn-bren.html | Llywelyn Bren, lord in Senghennydd",
        "-> event-llywelyn-bren-rises.html | Llywelyn Bren rises, 1316",
        "-> event-the-siege-of-caerphilly.html | The siege of Caerffili, 1326–1327",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
    ],
    cy=[
        "Mae Castell Caerffili yn gorwedd mewn powlen werdd lydan ymhlith y bryniau i’r gogledd o Gaerdydd, a’i adlewyrchiad yn ei lynnoedd ei hun. Dyma gastell mwyaf Cymru, a dim ond Windsor sy’n fwy ei arwynebedd ym Mhrydain gyfan. Fe’i codwyd ar frys o 1268 am un rheswm: ofn tywysog Cymreig, Llywelyn ap Gruffudd. Dyma’i hanes, o’r gaer Rufeinig a safai yma gyntaf hyd y dydd y daeth yr arglwydd Cymreig Llywelyn Bren â’i wŷr at ei byrth, ac ymlaen at y castell wedi’i adfer y gallwn gerdded drwyddo heddiw.[[cite:cp-cadw-visit,g09-cadw-caerphilly-visit]]",
        "|| Dechreuwyd | 1268, gan Gilbert de Clare, arglwydd Morgannwg[[cite:cp-cadw-lb,cp-lloyd-753]]",
        "|| Codwyd yn erbyn | Llywelyn ap Gruffudd, Tywysog Cymru[[cite:cp-cadw-visit]]",
        "|| Maint | Tua 30 erw gyda’i lynnoedd a’i allfuriau[[cite:cp-cadw-visit,cp-clark-mma]]",
        "|| Ymosodwyd neu warchaewyd | 1270 a 1271 gan Lywelyn ap Gruffudd; 1316 gan Lywelyn Bren; 1326–1327 gan luoedd y Frenhines Isabella[[cite:cp-brut-1270,cp-lloyd-753,cp-vita,cp-cpr-1326]]",
        "|| Y tŵr cam | Tua 10 gradd allan o’i le[[cite:cp-cadw-lb]]",
        "## Cyn y castell",
        "Dewiswyd y llecyn ymhell cyn y castell. Cododd y Rhufeiniaid gaer gynorthwyol yma mor gynnar â 75 OC, a rhedai’r ffordd Rufeinig o Aberhonddu dros Gomin Gelligaer i lawr drwy Gaerffili i Gaerdydd.[[cite:lp-caerffili-coflein,vl-gelligaer-hlc]] Deellir mai caer Ffili yw ystyr yr enw ei hun. Yn ôl traddodiad sefydlodd Cenydd ysgol ddysg yma a’i gadael i’w fab Ffili, a gododd fur o’i chwmpas.[[cite:g09-morgan-handbook]]",
        "Dyfynnodd Samuel Lewis, yn ysgrifennu yn 1834, hen gronicl a ddywedai sut y daeth Saeson Mersia liw nos yn y flwyddyn 831 a llosgi mynachlog Senghennydd, ‘a safai lle mae castell yn awr’.[[cite:cp-lewis]] Roedd yr eglwys a’i dysg yma cyn cerrig y castell mawr.",
        "## Senghennydd a’i harglwyddi Cymreig",
        "Saif y castell yn Senghennydd, y blaenau rhwng afonydd Rhymni a Thaf. Am ganrif a mwy wedi i’r Normaniaid ddod i Forgannwg, arglwyddi Cymreig a reolai’r bryniau hyn o hyd. Y mwyaf ohonynt oedd Ifor ap Meurig, a elwid Ifor Bach am ei fod yn fyr o gorff. Roedd ei wraig Nest yn chwaer i Rys ap Gruffudd, yr Arglwydd Rhys o’r Deheubarth, ac yng ngeiriau J. E. Lloyd ‘nid oedd neb a’i curai am feiddgarwch a dyfeisgarwch’.[[cite:cp-lloyd-ifor]]",
        "Yn 1158 bu Ifor mewn cweryl â’i arglwydd, William, Iarll Caerloyw, ynghylch ei dir. Dringodd furiau uchel castell Caerdydd liw nos, er bod cant ac ugain o wŷr arfog yn ei warchod, a chipio’r iarll, yr iarlles a’u mab i’r coed. Ni ollyngodd hwy’n rhydd nes cael yn ôl y cyfan a gymerwyd oddi arno.[[cite:g08-gerald-cardiff,cp-lloyd-ifor]]",
        "Daliodd ei deulu Senghennydd ar ei ôl. Roedd ei fab Gruffudd, nai i’r Arglwydd Rhys, yn un o’r arglwyddi a aeth gyda Rhys i gyfarfod Harri II yn 1175. Cododd mab arall, Cadwallon, yn 1211 a dwyn y rhyfel i iseldir Morgannwg. Rhys fab Gruffudd oedd arglwydd Senghennydd yn y 1240au, ac ar ei ôl daeth ei fab, Gruffudd ap Rhys.[[cite:cp-lloyd-ifor]]",
        "Gruffudd ap Rhys oedd yr olaf o’i deulu i reoli. Yn gynnar yn 1267 fe’i daliwyd yng Nghaerdydd, efallai am ffafrio Llywelyn ap Gruffudd, a’i anfon dros y môr i Kilkenny yn Iwerddon. Cymerodd arglwyddi Morgannwg flaenau Senghennydd, a’r flwyddyn wedyn dechreusant godi Caerffili yno.[[cite:cp-lloyd-753,lp-caerffili-coflein]]",
        "## Wedi’i godi yn erbyn Llywelyn",
        "Erbyn hynny Llywelyn ap Gruffudd a reolai’r rhan fwyaf o Gymru fel ei thywysog. Cyrhaeddai ei rym i lawr y cymoedd hyd at ymyl Morgannwg, ac edrychai Cymry’r bryniau ato ef. Gwyddai arglwyddi Normanaidd y fro y gallai ei wŷr ddod i lawr o Aberhonddu a rhuthro i Went ‘ar draws bwlch diamddiffyn Senghennydd’.[[cite:cp-clark-mma,cp-lom-130]]",
        "Aeth Gilbert de Clare, Iarll Caerloyw ac arglwydd Morgannwg, ati i gau’r bwlch hwnnw. Yn gynnar yn 1268 dechreuodd gaer i warchod genau cwm Rhymni, tua chwe milltir o Gaerdydd, ar y ffordd a gymerai’r Cymry i Went.[[cite:cp-lloyd-753,cp-lom-130]] Mae Cadw yn ei ddweud yn blaen: ni chododd Llywelyn Gastell Caerffili, ond ‘ef yn sicr a’i hysbrydolodd’.[[cite:cp-cadw-visit]]",
        "Caerffili oedd calon cadwyn gyfan o waith newydd. Cododd Gilbert hefyd Gastell Coch, bychan ond cryf, i warchod bwlch isaf afon Taf, tŵr crwn yn yr Eglwys Newydd ar y gwastadedd islaw, ac, ychydig flynyddoedd wedyn, Forlais ger blaenau Taf. Gwelodd Clark fod llawer o Gaerffili’n dangos iddo gael ei godi ar frys.[[cite:cp-lom-130]] Ym Medi 1268 cytunodd yr iarll a’r tywysog i roi eu cweryl gerbron cyflafareddwyr, ac yn y cyfamser cadwodd Llywelyn Senghennydd i’r gogledd o’r Caeach a Meisgyn i’r gogledd o Bontypridd.[[cite:cp-lloyd-753]]",
        "Nid safodd Llywelyn yn llonydd i’w wylio’n codi. Ym mis Hydref 1270, medd Brut y Tywysogion, ‘y cafodd Llywelyn ap Gruffudd gastell Caerffili’, a thynnodd y gwaith newydd i lawr.[[cite:cp-brut-1270,cp-lloyd-753]] Pan adeiladodd yr iarll eto yn 1271, daeth y tywysog yn ôl â byddin fawr, a chadwodd yr iarll ei gastell dim ond am i’r brenin anfon dau esgob i’w gymryd i ddwylo’r goron. Fel y dywed Cadw, ceisiodd ddwywaith ei chwalu cyn ei orffen.[[cite:cp-lloyd-753,cp-henry-1272,cp-cadw-visit]] Mae gan yr hanes hwnnw ei dudalen ei hun.",
        "## Cylchoedd o garreg a dŵr",
        "Roedd yr hyn a gododd Gilbert yn rhywbeth newydd ym Mhrydain. Caerffili yw’r castell consentrig cynharaf yn yr ynys: castell o fewn castell. Yn ei galon mae cwrt mewnol muriog gyda thyrau crwn tal ym mhob cornel a phorthdai mawr dau dŵr i’r dwyrain a’r gorllewin. O’i amgylch mae cylch is o furiau, wedi’i osod yng nghanol y llynnoedd.[[cite:lp-caerffili-coflein,cp-cadw-lb]] Galwodd Morris ef yn ‘sgwâr o fewn sgwâr, gydag allfur ychwanegol enfawr’.[[cite:cp-morris-1270]]",
        "Yna daeth y dŵr. Codwyd argae ar ddwy nant, Nant Gledyr a Nant yr Aber, ac aeth y tir corsiog o gwmpas y castell yn llynnoedd. Roedd y llyn deheuol ei hun tua thair erw ar ddeg.[[cite:cp-cadw-lb,cp-clark-mma]] I’r gorllewin gwarchodai allfur ar ynys y ffordd i mewn, ac i’r dwyrain daliai ffrynt hir o argaeau, tyrau a bwtresi, tua 250 llath o hyd a hyd at drigain troedfedd o uchder, y llynnoedd yn ôl gan wynebu’r dref.[[cite:cp-clark-mma,lp-caerffili-coflein]]",
        "Y rhan gryfaf oll oedd porthdy mewnol y dwyrain, tri llawr o uchder rhwng ei dyrau crwn, ac mae’n debyg mai yn ei ystafelloedd uchaf y trigai cwnstabl yr iarll.[[cite:cp-cadw-lb]] Collwyd enw’r meistr a’i cynlluniodd, ond ysgrifennodd G. T. Clark, a astudiodd bob mur, fod ei wir rinwedd yn ‘y fedr filwrol fawr a ddangosir yn ei gynllun’. Ychwanegodd Morris fod ei gylchoedd o furiau ‘yn dangos ofn Llywelyn’.[[cite:cp-clark-mma,cp-morris-1270]]",
        "Pan dorrodd rhyfel rhwng Llywelyn ac Edward I yn 1276–1277, cryfhawyd yr ochrau deheuol a gorllewinol fwy fyth, a chaeodd bloc cegin mawr ochr ddeheuol y cwrt canol. Gorffennwyd y gwaith mawr i’r dwyrain cyn i Lywelyn syrthio yn 1282.[[cite:cp-cadw-lb]] Geilw Cadw ei gynllun yn rhagflaenydd cestyll mawr Edward yng ngogledd Cymru, a gwelodd Clark yr un cynllun o furiau o fewn muriau yn Harlech a Biwmares.[[cite:cp-cadw-lb,cp-clark-mma]]",
        "## Wedi’r tywysogion",
        "Pan laddwyd Llywelyn yn 1282, nid oedd Caerffili ar y rheng flaen mwyach, ond arhosodd yn ganolfan rheolaeth y Clariaid yn y bryniau. Aeth y gaer rheng flaen yn gartref moethus, gyda pharc hela a llyn newydd i’r gogledd.[[cite:cp-cadw-lb,cp-cadw-visit]] Aeth bryniau Senghennydd y tu hwnt yn barc a thir hela i’r arglwyddi.[[cite:cp-cadw-visit]]",
        "Nid anghofiodd Cymry Morgannwg pwy biau’r tir. Yng ngwrthryfel mawr 1294–1295 cododd gwŷr Morgannwg dan Forgan, yr oedd ei hynafiaid wedi’u gyrru o’u tiroedd gan y Clariaid. Dywedodd mai yn erbyn yr iarll yr oedd dan arfau, nid yn erbyn y brenin, a dywedir iddo yrru’r iarll allan o’i diroedd.[[cite:cp-morris-1294]] Llosgwyd hanner tref Caerffili, er na niweidiwyd y castell ei hun.[[cite:cp-cadw-lb]]",
        "## Llywelyn Bren, 1316",
        "Daeth ymosodiad Cymreig enwocaf y castell yn 1316. Lladdwyd mab Gilbert, yr iarll ifanc, yn Bannockburn yn 1314, a rheolai ceidwad y brenin, Payn de Turberville, Forgannwg yn galed mewn blwyddyn o newyn. Cododd Llywelyn Bren, arglwydd yn Senghennydd a gor-ŵyr i Ifor Bach, yn ei erbyn.[[cite:pg-bren-dwb,g19-cardiffcastle-bren]] Ar 28 Ionawr 1316 gwarchaeodd ar Gaerffili. Cipiodd ei wŷr y cwnstabl tra cynhaliai lys y tu allan i’r muriau, a llosgi’r ward allanol.[[cite:g19-cardiffcastle-bren,cp-vita]]",
        "Daliodd y castell. Dywed cofnod Cadw mai bychan fu’r niwed, i’r porthdy deheuol yn bennaf, er i’r dref a’i melinau gael eu dinistrio.[[cite:cp-cadw-lb]] Pan gaeodd byddinoedd y Mers amdano, ildiodd Llywelyn er mwyn achub ei wŷr. Mae ganddo dudalen ei hun, ac felly ei wrthryfel.[[cite:cp-vita,g31-coflein-ystradfellte]]",
        "## Neuadd fawr Despenser",
        "Yn ddiweddarach rhannwyd tiroedd y Clariaid rhwng tair chwaer yr iarll ifanc, ac aeth Morgannwg, gyda chestyll Caerdydd a Chaerffili, i’r hynaf, Eleanor, a’i gŵr Hugh Despenser yr Ieuengaf, ffefryn Edward II.[[cite:cp-lom-157]] Despenser a barodd ladd Llywelyn Bren yng Nghaerdydd, ac roedd y weithred yn un o’r cyhuddiadau a ddygodd y barwniaid yn ei erbyn yn 1321.[[cite:cp-gesta-1321]]",
        "Ailgododd Despenser y neuadd fawr yn 1320 i gynnal gwleddoedd moethus, gan ddefnyddio dau o brif grefftwyr y brenin, William de Hurley a Thomas de la Botaille. Mae cerfiadau pelen-flodyn o gwmpas ei ffenestri tal, ac mae hen gorbelau’r to yn dal i orffen mewn tri phen cerfiedig, y brenin a’i lys yn ôl pob tebyg.[[cite:cp-cadw-lb]]",
        "## Y brenin a ffodd",
        "Yn hydref 1326 cododd y Frenhines Isabella a Roger Mortimer yn erbyn y brenin. Ffodd Edward II a Despenser tua’r gorllewin, ac o 29 Hydref hyd 2 Tachwedd dyddiwyd llythyrau’r brenin yng Nghaerffili, yn galw ar Gymry Morgannwg a Gwent i godi drosto.[[cite:cp-cadw-lb,cp-cpr-1326]] Nododd Clark mai’r ‘brenin hwn ar ei gwymp’ yw’r unig frenin y gwyddys i sicrwydd iddo aros yma.[[cite:cp-clark-mma]]",
        "Aeth y brenin a Despenser ymlaen i Gastell-nedd a’u dal ger Llantrisant, ond daliodd gwarchodlu Caerffili allan hyd 1327, a thrysor y brenin o fewn ei furiau. Mae gan y gwarchae hwnnw ei dudalen ei hun hefyd.[[cite:cp-cadw-lb,cp-cpr-1326,cp-ccr-1327]]",
        "## Adfail",
        "Wedyn aeth Morgannwg yn ôl i Eleanor de Clare, a byw yng Nghaerdydd a wnâi’r arglwyddi. Erbyn canol y bedwaredd ganrif ar ddeg ychydig o ddefnydd a wneid o Gaerffili, er ei fod yn dal i gael ei gynnal, ac yn 1428–1429 atgyweiriwyd ei brif borthdy allanol.[[cite:cp-cadw-lb,cp-clark-mma]] Ysgrifennodd Lewis i wŷr Owain Glyndŵr ddal y castell am beth amser yn ei wrthryfel.[[cite:cp-lewis]]",
        "O deyrnasiad Harri VII aeth y castell yn adfail. Gwelodd John Leland ef yn 1539 a chael ‘ruinus waulles of a wonderful thiknes’, gydag un tŵr yn unig yn cael ei gadw’n garchar.[[cite:cp-cadw-lb]] Yn hwyr yn yr unfed ganrif ar bymtheg cymerodd Thomas Lewis o’r Fan brydles arno a mynd â’i gerrig nadd i’w dŷ gerllaw.[[cite:cp-cadw-lb,g72-coflein-van]] Ni feiodd Clark, a gafodd gerrig cerfiedig o’r castell ym muriau’r Fan, mohono. Etifeddion Ifor Bach oedd teulu Lewis, ac ar ei dir ef y codwyd y castell, ac ‘nid oedd gan neb well hawl foesol i’w helpu eu hunain o’r ffynhonnell honno’.[[cite:cp-clark-mma]]",
        "## Y tŵr cam",
        "Y tŵr cam yw golygfa fwyaf hoff Caerffili. Pan astudiodd Clark yr adfeilion gwelodd fod pob un o bedwar tŵr cornel y cwrt mewnol wedi’u tanseilio a’u chwythu â phowdr gwn, ac nid oedd ganddo amheuaeth mai gwaith gwŷr y Senedd yn y Rhyfel Cartref oedd y chwythu, fel na ellid dal y castell byth eto.[[cite:cp-clark-mma]] Cytuna Cadw mai powdr gwn y Rhyfel Cartref a adawodd y tŵr de-ddwyreiniol ar ei ‘ogwydd peryglus’.[[cite:cp-cadw-visit]]",
        "Taflodd y ffrwydrad hanner mewnol y tŵr hwnnw i’r cwrt a gadael yr hanner allanol yn gwyro tuag allan, tua deg gradd allan o’i le. Mesurodd Clark ef yn crogi naw troedfedd dros ei sylfaen, a’r unig barapet cyfan sydd ar ôl yn y castell yn dal ar ei ben.[[cite:cp-cadw-lb,cp-clark-mma]] Adroddai Lewis stori hŷn, i’r tŵr hollti pan ollyngodd gwarchaewyr 1326 ddŵr i ffwrnais o haearn tawdd oddi tano.[[cite:cp-lewis]] Y naill ffordd neu’r llall, mae’n dal i sefyll, ‘yn gamach hyd yn oed na thŵr Pisa’: tŵr cam Cymru ei hun.[[cite:cp-cadw-visit]]",
        "## Ei achub a’i adfer",
        "Yn oes y teithwyr Rhamantaidd, Caerffili yn aml oedd yr adfail castell mawr cyntaf a welent wrth ddod i Gymru.[[cite:lp-caerffili-coflein]] Astudiodd yr adeiladydd pontydd William Edwards, a oedd yn byw gerllaw, ei waith maen dro ar ôl tro, a naddu ei gerrig ei hun yn union fel y gwnaethai hen seiri’r castell.[[cite:cp-enwogion-edwards]]",
        "Prynodd teulu Bute y castell yn 1776. Rhoddodd trydydd Ardalydd Bute do newydd ar y neuadd fawr a pheri mesur a darlunio pob rhan. Adferodd y pedwerydd Ardalydd ef yn llawn dan ei bensaer J. P. D. Grant, gan ddilyn dulliau’r hen seiri ond defnyddio deunyddiau y gellir eu gwahaniaethu oddi wrth y gwaith canoloesol, a thynnwyd i lawr y tai a wthiai yn erbyn y muriau wrth i’w prydlesi ddod i ben.[[cite:cp-cadw-lb]]",
        "Aeth y castell i’r wladwriaeth yn 1950, ac erbyn diwedd y 1960au roedd y llynnoedd yn llawn dŵr unwaith eto.[[cite:cp-cadw-lb]] Gadawyd y tŵr cam yn union fel yr oedd, am ei fod yn ddigon sefydlog i sefyll.[[cite:lp-caerffili-coflein]] Yn fwy diweddar mae Cadw wedi ailagor y neuadd fawr a’r cwrt mewnol wedi dwy flynedd o waith, gydag arddangosfeydd newydd sy’n dod â hwy’n fyw eto.[[cite:t3c-cadw-caerphilly-reopen]]",
        "-> town-caerphilly.html | Tref Caerffili",
        "## Ymweld heddiw",
        "Cadw sy’n gofalu am y castell, yng nghanol y dref yng nghod post CF83 1JD, ac mae’n croesawu galwadau yn Gymraeg. Mae ar gau o 30 Tachwedd 2026 hyd y Pasg 2027 tra caiff yr hen bont bren i mewn i’r castell ei hadnewyddu, ac mae’n agor eto yn y gwanwyn.[[cite:cp-cadw-visit]] O’r argaeau gallwch edrych dros y llynnoedd at y tŵr cam, mynd drwy’r porthdai lle trigai’r cwnstabl, a sefyll yn neuadd fawr Despenser.[[cite:cp-cadw-lb,cp-cadw-visit]]",
        "## Rhagor am Gaerffili",
        "-> event-llywelyn-ap-gruffudd-at-caerphilly.html | Llywelyn ap Gruffudd yng Nghaerffili, 1270–1271",
        "-> person-llywelyn-bren.html | Llywelyn Bren, arglwydd yn Senghennydd",
        "-> event-llywelyn-bren-rises.html | Llywelyn Bren yn codi, 1316",
        "-> event-the-siege-of-caerphilly.html | Gwarchae Caerffili, 1326–1327",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
    ],
)
