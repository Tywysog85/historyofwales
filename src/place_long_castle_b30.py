"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b30:
Llangibby Castle (new place "llangibby-castle", the ruined castle of Tregrug above the Usk), Llys Gwenllian (new place
"llys-gwenllian", the mound and bailey at Ystrad by Denbigh; not Gwenllian ferch Gruffydd of Kidwelly, whose page is
"gwenllian") and Nantcribba Castle (new place "nantcribba-castle", the mound on the rock by Offa's Dyke at Forden).
Same format as src/place_long_castle_b01.py, written as (English, Cymraeg) pairs. None of the three had a place, LONG,
GROW or ADD entry before, so nothing old was taken out.

Left out for want of sources that could be opened here (Cadw's full reports answered 403 on 14 December 2026 and
Coflein is blocked): Llangibby Motte (Cadw MM110; it is named in a sentence on the Llangibby Castle page), Llangiwa
Castle (its castles_data point is Cadw's Llanquian Castle, GM225, near Cowbridge, not Llangua in Monmouthshire),
Llanthomas Castle Mound (BR078) and Morganstown Castle Mound (GM256).

New sources, prefix cb30-, each opened and read on 14 December 2026: William Coxe, An Historical Tour in Monmouthshire
(1801), pp. 117–120; J. R. Phillips, Memoirs of the Civil War in Wales and the Marches (1874), vol. I p. 318 and vol.
II pp. 216–217 and 279; G. T. Clark, Cartae et alia munimenta de Glamorgan, vol. III (1910), pp. 1004–1005; RCAHMW,
Inventory of the County of Montgomery (1911), pp. 34–36; "The Parish of Forden", Montgomeryshire Collections XVII
(1884), pp. 84–90 and 112–114; John Williams, The Records of Denbigh and its Lordship (1860), pp. 3, 6 and 12–13, and
Ancient and Modern Denbigh (1856), p. 67; J. E. Lloyd, A History of Wales (1911), vol. I p. 240 and vol. II pp. 685,
734, 750, 758, 760–761 and the genealogical tables; Samuel Lewis, A Topographical Dictionary of Wales (1849, British
History Online: Denbigh, Forden). The Cadw keys below give only what Cadw's own list of scheduled monuments holds for
each site (name, number, kind, period, community). Older keys reused for what their notes say: cb05-cartae-1322,
cs-phil-1644, cs-phil-cromwell.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
         "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")
_PHIL = ("John Roland Phillips (London: Longmans, Green, 1874); Internet Archive",
         "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive")
_RCM = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1911); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1911); Internet Archive")
_MC = ("Powysland Club, Montgomeryshire Collections, vol. XVII (London, 1884); Internet Archive",
       "Clwb Powysland, Montgomeryshire Collections, cyf. XVII (Llundain, 1884); Internet Archive")
_JW = ("John Williams (Denbigh: J. Williams, 1860); Internet Archive", "John Williams (Dinbych: J. Williams, 1860); Internet Archive")

# ---------- Llangibby Castle ----------
_s("cb30-cadw-llangibby", "Cadw", "Cadw", "Llangibby Castle (Castell Tregrug): scheduled monument MM109", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Llangibby Castle (Castell Tregrug)’, number MM109, as a medieval castle "
   "in the community of Llangybi, Monmouthshire.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Llangibby Castle (Castell Tregrug)’, rhif MM109, yn gastell "
   "canoloesol yng nghymuned Llangybi, Sir Fynwy.",
   _SAM + "365")
_s("cb30-cadw-llangibbymound", "Cadw", "Cadw", "Llangibby Castle Mound: scheduled monument MM110", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Llangibby Castle Mound’, number MM110, as a medieval motte in the "
   "community of Llangybi, Monmouthshire.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Llangibby Castle Mound’, rhif MM110, yn fwnt canoloesol yng "
   "nghymuned Llangybi, Sir Fynwy.",
   _SAM + "584")
_s("cb30-cadw-ffynnoncybi", "Cadw", "Cadw", "Ffynnon Cybi (St. Cybi’s Well): scheduled monument MM332", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Ffynnon Cybi (St. Cybi’s Well)’, number MM332, as a medieval holy well "
   "in Monmouthshire, near Llangybi.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Ffynnon Cybi (St. Cybi’s Well)’, rhif MM332, yn ffynnon "
   "gysegredig ganoloesol yn Sir Fynwy, ger Llangybi.",
   _SAM + "1045")
_s("cb30-coxe-castle", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, chapter 13, pp. 117–118: Langibby House and Castle", *_COXE,
   "From the upper road between Caerleon and Usk Coxe came down to Langibby, named from its church of St Cibby; west of "
   "the village, on a gentle slope under the ruins of an old castle, stood Langibby House of the Williams family, said "
   "to be by Inigo Jones, looking over the Usk, which sweeps along a rich and narrow vale, with the bold wooded heights of the long ridge joining Pencamawr rising from its banks and the hanging groves of Bertholly; on the brow of the hill above, in an extensive wood, the ruins were a "
   "square tower, much dilapidated, the walls of some apartments with springing columns and part of the roof they "
   "carried; the outer walls enclosed a large oblong but irregular area, then an orchard giving excellent cider; "
   "pointed arches showed it was built after Gothic architecture came in; the finest view was from a paddock to the "
   "north; anciently called Trergreg or Traygruck, it was held by the Clare earls of Gloucester, named in the dower of "
   "Maud, widow of Gilbert, the last male of the line, and came by inheritance to the Mortimer earls of March; "
   "Roger Mortimer styled himself lord of Tregrucke in his charter to the town of Usk; in the early 17th century it "
   "was the Williams family’s, and Cromwell named it a house well stored with arms and very strong; footnote quoting "
   "Leland: ‘The castle of Trergreg a ii. myles from Cair Usk in middle Venceland. Yt is otherwise communely cawlled "
   "Lankiby, bycawse it is in the paroche of Kibby.’",
   "O’r ffordd uchaf rhwng Caerllion a Brynbuga daeth Coxe i lawr i Langibby, a enwyd o’i eglwys i Sant Cybi; i’r "
   "gorllewin o’r pentref, ar lethr esmwyth dan adfeilion hen gastell, safai Plas Llangybi teulu Williams, a briodolid i "
   "Inigo Jones, yn edrych dros Wysg, sy’n ysgubo ar hyd dyffryn bras a chul, gydag uchelderau coediog y gefnen hir sy’n ymuno â Phencamawr yn codi o’i glannau a llwyni crog Bertholly; ar ael y bryn uwchben, mewn coedwig eang, yr adfeilion oedd tŵr sgwâr, wedi "
   "dadfeilio’n fawr, muriau rhai ystafelloedd gyda cholofnau’n tarddu a rhan o’r to a gynhalient; amgaeai’r muriau "
   "allanol ardal fawr hirgul ond afreolaidd, perllan bryd hynny yn rhoi seidr rhagorol; dangosai bwâu pigfain iddo gael "
   "ei godi wedi i bensaernïaeth Gothig gyrraedd; yr olygfa orau oedd o badog i’r gogledd; Trergreg neu Traygruck oedd "
   "ei hen enw, fe’i daliwyd gan ieirll Clare Caerloyw, fe’i henwir yng ngwaddol Maud, gweddw Gilbert, gwryw olaf y llinach, "
   "a daeth drwy etifeddiaeth at ieirll Mortimer y Mers; galwodd Roger Mortimer ei hun yn arglwydd Tregrucke yn ei siarter "
   "i dref Brynbuga; ar ddechrau’r 17eg ganrif roedd yn eiddo i deulu Williams, a’i alw gan Cromwell yn dŷ wedi’i stocio’n "
   "dda ag arfau ac yn gryf iawn; troednodyn yn dyfynnu Leland ar y castell ‘ii. filltir o Gaer Wysg’, a elwid yn "
   "gyffredin Lankiby am ei fod ym mhlwyf Cybi.",
   _AO + "historicaltourin00coxe")
_s("cb30-coxe-williams", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, chapter 13, pp. 118–120: the family of Williams and its pedigree", *_COXE,
   "Sir Trevor Williams was created a baronet in 1641; at the start of the civil wars he sided with Parliament and was "
   "active at the siege of Raglan Castle, then took the royal side with equal zeal; Cromwell ordered his arrest and "
   "described him as a dangerous man; he was active in the Restoration and lived to a great age, beloved and respected; "
   "the pedigree gives Rowland Williams of Langibby Castle, who married Sysyllt, daughter of Sir Edward Mansel of "
   "Margam; their son Sir Charles, sheriff, died 1641 and married Anne, daughter of Sir John Trevor; Sir Trevor died "
   "1692 and married Elizabeth, only daughter of Thomas Morgan of Machen; his grandson Sir John Williams died in 1738 "
   "without male issue and his daughter Ellen brought Langibby to her husband William Adams of Monmouth, who took the "
   "name and arms of Williams; she died in 1782; Sir John had sold the lordship of Caerwent and lands in Monmouthshire "
   "and Herefordshire under an Act of Parliament of the fifth year of William and Mary; a mile from Langibby the road "
   "gave a view of the bridge, church and castle of Usk.",
   "Crëwyd Syr Trevor Williams yn farwnig yn 1641; ar ddechrau’r rhyfeloedd cartref ochrodd gyda’r Senedd a bu’n "
   "weithgar yng ngwarchae Castell Rhaglan, yna cymerodd ochr y brenin gyda’r un sêl; gorchmynnodd Cromwell ei restio "
   "a’i ddisgrifio’n ddyn peryglus; bu’n weithgar yn yr Adferiad a byw i oedran mawr, yn annwyl ac uchel ei barch; mae’r "
   "ach yn rhoi Rowland Williams o Gastell Llangybi, a briododd Sysyllt, merch Syr Edward Mansel o Fargam; bu farw eu mab "
   "Syr Charles, siryf, yn 1641, a phriododd Anne, merch Syr John Trevor; bu farw Syr Trevor yn 1692 a phriododd "
   "Elizabeth, unig ferch Thomas Morgan o Fachen; bu farw ei ŵyr Syr John Williams yn 1738 heb etifedd gwryw a dug ei "
   "ferch Ellen Langibby i’w gŵr William Adams o Drefynwy, a gymerodd enw ac arfau Williams; bu hi farw yn 1782; roedd "
   "Syr John wedi gwerthu arglwyddiaeth Caer-went a thiroedd yn Sir Fynwy a Swydd Henffordd dan Ddeddf Seneddol pumed "
   "flwyddyn William a Mary; filltir o Langibby rhoddai’r ffordd olwg ar bont, eglwys a chastell Brynbuga.",
   _AO + "historicaltourin00coxe")
_s("cb30-cartae-tregrug", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta quae ad dominium de Glamorgan pertinent, vol. III, no. DCCCLII, pp. 1004–1005",
   "ed. G. T. Clark (Cardiff: William Lewis, 2nd edn, 1910); Internet Archive",
   "gol. G. T. Clark (Caerdydd: William Lewis, ail arg., 1910); Internet Archive",
   "Lands named in the inquisition post mortem of Johanna, wife of Gilbert de Clare, Earl of Gloucester and Hertford "
   "(35 Edward I, 1306–7): after Usk castle and town and other manors east of the Rumney comes ‘Tregroke castri et "
   "manerii extenta’, the extent of the castle and manor of Tregrug.",
   "Tiroedd a enwir yn yr ymchwiliad wedi marwolaeth Johanna, gwraig Gilbert de Clare, Iarll Caerloyw a Hertford (35 "
   "Edward I, 1306–7): ar ôl castell a thref Brynbuga a maenorau eraill i’r dwyrain o Afon Rhymni daw ‘Tregroke castri "
   "et manerii extenta’, stent castell a maenor Tregrug.",
   _AO + "cartaeetaliamuni03claruoft")
_s("cb30-phil-1644", "Phillips, Civil War in Wales", "Phillips, Rhyfel Cartref yng Nghymru",
   "Memoirs of the Civil War in Wales and the Marches, vol. II, pp. 216–217: the retaking of Monmouth, November 1644", *_PHIL,
   "While Colonel Massey was away, Major Throgmorton marched out of Monmouth towards Chepstow on Sunday 17 November; "
   "Royalist tenants of Lord Herbert sent word to Raglan that the town was weakly held, and Herbert sent to Colonel "
   "Progers and to ‘Sir Trevor Williams, who kept a garrison at his own house at Llangibby’, to send what forces they "
   "could spare; with 150 horse and foot from Raglan under Lord Charles Somerset they met near Monmouth at five in the "
   "morning on Tuesday the 19th.",
   "Tra oedd y Cyrnol Massey i ffwrdd, gorymdeithiodd yr Uwchgapten Throgmorton o Drefynwy tua Chas-gwent ddydd Sul 17 "
   "Tachwedd; anfonodd tenantiaid Brenhinol yr Arglwydd Herbert air i Raglan fod y dref wedi’i dal yn wan, ac anfonodd "
   "Herbert at y Cyrnol Progers ac at ‘Syr Trevor Williams, a gadwai garsiwn yn ei dŷ ei hun yn Llangybi’, i anfon pa "
   "luoedd bynnag a allent eu hepgor; gyda 150 o wŷr meirch a thraed o Raglan dan yr Arglwydd Charles Somerset "
   "cyfarfuont ger Trefynwy am bump y bore ddydd Mawrth y 19eg.",
   _AO + "memoirsofcivilwa02philiala/page/216")
_s("cb30-phil-1645", "Phillips, Civil War in Wales", "Phillips, Rhyfel Cartref yng Nghymru",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, p. 318, and vol. II, p. 279 note 3: Abergavenny, 1645", *_PHIL,
   "In 1645 Sir Jacob Astley summoned the people of Monmouthshire, Glamorgan and the other counties of South Wales to "
   "Abergavenny and asked them to go with him against the Scots; when he called on those for Parliament and those for the "
   "King to stand apart, Sir Trevor Williams of Llangibby, ‘who hitherto had been for the King’, told him ‘they came for "
   "both King and Parliament, and not to divide between them’, and most of the company dispersed; vol. II note: Sir "
   "Trevor Williams of Llangibby had been for the King but changed before the King came to Raglan, and was one of those "
   "the King seized at Abergavenny as a ‘hinderer’ to the relief of Hereford.",
   "Yn 1645 galwodd Syr Jacob Astley bobl Sir Fynwy, Morgannwg a siroedd eraill y De i’r Fenni a gofyn iddynt fynd gydag "
   "ef yn erbyn yr Albanwyr; pan alwodd ar y rhai dros y Senedd a’r rhai dros y Brenin i sefyll ar wahân, dywedodd Syr "
   "Trevor Williams o Langybi, ‘a fu hyd hynny dros y Brenin’, wrtho ‘eu bod wedi dod dros y Brenin a’r Senedd ill dau, "
   "nid i ymrannu rhyngddynt’, ac aeth y rhan fwyaf o’r cwmni ymaith; nodyn cyf. II: bu Syr Trevor dros y Brenin ond "
   "newidiodd cyn i’r Brenin ddod i Raglan, ac roedd yn un o’r rhai a ddaliodd y Brenin yn y Fenni fel ‘rhwystrwr’ i "
   "ryddhau Henffordd.",
   _AO + "memoirsofcivilwa01philiala/page/318")

_s("cb30-dwb-trevor", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "WILLIAMS, Sir TREVOR (c. 1623–1692), of Llangibby, Monmouth, politician",
   "A. H. Dodd, Dictionary of Welsh Biography, National Library of Wales", "A. H. Dodd, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
   "His father Sir Charles Williams died in March 1642; Trevor was made a baronet on 14 September 1642, garrisoned the old "
   "castle of Llangibby for the king with sixty men and took part in the operations of 1644 round Monmouth; he resisted "
   "Astley’s recruiting in August 1645, was arrested on the king’s order at Abergavenny on 11 September, helped in the siege "
   "of Raglan the next year, helped Sir Nicholas Kemeys seize Chepstow in 1648, and died in 1692.",
   "Bu farw ei dad Syr Charles Williams ym Mawrth 1642; gwnaed Trevor yn farwnig ar 14 Medi 1642, rhoddodd garsiwn o "
   "drigain o wŷr yn hen gastell Llangybi dros y brenin a bu yn yr ymgyrchoedd o gwmpas Trefynwy yn 1644; gwrthwynebodd "
   "recriwtio Astley ym mis Awst 1645, fe’i restiwyd ar orchymyn y brenin yn y Fenni ar 11 Medi, helpodd yng ngwarchae "
   "Rhaglan y flwyddyn wedyn, helpodd Syr Nicholas Kemeys i gipio Cas-gwent yn 1648, a bu farw yn 1692.",
   "https://biography.wales/article/s-WILL-TRE-1623")

# ---------- Llys Gwenllian ----------
_s("cb30-cadw-llysgwenllian", "Cadw", "Cadw", "Llys Gwenllian Mound & Bailey: scheduled monument DE019", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Llys Gwenllian Mound & Bailey’, number DE019, as a medieval motte and "
   "bailey in the community of Denbigh, Denbighshire.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Llys Gwenllian Mound & Bailey’, rhif DE019, yn fwnt a beili "
   "canoloesol yng nghymuned Dinbych, Sir Ddinbych.",
   _SAM + "3790")
_s("cb30-jw-llys", "Williams, Records of Denbigh", "Williams, Records of Denbigh",
   "The Records of Denbigh and its Lordship, pp. 11–13: Ystrad and Llys Gwenllian", *_JW,
   "‘Astret’ and ‘Kilforn’ lie in the Vale of Clwyd; Ystrad is diversified with ridges and richly wooded, but Kilford is an unbroken flat sinking towards the meeting of the Clwyd and the Ystrad, its lower lands still flooded two or three times a year; Ystrad boasts a "
   "remnant of antiquity marked on the Ordnance map and mentioned by Leland, nearly hidden by a dense wood: a tumulus "
   "at the back of a farmhouse called Llys, on the edge of a ridge on the right of the old road to Llanrhaeadr, just "
   "before the top of the hill going over Pont Ystrad; of considerable size, almost perfect, never explored; Leland "
   "(vol. v, p. 59) names the spot ‘Llesquenllean’ (Llys Gwenllian), the court of Gwenllian de Lacy, daughter of "
   "Llywelyn the Great, who held a life interest in ‘three towns’ by Denbigh, which at her death Edward I gave to "
   "Reginald Grey, lord of Ruthin, contrary to letters patent granted to Prince David ap Griffith; the king, at "
   "Denbigh on 23 October in the tenth year of his reign, confirmed this grant to Grey with the castle of Ruthin and "
   "most of the Vale of Clwyd; in Tudor times Ystrad was held by a branch of the Myddeltons: the will of Robert "
   "Myddelton of ‘Astratt’ dates from the third year of Queen Mary, and John Myddelton of ‘Astratt Farme’ was uncle of "
   "Sir Hugh Myddelton.",
   "Gorwedd ‘Astret’ a ‘Kilforn’ yn Nyffryn Clwyd; mae Ystrad yn amrywiol ei gefnennau ac yn goediog, ond tir gwastad di-dor yw Cilfwrn yn gostwng at gymer Clwyd ac Ystrad, a’i diroedd isaf dan lifogydd ddwy neu dair gwaith y flwyddyn o hyd; mae gan Ystrad "
   "weddill hynafol a nodir ar fap yr Ordnans ac a enwir gan Leland, bron o’r golwg mewn coedwig drwchus: twmpath y tu "
   "ôl i ffermdy o’r enw Llys, ar ymyl cefnen ar y dde i’r hen ffordd i Lanrhaeadr, ychydig cyn pen y bryn wrth fynd dros "
   "Bont Ystrad; o faint sylweddol, bron yn gyfan, heb ei archwilio erioed; mae Leland (cyf. v, t. 59) yn enwi’r fan "
   "‘Llesquenllean’ (Llys Gwenllian), llys Gwenllian de Lacy, merch Llywelyn Fawr, a ddaliai ‘dair tref’ ger Dinbych am "
   "ei hoes, a roddodd Edward I ar ei marwolaeth i Reginald Grey, arglwydd Rhuthun, yn groes i lythyrau breinio a roddwyd "
   "i’r Tywysog Dafydd ap Gruffudd; cadarnhaodd y brenin, yn Ninbych ar 23 Hydref yn negfed flwyddyn ei deyrnasiad, y "
   "rhodd hon i Grey gyda chastell Rhuthun a’r rhan fwyaf o Ddyffryn Clwyd; yn oes y Tuduriaid daliai cangen o’r "
   "Myddeltoniaid Ystrad: mae ewyllys Robert Myddelton o ‘Astratt’ o drydedd flwyddyn y Frenhines Mari, ac roedd John "
   "Myddelton o ‘Astratt Farme’ yn ewythr i Syr Hugh Myddelton.",
   _AO + "medivalhistory00will")
_s("cb30-jw-survey", "Williams, Records of Denbigh", "Williams, Records of Denbigh",
   "The Records of Denbigh and its Lordship, pp. 3 and 6: De Beckele’s survey of the commote of Ceinmeirch", *_JW,
   "In the survey of the lordship, the commote of ‘Keymergh’ comes first, ‘because that is properly English’, that is, settled by the English at that time; the prince (the old Welsh sovereign) had "
   "nothing belonging to the lordship in this commote but the manor of ‘Astret Oweyn’ (Ystrad Owain) and certain "
   "wastes and wilds; after the conquest of Wales Henry de Lacy, Earl of Lincoln, made for himself the manor of "
   "‘Kylforn’ (Kilford); the total yearly value of the manor of Ystrad Owain was £11 19s 9½d.",
   "Yn arolwg yr arglwyddiaeth daw cwmwd ‘Keymergh’ yn gyntaf, am ei fod ‘yn briodol Seisnig’, hynny yw wedi’i wladychu gan Saeson bryd hynny; nid oedd gan y tywysog (yr hen deyrn Cymreig) ddim yn "
   "perthyn i’r arglwyddiaeth yn y cwmwd hwn ond maenor ‘Astret Oweyn’ (Ystrad Owain) a rhai diffeithdiroedd; wedi "
   "concwest Cymru gwnaeth Henry de Lacy, Iarll Lincoln, faenor ‘Kylforn’ (Cilfwrn) iddo’i hun; cyfanswm gwerth "
   "blynyddol maenor Ystrad Owain oedd £11 19s 9½c.",
   _AO + "medivalhistory00will")
_s("cb30-jw-latin", "Williams, Ancient and Modern Denbigh", "Williams, Ancient and Modern Denbigh",
   "Ancient and Modern Denbigh, p. 67: Gwenllian de Lacy",
   "John Williams (Denbigh: J. Williams, 1856); Internet Archive", "John Williams (Dinbych: J. Williams, 1856); Internet Archive",
   "Williams prints a note from an old Latin manuscript: Llywelyn, son of Iorwerth, prince of Wales, first married "
   "Tangwystl, and after her death married Joan, daughter of King John of England, by whom he had David the prince and "
   "Gwenllian, wife of John de Lacy, Earl of Lincoln; hence Williams took Gwenllian de Lacy, who held ‘three townes in "
   "Denbighland’ for life, to be a daughter of Llywelyn the Great.",
   "Mae Williams yn argraffu nodyn o hen lawysgrif Ladin: priododd Llywelyn fab Iorwerth, tywysog Cymru, Dangwystl yn "
   "gyntaf, ac wedi ei marw priododd Siwan, merch y Brenin John o Loegr, a chafodd ohoni Ddafydd y tywysog a Gwenllian, "
   "gwraig John de Lacy, Iarll Lincoln; felly credai Williams mai merch i Lywelyn Fawr oedd Gwenllian de Lacy, a "
   "ddaliai ‘dair tref yn nhir Dinbych’ am ei hoes.",
   _AO + "ancientmodernde00willgoog")
_s("cb30-lloyd-gwenllian", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, genealogical tables: the line of Gwynedd", *_LLOYD,
   "Among the children of Llywelyn ab Iorwerth the table gives David (died 1246, married Isabella de Breos) and "
   "Gwenllian, who died in 1281 and married William de Lacy.",
   "Ymhlith plant Llywelyn ab Iorwerth mae’r tabl yn rhoi Dafydd (bu farw 1246, priododd Isabella de Breos) a "
   "Gwenllian, a fu farw yn 1281 ac a briododd William de Lacy.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb30-lloyd-rhufoniog", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. I, p. 240: Rhufoniog", *_LLOYD,
   "Rhufoniog was an inland cantref, holding most of the moorlands of Hiraethog, bounded north and east by the Elwy, the "
   "Clwyd and the Clywedog; the Aled divided its commotes of Uwch Aled and Is Aled, and a third commote, Ystrad or "
   "Cymeirch, lay between the Lliwen and the Clywedog; there must have been a fortress on the rock of Denbigh, the "
   "Welsh Dinbych, long before Edward I; the bishop of Bangor had Llanrhaeadr.",
   "Cantref mewndirol oedd Rhufoniog, yn dal y rhan fwyaf o rostiroedd Hiraethog, a’i ffiniau i’r gogledd a’r dwyrain "
   "oedd Elwy, Clwyd a Chlywedog; rhannai Aled ei gymydau Uwch Aled ac Is Aled, a gorweddai trydydd cwmwd, Ystrad neu "
   "Gymeirch, rhwng Lliwen a Chlywedog; rhaid bod amddiffynfa ar graig Dinbych ymhell cyn Edward I; gan esgob Bangor yr "
   "oedd Llanrhaeadr.",
   _AO + "historyofwalesfr01lloyuoft")
_s("cb30-lloyd-estrad", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, p. 685 note 151: Llywelyn at Ystrad, 1230", *_LLOYD,
   "A charter copied by Ieuan Brydydd Hir from the original holds Llywelyn’s confirmation, given at ‘Estrad’ (near "
   "Denbigh) on 1 May 1230, of the purchase by ‘Idneved Vachan Senescallus noster’ (Ednyfed Fychan) of Rhos Fyneich "
   "from the heirs of Dineirth.",
   "Mae siarter a gopïwyd gan Ieuan Brydydd Hir o’r gwreiddiol yn dal cadarnhad Llywelyn, a roddwyd yn ‘Estrad’ (ger "
   "Dinbych) ar 1 Mai 1230, o bryniant ‘Idneved Vachan Senescallus noster’ (Ednyfed Fychan) o Ros Fyneich gan etifeddion "
   "Dineirth.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb30-lloyd-dafydd", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 760–761: Dafydd ap Gruffudd and the lordship of Denbigh", *_LLOYD,
   "By the settlement of 1277 Edward gave Dafydd two of the Four Cantrefs, Rhufoniog and Dyffryn Clwyd, with the "
   "lordship of Hope; in 1282 it was Dafydd, deeply dissatisfied with his position in his lordships of Denbigh and "
   "Hope, who first took up arms, taking Hawarden castle by assault on the eve of Palm Sunday, and the revolt became "
   "general.",
   "Trwy gytundeb 1277 rhoddodd Edward ddau o’r Pedwar Cantref i Ddafydd, Rhufoniog a Dyffryn Clwyd, gydag arglwyddiaeth "
   "yr Hob; yn 1282 Dafydd, yn anfodlon iawn ar ei sefyllfa yn ei arglwyddiaethau yn Ninbych a’r Hob, a gododd arfau "
   "gyntaf, gan gipio castell Penarlâg drwy ymosod arno ar noswyl Sul y Blodau, ac aeth y gwrthryfel yn gyffredinol.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb30-lewis-denbigh", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Denbigh", *_LEWIS,
   "Edward I gave the lordship to Davydd, brother of Llywelyn, who on Llywelyn’s death took the title of Prince of "
   "Wales and called an assembly of the native chieftains here; Edward then granted the castle and lordship to Henry de "
   "Lacy, Earl of Lincoln, who built a great castle on the site, walled the town a mile and a half round and gave "
   "privileges to the people; when a revolt broke out in North Wales under Madoc, son of Prince Llywelyn, Lacy advanced "
   "to save his castle, but near Denbigh on 11 November 1294 the Welsh attacked and were signally victorious, and the "
   "English were forced to retire; the Welsh first named the place Castell Caled-Vryn yn Rhôs, ‘the castle on the craggy hill in Rhôs’, and Denbigh comes from Dinbech, ‘a small hill’; it was said the castle was never quite finished, for Lacy’s son drowned in a deep well in the Red Tower and the grieving father, as Camden wrote, ‘desisted from his work before he had laid on the roof’; on Lacy’s death the lordship passed to Thomas, Earl of Lancaster, through his wife Alice, Lacy’s only daughter and heiress, and after Thomas’s attainder Edward II gave it to Hugh Despenser.",
   "Rhoddodd Edward I yr arglwyddiaeth i Ddafydd, brawd Llywelyn, a gymerodd deitl Tywysog Cymru ar farwolaeth Llywelyn "
   "a galw cynulliad o’r penaethiaid brodorol yma; yna rhoddodd Edward y castell a’r arglwyddiaeth i Henry de Lacy, "
   "Iarll Lincoln, a gododd gastell mawr ar y safle, codi mur filltir a hanner o gylch y dref a rhoi breintiau i’r bobl; "
   "pan dorrodd gwrthryfel yng Ngogledd Cymru dan Fadog, mab y Tywysog Llywelyn, symudodd Lacy ymlaen i achub ei gastell, "
   "ond ger Dinbych ar 11 Tachwedd 1294 ymosododd y Cymry a chael buddugoliaeth amlwg, a gorfodwyd y Saeson i gilio; Castell Caled-Vryn yn Rhôs, ‘y castell ar y bryn creigiog yn Rhos’, oedd yr enw Cymraeg cyntaf, a daw Dinbych o ‘fryn bychan’; dywedid na orffennwyd y castell yn llwyr, gan i fab Lacy foddi mewn ffynnon ddofn yn y Tŵr Coch ac i’r tad galarus, fel yr ysgrifennodd Camden, roi’r gorau i’w waith cyn gosod y to; ar farwolaeth Lacy aeth yr arglwyddiaeth i Thomas, Iarll Lancaster, drwy ei wraig Alice, unig ferch ac aeres Lacy, ac wedi difreinio Thomas rhoddodd Edward II hi i Hugh Despenser.",
   _BHO + "pp288-304")

# ---------- Nantcribba ----------
_s("cb30-cadw-nantcribau", "Cadw", "Cadw", "Nant-Cribau Castle Mound: scheduled monument MG148", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Nant-Cribau Castle Mound’, number MG148, as a medieval motte in the "
   "community of Forden, Powys.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Nant-Cribau Castle Mound’, rhif MG148, yn fwnt canoloesol yng "
   "nghymuned Ffordun, Powys.",
   _SAM + "2640")
_s("cb30-cadw-nantmoat", "Cadw", "Cadw", "Nant-Cribau Moated House Site: scheduled monument MG102", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Nant-Cribau Moated House Site’, number MG102, as a moated site in the "
   "community of Forden, Powys.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Nant-Cribau Moated House Site’, rhif MG102, yn safle â ffos yng "
   "nghymuned Ffordun, Powys.",
   _SAM + "2996")
_s("cb30-rcmont-nantcribau", "RCAHMW, Montgomery (1911)", "CBHC, Trefaldwyn (1911)",
   "An Inventory of the Ancient and Historical Monuments of the County of Montgomery, parish of Forden, nos. 174–178, pp. 34–36", *_RCM,
   "No. 175, The Gaer, Nant y Cribbau: an earthwork built on and around a sharp conical rock, blasted away to the east "
   "by quarrying so that it drops quite 100 feet; earth was laid on the south and west sides, making a sugar-loaf about "
   "120 feet from the bottom of the surrounding moat; the summit is 26 feet across north to south; the fosse is ringed "
   "by a low bank, and about 80 feet away an outer dyke and ditch surrounded the whole; Pennant visited about 1780 and "
   "wrote that remains of a little fort were found on taking away the top, but there are no signs of masonry and the "
   "Commission thought he had confused his notes with the moated house site; the mound lies just inside Wropton "
   "township; Offa’s Dyke runs 100 yards to the west, and within half a mile south-east is the historic ford of Rhyd y "
   "Groes over the Camlad; visited 28 July 1909. No. 177, The Moat: just west of the mound, by the farmhouse of Nant y "
   "Cribbau, a rectangular enclosure 180 by 120 feet in a moat still filled with water, probably the site of the "
   "medieval house of Nant y Cribbau. No. 178: Offa’s Dyke passes within 300 feet west of the mound and is here in "
   "excellent preservation. No. 174: the Roman station of Y Gaer or Caer Flos, half a mile north of Montgomery station, "
   "about 6½ acres.",
   "Rhif 175, Y Gaer, Nant y Cribau: gwrthglawdd a godwyd ar graig gonigol finiog ac o’i chwmpas, wedi’i chwythu ymaith "
   "i’r dwyrain gan chwarela fel ei bod yn disgyn bron 100 troedfedd; gosodwyd pridd ar yr ochrau deheuol a gorllewinol, "
   "gan wneud torth siwgr tua 120 troedfedd o waelod y ffos o’i chwmpas; mae’r copa’n 26 troedfedd ar draws o’r gogledd "
   "i’r de; mae clawdd isel o gylch y ffos, a thua 80 troedfedd i ffwrdd amgylchynai clawdd a ffos allanol y cyfan; "
   "ymwelodd Pennant tua 1780 ac ysgrifennu i olion caer fach gael eu darganfod wrth dynnu’r copa, ond nid oes ôl "
   "gwaith maen a chredai’r Comisiwn iddo gymysgu ei nodiadau â safle’r tŷ â ffos; saif y twmpath ychydig y tu mewn i "
   "drefgordd Wropton; mae Clawdd Offa 100 llath i’r gorllewin, ac o fewn hanner milltir i’r de-ddwyrain mae rhyd "
   "hanesyddol Rhyd y Groes dros Gamlad; ymwelwyd 28 Gorffennaf 1909. Rhif 177, Y Ffos: ychydig i’r gorllewin o’r "
   "twmpath, ger ffermdy Nant y Cribau, clostir petryal 180 wrth 120 troedfedd mewn ffos sy’n dal yn llawn dŵr, safle "
   "tebygol tŷ canoloesol Nant y Cribau. Rhif 178: mae Clawdd Offa’n pasio o fewn 300 troedfedd i’r gorllewin o’r twmpath "
   "ac mewn cyflwr rhagorol yma. Rhif 174: gorsaf Rufeinig Y Gaer neu Gaer Flos, hanner milltir i’r gogledd o orsaf "
   "Trefaldwyn, tua 6½ erw.",
   _AO + "inventoryofancie00roya")
_s("cb30-mc-moat", "Montgomeryshire Collections (1884)", "Montgomeryshire Collections (1884)",
   "‘The Parish of Forden’, Montgomeryshire Collections, vol. XVII, pp. 112–114: the Moat at Nantcribba and Offa’s Dyke", *_MC,
   "Near Nantcribba Hall, about half a mile from the parish church, an abrupt ‘boss of volcanic trap’ looks from a "
   "distance like a ruined castle; it is the largest moated mound in the district, forty feet high, in a large oval "
   "moated base court about forty by twenty-five yards, south of the Welshpool–Montgomery turnpike, with Offa’s Dyke "
   "between it and the road; quotes Pennant (1784 edition, vol. ii, p. 167): near the house of Nantcribba, seat of "
   "Lord Viscount Hereford, ‘rises a great conoid rock. A few years ago, on taking away the top, were discovered the "
   "remains of a little fort’, square, with a round tower probably at each corner, one nine feet across inside, the "
   "wall seven feet seven inches thick, small square rooms with door-cases of good freestone, the rest rough stone "
   "set in clay, probably ruined by fire (melted lead, charcoal and vitrified stuff); ‘There is no history relative to "
   "it’; on the top the stool of a vast oak; the rock is now quarried for road stone; Hartshorne: at Nantcribba Hall "
   "the dyke passes a circular entrenchment called The Moat, where it is very well preserved.",
   "Ger Neuadd Nant Cribau, tua hanner milltir o eglwys y plwyf, mae ‘cnap o drap folcanig’ serth sy’n edrych o bell fel "
   "castell adfeiliedig; dyma’r twmpath â ffos mwyaf yn y fro, deugain troedfedd o uchder, mewn beili hirgrwn mawr â "
   "ffos tua deugain wrth bump ar hugain llath, i’r de o dyrpeg y Trallwng–Trefaldwyn, gyda Chlawdd Offa rhyngddo a’r "
   "ffordd; dyfynnir Pennant (argraffiad 1784, cyf. ii, t. 167): ger tŷ Nant Cribau, cartref yr Arglwydd Is-iarll Hereford, "
   "‘cyfyd craig gonigol fawr’, a rai blynyddoedd ynghynt, wrth dynnu’r copa, cafwyd olion caer fach, sgwâr, gyda thŵr "
   "crwn ar bob cornel mae’n debyg, un yn naw troedfedd ar draws o’r tu mewn, y mur yn saith troedfedd saith modfedd o "
   "drwch, ystafelloedd bach sgwâr gyda fframiau drysau o garreg rydd dda, y gweddill o gerrig garw mewn clai, a "
   "ddinistriwyd gan dân mae’n debyg (plwm tawdd, siarcol a defnydd gwydrog); ‘Nid oes hanes yn ymwneud ag ef’; ar y copa "
   "boncyff derwen fawr; chwarelir y graig bellach am gerrig ffordd; Hartshorne: yn Neuadd Nant Cribau mae’r clawdd yn "
   "pasio gwrthglawdd crwn o’r enw Y Ffos, lle mae wedi’i gadw’n dda iawn.",
   _AO + "montycollections17powyuoft")
_s("cb30-mc-family", "Montgomeryshire Collections (1884)", "Montgomeryshire Collections (1884)",
   "‘The Parish of Forden’, Montgomeryshire Collections, vol. XVII, pp. 84–90: Forden families and Nantcribba", *_MC,
   "The lands of Forden formed part of the Walcheria of the barony of Caus, held under the Corbets of Caus Castle, and "
   "passed to Ralph, Earl of Stafford; Griffin de Fordyn, steward of the manors of Over and Nether Gorther to Earl Ralph "
   "(died 1372), was in the seventh generation from Sir Robert ap Madoc (died 1224); the manor of Over Gorther included "
   "Wropton or Nantcribba; a charter of Humphrey Stafford, first Duke of Buckingham, dated at Caus Castle on 9 February "
   "1446, granted lands in Nether Gorther and the vill of Wrobbeton or Nantcribba to his tenant and servant Meredith ap "
   "Cadwaladr ap Owen and his wife Gwenhwyfar, for their good services; Meredith was descended from Brochwel, prince of "
   "Powys; their heiress Lucy married David Lloyd of Leighton, and the estate stayed in the family for over two "
   "centuries, recorded by Lewys Dwnn under the heading ‘Welch Poole and Nant Criba, temp. Hen. V’, its head Sir Griffith Vaughan living in the time of Henry V; in 1543 Henry Lord Stafford confirmed Nantcribba to Robert Lloyd; the Purcells "
   "and then the Devereux family held it; Arthur Devereux of Nantcribba left it by will of 15 August 1709 to his nephew "
   "Arthur, father of Edward, eleventh Viscount Hereford; the estate was bought from Viscount Hereford in 1863 by John "
   "Naylor of Leighton Hall.",
   "Roedd tiroedd Ffordun yn rhan o Walcheria barwniaeth Cawres, a ddelid dan y Corbetiaid o Gastell Cawres, ac aethant "
   "i Ralph, Iarll Stafford; roedd Griffin de Fordyn, stiward maenorau Gorddwr Uchaf ac Isaf i’r Iarll Ralph (bu farw "
   "1372), yn y seithfed genhedlaeth o Syr Robert ap Madog (bu farw 1224); roedd maenor Gorddwr Uchaf yn cynnwys Wropton "
   "neu Nant Cribau; rhoddodd siarter Humphrey Stafford, Dug cyntaf Buckingham, dyddiedig yng Nghastell Cawres ar 9 "
   "Chwefror 1446, diroedd yng Ngorddwr Isaf a threfgordd Wrobbeton neu Nant Cribau i’w denant a’i was Meredydd ap "
   "Cadwaladr ab Owain a’i wraig Gwenhwyfar, am eu gwasanaeth da; disgynnai Meredydd o Frochwel, tywysog Powys; priododd "
   "eu haeres Lucy â Dafydd Llwyd o Dre’r-llai, ac arhosodd yr ystad yn y teulu am dros ddwy ganrif, fel y cofnododd "
   "Lewys Dwnn dan y pennawd ‘Welch Poole and Nant Criba, temp. Hen. V’, a’i phen Syr Gruffudd Fychan yn byw yn amser Harri V; yn 1543 cadarnhaodd Henry Arglwydd Stafford Nant Cribau i Robert Llwyd; wedyn daliwyd hi gan y "
   "Purceliaid a theulu Devereux; gadawodd Arthur Devereux o Nant Cribau hi drwy ewyllys 15 Awst 1709 i’w nai Arthur, "
   "tad Edward, unfed Is-iarll Hereford ar ddeg; prynwyd yr ystad gan yr Is-iarll Hereford yn 1863 gan John Naylor o "
   "Neuadd Tre’r-llai.",
   _AO + "montycollections17powyuoft")
_s("cb30-lloyd-gorddwr", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 734, 750 note 98 and 758: Gorddwr", *_LLOYD,
   "In 1263 Llywelyn ap Gruffudd and Gruffudd ap Gwenwynwyn made an alliance by which Gruffudd should have all "
   "conquests north of the Camlad and Llywelyn those south of it; Gruffudd at once annexed the lands of Thomas Corbet of "
   "Caus in the ‘Gorddwr’, the country ‘beyond the water’ of Severn; Llywelyn later held Gorddwr, taken by Gruffudd "
   "from Thomas Corbet, as far as Bausley; when war came in 1276–77, Peter Corbet won back Gorddwr.",
   "Yn 1263 gwnaeth Llywelyn ap Gruffudd a Gruffudd ap Gwenwynwyn gynghrair lle byddai gan Gruffudd bob concwest i’r "
   "gogledd o Gamlad a chan Lywelyn y rhai i’r de ohoni; cipiodd Gruffudd ar unwaith diroedd Thomas Corbet o Gawres yn y "
   "‘Gorddwr’, y wlad ‘dros y dŵr’ o Hafren; yn ddiweddarach daliai Llywelyn Orddwr, a gymerwyd gan Gruffudd oddi ar "
   "Thomas Corbet, hyd at Bausley; pan ddaeth rhyfel yn 1276–77, enillodd Peter Corbet Orddwr yn ôl.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb30-lewis-forden", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Forden", *_LEWIS,
   "Forden, in the Lower division of the hundred of Cawrse, 5 miles south of Welshpool, with 827 people; the Long "
   "Mountain, called by the Welsh Mynydd or Cefn Digoll, is partly in the parish; on it Henry, Earl of Richmond, "
   "afterwards Henry VII, mustered his supporters from Shropshire and North Wales and found every man who had promised "
   "to support him true, so the Welsh called it Digoll, ‘without loss’; the parish lies on the road from Montgomery to "
   "Welshpool, with the Severn and the Camlad running through it and fine views of Welshpool and Montgomery; its "
   "mansions are Nantcribba, Gunley and Edderton; the soil is a shallow earth on clay, giving wheat, oats, barley and some turnips; there is a quarry of trap stone, and the sessions for the Lower division of Cawrse are held at the Church House at Forden twice a year.",
   "Ffordun, yn rhaniad Isaf cantref Cawrse, 5 milltir i’r de o’r Trallwng, gyda 827 o bobl; mae Cefn Digoll yn rhannol "
   "yn y plwyf; arno casglodd Harri, Iarll Richmond, Harri VII wedyn, ei gefnogwyr o Swydd Amwythig a Gogledd Cymru a "
   "chael pob dyn a addawodd ei gefnogi yn ffyddlon, felly galwodd y Cymry ef yn Digoll, ‘heb golled’; saif y plwyf ar y "
   "ffordd o Drefaldwyn i’r Trallwng, gyda Hafren a Chamlad yn rhedeg drwyddo a golygfeydd hardd o’r Trallwng a "
   "Threfaldwyn; ei blastai yw Nant Cribau, Gunley ac Edderton; pridd bas ar glai yw’r tir, yn rhoi gwenith, ceirch, haidd a pheth maip; mae chwarel o garreg drap, a chynhelir sesiynau rhaniad Isaf Cawrse yn Nhŷ’r Eglwys yn Ffordun ddwywaith y flwyddyn.",
   _BHO + "pp338-356")


LONG["llangibby-castle"] = _page([
    ("Llangibby Castle, Castell Tregrug, is a ruined medieval castle on the brow of a wooded hill above the river Usk, just west of the village of Llangybi in Monmouthshire.[[cite:cb30-cadw-llangibby,cb30-coxe-castle]] It stands about two miles from the town of Usk, and in its day it was one of the castles of the great lordship of Usk.[[cite:cs-phil-cromwell,cb05-cartae-1322]] Its walls guarded the lords of Clare and Mortimer, and later the house of the Williams family, who held it through the civil wars.[[cite:cb30-coxe-castle,cb30-coxe-williams]]",
     "Castell canoloesol adfeiliedig yw Castell Tregrug, Llangybi, ar ael bryn coediog uwchben afon Wysg, ychydig i’r gorllewin o bentref Llangybi yn Sir Fynwy.[[cite:cb30-cadw-llangibby,cb30-coxe-castle]] Saif tua dwy filltir o dref Brynbuga, ac yn ei ddydd roedd yn un o gestyll arglwyddiaeth fawr Brynbuga.[[cite:cs-phil-cromwell,cb05-cartae-1322]] Gwarchodai ei furiau arglwyddi Clare a Mortimer, ac wedyn dŷ teulu Williams, a’i daliodd drwy’r rhyfeloedd cartref.[[cite:cb30-coxe-castle,cb30-coxe-williams]]"),
    ("|| Stands | On a wooded hilltop west of Llangybi, about two miles from Usk[[cite:cb30-coxe-castle,cs-phil-cromwell]]",
     "|| Saif | Ar ben bryn coediog i’r gorllewin o Langybi, tua dwy filltir o Frynbuga[[cite:cb30-coxe-castle,cs-phil-cromwell]]"),
    ("|| Old names | Tregrug, written Trergreg, Traygruck and Tregrucke[[cite:cb30-coxe-castle]]",
     "|| Hen enwau | Tregrug, a ysgrifennwyd Trergreg, Traygruck a Tregrucke[[cite:cb30-coxe-castle]]"),
    ("|| Lords | The Clare earls of Gloucester, then the Mortimer earls of March[[cite:cb30-coxe-castle]]",
     "|| Arglwyddi | Ieirll Clare Caerloyw, yna ieirll Mortimer y Mers[[cite:cb30-coxe-castle]]"),
    ("|| Later owners | The Williams family of Llangibby[[cite:cb30-coxe-williams]]",
     "|| Perchnogion diweddarach | Teulu Williams o Langybi[[cite:cb30-coxe-williams]]"),
    ("|| Protected | Scheduled monument MM109[[cite:cb30-cadw-llangibby]]",
     "|| Gwarchodir | Heneb gofrestredig MM109[[cite:cb30-cadw-llangibby]]"),
    ("## The Castle of Tregrug",
     "## Castell Tregrug"),
    ("The old name of the castle was Tregrug. Writers spelt it in many ways: Trergreg, Traygruck and Tregrucke. John Leland wrote that ‘the castle of Trergreg’ stood two miles from ‘Cair Usk’, in the middle of Wentland. He added that it was ‘otherwise communely cawlled Lankiby, bycawse it is in the paroche of Kibby’.[[cite:cb30-coxe-castle]]",
     "Tregrug oedd hen enw’r castell. Sillafai awduron ef mewn llawer ffordd: Trergreg, Traygruck a Tregrucke. Ysgrifennodd John Leland fod ‘castell Trergreg’ yn sefyll ddwy filltir o ‘Gaer Wysg’, yng nghanol Gwent. Ychwanegodd y’i gelwid yn gyffredin yn Lankiby, am ei fod ym mhlwyf Cybi.[[cite:cb30-coxe-castle]]"),
    ("The parish of Cybi is old ground. William Coxe wrote that the village takes its name from its church of Saint Cybi.[[cite:cb30-coxe-castle]] Not far off is Ffynnon Cybi, Saint Cybi’s Well, a medieval holy well that Cadw now protects as a scheduled monument.[[cite:cb30-cadw-ffynnoncybi]] So the castle rose in a parish that had honoured a saint of the Cymry long before it was built.",
     "Hen dir yw plwyf Cybi. Ysgrifennodd William Coxe fod y pentref yn cael ei enw o’i eglwys i Sant Cybi.[[cite:cb30-coxe-castle]] Heb fod ymhell mae Ffynnon Cybi, ffynnon gysegredig ganoloesol a warchodir bellach gan Cadw yn heneb gofrestredig.[[cite:cb30-cadw-ffynnoncybi]] Felly codwyd y castell mewn plwyf a fu’n anrhydeddu un o saint y Cymry ymhell cyn ei adeiladu."),
    ("Cadw also protects a second castle site in the same community: Llangibby Castle Mound, a medieval motte, scheduled as monument MM110.[[cite:cb30-cadw-llangibbymound]] The parish therefore holds two castles, the earthen mound and the stone castle on the hill.",
     "Mae Cadw hefyd yn gwarchod ail safle castell yn yr un gymuned: Twmpath Castell Llangybi, mwnt canoloesol, a gofrestrwyd yn heneb MM110.[[cite:cb30-cadw-llangibbymound]] Felly mae dau gastell yn y plwyf, y twmpath pridd a’r castell carreg ar y bryn."),
    ("## The Ruins on the Hill",
     "## Yr Adfeilion ar y Bryn"),
    ("William Coxe climbed up to the ruins in about 1800 and described what he found. The castle stood on the brow of the hill, surrounded by a large wood. Its remains were a square tower, much decayed, the walls of some rooms with columns springing from them, and part of the roof that those columns once carried.[[cite:cb30-coxe-castle]]",
     "Dringodd William Coxe at yr adfeilion tua 1800 a disgrifio’r hyn a welodd. Safai’r castell ar ael y bryn, a choedwig fawr o’i gwmpas. Ei olion oedd tŵr sgwâr, wedi dadfeilio’n fawr, muriau rhai ystafelloedd gyda cholofnau’n tarddu ohonynt, a rhan o’r to a gynhaliai’r colofnau hynny gynt.[[cite:cb30-coxe-castle]]"),
    ("The outer walls could still be traced. They closed in a large area, long but uneven in shape, and in Coxe’s day this ward was an orchard that gave excellent cider. Several pointed arches showed him that the castle was built after the Gothic style of building had come in.[[cite:cb30-coxe-castle]]",
     "Gellid olrhain y muriau allanol o hyd. Caeent ardal fawr, hir ond anwastad ei siâp, ac yn nyddiau Coxe perllan oedd y beili hwn, yn rhoi seidr rhagorol. Dangosai sawl bwa pigfain iddo mai wedi i’r dull Gothig o adeiladu gyrraedd y codwyd y castell.[[cite:cb30-coxe-castle]]"),
    ("The best view of the ruins, Coxe wrote, was from a paddock at the foot of the hill to the north. From there the walls stretched along the brow of the hill, hanging over the steep slope and set deep in the trees.[[cite:cb30-coxe-castle]]",
     "Yr olygfa orau o’r adfeilion, meddai Coxe, oedd o badog wrth droed y bryn i’r gogledd. Oddi yno ymestynnai’r muriau ar hyd ael y bryn, yn hongian dros y llethr serth ac yn ddwfn yn y coed.[[cite:cb30-coxe-castle]]"),
    ("## The Lords of Clare and Mortimer",
     "## Arglwyddi Clare a Mortimer"),
    ("Tregrug belonged to the earls of Gloucester of the house of Clare, the lords of Glamorgan and of Usk. It is named among the lands that formed the dower of Maud, widow of Gilbert, the last man of that line.[[cite:cb30-coxe-castle]] When Joan, wife of Earl Gilbert de Clare, died in 1306–7, the list of her lands included the castle and manor of Tregrug, set down in the same list as the castle and town of Usk.[[cite:cb30-cartae-tregrug]]",
     "Roedd Tregrug yn eiddo i ieirll Caerloyw o deulu Clare, arglwyddi Morgannwg a Brynbuga. Fe’i henwir ymhlith y tiroedd a ffurfiai waddol Maud, gweddw Gilbert, gŵr olaf y llinach honno.[[cite:cb30-coxe-castle]] Pan fu farw Johanna, gwraig yr Iarll Gilbert de Clare, yn 1306–7, roedd rhestr ei thiroedd yn cynnwys castell a maenor Tregrug, wedi’u nodi yn yr un rhestr â chastell a thref Brynbuga.[[cite:cb30-cartae-tregrug]]"),
    ("In 1322 Tregrug changed hands in a great exchange. Edward II allowed Hugh le Despenser the younger and his wife Eleanor to give the castles of Swansea, Oystermouth, Pennard, Loughor and Kilvey in Gower to the king’s niece Elizabeth, widow of John de Burgh, in return for Usk, Tregrug, Caerleon and other manors.[[cite:cb05-cartae-1322]]",
     "Yn 1322 newidiodd Tregrug ddwylo mewn cyfnewid mawr. Caniataodd Edward II i Hugh le Despenser yr ieuengaf a’i wraig Eleanor roi cestyll Abertawe, Ystumllwynarth, Pennard, Casllwchwr a Chilfái yng Ngŵyr i nith y brenin, Elizabeth, gweddw John de Burgh, yn gyfnewid am Frynbuga, Tregrug, Caerllion a maenorau eraill.[[cite:cb05-cartae-1322]]"),
    ("From the Clares the lordship passed by an heiress to the Mortimer earls of March. One of them, Roger Mortimer, called himself lord of Tregrucke in the charter that he gave to the town of Usk.[[cite:cb30-coxe-castle]]",
     "O’r teulu Clare aeth yr arglwyddiaeth drwy aeres at ieirll Mortimer y Mers. Galwodd un ohonynt, Roger Mortimer, ei hun yn arglwydd Tregrucke yn y siarter a roddodd i dref Brynbuga.[[cite:cb30-coxe-castle]]"),
    ("-> place-usk-castle.html | Usk Castle, the head of the lordship",
     "-> place-usk-castle.html | Castell Brynbuga, pen yr arglwyddiaeth"),
    ("## The Williams Family",
     "## Teulu Williams"),
    ("By the early 17th century the castle belonged to the Williams family. Below the ruins, on a gentle slope west of the village, they had their house, Llangibby House, which was said to be the work of Inigo Jones. From its windows the Usk could be seen sweeping along a rich and narrow vale. Across the river rose the long ridge that joins Pencamawr, clothed in wood from bottom to top, with the hanging groves of Bertholly below.[[cite:cb30-coxe-castle]]",
     "Erbyn dechrau’r 17eg ganrif roedd y castell yn eiddo i deulu Williams. Islaw’r adfeilion, ar lethr esmwyth i’r gorllewin o’r pentref, roedd eu tŷ, Plas Llangybi, y dywedid mai gwaith Inigo Jones ydoedd. O’i ffenestri gellid gweld Wysg yn ysgubo ar hyd dyffryn bras a chul. Dros yr afon codai’r gefnen hir sy’n ymuno â Phencamawr, wedi’i gwisgo mewn coed o’r gwaelod i’r brig, gyda llwyni crog Bertholly islaw.[[cite:cb30-coxe-castle]]"),
    ("Coxe printed their pedigree. Rowland Williams of Llangibby Castle married Sysyllt, daughter of Sir Edward Mansel of Margam. Their son Sir Charles, sheriff of the county, married Anne, daughter of Sir John Trevor, and died in 1642. Their son Sir Trevor Williams married Elizabeth, the only daughter of Thomas Morgan of Machen.[[cite:cb30-coxe-williams,cb30-dwb-trevor]]",
     "Argraffodd Coxe eu hach. Priododd Rowland Williams o Gastell Llangybi Sysyllt, merch Syr Edward Mansel o Fargam. Priododd eu mab Syr Charles, siryf y sir, Anne, merch Syr John Trevor, a bu farw yn 1642. Priododd eu mab hwythau, Syr Trevor Williams, Elizabeth, unig ferch Thomas Morgan o Fachen.[[cite:cb30-coxe-williams,cb30-dwb-trevor]]"),
    ("## Sir Trevor Williams and the Civil Wars",
     "## Syr Trevor Williams a’r Rhyfeloedd Cartref"),
    ("Sir Trevor Williams was made a baronet in 1642, and in the years of war that followed his house at Llangibby was a strong place.[[cite:cb30-dwb-trevor,cb30-coxe-williams]] In November 1644 he kept a garrison there for the king. When Parliament’s men marched out of Monmouth towards Chepstow on Sunday 17 November, Lord Herbert at Raglan sent to him for men. Soldiers from Raglan, Abergavenny and Llangibby met near Monmouth at five in the morning on Tuesday the 19th, forced the Dixton gate and won the town back.[[cite:cb30-phil-1644,cs-phil-1644]]",
     "Crëwyd Syr Trevor Williams yn farwnig yn 1642, ac ym mlynyddoedd y rhyfel a ddilynodd roedd ei dŷ yn Llangybi yn lle cadarn.[[cite:cb30-dwb-trevor,cb30-coxe-williams]] Ym mis Tachwedd 1644 cadwai garsiwn yno dros y brenin. Pan orymdeithiodd gwŷr y Senedd o Drefynwy tua Chas-gwent ddydd Sul 17 Tachwedd, anfonodd yr Arglwydd Herbert yn Rhaglan ato am wŷr. Cyfarfu milwyr o Raglan, y Fenni a Llangybi ger Trefynwy am bump y bore ddydd Mawrth y 19eg, torri drwy borth Dixton ac ennill y dref yn ôl.[[cite:cb30-phil-1644,cs-phil-1644]]"),
    ("By 1645 the gentlemen of Gwent were weary of war. Sir Jacob Astley called the people of Monmouthshire, Glamorgan and the other counties of South Wales to a great meeting at Abergavenny and asked them to march against the Scots. When he told those for Parliament and those for the king to stand apart, Sir Trevor stood up and answered him that ‘they came for both King and Parliament, and not to divide between them’. Most of the meeting went home.[[cite:cb30-phil-1645]]",
     "Erbyn 1645 roedd boneddigion Gwent wedi blino ar ryfel. Galwodd Syr Jacob Astley bobl Sir Fynwy, Morgannwg a siroedd eraill y De i gyfarfod mawr yn y Fenni a gofyn iddynt orymdeithio yn erbyn yr Albanwyr. Pan ddywedodd wrth y rhai dros y Senedd a’r rhai dros y brenin am sefyll ar wahân, cododd Syr Trevor a’i ateb eu bod wedi dod dros y Brenin a’r Senedd ill dau, nid i ymrannu rhyngddynt. Aeth y rhan fwyaf o’r cyfarfod adref.[[cite:cb30-phil-1645]]"),
    ("Soon afterwards the king seized him at Abergavenny as a ‘hinderer’ of the relief of Hereford.[[cite:cb30-phil-1645]] Sir Trevor then served Parliament and was active at the siege of Raglan Castle, and later he turned back to the royal side with the same energy.[[cite:cb30-coxe-williams]]",
     "Yn fuan wedyn daliodd y brenin ef yn y Fenni fel ‘rhwystrwr’ i ryddhau Henffordd.[[cite:cb30-phil-1645]] Yna gwasanaethodd Syr Trevor y Senedd a bu’n weithgar yng ngwarchae Castell Rhaglan, ac yn ddiweddarach trodd yn ôl at ochr y brenin gyda’r un egni.[[cite:cb30-coxe-williams]]"),
    ("In 1648 Chepstow Castle was taken for the king by Sir Nicholas Kemeys. Oliver Cromwell believed that Sir Trevor had set the plot on foot, and he ordered Colonel Saunders to seize him. Cromwell described him as ‘full of craft and subtlety, very bold and resolute’, with ‘a house at Llangibby well stored with arms and very strong’ and neighbours ready to rescue him.[[cite:cs-phil-cromwell]]",
     "Yn 1648 cipiwyd Castell Cas-gwent dros y brenin gan Syr Nicholas Kemeys. Credai Oliver Cromwell mai Syr Trevor a gychwynnodd y cynllwyn, a gorchmynnodd i’r Cyrnol Saunders ei ddal. Disgrifiodd Cromwell ef yn ddyn llawn crefft a chyfrwystra, yn eofn a phenderfynol iawn, gyda thŷ yn Llangybi wedi’i stocio’n dda ag arfau ac yn gryf iawn, a chymdogion parod i’w achub.[[cite:cs-phil-cromwell]]"),
    ("Sir Trevor came through it all. He worked for the restoration of the monarchy and lived to a great age, loved and respected, until his death in 1692.[[cite:cb30-coxe-williams]]",
     "Daeth Syr Trevor drwy’r cyfan. Gweithiodd dros adfer y frenhiniaeth a byw i oedran mawr, yn annwyl ac uchel ei barch, hyd ei farw yn 1692.[[cite:cb30-coxe-williams]]"),
    ("-> place-chepstow.html | Chepstow Castle, taken in 1648",
     "-> place-chepstow.html | Castell Cas-gwent, a gipiwyd yn 1648"),
    ("-> place-rhaglan.html | Raglan Castle",
     "-> place-rhaglan.html | Castell Rhaglan"),
    ("## The Estate After the Wars",
     "## Yr Ystad Wedi’r Rhyfeloedd"),
    ("The estate of Llangibby was once larger still. Sir John Williams, under an Act of Parliament of the fifth year of William and Mary, sold the lordship of Caerwent and other lands in Monmouthshire, with manors in Herefordshire.[[cite:cb30-coxe-williams]]",
     "Bu ystad Llangybi’n fwy fyth unwaith. Gwerthodd Syr John Williams, dan Ddeddf Seneddol pumed flwyddyn William a Mary, arglwyddiaeth Caer-went a thiroedd eraill yn Sir Fynwy, gyda maenorau yn Swydd Henffordd.[[cite:cb30-coxe-williams]]"),
    ("Sir Trevor’s grandson, another Sir John Williams, died in 1738 without a son. His daughter Ellen brought Llangibby to her husband, William Adams of Monmouth, who took the name and arms of Williams. Ellen died in 1782, and the estate passed to their son William.[[cite:cb30-coxe-williams]]",
     "Bu farw ŵyr Syr Trevor, Syr John Williams arall, yn 1738 heb fab. Daeth ei ferch Ellen â Llangybi i’w gŵr, William Adams o Drefynwy, a gymerodd enw ac arfau Williams. Bu farw Ellen yn 1782, ac aeth yr ystad i’w mab William.[[cite:cb30-coxe-williams]]"),
    ("Coxe rode on from Llangibby towards Usk. About a mile from the village the road opened a view of the bridge, the church and the castle of Usk, the old head of the lordship to which Tregrug had belonged.[[cite:cb30-coxe-williams]]",
     "Marchogodd Coxe ymlaen o Langybi tua Brynbuga. Tua milltir o’r pentref agorai’r ffordd olygfa o bont, eglwys a chastell Brynbuga, hen ben yr arglwyddiaeth y perthynai Tregrug iddi.[[cite:cb30-coxe-williams]]"),
    ("## Tregrug Today",
     "## Tregrug Heddiw"),
    ("Today the castle of Tregrug is a scheduled monument, protected by Cadw as a castle of the Middle Ages in the community of Llangybi.[[cite:cb30-cadw-llangibby]] Its square tower and long ward still crown the hill above the Usk. Lords of Clare and Mortimer held it, a Welsh baronet kept a garrison there in the civil wars, and Saint Cybi has given his name to the parish around it for many centuries.[[cite:cb30-coxe-castle,cb30-phil-1644]]",
     "Heddiw mae castell Tregrug yn heneb gofrestredig, a warchodir gan Cadw yn gastell o’r Oesoedd Canol yng nghymuned Llangybi.[[cite:cb30-cadw-llangibby]] Mae ei dŵr sgwâr a’i feili hir yn dal i goroni’r bryn uwchben Wysg. Fe’i daliwyd gan arglwyddi Clare a Mortimer, cadwodd barwnig Cymreig garsiwn yno yn y rhyfeloedd cartref, a rhoddodd Sant Cybi ei enw i’r plwyf o’i gwmpas ers canrifoedd lawer.[[cite:cb30-coxe-castle,cb30-phil-1644]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> person-cybi.html | Saint Cybi",
     "-> person-cybi.html | Sant Cybi"),
    ("-> place-caerleon.html | Caerleon",
     "-> place-caerleon.html | Caerllion"),
])


LONG["llys-gwenllian"] = _page([
    ("Llys Gwenllian is a castle mound with a bailey at Ystrad, just outside Denbigh, in the Vale of Clwyd.[[cite:cb30-cadw-llysgwenllian,cb30-jw-llys]] Its name means ‘Gwenllian’s court’. The Gwenllian remembered here is not the princess of Deheubarth who fell at Kidwelly in 1136, but Gwenllian, daughter of Llywelyn ab Iorwerth, the great prince of Gwynedd.[[cite:cb30-jw-llys,cb30-lloyd-gwenllian]] The mound stands in the old Welsh commote of Ystrad, where Llywelyn himself held court.[[cite:cb30-lloyd-rhufoniog,cb30-lloyd-estrad]]",
     "Twmpath castell gyda beili yn Ystrad, ychydig y tu allan i Ddinbych, yn Nyffryn Clwyd, yw Llys Gwenllian.[[cite:cb30-cadw-llysgwenllian,cb30-jw-llys]] Nid tywysoges Deheubarth a syrthiodd ger Cydweli yn 1136 yw’r Wenllian a gofir yma, ond Gwenllian, merch Llywelyn ab Iorwerth, tywysog mawr Gwynedd.[[cite:cb30-jw-llys,cb30-lloyd-gwenllian]] Saif y twmpath yn hen gwmwd Cymreig Ystrad, lle cynhaliai Llywelyn ei hun lys.[[cite:cb30-lloyd-rhufoniog,cb30-lloyd-estrad]]"),
    ("|| Stands | Behind the farm called Llys at Ystrad, by the old road from Denbigh to Llanrhaeadr[[cite:cb30-jw-llys]]",
     "|| Saif | Y tu ôl i’r fferm o’r enw Llys yn Ystrad, ger yr hen ffordd o Ddinbych i Lanrhaeadr[[cite:cb30-jw-llys]]"),
    ("|| Kind | A motte and bailey castle[[cite:cb30-cadw-llysgwenllian]]",
     "|| Math | Castell mwnt a beili[[cite:cb30-cadw-llysgwenllian]]"),
    ("|| Commote | Ystrad or Cymeirch, in the cantref of Rhufoniog[[cite:cb30-lloyd-rhufoniog]]",
     "|| Cwmwd | Ystrad neu Gymeirch, yng nghantref Rhufoniog[[cite:cb30-lloyd-rhufoniog]]"),
    ("|| Named for | Gwenllian, daughter of Llywelyn ab Iorwerth, died 1281[[cite:cb30-jw-llys,cb30-lloyd-gwenllian]]",
     "|| Enwyd ar ôl | Gwenllian, merch Llywelyn ab Iorwerth, bu farw 1281[[cite:cb30-jw-llys,cb30-lloyd-gwenllian]]"),
    ("|| Protected | Scheduled monument DE019[[cite:cb30-cadw-llysgwenllian]]",
     "|| Gwarchodir | Heneb gofrestredig DE019[[cite:cb30-cadw-llysgwenllian]]"),
    ("## The Mound in the Wood",
     "## Y Twmpath yn y Coed"),
    ("The historian John Williams of Denbigh searched for years before he found the mound, because a thick wood almost hid it. He described it in 1860. It stands at the back of a farmhouse called Llys, on the edge of a ridge, on the right-hand side of the old road to Llanrhaeadr, just before the top of the hill that goes over Pont Ystrad.[[cite:cb30-jw-llys]]",
     "Chwiliodd yr hanesydd John Williams o Ddinbych am flynyddoedd cyn dod o hyd i’r twmpath, gan fod coedwig drwchus bron yn ei guddio. Fe’i disgrifiodd yn 1860. Saif y tu ôl i ffermdy o’r enw Llys, ar ymyl cefnen, ar ochr dde’r hen ffordd i Lanrhaeadr, ychydig cyn pen y bryn sy’n mynd dros Bont Ystrad.[[cite:cb30-jw-llys]]"),
    ("Williams found the mound of considerable size and almost perfect, and as far as he knew it had never been dug into.[[cite:cb30-jw-llys]] Cadw now protects it as a motte and bailey of the Middle Ages: a raised mound for a tower, with an enclosure beside it.[[cite:cb30-cadw-llysgwenllian]]",
     "Cafodd Williams fod y twmpath o faint sylweddol a bron yn gyfan, a hyd y gwyddai ni fu neb yn cloddio iddo erioed.[[cite:cb30-jw-llys]] Mae Cadw bellach yn ei warchod yn fwnt a beili o’r Oesoedd Canol: twmpath uchel i dŵr, gyda chlostir wrth ei ymyl.[[cite:cb30-cadw-llysgwenllian]]"),
    ("The name is old. The traveller John Leland wrote the place down as ‘Llesquenllean’, his way of spelling Llys Gwenllian.[[cite:cb30-jw-llys]]",
     "Mae’r enw’n hen. Cofnododd y teithiwr John Leland y lle fel ‘Llesquenllean’, ei ffordd ef o sillafu Llys Gwenllian.[[cite:cb30-jw-llys]]"),
    ("## Gwenllian, Daughter of Llywelyn",
     "## Gwenllian, Merch Llywelyn"),
    ("Williams took the name to mean the court of Gwenllian, daughter of Llywelyn the Great.[[cite:cb30-jw-llys]] He printed a note from an old Latin manuscript which says that Llywelyn, son of Iorwerth, married first Tangwystl, and after her death Joan, daughter of King John of England, and that by Joan he had Dafydd the prince and Gwenllian.[[cite:cb30-jw-latin]]",
     "Credai Williams fod yr enw’n golygu llys Gwenllian, merch Llywelyn Fawr.[[cite:cb30-jw-llys]] Argraffodd nodyn o hen lawysgrif Ladin sy’n dweud i Lywelyn fab Iorwerth briodi Tangwystl yn gyntaf, ac wedi ei marw Siwan, merch y Brenin John o Loegr, ac iddo gael o Siwan Ddafydd y tywysog a Gwenllian.[[cite:cb30-jw-latin]]"),
    ("The historian J. E. Lloyd set out the family of Llywelyn ab Iorwerth in his History of Wales. Among Llywelyn’s children he names Dafydd, who died in 1246, and Gwenllian, who married William de Lacy and died in 1281.[[cite:cb30-lloyd-gwenllian]]",
     "Gosododd yr hanesydd J. E. Lloyd deulu Llywelyn ab Iorwerth yn ei History of Wales. Ymhlith plant Llywelyn mae’n enwi Dafydd, a fu farw yn 1246, a Gwenllian, a briododd William de Lacy ac a fu farw yn 1281.[[cite:cb30-lloyd-gwenllian]]"),
    ("Gwenllian held ‘three towns’, three townships near Denbigh, for the rest of her life. When she died, Edward I gave them to Reginald Grey, lord of Ruthin, although they had been promised by letters patent to her nephew, Prince Dafydd ap Gruffudd. The king confirmed this grant at Denbigh on 23 October in the tenth year of his reign, with the castle of Ruthin and most of the Vale of Clwyd.[[cite:cb30-jw-llys]]",
     "Daliai Gwenllian ‘dair tref’, tair trefgordd ger Dinbych, am weddill ei hoes. Pan fu farw, rhoddodd Edward I hwy i Reginald Grey, arglwydd Rhuthun, er iddynt gael eu haddo drwy lythyrau breinio i’w nai, y Tywysog Dafydd ap Gruffudd. Cadarnhaodd y brenin y rhodd hon yn Ninbych ar 23 Hydref yn negfed flwyddyn ei deyrnasiad, gyda chastell Rhuthun a’r rhan fwyaf o Ddyffryn Clwyd.[[cite:cb30-jw-llys]]"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn the Great",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr"),
    ("-> person-siwan.html | Siwan (Joan), Llywelyn’s wife",
     "-> person-siwan.html | Siwan, gwraig Llywelyn"),
    ("## The Commote of Ystrad",
     "## Cwmwd Ystrad"),
    ("In the old order of Gwynedd this land lay in the cantref of Rhufoniog. Lloyd described it as an inland cantref that held most of the broad moorland of Hiraethog, bounded on the north and east by the rivers Elwy, Clwyd and Clywedog.[[cite:cb30-lloyd-rhufoniog]]",
     "Yn hen drefn Gwynedd gorweddai’r tir hwn yng nghantref Rhufoniog. Disgrifiodd Lloyd ef yn gantref mewndirol a ddaliai’r rhan fwyaf o rostir eang Hiraethog, a’i ffiniau i’r gogledd a’r dwyrain oedd afonydd Elwy, Clwyd a Chlywedog.[[cite:cb30-lloyd-rhufoniog]]"),
    ("The river Aled divided its two commotes of Uwch Aled and Is Aled. A third commote, called Ystrad or Cymeirch, lay between the Lliwen and the Clywedog. Lloyd added that there must have been a fortress on the rock of Denbigh, the Welsh Dinbych, long before the time of Edward I.[[cite:cb30-lloyd-rhufoniog]]",
     "Rhannai afon Aled ei dau gwmwd, Uwch Aled ac Is Aled. Gorweddai trydydd cwmwd, o’r enw Ystrad neu Gymeirch, rhwng Lliwen a Chlywedog. Ychwanegodd Lloyd fod rhaid bod amddiffynfa ar graig Dinbych ymhell cyn amser Edward I.[[cite:cb30-lloyd-rhufoniog]]"),
    ("Llywelyn ab Iorwerth knew Ystrad well. On 1 May 1230, at ‘Estrad’ near Denbigh, he confirmed the purchase of Rhos Fyneich, near Colwyn Bay, by his steward Ednyfed Fychan.[[cite:cb30-lloyd-estrad]] So Ystrad was a place where the prince of Gwynedd gave his charters, in the very commote where his daughter’s name is kept.",
     "Adwaenai Llywelyn ab Iorwerth Ystrad yn dda. Ar 1 Mai 1230, yn ‘Estrad’ ger Dinbych, cadarnhaodd bryniant Rhos Fyneich, ger Bae Colwyn, gan ei ddistain Ednyfed Fychan.[[cite:cb30-lloyd-estrad]] Felly roedd Ystrad yn lle y rhoddai tywysog Gwynedd ei siarteri, yn yr union gwmwd lle cedwir enw ei ferch."),
    ("The great survey of the lordship of Denbigh, made after the conquest, remembered the old order too. It says that in this commote the prince of Wales had held nothing of the lordship but the manor of Ystrad Owain and some wastes and wild ground.[[cite:cb30-jw-survey]] That manor was worth £11 19s 9½d a year.[[cite:cb30-jw-survey]] The survey put this commote first of all, ‘because that is properly English’: after the conquest, English settlers had been planted on its land.[[cite:cb30-jw-survey]]",
     "Cofiai arolwg mawr arglwyddiaeth Dinbych, a wnaed wedi’r goncwest, yr hen drefn hefyd. Dywed nad oedd gan dywysog Cymru ddim o’r arglwyddiaeth yn y cwmwd hwn ond maenor Ystrad Owain a rhai diffeithdiroedd a thir gwyllt.[[cite:cb30-jw-survey]] Roedd y faenor honno’n werth £11 19s 9½c y flwyddyn.[[cite:cb30-jw-survey]] Rhoddodd yr arolwg y cwmwd hwn yn gyntaf oll, am ei fod ‘yn briodol Seisnig’: wedi’r goncwest, gosodwyd gwladychwyr Seisnig ar ei dir.[[cite:cb30-jw-survey]]"),
    ("-> person-ednyfed-fychan.html | Ednyfed Fychan, Llywelyn’s steward",
     "-> person-ednyfed-fychan.html | Ednyfed Fychan, distain Llywelyn"),
    ("## Dafydd ap Gruffudd and Denbigh",
     "## Dafydd ap Gruffudd a Dinbych"),
    ("Gwenllian’s nephew Dafydd ap Gruffudd became lord of this country. By the settlement of 1277 Edward I gave him two of the Four Cantrefs, Rhufoniog and Dyffryn Clwyd, with the lordship of Hope.[[cite:cb30-lloyd-dafydd]]",
     "Daeth nai Gwenllian, Dafydd ap Gruffudd, yn arglwydd ar y wlad hon. Trwy gytundeb 1277 rhoddodd Edward I iddo ddau o’r Pedwar Cantref, Rhufoniog a Dyffryn Clwyd, gydag arglwyddiaeth yr Hob.[[cite:cb30-lloyd-dafydd]]"),
    ("In 1282 it was Dafydd who first rose against the king. Deeply unhappy with his treatment in his lordships of Denbigh and Hope, he took Hawarden Castle by storm on the eve of Palm Sunday, and the rising spread across Wales.[[cite:cb30-lloyd-dafydd]] After the death of his brother Llywelyn he took the title of Prince of Wales and called the chieftains of the Cymry together at Denbigh to plan the war.[[cite:cb30-lewis-denbigh]]",
     "Yn 1282 Dafydd a gododd gyntaf yn erbyn y brenin. Yn anfodlon iawn ar y driniaeth a gâi yn ei arglwyddiaethau yn Ninbych a’r Hob, cipiodd Gastell Penarlâg drwy ymosod arno ar noswyl Sul y Blodau, a lledodd y gwrthryfel ar draws Cymru.[[cite:cb30-lloyd-dafydd]] Wedi marwolaeth ei frawd Llywelyn cymerodd deitl Tywysog Cymru a galw penaethiaid y Cymry ynghyd yn Ninbych i gynllunio’r rhyfel.[[cite:cb30-lewis-denbigh]]"),
    ("Edward then gave the castle and lordship of Denbigh to Henry de Lacy, Earl of Lincoln. He built a great new castle on the rock and closed the town within walls a mile and a half round.[[cite:cb30-lewis-denbigh]] Lacy also made a manor for himself at Kilford, on the flat land of the vale close to Ystrad.[[cite:cb30-jw-survey]]",
     "Yna rhoddodd Edward gastell ac arglwyddiaeth Dinbych i Henry de Lacy, Iarll Lincoln. Cododd ef gastell newydd mawr ar y graig a chau’r dref o fewn muriau filltir a hanner o gylch.[[cite:cb30-lewis-denbigh]] Gwnaeth Lacy faenor iddo’i hun hefyd yng Nghilfwrn, ar dir gwastad y dyffryn yn agos at Ystrad.[[cite:cb30-jw-survey]]"),
    ("The Cymry did not give up their land quietly. In 1294 Madog ap Llywelyn led a rising in north Wales. Near Denbigh, on 11 November 1294, the Welsh fell on Lacy’s army, won a clear victory and forced the English to retreat.[[cite:cb30-lewis-denbigh]]",
     "Ni roddodd y Cymry eu tir i fyny’n dawel. Yn 1294 arweiniodd Madog ap Llywelyn wrthryfel yng ngogledd Cymru. Ger Dinbych, ar 11 Tachwedd 1294, ymosododd y Cymry ar fyddin Lacy, ennill buddugoliaeth glir a gorfodi’r Saeson i gilio.[[cite:cb30-lewis-denbigh]]"),
    ("-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd",
     "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd"),
    ("-> person-madog-ap-llywelyn.html | Madog ap Llywelyn",
     "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn"),
    ("## Denbigh After the Conquest",
     "## Dinbych Wedi’r Goncwest"),
    ("The rock that rises above Ystrad had a Welsh name long before the English came. Lewis wrote that the Welsh first called the place Castell Caled-Vryn yn Rhôs, ‘the castle on the craggy hill in Rhôs’, and that the name Denbigh comes from the Welsh Dinbech, ‘a small hill’.[[cite:cb30-lewis-denbigh]]",
     "Roedd gan y graig sy’n codi uwchben Ystrad enw Cymraeg ymhell cyn i’r Saeson ddod. Ysgrifennodd Lewis mai Castell Caled-Vryn yn Rhôs, ‘y castell ar y bryn creigiog yn Rhos’, oedd yr enw Cymraeg cyntaf ar y lle, a bod Dinbych yn golygu ‘bryn bychan’.[[cite:cb30-lewis-denbigh]]"),
    ("Henry de Lacy’s great castle was said never to have been quite finished. His son fell into a deep well in the Red Tower and was drowned, and the grieving father, in the words of the historian Camden, ‘desisted from his work before he had laid on the roof’.[[cite:cb30-lewis-denbigh]]",
     "Dywedid na orffennwyd castell mawr Henry de Lacy yn llwyr erioed. Syrthiodd ei fab i ffynnon ddofn yn y Tŵr Coch a boddi, a rhoddodd y tad galarus, yng ngeiriau’r hanesydd Camden, y gorau i’w waith cyn gosod y to.[[cite:cb30-lewis-denbigh]]"),
    ("When Lacy died, the lordship passed to Thomas, Earl of Lancaster, through his wife Alice, Lacy’s only daughter and heiress. After Thomas lost his lands, Edward II gave Denbigh to his favourite, Hugh Despenser.[[cite:cb30-lewis-denbigh]] Through all these changes the old Welsh manor of Ystrad Owain was still counted in the survey of the lordship, a reminder of the princes who had held it.[[cite:cb30-jw-survey]]",
     "Pan fu farw Lacy, aeth yr arglwyddiaeth i Thomas, Iarll Lancaster, drwy ei wraig Alice, unig ferch ac aeres Lacy. Wedi i Thomas golli ei diroedd, rhoddodd Edward II Ddinbych i’w ffefryn, Hugh Despenser.[[cite:cb30-lewis-denbigh]] Drwy’r holl newidiadau hyn cyfrifid hen faenor Gymreig Ystrad Owain yn arolwg yr arglwyddiaeth o hyd, i gofio’r tywysogion a fu’n ei dal.[[cite:cb30-jw-survey]]"),
    ("The church held land here too. Lloyd noted that the bishop of Bangor had Llanrhaeadr, the parish just beyond Pont Ystrad on the old road from Denbigh.[[cite:cb30-lloyd-rhufoniog,cb30-jw-llys]]",
     "Daliai’r eglwys dir yma hefyd. Nododd Lloyd mai gan esgob Bangor yr oedd Llanrhaeadr, y plwyf ychydig y tu hwnt i Bont Ystrad ar yr hen ffordd o Ddinbych.[[cite:cb30-lloyd-rhufoniog,cb30-jw-llys]]"),
    ("## Ystrad in Later Years",
     "## Ystrad yn y Blynyddoedd Wedyn"),
    ("The land around the mound is gentle and green. Williams described Ystrad as broken by low ridges and richly wooded, especially around Ystrad Hall.[[cite:cb30-jw-llys]] Kilford below it was an unbroken flat, sinking gently towards the meeting of the Clwyd and the Ystrad, and its lower fields were still flooded two or three times a year.[[cite:cb30-jw-llys]]",
     "Mae’r tir o gwmpas y twmpath yn esmwyth a gwyrdd. Disgrifiodd Williams Ystrad yn llawn cefnennau isel ac yn goediog, yn enwedig o gwmpas Neuadd Ystrad.[[cite:cb30-jw-llys]] Islaw iddo roedd Cilfwrn yn dir gwastad di-dor, yn gostwng yn raddol at gymer Clwyd ac Ystrad, a’i gaeau isaf dan lifogydd ddwy neu dair gwaith y flwyddyn o hyd.[[cite:cb30-jw-llys]]"),
    ("In the time of the Tudors, Ystrad was the home of a branch of the Myddelton family. The will of Robert Myddelton of ‘Astratt’ was made in the third year of Queen Mary, and John Myddelton of ‘Astratt Farme’ was the uncle of Sir Hugh Myddelton, alderman of London and Denbigh.[[cite:cb30-jw-llys]]",
     "Yn oes y Tuduriaid, Ystrad oedd cartref cangen o deulu Myddelton. Gwnaed ewyllys Robert Myddelton o ‘Astratt’ yn nhrydedd flwyddyn y Frenhines Mari, ac roedd John Myddelton o ‘Astratt Farme’ yn ewythr i Syr Hugh Myddelton, henadur Llundain a Dinbych.[[cite:cb30-jw-llys]]"),
    ("-> person-hugh-myddelton.html | Sir Hugh Myddelton",
     "-> person-hugh-myddelton.html | Syr Hugh Myddelton"),
    ("## The Court of Gwenllian",
     "## Llys Gwenllian"),
    ("Llys Gwenllian keeps the name of a daughter of the house of Gwynedd in the heart of the Vale of Clwyd. It stands in the commote of Ystrad, where her father gave his charters, close to the rock of Denbigh, where her nephew Dafydd gathered the chieftains of Wales.[[cite:cb30-jw-llys,cb30-lloyd-estrad,cb30-lewis-denbigh]] Cadw protects the mound and its bailey as a scheduled monument, and it stands among the castles of Wales as Llys Gwenllian.[[cite:cb30-cadw-llysgwenllian]]",
     "Mae Llys Gwenllian yn cadw enw merch o deulu Gwynedd yng nghanol Dyffryn Clwyd. Saif yng nghwmwd Ystrad, lle rhoddai ei thad ei siarteri, yn agos at graig Dinbych, lle casglodd ei nai Dafydd benaethiaid Cymru.[[cite:cb30-jw-llys,cb30-lloyd-estrad,cb30-lewis-denbigh]] Mae Cadw yn gwarchod y twmpath a’i feili yn heneb gofrestredig, ac mae’n sefyll ymhlith cestyll Cymru fel Llys Gwenllian.[[cite:cb30-cadw-llysgwenllian]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-denbigh-castle.html | Denbigh Castle",
     "-> place-denbigh-castle.html | Castell Dinbych"),
    ("-> place-ruthin-castle.html | Ruthin Castle",
     "-> place-ruthin-castle.html | Castell Rhuthun"),
    ("-> person-gwenllian.html | Gwenllian ferch Gruffydd, the princess who fell at Kidwelly (a different Gwenllian)",
     "-> person-gwenllian.html | Gwenllian ferch Gruffydd, y dywysoges a syrthiodd ger Cydweli (Gwenllian arall)"),
])


LONG["nantcribba-castle"] = _page([
    ("Nantcribba Castle, the Gaer of Nant y Cribau, is a castle mound built on and around a steep rock in the parish of Forden, between Welshpool and Montgomery.[[cite:cb30-rcmont-nantcribau,cb30-cadw-nantcribau]] Offa’s Dyke runs just to the west of it, and beside it lies the moated site of the medieval house of Nant y Cribau.[[cite:cb30-rcmont-nantcribau,cb30-cadw-nantmoat]] It stands in the old land of Gorddwr, ‘beyond the water’ of the Severn, which the princes of Powys and Gwynedd fought to win back.[[cite:cb30-mc-family,cb30-lloyd-gorddwr]]",
     "Twmpath castell a godwyd ar graig serth ac o’i chwmpas ym mhlwyf Ffordun, rhwng y Trallwng a Threfaldwyn, yw Castell Nant Cribau, Gaer Nant y Cribau.[[cite:cb30-rcmont-nantcribau,cb30-cadw-nantcribau]] Mae Clawdd Offa’n rhedeg ychydig i’r gorllewin ohono, ac wrth ei ymyl mae safle â ffos tŷ canoloesol Nant y Cribau.[[cite:cb30-rcmont-nantcribau,cb30-cadw-nantmoat]] Saif yn hen wlad Gorddwr, ‘dros y dŵr’ o Hafren, y bu tywysogion Powys a Gwynedd yn ymladd i’w hennill yn ôl.[[cite:cb30-mc-family,cb30-lloyd-gorddwr]]"),
    ("|| Stands | By Nantcribba Hall in Forden, on the road from Welshpool to Montgomery[[cite:cb30-mc-moat,cb30-lewis-forden]]",
     "|| Saif | Ger Neuadd Nant Cribau yn Ffordun, ar y ffordd o’r Trallwng i Drefaldwyn[[cite:cb30-mc-moat,cb30-lewis-forden]]"),
    ("|| Kind | A castle mound on a conical rock, inside a moat and an outer ditch[[cite:cb30-rcmont-nantcribau]]",
     "|| Math | Twmpath castell ar graig gonigol, o fewn ffos a ffos allanol[[cite:cb30-rcmont-nantcribau]]"),
    ("|| Height | About 120 feet from the bottom of the moat[[cite:cb30-rcmont-nantcribau]]",
     "|| Uchder | Tua 120 troedfedd o waelod y ffos[[cite:cb30-rcmont-nantcribau]]"),
    ("|| Old land | Gorddwr, the manor of Over Gorther[[cite:cb30-mc-family,cb30-lloyd-gorddwr]]",
     "|| Hen wlad | Gorddwr, maenor Gorddwr Uchaf[[cite:cb30-mc-family,cb30-lloyd-gorddwr]]"),
    ("|| Protected | Scheduled monument MG148; the moated house site is MG102[[cite:cb30-cadw-nantcribau,cb30-cadw-nantmoat]]",
     "|| Gwarchodir | Heneb gofrestredig MG148; safle’r tŷ â ffos yw MG102[[cite:cb30-cadw-nantcribau,cb30-cadw-nantmoat]]"),
    ("## A Castle on a Rock",
     "## Castell ar Graig"),
    ("The Royal Commission on Ancient Monuments came here on 28 July 1909. Its inspectors found an earthwork raised on and around a sharp cone of rock. On the east side quarrymen had blasted the rock away, so that it now dropped almost 100 feet. On the south and west sides earth had been heaped against the rock, making the whole mass into a sugar-loaf about 120 feet high from the bottom of the moat around it.[[cite:cb30-rcmont-nantcribau]]",
     "Daeth y Comisiwn Brenhinol ar Henebion yma ar 28 Gorffennaf 1909. Cafodd ei arolygwyr wrthglawdd a godwyd ar gôn miniog o graig ac o’i gwmpas. Ar yr ochr ddwyreiniol roedd chwarelwyr wedi chwythu’r graig ymaith, fel ei bod bellach yn disgyn bron 100 troedfedd. Ar yr ochrau deheuol a gorllewinol pentyrrwyd pridd yn erbyn y graig, gan droi’r cyfan yn dorth siwgr tua 120 troedfedd o uchder o waelod y ffos o’i chwmpas.[[cite:cb30-rcmont-nantcribau]]"),
    ("The summit measures 26 feet across from north to south. A low bank runs round the outside of the moat, and about 80 feet further out an outer bank and ditch once closed in the whole site.[[cite:cb30-rcmont-nantcribau]] The Commission placed it among the mounts with enclosures that the Normans and the Cymry built in the Middle Ages.[[cite:cb30-rcmont-nantcribau]]",
     "Mae’r copa’n 26 troedfedd ar draws o’r gogledd i’r de. Mae clawdd isel yn rhedeg o gwmpas y tu allan i’r ffos, a thua 80 troedfedd ymhellach allan bu clawdd a ffos allanol unwaith yn cau’r safle cyfan.[[cite:cb30-rcmont-nantcribau]] Gosododd y Comisiwn ef ymhlith y mwntiau gyda chlostiroedd a gododd y Normaniaid a’r Cymry yn yr Oesoedd Canol.[[cite:cb30-rcmont-nantcribau]]"),
    ("A local history of the parish, printed in 1884, called it ‘an abrupt boss of volcanic trap’ which looks from a distance like a ruined castle. It counted it the largest moated mound in the district, forty feet high, standing within a large oval base court, also moated, about forty yards long and twenty-five yards wide.[[cite:cb30-mc-moat]] Even then the rock was being quarried for stone to mend the roads.[[cite:cb30-mc-moat]]",
     "Galwodd hanes lleol y plwyf, a argraffwyd yn 1884, ef yn ‘gnap serth o drap folcanig’ sy’n edrych o bell fel castell adfeiliedig. Cyfrifai mai hwn oedd y twmpath â ffos mwyaf yn y fro, deugain troedfedd o uchder, yn sefyll o fewn beili hirgrwn mawr, hefyd â ffos, tua deugain llath o hyd a phum llath ar hugain o led.[[cite:cb30-mc-moat]] Hyd yn oed bryd hynny roedd y graig yn cael ei chwarela am gerrig i drwsio’r ffyrdd.[[cite:cb30-mc-moat]]"),
    ("## What Pennant Recorded",
     "## Yr Hyn a Gofnododd Pennant"),
    ("Thomas Pennant rode this way in about 1780, through the Roman camp called the Gaer and on past the house of Nantcribba. There, he wrote, ‘rises a great conoid rock. A few years ago, on taking away the top, were discovered the remains of a little fort.’[[cite:cb30-mc-moat]]",
     "Marchogodd Thomas Pennant y ffordd hon tua 1780, drwy’r gwersyll Rhufeinig o’r enw’r Gaer ac ymlaen heibio i dŷ Nant Cribau. Yno, ysgrifennodd, ‘cyfyd craig gonigol fawr’, ac ychydig flynyddoedd ynghynt, wrth dynnu’r copa, cafwyd olion caer fach.[[cite:cb30-mc-moat]]"),
    ("The fort had been square, Pennant wrote, with a round tower probably at each corner. One tower was still almost whole, only nine feet across inside, with a wall seven feet seven inches thick. There had been small square rooms with door frames of good freestone, and the rest was rough stone set in clay.[[cite:cb30-mc-moat]]",
     "Bu’r gaer yn sgwâr, ysgrifennodd Pennant, gyda thŵr crwn ar bob cornel mae’n debyg. Roedd un tŵr bron yn gyfan o hyd, dim ond naw troedfedd ar draws o’r tu mewn, gyda mur saith troedfedd saith modfedd o drwch. Bu ystafelloedd bach sgwâr gyda fframiau drysau o garreg rydd dda, a’r gweddill o gerrig garw wedi’u gosod mewn clai.[[cite:cb30-mc-moat]]"),
    ("Pennant thought the place had been ruined by fire, for he saw melted lead mixed with charcoal and pieces of stone turned to glass. On the top grew the stump of a huge oak. ‘There is no history relative to it,’ he wrote.[[cite:cb30-mc-moat]]",
     "Credai Pennant i’r lle gael ei ddinistrio gan dân, oherwydd gwelodd blwm tawdd yn gymysg â siarcol a darnau o garreg wedi troi’n wydr. Ar y copa tyfai boncyff derwen enfawr. Nid oes hanes yn ymwneud ag ef, ysgrifennodd.[[cite:cb30-mc-moat]]"),
    ("The Commission of 1909 found no masonry on the mound, and it judged that Pennant had mixed his notes on the mound with those on the moated house close by.[[cite:cb30-rcmont-nantcribau]]",
     "Ni chafodd Comisiwn 1909 waith maen ar y twmpath, a barnodd fod Pennant wedi cymysgu ei nodiadau ar y twmpath â’r rhai ar y tŷ â ffos gerllaw.[[cite:cb30-rcmont-nantcribau]]"),
    ("## The Moat and the Dyke",
     "## Y Ffos a’r Clawdd"),
    ("Just west of the mound, a few yards from the farmhouse of Nant y Cribau, is a rectangular enclosure 180 feet by 120 feet. A moat still full of water cuts it off from the land around. No buildings can be seen, but the Commission took it to be the site of the medieval house of Nant y Cribau.[[cite:cb30-rcmont-nantcribau]] Cadw protects it as a scheduled monument of its own.[[cite:cb30-cadw-nantmoat]]",
     "Ychydig i’r gorllewin o’r twmpath, ychydig lathenni o ffermdy Nant y Cribau, mae clostir petryal 180 troedfedd wrth 120 troedfedd. Mae ffos sy’n dal yn llawn dŵr yn ei dorri i ffwrdd o’r tir o’i gwmpas. Ni ellir gweld adeiladau, ond credai’r Comisiwn mai dyma safle tŷ canoloesol Nant y Cribau.[[cite:cb30-rcmont-nantcribau]] Mae Cadw yn ei warchod yn heneb gofrestredig ar ei phen ei hun.[[cite:cb30-cadw-nantmoat]]"),
    ("Offa’s Dyke runs about 100 yards west of the mound and is very well kept here. It heads south across Forden towards the Camlad brook, which divides Forden in Wales from Chirbury in England.[[cite:cb30-rcmont-nantcribau]] The Reverend C. H. Hartshorne wrote that at Nantcribba Hall the dyke ‘passes by a circular entrenchment called The Moat, at which place it is very well preserved’.[[cite:cb30-mc-moat]]",
     "Mae Clawdd Offa’n rhedeg tua 100 llath i’r gorllewin o’r twmpath ac wedi’i gadw’n dda iawn yma. Mae’n anelu tua’r de ar draws Ffordun at nant Camlad, sy’n gwahanu Ffordun yng Nghymru a Chirbury yn Lloegr.[[cite:cb30-rcmont-nantcribau]] Ysgrifennodd y Parchedig C. H. Hartshorne fod y clawdd yn Neuadd Nant Cribau yn pasio gwrthglawdd crwn o’r enw Y Ffos, lle mae wedi’i gadw’n dda iawn.[[cite:cb30-mc-moat]]"),
    ("About half a mile to the south-east is the old ford of Rhyd y Groes over the Camlad.[[cite:cb30-rcmont-nantcribau]] Beside the Severn, in the same parish, lies the Roman fort of Y Gaer, or Caer Flos, nearly square and about six and a half acres in size.[[cite:cb30-rcmont-nantcribau]]",
     "Tua hanner milltir i’r de-ddwyrain mae hen ryd Rhyd y Groes dros Gamlad.[[cite:cb30-rcmont-nantcribau]] Ger Hafren, yn yr un plwyf, gorwedd caer Rufeinig Y Gaer, neu Gaer Flos, bron yn sgwâr a thua chwe erw a hanner o faint.[[cite:cb30-rcmont-nantcribau]]"),
    ("## The Land Beyond the Water",
     "## Y Wlad Dros y Dŵr"),
    ("Nantcribba lay in the manor of Over Gorther, Gorddwr Uchaf, part of the barony of Caus held by the Corbet family.[[cite:cb30-mc-family]] The Welsh name Gorddwr means the country ‘beyond the water’ of the Severn.[[cite:cb30-lloyd-gorddwr]]",
     "Gorweddai Nant Cribau ym maenor Gorddwr Uchaf, rhan o farwniaeth Cawres a ddelid gan deulu Corbet.[[cite:cb30-mc-family]] Ystyr yr enw Cymraeg Gorddwr yw’r wlad ‘dros y dŵr’ o Hafren.[[cite:cb30-lloyd-gorddwr]]"),
    ("The princes of Wales won it back. In 1263 Llywelyn ap Gruffudd made an alliance with Gruffudd ap Gwenwynwyn of Powys. Gruffudd was to have all conquests north of the Camlad, and he at once took the lands of Thomas Corbet of Caus in Gorddwr.[[cite:cb30-lloyd-gorddwr]] Later Llywelyn himself held Gorddwr as far as Bausley, until the war of 1276–77 gave Peter Corbet the chance to take it back.[[cite:cb30-lloyd-gorddwr]]",
     "Enillodd tywysogion Cymru hi’n ôl. Yn 1263 gwnaeth Llywelyn ap Gruffudd gynghrair â Gruffudd ap Gwenwynwyn o Bowys. Câi Gruffudd bob concwest i’r gogledd o Gamlad, ac fe gipiodd ar unwaith diroedd Thomas Corbet o Gawres yng Ngorddwr.[[cite:cb30-lloyd-gorddwr]] Yn ddiweddarach daliai Llywelyn ei hun Orddwr hyd at Bausley, nes i ryfel 1276–77 roi cyfle i Peter Corbet ei chymryd yn ôl.[[cite:cb30-lloyd-gorddwr]]"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd"),
    ("## The Welsh Lords of Nantcribba",
     "## Arglwyddi Cymreig Nant Cribau"),
    ("Welsh families kept their place in Gorddwr. Griffin de Fordyn was steward of the manors of Over and Nether Gorther for Ralph, Earl of Stafford, who died in 1372. He came of an old local family, seven generations from Sir Robert ap Madoc, who died in 1224.[[cite:cb30-mc-family]]",
     "Cadwodd teuluoedd Cymreig eu lle yng Ngorddwr. Roedd Griffin de Fordyn yn stiward maenorau Gorddwr Uchaf ac Isaf dros Ralph, Iarll Stafford, a fu farw yn 1372. Deuai o hen deulu lleol, saith cenhedlaeth o Syr Robert ap Madog, a fu farw yn 1224.[[cite:cb30-mc-family]]"),
    ("On 9 February 1446, at Caus Castle, Humphrey Stafford, first Duke of Buckingham, granted lands in Nether Gorther and the township of Wropton, or Nantcribba, to Meredith ap Cadwaladr ap Owen and his wife Gwenhwyfar, for their good service. Meredith was descended from Brochwel, prince of Powys.[[cite:cb30-mc-family]]",
     "Ar 9 Chwefror 1446, yng Nghastell Cawres, rhoddodd Humphrey Stafford, Dug cyntaf Buckingham, diroedd yng Ngorddwr Isaf a threfgordd Wropton, neu Nant Cribau, i Feredydd ap Cadwaladr ab Owain a’i wraig Gwenhwyfar, am eu gwasanaeth da. Disgynnai Meredydd o Frochwel, tywysog Powys.[[cite:cb30-mc-family]]"),
    ("Their daughter and heiress Lucy married David Lloyd of Leighton, and Nantcribba stayed with their descendants for more than two hundred years. The herald Lewys Dwnn recorded their pedigree under the heading ‘Welch Poole and Nant Criba’, tracing it back to Sir Griffith Vaughan, who was living in the time of Henry V. In 1543 Henry Lord Stafford confirmed Nantcribba to Robert Lloyd.[[cite:cb30-mc-family]]",
     "Priododd eu merch a’u haeres Lucy â Dafydd Llwyd o Dre’r-llai, ac arhosodd Nant Cribau gyda’u disgynyddion am fwy na dau gan mlynedd. Cofnododd yr herodr Lewys Dwnn eu hach dan y pennawd ‘Welch Poole and Nant Criba’, gan ei holrhain yn ôl at Syr Gruffudd Fychan, a oedd yn byw yn amser Harri V. Yn 1543 cadarnhaodd Henry Arglwydd Stafford Nant Cribau i Robert Llwyd.[[cite:cb30-mc-family]]"),
    ("Later the Purcell family held Nantcribba, and after them the Devereux family. Arthur Devereux of Nantcribba left it by his will of 15 August 1709 to his nephew Arthur, the father of Edward, eleventh Viscount Hereford.[[cite:cb30-mc-family]] In 1863 John Naylor of Leighton Hall bought the estate from Viscount Hereford.[[cite:cb30-mc-family]]",
     "Yn ddiweddarach daliwyd Nant Cribau gan deulu Purcell, ac ar eu hôl gan deulu Devereux. Gadawodd Arthur Devereux o Nant Cribau hi drwy ei ewyllys 15 Awst 1709 i’w nai Arthur, tad Edward, unfed Is-iarll Hereford ar ddeg.[[cite:cb30-mc-family]] Yn 1863 prynodd John Naylor o Neuadd Tre’r-llai yr ystad gan yr Is-iarll Hereford.[[cite:cb30-mc-family]]"),
    ("## Under the Long Mountain",
     "## Dan Gefn Digoll"),
    ("Above Forden rises the Long Mountain, called in Welsh Cefn Digoll, part of which lies in the parish.[[cite:cb30-lewis-forden]] There Henry, Earl of Richmond, later Henry VII, gathered his supporters from Shropshire and north Wales on his march to the crown, and every man who had promised to come was there. For that reason, Lewis wrote, the Welsh called it Digoll, ‘without loss’.[[cite:cb30-lewis-forden]]",
     "Uwchben Ffordun cyfyd Cefn Digoll, y mae rhan ohono yn y plwyf.[[cite:cb30-lewis-forden]] Yno casglodd Harri, Iarll Richmond, Harri VII wedyn, ei gefnogwyr o Swydd Amwythig a gogledd Cymru ar ei ffordd at y goron, ac roedd pob dyn a addawodd ddod yno. Am hynny, ysgrifennodd Lewis, galwodd y Cymry ef yn Digoll, ‘heb golled’.[[cite:cb30-lewis-forden]]"),
    ("In 1841 Forden had 827 people. The parish lay along the road from Montgomery to Welshpool, with the Severn and the Camlad running through it and fine views of both towns. Its houses of note were Nantcribba, Gunley and Edderton.[[cite:cb30-lewis-forden]] The soil was a shallow earth resting on clay, and the farms grew wheat, oats, barley and some turnips. There was a quarry of trap stone, and twice a year the magistrates of the Lower division of the hundred of Cawrse held their sessions at the Church House in Forden.[[cite:cb30-lewis-forden]]",
     "Yn 1841 roedd gan Ffordun 827 o bobl. Gorweddai’r plwyf ar hyd y ffordd o Drefaldwyn i’r Trallwng, gyda Hafren a Chamlad yn rhedeg drwyddo a golygfeydd hardd o’r ddwy dref. Ei dai nodedig oedd Nant Cribau, Gunley ac Edderton.[[cite:cb30-lewis-forden]] Pridd bas yn gorwedd ar glai oedd y tir, a thyfai’r ffermydd wenith, ceirch, haidd a pheth maip. Roedd chwarel o garreg drap, a dwywaith y flwyddyn cynhaliai ynadon rhaniad Isaf cantref Cawrse eu sesiynau yn Nhŷ’r Eglwys yn Ffordun.[[cite:cb30-lewis-forden]]"),
    ("-> person-harri-tudur.html | Harri Tudur, Henry VII",
     "-> person-harri-tudur.html | Harri Tudur, Harri VII"),
    ("-> battle-cefn-digoll.html | The battle of Cefn Digoll",
     "-> battle-cefn-digoll.html | Brwydr Cefn Digoll"),
    ("## The Rock by the Dyke",
     "## Y Graig wrth y Clawdd"),
    ("Nantcribba gathers many ages in one small corner of Powys: Offa’s Dyke about a hundred yards away, a Roman fort by the Severn, a castle mound raised on a cone of rock, and the moated house of a Welsh family descended from Brochwel.[[cite:cb30-rcmont-nantcribau,cb30-mc-family]] Cadw now protects both the mound and the moated site as scheduled monuments.[[cite:cb30-cadw-nantcribau,cb30-cadw-nantmoat]]",
     "Mae Nant Cribau yn casglu llawer oes mewn un cornel bach o Bowys: Clawdd Offa tua chan llath i ffwrdd, caer Rufeinig ger Hafren, twmpath castell a godwyd ar gôn o graig, a thŷ â ffos teulu Cymreig a ddisgynnai o Frochwel.[[cite:cb30-rcmont-nantcribau,cb30-mc-family]] Mae Cadw bellach yn gwarchod y twmpath a’r safle â ffos yn henebion cofrestredig.[[cite:cb30-cadw-nantcribau,cb30-cadw-nantmoat]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-montgomery-castle.html | Montgomery Castle",
     "-> place-montgomery-castle.html | Castell Trefaldwyn"),
    ("-> place-hen-domen.html | Hen Domen, the first Montgomery",
     "-> place-hen-domen.html | Hen Domen, y Drefaldwyn gyntaf"),
    ("-> place-domen-castell-welshpool.html | Domen Castell, Welshpool",
     "-> place-domen-castell-welshpool.html | Domen Castell, y Trallwng"),
    ("-> place-powis.html | Powis Castle",
     "-> place-powis.html | Castell Powis"),
])


PLACES = [
    ("llangibby-castle", "Llangibby Castle", "Castell Tregrug", "medieval", 51.67185, -2.92103, "1200s", "castle", "",
     "The ruined castle of Tregrug on a wooded hill above the Usk, held by the Clares and Mortimers and garrisoned by Sir Trevor Williams in the civil wars.",
     "Castell adfeiliedig Tregrug ar fryn coediog uwchben Wysg, a ddaliwyd gan deuluoedd Clare a Mortimer ac a garsiynwyd gan Syr Trevor Williams yn y rhyfeloedd cartref."),
    ("llys-gwenllian", "Llys Gwenllian", "Llys Gwenllian", "medieval", 53.16825, -3.41316, "1200s", "castle", "",
     "The mound and bailey at Ystrad by Denbigh, named after Gwenllian, daughter of Llywelyn ab Iorwerth, in the commote where Llywelyn gave his charters.",
     "Y mwnt a’r beili yn Ystrad ger Dinbych, a enwyd ar ôl Gwenllian, merch Llywelyn ab Iorwerth, yn y cwmwd lle rhoddai Llywelyn ei siarteri."),
    ("nantcribba-castle", "Nantcribba Castle", "Castell Nant Cribau", "medieval", 52.60509, -3.12714, "unknown", "castle", "",
     "A castle mound raised on a cone of rock beside Offa’s Dyke at Forden, in the land of Gorddwr, with the moated house of a Welsh family close by.",
     "Twmpath castell a godwyd ar gôn o graig ger Clawdd Offa yn Ffordun, yng ngwlad Gorddwr, gyda thŷ â ffos teulu Cymreig gerllaw."),
]

PHOTOS = {
    "llangibby-castle": ("Llangybi Castle (geograph 4978851).jpg", "The ruined walls of Llangibby Castle (Castell Tregrug) in the woods above Llangybi",
                         "Muriau adfeiliedig Castell Tregrug yn y coed uwchben Llangybi", "Philip Halling, CC BY-SA 2.0"),
    "llys-gwenllian": ("Denbigh Castle 02222.jpg", "Denbigh Castle, the lords' new seat close to Llys Gwenllian, in a print after Thomas Pennant",
                       "Castell Dinbych, sedd newydd yr arglwyddi yn ymyl Llys Gwenllian, mewn print ar ôl Thomas Pennant", "Thomas Pennant; National Library of Wales, public domain"),
    "nantcribba-castle": ("Nantcribba, 1796.jpg", "Nantcribba in 1796, by John Ingleby",
                          "Nantcribba yn 1796, gan John Ingleby", "John Ingleby, National Library of Wales, public domain"),
}
