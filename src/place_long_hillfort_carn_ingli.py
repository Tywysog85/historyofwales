"""Carn Ingli, Newport, Pembrokeshire: the great stone hillfort on the crags of Mynydd Carningli above Newport and the
Nevern valley, the Mons Angelorum of the Life of St Brynach. A ten-minute hillfort page (batch 3, 17 December 2026);
the place id is "carn-ingli", so the page is place-carn-ingli.html.

Sources read 17 Dec 2026 (prefix cig-): Coflein (RCAHMW) 300426 Carn Ingli Camp (T. Driver, 2009) and 304305 Carn
Ingli open settlement (J. Wiles, 2002), read in the browser on the PC; A. H. A. Hogg, 'Gaer Fawr and Carn Ingli: two
major Pembrokeshire hill-forts', Archaeologia Cambrensis 122 (1973), OCR snippets on Welsh Journals (only the Carn
Ingli pages are used here); the Atlas of Hillforts of Britain and Ireland, record WA1923 (Lock and Ralston, 2024);
the Life of St Brynach, Latin and English, in W. J. Rees, Lives of the Cambro British Saints (1853), archive.org;
Richard Fenton, A Historical Tour through Pembrokeshire (1811), archive.org, with George Owen's words on Carn Englyn;
Baring-Gould, Burnard and Anderson on Moel Trigarn, Arch. Camb. 5th series XVII (1900), archive.org; the Pembrokeshire
Coast National Park page on Newport and Carn Ingli; the Dictionary of Welsh Biography on Joseph Hughes (Carn Ingli).
House rules: the Life is an early text told in its own words; no doubt words; miles and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_IA = "https://archive.org/details/"
_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW)",
       "Comisiwn Brenhinol Henebion Cymru (CBHC)")

CITES["cig-coflein-camp"] = src(
    "Coflein 300426", "Coflein 300426", "Carn Ingli Camp; Carningli (NPRN 300426)",
    _RC[0] + "; T. Driver, 18 December 2009", _RC[1] + "; T. Driver, 18 Rhagfyr 2009",
    "The great stone hillfort on the scree-strewn summit of Mynydd Carn-ingli, one of the largest hillforts in west "
    "Wales, not yet excavated; first recorded in the twelfth century as Mons Angelorum, where St Brynach met and spoke "
    "with angels; quoted from Fenton; first detailed survey published by A. H. A. Hogg in 1973; high, rough-built walls "
    "enclose the summit crags; the earliest phases appear to be three joined enclosures on the highest point; a fourth "
    "and largest enclosure runs north onto lower ground, crowded with stone huts and pounds and the remains of an old "
    "street or track; twelve gateways in all; small pounds and platforms on the surrounding slopes thought by Hogg to be "
    "for growing crops; Hogg read the apparently deliberate throwing down of walls as destruction after the Roman "
    "conquest, a reading that ‘might be questioned today’; around the fort, especially to the north and west, a rich "
    "landscape of old field boundaries, clearance cairns, round huts and farmsteads, ‘one of the great surviving "
    "prehistoric landscapes of southern Britain’, many of whose fields and tracks Alastair Pearson’s doctoral research "
    "traced to the Bronze Age; repair of a disturbed rampart by the National Park and volunteers reported in 2022 and "
    "on 8 April 2025.",
    "Y fryngaer gerrig fawr ar gopa sgrïog Mynydd Carn Ingli, un o fryngaerau mwyaf gorllewin Cymru, heb ei chloddio "
    "eto; fe’i cofnodwyd gyntaf yn y ddeuddegfed ganrif fel Mons Angelorum, lle cyfarfu Brynach Sant â’r angylion a "
    "siarad â hwy; dyfyniad o Fenton; cyhoeddwyd yr arolwg manwl cyntaf gan A. H. A. Hogg yn 1973; mae muriau uchel, "
    "garw yn amgáu creigiau’r copa; ymddengys mai tri lloc cydiedig ar y man uchaf yw’r cyfnodau cynharaf; mae pedwerydd "
    "lloc, y mwyaf, yn rhedeg tua’r gogledd i dir is, yn llawn cytiau a ffaldau cerrig ac olion hen stryd neu lwybr; "
    "deuddeg porth i gyd; ffaldau bach a llwyfannau ar y llethrau o amgylch y tybiai Hogg eu bod ar gyfer tyfu cnydau; "
    "darllenodd Hogg chwalu’r muriau, yn fwriadol yn ôl pob golwg, fel dinistr wedi’r goncwest Rufeinig, darlleniad y "
    "‘gellid ei amau heddiw’; o amgylch y gaer, yn enwedig i’r gogledd a’r gorllewin, tirwedd gyfoethog o hen ffiniau "
    "caeau, carneddau clirio, cytiau crwn a ffermydd, ‘un o dirweddau cynhanesyddol mawr de Prydain’, ac olrheiniodd "
    "ymchwil doethuriaeth Alastair Pearson lawer o’i chaeau a’i llwybrau i Oes yr Efydd; adroddwyd am atgyweirio "
    "rhagfur a aflonyddwyd gan y Parc Cenedlaethol a gwirfoddolwyr yn 2022 ac ar 8 Ebrill 2025.",
    url=_COF + "300426")

CITES["cig-coflein-settlement"] = src(
    "Coflein 304305", "Coflein 304305", "Carn Ingli Open Settlement (NPRN 304305)",
    _RC[0] + "; J. Wiles, 13 March 2002", _RC[1] + "; J. Wiles, 13 Mawrth 2002",
    "On the slopes below the fort: a presumed roundhouse 6 m across south of a larger enclosure 11 m across, with "
    "traces of a field system over the surrounding 2 to 3 ha.",
    "Ar y llethrau islaw’r gaer: tŷ crwn tybiedig 6 m ar draws i’r de o loc mwy 11 m ar draws, ag olion cyfundrefn "
    "gaeau dros y 2 i 3 ha o’i amgylch.",
    url=_COF + "304305")

CITES["cig-hogg1973"] = src(
    "Hogg, 1973", "Hogg, 1973",
    "A. H. A. Hogg, ‘Gaer Fawr and Carn Ingli: two major Pembrokeshire hill-forts’, Archaeologia Cambrensis 122 (1973)",
    "Cambrian Archaeological Association; read on Welsh Journals, National Library of Wales",
    "Cymdeithas Hynafiaethau Cymru; darllenwyd ar Gylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Carn Ingli stands at the east end of a long ridge smoothed by ice; the largest of the masses that escaped erosion, "
    "it rises only to 350 m but ‘commands extensive views, and is conspicuous from as far distant as Aberystwyth’; the "
    "broken double summit reaches 347 m; the wall facing is built up on tumbled rock in many short straight sections, "
    "the best piece nearly 2 m high, perhaps 3 m at most; the ramparts seem to have been extensively slighted; ‘There "
    "seem originally to have been twelve gateways’, seven with some passage walling left, three now modern gaps, two no "
    "longer visible; the small enclosures were made by clearing stones to the edge, many of them deliberately filled "
    "with soil, so they ‘must be regarded as cultivation plots’; in the main enclosure (D) nine or ten round huts and "
    "perhaps five roughly rectangular ones, and a main track to the south-west gate; another enclosure was planned but "
    "never finished; table: main fort 3.60 ha, total enclosed 4.12 ha, total area used 6.19 ha, 18 to 20 round and 8 "
    "rectangular huts; ‘Carn Ingli … seems to have been a fortified village from its first occupation, additional areas "
    "being protected with ramparts as the population increased’, set apart by its ‘cultivation terraces’, hut "
    "emplacements and multiple gateways; photograph by J. K. St Joseph.",
    "Saif Carn Ingli ym mhen dwyreiniol crib hir a lyfnhawyd gan iâ; y mwyaf o’r talpiau a ddihangodd rhag erydu, nid "
    "yw’n codi ond i 350 m ond mae’n ‘commands extensive views, and is conspicuous from as far distant as Aberystwyth’; "
    "mae’r copa dwbl toredig yn cyrraedd 347 m; codwyd wyneb y mur ar greigiau syrthiedig mewn llawer darn syth byr, a’r "
    "darn gorau bron 2 m o uchder, 3 m ar y mwyaf efallai; ymddengys fod y rhagfuriau wedi’u chwalu’n helaeth; ‘There "
    "seem originally to have been twelve gateways’, saith ag ychydig o furiau tramwyfa’n aros, tri’n fylchau modern "
    "bellach, dau heb eu gweld mwyach; gwnaed y llociau bach drwy glirio cerrig i’r ymyl, a llawer wedi’u llenwi â "
    "phridd yn fwriadol, felly ‘must be regarded as cultivation plots’; yn y prif loc (D) naw neu ddeg cwt crwn ac efallai "
    "pump bras hirsgwar, a phrif lwybr i’r porth de-orllewinol; cynlluniwyd lloc arall ond ni’i gorffennwyd; tabl: y brif "
    "gaer 3.60 ha, cyfanswm wedi’i amgáu 4.12 ha, cyfanswm a ddefnyddiwyd 6.19 ha, 18 i 20 cwt crwn ac 8 hirsgwar; ‘Carn "
    "Ingli … seems to have been a fortified village from its first occupation, additional areas being protected with "
    "ramparts as the population increased’, ar wahân oherwydd ei ‘cultivation terraces’, ei llwyfannau cytiau a’i phyrth "
    "lluosog; llun gan J. K. St Joseph.",
    url="https://journals.library.wales/view/4718179/4746398/93")

CITES["cig-atlas"] = src(
    "Atlas of Hillforts", "Atlas of Hillforts", "Carn Ingli, Pembrokeshire (WA1923)",
    "G. Lock and I. Ralston, Atlas of Hillforts of Britain and Ireland, 2024 (CC BY-SA 4.0)",
    "G. Lock ac I. Ralston, Atlas of Hillforts of Britain and Ireland, 2024 (CC BY-SA 4.0)",
    "An outstanding, commanding, high and rocky stone-built partial contour hillfort on the summit of Mynydd Carn-ingli, "
    "overlooking the Nyfer estuary to the north and the head of the Gwaun valley to the south; triangular, with two "
    "peaks and a saddle; about 3.5 ha inside; cross-walls suggest four sections and phases, the first around the north "
    "summit; perhaps nine entrances and posterns; numerous huts and platforms inside and outside; scheduled monument "
    "PE011; Dyfed HER 1494; stream about a third of a mile outside; set in an ancient landscape of fields and tracks.",
    "Bryngaer gyfuchlin rannol ragorol, uchel a chreigiog wedi’i chodi o gerrig ar gopa Mynydd Carn Ingli, yn edrych dros "
    "aber Nyfer i’r gogledd a blaen Cwm Gwaun i’r de; trionglog, â dau gopa a bwlch; tua 3.5 ha y tu mewn; mae muriau "
    "croes yn awgrymu pedair rhan a chyfnod, a’r cyntaf o amgylch y copa gogleddol; efallai naw mynedfa a phorth cefn; "
    "llawer o gytiau a llwyfannau y tu mewn a’r tu allan; heneb gofrestredig PE011; CAH Dyfed 1494; nant tua thraean "
    "milltir y tu allan; mewn tirwedd hynafol o gaeau a llwybrau.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1923.html")

CITES["cig-vita"] = src(
    "Life of St Brynach", "Buchedd Brynach",
    "Vita Sancti Bernachi, the Life of St Brynach, from British Library MS Cotton Vespasian A xiv; Latin text and English translation in W. J. Rees, Lives of the Cambro British Saints (Llandovery, 1853)",
    "Welsh MSS Society; archive.org", "Cymdeithas Llawysgrifau Cymreig; archive.org",
    "Brynach, guided by an angel, found a white sow and her young on the banks of the Caman and settled at Nevern; "
    "Clechre, lord of the district, gave way to him and went to Cornwall; ‘he enjoyed frequently the sight and discourse "
    "of angels; and the mountain on which they met, at the foot of which a church was built, was called The Mountain of "
    "Angels’ (Latin: ‘mons ille in quo conveniebant, in cujus videlicet pede ecclesia fabricata est, mons angelorum "
    "appellatus est’); Rees’s note: ‘supposed to be the same as that at present called Carn Ingli, a corruption of the "
    "name Carn Engylion, which overhangs Nevern’ (citing Fenton, p. 543); wild beasts grew tame at his word: two stags "
    "drew his cart and a wolf herded his cow; Rees’s notes (from Professor Rees’s Essay on the Welsh Saints): Brynach was spiritual instructor to Brychan of Brycheiniog, called in the Triads Brynach Wyddel; said to have married Corth or Cymorth, a daughter of Brychan, living in Emlyn, with a son Gerwyn and daughters Mwynwen, Gwennan and Gwenlliw; founder of Llanfrynach in Brecknockshire and in Glamorgan, and of Llanfyrnach, Dinas and Nevern in Pembrokeshire; commemorated on the seventh of the Ides of April, the day of his death.",
    "Wedi’i dywys gan angel, cafodd Brynach hwch wen a’i rhai bach ar lan y Caman ac ymsefydlodd yn Nanhyfer; ildiodd "
    "Clechre, arglwydd y fro, iddo a mynd i Gernyw; ‘mwynhâi’n fynych olwg ac ymddiddan angylion; a’r mynydd lle y "
    "cyfarfyddent, ac wrth ei droed yr adeiladwyd eglwys, a elwid Mynydd yr Angylion’ (Lladin: ‘mons ille in quo "
    "conveniebant, in cujus videlicet pede ecclesia fabricata est, mons angelorum appellatus est’); nodyn Rees: tybir "
    "mai hwn yw’r mynydd a elwir heddiw’n Garn Ingli, llygriad o’r enw Carn Engylion, sy’n crogi uwchben Nanhyfer (gan "
    "ddyfynnu Fenton, t. 543); dofai bwystfilod gwyllt wrth ei air: tynnai dau garw ei gerbyd a bugeiliai blaidd ei fuwch; nodiadau Rees (o Essay on the Welsh Saints yr Athro Rees): Brynach oedd athro ysbrydol Brychan Brycheiniog, a elwir yn y Trioedd yn Brynach Wyddel; dywedir iddo briodi Corth neu Cymorth, merch Brychan, a drigai yn Emlyn, a chael mab, Gerwyn, a merched, Mwynwen, Gwennan a Gwenlliw; sylfaenydd Llanfrynach ym Mrycheiniog ac ym Morgannwg, a Llanfyrnach, Dinas a Nanhyfer yn Sir Benfro; cofféir ef ar y seithfed o Idau Ebrill, dydd ei farw.",
    url=_IA + "livesofthecambro00reesuoft")

CITES["cig-fenton"] = src(
    "Fenton, 1811", "Fenton, 1811",
    "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), pp. 542–3 and 557–8, quoting George Owen of Henllys",
    "archive.org (Wellcome Collection copy)", "archive.org (copi Casgliad Wellcome)",
    "Brynach was visited by angels and the place was called Mons Angelorum, ‘which could be no other than that which is "
    "now called Carn Engylion, or, as it is corrupted, Carn Englyn’; from the top, ‘a most pleasing prospect of the bays "
    "of Newport and Fishguard, the vale of Nevern on one side, and that of the Gwayn on the other’; its summit ‘bears "
    "marks of early habitation’; George Owen: ‘the high sharpe rocke over Newport, called Carn Englyn, supposed by the "
    "vulgar to take its appellative from a Cawr or giant of that name’; its pasture given in common by Nicholas son of "
    "Martin, lord of Cemais, to the burgesses of Newport; Fenton adds in a note that the saint’s chief resort is supposed to have been above Cerrig Meibion Owen, by a well ringed with a stone wall five or six feet thick called Buarth Byrnach, Brynach’s Fold; ‘noe snowe stayeth on it by reason of the neernes of the sea’; "
    "Frenni Fawr and Carn Englyn ‘stand as captaine and lieutenant’ of the Preseli range, with Cwm Cerwyn ‘standard "
    "bearer’.",
    "Ymwelai angylion â Brynach a gelwid y lle’n Mons Angelorum, ‘which could be no other than that which is now called "
    "Carn Engylion, or, as it is corrupted, Carn Englyn’; o’r copa, ‘a most pleasing prospect of the bays of Newport and "
    "Fishguard, the vale of Nevern on one side, and that of the Gwayn on the other’; mae ei gopa’n ‘bears marks of early "
    "habitation’; George Owen: ‘the high sharpe rocke over Newport, called Carn Englyn, supposed by the vulgar to take "
    "its appellative from a Cawr or giant of that name’; rhoddwyd ei borfa’n gomin gan Nicholas fab Martin, arglwydd "
    "Cemais, i fwrdeisiaid Trefdraeth; ychwanega Fenton mewn nodyn y tybir mai uwchben Cerrig Meibion Owen yr oedd prif gyrchfan y sant, wrth ffynnon â mur cerrig pump neu chwe throedfedd o drwch o’i hamgylch a elwir Buarth Byrnach; ‘noe snowe stayeth on it by reason of the neernes of the sea’; saif Frenni Fawr "
    "a Charn Englyn ‘as captaine and lieutenant’ cadwyn y Preseli, a Chwm Cerwyn yn ‘standard bearer’.",
    url=_IA + "b22013179")

CITES["cig-trigarn1900"] = src(
    "Baring-Gould and others, 1900", "Baring-Gould ac eraill, 1900",
    "S. Baring-Gould, R. Burnard and I. K. Anderson, ‘Exploration of Moel Trigarn’, Archaeologia Cambrensis, 5th series, vol. XVII (1900), 189–211",
    "Cambrian Archaeological Association; archive.org", "Cymdeithas Hynafiaethau Cymru; archive.org",
    "Moel Trigarn is ‘within sight and signalling distance of a second very important fortification on Carn Ingli, that "
    "commands Newport’, which is in sight of Carn Fawr above Fishguard, which is in sight of St David’s Head; the four "
    "stone-walled camps ‘are apparently of the same period, as their characteristics are very similar’.",
    "Mae Moel Trigarn ‘within sight and signalling distance of a second very important fortification on Carn Ingli, that "
    "commands Newport’, sydd yng ngolwg Carn Fawr uwchben Abergwaun, sydd yng ngolwg Penmaen Dewi; mae’r pedwar gwersyll "
    "â muriau cerrig ‘apparently of the same period, as their characteristics are very similar’.",
    url=_IA + "sim_archaeologia-cambrensis_1900-07_17_67")

CITES["cig-pcnp"] = src(
    "Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro", "Newport and Carn Ingli (Land of Legends)",
    "Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro",
    "Carn Ingli, sometimes called the Mountain of Angels, where St Brynach is said to have lived; a dream led him to "
    "Nevern and a white sow to the place of his church; he built a simple cell high among the crags of Carn Ingli and "
    "spent hours and days there in prayer, communing with the angels; two stags drew his cart and a tame wolf minded his "
    "cow; the cuckoo sang first in Nevern every year; he died on 7 April and was carried up by angels from the summit; "
    "7 April is still kept as his feast day.",
    "Carn Ingli, a elwir weithiau’n Fynydd yr Angylion, lle dywedir i Frynach Sant fyw; arweiniodd breuddwyd ef i "
    "Nanhyfer a hwch wen i fan ei eglwys; cododd gell syml yn uchel ymhlith creigiau Carn Ingli a threulio oriau a "
    "dyddiau yno mewn gweddi, yn ymddiddan â’r angylion; tynnai dau garw ei gerbyd a gwyliai blaidd dof ei fuwch; canai’r "
    "gog gyntaf yn Nanhyfer bob blwyddyn; bu farw ar 7 Ebrill a’i gludo i fyny gan angylion o’r copa; cedwir 7 Ebrill "
    "o hyd yn ŵyl iddo.",
    url="https://www.pembrokeshirecoast.wales/about-the-national-park/culture-and-heritage/land-of-legends/newport-and-carn-ingli/")

CITES["cig-dwb-hughes"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "HUGHES, JOSEPH (Carn Ingli; 1803–1863), cleric and eisteddfodic poet",
    "Daniel Williams; National Library of Wales", "Daniel Williams; Llyfrgell Genedlaethol Cymru",
    "Born on Palm Sunday 1803 at Parcau, Newport, Pembrokeshire; ordained 1828–9; perpetual curate of Meltham in "
    "Yorkshire until his death on 8 November 1863; ‘He was known in Wales as Carn Ingli’; returned nearly every year for "
    "the national eisteddfod, which he often conducted; with Ab Ithel the chief promoter of the Llangollen eisteddfod of "
    "1858; a translator into Cymraeg and writer of englynion.",
    "Ganed ar Sul y Blodau 1803 ym Mharcau, Trefdraeth, Sir Benfro; urddwyd 1828–9; curad parhaol Meltham yn Swydd Efrog "
    "hyd ei farw ar 8 Tachwedd 1863; fe’i hadwaenid yng Nghymru fel Carn Ingli; dychwelai bron bob blwyddyn i’r "
    "eisteddfod genedlaethol, a arweiniodd yn aml; gydag Ab Ithel prif hyrwyddwr eisteddfod Llangollen 1858; cyfieithydd "
    "i’r Gymraeg a lluniwr englynion.",
    url="https://biography.wales/article/s-HUGH-JOS-1803")

LONG["carn-ingli"] = dict(
    en=[
        "Above the little town of Newport in north Pembrokeshire rises a hill of broken crags and scree. Its name is Carn "
        "Ingli, and its summit is crowned by one of the largest stone hillforts in west Wales, a walled village of the "
        "Britons with huts, pounds and a dozen gateways set among the rocks.[[cite:cig-coflein-camp]] It is also a holy "
        "mountain. In the twelfth century it was written down as Mons Angelorum, the Mountain of the Angels, the place where "
        "St Brynach of Nevern met and spoke with angels.[[cite:cig-coflein-camp,cig-vita]]",
        "Few hills in Wales carry so much in one place: a great fort of the Iron Age, a field landscape older still spread "
        "across its slopes, and the memory of a saint of the age of the saints, all within sight of the sea.",
        "## The Mountain Above Newport",
        "Carn Ingli stands at the eastern end of a long ridge whose surface was smoothed by the ice. It is the largest of the "
        "rocky masses that stood high enough to escape that grinding, and so its top is a tumble of crags. It rises to only "
        "about 1,150 feet, yet it commands wide views and can be seen from as far away as Aberystwyth.[[cite:cig-hogg1973]] "
        "Below it to the north lies the estuary of the Nyfer and the harbour of Newport; to the south lies the head of the "
        "Gwaun valley.[[cite:cig-atlas]]",
        "The view impressed the writers who climbed it. Richard Fenton, in his tour of Pembrokeshire published in 1811, wrote "
        "that the top gave ‘a most pleasing prospect of the bays of Newport and Fishguard, the vale of Nevern on one side, and "
        "that of the Gwayn on the other’.[[cite:cig-fenton]]",
        "## Brynach and the Mountain of the Angels",
        "The Life of St Brynach, preserved in a manuscript in the British Library and printed with an English translation in "
        "1853, tells how the saint came to Nevern. An angel told him to travel on until he saw a wild white sow with her "
        "piglets, and to make his home there. He found them on the banks of the Caman, where his church was built, and the "
        "lord of the district, Clechre, gave the place to him and went away to end his days in Cornwall.[[cite:cig-vita]]",
        "Then the Life speaks of the mountain. Brynach fasted, kept vigil and gave all he could to the poor, and he led a life "
        "so pleasing to God that ‘he enjoyed frequently the sight and discourse of angels; and the mountain on which they met, "
        "at the foot of which a church was built, was called The Mountain of Angels’.[[cite:cig-vita]] The Latin calls it "
        "mons angelorum.[[cite:cig-vita]]",
        "Fenton was certain which mountain was meant: Mons Angelorum ‘could be no other than that which is now called Carn "
        "Engylion, or, as it is corrupted, Carn Englyn’, the rock of the angels, standing over Nevern, the chief of all the "
        "churches dedicated to Brynach.[[cite:cig-fenton]] The editor of the Life, W. J. Rees, followed him, and the Royal "
        "Commission today records the hill as the place where Brynach met the angels.[[cite:cig-vita,cig-coflein-camp]]",
        "The same Life tells that wild beasts grew tame at Brynach’s word. When he moved from one house to another, two stags "
        "came from the herd to draw his cart, and a wolf kept his cow, driving her to pasture in the morning and bringing her "
        "safely home at night.[[cite:cig-vita]] The National Park keeps the tradition that the saint built a simple cell high "
        "among the crags of Carn Ingli, spending hours and even days there in prayer, and that when he died on 7 April the "
        "angels carried him up from its summit. The day is still his feast.[[cite:cig-pcnp]]",
        "## Who Was Brynach?",
        "W. J. Rees, who printed the Life, gathered in his notes what the old Welsh records say of the saint. Brynach was the "
        "spiritual teacher of Brychan, king of Brycheiniog, and the Welsh Triads call him Brynach Wyddel, Brynach the Irishman. "
        "He is said to have married Corth, one of Brychan’s daughters, who lived in Emlyn, and to have had a son, Gerwyn, and "
        "three daughters, Mwynwen, Gwennan and Gwenlliw.[[cite:cig-vita]]",
        "His churches tell where he worked: Llanfrynach in Brecknockshire and another Llanfrynach in Glamorgan, and in "
        "Pembrokeshire Llanfyrnach, Dinas and Nevern. He was remembered on the seventh day before the Ides of April, the "
        "seventh of the month, the day of his death.[[cite:cig-vita]] Fenton heard that the saint’s favourite retreat was "
        "a spring on the mountainside above Cerrig Meibion Owen, ringed by a stone wall five or six feet thick and called "
        "Buarth Byrnach, Brynach’s Fold.[[cite:cig-fenton]]",
        "## George Owen’s Captain and Lieutenant",
        "Around 1600 George Owen of Henllys, lord of Cemais, described the hills of his lordship, and Fenton printed his words. "
        "Owen called the hill ‘the high sharpe rocke over Newport, called Carn Englyn’, and said that common people believed it "
        "took its name from a giant. Its pasture, he wrote, had been given in common by Nicholas son of Martin, lord of Cemais, "
        "to the burgesses of his town of Newport, ‘which they enjoy to this day’. It was the best of sheep pasture, and ‘noe "
        "snowe stayeth on it by reason of the neernes of the sea’.[[cite:cig-fenton]]",
        "Owen pictured the whole Preseli range as an army on the march. Frenni Fawr at the east end and Carn Ingli at the west "
        "‘stand as captaine and lieutenant, the one leading the vanne-garde, the other following the rerewarde’, while Cwm "
        "Cerwyn, the highest, between them, could claim the place of standard bearer.[[cite:cig-fenton]]",
        "## The Stone Fort",
        "The fort itself is built into the crags. High, rough walls run from outcrop to outcrop around the summit, so that the "
        "rock and the rampart make one defence.[[cite:cig-coflein-camp,cig-atlas]] The outer face of the wall was set on the "
        "tumbled boulders of the hillside wherever good blocks could be found to build on, so its line runs in many short "
        "straight lengths. The best piece of facing still stands nearly 6½ feet high, and A. H. A. Hogg, who surveyed the fort, "
        "thought that the walls had stood about 10 feet high at most.[[cite:cig-hogg1973]]",
        "Hogg published the first detailed survey in 1973. He found that the fort had grown in stages. The Royal Commission "
        "reads its earliest phases as three joined enclosures on the highest point, built and enlarged over several periods. "
        "The fourth and largest enclosure runs north onto lower ground and is crowded with stone huts and pounds, with the "
        "remains of an old street or track running through it.[[cite:cig-coflein-camp]] The main fort covers about 9 acres, "
        "and with its outer enclosures about 10 acres; counting the worked ground just outside the walls, the people of Carn "
        "Ingli used about 15 acres of the hilltop.[[cite:cig-hogg1973]]",
        "Hogg also found five separate stretches of wall outside the fort, built like the ramparts, which seem to mark out "
        "one more enclosure that was planned but never finished.[[cite:cig-hogg1973]]",
        "## Twelve Gateways",
        "The most unusual thing about Carn Ingli is the number of its gates. Hogg wrote that there seem originally to have "
        "been twelve gateways, including one through each of the three cross-walls that divide the enclosures. Seven still "
        "keep some of their passage walling, three now survive only as modern gaps, and two can no longer be seen.[[cite:cig-hogg1973]] "
        "The Royal Commission points out that twelve openings would be a great many for defenders to hold, and that parts of "
        "the fort may be far older than the Iron Age, reaching back to the Neolithic or the Bronze Age.[[cite:cig-coflein-camp]]",
        "Tracks still run from the gateways across the inside of the fort. In the largest enclosure a main track leads to the "
        "south-west gate, and others can be traced joining it from the other gates.[[cite:cig-hogg1973]]",
        "## Inside the Enclosures",
        "Hogg lettered the enclosures and walked each in turn. The highest of them takes in the two main summits of the hill, "
        "and its sides are so steep that less than half its circuit needed a built wall. The wall that once divided it from "
        "the next enclosure must have been one of the most massive on the site, though it is now completely ruined, and the "
        "gap in it probably marks the original gate.[[cite:cig-hogg1973]]",
        "In the south-east, a gateway leads into a further enclosure, and much of its ground was fit for living on. It is "
        "criss-crossed by a complex pattern of slight walls. Another enclosure below the main fort is so broken and rocky "
        "inside that only two small plots can be made out in it, and higher up the slope lies a well-made terraced platform.[[cite:cig-hogg1973]]",
        "Hogg admitted that two things every student of a hillfort wants, its true area and the number of its houses, could "
        "not be given exactly here, even though Carn Ingli had escaped serious damage. The ramparts merge into natural scree "
        "that made much of the enclosed ground useless, and telling a hut platform from a garden plot is a matter of "
        "judgement. He compared it with the stone forts of Caernarfonshire, where between about 2½ and 5 dwellings stood on "
        "each acre.[[cite:cig-hogg1973]]",
        "## Houses and Small Fields on the Rock",
        "Inside the walls are the places where houses stood. In the largest enclosure Hogg recognised the sites of nine or ten "
        "round huts and perhaps five roughly rectangular ones. Across the whole fort and the ground just outside it he counted "
        "some eighteen to twenty round huts and eight rectangular buildings.[[cite:cig-hogg1973]]",
        "Among them is something rarer. The rocky ground is covered with small enclosures made by pulling the stones aside and "
        "piling them at the edge, so as to make little level terraces. Many seem to have been deliberately filled with soil. "
        "One or two were left bare, never finished, and they show as shallow, saucer-like hollows with a raised rim. Hogg concluded that these were plots for growing crops, carved out of a hill of scree.[[cite:cig-hogg1973]] The Royal "
        "Commission and the Atlas of Hillforts both record these pounds and platforms on the slopes around the fort, made in "
        "prehistory to grow crops in thin, stony soil.[[cite:cig-coflein-camp,cig-atlas]]",
        "Hogg’s verdict was clear. Carn Ingli, he wrote, ‘seems to have been a fortified village from its first occupation, "
        "additional areas being protected with ramparts as the population increased’. Its cultivation terraces, its hut sites "
        "and its many gateways set it apart from most hillforts in Britain.[[cite:cig-hogg1973]]",
        "## The Walls Thrown Down",
        "Long stretches of the rampart have been thrown down. Hogg thought that this was done on purpose, and he read it as the "
        "work of Roman soldiers after the conquest of Wales, pulling down the defences of a people who had stood against "
        "them.[[cite:cig-hogg1973,cig-coflein-camp]] The Royal Commission treats that reading with caution today, and the fort "
        "has never been excavated, so the date of the slighting waits for a dig to settle it.[[cite:cig-coflein-camp]]",
        "## Fields Older Than the Fort",
        "Carn Ingli does not stand alone on a bare hill. All around it, especially on the lower slopes to the north and west, "
        "lies a rich landscape of old field walls, clearance cairns, round huts and farmsteads that has never been ploughed in "
        "modern times. The Royal Commission counts it among the great surviving prehistoric landscapes of southern Britain. "
        "Alastair Pearson of the University of Portsmouth, in his doctoral research, traced many of these fields and worn "
        "tracks back to the Bronze Age.[[cite:cig-coflein-camp]]",
        "Lower down the slope, for example, the Royal Commission records the ring of a round house about 20 feet across beside "
        "a larger enclosure, with traces of fields spread over the five to seven acres around it.[[cite:cig-coflein-settlement]] "
        "The people of Carn Ingli farmed the hill from its foot to its crown.",
        "## A Chain of Stone Forts",
        "Carn Ingli belongs to a family of great stone forts in north Pembrokeshire. When Sabine Baring-Gould and his "
        "companions dug at Foel Drygarn in 1899, they noted that it stood within sight and signalling distance of ‘a second very "
        "important fortification on Carn Ingli, that commands Newport’. Carn Ingli in turn is in sight of Carn Fawr above "
        "Fishguard, and Carn Fawr of the fort on St David’s Head. The four stone-walled camps, they wrote, were apparently of "
        "the same period, so alike were they.[[cite:cig-trigarn1900]] Along with these, the Royal Commission ranks Carn Ingli "
        "among the largest hillforts of the north of the county.[[cite:cig-coflein-camp]]",
        "## Carn Ingli the Bard",
        "The mountain also gave its name to a son of the parish. Joseph Hughes was born on Palm Sunday 1803 at Parcau in "
        "Newport, below the hill. He became a priest and spent his working life in Yorkshire as the perpetual curate of "
        "Meltham, but in Wales he was known by his bardic name, Carn Ingli. He came home nearly every year for the national "
        "eisteddfod, often conducted it, and with Ab Ithel was the chief promoter of the great eisteddfod at Llangollen in "
        "1858. He died at Meltham on 8 November 1863.[[cite:cig-dwb-hughes]]",
        "## Visiting Carn Ingli",
        "Mynydd Carningli is open hill above Newport, and paths climb to the summit from the lanes around the town. The fort "
        "is a scheduled monument, and its rocky nature has kept it in good condition despite many visitors.[[cite:cig-atlas]] "
        "In 2022 and again in April 2025 the National Park and its volunteers repaired a stretch of rampart that had been "
        "disturbed.[[cite:cig-coflein-camp]] Below the hill stand Newport Castle and the church of Nevern, Brynach’s own "
        "foundation, and a few miles to the east the tomb of Pentre Ifan.",
        "Carn Ingli holds the whole long story of the land of Cemais in one place. The Britons farmed its slopes, walled its "
        "crags and filled its enclosures with houses and little fields. Brynach climbed it to pray and gave it the name it "
        "still carries. George Owen saw it leading the rearguard of the Preseli hills, and a bard of Newport carried its name "
        "to every eisteddfod. The Mountain of the Angels still stands over the town and the bay.",
        "-> person-brynach.html | Brynach, the saint of Nevern",
        "-> text-vita-brynach.html | The Life of Brynach",
        "-> place-newport-castle-pembrokeshire.html | Newport Castle, Pembrokeshire",
        "-> place-nevern-castle.html | Nevern Castle",
        "-> place-pentreifan.html | Pentre Ifan",
        "-> place-foel-drygarn.html | Foel Drygarn, the hill of three cairns",
        "-> place-castellhenllys.html | Castell Henllys",
        "-> story-hillforts.html | The hillforts of Wales",
    ],
    cy=[
        "Uwchben tref fach Trefdraeth yng ngogledd Sir Benfro cyfyd bryn o greigiau drylliog a sgri. Carn Ingli yw ei enw, ac "
        "mae ei gopa wedi’i goroni gan un o fryngaerau cerrig mwyaf gorllewin Cymru, pentref caerog y Brythoniaid â chytiau, "
        "ffaldau a dwsin o byrth wedi’u gosod ymhlith y creigiau.[[cite:cig-coflein-camp]] Mae hefyd yn fynydd sanctaidd. Yn "
        "y ddeuddegfed ganrif fe’i cofnodwyd fel Mons Angelorum, Mynydd yr Angylion, y man lle cyfarfu Brynach Sant o "
        "Nanhyfer â’r angylion a siarad â hwy.[[cite:cig-coflein-camp,cig-vita]]",
        "Ychydig o fryniau Cymru sy’n cario cymaint mewn un lle: caer fawr o Oes yr Haearn, tirwedd o gaeau hŷn fyth wedi’i "
        "thaenu ar draws ei llethrau, a chof am sant o oes y saint, a’r cyfan o fewn golwg y môr.",
        "## Y Mynydd Uwchben Trefdraeth",
        "Saif Carn Ingli ym mhen dwyreiniol crib hir y llyfnhawyd ei hwyneb gan yr iâ. Hwn yw’r mwyaf o’r talpiau creigiog a "
        "safai’n ddigon uchel i ddianc rhag y malu hwnnw, ac felly pentwr o greigiau yw ei gopa. Nid yw’n codi ond i tua 1,150 "
        "troedfedd, ac eto mae’n gweld ymhell a gellir ei weld mor bell ag Aberystwyth.[[cite:cig-hogg1973]] Islaw iddo i’r "
        "gogledd mae aber Nyfer a harbwr Trefdraeth; i’r de mae blaen Cwm Gwaun.[[cite:cig-atlas]]",
        "Gwnaeth yr olygfa argraff ar yr awduron a’i dringodd. Ysgrifennodd Richard Fenton, yn ei daith drwy Sir Benfro a "
        "gyhoeddwyd yn 1811, fod y copa’n rhoi ‘a most pleasing prospect of the bays of Newport and Fishguard, the vale of "
        "Nevern on one side, and that of the Gwayn on the other’.[[cite:cig-fenton]]",
        "## Brynach a Mynydd yr Angylion",
        "Mae Buchedd Brynach Sant, a gadwyd mewn llawysgrif yn y Llyfrgell Brydeinig ac a argraffwyd gyda chyfieithiad "
        "Saesneg yn 1853, yn adrodd sut y daeth y sant i Nanhyfer. Dywedodd angel wrtho am deithio ymlaen nes gweld hwch wen "
        "wyllt a’i pherchyll, a gwneud ei gartref yno. Fe’u cafodd ar lan y Caman, lle codwyd ei eglwys, a rhoddodd arglwydd y "
        "fro, Clechre, y lle iddo a mynd ymaith i orffen ei ddyddiau yng Nghernyw.[[cite:cig-vita]]",
        "Yna mae’r Fuchedd yn sôn am y mynydd. Ymprydiai Brynach, gwyliai a rhoddai’r cyfan a allai i’r tlodion, a bu fyw "
        "bywyd mor dderbyniol gan Dduw fel ‘y mwynhâi’n fynych olwg ac ymddiddan angylion; a’r mynydd lle y cyfarfyddent, ac "
        "wrth ei droed yr adeiladwyd eglwys, a elwid Mynydd yr Angylion’.[[cite:cig-vita]] Mons angelorum yw ei enw yn y "
        "Lladin.[[cite:cig-vita]]",
        "Roedd Fenton yn sicr pa fynydd a olygid: ni allai Mons Angelorum fod yn ddim ond yr hyn a elwir heddiw’n Garn "
        "Engylion, neu, o’i lygru, Carn Englyn, craig yr angylion, yn sefyll uwchben Nanhyfer, y bennaf o’r holl eglwysi a "
        "gysegrwyd i Frynach.[[cite:cig-fenton]] Dilynodd golygydd y Fuchedd, W. J. Rees, ef, ac mae’r Comisiwn Brenhinol "
        "heddiw’n cofnodi’r bryn fel y man lle cyfarfu Brynach â’r angylion.[[cite:cig-vita,cig-coflein-camp]]",
        "Mae’r un Fuchedd yn adrodd i fwystfilod gwyllt ddofi wrth air Brynach. Pan symudai o un tŷ i’r llall, deuai dau garw "
        "o’r gyr i dynnu ei gerbyd, a chadwai blaidd ei fuwch, gan ei gyrru i’r borfa yn y bore a’i dwyn adref yn ddiogel gyda’r "
        "nos.[[cite:cig-vita]] Mae’r Parc Cenedlaethol yn cadw’r traddodiad i’r sant godi cell syml yn uchel ymhlith creigiau "
        "Carn Ingli, gan dreulio oriau a hyd yn oed ddyddiau yno mewn gweddi, ac i’r angylion, pan fu farw ar 7 Ebrill, ei gludo "
        "i fyny o’i gopa. Mae’r dydd yn ŵyl iddo o hyd.[[cite:cig-pcnp]]",
        "## Pwy Oedd Brynach?",
        "Casglodd W. J. Rees, a argraffodd y Fuchedd, yn ei nodiadau yr hyn a ddywed hen gofnodion Cymru am y sant. Brynach "
        "oedd athro ysbrydol Brychan, brenin Brycheiniog, ac mae’r Trioedd yn ei alw’n Brynach Wyddel. Dywedir iddo briodi "
        "Corth, un o ferched Brychan, a drigai yn Emlyn, a chael mab, Gerwyn, a thair merch, Mwynwen, Gwennan a "
        "Gwenlliw.[[cite:cig-vita]]",
        "Mae ei eglwysi’n dangos lle y bu’n gweithio: Llanfrynach ym Mrycheiniog a Llanfrynach arall ym Morgannwg, ac yn Sir "
        "Benfro Llanfyrnach, Dinas a Nanhyfer. Fe’i cofid ar y seithfed dydd cyn Idau Ebrill, y seithfed o’r mis, dydd ei "
        "farw.[[cite:cig-vita]] Clywodd Fenton mai hoff encil y sant oedd ffynnon ar lethr y mynydd uwchben Cerrig Meibion "
        "Owen, â mur cerrig pump neu chwe throedfedd o drwch o’i hamgylch, a elwir Buarth Byrnach.[[cite:cig-fenton]]",
        "## Capten a Lefftenant George Owen",
        "Tua 1600 disgrifiodd George Owen o Henllys, arglwydd Cemais, fryniau ei arglwyddiaeth, ac argraffodd Fenton ei eiriau. "
        "Galwodd Owen y bryn yn ‘the high sharpe rocke over Newport, called Carn Englyn’, a dywedodd fod y werin yn credu iddo "
        "gael ei enw oddi wrth gawr. Roedd ei borfa, meddai, wedi’i rhoi’n gomin gan Nicholas fab Martin, arglwydd Cemais, i "
        "fwrdeisiaid ei dref Trefdraeth, ‘which they enjoy to this day’. Hon oedd y borfa ddefaid orau, ac ‘noe snowe stayeth on "
        "it by reason of the neernes of the sea’.[[cite:cig-fenton]]",
        "Darluniai Owen gadwyn gyfan y Preseli fel byddin ar ymdaith. Mae Frenni Fawr yn y pen dwyreiniol a Charn Ingli yn y "
        "gorllewin yn ‘stand as captaine and lieutenant, the one leading the vanne-garde, the other following the rerewarde’, "
        "tra gallai Cwm Cerwyn, yr uchaf, rhyngddynt, hawlio lle’r banerwr.[[cite:cig-fenton]]",
        "## Y Gaer Gerrig",
        "Mae’r gaer ei hun wedi’i hadeiladu i mewn i’r creigiau. Mae muriau uchel, garw yn rhedeg o frigiad i frigiad o amgylch "
        "y copa, fel bod y graig a’r rhagfur yn gwneud un amddiffynfa.[[cite:cig-coflein-camp,cig-atlas]] Gosodwyd wyneb allanol "
        "y mur ar glogfeini syrthiedig y llethr lle bynnag y ceid blociau da i adeiladu arnynt, felly mae ei linell yn rhedeg "
        "mewn llawer darn syth byr. Mae’r darn gorau o wyneb yn dal bron 6½ troedfedd o uchder, a thybiai A. H. A. Hogg, a "
        "arolygodd y gaer, fod y muriau wedi sefyll tua 10 troedfedd o uchder ar y mwyaf.[[cite:cig-hogg1973]]",
        "Cyhoeddodd Hogg yr arolwg manwl cyntaf yn 1973. Cafodd fod y gaer wedi tyfu fesul cam. Mae’r Comisiwn Brenhinol yn "
        "darllen ei chyfnodau cynharaf fel tri lloc cydiedig ar y man uchaf, wedi’u codi a’u helaethu dros sawl cyfnod. Mae’r "
        "pedwerydd lloc, y mwyaf, yn rhedeg tua’r gogledd i dir is ac yn llawn cytiau a ffaldau cerrig, ag olion hen stryd neu "
        "lwybr yn rhedeg drwyddo.[[cite:cig-coflein-camp]] Mae’r brif gaer yn gorchuddio tua 9 erw, a chyda’i llociau allanol "
        "tua 10 erw; o gyfrif y tir a weithiwyd ychydig y tu allan i’r muriau, defnyddiai pobl Carn Ingli tua 15 erw o ben y "
        "bryn.[[cite:cig-hogg1973]]",
        "Cafodd Hogg hefyd bum darn ar wahân o fur y tu allan i’r gaer, wedi’u codi fel y rhagfuriau, sy’n ymddangos fel pe "
        "baent yn nodi un lloc arall a gynlluniwyd ond na orffennwyd erioed.[[cite:cig-hogg1973]]",
        "## Deuddeg Porth",
        "Y peth mwyaf anarferol am Garn Ingli yw nifer ei phyrth. Ysgrifennodd Hogg ei bod yn ymddangos bod deuddeg porth yno "
        "ar y dechrau, gan gynnwys un drwy bob un o’r tri mur croes sy’n rhannu’r llociau. Mae saith yn dal i gadw rhai o furiau "
        "eu tramwyfa, mae tri’n goroesi bellach fel bylchau modern yn unig, ac ni ellir gweld dau mwyach.[[cite:cig-hogg1973]] "
        "Mae’r Comisiwn Brenhinol yn nodi y byddai deuddeg agoriad yn llawer iawn i amddiffynwyr eu dal, ac y gall rhannau o’r "
        "gaer fod yn llawer hŷn nag Oes yr Haearn, gan gyrraedd yn ôl i’r Oes Neolithig neu Oes yr Efydd.[[cite:cig-coflein-camp]]",
        "Mae llwybrau’n dal i redeg o’r pyrth ar draws tu mewn y gaer. Yn y lloc mwyaf mae prif lwybr yn arwain at y porth "
        "de-orllewinol, a gellir olrhain eraill yn ymuno ag ef o’r pyrth eraill.[[cite:cig-hogg1973]]",
        "## Y Tu Mewn i’r Llociau",
        "Rhoddodd Hogg lythyren i bob lloc a cherdded pob un yn ei dro. Mae’r uchaf ohonynt yn cynnwys dau brif gopa’r bryn, "
        "ac mae ei ochrau mor serth fel nad oedd angen mur wedi’i godi ar lai na hanner ei gylch. Rhaid bod y mur a’i rhannai "
        "unwaith oddi wrth y lloc nesaf yn un o’r rhai mwyaf ar y safle, er ei fod yn adfail llwyr bellach, ac mae’n debyg mai’r "
        "bwlch ynddo yw’r porth gwreiddiol.[[cite:cig-hogg1973]]",
        "Yn y de-ddwyrain, mae porth yn arwain i loc arall, ac roedd llawer o’i dir yn addas i fyw arno. Mae patrwm cymhleth o "
        "furiau ysgafn yn ei groesi. Mae lloc arall islaw’r brif gaer mor ddrylliog a chreigiog y tu "
        "mewn fel mai dim ond dwy lain fach y gellir eu gweld ynddo, ac yn uwch i fyny’r llethr mae llwyfan teras wedi’i wneud yn dda.[[cite:cig-hogg1973]]",
        "Cyfaddefodd Hogg na ellid rhoi’n union yma ddau beth y mae pob myfyriwr bryngaer am eu cael, ei gwir arwynebedd a "
        "nifer ei thai, er i Garn Ingli ddianc rhag difrod difrifol. Mae’r rhagfuriau’n ymdoddi i sgri naturiol a wnâi lawer o’r "
        "tir caeedig yn ddiwerth, a mater o farn yw gwahaniaethu rhwng llwyfan cwt a llain gardd. Cymharodd hi â chaerau cerrig "
        "Sir Gaernarfon, lle safai rhwng tua 2½ a 5 annedd ar bob erw.[[cite:cig-hogg1973]]",
        "## Tai a Chaeau Bach ar y Graig",
        "Y tu mewn i’r muriau mae’r mannau lle safai tai. Yn y lloc mwyaf adnabu Hogg safleoedd naw neu ddeg cwt crwn ac efallai "
        "bump bras hirsgwar. Ar draws y gaer gyfan a’r tir ychydig y tu allan iddi cyfrifodd tua deunaw i ugain cwt crwn ac wyth "
        "adeilad hirsgwar.[[cite:cig-hogg1973]]",
        "Yn eu plith mae rhywbeth prinnach. Mae’r tir creigiog yn llawn llociau bach a wnaed drwy dynnu’r cerrig o’r neilltu a’u "
        "pentyrru ar yr ymyl, er mwyn gwneud terasau bach gwastad. Ymddengys fod llawer wedi’u llenwi â phridd yn fwriadol. "
        "Gadawyd un neu ddau’n foel, heb eu gorffen, ac maent i’w gweld fel pantiau bas fel soseri ag ymyl uchel. Casglodd Hogg mai lleiniau i dyfu cnydau oedd y rhain, wedi’u naddu o fryn o sgri.[[cite:cig-hogg1973]] Mae’r Comisiwn "
        "Brenhinol ac Atlas y Bryngaerau ill dau’n cofnodi’r ffaldau a’r llwyfannau hyn ar y llethrau o amgylch y gaer, a wnaed "
        "yn y cyfnod cynhanes i dyfu cnydau mewn pridd tenau, caregog.[[cite:cig-coflein-camp,cig-atlas]]",
        "Roedd dyfarniad Hogg yn glir. Ymddengys, meddai, mai pentref caerog fu Carn Ingli o’r cychwyn cyntaf, a bod rhagor o "
        "dir wedi’i amddiffyn â rhagfuriau wrth i’r boblogaeth gynyddu. Mae ei therasau tyfu, ei safleoedd cytiau a’i phyrth "
        "niferus yn ei gosod ar wahân i’r rhan fwyaf o fryngaerau Prydain.[[cite:cig-hogg1973]]",
        "## Chwalu’r Muriau",
        "Mae darnau hir o’r rhagfur wedi’u chwalu. Credai Hogg i hyn gael ei wneud yn fwriadol, a’i ddarllen fel gwaith milwyr "
        "Rhufeinig wedi concwest Cymru, yn tynnu i lawr amddiffynfeydd pobl a safodd yn eu herbyn.[[cite:cig-hogg1973,cig-coflein-camp]] "
        "Mae’r Comisiwn Brenhinol yn trin y darlleniad hwnnw’n ofalus heddiw, ac ni chloddiwyd y gaer erioed, felly mae dyddiad "
        "y chwalu’n aros i gloddiad ei setlo.[[cite:cig-coflein-camp]]",
        "## Caeau Hŷn na’r Gaer",
        "Nid ar fryn moel ar ei phen ei hun y saif Carn Ingli. O’i hamgylch, yn enwedig ar y llethrau is i’r gogledd a’r "
        "gorllewin, mae tirwedd gyfoethog o hen furiau caeau, carneddau clirio, cytiau crwn a ffermydd na chafodd ei haredig yn "
        "y cyfnod modern. Mae’r Comisiwn Brenhinol yn ei chyfrif ymhlith tirweddau cynhanesyddol mawr de Prydain sydd wedi "
        "goroesi. Olrheiniodd Alastair Pearson o Brifysgol Portsmouth, yn ei ymchwil doethuriaeth, lawer o’r caeau hyn a’r "
        "llwybrau treuliedig yn ôl i Oes yr Efydd.[[cite:cig-coflein-camp]]",
        "Yn is i lawr y llethr, er enghraifft, mae’r Comisiwn Brenhinol yn cofnodi cylch tŷ crwn tua 20 troedfedd ar draws wrth "
        "ymyl lloc mwy, ag olion caeau wedi’u taenu dros y pump i saith erw o’i amgylch.[[cite:cig-coflein-settlement]] Ffermiai "
        "pobl Carn Ingli y bryn o’i droed i’w goron.",
        "## Cadwyn o Gaerau Cerrig",
        "Mae Carn Ingli’n perthyn i deulu o gaerau cerrig mawr yng ngogledd Sir Benfro. Pan gloddiodd Sabine Baring-Gould a’i "
        "gymdeithion yn Foel Drygarn yn 1899, nodasant ei bod o fewn golwg a phellter arwyddo i ‘a second very important "
        "fortification on Carn Ingli, that commands Newport’. Mae Carn Ingli yn ei thro yng ngolwg Carn Fawr uwchben Abergwaun, "
        "a Charn Fawr yng ngolwg y gaer ar Benmaen Dewi. Roedd y pedwar gwersyll â muriau cerrig, meddent, o’r un cyfnod yn ôl "
        "pob golwg, mor debyg oeddent.[[cite:cig-trigarn1900]] Gyda’r rhain, mae’r Comisiwn Brenhinol yn rhestru Carn Ingli "
        "ymhlith bryngaerau mwyaf gogledd y sir.[[cite:cig-coflein-camp]]",
        "## Carn Ingli y Bardd",
        "Rhoddodd y mynydd ei enw hefyd i un o feibion y plwyf. Ganed Joseph Hughes ar Sul y Blodau 1803 ym Mharcau yn "
        "Nhrefdraeth, islaw’r bryn. Daeth yn offeiriad a threuliodd ei fywyd gwaith yn Swydd Efrog yn gurad parhaol Meltham, "
        "ond yng Nghymru fe’i hadwaenid wrth ei enw barddol, Carn Ingli. Deuai adref bron bob blwyddyn i’r eisteddfod "
        "genedlaethol, ei harwain yn aml, a chydag Ab Ithel ef oedd prif hyrwyddwr eisteddfod fawr Llangollen yn 1858. Bu farw "
        "ym Meltham ar 8 Tachwedd 1863.[[cite:cig-dwb-hughes]]",
        "## Ymweld â Charn Ingli",
        "Bryn agored uwchben Trefdraeth yw Mynydd Carn Ingli, ac mae llwybrau’n dringo i’r copa o’r lonydd o amgylch y dref. "
        "Mae’r gaer yn heneb gofrestredig, ac mae ei natur greigiog wedi’i chadw mewn cyflwr da er gwaethaf yr ymwelwyr "
        "niferus.[[cite:cig-atlas]] Yn 2022 ac eto yn Ebrill 2025 atgyweiriodd y Parc Cenedlaethol a’i wirfoddolwyr ddarn o "
        "ragfur a aflonyddwyd.[[cite:cig-coflein-camp]] Islaw’r bryn saif Castell Trefdraeth ac eglwys Nanhyfer, sefydliad "
        "Brynach ei hun, ac ychydig filltiroedd i’r dwyrain siambr gladdu Pentre Ifan.",
        "Mae Carn Ingli’n dal holl hanes hir gwlad Cemais mewn un lle. Ffermiodd y Brythoniaid ei llethrau, codi muriau am ei "
        "chreigiau a llenwi ei llociau â thai a chaeau bach. Dringodd Brynach hi i weddïo a rhoi iddi’r enw y mae’n ei ddwyn o "
        "hyd. Gwelodd George Owen hi’n arwain cefn byddin bryniau’r Preseli, a chariodd bardd o Drefdraeth ei henw i bob "
        "eisteddfod. Mae Mynydd yr Angylion yn dal i sefyll uwchben y dref a’r bae.",
        "-> person-brynach.html | Brynach, sant Nanhyfer",
        "-> text-vita-brynach.html | Buchedd Brynach",
        "-> place-newport-castle-pembrokeshire.html | Castell Trefdraeth, Sir Benfro",
        "-> place-nevern-castle.html | Castell Nanhyfer",
        "-> place-pentreifan.html | Pentre Ifan",
        "-> place-foel-drygarn.html | Foel Drygarn, bryn y tair carnedd",
        "-> place-castellhenllys.html | Castell Henllys",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
