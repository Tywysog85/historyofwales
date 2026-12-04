"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every castle to a ten-minute page). Group B, file b18:
Carndochan Castle (new place "carndochan-castle"), Castell Dinas near Talgarth (new place "castell-dinas-talgarth"),
Castell Machen, also called Castell Meredydd (new place "castell-machen") and Colwyn Castle in Elfael (new place
"colwyn-castle"). Same format as src/place_long_castle_b01.py. None of the four had a place, a LONG, GROW or ADD entry
before, so nothing old was taken out.

New sources, prefix cb18-, each opened and read on 4 December 2026: the Royal Commission's Inventory of Merioneth (1921),
no. 447; Gwynedd Archaeological Trust report 1213, Castell Carndochan (David Hopewell, 2014, on heneb.org.uk); the Eryri
National Park page on Carndochan; J. E. Lloyd, A History of Wales (1911), vol. II; Brut y Tywysogion, ed. John Williams ab
Ithel (1860); Samuel Lewis, A Topographical Dictionary of Wales (1849, British History Online: Llanuwchllyn, Talgarth,
Llansantffraed-in-Elvel); Theophilus Jones, A History of the County of Brecknock, vol. I (Glanusk edition, 1909); G. T.
Clark, Mediaeval Military Architecture in England (1884), vols. I and II; Jonathan Williams, The History of Radnorshire
(1859 edition); William Coxe, An Historical Tour in Monmouthshire (1801); Cadw's full report on scheduled monument MM186,
Castell Meredydd. Older keys reused for what their notes say: yb-cadw-more (Carndochan's D-shaped tower), cb01-mahler-early
(Crogen), ps-gwynllyw. Left out for want of a source that could be opened here: a Cadw report for Carndochan (ME049),
Castell Dinas and Colwyn; the radiocarbon dates from the later Carndochan digs (Archaeologia Cambrensis 2020 could not be
opened); any Roman fort beneath Colwyn.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LLOYD_URL = _AO + "historyofwalesfr02lloyuoft"
_BRUT = ("ed. and trans. John Williams ab Ithel (London: Longman, 1860; Rolls Series); Internet Archive",
         "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860; Cyfres y Rholiau); Internet Archive")
_BRUT_URL = _AO + "brutytywysogiono00cara"
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_JONES = ("Theophilus Jones, enlarged by Sir Joseph Bailey, Lord Glanusk (Brecknock: Blissett, Davies, 1909; first published 1805–09); Internet Archive",
          "Theophilus Jones, wedi’i helaethu gan Syr Joseph Bailey, Arglwydd Glanusk (Aberhonddu: Blissett, Davies, 1909; cyhoeddwyd gyntaf 1805–09); Internet Archive")
_JONES_URL = _AO + "historyofcountyo01jone"
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_WILL = ("Jonathan Williams (Tenby: R. Mason, 1859; written about 1818); Internet Archive",
         "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859; ysgrifennwyd tua 1818); Internet Archive")
_WILL_URL = _AO + "historyradnorsh00willgoog"
_RC = ("Royal Commission on the Ancient and Historical Monuments and Constructions in Wales and Monmouthshire (London: HMSO, 1921); Internet Archive",
       "Comisiwn Brenhinol Henebion a Chystrawennau Hynafol a Hanesyddol yng Nghymru a Mynwy (Llundain: HMSO, 1921); Internet Archive")
_RC_URL = _AO + "inventoryofanci06roya"

# ---------- Carndochan ----------
_s("cb18-rc-carn", "RCAHMW, Merioneth Inventory", "CBHC, Rhestr Meirionnydd",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VI: County of Merioneth, no. 447, Castell Carn Dochan, pp. 138–140", *_RC,
   "The southern spur of Moel y Graig ends in a craggy promontory above the flat plain; a rough moat cut across the "
   "saddle, the only approach; a building with a curved end about 24 feet long, with walls about 12 feet thick, a nearly "
   "square building of about 25 feet inside, a wall following the cliff for about 60 yards, and two small round buildings "
   "that may have guarded an entrance; visited 29 July 1919. The notes: no record names the castle in the grants of the vill "
   "of Pennant Lliw in 1310–28; the earliest mention found is a deed of 12 October 1522 dividing an inheritance between "
   "three sisters, one given ‘the stone house, late her father’s, situate beside the place called Kastell Karn Doghen’; Robert "
   "Vaughan (d. 1666) saw ‘the walls of an old castle called Castell Corn Dochan’ on a high craggy rock on the south bank of "
   "the Lliw; Edward Lhuyd in Gibson’s Camden saw ‘the ruins of a wall, and within that of three turrets, a square, a round, "
   "and an oval one, which is the largest’, with mortar ‘mixt with cockle-shells’ brought about 14 miles; Fenton came in 1804; "
   "a letter in Y Gwyliedydd (1828) said an old man had dug to the floor about fifty years before and found human bones and "
   "burnt wood; about 1872 more digging found charcoal, blackened soil, animal bones and pieces of lead; Lhuyd’s Parochialia "
   "records ‘Kerndochan was a man, as ’tis said’. The Commission saw no reason to date any of it before 1282.",
   "Daw cefnen ddeheuol Moel y Graig i ben mewn penrhyn creigiog uwchben y gwastadedd; torrwyd ffos arw ar draws y gyfrwy, yr "
   "unig ffordd ato; adeilad â thalcen crwm tua 24 troedfedd o hyd, â waliau tua 12 troedfedd o drwch, adeilad bron yn sgwâr "
   "tua 25 troedfedd o’r tu mewn, mur yn dilyn y clogwyn am tua 60 llath, a dau adeilad bach crwn a allai fod wedi gwarchod "
   "mynedfa; ymwelwyd 29 Gorffennaf 1919. Y nodiadau: nid yw’r un cofnod yn enwi’r castell yng ngrantiau trefgordd Pennant "
   "Lliw yn 1310–28; y sôn cynharaf a gafwyd yw gweithred 12 Hydref 1522 yn rhannu etifeddiaeth rhwng tair chwaer, a rhoi i "
   "un ‘y tŷ carreg, eiddo ei thad gynt, wrth y lle a elwir Kastell Karn Doghen’; gwelodd Robert Vaughan (m. 1666) ‘furiau hen "
   "gastell a elwir Castell Corn Dochan’ ar graig uchel ar lan ddeheuol Lliw; gwelodd Edward Lhuyd yng Nghamden Gibson "
   "‘adfeilion mur, ac o’i fewn dri thŵr, un sgwâr, un crwn ac un hirgrwn, sef y mwyaf’, a morter ‘wedi’i gymysgu â chregyn "
   "cocos’ a gludwyd tua 14 milltir; daeth Fenton yn 1804; dywedodd llythyr yn Y Gwyliedydd (1828) fod hen ŵr wedi cloddio "
   "i’r llawr tua hanner can mlynedd ynghynt a chael esgyrn dynol a phren llosg; tua 1872 cafwyd golosg, pridd du, esgyrn "
   "anifeiliaid a darnau o blwm; cofnoda Parochialia Lhuyd ‘Gwr medhant hwy oed Kerndochan’. Ni welai’r Comisiwn reswm dros "
   "ddyddio dim ohono cyn 1282.",
   _RC_URL)
_s("cb18-gat-carn", "GAT report 1213", "Adroddiad YAG 1213",
   "High Status Medieval Sites: Castell Carndochan, Conservation and Assessment Excavation (Report 1213, project G2366)",
   "David Hopewell, Gwynedd Archaeological Trust, for Cadw (Bangor, October 2014); HENEB", "David Hopewell, Ymddiriedolaeth Archaeolegol Gwynedd, i Cadw (Bangor, Hydref 2014); HENEB",
   "A little-known castle of the Welsh princes (SAM ME049), thought to have been built by Llywelyn ap Iorwerth or Llywelyn ap "
   "Gruffudd, though no document survives; dated by its likeness to other castles and its elongated D-shaped towers like "
   "those at Castell y Bere and Ewloe; on a rocky ridge above the Lliw valley, the easier south-west approach cut by a rock-cut "
   "ditch that was also the quarry for the walls; the D-shaped tower 16.4 by 10.4 m outside, walls 2.2 m thick; a square keep "
   "about 10 m by 10 m; a round tower at the north-east 12 m across, walls 2.4 m thick; a newly found small D-shaped tower "
   "about 9.5 by 8 m and a rectangular building; a curtain wall about 2 m thick; the mortar had little lime, carried from "
   "afar: limestone from Hafod y Calch near Corwen and cockle shells from the coast, each at least about 14 miles away; no shell in "
   "the D-shaped tower’s mortar, which may mean another phase; old treasure digs had undermined the walls; Lhuyd’s three "
   "turrets; well-preserved masonry survives beneath the rubble; the princes’ castles were centres of government and status "
   "within Wales and were used to hold important prisoners; the site lies on open access land.",
   "Castell bychan ei fri gan dywysogion Cymru (heneb gofrestredig ME049), y credir iddo gael ei godi gan Lywelyn ap Iorwerth "
   "neu Lywelyn ap Gruffudd, er nad oes dogfen wedi goroesi; fe’i dyddir am ei fod yn debyg i gestyll eraill a chanddo dyrau "
   "hir ar ffurf D fel y rhai yng Nghastell y Bere ac Ewloe; ar grib greigiog uwchben dyffryn Lliw, a’r ffordd haws o’r "
   "de-orllewin wedi’i thorri gan ffos yn y graig a fu hefyd yn chwarel i’r muriau; y tŵr D yn 16.4 wrth 10.4 m o’r tu allan, "
   "â muriau 2.2 m o drwch; gorthwr sgwâr tua 10 m wrth 10 m; tŵr crwn yn y gogledd-ddwyrain 12 m ar draws, â muriau 2.4 m o "
   "drwch; tŵr D bach newydd ei ddarganfod tua 9.5 wrth 8 m ac adeilad petryal; llenfur tua 2 m o drwch; ychydig o galch "
   "oedd yn y morter, a gludwyd o bell: calchfaen o Hafod y Calch ger Corwen a chregyn cocos o’r arfordir, y naill a’r llall "
   "o leiaf tua 14 milltir i ffwrdd; dim cregyn ym morter y tŵr D, a all olygu cyfnod arall; roedd hen gloddio am drysor wedi tanseilio’r "
   "muriau; tri thŵr Lhuyd; mae gwaith maen da wedi goroesi dan y rwbel; canolfannau llywodraeth a statws o fewn Cymru oedd "
   "cestyll y tywysogion, ac fe’u defnyddid i gadw carcharorion pwysig; saif y safle ar dir mynediad agored.",
   "https://heneb.org.uk/wp-content/uploads/2025/10/carndochanreport.pdf")
_s("cb18-eryri-carn", "Eryri National Park", "Parc Cenedlaethol Eryri",
   "Carndochan Castle", "Eryri National Park Authority", "Awdurdod Parc Cenedlaethol Eryri",
   "Thought to have been built in the 13th century by Llywelyn ap Iorwerth (Llywelyn the Great), though the exact date is "
   "hard to pin down; its tower ruins are typical of castles built by Llywelyn and his grandson Llywelyn ap Gruffudd; on a "
   "rocky hilltop about two miles from Llanuwchllyn with views over the Bala area; in the old cantref of Penllyn, far from the "
   "heart of Gwynedd, an area the princes of Gwynedd and Powys contested for centuries; it helped to control a route into "
   "Gwynedd; Edward I travelled the country in 1283–4 and may have visited; archaeological work found a decorated Iron Age "
   "glass bead, suggesting the hill was defended in prehistoric times.",
   "Credir iddo gael ei godi yn y 13eg ganrif gan Lywelyn ap Iorwerth (Llywelyn Fawr), er ei bod yn anodd pennu’r union "
   "ddyddiad; mae adfeilion ei dyrau’n nodweddiadol o gestyll Llywelyn a’i ŵyr Llywelyn ap Gruffudd; ar ben bryn creigiog tua "
   "dwy filltir o Lanuwchllyn gyda golygfeydd dros ardal y Bala; yn hen gantref Penllyn, ymhell o galon Gwynedd, ardal y bu "
   "tywysogion Gwynedd a Phowys yn ymryson amdani am ganrifoedd; helpai i reoli ffordd i mewn i Wynedd; teithiodd Edward I y "
   "wlad yn 1283–4 a gallai fod wedi ymweld; cafwyd glain gwydr addurnedig o’r Oes Haearn yn y gwaith archaeolegol, sy’n awgrymu "
   "bod y bryn wedi’i amddiffyn yn y cyfnod cynhanes.",
   "https://eryri.gov.wales/discover/history-and-heritage/castles-and-historic-sites/carndochan-castle/")
_s("cb18-lewis-llanuwch", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanuwchyllyn (Llan-Uwch-Y-Llyn)", *_LEWIS,
   "A large parish in the hundred of Penllyn, 5 miles south-west of Bala, near the south-western end of Bala lake (Llyn "
   "Tegid); the church of St Deiniol has the effigy of an armed warrior; Caer Gai, on the north side of the small river Lliw, "
   "thought Roman from its coins and its stone of Salvianus; ‘the Welsh attribute the origin of this fortress to Cai Hîr, "
   "foster-brother of King Arthur’, and Spenser made it the place where Arthur was brought up; Rowland Vaughan, a royalist, "
   "lived at Caer Gai, burnt in 1645; ‘on the opposite bank of the river, and occupying the summit of a rocky eminence, are "
   "the remains of a fortress designated Castell Carn Dochen’, of considerable extent, built with mortar of sea-shells mixed "
   "with gravel; Pennant thought it might be the castle of Rhirid Flaidd, lord of the hundred of Penllyn, whose arms are on the "
   "effigy in the church.",
   "Plwyf mawr yng nghwmwd Penllyn, 5 milltir i’r de-orllewin o’r Bala, ger pen de-orllewinol Llyn Tegid; yn eglwys Sant "
   "Deiniol mae delw rhyfelwr arfog; Caer Gai, ar ochr ogleddol afon fechan Lliw, y credid ei bod yn Rhufeinig oherwydd ei "
   "darnau arian a’i charreg i Salvianus; ‘mae’r Cymry’n priodoli tarddiad y gaer hon i Gai Hir, brawd maeth y Brenin Arthur’, "
   "a gwnaeth Spenser hi’n fan magu Arthur; trigai Rowland Vaughan, brenhinwr, yng Nghaer Gai, a losgwyd yn 1645; ‘ar lan "
   "arall yr afon, ar gopa bryncyn creigiog, mae olion caer a elwir Castell Carn Dochen’, o gryn faint, wedi’i chodi â morter "
   "o gregyn y môr a graean; tybiai Pennant mai castell Rhirid Flaidd, arglwydd cwmwd Penllyn, ydoedd, y mae ei arfau ar y "
   "ddelw yn yr eglwys.",
   _BHO + "pp98-111")
_s("cb18-lloyd-penllyn", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 613–614 (Llywelyn and Elise ap Madog, 1202)", *_LLOYD,
   "In August 1202 Llywelyn raised a force against Gwenwynwyn and called on the other princes of the north; all came except "
   "Elise ap Madog, lord of Penllyn; the clergy made peace before the two met in battle, and Llywelyn turned on Elise, "
   "‘dispossessed him of Penllyn and its castle of Bala’, and left him only the castle of Crogen and a few trefs; by this "
   "Llywelyn won a firm foothold for his next move against Gwenwynwyn.",
   "Yn Awst 1202 cododd Llywelyn lu yn erbyn Gwenwynwyn a galw ar dywysogion eraill y gogledd; daeth pawb ond Elise ap Madog, "
   "arglwydd Penllyn; gwnaeth y clerigwyr heddwch cyn i’r ddau gwrdd mewn brwydr, a throdd Llywelyn ar Elise, ‘gan ddwyn "
   "Penllyn a’i gastell yn y Bala oddi arno’, a gadael iddo ddim ond castell Crogen ac ychydig drefi; trwy hyn enillodd "
   "Llywelyn droedle cadarn ar gyfer ei gam nesaf yn erbyn Gwenwynwyn.",
   _LLOYD_URL)
_s("cb18-brut-1202", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, year 1202, p. 259", *_BRUT,
   "Llywelyn son of Iorwerth raised an army from Powys against Gwenwynwyn and called the princes his kin to join him; Elise "
   "son of Madog refused and worked for peace with Gwenwynwyn; when the clergy had made peace, Elise’s territory was taken "
   "from him and he was given for maintenance the castle of Crogen with seven small townships; ‘and thus, after conquering the "
   "castle of Bala, Llywelyn returned back happily’.",
   "Cododd Llywelyn ab Iorwerth fyddin o Bowys yn erbyn Gwenwynwyn a galw ar y tywysogion o’i dylwyth i ymuno ag ef; gwrthododd "
   "Elise ap Madog a cheisio heddwch â Gwenwynwyn; wedi i’r clerigwyr wneud heddwch, cymerwyd tiriogaeth Elise oddi arno a "
   "rhoi iddo at ei gynhaliaeth gastell Crogen gyda saith tref fechan; ‘ac felly, wedi goresgyn castell y Bala, dychwelodd "
   "Llywelyn yn llawen’.",
   _BRUT_URL)
_s("cb18-lloyd-1247", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 707, note 79 (Llywelyn and Penllyn, 1247)", *_LLOYD,
   "How the commotes of Gwynedd were divided between the brothers Owain and Llywelyn ap Gruffudd after 1246 cannot be known, "
   "except that Llywelyn had Penllyn, as his charter to Basingwerk dated 8 April 1247 shows, and Tindaethwy.",
   "Ni ellir gwybod sut y rhannwyd cymydau Gwynedd rhwng y brodyr Owain a Llywelyn ap Gruffudd wedi 1246, ond bod Penllyn gan "
   "Lywelyn, fel y dengys ei siarter i Ddinas Basing ar 8 Ebrill 1247, a Thindaethwy hefyd.",
   _LLOYD_URL)
_s("cb18-lloyd-llanfor", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 749 (the plot of 1274)", *_LLOYD,
   "When the plot against Llywelyn came to light in 1274, Dafydd was questioned before the prince’s council at Rhuddlan, and "
   "fled to England without waiting for the further examination which was to take place at Llanfor in Penllyn.",
   "Pan ddaeth y cynllwyn yn erbyn Llywelyn i’r golwg yn 1274, holwyd Dafydd gerbron cyngor y tywysog yn Rhuddlan, a ffodd i "
   "Loegr heb aros am yr holi pellach a oedd i fod yn Llanfor ym Mhenllyn.",
   _LLOYD_URL)

# ---------- Castell Dinas ----------
_s("cb18-lewis-talgarth", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Talgarth (Tal-y-Garth)", *_LEWIS,
   "Talgarth lies in front of the Black Mountains and once took in three lesser lordships marcher, English Talgarth, Welsh "
   "Talgarth and Dinas; the village was anciently a borough and market town with many privileged fairs; an earthwork called Pendre, half a mile from the village, may have been an outpost of Dinas, two "
   "miles behind it; Dinas, ‘once a place of great strength, occupies the summit of a conical hill, commanding the mountain "
   "pass to Crickhowel, and the eastern parts of the Vale of Usk’; it was the head of a lordship marcher that made its holder "
   "a baron of parliament; most writers say a lord marcher built it, but Camden thought the Britons held it first and took it "
   "for Brecenanmere, attacked by Æthelflæd of Mercia; Leland says the people of the district destroyed it in the reign of "
   "Henry IV so that Owain Glyndŵr should not have it; near it is a sulphur spring called Dinas Well.",
   "Saif Talgarth o flaen y Mynyddoedd Duon ac unwaith roedd ynddi dair arglwyddiaeth fach yn y Mers, Talgarth Saesneg, Talgarth "
   "Gymreig a Dinas; bu’r pentref gynt yn fwrdeistref a thref farchnad â llawer o ffeiriau breintiedig; gallai gwrthglawdd o’r enw Pendre, hanner milltir o’r pentref, fod yn allbost i Dinas, ddwy filltir y tu "
   "ôl iddo; mae Dinas, ‘a fu unwaith yn lle cryf iawn, ar gopa bryn conigol, yn rheoli’r bwlch mynydd i Grucywel a rhannau "
   "dwyreiniol Dyffryn Wysg’; roedd yn ben ar arglwyddiaeth yn y Mers a wnâi ei deiliad yn farwn yn y senedd; dywed y rhan "
   "fwyaf o awduron mai arglwydd o’r Mers a’i cododd, ond credai Camden mai’r Brythoniaid a’i daliai gyntaf, a’i fod yn "
   "Brecenanmere, y bu Æthelflæd o Fersia’n ymosod arno; dywed Leland i bobl yr ardal ei ddinistrio yn nheyrnasiad Harri IV "
   "rhag i Owain Glyndŵr ei gael; gerllaw mae ffynnon sylffwr o’r enw Ffynnon Dinas.",
   _BHO + "pp384-396")
_s("cb18-jones-name", "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
   "A History of the County of Brecknock, vol. I, pp. 20 and 54 (the name Dinas; Brecenanmere)", *_JONES,
   "Dinas, a fortress, occurs several times in the county; south of Talgarth is the manor of Dinas, taking its name perhaps "
   "from Dinas Castle, ‘perched on a lofty ridge, commanding the pass from Crickhowell to the north’ (p. 20). On the taking "
   "of Brecenanmere by Æthelflæd: Camden wondered if it was Castell y Dinas, but Jones answers that Castell y Dinas is not "
   "near the lake but some distance from it, with a range of mountains between, and that this part of the county was then "
   "held by the line of Rhain, not by Hwgan (p. 54).",
   "Mae Dinas, sef caer, yn digwydd sawl gwaith yn y sir; i’r de o Dalgarth mae maenor Dinas, a gafodd ei henw efallai o "
   "Gastell Dinas, ‘ar grib uchel, yn rheoli’r bwlch o Grucywel i’r gogledd’ (t. 20). Am gipio Brecenanmere gan Æthelflæd: "
   "holai Camden ai Castell y Dinas ydoedd, ond etyb Jones nad yw Castell y Dinas ger y llyn ond gryn bellter ohono, gyda "
   "chadwyn o fynyddoedd rhyngddynt, ac mai llinach Rhain, nid Hwgan, a ddaliai’r rhan hon o’r sir bryd hynny (t. 54).",
   _JONES_URL)
_s("cb18-jones-lords", "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
   "A History of the County of Brecknock, vol. I, pp. 82–97 (the lords of Blaenllyfni and Dinas)", *_JONES,
   "The lordships of Blaenllyfni and Talgarth, ‘including the honour and castle of Dinas’, were given by the crown to Peter "
   "Fitzherbert; Reginald de Breos dispossessed him, but he later gained a lawful title by marrying Isabel de Breos, widow of "
   "Dafydd son of Llywelyn; he died in 1235; his son Herbert Fitzpeter gave the monks of Brecon the right to fish in "
   "Llangorse lake (Llynsavaddan) three days a week and every day in Lent with one boat, and five marks a year for the tithes "
   "of his castle of Blaenllyfni; Herbert died without issue, and the king seized the manors of Blaenllyfni "
   "and Dinas and gave them to Walerand de Teys (pp. 82–83); in the war of Simon de Montfort they fell into the hands of Peter "
   "de Montfort (p. 85); later John, son of Reginald Fitzpeter, held Blaenllyfni and Dinas (p. 90); in the fourth year of "
   "Edward II Roger Mortimer of Chirk was made keeper of the castles of Blaenllyfni and Dinas and next year had them in "
   "inheritance; after 1322 the younger Despenser had a grant of Blaenllyfni and Dinas, lands forfeited by the Earl of "
   "Hereford, Roger Mortimer, Giffard and Rhys ap Hywel, a descendant of Bleddyn ap Maenarch, who afterwards took the queen’s part "
   "and helped to seize Edward II in Glamorgan (p. 94); in 1346 the castles of "
   "Blaenllyfni and Dinas, late Roger Mortimer’s, were held by Gilbert lord Talbot of Goodrich, at first for life and then, "
   "for his services, in inheritance; his son Richard was charged with finding one hundred "
   "men well armed from his lordships of Blaenllyfni, Crickhowell and Ystradyw (p. 96); Roger Mortimer, Earl of March, "
   "who died in Burgundy on 26 February 1360, held ‘the manors and castles of Blanllyfni and Dinas’; he was buried at "
   "Wigmore, with a solemn service for him in the royal chapel at Windsor (p. 97).",
   "Rhoddodd y Goron arglwyddiaethau Blaenllyfni a Thalgarth, ‘gan gynnwys anrhydedd a chastell Dinas’, i Peter Fitzherbert; "
   "trodd Reginald de Breos ef allan, ond cafodd hawl gyfreithlon wedyn trwy briodi Isabel de Breos, gweddw Dafydd ap "
   "Llywelyn; bu farw yn 1235; rhoddodd ei fab Herbert Fitzpeter i fynaich Aberhonddu hawl i bysgota yn Llyn Syfaddan dridiau’r "
   "wythnos a phob dydd o’r Grawys ag un cwch, a phum marc y flwyddyn am ddegwm ei gastell ym Mlaenllyfni; bu farw Herbert yn ddi-blant, a chymerodd y brenin faenorau Blaenllyfni a Dinas a’u "
   "rhoi i Walerand de Teys (tt. 82–83); yn rhyfel Simon de Montfort aethant i ddwylo Peter de Montfort (t. 85); wedyn "
   "daliai John, mab Reginald Fitzpeter, Flaenllyfni a Dinas (t. 90); ym mhedwaredd flwyddyn Edward II gwnaed Roger Mortimer o’r "
   "Waun yn geidwad cestyll Blaenllyfni a Dinas, a’r flwyddyn wedyn cafodd hwy’n etifeddiaeth; wedi 1322 cafodd Despenser yr "
   "ieuengaf grant o Flaenllyfni a Dinas, tiroedd a fforffedwyd gan Iarll Henffordd, Roger Mortimer, Giffard a Rhys ap Hywel, "
   "un o ddisgynyddion Bleddyn ap Maenarch, a gymerodd ochr y frenhines wedyn a helpu i ddal Edward II ym Morgannwg (t. 94); yn 1346 daliai Gilbert arglwydd Talbot gestyll Blaenllyfni a Dinas, eiddo "
   "Roger Mortimer gynt, am ei oes i ddechrau ac yna, am ei wasanaeth, yn etifeddiaeth; gorchmynnwyd i’w fab Richard godi can gŵr wedi’u harfogi’n dda o’i arglwyddiaethau Blaenllyfni, "
   "Crucywel ac Ystrad Yw (t. 96); daliai Roger Mortimer, Iarll y Mers, a fu farw ym Mwrgwyn ar 26 Chwefror 1360, ‘faenorau a chestyll Blanllyfni a "
   "Dinas’; fe’i claddwyd yn Wigmore, a chynhaliwyd gwasanaeth coffa iddo yng nghapel y brenin yn Windsor (t. 97).",
   _JONES_URL)
_s("cb18-jones-glyndwr", "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
   "A History of the County of Brecknock, vol. I, pp. 100, 105 and 121 (Glyndŵr’s war and after)", *_JONES,
   "The country people destroyed the castle of Dinas, then belonging to Edmund Mortimer, who had joined Glyndŵr; Leland "
   "notes that ‘the people about Dinas did burn Dinas castel, that Owen Glindour should not kepe it for his fouteres’ "
   "(favourers); on 15 September 1403, at Devynock, a commission was given to extend the king’s pardon to all rebels within "
   "the lordships of Brecknock, Cantref Selyf, Hay, Glynbwch and Dinas who returned to their allegiance (p. 100); at the same time the castles of Wales and the March were strongly fortified and given to trusted keepers: "
   "Brecknock to Sir Thomas Berkley, Tretower to Sir James Berkley, Crickhowell (1403) to John Pauncefoot (p. 100); Edmund, the "
   "last Mortimer Earl of March, held ‘the castle, lordship and forest of Dinas’ and granted an annuity charged on his "
   "lordships of Dinas, Talgarth and Blaenllyfni (p. 105); Dinas and Blaenllyfni were sold off by the crown in the reign of "
   "James I (p. 121).",
   "Dinistriodd pobl y wlad gastell Dinas, a oedd bryd hynny’n eiddo i Edmund Mortimer, a oedd wedi ymuno â Glyndŵr; noda Leland "
   "‘the people about Dinas did burn Dinas castel, that Owen Glindour should not kepe it for his fouteres’ (ei gefnogwyr); ar "
   "15 Medi 1403, yn Nefynnog, rhoddwyd comisiwn i estyn pardwn y brenin i bob gwrthryfelwr yn arglwyddiaethau Brycheiniog, "
   "Cantref Selyf, y Gelli, Glynbwch a Dinas a ddychwelai at ei deyrngarwch (t. 100); ar yr un pryd cryfhawyd cestyll Cymru a’r Mers a’u rhoi i geidwaid dibynadwy: Aberhonddu i Syr Thomas "
   "Berkley, Tretŵr i Syr James Berkley, Crucywel (1403) i John Pauncefoot (t. 100); daliai Edmund, Iarll y Mers olaf o "
   "dylwyth Mortimer, ‘gastell, arglwyddiaeth a fforest Dinas’ a rhoddodd flwydd-dâl ar ei arglwyddiaethau Dinas, Talgarth a "
   "Blaenllyfni (t. 105); gwerthodd y Goron Dinas a Blaenllyfni yn nheyrnasiad Iago I (t. 121).",
   _JONES_URL)
_s("cb18-clark-dinas", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, p. 110, and vol. II, pp. 500 and 530", *_CLARK,
   "Vol. I: above Tretower, on the Rhiangoll, ‘is Dinas, a hill castle now in ruins, in form much resembling Morlais in "
   "Glamorgan, and commanding the pass from Abergavenny to Talgarth and the Wye’. Vol. II, p. 500: the Rhiangoll rises in Cwm "
   "Catwg in the Black Mountains; near its head, where it lies open to the north-west, it was guarded by the hill-castle of "
   "Dinas, and lower down by Tretower; between the lords’ castles of Blaenllyfni, Dinas and Abergavenny and the lesser posts "
   "of Tretower and Crickhowell, raids of the Welsh of Brecknock and Radnor could be checked. Vol. II, p. 530: among the "
   "castles held by Edmund Mortimer at his death in 1425 was ‘Dinas by Talgarth’.",
   "Cyf. I: uwchben Tretŵr, ar afon Rhiangoll, ‘mae Dinas, castell bryn sydd bellach yn adfail, yn debyg iawn ei ffurf i Forlais "
   "ym Morgannwg, ac yn rheoli’r bwlch o’r Fenni i Dalgarth a Gwy’. Cyf. II, t. 500: mae Rhiangoll yn tarddu yng Nghwm Catwg yn "
   "y Mynyddoedd Duon; ger ei blaen, lle mae’n agored i’r gogledd-orllewin, fe’i gwarchodid gan gastell bryn Dinas, ac yn is i lawr "
   "gan Dretŵr; rhwng cestyll yr arglwyddi ym Mlaenllyfni, Dinas a’r Fenni a’r mannau llai yn Nhretŵr a Chrucywel, gellid atal "
   "cyrchoedd Cymry Brycheiniog a Maesyfed. Cyf. II, t. 530: ymhlith y cestyll a ddaliai Edmund Mortimer pan fu farw yn 1425 "
   "roedd ‘Dinas by Talgarth’.",
   _AO + "mediaevalmilitar01claruoft")
_s("cb18-lloyd-talgarth", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 436–437 and 621 (Brycheiniog under the Normans)", *_LLOYD,
   "Talgarth, ‘the ancient capital of Brycheiniog’, was kept by Bernard of Neufmarché in his own hands (pp. 436–437); in "
   "1210–11 Peter fitz Herbert, a constant companion of King John, received a third part of the lordship of Brecknock, with "
   "the castle of Blaen Llyfni (p. 621).",
   "Cadwodd Bernard de Neufmarché Dalgarth, ‘hen brifddinas Brycheiniog’, yn ei law ei hun (tt. 436–437); yn 1210–11 cafodd "
   "Peter fitz Herbert, un o gymdeithion cyson y Brenin John, draean o arglwyddiaeth Brycheiniog, gyda chastell Blaenllyfni "
   "(t. 621).",
   _LLOYD_URL)
_s("cb18-brut-1233", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, year 1233, p. 321", *_BRUT,
   "Earl Richard Marshal made a treaty with Llywelyn son of Iorwerth and the Welsh princes; with Owain son of Gruffudd, son of "
   "the Lord Rhys, he raised a great army, and they soon took the towns and castles of Cardiff, Abergavenny, Pencelli, Blaen "
   "Llyfni and Bwlch y Dinas, and razed them.",
   "Gwnaeth yr Iarll Rhisiart Marsial gytundeb â Llywelyn ab Iorwerth a thywysogion Cymru; gydag Owain ap Gruffudd, mab yr "
   "Arglwydd Rhys, cododd fyddin fawr, a chyn hir cipiasant drefi a chestyll Caerdydd, y Fenni, Pencelli, Blaen Llyfni a Bwlch "
   "y Dinas, a’u bwrw i’r llawr.",
   _BRUT_URL)
_s("cb18-lloyd-1233", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 679 (the war of 1233)", *_LLOYD,
   "When Earl Richard Marshal retook Usk and his friends in Glamorgan carried Cardiff Castle by assault, Llywelyn ranged "
   "himself with the baronial opposition; the war raged chiefly in the valleys of the Usk and the Wye; Llywelyn besieged Brecon "
   "for a month and burned the town, though not the castle, and in January 1234 he and Richard ravaged the border far and wide; "
   "the earl forced the king to retire from Grosmont after raiding his camp at dawn on 11 November, and beat John of Monmouth "
   "in a pitched battle near that town on 26 December.",
   "Pan adfeddiannodd yr Iarll Rhisiart Marsial Frynbuga ac i’w gyfeillion ym Morgannwg gipio Castell Caerdydd trwy ymosod, "
   "safodd Llywelyn gyda gwrthblaid y barwniaid; ymladdwyd yn bennaf yn nyffrynnoedd Wysg a Gwy; gwarchaeodd Llywelyn ar "
   "Aberhonddu am fis a llosgi’r dref, er nad y castell, ac yn Ionawr 1234 anrheithiodd ef a Rhisiart y gororau ymhell ac agos; "
   "gorfododd yr iarll y brenin i encilio o’r Grysmwnt wedi ymosod ar ei wersyll ar doriad gwawr ar 11 Tachwedd, a threchodd John "
   "o Fynwy mewn brwydr ger y dref honno ar 26 Rhagfyr.",
   _LLOYD_URL)
_s("cb18-lloyd-1262", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 729–730 with note 94, and p. 752 with note 187", *_LLOYD,
   "At the end of 1262 Llywelyn took the castles of Maelienydd and then pushed on for Brecknock and soon had the whole lordship "
   "at his feet, his banner triumphant even in Ystrad Yw, until his border was but a few miles from Abergavenny; in a letter of early 1263 Peter of Montfort names the lords of the "
   "district: Reginald fitz Peter was lord of Dinas and Blaenllyfni, after his brother Herbert and father Peter fitz Herbert "
   "(note 94). In 1273 Reginald fitz Peter, of Dinas and Blaenllyfni, and his vassal Hugh Turbeville of Crickhowell were "
   "rebuked by the king for joining the fighting against Llywelyn; the lordship was reckoned a third of the barony of "
   "Brecknock and included Talgarth and Llangors; Reginald held it until his death in 1286 (p. 752, note 187). On the same page: "
   "Humphrey de Bohun would not accept the loss to the Welsh of his mother’s inheritance in the Usk valley; in 1272 the king "
   "promised redress for any violence by Humphrey, in 1274 his envoys were to arrange a truce, and from 1275 the crown treated "
   "Humphrey as lord of Brecknock, ‘but Llywelyn held his ground at Brecon, nevertheless, until the general movement against "
   "him two years later forced him to relinquish a prize of which he was, no doubt, pardonably proud’.",
   "Ar ddiwedd 1262 cipiodd Llywelyn gestyll Maelienydd ac yna gwthio ymlaen am Frycheiniog, a chyn hir roedd yr holl "
   "arglwyddiaeth wrth ei draed, a’i faner yn fuddugol hyd yn oed yn Ystrad Yw, nes bod ei ffin ond ychydig filltiroedd o’r Fenni; mewn llythyr ddechrau 1263 mae Peter de "
   "Montfort yn enwi arglwyddi’r ardal: Reginald fitz Peter oedd arglwydd Dinas a Blaenllyfni, ar ôl ei frawd Herbert a’i dad "
   "Peter fitz Herbert (nodyn 94). Yn 1273 ceryddwyd Reginald fitz Peter, o Dinas a Blaenllyfni, a’i ddeiliad Hugh Turbeville o "
   "Grucywel gan y brenin am ymuno yn yr ymladd yn erbyn Llywelyn; cyfrifid yr arglwyddiaeth yn draean o farwniaeth "
   "Brycheiniog, ac roedd Talgarth a Llan-gors ynddi; daliodd Reginald hi hyd ei farw yn 1286 (t. 752, nodyn 187). Ar yr un "
   "dudalen: ni dderbyniai Humphrey de Bohun golli etifeddiaeth ei fam yn nyffryn Wysg i’r Cymry; yn 1272 addawodd y brenin "
   "iawn am unrhyw drais gan Humphrey, yn 1274 roedd ei negeswyr i drefnu cadoediad, ac o 1275 trinai’r Goron Humphrey fel "
   "arglwydd Brycheiniog, ‘ond daliodd Llywelyn ei dir yn Aberhonddu, er hynny, nes i’r cyrch cyffredinol yn ei erbyn ddwy "
   "flynedd yn ddiweddarach ei orfodi i ollwng gwobr yr oedd, heb os, yn falch ohoni, a hynny’n ddealladwy’.",
   _LLOYD_URL)

# ---------- Castell Machen ----------
_s("cb18-cadw-machen", "Cadw, scheduled monument MM186", "Cadw, heneb gofrestredig MM186",
   "Scheduled Monuments – Full Report: MM186, Castell Meredydd", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
   "Scheduled 14 February 1973, in the community of Graig, Newport; the castle occupies a pair of rocky outcrops at the "
   "southern edge of a shelf on steep ground above the Rhymney valley, overlooked by Mynydd Machen to the north; on the eastern "
   "outcrop a small circular keep about 10 m across, with sandstone rubble walls up to 2.2 m high and a rectangular latrine "
   "chute down the cliff to the south; a short stretch of curtain wall filling the gap between the outcrops; on the western "
   "outcrop a rectangular tower or hall 12 m by 7 m; a roughly square bailey or enclosure, its eastern side a massive stony "
   "bank 2–3 m high that must cover curtain wall; traditionally built by Maredudd Gethin, prince of Gwynllŵg, before 1201, "
   "though the first direct record is in the mid 13th century, by which time it had fallen into Clare hands, apparently through "
   "some legal intrigue; some masonry may date from when Machen Forest was a Clare hunting reserve; with the possible "
   "exception of Castell Arnallt it is the only documented Welsh masonry castle in Gwent of which remains can be identified.",
   "Cofrestrwyd 14 Chwefror 1973, yng nghymuned Graig, Casnewydd; mae’r castell ar ddau frigiad creigiog ar ymyl ddeheuol silff "
   "ar dir serth uwchben dyffryn Rhymni, a Mynydd Machen yn codi drosto i’r gogledd; ar y brigiad dwyreiniol mae gorthwr crwn "
   "bach tua 10 m ar draws, â muriau rwbel tywodfaen hyd at 2.2 m o uchder a llithren geudy betryal i lawr y clogwyn i’r de; "
   "darn byr o lenfur yn llenwi’r bwlch rhwng y brigiadau; ar y brigiad gorllewinol tŵr neu neuadd betryal 12 m wrth 7 m; "
   "beili neu glos tua sgwâr, a’i ochr ddwyreiniol yn glawdd caregog anferth 2–3 m o uchder sy’n rhaid ei fod yn cuddio llenfur; "
   "yn ôl traddodiad fe’i codwyd gan Faredudd Gethin, tywysog Gwynllŵg, cyn 1201, er bod y cofnod uniongyrchol cyntaf yng "
   "nghanol y 13eg ganrif, pan oedd eisoes yn nwylo teulu Clare, trwy ryw ystryw gyfreithiol mae’n debyg; gall peth o’r gwaith "
   "maen ddyddio o’r cyfnod pan oedd Fforest Machen yn dir hela i deulu Clare; ac eithrio Castell Arnallt efallai, dyma’r unig "
   "gastell maen Cymreig a gofnodwyd yng Ngwent y gellir adnabod ei olion.",
   "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=2410")
_s("cb18-brut-1236", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, year 1236, pp. 324–325", *_BRUT,
   "The Welsh text reads ‘y cauas Gilbert iarll Penvro drwy dwyll gastell Morgan ab Howel ymachein’; the 1860 translation "
   "renders the last word ‘in Mechain’: Gilbert, earl of Pembroke, obtained through treachery the castle of Morgan son of "
   "Hywel, ‘and when he had fortified it, he restored it back, for fear of Llywelyn, son of Iorwerth’.",
   "Mae’r testun Cymraeg yn darllen ‘y cauas Gilbert iarll Penvro drwy dwyll gastell Morgan ab Howel ymachein’; mae cyfieithiad "
   "1860 yn troi’r gair olaf yn ‘in Mechain’: cafodd Gilbert, iarll Penfro, trwy dwyll gastell Morgan ap Hywel, ‘a gwedy y "
   "gadarnhau y datueraod drachefyn rac ofyn Llywelyn ab Iorwoerth’ (ac wedi ei gadarnhau rhoddodd ef yn ôl rhag ofn Llywelyn).",
   _BRUT_URL)
_s("cb18-lloyd-gwynllwg", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 442, 470–471, 478 and 507 (Gwynllŵg and its lords)", *_LLOYD,
   "The cantref of Gwynllŵg stretched from the Rhymney to the Usk and was a member of the lordship of Glamorgan, held under "
   "Robert fitz Hamon by Robert of Hay but afterwards kept by the chief lord himself; below the height of the ancient foundation of Gwynllyw (St "
   "Woolos) was set up its principal castle, which the Welsh called ‘Y Castell Newydd ar Wysg’ (p. 442); in April 1136 Richard "
   "fitz Gilbert, lord of Ceredigion, was cut down in Coed Grwyne by the men of Gwent under Iorwerth ab Owain, grandson of "
   "Caradog ap Gruffudd (pp. 470–471); in the confusion of Stephen’s reign Morgan ab Owain seized the castle of Usk and made "
   "himself lord of Caerleon (p. 478); in 1158 Morgan ab Owain of Gwynllŵg and Caerleon was waylaid and slain, with his chief "
   "poet Gwrgant ap Rhys, and his brother Iorwerth succeeded and held Caerleon under the king’s protection (p. 507).",
   "Ymestynnai cantref Gwynllŵg o Rymni i Wysg ac roedd yn rhan o arglwyddiaeth Morgannwg, a ddaliwyd dan Robert fitz Hamon "
   "gan Robert o’r Gelli ond a gadwyd wedyn gan y prif arglwydd ei hun; islaw hen sefydliad Gwynllyw (eglwys Sant Gwynllyw) y codwyd ei brif gastell, "
   "a alwai’r Cymry ‘Y Castell Newydd ar Wysg’ (t. 442); yn Ebrill 1136 lladdwyd Richard fitz Gilbert, arglwydd Ceredigion, "
   "yng Nghoed Grwyne gan wŷr Gwent dan Iorwerth ab Owain, ŵyr Caradog ap Gruffudd (tt. 470–471); yn nryswch teyrnasiad Steffan "
   "cipiodd Morgan ab Owain gastell Brynbuga a’i wneud ei hun yn arglwydd Caerllion (t. 478); yn 1158 lladdwyd Morgan ab Owain o "
   "Wynllŵg a Chaerllion mewn rhagod, gyda’i brif fardd Gwrgant ap Rhys, a dilynwyd ef gan ei frawd Iorwerth, a ddaliodd "
   "Gaerllion dan nawdd y brenin (t. 507).",
   _LLOYD_URL)
_s("cb18-lloyd-caerleon", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 539–546, 571, 599, 653–654 and 673 (the lords of Caerleon)", *_LLOYD,
   "In 1171 Henry II took Caerleon from Iorwerth ab Owain, a possession of the family since Stephen’s day; on 21 July 1173 "
   "Iorwerth regained the keep of Caerleon, and on 16 August his son Hywel raided Nether Went to the walls of Chepstow; early in "
   "1175 they lost Caerleon again, but Iorwerth won the good offices of the Lord Rhys and, after the council at Gloucester, was "
   "put back in Caerleon; at the council of Gloucester on 29 June 1175 Rhys came at the head of the lesser princes of the South, "
   "seven of them, Iorwerth being the only one not tied to him by kinship or marriage (pp. 539–546); the Cistercians of the "
   "abbey of Caerleon settled at Nant Teyrnon, a couple of miles from Caerleon; Hywel ab Iorwerth, lord of Caerleon, followed a policy of moderation; in 1184–85 he "
   "was one of six who kept the castles of Glamorgan and Gwynllŵg for the king, and Gerald of Wales couples him with Dafydd ab "
   "Owain as having won the confidence and respect of both nations by his fairness (p. 571 and notes 188–189); "
   "the abbey of Caerleon or Llantarnam seems to have been set up in 1179 by the bounty of Hywel ab Iorwerth, giving the white "
   "monks a footing in the hill pastures of Gwynllŵg (p. 599); Morgan ap Hywel succeeded about 1210, signed as ‘Morgan de "
   "Karlion’, was Llywelyn’s ally, and was deprived of his ancestral seat of Caerleon by the Earl Marshal in 1217; he sued for "
   "it in 1220 (pp. 653–654); in 1231 Morgan defended Caerleon castle, hoping by the king’s favour to recover it; the town was destroyed but "
   "the castle resisted, and Llywelyn crossed the mountains to Neath with the help of the Welsh princes of Glamorgan (p. 673).",
   "Yn 1171 cymerodd Harri II Gaerllion oddi ar Iorwerth ab Owain, a fu’n eiddo i’r teulu er dyddiau Steffan; ar 21 Gorffennaf "
   "1173 adenillodd Iorwerth orthwr Caerllion, ac ar 16 Awst cyrchodd ei fab Hywel Went Is Coed hyd at furiau Cas-gwent; yn "
   "gynnar yn 1175 collasant Gaerllion eto, ond enillodd Iorwerth gymorth yr Arglwydd Rhys ac, wedi’r cyngor yng Nghaerloyw, "
   "fe’i rhoddwyd yn ôl yng Nghaerllion; yn y cyngor yng Nghaerloyw ar 29 Mehefin 1175 daeth Rhys ar ben tywysogion llai’r De, "
   "saith ohonynt, ac Iorwerth yr unig un nad oedd ynghlwm wrtho trwy waed na phriodas (tt. 539–546); ymsefydlodd Sistersiaid "
   "abaty Caerllion yn Nant Teyrnon, ryw ddwy filltir o Gaerllion; dilynai Hywel ab Iorwerth, arglwydd Caerllion, bolisi cymedrol; yn "
   "1184–85 roedd yn un o chwech a gadwai gestyll Morgannwg a Gwynllŵg i’r brenin, ac mae Gerallt Gymro yn ei osod gyda Dafydd "
   "ab Owain fel un a enillodd ymddiriedaeth a pharch y ddwy genedl trwy ei degwch (t. 571 a nodiadau 188–189); mae’n debyg i abaty Caerllion neu Llantarnam gael ei sefydlu yn 1179 trwy haelioni Hywel ab Iorwerth, gan roi "
   "troedle i’r mynaich gwynion ym mhorfeydd mynydd Gwynllŵg (t. 599); dilynodd Morgan ap Hywel tua 1210, llofnodai fel ‘Morgan "
   "de Karlion’, roedd yn gynghreiriad i Lywelyn, a dygwyd ei hen gartref yng Nghaerllion oddi arno gan yr Iarll Marsial yn "
   "1217; aeth i gyfraith amdano yn 1220 (tt. 653–654); yn 1231 amddiffynnodd Morgan gastell Caerllion, gan obeithio ei "
   "adennill trwy ffafr y brenin; dinistriwyd y dref ond daliodd y castell, a chroesodd Llywelyn y mynyddoedd i Gastell-nedd gyda "
   "chymorth tywysogion Cymreig Morgannwg (t. 673).",
   _LLOYD_URL)
_s("cb18-brut-caerleon", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, years 1173, 1175, 1179 and 1217, pp. 223, 227, 231 and 303", *_BRUT,
   "1173: Iorwerth son of Owain, of Gwynllŵg, attacked Caerleon and took it by force; having captured the men who kept the "
   "outer court, the castle was given up for their ransom; then Hywel son of Iorwerth attacked Gwent Is Coed and in a day "
   "subdued the whole country except the castle, and took hostages of its chief men. 1175: the lord Rhys took the princes of "
   "the South to the king at Gloucester, among them Iorwerth son of Owain, of Caerleon, and they all came home in peace, "
   "‘after restoring Caerleon back to Iorwerth’. 1179: ‘the society was established in the monastery of Caerleon upon Usk … "
   "in the Glen of Teyrnon’. 1217: William Marshal fought against Caerleon and took it, ‘for the Welsh had not consented to "
   "the above pacification’.",
   "1173: ymosododd Iorwerth ab Owain o Wynllŵg ar Gaerllion a’i chipio trwy rym; wedi dal y gwŷr a gadwai’r beili allanol, "
   "ildiwyd y castell yn bridwerth amdanynt; yna ymosododd Hywel ab Iorwerth ar Went Is Coed ac mewn diwrnod darostwng yr holl "
   "wlad ond y castell, a chymryd gwystlon o’i phrif wŷr. 1175: aeth yr Arglwydd Rhys â thywysogion y De at y brenin yng "
   "Nghaerloyw, yn eu plith Iorwerth ab Owain o Gaerllion, a daethant oll adref mewn heddwch, ‘wedi rhoi Caerllion yn ôl i "
   "Iorwerth’. 1179: sefydlwyd y gymuned ym mynachlog Caerllion ar Wysg … yn Nant Teyrnon. 1217: ymladdodd William Marshal yn "
   "erbyn Caerllion a’i chipio, ‘am na chydsyniasai’r Cymry â’r heddwch uchod’.",
   _BRUT_URL)

_s("cb18-lloyd-machen", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 701 note 47, and pp. 712–713 with note 113", *_LLOYD,
   "‘Morgan de Karliun’ was still kept out of Caerleon by the Marshals; ‘his castle of Machen was also seized by Gilbert "
   "Marshall in 1236, but subsequently restored’ (p. 701, note 47). Morgan of Caerleon was succeeded at Machen by his grandson "
   "Maredudd ap Gruffudd (pp. 712–713); Morgan, holding the commotes of Edlygion in Gwynllŵg and Llebenydd in Gwent, but not "
   "Caerleon, died a little before 15 March 1248; there was doubt at first about Maredudd’s legitimacy, but the bishop of "
   "Llandaff certified in his favour in 1251, and later he held one commote (Edlygion) of the Earl of Gloucester at ‘Machhein’ "
   "(note 113).",
   "Roedd y Marsialiaid yn dal i gadw ‘Morgan de Karliun’ allan o Gaerllion; ‘cipiwyd ei gastell ym Machen hefyd gan Gilbert "
   "Marsial yn 1236, ond fe’i rhoddwyd yn ôl wedyn’ (t. 701, nodyn 47). Dilynwyd Morgan o Gaerllion ym Machen gan ei ŵyr "
   "Maredudd ap Gruffudd (tt. 712–713); bu farw Morgan, a ddaliai gymydau Edlygion yng Ngwynllŵg a Llebenydd yng Ngwent, ond nid "
   "Caerllion, ychydig cyn 15 Mawrth 1248; bu amheuaeth i ddechrau ynghylch cyfreithlondeb Maredudd, ond ardystiodd esgob "
   "Llandaf o’i blaid yn 1251, ac wedyn daliai un cwmwd (Edlygion) dan Iarll Caerloyw ym ‘Machhein’ (nodyn 113).",
   _LLOYD_URL)
_s("cb18-coxe-machen", "Coxe, Historical Tour in Monmouthshire", "Coxe, Historical Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 8, pp. 67–70 (Machen Place, Machen church, Machen hill)",
   "William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive", "William Coxe (Llundain: T. Cadell and W. Davies, 1801); Internet Archive",
   "The vale of Machen, oval and wooded, with the Rhymney as the boundary of the two counties sweeping through it; Machen hill, "
   "‘whose steep side is almost covered with limekilns’; Machen Place, an old seat of the Morgan family, then a farmhouse, with "
   "a hunting room whose ceiling showed Diana; Leland wrote of ‘another of the Morgans, dwelling by Rumny at Maghen, having a "
   "fair house’; the Morgans of Machen, Tredegar and Ruperra were buried in a chapel north of the chancel of Machen church; "
   "Machen hill holds small amounts of zinc and lead, good coal and much limestone; the Machen branch of the Morgans descended "
   "from Sir John Morgan, knight of the Sepulchre, through his third son Thomas; the last to live at Machen Place, Thomas, made "
   "the additions to Tredegar House, and Machen Place was gradually deserted; a tablet in the church remembers Sir William "
   "Morgan, made a knight of the Bath in 1725, who died in 1731 aged 30.",
   "Dyffryn Machen, hirgrwn a choediog, ac afon Rhymni, y ffin rhwng y ddwy sir, yn ysgubo trwyddo; Mynydd Machen, ‘a’i ochr "
   "serth bron wedi’i gorchuddio ag odynau calch’; Plas Machen, hen gartref teulu Morgan, ffermdy erbyn hynny, ag ystafell hela a "
   "Diana ar ei nenfwd; ysgrifennodd Leland am ‘un arall o’r Morganiaid, yn byw wrth Rymni ym Machen, a chanddo dŷ teg’; claddwyd "
   "Morganiaid Machen, Tredegar a Rhiwperra mewn capel i’r gogledd o gangell eglwys Machen; mae ym Mynydd Machen ychydig o sinc a "
   "phlwm, glo da a llawer o galchfaen; disgynnai cangen Machen o’r Morganiaid o Syr John Morgan, marchog y Bedd, trwy ei "
   "drydydd mab Thomas; Thomas, yr olaf i fyw ym Mhlas Machen, a wnaeth yr ychwanegiadau i Dŷ Tredegar, a gadawyd Plas Machen "
   "yn raddol; mae llechen yn yr eglwys yn cofio Syr William Morgan, a wnaed yn farchog y Baddon yn 1725, ac a fu farw yn 1731 "
   "yn 30 oed.",
   _AO + "historicaltourin00coxe")

# ---------- Colwyn ----------
_s("cb18-brut-colwyn", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, years 1144, 1196 and 1215, pp. 167, 243 and 283", *_BRUT,
   "1144 (p. 167): Hugh son of Ralph repaired the castle of Cymaron and conquered Maelienydd the second time, ‘and then the "
   "castle of Colwyn was repaired, and Elvael a second time was subjected to the French’. 1196 (p. 243): the Lord Rhys came "
   "with a vast army to attack the castle of Colwyn, took it and burned it, then burned Radnor; Roger Mortimer and Hugh de Say "
   "attacked him and he turned them to flight; then he attacked Pain’s castle in Elfael with missiles and engines and compelled "
   "it to surrender, and made an agreement with William de Breos. 1215 (p. 283): Bishop Giles took Brecon, Hay, Blaenllyfni "
   "and Builth; ‘Pain’s castle, and the castle of Colwyn, and the cantrev of Elvael attached to them, he left for Walter, son of "
   "Gruffudd [read Einion Clud], … who had subdued them’.",
   "1144 (t. 167): atgyweiriodd Huw fab Ralff gastell Cymaron a goresgyn Maelienydd yr eilwaith, ‘ac yna atgyweiriwyd castell "
   "Colwyn, a darostyngwyd Elfael i’r Ffrainc yr eilwaith’. 1196 (t. 243): daeth yr Arglwydd Rhys â byddin enfawr i ymosod ar "
   "gastell Colwyn, ei gipio a’i losgi, ac yna llosgi Maesyfed; ymosododd Roger Mortimer a Hugh de Say arno a gyrrodd hwy ar "
   "ffo; yna ymosododd ar Gastell Paen yn Elfael â thaflegrau a pheiriannau a’i orfodi i ildio, a gwnaeth gytundeb â Gwilym de "
   "Breos. 1215 (t. 283): cipiodd yr Esgob Giles Aberhonddu, y Gelli, Blaenllyfni a Llanfair-ym-Muallt; ‘Castell Paen, a "
   "chastell Colwyn, a chantref Elfael a berthynai iddynt, a adawodd i Walter ab Einion Clud, … a’u darostyngasai’.",
   _BRUT_URL)
_s("cb18-lloyd-elfael", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 477, 545, 567, 581–582, 585–586 and 644–645 (Elfael and Colwyn)", *_LLOYD,
   "The chronicles’ reconquest of Elfael and Maelienydd by Hugh Mortimer in 1144 implies the Welsh had been busy there, led by "
   "Madog ab Idnerth and his sons (p. 477); Einion Clud of Elfael was a son-in-law of the Lord Rhys (p. 545); Einion ab Einion "
   "Clud, called Einion o’r Porth, succeeded his father in 1177 (p. 567); in 1196 Rhys ‘appeared before the castle of Colwyn, "
   "the principal fortress of Upper Elfael, a district which had been seized by William de Breos. It was taken and burnt’; he "
   "before that he had burned Carmarthen and gathered a great host from all the South and crossed the highlands of Builth; he "
   "then beat Roger Mortimer and Hugh de Say at Radnor, where forty of their knights and many foot soldiers fell, and his siege "
   "engines forced Painscastle to surrender (pp. 581–582); in July 1198 Gwenwynwyn beset Painscastle with a great army, with "
   "very many men of Gwynedd, ‘willing allies in this patriotic enterprise’, and on 13 August Geoffrey fitz Peter attacked and "
   "scattered it (p. 586); Painscastle had been stoutly defended in 1195 by Maud of St Valery, wife of its builder (p. 586); after Einion o’r Porth died "
   "in 1191 William de Breos took Elfael and built two castles, one in the valley of the Colwyn for Upper Elfael, and Castell "
   "Paen for Lower Elfael; Camden took ‘Matildis castrum’ to be Colwyn, but Lloyd shows it was Painscastle; the two commotes "
   "are still the hundreds of Colwyn and Painscastle (pp. 585–586 and notes 55–56); in 1215 Bishop Giles de Breos, joined "
   "with the Welsh, regained Brecon, Hay, Radnor, Builth and Blaen Llyfni for his family (p. 644); Reginald de Breos sealed "
   "the alliance by marrying Llywelyn’s daughter, ‘the dark-eyed Gwladus’, and Elfael, with its castles of Painscastle and "
   "Colwyn, was left to be held by the Welsh under Gwallter ab Einion Clud (p. 645).",
   "Mae sôn y croniclau am Huw Mortimer yn ailgoncro Elfael a Maelienydd yn 1144 yn awgrymu bod y Cymry wedi bod yn brysur yno, "
   "dan Fadog ab Idnerth a’i feibion (t. 477); roedd Einion Clud o Elfael yn fab-yng-nghyfraith i’r Arglwydd Rhys (t. 545); "
   "dilynodd Einion ab Einion Clud, a elwid Einion o’r Porth, ei dad yn 1177 (t. 567); yn 1196 daeth Rhys ‘o flaen castell "
   "Colwyn, prif gaer Elfael Uwch Mynydd, ardal a gipiwyd gan Wilym de Breos. Fe’i cymerwyd a’i losgi’; yna trechodd Roger "
   "Mortimer a Hugh de Say ym Maesyfed, lle syrthiodd deugain o’u marchogion a llawer o wŷr traed, a gorfododd ei beiriannau "
   "gwarchae Gastell Paen i ildio (tt. 581–582), wedi llosgi Caerfyrddin, casglu llu mawr o’r holl Dde a chroesi ucheldir "
   "Buallt; yng Ngorffennaf 1198 gwarchaeodd Gwenwynwyn ar Gastell Paen â byddin fawr, â llawer iawn o wŷr Gwynedd, "
   "‘cynghreiriaid parod yn y fenter wladgarol hon’, ac ar 13 Awst ymosododd Geoffrey fitz Peter arni a’i gwasgaru (t. 586); "
   "roedd Maud de St Valery, gwraig ei adeiladydd, wedi amddiffyn Castell Paen yn gadarn yn 1195 (t. 586); wedi marw Einion o’r Porth yn 1191 cymerodd "
   "Gwilym de Breos Elfael a chodi dau gastell, un yn nyffryn Colwyn i Elfael Uwch Mynydd, a Chastell Paen i Elfael Is Mynydd; "
   "credai Camden mai Colwyn oedd ‘Matildis castrum’, ond dengys Lloyd mai Castell Paen ydoedd; mae’r ddau gwmwd yn dal yn "
   "gantrefi Colwyn a Chastell Paen (tt. 585–586 a nodiadau 55–56); yn 1215 adenillodd yr Esgob Giles de Breos, gyda’r Cymry, "
   "Aberhonddu, y Gelli, Maesyfed, Llanfair-ym-Muallt a Blaenllyfni i’w deulu (t. 644); seliodd Reginald de Breos y gynghrair "
   "trwy briodi merch Llywelyn, ‘Gwladus ddu ei llygaid’, a gadawyd Elfael, a’i chestyll Castell Paen a Cholwyn, i’r Cymry "
   "dan Wallter ab Einion Clud (t. 645).",
   _LLOYD_URL)
_s("cb18-lloyd-elfael-later", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 675, 727, 740 note, 751 with note 184, and 758", *_LLOYD,
   "In 1231 the king’s army settled at Painscastle in Lower Elfael and rebuilt its old timber defences ‘in stone and mortar’ "
   "(p. 675); when Builth fell to the Welsh on 17 July 1260, Elfael lay open to Llywelyn’s men, and its Welsh lord did homage "
   "to the prince (p. 727); Llywelyn kept Elfael, whose heir Ralph Tony was a minor (p. 740 note); he held Builth, "
   "Gwerthrynion and Elfael without much difficulty, from the death of Roger Tony in 1264 until he was dislodged in 1276 "
   "(p. 751, note 184); when war came in 1276–77 Ralph Tony won Elfael for himself (p. 758).",
   "Yn 1231 arhosodd byddin y brenin yng Nghastell Paen yn Elfael Is Mynydd ac ailgodi ei hen amddiffynfeydd pren ‘mewn carreg a "
   "morter’ (t. 675); pan syrthiodd Llanfair-ym-Muallt i’r Cymry ar 17 Gorffennaf 1260, roedd Elfael yn agored i wŷr Llywelyn, "
   "a gwnaeth ei harglwydd Cymreig wrogaeth i’r tywysog (t. 727); cadwodd Llywelyn Elfael, gan fod ei hetifedd Ralph Tony dan "
   "oed (t. 740 nodyn); daliodd Lanfair-ym-Muallt, Gwrtheyrnion ac Elfael heb fawr o drafferth, o farw Roger Tony yn 1264 nes ei "
   "yrru allan yn 1276 (t. 751, nodyn 184); pan ddaeth rhyfel yn 1276–77 enillodd Ralph Tony Elfael iddo’i hun (t. 758).",
   _LLOYD_URL)
_s("cb18-will-colwyn", "Williams, History of Radnorshire", "Williams, History of Radnorshire",
   "The History of Radnorshire, pp. 55, 286 and 302–304 (the Roman road; the hundred of Colwyn; Colwyn Castle)", *_WILL,
   "A branch of the Roman road from Llechrhyd on the Wye passed by Llanelwedd and ‘proceeded in a straight line to Colwyn "
   "Castle’ (p. 55); the hundred of Colwyn takes in ten parishes (p. 286); ‘the celebrated castle of Colwyn, so called from "
   "a small brook that runs at the foot of it’, was surrounded by a deep and wide trench which in places still held water; "
   "its outer entrenchment enclosed ten acres, the western part, at least five acres, turned into a cornfield; it stood on "
   "the Forest Farm; a little to the south-west, on the same farm, another mound with a deep ditch and high rampart near the "
   "fork of a dingle, from which the castle and three outposts, Bryn-llwyd, Cwm-Boltwr and Craig-fawr, could be seen; barrows "
   "near the Edw held two embossed earthen jars; who built the castle, ‘neither history nor tradition afford any authentic "
   "detail’; Williams thought it began as an old British stronghold, and, like Camden, called it Maud’s Castle (pp. 302–304).",
   "Âi cangen o’r ffordd Rufeinig o Lechryd ar Wy heibio i Lanelwedd ac ‘ymlaen mewn llinell syth i Gastell Colwyn’ (t. 55); "
   "mae deg plwyf yng nghantref Colwyn (t. 286); roedd ‘castell enwog Colwyn, a enwyd ar ôl nant fechan sy’n rhedeg wrth ei "
   "droed’, wedi’i amgylchynu gan ffos ddofn a llydan a ddaliai ddŵr mewn mannau o hyd; amgaeai ei wrthglawdd allanol ddeg "
   "erw, a’r rhan orllewinol, o leiaf bum erw, wedi’i throi’n gae ŷd; safai ar fferm y Fforest; ychydig i’r de-orllewin, ar yr "
   "un fferm, roedd twmpath arall â ffos ddofn a rhagfur uchel ger fforch cwm coediog, ac oddi yno gellid gweld y castell a "
   "thri allbost, Bryn-llwyd, Cwm-Boltwr a Chraig-fawr; cafwyd dwy jar bridd addurnedig mewn crugiau ger Edw; pwy a gododd y "
   "castell, ‘nid yw hanes na thraddodiad yn rhoi unrhyw fanylion dilys’; credai Williams iddo ddechrau fel hen gadarnle "
   "Brythonig, a galwai ef, fel Camden, yn Gastell Matilda (tt. 302–304).",
   _WILL_URL)
_s("cb18-lewis-colwyn", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llansantfraid-in-Elvel", *_LEWIS,
   "‘There are some slight vestiges of Colwyn Castle, erected here in 1242, by Ralph Mortimer, on the site of an encampment "
   "supposed to have been of British origin … from which fortress the circumjacent hundred of Colwyn derived its name. They "
   "consist chiefly of the ancient lines of defence, and of a mound, now covered with underwood and fir-trees’; a barrow near "
   "the fortress held a rude urn with burnt bones.",
   "‘Mae olion bychain Castell Colwyn yma, a godwyd yn 1242 gan Ralph Mortimer, ar safle gwersyll y tybir ei fod o darddiad "
   "Brythonig … ac o’r gaer hon y cafodd cantref Colwyn o’i amgylch ei enw. Hen linellau amddiffyn ydynt yn bennaf, a thwmpath "
   "sydd bellach dan brysgwydd a ffynidwydd’; mewn crug ger y gaer cafwyd wrn garw ag esgyrn llosg.",
   _BHO + "pp85-98")
_s("cb18-clark-colwyn", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, p. 109 (the castles of Radnorshire)", *_CLARK,
   "Nearer the centre of the county, upon the Ithon and the Aran, were other castles: ‘Moelynaidd and Castell Colwyn or Mauds "
   "Castle, fortified by the Earl of Chester in 1143’.",
   "Yn nes at ganol y sir, ar Ieithon ac Aran, roedd cestyll eraill: ‘Moelynaidd and Castell Colwyn or Mauds Castle, fortified "
   "by the Earl of Chester in 1143’.",
   _AO + "mediaevalmilitar01claruoft")
_s("cb18-jones-1403", "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
   "A History of the County of Brecknock, vol. I, p. 100 (castles put in safe hands, 1403)", *_JONES,
   "As Glyndŵr’s forces and supporters went from success to success, all the castles in Wales and the March were strongly "
   "fortified and given to trusted keepers: among them ‘Payncastle and Royll (Elvel or Colwyn) to Thomas earl of Warwick’.",
   "Wrth i luoedd a chefnogwyr Glyndŵr fynd o lwyddiant i lwyddiant, cryfhawyd pob castell yng Nghymru a’r Mers a’u rhoi i "
   "geidwaid dibynadwy: yn eu plith ‘Payncastle and Royll (Elvel or Colwyn) to Thomas earl of Warwick’.",
   _JONES_URL)


_s("cb18-brut-1175", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, year 1175, pp. 225–227", *_BRUT,
   "The Lord Rhys went to the king’s court at Gloucester on the feast of St James, and by the king’s advice took with him all the "
   "princes of the South, among them ‘Einon Clud of Elvael, his son in law by his daughter’; all returned peaceably to their "
   "countries with Rhys, ‘the most beloved friend of the king at that time’.",
   "Aeth yr Arglwydd Rhys i lys y brenin yng Nghaerloyw ar ŵyl Sant Iago, a thrwy gyngor y brenin aeth â holl dywysogion y De "
   "gydag ef, yn eu plith ‘Einion Clud o Elfael, ei ddaw trwy ei ferch’; dychwelodd pawb yn heddychlon i’w gwledydd gyda Rhys, "
   "‘cyfaill anwylaf y brenin yr amser hwnnw’.",
   _BRUT_URL)

_s("cb18-brut-1197", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, years 1197 and 1198, pp. 249 and 253", *_BRUT,
   "1197 (p. 249): the lament for the Lord Rhys, ‘the head and shield and strength of the South and of all Wales, and the hope "
   "and defence of all the tribes of the Britons’. 1198 (p. 253): near the feast of St Mary Magdalen, Gwenwynwyn ‘meditated "
   "endeavouring the restoration of their ancient rights to the Welsh, their original property, and their boundaries’; all the "
   "princes of Wales agreed, and he attacked Pain’s castle for nearly three weeks without engines of war; the English freed "
   "Gruffudd son of Rhys to make peace, the Welsh would not accept it, and the English attacked and put them to flight; "
   "Anarawd son of Einion, Rhirid son of Iestin and Rhodri son of Howel were slain.",
   "1197 (t. 249): y galarnad am yr Arglwydd Rhys, ‘pen a tharian a nerth y De a Chymru oll, a gobaith ac amddiffyn holl "
   "lwythau’r Brytaniaid’. 1198 (t. 253): ger gŵyl Fair Fadlen bwriadodd Gwenwynwyn geisio adfer i’r Cymry eu hen hawliau, eu "
   "priod dir a’u terfynau; cytunodd holl dywysogion Cymru, ac ymosododd ar Gastell Paen am bron dair wythnos heb beiriannau "
   "rhyfel; rhyddhaodd y Saeson Ruffudd ap Rhys i wneud heddwch, gwrthododd y Cymry, ac ymosododd y Saeson a’u gyrru ar ffo; "
   "lladdwyd Anarawd ab Einion, Rhirid ab Iestyn a Rhodri ab Hywel.",
   _BRUT_URL)

_s("cb18-lloyd-elfael-1188", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 562–563, 566–567, 586 and 599–600", *_LLOYD,
   "1188: Archbishop Baldwin’s tour went through Radnor and Elfael; about three thousand well-armed warriors took the cross, "
   "among them Einion ab Einion Clud of Elfael (pp. 562–563); Rhys met the company at Radnor, ‘thus asserting his authority "
   "over the lords of Elfael and Maelienydd’ (pp. 566–567). 1198: Gwenwynwyn singled out Painscastle as the most dangerous to "
   "the Welsh of the late encroachments; the Welsh host was marshalled in three divisions, of foot, of horse and mixed (p. 586). "
   "Enoch, first abbot of Ystrad Marchell, set out to found a Cistercian nunnery for Welshwomen at Llansantffraid in Elfael, "
   "of which nothing further is heard; Cwm Hir was restored in 1176 with some help from Einion Clud of Elfael, who gave Carnaff "
   "in Lower Elfael (pp. 599–600 and note 136).",
   "1188: aeth taith yr Archesgob Baldwin trwy Faesyfed ac Elfael; cymerodd tua thair mil o wŷr arfog y groes, yn eu plith "
   "Einion ab Einion Clud o Elfael (tt. 562–563); cyfarfu Rhys â’r cwmni ym Maesyfed, gan ddangos ei awdurdod dros arglwyddi "
   "Elfael a Maelienydd (tt. 566–567). 1198: dewisodd Gwenwynwyn Gastell Paen fel y peryclaf i’r Cymry o’r tresmasiadau "
   "diweddar; trefnwyd llu’r Cymry yn dair adran, o wŷr traed, o farchogion ac yn gymysg (t. 586). Ceisiodd Enoch, abad cyntaf "
   "Ystrad Marchell, sefydlu lleiandy Sistersaidd i Gymraësau yn Llansanffraid yn Elfael, na chlywir rhagor amdano; adferwyd "
   "Cwm Hir yn 1176 gyda pheth cymorth gan Einion Clud o Elfael, a roddodd Garnaff yn Elfael Is Mynydd (tt. 599–600 a nodyn 136).",
   _LLOYD_URL)


LONG["carndochan-castle"] = dict(
    en=[
        "High on a crag above the little river Lliw, two miles from Llanuwchllyn and the south-western end of Llyn Tegid, stand the tumbled walls of Castell Carndochan. From below it looks like a heap of grey stones on the skyline. Yet under that rubble lie the towers of a stone castle of the Welsh princes, built, it is thought, by Llywelyn ap Iorwerth, Llywelyn the Great, to hold the lake country of Penllyn for Gwynedd.[[cite:cb18-eryri-carn,cb18-gat-carn]] Few castles in Wales have kept their secrets so well. No chronicle names it and no royal record mentions it. Its story has to be read from the rock, from the shape of its towers, and from what the antiquaries saw over three hundred years.",
        "|| Stands | On a rocky ridge above the Lliw valley, about two miles from Llanuwchllyn, near Bala[[cite:cb18-eryri-carn,cb18-gat-carn]]",
        "|| Built | Probably in the 13th century by Llywelyn ap Iorwerth; perhaps work also of Llywelyn ap Gruffudd[[cite:cb18-eryri-carn,cb18-gat-carn]]",
        "|| Towers | A long D-shaped tower, a square keep, a round tower and a small D-shaped tower[[cite:cb18-gat-carn]]",
        "|| Protected | Scheduled monument ME049[[cite:cb18-gat-carn]]",
        "## A Rock Above the Lliw",
        "The castle sits on the end of a spur of the hill called Moel y Graig. The spur juts out over the flat floor of the valley and ends in a boss of rock, a few feet higher than the saddle that joins it to the hill behind. That saddle is the only way in.[[cite:cb18-rc-carn]] Across it the builders cut a ditch in the rock. The ditch did two jobs at once: it barred the easier approach from the south-west, and it gave the masons the stone they needed for the walls.[[cite:cb18-gat-carn]]",
        "On the other sides the crag falls away steeply. The site looks out over the Lliw and over the Bala country, and it watched a road into Gwynedd.[[cite:cb18-eryri-carn,cb18-gat-carn]] Across the river, on the north side of the Lliw, lies Caer Gai, where the Romans had built a fort more than a thousand years before.[[cite:cb18-lewis-llanuwch]] The name Carndochan holds the word carn, a cairn of stones. An old saying, written down by Edward Lhuyd, holds that ‘Kerndochan was a man’, and the Royal Commission thought a cairn may once have crowned the rock.[[cite:cb18-rc-carn]] Work on the hill has found a decorated glass bead of the Iron Age, a sign that people defended this rock long before the princes came.[[cite:cb18-eryri-carn]]",
        "-> place-caer-gai.html | Caer Gai, the Roman fort across the river",
        "## Penllyn, the Lake Country",
        "Penllyn was an old cantref around Llyn Tegid, lying far from the heart of Gwynedd. For centuries the princes of Gwynedd and of Powys strove for it.[[cite:cb18-eryri-carn]] At the start of the 13th century it was held by Elise ap Madog, a prince of the house of Powys.[[cite:cb18-lloyd-penllyn]]",
        "In August 1202 Llywelyn ap Iorwerth raised an army against Gwenwynwyn of Powys and called the other princes of the north to his side. All of them came except Elise. Before the two great princes met in battle, the clergy made peace between them.[[cite:cb18-brut-1202,cb18-lloyd-penllyn]] Llywelyn then turned to Penllyn. He took it from Elise, with its castle at Bala, and left him for his keep only the castle of Crogen and seven small townships. ‘And thus,’ says the chronicle, ‘after conquering the castle of Bala, Llywelyn returned back happily.’[[cite:cb18-brut-1202,cb18-lloyd-penllyn,cb01-mahler-early]]",
        "From then on Penllyn belonged to Gwynedd, and it gave Llywelyn a firm footing on the road towards Powys.[[cite:cb18-lloyd-penllyn]]",
        "-> person-llywelyn-fawr.html | Llywelyn ap Iorwerth, Llywelyn the Great",
        "-> person-gwenwynwyn.html | Gwenwynwyn, prince of Powys",
        "-> place-ybala.html | Bala and its castle mound",
        "## A Castle of the Princes",
        "No charter or chronicle tells us who built Carndochan, or when. The best guide is the castle itself.[[cite:cb18-gat-carn]] Its towers have the long D-shaped plan that marks the castles of the princes of Gwynedd. The same kind of tower stands at Castell y Bere, which Llywelyn began in about 1221, and at Ewloe.[[cite:cb18-gat-carn,yb-cadw-more]] Cadw, describing the south tower at Castell y Bere, compares it in size with the towers at Ewloe and at Carndochan, where towers of this shape served as keeps.[[cite:yb-cadw-more]]",
        "So the Eryri National Park holds that the castle was built in the 13th century by Llywelyn the Great. Its tower ruins are typical of castles built by Llywelyn and by his grandson, Llywelyn ap Gruffudd.[[cite:cb18-eryri-carn]] Gwynedd Archaeological Trust calls it ‘a little-known and under-recorded castle of the Welsh princes’, built by one Llywelyn or the other.[[cite:cb18-gat-carn]]",
        "-> place-ybere.html | Castell y Bere, Llywelyn’s castle in the Dysynni valley",
        "-> place-ewloe.html | Ewloe Castle, with its D-shaped Welsh Tower",
        "## Four Towers on a Narrow Crag",
        "In 2014 the Trust made a new plan of the site and a 3D model from many photographs, and cleared fallen stone from five small areas.[[cite:cb18-gat-carn]] Their work shows a small but well-planned castle.",
        "At the south-western end, facing the ditch, stands the great D-shaped tower. It is a long tower with its rounded end turned outwards, 16.4 metres long and 10.4 metres wide, with walls 2.2 metres thick. No doorway has been found at ground level, and the way in may have been higher up, perhaps by an outside stair, as at the Welsh Tower at Ewloe.[[cite:cb18-gat-carn]]",
        "In the middle of the rock stands a square keep, about 10 metres each way. Some writers think it is the oldest part of the castle, with the rest built round it later.[[cite:cb18-gat-carn]] At the north-eastern end was a round tower about 12 metres across, with walls 2.4 metres thick, built between great outcrops of rock.[[cite:cb18-gat-carn]]",
        "The clearance found two buildings no one had seen before: a short D-shaped tower, about 9.5 by 8 metres, whose rounded end juts out beyond the curtain wall, and a small rectangular building beside it. Their walls still stand up to a metre high under the rubble.[[cite:cb18-gat-carn]] A curtain wall about 2 metres thick ran round the edge of the crag and joined the towers together into one small ward.[[cite:cb18-gat-carn]]",
        "## Lime Carried Over the Mountains",
        "To build in stone, the masons needed lime for their mortar, and Penllyn has no limestone of its own. Lhuyd noticed in the 1690s that the mortar was ‘mixt with cockle-shells’, which must have been carried about 14 miles over land.[[cite:cb18-rc-carn]] The Trust found the same: shells from the coast, and pieces of limestone from Hafod y Calch near Corwen, each at least about 14 miles away.[[cite:cb18-gat-carn]]",
        "Because lime was so hard to get, the mortar was weak, and over the centuries rain washed the lime out of it. That, rather than men taking the stone away, is why the castle fell into so thorough a ruin. Little stone was ever robbed from it.[[cite:cb18-gat-carn]]",
        "The mortar also holds a clue to the castle’s story. There are no shells in the mortar of the great D-shaped tower, though they are common elsewhere in the castle. The lime came from another source, and the tower may belong to a different, perhaps later, stage of building.[[cite:cb18-gat-carn]] Carndochan may have grown over time, under more than one prince.",
        "## Llywelyn ap Gruffudd and Penllyn",
        "Penllyn stayed with the house of Gwynedd. When his grandsons Owain and Llywelyn ap Gruffudd shared Gwynedd after 1246, it was Llywelyn who had Penllyn: a charter he gave to Basingwerk Abbey on 8 April 1247 proves it.[[cite:cb18-lloyd-1247]]",
        "Penllyn mattered to the Prince of Wales. In 1274, when a plot against him came to light, his brother Dafydd was to be questioned further at Llanfor in Penllyn, close to Bala.[[cite:cb18-lloyd-llanfor]] Carndochan, whose towers are like the towers of both Llywelyns, may well have been strengthened in these years.[[cite:cb18-eryri-carn,cb18-gat-carn]]",
        "After the fall of the princes, Edward I travelled through the country in 1283 and 1284, and he may have come by the castle. But the records are silent about it.[[cite:cb18-eryri-carn]] Nor does Carndochan appear in the later grants of the township of Pennant Lliw, in which it stands, made between about 1310 and 1328.[[cite:cb18-rc-carn]] Its work as a castle of the princes seems to have ended with them.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd",
        "## What the Antiquaries Saw",
        "The first written mention of the name is in a deed of 12 October 1522. Three sisters divided their father’s land, and one of them was to have ‘the stone house, late her father’s, situate beside the place called Kastell Karn Doghen’.[[cite:cb18-rc-carn]]",
        "In the 17th century the antiquary Robert Vaughan, who died in 1666, wrote that ‘on a high craggy rock are seen the walls of an old castle called Castell Corn Dochan’.[[cite:cb18-rc-carn]] At the end of that century Edward Lhuyd described it for Bishop Gibson’s edition of Camden. He saw ‘the ruins of a wall, and within that of three turrets, a square, a round, and an oval one, which is the largest’.[[cite:cb18-rc-carn]] Those three turrets are the square keep, the round tower and the great D-shaped tower, which in his day must still have stood above the curtain wall.[[cite:cb18-gat-carn]]",
        "Thomas Pennant, on his tours, thought it might have been the castle of Rhirid Flaidd, lord of Penllyn, whose arms are carved on the effigy of an armed warrior in Llanuwchllyn church.[[cite:cb18-lewis-llanuwch]] Richard Fenton climbed to it in 1804 and found it hard to reach, with a deep hollow where the round tower had been.[[cite:cb18-rc-carn]]",
        "Not everyone came only to look. A letter in Y Gwyliedydd in 1828 told how, about fifty years before, an old man hoping for hidden treasure had dug through the ruins to the floor. He found no treasure, only human bones and burnt wood, and people took it that the castle had been burned. In about 1872 more digging turned up charcoal, blackened soil, animal bones and pieces of lead.[[cite:cb18-rc-carn]] These treasure hunts did harm: they undermined the walls of the D-shaped tower, and the hole they made is already to be seen in a photograph of 1921.[[cite:cb18-gat-carn]]",
        "## Doubt, and New Evidence",
        "When the Royal Commission described the castle in 1921, it was puzzled. It searched the royal records and found nothing about the castle before the 1500s, and it saw no reason to date any of the stonework before 1282. It guessed that the walls were much later.[[cite:cb18-rc-carn]]",
        "The work of 2014 turned the story round. The Trust showed that the towers belong with the castles of the princes, and that good masonry, laid with mortar and with a fine face, lies hidden under the rubble.[[cite:cb18-gat-carn]] One older book had called Carndochan ‘a neglected ruin at a particularly inaccessible site’, so far gone that any dig might be of little value. The Trust found the opposite: a site that ‘retains well-preserved masonry beneath the rubble and has the potential to produce hard dating evidence’.[[cite:cb18-gat-carn]]",
        "## A Castle for Ruling",
        "Carndochan was never a vast fortress. The heaps of fallen stone suggest that its towers and walls were not very high, and its ditch was more a mark of the boundary than a great obstacle. It shares many ways of building with Castell y Bere, but on a smaller scale.[[cite:cb18-gat-carn]]",
        "That fits what historians now say about the castles of the Welsh princes. They were not built only to stand sieges from outside enemies. They were centres of government in the princes’ own lands, places where the prince’s officers lived and ruled, and signs of his standing among his own people. Some were also used to hold important prisoners.[[cite:cb18-gat-carn]] Carndochan, the prince’s stone house over the lake country, did exactly that work for Penllyn.",
        "## Caer Gai and Llanuwchllyn",
        "The castle belongs to a parish full of history. Across the Lliw stands Caer Gai, the Roman fort. Lewis wrote that ‘the Welsh attribute the origin of this fortress to Cai Hîr, foster-brother of King Arthur’, and the poet Spenser made it the place where the young Arthur was brought up.[[cite:cb18-lewis-llanuwch]] In the 17th century Caer Gai was the home of Rowland Vaughan, who put devotional books into Cymraeg, and his house was burned in 1645 in the Civil War.[[cite:cb18-lewis-llanuwch]]",
        "-> person-cai.html | Cai, Arthur’s foster-brother",
        "-> person-arthur.html | King Arthur",
        "Llanuwchllyn itself lies near the head of Llyn Tegid, five miles from Bala, with the Aran mountains above and the pass of Bwlch y Groes beyond.[[cite:cb18-lewis-llanuwch]] Its church is dedicated to Saint Deiniol.[[cite:cb18-lewis-llanuwch]]",
        "-> town-llanuwchllyn.html | Llanuwchllyn",
        "-> person-om-edwards.html | O. M. Edwards of Llanuwchllyn",
        "## Saving the Walls",
        "The work of 2014 was also a rescue. It was part of a project paid for by Cadw to look after high-status medieval sites, and the Eryri National Park paid for the repairs.[[cite:cb18-gat-carn]] Two places in the great D-shaped tower were wearing away, where old treasure digs had left the wall without its facing. The team cleared the loose stone, recorded the masonry, and packed the stone back into the hole as a deep buttress, so that it holds up the old core of the wall.[[cite:cb18-gat-carn]]",
        "Even the plants play a part in the castle’s decay. A small fern, the maidenhair spleenwort, which loves lime, grows in the joints and eats away the mortar along with the rain.[[cite:cb18-gat-carn]] The Trust found the rest of the site fairly stable, and it judged that the buried walls are strong enough to be shown to visitors one day, if they are looked after.[[cite:cb18-gat-carn]]",
        "## Visiting Carndochan",
        "The castle stands on open access land, about two miles from Llanuwchllyn, and the climb to it gives wide views over the Bala country.[[cite:cb18-eryri-carn,cb18-gat-carn]] It is a scheduled monument, protected by law.[[cite:cb18-gat-carn]] The walls are fragile. The Trust warns that more visitors could wear them away, and that teaching people how precious the site is helps to keep it safe, so that the castle of the princes can keep its secrets until the next dig reads them.[[cite:cb18-gat-carn]]",
        "## More to Read",
        "-> place-ybere.html | Castell y Bere",
        "-> place-dinasbran.html | Castell Dinas Brân",
        "-> place-chirk.html | Chirk, and Crogen where Elise ap Madog was given his keep",
        "-> story-llywelyn-and-the-conquest.html | Llywelyn and the conquest",
    ],
    cy=[
        "Yn uchel ar graig uwchben afon fechan Lliw, ddwy filltir o Lanuwchllyn a phen de-orllewinol Llyn Tegid, saif muriau drylliedig Castell Carndochan. O’r gwaelod mae’n edrych fel tomen o gerrig llwyd ar y gorwel. Ond dan y rwbel mae tyrau castell carreg gan dywysogion Cymru, a godwyd, yn ôl y gred, gan Lywelyn ap Iorwerth, Llywelyn Fawr, i ddal gwlad y llyn, Penllyn, i Wynedd.[[cite:cb18-eryri-carn,cb18-gat-carn]] Prin yw’r cestyll yng Nghymru sydd wedi cadw eu cyfrinachau cystal. Nid yw’r un cronicl yn ei enwi a dim un cofnod brenhinol yn sôn amdano. Rhaid darllen ei hanes yn y graig, yn siâp ei dyrau, ac yn yr hyn a welodd yr hynafiaethwyr dros dri chan mlynedd.",
        "|| Saif | Ar grib greigiog uwchben dyffryn Lliw, tua dwy filltir o Lanuwchllyn, ger y Bala[[cite:cb18-eryri-carn,cb18-gat-carn]]",
        "|| Codwyd | Yn y 13eg ganrif, gan Lywelyn ap Iorwerth yn ôl pob tebyg; gwaith Llywelyn ap Gruffudd hefyd efallai[[cite:cb18-eryri-carn,cb18-gat-carn]]",
        "|| Tyrau | Tŵr hir ar ffurf D, gorthwr sgwâr, tŵr crwn a thŵr bach ar ffurf D[[cite:cb18-gat-carn]]",
        "|| Diogelwyd | Heneb gofrestredig ME049[[cite:cb18-gat-carn]]",
        "## Craig Uwchben Lliw",
        "Saif y castell ar ben cefnen o’r bryn a elwir Moel y Graig. Mae’r gefnen yn ymwthio dros lawr gwastad y dyffryn ac yn gorffen mewn bwlyn o graig, ychydig droedfeddi’n uwch na’r gyfrwy sy’n ei chysylltu â’r bryn y tu ôl. Y gyfrwy honno yw’r unig ffordd i mewn.[[cite:cb18-rc-carn]] Ar ei thraws torrodd yr adeiladwyr ffos yn y graig. Gwnâi’r ffos ddwy swydd ar unwaith: rhwystrai’r ffordd haws o’r de-orllewin, a rhoddai i’r seiri maen y garreg yr oedd ei hangen ar gyfer y muriau.[[cite:cb18-gat-carn]]",
        "Ar yr ochrau eraill mae’r graig yn disgyn yn serth. Mae’r safle’n edrych dros Liw a thros wlad y Bala, a gwyliai ffordd i mewn i Wynedd.[[cite:cb18-eryri-carn,cb18-gat-carn]] Dros yr afon, ar ochr ogleddol Lliw, mae Caer Gai, lle’r oedd y Rhufeiniaid wedi codi caer fwy na mil o flynyddoedd ynghynt.[[cite:cb18-lewis-llanuwch]] Mae’r gair carn yn yr enw Carndochan, sef twr o gerrig. Yn ôl hen ddywediad a gofnododd Edward Lhuyd, ‘Gwr medhant hwy oed Kerndochan’, a thybiai’r Comisiwn Brenhinol y gallai carnedd fod wedi coroni’r graig unwaith.[[cite:cb18-rc-carn]] Cafwyd glain gwydr addurnedig o’r Oes Haearn ar y bryn, arwydd bod pobl wedi amddiffyn y graig hon ymhell cyn dyfod y tywysogion.[[cite:cb18-eryri-carn]]",
        "-> place-caer-gai.html | Caer Gai, y gaer Rufeinig dros yr afon",
        "## Penllyn, Gwlad y Llyn",
        "Hen gantref o amgylch Llyn Tegid oedd Penllyn, ymhell o galon Gwynedd. Am ganrifoedd bu tywysogion Gwynedd a Phowys yn ymryson amdano.[[cite:cb18-eryri-carn]] Ar ddechrau’r 13eg ganrif fe’i daliai Elise ap Madog, tywysog o dŷ Powys.[[cite:cb18-lloyd-penllyn]]",
        "Yn Awst 1202 cododd Llywelyn ap Iorwerth fyddin yn erbyn Gwenwynwyn o Bowys a galw tywysogion eraill y gogledd i’w ochr. Daeth pob un ond Elise. Cyn i’r ddau dywysog mawr gwrdd mewn brwydr, gwnaeth y clerigwyr heddwch rhyngddynt.[[cite:cb18-brut-1202,cb18-lloyd-penllyn]] Yna trodd Llywelyn at Benllyn. Fe’i cymerodd oddi ar Elise, gyda’i gastell yn y Bala, a gadael iddo at ei gynhaliaeth ddim ond castell Crogen a saith tref fechan. ‘Ac felly,’ medd y cronicl, ‘wedi goresgyn castell y Bala, dychwelodd Llywelyn yn llawen.’[[cite:cb18-brut-1202,cb18-lloyd-penllyn,cb01-mahler-early]]",
        "O hynny ymlaen roedd Penllyn yn eiddo i Wynedd, a rhoddai i Lywelyn droedle cadarn ar y ffordd tua Phowys.[[cite:cb18-lloyd-penllyn]]",
        "-> person-llywelyn-fawr.html | Llywelyn ap Iorwerth, Llywelyn Fawr",
        "-> person-gwenwynwyn.html | Gwenwynwyn, tywysog Powys",
        "-> place-ybala.html | Y Bala a thomen ei chastell",
        "## Castell y Tywysogion",
        "Nid oes siarter na chronicl yn dweud pwy a gododd Garndochan, na pha bryd. Y castell ei hun yw’r arweinydd gorau.[[cite:cb18-gat-carn]] Mae gan ei dyrau’r cynllun hir ar ffurf D sy’n nodi cestyll tywysogion Gwynedd. Mae’r un math o dŵr yng Nghastell y Bere, a ddechreuodd Llywelyn tua 1221, ac yn Ewloe.[[cite:cb18-gat-carn,yb-cadw-more]] Wrth ddisgrifio’r tŵr deheuol yng Nghastell y Bere, mae Cadw yn ei gymharu o ran maint â’r tyrau yn Ewloe a Charndochan, lle’r oedd tyrau o’r ffurf hon yn orthwr.[[cite:yb-cadw-more]]",
        "Felly mae Parc Cenedlaethol Eryri o’r farn mai Llywelyn Fawr a gododd y castell yn y 13eg ganrif. Mae adfeilion ei dyrau’n nodweddiadol o gestyll Llywelyn a’i ŵyr, Llywelyn ap Gruffudd.[[cite:cb18-eryri-carn]] Geilw Ymddiriedolaeth Archaeolegol Gwynedd ef yn ‘gastell bychan ei fri gan dywysogion Cymru’, a godwyd gan y naill Lywelyn neu’r llall.[[cite:cb18-gat-carn]]",
        "-> place-ybere.html | Castell y Bere, castell Llywelyn yn nyffryn Dysynni",
        "-> place-ewloe.html | Castell Ewloe, a’i Dŵr Cymreig ar ffurf D",
        "## Pedwar Tŵr ar Graig Gul",
        "Yn 2014 gwnaeth yr Ymddiriedolaeth gynllun newydd o’r safle a model 3D o lawer o ffotograffau, a chlirio cerrig a syrthiodd o bum llecyn bach.[[cite:cb18-gat-carn]] Dengys eu gwaith gastell bach ond wedi’i gynllunio’n dda.",
        "Yn y pen de-orllewinol, yn wynebu’r ffos, saif y tŵr mawr ar ffurf D. Tŵr hir ydyw a’i ben crwn tuag allan, 16.4 metr o hyd a 10.4 metr o led, â muriau 2.2 metr o drwch. Ni chafwyd drws ar lefel y llawr, a gallai’r fynedfa fod yn uwch, efallai trwy risiau allanol, fel yn y Tŵr Cymreig yn Ewloe.[[cite:cb18-gat-carn]]",
        "Yng nghanol y graig saif gorthwr sgwâr, tua 10 metr bob ffordd. Cred rhai awduron mai hwn yw rhan hynaf y castell, a bod y gweddill wedi’i godi o’i gwmpas wedyn.[[cite:cb18-gat-carn]] Yn y pen gogledd-ddwyreiniol roedd tŵr crwn tua 12 metr ar draws, â muriau 2.4 metr o drwch, wedi’i godi rhwng brigiadau mawr o graig.[[cite:cb18-gat-carn]]",
        "Cafodd y clirio ddau adeilad na welsai neb o’r blaen: tŵr byr ar ffurf D, tua 9.5 wrth 8 metr, y mae ei ben crwn yn ymwthio y tu hwnt i’r llenfur, ac adeilad petryal bach wrth ei ochr. Mae eu muriau’n dal i sefyll hyd at fetr o uchder dan y rwbel.[[cite:cb18-gat-carn]] Rhedai llenfur tua 2 fetr o drwch o amgylch ymyl y graig gan gysylltu’r tyrau yn un beili bach.[[cite:cb18-gat-carn]]",
        "## Calch a Gludwyd Dros y Mynyddoedd",
        "I godi mewn carreg, roedd ar y seiri angen calch i’w morter, ac nid oes calchfaen ym Mhenllyn. Sylwodd Lhuyd yn y 1690au fod y morter ‘wedi’i gymysgu â chregyn cocos’, y mae’n rhaid eu bod wedi’u cludo tua 14 milltir dros y tir.[[cite:cb18-rc-carn]] Cafodd yr Ymddiriedolaeth yr un peth: cregyn o’r arfordir, a darnau o galchfaen o Hafod y Calch ger Corwen, y naill a’r llall o leiaf tua 14 milltir i ffwrdd.[[cite:cb18-gat-carn]]",
        "Gan fod calch mor anodd ei gael, roedd y morter yn wan, a thros y canrifoedd golchodd y glaw y calch ohono. Hynny, yn hytrach na dynion yn cario’r garreg i ffwrdd, yw’r rheswm i’r castell fynd yn adfail mor llwyr. Ychydig iawn o gerrig a ddygwyd ohono erioed.[[cite:cb18-gat-carn]]",
        "Mae’r morter hefyd yn cynnig cliw i hanes y castell. Nid oes cregyn ym morter y tŵr mawr ar ffurf D, er eu bod yn gyffredin mewn rhannau eraill o’r castell. O le arall y daeth y calch, a gall y tŵr berthyn i gyfnod adeiladu gwahanol, diweddarach efallai.[[cite:cb18-gat-carn]] Efallai i Garndochan dyfu dros amser, dan fwy nag un tywysog.",
        "## Llywelyn ap Gruffudd a Phenllyn",
        "Arhosodd Penllyn gyda thŷ Gwynedd. Pan rannodd ei wyrion Owain a Llywelyn ap Gruffudd Wynedd wedi 1246, Llywelyn a gafodd Benllyn: mae siarter a roddodd i Abaty Dinas Basing ar 8 Ebrill 1247 yn profi hynny.[[cite:cb18-lloyd-1247]]",
        "Roedd Penllyn yn bwysig i Dywysog Cymru. Yn 1274, pan ddaeth cynllwyn yn ei erbyn i’r golwg, roedd ei frawd Dafydd i’w holi ymhellach yn Llanfor ym Mhenllyn, yn ymyl y Bala.[[cite:cb18-lloyd-llanfor]] Gallai Carndochan, y mae ei dyrau’n debyg i dyrau’r ddau Lywelyn, fod wedi’i gryfhau yn y blynyddoedd hyn.[[cite:cb18-eryri-carn,cb18-gat-carn]]",
        "Wedi cwymp y tywysogion, teithiodd Edward I trwy’r wlad yn 1283 a 1284, a gallai fod wedi dod heibio i’r castell. Ond mae’r cofnodion yn dawel amdano.[[cite:cb18-eryri-carn]] Nid yw Carndochan i’w weld chwaith yng ngrantiau diweddarach trefgordd Pennant Lliw, lle saif, a wnaed rhwng tua 1310 a 1328.[[cite:cb18-rc-carn]] Mae’n debyg i’w waith fel castell y tywysogion ddod i ben gyda hwy.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd",
        "## Yr Hyn a Welodd yr Hynafiaethwyr",
        "Mae’r sôn ysgrifenedig cyntaf am yr enw mewn gweithred ddyddiedig 12 Hydref 1522. Rhannodd tair chwaer dir eu tad, ac roedd un ohonynt i gael ‘y tŷ carreg, eiddo ei thad gynt, wrth y lle a elwir Kastell Karn Doghen’.[[cite:cb18-rc-carn]]",
        "Yn yr 17eg ganrif ysgrifennodd yr hynafiaethydd Robert Vaughan, a fu farw yn 1666, fod ‘ar graig uchel greigiog furiau hen gastell a elwir Castell Corn Dochan’ i’w gweld.[[cite:cb18-rc-carn]] Ar ddiwedd y ganrif honno disgrifiodd Edward Lhuyd ef ar gyfer argraffiad yr Esgob Gibson o Gamden. Gwelodd ‘adfeilion mur, ac o’i fewn dri thŵr, un sgwâr, un crwn ac un hirgrwn, sef y mwyaf’.[[cite:cb18-rc-carn]] Y tri thŵr hynny yw’r gorthwr sgwâr, y tŵr crwn a’r tŵr mawr ar ffurf D, a oedd yn ei ddydd ef yn dal i godi uwchben y llenfur, mae’n rhaid.[[cite:cb18-gat-carn]]",
        "Tybiai Thomas Pennant, ar ei deithiau, mai castell Rhirid Flaidd, arglwydd Penllyn, ydoedd efallai, y mae ei arfau wedi’u cerfio ar ddelw rhyfelwr arfog yn eglwys Llanuwchllyn.[[cite:cb18-lewis-llanuwch]] Dringodd Richard Fenton ato yn 1804 a’i gael yn anodd ei gyrraedd, gyda phant dwfn lle bu’r tŵr crwn.[[cite:cb18-rc-carn]]",
        "Nid i edrych yn unig y daeth pawb. Adroddodd llythyr yn Y Gwyliedydd yn 1828 sut yr oedd hen ŵr, tua hanner can mlynedd ynghynt, yn gobeithio cael trysor cudd ac wedi cloddio trwy’r adfeilion i’r llawr. Ni chafodd drysor, dim ond esgyrn dynol a phren llosg, a chasglodd pobl fod y castell wedi’i losgi. Tua 1872 cafwyd golosg, pridd du, esgyrn anifeiliaid a darnau o blwm wrth gloddio eto.[[cite:cb18-rc-carn]] Gwnaeth yr helfeydd trysor hyn niwed: tanseiliasant furiau’r tŵr D, ac mae’r twll a wnaethant i’w weld eisoes mewn ffotograff o 1921.[[cite:cb18-gat-carn]]",
        "## Amheuaeth, a Thystiolaeth Newydd",
        "Pan ddisgrifiodd y Comisiwn Brenhinol y castell yn 1921, roedd mewn penbleth. Chwiliodd y cofnodion brenhinol a chael dim am y castell cyn y 1500au, ac ni welai reswm dros ddyddio dim o’r gwaith maen cyn 1282. Tybiai fod y muriau’n llawer diweddarach.[[cite:cb18-rc-carn]]",
        "Trodd gwaith 2014 yr hanes ar ei ben. Dangosodd yr Ymddiriedolaeth fod y tyrau’n perthyn i gestyll y tywysogion, a bod gwaith maen da, wedi’i osod â morter a chanddo wyneb glân, yn guddiedig dan y rwbel.[[cite:cb18-gat-carn]] Roedd un llyfr hŷn wedi galw Carndochan yn ‘adfail esgeulus ar safle arbennig o anhygyrch’, mor bell wedi mynd fel na fyddai fawr o werth mewn cloddio. Cafodd yr Ymddiriedolaeth y gwrthwyneb: safle sy’n ‘cadw gwaith maen mewn cyflwr da dan y rwbel ac a all roi tystiolaeth ddyddio gadarn’.[[cite:cb18-gat-carn]]",
        "## Castell i Lywodraethu",
        "Nid caer anferth oedd Carndochan erioed. Mae’r tomenni o gerrig a syrthiodd yn awgrymu nad oedd ei dyrau a’i furiau’n uchel iawn, a nod ffin oedd ei ffos yn fwy na rhwystr mawr. Mae ganddo lawer o ffyrdd o adeiladu sy’n gyffredin â Chastell y Bere, ond ar raddfa lai.[[cite:cb18-gat-carn]]",
        "Mae hynny’n cyd-fynd â’r hyn a ddywed haneswyr heddiw am gestyll tywysogion Cymru. Nid i ddal gwarchaeau gan elynion o’r tu allan yn unig y’u codwyd. Canolfannau llywodraeth yn nhiroedd y tywysogion eu hunain oeddynt, lle trigai ac y llywodraethai swyddogion y tywysog, ac arwyddion o’i statws ymhlith ei bobl ei hun. Defnyddid rhai hefyd i gadw carcharorion pwysig.[[cite:cb18-gat-carn]] Gwnâi Carndochan, tŷ carreg y tywysog uwchben gwlad y llyn, yr union waith hwnnw i Benllyn.",
        "## Caer Gai a Llanuwchllyn",
        "Mae’r castell mewn plwyf llawn hanes. Dros Liw saif Caer Gai, y gaer Rufeinig. Ysgrifennodd Lewis fod ‘y Cymry’n priodoli tarddiad y gaer hon i Gai Hir, brawd maeth y Brenin Arthur’, a gwnaeth y bardd Spenser hi’n fan lle magwyd Arthur ifanc.[[cite:cb18-lewis-llanuwch]] Yn yr 17eg ganrif Caer Gai oedd cartref Rowland Vaughan, a droes lyfrau defosiwn i’r Gymraeg, a llosgwyd ei dŷ yn 1645 yn y Rhyfel Cartref.[[cite:cb18-lewis-llanuwch]]",
        "-> person-cai.html | Cai, brawd maeth Arthur",
        "-> person-arthur.html | Y Brenin Arthur",
        "Saif Llanuwchllyn ei hun ger pen Llyn Tegid, bum milltir o’r Bala, a’r Aran uwchben a Bwlch y Groes y tu hwnt.[[cite:cb18-lewis-llanuwch]] Mae ei heglwys wedi’i chysegru i Sant Deiniol.[[cite:cb18-lewis-llanuwch]]",
        "-> town-llanuwchllyn.html | Llanuwchllyn",
        "-> person-om-edwards.html | O. M. Edwards o Lanuwchllyn",
        "## Achub y Muriau",
        "Roedd gwaith 2014 hefyd yn achubiaeth. Roedd yn rhan o brosiect a dalwyd gan Cadw i ofalu am safleoedd canoloesol o statws uchel, a thalodd Parc Cenedlaethol Eryri am y trwsio.[[cite:cb18-gat-carn]] Roedd dau fan yn y tŵr mawr ar ffurf D yn treulio, lle’r oedd hen gloddio am drysor wedi gadael y mur heb ei wyneb. Cliriodd y tîm y cerrig rhydd, cofnodi’r gwaith maen, a phacio’r cerrig yn ôl i’r twll yn fwtres dwfn, fel ei fod yn dal hen graidd y mur i fyny.[[cite:cb18-gat-carn]]",
        "Mae hyd yn oed y planhigion yn chwarae rhan yn nirywiad y castell. Mae rhedynen fach, duegredynen gwallt y forwyn, sy’n caru calch, yn tyfu yn yr uniadau ac yn bwyta’r morter ynghyd â’r glaw.[[cite:cb18-gat-carn]] Cafodd yr Ymddiriedolaeth weddill y safle’n weddol sefydlog, a barnodd fod y muriau claddedig yn ddigon cryf i’w dangos i ymwelwyr ryw ddydd, os gofelir amdanynt.[[cite:cb18-gat-carn]]",
        "## Ymweld â Charndochan",
        "Saif y castell ar dir mynediad agored, tua dwy filltir o Lanuwchllyn, ac mae’r dringo ato’n rhoi golygfeydd eang dros wlad y Bala.[[cite:cb18-eryri-carn,cb18-gat-carn]] Mae’n heneb gofrestredig, wedi’i diogelu gan y gyfraith.[[cite:cb18-gat-carn]] Mae’r muriau’n fregus. Rhybuddia’r Ymddiriedolaeth y gallai rhagor o ymwelwyr eu treulio, a bod dysgu pobl mor werthfawr yw’r safle’n helpu i’w gadw’n ddiogel, er mwyn i gastell y tywysogion gadw ei gyfrinachau nes i’r cloddio nesaf eu darllen.[[cite:cb18-gat-carn]]",
        "## Rhagor i’w Ddarllen",
        "-> place-ybere.html | Castell y Bere",
        "-> place-dinasbran.html | Castell Dinas Brân",
        "-> place-chirk.html | Y Waun, a Chrogen lle cafodd Elise ap Madog ei gynhaliaeth",
        "-> story-llywelyn-and-the-conquest.html | Llywelyn a’r goncwest",
    ])


LONG["castell-dinas-talgarth"] = dict(
    en=[
        "South of Talgarth, where the Black Mountains open a road between the Wye and the Usk, a steep hill rises at the head of the Rhiangoll valley. On its summit lie the broken walls of Castell Dinas. Samuel Lewis called it ‘once a place of great strength’, set on the top of a conical hill and ‘commanding the mountain pass to Crickhowel, and the eastern parts of the Vale of Usk’.[[cite:cb18-lewis-talgarth]] For two hundred years it was the head of its own lordship, passed from lord to lord in the March of Wales. Princes fought over it, a chronicle tells of it razed in 1233, and in the war of Owain Glyndŵr the people of the district burned it.[[cite:cb18-brut-1233,cb18-jones-glyndwr]]",
        "|| Stands | On a hilltop at the head of the Rhiangoll valley, south of Talgarth[[cite:cb18-lewis-talgarth,cb18-clark-dinas]]",
        "|| Guarded | The pass from Abergavenny and Crickhowell to Talgarth and the Wye[[cite:cb18-clark-dinas,cb18-jones-name]]",
        "|| Lordship | Dinas, one of three lesser lordships of Talgarth, with Blaenllyfni a third of the barony of Brecknock[[cite:cb18-lewis-talgarth,cb18-lloyd-1262]]",
        "|| In the chronicle | Bwlch y Dinas, razed in 1233[[cite:cb18-brut-1233]]",
        "## A Fortress on the Pass",
        "The name tells the story. Dinas means a fortress, and the word appears several times in the old county of Brecknock. South of Talgarth was the manor of Dinas, which probably took its name from the castle ‘perched on a lofty ridge, commanding the pass from Crickhowell to the north’.[[cite:cb18-jones-name]] The Welsh chronicle calls the place Bwlch y Dinas, the pass of the fortress.[[cite:cb18-brut-1233]]",
        "G. T. Clark, the great Victorian student of castles, explained why the place mattered. The little river Rhiangoll rises in Cwm Catwg in the Black Mountains and runs south to join the Usk about three miles above Crickhowell. Near its head, where the valley lies open to the north-west, it was guarded by the hill castle of Dinas, and lower down by Tretower.[[cite:cb18-clark-dinas]] Together with Blaenllyfni, Abergavenny, Tretower and Crickhowell, Dinas made a chain of castles across the passes between the Usk and the Wye.[[cite:cb18-clark-dinas]]",
        "Clark also noticed the castle’s shape. Dinas, he wrote, is ‘a hill castle now in ruins, in form much resembling Morlais in Glamorgan’.[[cite:cb18-clark-dinas]] Like Morlais above Merthyr, it was raised high on a hilltop rather than beside a river or a town.",
        "The lords of the March meant these castles to hold the passes. Between the lords’ castles of Blaenllyfni, Dinas and Abergavenny and the smaller posts at Tretower and Crickhowell, Clark wrote, the Cymry of Brecknock and Radnor could be checked as they came through the hills, and cut off as they went home.[[cite:cb18-clark-dinas]] That they still came, again and again, is the story of Dinas.",
        "-> place-tretower.html | Tretower, lower down the Rhiangoll",
        "-> place-morlais-castle.html | Morlais Castle, the castle Clark compared with Dinas",
        "## Talgarth, the Old Royal Centre",
        "Below the castle lies Talgarth, which J. E. Lloyd called ‘the ancient capital of Brycheiniog’, the Welsh kingdom that became Brecknock.[[cite:cb18-lloyd-talgarth]] When Bernard of Neufmarché conquered Brycheiniog at the end of the 11th century, he kept Talgarth, the old capital, in his own hands.[[cite:cb18-lloyd-talgarth]]",
        "In later centuries the parish of Talgarth was very large, and it held three lesser lordships of the March: English Talgarth, Welsh Talgarth and Dinas.[[cite:cb18-lewis-talgarth]] The lordship of Dinas was important enough that, Lewis wrote, it made its holder a baron of parliament.[[cite:cb18-lewis-talgarth]] Talgarth itself was a borough and a market town in those days, with many fairs granted to it, though by Lewis’s time only the fairs were left.[[cite:cb18-lewis-talgarth]]",
        "Half a mile from the village of Talgarth lies an earthwork called Pendre, a long curving bank about two hundred yards long. Lewis thought it might have been an outpost of Dinas, which lies two miles behind it.[[cite:cb18-lewis-talgarth]]",
        "-> town-talgarth.html | Talgarth, the old royal centre of Brycheiniog",
        "## Older Than the Castle?",
        "Some old writers believed the hill was a fortress long before the Normans. Camden thought that the Britons had held it first. He even wondered whether it was Brecenanmere, the stronghold that Æthelflæd, Lady of the Mercians, took early in the 10th century, carrying off the queen of Brycheiniog and many of her attendants.[[cite:cb18-lewis-talgarth,cb18-jones-name]]",
        "Theophilus Jones, the historian of Brecknockshire, would have none of it. Castell Dinas, he pointed out, is not near Llangorse Lake at all, but some distance away, with a range of mountains between. And in those days this part of the county was held by the line of Rhain, not by the king whose queen was taken.[[cite:cb18-jones-name]] Most writers, Lewis said, held that a lord of the March built the castle.[[cite:cb18-lewis-talgarth]] What the old writers agreed on was that the site was a natural fortress, and the name Dinas itself speaks of a strong place.[[cite:cb18-jones-name]]",
        "## The Lords of Blaenllyfni and Dinas",
        "The lordship of Brecknock passed from Bernard to the family of Breos. When King John broke William de Breos in 1210 and 1211, he gave a third part of the lordship of Brecknock to his close companion Peter fitz Herbert, with the castle of Blaenllyfni.[[cite:cb18-lloyd-talgarth]] With it went the lordship of Talgarth, ‘including the honour and castle of Dinas’.[[cite:cb18-jones-lords]] From then on, Dinas and Blaenllyfni went together, the two castles of one lordship.[[cite:cb18-jones-lords,cb18-lloyd-1262]]",
        "The Breos family did not give up. In 1215, when the barons rose against King John, Bishop Giles de Breos joined forces with the Cymry and won back Brecon, Hay, Radnor, Builth and Blaenllyfni for his family.[[cite:cb18-lloyd-elfael]] His brother Reginald sealed the alliance by marrying Llywelyn’s daughter, ‘the dark-eyed Gwladus’.[[cite:cb18-lloyd-elfael]] For a time Reginald turned Peter fitz Herbert out of the lordship. But Peter later won a lawful title to it by marrying Isabel de Breos, the widow of Dafydd, son of Llywelyn the Great.[[cite:cb18-jones-lords]] So the lords of Dinas were tied by marriage to the royal house of Gwynedd.",
        "Peter fitz Herbert died in 1235. His son Herbert gave the monks of Brecon the right to fish in Llangorse Lake three days a week, and every day in Lent, with one boat, and five marks a year for the tithes of his castle of Blaenllyfni.[[cite:cb18-jones-lords]] Herbert died without children, and the king took the manors of Blaenllyfni and Dinas and gave them to Walerand de Teys.[[cite:cb18-jones-lords]] Later the lordship came back to Herbert’s brother, Reginald fitz Peter.[[cite:cb18-lloyd-1262]]",
        "-> person-gwladus-ddu.html | Gwladus Ddu, daughter of Llywelyn",
        "-> place-brecon-castle.html | Brecon Castle, the head of the lordship of Brecknock",
        "## 1233: Bwlch y Dinas Razed",
        "In 1233 a great quarrel broke out between Henry III and Richard Marshal, Earl of Pembroke. The earl made a treaty with Llywelyn ap Iorwerth and the Welsh princes.[[cite:cb18-brut-1233]] When Richard retook Usk and his friends in Glamorgan stormed Cardiff Castle, Llywelyn ranged himself on their side, and war swept along the valleys of the Usk and the Wye.[[cite:cb18-lloyd-1233]]",
        "The chronicle tells what happened next. Richard and Owain ap Gruffudd, grandson of the Lord Rhys, gathered a vast army, and they soon took the towns and castles of Cardiff, Abergavenny, Pencelli, Blaen Llyfni and Bwlch y Dinas, and razed them to the ground.[[cite:cb18-brut-1233]] Meanwhile Llywelyn himself laid siege to Brecon for a month, burned the town, and in January 1234 he and the earl ravaged the border far and wide.[[cite:cb18-lloyd-1233]]",
        "-> person-llywelyn-fawr.html | Llywelyn ap Iorwerth, Llywelyn the Great",
        "It was a bold campaign. The earl drove the king himself to retreat from Grosmont, after raiding the royal camp at dawn on 11 November, and on 26 December he beat John of Monmouth in a pitched battle near that town.[[cite:cb18-lloyd-1233]] The fall of the castles on the Black Mountain passes, Dinas among them, was part of a war in which the princes of Wales and a great earl of the March stood together against the Crown.[[cite:cb18-brut-1233,cb18-lloyd-1233]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, grandfather of Owain ap Gruffudd",
        "## Llywelyn ap Gruffudd in Brecknock",
        "A generation later another prince of Gwynedd came. At the end of 1262 Llywelyn ap Gruffudd took the castles of Maelienydd, and then he pushed on into Brecknock. Soon he had the whole lordship at his feet, and his banner flew even in Ystrad Yw, the valley below Dinas, until his border was only a few miles from Abergavenny.[[cite:cb18-lloyd-1262]]",
        "A letter written early in 1263 by Peter of Montfort names the lords of the district who faced him. Reginald fitz Peter was lord of Dinas and Blaenllyfni, Roger Pichard was lord of Ystrad Yw with his castle at Tretower.[[cite:cb18-lloyd-1262]] In the war of Simon de Montfort that followed, Llywelyn and the barons acted together, and for a time Blaenllyfni and Dinas fell into the hands of Peter de Montfort.[[cite:cb18-jones-lords]]",
        "Llywelyn held Brecknock for years. In 1273 the king rebuked Reginald fitz Peter, of Dinas and Blaenllyfni, and his vassal Hugh Turbeville of Crickhowell, for throwing themselves into the fighting against him.[[cite:cb18-lloyd-1262]] The lordship of Dinas and Blaenllyfni, Lloyd explains, was reckoned a third of the whole barony of Brecknock, and took in Talgarth and Llangors. Reginald held it until he died in 1286.[[cite:cb18-lloyd-1262]]",
        "The prince held on. Humphrey de Bohun, heir to the lordship of Brecknock, would not accept that his mother’s lands in the Usk valley were now in Welsh hands, and he took up arms.[[cite:cb18-lloyd-1262]] At first the Crown tried to keep the peace between them: in 1272 the king promised redress for any violence by Humphrey, and in 1274 his envoys were told to arrange a truce.[[cite:cb18-lloyd-1262]] Only in 1275 did the Crown begin to treat Humphrey as the rightful lord.[[cite:cb18-lloyd-1262]]",
        "Even then, Lloyd wrote, ‘Llywelyn held his ground at Brecon, nevertheless, until the general movement against him two years later forced him to relinquish a prize of which he was, no doubt, pardonably proud’.[[cite:cb18-lloyd-1262]] For fifteen years the country around Dinas looked to the Prince of Wales.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Mortimers",
        "After Reginald, his son John held Blaenllyfni and Dinas.[[cite:cb18-jones-lords]] In the fourth year of Edward II, about 1310, Roger Mortimer of Chirk was made keeper of the castles of Blaenllyfni and Dinas, and the next year he was given them to hold for himself and his heirs.[[cite:cb18-jones-lords]]",
        "These were stormy years in the March. After the rising of the barons failed in 1322, the younger Despenser was given Blaenllyfni and Dinas with other forfeited lands; when the Despensers fell, the lands went back to their old owners.[[cite:cb18-jones-lords]] Among those who had lost their lands in 1322 was a Welsh lord of Brycheiniog, Rhys ap Hywel, a descendant of Bleddyn ap Maenarch. He took the queen’s side against the Despensers and helped to take Edward II prisoner in Glamorgan.[[cite:cb18-jones-lords]] In 1346 the castles of Blaenllyfni and Dinas, ‘late Roger Mortimer’s’, were held by Gilbert lord Talbot, who had served as justice of South Wales, first for his lifetime and then, for his services, for his heirs as well. His son Richard was charged with finding a hundred well-armed men from his lordships of Blaenllyfni, Crickhowell and Ystrad Yw.[[cite:cb18-jones-lords]] Roger Mortimer, Earl of March, won back his family’s lands, and when he died in 1360 he held ‘the manors and castles of Blanllyfni and Dinas’ along with Radnor, Cefnllys and Builth. He died in Burgundy and was brought home to be buried at Wigmore Abbey, with a solemn service for him in the royal chapel at Windsor.[[cite:cb18-jones-lords]]",
        "-> place-cefnllys-castle.html | Cefnllys, another Mortimer castle",
        "## Burned in the War of Owain Glyndŵr",
        "Then came the great rising. Edmund Mortimer, who held Dinas, had been taken prisoner, and when Henry IV would not ransom him, he joined Owain Glyndŵr.[[cite:cb18-jones-glyndwr]] Now the castle belonged to a man on Owain’s side.",
        "The people of the district would not let it be used. John Leland, who travelled through Wales in the reign of Henry VIII, wrote that ‘the people about Dinas did burn Dinas castel, that Owen Glindour should not kepe it for his fouteres’, his supporters.[[cite:cb18-jones-glyndwr,cb18-lewis-talgarth]]",
        "The rising was strong in this country. The king had every castle in Wales and the March strongly fortified and put in the hands of trusted men: Brecknock was given to Sir Thomas Berkley, Tretower to Sir James Berkley and Crickhowell to John Pauncefoot.[[cite:cb18-jones-glyndwr]] On 15 September 1403 the king, at Devynock, gave a commission to offer pardon to the rebels of the lordships of Brecknock, Cantref Selyf, Hay, Glynbwch and Dinas, if they would give up their arms and return to their allegiance.[[cite:cb18-jones-glyndwr]] So the men of the lordship of Dinas were among those who had stood with Owain.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "## A Lordship Without a Castle",
        "The castle was never rebuilt, but the lordship went on. Edmund, the last Mortimer Earl of March, who died in 1425, still held ‘the castle, lordship and forest of Dinas’, and Clark found ‘Dinas by Talgarth’ in the list of his castles.[[cite:cb18-jones-glyndwr,cb18-clark-dinas]] Shortly before his death the earl granted his servant Sir John Talbot a yearly sum of one hundred pounds, to be paid from his lordships of Dinas, Talgarth and Blaenllyfni.[[cite:cb18-jones-glyndwr]]",
        "From the Mortimers the lordship passed through the house of York to the Crown. In the reign of James I the Crown sold off Dinas and Blaenllyfni.[[cite:cb18-jones-glyndwr]] By Leland’s time the castle was already a ruin.[[cite:cb18-lewis-talgarth]]",
        "## Dinas Today",
        "Today the hilltop holds only broken walls, the earthworks of a fortress that once guarded the road through the Black Mountains. Near the castle is a sulphur spring called Dinas Well.[[cite:cb18-lewis-talgarth]] The view from the summit still shows why lords and princes wanted it: south down the Rhiangoll towards Tretower and the Usk, and north over Talgarth to the valley of the Wye.[[cite:cb18-clark-dinas,cb18-lewis-talgarth]]",
        "## More to Read",
        "-> place-bronllys-castle.html | Bronllys Castle, near Talgarth",
        "-> place-hay-castle.html | Hay Castle",
        "-> place-builth-castle.html | Builth Castle",
        "-> story-glyndwr-war.html | The war of Owain Glyndŵr",
    ],
    cy=[
        "I’r de o Dalgarth, lle mae’r Mynyddoedd Duon yn agor ffordd rhwng Gwy ac Wysg, mae bryn serth yn codi ym mhen dyffryn Rhiangoll. Ar ei gopa mae muriau drylliedig Castell Dinas. Galwodd Samuel Lewis ef yn ‘lle cryf iawn unwaith’, ar ben bryn conigol ac ‘yn rheoli’r bwlch mynydd i Grucywel a rhannau dwyreiniol Dyffryn Wysg’.[[cite:cb18-lewis-talgarth]] Am ddau gan mlynedd roedd yn ben ar ei arglwyddiaeth ei hun, a âi o arglwydd i arglwydd yn y Mers. Bu tywysogion yn ymladd amdano, mae cronicl yn adrodd iddo gael ei fwrw i’r llawr yn 1233, ac yn rhyfel Owain Glyndŵr llosgodd pobl yr ardal ef.[[cite:cb18-brut-1233,cb18-jones-glyndwr]]",
        "|| Saif | Ar ben bryn ym mhen dyffryn Rhiangoll, i’r de o Dalgarth[[cite:cb18-lewis-talgarth,cb18-clark-dinas]]",
        "|| Gwarchodai | Y bwlch o’r Fenni a Chrucywel i Dalgarth a Gwy[[cite:cb18-clark-dinas,cb18-jones-name]]",
        "|| Arglwyddiaeth | Dinas, un o dair arglwyddiaeth fach Talgarth, a chyda Blaenllyfni yn draean o farwniaeth Brycheiniog[[cite:cb18-lewis-talgarth,cb18-lloyd-1262]]",
        "|| Yn y cronicl | Bwlch y Dinas, a fwriwyd i’r llawr yn 1233[[cite:cb18-brut-1233]]",
        "## Caer ar y Bwlch",
        "Mae’r enw’n adrodd yr hanes. Ystyr dinas yw caer, ac mae’r gair i’w weld sawl gwaith yn hen sir Frycheiniog. I’r de o Dalgarth roedd maenor Dinas, a gafodd ei henw, mae’n debyg, o’r castell ‘ar grib uchel, yn rheoli’r bwlch o Grucywel i’r gogledd’.[[cite:cb18-jones-name]] Geilw’r cronicl Cymraeg y lle yn Fwlch y Dinas.[[cite:cb18-brut-1233]]",
        "Esboniodd G. T. Clark, myfyriwr mawr y cestyll yn oes Victoria, pam yr oedd y lle’n bwysig. Mae afon fechan Rhiangoll yn tarddu yng Nghwm Catwg yn y Mynyddoedd Duon ac yn rhedeg i’r de i ymuno ag Wysg tua thair milltir uwchben Crucywel. Ger ei blaen, lle mae’r dyffryn yn agored i’r gogledd-orllewin, fe’i gwarchodid gan gastell bryn Dinas, ac yn is i lawr gan Dretŵr.[[cite:cb18-clark-dinas]] Gyda Blaenllyfni, y Fenni, Tretŵr a Chrucywel, gwnâi Dinas gadwyn o gestyll ar draws y bylchau rhwng Wysg a Gwy.[[cite:cb18-clark-dinas]]",
        "Sylwodd Clark hefyd ar ffurf y castell. Mae Dinas, ysgrifennodd, yn ‘gastell bryn sydd bellach yn adfail, yn debyg iawn ei ffurf i Forlais ym Morgannwg’.[[cite:cb18-clark-dinas]] Fel Morlais uwchben Merthyr, fe’i codwyd yn uchel ar ben bryn yn hytrach nag wrth afon neu dref.",
        "Bwriadai arglwyddi’r Mers i’r cestyll hyn ddal y bylchau. Rhwng cestyll yr arglwyddi ym Mlaenllyfni, Dinas a’r Fenni a’r mannau llai yn Nhretŵr a Chrucywel, ysgrifennodd Clark, gellid atal Cymry Brycheiniog a Maesyfed wrth iddynt ddod trwy’r bryniau, a’u torri i ffwrdd wrth iddynt fynd adref.[[cite:cb18-clark-dinas]] Mai dal i ddod a wnaethant, dro ar ôl tro, yw hanes Dinas.",
        "-> place-tretower.html | Tretŵr, yn is i lawr Rhiangoll",
        "-> place-morlais-castle.html | Castell Morlais, y castell y cymharodd Clark Dinas ag ef",
        "## Talgarth, yr Hen Ganolfan Frenhinol",
        "Islaw’r castell mae Talgarth, a alwodd J. E. Lloyd yn ‘hen brifddinas Brycheiniog’, y deyrnas Gymreig a aeth yn Frycheiniog y Normaniaid.[[cite:cb18-lloyd-talgarth]] Pan oresgynnodd Bernard de Neufmarché Frycheiniog ar ddiwedd yr 11eg ganrif, cadwodd Dalgarth, yr hen brifddinas, yn ei law ei hun.[[cite:cb18-lloyd-talgarth]]",
        "Yn y canrifoedd wedyn roedd plwyf Talgarth yn fawr iawn, ac ynddo dair arglwyddiaeth fach yn y Mers: Talgarth Saesneg, Talgarth Gymreig a Dinas.[[cite:cb18-lewis-talgarth]] Roedd arglwyddiaeth Dinas mor bwysig nes, yn ôl Lewis, ei bod yn gwneud ei deiliad yn farwn yn y senedd.[[cite:cb18-lewis-talgarth]] Bwrdeistref a thref farchnad oedd Talgarth ei hun yr adeg honno, â llawer o ffeiriau wedi’u rhoi iddi, er mai dim ond y ffeiriau oedd ar ôl erbyn amser Lewis.[[cite:cb18-lewis-talgarth]]",
        "Hanner milltir o bentref Talgarth mae gwrthglawdd o’r enw Pendre, clawdd hir crwm tua dau gan llath o hyd. Tybiai Lewis y gallai fod yn allbost i Dinas, sydd ddwy filltir y tu ôl iddo.[[cite:cb18-lewis-talgarth]]",
        "-> town-talgarth.html | Talgarth, hen ganolfan frenhinol Brycheiniog",
        "## Yn Hŷn na’r Castell?",
        "Credai rhai hen awduron fod y bryn yn gaer ymhell cyn y Normaniaid. Tybiai Camden mai’r Brythoniaid a’i daliai gyntaf. Holai hyd yn oed ai Brecenanmere ydoedd, y cadarnle a gipiodd Æthelflæd, Arglwyddes y Mersiaid, yn gynnar yn y 10fed ganrif, gan gario ymaith frenhines Brycheiniog a llawer o’i gweinyddesau.[[cite:cb18-lewis-talgarth,cb18-jones-name]]",
        "Ni fynnai Theophilus Jones, hanesydd Brycheiniog, mo hynny. Nid yw Castell Dinas yn agos at Lyn Syfaddan o gwbl, meddai, ond gryn bellter oddi wrtho, gyda chadwyn o fynyddoedd rhyngddynt. A’r adeg honno llinach Rhain a ddaliai’r rhan hon o’r sir, nid y brenin y cymerwyd ei frenhines.[[cite:cb18-jones-name]] Dywedai’r rhan fwyaf o awduron, medd Lewis, mai arglwydd o’r Mers a gododd y castell.[[cite:cb18-lewis-talgarth]] Yr hyn y cytunai’r hen awduron arno oedd mai caer naturiol oedd y safle, ac mae’r enw Dinas ei hun yn sôn am le cadarn.[[cite:cb18-jones-name]]",
        "## Arglwyddi Blaenllyfni a Dinas",
        "Aeth arglwyddiaeth Brycheiniog o Bernard i deulu Breos. Pan ddrylliodd y Brenin John Wilym de Breos yn 1210 a 1211, rhoddodd draean o arglwyddiaeth Brycheiniog i’w gydymaith agos Peter fitz Herbert, gyda chastell Blaenllyfni.[[cite:cb18-lloyd-talgarth]] Gyda hi aeth arglwyddiaeth Talgarth, ‘gan gynnwys anrhydedd a chastell Dinas’.[[cite:cb18-jones-lords]] O hynny ymlaen âi Dinas a Blaenllyfni gyda’i gilydd, dau gastell un arglwyddiaeth.[[cite:cb18-jones-lords,cb18-lloyd-1262]]",
        "Ni roddodd teulu Breos i fyny. Yn 1215, pan gododd y barwniaid yn erbyn y Brenin John, ymunodd yr Esgob Giles de Breos â’r Cymry ac ennill yn ôl Aberhonddu, y Gelli, Maesyfed, Llanfair-ym-Muallt a Blaenllyfni i’w deulu.[[cite:cb18-lloyd-elfael]] Seliodd ei frawd Reginald y gynghrair trwy briodi merch Llywelyn, ‘Gwladus ddu ei llygaid’.[[cite:cb18-lloyd-elfael]] Am gyfnod trodd Reginald Peter fitz Herbert allan o’r arglwyddiaeth. Ond enillodd Peter hawl gyfreithlon iddi wedyn trwy briodi Isabel de Breos, gweddw Dafydd, mab Llywelyn Fawr.[[cite:cb18-jones-lords]] Felly roedd arglwyddi Dinas wedi’u clymu trwy briodas wrth dŷ brenhinol Gwynedd.",
        "Bu farw Peter fitz Herbert yn 1235. Rhoddodd ei fab Herbert i fynaich Aberhonddu hawl i bysgota yn Llyn Syfaddan dridiau’r wythnos, a phob dydd o’r Grawys, ag un cwch, a phum marc y flwyddyn am ddegwm ei gastell ym Mlaenllyfni.[[cite:cb18-jones-lords]] Bu farw Herbert heb blant, a chymerodd y brenin faenorau Blaenllyfni a Dinas a’u rhoi i Walerand de Teys.[[cite:cb18-jones-lords]] Yn ddiweddarach daeth yr arglwyddiaeth yn ôl i frawd Herbert, Reginald fitz Peter.[[cite:cb18-lloyd-1262]]",
        "-> person-gwladus-ddu.html | Gwladus Ddu, merch Llywelyn",
        "-> place-brecon-castle.html | Castell Aberhonddu, pen arglwyddiaeth Brycheiniog",
        "## 1233: Bwrw Bwlch y Dinas i’r Llawr",
        "Yn 1233 torrodd ffrae fawr allan rhwng Harri III a Rhisiart Marsial, Iarll Penfro. Gwnaeth yr iarll gytundeb â Llywelyn ab Iorwerth a thywysogion Cymru.[[cite:cb18-brut-1233]] Pan adfeddiannodd Rhisiart Frynbuga ac i’w gyfeillion ym Morgannwg ruthro ar Gastell Caerdydd, safodd Llywelyn o’u plaid, ac ysgubodd rhyfel ar hyd dyffrynnoedd Wysg a Gwy.[[cite:cb18-lloyd-1233]]",
        "Mae’r cronicl yn dweud beth a ddigwyddodd wedyn. Casglodd Rhisiart ac Owain ap Gruffudd, ŵyr yr Arglwydd Rhys, fyddin enfawr, a chyn hir cipiasant drefi a chestyll Caerdydd, y Fenni, Pencelli, Blaen Llyfni a Bwlch y Dinas, a’u bwrw i’r llawr.[[cite:cb18-brut-1233]] Yn y cyfamser gwarchaeodd Llywelyn ei hun ar Aberhonddu am fis, llosgi’r dref, ac yn Ionawr 1234 anrheithiodd ef a’r iarll y gororau ymhell ac agos.[[cite:cb18-lloyd-1233]]",
        "-> person-llywelyn-fawr.html | Llywelyn ap Iorwerth, Llywelyn Fawr",
        "Roedd yn ymgyrch hy. Gyrrodd yr iarll y brenin ei hun i encilio o’r Grysmwnt, wedi ymosod ar wersyll y brenin ar doriad gwawr ar 11 Tachwedd, ac ar 26 Rhagfyr trechodd John o Fynwy mewn brwydr ger y dref honno.[[cite:cb18-lloyd-1233]] Rhan oedd cwymp y cestyll ar fylchau’r Mynyddoedd Duon, Dinas yn eu plith, o ryfel lle safodd tywysogion Cymru ac iarll mawr o’r Mers gyda’i gilydd yn erbyn y Goron.[[cite:cb18-brut-1233,cb18-lloyd-1233]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, taid Owain ap Gruffudd",
        "## Llywelyn ap Gruffudd ym Mrycheiniog",
        "Genhedlaeth yn ddiweddarach daeth tywysog arall o Wynedd. Ar ddiwedd 1262 cipiodd Llywelyn ap Gruffudd gestyll Maelienydd, ac yna gwthio ymlaen i Frycheiniog. Cyn hir roedd yr holl arglwyddiaeth wrth ei draed, a’i faner yn chwifio hyd yn oed yn Ystrad Yw, y dyffryn islaw Dinas, nes bod ei ffin ond ychydig filltiroedd o’r Fenni.[[cite:cb18-lloyd-1262]]",
        "Mae llythyr a ysgrifennodd Peter de Montfort ddechrau 1263 yn enwi arglwyddi’r ardal a safai yn ei erbyn. Reginald fitz Peter oedd arglwydd Dinas a Blaenllyfni, a Roger Pichard arglwydd Ystrad Yw â’i gastell yn Nhretŵr.[[cite:cb18-lloyd-1262]] Yn rhyfel Simon de Montfort a ddilynodd, gweithredai Llywelyn a’r barwniaid gyda’i gilydd, ac am gyfnod aeth Blaenllyfni a Dinas i ddwylo Peter de Montfort.[[cite:cb18-jones-lords]]",
        "Daliodd Llywelyn Frycheiniog am flynyddoedd. Yn 1273 ceryddodd y brenin Reginald fitz Peter, o Dinas a Blaenllyfni, a’i ddeiliad Hugh Turbeville o Grucywel, am daflu eu hunain i’r ymladd yn ei erbyn.[[cite:cb18-lloyd-1262]] Cyfrifid arglwyddiaeth Dinas a Blaenllyfni, esbonia Lloyd, yn draean o holl farwniaeth Brycheiniog, ac roedd Talgarth a Llan-gors ynddi. Daliodd Reginald hi nes iddo farw yn 1286.[[cite:cb18-lloyd-1262]]",
        "Daliodd y tywysog ei afael. Ni fynnai Humphrey de Bohun, etifedd arglwyddiaeth Brycheiniog, dderbyn bod tiroedd ei fam yn nyffryn Wysg bellach yn nwylo’r Cymry, a chododd arfau.[[cite:cb18-lloyd-1262]] I ddechrau ceisiodd y Goron gadw’r heddwch rhyngddynt: yn 1272 addawodd y brenin iawn am unrhyw drais gan Humphrey, ac yn 1274 dywedwyd wrth ei negeswyr am drefnu cadoediad.[[cite:cb18-lloyd-1262]] Dim ond yn 1275 y dechreuodd y Goron drin Humphrey fel yr arglwydd cyfreithlon.[[cite:cb18-lloyd-1262]]",
        "Hyd yn oed wedyn, ysgrifennodd Lloyd, ‘daliodd Llywelyn ei dir yn Aberhonddu, er hynny, nes i’r cyrch cyffredinol yn ei erbyn ddwy flynedd yn ddiweddarach ei orfodi i ollwng gwobr yr oedd, heb os, yn falch ohoni, a hynny’n ddealladwy’.[[cite:cb18-lloyd-1262]] Am bymtheng mlynedd edrychai’r wlad o amgylch Dinas at Dywysog Cymru.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Teulu Mortimer",
        "Ar ôl Reginald, daliai ei fab John Flaenllyfni a Dinas.[[cite:cb18-jones-lords]] Ym mhedwaredd flwyddyn Edward II, tua 1310, gwnaed Roger Mortimer o’r Waun yn geidwad cestyll Blaenllyfni a Dinas, a’r flwyddyn wedyn fe’u rhoddwyd iddo i’w dal iddo’i hun a’i etifeddion.[[cite:cb18-jones-lords]]",
        "Blynyddoedd stormus oedd y rhain yn y Mers. Wedi i wrthryfel y barwniaid fethu yn 1322, rhoddwyd Blaenllyfni a Dinas i Despenser yr ieuengaf gyda thiroedd eraill a fforffedwyd; pan gwympodd teulu Despenser, aeth y tiroedd yn ôl i’w hen berchnogion.[[cite:cb18-jones-lords]] Ymhlith y rhai a gollodd eu tiroedd yn 1322 roedd arglwydd Cymreig o Frycheiniog, Rhys ap Hywel, un o ddisgynyddion Bleddyn ap Maenarch. Cymerodd ochr y frenhines yn erbyn teulu Despenser a helpu i ddal Edward II yn garcharor ym Morgannwg.[[cite:cb18-jones-lords]] Yn 1346 daliai Gilbert arglwydd Talbot, a fu’n ustus De Cymru, gestyll Blaenllyfni a Dinas, ‘eiddo Roger Mortimer gynt’, am ei oes i ddechrau ac yna, am ei wasanaeth, i’w etifeddion hefyd. Gorchmynnwyd i’w fab Richard godi cant o wŷr wedi’u harfogi’n dda o’i arglwyddiaethau Blaenllyfni, Crucywel ac Ystrad Yw.[[cite:cb18-jones-lords]] Enillodd Roger Mortimer, Iarll y Mers, diroedd ei deulu’n ôl, a phan fu farw yn 1360 daliai ‘faenorau a chestyll Blanllyfni a Dinas’ ynghyd â Maesyfed, Cefnllys a Llanfair-ym-Muallt. Bu farw ym Mwrgwyn a dygwyd ef adref i’w gladdu yn Abaty Wigmore, a gwasanaeth coffa iddo yng nghapel y brenin yn Windsor.[[cite:cb18-jones-lords]]",
        "-> place-cefnllys-castle.html | Cefnllys, castell arall teulu Mortimer",
        "## Llosgi yn Rhyfel Owain Glyndŵr",
        "Yna daeth y gwrthryfel mawr. Roedd Edmund Mortimer, a ddaliai Dinas, wedi’i gymryd yn garcharor, a phan na fynnai Harri IV dalu ei bridwerth, ymunodd ag Owain Glyndŵr.[[cite:cb18-jones-glyndwr]] Bellach roedd y castell yn eiddo i ddyn ar ochr Owain.",
        "Ni adawai pobl yr ardal iddo gael ei ddefnyddio. Ysgrifennodd John Leland, a deithiodd trwy Gymru yn nheyrnasiad Harri VIII, fod ‘the people about Dinas did burn Dinas castel, that Owen Glindour should not kepe it for his fouteres’, sef ei gefnogwyr.[[cite:cb18-jones-glyndwr,cb18-lewis-talgarth]]",
        "Roedd y gwrthryfel yn gryf yn y wlad hon. Parodd y brenin gryfhau pob castell yng Nghymru a’r Mers a’u rhoi yn nwylo dynion dibynadwy: rhoddwyd Aberhonddu i Syr Thomas Berkley, Tretŵr i Syr James Berkley a Chrucywel i John Pauncefoot.[[cite:cb18-jones-glyndwr]] Ar 15 Medi 1403 rhoddodd y brenin, yn Nefynnog, gomisiwn i gynnig pardwn i wrthryfelwyr arglwyddiaethau Brycheiniog, Cantref Selyf, y Gelli, Glynbwch a Dinas, pe rhoent eu harfau i fyny a dychwelyd at eu teyrngarwch.[[cite:cb18-jones-glyndwr]] Felly roedd gwŷr arglwyddiaeth Dinas ymhlith y rhai a safodd gydag Owain.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "## Arglwyddiaeth Heb Gastell",
        "Ni chodwyd y castell eto, ond parhaodd yr arglwyddiaeth. Daliai Edmund, Iarll y Mers olaf o dylwyth Mortimer, a fu farw yn 1425, ‘gastell, arglwyddiaeth a fforest Dinas’ o hyd, a chafodd Clark ‘Dinas by Talgarth’ yn rhestr ei gestyll.[[cite:cb18-jones-glyndwr,cb18-clark-dinas]] Ychydig cyn ei farw rhoddodd yr iarll i’w was Syr John Talbot gan punt y flwyddyn, i’w talu o’i arglwyddiaethau Dinas, Talgarth a Blaenllyfni.[[cite:cb18-jones-glyndwr]]",
        "O deulu Mortimer aeth yr arglwyddiaeth trwy dŷ Iorc i’r Goron. Yn nheyrnasiad Iago I gwerthodd y Goron Dinas a Blaenllyfni.[[cite:cb18-jones-glyndwr]] Erbyn amser Leland roedd y castell eisoes yn adfail.[[cite:cb18-lewis-talgarth]]",
        "## Dinas Heddiw",
        "Heddiw dim ond muriau drylliedig sydd ar ben y bryn, gwrthgloddiau caer a fu unwaith yn gwarchod y ffordd trwy’r Mynyddoedd Duon. Ger y castell mae ffynnon sylffwr o’r enw Ffynnon Dinas.[[cite:cb18-lewis-talgarth]] Mae’r olygfa o’r copa’n dangos o hyd pam yr oedd arglwyddi a thywysogion yn ei chwennych: i’r de i lawr Rhiangoll tua Thretŵr ac Wysg, ac i’r gogledd dros Dalgarth i ddyffryn Gwy.[[cite:cb18-clark-dinas,cb18-lewis-talgarth]]",
        "## Rhagor i’w Ddarllen",
        "-> place-bronllys-castle.html | Castell Bronllys, ger Talgarth",
        "-> place-hay-castle.html | Castell y Gelli",
        "-> place-builth-castle.html | Castell Llanfair-ym-Muallt",
        "-> story-glyndwr-war.html | Rhyfel Owain Glyndŵr",
    ])


LONG["castell-machen"] = dict(
    en=[
        "On a wooded shelf above the Rhymney valley, below the great bulk of Mynydd Machen, two rocky outcrops carry the last walls of a castle of the Welsh lords of Gwynllŵg. Cadw calls it Castell Meredydd; in the chronicles it is the castle of Machen.[[cite:cb18-cadw-machen,cb18-lloyd-machen]] It is a small place, a round keep on one rock and a hall or tower on the other. Yet it is rare indeed. With the possible exception of Castell Arnallt, it is the only recorded Welsh stone castle in Gwent whose remains can still be found on the ground.[[cite:cb18-cadw-machen]] It was the last stronghold of a line of Welsh lords who held their own between the Rhymney and the Usk for two hundred years.",
        "|| Stands | On two rocky outcrops above the Rhymney valley, under Mynydd Machen, in the community of Graig, Newport[[cite:cb18-cadw-machen]]",
        "|| Built | By tradition by Maredudd Gethin, lord of Gwynllŵg, before 1201[[cite:cb18-cadw-machen]]",
        "|| Lords | Morgan ap Hywel of Caerleon, then his grandson Maredudd ap Gruffudd[[cite:cb18-lloyd-machen]]",
        "|| In the chronicle | Taken by trickery by Gilbert Marshal in 1236, and given back[[cite:cb18-brut-1236,cb18-lloyd-machen]]",
        "|| Protected | Scheduled monument MM186, since 1973[[cite:cb18-cadw-machen]]",
        "## Gwynllŵg, Between Rhymney and Usk",
        "The castle stands in the old cantref of Gwynllŵg, which stretched from the river Rhymney to the river Usk.[[cite:cb18-lloyd-gwynllwg]] The land shares its name with Gwynllyw, son of Glywys, the king who became a saint. His Life was written in the 12th century, and his story is also told in the Life of his son, Saint Cadog.[[cite:ps-gwynllyw]] On the height above the Usk, where his church still stands, the Normans later set up the chief castle of Gwynllŵg, which the Welsh called Y Castell Newydd ar Wysg, the new castle on the Usk. From the town at its foot the English called it Newport.[[cite:cb18-lloyd-gwynllwg]]",
        "-> person-gwynllyw.html | Gwynllyw, king and saint",
        "-> place-newport-cathedral.html | St Woolos, Gwynllyw’s church above the Usk",
        "Gwynllŵg became part of the Norman lordship of Glamorgan. Robert fitz Hamon, lord of Glamorgan, gave it first to Robert of Hay, but later the lords of Glamorgan kept it in their own hands.[[cite:cb18-lloyd-gwynllwg]] But the lowlands by the Severn were one thing, and the hills were another. In the uplands, in the valleys of the Rhymney and the Ebbw, a Welsh line of lords kept its hold, and its last castle was Machen.[[cite:cb18-lloyd-caerleon,cb18-lloyd-machen]]",
        "## The House of Caradog ap Gruffudd",
        "That line went back to Caradog ap Gruffudd ap Rhydderch, who held Gwynllŵg and Upper Gwent in the years before the Normans came.[[cite:cb18-lloyd-gwynllwg]] His grandsons rose again when the reign of King Stephen brought disorder to England.",
        "In April 1136 Richard fitz Gilbert, the mighty Norman lord of Ceredigion, rode through the thick woods of Coed Grwyne without his armour, with only a few men, so confident was he. There the men of Gwent under Iorwerth ab Owain, grandson of Caradog, lay in wait for him. Richard and his company were cut down, and the news ran through Wales that the strongest of the Norman lords of the west had fallen.[[cite:cb18-lloyd-gwynllwg]] It was the spark for a great rising across Wales.",
        "Iorwerth’s brother Morgan ab Owain was bold and quick. In the confusion of those years he seized the castle of Usk and made himself lord of Caerleon, the old Roman town on the Usk.[[cite:cb18-lloyd-gwynllwg]] Caerleon became the seat of the family for the next eighty years.",
        "Morgan was killed in 1158, and with him died his chief poet, Gwrgant ap Rhys. His brother Iorwerth took his place and held Caerleon under the protection of the king.[[cite:cb18-lloyd-gwynllwg]]",
        "-> place-caerleon.html | Caerleon, the seat of the lords of Gwynllŵg",
        "## Iorwerth and Hywel of Caerleon",
        "In 1171 Henry II, on his way to Ireland, took Caerleon from Iorwerth ab Owain.[[cite:cb18-lloyd-caerleon]] Iorwerth did not accept it. When the great revolt against Henry broke out in 1173, he saw his chance: on 21 July he won back the keep of Caerleon, and on 16 August his son Hywel led a great raid into Nether Went that reached the walls of Chepstow.[[cite:cb18-lloyd-caerleon]] The chronicle tells it with pride. Iorwerth took the town by force, captured the men who kept the outer court, and the castle was handed over to ransom them. In a single day Hywel brought the whole of Gwent Is Coed under his hand, all but the castle, and took hostages from its leading men.[[cite:cb18-brut-caerleon]] Early in 1175 they lost Caerleon again.[[cite:cb18-lloyd-caerleon]] But Iorwerth had a powerful friend. The Lord Rhys, prince of Deheubarth, spoke for him, and after the great council at Gloucester in 1175 Iorwerth was given back Caerleon, the much-desired City of the Legion.[[cite:cb18-lloyd-caerleon,cb18-brut-caerleon]] At that council, on 29 June, Rhys stood at the head of the princes of the South. Seven came with him, and Iorwerth was the only one not bound to Rhys by blood or marriage. The prince of Deheubarth stood up for him all the same.[[cite:cb18-lloyd-caerleon]]",
        "Hywel ab Iorwerth became lord of Caerleon after his father, and he chose a path of moderation, keeping peace with the Crown.[[cite:cb18-lloyd-caerleon]] In 1184 and 1185 he was one of six men who kept the castles of Glamorgan and Gwynllŵg for the king. Gerald of Wales named him beside Dafydd ab Owain of Gwynedd as a man who won the trust and respect of both peoples by his fairness.[[cite:cb18-lloyd-caerleon]] He was also a founder. In 1179, it seems, he set up the Cistercian abbey of Caerleon, later called Llantarnam. Its monks settled at Nant Teyrnon, the Glen of Teyrnon, a couple of miles from Caerleon.[[cite:cb18-lloyd-caerleon,cb18-brut-caerleon]] Through it the white monks gained land in the hill pastures of Gwynllŵg, around Mynydd Islwyn.[[cite:cb18-lloyd-caerleon]] The Welsh lords of Gwynllŵg were patrons of the Church as well as soldiers.",
        "## Morgan ap Hywel",
        "About 1210 Hywel was followed by his son Morgan ap Hywel, who signed his name as ‘Morgan de Karlion’, Morgan of Caerleon.[[cite:cb18-lloyd-caerleon]] Morgan was an ally of Llywelyn the Great. In 1217 the Earl Marshal, William Marshal, attacked him and took from him his family’s seat at Caerleon.[[cite:cb18-lloyd-caerleon]] The chronicle gives the reason: the Welsh had not agreed to the peace that had just been made in England.[[cite:cb18-brut-caerleon]]",
        "Morgan never stopped trying to win it back. In 1220 he sued the Earl Marshal for Caerleon in the king’s court.[[cite:cb18-lloyd-caerleon]] When Llywelyn came to Caerleon in 1231, Morgan was holding the castle against him, hoping that the king’s favour would win it back for his house.[[cite:cb18-lloyd-caerleon]] The prince’s army destroyed the town, but the castle held out, and Llywelyn crossed the mountains to Neath, where the Welsh lords of Glamorgan joined him.[[cite:cb18-lloyd-caerleon]] It was never returned. In 1245 Morgan was still kept out of the castle that gave him his name by the power of the Marshals.[[cite:cb18-lloyd-machen]]",
        "So the lords of Caerleon became the lords of Machen. When Caerleon was gone, the castle on the rocks above the Rhymney was their home.[[cite:cb18-lloyd-machen,cb18-cadw-machen]]",
        "-> person-llywelyn-fawr.html | Llywelyn the Great, Morgan’s ally",
        "## A Castle on Twin Rocks",
        "The castle stands at the southern edge of a shelf on steep ground above the Rhymney valley, with Mynydd Machen rising dramatically to the north.[[cite:cb18-cadw-machen]] Its builders used two rocky outcrops side by side.",
        "On the eastern rock stood a small round keep, about 10 metres across. Two stretches of its sandstone walls still stand up to 2.2 metres high, and a square latrine chute runs down the cliff face to the south.[[cite:cb18-cadw-machen]] A short curtain wall closed the gap between the two outcrops. On the level top of the western rock stood a second building, perhaps a rectangular tower or a hall, 12 metres long and 7 metres wide.[[cite:cb18-cadw-machen]]",
        "Below the rocks lay a roughly square bailey. Its western side is a fallen wall and a spread bank of stones, which runs on north-east towards the garden of a modern cottage; along most of the north side only low slopes are left. Its eastern side is a massive stony bank two to three metres high, which must hide a great piece of curtain wall. Near the middle are the footings of another building, of uncertain date.[[cite:cb18-cadw-machen]] Cadw judges that much may still lie buried: walls, floors and the things people left behind.[[cite:cb18-cadw-machen]]",
        "## Maredudd Gethin",
        "Who built it? Tradition holds that the castle was built by Maredudd Gethin, prince of Gwynllŵg, before 1201.[[cite:cb18-cadw-machen]] That is why it bears his name, Castell Meredydd. The first direct record of it comes in the 13th century, when it was the castle of Morgan ap Hywel.[[cite:cb18-cadw-machen,cb18-brut-1236]]",
        "## 1236: Taken by a Trick",
        "In 1236 the castle enters the chronicle. Brut y Tywysogion records that Gilbert, Earl of Pembroke, took the castle of Morgan ap Hywel at Machen by treachery. Then, ‘when he had fortified it, he restored it back, for fear of Llywelyn, son of Iorwerth’.[[cite:cb18-brut-1236]] The Welsh text names the place ‘ymachein’, at Machen; the 1860 translator wrote Mechain by mistake, but Lloyd shows that the castle was Morgan’s castle of Machen.[[cite:cb18-brut-1236,cb18-lloyd-machen]]",
        "The story shows how far the power of Llywelyn the Great reached in his last years. A great earl of the March, of the same Marshal family that held Caerleon, gave back a castle he had won, simply because he feared what the Prince of Gwynedd would do.[[cite:cb18-brut-1236,cb18-lloyd-machen]] It seems that Morgan’s friendship with Llywelyn still protected him.",
        "-> event-llywelyn-fawr-supreme.html | Llywelyn the Great at the height of his power",
        "## Maredudd ap Gruffudd, Lord of Machen",
        "Morgan ap Hywel died a little before 15 March 1248. By then he held the commote of Edlygion in Gwynllŵg and the commote of Llebenydd in Gwent, but not Caerleon.[[cite:cb18-lloyd-machen]] His heir was his grandson, Maredudd ap Gruffudd.",
        "At first there was doubt about whether Maredudd could inherit, but in 1251 the bishop of Llandaff certified in his favour. Later he is found holding one commote, Edlygion, of the Earl of Gloucester, at ‘Machhein’.[[cite:cb18-lloyd-machen]] Morgan of Caerleon, J. E. Lloyd wrote, ‘was succeeded at Machen by his grandson, Maredudd ap Gruffydd’.[[cite:cb18-lloyd-machen]]",
        "Maredudd was one of several Welsh lords who kept their lands in the hills of Glamorgan and Gwent under the great Clare earls. In Senghenydd, the land of Ifor Bach, Rhys ap Gruffudd was followed by his son Gruffudd in the same years.[[cite:cb18-lloyd-machen]] They lived among the Norman families of the lowlands as lords in their own right.[[cite:cb18-lloyd-machen]]",
        "-> person-ifor-bach.html | Ifor Bach of Senghenydd",
        "-> place-morgraig-castle.html | Morgraig Castle, on the ridge of Senghenydd",
        "## The Clares and Machen Forest",
        "In the end the castle passed out of Welsh hands. By the middle of the 13th century, Cadw says, it had fallen to the Clares, earls of Gloucester and lords of Glamorgan, apparently through some legal intrigue.[[cite:cb18-cadw-machen]]",
        "Under the Clares the hills around became Machen Forest, kept as a hunting reserve, and some of the stonework of the castle may belong to that later time.[[cite:cb18-cadw-machen]]",
        "-> place-castell-coch.html | Castell Coch, another Clare castle above Cardiff",
        "## The Vale of Machen",
        "When William Coxe toured Monmouthshire in about 1800, he found the vale of Machen a ‘sequestered spot’, oval in shape, its hills partly green and partly hung with thick woods. The Rhymney, the boundary between Monmouthshire and Glamorgan, swept along the vale, and the white cottages stood scattered over the plain.[[cite:cb18-coxe-machen]] The steep side of Machen hill was almost covered with limekilns, and the hill held coal, limestone and small amounts of zinc and lead.[[cite:cb18-coxe-machen]]",
        "Coxe also visited Machen Place, an old home of the Morgan family, then a farmhouse. Its hunting room had a ceiling of rich plasterwork, showing Diana among hunting parties.[[cite:cb18-coxe-machen]] John Leland, in the reign of Henry VIII, had written of ‘another of the Morgans, dwelling by Rumny at Maghen, having a fair house’.[[cite:cb18-coxe-machen]] The Morgans of Machen, Tredegar and Ruperra were buried in a chapel on the north side of Machen church.[[cite:cb18-coxe-machen]]",
        "The Morgans of Machen came from Sir John Morgan, a knight of the Holy Sepulchre, through his third son Thomas. The last of them to live at Machen Place, another Thomas, built the additions to Tredegar House, and after that Machen Place was slowly left behind.[[cite:cb18-coxe-machen]] In Machen church a marble tablet remembers Sir William Morgan, made a knight of the Bath in 1725, who died in 1731 aged only thirty.[[cite:cb18-coxe-machen]]",
        "-> place-ruperra-castle.html | Ruperra Castle, home of the Morgans",
        "## Castell Machen Today",
        "The castle was scheduled as an ancient monument on 14 February 1973, and it is protected by law.[[cite:cb18-cadw-machen]] Cadw judges it of national importance: well preserved, an important relic of the medieval landscape, and one of only a few Welsh stone castles in south Wales.[[cite:cb18-cadw-machen]] Its stones still stand on their rocks above the Rhymney, the last home of the house of Caradog ap Gruffudd, lords of Gwynllŵg.",
        "## More to Read",
        "-> town-caerleon.html | Caerleon",
        "-> town-newport.html | Newport",
        "-> town-caerphilly.html | Caerphilly",
        "-> person-cadog.html | Saint Cadog, son of Gwynllyw",
    ],
    cy=[
        "Ar silff goediog uwchben dyffryn Rhymni, islaw clamp mawr Mynydd Machen, mae dau frigiad creigiog yn cario muriau olaf castell gan arglwyddi Cymreig Gwynllŵg. Geilw Cadw ef yn Gastell Meredydd; yn y croniclau castell Machen ydyw.[[cite:cb18-cadw-machen,cb18-lloyd-machen]] Lle bach ydyw, gorthwr crwn ar un graig a neuadd neu dŵr ar y llall. Ond mae’n brin iawn. Ac eithrio Castell Arnallt efallai, dyma’r unig gastell carreg Cymreig a gofnodwyd yng Ngwent y gellir dod o hyd i’w olion ar y tir o hyd.[[cite:cb18-cadw-machen]] Hwn oedd cadarnle olaf llinach o arglwyddi Cymreig a ddaliodd eu tir rhwng Rhymni ac Wysg am ddau gan mlynedd.",
        "|| Saif | Ar ddau frigiad creigiog uwchben dyffryn Rhymni, dan Fynydd Machen, yng nghymuned Graig, Casnewydd[[cite:cb18-cadw-machen]]",
        "|| Codwyd | Yn ôl traddodiad gan Faredudd Gethin, arglwydd Gwynllŵg, cyn 1201[[cite:cb18-cadw-machen]]",
        "|| Arglwyddi | Morgan ap Hywel o Gaerllion, yna ei ŵyr Maredudd ap Gruffudd[[cite:cb18-lloyd-machen]]",
        "|| Yn y cronicl | Cipiwyd trwy dwyll gan Gilbert Marsial yn 1236, a’i roi’n ôl[[cite:cb18-brut-1236,cb18-lloyd-machen]]",
        "|| Diogelwyd | Heneb gofrestredig MM186, er 1973[[cite:cb18-cadw-machen]]",
        "## Gwynllŵg, Rhwng Rhymni ac Wysg",
        "Saif y castell yn hen gantref Gwynllŵg, a ymestynnai o afon Rhymni i afon Wysg.[[cite:cb18-lloyd-gwynllwg]] Mae’r wlad yn rhannu ei henw â Gwynllyw fab Glywys, y brenin a aeth yn sant. Ysgrifennwyd ei Fuchedd yn y 12fed ganrif, ac adroddir ei hanes hefyd ym Muchedd ei fab, Sant Cadog.[[cite:ps-gwynllyw]] Ar y bryn uwchben Wysg, lle saif ei eglwys o hyd, cododd y Normaniaid yn ddiweddarach brif gastell Gwynllŵg, a alwai’r Cymry’n Gastell Newydd ar Wysg. O’r dref wrth ei droed galwai’r Saeson ef yn Newport.[[cite:cb18-lloyd-gwynllwg]]",
        "-> person-gwynllyw.html | Gwynllyw, brenin a sant",
        "-> place-newport-cathedral.html | Eglwys Sant Gwynllyw uwchben Wysg",
        "Aeth Gwynllŵg yn rhan o arglwyddiaeth Normanaidd Morgannwg. Rhoddodd Robert fitz Hamon, arglwydd Morgannwg, hi’n gyntaf i Robert o’r Gelli, ond yn ddiweddarach cadwodd arglwyddi Morgannwg hi yn eu dwylo eu hunain.[[cite:cb18-lloyd-gwynllwg]] Ond un peth oedd yr iseldir wrth Hafren, a pheth arall oedd y bryniau. Yn yr ucheldir, yn nyffrynnoedd Rhymni ac Ebwy, cadwodd llinach Gymreig o arglwyddi ei gafael, a Machen oedd ei chastell olaf.[[cite:cb18-lloyd-caerleon,cb18-lloyd-machen]]",
        "## Tŷ Caradog ap Gruffudd",
        "Âi’r llinach honno’n ôl at Garadog ap Gruffudd ap Rhydderch, a ddaliai Wynllŵg a Gwent Uwch Coed yn y blynyddoedd cyn dyfod y Normaniaid.[[cite:cb18-lloyd-gwynllwg]] Cododd ei wyrion eto pan ddaeth teyrnasiad y Brenin Steffan ag anhrefn i Loegr.",
        "Yn Ebrill 1136 marchogodd Richard fitz Gilbert, arglwydd Normanaidd nerthol Ceredigion, trwy goedwig drwchus Coed Grwyne heb ei arfwisg, gydag ychydig o wŷr yn unig, mor hyderus ydoedd. Yno roedd gwŷr Gwent dan Iorwerth ab Owain, ŵyr Caradog, yn aros amdano. Lladdwyd Richard a’i gwmni, a rhedodd y newydd trwy Gymru fod y cryfaf o arglwyddi Normanaidd y gorllewin wedi syrthio.[[cite:cb18-lloyd-gwynllwg]] Hon oedd y wreichionen i wrthryfel mawr ar draws Cymru.",
        "Roedd brawd Iorwerth, Morgan ab Owain, yn hy ac yn sydyn. Yn nryswch y blynyddoedd hynny cipiodd gastell Brynbuga a’i wneud ei hun yn arglwydd Caerllion, yr hen dref Rufeinig ar Wysg.[[cite:cb18-lloyd-gwynllwg]] Caerllion fu cartref y teulu am yr wyth deg mlynedd nesaf.",
        "Lladdwyd Morgan yn 1158, a bu farw gydag ef ei brif fardd, Gwrgant ap Rhys. Cymerodd ei frawd Iorwerth ei le a dal Caerllion dan nawdd y brenin.[[cite:cb18-lloyd-gwynllwg]]",
        "-> place-caerleon.html | Caerllion, cartref arglwyddi Gwynllŵg",
        "## Iorwerth a Hywel o Gaerllion",
        "Yn 1171 cymerodd Harri II, ar ei ffordd i Iwerddon, Gaerllion oddi ar Iorwerth ab Owain.[[cite:cb18-lloyd-caerleon]] Ni dderbyniodd Iorwerth hynny. Pan dorrodd y gwrthryfel mawr yn erbyn Harri allan yn 1173, gwelodd ei gyfle: ar 21 Gorffennaf adenillodd orthwr Caerllion, ac ar 16 Awst arweiniodd ei fab Hywel gyrch mawr i Went Is Coed a gyrhaeddodd furiau Cas-gwent.[[cite:cb18-lloyd-caerleon]] Mae’r cronicl yn ei adrodd â balchder. Cipiodd Iorwerth y dref trwy rym, dal y gwŷr a gadwai’r beili allanol, ac ildiwyd y castell yn bridwerth amdanynt. Mewn un diwrnod daeth Hywel â holl Went Is Coed dan ei law, ond y castell, a chymryd gwystlon o’i phrif wŷr.[[cite:cb18-brut-caerleon]] Yn gynnar yn 1175 collasant Gaerllion eto.[[cite:cb18-lloyd-caerleon]] Ond roedd gan Iorwerth gyfaill nerthol. Siaradodd yr Arglwydd Rhys, tywysog Deheubarth, o’i blaid, ac wedi’r cyngor mawr yng Nghaerloyw yn 1175 cafodd Iorwerth Gaerllion yn ôl, Dinas y Lleng yr oedd cymaint o chwant amdani.[[cite:cb18-lloyd-caerleon,cb18-brut-caerleon]] Yn y cyngor hwnnw, ar 29 Mehefin, safai Rhys ar ben tywysogion y De. Daeth saith gydag ef, ac Iorwerth oedd yr unig un nad oedd ynghlwm wrth Rhys trwy waed na phriodas. Safodd tywysog Deheubarth drosto er hynny.[[cite:cb18-lloyd-caerleon]]",
        "Daeth Hywel ab Iorwerth yn arglwydd Caerllion ar ôl ei dad, a dewisodd lwybr cymedrol, gan gadw heddwch â’r Goron.[[cite:cb18-lloyd-caerleon]] Yn 1184 a 1185 roedd yn un o chwech a gadwai gestyll Morgannwg a Gwynllŵg i’r brenin. Enwodd Gerallt Gymro ef ochr yn ochr â Dafydd ab Owain o Wynedd fel gŵr a enillodd ymddiriedaeth a pharch y ddwy bobl trwy ei degwch.[[cite:cb18-lloyd-caerleon]] Roedd hefyd yn sefydlydd. Yn 1179, mae’n debyg, sefydlodd abaty Sistersaidd Caerllion, a elwid wedyn yn Llantarnam. Ymsefydlodd ei fynaich yn Nant Teyrnon, ryw ddwy filltir o Gaerllion.[[cite:cb18-lloyd-caerleon,cb18-brut-caerleon]] Trwyddo cafodd y mynaich gwynion dir ym mhorfeydd mynydd Gwynllŵg, o amgylch Mynydd Islwyn.[[cite:cb18-lloyd-caerleon]] Roedd arglwyddi Cymreig Gwynllŵg yn noddwyr yr Eglwys yn ogystal â milwyr.",
        "## Morgan ap Hywel",
        "Tua 1210 dilynwyd Hywel gan ei fab Morgan ap Hywel, a lofnodai ei enw fel ‘Morgan de Karlion’, Morgan o Gaerllion.[[cite:cb18-lloyd-caerleon]] Roedd Morgan yn gynghreiriad i Lywelyn Fawr. Yn 1217 ymosododd yr Iarll Marsial, William Marshal, arno a dwyn oddi arno gartref ei deulu yng Nghaerllion.[[cite:cb18-lloyd-caerleon]] Mae’r cronicl yn rhoi’r rheswm: nid oedd y Cymry wedi derbyn yr heddwch a wnaed yn Lloegr.[[cite:cb18-brut-caerleon]]",
        "Ni pheidiodd Morgan â cheisio’i ennill yn ôl. Yn 1220 aeth i gyfraith yn erbyn yr Iarll Marsial am Gaerllion yn llys y brenin.[[cite:cb18-lloyd-caerleon]] Pan ddaeth Llywelyn i Gaerllion yn 1231, roedd Morgan yn dal y castell yn ei erbyn, gan obeithio y byddai ffafr y brenin yn ei ennill yn ôl i’w dŷ.[[cite:cb18-lloyd-caerleon]] Dinistriodd byddin y tywysog y dref, ond daliodd y castell, a chroesodd Llywelyn y mynyddoedd i Gastell-nedd, lle ymunodd arglwyddi Cymreig Morgannwg ag ef.[[cite:cb18-lloyd-caerleon]] Ni chafodd mohono’n ôl byth. Yn 1245 roedd Morgan yn dal i gael ei gadw allan o’r castell a roddodd iddo’i enw gan nerth y Marsialiaid.[[cite:cb18-lloyd-machen]]",
        "Felly aeth arglwyddi Caerllion yn arglwyddi Machen. Wedi colli Caerllion, y castell ar y creigiau uwchben Rhymni oedd eu cartref.[[cite:cb18-lloyd-machen,cb18-cadw-machen]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, cynghreiriad Morgan",
        "## Castell ar Ddwy Graig",
        "Saif y castell ar ymyl ddeheuol silff ar dir serth uwchben dyffryn Rhymni, a Mynydd Machen yn codi’n drawiadol i’r gogledd.[[cite:cb18-cadw-machen]] Defnyddiodd ei adeiladwyr ddau frigiad creigiog ochr yn ochr.",
        "Ar y graig ddwyreiniol safai gorthwr crwn bach, tua 10 metr ar draws. Mae dau ddarn o’i furiau tywodfaen yn dal i sefyll hyd at 2.2 metr o uchder, ac mae llithren geudy sgwâr yn rhedeg i lawr wyneb y clogwyn i’r de.[[cite:cb18-cadw-machen]] Caeai llenfur byr y bwlch rhwng y ddau frigiad. Ar gopa gwastad y graig orllewinol safai ail adeilad, tŵr petryal neu neuadd efallai, 12 metr o hyd a 7 metr o led.[[cite:cb18-cadw-machen]]",
        "Islaw’r creigiau roedd beili tua sgwâr. Mur wedi cwympo a chlawdd gwasgar o gerrig yw ei ochr orllewinol, sy’n rhedeg ymlaen tua’r gogledd-ddwyrain at ardd bwthyn modern; ar hyd y rhan fwyaf o’r ochr ogleddol dim ond llethrau isel sydd ar ôl. Clawdd caregog anferth dau i dri metr o uchder yw ei ochr ddwyreiniol, sy’n rhaid ei fod yn cuddio darn mawr o lenfur. Ger y canol mae sylfeini adeilad arall, o ddyddiad ansicr.[[cite:cb18-cadw-machen]] Barna Cadw y gall llawer fod wedi’i gladdu o hyd: muriau, lloriau a’r pethau a adawodd pobl ar eu hôl.[[cite:cb18-cadw-machen]]",
        "## Maredudd Gethin",
        "Pwy a’i cododd? Yn ôl traddodiad fe’i codwyd gan Faredudd Gethin, tywysog Gwynllŵg, cyn 1201.[[cite:cb18-cadw-machen]] Dyna pam y mae’n dwyn ei enw, Castell Meredydd. Daw’r cofnod uniongyrchol cyntaf amdano yn y 13eg ganrif, pan oedd yn gastell Morgan ap Hywel.[[cite:cb18-cadw-machen,cb18-brut-1236]]",
        "## 1236: Cipio Trwy Dwyll",
        "Yn 1236 daw’r castell i’r cronicl. Cofnoda Brut y Tywysogion i Gilbert, Iarll Penfro, gael castell Morgan ap Hywel ym Machen trwy dwyll. Yna, ‘gwedy y gadarnhau y datueraod drachefyn rac ofyn Llywelyn ab Iorwoerth’, wedi ei gadarnhau, rhoddodd ef yn ôl rhag ofn Llywelyn ab Iorwerth.[[cite:cb18-brut-1236]] Mae’r testun Cymraeg yn enwi’r lle ‘ymachein’, ym Machen; ysgrifennodd cyfieithydd 1860 Mechain trwy gamgymeriad, ond dengys Lloyd mai castell Morgan ym Machen ydoedd.[[cite:cb18-brut-1236,cb18-lloyd-machen]]",
        "Dengys yr hanes pa mor bell yr ymestynnai grym Llywelyn Fawr yn ei flynyddoedd olaf. Rhoddodd iarll mawr o’r Mers, o’r un teulu Marsial a ddaliai Gaerllion, gastell yn ôl a enillasai, dim ond am ei fod yn ofni beth a wnâi Tywysog Gwynedd.[[cite:cb18-brut-1236,cb18-lloyd-machen]] Mae’n ymddangos bod cyfeillgarwch Morgan â Llywelyn yn dal i’w amddiffyn.",
        "-> event-llywelyn-fawr-supreme.html | Llywelyn Fawr ar anterth ei rym",
        "## Maredudd ap Gruffudd, Arglwydd Machen",
        "Bu farw Morgan ap Hywel ychydig cyn 15 Mawrth 1248. Erbyn hynny daliai gwmwd Edlygion yng Ngwynllŵg a chwmwd Llebenydd yng Ngwent, ond nid Caerllion.[[cite:cb18-lloyd-machen]] Ei etifedd oedd ei ŵyr, Maredudd ap Gruffudd.",
        "I ddechrau bu amheuaeth a allai Maredudd etifeddu, ond yn 1251 ardystiodd esgob Llandaf o’i blaid. Yn ddiweddarach fe’i ceir yn dal un cwmwd, Edlygion, dan Iarll Caerloyw, ym ‘Machhein’.[[cite:cb18-lloyd-machen]] Dilynwyd Morgan o Gaerllion, ysgrifennodd J. E. Lloyd, ‘ym Machen gan ei ŵyr, Maredudd ap Gruffydd’.[[cite:cb18-lloyd-machen]]",
        "Roedd Maredudd yn un o sawl arglwydd Cymreig a gadwodd eu tiroedd ym mryniau Morgannwg a Gwent dan ieirll mawr teulu Clare. Yn Senghenydd, gwlad Ifor Bach, dilynwyd Rhys ap Gruffudd gan ei fab Gruffudd yn yr un blynyddoedd.[[cite:cb18-lloyd-machen]] Byw yr oeddynt ymhlith teuluoedd Normanaidd yr iseldir fel arglwyddi yn eu hawl eu hunain.[[cite:cb18-lloyd-machen]]",
        "-> person-ifor-bach.html | Ifor Bach o Senghenydd",
        "-> place-morgraig-castle.html | Castell Morgraig, ar grib Senghenydd",
        "## Teulu Clare a Fforest Machen",
        "Yn y diwedd aeth y castell o ddwylo’r Cymry. Erbyn canol y 13eg ganrif, medd Cadw, roedd wedi syrthio i deulu Clare, ieirll Caerloyw ac arglwyddi Morgannwg, trwy ryw ystryw gyfreithiol mae’n debyg.[[cite:cb18-cadw-machen]]",
        "Dan deulu Clare aeth y bryniau o’i gwmpas yn Fforest Machen, a gedwid yn dir hela, a gall peth o waith maen y castell berthyn i’r cyfnod diweddarach hwnnw.[[cite:cb18-cadw-machen]]",
        "-> place-castell-coch.html | Castell Coch, castell arall teulu Clare uwchben Caerdydd",
        "## Dyffryn Machen",
        "Pan deithiodd William Coxe trwy Sir Fynwy tua 1800, cafodd ddyffryn Machen yn ‘llecyn diarffordd’, hirgrwn ei ffurf, a’i fryniau’n rhannol wyrdd ac yn rhannol dan goedwigoedd trwchus. Ysgubai Rhymni, y ffin rhwng Sir Fynwy a Morgannwg, ar hyd y dyffryn, a safai’r bythynnod gwyn yma a thraw ar hyd y gwastad.[[cite:cb18-coxe-machen]] Roedd ochr serth Mynydd Machen bron dan odynau calch, a daliai’r mynydd lo, calchfaen ac ychydig o sinc a phlwm.[[cite:cb18-coxe-machen]]",
        "Ymwelodd Coxe hefyd â Phlas Machen, hen gartref teulu Morgan, ffermdy erbyn hynny. Roedd gan ei ystafell hela nenfwd o waith plastr cyfoethog, yn dangos Diana ymhlith partïon hela.[[cite:cb18-coxe-machen]] Roedd John Leland, yn nheyrnasiad Harri VIII, wedi ysgrifennu am ‘un arall o’r Morganiaid, yn byw wrth Rymni ym Machen, a chanddo dŷ teg’.[[cite:cb18-coxe-machen]] Claddwyd Morganiaid Machen, Tredegar a Rhiwperra mewn capel ar ochr ogleddol eglwys Machen.[[cite:cb18-coxe-machen]]",
        "Disgynnai Morganiaid Machen o Syr John Morgan, marchog y Bedd Sanctaidd, trwy ei drydydd mab Thomas. Yr olaf ohonynt i fyw ym Mhlas Machen, Thomas arall, a gododd yr ychwanegiadau i Dŷ Tredegar, ac wedi hynny gadawyd Plas Machen yn raddol.[[cite:cb18-coxe-machen]] Yn eglwys Machen mae llechen farmor yn cofio Syr William Morgan, a wnaed yn farchog y Baddon yn 1725, ac a fu farw yn 1731 yn ddim ond deg ar hugain oed.[[cite:cb18-coxe-machen]]",
        "-> place-ruperra-castle.html | Castell Rhiwperra, cartref y Morganiaid",
        "## Castell Machen Heddiw",
        "Cofrestrwyd y castell yn heneb hynafol ar 14 Chwefror 1973, ac mae wedi’i ddiogelu gan y gyfraith.[[cite:cb18-cadw-machen]] Barna Cadw ei fod o bwys cenedlaethol: mewn cyflwr da, crair pwysig o’r dirwedd ganoloesol, ac un o ddim ond ychydig gestyll carreg Cymreig yn ne Cymru.[[cite:cb18-cadw-machen]] Mae ei gerrig yn dal i sefyll ar eu creigiau uwchben Rhymni, cartref olaf tŷ Caradog ap Gruffudd, arglwyddi Gwynllŵg.",
        "## Rhagor i’w Ddarllen",
        "-> town-caerleon.html | Caerllion",
        "-> town-newport.html | Casnewydd",
        "-> town-caerphilly.html | Caerffili",
        "-> person-cadog.html | Sant Cadog, mab Gwynllyw",
    ])


LONG["colwyn-castle"] = dict(
    en=[
        "In the green hills of Elfael, between the Wye and the uplands of Radnor, the little Colwyn brook runs down towards the river Edw. Beside it, on the Forest Farm, lie the deep ditches and banks of Colwyn Castle.[[cite:cb18-will-colwyn]] Today it is a quiet place of grass and trees. Eight hundred years ago it was ‘the principal fortress of Upper Elfael’, fought over by Norman lords and Welsh princes.[[cite:cb18-lloyd-elfael]] The Lord Rhys took it and burned it in his last great campaign, and in 1215 it came back into Welsh hands with the whole of Elfael.[[cite:cb18-brut-colwyn,cb18-lloyd-elfael]] Its name still lives in the old hundred of Colwyn.[[cite:cb18-lewis-colwyn]]",
        "|| Stands | On the Forest Farm, beside the Colwyn brook, in the parish of Llansantffraed-in-Elfael[[cite:cb18-will-colwyn,cb18-lewis-colwyn]]",
        "|| First named | 1144, when the chronicle says it was repaired[[cite:cb18-brut-colwyn]]",
        "|| Taken | By the Lord Rhys in 1196, who burned it[[cite:cb18-brut-colwyn,cb18-lloyd-elfael]]",
        "|| Held by the Cymry | From 1215, under Gwallter ab Einion Clud[[cite:cb18-brut-colwyn,cb18-lloyd-elfael]]",
        "|| Kind | Earthwork castle with deep ditches and an outer enclosure of about ten acres[[cite:cb18-will-colwyn]]",
        "## Elfael, Between the Wye and the Radnor Hills",
        "Elfael was a cantref of the middle March, lying between the Wye and the hills of Radnor. It had two commotes. The upper one was held from the castle in the valley of the Colwyn, the lower one from Painscastle, and the two are still known as the hundreds of Colwyn and Painscastle.[[cite:cb18-lloyd-elfael]]",
        "The land had its own Welsh rulers. In the 12th century the sons of Madog ab Idnerth led the Cymry of this country.[[cite:cb18-lloyd-elfael]] One of them, Einion Clud of Elfael, married a daughter of the Lord Rhys, the great prince of Deheubarth.[[cite:cb18-lloyd-elfael]] His son Einion ab Einion Clud, known as Einion o’r Porth, followed him in 1177, and he too was tied to Rhys by marriage.[[cite:cb18-lloyd-elfael]] Elfael stood in the circle of princes who looked to the Lord Rhys as their leader.",
        "In 1175 that circle was seen by all. Rhys went to the king’s court at Gloucester, and he took with him all the princes of the South. Among them, the chronicle says, was ‘Einon Clud of Elvael, his son in law by his daughter’.[[cite:cb18-brut-1175]] They all came home in peace with Rhys, who was then ‘the most beloved friend of the king’.[[cite:cb18-brut-1175]] For a few years Elfael was safe under its own lords, sheltered by the greatest prince in Wales.",
        "Those were years of building and of faith. In 1176 the Cistercian monks came back to Cwm Hir, and Einion Clud gave them help, with the gift of Carnaff in Lower Elfael.[[cite:cb18-lloyd-elfael-1188]] Enoch, the first abbot of Ystrad Marchell, even set out to found a house of Cistercian nuns for Welsh women at Llansantffraid in Elfael, the very parish where Colwyn stands, though nothing more is heard of it.[[cite:cb18-lloyd-elfael-1188]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "## First Mention: 1144",
        "The castle first appears in the chronicle in 1144. That year, Brut y Tywysogion says, Hugh son of Ralph repaired the castle of Cymaron and conquered Maelienydd the second time, ‘and then the castle of Colwyn was repaired, and Elvael a second time was subjected to the French’.[[cite:cb18-brut-colwyn]]",
        "A castle that had to be repaired was already old by 1144. J. E. Lloyd read the passage as proof that in the troubled years of King Stephen the Cymry of Elfael and Maelienydd, led by Madog ab Idnerth and his sons, had won their country back, so that Hugh Mortimer had to conquer it again.[[cite:cb18-lloyd-elfael]] G. T. Clark gave a slightly different account: Castell Colwyn was fortified by the Earl of Chester in 1143.[[cite:cb18-clark-colwyn]] Either way, the castle was a prize won and lost and won again.",
        "-> place-cefnllys-castle.html | Cefnllys, the Mortimer castle of Maelienydd",
        "## The Archbishop Comes to Elfael, 1188",
        "In the spring of 1188 Archbishop Baldwin rode through Wales to preach the Crusade, with Gerald of Wales beside him. Their road ran through Radnor and Elfael, then on through Brecknock and the South.[[cite:cb18-lloyd-elfael-1188]] At Radnor the Lord Rhys himself came to meet them, and Lloyd saw in this a sign of his authority over the lords of Elfael and Maelienydd.[[cite:cb18-lloyd-elfael-1188]]",
        "About three thousand well-armed men took the cross on that journey. Among them was Einion ab Einion Clud, the lord of Elfael.[[cite:cb18-lloyd-elfael-1188]] So the lord of the Colwyn valley stood with the princes of the South, ready to go to the far side of the world.",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## William de Breos and the Two Castles",
        "In 1191 Einion o’r Porth died. William de Breos, lord of Brecon and Radnor, took the chance and seized Elfael.[[cite:cb18-lloyd-elfael]] He built two castles to hold it. One stood in the valley of the Colwyn for Upper Elfael. The other, which the Welsh called Castell Paen, Payn’s Castle, stood in the valley of the Machawy for Lower Elfael.[[cite:cb18-lloyd-elfael]]",
        "Painscastle was the stronger. In 1195 William’s wife, Maud of St Valery, defended it stoutly against a Welsh attack, and the English came to call it Castle Maud after her.[[cite:cb18-lloyd-elfael]] With Colwyn and Painscastle William could link his lands at Radnor with his lands at Brecon.[[cite:cb18-lloyd-elfael]]",
        "## The Lord Rhys Burns Colwyn, 1196",
        "In 1196 the Lord Rhys, now an old man, raised his banner for one last great campaign. Lloyd wrote that it ‘would show that his eye was not dim nor his natural force abated’.[[cite:cb18-lloyd-elfael]] First he burned the town of Carmarthen. Then he gathered a great host from all parts of the South and crossed the highlands of Builth.[[cite:cb18-lloyd-elfael]]",
        "His first target was Colwyn. The chronicle says that he came ‘with a vast army of his own men, and of the men of other lords, who were joined with him, to attack the castle of Colwyn, and compel it to surrender; and having obtained it, he burned it’.[[cite:cb18-brut-colwyn]] Lloyd called it ‘the principal fortress of Upper Elfael, a district which had been seized by William de Breos’.[[cite:cb18-lloyd-elfael]]",
        "From Colwyn the army poured over the heights of Radnor Forest and burned Radnor. Roger Mortimer and Hugh de Say brought their armoured horsemen against the Welsh in a nearby valley. ‘And when the magnanimous Rhys observed this, he accoutred himself, like a lion of furious heart, with a mighty hand, and gallantly attacked his enemies, and turned them to flight.’[[cite:cb18-brut-colwyn]] Forty of their knights fell, with many foot soldiers.[[cite:cb18-lloyd-elfael]]",
        "Then Rhys turned to Painscastle. With missiles and siege engines he forced it to surrender. William de Breos offered terms, and Rhys made peace with him and let the castle go.[[cite:cb18-brut-colwyn,cb18-lloyd-elfael]] Colwyn, burned and broken, was left as a sign that the prince of Deheubarth could reach into the heart of the March.",
        "-> battle-radnor.html | Radnor, 1196: the Lord Rhys’s last great campaign",
        "-> battle-the-lord-rhys-takes-the-castles.html | The Lord Rhys takes the castles",
        "## Gwenwynwyn at Painscastle, 1198",
        "The Lord Rhys died in 1197. The chronicle mourned him as ‘the head and shield and strength of the South and of all Wales, and the hope and defence of all the tribes of the Britons’.[[cite:cb18-brut-1197]] But the fight for Elfael went on without him.",
        "In the summer of 1198 Gwenwynwyn, prince of Powys, made a great plan. The chronicle says that he meant to restore to the Cymry ‘their ancient rights … their original property, and their boundaries’, and all the princes of Wales agreed with him.[[cite:cb18-brut-1197]] He chose Painscastle as his target, for he saw it as the most dangerous of all the new English holds on Welsh land.[[cite:cb18-lloyd-elfael-1188]] In July 1198 he besieged Painscastle with a great army. Very many men of Gwynedd marched with him, ‘willing allies in this patriotic enterprise’, as Lloyd wrote.[[cite:cb18-lloyd-elfael]] For nearly three weeks the Welsh fought against the castle without siege engines.[[cite:cb18-brut-1197]] The English freed Gruffudd ap Rhys and sent him to make peace, but the Cymry would not take peace from them.[[cite:cb18-brut-1197]] On 13 August the justiciar Geoffrey fitz Peter attacked the Welsh host, drawn up in three divisions of foot, horse and both together, and scattered it.[[cite:cb18-lloyd-elfael,cb18-lloyd-elfael-1188]] Anarawd ab Einion, Rhirid ab Iestyn and Rhodri ab Hywel fell that day.[[cite:cb18-brut-1197]] For a time Elfael stayed with the house of Breos.",
        "-> battle-painscastle.html | Painscastle, where the princes fought for Elfael",
        "-> person-gwenwynwyn.html | Gwenwynwyn, prince of Powys",
        "## Maud’s Castle?",
        "Which castle was Castle Maud? The old writers thought it was Colwyn. Camden said so, and Clark repeated it, calling the place ‘Castell Colwyn or Mauds Castle’.[[cite:cb18-clark-colwyn,cb18-lloyd-elfael]] Jonathan Williams, the historian of Radnorshire, told the same story, that the castle was named Maud’s Castle in honour of William de Breos’s wife.[[cite:cb18-will-colwyn]]",
        "Lloyd went back to the English and Welsh chronicles for the years 1198 and 1231, and he showed that ‘Matildis castrum’, Maud’s Castle, was really Painscastle.[[cite:cb18-lloyd-elfael]] Colwyn kept its own name, taken, as Williams said, from ‘a small brook that runs at the foot of it’.[[cite:cb18-will-colwyn]]",
        "## Back to the Cymry, 1215",
        "In 1215 the barons rose against King John, and the Breos family joined the Welsh against him. Bishop Giles de Breos won back Brecon, Hay, Radnor, Builth and Blaenllyfni for his family.[[cite:cb18-lloyd-elfael]] His brother Reginald sealed the alliance by marrying Gwladus Ddu, the daughter of Llywelyn the Great.[[cite:cb18-lloyd-elfael]]",
        "Elfael was not forgotten. The chronicle says that Giles left Painscastle, ‘and the castle of Colwyn, and the cantrev of Elvael attached to them’, to Gwallter, son of Einion Clud, ‘who had subdued them’.[[cite:cb18-brut-colwyn]] So Elfael, once the theatre of bloody strife, was held by the Cymry once more, under a prince of the old line of Elfael.[[cite:cb18-lloyd-elfael]]",
        "-> person-gwladus-ddu.html | Gwladus Ddu, daughter of Llywelyn",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "## Llywelyn ap Gruffudd and Elfael",
        "The struggle went on through the 13th century. In 1231 Henry III’s army settled at Painscastle and rebuilt its old timber defences in stone and mortar.[[cite:cb18-lloyd-elfael-later]] A generation later, the Prince of Wales came. On 17 July 1260 the castle of Builth fell to the Welsh, and Elfael lay open to Llywelyn ap Gruffudd’s men. Its Welsh lord did homage to the prince, and his son, held as a hostage, was set free.[[cite:cb18-lloyd-elfael-later]]",
        "After the death of its English lord Roger Tony in 1264, Llywelyn kept Elfael in his own hands, for the heir, Ralph Tony, was still a boy. He held it, with Builth and Gwerthrynion, without much difficulty, until he was driven out in 1276.[[cite:cb18-lloyd-elfael-later]] When the war of 1276 and 1277 came, Ralph Tony won Elfael for himself.[[cite:cb18-lloyd-elfael-later]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> place-builth-castle.html | Builth Castle",
        "## The Later Castle",
        "Colwyn did not vanish with the princes. Samuel Lewis believed that the castle whose remains he saw was built here in 1242 by Ralph Mortimer, on the site of an older camp, to guard his new lordship.[[cite:cb18-lewis-colwyn]] The chronicle shows that a castle stood on the Colwyn a hundred years before that, so Lewis’s date may be for a rebuilding.[[cite:cb18-brut-colwyn,cb18-lewis-colwyn]]",
        "In the war of Owain Glyndŵr, the castles of Wales and the March were strengthened and put in the hands of trusted men. Painscastle and ‘Royll (Elvel or Colwyn)’ were given to Thomas, Earl of Warwick.[[cite:cb18-jones-1403]] Owain’s rising had made even this quiet corner of Elfael a place to be guarded.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## What Remains",
        "Jonathan Williams described the site in the early 1800s. The castle was ringed by a deep, wide ditch, which in places still held water. Its outer bank enclosed about ten acres, and the western part, at least five acres, had been turned into a cornfield.[[cite:cb18-will-colwyn]] A little to the south-west, on the same farm, near the fork of a wooded dingle, stood another mound with a deep ditch and a high rampart. From it the castle and three outposts, Bryn-llwyd, Cwm-Boltwr and Craig-fawr, could all be seen.[[cite:cb18-will-colwyn]]",
        "Lewis saw only ‘slight vestiges’: the old lines of defence, and a mound covered with underwood and fir trees.[[cite:cb18-lewis-colwyn]] Nearby, a barrow opened in his day held a rough urn with burnt bones, and Williams told of two large embossed earthen jars found in a barrow by the river Edw.[[cite:cb18-lewis-colwyn,cb18-will-colwyn]] People had lived and buried their dead in this valley long before any castle.",
        "Williams also traced an old road, which he took to be Roman, from Llechryd on the Wye past Llanelwedd, running ‘in a straight line to Colwyn Castle’ and on towards the river Arrow.[[cite:cb18-will-colwyn]] Whoever first chose the place, it stood on a road that people had used for a very long time.",
        "## The Hundred of Colwyn",
        "When Radnorshire was divided into hundreds, the upper commote of Elfael became the hundred of Colwyn, named after the castle.[[cite:cb18-lewis-colwyn,cb18-lloyd-elfael]] It took in ten parishes.[[cite:cb18-will-colwyn]] So, long after its walls had fallen, the fortress on the little Colwyn brook gave its name to a whole stretch of country between the Wye and the hills.",
        "## More to Read",
        "-> place-hay-castle.html | Hay Castle, another Breos castle",
        "-> place-cefnllys-castle.html | Cefnllys Castle",
        "-> town-builth-wells.html | Builth Wells",
        "-> town-llandrindod-wells.html | Llandrindod Wells",
    ],
    cy=[
        "Ym mryniau gwyrdd Elfael, rhwng Gwy ac ucheldir Maesyfed, mae nant fechan Colwyn yn rhedeg i lawr tua afon Edw. Wrth ei hochr, ar fferm y Fforest, mae ffosydd dwfn a chloddiau Castell Colwyn.[[cite:cb18-will-colwyn]] Heddiw mae’n lle tawel o laswellt a choed. Wyth gan mlynedd yn ôl hwn oedd ‘prif gaer Elfael Uwch Mynydd’, y bu arglwyddi Normanaidd a thywysogion Cymru’n ymladd amdani.[[cite:cb18-lloyd-elfael]] Cipiodd yr Arglwydd Rhys ef a’i losgi yn ei ymgyrch fawr olaf, ac yn 1215 daeth yn ôl i ddwylo’r Cymry gydag Elfael gyfan.[[cite:cb18-brut-colwyn,cb18-lloyd-elfael]] Mae ei enw’n dal yn fyw yn hen gantref Colwyn.[[cite:cb18-lewis-colwyn]]",
        "|| Saif | Ar fferm y Fforest, wrth nant Colwyn, ym mhlwyf Llansanffraid-yn-Elfael[[cite:cb18-will-colwyn,cb18-lewis-colwyn]]",
        "|| Enwir gyntaf | 1144, pan ddywed y cronicl iddo gael ei atgyweirio[[cite:cb18-brut-colwyn]]",
        "|| Cipiwyd | Gan yr Arglwydd Rhys yn 1196, a’i llosgodd[[cite:cb18-brut-colwyn,cb18-lloyd-elfael]]",
        "|| Yn nwylo’r Cymry | O 1215, dan Wallter ab Einion Clud[[cite:cb18-brut-colwyn,cb18-lloyd-elfael]]",
        "|| Math | Castell o wrthgloddiau â ffosydd dwfn a chlos allanol o tua deg erw[[cite:cb18-will-colwyn]]",
        "## Elfael, Rhwng Gwy a Bryniau Maesyfed",
        "Cantref yng nghanol y Mers oedd Elfael, rhwng Gwy a bryniau Maesyfed. Roedd iddo ddau gwmwd. Delid yr uchaf o’r castell yn nyffryn Colwyn, a’r isaf o Gastell Paen, ac adwaenir y ddau o hyd fel cantrefi Colwyn a Chastell Paen.[[cite:cb18-lloyd-elfael]]",
        "Roedd gan y wlad ei llywodraethwyr Cymreig ei hun. Yn y 12fed ganrif meibion Madog ab Idnerth a arweiniai Gymry’r wlad hon.[[cite:cb18-lloyd-elfael]] Priododd un ohonynt, Einion Clud o Elfael, ferch i’r Arglwydd Rhys, tywysog mawr Deheubarth.[[cite:cb18-lloyd-elfael]] Dilynwyd ef yn 1177 gan ei fab Einion ab Einion Clud, a elwid Einion o’r Porth, ac roedd yntau hefyd ynghlwm wrth Rhys trwy briodas.[[cite:cb18-lloyd-elfael]] Safai Elfael yng nghylch y tywysogion a edrychai at yr Arglwydd Rhys fel eu harweinydd.",
        "Yn 1175 gwelodd pawb y cylch hwnnw. Aeth Rhys i lys y brenin yng Nghaerloyw, ac aeth â holl dywysogion y De gydag ef. Yn eu plith, medd y cronicl, roedd ‘Einion Clud o Elfael, ei ddaw trwy ei ferch’.[[cite:cb18-brut-1175]] Daethant oll adref mewn heddwch gyda Rhys, a oedd bryd hynny’n ‘gyfaill anwylaf y brenin’.[[cite:cb18-brut-1175]] Am rai blynyddoedd roedd Elfael yn ddiogel dan ei harglwyddi ei hun, dan gysgod tywysog mwyaf Cymru.",
        "Roedd y rheini’n flynyddoedd o adeiladu ac o ffydd. Yn 1176 daeth y mynachod Sistersaidd yn ôl i Gwm Hir, a rhoddodd Einion Clud help iddynt, gyda rhodd Carnaff yn Elfael Is Mynydd.[[cite:cb18-lloyd-elfael-1188]] Aeth Enoch, abad cyntaf Ystrad Marchell, ati hyd yn oed i sefydlu tŷ o leianod Sistersaidd i Gymraësau yn Llansanffraid yn Elfael, yr union blwyf lle saif Colwyn, er na chlywir rhagor amdano.[[cite:cb18-lloyd-elfael-1188]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "## Y Sôn Cyntaf: 1144",
        "Daw’r castell i’r cronicl gyntaf yn 1144. Y flwyddyn honno, medd Brut y Tywysogion, atgyweiriodd Huw fab Ralff gastell Cymaron a goresgyn Maelienydd yr eilwaith, ‘ac yna atgyweiriwyd castell Colwyn, a darostyngwyd Elfael i’r Ffrainc yr eilwaith’.[[cite:cb18-brut-colwyn]]",
        "Roedd castell yr oedd rhaid ei atgyweirio eisoes yn hen erbyn 1144. Darllenodd J. E. Lloyd y darn fel prawf bod Cymry Elfael a Maelienydd, dan arweiniad Madog ab Idnerth a’i feibion, wedi ennill eu gwlad yn ôl ym mlynyddoedd cythryblus y Brenin Steffan, fel bod rhaid i Huw Mortimer ei choncro eto.[[cite:cb18-lloyd-elfael]] Rhoddodd G. T. Clark hanes ychydig yn wahanol: cryfhawyd Castell Colwyn gan Iarll Caer yn 1143.[[cite:cb18-clark-colwyn]] Y naill ffordd neu’r llall, roedd y castell yn wobr a enillwyd ac a gollwyd ac a enillwyd eto.",
        "-> place-cefnllys-castle.html | Cefnllys, castell teulu Mortimer ym Maelienydd",
        "## Yr Archesgob yn Dod i Elfael, 1188",
        "Yng ngwanwyn 1188 marchogodd yr Archesgob Baldwin trwy Gymru i bregethu’r Groesgad, gyda Gerallt Gymro wrth ei ochr. Âi eu ffordd trwy Faesyfed ac Elfael, yna ymlaen trwy Frycheiniog a’r De.[[cite:cb18-lloyd-elfael-1188]] Ym Maesyfed daeth yr Arglwydd Rhys ei hun i’w cyfarfod, a gwelodd Lloyd yn hyn arwydd o’i awdurdod dros arglwyddi Elfael a Maelienydd.[[cite:cb18-lloyd-elfael-1188]]",
        "Cymerodd tua thair mil o wŷr arfog y groes ar y daith honno. Yn eu plith roedd Einion ab Einion Clud, arglwydd Elfael.[[cite:cb18-lloyd-elfael-1188]] Felly safai arglwydd dyffryn Colwyn gyda thywysogion y De, yn barod i fynd i ben draw’r byd.",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Gwilym de Breos a’r Ddau Gastell",
        "Yn 1191 bu farw Einion o’r Porth. Cymerodd Gwilym de Breos, arglwydd Brycheiniog a Maesyfed, ei gyfle a chipio Elfael.[[cite:cb18-lloyd-elfael]] Cododd ddau gastell i’w dal. Safai un yn nyffryn Colwyn i Elfael Uwch Mynydd. Safai’r llall, a alwai’r Cymry’n Gastell Paen, yn nyffryn Machawy i Elfael Is Mynydd.[[cite:cb18-lloyd-elfael]]",
        "Castell Paen oedd y cryfaf. Yn 1195 amddiffynnodd gwraig Gwilym, Maud de St Valery, ef yn gadarn yn erbyn ymosodiad gan y Cymry, a daeth y Saeson i’w alw’n Gastell Matilda ar ei hôl.[[cite:cb18-lloyd-elfael]] Gyda Cholwyn a Chastell Paen gallai Gwilym gysylltu ei diroedd ym Maesyfed â’i diroedd ym Mrycheiniog.[[cite:cb18-lloyd-elfael]]",
        "## Yr Arglwydd Rhys yn Llosgi Colwyn, 1196",
        "Yn 1196 cododd yr Arglwydd Rhys, yn hen ŵr erbyn hyn, ei faner am un ymgyrch fawr olaf. Ysgrifennodd Lloyd y byddai’n dangos ‘nad oedd ei lygad wedi pylu na’i nerth naturiol wedi lleihau’.[[cite:cb18-lloyd-elfael]] Yn gyntaf llosgodd dref Caerfyrddin. Yna casglodd lu mawr o bob rhan o’r De a chroesi ucheldir Buallt.[[cite:cb18-lloyd-elfael]]",
        "Colwyn oedd ei nod cyntaf. Dywed y cronicl iddo ddod ‘â byddin enfawr o’i wŷr ei hun, ac o wŷr arglwyddi eraill a ymunasai ag ef, i ymosod ar gastell Colwyn a’i orfodi i ildio; ac wedi ei gael, fe’i llosgodd’.[[cite:cb18-brut-colwyn]] Galwodd Lloyd ef yn ‘brif gaer Elfael Uwch Mynydd, ardal a gipiwyd gan Wilym de Breos’.[[cite:cb18-lloyd-elfael]]",
        "O Golwyn tywalltodd y fyddin dros ucheldir Fforest Maesyfed a llosgi Maesyfed. Daeth Roger Mortimer a Hugh de Say â’u marchogion arfog yn erbyn y Cymry mewn dyffryn cyfagos. ‘A phan welodd y Rhys mawrfrydig hyn, fe’i harfogodd ei hun, fel llew o galon gynddeiriog, â llaw nerthol, ac ymosod yn wrol ar ei elynion, a’u gyrru ar ffo.’[[cite:cb18-brut-colwyn]] Syrthiodd deugain o’u marchogion, gyda llawer o wŷr traed.[[cite:cb18-lloyd-elfael]]",
        "Yna trodd Rhys at Gastell Paen. Â thaflegrau a pheiriannau gwarchae gorfododd ef i ildio. Cynigiodd Gwilym de Breos delerau, a gwnaeth Rhys heddwch ag ef a gollwng y castell.[[cite:cb18-brut-colwyn,cb18-lloyd-elfael]] Gadawyd Colwyn, wedi’i losgi a’i ddryllio, yn arwydd y gallai tywysog Deheubarth gyrraedd i galon y Mers.",
        "-> battle-radnor.html | Maesyfed, 1196: ymgyrch fawr olaf yr Arglwydd Rhys",
        "-> battle-the-lord-rhys-takes-the-castles.html | Yr Arglwydd Rhys yn cipio’r cestyll",
        "## Gwenwynwyn yng Nghastell Paen, 1198",
        "Bu farw’r Arglwydd Rhys yn 1197. Galarodd y cronicl amdano fel ‘pen a tharian a nerth y De a Chymru oll, a gobaith ac amddiffyn holl lwythau’r Brytaniaid’.[[cite:cb18-brut-1197]] Ond parhaodd y frwydr am Elfael hebddo.",
        "Yn haf 1198 lluniodd Gwenwynwyn, tywysog Powys, gynllun mawr. Dywed y cronicl ei fod am adfer i’r Cymry ‘eu hen hawliau … eu priod dir, a’u terfynau’, a chytunodd holl dywysogion Cymru ag ef.[[cite:cb18-brut-1197]] Dewisodd Gastell Paen yn nod, gan ei weld fel y peryclaf o holl gadarnleoedd newydd y Saeson ar dir Cymru.[[cite:cb18-lloyd-elfael-1188]] Yng Ngorffennaf 1198 gwarchaeodd ar Gastell Paen â byddin fawr. Gorymdeithiodd llawer iawn o wŷr Gwynedd gydag ef, ‘cynghreiriaid parod yn y fenter wladgarol hon’, fel yr ysgrifennodd Lloyd.[[cite:cb18-lloyd-elfael]] Am bron dair wythnos ymladdodd y Cymry yn erbyn y castell heb beiriannau gwarchae.[[cite:cb18-brut-1197]] Rhyddhaodd y Saeson Ruffudd ap Rhys a’i anfon i wneud heddwch, ond ni fynnai’r Cymry dderbyn heddwch ganddynt.[[cite:cb18-brut-1197]] Ar 13 Awst ymosododd yr ustus Geoffrey fitz Peter ar lu’r Cymry, a drefnwyd yn dair adran o wŷr traed, marchogion a’r ddau ynghyd, a’i wasgaru.[[cite:cb18-lloyd-elfael,cb18-lloyd-elfael-1188]] Syrthiodd Anarawd ab Einion, Rhirid ab Iestyn a Rhodri ab Hywel y diwrnod hwnnw.[[cite:cb18-brut-1197]] Am gyfnod arhosodd Elfael gyda thŷ Breos.",
        "-> battle-painscastle.html | Castell Paen, lle bu’r tywysogion yn ymladd am Elfael",
        "-> person-gwenwynwyn.html | Gwenwynwyn, tywysog Powys",
        "## Castell Matilda?",
        "Pa gastell oedd Castell Matilda? Credai’r hen awduron mai Colwyn ydoedd. Dywedodd Camden hynny, ac fe’i hailadroddodd Clark, gan alw’r lle’n ‘Castell Colwyn or Mauds Castle’.[[cite:cb18-clark-colwyn,cb18-lloyd-elfael]] Adroddodd Jonathan Williams, hanesydd Sir Faesyfed, yr un stori, sef i’r castell gael ei enwi’n Gastell Matilda er anrhydedd i wraig Gwilym de Breos.[[cite:cb18-will-colwyn]]",
        "Aeth Lloyd yn ôl at groniclau Lloegr a Chymru am y blynyddoedd 1198 a 1231, a dangos mai Castell Paen mewn gwirionedd oedd ‘Matildis castrum’, Castell Matilda.[[cite:cb18-lloyd-elfael]] Cadwodd Colwyn ei enw ei hun, a gafodd, fel y dywedodd Williams, o ‘nant fechan sy’n rhedeg wrth ei droed’.[[cite:cb18-will-colwyn]]",
        "## Yn Ôl i’r Cymry, 1215",
        "Yn 1215 cododd y barwniaid yn erbyn y Brenin John, ac ymunodd teulu Breos â’r Cymry yn ei erbyn. Enillodd yr Esgob Giles de Breos Aberhonddu, y Gelli, Maesyfed, Llanfair-ym-Muallt a Blaenllyfni yn ôl i’w deulu.[[cite:cb18-lloyd-elfael]] Seliodd ei frawd Reginald y gynghrair trwy briodi Gwladus Ddu, merch Llywelyn Fawr.[[cite:cb18-lloyd-elfael]]",
        "Nid anghofiwyd Elfael. Dywed y cronicl i Giles adael Castell Paen, ‘a chastell Colwyn, a chantref Elfael a berthynai iddynt’, i Wallter ab Einion Clud, ‘a’u darostyngasai’.[[cite:cb18-brut-colwyn]] Felly daliwyd Elfael, a fu unwaith yn faes ymryson gwaedlyd, gan y Cymry unwaith eto, dan dywysog o hen linach Elfael.[[cite:cb18-lloyd-elfael]]",
        "-> person-gwladus-ddu.html | Gwladus Ddu, merch Llywelyn",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Llywelyn ap Gruffudd ac Elfael",
        "Parhaodd yr ymdrech trwy’r 13eg ganrif. Yn 1231 arhosodd byddin Harri III yng Nghastell Paen ac ailgodi ei hen amddiffynfeydd pren mewn carreg a morter.[[cite:cb18-lloyd-elfael-later]] Genhedlaeth yn ddiweddarach daeth Tywysog Cymru. Ar 17 Gorffennaf 1260 syrthiodd castell Llanfair-ym-Muallt i’r Cymry, ac roedd Elfael yn agored i wŷr Llywelyn ap Gruffudd. Gwnaeth ei harglwydd Cymreig wrogaeth i’r tywysog, a rhyddhawyd ei fab, a fu’n wystl.[[cite:cb18-lloyd-elfael-later]]",
        "Wedi marw ei harglwydd Seisnig Roger Tony yn 1264, cadwodd Llywelyn Elfael yn ei law ei hun, gan mai bachgen oedd yr etifedd, Ralph Tony. Daliodd hi, gyda Llanfair-ym-Muallt a Gwrtheyrnion, heb fawr o drafferth, nes ei yrru allan yn 1276.[[cite:cb18-lloyd-elfael-later]] Pan ddaeth rhyfel 1276 a 1277, enillodd Ralph Tony Elfael iddo’i hun.[[cite:cb18-lloyd-elfael-later]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> place-builth-castle.html | Castell Llanfair-ym-Muallt",
        "## Y Castell Diweddarach",
        "Ni ddiflannodd Colwyn gyda’r tywysogion. Credai Samuel Lewis i’r castell y gwelodd ef ei olion gael ei godi yma yn 1242 gan Ralph Mortimer, ar safle gwersyll hŷn, i warchod ei arglwyddiaeth newydd.[[cite:cb18-lewis-colwyn]] Dengys y cronicl fod castell yn sefyll ar y Colwyn gan mlynedd cyn hynny, felly efallai mai ailgodi yw dyddiad Lewis.[[cite:cb18-brut-colwyn,cb18-lewis-colwyn]]",
        "Yn rhyfel Owain Glyndŵr cryfhawyd cestyll Cymru a’r Mers a’u rhoi yn nwylo dynion dibynadwy. Rhoddwyd Castell Paen a ‘Royll (Elvel or Colwyn)’ i Thomas, Iarll Warwick.[[cite:cb18-jones-1403]] Roedd gwrthryfel Owain wedi gwneud hyd yn oed y gornel dawel hon o Elfael yn lle i’w warchod.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Yr Hyn Sy’n Aros",
        "Disgrifiodd Jonathan Williams y safle yn nechrau’r 1800au. Roedd ffos ddofn a llydan o amgylch y castell, a ddaliai ddŵr mewn mannau o hyd. Amgaeai ei glawdd allanol tua deg erw, a’r rhan orllewinol, o leiaf bum erw, wedi’i throi’n gae ŷd.[[cite:cb18-will-colwyn]] Ychydig i’r de-orllewin, ar yr un fferm, ger fforch cwm coediog, safai twmpath arall â ffos ddofn a rhagfur uchel. Oddi arno gellid gweld y castell a thri allbost, Bryn-llwyd, Cwm-Boltwr a Chraig-fawr.[[cite:cb18-will-colwyn]]",
        "Ni welodd Lewis ond ‘olion bychain’: yr hen linellau amddiffyn, a thwmpath dan brysgwydd a ffynidwydd.[[cite:cb18-lewis-colwyn]] Gerllaw, cafwyd wrn garw ag esgyrn llosg mewn crug a agorwyd yn ei ddydd, ac adroddodd Williams am ddwy jar bridd fawr addurnedig a gafwyd mewn crug wrth afon Edw.[[cite:cb18-lewis-colwyn,cb18-will-colwyn]] Roedd pobl wedi byw a chladdu eu meirw yn y dyffryn hwn ymhell cyn unrhyw gastell.",
        "Olrheiniodd Williams hefyd hen ffordd, a dybiai’n Rufeinig, o Lechryd ar Wy heibio i Lanelwedd, yn rhedeg ‘mewn llinell syth i Gastell Colwyn’ ac ymlaen tua afon Arwy.[[cite:cb18-will-colwyn]] Pwy bynnag a ddewisodd y lle gyntaf, safai ar ffordd a ddefnyddiwyd gan bobl ers amser maith iawn.",
        "## Cantref Colwyn",
        "Pan rannwyd Sir Faesyfed yn gantrefi, aeth cwmwd uchaf Elfael yn gantref Colwyn, a enwyd ar ôl y castell.[[cite:cb18-lewis-colwyn,cb18-lloyd-elfael]] Roedd deg plwyf ynddo.[[cite:cb18-will-colwyn]] Felly, ymhell wedi i’w furiau syrthio, rhoddodd y gaer ar nant fechan Colwyn ei henw i ddarn cyfan o wlad rhwng Gwy a’r bryniau.",
        "## Rhagor i’w Ddarllen",
        "-> place-hay-castle.html | Castell y Gelli, castell arall teulu Breos",
        "-> place-cefnllys-castle.html | Castell Cefnllys",
        "-> town-builth-wells.html | Llanfair-ym-Muallt",
        "-> town-llandrindod-wells.html | Llandrindod",
    ])


PLACES = [
    ("carndochan-castle", "Carndochan Castle", "Castell Carndochan", "medieval", 52.86095, -3.71403, "13th century", "castle", "",
     "A stone castle of the princes of Gwynedd on a crag above the Lliw near Llanuwchllyn, with long D-shaped towers like those of Castell y Bere, built to hold Penllyn, probably by Llywelyn the Great.",
     "Castell carreg tywysogion Gwynedd ar graig uwchben Lliw ger Llanuwchllyn, â thyrau hir ar ffurf D fel rhai Castell y Bere, a godwyd i ddal Penllyn, gan Lywelyn Fawr yn ôl pob tebyg."),
    ("castell-dinas-talgarth", "Castell Dinas", "Castell Dinas", "medieval", 51.9636, -3.19653, "by 1233", "castle", "",
     "The hilltop castle south of Talgarth that guarded the Black Mountain pass to Crickhowell, razed in 1233, held for a time by Llywelyn ap Gruffudd’s Brecknock, and burned in the war of Owain Glyndŵr.",
     "Y castell ar ben bryn i’r de o Dalgarth a warchodai fwlch y Mynyddoedd Duon i Grucywel, a fwriwyd i’r llawr yn 1233, a fu yn Mrycheiniog Llywelyn ap Gruffudd am gyfnod, ac a losgwyd yn rhyfel Owain Glyndŵr."),
    ("castell-machen", "Castell Machen", "Castell Machen", "medieval", 51.59215, -3.11954, "before 1236", "castle", "",
     "Castell Meredydd, the castle on twin rocks above the Rhymney below Mynydd Machen, last stronghold of the Welsh lords of Gwynllŵg, taken by trickery in 1236 and given back for fear of Llywelyn the Great.",
     "Castell Meredydd, y castell ar ddwy graig uwchben Rhymni dan Fynydd Machen, cadarnle olaf arglwyddi Cymreig Gwynllŵg, a gipiwyd trwy dwyll yn 1236 a’i roi’n ôl rhag ofn Llywelyn Fawr."),
    ("colwyn-castle", "Colwyn Castle", "Castell Colwyn", "medieval", 52.17675, -3.30743, "by 1144", "castle", "",
     "The chief castle of Upper Elfael beside the Colwyn brook, taken and burned by the Lord Rhys in 1196 and held by the Cymry under Gwallter ab Einion Clud from 1215.",
     "Prif gastell Elfael Uwch Mynydd wrth nant Colwyn, a gipiwyd ac a losgwyd gan yr Arglwydd Rhys yn 1196 ac a ddaliwyd gan y Cymry dan Wallter ab Einion Clud o 1215."),
]

PHOTOS = {
    "carndochan-castle": ("Approaching the ruins of Castell Carndochan - geograph.org.uk - 477853.jpg",
                          "The ruins of Castell Carndochan on its ridge above Llanuwchllyn",
                          "Adfeilion Castell Carndochan ar ei grib uwchben Llanuwchllyn", "Eric Jones, CC BY-SA 2.0"),
    "castell-dinas-talgarth": ("Castell Dinas - geograph.org.uk - 962599.jpg", "The remains of Castell Dinas high in the Black Mountains",
                               "Olion Castell Dinas yn uchel yn y Mynyddoedd Duon", "Alan Bowring, CC BY-SA 2.0"),
    "castell-machen": ("20200512 Castell Meredydd 3.jpg", "The ruins of Castell Machen (Castell Meredydd) on its rock",
                       "Adfeilion Castell Machen (Castell Meredydd) ar ei graig", "WFan, CC BY-SA 4.0"),
    "colwyn-castle": ("Colwyn Castle, Powys, aerial view.jpg", "Colwyn Castle from the air, its earthworks above the river",
                      "Castell Colwyn o'r awyr, a'i wrthgloddiau uwchben yr afon", "Jasperfforde, CC BY-SA 3.0"),
}
