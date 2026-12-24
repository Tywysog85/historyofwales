"""The fuller place pages, monuments of Wales, batch 40, part 93 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled standing stones of the uplands of old Radnorshire and
the Irfon valley of old Breconshire: Cwm y Saeson Standing Stone (RD119, community of St Harmon, as Cadw gives it), Llyn
Dwr Standing Stone (RD160, Abbey Cwmhir), Cambrian Factory Standing Stone (BR132, Llanwrtyd Wells) and Cwm Irfon
Standing Stone (BR264, Llanwrtyd Wells). Page id "standing-stones-of-st-harmon-abbey-cwmhir-and-llanwrtyd", pinned at
Cwm y Saeson.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night40.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered for these four, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Jonathan Williams, The History of Radnorshire (1859), pp. 230-231 (Abbey Cwmhir) and pp. 237-240
(St Harmon); Samuel Lewis, A Topographical Dictionary of Wales (1834), 'Harmon (St.)', 'Abbey Cwm Hir' and 'Llanwrtyd';
Lewis Davies, Radnorshire (1912), pp. 29, 98 (page image checked), 107 and 152 (page image checked); Giraldus
Cambrensis, The Itinerary through Wales, translated by Sir Richard Colt Hoare (Everyman, 1908), pp. 15-16; Theophilus
Jones, A History of the County of Brecknock, Glanusk edition, vol. 2 (1909), pp. 214-216, 'Llanwrtyd'; J. E. Lloyd, A
History of Wales, vol. 2 (1911), pp. 594-595 and 762-763. Word meanings from Geiriadur Prifysgol Cymru by the existing
keys m38-gpc-sais, m14-gpc-cwm, m16-gpc-nant, m29-gpc-llyn, m74-gpc-dwr and m81-gpc-rhyd, and Davies's list of
Radnorshire menhirs by the existing key m85-davies-menhirs.
Care taken: Cadw's "probably" stays for every Bronze Age date; measurements are Cadw's own; the 1913 tradition of twelve
more stones is told as Cadw tells it (the 1913 Radnorshire Inventory itself was not found on the Internet Archive). The
Nant-y-Saeson stones of Williams and Davies are told in their own words and not matched to Cadw's two stones at Cwm y
Saeson: only the shared name is noted. Lloyd's account of 1282 is used only for the date, the Irfon and the burial at
Cwm Hir (site story: the betrayal at Aberedw and Builth; no name of the killer is given). Lewis's 1143 foundation and
1401 entries for the abbey are left out (site date 1176, from Lloyd). The woollen factory Lewis saw in Llanwrtyd is not
said to be the Cambrian Factory that names the stone. No stone is said to be aligned on anything. Gwyn son of Llywelyn,
whom Williams placed on the moor of St Harmon, is left out.
Distances from lat/lon (Cadw: Cwm y Saeson 52.38073,-3.54291; Llyn Dwr 52.31626,-3.39846; Cambrian Factory 52.11407,
-3.62981; Cwm Irfon 52.13507,-3.66930; towns_geo: Rhayader 52.3015,-3.5115, Llanidloes 52.4498,-3.54, Builth Wells
52.1494,-3.4047, Llandrindod Wells 52.2416,-3.3787; site places: Abbey Cwmhir 52.331,-3.390, Maen Serth 52.31687,
-3.55199, Llanwrthwl stone 52.26206,-3.50224): Cwm y Saeson to Rhayader 5.6 SSE (166), so the stone is 5.6 miles NNW
of Rhayader; Cwm y Saeson to Llanidloes 4.8 N (1); Cwm y Saeson to Maen Serth 4.4 S (185); Cwm y Saeson to Llyn Dwr
7.6 SE (126); Llyn Dwr to Abbey Cwmhir 1.1 NNE (19), so the stone is 1.1 miles SSW of the abbey; Llyn Dwr to Rhayader
4.9 WSW (258), so the stone is 4.9 miles ENE of Rhayader; Llyn Dwr to Llandrindod Wells 5.2 S (171), so the stone is
5.2 miles N of Llandrindod; Cambrian Factory to Cwm Irfon 2.2 NW (311); Cambrian Factory to Builth Wells 9.9 ENE (76),
so the stone is 9.9 miles WSW of Builth; Cambrian Factory to Llyn Dwr 17.1 NE (35); Cambrian Factory to Cwm y Saeson
18.8 NNE (11); Cambrian Factory to the Llanwrthwl stone 11.6 NNE (28).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m93-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_WILB = ("Jonathan Williams (scan on the Internet Archive)", "Jonathan Williams (sgan ar yr Internet Archive)")
_WIL = "Jonathan Williams, The History of Radnorshire (Tenby: R. Mason, 1859)"
_DAVB = ("Lewis Davies (scan on the Internet Archive)", "Lewis Davies (sgan ar yr Internet Archive)")
_DAV = "Lewis Davies, Radnorshire, Cambridge County Geographies (Cambridge: Cambridge University Press, 1912)"
_LEWB = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_TJ = "Theophilus Jones, A History of the County of Brecknock, Glanusk edition, volume 2 (Brecknock, 1909)"
_TJB = ("Theophilus Jones (scan on the Internet Archive)", "Theophilus Jones (sgan ar yr Internet Archive)")
_LLY = "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. 2 (London, 1911)"
_LLYB = ("John Edward Lloyd (scan on the Internet Archive)", "John Edward Lloyd (sgan ar yr Internet Archive)")

_CS = "m93-cadw-cwmysaeson"
_LD = "m93-cadw-llyndwr"
_CF = "m93-cadw-cambrianfactory"
_CI = "m93-cadw-cwmirfon"
_WH = "m93-williams-stharmon"
_WC = "m93-williams-cwmhir"
_LH = "m93-lewis-stharmon"
_LA = "m93-lewis-abbeycwmhir"
_LL = "m93-lewis-llanwrtyd"
_DQ = "m93-davies-quartet"
_DH = "m93-davies-stharmon"
_DC = "m93-davies-churches"
_DR = "m93-davies-marteg"
_GI = "m93-gerald-staff"
_JL = "m93-jones-llanwrtyd"
_YC = "m93-lloyd-cwmhir"
_Y2 = "m93-lloyd-1282"
_DM = "m85-davies-menhirs"
_GSA = "m38-gpc-sais"
_GCW = "m14-gpc-cwm"
_GNA = "m16-gpc-nant"
_GLL = "m29-gpc-llyn"
_GDW = "m74-gpc-dwr"
_GRH = "m81-gpc-rhyd"
_RAD = _CS + "," + _LD
_BRE = _CF + "," + _CI
_ALL = _RAD + "," + _BRE


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CS] = src(
    "Cadw: RD119", "Cadw: RD119", "Cwm y Saeson Standing Stone, St Harmon, scheduled monument RD119", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The Cwm y Saeson Standing Stone sits on nearly level ground on the northern side of the bottom of a small east–west valley, at the point where it passes between distinctive steep hills. The stone is c. 2.15 m wide north-west to south-east by c. 0.42 m at the base and c. 1.8 m high; it tapers somewhat towards the top. A second stone, measuring c. 2.23 m by 0.93 m by 0.15 m thick (as now seen), lies prostrate at the foot of the first, on its eastern side; the stones may originally have formed a pair. A hollow way, which is probably later in date, runs east–west to the north of the stones. In 1913 a local tradition was recorded suggesting that there may originally have been another 12 standing stones in this valley.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Saif maen hir Cwm y Saeson ar dir bron yn wastad ar ochr ogleddol gwaelod cwm bach sy’n rhedeg o’r dwyrain i’r gorllewin, yn y man lle mae’n mynd rhwng bryniau serth amlwg. Mae’r maen tua 2.15 m o led o’r gogledd-orllewin i’r de-ddwyrain wrth tua 0.42 m yn ei fôn, a thua 1.8 m o uchder; mae’n meinhau rywfaint tua’r brig. Mae ail faen, tua 2.23 m wrth 0.93 m ac 0.15 m o drwch (fel y’i gwelir yn awr), yn gorwedd ar ei hyd wrth droed y cyntaf, ar ei ochr ddwyreiniol; efallai mai pâr oedd y meini yn wreiddiol. Mae ffordd bant, sydd yn ôl pob tebyg yn ddiweddarach, yn rhedeg o’r dwyrain i’r gorllewin i’r gogledd o’r meini. Yn 1913 cofnodwyd traddodiad lleol a awgrymai y gallai fod 12 maen hir arall yn y cwm hwn yn wreiddiol.",
    url=_AM + "129271-cwm-y-saeson-standing-stone-st-harmon")
CITES[_LD] = src(
    "Cadw: RD160", "Cadw: RD160", "Llyn Dwr Standing Stone, Abbey Cwmhir, scheduled monument RD160", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). It measures c. 0.45 m by 0.45 m and stands to a height of c. 0.75 m, located less than 100 m from a prominent Bronze Age cairn (RD161).",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’n mesur tua 0.45 m wrth 0.45 m ac yn sefyll tua 0.75 m o uchder, lai na 100 m o garnedd amlwg o’r Oes Efydd (RD161).",
    url=_AM + "130351-llyn-dwr-standing-stone-abbey-cwmhir")
CITES[_CF] = src(
    "Cadw: BR132", "Cadw: BR132", "Cambrian Factory Standing Stone, Llanwrtyd Wells, scheduled monument BR132", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The standing stone measures 2.4 m high by 1 m wide and 0.8 m deep and is surrounded by small stones, possibly packing stones. It is located on a ridge with views in all directions.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen hir yn mesur 2.4 m o uchder, 1 m o led a 0.8 m o ddyfnder, ac mae cerrig bach o’i gwmpas, cerrig dal efallai. Saif ar gefnen â golygfeydd i bob cyfeiriad.",
    url=_AM + "128520-cambrian-factory-standing-stone-llanwrtyd-wells")
CITES[_CI] = src(
    "Cadw: BR264", "Cadw: BR264", "Cwm Irfon Standing Stone, Llanwrtyd Wells, scheduled monument BR264", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC) and is set within a field bank. The stone is rhomboidal in form and measures 1.2 m x 1 m in plan and stands to a height of 1.35 m above the bank. A smaller stone is located 2.3 m to the north, measuring 0.7 m x 0.7 m in plan and standing to a height of 0.7 m.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), wedi’i osod mewn clawdd cae. Mae’r maen ar ffurf rhombws ac yn mesur 1.2 m x 1 m ar ei gynllun, ac yn sefyll 1.35 m uwchben y clawdd. Mae maen llai 2.3 m i’r gogledd, yn mesur 0.7 m x 0.7 m ar ei gynllun ac yn sefyll 0.7 m o uchder.",
    url=_AM + "129257-cwm-irfon-standing-stone-llanwrtyd-wells")
CITES[_WH] = src(
    "Williams, History of Radnorshire, pp. 237–240", "Williams, History of Radnorshire, tt. 237–240", _WIL + ", pp. 237–240, ‘St. Harmon’", *_WILB,
    "‘This parish contains numerous druidical relics, rude fortifications, and sepulchral memorials, such as distinguished the ancient inhabitants of Siluria.’ ‘Contiguous to Nant-y-Saeson is a single stone of huge dimensions, placed erect in the earth, and also two large and two small stones arranged quadrangularly, named “Dau fraich, a dau law,” that is, the two arms and the two hands, near to a place called Hendrew.’ ‘On the verge of the common named “Waun Marteg,” and near to the river of that name, are three tumuli, placed in a triangular position.’ ‘There is also, on the bank of the river Marteg, at the eastern extremity of the parish, near to the confines of the parish of Llanbister, a remarkable and conspicuous tumulus named Bedd Garmon, i. e., the grave of Garmon, where perhaps the tutelary saint of this parish, or of some person of that name of distinguished note, lies interred.’ ‘tradition has transmitted an account that St. Garmon had an hermitage adjoining to the church-yard of this parish.’ In 1747 ‘in all its churches Divine Service was performed in that tongue alone’; the church of St Harmon ‘remains in the present day the only one in which Christian worship is celebrated, and religious instruction dispensed, in the aboriginal language of Britain.’ The church stands ‘on the right bank of the river Marteg, nearly in the centre of the parish’; the people of the parish preserved in their church ‘with holy reverence, the pastoral staff, or crook, of St. Curig’.",
    "Mae’r plwyf hwn yn cynnwys llawer o greiriau derwyddol, amddiffynfeydd garw a chofebion beddrod, fel y rhai a nodweddai hen drigolion Siluria. Gerllaw Nant-y-Saeson mae un maen anferth wedi’i osod ar ei sefyll yn y ddaear, a hefyd ddau faen mawr a dau faen bach wedi’u trefnu’n bedrongl, a elwir ‘Dau fraich, a dau law’, ger lle o’r enw Hendrew. Ar ymyl y comin a elwir ‘Waun Marteg’, ger yr afon o’r un enw, mae tri thwmpath mewn triongl. Ar lan afon Marteg, ym mhen dwyreiniol y plwyf, ger ffiniau plwyf Llanbister, mae twmpath hynod ac amlwg o’r enw Bedd Garmon, lle gorwedd efallai nawddsant y plwyf hwn, neu rywun nodedig o’r un enw. Mae traddodiad yn dweud bod gan Sant Garmon feudy wrth ymyl mynwent y plwyf. Yn 1747 cynhelid y gwasanaeth dwyfol yn Gymraeg yn unig yn holl eglwysi’r sir; eglwys Llanarmon oedd yr unig un, yn nydd Williams, lle cynhelid addoliad a hyfforddiant crefyddol yn hen iaith Prydain. Saif yr eglwys ar lan dde afon Marteg, bron yng nghanol y plwyf; cadwodd pobl y plwyf yn eu heglwys, yn barchus, ffon fugail Sant Curig.",
    url=_IA + "historyradnorsh00willgoog")
CITES[_WC] = src(
    "Williams, History of Radnorshire, pp. 230–231", "Williams, History of Radnorshire, tt. 230–231", _WIL + ", pp. 230–231, ‘Abbey Cwmhir’", *_WILB,
    "‘This name signifies “the abbey situated in the long dingle.”’ ‘The dingle or vale of Cwmhir exactly corresponds with this description ; for it is a delightful and fertile bottom, watered by the river Clywedoc, and is environed by an amphitheatre of hills of stupendous grandeur, clothed with wood.’ The two townships of Golon and Cefn-pawl ‘unite on the north-east with the parish of St. Harmon’.",
    "Ystyr yr enw yw ‘yr abaty yn y cwm hir’. Mae cwm neu ddyffryn Cwm-hir yn cyfateb yn union i’r disgrifiad hwn, oherwydd mae’n waelod hyfryd a ffrwythlon, a ddyfrheir gan afon Clywedog, ac fe’i hamgylchynir gan amffitheatr o fryniau mawreddog dan goed. Mae dwy dreflan Golon a Chefn-pawl yn ffinio ar y gogledd-ddwyrain â phlwyf Llanarmon.",
    url=_IA + "historyradnorsh00willgoog")
CITES[_LH] = src(
    "Lewis, 1834, ‘Harmon (St.)’", "Lewis, 1834, ‘Harmon (St.)’", "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Harmon (St.)’", *_LEWB,
    "‘HARMON (ST.), a parish in the hundred of Rhaiadr, county of Radnor, South Wales, 3 miles (N. N. E.) from Rhaiadr, containing 828 inhabitants. This parish, which derives its name from that of the saint to whom its church is dedicated, is pleasantly situated on the river Wye, by which it is separated from the adjacent parish of Cwm-toyddwr, and is about four miles in length, and, across the centre, nearly the same in breadth.’ ‘slate is found in the neighbourhood, and some quarries are worked in the parish, which is intersected by the high road from Rhaiadr to Llanidloes’. ‘The church, dedicated to St. Garmon, and rebuilt in the year 1823, is a neat plain edifice’.",
    "Plwyf yng nghantref Rhaeadr, Sir Faesyfed, 3 milltir i’r gogledd-gogledd-ddwyrain o Raeadr, â 828 o drigolion. Mae’r plwyf, sy’n cael ei enw o enw’r sant y cysegrwyd ei eglwys iddo, ar afon Gwy, sy’n ei wahanu oddi wrth blwyf Cwmteuddwr, ac mae tua phedair milltir o hyd a bron yr un faint ar draws ei ganol. Ceir llechfaen yn y gymdogaeth, a gweithir rhai chwareli yn y plwyf, a’r briffordd o Raeadr i Lanidloes yn ei groesi. Mae’r eglwys, a gysegrwyd i Sant Garmon ac a ailgodwyd yn 1823, yn adeilad plaen a thaclus.",
    url=_IA + "topographicaldic11lewi")
CITES[_LA] = src(
    "Lewis, 1834, ‘Abbey Cwm Hir’", "Lewis, 1834, ‘Abbey Cwm Hir’", "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Abbey Cwm Hir’", *_LEWB,
    "‘ABBEY CWM HIR, a parish, comprising the hamlet of Cevnpawl, in the hundred of Kevenlleece, and the hamlet of Gollon, in the hundred of Knighton, county of Radnor, South Wales, 6 miles (N. E.) from Rhaiadr’. ‘This place derives its name, which signifies “the abbey in the long dingle,” from the erection of an ancient Cistercian monastery in this sequestered spot.’ The abbey ‘was originally designed for sixty brethren of the Cistercian order’. ‘It occupied a secluded situation in a romantic valley, deeply embosomed among lofty hills and abrupt precipices, once covered with forests of oak’.",
    "Plwyf yn cynnwys pentrefan Cefn-pawl, yng nghantref Cefnllys, a phentrefan Golon, yng nghantref Trefyclo, Sir Faesyfed, 6 milltir i’r gogledd-ddwyrain o Raeadr. Caiff y lle ei enw, sy’n golygu ‘yr abaty yn y cwm hir’, o godi mynachlog Sistersaidd hynafol yn y llecyn diarffordd hwn. Bwriadwyd yr abaty yn wreiddiol i drigain o frodyr Urdd y Sistersiaid. Safai mewn lle diarffordd mewn dyffryn rhamantus, yn ddwfn ymhlith bryniau uchel a chlogwyni serth, a fu unwaith dan goedwigoedd derw.",
    url=_IA + "topographicaldic11lewi")
CITES[_LL] = src(
    "Lewis, 1834, ‘Llanwrtyd’", "Lewis, 1834, ‘Llanwrtyd’", "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llanwrtyd’", *_LEWB,
    "‘LLANWRTYD (LLAN-WRTYD), a parish in the hundred of Builth, county of Brecknock, South Wales, 12 miles (N. E. by E.) from Llandovery, comprising the hamlets of Clawddmadoc and Llechwether’. ‘The river Irvon, which falls into the Wye at Builth, runs through the centre of the parish, which is intersected by no less than four smaller streams, which discharge themselves into that river within its boundaries. These are the Cerdin, Cledan, Cledwiail, and Henog’. The spring was ‘discovered close to the river Irvon by the Rev. Theophilus Evans, vicar of Llangammarch, in 1732’; it is called ‘Llanwrtyd Wells, and, from the foetid odour of its waters, in Welsh “Fynnon Ddrewllyd”’. ‘The manufacture of woollen cloth is carried on through all its processes, from the introduction of the raw material to its completion for the market, in one large factory, which affords employment to a considerable number of the inhabitants.’",
    "Plwyf yng nghantref Buallt, Sir Frycheiniog, 12 milltir i’r gogledd-ddwyrain wrth ddwyrain o Lanymddyfri, yn cynnwys pentrefannau Clawddmadog a Llechweddor. Mae afon Irfon, sy’n llifo i Wy yn Llanfair-ym-Muallt, yn rhedeg drwy ganol y plwyf, a chroesir ef gan ddim llai na phedair nant lai sy’n llifo i’r afon honno o fewn ei ffiniau: Cerdin, Cledan, Cledwiail a Henog. Darganfuwyd y ffynnon ger afon Irfon gan y Parch. Theophilus Evans, ficer Llangamarch, yn 1732; fe’i gelwir yn Llanwrtyd Wells, ac yn Gymraeg, o achos arogl drwg ei dyfroedd, yn ‘Ffynnon Ddrewllyd’. Gwneir brethyn gwlân drwy bob cam, o’r defnydd crai hyd at ei orffen i’r farchnad, mewn un ffatri fawr sy’n rhoi gwaith i nifer sylweddol o’r trigolion.",
    url=_IA + "topographicaldic12lewi")
CITES[_DQ] = src(
    "Davies, Radnorshire (1912), p. 98", "Davies, Radnorshire (1912), t. 98", _DAV + ", p. 98", *_DAVB,
    "‘The celebrated Four Stones of the Vale of Radnor, thought by some to be merely erratic boulders from Hanter or Stanner Hills, are clearly the work of man, and there is another quartet of similar stones at Nant-y-Saeson, St Harmon’s.’",
    "Mae Pedwar Maen enwog Dyffryn Maesyfed, y tybia rhai mai clogfeini a gludwyd o fryniau Hanter neu Stanner ydynt, yn amlwg yn waith dyn, ac mae pedwarawd arall o feini tebyg yn Nant-y-Saeson, Llanarmon.",
    url=_IA + "radnorshire00daviuoft")
CITES[_DH] = src(
    "Davies, Radnorshire (1912), p. 152", "Davies, Radnorshire (1912), t. 152", _DAV + ", p. 152, ‘St Harmon’s’", *_DAVB,
    "‘St Harmon’s (653), a parish to the north of Rhayader’. ‘Its church, mentioned by Giraldus, contained the miraculous staff of St Curig which cured glandular diseases of all kinds. This staff is said to have been burnt in the turbulent days of the Reformation.’",
    "Plwyf i’r gogledd o Raeadr yw Llanarmon (653 o drigolion). Yn ei heglwys, a enwir gan Gerallt, roedd ffon wyrthiol Sant Curig a iachâi glefydau’r chwarennau o bob math. Dywedir i’r ffon gael ei llosgi yn nyddiau cythryblus y Diwygiad Protestannaidd.",
    url=_IA + "radnorshire00daviuoft")
CITES[_DC] = src(
    "Davies, Radnorshire (1912), p. 107", "Davies, Radnorshire (1912), t. 107", _DAV + ", p. 107", *_DAVB,
    "Churches first dedicated to Welsh saints: ‘e.g. Glascwm (St David), St Harmon’s (St Garmon), Llanbister (St Cynllo), Llanbadarn Fawr (St Padarn), etc.’ ‘The churches of Glascwm and St Harmon’s are specifically mentioned by Giraldus Cambrensis in his well-known Itinerary, and are there spoken of as old sanctuaries’; ‘Giraldus wrote this about the year 1188’.",
    "Eglwysi a gysegrwyd gyntaf i seintiau Cymreig: Glasgwm (Dewi Sant), Llanarmon (Sant Garmon), Llanbister (Sant Cynllo), Llanbadarn Fawr (Sant Padarn) ac eraill. Enwir eglwysi Glasgwm a Llanarmon yn benodol gan Gerallt Gymro yn ei Daith adnabyddus, a sonnir amdanynt yno fel hen noddfeydd; ysgrifennodd Gerallt hyn tua’r flwyddyn 1188.",
    url=_IA + "radnorshire00daviuoft")
CITES[_DR] = src(
    "Davies, Radnorshire (1912), p. 29", "Davies, Radnorshire (1912), t. 29", _DAV + ", p. 29", *_DAVB,
    "‘The Marteg, i.e. “the handsome river,” rises near the Montgomery boundary, and has a mountainous course throughout.’ It ‘joins the Wye at Nannerth, west of Rhayader.’ ‘The Clywedog passes the ruins of Abbey-Cwm-Hir’.",
    "Mae’r Marteg, sef ‘yr afon deg’, yn codi ger ffin Sir Drefaldwyn, ac mae ei chwrs yn fynyddig drwyddo. Mae’n ymuno â Gwy yn Nannerth, i’r gorllewin o Raeadr. Mae’r Clywedog yn llifo heibio i adfeilion Abaty Cwm-hir.",
    url=_IA + "radnorshire00daviuoft")
CITES[_GI] = src(
    "Giraldus, Itinerary, pp. 15–16", "Gerallt, Y Daith, tt. 15–16",
    "Giraldus Cambrensis, The Itinerary through Wales and The Description of Wales, translated by Sir Richard Colt Hoare (London: J. M. Dent, Everyman’s Library, 1908), book 1, chapter 1, pp. 15–16, with Hoare’s notes",
    "Gerallt Gymro (scan on the Internet Archive)", "Gerallt Gymro (sgan ar yr Internet Archive)",
    "‘In this same province of Warthrenion, and in the church of Saint Germanus, there is a staff of Saint Cyric, covered on all sides with gold and silver, and resembling in its upper part the form of a cross; its efficacy has been proved in many cases, but particularly in the removal of glandular and strumous swellings; insomuch that all persons afflicted with these complaints, on a devout application to the staff, with the oblation of one penny, are restored to health.’ Hoare’s note: ‘The church of Saint Germanus is now known by the name of Saint Harmans, and is situated three or four miles from Rhaiadyr, in Radnorshire, on the right-hand of the road from thence to Llanidloes’.",
    "Yn yr un dalaith, Gwrtheyrnion, yn eglwys Sant Garmon, mae ffon Sant Curig, wedi’i gorchuddio ar bob ochr ag aur ac arian, ac ar ffurf croes yn ei rhan uchaf; profwyd ei rhinwedd mewn llawer achos, ond yn arbennig wrth wared chwyddiadau’r chwarennau a’r manwynau; felly caiff pawb a gystuddir gan y clefydau hyn iachâd o ddod at y ffon yn ddefosiynol ac offrymu ceiniog. Nodyn Hoare: gelwir eglwys Sant Garmon yn awr yn St Harmon, ac mae dair neu bedair milltir o Raeadr Gwy, yn Sir Faesyfed, ar y llaw dde i’r ffordd oddi yno i Lanidloes.",
    url=_IA + "itinerarythroug00girauoft")
CITES[_JL] = src(
    "Theophilus Jones, Glanusk ed., vol. 2, pp. 214–216", "Theophilus Jones, arg. Glanusk, cyf. 2, tt. 214–216",
    _TJ + ", pp. 214–216: ‘Llanwrtyd, or Llan wrth y rhyd’", *_TJB,
    "‘The church by the ford’, ‘because it is situated on an eminence near the bank of the river Irvon, where there was formerly a ford, over which there is now a bridge’. ‘the country indeed from hence upwards, for two or three miles on the sides of the narrow vale of Irvon, is romantic and picturesque beyond description’; ‘one half, if not two parts out of three of the parish, consist of hills and commons. On the former are depastured sheep of small size’. ‘The commons are boggy turbaries, from whence they dig peat or turf, the only fuel used in this part of the country’. The well, ‘Ffynnon drewllyd, or the stinking well’, ‘was discovered in 1732 by the Reverend Theophilus Evans’, whose letter says that ‘a frog popped out of the bottom, looked cheerfully, and as it were invited him to taste of the water’. ‘Four rivers fall into the Irvon within this parish, Henog, Lledwiail, Cledan and Cerdin.’",
    "‘Yr eglwys wrth y rhyd’, am ei bod ar godiad tir ger glan afon Irfon, lle bu rhyd gynt, a phont drosti erbyn hyn. O’r fan hon i fyny, am ddwy neu dair milltir ar ochrau dyffryn cul Irfon, mae’r wlad yn rhamantus a hardd y tu hwnt i bob disgrifiad; mae hanner y plwyf, os nad dwy ran o dair, yn fryniau a chomin. Ar y bryniau pori defaid bychain. Mawnogydd corsiog yw’r comin, lle torrir mawn, yr unig danwydd a ddefnyddir yn y rhan hon o’r wlad. Darganfuwyd y ffynnon, ‘Ffynnon Ddrewllyd’, yn 1732 gan y Parch. Theophilus Evans, ac yn ei lythyr dywed i lyffant neidio o’r gwaelod, edrych yn llon, a’i wahodd megis i brofi’r dŵr. Mae pedair afon yn llifo i Irfon o fewn y plwyf: Henog, Lledwiail, Cledan a Cherdin.",
    url=_IA + "b31366727")
CITES[_YC] = src(
    "Lloyd, History of Wales, vol. 2, pp. 594–595", "Lloyd, History of Wales, cyf. 2, tt. 594–595", _LLY + ", pp. 594–595", *_LLYB,
    "On the Cistercian abbey of Cwm Hir in Maelienydd: ‘the true birth-year of the abbey being that of its re-foundation in 1176.’ The early Cistercian rule: ‘“Our houses shall not be built,” ran an early rule of the Cistercian order, “near cities, castles or villages, but in places far removed from the concourse of men.”’ No description could be truer ‘of Cwm Hir, hidden in a mountain glen in Maelienydd.’",
    "Am abaty Sistersaidd Cwm-hir ym Maelienydd: gwir flwyddyn geni’r abaty oedd blwyddyn ei ailsefydlu yn 1176. Un o reolau cynnar Urdd y Sistersiaid oedd na chodid eu tai ger dinasoedd, cestyll na phentrefi, ond mewn mannau ymhell o gynulliad dynion; ni allai unrhyw ddisgrifiad fod yn fwy gwir am Gwm-hir, ynghudd mewn glyn mynyddig ym Maelienydd.",
    url=_IA + "historyofwalesfr02lloyuoft")
CITES[_Y2] = src(
    "Lloyd, History of Wales, vol. 2, pp. 762–763", "Lloyd, History of Wales, cyf. 2, tt. 762–763", _LLY + ", pp. 762–763", *_LLYB,
    "In November 1282 Llywelyn ap Gruffudd ‘appeared in the highlands of Builth’; the castle of Builth stood ‘on the south side of the Irfon where it falls into the Wye’. His troops were ‘holding the north bank of the Irfon’ on ‘that fateful 11th of December’. ‘The body, when some ecclesiastical scruples had been satisfied, was buried in the abbey of Cwm Hir’.",
    "Ym mis Tachwedd 1282 daeth Llywelyn ap Gruffudd i ucheldir Buallt; safai castell Buallt ar ochr ddeheuol Irfon lle mae’n llifo i Wy. Roedd ei wŷr yn dal glan ogleddol Irfon ar yr 11eg o Ragfyr tyngedfennol hwnnw. Wedi bodloni rhai amheuon eglwysig, claddwyd y corff yn abaty Cwm-hir.",
    url=_IA + "historyofwalesfr02lloyuoft")


LONG["standing-stones-of-st-harmon-abbey-cwmhir-and-llanwrtyd"] = _page([
    ("In the hills of mid Wales, from the parish of St Harmon north of Rhayader to the narrow vale of the Irfon at Llanwrtyd Wells, four standing stones of the Bronze Age are protected by law, and this page tells them together. Two stand in old Radnorshire: the tall stone of Cwm y Saeson, with a second stone lying at its foot, in the community of St Harmon, and the small stone by Llyn Dwr, near a great cairn, in the community of Abbey Cwmhir. Two stand in old Breconshire, in the community of Llanwrtyd Wells: the Cambrian Factory stone on its ridge, and the Cwm Irfon stone set in a field bank with a smaller stone beside it. Cadw dates all four probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _ALL + "]]",
     "Ym mryniau canolbarth Cymru, o blwyf Llanarmon i’r gogledd o Raeadr Gwy hyd at ddyffryn cul Irfon yn Llanwrtyd, mae pedwar maen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Mae dau yn hen Sir Faesyfed: maen tal Cwm y Saeson, ac ail faen yn gorwedd wrth ei droed, yng nghymuned Llanarmon, a’r maen bach ger Llyn Dŵr, ger carnedd fawr, yng nghymuned Abaty Cwm-hir. Mae dau yn hen Sir Frycheiniog, yng nghymuned Llanwrtyd: maen y Cambrian Factory ar ei gefnen, a maen Cwm Irfon wedi’i osod mewn clawdd cae a maen llai wrth ei ymyl. Mae Cadw yn dyddio’r pedwar i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the four are short, so I tell them with the country round them as the old writers saw it: Gerald of Wales, who wrote of the church of St Harmon in the account of his journey of 1188; Jonathan Williams, whose History of Radnorshire was printed in 1859; Samuel Lewis, whose Topographical Dictionary of Wales came out in 1834; Theophilus Jones, the historian of Breconshire; Lewis Davies, who wrote the Cambridge book of Radnorshire in 1912; and J. E. Lloyd, the historian of medieval Wales.[[cite:" + _GI + "," + _WH + "," + _LH + "," + _JL + "," + _DH + "," + _YC + "]]",
     "Mae cofnodion Cadw am y pedwar yn fyr, felly rwy’n eu hadrodd gyda’r wlad o’u cwmpas fel y gwelodd yr hen awduron hi: Gerallt Gymro, a ysgrifennodd am eglwys Llanarmon yn hanes ei daith yn 1188; Jonathan Williams, yr argraffwyd ei History of Radnorshire yn 1859; Samuel Lewis, y daeth ei Topographical Dictionary of Wales allan yn 1834; Theophilus Jones, hanesydd Sir Frycheiniog; Lewis Davies, a ysgrifennodd lyfr Caergrawnt am Sir Faesyfed yn 1912; a J. E. Lloyd, hanesydd Cymru’r Oesoedd Canol.[[cite:" + _GI + "," + _WH + "," + _LH + "," + _JL + "," + _DH + "," + _YC + "]]"),
    ("|| Kind | Four standing stones; at Cwm y Saeson a second stone lies at the foot of the first, and at Cwm Irfon a smaller stone stands 2.3 metres to the north[[cite:" + _ALL + "]]",
     "|| Math | Pedwar maen hir; yng Nghwm y Saeson mae ail faen yn gorwedd wrth droed y cyntaf, ac yng Nghwm Irfon mae maen llai yn sefyll 2.3 metr i’r gogledd[[cite:" + _ALL + "]]"),
    ("|| Monuments | Cwm y Saeson Standing Stone (RD119); Llyn Dwr Standing Stone (RD160); Cambrian Factory Standing Stone (BR132); Cwm Irfon Standing Stone (BR264)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen hir Cwm y Saeson (RD119); Maen hir Llyn Dŵr (RD160); Maen hir y Cambrian Factory (BR132); Maen hir Cwm Irfon (BR264)[[cite:" + _ALL + "]]"),
    ("|| Where | The communities of St Harmon and Abbey Cwmhir (old Radnorshire) and Llanwrtyd Wells (old Breconshire); 18.8 miles from Cwm y Saeson to the Cambrian Factory stone[[cite:" + _ALL + "]]",
     "|| Ble | Cymunedau Llanarmon ac Abaty Cwm-hir (hen Sir Faesyfed) a Llanwrtyd (hen Sir Frycheiniog); 18.8 milltir o Gwm y Saeson i faen y Cambrian Factory[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Evidence | Archaeology: field records by Cadw; recorded: Williams (1859), Davies (1912) and a local tradition noted in 1913[[cite:" + _ALL + "," + _WH + "," + _DQ + "]]",
     "|| Tystiolaeth | Archaeoleg: cofnodion maes Cadw; cofnodwyd: Williams (1859), Davies (1912) a thraddodiad lleol a nodwyd yn 1913[[cite:" + _ALL + "," + _WH + "," + _DQ + "]]"),
    ("## Where Do the Four Stones Stand?",
     "## Ble Mae’r Pedwar Maen yn Sefyll?"),
    ("The four run 18.8 miles from north to south across the uplands drained by the Wye and its tributaries. Cwm y Saeson is the most northerly, 5.6 miles north-north-west of Rhayader and 4.8 miles south of Llanidloes. Llyn Dwr lies 7.6 miles to its south-east, 1.1 miles south-south-west of the ruins of Abbey Cwmhir, 4.9 miles east-north-east of Rhayader and 5.2 miles north of Llandrindod Wells. The two Llanwrtyd stones lie far to the south-west, in the Irfon valley: the Cambrian Factory stone is 17.1 miles south-west of Llyn Dwr and 9.9 miles west-south-west of Builth Wells, and the Cwm Irfon stone is 2.2 miles north-west of it.[[cite:" + _ALL + "]]",
     "Mae’r pedwar yn rhedeg 18.8 milltir o’r gogledd i’r de ar draws yr ucheldir a ddraenir gan Wy a’i hisafonydd. Cwm y Saeson yw’r mwyaf gogleddol, 5.6 milltir i’r gogledd-gogledd-orllewin o Raeadr Gwy a 4.8 milltir i’r de o Lanidloes. Mae Llyn Dŵr 7.6 milltir i’r de-ddwyrain ohono, 1.1 milltir i’r de-de-orllewin o adfeilion Abaty Cwm-hir, 4.9 milltir i’r dwyrain-gogledd-ddwyrain o Raeadr a 5.2 milltir i’r gogledd o Landrindod. Mae dau faen Llanwrtyd ymhell i’r de-orllewin, yn nyffryn Irfon: mae maen y Cambrian Factory 17.1 milltir i’r de-orllewin o Lyn Dŵr a 9.9 milltir i’r gorllewin-de-orllewin o Lanfair-ym-Muallt, ac mae maen Cwm Irfon 2.2 milltir i’r gogledd-orllewin ohono.[[cite:" + _ALL + "]]"),
    ("The old lordships of the Welsh princes run across this country. Gerald of Wales set the church of St Harmon in the ‘province of Warthrenion’, Gwrtheyrnion, and J. E. Lloyd set Abbey Cwmhir in Maelienydd. Lewis placed the parish of Llanwrtyd in the hundred of Builth, in the county of Brecknock, 12 miles from Llandovery, and wrote that the Irfon ‘falls into the Wye at Builth’.[[cite:" + _GI + "," + _YC + "," + _LL + "]]",
     "Mae hen arglwyddiaethau tywysogion Cymru yn rhedeg ar draws y wlad hon. Gosododd Gerallt Gymro eglwys Llanarmon yn nhalaith Gwrtheyrnion, a gosododd J. E. Lloyd Abaty Cwm-hir ym Maelienydd. Rhoddodd Lewis blwyf Llanwrtyd yng nghantref Buallt, yn Sir Frycheiniog, 12 milltir o Lanymddyfri, ac ysgrifennodd fod Irfon yn llifo i Wy yn Llanfair-ym-Muallt.[[cite:" + _GI + "," + _YC + "," + _LL + "]]"),
    ("## The Stones of Cwm y Saeson",
     "## Meini Cwm y Saeson"),
    ("Cwm y Saeson is the tallest of the Radnorshire pair. Cadw records that it ‘sits on nearly level ground on the northern side of the bottom of a small east-west valley, at the point where it passes between distinctive steep hills.’ The stone is about 2.15 metres wide from north-west to south-east and about 0.42 metres thick at the base, and about 1.8 metres high, and it tapers somewhat towards the top. It is a broad, thin slab.[[cite:" + _CS + "]]",
     "Cwm y Saeson yw’r talaf o’r pâr yn Sir Faesyfed. Mae Cadw yn cofnodi ei fod yn sefyll ar dir bron yn wastad ar ochr ogleddol gwaelod cwm bach sy’n rhedeg o’r dwyrain i’r gorllewin, yn y man lle mae’n mynd rhwng bryniau serth amlwg. Mae’r maen tua 2.15 metr o led o’r gogledd-orllewin i’r de-ddwyrain a thua 0.42 metr o drwch yn ei fôn, a thua 1.8 metr o uchder, ac mae’n meinhau rywfaint tua’r brig. Slab llydan, tenau ydyw.[[cite:" + _CS + "]]"),
    ("A second stone lies prostrate at its foot, on its eastern side. As Cadw saw it, this stone measures about 2.23 metres by 0.93 metres and 0.15 metres thick, and Cadw writes that ‘the stones may originally have formed a pair.’ A hollow way, a track worn down into the ground, runs east to west to the north of the stones; Cadw judges it probably later in date than the stones.[[cite:" + _CS + "]]",
     "Mae ail faen yn gorwedd ar ei hyd wrth ei droed, ar ei ochr ddwyreiniol. Fel y’i gwelodd Cadw, mae’r maen hwn tua 2.23 metr wrth 0.93 metr ac 0.15 metr o drwch, ac mae Cadw yn ysgrifennu y gallai’r meini fod wedi ffurfio pâr yn wreiddiol. Mae ffordd bant, llwybr wedi’i dreulio i lawr i’r ddaear, yn rhedeg o’r dwyrain i’r gorllewin i’r gogledd o’r meini; mae Cadw yn barnu ei bod yn ddiweddarach na’r meini yn ôl pob tebyg.[[cite:" + _CS + "]]"),
    ("The valley has its own memory of more stones. Cadw records that ‘In 1913 a local tradition was recorded suggesting that there may originally have been another 12 standing stones in this valley.’ The two stones by the hollow way are the ones that Cadw records today.[[cite:" + _CS + "]]",
     "Mae gan y cwm ei gof ei hun am ragor o feini. Mae Cadw yn cofnodi i draddodiad lleol gael ei gofnodi yn 1913 a awgrymai y gallai fod 12 maen hir arall yn y cwm hwn yn wreiddiol. Y ddau faen wrth y ffordd bant yw’r rhai y mae Cadw yn eu cofnodi heddiw.[[cite:" + _CS + "]]"),
    ("The name is plain Cymraeg (Welsh). A cwm is a deep, narrow valley with steep sides, and Saeson is the plural of Sais, the Cymraeg word for an Englishman: Cwm y Saeson is the valley of the English. No account I have read tells how the valley got its name, and I give none.[[cite:" + _GCW + "," + _GSA + "]]",
     "Cymraeg plaen yw’r enw. Dyffryn cul a dwfn ac ochrau serth iddo yw cwm, a Saeson yw lluosog Sais, sef gŵr o Loegr: cwm y gwŷr o Loegr yw ystyr yr enw. Nid oes yr un hanes a ddarllenais yn dweud sut y cafodd y cwm ei enw, ac nid wyf yn rhoi un.[[cite:" + _GCW + "," + _GSA + "]]"),
    ("## What the Old Writers Saw in St Harmon",
     "## Yr Hyn a Welodd yr Hen Awduron yn Llanarmon"),
    ("Lewis described the parish in 1834. St Harmon lay ‘3 miles (N. N. E.) from Rhaiadr’, with 828 people; it was ‘pleasantly situated on the river Wye, by which it is separated from the adjacent parish of Cwm-toyddwr’, about four miles long and nearly as broad. Slate was found in the neighbourhood and quarries were worked in the parish, and the high road from Rhayader to Llanidloes ran through it.[[cite:" + _LH + "]]",
     "Disgrifiodd Lewis y plwyf yn 1834. Roedd Llanarmon 3 milltir i’r gogledd-gogledd-ddwyrain o Raeadr, â 828 o bobl; safai ar afon Gwy, sy’n ei wahanu oddi wrth blwyf Cwmteuddwr, ac roedd tua phedair milltir o hyd a bron mor llydan. Ceid llechfaen yn y gymdogaeth a gweithid chwareli yn y plwyf, ac roedd y briffordd o Raeadr i Lanidloes yn rhedeg drwyddo.[[cite:" + _LH + "]]"),
    ("Jonathan Williams found the parish full of the marks of its ancient peoples. ‘This parish contains numerous druidical relics, rude fortifications, and sepulchral memorials,’ he wrote, ‘such as distinguished the ancient inhabitants of Siluria.’ Among them he named a stone by Nant-y-Saeson: ‘Contiguous to Nant-y-Saeson is a single stone of huge dimensions, placed erect in the earth, and also two large and two small stones arranged quadrangularly, named “Dau fraich, a dau law,” that is, the two arms and the two hands, near to a place called Hendrew.’[[cite:" + _WH + "]]",
     "Gwelodd Jonathan Williams fod y plwyf yn llawn olion ei hen bobloedd. Yn ei eiriau ef, mae’r plwyf yn cynnwys llawer o greiriau derwyddol, amddiffynfeydd garw a chofebion beddrod, fel y rhai a nodweddai hen drigolion Siluria. Yn eu plith enwodd faen ger Nant-y-Saeson: gerllaw Nant-y-Saeson, meddai, mae un maen anferth wedi’i osod ar ei sefyll yn y ddaear, a hefyd ddau faen mawr a dau faen bach wedi’u trefnu’n bedrongl, a elwir ‘Dau fraich, a dau law’, ger lle o’r enw Hendrew.[[cite:" + _WH + "]]"),
    ("Lewis Davies wrote of the same name in 1912. After the Four Stones of the Vale of Radnor, which he held ‘clearly the work of man’, he added that ‘there is another quartet of similar stones at Nant-y-Saeson, St Harmon’s.’ The two writers name Nant-y-Saeson, the brook of the Saeson, and Cadw names Cwm y Saeson, the valley of the Saeson, all in the same parish; I give each writer’s stones in his own words and figures.[[cite:" + _DQ + "," + _WH + "," + _CS + "," + _GNA + "]]",
     "Ysgrifennodd Lewis Davies am yr un enw yn 1912. Ar ôl Pedwar Maen Dyffryn Maesyfed, a oedd yn ei farn ef yn amlwg yn waith dyn, ychwanegodd fod pedwarawd arall o feini tebyg yn Nant-y-Saeson, Llanarmon. Mae’r ddau awdur yn enwi Nant-y-Saeson, nant y gwŷr o Loegr, ac mae Cadw yn enwi Cwm y Saeson, cwm y gwŷr o Loegr, i gyd yn yr un plwyf; rwy’n rhoi meini pob awdur yn ei eiriau a’i ffigurau ei hun.[[cite:" + _DQ + "," + _WH + "," + _CS + "," + _GNA + "]]"),
    ("Williams went on through the parish. ‘On the verge of the common named “Waun Marteg,” and near to the river of that name, are three tumuli, placed in a triangular position.’ And on the bank of the Marteg, ‘at the eastern extremity of the parish, near to the confines of the parish of Llanbister,’ stood ‘a remarkable and conspicuous tumulus named Bedd Garmon, i. e., the grave of Garmon’. Williams thought it might be the grave of the saint of the parish, and wrote that ‘tradition has transmitted an account that St. Garmon had an hermitage adjoining to the church-yard of this parish.’[[cite:" + _WH + "]]",
     "Aeth Williams ymlaen drwy’r plwyf. Ar ymyl y comin a elwir ‘Waun Marteg’, ger yr afon o’r un enw, meddai, mae tri thwmpath mewn triongl. Ac ar lan Marteg, ym mhen dwyreiniol y plwyf, ger ffiniau plwyf Llanbister, safai twmpath hynod ac amlwg o’r enw Bedd Garmon. Tybiai Williams mai bedd nawddsant y plwyf ydoedd efallai, ac ysgrifennodd fod traddodiad yn dweud bod gan Sant Garmon feudy wrth ymyl mynwent y plwyf.[[cite:" + _WH + "]]"),
    ("The Marteg is the river of this parish. Davies gave its name as ‘the handsome river’; it ‘rises near the Montgomery boundary, and has a mountainous course throughout’, and it ‘joins the Wye at Nannerth, west of Rhayader.’ Williams set the church of St Harmon ‘on the right bank of the river Marteg, nearly in the centre of the parish’.[[cite:" + _DR + "," + _WH + "]]",
     "Marteg yw afon y plwyf hwn. Rhoddodd Davies ystyr ei henw fel ‘yr afon deg’; mae’n codi ger ffin Sir Drefaldwyn, mae ei chwrs yn fynyddig drwyddo, ac mae’n ymuno â Gwy yn Nannerth, i’r gorllewin o Raeadr. Gosododd Williams eglwys Llanarmon ar lan dde afon Marteg, bron yng nghanol y plwyf.[[cite:" + _DR + "," + _WH + "]]"),
    ("## Saint Garmon and the Staff of Curig",
     "## Sant Garmon a Ffon Curig"),
    ("Lewis wrote that the parish ‘derives its name from that of the saint to whom its church is dedicated’; its Cymraeg name is Llanarmon, the church of Garmon. Lewis gave the church as ‘dedicated to St. Garmon, and rebuilt in the year 1823’, and Davies listed it among the churches first dedicated to the saints of Wales: ‘Glascwm (St David), St Harmon’s (St Garmon), Llanbister (St Cynllo), Llanbadarn Fawr (St Padarn)’.[[cite:" + _LH + "," + _DC + "]]",
     "Ysgrifennodd Lewis fod y plwyf yn cael ei enw o enw’r sant y cysegrwyd ei eglwys iddo; ei enw Cymraeg yw Llanarmon, eglwys Garmon. Rhoddodd Lewis yr eglwys fel un a gysegrwyd i Sant Garmon ac a ailgodwyd yn 1823, a rhestrodd Davies hi ymhlith yr eglwysi a gysegrwyd gyntaf i seintiau Cymru: Glasgwm (Dewi Sant), Llanarmon (Sant Garmon), Llanbister (Sant Cynllo), Llanbadarn Fawr (Sant Padarn).[[cite:" + _LH + "," + _DC + "]]"),
    ("The church held a famous relic. Gerald of Wales, travelling through Wales in 1188, wrote: ‘In this same province of Warthrenion, and in the church of Saint Germanus, there is a staff of Saint Cyric, covered on all sides with gold and silver, and resembling in its upper part the form of a cross; its efficacy has been proved in many cases, but particularly in the removal of glandular and strumous swellings; insomuch that all persons afflicted with these complaints, on a devout application to the staff, with the oblation of one penny, are restored to health.’[[cite:" + _GI + "," + _DC + "]]",
     "Roedd crair enwog yn yr eglwys. Ysgrifennodd Gerallt Gymro, ar ei daith drwy Gymru yn 1188, fod ffon Sant Curig yn yr un dalaith, Gwrtheyrnion, yn eglwys Sant Garmon, wedi’i gorchuddio ar bob ochr ag aur ac arian, ac ar ffurf croes yn ei rhan uchaf. Profwyd ei rhinwedd mewn llawer achos, meddai, ond yn arbennig wrth wared chwyddiadau’r chwarennau a’r manwynau, fel y câi pawb a gystuddid gan y clefydau hyn iachâd o ddod at y ffon yn ddefosiynol ac offrymu ceiniog.[[cite:" + _GI + "," + _DC + "]]"),
    ("Sir Richard Colt Hoare, who translated Gerald, added in his note that ‘The church of Saint Germanus is now known by the name of Saint Harmans, and is situated three or four miles from Rhaiadyr, in Radnorshire, on the right-hand of the road from thence to Llanidloes’. Williams wrote that the people of the parish preserved the staff in their church ‘with holy reverence’, and Davies wrote of it: ‘This staff is said to have been burnt in the turbulent days of the Reformation.’[[cite:" + _GI + "," + _WH + "," + _DH + "]]",
     "Ychwanegodd Syr Richard Colt Hoare, a gyfieithodd Gerallt, yn ei nodyn fod eglwys Sant Garmon yn cael ei galw bellach yn St Harmon, a’i bod dair neu bedair milltir o Raeadr Gwy, yn Sir Faesyfed, ar y llaw dde i’r ffordd oddi yno i Lanidloes. Ysgrifennodd Williams fod pobl y plwyf yn cadw’r ffon yn eu heglwys yn barchus, ac ysgrifennodd Davies amdani y dywedir iddi gael ei llosgi yn nyddiau cythryblus y Diwygiad Protestannaidd.[[cite:" + _GI + "," + _WH + "," + _DH + "]]"),
    ("St Harmon kept the language of the Cymry (the Welsh) too. Williams recorded that in 1747, in all the churches of Radnorshire, ‘Divine Service was performed in that tongue alone’, and that when he wrote, the church of St Harmon ‘remains in the present day the only one in which Christian worship is celebrated, and religious instruction dispensed, in the aboriginal language of Britain.’[[cite:" + _WH + "]]",
     "Cadwodd Llanarmon iaith y Cymry hefyd. Cofnododd Williams fod y gwasanaeth dwyfol yn 1747, yn holl eglwysi Sir Faesyfed, yn cael ei gynnal yn Gymraeg yn unig, ac mai eglwys Llanarmon, pan ysgrifennai ef, oedd yr unig un lle cynhelid addoliad Cristnogol a hyfforddiant crefyddol yn hen iaith Prydain.[[cite:" + _WH + "]]"),
    ("## The Stone by Llyn Dwr",
     "## Y Maen ger Llyn Dŵr"),
    ("The second Radnorshire stone is small. Cadw records that it ‘measures c.0.45m by 0.45m and stands to a height of c.0.75m’, a squat, square pillar, and that it stands ‘less than 100m from a prominent bronze age cairn (RD161).’ Cadw records the stone and the cairn together, the standing stone close beside the great heap of stones.[[cite:" + _LD + "]]",
     "Mae’r ail faen yn Sir Faesyfed yn fach. Mae Cadw yn cofnodi ei fod yn mesur tua 0.45 metr wrth 0.45 metr ac yn sefyll tua 0.75 metr o uchder, piler sgwâr, isel, a’i fod yn sefyll lai na 100 metr o garnedd amlwg o’r Oes Efydd (RD161). Mae Cadw yn cofnodi’r maen a’r garnedd gyda’i gilydd, y maen hir yn agos at y domen fawr o gerrig.[[cite:" + _LD + "]]"),
    ("Its name joins two Cymraeg words: llyn, a lake or pool, and dŵr, water. The stone is 1.1 miles south-south-west of Abbey Cwmhir, in the community that takes its name from the abbey.[[cite:" + _GLL + "," + _GDW + "," + _LD + "]]",
     "Mae ei enw’n uno dau air Cymraeg: llyn, a dŵr. Mae’r maen 1.1 milltir i’r de-de-orllewin o Abaty Cwm-hir, yn y gymuned sy’n cymryd ei henw o’r abaty.[[cite:" + _GLL + "," + _GDW + "," + _LD + "]]"),
    ("Williams gave the meaning of Cwmhir as ‘the abbey situated in the long dingle’, and Lewis as ‘the abbey in the long dingle’. Williams described the vale as ‘a delightful and fertile bottom, watered by the river Clywedoc, and is environed by an amphitheatre of hills of stupendous grandeur, clothed with wood’, and wrote that its townships of Golon and Cefn-pawl met the parish of St Harmon on the north-east. Lewis wrote of the abbey’s ‘secluded situation in a romantic valley, deeply embosomed among lofty hills and abrupt precipices, once covered with forests of oak’.[[cite:" + _WC + "," + _LA + "]]",
     "Rhoddodd Williams ystyr Cwm-hir fel ‘yr abaty yn y cwm hir’, a Lewis yr un modd. Disgrifiodd Williams y dyffryn fel gwaelod hyfryd a ffrwythlon, a ddyfrheir gan afon Clywedog, wedi’i amgylchynu gan amffitheatr o fryniau mawreddog dan goed, ac ysgrifennodd fod ei dreflannau, Golon a Chefn-pawl, yn ffinio â phlwyf Llanarmon ar y gogledd-ddwyrain. Ysgrifennodd Lewis am le diarffordd yr abaty mewn dyffryn rhamantus, yn ddwfn ymhlith bryniau uchel a chlogwyni serth, a fu unwaith dan goedwigoedd derw.[[cite:" + _WC + "," + _LA + "]]"),
    ("The monks of the Cistercian order came to this valley long after the Bronze Age. Lloyd gave ‘the true birth-year of the abbey’ as the year of ‘its re-foundation in 1176’, and wrote that the early rule of the order, that their houses be built ‘in places far removed from the concourse of men’, described nowhere better than ‘Cwm Hir, hidden in a mountain glen in Maelienydd.’ Lewis wrote that the abbey ‘was originally designed for sixty brethren of the Cistercian order’.[[cite:" + _YC + "," + _LA + "]]",
     "Daeth mynaich Urdd y Sistersiaid i’r cwm hwn ymhell ar ôl yr Oes Efydd. Rhoddodd Lloyd wir flwyddyn geni’r abaty fel blwyddyn ei ailsefydlu yn 1176, ac ysgrifennodd nad oedd rheol gynnar yr urdd, y dylid codi eu tai mewn mannau ymhell o gynulliad dynion, yn disgrifio unman yn well na Chwm-hir, ynghudd mewn glyn mynyddig ym Maelienydd. Ysgrifennodd Lewis fod yr abaty wedi’i fwriadu’n wreiddiol i drigain o frodyr yr urdd.[[cite:" + _YC + "," + _LA + "]]"),
    ("Abbey Cwmhir holds the body of the last native Prince of Wales. Lloyd tells that Llywelyn ap Gruffudd came into ‘the highlands of Builth’ in November 1282, and that on ‘that fateful 11th of December’ his men held the north bank of the Irfon. He was betrayed at Aberedw, near Builth, where word of his coming was passed to the forces of Edmund Mortimer and John Giffard, and he fell by the Irfon, far from his army.[[cite:cf-elfa-lewis]] After his death, Lloyd writes, ‘The body, when some ecclesiastical scruples had been satisfied, was buried in the abbey of Cwm Hir’. So the stone by Llyn Dwr stands 1.1 miles from the prince’s grave.[[cite:" + _Y2 + "," + _LD + "]]",
     "Yn Abaty Cwm-hir mae corff tywysog brodorol olaf Cymru. Mae Lloyd yn adrodd i Lywelyn ap Gruffudd ddod i ucheldir Buallt ym mis Tachwedd 1282, ac i’w wŷr, ar yr 11eg o Ragfyr tyngedfennol hwnnw, ddal glan ogleddol Irfon. Fe’i bradychwyd yn Aberedw, ger Llanfair-ym-Muallt, lle rhoddwyd gwybod am ei ddyfodiad i luoedd Edmund Mortimer a John Giffard, a syrthiodd ger Irfon, ymhell o’i fyddin.[[cite:cf-elfa-lewis]] Wedi ei farw, medd Lloyd, ac wedi bodloni rhai amheuon eglwysig, claddwyd y corff yn abaty Cwm-hir. Felly saif y maen ger Llyn Dŵr 1.1 milltir o fedd y tywysog.[[cite:" + _Y2 + "," + _LD + "]]"),
    ("## The Stones of Llanwrtyd",
     "## Meini Llanwrtyd"),
    ("The Cambrian Factory stone is the tallest of the four. Cadw records that it ‘measures 2.4m high by 1m wide and 0.8m deep and is surrounded by small stones, possibly packing stones’, and that it ‘is located on a ridge with views in all directions.’ Cadw’s record takes its name from the Cambrian Factory.[[cite:" + _CF + "]]",
     "Maen y Cambrian Factory yw’r talaf o’r pedwar. Mae Cadw yn cofnodi ei fod yn mesur 2.4 metr o uchder, 1 metr o led a 0.8 metr o ddyfnder, a bod cerrig bach o’i gwmpas, cerrig dal efallai, a’i fod yn sefyll ar gefnen â golygfeydd i bob cyfeiriad. Mae cofnod Cadw yn cymryd ei enw o’r Cambrian Factory.[[cite:" + _CF + "]]"),
    ("The Cwm Irfon stone stands 2.2 miles to the north-west, set within a field bank. Cadw records that it ‘is rhomboidal in form and measures 1.2m x 1m in plan and stands to a height of 1.35m above the bank. A smaller stone is located 2.3m to the north, measuring 0.7m x0.7m in plan and standing to a height of 0.7m.’[[cite:" + _CI + "]]",
     "Saif maen Cwm Irfon 2.2 milltir i’r gogledd-orllewin, wedi’i osod mewn clawdd cae. Mae Cadw yn cofnodi ei fod ar ffurf rhombws ac yn mesur 1.2 metr wrth 1 metr ar ei gynllun, ac yn sefyll 1.35 metr uwchben y clawdd, a bod maen llai 2.3 metr i’r gogledd, yn mesur 0.7 metr wrth 0.7 metr ar ei gynllun ac yn sefyll 0.7 metr o uchder.[[cite:" + _CI + "]]"),
    ("The parish took its name from a ford. Theophilus Jones wrote the name as ‘Llanwrtyd, or Llan wrth y rhyd’, ‘the church by the ford’, ‘because it is situated on an eminence near the bank of the river Irvon, where there was formerly a ford, over which there is now a bridge’. Rhyd is the Cymraeg word for a ford, a shallow place in a river that can be crossed on foot or on horseback.[[cite:" + _JL + "," + _GRH + "]]",
     "Cafodd y plwyf ei enw o ryd. Ysgrifennodd Theophilus Jones yr enw fel ‘Llanwrtyd, or Llan wrth y rhyd’, yr eglwys wrth y rhyd, am ei bod ar godiad tir ger glan afon Irfon, lle bu rhyd gynt, a phont drosti erbyn hyn. Rhyd yw man bas mewn afon y gellir ei chroesi ar droed neu ar gefn ceffyl.[[cite:" + _JL + "," + _GRH + "]]"),
    ("Lewis wrote that the Irfon ‘runs through the centre of the parish, which is intersected by no less than four smaller streams’, the Cerdin, Cledan, Cledwiail and Henog, which ‘add greatly to the picturesque beauty of the vale’. Jones named the same four and wrote that ‘the country indeed from hence upwards, for two or three miles on the sides of the narrow vale of Irvon, is romantic and picturesque beyond description’.[[cite:" + _LL + "," + _JL + "]]",
     "Ysgrifennodd Lewis fod Irfon yn rhedeg drwy ganol y plwyf, a bod dim llai na phedair nant lai yn ei groesi, Cerdin, Cledan, Cledwiail a Henog, sy’n ychwanegu’n fawr at harddwch y dyffryn. Enwodd Jones yr un pedair, ac ysgrifennodd fod y wlad o’r fan honno i fyny, am ddwy neu dair milltir ar ochrau dyffryn cul Irfon, yn rhamantus a hardd y tu hwnt i bob disgrifiad.[[cite:" + _LL + "," + _JL + "]]"),
    ("The uplands round the stones were sheep country. Jones wrote that ‘one half, if not two parts out of three of the parish, consist of hills and commons. On the former are depastured sheep of small size’, and that ‘The commons are boggy turbaries, from whence they dig peat or turf, the only fuel used in this part of the country’.[[cite:" + _JL + "]]",
     "Gwlad defaid oedd yr ucheldir o gwmpas y meini. Ysgrifennodd Jones fod hanner y plwyf, os nad dwy ran o dair, yn fryniau a chomin, a defaid bychain yn pori ar y bryniau, a mai mawnogydd corsiog oedd y comin, lle torrid mawn, yr unig danwydd a ddefnyddid yn y rhan honno o’r wlad.[[cite:" + _JL + "]]"),
    ("Woollen cloth was made in the parish. Lewis wrote in 1834 that ‘The manufacture of woollen cloth is carried on through all its processes, from the introduction of the raw material to its completion for the market, in one large factory, which affords employment to a considerable number of the inhabitants.’[[cite:" + _LL + "]]",
     "Gwneid brethyn gwlân yn y plwyf. Ysgrifennodd Lewis yn 1834 fod brethyn gwlân yn cael ei wneud drwy bob cam, o’r defnydd crai hyd at ei orffen i’r farchnad, mewn un ffatri fawr a roddai waith i nifer sylweddol o’r trigolion.[[cite:" + _LL + "]]"),
    ("Llanwrtyd is best known for its wells. Lewis wrote that the spring was ‘discovered close to the river Irvon by the Rev. Theophilus Evans, vicar of Llangammarch, in 1732’, and that it was called ‘in Welsh “Fynnon Ddrewllyd”’, from the smell of its waters. Jones printed Evans’s own letter, in which he tells how, as he sat by the spring wondering whether to drink, ‘a frog popped out of the bottom, looked cheerfully, and as it were invited him to taste of the water’.[[cite:" + _LL + "," + _JL + "]]",
     "Mae Llanwrtyd yn fwyaf adnabyddus am ei ffynhonnau. Ysgrifennodd Lewis i’r ffynnon gael ei darganfod ger afon Irfon gan y Parch. Theophilus Evans, ficer Llangamarch, yn 1732, ac mai ‘Ffynnon Ddrewllyd’ oedd ei henw yn Gymraeg, o achos arogl ei dyfroedd. Argraffodd Jones lythyr Evans ei hun, lle mae’n adrodd sut, wrth iddo eistedd wrth y ffynnon yn pendroni a ddylai yfed, y neidiodd llyffant o’r gwaelod, edrych yn llon, a’i wahodd megis i brofi’r dŵr.[[cite:" + _LL + "," + _JL + "]]"),
    ("The Irfon carries the waters of Llanwrtyd down to the Wye at Builth, 9.9 miles east-north-east of the Cambrian Factory stone. There, Lloyd writes, the castle stood ‘on the south side of the Irfon where it falls into the Wye’, and by that river, in December 1282, Llywelyn ap Gruffudd met his death; his body went north to Abbey Cwmhir. The river of the Llanwrtyd stones and the valley of the Llyn Dwr stone are joined in that one story.[[cite:" + _LL + "," + _Y2 + "," + _CF + "]]",
     "Mae Irfon yn cario dyfroedd Llanwrtyd i lawr i Wy yn Llanfair-ym-Muallt, 9.9 milltir i’r dwyrain-gogledd-ddwyrain o faen y Cambrian Factory. Yno, medd Lloyd, safai’r castell ar ochr ddeheuol Irfon lle mae’n llifo i Wy, a ger yr afon honno, ym mis Rhagfyr 1282, y cafodd Llywelyn ap Gruffudd ei ladd; aeth ei gorff i’r gogledd i Abaty Cwm-hir. Mae afon meini Llanwrtyd a chwm maen Llyn Dŵr wedi’u huno yn yr un hanes hwnnw.[[cite:" + _LL + "," + _Y2 + "," + _CF + "]]"),
    ("## A Family of Standing Stones",
     "## Teulu o Feini Hirion"),
    ("These four belong to a wider family of standing stones in the hills of the upper Wye. Maen Serth, on the hill west of Rhayader, is 4.4 miles south of Cwm y Saeson, and the Llanwrthwl stone in the Wye valley is 11.6 miles north-north-east of the Cambrian Factory stone. Davies listed the menhirs of Radnorshire that he knew, ‘meini-hirion, or long stones’, at Cwmdauddwr, Glascwm, Abernant-y-Beddau and Llandrindod, with another ‘discovered in a hedge at Newbridge-on-Wye’.[[cite:" + _CS + "," + _CF + "," + _DM + "]]",
     "Mae’r pedwar hyn yn perthyn i deulu ehangach o feini hirion ym mryniau Gwy uchaf. Mae Maen Serth, ar y bryn i’r gorllewin o Raeadr, 4.4 milltir i’r de o Gwm y Saeson, ac mae maen Llanwrthwl yn nyffryn Gwy 11.6 milltir i’r gogledd-gogledd-ddwyrain o faen y Cambrian Factory. Rhestrodd Davies y meini hirion yn Sir Faesyfed a wyddai ef: yng Nghwmteuddwr, Glasgwm, Aber-nant-y-beddau a Llandrindod, ac un arall a gafwyd mewn clawdd yn y Bontnewydd ar Wy.[[cite:" + _CS + "," + _CF + "," + _DM + "]]"),
    ("Each of the four is set out differently. Cwm y Saeson is a broad slab in a narrow valley with a second slab at its foot; Llyn Dwr is a short square pillar beside a great cairn; the Cambrian Factory stone is a tall pillar on a ridge with packing stones round its foot; and Cwm Irfon is a rhomboidal stone with a smaller companion 2.3 metres to its north. Cadw dates all four probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _ALL + "]]",
     "Mae pob un o’r pedwar wedi’i osod yn wahanol. Slab llydan mewn cwm cul yw Cwm y Saeson ac ail slab wrth ei droed; piler sgwâr byr ger carnedd fawr yw Llyn Dŵr; piler tal ar gefnen a cherrig dal o gwmpas ei droed yw maen y Cambrian Factory; a maen ar ffurf rhombws yw Cwm Irfon, a chydymaith llai 2.3 metr i’r gogledd ohono. Mae Cadw yn dyddio’r pedwar i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _ALL + "]]"),
    ("## The Hills That Kept the Stones",
     "## Y Bryniau a Gadwodd y Meini"),
    ("The four stones carry the long story of this part of Wales in a few miles. The people of the Bronze Age raised the slab in the valley of Cwm y Saeson, the pillar by the cairn at Llyn Dwr and the two stones above the Irfon. Long after them came Garmon, whose church gave St Harmon its name and whose grave Williams heard of by the Marteg; the staff of Curig, cased in gold and silver, that Gerald wrote of there in 1188; the monks of Cwmhir in their long dingle, who buried Llywelyn ap Gruffudd in 1282; the Cymraeg worship that St Harmon kept; and the church by the ford, the frog of Theophilus Evans and the wells of Llanwrtyd. The stones stand through all of it, on the hills and in the field banks where the Cymry farmed and worshipped, and a tradition recorded in 1913 spoke of twelve more in the valley of Cwm y Saeson.[[cite:" + _ALL + "," + _WH + "," + _GI + "," + _YC + "," + _Y2 + "," + _JL + "]]",
     "Mae’r pedwar maen yn cario hanes hir y rhan hon o Gymru o fewn ychydig filltiroedd. Cododd pobl yr Oes Efydd y slab yng nghwm Cwm y Saeson, y piler ger y garnedd yn Llyn Dŵr a’r ddau faen uwchben Irfon. Ymhell ar eu hôl daeth Garmon, y rhoddodd ei eglwys ei henw i Lanarmon ac y clywodd Williams am ei fedd ger Marteg; ffon Curig, mewn aur ac arian, yr ysgrifennodd Gerallt amdani yno yn 1188; mynaich Cwm-hir yn eu cwm hir, a gladdodd Lywelyn ap Gruffudd yn 1282; yr addoliad Cymraeg a gadwodd Llanarmon; a’r eglwys wrth y rhyd, llyffant Theophilus Evans a ffynhonnau Llanwrtyd. Mae’r meini’n sefyll drwy’r cyfan, ar y bryniau ac yn y cloddiau caeau lle bu’r Cymry’n ffermio ac yn addoli, a soniai traddodiad a gofnodwyd yn 1913 am ddeuddeg arall yng nghwm Cwm y Saeson.[[cite:" + _ALL + "," + _WH + "," + _GI + "," + _YC + "," + _Y2 + "," + _JL + "]]"),
    ("-> place-cwmhir.html | Abbey Cwmhir",
     "-> place-cwmhir.html | Abaty Cwm-hir"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd"),
    ("-> battle-irfon-bridge-cilmeri.html | Cilmeri, 11 December 1282",
     "-> battle-irfon-bridge-cilmeri.html | Cilmeri, 11 Rhagfyr 1282"),
    ("-> person-garmon.html | Saint Garmon",
     "-> person-garmon.html | Sant Garmon"),
    ("-> person-curig.html | Saint Curig",
     "-> person-curig.html | Sant Curig"),
    ("-> person-gerallt-gymro.html | Gerald of Wales",
     "-> person-gerallt-gymro.html | Gerallt Gymro"),
    ("-> person-theophilus-evans.html | Theophilus Evans",
     "-> person-theophilus-evans.html | Theophilus Evans"),
    ("-> person-theophilus-jones.html | Theophilus Jones",
     "-> person-theophilus-jones.html | Theophilus Jones"),
    ("-> town-llanwrtyd-wells.html | Llanwrtyd Wells",
     "-> town-llanwrtyd-wells.html | Llanwrtyd"),
    ("-> town-rhayader.html | Rhayader",
     "-> town-rhayader.html | Rhaeadr Gwy"),
    ("-> place-cantref-gwerthrynion-ceri.html | Gwerthrynion and Ceri",
     "-> place-cantref-gwerthrynion-ceri.html | Gwerthrynion a Cheri"),
    ("-> place-cantref-maelienydd.html | The Cantref of Maelienydd",
     "-> place-cantref-maelienydd.html | Cantref Maelienydd"),
    ("-> place-maen-serth-and-the-stone-rows-of-rhayader.html | Maen Serth and the Stone Rows of Rhayader",
     "-> place-maen-serth-and-the-stone-rows-of-rhayader.html | Maen Serth a Rhesi Meini Rhaeadr Gwy"),
    ("-> place-standing-stones-of-llanwrthwl-llanelwedd-and-aberedw.html | The Standing Stones of Llanwrthwl, Llanelwedd and Aberedw",
     "-> place-standing-stones-of-llanwrthwl-llanelwedd-and-aberedw.html | Meini Hirion Llanwrthwl, Llanelwedd ac Aberedw"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("standing-stones-of-st-harmon-abbey-cwmhir-and-llanwrtyd", "The Standing Stones of St Harmon, Abbey Cwmhir and Llanwrtyd", "Meini Hirion Llanarmon, Abaty Cwm-hir a Llanwrtyd", "ancient", 52.38073, -3.54291,
     "Bronze Age", "stone", "",
     "Four scheduled standing stones of mid Wales: Cwm y Saeson in St Harmon, Llyn Dwr by Abbey Cwmhir, and the Cambrian Factory and Cwm Irfon stones at Llanwrtyd Wells.",
     "Pedwar maen hir cofrestredig yng nghanolbarth Cymru: Cwm y Saeson yn Llanarmon, Llyn Dŵr ger Abaty Cwm-hir, a meini’r Cambrian Factory a Chwm Irfon yn Llanwrtyd."),
]

PHOTOS = {
 'standing-stones-of-st-harmon-abbey-cwmhir-and-llanwrtyd': ('Standing stone near Cefn Llech Farm - geograph.org.uk - 1913926.jpg', 'The Cwm y Saeson standing stone, with its fallen partner, near St Harmon', 'Maen hir Cwm y Saeson, a’i gymar ar lawr, ger Llanarmon', 'Philip Halling, CC BY-SA 2.0'),
}
