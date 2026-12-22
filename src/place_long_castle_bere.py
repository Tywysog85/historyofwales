"""Castell y Bere: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with more
pages on its sieges, builders and people). Same format as src/place_long.py. The new sources for the whole Bere set
(the castle and the siege of 1283) are all kept here, prefix yb-. Told proudly as Llywelyn Fawr's castle in
Meirionnydd, a castle of the princes of Gwynedd (EDITORIAL.md)."""
from person_long_common import src
from refs import P

LONG, CITES = {}, {}

_ARCH = "https://archive.org/details/"


def _s(short_en, short_cy, title, by_en, by_cy, note, url=None):
    return src(short_en, short_cy, title, by_en, by_cy, note[0], note[1], url=url)


# ---------------------------------------------------------------- reading-list entries for the set
BRUT_ITHEL = (P, "John Williams ab Ithel (ed. and trans.)", "Brut y Tywysogion, or The Chronicle of the Princes", "Rolls Series, London, 1860",
              "The chronicle of the princes in Welsh and English; under 1221 it tells how Llywelyn began his castle in Meirionnydd.",
              "Cronicl y tywysogion yn Gymraeg ac yn Saesneg; dan 1221 mae’n adrodd sut y dechreuodd Llywelyn ei gastell ym Meirionnydd.")
CHARTER_ROLLS = (P, "Public Record Office", "Calendar of the Charter Rolls, vol. II: Henry III–Edward I, 1257–1300", "HMSO, London, 1906",
                 "The king’s grants, among them the charter of 1284 that made Bere a free borough.",
                 "Grantiau’r brenin, yn eu plith siarter 1284 a wnaeth y Bere yn fwrdeistref rydd.")

# ---------------------------------------------------------------- the sources (yb-)
_CADW = ("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru")
_MORRIS = ("John E. Morris, The Welsh Wars of Edward I (Clarendon Press, Oxford, 1901), Internet Archive",
           "John E. Morris, The Welsh Wars of Edward I (Gwasg Clarendon, Rhydychen, 1901), Internet Archive")
_MURL = _ARCH + "welshwarsofedwar00morr"

CITES["yb-cadw-more"] = _s(
    "Cadw", "Cadw", "More about Castell y Bere", *_CADW,
    ("Distinctive remains of a native Welsh castle, probably begun by Prince Llywelyn ab Iorwerth (‘the Great’) around 1221; a "
     "remote outpost on his southern frontier but vital to his security: it guarded his cattle range, protected the homeland of "
     "Gwynedd and dominated the neighbouring lordship of Meirionnydd; ‘Llywelyn ab Iorwerth was Prince; but cattle were king!’, "
     "for in medieval Wales cattle were as good as currency; the place was so important that Llywelyn was prepared to take it "
     "from his own son Gruffudd in 1221 so that he could begin building a castle; after Llywelyn died his successors continued "
     "to use it; taken by Edward I in 1283, who made alterations and hoped an English frontier town would grow here, which never "
     "happened; the English abandoned the site during an uprising in 1294; today as wild and remote as when Llywelyn first "
     "arrived; it stretches along the summit of a rocky outcrop on the eastern side of the Dysynni valley and once controlled "
     "an important route from the coast at Tywyn north through the mountains towards Dolgellau; the south tower has the "
     "characteristic Welsh apsidal, elongated D-shaped plan, comparable in scale with Ewloe and Carndochan, where such towers "
     "served as keeps; the highly elaborate entrance, with ditches and two gate-towers each with its own drawbridge and probably "
     "portcullis, cannot be matched in any other Welsh castle and would have been technologically advanced for the early 1220s "
     "even by the standards of English fortification.",
     "Olion nodedig castell Cymreig brodorol, a ddechreuwyd yn ôl pob tebyg gan y Tywysog Llywelyn ab Iorwerth (‘Fawr’) tua "
     "1221; allbost anghysbell ar ei ffin ddeheuol ond hanfodol i’w ddiogelwch: gwarchodai ei borfeydd gwartheg, amddiffynnai "
     "famwlad Gwynedd a thra-arglwyddiaethai ar arglwyddiaeth gyfagos Meirionnydd; ‘Llywelyn ab Iorwerth oedd y Tywysog; ond y "
     "gwartheg oedd y brenin!’, oherwydd yng Nghymru’r Oesoedd Canol roedd gwartheg cystal ag arian; roedd y lle mor bwysig nes "
     "bod Llywelyn yn barod i’w gymryd oddi ar ei fab ei hun, Gruffudd, yn 1221 er mwyn dechrau codi castell; wedi marw Llywelyn "
     "parhaodd ei olynwyr i’w ddefnyddio; cipiwyd gan Edward I yn 1283, a’i newidiodd a gobeithio y tyfai tref ffin Seisnig yma, "
     "ond ni ddigwyddodd hynny; gadawodd y Saeson y safle yn ystod gwrthryfel yn 1294; heddiw mor wyllt ac anghysbell ag yr oedd "
     "pan gyrhaeddodd Llywelyn gyntaf; ymestyn ar hyd copa brigiad creigiog ar ochr ddwyreiniol dyffryn Dysynni, a rheolai gynt "
     "ffordd bwysig o’r arfordir yn Nhywyn tua’r gogledd drwy’r mynyddoedd at Ddolgellau; mae gan y tŵr deheuol gynllun apsidaidd "
     "nodweddiadol Gymreig, ar ffurf D hir, i’w gymharu o ran maint ag Ewloe a Charndochan, lle’r oedd tyrau o’r fath yn "
     "orthyrau; ni ellir cyfateb y fynedfa gywrain, gyda ffosydd a dau dŵr porth, pob un â’i bont godi a’i borthcwlis yn ôl pob "
     "tebyg, yn unrhyw gastell Cymreig arall, a byddai wedi bod yn dechnolegol flaengar ar gyfer dechrau’r 1220au hyd yn oed yn "
     "ôl safonau amddiffynfeydd Lloegr."),
    url="https://cadw.gov.wales/more-about-castell-y-bere")

CITES["yb-cadw-visit"] = _s(
    "Cadw", "Cadw", "Castell y Bere: visitor page", *_CADW,
    ("‘Architectural ingenuity and natural advantages combine in a must-visit Welsh-built fortress’; remote but ‘a magnet for "
     "all castle lovers’; strung along a jagged rocky outcrop in the Dysynni valley at the foot of Cader Idris, it is "
     "‘especially good at evoking the spirit and atmosphere of Wales’s native castles’; built by Llywelyn ap Iorwerth to protect "
     "Gwynedd’s southern frontier, begun in 1221 and in use until 1294; free entry, open all year in reasonable daylight hours, "
     "closed 24, 25, 26 December and 1 January; postcode LL36 9TS; near Llanfihangel y Pennant, off the B4405, 6.5 miles "
     "(6.5 miles) north-east of Tywyn; rail: Tywyn, 7 miles; bike: National Cycle Route 8, 2.1 miles; a small car park near the "
     "entrance; a trail through secluded woodland to the main entrance steps; terrain level 4, strenuous; the monument is set "
     "at various heights with steps and short climbs, slippery when wet, with small archways; the well is fenced and filled with "
     "water; dogs welcome.",
     "‘Mae dyfeisgarwch pensaernïol a manteision naturiol yn cyfuno mewn caer Gymreig y mae’n rhaid ymweld â hi’; anghysbell "
     "ond yn denu pawb sy’n caru cestyll; ar hyd brigiad creigiog danheddog yn nyffryn Dysynni wrth droed Cadair Idris, mae’n "
     "arbennig o dda am gyfleu ysbryd ac awyrgylch cestyll brodorol Cymru; codwyd gan Lywelyn ap Iorwerth i amddiffyn ffin "
     "ddeheuol Gwynedd, a’i ddechrau yn 1221 a’i ddefnyddio hyd 1294; mynediad am ddim, ar agor drwy’r flwyddyn yn ystod oriau "
     "golau dydd rhesymol, ar gau 24, 25, 26 Rhagfyr ac 1 Ionawr; cod post LL36 9TS; ger Llanfihangel-y-Pennant, oddi ar y "
     "B4405, 6.5 milltir i’r gogledd-ddwyrain o Dywyn; trên: Tywyn, 7 milltir; beic: Llwybr Beicio Cenedlaethol 8, "
     "2.1 milltir; maes parcio bach ger y fynedfa; llwybr drwy goetir diarffordd at brif risiau’r fynedfa; tir lefel 4, "
     "egnïol; mae’r heneb ar wahanol uchderau gyda grisiau a dringfeydd byr, yn llithrig pan fo’n wlyb, a bwâu bach; mae’r "
     "ffynnon wedi’i ffensio ac yn llawn dŵr; croeso i gŵn."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-y-bere")

CITES["yb-brut-1221"] = _s(
    "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, s.a. 1221, pp. 306–309",
    "John Williams ab Ithel (ed. and trans.), Brut y Tywysogion, or The Chronicle of the Princes (Rolls Series, 1860), Internet Archive",
    "John Williams ab Ithel (gol. a chyf.), Brut y Tywysogion (Rolls Series, 1860), Internet Archive",
    ("Under 1221: a dispute arose between Llywelyn son of Iorwerth and his son Gruffudd over the cantref of Meirionnydd, which "
     "Gruffudd had subdued because of the insults offered to him and his men by that cantref; Llywelyn gathered an army and "
     "went to where Gruffudd was; Gruffudd boldly awaited his father with his troops drawn up; the wise men on both sides saw "
     "the danger and urged Gruffudd to give himself and his goods up to his father’s will, and urged Llywelyn to receive his "
     "son in peace and mercy and to forgo his anger from the bottom of his heart, ‘and thus was it accomplished’; Llywelyn then "
     "took the cantref of Meirionnydd and the commote of Ardudwy from Gruffudd ‘and commenced building a castle therein for "
     "himself’ (Welsh text: ‘A dechreu adeilat castell yndaw a wnaeth idaw ehun’).",
     "Dan 1221: cododd anghydfod rhwng Llywelyn ab Iorwerth a’i fab Gruffudd ynghylch cantref Meirionnydd, a ddarostyngasai "
     "Gruffudd oherwydd y sarhad a wnaed iddo ef a’i wŷr gan y cantref hwnnw; casglodd Llywelyn lu a mynd i’r lle’r oedd "
     "Gruffudd; arhosodd Gruffudd yn eofn am ei dad a’i wŷr yn eu trefn; gwelodd y doethion o bob tu faint y perygl ac annog "
     "Gruffudd i roi ei hun a’i dda yn ewyllys ei dad, ac annog Llywelyn i gymryd ei fab mewn heddwch a thrugaredd a maddau "
     "iddo’i holl lid o ewyllys ei galon, ‘ac felly y gwnaethpwyd’; yna dug Llywelyn gantref Meirionnydd a chwmwd Ardudwy oddi "
     "ar Ruffudd, ‘a dechreu adeilat castell yndaw a wnaeth idaw ehun’."),
    url=_ARCH + "brutytywysogiono00cara")

CITES["yb-lloyd-1221"] = _s(
    "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, p. 687",
    "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Longmans, 1911), Internet Archive",
    "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Longmans, 1911), Internet Archive",
    ("Llywelyn had at first given his son Gruffudd Meirionnydd and Ardudwy, but recalled the gift in 1221 (citing Brut y "
     "Tywysogion); in 1223 Gruffudd was so far in favour again as to command forces acting for Llywelyn in Ystrad Tywi; in "
     "1228 his father held him in Degannwy, where he remained for six years.",
     "Rhoesai Llywelyn Feirionnydd ac Ardudwy i’w fab Gruffudd i ddechrau, ond galwodd y rhodd yn ôl yn 1221 (gan gyfeirio at "
     "Frut y Tywysogion); yn 1223 roedd Gruffudd mewn ffafr eto ac yn arwain lluoedd dros Lywelyn yn Ystrad Tywi; yn 1228 "
     "daliodd ei dad ef yn Negannwy, lle bu am chwe blynedd."),
    url=_ARCH + "historyofwalesfr02lloyuoft")

CITES["yb-pennant"] = _s(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. II, pp. 236–240",
    "Thomas Pennant, Tours in Wales (first published 1778–83; ed. John Rhys, Caernarvon, 1883), Internet Archive",
    "Thomas Pennant, Tours in Wales (cyhoeddwyd gyntaf 1778–83; gol. John Rhys, Caernarfon, 1883), Internet Archive",
    ("Pennant crossed Cader Idris by a steep horse road into the vale of Llanfihangel-y-Pennant; he dined on a great stone "
     "beneath ‘the vast rock Craig y Deryn, or The Rock of Birds, so called from the numbers of corvorants, rock pigeons, and "
     "hawks, which breed on it’, with a great stream of fallen stones at its foot; there the Towyn river narrows into a fertile "
     "vale about two miles long, and near its end is a long high rock, narrow on top, where stood ‘the castle of Teberri’, "
     "extending lengthways over the whole summit, ‘a fortress of great strength and extent’; the most complete room was "
     "thirty-six feet broad and partly cut out of the rock, and in places the precipices, skirted by a wall, formed the defence; "
     "the walls were well built, the stones squared, the mortar of shells and gravel; the whole place so overgrown with bushes "
     "as to make survey very difficult; in the parish of Llanfihangel-y-Pennant, and said to have been defended once by a Coch "
     "or Pennant, ‘The Red of that place’; ‘This probably was the castle Bere belonging to our last Llewelyn’, taken by William "
     "de Valence, and the same that Edward I committed to Robert Fitzwalter, with the liberty of hunting all kinds of wild "
     "beasts in this country.",
     "Croesodd Pennant Gadair Idris ar hyd ffordd geffyl serth i ddyffryn Llanfihangel-y-Pennant; ciniawodd ar garreg fawr dan "
     "‘y graig enfawr Craig y Deryn, neu Graig yr Adar, a elwir felly oherwydd y nifer o fulfrain, colomennod y graig a "
     "hebogiaid sy’n nythu arni’, gyda ffrwd fawr o gerrig wedi cwympo wrth ei throed; yno mae afon Tywyn yn culhau’n ddyffryn "
     "ffrwythlon tua dwy filltir o hyd, a ger ei ben draw mae craig hir uchel, gul ar ei phen, lle safai ‘castell Teberri’, yn "
     "ymestyn ar hyd y copa i gyd, ‘caer o gryfder a maint mawr’; roedd yr ystafell fwyaf cyflawn yn dri deg chwe throedfedd o "
     "led ac yn rhannol wedi’i thorri o’r graig, ac mewn mannau y clogwyni, gyda mur ar eu hymyl, oedd yr amddiffyn; roedd y "
     "muriau wedi’u codi’n dda, y cerrig yn sgwâr, a’r morter o gregyn a graean; y cyfan wedi tyfu’n wyllt â llwyni nes ei "
     "gwneud yn anodd iawn ei arolygu; ym mhlwyf Llanfihangel-y-Pennant, a dywedid iddo gael ei amddiffyn unwaith gan Goch neu "
     "Bennant, ‘Coch y lle hwnnw’; ‘Hwn yn ôl pob tebyg oedd castell y Bere a berthynai i’n Llywelyn olaf’, a gipiwyd gan "
     "William de Valence, a’r un a roddodd Edward I yng ngofal Robert Fitzwalter, gyda’r hawl i hela pob math o fwystfilod "
     "gwyllt yn y wlad hon."),
    url=_ARCH + "toursinwales02penn")

CITES["yb-morris-siege"] = _s(
    "Morris, The Welsh Wars of Edward I", "Morris, The Welsh Wars of Edward I", "The Welsh Wars of Edward I, pp. 191–195", *_MORRIS,
    ("Early in 1283 the English held the Conwy valley, Dolwyddelan, Conwy, Bangor, Caernarfon and Harlech; Dafydd broke from "
     "Snowdonia into the wilder country of Cader Idris and made a new centre of resistance at Bere castle, ‘in a cwm rising out "
     "of the heart of Cader’, commanding the valley and passes and approachable only from the south by Machynlleth; Edward "
     "ordered his feudal lords to meet him at Montgomery early in May, but the forces of William de Valence from Llanbadarn and "
     "Roger l’Estrange from Montgomery were enough, and Edward did not have to come himself; on 28 March Roger Springhouse, "
     "Sheriff of Shropshire, provided 100 woodmen and seventy-two mechanics under four master workmen, with an escort of "
     "eighteen crossbows and 112 foot; Richard de Boys raised 1,000 Shropshire infantry with carters and other workmen; the "
     "sheriff and l’Estrange each had twenty lances, and Peter Corbet and Bogo de Knoville seem to have joined, probably the "
     "Mortimers also; Valence gathered 900 foot at Llanbadarn on 12 April and on the 15th was in camp before Bere with 1,400 "
     "foot, men of Kidwelly and the other marches; two small flying corps scoured the mountains for Dafydd, who had not shut "
     "himself up in the castle; 560 foot went towards Harlech to join Otto de Grandison and secure the coast; relays brought "
     "Valence’s force to 1,060 and l’Estrange’s to 2,000, with barely twenty-five crossbowmen and forty paid horse in all; the "
     "Shropshire foot were put under the South Wales paymaster, so that for the first time in the war their exact strength is "
     "recorded; hemmed in by over 3,000 men and finding Dafydd unable to relieve them, the Welsh of Bere surrendered on 25 "
     "April; Lewis de la Pole, son of the lord of Powys, took command with eight horse, nine crossbows and forty foot; Master "
     "Bertram, an engineer, made good the defences, and new tracks were cut through the forests; for another month the two "
     "leaders, with 1,200 to 2,400 foot and a score of horse each from l’Estrange and from Daubeny of Cardigan, marched up and "
     "down lower Meirionnydd, occupying Tywyn and Cymer Abbey; at the end of May Valence withdrew to Llanbadarn, leaving eight "
     "horse and forty-eight foot there; l’Estrange patrolled Meirionnydd with twenty horse and 100 foot through June; Richard "
     "de Boys was left at Bere with twelve crossbows and twenty-eight archers; the campaign showed considerable skill: from two "
     "bases the English had captured a castle and reduced the district in about two months; Dafydd fled back to Snowdonia; "
     "Edward called north the troops summoned for Bere and filled Snowdon with 7,000 foot from Llanrwst and Betws, 6,000 of "
     "them raised by Hugh de Turberville, and 3,000 to 4,000 were kept searching for Dafydd through May and June.",
     "Ddechrau 1283 daliai’r Saeson ddyffryn Conwy, Dolwyddelan, Conwy, Bangor, Caernarfon a Harlech; torrodd Dafydd o Eryri i "
     "wlad wylltach Cadair Idris a gwneud canolfan wrthsafiad newydd yng nghastell y Bere, ‘mewn cwm yn codi o galon Cadair’, "
     "yn rheoli’r dyffryn a’r bylchau, a dim ond o’r de, drwy Fachynlleth, y gellid dod ato; gorchmynnodd Edward i’w arglwyddi "
     "ffiwdal ei gyfarfod yn Nhrefaldwyn ddechrau Mai, ond roedd lluoedd William de Valence o Lanbadarn a Roger l’Estrange o "
     "Drefaldwyn yn ddigon, ac nid oedd raid i Edward ddod ei hun; ar 28 Mawrth darparodd Roger Springhouse, Siryf Amwythig, 100 "
     "o goedwigwyr a saith deg dau o grefftwyr dan bedwar meistr, gyda gosgordd o ddeunaw bwasaethwr a 112 o wŷr traed; cododd "
     "Richard de Boys 1,000 o wŷr traed Swydd Amwythig gyda cheirtmyn a gweithwyr eraill; roedd gan y siryf a l’Estrange ugain "
     "gwaywffon yr un, ac ymddengys i Peter Corbet a Bogo de Knoville ymuno, a’r Mortimeriaid hefyd yn ôl pob tebyg; casglodd "
     "Valence 900 o wŷr traed yn Llanbadarn ar 12 Ebrill ac ar y 15fed roedd yn gwersylla o flaen y Bere gyda 1,400, gwŷr "
     "Cydweli a’r mersydd eraill; chwiliai dwy fintai fach sydyn y mynyddoedd am Ddafydd, nad oedd wedi cau ei hun yn y castell; "
     "aeth 560 o wŷr traed tua Harlech i ymuno ag Otto de Grandison a diogelu’r arfordir; daeth rhagor â llu Valence i 1,060 a "
     "llu l’Estrange i 2,000, gyda phrin bump ar hugain o fwasaethwyr a deugain o farchogion cyflogedig i gyd; rhoddwyd gwŷr "
     "traed Swydd Amwythig dan dalfeistr De Cymru, fel bod eu union nifer wedi’i gofnodi am y tro cyntaf yn y rhyfel; wedi eu "
     "cau i mewn gan dros 3,000 o wŷr a chanfod na allai Dafydd eu hachub, ildiodd Cymry’r Bere ar 25 Ebrill; cymerodd Lewis "
     "de la Pole, mab arglwydd Powys, yr awenau gydag wyth marchog, naw bwasaethwr a deugain o wŷr traed; atgyweiriodd Meistr "
     "Bertram, peiriannydd, yr amddiffynfeydd, a thorrwyd llwybrau newydd drwy’r coedwigoedd; am fis arall bu’r ddau arweinydd, "
     "gyda 1,200 i 2,400 o wŷr traed ac ugain o farchogion yr un gan l’Estrange a chan Daubeny o Aberteifi, yn gorymdeithio i "
     "fyny ac i lawr Meirionnydd isaf, gan feddiannu Tywyn ac Abaty Cymer; ddiwedd Mai ciliodd Valence i Lanbadarn, gan adael "
     "wyth marchog a deugain ac wyth o wŷr traed yno; bu l’Estrange yn patrolio Meirionnydd gydag ugain marchog a 100 o wŷr "
     "traed drwy Fehefin; gadawyd Richard de Boys yn y Bere gyda deuddeg bwasaethwr ac wyth ar hugain o saethwyr; dangosai’r "
     "ymgyrch fedr sylweddol: o ddwy ganolfan roedd y Saeson wedi cipio castell a darostwng y fro mewn tua deufis; ffodd Dafydd "
     "yn ôl i Eryri; galwodd Edward y milwyr a wysiwyd ar gyfer y Bere tua’r gogledd a llenwi Eryri â 7,000 o wŷr traed o "
     "Lanrwst a Betws, 6,000 ohonynt wedi’u codi gan Hugh de Turberville, a chadwyd 3,000 i 4,000 yn chwilio am Ddafydd drwy "
     "Fai a Mehefin."),
    url=_MURL)

CITES["yb-morris-1284"] = _s(
    "Morris, The Welsh Wars of Edward I", "Morris, The Welsh Wars of Edward I", "The Welsh Wars of Edward I, pp. 198–200", *_MORRIS,
    ("From July 1283 there was no resistance and no need to keep an army in the field; Edward turned to castle-building; "
     "Criccieth and Harlech, Dolwyddelan and Bere were old Welsh fortresses, and this ring of posts round Snowdon became "
     "all-important; in 1284 Walter de Huntercumbe was given the custody of Bere, superseding l’Estrange, and Bere was counted "
     "in the administrative district of Caernarfon, the new capital, rather than Montgomery; in September Edward began a royal "
     "progress through Wales; by November he was on the north coast of Cardigan Bay, where he created Criccieth, Harlech and "
     "Bere free boroughs on the same terms as Flint, Rhuddlan, Conwy and Caernarfon, the constable of each castle to be mayor; "
     "Huntercumbe was reappointed to Bere, with 200 marks and forty men; next year Hugh de Turberville took over Bere.",
     "O Orffennaf 1283 nid oedd gwrthsafiad na galw i gadw byddin yn y maes; trodd Edward at godi cestyll; hen gaerau Cymreig "
     "oedd Cricieth a Harlech, Dolwyddelan a’r Bere, a daeth y cylch hwn o gadarnleoedd o gwmpas Eryri yn holl bwysig; yn 1284 "
     "rhoddwyd y Bere yng ngofal Walter de Huntercumbe, yn lle l’Estrange, a chyfrifid y Bere yn rhan o ardal weinyddol "
     "Caernarfon, y brifddinas newydd, yn hytrach na Threfaldwyn; ym Medi dechreuodd Edward daith frenhinol drwy Gymru; erbyn "
     "Tachwedd roedd ar arfordir gogleddol Bae Ceredigion, lle gwnaeth Gricieth, Harlech a’r Bere yn fwrdeistrefi rhydd ar yr "
     "un telerau â’r Fflint, Rhuddlan, Conwy a Chaernarfon, a chwnstabl pob castell i fod yn faer; penodwyd Huntercumbe eto i’r "
     "Bere, gyda 200 marc a deugain o wŷr; y flwyddyn wedyn cymerodd Hugh de Turberville y Bere."),
    url=_MURL)

CITES["yb-morris-1293"] = _s(
    "Morris, The Welsh Wars of Edward I", "Morris, The Welsh Wars of Edward I", "The Welsh Wars of Edward I, pp. 218–219", *_MORRIS,
    ("Hugh de Turberville took up the deputy justiciarship of North Wales in 1288; he then went back to Bere, where he died in "
     "1293, enjoying privileges that mark the king’s appreciation of his services, and his widow had a pension of £20 a year; "
     "Robert Fitzwalter was then made custodian of Bere.",
     "Cymerodd Hugh de Turberville ddirprwy ustusiaeth Gogledd Cymru yn 1288; yna aeth yn ôl i’r Bere, lle bu farw yn 1293, yn "
     "mwynhau breintiau sy’n dangos gwerthfawrogiad y brenin o’i wasanaeth, a chafodd ei weddw bensiwn o £20 y flwyddyn; yna "
     "gwnaed Robert Fitzwalter yn geidwad y Bere."),
    url=_MURL)

CITES["yb-morris-1294"] = _s(
    "Morris, The Welsh Wars of Edward I", "Morris, The Welsh Wars of Edward I", "The Welsh Wars of Edward I, pp. 243–244, 252–254", *_MORRIS,
    ("The plain cause of the rising of 1294 was the compulsory enlistment of Welshmen for service over the sea: ‘Arms were put "
     "into the hands of the Welsh by the English themselves’; Robert Fitzwalter had left Bere castle; the outbreak at "
     "Cardigan, at Builth and at Bere, each of which castles was blockaded in the absence of its constable, at Denbigh, and at "
     "Caernarfon, where Roger de Pulesdon was killed and the castle destroyed, was simultaneous; important central fortresses "
     "such as Builth and Bere were almost without means of resistance; on 18 October Edward knew that Bere was in danger; the "
     "siege or blockade of Bere was at first serious: Fitzwalter, its custodian, was recalled from the expedition at "
     "Portsmouth, the castle being insufficiently provided for defence; on 27 October Edward wrote anxiously directing the Earl "
     "of Arundel, Fulk FitzWaryn, Roger l’Estrange, Bogo de Knoville and Peter Corbet to relieve Bere, ‘cuius salvationem "
     "cupimus toto corde’ (whose saving we desire with all our heart); the silence of documents and chroniclers alike argues "
     "that the relief was effected; in the north the Welsh were under Madog; Edward, moving by Shrewsbury and probably hearing "
     "that Bere was not in danger, did not turn into Meirionnydd and reached Chester before 5 December.",
     "Achos amlwg codiad 1294 oedd gorfodi Cymry i wasanaethu dros y môr: ‘Rhoddwyd arfau yn nwylo’r Cymry gan y Saeson eu "
     "hunain’; roedd Robert Fitzwalter wedi gadael castell y Bere; roedd y ffrwydrad yn Aberteifi, yn Llanfair-ym-Muallt ac yn "
     "y Bere, pob un o’r cestyll hynny dan warchae yn absenoldeb ei gwnstabl, yn Ninbych, ac yng Nghaernarfon, lle lladdwyd "
     "Roger de Pulesdon a dinistrio’r castell, i gyd ar yr un pryd; roedd caerau canolog pwysig fel Llanfair-ym-Muallt a’r Bere "
     "bron heb fodd i wrthsefyll; ar 18 Hydref gwyddai Edward fod y Bere mewn perygl; roedd y gwarchae ar y Bere yn ddifrifol "
     "i ddechrau: galwyd Fitzwalter, ei geidwad, yn ôl o’r llynges yn Portsmouth, a’r castell heb ddigon o ddarpariaeth i’w "
     "amddiffyn; ar 27 Hydref ysgrifennodd Edward yn bryderus yn gorchymyn i Iarll Arundel, Fulk FitzWaryn, Roger l’Estrange, "
     "Bogo de Knoville a Peter Corbet achub y Bere, ‘cuius salvationem cupimus toto corde’ (y dymunwn ei achub â’n holl "
     "galon); mae tawelwch y dogfennau a’r croniclwyr fel ei gilydd yn awgrymu i’r achub lwyddo; yn y gogledd roedd y Cymry dan "
     "Fadog; aeth Edward drwy Amwythig ac, wedi clywed nad oedd y Bere mewn perygl yn ôl pob tebyg, ni throdd i Feirionnydd a "
     "chyrhaeddodd Gaer cyn 5 Rhagfyr."),
    url=_MURL)

CITES["yb-morris-eagle"] = _s(
    "Morris, The Welsh Wars of Edward I", "Morris, The Welsh Wars of Edward I", "The Welsh Wars of Edward I, Appendix II, p. 309", *_MORRIS,
    ("On the castles of the Welsh princes: the Welsh built in lofty and inaccessible places, while the Normans built chiefly "
     "out in some plain to overawe a district; ‘out of their beat in a grand situation is Bere, which must have presented, when "
     "untouched by decay, the ideal picture of an eagle’s nest dominating its valley’.",
     "Am gestyll tywysogion Cymru: codai’r Cymry mewn mannau uchel ac anodd eu cyrraedd, a’r Normaniaid gan amlaf ar ryw "
     "wastadedd i reoli ardal; ‘allan o’u llwybr mewn lle mawreddog mae’r Bere, a raid ei fod, cyn i’r adfeilio gyffwrdd ag ef, "
     "yn ddarlun perffaith o nyth eryr yn teyrnasu dros ei ddyffryn’."),
    url=_MURL)

CITES["yb-ccr-1284"] = _s(
    "Calendar of Charter Rolls", "Calendar of Charter Rolls", "Calendar of the Charter Rolls, vol. II, pp. 276–277, 279",
    "Public Record Office, Calendar of the Charter Rolls, vol. II, 1257–1300 (HMSO, London, 1906), Internet Archive",
    "Y Swyddfa Gofnodion Gyhoeddus, Calendar of the Charter Rolls, cyf. II, 1257–1300 (HMSO, Llundain, 1906), Internet Archive",
    ("12–13 Edward I (1284): ‘Grant that the town of Bere shall be a free borough in the same terms as in the charter above "
     "touching the town of Aberconewey, saving that the limits in the last clause are from the river of Abermau to the river "
     "of Devy’, printed beside the like grants for Harlech and Criccieth; the Conwy charter makes the men of the town free "
     "burgesses, the constable of the king’s castle for the time being the mayor, sworn to the king and to the burgesses; the "
     "burgesses to choose two bailiffs from among themselves every year at Michaelmas; their own prison, save in cases of life "
     "and limb, which go to the castle; the borough’s lands disafforested; no sheriff to meddle in its pleas save the pleas "
     "of the crown; a gild merchant with a hanse, and no one outside the gild to trade in the town except at the will of the "
     "burgesses.",
     "12–13 Edward I (1284): ‘Caniatâd i dref y Bere fod yn fwrdeistref rydd ar yr un telerau â’r siarter uchod ynghylch tref "
     "Aberconwy, ac eithrio mai o afon Abermaw hyd afon Dyfi y mae’r terfynau yn y cymal olaf’, wedi’i argraffu gyda’r grantiau "
     "tebyg i Harlech a Chricieth; mae siarter Conwy yn gwneud gwŷr y dref yn fwrdeisiaid rhydd, a chwnstabl castell y brenin "
     "ar y pryd yn faer, ar lw i’r brenin ac i’r bwrdeisiaid; y bwrdeisiaid i ddewis dau feili o’u plith bob blwyddyn ar ŵyl "
     "Fihangel; eu carchar eu hunain, ac eithrio achosion bywyd ac aelod, sy’n mynd i’r castell; tiroedd y fwrdeistref yn rhydd "
     "o gyfraith y fforest; dim siryf i ymyrryd yn ei hachosion ac eithrio plediau’r goron; urdd fasnach gyda hans, a neb y tu "
     "allan i’r urdd i fasnachu yn y dref heb ganiatâd y bwrdeisiaid."),
    url=_ARCH + "calendarofcharte02grea")

CITES["yb-archcamb-1850"] = _s(
    "Archaeologia Cambrensis, 1850", "Archaeologia Cambrensis, 1850", "Cambrian Archaeological Association, fourth annual meeting, Dolgellau",
    "Archaeologia Cambrensis, new series, vol. I, no. 4 (October 1850), pp. 317, 332, Internet Archive",
    "Archaeologia Cambrensis, cyfres newydd, cyf. I, rhif 4 (Hydref 1850), tt. 317, 332, Internet Archive",
    ("At the Association’s meeting at Dolgellau in 1850, Mr Wynne, introducing the places to be visited, said that the fort on "
     "Craig Aderyn would repay a visit, and that ‘Bere castle had been visited by Edward I., but had not, excepting perhaps for "
     "a short time during the wars of the Roses, been occupied subsequently’; among the objects shown in the temporary museum "
     "were ‘An iron quoit, from Castell y Bere’ and an iron claw from the same place, the property of H. J. Reveley of "
     "Bryn-y-gwin.",
     "Yng nghyfarfod y Gymdeithas yn Nolgellau yn 1850, dywedodd Mr Wynne, wrth gyflwyno’r mannau i ymweld â hwy, y byddai’r "
     "gaer ar Graig yr Aderyn yn talu am ymweliad, a bod castell y Bere wedi cael ymweliad gan Edward I ond na fu neb yn byw "
     "ynddo wedyn, ac eithrio efallai am gyfnod byr yn ystod Rhyfeloedd y Rhosynnau; ymhlith y pethau a ddangoswyd yn yr "
     "amgueddfa dros dro roedd coeten haearn o Gastell y Bere a chrafanc haearn o’r un lle, eiddo H. J. Reveley o Fryn-y-gwin."),
    url=_ARCH + "sim_archaeologia-cambrensis_1850-10_1_4")


# ---------------------------------------------------------------- the main page
_P = [
    ("Castell y Bere stands on a long, jagged ridge of rock in the Dysynni valley, at the foot of Cadair Idris. Llywelyn ab Iorwerth, Llywelyn Fawr, began it in 1221 to guard the southern frontier of Gwynedd, and it was in use until 1294.[[cite:g05-cadw-ybere,yb-cadw-visit]] Cadw calls it a must-visit Welsh-built fortress, and says that it is especially good at bringing back the spirit and atmosphere of the native castles of Wales.[[cite:yb-cadw-visit]]",
     "Saif Castell y Bere ar grib hir, ddanheddog o graig yn nyffryn Dysynni, wrth droed Cadair Idris. Dechreuodd Llywelyn ab Iorwerth, Llywelyn Fawr, ei godi yn 1221 i warchod ffin ddeheuol Gwynedd, a bu’n cael ei ddefnyddio hyd 1294.[[cite:g05-cadw-ybere,yb-cadw-visit]] Mae Cadw yn ei alw’n gaer Gymreig y mae’n rhaid ymweld â hi, ac yn dweud ei bod yn arbennig o dda am ddod ag ysbryd ac awyrgylch cestyll brodorol Cymru yn ôl yn fyw.[[cite:yb-cadw-visit]]"),
    ("The historian John E. Morris, writing in 1901, said that Bere must once have been ‘the ideal picture of an eagle’s nest dominating its valley’.[[cite:yb-morris-eagle]] This is its whole story: Llywelyn Fawr’s castle in Meirionnydd, a stronghold of the princes, the last stand of Dafydd ap Gruffudd in 1283, Edward’s little borough, the rising of 1294, and the quiet ruin that the valley keeps today.",
     "Dywedodd yr hanesydd John E. Morris, gan ysgrifennu yn 1901, fod rhaid bod y Bere unwaith yn ‘ddarlun perffaith o nyth eryr yn teyrnasu dros ei ddyffryn’.[[cite:yb-morris-eagle]] Dyma ei holl hanes: castell Llywelyn Fawr ym Meirionnydd, un o gadarnleoedd y tywysogion, safiad olaf Dafydd ap Gruffudd yn 1283, bwrdeistref fach Edward, codiad 1294, a’r adfail tawel y mae’r dyffryn yn ei gadw heddiw."),
    ("|| Built | from 1221, by Llywelyn Fawr[[cite:yb-brut-1221,g05-cadw-ybere]]",
     "|| Codwyd | o 1221, gan Lywelyn Fawr[[cite:yb-brut-1221,g05-cadw-ybere]]"),
    ("|| Where | the Dysynni valley, near Llanfihangel-y-Pennant, Meirionnydd[[cite:yb-cadw-visit]]",
     "|| Ble | dyffryn Dysynni, ger Llanfihangel-y-Pennant, Meirionnydd[[cite:yb-cadw-visit]]"),
    ("|| Taken | 25 April 1283, after a siege[[cite:b3g-morris-bere]]",
     "|| Cipiwyd | 25 Ebrill 1283, wedi gwarchae[[cite:b3g-morris-bere]]"),
    ("|| Borough | made a free borough by Edward I, 1284[[cite:yb-ccr-1284,yb-morris-1284]]",
     "|| Bwrdeistref | gwnaed yn fwrdeistref rydd gan Edward I, 1284[[cite:yb-ccr-1284,yb-morris-1284]]"),
    ("|| Care | Cadw; free to visit[[cite:yb-cadw-visit]]",
     "|| Gofal | Cadw; am ddim i ymweld[[cite:yb-cadw-visit]]"),
    ("## Under Cadair Idris",
     "## Dan Gadair Idris"),
    ("Why build a castle here? Cadw’s answer is cattle. In medieval Wales cattle were as good as money, and the Bere guarded Llywelyn’s cattle range, protected the homeland of Gwynedd and towered over the neighbouring lordship of Meirionnydd. ‘Llywelyn ab Iorwerth was Prince,’ Cadw says, ‘but cattle were king!’[[cite:yb-cadw-more]]",
     "Pam codi castell yma? Ateb Cadw yw gwartheg. Yng Nghymru’r Oesoedd Canol roedd gwartheg cystal ag arian, ac roedd y Bere yn gwarchod porfeydd gwartheg Llywelyn, yn amddiffyn mamwlad Gwynedd ac yn teyrnasu dros arglwyddiaeth gyfagos Meirionnydd. ‘Llywelyn ab Iorwerth oedd y Tywysog,’ medd Cadw, ‘ond y gwartheg oedd y brenin!’[[cite:yb-cadw-more]]"),
    ("The castle stretches along the top of a rocky outcrop on the eastern side of the valley. It was a remote outpost, but it was vital to Llywelyn’s security, for it controlled an important road that ran up from the coast at Tywyn, north through the mountains towards Dolgellau.[[cite:yb-cadw-more]]",
     "Mae’r castell yn ymestyn ar hyd copa brigiad creigiog ar ochr ddwyreiniol y dyffryn. Allbost anghysbell ydoedd, ond roedd yn hanfodol i ddiogelwch Llywelyn, oherwydd rheolai ffordd bwysig a redai i fyny o’r arfordir yn Nhywyn, tua’r gogledd drwy’r mynyddoedd at Ddolgellau.[[cite:yb-cadw-more]]"),
    ("Morris saw it as a soldier would. It lay, he wrote, ‘in a cwm rising out of the heart of Cader’, in an ideal position commanding the valley and the passes, and it could be reached only from the south, by way of Machynlleth.[[cite:b3g-morris-bere]] Coflein counts it with Dolwyddelan and Dolbadarn as one of the three castles that Llywelyn began early in the thirteenth century to defend the ways into Eryri.[[cite:lp-dolbadarn-coflein]]",
     "Gwelai Morris ef fel y gwelai milwr. Gorweddai, meddai, ‘mewn cwm yn codi o galon Cadair’, mewn lle delfrydol i reoli’r dyffryn a’r bylchau, a dim ond o’r de, drwy Fachynlleth, y gellid ei gyrraedd.[[cite:b3g-morris-bere]] Mae Coflein yn ei gyfrif gyda Dolwyddelan a Dolbadarn yn un o’r tri chastell a ddechreuodd Llywelyn yn gynnar yn y drydedd ganrif ar ddeg i amddiffyn y ffyrdd i mewn i Eryri.[[cite:lp-dolbadarn-coflein]]"),
    ("A little way down the valley rises Craig yr Aderyn, the Rock of Birds. Thomas Pennant, riding this way for his Tours in Wales, ate his dinner on a great stone beneath it. He wrote that the rock took its name from the cormorants, rock pigeons and hawks that bred on its face, and that a great stream of fallen stones ran out for hundreds of yards from its foot.[[cite:yb-pennant]] Beyond it, he saw, the valley narrowed into a fertile vale about two miles long, and near its end rose the long, high rock of the castle.[[cite:yb-pennant]] There is an old fort on the top of Craig yr Aderyn too, which an antiquary told the Cambrian Archaeological Association in 1850 was well worth a visit.[[cite:yb-archcamb-1850]]",
     "Ychydig i lawr y dyffryn cyfyd Craig yr Aderyn. Bwytaodd Thomas Pennant, wrth farchogaeth y ffordd hon ar gyfer ei Tours in Wales, ei ginio ar garreg fawr oddi tani. Ysgrifennodd mai o’r mulfrain, colomennod y graig a’r hebogiaid a nythai ar ei hwyneb y cafodd y graig ei henw, a bod ffrwd fawr o gerrig wedi cwympo yn rhedeg allan am gannoedd o lathenni o’i throed.[[cite:yb-pennant]] Y tu hwnt iddi, gwelodd fod y dyffryn yn culhau’n ddyffryn ffrwythlon tua dwy filltir o hyd, a ger ei ben draw codai craig hir, uchel y castell.[[cite:yb-pennant]] Mae hen gaer ar ben Craig yr Aderyn hefyd, a dywedodd hynafiaethydd wrth Gymdeithas Hynafiaethau Cymru yn 1850 ei bod yn werth ymweld â hi.[[cite:yb-archcamb-1850]]"),
    ("## 1221: a father and a son",
     "## 1221: tad a mab"),
    ("The castle began with a quarrel in the family of the princes, and a peace. Llywelyn ab Iorwerth had given his son Gruffudd the cantref of Meirionnydd and the commote of Ardudwy.[[cite:yb-lloyd-1221]] In 1221, Brut y Tywysogion says, a dispute arose between them over Meirionnydd, which Gruffudd had brought under his own rule because of the insults that its people had offered to him and to his men.[[cite:yb-brut-1221]]",
     "Dechreuodd y castell gyda ffrae yn nheulu’r tywysogion, a chymod. Rhoesai Llywelyn ab Iorwerth gantref Meirionnydd a chwmwd Ardudwy i’w fab Gruffudd.[[cite:yb-lloyd-1221]] Yn 1221, medd Brut y Tywysogion, cododd anghydfod rhyngddynt ynghylch Meirionnydd, a ddarostyngasai Gruffudd i’w reolaeth ei hun oherwydd y sarhad a wnaed iddo ef a’i wŷr gan bobl y cantref.[[cite:yb-brut-1221]]"),
    ("Llywelyn was angry, gathered an army and marched to where his son was. Gruffudd boldly waited for his father, his men drawn up for battle. Then the wise men on both sides saw how great the danger was. They urged Gruffudd to put himself and all he had into his father’s hands, and they urged Llywelyn to take his son back in peace and mercy and to let go of his anger from the bottom of his heart. ‘And thus was it accomplished,’ says the chronicle.[[cite:yb-brut-1221]]",
     "Digiodd Llywelyn, casglodd lu a gorymdeithio i’r lle’r oedd ei fab. Arhosodd Gruffudd yn eofn am ei dad, a’i wŷr yn eu trefn i ymladd. Yna gwelodd y doethion o bob tu faint y perygl. Anogasant Ruffudd i roi ei hun a’i holl eiddo yn nwylo’i dad, ac anogasant Lywelyn i gymryd ei fab yn ôl mewn heddwch a thrugaredd a maddau ei holl lid o waelod ei galon. ‘Ac felly y gwnaethpwyd,’ medd y cronicl.[[cite:yb-brut-1221]]"),
    ("Then Llywelyn took Meirionnydd and Ardudwy from Gruffudd into his own hands, ‘and commenced building a castle therein for himself’. In the Cymraeg of the chronicle: ‘A dechreu adeilat castell yndaw a wnaeth idaw ehun.’[[cite:yb-brut-1221]] Cadw puts it plainly: the place was so important that Llywelyn was ready to take it from his own son so that he could begin building a castle there, and that castle was Castell y Bere.[[cite:yb-cadw-more]]",
     "Yna cymerodd Llywelyn Feirionnydd ac Ardudwy oddi ar Ruffudd i’w ddwylo’i hun, ‘a dechreu adeilat castell yndaw a wnaeth idaw ehun’, chwedl y cronicl.[[cite:yb-brut-1221]] Mae Cadw yn ei ddweud yn blaen: roedd y lle mor bwysig nes bod Llywelyn yn barod i’w gymryd oddi ar ei fab ei hun er mwyn dechrau codi castell yno, a’r castell hwnnw oedd Castell y Bere.[[cite:yb-cadw-more]]"),
    ("Father and son were not long apart. By 1223, J. E. Lloyd tells us, Gruffudd was in favour again and in command of forces acting for Llywelyn in Ystrad Tywi.[[cite:yb-lloyd-1221]] The castle that their quarrel began would outlive them both.",
     "Ni fu’r tad a’r mab ar wahân yn hir. Erbyn 1223, medd J. E. Lloyd, roedd Gruffudd mewn ffafr eto ac yn arwain lluoedd dros Lywelyn yn Ystrad Tywi.[[cite:yb-lloyd-1221]] Byddai’r castell a ddechreuodd eu ffrae yn para’n hwy na’r ddau ohonynt."),
    ("-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn Fawr, from whom the land was taken",
     "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn Fawr, y cymerwyd y tir oddi arno"),
    ("## The work of Welsh builders",
     "## Gwaith seiri Cymru"),
    ("The castle’s walls follow the rock. Pennant found that it ran lengthways over the whole top of the ridge, ‘a fortress of great strength and extent’.[[cite:yb-pennant]] Coflein records rectangular towers and round towers, and two long D-shaped towers of a kind that is characteristically Welsh.[[cite:lp-ybere-coflein]]",
     "Mae muriau’r castell yn dilyn y graig. Gwelodd Pennant ei fod yn ymestyn ar hyd y grib i gyd, ‘caer o gryfder a maint mawr’.[[cite:yb-pennant]] Mae Coflein yn cofnodi tyrau petryal a thyrau crwn, a dau dŵr hir ar ffurf D, o fath sy’n nodweddiadol Gymreig.[[cite:lp-ybere-coflein]]"),
    ("Cadw singles out the south tower. Its plan is apsidal, a long tower rounded at one end like a letter D, the mark of the castles of the Welsh princes. In size it can be compared with the towers of Ewloe and Carndochan, where towers of this shape served as keeps.[[cite:yb-cadw-more]]",
     "Mae Cadw yn tynnu sylw at y tŵr deheuol. Mae ei gynllun yn apsidaidd, tŵr hir wedi’i grymu ar un pen fel y llythyren D, nod cestyll tywysogion Cymru. O ran maint gellir ei gymharu â thyrau Ewloe a Charndochan, lle’r oedd tyrau o’r ffurf hon yn orthyrau.[[cite:yb-cadw-more]]"),
    ("The gate was something new. A visitor came in past ditches and through two gate-towers, each with its own drawbridge and probably a portcullis. Cadw says that no other Welsh castle can match so sophisticated an entrance, and that even by the standards of English fortification it would have been technologically advanced for the early 1220s.[[cite:yb-cadw-more,g05-cadw-ybere]] The whole design, Cadw says, is a testament to the ingenuity of its Welsh architects.[[cite:g05-cadw-ybere]]",
     "Roedd y porth yn rhywbeth newydd. Deuai ymwelydd heibio i ffosydd a thrwy ddau dŵr porth, pob un â’i bont godi ei hun a phorthcwlis yn ôl pob tebyg. Dywed Cadw na all unrhyw gastell Cymreig arall gyfateb i fynedfa mor soffistigedig, ac y byddai hyd yn oed yn ôl safonau amddiffynfeydd Lloegr wedi bod yn dechnolegol flaengar ar gyfer dechrau’r 1220au.[[cite:yb-cadw-more,g05-cadw-ybere]] Mae’r cynllun cyfan, medd Cadw, yn dyst i ddyfeisgarwch ei benseiri Cymreig.[[cite:g05-cadw-ybere]]"),
    ("Pennant saw the quality of the work even in ruin. The walls that still stood were well built, the stones squared, and the mortar made of shells and gravel. The most complete room he could find was thirty-six feet broad, and part of it had been cut out of the living rock. In some places the cliffs themselves, topped by a wall, were the defence.[[cite:yb-pennant]]",
     "Gwelai Pennant safon y gwaith hyd yn oed yn yr adfail. Roedd y muriau a safai o hyd wedi’u codi’n dda, y cerrig yn sgwâr, a’r morter wedi’i wneud o gregyn a graean. Roedd yr ystafell fwyaf cyflawn y gallai ei chael yn dri deg chwe throedfedd o led, a rhan ohoni wedi’i thorri o’r graig fyw. Mewn rhai mannau y clogwyni eu hunain, gyda mur ar eu pen, oedd yr amddiffyn.[[cite:yb-pennant]]"),
    ("Morris drew the lesson. The Normans, he wrote, built chiefly out on open ground, to overawe a district. The Welsh princes built in high places that were hard to reach, and of all their castles Bere had the grandest setting of all.[[cite:yb-morris-eagle]]",
     "Tynnodd Morris y wers. Codai’r Normaniaid, meddai, gan amlaf ar dir agored, i reoli ardal. Codai tywysogion Cymru mewn mannau uchel ac anodd eu cyrraedd, ac o’u holl gestyll y Bere oedd â’r lleoliad mwyaf mawreddog.[[cite:yb-morris-eagle]]"),
    ("-> person-llywelyn-fawr.html | Llywelyn Fawr, who built it",
     "-> person-llywelyn-fawr.html | Llywelyn Fawr, a’i cododd"),
    ("## A castle of the princes",
     "## Un o gestyll y tywysogion"),
    ("When Llywelyn Fawr was gone, those who came after him kept the castle in use.[[cite:yb-cadw-more]] It came in time to his grandson, Llywelyn ap Gruffudd, Prince of Wales. Pennant called it ‘the castle Bere belonging to our last Llewelyn’.[[cite:yb-pennant]]",
     "Wedi i Lywelyn Fawr fynd, parhaodd y rhai a ddaeth ar ei ôl i ddefnyddio’r castell.[[cite:yb-cadw-more]] Daeth ymhen amser i’w ŵyr, Llywelyn ap Gruffudd, Tywysog Cymru. Galwodd Pennant ef yn ‘gastell y Bere a berthynai i’n Llywelyn olaf’.[[cite:yb-pennant]]"),
    ("Llywelyn ap Gruffudd was betrayed and killed near Builth on 11 December 1282. Lloyd wrote that it was for a far distant generation to see that the last Prince had not lived in vain, for by his life’s work he had helped to build solidly the enduring fabric of Welsh nationality.[[cite:b3g-lloyd-1283]]",
     "Bradychwyd a lladdwyd Llywelyn ap Gruffudd ger Llanfair-ym-Muallt ar 11 Rhagfyr 1282. Ysgrifennodd Lloyd mai cenhedlaeth bell a fyddai’n gweld na fu’r Tywysog olaf fyw yn ofer, oherwydd drwy waith ei fywyd iddo helpu i adeiladu’n gadarn wead parhaol cenedligrwydd Cymru.[[cite:b3g-lloyd-1283]]"),
    ("His brother Dafydd took up the fight, writing as Prince of Wales.[[cite:g05-dwb-dafydd3]] The castles of the princes became the places of his last stand. Edward’s armies took Dolwyddelan in January 1283, then moved on to Conwy in March, while his forces from Anglesey spread out from Bangor to Caernarfon and Harlech.[[cite:b3g-morris-dolwyddelan]]",
     "Cododd ei frawd Dafydd y frwydr, gan ysgrifennu fel Tywysog Cymru.[[cite:g05-dwb-dafydd3]] Daeth cestyll y tywysogion yn fannau ei safiad olaf. Cipiodd byddinoedd Edward Ddolwyddelan yn Ionawr 1283, yna symud ymlaen i Gonwy ym Mawrth, tra ymledai ei luoedd o Fôn o Fangor i Gaernarfon a Harlech.[[cite:b3g-morris-dolwyddelan]]"),
    ("## The last stand of April 1283",
     "## Y safiad olaf, Ebrill 1283"),
    ("Then Dafydd made one more stand. He broke out of Snowdonia into the wilder country of Cadair Idris and made a new centre of resistance at Bere. It seemed, Morris wrote, as if another war had begun, and Edward ordered his feudal lords to meet him at Montgomery early in May.[[cite:b3g-morris-bere]]",
     "Yna gwnaeth Dafydd un safiad arall. Torrodd allan o Eryri i wlad wylltach Cadair Idris a gwneud canolfan wrthsafiad newydd yn y Bere. Ymddangosai, medd Morris, fel petai rhyfel arall wedi dechrau, a gorchmynnodd Edward i’w arglwyddi ffiwdal ei gyfarfod yn Nhrefaldwyn ddechrau Mai.[[cite:b3g-morris-bere]]"),
    ("Two armies came against the castle. From Montgomery came Roger l’Estrange with the men of Shropshire, among them a hundred woodmen to cut roads and seventy-two mechanics under four master workmen. From Llanbadarn came William de Valence, who was in camp before Bere on 15 April with 1,400 foot.[[cite:yb-morris-siege]] Dafydd had not shut himself up in the castle. Small flying columns hunted for him in the mountains, while 560 foot marched off towards Harlech to hold the coast.[[cite:yb-morris-siege]]",
     "Daeth dwy fyddin yn erbyn y castell. O Drefaldwyn daeth Roger l’Estrange gyda gwŷr Swydd Amwythig, yn eu plith gant o goedwigwyr i dorri ffyrdd a saith deg dau o grefftwyr dan bedwar meistr. O Lanbadarn daeth William de Valence, a oedd yn gwersylla o flaen y Bere ar 15 Ebrill gyda 1,400 o wŷr traed.[[cite:yb-morris-siege]] Nid oedd Dafydd wedi cau ei hun yn y castell. Chwiliai mintai fach sydyn amdano yn y mynyddoedd, tra gorymdeithiai 560 o wŷr traed tua Harlech i ddal yr arfordir.[[cite:yb-morris-siege]]"),
    ("The garrison held on until the besiegers numbered more than 3,000. When it was clear that Dafydd could not come down from the mountains to relieve them, the Welsh of Bere surrendered on 25 April 1283.[[cite:b3g-morris-bere,lp-ybere-coflein]]",
     "Daliodd y garsiwn ei dir nes bod y gwarchaewyr yn fwy na 3,000. Pan oedd yn amlwg na allai Dafydd ddod i lawr o’r mynyddoedd i’w hachub, ildiodd Cymry’r Bere ar 25 Ebrill 1283.[[cite:b3g-morris-bere,lp-ybere-coflein]]"),
    ("Dafydd went back to Snowdonia, and in June he was taken and handed over by men of his own tongue.[[cite:g81-morris-1283]] He was put to death at Shrewsbury on 3 October 1283. The Dictionary of Welsh Biography calls him a man of exceptional courage.[[cite:g05-dwb-dafydd3]]",
     "Aeth Dafydd yn ôl i Eryri, ac ym Mehefin fe’i daliwyd a’i drosglwyddo gan wŷr o’i iaith ei hun.[[cite:g81-morris-1283]] Fe’i rhoddwyd i farwolaeth yn Amwythig ar 3 Hydref 1283. Mae’r Bywgraffiadur yn ei alw’n ŵr o ddewrder eithriadol.[[cite:g05-dwb-dafydd3]]"),
    ("-> battle-castell-y-bere.html | The siege of Castell y Bere, April 1283: the whole story",
     "-> battle-castell-y-bere.html | Gwarchae Castell y Bere, Ebrill 1283: yr hanes llawn"),
    ("## Edward’s Bere",
     "## Bere Edward"),
    ("The new masters set to work at once. Lewis de la Pole, son of the lord of Powys, took command with a small garrison. The king’s engineer, Master Bertram, made good the defences, and new tracks were cut through the forests.[[cite:b3g-morris-bere]] By the end of June the English captains had gone home, and Richard de Boys was left at Bere with twelve crossbowmen and twenty-eight longbowmen.[[cite:yb-morris-siege]]",
     "Aeth y meistri newydd ati ar unwaith. Cymerodd Lewis de la Pole, mab arglwydd Powys, yr awenau gyda garsiwn bach. Atgyweiriodd peiriannydd y brenin, Meistr Bertram, yr amddiffynfeydd, a thorrwyd llwybrau newydd drwy’r coedwigoedd.[[cite:b3g-morris-bere]] Erbyn diwedd Mehefin roedd capteiniaid Lloegr wedi mynd adref, a gadawyd Richard de Boys yn y Bere gyda deuddeg bwasaethwr ac wyth ar hugain o saethwyr bwa hir.[[cite:yb-morris-siege]]"),
    ("Edward made changes to the castle.[[cite:yb-cadw-more]] Morris noted that Bere was one of the old Welsh fortresses, with Criccieth, Harlech and Dolwyddelan, that now formed a ring of posts round Snowdon. In 1284 Walter de Huntercumbe was given the keeping of Bere, and it was counted with Caernarfon, the new capital of the north, rather than with Montgomery.[[cite:yb-morris-1284]]",
     "Gwnaeth Edward newidiadau i’r castell.[[cite:yb-cadw-more]] Nododd Morris fod y Bere yn un o’r hen gaerau Cymreig, gyda Chricieth, Harlech a Dolwyddelan, a oedd bellach yn gylch o gadarnleoedd o gwmpas Eryri. Yn 1284 rhoddwyd y Bere yng ngofal Walter de Huntercumbe, a chyfrifid ef gyda Chaernarfon, prifddinas newydd y gogledd, yn hytrach na gyda Threfaldwyn.[[cite:yb-morris-1284]]"),
    ("That autumn Edward made a royal progress through Wales. By November he was on the north coast of Cardigan Bay, and there he made Criccieth, Harlech and Bere free boroughs on the same terms as his new towns in the north. Huntercumbe was named again as keeper of Bere, with 200 marks a year and forty men.[[cite:yb-morris-1284]] An antiquary told the Cambrian Archaeological Association in 1850 that Edward had visited Bere himself.[[cite:yb-archcamb-1850]]",
     "Yr hydref hwnnw aeth Edward ar daith frenhinol drwy Gymru. Erbyn Tachwedd roedd ar arfordir gogleddol Bae Ceredigion, ac yno gwnaeth Gricieth, Harlech a’r Bere yn fwrdeistrefi rhydd ar yr un telerau â’i drefi newydd yn y gogledd. Penodwyd Huntercumbe eto yn geidwad y Bere, gyda 200 marc y flwyddyn a deugain o wŷr.[[cite:yb-morris-1284]] Dywedodd hynafiaethydd wrth Gymdeithas Hynafiaethau Cymru yn 1850 fod Edward wedi ymweld â’r Bere ei hun.[[cite:yb-archcamb-1850]]"),
    ("## A borough without a town",
     "## Bwrdeistref heb dref"),
    ("The grant is on the Charter Roll. It says that the town of Bere shall be a free borough on the same terms as the charter for Conwy, save that its bounds ran from the river of Abermaw, the Mawddach, to the river Dyfi.[[cite:yb-ccr-1284]]",
     "Mae’r grant ar Rôl y Siarteri. Mae’n dweud y bydd tref y Bere yn fwrdeistref rydd ar yr un telerau â siarter Conwy, ac eithrio bod ei therfynau’n rhedeg o afon Abermaw, y Fawddach, hyd afon Dyfi.[[cite:yb-ccr-1284]]"),
    ("Under those terms the constable of the castle was also to be the mayor, sworn to the king and to the burgesses. Every year at Michaelmas the burgesses were to choose two bailiffs from among themselves. They were to have a prison of their own and a gild merchant, and no one outside the gild could trade in the town except by their leave.[[cite:yb-ccr-1284]]",
     "Dan y telerau hynny roedd cwnstabl y castell hefyd i fod yn faer, ar lw i’r brenin ac i’r bwrdeisiaid. Bob blwyddyn ar ŵyl Fihangel roedd y bwrdeisiaid i ddewis dau feili o’u plith. Roeddent i gael eu carchar eu hunain ac urdd fasnach, ac ni allai neb y tu allan i’r urdd fasnachu yn y dref heb eu caniatâd.[[cite:yb-ccr-1284]]"),
    ("The charter gave the town everything but people. Edward hoped that an English frontier town would grow up beside the castle, Cadw says, but it never happened.[[cite:yb-cadw-more]]",
     "Rhoddodd y siarter bopeth i’r dref ond pobl. Gobeithiai Edward y tyfai tref ffin Seisnig wrth ymyl y castell, medd Cadw, ond ni ddigwyddodd hynny erioed.[[cite:yb-cadw-more]]"),
    ("The castle still had its keepers. Hugh de Turberville took it over in 1285.[[cite:yb-morris-1284]] After a time as deputy justiciar of North Wales he went back to Bere, and he died there in 1293. Robert Fitzwalter then became its keeper.[[cite:yb-morris-1293]] Pennant read in the old rolls that Edward gave Fitzwalter the castle together with the liberty of hunting all kinds of wild beasts in this country.[[cite:yb-pennant]]",
     "Roedd gan y castell ei geidwaid o hyd. Cymerodd Hugh de Turberville ef yn 1285.[[cite:yb-morris-1284]] Wedi cyfnod yn ddirprwy ustus Gogledd Cymru aeth yn ôl i’r Bere, a bu farw yno yn 1293. Yna daeth Robert Fitzwalter yn geidwad arno.[[cite:yb-morris-1293]] Darllenodd Pennant yn yr hen roliau i Edward roi’r castell i Fitzwalter ynghyd â’r hawl i hela pob math o fwystfilod gwyllt yn y wlad hon.[[cite:yb-pennant]]"),
    ("## 1294: the rising of Madog ap Llywelyn",
     "## 1294: codiad Madog ap Llywelyn"),
    ("Ten years after the conquest, Wales rose again. In 1294 Edward was enlisting Welshmen by force to serve in his war in Gascony. Morris wrote that this was the plain cause of the rising: ‘Arms were put into the hands of the Welsh by the English themselves.’[[cite:yb-morris-1294]]",
     "Ddeng mlynedd wedi’r goncwest, cododd Cymru eto. Yn 1294 roedd Edward yn gorfodi Cymry i wasanaethu yn ei ryfel yng Ngwasgwyn. Ysgrifennodd Morris mai dyna achos amlwg y codiad: ‘Rhoddwyd arfau yn nwylo’r Cymry gan y Saeson eu hunain.’[[cite:yb-morris-1294]]"),
    ("Bere was caught off guard. Its keeper, Robert Fitzwalter, had left the castle to join the king’s fleet at Portsmouth. The rising broke out at the same moment at Cardigan, at Builth and at Bere, and each of those castles was blockaded while its constable was away. At Caernarfon the sheriff, Roger de Pulesdon, was killed and the castle wrecked. In Morris’s judgement, Bere was almost without the means to resist.[[cite:yb-morris-1294]]",
     "Daliwyd y Bere yn ddiarwybod. Roedd ei geidwad, Robert Fitzwalter, wedi gadael y castell i ymuno â llynges y brenin yn Portsmouth. Torrodd y codiad allan ar yr un pryd yn Aberteifi, yn Llanfair-ym-Muallt ac yn y Bere, a rhoddwyd gwarchae ar bob un o’r cestyll hynny tra oedd ei gwnstabl i ffwrdd. Yng Nghaernarfon lladdwyd y siryf, Roger de Pulesdon, a dinistriwyd y castell. Ym marn Morris, roedd y Bere bron heb fodd i wrthsefyll.[[cite:yb-morris-1294]]"),
    ("In the north the Welsh were led by Madog ap Llywelyn.[[cite:yb-morris-1294]] By 18 October Edward knew that Bere was in danger. On 27 October he wrote anxiously to the Earl of Arundel, Fulk FitzWarin, Roger l’Estrange, Bogo de Knoville and Peter Corbet, ordering them to march to save Bere, ‘whose saving we desire with all our heart’.[[cite:yb-morris-1294]]",
     "Yn y gogledd roedd y Cymry dan arweiniad Madog ap Llywelyn.[[cite:yb-morris-1294]] Erbyn 18 Hydref gwyddai Edward fod y Bere mewn perygl. Ar 27 Hydref ysgrifennodd yn bryderus at Iarll Arundel, Fulk FitzWarin, Roger l’Estrange, Bogo de Knoville a Peter Corbet, yn gorchymyn iddynt orymdeithio i achub y Bere, ‘y dymunwn ei achub â’n holl galon’.[[cite:yb-morris-1294]]"),
    ("Morris thought that the relief must have got through, because the records and the chroniclers alike fall silent about Bere. When Edward marched north to Chester before 5 December, he probably heard that it was no longer in danger, for he did not turn aside into Meirionnydd.[[cite:yb-morris-1294]]",
     "Credai Morris fod rhaid bod yr achub wedi llwyddo, oherwydd mae’r cofnodion a’r croniclwyr fel ei gilydd yn tewi am y Bere. Pan orymdeithiodd Edward tua’r gogledd i Gaer cyn 5 Rhagfyr, clywsai yn ôl pob tebyg nad oedd mewn perygl mwyach, oherwydd ni throdd i Feirionnydd.[[cite:yb-morris-1294]]"),
    ("But the castle’s working life was over. Cadw says that the English abandoned the site during the rising, and Coflein that neither castle nor borough was used after the Welsh rising of 1294–5.[[cite:yb-cadw-more,lp-ybere-coflein]] Llywelyn Fawr’s eagle’s nest had outlasted the conquest by just eleven years.",
     "Ond roedd oes waith y castell ar ben. Dywed Cadw i’r Saeson adael y safle yn ystod y codiad, a Coflein na ddefnyddiwyd y castell na’r fwrdeistref wedi codiad Cymreig 1294–5.[[cite:yb-cadw-more,lp-ybere-coflein]] Unarddeg mlynedd yn unig y parodd nyth eryr Llywelyn Fawr wedi’r goncwest."),
    ("-> person-madog-ap-llywelyn.html | Madog ap Llywelyn, who led the rising",
     "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn, a arweiniodd y codiad"),
    ("-> event-madog-ap-llywelyns-revolt.html | The rising of 1294–95",
     "-> event-madog-ap-llywelyns-revolt.html | Codiad 1294–95"),
    ("## Ruin and rediscovery",
     "## Adfail ac ailddarganfod"),
    ("For more than five hundred years the castle sank back into its hillside. An antiquary told the Cambrian Archaeological Association in 1850 that, apart perhaps from a short time in the Wars of the Roses, no one had lived in it after Edward’s day.[[cite:yb-archcamb-1850]]",
     "Am fwy na phum can mlynedd suddodd y castell yn ôl i’w lethr. Dywedodd hynafiaethydd wrth Gymdeithas Hynafiaethau Cymru yn 1850 na fu neb yn byw ynddo wedi dyddiau Edward, ac eithrio efallai am gyfnod byr yn Rhyfeloedd y Rhosynnau.[[cite:yb-archcamb-1850]]"),
    ("When Pennant came, the whole place was so overgrown with bushes that he could hardly survey it. The people of the parish called it Teberri, and said that it had once been held by a Coch, ‘the Red’ of Pennant. Pennant worked out that this was probably the castle of Bere of the last Llywelyn, taken by William de Valence in the last war.[[cite:yb-pennant]]",
     "Pan ddaeth Pennant, roedd y lle i gyd wedi tyfu’n wyllt â llwyni nes mai prin y gallai ei arolygu. Teberri y galwai pobl y plwyf ef, a dywedent iddo gael ei ddal unwaith gan Goch, ‘Coch’ Pennant. Casglodd Pennant mai hwn yn ôl pob tebyg oedd castell y Bere a berthynai i’r Llywelyn olaf, a gipiwyd gan William de Valence yn y rhyfel olaf.[[cite:yb-pennant]]"),
    ("In 1850 the Cambrian Archaeological Association met at Dolgellau. Among the things shown in its museum were an iron quoit and an iron claw from Castell y Bere, lent by H. J. Reveley of Bryn-y-gwin.[[cite:yb-archcamb-1850]] The next year, 1851, the ruins were cleared, and in the castle well the diggers found Roman pottery and coins.[[cite:lp-ybere-coflein]]",
     "Yn 1850 cyfarfu Cymdeithas Hynafiaethau Cymru yn Nolgellau. Ymhlith y pethau a ddangoswyd yn ei hamgueddfa roedd coeten haearn a chrafanc haearn o Gastell y Bere, a fenthyciwyd gan H. J. Reveley o Fryn-y-gwin.[[cite:yb-archcamb-1850]] Y flwyddyn wedyn, 1851, cliriwyd yr adfeilion, ac yn ffynnon y castell cafodd y cloddwyr grochenwaith a darnau arian Rhufeinig.[[cite:lp-ybere-coflein]]"),
    ("Today the castle is in the care of Cadw. Cadw says that it is as wild and remote as it was when Llywelyn first came here.[[cite:yb-cadw-more,yb-cadw-visit]]",
     "Heddiw mae’r castell yng ngofal Cadw. Dywed Cadw ei fod mor wyllt ac anghysbell ag yr oedd pan ddaeth Llywelyn yma gyntaf.[[cite:yb-cadw-more,yb-cadw-visit]]"),
    ("## The valley of Mary Jones",
     "## Dyffryn Mary Jones"),
    ("The castle stands near Llanfihangel-y-Pennant, and the same parish was the home of Mary Jones, at the foot of Cadair Idris.[[cite:yb-cadw-visit,g13-cadw-maryjones]] She was born in December 1784 to poor weavers at Ty’n-y-ddôl. She learned to read in the school that Thomas Charles’s teacher John Ellis kept at Abergynolwyn, and she saved for years to buy a Welsh Bible.[[cite:g13-james-bala]]",
     "Saif y castell ger Llanfihangel-y-Pennant, a’r un plwyf oedd cartref Mary Jones, wrth droed Cadair Idris.[[cite:yb-cadw-visit,g13-cadw-maryjones]] Fe’i ganed ym mis Rhagfyr 1784 i wehyddion tlawd yn Nhy’n-y-ddôl. Dysgodd ddarllen yn yr ysgol a gadwai John Ellis, athro Thomas Charles, yn Abergynolwyn, a chynilodd am flynyddoedd i brynu Beibl Cymraeg.[[cite:g13-james-bala]]"),
    ("In 1800 she walked to Bala to buy it, and her journey led to the founding of the British and Foreign Bible Society.[[cite:g13-james-bala,g47-cambrian-mjpc,g13-cadw-maryjones]] Mary died at Bryn-crug in December 1864 and is buried there. A monument with an open Bible stands in the ruins of her old home at Ty’n-y-ddôl, and her own Bible is kept in the Bible Society’s archives at Cambridge University Library.[[cite:g13-james-bala,g13-cadw-maryjones,g13-cam-maryjones]]",
     "Yn 1800 cerddodd i’r Bala i’w brynu, ac arweiniodd ei thaith at sefydlu’r Feibl Gymdeithas Frutanaidd a Thramor.[[cite:g13-james-bala,g47-cambrian-mjpc,g13-cadw-maryjones]] Bu farw Mary ym Mryn-crug ym mis Rhagfyr 1864 ac fe’i claddwyd yno. Saif cofeb â Beibl agored yn adfeilion ei hen gartref yn Nhy’n-y-ddôl, a chedwir ei Beibl ei hun yn archifau’r Feibl Gymdeithas yn Llyfrgell Prifysgol Caergrawnt.[[cite:g13-james-bala,g13-cadw-maryjones,g13-cam-maryjones]]"),
    ("-> person-mary-jones.html | Mary Jones, the girl who walked for a Bible",
     "-> person-mary-jones.html | Mary Jones, y ferch a gerddodd am Feibl"),
    ("## Visiting Castell y Bere",
     "## Ymweld â Chastell y Bere"),
    ("The castle is near Llanfihangel-y-Pennant, off the B4405, about six and a half miles north-east of Tywyn; the postcode is LL36 9TS. The nearest station is Tywyn, seven miles away, and National Cycle Route 8 passes about two miles off. Entry is free, and it is open all year in reasonable daylight hours, except on 24, 25 and 26 December and 1 January.[[cite:yb-cadw-visit]]",
     "Mae’r castell ger Llanfihangel-y-Pennant, oddi ar y B4405, tua chwe milltir a hanner i’r gogledd-ddwyrain o Dywyn; y cod post yw LL36 9TS. Yr orsaf agosaf yw Tywyn, saith milltir i ffwrdd, ac mae Llwybr Beicio Cenedlaethol 8 yn mynd heibio tua dwy filltir i ffwrdd. Mae mynediad am ddim, ac mae ar agor drwy’r flwyddyn yn ystod oriau golau dydd rhesymol, ac eithrio 24, 25 a 26 Rhagfyr ac 1 Ionawr.[[cite:yb-cadw-visit]]"),
    ("There is a small car park near the entrance, and from it a trail leads through quiet woodland to the castle steps. Inside, the castle climbs the rock in layers, with steps, short climbs and small arched passages, and Cadw rates the walk as strenuous. Wear good shoes, for the ground can be muddy and the old steps slippery in the wet. The well is fenced off and still holds water. Dogs are welcome.[[cite:yb-cadw-visit]]",
     "Mae maes parcio bach ger y fynedfa, ac oddi yno mae llwybr yn arwain drwy goetir tawel at risiau’r castell. Y tu mewn, mae’r castell yn dringo’r graig fesul haen, gyda grisiau, dringfeydd byr a bwâu bach, ac mae Cadw yn rhoi’r daith yn egnïol. Gwisgwch esgidiau da, oherwydd gall y tir fod yn fwdlyd a’r hen risiau’n llithrig yn y glaw. Mae’r ffynnon wedi’i ffensio ac yn dal dŵr o hyd. Mae croeso i gŵn.[[cite:yb-cadw-visit]]"),
    ("## More on Castell y Bere",
     "## Rhagor am Gastell y Bere"),
    ("The story of the castle runs on into other pages: the siege of 1283 told in full, the last war of the princes, and the other castles of Llywelyn Fawr.",
     "Mae hanes y castell yn parhau mewn tudalennau eraill: gwarchae 1283 yn llawn, rhyfel olaf y tywysogion, a chestyll eraill Llywelyn Fawr."),
    ("-> battle-castell-y-bere.html | The siege of Castell y Bere, April 1283",
     "-> battle-castell-y-bere.html | Gwarchae Castell y Bere, Ebrill 1283"),
    ("-> event-dafydd-fights-on.html | Dafydd fights on: the last war of the princes",
     "-> event-dafydd-fights-on.html | Dafydd yn ymladd ymlaen: rhyfel olaf y tywysogion"),
    ("-> place-dolwyddelan.html | Castell Dolwyddelan, Llywelyn Fawr’s castle in the Lledr valley",
     "-> place-dolwyddelan.html | Castell Dolwyddelan, castell Llywelyn Fawr yn Nyffryn Lledr"),
    ("-> place-dolbadarn.html | Castell Dolbadarn, above Llyn Padarn",
     "-> place-dolbadarn.html | Castell Dolbadarn, uwchben Llyn Padarn"),
    ("-> place-cymer.html | Cymer Abbey, on the north side of Cadair Idris",
     "-> place-cymer.html | Abaty Cymer, ar ochr ogleddol Cadair Idris"),
]

LONG["ybere"] = dict(en=[a for a, b in _P], cy=[b for a, b in _P])
