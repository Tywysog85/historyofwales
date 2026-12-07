"""The Wealth of the West: Gold, Copper and Learning in Ancient Wales, a ten-minute long read
(story-wealth-of-the-west.html, /en/long-reads/wealth-of-the-west, /cy/erthyglau/cyfoeth-y-gorllewin).
Ifan asked on 7 December 2026 for a long read on how the West of Britain was richer in metals and learning than the
East, before and after the Romans, and whether the West had coins, tribal towns and imported luxuries.

Read for this page (facts in my own words): University of Liverpool (2019) on Alan Williams and Cécile Le Carlier de
Veslud's Great Orme study in Antiquity; the British Museum's record of the Mold cape; Amgueddfa Cymru's Llyn Cerrig Bach
catalogue and its news of the Llangoed gold staters (2023); Coflein on Tre'r Ceiri (NPRN 95292), Garn Boduan (95271) and
the lead smelting site at Llangynfelyn (417401), with Page and others in Archaeologia Cambrensis 161 (2012); the Atlas of
Hillforts on Llanymynech (WA0071); the National Trust on Dolaucothi; Roman Inscriptions of Britain (RIB 311, 2404.31);
UCL's Celtic Inscribed Stones Project on Penmachno; Seaman and Lane in Archaeologia Cambrensis 168 (2019) and the
Glasgow database of imports on Dinas Powys; Caesar, Strabo and Tacitus in the LacusCurtius translations.
House rules (EDITORIAL.md): proud; voice "I"; druids told only positively; never "Celts"; English place names;
AD before 1000; miles. Left out: the Llangynfelyn lead pigs of 2024 (the record seen was cut short), and any count of
the Llyn Cerrig Bach objects (sources differ).
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_C = "https://creativecommons.org/"
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "ww-orme": _f("Inside Great Orme Mine - geograph.org.uk - 2006404.jpg", "Richard Hoare", _SA2,
        "Inside the Bronze Age copper mine on the Great Orme: passages cut by hand with stone hammers and bone tools some 3,500 years ago",
        "Y tu mewn i fwynglawdd copr Oes yr Efydd ar y Gogarth: twneli a dorrwyd â llaw â morthwylion carreg ac offer asgwrn tua 3,500 o flynyddoedd yn ôl", 2472, 3296),
    "ww-orme2": _f("Mwyngloddiau Copr y Gogarth - Great Orme Copper Mines; Mehefin - June 2023 01.jpg", "Llywelyn2000", _SA4,
        "The opencast at the Great Orme copper mines above Llandudno, where the ore was followed down into the hill",
        "Y cloddfa agored ym Mwyngloddiau Copr y Gogarth uwchben Llandudno, lle dilynwyd y mwyn i lawr i’r bryn", 3840, 2160),
    "ww-cape": _f("Mold cape British Museum img01.jpg", "Andreas Praefcke", _PD,
        "The Mold gold cape, about 1900–1600 BC, beaten from a single ingot of gold: one of the finest pieces of prehistoric goldwork in Europe",
        "Mantell aur yr Wyddgrug, tua 1900–1600 CC, wedi’i churo o un ingot o aur: un o’r gweithiau aur cynhanesyddol gorau yn Ewrop", 3235, 2249),
    "ww-lcb": _f("NMW - Bronzemond.jpg", "Wolfgang Sauber", _SA3,
        "The bronze crescent plaque from Llyn Cerrig Bach, Anglesey, now in Amgueddfa Cymru: Welsh metalwork of the highest skill",
        "Y plac efydd ar ffurf cilgant o Lyn Cerrig Bach, Môn, yn Amgueddfa Cymru heddiw: gwaith metel Cymreig o’r safon uchaf", 2560, 1712),
    "ww-lake": _f("Llyn Cerrig-bach - geograph.org.uk - 819544.jpg", "Eric Jones", _SA2,
        "Llyn Cerrig Bach, near Valley on Anglesey, where the great offering of weapons, chariot fittings and cauldrons was found in 1942",
        "Llyn Cerrig Bach, ger y Fali ym Môn, lle cafwyd yr offrwm mawr o arfau, offer cerbydau a chrochanau yn 1942", 640, 480),
    "ww-trerceiri": _f("Walls of Tre'r Ceiri, looking towards Nefyn.jpg", "Ellievking1", _SA4,
        "The stone walls of Tre’r Ceiri, the town of the giants, high on Yr Eifl in Llŷn, with the coast towards Nefyn below",
        "Muriau cerrig Tre’r Ceiri ar Yr Eifl yn Llŷn, gyda’r arfordir tua Nefyn islaw", 6000, 4000),
    "ww-dolaucothi": _f("Roman workings at Dolaucothi mine (8745).jpg", "Nilfanion", _SA4,
        "Roman workings at the Dolaucothi gold mines, Pumsaint: the only Roman gold mine known in Britain",
        "Gweithfeydd Rhufeinig ym mwyngloddiau aur Dolaucothi, Pumsaint: yr unig fwynglawdd aur Rhufeinig y gwyddys amdano ym Mhrydain", 4288, 2848),
    "ww-caerwent": _f("Remains of the ancient Roman west wall, Caerwent - geograph.org.uk - 2803576.jpg", "Jaggery", _SA2,
        "The Roman west wall of Caerwent, Venta Silurum, the market town of the Silures, still standing",
        "Mur gorllewinol Rhufeinig Caerwent, Venta Silurum, tref farchnad y Silwriaid, yn dal i sefyll", 640, 371),
    "ww-carausius": _f("The Carausius Stone at St Tudclud's Church Penmachno (1).jpg", "Richard Hoare", _SA2,
        "The Carausius stone at Penmachno, carved in Latin under the Chi-Rho, the sign of Christ, in the centuries after Rome",
        "Carreg Carausius ym Mhenmachno, wedi’i cherfio yn Lladin dan y Chi-Rho, arwydd Crist, yn y canrifoedd wedi Rhufain", 2472, 3296),
    "ww-cadfan": _f("Catamanus Stone, in Llangadwaladr church. November 2018.jpg", "Richard Keatinge", _SA4,
        "The stone of King Cadfan at Llangadwaladr, Anglesey: CATAMANUS REX SAPIENTISIMUS, Cadfan the king, wisest of all kings",
        "Carreg y Brenin Cadfan yn Llangadwaladr, Môn: CATAMANUS REX SAPIENTISIMUS, Cadfan frenin, doethaf o’r holl frenhinoedd", 2472, 3296),
    "ww-illtud": _f("St Illtuds Church, Llantwit Major (geograph 2749711).jpg", "Guy Butler-Madden", _SA2,
        "St Illtud’s Church, Llantwit Major, on the site of the school where Illtud taught the saints of Wales and Brittany",
        "Eglwys Illtud, Llanilltud Fawr, ar safle’r ysgol lle dysgodd Illtud saint Cymru a Llydaw", 1300, 864),
}

_ORME = "https://news.liverpool.ac.uk/2019/10/15/britains-earliest-mining-boom-revealed/"
_MOLD = "https://www.britishmuseum.org/collection/object/H_1836-0902-1"
_LCB = "https://museum.wales/collections/online/object/e02e6365-7a5a-3cc0-89fe-aacd20494655"
_COINS = "https://museum.wales/news/1330/TREASURE-FOUND-IN-ANGLESEY/"
_TRC = "https://coflein.gov.uk/en/site/95292"
_GB = "https://coflein.gov.uk/en/site/95271"
_LLAN = "https://hillforts.arch.ox.ac.uk/records/WA0071.html"
_LLG = "https://coflein.gov.uk/en/site/417401"
_DOL = "https://www.nationaltrust.org.uk/visit/wales/dolaucothi/history-of-dolaucothi"
_PIG = "https://romaninscriptionsofbritain.org/inscriptions/2404.31"
_RIB311 = "https://romaninscriptionsofbritain.org/inscriptions/311"
_CISP = "https://www.ucl.ac.uk/archaeology/cisp/database/stone/pmch1_3.html"
_DP = "https://orca.cardiff.ac.uk/id/eprint/120544/1/05-Arch_Camb_168_SeamanLane_109-135r.pdf"
_GLA = "https://researchdata.gla.ac.uk/34"
_CAES = "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Caesar/Gallic_War/6B*.html"
_STRABO = "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Strabo/4E*.html"
_ANN = "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Tacitus/Annals/14B*.html"
_AGR = "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Tacitus/Agricola*.html"

_K = "lr-wow-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("orme", "University of Liverpool, the Great Orme (2019)", "Prifysgol Lerpwl, y Gogarth (2019)",
         "Britain’s earliest mining boom revealed", "University of Liverpool news, 15 October 2019, on the study by Alan Williams and Cécile Le Carlier de Veslud in Antiquity",
         "Newyddion Prifysgol Lerpwl, 15 Hydref 2019, am astudiaeth Alan Williams a Cécile Le Carlier de Veslud yn Antiquity",
         "The Great Orme mine had a golden age of ore production about 1600–1400 BC; its copper probably dominated Britain’s metal supply for some two centuries and probably made Britain self-sufficient in copper for the only time in the Bronze Age; finds of Orme metal in Ireland and from Brittany to the Baltic suggest long-distance trade.",
         "Cafodd mwynglawdd y Gogarth oes aur o gynhyrchu mwyn tua 1600–1400 CC; mae’n debyg mai ei gopr oedd prif gyflenwad metel Prydain am ryw ddwy ganrif, ac iddo wneud Prydain yn hunangynhaliol mewn copr am yr unig dro yn Oes yr Efydd; mae metel y Gogarth a gafwyd yn Iwerddon ac o Lydaw i’r Baltig yn awgrymu masnach bell.",
         _ORME),
    _src("mold", "British Museum, the Mold cape", "Yr Amgueddfa Brydeinig, mantell yr Wyddgrug",
         "Cape (the Mold gold cape), museum number 1836,0902.1", "The British Museum, collection online", "Yr Amgueddfa Brydeinig, casgliad ar-lein",
         "The cape was found in 1833 by workmen in the mound of Bryn yr Ellyllon at Mold, over the remains of a burial; it dates from about 1900–1600 BC and was beaten from a single ingot of gold, then decorated with ribs and bosses.",
         "Cafwyd y fantell yn 1833 gan weithwyr yng nghrug Bryn yr Ellyllon yn yr Wyddgrug, dros weddillion claddedigaeth; mae’n dyddio o tua 1900–1600 CC ac fe’i curwyd o un ingot o aur, a’i haddurno â rhesi a bothau.",
         _MOLD),
    _src("lcb", "Amgueddfa Cymru, Llyn Cerrig Bach", "Amgueddfa Cymru, Llyn Cerrig Bach",
         "Llyn Cerrig Bach: late Iron Age metalwork, collections online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "The metalwork was a chance find in 1942–43 while an airfield was built at RAF Valley, from the wet margin of Llyn Cerrig Bach on Anglesey; it includes chariot and harness fittings and fine copper-alloy work of the late Iron Age, given to the museum in 1944.",
         "Cafwyd y gwaith metel ar hap yn 1942–43 wrth godi maes awyr yn RAF y Fali, o ymyl gwlyb Llyn Cerrig Bach ym Môn; mae’n cynnwys offer cerbydau a harneisiau a gwaith aloi copr cain o Oes yr Haearn ddiweddar, a roddwyd i’r amgueddfa yn 1944.",
         _LCB),
    _src("coins", "Amgueddfa Cymru, gold staters from Anglesey", "Amgueddfa Cymru, staterau aur o Fôn",
         "Treasure found in Anglesey", "Amgueddfa Cymru – Museum Wales, news, August 2023", "Amgueddfa Cymru, newyddion, Awst 2023",
         "Fifteen Iron Age gold staters found at Llangoed, Anglesey, between July 2021 and March 2022 were declared treasure on 9 August 2023: the first hoard of Iron Age gold coins found in Wales, struck about 60–20 BC by the Corieltavi of the East Midlands. The museum says the island’s holiness may have played a part, and that the coins may have come in exchange for Anglesey or Great Orme copper.",
         "Cyhoeddwyd pymtheg stater aur o Oes yr Haearn a gafwyd yn Llangoed, Môn, rhwng Gorffennaf 2021 a Mawrth 2022 yn drysor ar 9 Awst 2023: y celc cyntaf o ddarnau aur Oes yr Haearn a gafwyd yng Nghymru, a fathwyd tua 60–20 CC gan y Corieltauvi yng nghanolbarth Lloegr. Dywed yr amgueddfa y gallai sancteiddrwydd yr ynys fod yn rhan o’r hanes, ac efallai i’r darnau ddod yn gyfnewid am gopr Môn neu’r Gogarth.",
         _COINS),
    _src("bertha", "English Heritage, Queen Bertha", "English Heritage, y Frenhines Bertha",
         "Queen Bertha: historical enigma", "English Heritage", "English Heritage",
         "Bertha, a Frankish princess who married Æthelberht of Kent, kept her Christian faith with her bishop Liudhard, and they worshipped at St Martin’s Church in Canterbury, a church from Roman times, before Augustine came in 597.",
         "Cadwodd Bertha, tywysoges o’r Ffranciaid a briododd Æthelberht o Gaint, ei ffydd Gristnogol gyda’i hesgob Liudhard, ac addolent yn Eglwys Sant Martin yng Nghaergaint, eglwys o oes y Rhufeiniaid, cyn i Awstin ddod yn 597.",
         "https://www.english-heritage.org.uk/learn/histories/women-in-history/queen-bertha-historical-enigma/"),
    _src("trc", "Coflein, Tre’r Ceiri", "Coflein, Tre’r Ceiri",
         "Tre’r Ceiri hillfort, Llanaelhaearn (NPRN 95292)", "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
         "Comisiwn Brenhinol Henebion Cymru, Coflein",
         "The interior of Tre’r Ceiri is crowded with some 158 huts and other buildings, the earliest round houses; many of the later buildings held Romano-British pottery, showing the town lived on through the Roman centuries.",
         "Mae tu mewn Tre’r Ceiri yn llawn o ryw 158 o gytiau ac adeiladau eraill, y cynharaf yn dai crwn; roedd crochenwaith Rhufeinig-Brydeinig yn llawer o’r adeiladau diweddarach, sy’n dangos i’r dref fyw drwy’r canrifoedd Rhufeinig.",
         _TRC),
    _src("gb", "Coflein, Garn Boduan", "Coflein, Garn Boduan",
         "Garn Boduan hillfort (NPRN 95271)", "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
         "Comisiwn Brenhinol Henebion Cymru, Coflein",
         "Within the ramparts of Garn Boduan are about 170 circular stone-walled houses, most of them between 17 and 24 feet across.",
         "O fewn rhagfuriau Garn Boduan mae tua 170 o dai crwn â muriau cerrig, y rhan fwyaf rhwng 17 a 24 troedfedd ar draws.",
         _GB),
    _src("llan", "Atlas of Hillforts, Llanymynech", "Atlas y Bryngaerau, Llanymynech",
         "Llanymynech hillfort (WA0071)", "Atlas of Hillforts of Britain and Ireland, University of Oxford", "Atlas Bryngaerau Prydain ac Iwerddon, Prifysgol Rhydychen",
         "A very large hillfort of about 57 hectares (some 140 acres), one of the largest in Britain, above the meeting of the Vyrnwy and the Severn; its copper was worked from the Iron Age into the Roman period.",
         "Bryngaer fawr iawn o tua 57 hectar (rhyw 140 erw), un o’r mwyaf ym Mhrydain, uwchben cymer Efyrnwy a Hafren; gweithiwyd ei chopr o Oes yr Haearn hyd y cyfnod Rhufeinig.",
         _LLAN),
    _src("llg", "Coflein, Llangynfelyn lead smelting", "Coflein, mwyndoddi plwm Llangynfelyn",
         "Lead smelting site, Llangynfelyn (NPRN 417401); N. Page and others, Archaeologia Cambrensis 161 (2012)",
         "RCAHMW, Coflein; Archaeologia Cambrensis", "CBHC, Coflein; Archaeologia Cambrensis",
         "Spreads of smelting waste at least 200 by 150 metres near the timber trackway at Llangynfelyn in north Ceredigion, with a furnace base; radiocarbon dates show lead smelting from the late prehistoric period into the second century AD.",
         "Gwastraff mwyndoddi dros o leiaf 200 wrth 150 metr ger y sarn bren yn Llangynfelyn yng ngogledd Ceredigion, gyda sylfaen ffwrnais; mae dyddiadau radiocarbon yn dangos mwyndoddi plwm o’r cyfnod cynhanesyddol diweddar hyd yr ail ganrif OC.",
         _LLG),
    _src("dol", "National Trust, Dolaucothi", "Yr Ymddiriedolaeth Genedlaethol, Dolaucothi",
         "History of Dolaucothi", "National Trust", "Yr Ymddiriedolaeth Genedlaethol",
         "The UK’s only known Roman gold mine: the Romans set up a fort at Pumsaint soon after reaching Carmarthenshire about AD 70 and began extensive mining, with opencasts, adits, leats and water tanks to scour and wash the ore; late fourth-century coins show activity went on; the mine was last worked in 1938.",
         "Yr unig fwynglawdd aur Rhufeinig y gwyddys amdano yn y Deyrnas Unedig: cododd y Rhufeiniaid gaer ym Mhumsaint yn fuan wedi cyrraedd Sir Gaerfyrddin tua 70 OC a dechrau cloddio helaeth, gyda chloddfeydd agored, lefelau, ffosydd dŵr a thanciau i olchi’r mwyn; dengys darnau arian o ddiwedd y bedwaredd ganrif i’r gwaith barhau; gweithiwyd y mwynglawdd ddiwethaf yn 1938.",
         _DOL),
    _src("pig", "Roman Inscriptions of Britain, the Deceangli lead", "Roman Inscriptions of Britain, plwm y Deceangli",
         "RIB 2404.31, lead ingot of Vespasian and Titus", "Roman Inscriptions of Britain", "Roman Inscriptions of Britain",
         "A pig of lead found at the Roodee, Chester, in 1886, now in the Grosvenor Museum, weighing about 190 pounds, cast in AD 74 and lettered DECEANGL, lead of the Deceangli of north-east Wales.",
         "Mochyn plwm a gafwyd ar y Roodee, Caer, yn 1886, yn Amgueddfa Grosvenor heddiw, yn pwyso tua 190 pwys, a fwriwyd yn 74 OC â’r llythrennau DECEANGL, plwm y Deceangli yng ngogledd-ddwyrain Cymru.",
         _PIG),
    _src("rib311", "Roman Inscriptions of Britain, Caerwent", "Roman Inscriptions of Britain, Caerwent",
         "RIB 311, the Paulinus stone at Caerwent", "Roman Inscriptions of Britain", "Roman Inscriptions of Britain",
         "A statue base at Caerwent set up by decree of the council of the community of the Silures, ‘ex decreto ordinis respublica civitatis Silurum’, in honour of Tiberius Claudius Paulinus, early third century AD.",
         "Sylfaen cerflun yng Nghaerwent a osodwyd trwy ddyfarniad cyngor cymuned y Silwriaid, ‘ex decreto ordinis respublica civitatis Silurum’, er anrhydedd i Tiberius Claudius Paulinus, dechrau’r drydedd ganrif OC.",
         _RIB311),
    _src("cisp", "UCL, the Cantiorix stone", "UCL, carreg Cantiorix",
         "Celtic Inscribed Stones Project: Penmachno (PMCH1)", "University College London", "Coleg Prifysgol Llundain",
         "The Penmachno stone reads CANTIORIX HIC IACIT VENEDOTIS CIVE FVIT CONSOBRINO MAGLI MAGISTRATI, ‘Cantiorix lies here; he was a citizen of Gwynedd, cousin of Maglos the magistrate’; possibly fifth to sixth century AD.",
         "Darllena carreg Penmachno CANTIORIX HIC IACIT VENEDOTIS CIVE FVIT CONSOBRINO MAGLI MAGISTRATI, ‘Yma y gorwedd Cantiorix; dinesydd o Wynedd ydoedd, cefnder Maglos yr ynad’; efallai o’r bumed i’r chweched ganrif OC.",
         _CISP),
    _src("dp", "Seaman and Lane, Dinas Powys (2019)", "Seaman a Lane, Dinas Powys (2019)",
         "Excavation of the Dinas Powys hillfort", "Andrew Seaman and Alan Lane, Archaeologia Cambrensis 168 (2019)",
         "Andrew Seaman ac Alan Lane, Archaeologia Cambrensis 168 (2019)",
         "Leslie Alcock’s excavations of 1953–58 at Dinas Powys recovered the largest collection of fifth- to seventh-century material from Wales, including every class of the imported pottery known from western Britain: Mediterranean red-slipped tableware, amphorae, and E ware from western Gaul.",
         "Cafodd cloddiadau Leslie Alcock yn 1953–58 yn Ninas Powys y casgliad mwyaf o ddeunydd o’r bumed i’r seithfed ganrif yng Nghymru, gan gynnwys pob dosbarth o’r crochenwaith a fewnforiwyd sy’n hysbys o orllewin Prydain: llestri bwrdd cochion o Fôr y Canoldir, amfforâu, a llestri E o orllewin Gâl.",
         _DP),
    _src("gla", "University of Glasgow, imports in Atlantic Britain", "Prifysgol Glasgow, mewnforion ym Mhrydain yr Iwerydd",
         "Imported Material in Atlantic Britain and Ireland c. AD 400–800", "University of Glasgow research data, after Ewan Campbell",
         "Data ymchwil Prifysgol Glasgow, ar sail gwaith Ewan Campbell",
         "The main imports to western Britain and Ireland were African and Phocaean red-slipped wares and Late Roman amphorae from the Mediterranean, grey and black wares and E ware from Gaul, and glass.",
         "Y prif fewnforion i orllewin Prydain ac Iwerddon oedd llestri cochion Affrica a Phocaea ac amfforâu Rhufeinig diweddar o Fôr y Canoldir, llestri llwyd a du a llestri E o Âl, a gwydr.",
         _GLA),
    _src("caes", "Caesar, Gallic War VI.13", "Cesar, Rhyfel Gâl VI.13",
         "The Gallic War, book VI, chapter 13", "Julius Caesar, translated by H. J. Edwards (Loeb, 1917), LacusCurtius",
         "Iwl Cesar, cyfieithiad H. J. Edwards (Loeb, 1917), LacusCurtius",
         "Caesar writes that the learning of the druids is believed to have been found in Britain and carried from there to Gaul, and that those who wish to study it more deeply go to Britain to learn.",
         "Ysgrifenna Cesar y credir i ddysg y derwyddon gael ei chanfod ym Mhrydain a’i chario oddi yno i Âl, ac yr â’r rhai sydd am ei hastudio’n ddyfnach i Brydain i ddysgu.",
         _CAES),
    _src("strabo", "Strabo, Geography IV.5.2", "Strabo, Daearyddiaeth IV.5.2",
         "Geography, book IV, chapter 5", "Strabo, translated by H. L. Jones (Loeb, 1923), LacusCurtius", "Strabo, cyfieithiad H. L. Jones (Loeb, 1923), LacusCurtius",
         "Strabo lists what Britain sent abroad: grain, cattle, gold, silver and iron, and also hides, slaves and hunting dogs. He gives no quantities and no regions.",
         "Rhestra Strabo yr hyn a anfonai Prydain dramor: grawn, gwartheg, aur, arian a haearn, a hefyd crwyn, caethweision a chŵn hela. Nid yw’n rhoi meintiau na rhanbarthau.",
         _STRABO),
    _src("ann", "Tacitus, Annals XIV.29–30", "Tacitus, Annales XIV.29–30",
         "Annals, book XIV, chapters 29–30", "Tacitus, translated by J. Jackson (Loeb), LacusCurtius", "Tacitus, cyfieithiad J. Jackson (Loeb), LacusCurtius",
         "In AD 60 Suetonius Paulinus crossed the Menai to attack Anglesey, the stronghold of the Britons’ resistance and refuge of those who fled, where the druids stood on the shore with hands raised to heaven.",
         "Yn 60 OC croesodd Suetonius Paulinus y Fenai i ymosod ar Fôn, cadarnle gwrthsafiad y Brythoniaid a lloches y ffoaduriaid, lle safai’r derwyddon ar y lan â’u dwylo wedi’u codi tua’r nef.",
         _ANN),
    _src("agr", "Tacitus, Agricola 12", "Tacitus, Agricola 12",
         "Agricola, chapter 12", "Tacitus, translated by M. Hutton (Loeb, 1914), LacusCurtius", "Tacitus, cyfieithiad M. Hutton (Loeb, 1914), LacusCurtius",
         "Britain yields gold and silver and other metals, the reward of victory.",
         "Mae Prydain yn cynhyrchu aur ac arian a metelau eraill, gwobr buddugoliaeth.",
         _AGR),
    _src("samson", "The Life of St Samson", "Buchedd Samson",
         "The Life of St Samson of Dol, chapter 7", "translated by Thomas Taylor (SPCK, 1925)", "cyfieithiad Thomas Taylor (SPCK, 1925)",
         "The seventh-century Life says Illtud was the most learned of all the Britons in the Old and New Testaments and in every branch of learning, geometry, rhetoric, grammar and arithmetic, and that Samson was brought to his school as a boy.",
         "Dywed y Fuchedd o’r seithfed ganrif mai Illtud oedd y dysgedicaf o’r holl Frythoniaid yn yr Hen Destament a’r Newydd ac ym mhob cangen o ddysg, geometreg, rhethreg, gramadeg a rhifyddeg, ac y daethpwyd â Samson i’w ysgol yn fachgen.",
         "https://archive.org/details/lifeofstsamsonof00balduoft"),
])

TITLE = "The Wealth of the West: Gold, Copper and Learning in Ancient Wales"
TITLE_CY = "Cyfoeth y Gorllewin: Aur, Copr a Dysg yng Nghymru Gynnar"

P_EN = [
    "Draw a line down the middle of Britain, from the mouth of the Dee to the mouth of the Severn, and ask a simple question: which side was the richer? For a long time the answer given in schoolbooks looked east, to the rich farmland of the lowlands, the coins and the tribal capitals near the Thames. But stand on the Great Orme above Llandudno, or in the tunnels of Dolaucothi, or beside the inscribed stones in the churches of Gwynedd, and a different answer rises out of the ground. The West of Britain, the land of the Cymry (the Welsh) and their forefathers, held the metal the whole island needed, the learning that Caesar says was believed to have begun in Britain, and, when the Roman world fell, the faith, the Latin letters and the sea trade that faded in the East.",
    "This is the story of that wealth: the copper of the Great Orme, the gold of the Mold cape, the hillfort towns of Llŷn, the druids of Anglesey, the gold and lead that drew Rome westward, and the schools, stones and Mediterranean ships of the centuries after Rome. I tell it from the archaeology, from the museums and the Royal Commission’s records, and from the Roman writers who saw it with their own eyes.",
    "|| What | The metals, crafts, towns, learning and trade of western Britain",
    "|| When | From about 2000 BC to about AD 650",
    "|| Where | Wales and the western Britons, from Anglesey to Gwent",
    "|| Riches | Copper, gold, lead and silver; cattle; fine metalwork",
    "|| Learning | The druids before Rome; Christian Latin schools after it",
    "|| How we know | Archaeology and recorded: the Great Orme, Mold, Llyn Cerrig Bach, Dolaucothi, Dinas Powys, the inscribed stones; Caesar, Strabo, Tacitus",
    "## Why Was the West of Britain So Rich in Metal?",
    "The answer lies in the rock. The East of Britain is a land of soft rocks, chalk, clay and gravel, good for corn and poor in ore. The West is a land of old, hard rocks, folded and broken, and through their cracks run veins of copper, lead, silver and gold. Every metal that mattered in the ancient world, except tin, could be dug in Wales. In an age when a bronze axe or a gold ornament was the greatest wealth a family could own, the hills of the West were a treasury.",
    "Strabo, the Greek geographer who wrote in the time of the emperor Augustus, set down what Britain sent overseas: grain, cattle, gold, silver and iron, and also hides, slaves and fine hunting dogs.[[cite:" + _K + "strabo]] He gives no amounts, and he does not say which part of Britain each came from. The archaeology fills part of that gap: the gold lay in the West, at Dolaucothi, the only Roman gold mine known in Britain, and much of the copper behind its Bronze Age wealth had come from the Great Orme. When Tacitus came to explain why Rome wanted Britain at all, he put it in one line: ‘Britain yields gold and silver and other metals, the reward of victory.’[[cite:" + _K + "agr]]",
    "## How Big Was the Great Orme Copper Mine?",
    "On the limestone headland of the Great Orme, above the bay of Llandudno, lies the greatest monument of that wealth. In the Bronze Age, miners followed the green copper ore down into the hill with nothing but stone hammers, picked up from the beaches below, and tools of animal bone. They cut miles of passages, some so narrow that only a child could crawl along them, and they brought out the ore by the basketful.",
    "!! ww-orme",
    "Archaeologists at the University of Liverpool and the University of Rennes have measured what this meant. Between about 1600 and 1400 BC, the Great Orme had a golden age of production. For some two hundred years its copper seems to have dominated the metal supply of the whole of Britain, and it probably made the island self-sufficient in copper for the first and only time in the Bronze Age. Bronzes made with Orme copper have been found in Ireland and across Europe, from Brittany to the Baltic, which points to a trade carried by sea.[[cite:" + _K + "orme]] Many of the bronze axes, swords and cauldrons of lowland Britain, and some on the Continent, were made with copper dug by the people of north Wales.",
    "The Great Orme was not alone. Bronze Age miners worked copper at Cwmystwyth in the Ceredigion hills and on Parys Mountain in Anglesey, which would one day become the greatest copper mine in the world. The West had found its calling early, and it would keep it for four thousand years.",
    "!! ww-orme2",
    "## What Is the Mold Gold Cape?",
    "If the Great Orme shows the West’s wealth in the ground, the Mold cape shows what its people made of it. In 1833 workmen near Mold in Flintshire were taking stones from an old mound called Bryn yr Ellyllon, the hill of the goblins, when they broke into a grave. Over the shoulders of the person buried there lay a cape of solid gold.",
    "The cape was made between about 1900 and 1600 BC. The goldsmith beat it out from a single ingot of gold, without a seam, and then worked it into rows of ribs and bosses that imitate beads and folds of cloth.[[cite:" + _K + "mold]] It is now one of the treasures of the British Museum, and it is counted among the finest pieces of prehistoric goldwork anywhere in Europe. No one in the lowland East has left anything like it. The person who wore it, most likely a woman of high rank, belonged to a society rich enough to give a fortune in gold to the grave, and skilled enough to make it.",
    "!! ww-cape",
    "Gold came from the West’s own hills. The gold belt of Meirionnydd, around Dolgellau, would in modern times give the gold for royal wedding rings, and in Carmarthenshire the Romans would soon find the richest gold workings in Britain. The Mold cape stands at the start of that golden thread.",
    "## Did the West Have Large Tribal Towns?",
    "It did, but they were built in stone on the hills rather than spread across the river plains. Wales has hundreds of hillforts, and some of them were not forts at all in the narrow sense: they were towns, with walls, gates, streets and houses packed together.",
    "The finest is Tre’r Ceiri, the town of the giants, high on Yr Eifl in Llŷn. Inside its great stone walls the Royal Commission counts some 158 huts and other buildings, the earliest of them round houses. Many of the later buildings held Roman pottery, which shows that the town was still busy in the Roman centuries, long after many lowland settlements had been swept away.[[cite:" + _K + "trc]] Across the peninsula, Garn Boduan above Nefyn holds about 170 round stone houses within its ramparts.[[cite:" + _K + "gb]] These were the homes of hundreds of people living together, farming the slopes below and keeping watch over the sea lanes of Cardigan Bay.",
    "!! ww-trerceiri",
    "On the eastern border, Llanymynech hillfort covers some 140 acres above the meeting of the Vyrnwy and the Severn, one of the largest hillforts in Britain, and it stands over a copper mine that was worked from the Iron Age into Roman times.[[cite:" + _K + "llan"  "]] It is hard to think of a clearer picture of the West’s wealth: a great walled hill, built where the copper was.",
    "## Did the West Use Coins?",
    "The tribes of Wales, the Ordovices, the Silures, the Demetae and the Deceangli, did not strike coins of their own. In the South-East, where the kings traded every week with Gaul across the Channel, gold and silver coins were struck in the last century before Christ. In the West, wealth was counted in other ways: in cattle, in metal itself, in fine weapons, horses and chariots, and in gifts between chiefs.",
    "Yet gold coins did come west. Between 2021 and 2022 metal detectorists at Llangoed in Anglesey found fifteen gold staters, declared treasure in 2023: the first hoard of Iron Age gold coins ever found in Wales. They were struck between about 60 and 20 BC at three mints in the land of the Corieltavi, in the East Midlands.[[cite:" + _K + "coins]] How they reached Anglesey is not known for certain. Such coins served as gifts between great men, as offerings to the gods and sometimes for large purchases, and the museum suggests two reasons why these came: the holiness of the island, and the copper of Parys Mountain and the Great Orme, for which the Corieltavi may have traded them. That gold travelled the width of Britain to reach Anglesey, and it tells us where the great men of the island looked: to the island of the druids.",
    "## Were There Imports and Luxuries in the West?",
    "There were, and the finest proof lies in a small lake in Anglesey. In 1942, when the airfield at RAF Valley was being built, peat was dug from the edge of Llyn Cerrig Bach to strengthen the runway. Out of it came swords, spears, shield fittings, cauldrons, iron bars, horse harness and the fittings of chariots, offerings laid in the water over many generations in the last centuries before the Romans came.[[cite:" + _K + "lcb]]",
    "!! ww-lake",
    "Some of this metalwork was made in Wales, and some came from Ireland and from the south and east of Britain. Chiefs from all over the island sent their finest things to Anglesey. Llyn Cerrig Bach is the clearest sign that the West was not a poor edge of Britain but its sacred centre, the place to which wealth flowed.",
    "!! ww-lcb",
    "The sea carried the rest. The western coasts face the Atlantic, and for thousands of years boats sailed between Wales, Ireland, Cornwall, Brittany and Spain. The copper of the Great Orme reached Brittany along that seaway, and the same seaway would carry wine and oil to Wales a thousand years later.",
    "## Why Did Students Come to Britain to Learn From the Druids?",
    "The greatest wealth of the West was not metal but learning. Julius Caesar, who fought in Gaul and knew the druids there, wrote that their teaching was believed to have been found in Britain and carried from Britain to Gaul, and that those who wished to know it more deeply went to Britain to study it.[[cite:" + _K + "caes]] The druids were the teachers, judges and philosophers of the Britons, keepers of law, history and the knowledge of the stars, and they trained their pupils for as long as twenty years.",
    "The heart of that learning was Anglesey. When Tacitus described the Roman attack of AD 60, he called the island the stronghold of the Britons and the refuge of all who resisted Rome, and he describes the druids standing on the shore with their hands raised to heaven as the legions crossed the Menai.[[cite:" + _K + "ann]] Rome came to Anglesey because it was the spiritual capital of free Britain. The East had wealth; the West had wisdom, and the East came to it to learn.",
    "## Why Did Rome Come West?",
    "Rome took the lowlands quickly after AD 43. The West took more than thirty years to conquer, and the Silures of Gwent and Glamorgan and the Ordovices of the north fought one of the longest wars of the whole conquest. Rome kept coming because the prize was worth it.",
    "The lead of the Deceangli in north-east Wales was being cast into pigs within a few years of the conquest. A great pig of lead found at Chester, weighing about 190 pounds, carries the names of the emperors for AD 74 and the word DECEANGL, the lead of the Deceangli.[[cite:" + _K + "pig]] At Llangynfelyn in north Ceredigion, beside the old timber trackway across the bog, the Royal Commission records spreads of lead-smelting waste at least 200 by 150 metres, with a furnace base, dated from late prehistoric times into the second century AD.[[cite:" + _K + "llg]]",
    "Most precious of all was gold. At Dolaucothi, by Pumsaint in Carmarthenshire, the Romans built a fort soon after reaching the area about AD 70 and opened the only Roman gold mine known in Britain. They cut opencasts and tunnels into the hillside and brought water along channels and into tanks to scour away the soil and wash the crushed ore.[[cite:" + _K + "dol]] The mine was worked again in modern times and finally closed in 1938, but the Roman workings can still be walked today.",
    "!! ww-dolaucothi",
    "The Britons of the West kept their own identity through all of this. At Caerwent, Venta Silurum, the market town of the Silures, a stone still stands that was raised by decree of the council of the community of the Silures, respublica civitatis Silurum.[[cite:" + _K + "rib311]] The Silures who had fought Rome for a generation were governing their own town within a century.",
    "!! ww-caerwent",
    "## What Happened to the East and the West After the Romans Left?",
    "Here the story turns most strongly in the West’s favour. When Roman rule ended in the early fifth century, the towns of eastern Britain emptied. As the Angles and Saxons settled the East, the Latin language, Christian worship and the habit of writing faded there, and for nearly two centuries the lowlands kept no written record of their own. Christian worship did not vanish from the East altogether: before Augustine landed in Kent in 597, Queen Bertha of Kent, a Frankish princess, worshipped with her own bishop at St Martin’s Church in Canterbury.[[cite:" + _K + "bertha]] But it was in the West that the Christian communities of Roman Britain carried on unbroken.",
    "In the West none of these things was lost. The Britons kept their faith, their Latin and their letters. They raised stones carved in Latin over their dead, and some of those stones speak in the language of Roman government. At Penmachno in Gwynedd a stone of the fifth or sixth century reads: ‘Cantiorix lies here. He was a citizen of Gwynedd, cousin of Maglos the magistrate.’[[cite:" + _K + "cisp]] Citizens and magistrates in the hills of Gwynedd, generations after the legions had gone: the West had kept the civilised order of Rome alive.",
    "!! ww-carausius",
    "Another stone at Penmachno, carved under the Chi-Rho, the sign of Christ, remembers Carausius lying beneath a cairn of stones. On Anglesey, at Llangadwaladr, a stone of about AD 625 honours Cadfan, king of Gwynedd, as ‘the wisest and most renowned of all kings’, in fine Latin capitals.",
    "!! ww-cadfan",
    "## Where Were the Schools of Early Wales?",
    "The West did more than keep learning; it taught it. At Llantwit Major in the Vale of Glamorgan, Illtud ran a school whose fame reached across the sea. The Life of St Samson, written in the seventh century, calls Illtud the most learned of all the Britons in the Old and New Testaments and in every kind of learning, geometry, rhetoric, grammar and arithmetic.[[cite:" + _K + "samson]] Samson, who became a bishop in Brittany, was taught there, and tradition counts Gildas, Paul Aurelian and many of the founders of Wales and Brittany among Illtud’s pupils.",
    "!! ww-illtud",
    "Gildas himself wrote his book On the Ruin of Britain in about the 540s, in a rich and learned Latin, full of the Bible and the Roman authors. At a time when the East had no books of its own, a monk of the western Britons was writing one still read fifteen centuries later. The saints of Wales, Dewi, Teilo, Padarn, Cadog and the rest, took that learning across Wales and over the sea to Ireland and Brittany.",
    "## Did Wales Still Trade With the Mediterranean?",
    "It did. The ships kept coming to the western coasts when the eastern ports had fallen silent. On the hill of Dinas Powys near Cardiff, Leslie Alcock dug from 1953 to 1958 the court of a ruler of the fifth to seventh centuries, and found the largest collection of material of that age from anywhere in Wales.[[cite:" + _K + "dp]] Among it were fine red tableware made in the eastern Mediterranean, the broken amphorae that had carried wine and olive oil from the lands of the Byzantine Empire, coarse E ware and glass from western Gaul.[[cite:" + _K + "dp," + _K + "gla]]",
    "The lords of Dinas Powys drank Mediterranean wine from imported glass, at a time when the eastern lowlands traded with nobody across the Mediterranean at all. The same imports have been found at other courts of the West, from Dinas Emrys in Eryri to Longbury Bank in Pembrokeshire, and along the coasts of Cornwall and Ireland. The Atlantic seaway that had carried Great Orme copper to Brittany now carried the wine of Byzantium to the kings of Wales.",
    "## The Treasury of Britain",
    "Put the pieces together and the picture is clear. Before Rome, the West was the mine and the goldsmith’s shop of Britain and the seat of its learning. Under Rome, it was the treasury that drew the legions over the mountains. After Rome, it was the keeper of the faith, the Latin tongue and the written word, and the last part of Britain still trading with the Mediterranean world. The Cymry are the heirs of all of it. When I stand on the Great Orme, or in the Roman tunnels at Pumsaint, or beside the stone of Cadfan, I am standing in the wealth of the West, and I am proud of it.",
    "## Reading More",
    "The Great Orme copper mines, Dolaucothi gold mines, Caerwent and St Illtud’s Church at Llantwit Major can all be visited. The Mold cape is in the British Museum, and the Llyn Cerrig Bach hoard in Amgueddfa Cymru at St Fagans and Cardiff. The Royal Commission’s Coflein records of Tre’r Ceiri and Garn Boduan, the University of Liverpool’s account of the Great Orme study, and the Roman Inscriptions of Britain website are free to read online.",
]

P_CY = [
    "Tynnwch linell i lawr canol Prydain, o aber Dyfrdwy i aber Hafren, a gofynnwch gwestiwn syml: pa ochr oedd gyfoethocaf? Am amser hir edrychai’r llyfrau ysgol tua’r dwyrain, at dir ffrwythlon yr iseldir, y darnau arian a phrif drefi’r llwythau ger Tafwys. Ond safwch ar y Gogarth uwchben Llandudno, neu yn nhwneli Dolaucothi, neu wrth y meini arysgrifedig yn eglwysi Gwynedd, a daw ateb gwahanol o’r ddaear. Gorllewin Prydain, gwlad y Cymry a’u cyndeidiau, a ddaliai’r metel yr oedd ei angen ar yr ynys gyfan, y ddysg y dywed Cesar y credid iddi ddechrau ym Mhrydain, a phan syrthiodd y byd Rhufeinig, y ffydd, y llythrennau Lladin a’r fasnach fôr a bylodd yn y Dwyrain.",
    "Dyma hanes y cyfoeth hwnnw: copr y Gogarth, aur mantell yr Wyddgrug, trefi bryngaerau Llŷn, derwyddon Môn, yr aur a’r plwm a dynnodd Rufain tua’r gorllewin, a’r ysgolion, y meini a llongau Môr y Canoldir yn y canrifoedd wedi Rhufain. Rwy’n ei adrodd o’r archaeoleg, o’r amgueddfeydd a chofnodion y Comisiwn Brenhinol, ac o’r awduron Rhufeinig a’i gwelodd â’u llygaid eu hunain.",
    "|| Beth | Metelau, crefftau, trefi, dysg a masnach gorllewin Prydain",
    "|| Pryd | O tua 2000 CC hyd tua 650 OC",
    "|| Ble | Cymru a Brythoniaid y gorllewin, o Fôn i Went",
    "|| Cyfoeth | Copr, aur, plwm ac arian; gwartheg; gwaith metel cain",
    "|| Dysg | Y derwyddon cyn Rhufain; ysgolion Lladin Cristnogol wedi hynny",
    "|| Sut y gwyddom | Archaeoleg a chofnod: y Gogarth, yr Wyddgrug, Llyn Cerrig Bach, Dolaucothi, Dinas Powys, y meini arysgrifedig; Cesar, Strabo, Tacitus",
    "## Pam Roedd Gorllewin Prydain Mor Gyfoethog o Fetel?",
    "Yn y graig y mae’r ateb. Gwlad o greigiau meddal yw dwyrain Prydain, sialc, clai a graean, da i ŷd a thlawd o fwyn. Gwlad o greigiau hen a chaled yw’r Gorllewin, wedi’u plygu a’u torri, a thrwy eu holltau rhed gwythiennau o gopr, plwm, arian ac aur. Gellid cloddio pob metel o bwys yn yr hen fyd, ac eithrio tun, yng Nghymru. Mewn oes pan oedd bwyell efydd neu addurn aur yn gyfoeth mwyaf teulu, roedd bryniau’r Gorllewin yn drysorfa.",
    "Cofnododd Strabo, y daearyddwr Groegaidd a ysgrifennai yn nyddiau’r ymerawdwr Awgwstws, yr hyn a anfonai Prydain dros y môr: grawn, gwartheg, aur, arian a haearn, a hefyd crwyn, caethweision a chŵn hela da.[[cite:" + _K + "strabo]] Nid yw’n rhoi meintiau, ac nid yw’n dweud o ba ran o Brydain y daeth pob un. Mae’r archaeoleg yn llenwi rhan o’r bwlch: yn y Gorllewin y gorweddai’r aur, yn Nolaucothi, yr unig fwynglawdd aur Rhufeinig y gwyddys amdano ym Mhrydain, ac o’r Gogarth y daethai llawer o’r copr y tu ôl i’w chyfoeth yn Oes yr Efydd. Pan geisiodd Tacitus egluro pam roedd Rhufain eisiau Prydain o gwbl, fe’i dywedodd mewn un llinell: ‘Mae Prydain yn cynhyrchu aur ac arian a metelau eraill, gwobr buddugoliaeth.’[[cite:" + _K + "agr]]",
    "## Pa Mor Fawr Oedd Mwynglawdd Copr y Gogarth?",
    "Ar bentir calchfaen y Gogarth, uwchben bae Llandudno, saif cofeb fwyaf y cyfoeth hwnnw. Yn Oes yr Efydd dilynodd mwynwyr y mwyn copr gwyrdd i lawr i’r bryn heb ddim ond morthwylion carreg, a godwyd o’r traethau islaw, ac offer o asgwrn anifeiliaid. Torasant filltiroedd o dwneli, rhai mor gul fel mai dim ond plentyn a allai gropian ar hyd-ddynt, a chodasant y mwyn allan fesul basged.",
    "!! ww-orme",
    "Mae archaeolegwyr Prifysgol Lerpwl a Phrifysgol Rennes wedi mesur beth oedd ystyr hyn. Rhwng tua 1600 a 1400 CC cafodd y Gogarth oes aur o gynhyrchu. Am ryw ddau gan mlynedd mae’n ymddangos mai copr y Gogarth oedd prif gyflenwad metel Prydain gyfan, ac mae’n debyg iddo wneud yr ynys yn hunangynhaliol mewn copr am y tro cyntaf a’r unig dro yn Oes yr Efydd. Cafwyd efydd a wnaed â chopr y Gogarth yn Iwerddon ac ar draws Ewrop, o Lydaw i’r Baltig, sy’n dangos masnach dros y môr.[[cite:" + _K + "orme]] Gwnaed llawer o fwyeill, cleddyfau a chrochanau efydd iseldir Prydain, a rhai ar y Cyfandir, â chopr a gloddiwyd gan bobl gogledd Cymru.",
    "Nid oedd y Gogarth ar ei ben ei hun. Gweithiai mwynwyr Oes yr Efydd gopr yng Nghwmystwyth ym mryniau Ceredigion ac ar Fynydd Parys ym Môn, a fyddai ryw ddydd yn fwynglawdd copr mwyaf y byd. Roedd y Gorllewin wedi canfod ei alwedigaeth yn gynnar, a byddai’n ei chadw am bedair mil o flynyddoedd.",
    "!! ww-orme2",
    "## Beth Yw Mantell Aur yr Wyddgrug?",
    "Os yw’r Gogarth yn dangos cyfoeth y Gorllewin yn y ddaear, mae mantell yr Wyddgrug yn dangos beth a wnaeth ei bobl ohono. Yn 1833 roedd gweithwyr ger yr Wyddgrug yn Sir y Fflint yn codi cerrig o hen grug o’r enw Bryn yr Ellyllon pan dorasant i mewn i fedd. Dros ysgwyddau’r un a gladdwyd yno gorweddai mantell o aur pur.",
    "Gwnaed y fantell rhwng tua 1900 a 1600 CC. Curodd y gof aur hi o un ingot o aur, heb wnïad, ac yna ei gweithio’n rhesi o asennau a bothau sy’n dynwared gleiniau a phlygiadau brethyn.[[cite:" + _K + "mold]] Mae heddiw’n un o drysorau’r Amgueddfa Brydeinig, ac fe’i cyfrifir ymhlith y gweithiau aur cynhanesyddol gorau yn Ewrop gyfan. Ni adawodd neb yn iseldir y Dwyrain ddim byd tebyg. Perthynai’r un a’i gwisgai, gwraig o radd uchel yn fwyaf tebyg, i gymdeithas ddigon cyfoethog i roi ffortiwn o aur i’r bedd, a digon medrus i’w wneud.",
    "!! ww-cape",
    "O fryniau’r Gorllewin ei hun y deuai’r aur. Byddai gwregys aur Meirionnydd, o gwmpas Dolgellau, yn y cyfnod modern yn rhoi’r aur ar gyfer modrwyau priodas brenhinol, ac yn Sir Gaerfyrddin byddai’r Rhufeiniaid cyn hir yn canfod gweithfeydd aur cyfoethocaf Prydain. Saif mantell yr Wyddgrug ar ddechrau’r edau aur honno.",
    "## Oedd Gan y Gorllewin Drefi Llwythol Mawr?",
    "Oedd, ond fe’u codwyd o gerrig ar y bryniau yn hytrach na’u gwasgaru ar draws gwastadeddau’r afonydd. Mae gan Gymru gannoedd o fryngaerau, ac nid caerau yn yr ystyr gul oedd rhai ohonynt o gwbl: trefi oeddent, gyda muriau, pyrth, strydoedd a thai wedi’u gwasgu at ei gilydd.",
    "Y gorau yw Tre’r Ceiri, tref y cewri, yn uchel ar Yr Eifl yn Llŷn. O fewn ei muriau cerrig mawr mae’r Comisiwn Brenhinol yn cyfrif rhyw 158 o gytiau ac adeiladau eraill, y cynharaf ohonynt yn dai crwn. Roedd crochenwaith Rhufeinig yn llawer o’r adeiladau diweddarach, sy’n dangos bod y dref yn dal yn brysur yn y canrifoedd Rhufeinig, ymhell wedi i lawer o aneddiadau’r iseldir gael eu sgubo ymaith.[[cite:" + _K + "trc]] Ar draws y penrhyn, mae Garn Boduan uwchben Nefyn yn dal tua 170 o dai cerrig crwn o fewn ei rhagfuriau.[[cite:" + _K + "gb]] Dyma gartrefi cannoedd o bobl yn byw gyda’i gilydd, yn ffermio’r llethrau islaw ac yn gwylio llwybrau môr Bae Ceredigion.",
    "!! ww-trerceiri",
    "Ar y ffin ddwyreiniol, mae bryngaer Llanymynech yn ymestyn dros ryw 140 erw uwchben cymer Efyrnwy a Hafren, un o’r bryngaerau mwyaf ym Mhrydain, ac mae’n sefyll dros fwynglawdd copr a weithiwyd o Oes yr Haearn hyd y cyfnod Rhufeinig.[[cite:" + _K + "llan]] Anodd meddwl am ddarlun cliriach o gyfoeth y Gorllewin: bryn mawr caerog, wedi’i godi lle’r oedd y copr.",
    "## Oedd y Gorllewin yn Defnyddio Darnau Arian?",
    "Ni fathodd llwythau Cymru, yr Ordoficiaid, y Silwriaid, y Demetae a’r Deceangli, eu darnau arian eu hunain. Yn y De-ddwyrain, lle masnachai’r brenhinoedd bob wythnos â Gâl dros y Culfor, bathwyd darnau aur ac arian yn y ganrif olaf cyn Crist. Yn y Gorllewin cyfrifid cyfoeth mewn ffyrdd eraill: mewn gwartheg, yn y metel ei hun, mewn arfau cain, meirch a cherbydau, ac mewn rhoddion rhwng penaethiaid.",
    "Eto fe ddaeth darnau aur i’r gorllewin. Rhwng 2021 a 2022 cafodd chwilwyr metel yn Llangoed ym Môn bymtheg stater aur, a gyhoeddwyd yn drysor yn 2023: y celc cyntaf o ddarnau aur Oes yr Haearn a gafwyd erioed yng Nghymru. Fe’u bathwyd rhwng tua 60 ac 20 CC mewn tair bathfa yng ngwlad y Corieltauvi, yng nghanolbarth Lloegr.[[cite:" + _K + "coins]] Ni wyddys i sicrwydd sut y cyrhaeddon nhw Fôn. Defnyddid darnau o’r fath yn rhoddion rhwng gwŷr mawr, yn offrymau i’r duwiau ac weithiau i brynu pethau drud, ac mae’r amgueddfa’n awgrymu dau reswm dros ddyfod y rhain: sancteiddrwydd yr ynys, a chopr Mynydd Parys a’r Gogarth, y gallai’r Corieltauvi fod wedi’u masnachu amdano. Teithiodd yr aur hwnnw ar draws Prydain i gyrraedd Môn, ac mae’n dweud wrthym i ble yr edrychai gwŷr mawr yr ynys: at ynys y derwyddon.",
    "## Oedd Mewnforion a Moethau yn y Gorllewin?",
    "Oedd, ac mae’r prawf gorau mewn llyn bach ym Môn. Yn 1942, wrth godi maes awyr RAF y Fali, codwyd mawn o ymyl Llyn Cerrig Bach i gryfhau’r rhedfa. Ohono daeth cleddyfau, gwaywffyn, addurniadau tarianau, crochanau, barrau haearn, harneisiau meirch ac offer cerbydau, offrymau a osodwyd yn y dŵr dros genedlaethau lawer yn y canrifoedd olaf cyn dyfod y Rhufeiniaid.[[cite:" + _K + "lcb]]",
    "!! ww-lake",
    "Gwnaed peth o’r gwaith metel hwn yng Nghymru, a daeth peth o Iwerddon ac o dde a dwyrain Prydain. Anfonai penaethiaid o bob rhan o’r ynys eu pethau gorau i Fôn. Llyn Cerrig Bach yw’r arwydd cliriaf nad ymyl dlawd i Brydain oedd y Gorllewin ond ei ganol sanctaidd, y man y llifai cyfoeth iddo.",
    "!! ww-lcb",
    "Y môr a gariai’r gweddill. Mae arfordiroedd y gorllewin yn wynebu’r Iwerydd, ac am filoedd o flynyddoedd hwyliai cychod rhwng Cymru, Iwerddon, Cernyw, Llydaw a Sbaen. Ar hyd y ffordd fôr honno y cyrhaeddodd copr y Gogarth Lydaw, a’r un ffordd fôr a gariai win ac olew i Gymru fil o flynyddoedd yn ddiweddarach.",
    "## Pam y Deuai Myfyrwyr i Brydain i Ddysgu Gan y Derwyddon?",
    "Nid metel oedd cyfoeth mwyaf y Gorllewin ond dysg. Ysgrifennodd Iwl Cesar, a ymladdodd yng Ngâl ac a adwaenai’r derwyddon yno, y credid i’w dysgeidiaeth gael ei chanfod ym Mhrydain a’i chario o Brydain i Âl, ac yr âi’r rhai a fynnai ei hadnabod yn ddyfnach i Brydain i’w hastudio.[[cite:" + _K + "caes]] Y derwyddon oedd athrawon, barnwyr ac athronwyr y Brythoniaid, ceidwaid cyfraith, hanes a gwybodaeth y sêr, a hyfforddent eu disgyblion am gyhyd ag ugain mlynedd.",
    "Calon y ddysg honno oedd Môn. Pan ddisgrifiodd Tacitus ymosodiad y Rhufeiniaid yn 60 OC, galwodd yr ynys yn gadarnle’r Brythoniaid ac yn lloches pawb a wrthsafai Rufain, ac mae’n disgrifio’r derwyddon yn sefyll ar y lan â’u dwylo wedi’u codi tua’r nef wrth i’r llengoedd groesi’r Fenai.[[cite:" + _K + "ann]] Daeth Rhufain i Fôn am mai hi oedd prifddinas ysbrydol y Brydain rydd. Roedd gan y Dwyrain gyfoeth; roedd gan y Gorllewin ddoethineb, a deuai’r Dwyrain ato i ddysgu.",
    "## Pam y Daeth Rhufain i’r Gorllewin?",
    "Cipiodd Rhufain yr iseldir yn gyflym wedi 43 OC. Cymerodd y Gorllewin fwy na deng mlynedd ar hugain i’w orchfygu, ac ymladdodd Silwriaid Gwent a Morgannwg ac Ordoficiaid y gogledd un o ryfeloedd hwyaf yr holl oresgyniad. Daliai Rhufain i ddod am fod y wobr yn werth chweil.",
    "Roedd plwm y Deceangli yng ngogledd-ddwyrain Cymru’n cael ei fwrw’n foch o fewn ychydig flynyddoedd i’r goresgyniad. Mae mochyn mawr o blwm a gafwyd yng Nghaer, yn pwyso tua 190 pwys, yn dwyn enwau’r ymerawdwyr am 74 OC a’r gair DECEANGL, plwm y Deceangli.[[cite:" + _K + "pig]] Yn Llangynfelyn yng ngogledd Ceredigion, wrth yr hen sarn bren ar draws y gors, mae’r Comisiwn Brenhinol yn cofnodi gwastraff mwyndoddi plwm dros o leiaf 200 wrth 150 metr, gyda sylfaen ffwrnais, a ddyddiwyd o’r cyfnod cynhanesyddol diweddar hyd yr ail ganrif OC.[[cite:" + _K + "llg]]",
    "Y mwyaf gwerthfawr oll oedd aur. Yn Nolaucothi, ger Pumsaint yn Sir Gaerfyrddin, cododd y Rhufeiniaid gaer yn fuan wedi cyrraedd yr ardal tua 70 OC ac agor yr unig fwynglawdd aur Rhufeinig y gwyddys amdano ym Mhrydain. Torasant gloddfeydd agored a thwneli i ochr y bryn a dwyn dŵr ar hyd ffosydd ac i danciau i sgwrio’r pridd ymaith a golchi’r mwyn mâl.[[cite:" + _K + "dol]] Gweithiwyd y mwynglawdd eto yn y cyfnod modern a’i gau o’r diwedd yn 1938, ond gellir cerdded y gweithfeydd Rhufeinig hyd heddiw.",
    "!! ww-dolaucothi",
    "Cadwodd Brythoniaid y Gorllewin eu hunaniaeth drwy hyn oll. Yng Nghaerwent, Venta Silurum, tref farchnad y Silwriaid, mae carreg yn dal i sefyll a godwyd trwy ddyfarniad cyngor cymuned y Silwriaid, respublica civitatis Silurum.[[cite:" + _K + "rib311]] Roedd y Silwriaid a ymladdodd yn erbyn Rhufain am genhedlaeth yn llywodraethu eu tref eu hunain o fewn canrif.",
    "!! ww-caerwent",
    "## Beth Ddigwyddodd i’r Dwyrain a’r Gorllewin Wedi i’r Rhufeiniaid Adael?",
    "Yma mae’r hanes yn troi gryfaf o blaid y Gorllewin. Pan ddaeth rheolaeth Rhufain i ben ar ddechrau’r bumed ganrif, gwagiodd trefi dwyrain Prydain. Wrth i’r Eingl a’r Sacsoniaid ymsefydlu yn y Dwyrain, pylodd yr iaith Ladin, yr addoliad Cristnogol a’r arfer o ysgrifennu yno, ac am bron i ddwy ganrif ni chadwodd yr iseldir gofnod ysgrifenedig o’i eiddo ei hun. Ni ddiflannodd yr addoliad Cristnogol o’r Dwyrain yn llwyr: cyn i Awstin lanio yng Nghaint yn 597, addolai’r Frenhines Bertha o Gaint, tywysoges o’r Ffranciaid, gyda’i hesgob ei hun yn Eglwys Sant Martin yng Nghaergaint.[[cite:" + _K + "bertha]] Ond yn y Gorllewin y parhaodd cymunedau Cristnogol Prydain Rufeinig yn ddi-dor.",
    "Yn y Gorllewin ni chollwyd dim o’r pethau hyn. Cadwodd y Brythoniaid eu ffydd, eu Lladin a’u llythrennau. Codasant feini wedi’u cerfio yn Lladin dros eu meirw, ac mae rhai o’r meini hynny’n siarad iaith llywodraeth Rhufain. Ym Mhenmachno yng Ngwynedd mae carreg o’r bumed neu’r chweched ganrif yn darllen: ‘Yma y gorwedd Cantiorix. Dinesydd o Wynedd ydoedd, cefnder Maglos yr ynad.’[[cite:" + _K + "cisp]] Dinasyddion ac ynadon ym mryniau Gwynedd, genedlaethau wedi i’r llengoedd fynd: roedd y Gorllewin wedi cadw trefn waraidd Rhufain yn fyw.",
    "!! ww-carausius",
    "Mae carreg arall ym Mhenmachno, wedi’i cherfio dan y Chi-Rho, arwydd Crist, yn cofio Carausius yn gorwedd dan garnedd o gerrig. Ym Môn, yn Llangadwaladr, mae carreg o tua 625 OC yn anrhydeddu Cadfan, brenin Gwynedd, fel ‘y doethaf a’r enwocaf o’r holl frenhinoedd’, mewn priflythrennau Lladin cain.",
    "!! ww-cadfan",
    "## Ble Roedd Ysgolion Cymru Gynnar?",
    "Gwnaeth y Gorllewin fwy na chadw dysg; fe’i dysgodd. Yn Llanilltud Fawr ym Mro Morgannwg cadwai Illtud ysgol yr aeth ei henw dros y môr. Geilw Buchedd Samson, a ysgrifennwyd yn y seithfed ganrif, Illtud yn ddysgedicaf o’r holl Frythoniaid yn yr Hen Destament a’r Newydd ac ym mhob math o ddysg, geometreg, rhethreg, gramadeg a rhifyddeg.[[cite:" + _K + "samson]] Dysgwyd Samson, a ddaeth yn esgob yn Llydaw, yno, ac mae traddodiad yn cyfrif Gildas, Pol Aurelian a llawer o sylfaenwyr Cymru a Llydaw ymhlith disgyblion Illtud.",
    "!! ww-illtud",
    "Ysgrifennodd Gildas ei hun ei lyfr Am Ddinistr Prydain tua’r 540au, mewn Lladin cyfoethog a dysgedig, yn llawn o’r Beibl a’r awduron Rhufeinig. Mewn oes pan nad oedd gan y Dwyrain lyfrau o’i eiddo ei hun, roedd mynach o Frythoniaid y gorllewin yn ysgrifennu un a ddarllenir o hyd bymtheg canrif yn ddiweddarach. Aeth saint Cymru, Dewi, Teilo, Padarn, Cadog a’r lleill, â’r ddysg honno ar draws Cymru a thros y môr i Iwerddon a Llydaw.",
    "## Oedd Cymru’n Dal i Fasnachu â Môr y Canoldir?",
    "Oedd. Daliai’r llongau i ddod i arfordiroedd y gorllewin pan oedd porthladdoedd y dwyrain wedi tewi. Ar fryn Dinas Powys ger Caerdydd, cloddiodd Leslie Alcock rhwng 1953 a 1958 lys un o reolwyr y bumed i’r seithfed ganrif, a chanfod y casgliad mwyaf o ddeunydd o’r oes honno yn unman yng Nghymru.[[cite:" + _K + "dp]] Yn eu plith roedd llestri bwrdd cochion cain a wnaed yn nwyrain Môr y Canoldir, darnau o’r amfforâu a gariodd win ac olew olewydd o diroedd yr Ymerodraeth Fysantaidd, llestri E bras a gwydr o orllewin Gâl.[[cite:" + _K + "dp," + _K + "gla]]",
    "Yfai arglwyddi Dinas Powys win Môr y Canoldir o wydr a fewnforiwyd, mewn oes pan nad oedd iseldir y dwyrain yn masnachu â neb ar draws Môr y Canoldir o gwbl. Cafwyd yr un mewnforion mewn llysoedd eraill yn y Gorllewin, o Ddinas Emrys yn Eryri i Longbury Bank yn Sir Benfro, ac ar hyd arfordiroedd Cernyw ac Iwerddon. Roedd ffordd fôr yr Iwerydd a gariodd gopr y Gogarth i Lydaw bellach yn cario gwin Bysantiwm i frenhinoedd Cymru.",
    "## Trysorfa Prydain",
    "Rhowch y darnau at ei gilydd ac mae’r darlun yn glir. Cyn Rhufain, y Gorllewin oedd mwynglawdd a gweithdy gof aur Prydain a sedd ei dysg. Dan Rufain, hi oedd y drysorfa a dynnodd y llengoedd dros y mynyddoedd. Wedi Rhufain, hi oedd ceidwad y ffydd, yr iaith Ladin a’r gair ysgrifenedig, a’r rhan olaf o Brydain a oedd yn dal i fasnachu â byd Môr y Canoldir. Y Cymry yw etifeddion hyn oll. Pan safaf ar y Gogarth, neu yn y twneli Rhufeinig ym Mhumsaint, neu wrth garreg Cadfan, rwy’n sefyll yng nghyfoeth y Gorllewin, ac rwy’n falch ohono.",
    "## Darllen Pellach",
    "Gellir ymweld â Mwyngloddiau Copr y Gogarth, mwyngloddiau aur Dolaucothi, Caerwent ac Eglwys Illtud yn Llanilltud Fawr. Mae mantell yr Wyddgrug yn yr Amgueddfa Brydeinig, a chelc Llyn Cerrig Bach yn Amgueddfa Cymru yn Sain Ffagan a Chaerdydd. Mae cofnodion Coflein y Comisiwn Brenhinol am Dre’r Ceiri a Garn Boduan, hanes Prifysgol Lerpwl am astudiaeth y Gogarth, a gwefan Roman Inscriptions of Britain yn rhad ac am ddim i’w darllen ar-lein.",
]

STORY = dict(id="wealth-of-the-west", era="britons", art="book", mins=12, figs=FIGS,
  people=["illtud", "gildas", "cadfan"],
  places=["orme", "mold", "cerrigbach", "trerceiri", "dolaucothi", "caerwent", "llanilltud", "parys", "cwmystwyth"],
  links=[("place-orme.html", "The Great Orme mines", "Mwyngloddiau’r Gogarth"),
         ("place-dolaucothi.html", "Dolaucothi", "Dolaucothi"),
         ("place-cerrigbach.html", "Llyn Cerrig Bach", "Llyn Cerrig Bach"),
         ("place-trerceiri.html", "Tre’r Ceiri", "Tre’r Ceiri"),
         ("place-caerwent.html", "Caerwent", "Caerwent"),
         ("town-dinas-powys.html", "Dinas Powys", "Dinas Powys")],
  en=TITLE, cy=TITLE_CY,
  sumEn="How the West of Britain was the richer side: the copper of the Great Orme, the Mold gold cape, the hillfort towns of Llŷn, the druids of Anglesey, the gold and lead that drew Rome west, and after Rome the faith, Latin schools, inscribed stones and Mediterranean wine that faded in the East.",
  sumCy="Sut mai’r Gorllewin oedd ochr gyfoethocaf Prydain: copr y Gogarth, mantell aur yr Wyddgrug, trefi bryngaerau Llŷn, derwyddon Môn, yr aur a’r plwm a dynnodd Rufain tua’r gorllewin, ac wedi Rhufain y ffydd, yr ysgolion Lladin, y meini arysgrifedig a’r gwin o Fôr y Canoldir a bylodd yn y Dwyrain.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "wealth-of-the-west": dict(cy_slug="cyfoeth-y-gorllewin", picture="c:Mold cape British Museum img01.jpg",
        related=["druids", "inscribed", "copper-kingdom"],
        subjects=["britons", "industry"], dwb=[],
        refs=[(_W, "Alan Williams and Cécile Le Carlier de Veslud", "Britain’s earliest mining boom revealed", "University of Liverpool, 2019",
               "The Great Orme’s copper and how far it travelled.", "Copr y Gogarth a pha mor bell yr aeth.", _ORME),
              (_W, "The British Museum", "The Mold gold cape", "collection online",
               "The cape, its date and how it was made.", "Y fantell, ei dyddiad a sut y’i gwnaed.", _MOLD),
              (_W, "Amgueddfa Cymru", "Treasure found in Anglesey", "news, 2023",
               "The first hoard of Iron Age gold coins found in Wales.", "Y celc cyntaf o ddarnau aur Oes yr Haearn a gafwyd yng Nghymru.", _COINS),
              (_W, "RCAHMW", "Tre’r Ceiri hillfort (NPRN 95292)", "Coflein",
               "The stone town on Yr Eifl.", "Y dref gerrig ar Yr Eifl.", _TRC),
              (_W, "National Trust", "History of Dolaucothi", "online",
               "The Roman gold mine at Pumsaint.", "Y mwynglawdd aur Rhufeinig ym Mhumsaint.", _DOL),
              (_W, "Andrew Seaman and Alan Lane", "Excavation of the Dinas Powys hillfort", "Archaeologia Cambrensis 168, 2019",
               "The court and its Mediterranean imports.", "Y llys a’i fewnforion o Fôr y Canoldir.", _DP),
              (_B, "Mark Redknap and John M. Lewis; Nancy Edwards", "A Corpus of Early Medieval Inscribed Stones and Stone Sculpture in Wales",
               "University of Wales Press, 2007–2013",
               "Every early inscribed stone of Wales, Penmachno and Llangadwaladr among them.",
               "Pob carreg arysgrifedig gynnar yng Nghymru, gan gynnwys Penmachno a Llangadwaladr.", None)]),
}
