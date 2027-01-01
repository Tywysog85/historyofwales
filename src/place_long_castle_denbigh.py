"""Castell Dinbych, Denbigh Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute
page, with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is
"denbigh-castle" (new in src/places2.py), so the page is place-denbigh-castle.html.

The new sources for the whole Denbigh set (the castle, Denbigh Green and the great siege of 1646, Humphrey Llwyd) are
all kept here, prefix dy-: John Williams, Ancient and Modern Denbigh (Denbigh, 1856), which prints the siege letters,
Leland's account and the surveys; Samuel Lewis, A Topographical Dictionary of Wales (1849 edition, British History
Online); J. E. Lloyd's History of Wales (1911); John Parry's Cambrian Plutarch (1834); Twyne's English Breviary of
Britayne (1573) and David Powel's Historie of Cambria (1584). The older keys (g24-, g19-, g31-, g46-, b3i-, b3h-, pt-,
g26-, oc-) stay where they were and are reused.
House rules (EDITORIAL.md): proud of Dafydd ap Gruffudd, Madog and Owain; the Marcher lords told plainly. Left out:
Williams's hard words about Dafydd's early years, Lewis's "illegitimate" for Madog and his tale of Dafydd's death, and
Lewis's and Pennant's charges against Leicester and the beheaded gentlemen."""
from person_long_common import src

LONG, CITES = {}, {}

_WILL = "https://archive.org/details/ancientmodernde00willgoog"
_LEWIS = "https://www.british-history.ac.uk/topographical-dict/wales/pp288-304"
_LL2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_PARRY = "https://archive.org/details/cambrianplutarc00parrgoog"
_TWYNE = "https://archive.org/details/bim_early-english-books-1475-1640_the-breuiary-of-britayne_llwyd-humphrey_1573"
_POWEL = "https://archive.org/details/historieofcambri00cara"

_WILL_BY = ("John Williams, printed by J. Williams, Denbigh, 1856", "John Williams, argraffwyd gan J. Williams, Dinbych, 1856")
_LEWIS_BY = ("Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online")
_LL_BY = ("J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911")
_PARRY_BY = ("John Humffreys Parry, William Edwards, London, 1834", "John Humffreys Parry, William Edwards, Llundain, 1834")
_TWYNE_BY = ("Humphrey Llwyd, translated by Thomas Twyne, London, 1573", "Humphrey Llwyd, cyfieithwyd gan Thomas Twyne, Llundain, 1573")
_POWEL_BY = ("Humphrey Llwyd, corrected and augmented by David Powel, London, 1584",
             "Humphrey Llwyd, wedi’i gywiro a’i helaethu gan David Powel, Llundain, 1584")


def _s(key, short_en, short_cy, title, by, note, url):
    CITES[key] = src(short_en, short_cy, title, by[0], by[1], note[0], note[1], url=url)


def _w(key, title, note):
    _s(key, "Williams, Ancient and Modern Denbigh", "Williams, Ancient and Modern Denbigh", title, _WILL_BY, note, _WILL)


def _l(key, title, note):
    _s(key, "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", title, _LEWIS_BY, note, _LEWIS)


# ---------- Samuel Lewis, the 1849 article on Denbigh ----------
_l("dy-lewis-name", "A Topographical Dictionary of Wales, ‘Denbigh’",
   ("The place was first named by the Welsh Castell Caled-Vryn yn Rhôs, ‘the castle on the craggy hill in Rhôs’; Denbigh is "
    "a modern form of the Welsh Dinbech; Edward I gave the lordship to Dafydd, brother of Llywelyn, who on Llywelyn’s death "
    "took the title of Prince of Wales and called an assembly of the Welsh princes here to decide how best to carry on the "
    "war; Edward then granted the castle and lordship to Henry de Lacy, Earl of Lincoln, who built a magnificent castle on the "
    "site of the old one, walled the small town, a mile and a half round, and gave its people privileges; it is said, after "
    "Camden, that he left the castle unfinished when his son was drowned in a deep well, and ‘desisted from his work before "
    "he had laid on the roof’; on 11 November 1294, near the town, the Welsh attacked the earl’s army and defeated it, and "
    "the English were compelled to retire.",
    "Enw cyntaf y Cymry ar y lle oedd Castell Caled-fryn yn Rhos, ‘y castell ar y bryn caregog yn Rhos’; ffurf ddiweddar ar "
    "y Gymraeg Dinbech yw Denbigh; rhoddodd Edward I yr arglwyddiaeth i Ddafydd, brawd Llywelyn, a gymerodd deitl Tywysog "
    "Cymru wedi marw Llywelyn a galw cynulliad o dywysogion Cymru yma i drafod sut orau i ddal ati gyda’r rhyfel; rhoddodd "
    "Edward y castell a’r arglwyddiaeth wedyn i Henry de Lacy, Iarll Lincoln, a gododd gastell gwych ar safle’r hen un, codi "
    "mur am y dref fechan, milltir a hanner o’i hamgylch, a rhoi breintiau i’w phobl; dywedir, ar ôl Camden, iddo adael y "
    "castell heb ei orffen pan foddwyd ei fab mewn ffynnon ddofn; ar 11 Tachwedd 1294, ger y dref, ymosododd y Cymry ar "
    "fyddin yr iarll a’i threchu, a gorfu i’r Saeson gilio."))
_l("dy-lewis-lords", "A Topographical Dictionary of Wales, ‘Denbigh’",
   ("After Lacy the lordship passed to Thomas, Earl of Lancaster, through his wife Alice, Lacy’s heiress; on his attainder "
    "Edward II gave it to Hugh Despenser; Edward III gave it to Roger Mortimer, Earl of March, then to William Montacute, "
    "Earl of Salisbury, who died in 1333; it came back to the Mortimers, and through Anne Mortimer to the house of York and so "
    "to the crown; in the Wars of the Roses it was held for Henry VI by his half-brother Jasper Tudor, Earl of Pembroke, and "
    "taken from him by the Yorkists in 1460; in 1468 Jasper is said to have come back with an army of 2,000 Welshmen and "
    "burned the town; in 1563 Elizabeth granted the castle and lordship to Robert Dudley, Earl of Leicester, whom she made "
    "Baron of Denbigh; he laid the first stone of a great church within the walls on 1 March 1579, never finished; soon "
    "after the Restoration the defences were dismantled by order of Charles II; William III’s grant of the lordship to the "
    "Earl of Portland stirred the people to petition Parliament, and after debates in the Commons the grant was withdrawn.",
    "Wedi Lacy aeth yr arglwyddiaeth i Thomas, Iarll Lancaster, drwy ei wraig Alice, aeres Lacy; wedi ei ddienyddio rhoddodd "
    "Edward II hi i Hugh Despenser; rhoddodd Edward III hi i Roger Mortimer, Iarll y Mers, ac yna i William Montacute, Iarll "
    "Salisbury, a fu farw yn 1333; daeth yn ôl i’r Mortimeriaid, a thrwy Anne Mortimer i dŷ Iorc ac felly i’r goron; yn "
    "Rhyfeloedd y Rhosynnau fe’i daliwyd dros Harri VI gan ei hanner brawd Siasbar Tudur, Iarll Penfro, a’i chipio oddi arno "
    "gan yr Iorciaid yn 1460; yn 1468 dywedir i Siasbar ddychwelyd gyda byddin o 2,000 o Gymry a llosgi’r dref; yn 1563 "
    "rhoddodd Elisabeth y castell a’r arglwyddiaeth i Robert Dudley, Iarll Caerlŷr, a’i wneud yn Farwn Dinbych; gosododd "
    "garreg gyntaf eglwys fawr o fewn y muriau ar 1 Mawrth 1579, na orffennwyd erioed; yn fuan wedi’r Adferiad chwalwyd yr "
    "amddiffynfeydd ar orchymyn Siarl II; cododd rhodd William III o’r arglwyddiaeth i Iarll Portland y bobl i ddeisebu’r "
    "Senedd, ac wedi dadlau yn Nhŷ’r Cyffredin tynnwyd y rhodd yn ôl."))
_l("dy-lewis-castle", "A Topographical Dictionary of Wales, ‘Denbigh’",
   ("The castle crowns the Caled-fryn, an isolated limestone rock rising steeply 240 feet from the western edge of the Vale "
    "of Clwyd; its main entrance, on the north, is under a lofty and magnificent arch between two great towers, with two "
    "niches above, one holding a robed, seated figure of the founder, Henry de Lacy; the walls, a mile and a quarter round, "
    "take in the whole of the ancient town, with numerous lofty towers on the steepest parts of the hill, ‘one of the "
    "strongest bulwarks in the kingdom’; the two gates of the town wall were the Exchequer Gate, where the lordship’s court "
    "was held, and the Burgess Gate, where the burgesses held theirs; within the walls are Leicester’s unfinished church and "
    "St Hilary’s chapel; the terrace and bowling green beside the castle look over the whole of the Vale to the sea at "
    "Llanddulas; the great Eisteddfod was held there in September 1828, with the Duke of Sussex present; below the castle the competitors recited their englynion and showed their skill on the harp.",
    "Saif y castell ar ben y Caled-fryn, craig galchfaen unig sy’n codi’n serth 240 troedfedd o ymyl gorllewinol Dyffryn "
    "Clwyd; mae ei brif fynedfa, ar y gogledd, dan fwa uchel a gwych rhwng dau dŵr mawr, gyda dwy gilfach uwch ei ben, ac "
    "yn un ohonynt ddelw eistedd mewn gwisg laes o’r sylfaenydd, Henry de Lacy; mae’r muriau, milltir a chwarter o’u "
    "hamgylch, yn cau’r hen dref gyfan, gyda thyrau uchel lawer ar rannau serthaf y bryn, ‘un o gadarnleoedd cryfaf y "
    "deyrnas’; dau borth mur y dref oedd Porth y Siecr, lle cynhelid llys yr arglwyddiaeth, a Phorth y Bwrdeisiaid, lle "
    "cynhaliai’r bwrdeisiaid eu llys hwy; o fewn y muriau mae eglwys anorffenedig Caerlŷr a chapel Sant Hilari; mae’r teras "
    "a’r lawnt fowlio ger y castell yn edrych dros y Dyffryn cyfan hyd y môr yn Llanddulas; cynhaliwyd yr Eisteddfod fawr "
    "yno ym Medi 1828, a Dug Sussex yn bresennol; islaw’r castell adroddodd y cystadleuwyr eu henglynion a dangos eu dawn ar y delyn."))
_l("dy-lewis-church", "A Topographical Dictionary of Wales, ‘Denbigh’",
   ("The town hall in the market place was built in 1572 by Robert, Earl of Leicester; the old parish church of St Marcella "
    "at Whitchurch, about a mile from the town, has kneeling brasses of Richard Myddelton of Gwaenynog, governor of Denbigh "
    "Castle under Edward VI, Mary and Elizabeth, and his wife Jane (she died in 1565, he ten years later); a mural monument "
    "to Humphrey Llwyd of Foxhall, the learned Welsh antiquary, shown kneeling at an altar, born in 1527, skilled in physic "
    "and music, member of parliament for his native town, buried here in 1568; an altar tomb of Sir John Salusbury and his "
    "lady (he died in 1578); and a monument raised by the Gwyneddigion Society to Thomas Edwards, Twm o’r Nant, who died on "
    "3 April 1810 aged 71; Sir Hugh Myddelton was born at Galch Hill, half a mile from the town, was alderman of Denbigh in "
    "1597, gave the corporation two maces and a silver cup in 1611, brought the New River to London in 1608, was knighted "
    "for it, made a baronet in 1622, sat for the borough in many parliaments and died in 1631.",
    "Codwyd neuadd y dref yn y farchnad yn 1572 gan Robert, Iarll Caerlŷr; yn hen eglwys y plwyf, Sant Marcella yn yr Eglwys "
    "Wen, tua milltir o’r dref, mae pres penlinio Richard Myddelton o Waenynog, llywodraethwr Castell Dinbych dan Edward VI, "
    "Mari ac Elisabeth, a’i wraig Jane (bu hi farw yn 1565, ef ddeng mlynedd wedyn); cofeb ar y mur i Humphrey Llwyd o "
    "Foxhall, yr hynafiaethydd dysgedig, yn penlinio wrth allor, a aned yn 1527, yn fedrus mewn meddygaeth a cherddoriaeth, "
    "aelod seneddol dros ei dref enedigol, a gladdwyd yma yn 1568; beddrod allor Syr John Salusbury a’i wraig (bu ef farw "
    "yn 1578); a chofeb a godwyd gan Gymdeithas y Gwyneddigion i Thomas Edwards, Twm o’r Nant, a fu farw ar 3 Ebrill 1810 "
    "yn 71 oed; ganed Syr Hugh Myddelton yn y Galch Hill, hanner milltir o’r dref, bu’n henadur Dinbych yn 1597, rhoddodd "
    "ddau bastwn seremoni a chwpan arian i’r gorfforaeth yn 1611, dug yr Afon Newydd i Lundain yn 1608, fe’i hurddwyd yn "
    "farchog am hynny, ei wneud yn farwnig yn 1622, eisteddodd dros y fwrdeistref mewn sawl senedd a bu farw yn 1631."))

_s("dy-cadw-visit", "Cadw", "Cadw", "Denbigh Castle: plan your visit", ("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru"),
   ("Cadw’s visitor page: pictures of visitors entering the gatehouse, the Prison Tower in the gatehouse and the interior of "
    "the Green Chambers; a slight incline leads up into the castle from the car park, by the main footpath and the castle "
    "bridge; gravel paths take visitors round the monument and external stairs give access to the upper wall walk; a gift "
    "shop sells guidebooks (checked November 2026).",
    "Tudalen ymwelwyr Cadw: lluniau o ymwelwyr yn mynd i mewn i’r porthdy, Tŵr y Carchar yn y porthdy a thu mewn y Siambrau "
    "Gwyrdd; mae llethr bach yn arwain i fyny i’r castell o’r maes parcio, ar hyd y prif lwybr a phont y castell; mae "
    "llwybrau graean yn mynd ag ymwelwyr o amgylch yr heneb a grisiau allanol yn arwain i’r rhodfa uchaf ar y mur; mae siop "
    "yn gwerthu arweinlyfrau (gwiriwyd Tachwedd 2026)."),
   "https://cadw.gov.wales/visit/places-to-visit/denbigh-castle")

# ---------- J. E. Lloyd ----------
_s("dy-lloyd-1230", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 671 and 685 (notes)", _LL_BY,
   ("On 15 May 1230 Llywelyn the Great was at ‘Tynbey’, that is, Denbigh (Royal Letters, i. 366); on 1 May 1230, at ‘Estrad’ "
    "near Denbigh, he confirmed the purchase of Rhos Fynach by Ednyfed Fychan, ‘our steward’, from a charter copied by Ieuan "
    "Brydydd Hir.",
    "Ar 15 Mai 1230 roedd Llywelyn Fawr yn ‘Tynbey’, sef Dinbych (Royal Letters, i. 366); ar 1 Mai 1230, yn ‘Estrad’ ger "
    "Dinbych, cadarnhaodd bryniant Rhos Fynach gan Ednyfed Fychan, ‘ein distain’, o siarter a gopïwyd gan Ieuan Brydydd Hir."),
   _LL2)

# ---------- John Williams, Ancient and Modern Denbigh (1856) ----------
_w("dy-will-dafydd", "Ancient and Modern Denbigh, chapter II: Denbigh under Prince David ap Griffith, pp. 14–24",
   ("Prints Dafydd’s grievances of 1282 in an old English version beside the Latin: when he did homage, Edward gave him by "
    "letters patent the two cantrefs of Dyffryn Clwyd and Ceinmeirch, confirmed when he became king; he was summoned to "
    "answer at Chester for his villages of Hope and Estyn though by the peace he need answer only by the laws of Wales; the "
    "justice of Chester cut down his wood of Llewenni and sold the timber into Ireland; he was warned at court that as soon "
    "as Reginald de Grey returned he would be seized, his woods cut down and his children taken as pledges, and so, ‘fearing "
    "his owne life and his children’s’, he began to defend himself and his people; also Dafydd’s answer to Archbishop "
    "Peckham in 1282: neither the prince nor his people moved war ‘for countrie nor for gaines’, but in ‘defending their owne "
    "lands, lawes, and liberties’, and ‘seeing wee cannot have peace in our owne land, which is our owne right, much lesse "
    "shall we be quiet in an other man’s’.",
    "Yn argraffu cwynion Dafydd yn 1282 mewn hen fersiwn Saesneg ochr yn ochr â’r Lladin: pan wnaeth wrogaeth, rhoddodd "
    "Edward iddo drwy lythyrau patent ddau gantref Dyffryn Clwyd a Cheinmeirch, a’u cadarnhau pan ddaeth yn frenin; fe’i "
    "galwyd i ateb yng Nghaer am ei drefi yn yr Hob ac Estyn er mai wrth gyfraith Cymru yn unig y dylai ateb yn ôl yr "
    "heddwch; torrodd ustus Caer ei goed yn Lleweni a gwerthu’r pren i Iwerddon; fe’i rhybuddiwyd yn y llys y câi ei ddal "
    "cyn gynted ag y dychwelai Reginald de Grey, torri ei goed a chymryd ei blant yn wystlon, ac felly, ‘gan ofni am ei "
    "fywyd ei hun a’i blant’, dechreuodd amddiffyn ei hun a’i bobl; hefyd ateb Dafydd i’r Archesgob Peckham yn 1282: ni "
    "chododd y tywysog na’i bobl ryfel er mwyn tir nac elw, ond wrth ‘amddiffyn eu tiroedd, eu cyfreithiau a’u rhyddid eu "
    "hunain’, a chan na allent gael heddwch yn eu gwlad eu hunain, a oedd yn eiddo iddynt, llai fyth y caent lonydd yng "
    "ngwlad dyn arall."))
_w("dy-will-lacy", "Ancient and Modern Denbigh, chapter IV: Denbigh under Henry de Lacy, pp. 35–40",
   ("Henry de Lacy began to rebuild the castle and fortify the town in 1284, and is said to have left the work unfinished "
    "after the accidental death of his only surviving son; the keep and grand entrance, King Charles’s Tower and the Goblin "
    "Tower are his work; he styled himself constable of Denbigh, Rhos and Rhufoniog; by letters patent at Northampton on 28 "
    "August 1290 Edward I freed his men of the town of Denbigh from toll, stallage, murage, pontage and other dues through "
    "the lands that had belonged to the king of Wales and six English counties; the borough’s first charter, in Norman "
    "French, was kept among its muniments; the older Welsh town grew up below the walls as the ‘suburbs’.",
    "Dechreuodd Henry de Lacy ailgodi’r castell a chaeru’r dref yn 1284, a dywedir iddo adael y gwaith heb ei orffen wedi "
    "marwolaeth ddamweiniol ei unig fab a oedd ar ôl; ei waith ef yw’r gorthwr a’r brif fynedfa, Tŵr y Brenin Siarl a Thŵr "
    "yr Ellyll; galwai ei hun yn gwnstabl Dinbych, Rhos a Rhufoniog; drwy lythyrau patent yn Northampton ar 28 Awst 1290 "
    "rhyddhaodd Edward I wŷr tref Dinbych rhag toll, stalaeth, murdreth, pontreth a thaliadau eraill drwy’r tiroedd a fu’n "
    "eiddo i frenin Cymru a chwe sir yn Lloegr; cadwyd siarter gyntaf y fwrdeistref, yn Ffrangeg Normanaidd, ymysg ei "
    "chofysgrifau; tyfodd yr hen dref Gymreig islaw’r muriau fel y ‘maestrefi’."))
_w("dy-will-gate", "Ancient and Modern Denbigh, chapter XXXVI: the castle, pp. 319–322",
   ("Leland, writing about 1540: ‘The Castelle is a very large thinge, and hath many towres yn it. But the body of the worke "
    "was neuer finischid. The Gate House is marvelous stronge … If they had been [finished], it myght have been countid among "
    "the most memorable peaces of workys in England. It hath dyverse wardes and dyverse Portcolids’; the gate is a pointed "
    "arch thirty feet high and eighteen wide between two octagonal towers, with an enriched niche above holding a seated "
    "statue in robes, thought to be Henry de Lacy or Edward I; inside, two portcullises led to an octagonal hall, once "
    "vaulted, with the porter’s room and a prison beside it, and stairs up to passages along the curtain walls from tower "
    "to tower; the castle has a perfect sally port in the western rampart; at the south-east are the Green Chambers, the "
    "state rooms, with a great hall on the north; and the King’s Chamber, where Charles I slept.",
    "Leland, tua 1540: roedd y castell yn beth mawr iawn gyda llawer o dyrau, ond ni orffennwyd corff y gwaith erioed; roedd "
    "y porthdy’n rhyfeddol o gryf, ac o’i orffen gallai fod wedi’i gyfrif ymysg gweithiau mwyaf cofiadwy Lloegr, gyda "
    "sawl ward a sawl porthcwlis; bwa pigfain yw’r porth, deg troedfedd ar hugain o uchder a deunaw o led, rhwng dau dŵr "
    "wythochrog, gyda chilfach addurnedig uwch ei ben a delw eistedd mewn gwisg laes, y tybir mai Henry de Lacy neu Edward I "
    "ydyw; y tu mewn, arweiniai dau borthcwlis i neuadd wythochrog, a fu â chromen, gydag ystafell y porthor a charchar wrth "
    "ei hochr, a grisiau i fyny i lwybrau ar hyd y llenfuriau o dŵr i dŵr; mae gan y castell borth dirgel perffaith yn y mur "
    "gorllewinol; yn y de-ddwyrain mae’r Siambrau Gwyrdd, ystafelloedd y wladwriaeth, gyda neuadd fawr ar y gogledd; a "
    "Siambr y Brenin, lle cysgodd Siarl I."))
_w("dy-will-leland", "Ancient and Modern Denbigh, chapters XXXV–XXXVI: Leland on the town, pp. 316 and 322–323",
   ("Leland: the town and castle stand on a craggy hill nearly a mile round; the town wall had two gates, the Exchequer "
    "Gate, where the lord’s court was kept, and the Burgess Gate, for the burgesses; the Goblin Tower’s leads had been carried "
    "away by a storm about eighty years before; within the walled town there had been several rows of streets, but most were "
    "down and there were scarcely eighty householders; the new town below, built of late and nearer to water and carriage, "
    "was three times as big as the old, with a fair large market place and a very great resort to the Tuesday market.",
    "Leland: saif y dref a’r castell ar fryn caregog bron i filltir o’i amgylch; roedd gan fur y dref ddau borth, Porth y "
    "Siecr, lle cedwid llys yr arglwydd, a Phorth y Bwrdeisiaid, i’r bwrdeisiaid; roedd plwm Tŵr yr Ellyll wedi’i gipio gan "
    "storm tua phedwar ugain mlynedd ynghynt; o fewn y dref furiog bu sawl rhes o strydoedd, ond roedd y rhan fwyaf wedi "
    "mynd a phrin bedwar ugain o ddeiliaid tai; roedd y dref newydd islaw, a godwyd yn ddiweddar ac yn nes at ddŵr a "
    "chludiant, dair gwaith maint yr hen, gyda marchnadfa deg a mawr a thyrfa fawr iawn i farchnad dydd Mawrth."))
_w("dy-will-percy", "Ancient and Modern Denbigh, chapter IX: Denbigh under Henry Percy, pp. 80–85",
   ("Henry IV gave Denbigh, with the keeping of the other castles of North Wales, to Henry Percy, Hotspur; a letter of "
    "Percy is printed, ‘Written at Denbigh the 4th day of June’; Denbigh was afterwards included in "
    "the pardon granted, at the Prince of Wales’s request, to several Welsh towns that had taken part in the rising.",
    "Rhoddodd Harri IV Ddinbych, gyda gofal cestyll eraill y Gogledd, i Henry Percy, Hotspur; argreffir llythyr gan Percy, "
    "‘a ysgrifennwyd yn Ninbych y 4ydd dydd o Fehefin’; cynhwyswyd Dinbych wedyn yn y pardwn a roddwyd, ar "
    "gais Tywysog Cymru, i sawl tref yng Nghymru a fu â rhan yn y gwrthryfel."))
_w("dy-will-jasper", "Ancient and Modern Denbigh, preface and chapter X: Denbigh during the Wars of the Roses, pp. 85–88",
   ("Owain Tudur had in 1459 a grant of the parks of Moelewig and others in the lordship of Denbigh, with the woodwardship, "
    "which explains Jasper Tudor’s link with the town; Jasper’s letters to Roger Puleston, governor of Denbigh Castle, and "
    "John Eyton are printed, one from ‘my towne of Tenbye’ on 24 July telling Puleston to keep the castle safe, victualling "
    "it from the lordship’s revenue by the hands of Gruffudd Fychan the receiver, and to send word of the goodwill of the "
    "people towards the prince; in 1468 Jasper returned and was joined by 2,000 Welshmen; Edward IV later granted money to "
    "the burgesses towards rebuilding the town burned in the troubles.",
    "Cafodd Owain Tudur yn 1459 rodd o barciau Moelewig ac eraill yn arglwyddiaeth Dinbych, gyda swydd coediwr, sy’n egluro "
    "cysylltiad Siasbar Tudur â’r dref; argreffir llythyrau Siasbar at Roger Puleston, llywodraethwr Castell Dinbych, a John "
    "Eyton, un o ‘fy nhref Dinbych-y-pysgod’ ar 24 Gorffennaf yn dweud wrth Puleston am gadw’r castell yn ddiogel, gan ei "
    "lenwi â bwyd o refeniw’r arglwyddiaeth drwy law Gruffudd Fychan y derbynnydd, ac anfon gair am ewyllys da’r bobl tuag "
    "at y tywysog; yn 1468 dychwelodd Siasbar ac ymunodd 2,000 o Gymry ag ef; rhoddodd Edward IV arian wedyn i’r bwrdeisiaid "
    "at ailgodi’r dref a losgwyd yn yr helyntion."))
_w("dy-will-1643", "Ancient and Modern Denbigh, chapter XXVI: the great siege of Denbigh, pp. 212–216",
   ("The castle had been little thought of since Elizabeth’s days; in 1642 the county of Denbigh petitioned the king for protection against Parliament and gave him a regiment of "
    "volunteers; in the autumn of 1643 the king commissioned William Salusbury of Rug and Bachymbyd as governor of Denbigh "
    "Castle by letters patent, and he repaired and fortified it with his kindred and retainers; loyal clergy and gentry "
    "crowded into the old walled town with their families, servants, horses, money and plate, putting up temporary houses; Sir Thomas Myddelton, come to Wrexham ‘with a considerable force’, wrote calling on him "
    "to yield the castle, promising protection of person and estate, and signing ‘Your ould and true friend and kinsman’; Salusbury’s answer of 16 November 1643 is "
    "printed in full: ‘I desire not to live longer then I approve myself true to my king and country’; to betray so great a "
    "trust as the keeping of Denbigh Castle ‘in my opinion, in itself is abominable’; he would yield it when commanded by "
    "his king and parliament, and signed himself ‘your kinsman, and would be your true friend, as far as truth and loyalty "
    "will give him leave’.",
    "Prin y meddyliwyd am y castell ers dyddiau Elisabeth; yn 1642 deisebodd sir Ddinbych y brenin am nawdd rhag y Senedd a rhoi catrawd o wirfoddolwyr iddo; yn hydref 1643 "
    "penododd y brenin William Salusbury o’r Rhug a Bachymbyd yn llywodraethwr Castell Dinbych drwy lythyrau patent, a "
    "thrwsiodd a chryfhaodd yntau’r lle gyda’i dylwyth a’i wŷr; tyrrodd clerigwyr a boneddigion teyrngar i’r hen dref "
    "furiog gyda’u teuluoedd, eu gweision, eu ceffylau, eu harian a’u llestri arian, gan godi tai dros dro; ysgrifennodd Syr Thomas Myddelton o Wrecsam yn galw arno i ildio’r castell, gan addo nawdd i’w berson a’i stad, ac arwyddo "
    "‘eich hen gyfaill a’ch câr cywir’; argreffir ateb Salusbury ar 16 Tachwedd 1643 yn llawn: nid oedd am fyw yn hwy nag y "
    "profai ei hun yn ffyddlon i’w frenin a’i wlad; byddai bradychu ymddiriedaeth mor fawr â chadw Castell Dinbych yn ffiaidd "
    "ynddo’i hun; ildiai ef pan orchmynnai ei frenin a’i senedd, ac arwyddodd yn gâr ac yn gyfaill cywir ‘cyn belled ag y "
    "caniatâ gwirionedd a theyrngarwch’."))
_w("dy-will-king", "Ancient and Modern Denbigh, chapter XXVI, pp. 216–217 and 232",
   ("No attack was made on Denbigh for two years after the letters of 1643, while the garrison fortified the castle; in September 1645 the king ordered his soldiers not to plunder in Denbighshire; after the defeat at Rowton Moor, seen by the king from the Phoenix Tower at Chester on 24 September 1645, he left "
    "Chester on 25 September with 500 horse, stopped three hours at Hawarden and that night came to Denbigh Castle; a "
    "manuscript note records that ‘upon Fridaye and Saturday, the xxvi and xxvii of septr.’ King Charles was in person at "
    "the castle, ‘whereof Mr. Wm. Salusbury of Rug was Governor’; he lodged in the tower still called the King’s Chamber; "
    "hearing that Prince Maurice was at Chirk with a thousand horse, he left late on Sunday 28 September; it was told that "
    "Salusbury spoke so plainly to him for two hours in private that the king said, ‘Never did a prince hear so much truth "
    "at once’.",
    "Ni ymosodwyd ar Ddinbych am ddwy flynedd wedi llythyrau 1643, tra cryfhâi’r garsiwn y castell; wedi’r golled yn Rowton Moor, a welodd y brenin o Dŵr y Ffenics yng Nghaer ar 24 Medi 1645, gadawodd Gaer ar 25 Medi "
    "gyda 500 o wŷr meirch, aros dair awr ym Mhenarlâg a dod i Gastell Dinbych y noson honno; cofnoda nodyn llawysgrif fod y "
    "Brenin Siarl yno’n bersonol ‘ddydd Gwener a dydd Sadwrn, y 26ain a’r 27ain o Fedi’, a ‘Mr. Wm. Salusbury o’r Rhug yn "
    "Llywodraethwr’ arno; lletyodd yn y tŵr a elwir hyd heddiw yn Siambr y Brenin; wedi clywed bod y Tywysog Maurice yn y "
    "Waun gyda mil o wŷr meirch, gadawodd yn hwyr nos Sul 28 Medi; dywedid i Salusbury siarad mor blaen ag ef am ddwyawr "
    "yn breifat nes i’r brenin ddweud na chlywodd tywysog erioed gymaint o wirionedd ar unwaith."))
_w("dy-will-green", "Ancient and Modern Denbigh, chapter XXVI, pp. 217–219",
   ("In the next month Sir William Vaughan’s brigade, two or three thousand men from Ludlow and other garrisons of the "
    "March, marched by way of Denbigh to try once more to relieve Chester, and quartered in the suburbs; Colonel Mytton came "
    "up and the armies met between the town and Whitchurch; the royal horse at first put Mytton’s horse to a disorderly retreat; after about an hour the king’s men were beaten back into the "
    "town, the London ‘reformadoes’ took the suburbs, the battle broke up through the streets, roads and fields, Vaughan "
    "tried in vain to rally his men on the Green, his horse fled and were pursued as far as Llangernyw, twelve miles off, and his foot made "
    "good their retreat into the castle; Salusbury watched from a tower and wrote to Vaughan from Denbigh Castle at seven at "
    "night on 1 November that he had received the foot in ‘tho’ I conceived I had no need of them for the defence of the "
    "place’, their valour and service meriting his compassion, and that Mytton’s foot were quartered in the town.",
    "Y mis wedyn gorymdeithiodd brigâd Syr William Vaughan, dwy neu dair mil o wŷr o Lwydlo a garsiynau eraill y Mers, "
    "drwy Ddinbych i geisio achub Caer unwaith eto, a lletya yn y maestrefi; daeth y Cyrnol Mytton i fyny a chyfarfu’r "
    "byddinoedd rhwng y dref a’r Eglwys Wen; gyrrodd marchogion y brenin wŷr meirch Mytton ar ffo ar y dechrau; wedi tua awr gyrrwyd gwŷr y brenin yn ôl i’r dref, cipiodd ‘reformadoes’ "
    "Llundain y maestrefi, chwalodd y frwydr drwy’r strydoedd, y ffyrdd a’r caeau, ceisiodd Vaughan yn ofer gasglu ei wŷr "
    "ar y Lawnt, ffodd ei wŷr meirch a’u hymlid hyd Langernyw, ddeuddeng milltir i ffwrdd, a chiliodd ei wŷr traed yn ddiogel i’r castell; gwyliodd "
    "Salusbury o dŵr ac ysgrifennu at Vaughan o Gastell Dinbych am saith y nos ar 1 Tachwedd iddo dderbyn y gwŷr traed i "
    "mewn er na thybiai fod arno eu hangen i amddiffyn y lle, gan fod eu dewrder a’u gwasanaeth yn haeddu ei dosturi, a bod "
    "gwŷr traed Mytton yn lletya yn y dref."))
_w("dy-will-april", "Ancient and Modern Denbigh, chapter XXVI, pp. 222–225",
   ("Ruthin surrendered early in April 1646 after a six weeks’ siege; on the night of 6–7 April about 120 horse and 30 "
    "musketeers rode out of the castle to fall on the besiegers’ quarters, but were met near Whitchurch by Colonel Carter "
    "and several officers were taken; Mytton wrote from Ruthin on 7 April begging Salusbury to ‘remember your country, "
    "yourself, and your posterity’, adding ‘Credit me, the king hath noe army left him in the field’; Salusbury answered on "
    "8 April that he would keep ‘his Majestie’s own house’ ‘to my last gaspe’, signing ‘your poore kinsman, and ould "
    "play-fellow’, with the postscript ‘I take the king’s own person for a sufficient armey’; the Parliament army came "
    "before Denbigh on 17 April 1646 and was at first repulsed, then camped at Whitchurch for months, throwing up siege "
    "works; Mytton’s summons of 17 April and Salusbury’s answer of 18 April are printed: he would make good the place till "
    "he received his king’s command and warrant of discharge.",
    "Ildiodd Rhuthun yn gynnar yn Ebrill 1646 wedi gwarchae o chwe wythnos; ar noson 6–7 Ebrill marchogodd tua 120 o wŷr "
    "meirch a 30 o fwsgedwyr allan o’r castell i ymosod ar lety’r gwarchaewyr, ond fe’u cyfarfu’r Cyrnol Carter ger yr "
    "Eglwys Wen a daliwyd sawl swyddog; ysgrifennodd Mytton o Ruthun ar 7 Ebrill yn erfyn ar Salusbury i gofio ei wlad, ei "
    "hun a’i ddisgynyddion, gan ychwanegu nad oedd gan y brenin fyddin ar ôl yn y maes; atebodd Salusbury ar 8 Ebrill y "
    "cadwai ‘dŷ ei Fawrhydi ei hun’ hyd ei anadl olaf, gan arwyddo’n ‘gâr tlawd ac hen gyfaill chwarae’, gyda’r ôl-nodyn "
    "fod person y brenin ei hun yn ddigon o fyddin iddo; daeth byddin y Senedd o flaen Dinbych ar 17 Ebrill 1646 a’i gyrru’n "
    "ôl ar y dechrau, yna gwersyllodd yn yr Eglwys Wen am fisoedd, gan godi gweithiau gwarchae; argreffir gwŷs Mytton ar 17 "
    "Ebrill ac ateb Salusbury ar 18 Ebrill: daliai’r lle hyd nes cael gorchymyn a gwarant rhyddhau gan ei frenin."))
_w("dy-will-summer", "Ancient and Modern Denbigh, chapter XXVI, pp. 225–230",
   ("Letters of the besiegers: ‘Its governor is a verie wilfull man. He hath very nigh five hundred fighting men in it. It "
    "hath, in its situation, all the advantages for strength that any castle can have … Their hearts are as hard as the very "
    "foundation of the castle itself, being an unpierceable rock’; mounts were raised round it and approaches made for "
    "battering the Goblin Tower, to deprive the garrison of its well; on 8 May forty-seven people sent a petition, ‘the "
    "Brumkin Petition’, urging surrender, and Salusbury replied on 16 May that he had exhausted his own estate to supply the "
    "castle so as not to burden the country; verses sent to him called the castle ‘the Palace of Dame Loyaltie’; a captain "
    "of the garrison, a grandson of Catrin of Berain, died of wounds after a sally and was buried with military honours at "
    "Llanrhaiadr, his own men carrying him as far as Ystrad Bridge and then the besiegers each firing three volleys; the walls of the Goblin Tower stood firm; "
    "on 24 June Mytton wrote from Lleweni that Caernarfon and Beaumaris had fallen, and Salusbury replied that what they had "
    "done ‘doth noething concern me’, asking leave to send two gentlemen to the king to learn his pleasure.",
    "Llythyrau’r gwarchaewyr: dyn ‘ystyfnig iawn’ oedd y llywodraethwr, gyda bron i bum cant o wŷr ymladd; roedd gan y lle "
    "bob mantais cryfder a allai fod gan unrhyw gastell, a’u calonnau mor galed â sylfaen y castell ei hun, ‘craig na ellir "
    "ei thyllu’; codwyd twmpathau o’i amgylch a gwneud ffosydd i ddryllio Tŵr yr Ellyll, i amddifadu’r garsiwn o’i ffynnon; "
    "ar 8 Mai anfonodd saith a deugain o bobl ddeiseb, ‘the Brumkin Petition’, yn annog ildio, ac atebodd Salusbury ar 16 "
    "Mai iddo wario ei stad ei hun i gadw’r castell rhag pwyso ar y wlad; galwodd penillion a anfonwyd ato’r castell yn "
    "‘Balas y Foneddiges Teyrngarwch’; bu farw capten o’r garsiwn, ŵyr i Gatrin o Ferain, o’i glwyfau wedi cyrch a’i gladdu "
    "ag anrhydedd milwrol yn Llanrhaeadr, ei wŷr ei hun ac yna’r gwarchaewyr yn tanio tair cyfres o ergydion yr un; safodd "
    "muriau Tŵr yr Ellyll yn gadarn; ar 24 Mehefin ysgrifennodd Mytton o Leweni fod Caernarfon a Biwmares wedi syrthio, ac "
    "atebodd Salusbury nad oedd a wnelo hynny ddim ag ef, gan ofyn caniatâd i anfon dau ŵr bonheddig at y brenin."))
_w("dy-will-end", "Ancient and Modern Denbigh, chapter XXVI, pp. 230–237",
   ("Mytton wrote on 30 and 31 August 1646 that Parliament had forbidden anyone to go to the king, as it had refused Oxford, "
    "Worcester, Wallingford, Pendennis, Raglan and others; Salusbury answered that more forces would not move his "
    "resolution, and ‘if I must quit the place, I confesse, I had rather you had the honour of it, than any other person in "
    "England, of your party … the addition of a new force … will but add to my honour, which is all I have now left to care "
    "for’; he sent Mr Eubule Thelwall to the king; Charles answered from Newcastle on 13 September, ‘I hartely thank you for "
    "your loyall constancie’, and on 14 September gave a warrant authorising him ‘upon honourable conditions, to quit and "
    "surrender the Castle of Denbigh’; disease had broken out in the garrison in a very hot summer; articles were agreed on "
    "14 October 1646 and the castle was given up on 26 October, the garrison marching out with colours flying, drums "
    "beating, matches lit at both ends and bullet in mouth, every soldier with twelve charges of powder; no one was to be reproached or affronted on the march, and the corporation of Denbigh kept its charters and liberties; tradition says that Salusbury climbed the Goblin Tower and threw "
    "down the key; he retired to a farm of his own in Llanfihangel Glyn Myfyr, having spent his fortune in the king’s cause; "
    "a little before his death the king sent him an embroidered crimson silk cap he had worn, kept by his descendant Lord Bagot; he founded and "
    "endowed Rug chapel near Corwen.",
    "Ysgrifennodd Mytton ar 30 a 31 Awst 1646 fod y Senedd wedi gwahardd i neb fynd at y brenin, fel y’i gwrthodwyd i "
    "Rydychen, Caerwrangon, Wallingford, Pendennis, Rhaglan ac eraill; atebodd Salusbury na symudai rhagor o filwyr ei "
    "benderfyniad, ac os oedd rhaid iddo adael y lle y byddai’n well ganddo i Mytton gael yr anrhydedd na neb arall o’i "
    "blaid yn Lloegr, ac na wnâi llu newydd ddim ond ychwanegu at ei anrhydedd, yr unig beth oedd ar ôl iddo ofalu amdano; "
    "anfonodd Mr Eubule Thelwall at y brenin; atebodd Siarl o Newcastle ar 13 Medi gan ddiolch iddo o galon am ei "
    "ffyddlondeb, ac ar 14 Medi rhoddodd warant iddo ildio Castell Dinbych ‘ar amodau anrhydeddus’; roedd haint wedi torri "
    "allan yn y garsiwn mewn haf poeth iawn; cytunwyd ar yr erthyglau ar 14 Hydref 1646 a rhoddwyd y castell i fyny ar 26 "
    "Hydref, y garsiwn yn gorymdeithio allan â’u baneri’n chwifio, drymiau’n curo, matsis ynghyn yn y ddau ben a bwled yn y "
    "geg, a deuddeg ergyd o bowdr gan bob milwr; nid oedd neb i’w ddilorni ar y daith, a chadwodd corfforaeth Dinbych ei siarteri a’i rhyddid; dywed traddodiad i Salusbury ddringo Tŵr yr Ellyll a thaflu’r allwedd i lawr; ymneilltuodd i fferm o’i eiddo yn "
    "Llanfihangel Glyn Myfyr, wedi gwario ei ffortiwn yn achos y brenin; anfonodd y brenin iddo ychydig cyn ei farw gap sidan rhuddgoch "
    "wedi’i frodio a wisgai ei hun, a gedwir gan ei ddisgynnydd yr Arglwydd Bagot; sefydlodd a gwaddolodd gapel y Rhug ger "
    "Corwen."))
_w("dy-will-llwyd", "Ancient and Modern Denbigh, chapter XXI: the Lloyds Rosindale, pp. 181–188",
   ("Humphrey Llwyd was born at Denbigh in 1527; his father’s family, the Rosindales, came from Lancashire with Henry de "
    "Lacy, who about 1288 granted Henry Rosindale lands of the lordship on condition of serving with horsemen in Denbigh "
    "Castle; they took the name Lloyd and claimed descent from Einion Efell; he was a commoner of Brasenose in 1547 and took "
    "his MA in 1551, studying physic; after retiring to his own country he lived mostly within the walls of Denbigh, "
    "practising medicine and sometimes music, ‘a person of great eloquence, an excellent rhetorician, a sound philosopher, a "
    "most noted antiquary’ (Anthony Wood); Camden called him ‘a learned Briton, for knowledge of antiquities, reputed by our countrymen to carry, after a sort, all the credit and renown’; he sat for Denbigh in parliament in 1563; "
    "his portrait bears the motto ‘Hwy pery clod na golud’; he married Barbara Lumley.",
    "Ganed Humphrey Llwyd yn Ninbych yn 1527; daeth teulu ei dad, y Rosindaliaid, o Swydd Gaerhirfryn gyda Henry de Lacy, a "
    "roddodd tua 1288 diroedd yr arglwyddiaeth i Henry Rosindale ar amod gwasanaethu gyda gwŷr meirch yng Nghastell "
    "Dinbych; cymerasant yr enw Lloyd ac olrhain eu tras i Einion Efell; roedd yn fyfyriwr yn y Trwyn Pres yn 1547 a chymerodd "
    "ei MA yn 1551, gan astudio meddygaeth; wedi dychwelyd i’w wlad bu’n byw gan amlaf o fewn muriau Dinbych, yn feddyg ac "
    "weithiau’n gerddor, ‘gŵr huawdl iawn, rhethregwr rhagorol, athronydd cadarn, hynafiaethydd o fri’ (Anthony Wood); "
    "galwodd Camden ef yn ‘Frython dysgedig’ a gyfrifid gan ei gydwladwyr yn dwyn holl glod hynafiaethau; eisteddodd dros Ddinbych yn y senedd yn 1563; mae arwyddair ‘Hwy pery clod na "
    "golud’ ar ei bortread; priododd Barbara Lumley."))

# ---------- Humphrey Llwyd's own books, and Parry's memoir ----------
_s("dy-parry-llwyd", "Parry, Cambrian Plutarch", "Parry, Cambrian Plutarch",
   "The Cambrian Plutarch, ‘Humphrey Llwyd’, pp. 299–308", _PARRY_BY,
   ("He studied medicine at Oxford and was for fifteen years in the household of Lord Arundel, during which, he told "
    "Ortelius, he had no chance to speak or write Latin; his first work was an Almanack and Calendar, then a translation of "
    "the Judgment of Urines (1551) and a version of the Treasure of Health; he collected books for Lord Lumley, now in the "
    "British Library; at Denbigh he lived within the walls, gave much leisure to music, and was chosen to sit for the "
    "borough; he gave Ortelius maps of England and Wales and two Latin works dedicated to him, in return, it seems, for a Description of Asia Ortelius had sent; in one, written shortly before his death, he calls him his ‘dearly beloved Ortelius’; the Latin of both is ‘chaste and elegant’ and shows his long disuse of the tongue had not impaired it; Sir Henry Sidney published the history at Powel’s hands in 1584; his history, largely a translation of an old "
    "Welsh chronicle, founded on that of Caradog of Llancarfan and ‘the foundation of the various histories of Wales, that have since appeared’, survives in Cotton MS Caligula A. vi, signed ‘At London, 17th July, 1559’; in his epistle to Ortelius "
    "dated at Denbigh in August 1568 he expected death from ‘a very perilous fever’ caught on the journey from London; he "
    "died that year in his forty-first year; his portrait, at Aston, shows a handsome and intelligent face; the description of Britain is remarkable for the boldness with which it controverts received authorities on the sites of ancient forts and towns; the letter on Anglesey was printed at Antwerp in 1570 and by Richard, son of Sir John Price, in 1573; he had two sons and two daughters; Twyne’s translation of 1573 came with "
    "verses of praise: ‘Thy country, Llwyd, is bounden much to thee, Thou makest it unto us not only known, But unto such as "
    "in far countries be’; his description of Denbigh (Breviary, pp. 66–67): ‘This fine town and my sweet country, being compassed well nigh about with very fair parks, and standing in the entrance of an exceeding pleasant valley’, its hills yielding flesh and white meats, the valley corn and grass, the rivers and sea fish and fowl, wines coming from Spain, France and Greece, the chief town of the shire and a great market for all North Wales; ‘The "
    "indwellers have the use of both tongues’; Moses Williams published a fine edition in 1731; Parry calls him the first "
    "writer who carried ‘beyond the boundaries of his native land, an accurate knowledge of her history and antiquities’.",
    "Astudiodd feddygaeth yn Rhydychen a bu am bymtheng mlynedd yn nheulu’r Arglwydd Arundel, ac yn ystod y cyfnod hwnnw, "
    "meddai wrth Ortelius, ni chafodd gyfle i siarad nac ysgrifennu Lladin; ei waith cyntaf oedd Almanac a Chalendr, yna "
    "cyfieithiad o Judgment of Urines (1551) a fersiwn o’r Treasure of Health; casglodd lyfrau i’r Arglwydd Lumley, sydd "
    "bellach yn y Llyfrgell Brydeinig; yn Ninbych bu’n byw o fewn y muriau, rhoddodd lawer o’i hamdden i gerddoriaeth, a’i "
    "ddewis i eistedd dros y fwrdeistref; rhoddodd fapiau o Loegr a Chymru a dau waith Lladin i Ortelius, wedi’u cyflwyno iddo, yn gyfnewid, mae’n debyg, am Ddisgrifiad o Asia a anfonodd Ortelius ato; yn un, a ysgrifennwyd ychydig cyn ei farw, geilw ef yn ‘Ortelius annwyl iawn’; mae Lladin y ddau’n bur a chain ac yn dangos na niweidiwyd ei ddysg gan y blynyddoedd heb yr iaith; mae ei hanes, "
    "cyfieithiad o hen gronicl Cymraeg gan mwyaf, ar sail cronicl Caradog o Lancarfan ac yn ‘sail i’r gwahanol hanesion am Gymru’ a ymddangosodd wedyn, yn llawysgrif Cotton Caligula A. vi, wedi’i lofnodi ‘Yn Llundain, 17 "
    "Gorffennaf 1559’; yn ei lythyr at Ortelius o Ddinbych yn Awst 1568 disgwyliai farw o ‘dwymyn beryglus iawn’ a gafodd ar "
    "y daith o Lundain; bu farw’r flwyddyn honno yn ei unfed flwyddyn a deugain; mae ei bortread, yn Aston, yn dangos wyneb golygus a deallus; mae’r disgrifiad o Brydain yn nodedig am ei feiddgarwch yn herio awdurdodau derbyniol ar safleoedd hen gaerau a threfi; argraffwyd y llythyr ar Fôn yn Antwerp yn 1570 a chan Richard, mab Syr John Price, yn 1573; bu iddo ddau fab a dwy ferch; daeth "
    "cyfieithiad Twyne yn 1573 gyda phenillion o fawl: roedd ei wlad yn ddyledus iawn iddo, am ei gwneud yn hysbys nid yn "
    "unig i’w phobl ond i wledydd pell; ei ddisgrifiad o Ddinbych: ‘Y dref hardd hon a’m gwlad annwyl … mae gan y trigolion "
    "ddefnydd o’r ddwy iaith’; cyhoeddodd Moses Williams argraffiad hardd yn 1731; geilw Parry ef y llenor cyntaf a ddug "
    "wybodaeth gywir o hanes a hynafiaethau ei wlad y tu hwnt i’w ffiniau."), _PARRY)
_s("dy-twyne-breviary", "Llwyd, The Breviary of Britayne", "Llwyd, The Breviary of Britayne",
   "The Breviary of Britayne, the author’s epistle to Ortelius and the description of Cambria", _TWYNE_BY,
   ("The title page calls the author ‘Humfrey Lhuyd of Denbigh, a Cambre Britayne’; Twyne’s dedication to Edward de Vere, Earl of Oxford, says the work cost ‘Mr Lhuyd’, who first wrote it in Latin, no small labour and industry in the gathering and penning; his epistle to Abraham Ortelius: ‘I "
    "send unto you my Wales, not beautifully set forth in all poyntes, yet truly depeinted … gathered even when I was ready "
    "to die’, with a description of England with its ancient and modern names, and notes in his own hand, which ‘if God had "
    "spared me life’ Ortelius should have had in better order; ‘Take therefore, this last … of thy Humfrey, and for ever "
    "adieu, my deare friend Ortelius. From Denbigh in Cwynedh, or North Wales’, August 1568, signed ‘Yours both living and "
    "dying’; in the description of Cambria: ‘The Welshmen use the British tongue, and are the very true Britaynes by "
    "birth’; he set out to describe Cambria ‘and not Wallia, Wales, as it is now called by a new name, and unacquainted to "
    "the Welshmen’; in North Wales the Welsh keep their old bounds, but in South Wales the English have come over Severn and possessed all the land between it and Wye, so that all Herefordshire, the Forest of Dean and part of Gloucestershire are inhabited by Englishmen.",
    "Geilw’r wynebddalen yr awdur yn ‘Humfrey Lhuyd o Ddinbych, Brython o Gymru’; dywed cyflwyniad Twyne i Edward de Vere, Iarll Rhydychen, i’r gwaith gostio cryn lafur a diwydrwydd i ‘Mr Lhuyd’, a’i hysgrifennodd gyntaf yn Lladin; ei lythyr at Abraham Ortelius: mae’n "
    "anfon ‘fy Nghymru’ iddo, heb ei gosod allan yn hardd ym mhob pwynt ond wedi’i darlunio’n gywir, wedi’i chasglu pan oedd "
    "yn barod i farw, gyda disgrifiad o Loegr â’i henwau hen a newydd, a nodiadau yn ei law ei hun, a fyddai wedi bod mewn "
    "gwell trefn ‘pe bai Duw wedi arbed fy mywyd’; ‘Cymer felly hwn, yr olaf … gan dy Humfrey, a ffarwél am byth, fy annwyl "
    "gyfaill Ortelius. O Ddinbych yng Ngwynedd, neu Ogledd Cymru’, Awst 1568, wedi’i arwyddo ‘Yr eiddoch yn fyw ac yn "
    "marw’; yn y disgrifiad o Gambria: mae’r Cymry’n siarad y Frythoneg, a hwy yw’r gwir Frythoniaid o enedigaeth; aeth ati "
    "i ddisgrifio Cambria ‘ac nid Wallia, Wales, fel y’i gelwir yn awr ag enw newydd, dieithr i’r Cymry’; yng Ngogledd Cymru "
    "mae’r Cymry’n cadw eu hen ffiniau, ond yn Ne Cymru daeth y Saeson dros Hafren a meddiannu’r holl dir rhyngddi a Gwy, fel bod Swydd Henffordd i gyd, Fforest y Ddena a rhan o Swydd Gaerloyw yn nwylo Saeson."), _TWYNE)
_s("dy-powel-reader", "Powel, Historie of Cambria", "Powel, Historie of Cambria",
   "The Historie of Cambria, now called Wales, title page and ‘To the Reader’", _POWEL_BY,
   ("The title page: the history ‘written in the Brytish language above two hundreth yeares past: translated into English "
    "by H. Lhoyd Gentleman’, corrected and augmented by David Powel; the epistle to the reader: the acts of the British "
    "princes after Cadwaladr were kept at the abbeys of Conwy and Strata Florida, added to yearly and compared every third "
    "year when the bards of the two abbeys visited each other, until 1270; ‘This booke Humffrey Lhoyd gentleman (a "
    "paineful and a worthie searcher of Brytish antiquities) translated into English’, but before it was polished ‘it "
    "pleased God to take him awaie in the floure of his time: who (if God had spared him life) would not onelie have set "
    "out this historie absolute and perfect, but also have opened unto the world other antiquities of this land’; Sir Henry "
    "Sidney, Lord President of Wales, had the copy by him and asked Powel to correct it for print; the book also has ‘A "
    "description of Cambria now called Wales: drawne first by Sir John Prise knight, and afterward augmented and made "
    "perfect by Humfrey Lhoyd’.",
    "Yr wynebddalen: yr hanes ‘a ysgrifennwyd yn yr iaith Frythoneg dros ddau gan mlynedd yn ôl: a gyfieithwyd i’r Saesneg "
    "gan H. Lhoyd, gŵr bonheddig’, wedi’i gywiro a’i helaethu gan David Powel; y llythyr at y darllenydd: cadwyd hanes "
    "tywysogion y Brythoniaid wedi Cadwaladr yn abatai Conwy ac Ystrad Fflur, gan ychwanegu ato bob blwyddyn a’i gymharu bob "
    "trydedd flwyddyn pan ymwelai beirdd y ddau abaty â’i gilydd, hyd 1270; cyfieithodd Humffrey Lhoyd, ‘chwiliwr dyfal a "
    "theilwng o hynafiaethau’r Brythoniaid’, y llyfr i’r Saesneg, ond cyn ei gaboli ‘rhyngodd bodd i Dduw ei gymryd ymaith "
    "ym mlodau ei ddyddiau’; pe câi fyw byddai wedi gorffen yr hanes ac agor i’r byd hynafiaethau eraill y wlad hon; roedd y "
    "copi gan Syr Henry Sidney, Arglwydd Lywydd Cymru, a gofynnodd i Powel ei gywiro i’w argraffu; mae yn y llyfr hefyd "
    "‘Ddisgrifiad o Gambria’ a luniwyd gyntaf gan Syr John Prise ac a helaethwyd ac a berffeithiwyd gan Humfrey Lhoyd."), _POWEL)


# ---------------------------------------------------------------- the castle
LONG["denbigh-castle"] = dict(
    en=[
        "Castell Dinbych stands on a high rock of limestone at the western edge of the Vale of Clwyd, with the old walled town wrapped round it on the hilltop. It was the court of a Welsh prince before it was a Marcher fortress. Dafydd ap Gruffudd held his lordship from here, and it was his rising in 1282 that began the last war of the princes. Henry de Lacy then built a castle with a great gatehouse of three towers on top of Dafydd’s stronghold, and for more than three hundred and fifty years after that the castle was in the thick of every war that reached the north.[[cite:g24-cadw-denbigh,dy-lewis-castle]]",
        "|| Welsh court | Llys of Dafydd ap Gruffudd, centre of Rhufoniog[[cite:g24-cpat-denbigh]]",
        "|| Stone castle | Henry de Lacy, from 1282; town walls about 1285[[cite:g24-cadw-denbigh]]",
        "|| Taken by the Welsh | 1294, in Madog ap Llywelyn’s rising[[cite:g24-cadw-denbigh,g19-morris-1294]]",
        "|| Great siege | April to October 1646, for King Charles[[cite:b3i-lewis-denbigh]]",
        "|| Today | Cadw; the gatehouse, the Green Chambers and the town walls[[cite:g24-cadw-denbigh]]",
        "## The little fort on the rock",
        "The name is Welsh and very old. Dinbych is made of din, a fort, and bych, small: ‘the little fort’. It is first written down as Dunbeig in 1211 and as Dinbych in 1269.[[cite:g24-cpat-denbigh]] Samuel Lewis, in his Topographical Dictionary of Wales, gives an older Welsh name as well, Castell Caled-fryn yn Rhos, ‘the castle on the craggy hill in Rhos’, from the hard rock it stands on.[[cite:dy-lewis-name]]",
        "The rock rises steeply about 240 feet above the floor of the Vale.[[cite:dy-lewis-castle]] From the top you can see the whole of the Vale of Clwyd running down to the sea, and the line of the Clwydian hills on the far side.[[cite:dy-lewis-castle]] It is easy to see why a Welsh lord would choose it. The hilltop was probably a llys, a royal court, and the centre of the cantref of Rhufoniog.[[cite:g24-cpat-denbigh]]",
        "The princes of Gwynedd knew the place well. In May 1230 Llywelyn the Great was at ‘Tynbey’, as an English clerk wrote it, which is Denbigh. A few days earlier, at Ystrad nearby, he had confirmed a purchase of land by his great steward, Ednyfed Fychan.[[cite:dy-lloyd-1230]]",
        "## The court of Dafydd ap Gruffudd",
        "Denbigh became the home of Dafydd ap Gruffudd, the younger brother of Llywelyn ap Gruffudd, Prince of Wales. Cadw calls the rock his royal residence.[[cite:g24-cadw-denbigh]] By letters patent, Edward I had granted him two cantrefs, Dyffryn Clwyd and Ceinmeirch, the lands round Denbigh, and he confirmed the grant when he became king.[[cite:dy-will-dafydd]]",
        "Dafydd soon found that a grant on parchment was one thing and justice was another. In 1282 he set down his grievances, and they still survive. He was called to answer in the county court at Chester for his lands at Hope, though by the peace he was to answer only by the laws of Wales. The justice of Chester’s men cut down his wood at Llewenni, beside Denbigh, and sold the timber into Ireland. At last he was warned at the king’s court that as soon as Reginald de Grey came back to Wales, Dafydd would be seized, his woods felled and his children taken as hostages. In his own words, ‘fearing his owne life and his children’s’, he began to defend himself and his people.[[cite:dy-will-dafydd]]",
        "The historian J. E. Lloyd saw it the same way. The cause of the war was the oppressive rule of the king’s officials, and it was Dafydd, ‘deeply dissatisfied with the position of affairs in his lordships of Denbigh and Hope’, who first threw down the gage of battle.[[cite:g05-lloyd-1282]]",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, lord of Denbigh",
        "## Palm Sunday, 1282",
        "On the eve of Palm Sunday 1282 Dafydd took Hawarden Castle by assault. In the week that followed, the lords of the south rose against the royal castles of Aberystwyth, Llandovery and Carreg Cennen, and when Llywelyn joined his brother the whole country was in arms.[[cite:g05-lloyd-1282]] The war that began from Denbigh was the last war of the princes of Gwynedd.[[cite:g05-lloyd-1282]]",
        "When Archbishop Peckham tried to talk the Welsh out of the war, Dafydd’s answer was proud and clear. Neither the prince nor his people, he said, had made war ‘for countrie nor for gaines’, but in ‘defending their owne lands, lawes, and liberties’. And he asked why they should be told to go and live in another man’s land: ‘seeing wee cannot have peace in our owne land, which is our owne right, much lesse shall we be quiet in an other man’s’.[[cite:dy-will-dafydd]]",
        "Samuel Lewis records that after Llywelyn was betrayed and killed near Builth in December 1282, Dafydd took the title of Prince of Wales and called the leaders of the Welsh to an assembly at Denbigh, to decide how best to carry on the war.[[cite:dy-lewis-name]] But by then the castle itself was in the hands of the king’s commander, Henry de Lacy, Earl of Lincoln.[[cite:g24-cadw-denbigh]]",
        "## Henry de Lacy’s castle and town",
        "Edward made Denbigh a new lordship in 1282 and gave it to de Lacy.[[cite:g24-cpat-denbigh]] He lost no time. On top of Dafydd’s stronghold he began a huge stone fortress, and round the hilltop he raised the walls of a new town. The town walls, built about 1285, came first, before the castle was finished.[[cite:g24-cadw-denbigh]] John Williams, the town’s own historian, dates the start of the rebuilding to 1284.[[cite:dy-will-lacy]]",
        "The new borough was planned for settlers. In 1290 Edward I granted that all de Lacy’s men living in the town of Denbigh should be free of tolls and market dues through the lands that had belonged to the princes of Wales and in six English counties. The borough’s first charter, in Norman French, was still kept among its records in the nineteenth century.[[cite:dy-will-lacy]] The Welsh town grew up below the walls, at the foot of the hill, where the main town of Denbigh stands today.[[cite:dy-will-lacy,dy-will-leland]]",
        "Denbigh and Ruthin together held the Vale of Clwyd for the new lords.[[cite:g24-cpat-denbigh]] Yet the great castle was never quite finished. It is told, after Camden, that de Lacy’s son fell into a deep well in the castle and was drowned, and that the grieving earl ‘desisted from his work before he had laid on the roof’.[[cite:dy-lewis-name]]",
        "## Madog ap Llywelyn takes Denbigh, 1294",
        "The Welsh were not finished yet. At the end of September 1294 Wales rose as one under Madog ap Llywelyn, of the royal house of Gwynedd. The risings at Cardigan, Builth, Bere, Denbigh and Caernarfon broke out together.[[cite:g19-morris-1294]] At Denbigh the half-built castle was attacked and captured.[[cite:g24-cadw-denbigh]]",
        "Henry de Lacy hurried back to save his castle. On 11 November 1294, near the town, the Welsh of Denbigh met his army and defeated it, and the earl was driven out with serious loss.[[cite:g19-morris-1294,dy-lewis-name]] It took the whole power of Edward I, who spent that winter blockaded in Conwy, to bring the rising to an end.[[cite:g19-morris-1294]]",
        "When the English got Denbigh back, they changed the plan. The curtain walls were made much higher, the great gatehouse was added, and a clever sally port, a secret doorway, was built so that the garrison could slip out in an emergency.[[cite:g24-cadw-denbigh]] So the finest part of Denbigh Castle was built because of Madog’s men.[[cite:g24-cadw-denbigh]]",
        "-> battle-denbigh-1294.html | The Battle of Denbigh, 11 November 1294",
        "-> event-madog-ap-llywelyns-revolt.html | Madog ap Llywelyn’s rising of 1294",
        "## The great gatehouse",
        "The gatehouse is the glory of Denbigh. The antiquary John Leland, who saw it in the time of Henry VIII, wrote that ‘the Gate House is marvelous stronge’, and that if it had been finished it ‘myght have been countid among the most memorable peaces of workys in England’.[[cite:dy-will-gate]]",
        "It is made of three great towers set round a single gate. The entrance is a tall pointed arch, about thirty feet high and eighteen wide, between two eight-sided towers. Above it, in a carved niche, sits a worn statue in long robes. Some have thought it Henry de Lacy giving justice, others Edward I himself.[[cite:dy-will-gate,dy-lewis-castle]]",
        "Inside, the way in was barred by two portcullises. Between them was an eight-sided hall, once vaulted, with the porter’s room on one side and a prison on the other. Stairs climbed to passages along the tops of the walls, from tower to tower.[[cite:dy-will-gate]] Today Cadw calls one of these rooms the Prison Tower, and visitors still walk in through the same gatehouse.[[cite:dy-cadw-visit]]",
        "Beyond the gate lay the inner ward. On its eastern side were the Green Chambers, the finest rooms of the castle, with a great hall beside them, and the tower later called the King’s Chamber.[[cite:dy-will-gate]] On the south-east the walls were later extended to take in the Goblin Tower, Tŵr yr Ellyll, built to guard the Bloody Well, the town’s main supply of water.[[cite:g24-cadw-denbigh,b3i-cpat-denbigh]]",
        "The town walls ran right round the brow of the hill, about a mile and a quarter, with towers on the steepest points: ‘one of the strongest bulwarks in the kingdom’, in Lewis’s words.[[cite:dy-lewis-castle]] The town had two gates. At the Exchequer Gate the lord’s court was held, and at the Burgess Gate the burgesses kept theirs.[[cite:dy-will-leland]] The Burgess Gate, with its two great towers, is the best preserved today.[[cite:g24-cadw-denbigh]]",
        "## Lords of Denbigh",
        "After de Lacy died, Denbigh passed like a prize from one great family to another. It went to Thomas, Earl of Lancaster, through his wife Alice, de Lacy’s heiress; then to Hugh Despenser; then to Roger Mortimer, Earl of March; then to William Montacute, Earl of Salisbury; and back to the Mortimers, until it came through Anne Mortimer to the house of York and so to the crown.[[cite:dy-lewis-lords]]",
        "## Owain Glyndŵr, 1400",
        "On 16 September 1400 Owain Glyndŵr was proclaimed Prince of Wales at Glyndyfrdwy. Two days later he and his men fell on Ruthin, the home of his neighbour and enemy Reginald de Grey. Between 18 and 23 September they attacked Denbigh, Rhuddlan, Flint, Hawarden, Holt, Oswestry and Welshpool in quick succession.[[cite:g31-ogs-1400]]",
        "The new king, Henry IV, gave Denbigh and the keeping of the castles of North Wales to Henry Percy, Hotspur, and one of Hotspur’s letters is ‘Written at Denbigh the 4th day of June’. When the rising was over, Denbigh was among the Welsh towns named in a pardon granted at the request of the Prince of Wales.[[cite:dy-will-percy]]",
        "-> event-glyndwrs-rising.html | Owain Glyndŵr’s rising",
        "## Jasper Tudor and the Wars of the Roses",
        "In the wars of York and Lancaster, Denbigh was held for Henry VI by his half-brother Jasper Tudor, Earl of Pembroke.[[cite:dy-lewis-lords]] Jasper’s family had ties here: in 1459 his father, Owain Tudur, was granted parks in the lordship of Denbigh.[[cite:dy-will-jasper]] Jasper took Denbigh in 1460, fought at Mortimer’s Cross in February 1461, escaped in disguise and soon wrote from Tenby to rally North Wales.[[cite:g46-dwb-jasper]]",
        "His letters to Roger Puleston, the keeper of Denbigh Castle, and John Eyton still survive. In one, written ‘at my towne of Tenbye’, he told Puleston to keep the castle safe, to feed its garrison from the revenue of the lordship, and to send him word of the goodwill of the people towards the prince.[[cite:dy-will-jasper,b3h-evans-tenby]]",
        "The Yorkists took Denbigh, but Jasper did not forget it. In 1468, it is said, he came back with an army of two thousand Welshmen and burned the town.[[cite:dy-lewis-lords,dy-will-jasper]] Afterwards Edward IV granted the burgesses money towards rebuilding the town that had been burned in the troubles.[[cite:dy-will-jasper]]",
        "-> person-jasper-tudor.html | Jasper Tudor",
        "## Two towns, and Leicester’s church",
        "The old town on the hill was hard to live in. It was steep, and water was scarce. When Leland came, in the time of Henry VIII, most of the streets within the walls were down and there were scarcely eighty householders. The new town below, nearer to water and to the roads, was already three times as big, with a fair, large market place and a great crowd at its Tuesday market.[[cite:dy-will-leland]]",
        "In 1563 Queen Elizabeth gave the castle and lordship to Robert Dudley, Earl of Leicester, and made him Baron of Denbigh.[[cite:dy-lewis-lords]] He built the town hall in the market place in 1572.[[cite:dy-lewis-church]] Then, in 1578–9, he began a great new church inside the walls of the upper town, the largest of its age and perhaps meant as a new cathedral for the diocese of St Asaph.[[cite:g24-coflein-leicester-church]] He laid the first stone on 1 March 1579.[[cite:dy-lewis-lords]] Work stopped in 1584 for want of money, and it was never finished: it was the first large church begun after the Reformation.[[cite:g24-coflein-leicester-church]] Its roofless walls still stand within the old town.[[cite:dy-lewis-castle]]",
        "## Men of Denbigh",
        "Tudor Denbigh was a town of remarkable people. Richard Myddelton of Gwaenynog was governor of the castle under Edward VI, Mary and Elizabeth, and his kneeling brass, with his wife Jane, is in St Marcella’s church, the old parish church at Whitchurch, a mile from the town.[[cite:dy-lewis-church]] Hugh Myddelton, born at Galch Hill half a mile from the town, was an alderman of Denbigh in 1597. He brought the New River to London, dug between 1609 and 1613, and was knighted for it, was made a baronet in 1622 and gave the town two maces and a silver cup.[[cite:dy-lewis-church]]",
        "-> person-hugh-myddelton.html | Sir Hugh Myddelton and the New River",
        "Humphrey Llwyd, the son of the clerk of works at Denbigh Castle, lived within the castle walls. He sat for the town in parliament and drew the first printed map to show Wales as a country of its own.[[cite:pt-hllwyd-dwb,g26-mwm-llwyd]] His monument, with his motto, is in St Marcella’s too, and so is a memorial raised by the Gwyneddigion Society to Twm o’r Nant, the poet of the interludes, who died in 1810.[[cite:dy-lewis-church]]",
        "-> person-twm-or-nant.html | Twm o’r Nant, the poet of the interludes",
        "-> person-humphrey-llwyd.html | Humphrey Llwyd of Denbigh, the map-maker",
        "## Denbigh for the king",
        "In the Civil War Denbigh had its finest hour. In 1643 William Salusbury of Rug, Hen Hosanau Gleision, ‘Old Blue Stockings’, was made governor of the castle by the king. He repaired it at his own expense and raised a garrison with the people of Denbigh and the gentry round about.[[cite:b3i-lewis-denbigh,dy-will-1643,oc-rug-visit]] When Sir Thomas Myddelton, his own kinsman, called on him to give it up, he answered: ‘I desire not to live longer then I approve myself true to my king and country.’[[cite:dy-will-1643]]",
        "After his defeat at Rowton Moor in September 1645, King Charles came to Denbigh and stayed two nights in a tower of the castle, called from then on Siambr y Brenin, the King’s Chamber.[[cite:b3i-lewis-denbigh]] On 1 November that year the king’s horse were beaten by Thomas Mytton below the walls, on Denbigh Green, but the castle held.[[cite:b3i-lewis-denbigh,dy-will-green]]",
        "In April 1646 the great siege began. Mytton’s army camped at Whitchurch and raised mounts round the castle to batter the Goblin Tower and cut off its well, but the walls stood firm.[[cite:dy-will-april,dy-will-summer]] Salusbury would not give in until the king himself told him to. The order came from Newcastle in September, and on 26 October 1646 he handed over the keys, almost the last fortress in the kingdom to hold out for the king. The garrison marched out with colours flying and drums beating.[[cite:b3i-lewis-denbigh,dy-will-end]]",
        "-> battle-denbigh-green.html | Denbigh Green and the great siege of 1646",
        "## After the wars",
        "The castle stayed in the story a little longer. In 1648 Sir John Owen of Clenennau, taken in battle near Bangor, was held prisoner here.[[cite:bt4-owen-dwb]] Soon after the Restoration, Charles II ordered its defences to be dismantled.[[cite:dy-lewis-lords]] When William III granted the lordship of Denbigh to the Earl of Portland, the people of the town petitioned Parliament, and after debates in the Commons the grant was taken back.[[cite:dy-lewis-lords]]",
        "The ruin found a happier use. On the bowling green beside the castle, looking over the whole Vale to the sea, the great Eisteddfod of 1828 was held, when the bards recited their englynion and the harpers played below the castle walls.[[cite:dy-lewis-castle]]",
        "## Visiting today",
        "Denbigh Castle is looked after by Cadw. You walk up from the car park and cross the castle bridge over the line of the old moat, go in under the great gatehouse and past the Prison Tower, and come out into the inner ward. Gravel paths lead round the ruins, past the walls of the Green Chambers, and stairs climb up to the wall walk.[[cite:dy-cadw-visit,dy-will-gate]]",
        "From the castle you can follow the town walls, much of which still stand, with their two gatehouses. The Burgess Gate is the best preserved, and the Goblin Tower hangs over the steep eastern side of the hill.[[cite:g24-cadw-denbigh]] Inside the walls are the tall ruins of Leicester’s church and St Hilary’s chapel, which once served the garrison.[[cite:dy-lewis-castle,g24-coflein-leicester-church]] Below in the town is the market place where Leicester built his town hall, and a mile away at Whitchurch, St Marcella’s keeps the memorials of Humphrey Llwyd, the Myddeltons and Twm o’r Nant.[[cite:dy-lewis-church]]",
        "Stand on the walls and look out over the Vale of Clwyd. This was Dafydd’s country, the land he went to war to defend in 1282, and Madog’s men took it back in 1294. The little fort on the rock has seen the whole story of Wales.[[cite:g24-cadw-denbigh,g24-cpat-denbigh]]",
        "## More on Denbigh",
        "-> battle-denbigh-green.html | Denbigh Green and the great siege of 1646",
        "-> person-humphrey-llwyd.html | Humphrey Llwyd, the map-maker of Denbigh",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, lord of Denbigh",
        "-> event-madog-ap-llywelyns-revolt.html | Madog ap Llywelyn’s rising",
        "-> town-denbigh.html | The town of Denbigh",
    ],
    cy=[
        "Saif Castell Dinbych ar graig uchel o galchfaen ar ymyl orllewinol Dyffryn Clwyd, a’r hen dref furiog wedi’i lapio amdano ar ben y bryn. Llys tywysog o Gymro ydoedd cyn bod yn gaer y Mers. O’r fan hon y daliai Dafydd ap Gruffudd ei arglwyddiaeth, a’i wrthryfel ef yn 1282 a gychwynnodd ryfel olaf y tywysogion. Wedyn cododd Henry de Lacy gastell gyda phorthdy mawr o dri thŵr ar ben cadarnle Dafydd, ac am dros dri chan mlynedd a hanner wedi hynny bu’r castell yng nghanol pob rhyfel a gyrhaeddodd y Gogledd.[[cite:g24-cadw-denbigh,dy-lewis-castle]]",
        "|| Llys Cymreig | Llys Dafydd ap Gruffudd, canolfan Rhufoniog[[cite:g24-cpat-denbigh]]",
        "|| Castell carreg | Henry de Lacy, o 1282; muriau’r dref tua 1285[[cite:g24-cadw-denbigh]]",
        "|| Cipiwyd gan y Cymry | 1294, yng ngwrthryfel Madog ap Llywelyn[[cite:g24-cadw-denbigh,g19-morris-1294]]",
        "|| Y gwarchae mawr | Ebrill i Hydref 1646, dros y Brenin Siarl[[cite:b3i-lewis-denbigh]]",
        "|| Heddiw | Cadw; y porthdy, y Siambrau Gwyrdd a muriau’r dref[[cite:g24-cadw-denbigh]]",
        "## Y gaer fechan ar y graig",
        "Mae’r enw’n Gymraeg ac yn hen iawn. Gwnaed Dinbych o din, caer, a bych, bach: ‘y gaer fechan’. Fe’i hysgrifennwyd gyntaf fel Dunbeig yn 1211 ac fel Dinbych yn 1269.[[cite:g24-cpat-denbigh]] Mae Samuel Lewis, yn ei Topographical Dictionary of Wales, yn rhoi enw Cymraeg hŷn hefyd, Castell Caled-fryn yn Rhos, ‘y castell ar y bryn caregog yn Rhos’, o’r graig galed y saif arni.[[cite:dy-lewis-name]]",
        "Mae’r graig yn codi’n serth tua 240 troedfedd uwchben llawr y Dyffryn.[[cite:dy-lewis-castle]] O’r copa gwelir Dyffryn Clwyd i gyd yn rhedeg i lawr at y môr, a llinell Bryniau Clwyd yr ochr draw.[[cite:dy-lewis-castle]] Hawdd gweld pam y byddai arglwydd o Gymro’n ei dewis. Llys brenhinol oedd ar ben y bryn yn ôl pob tebyg, a chanolfan cantref Rhufoniog.[[cite:g24-cpat-denbigh]]",
        "Roedd tywysogion Gwynedd yn adnabod y lle’n dda. Ym Mai 1230 roedd Llywelyn Fawr yn ‘Tynbey’, fel yr ysgrifennodd clerc o Sais, sef Dinbych. Ychydig ddyddiau ynghynt, yn Ystrad gerllaw, roedd wedi cadarnhau pryniant tir gan ei ddistain mawr, Ednyfed Fychan.[[cite:dy-lloyd-1230]]",
        "## Llys Dafydd ap Gruffudd",
        "Daeth Dinbych yn gartref i Ddafydd ap Gruffudd, brawd iau Llywelyn ap Gruffudd, Tywysog Cymru. Geilw Cadw y graig yn llys brenhinol iddo.[[cite:g24-cadw-denbigh]] Drwy lythyrau patent roedd Edward I wedi rhoi dau gantref iddo, Dyffryn Clwyd a Cheinmeirch, y tiroedd o amgylch Dinbych, a chadarnhaodd y rhodd pan ddaeth yn frenin.[[cite:dy-will-dafydd]]",
        "Buan y gwelodd Dafydd mai un peth oedd rhodd ar femrwn a pheth arall oedd cyfiawnder. Yn 1282 rhestrodd ei gwynion, ac maent wedi goroesi. Fe’i galwyd i ateb yn llys sir Caer am ei diroedd yn yr Hob, er mai wrth gyfraith Cymru yn unig y dylai ateb yn ôl yr heddwch. Torrodd gwŷr ustus Caer ei goed yn Lleweni, ger Dinbych, a gwerthu’r pren i Iwerddon. O’r diwedd fe’i rhybuddiwyd yn llys y brenin, cyn gynted ag y dôi Reginald de Grey yn ôl i Gymru, y câi Dafydd ei ddal, torri ei goed a chymryd ei blant yn wystlon. Yn ei eiriau ei hun, ‘gan ofni am ei fywyd ei hun a bywyd ei blant’, dechreuodd amddiffyn ei hun a’i bobl.[[cite:dy-will-dafydd]]",
        "Felly hefyd y gwelodd yr hanesydd J. E. Lloyd bethau. Achos y rhyfel oedd rheolaeth ormesol swyddogion y brenin, a Dafydd, ‘yn anfodlon iawn ar gyflwr pethau yn ei arglwyddiaethau yn Ninbych a’r Hob’, a daflodd yr her gyntaf.[[cite:g05-lloyd-1282]]",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, arglwydd Dinbych",
        "## Sul y Blodau, 1282",
        "Nos cyn Sul y Blodau 1282 cipiodd Dafydd Gastell Penarlâg drwy ymosod arno. Yn yr wythnos wedyn cododd arglwyddi’r De yn erbyn cestyll y brenin yn Aberystwyth, Llanymddyfri a Charreg Cennen, a phan ymunodd Llywelyn â’i frawd roedd y wlad gyfan dan arfau.[[cite:g05-lloyd-1282]] Y rhyfel a ddechreuodd o Ddinbych oedd rhyfel olaf tywysogion Gwynedd.[[cite:g05-lloyd-1282]]",
        "Pan geisiodd yr Archesgob Peckham ddarbwyllo’r Cymry i roi’r gorau i’r rhyfel, roedd ateb Dafydd yn falch ac yn glir. Ni ryfelodd y tywysog na’i bobl, meddai, er mwyn tir nac elw, ond wrth ‘amddiffyn eu tiroedd, eu cyfreithiau a’u rhyddid eu hunain’. A gofynnodd pam y dylid dweud wrthynt am fynd i fyw yng ngwlad dyn arall: ‘gan na allwn gael heddwch yn ein gwlad ein hunain, sydd yn eiddo i ni, llai fyth y cawn lonydd yng ngwlad dyn arall’.[[cite:dy-will-dafydd]]",
        "Cofnoda Samuel Lewis i Ddafydd, wedi i Lywelyn gael ei fradychu a’i ladd ger Llanfair-ym-Muallt yn Rhagfyr 1282, gymryd teitl Tywysog Cymru a galw arweinwyr y Cymry i gynulliad yn Ninbych, i benderfynu sut orau i ddal ati gyda’r rhyfel.[[cite:dy-lewis-name]] Ond erbyn hynny roedd y castell ei hun yn nwylo cadlywydd y brenin, Henry de Lacy, Iarll Lincoln.[[cite:g24-cadw-denbigh]]",
        "## Castell a thref Henry de Lacy",
        "Gwnaeth Edward Ddinbych yn arglwyddiaeth newydd yn 1282 a’i rhoi i de Lacy.[[cite:g24-cpat-denbigh]] Ni wastraffodd hwnnw amser. Ar ben cadarnle Dafydd dechreuodd godi caer gerrig enfawr, ac am ben y bryn cododd furiau tref newydd. Daeth muriau’r dref, a godwyd tua 1285, yn gyntaf, cyn gorffen y castell.[[cite:g24-cadw-denbigh]] Mae John Williams, hanesydd y dref ei hun, yn dyddio dechrau’r ailgodi i 1284.[[cite:dy-will-lacy]]",
        "Cynlluniwyd y fwrdeistref newydd ar gyfer gwladychwyr. Yn 1290 caniataodd Edward I fod holl wŷr de Lacy a oedd yn byw yn nhref Dinbych yn rhydd rhag tollau a thaliadau marchnad drwy’r tiroedd a fu’n eiddo i dywysogion Cymru ac mewn chwe sir yn Lloegr. Roedd siarter gyntaf y fwrdeistref, yn Ffrangeg Normanaidd, yn dal ymysg ei chofnodion yn y bedwaredd ganrif ar bymtheg.[[cite:dy-will-lacy]] Tyfodd y dref Gymreig islaw’r muriau, wrth droed y bryn, lle saif prif dref Dinbych heddiw.[[cite:dy-will-lacy,dy-will-leland]]",
        "Daliai Dinbych a Rhuthun Ddyffryn Clwyd gyda’i gilydd i’r arglwyddi newydd.[[cite:g24-cpat-denbigh]] Eto ni orffennwyd y castell mawr yn llwyr. Dywedir, ar ôl Camden, i fab de Lacy syrthio i ffynnon ddofn yn y castell a boddi, ac i’r iarll yn ei alar roi’r gorau i’w waith cyn rhoi’r to arno.[[cite:dy-lewis-name]]",
        "## Madog ap Llywelyn yn cipio Dinbych, 1294",
        "Nid oedd y Cymry wedi gorffen eto. Ar ddiwedd Medi 1294 cododd Cymru fel un dan Fadog ap Llywelyn, o dŷ brenhinol Gwynedd. Torrodd y gwrthryfeloedd yn Aberteifi, Llanfair-ym-Muallt, y Bere, Dinbych a Chaernarfon allan gyda’i gilydd.[[cite:g19-morris-1294]] Yn Ninbych ymosodwyd ar y castell hanner gorffenedig a’i gipio.[[cite:g24-cadw-denbigh]]",
        "Brysiodd Henry de Lacy yn ôl i achub ei gastell. Ar 11 Tachwedd 1294, ger y dref, cyfarfu Cymry Dinbych â’i fyddin a’i threchu, a gyrrwyd yr iarll allan gyda cholled drom.[[cite:g19-morris-1294,dy-lewis-name]] Cymerodd holl rym Edward I, a fu dan warchae yng Nghonwy y gaeaf hwnnw, i roi terfyn ar y gwrthryfel.[[cite:g19-morris-1294]]",
        "Pan gafodd y Saeson Ddinbych yn ôl, newidiwyd y cynllun. Codwyd y llenfuriau’n llawer uwch, ychwanegwyd y porthdy mawr, a chodwyd porth dirgel clyfar fel y gallai’r garsiwn sleifio allan ar frys.[[cite:g24-cadw-denbigh]] Felly oherwydd gwŷr Madog y codwyd rhan orau Castell Dinbych.[[cite:g24-cadw-denbigh]]",
        "-> battle-denbigh-1294.html | Brwydr Dinbych, 11 Tachwedd 1294",
        "-> event-madog-ap-llywelyns-revolt.html | Gwrthryfel Madog ap Llywelyn yn 1294",
        "## Y porthdy mawr",
        "Y porthdy yw gogoniant Dinbych. Ysgrifennodd yr hynafiaethydd John Leland, a’i gwelodd yn amser Harri VIII, fod y porthdy’n rhyfeddol o gryf, ac o’i orffen y gallai fod wedi’i gyfrif ymysg gweithiau mwyaf cofiadwy Lloegr.[[cite:dy-will-gate]]",
        "Fe’i gwnaed o dri thŵr mawr wedi’u gosod o amgylch un porth. Bwa pigfain tal yw’r fynedfa, tua deg troedfedd ar hugain o uchder a deunaw o led, rhwng dau dŵr wythochrog. Uwch ei ben, mewn cilfach gerfiedig, eistedd delw dreuliedig mewn gwisg laes. Tybiodd rhai mai Henry de Lacy yn rhoi barn ydyw, eraill mai Edward I ei hun.[[cite:dy-will-gate,dy-lewis-castle]]",
        "Y tu mewn, caewyd y ffordd i mewn gan ddau borthcwlis. Rhyngddynt roedd neuadd wythochrog, a fu â chromen unwaith, gydag ystafell y porthor ar un ochr a charchar ar y llall. Dringai grisiau i lwybrau ar hyd pennau’r muriau, o dŵr i dŵr.[[cite:dy-will-gate]] Heddiw geilw Cadw un o’r ystafelloedd hyn yn Dŵr y Carchar, ac mae ymwelwyr yn dal i gerdded i mewn drwy’r un porthdy.[[cite:dy-cadw-visit]]",
        "Y tu hwnt i’r porth roedd y ward fewnol. Ar ei hochr ddwyreiniol roedd y Siambrau Gwyrdd, ystafelloedd gorau’r castell, gyda neuadd fawr wrth eu hymyl, a’r tŵr a elwid wedyn yn Siambr y Brenin.[[cite:dy-will-gate]] Yn y de-ddwyrain estynnwyd y muriau’n ddiweddarach i gynnwys Tŵr yr Ellyll, a godwyd i warchod y Ffynnon Waedlyd, prif gyflenwad dŵr y dref.[[cite:g24-cadw-denbigh,b3i-cpat-denbigh]]",
        "Rhedai muriau’r dref yr holl ffordd o amgylch ael y bryn, tua milltir a chwarter, gyda thyrau ar y mannau serthaf: ‘un o gadarnleoedd cryfaf y deyrnas’, yng ngeiriau Lewis.[[cite:dy-lewis-castle]] Roedd gan y dref ddau borth. Ym Mhorth y Siecr y cynhelid llys yr arglwydd, ac ym Mhorth y Bwrdeisiaid y cadwai’r bwrdeisiaid eu llys hwy.[[cite:dy-will-leland]] Porth y Bwrdeisiaid, gyda’i ddau dŵr mawr, yw’r un sydd wedi goroesi orau heddiw.[[cite:g24-cadw-denbigh]]",
        "## Arglwyddi Dinbych",
        "Wedi marw de Lacy aeth Dinbych fel gwobr o un teulu mawr i’r llall. Aeth i Thomas, Iarll Lancaster, drwy ei wraig Alice, aeres de Lacy; yna i Hugh Despenser; yna i Roger Mortimer, Iarll y Mers; yna i William Montacute, Iarll Salisbury; ac yn ôl i’r Mortimeriaid, nes iddi ddod drwy Anne Mortimer i dŷ Iorc ac felly i’r goron.[[cite:dy-lewis-lords]]",
        "## Owain Glyndŵr, 1400",
        "Ar 16 Medi 1400 cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru yng Nglyndyfrdwy. Ddeuddydd wedyn ymosododd ef a’i wŷr ar Ruthun, cartref ei gymydog a’i elyn Reginald de Grey. Rhwng 18 a 23 Medi ymosodasant ar Ddinbych, Rhuddlan, y Fflint, Penarlâg, Holt, Croesoswallt a’r Trallwng y naill ar ôl y llall.[[cite:g31-ogs-1400]]",
        "Rhoddodd y brenin newydd, Harri IV, Ddinbych a gofal cestyll y Gogledd i Henry Percy, Hotspur, ac mae un o lythyrau Hotspur wedi’i ‘ysgrifennu yn Ninbych y 4ydd dydd o Fehefin’. Wedi i’r gwrthryfel ddod i ben, roedd Dinbych ymysg y trefi yng Nghymru a enwyd mewn pardwn a roddwyd ar gais Tywysog Cymru.[[cite:dy-will-percy]]",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "## Siasbar Tudur a Rhyfeloedd y Rhosynnau",
        "Yn rhyfeloedd Iorc a Lancaster daliwyd Dinbych dros Harri VI gan ei hanner brawd Siasbar Tudur, Iarll Penfro.[[cite:dy-lewis-lords]] Roedd gan deulu Siasbar gysylltiad â’r lle: yn 1459 rhoddwyd parciau yn arglwyddiaeth Dinbych i’w dad, Owain Tudur.[[cite:dy-will-jasper]] Cipiodd Siasbar Ddinbych yn 1460, ymladdodd ym Mortimer’s Cross yn Chwefror 1461, dihangodd mewn cuddwisg a chyn hir ysgrifennodd o Ddinbych-y-pysgod i alw’r Gogledd i’r gad.[[cite:g46-dwb-jasper]]",
        "Mae ei lythyrau at Roger Puleston, ceidwad Castell Dinbych, a John Eyton wedi goroesi. Mewn un, a ysgrifennwyd ‘yn fy nhref Dinbych-y-pysgod’, dywedodd wrth Puleston am gadw’r castell yn ddiogel, bwydo’i garsiwn o refeniw’r arglwyddiaeth, ac anfon gair ato am ewyllys da’r bobl tuag at y tywysog.[[cite:dy-will-jasper,b3h-evans-tenby]]",
        "Cipiodd yr Iorciaid Ddinbych, ond nid anghofiodd Siasbar mohoni. Yn 1468, meddir, daeth yn ôl gyda byddin o ddwy fil o Gymry a llosgi’r dref.[[cite:dy-lewis-lords,dy-will-jasper]] Wedi hynny rhoddodd Edward IV arian i’r bwrdeisiaid at ailgodi’r dref a losgwyd yn yr helyntion.[[cite:dy-will-jasper]]",
        "-> person-jasper-tudor.html | Siasbar Tudur",
        "## Dwy dref, ac eglwys Caerlŷr",
        "Roedd yn anodd byw yn yr hen dref ar y bryn. Roedd yn serth, a dŵr yn brin. Pan ddaeth Leland, yn amser Harri VIII, roedd y rhan fwyaf o’r strydoedd o fewn y muriau wedi mynd a phrin bedwar ugain o ddeiliaid tai ar ôl. Roedd y dref newydd islaw, yn nes at ddŵr ac at y ffyrdd, eisoes dair gwaith ei maint, gyda marchnadfa deg a mawr a thyrfa fawr i’w marchnad ddydd Mawrth.[[cite:dy-will-leland]]",
        "Yn 1563 rhoddodd y Frenhines Elisabeth y castell a’r arglwyddiaeth i Robert Dudley, Iarll Caerlŷr, a’i wneud yn Farwn Dinbych.[[cite:dy-lewis-lords]] Cododd neuadd y dref yn y farchnad yn 1572.[[cite:dy-lewis-church]] Yna, yn 1578–9, dechreuodd eglwys newydd fawr o fewn muriau’r dref uchaf, y fwyaf yn ei hoes ac efallai i fod yn eglwys gadeiriol newydd i esgobaeth Llanelwy.[[cite:g24-coflein-leicester-church]] Gosododd y garreg gyntaf ar 1 Mawrth 1579.[[cite:dy-lewis-lords]] Daeth y gwaith i ben yn 1584 am nad oedd arian, ac ni orffennwyd hi erioed: hi oedd yr eglwys fawr gyntaf a ddechreuwyd wedi’r Diwygiad.[[cite:g24-coflein-leicester-church]] Mae ei muriau heb do yn sefyll o hyd o fewn yr hen dref.[[cite:dy-lewis-castle]]",
        "## Gwŷr Dinbych",
        "Tref pobl ryfeddol oedd Dinbych y Tuduriaid. Richard Myddelton o Waenynog oedd llywodraethwr y castell dan Edward VI, Mari ac Elisabeth, ac mae ei bres yn penlinio, gyda’i wraig Jane, yn eglwys Sant Marcella, yr hen eglwys blwyf yn yr Eglwys Wen, filltir o’r dref.[[cite:dy-lewis-church]] Roedd Hugh Myddelton, a aned yn y Galch Hill hanner milltir o’r dref, yn henadur Dinbych yn 1597. Dug yr Afon Newydd i Lundain, a gloddiwyd rhwng 1609 a 1613, a’i urddo’n farchog am hynny, fe’i gwnaed yn farwnig yn 1622 a rhoddodd ddau bastwn seremoni a chwpan arian i’r dref.[[cite:dy-lewis-church]]",
        "-> person-hugh-myddelton.html | Syr Hugh Myddelton a’r Afon Newydd",
        "Roedd Humphrey Llwyd, mab clerc gwaith Castell Dinbych, yn byw o fewn muriau’r castell. Eisteddodd dros y dref yn y senedd a lluniodd y map printiedig cyntaf i ddangos Cymru’n wlad ar ei phen ei hun.[[cite:pt-hllwyd-dwb,g26-mwm-llwyd]] Mae ei gofeb, gyda’i arwyddair, yn Sant Marcella hefyd, ac felly gofeb a godwyd gan Gymdeithas y Gwyneddigion i Dwm o’r Nant, bardd yr anterliwtiau, a fu farw yn 1810.[[cite:dy-lewis-church]]",
        "-> person-twm-or-nant.html | Twm o’r Nant, bardd yr anterliwtiau",
        "-> person-humphrey-llwyd.html | Humphrey Llwyd o Ddinbych, y gwneuthurwr mapiau",
        "## Dinbych dros y brenin",
        "Yn y Rhyfel Cartref y cafodd Dinbych ei hawr orau. Yn 1643 gwnaeth y brenin William Salusbury o’r Rhug, Hen Hosanau Gleision, yn llywodraethwr y castell. Trwsiodd ef ar ei draul ei hun a chodi garsiwn gyda phobl Dinbych a’r boneddigion o amgylch.[[cite:b3i-lewis-denbigh,dy-will-1643,oc-rug-visit]] Pan alwodd Syr Thomas Myddelton, ei gâr ei hun, arno i’w ildio, atebodd nad oedd am fyw yn hwy nag y profai ei hun yn ffyddlon i’w frenin a’i wlad.[[cite:dy-will-1643]]",
        "Wedi ei golled yn Rowton Moor ym Medi 1645, daeth y Brenin Siarl i Ddinbych ac aros dwy noson mewn tŵr o’r castell, a elwid o hynny ymlaen yn Siambr y Brenin.[[cite:b3i-lewis-denbigh]] Ar 1 Tachwedd y flwyddyn honno trechwyd marchogion y brenin gan Thomas Mytton islaw’r muriau, ar Lawnt Dinbych, ond daliodd y castell.[[cite:b3i-lewis-denbigh,dy-will-green]]",
        "Yn Ebrill 1646 dechreuodd y gwarchae mawr. Gwersyllodd byddin Mytton yn yr Eglwys Wen a chodi twmpathau o amgylch y castell i ddryllio Tŵr yr Ellyll a thorri ei ffynnon i ffwrdd, ond safodd y muriau’n gadarn.[[cite:dy-will-april,dy-will-summer]] Ni ildiai Salusbury nes i’r brenin ei hun ddweud wrtho. Daeth y gorchymyn o Newcastle ym Medi, ac ar 26 Hydref 1646 rhoddodd yr allweddi i fyny, bron yr olaf o gaerau’r deyrnas i ddal dros y brenin. Gorymdeithiodd y garsiwn allan â’u baneri’n chwifio a’u drymiau’n curo.[[cite:b3i-lewis-denbigh,dy-will-end]]",
        "-> battle-denbigh-green.html | Lawnt Dinbych a gwarchae mawr 1646",
        "## Wedi’r rhyfeloedd",
        "Arhosodd y castell yn yr hanes ychydig yn hwy. Yn 1648 cadwyd Syr John Owen o Glenennau, a ddaliwyd mewn brwydr ger Bangor, yn garcharor yma.[[cite:bt4-owen-dwb]] Yn fuan wedi’r Adferiad gorchmynnodd Siarl II chwalu ei amddiffynfeydd.[[cite:dy-lewis-lords]] Pan roddodd William III arglwyddiaeth Dinbych i Iarll Portland, deisebodd pobl y dref y Senedd, ac wedi dadlau yn Nhŷ’r Cyffredin tynnwyd y rhodd yn ôl.[[cite:dy-lewis-lords]]",
        "Cafodd yr adfail ddefnydd hapusach. Ar y lawnt fowlio ger y castell, yn edrych dros y Dyffryn cyfan i’r môr, cynhaliwyd Eisteddfod fawr 1828, pan adroddodd y beirdd eu henglynion a chanodd y telynorion islaw muriau’r castell.[[cite:dy-lewis-castle]]",
        "## Ymweld heddiw",
        "Cadw sy’n gofalu am Gastell Dinbych. Rydych yn cerdded i fyny o’r maes parcio ac yn croesi pont y castell dros linell yr hen ffos, yn mynd i mewn dan y porthdy mawr heibio i Dŵr y Carchar, ac yn dod allan i’r ward fewnol. Mae llwybrau graean yn arwain o amgylch yr adfeilion, heibio i furiau’r Siambrau Gwyrdd, a grisiau’n dringo i’r rhodfa ar ben y mur.[[cite:dy-cadw-visit,dy-will-gate]]",
        "O’r castell gallwch ddilyn muriau’r dref, y mae llawer ohonynt yn sefyll o hyd, gyda’u dau borthdy. Porth y Bwrdeisiaid yw’r un sydd wedi goroesi orau, ac mae Tŵr yr Ellyll yn hongian dros ochr ddwyreiniol serth y bryn.[[cite:g24-cadw-denbigh]] O fewn y muriau mae adfeilion tal eglwys Caerlŷr a chapel Sant Hilari, a fu unwaith yn gapel i’r garsiwn.[[cite:dy-lewis-castle,g24-coflein-leicester-church]] Islaw yn y dref mae’r farchnad lle cododd Caerlŷr neuadd y dref, a filltir i ffwrdd yn yr Eglwys Wen mae Sant Marcella’n cadw cofebau Humphrey Llwyd, y Myddeltoniaid a Thwm o’r Nant.[[cite:dy-lewis-church]]",
        "Safwch ar y muriau ac edrych allan dros Ddyffryn Clwyd. Hon oedd gwlad Dafydd, y tir yr aeth i ryfel i’w amddiffyn yn 1282, a’i gipio’n ôl a wnaeth gwŷr Madog yn 1294. Mae’r gaer fechan ar y graig wedi gweld holl hanes Cymru.[[cite:g24-cadw-denbigh,g24-cpat-denbigh]]",
        "## Rhagor am Ddinbych",
        "-> battle-denbigh-green.html | Lawnt Dinbych a gwarchae mawr 1646",
        "-> person-humphrey-llwyd.html | Humphrey Llwyd, gwneuthurwr mapiau Dinbych",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, arglwydd Dinbych",
        "-> event-madog-ap-llywelyns-revolt.html | Gwrthryfel Madog ap Llywelyn",
        "-> town-denbigh.html | Tref Dinbych",
    ],
)
