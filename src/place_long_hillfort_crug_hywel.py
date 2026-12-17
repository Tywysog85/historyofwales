"""Crug Hywel (Table Mountain), above Crickhowell, Brycheiniog: the small stone-walled hillfort on a spur of Pen
Cerrig-calch that gave the town of Crickhowell (Crughywel) its name. Ten-minute hillfort page, batch 3 (17 December
2026), writer b. Place id "crug-hywel", so the page is place-crug-hywel.html. Same format as
src/place_long_hillfort_mynydd_y_gaer.py.

Sources read 17 Dec 2026 (prefix crh-): Coflein (RCAHMW) 92128 Crug Hywel Camp, with the Brecknock Inventory text
(1986, HF 64), the Uplands Archaeology Initiative note (N. A. Vaughan, 2007) and T. Driver's note of 2025; Coflein 92190
Pen-y-Gaer Roman fort; Historic Place Names of Wales (RCAHMW), head name Crickhowell / Crucywel and its recorded forms;
Samuel Lewis, Topographical Dictionary of Wales (1849), Crickhowel (British History Online); H. N. Savory, 'Prehistoric
Brecknock', Brycheiniog 1 (1955); Archaeologia Cambrensis 1903 (Ystrad Yw), 1927 (society notes) and 1930 (review of
Theophilus Jones); Cardiff Naturalists' Society Transactions 26 (1893); the magazine Wales, May 1895 (Welsh Journals,
NLW); Peter Guest, Britannia 53 (2022); Tacitus, Annals XII (MIT) and Agricola 17 (Project Gutenberg).
Note: no record names the Hywel of the name, and the page says so plainly. One reviewer in 1930 gave the name to the
castle mound in the town; the page gives that view too, in its own words.
House rules (EDITORIAL.md): the Silures are Britons; distances in miles; heights in metres and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_WJ = "https://journals.library.wales/search?query="

CITES["crh-coflein"] = src(
    "Coflein 92128", "Coflein 92128", "Crug Hywel Camp; Crug Hywel hillfort (NPRN 92128)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW): Brecknock Inventory (1986), pp. 119–123, "
    "added by T. Driver; Uplands Archaeology Initiative fieldwork, N. A. Vaughan, ArchaeoPhysica, 9 May 2007; note by T. Driver, 2025",
    "Comisiwn Brenhinol Henebion Cymru (CBHC): Rhestr Brycheiniog (1986), tt. 119–123, ychwanegwyd gan T. Driver; gwaith maes "
    "Menter Archaeoleg yr Ucheldir, N. A. Vaughan, ArchaeoPhysica, 9 Mai 2007; nodyn gan T. Driver, 2025",
    "A prominent, small, pear-shaped plateau with steep rock edges between 437 m and 451 m above sea level, about 1½ miles "
    "north-north-east of Crickhowell, a southern spur of Pen Cerrig Calch (701 m), about a mile to the north-west; elsewhere "
    "the ground falls steeply to the Usk and Grwyne Fechan valleys; the sides were scarped into a main upper perimeter with a "
    "stone wall and a strong counterscarp; inside 162 m by 59 m, about 0.63 ha; the wall a turfed stone bank up to 1.7 m high "
    "south of the entrance, robbed of stone elsewhere, with stones pitched on edge in a trench at its base in places on the "
    "west; below it a scree-masked scarp 7–8 m high and a rock-cut ditch; the counterscarp 4–7 m high; a single entrance on "
    "the east, both ramparts inturned on either side of a steep passage narrowing to a gate 1.75 m wide; a sunken area just "
    "inside; four shallow oval hollows, probably hut sites, against the back of the wall: 11.5 by 10.2 m, 9 by 9 m, 8 by "
    "6.5 m and 11.5 by 11 m, with other possible hut sites; later stone shelters; on the slopes to the south-west a small "
    "semicircular hillslope enclosure 19 m by 12 m. Driver (2025): there is no reason why the fort could not have been a "
    "permanently occupied defended settlement. Vaughan (2007): tear-drop shaped, about 100 m by 50 m, entered on the "
    "north-east through a gap about 8 m wide; rampart up to 2 m high; about 10 m from the foot of the rampart to the top of "
    "the inner wall; two hut platforms and a hut circle on the north-west side and a round building south of the entrance.",
    "Llwyfandir bach amlwg siâp gellygen ag ymylon creigiog serth rhwng 437 m a 451 m uwch y môr, tua milltir a hanner i’r "
    "gogledd-gogledd-ddwyrain o Grucywel, sbardun deheuol Pen Cerrig-calch (701 m), tua milltir i’r gogledd-orllewin; mewn "
    "mannau eraill mae’r tir yn disgyn yn serth i ddyffrynnoedd Wysg a Grwyne Fechan; naddwyd yr ochrau yn amddiffynfa uchaf "
    "â mur cerrig a gwrthglawdd cryf; y tu mewn 162 m wrth 59 m, tua 0.63 ha; y mur yn glawdd cerrig tywarchog hyd at 1.7 m o "
    "uchder i’r de o’r fynedfa, wedi’i ysbeilio mewn mannau eraill, â cherrig ar eu cyllell mewn ffos ar ei waelod mewn mannau "
    "ar y gorllewin; oddi tano llethr 7–8 m o uchder dan sgri a ffos wedi’i thorri yn y graig; y gwrthglawdd 4–7 m o uchder; "
    "un fynedfa ar y dwyrain, y ddau ragfur wedi’u troi i mewn bob ochr i lwybr serth sy’n culhau at borth 1.75 m o led; pant "
    "ychydig y tu mewn; pedwar pant hirgrwn bas, safleoedd cytiau mae’n debyg, yn erbyn cefn y mur: 11.5 wrth 10.2 m, 9 wrth "
    "9 m, 8 wrth 6.5 m ac 11.5 wrth 11 m, a safleoedd cytiau posibl eraill; cysgodfeydd cerrig diweddarach; ar y llethrau i’r "
    "de-orllewin lloc llethr hanner crwn 19 m wrth 12 m. Driver (2025): nid oes rheswm pam na allai’r gaer fod yn anheddiad "
    "amddiffynedig a breswylid yn barhaol. Vaughan (2007): siâp deigryn, tua 100 m wrth 50 m, mynedfa ar y gogledd-ddwyrain "
    "drwy fwlch tua 8 m o led; rhagfur hyd at 2 m o uchder; tua 10 m o droed y rhagfur i ben y mur mewnol; dau lwyfan cwt a "
    "chylch cwt ar yr ochr ogledd-orllewinol ac adeilad crwn i’r de o’r fynedfa.",
    url=_COF + "92128")

CITES["crh-hpn"] = src(
    "Historic Place Names", "Enwau Lleoedd Hanesyddol", "Head name: Crickhowell / Crucywel, and its recorded forms",
    "List of Historic Place Names of Wales, RCAHMW (from A Study of Breconshire Place Names and other sources)",
    "Rhestr Enwau Lleoedd Hanesyddol Cymru, CBHC (o A Study of Breconshire Place Names a ffynonellau eraill)",
    "Head name Crickhowell / Crucywel, parish of Crickhowell, Brecknockshire, period of origin from AD 1263; 23 recorded "
    "forms, among them Cruc howel (1291), Crughowel (1333), Crecowel (1578), Cryg Hywel (1831), Crukhowel, Crukhowell, "
    "Crikhoel, Crugywel, Cerrig Howell, Kerrig Howell and Kirkowell.",
    "Pennawd Crickhowell / Crucywel, plwyf Crucywel, Sir Frycheiniog, cyfnod tarddiad o 1263 OC; 23 ffurf a gofnodwyd, yn eu "
    "plith Cruc howel (1291), Crughowel (1333), Crecowel (1578), Cryg Hywel (1831), Crukhowel, Crukhowell, Crikhoel, "
    "Crugywel, Cerrig Howell, Kerrig Howell a Kirkowell.",
    url="https://historicplacenames.rcahmw.gov.uk/placenames/headname/881c26d9-894e-4a0f-8657-aadb0ac9b184")

CITES["crh-lewis"] = src(
    "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Crickhowel (Crûg-Hywel)",
    "Samuel Lewis (London, 1849), via British History Online", "Samuel Lewis (Llundain, 1849), drwy British History Online",
    "‘This place derives its name from an ancient British fortress, called Crûg Hywel, situated at the distance of about two "
    "miles to the north-northeast of it, and which was of great strength and importance’; in 1172 Crickhowel Castle was "
    "stormed and its garrison taken prisoner by Sitsyllt ab Rhirid; in 1403 Henry IV ordered Sir John Pauncefote to defend "
    "the castle against Owain Glyndŵr, ‘by whom it was ultimately demolished’; the town on the north-eastern bank of the Usk, "
    "with a bridge of thirteen arches; the town lay in the district of Lower Ystradwy, or Ystrad Iw.",
    "‘Mae’r lle hwn yn cael ei enw o gaer Frythonig hynafol o’r enw Crûg Hywel, tua dwy filltir i’r gogledd-gogledd-ddwyrain "
    "ohono, a oedd o gryfder a phwys mawr’; yn 1172 ymosodwyd ar Gastell Crucywel a chymerwyd ei wŷr yn garcharorion gan "
    "Sitsyllt ap Rhirid; yn 1403 gorchmynnodd Harri IV i Syr John Pauncefote amddiffyn y castell yn erbyn Owain Glyndŵr, a’i "
    "dymchwelodd yn y diwedd; y dref ar lan ogledd-ddwyreiniol Wysg, â phont o dri bwa ar ddeg; roedd y dref yn ardal Ystrad "
    "Yw Isaf.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp262-273")

CITES["crh-savory"] = src(
    "Brycheiniog 1, 1955", "Brycheiniog 1, 1955", "Prehistoric Brecknock",
    "H. N. Savory, Brycheiniog 1 (Brecknock Society, 1955), pp. 79–125, Plate VIII and Fig. 7; Welsh Journals, National Library of Wales",
    "H. N. Savory, Brycheiniog 1 (Cymdeithas Brycheiniog, 1955), tt. 79–125, Plât VIII a Ffig. 7; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Among the Brecknock forts that show ‘elaboration of their entrances even though they only enclose areas ranging from two "
    "to five acres’ are Castell Dinas with its oblique entrance and ‘Crug Hywel with its inturned entrance’; the sharp inturns "
    "of entrances are associated with the ‘Murus Gallicus’ technique, frameworks of horizontal and vertical timbers "
    "strengthening dry walling, and Crug Hywel may belong to this phase; an air view of Crug Hywel hill-fort is Plate VIII, 2.",
    "Ymhlith caerau Brycheiniog sy’n dangos mynedfeydd cywrain er nad ydynt ond yn amgáu rhwng dwy a phum erw mae Castell "
    "Dinas â’i fynedfa letraws a Chrug Hywel â’i fynedfa wedi’i throi i mewn; cysylltir troadau siarp y mynedfeydd â dull y "
    "‘Murus Gallicus’, fframwaith o drawstiau llorweddol a fertigol yn cryfhau waliau sych, a gall Crug Hywel berthyn i’r "
    "cyfnod hwn; awyrlun o fryngaer Crug Hywel yw Plât VIII, 2.",
    url=_WJ + "Crug+Hywel+inturned+entrance")

CITES["crh-ystradyw"] = src(
    "Arch. Camb. 1903, 1927", "Arch. Camb. 1903, 1927", "Ystrad Yw: its original situation; and society notes, 1927",
    "Archaeologia Cambrensis, 6th series vol. 3 (1903), p. 107, and 7th series vol. 7 (1927), p. 540; Welsh Journals, NLW",
    "Archaeologia Cambrensis, 6ed gyfres cyf. 3 (1903), t. 107, a 7fed gyfres cyf. 7 (1927), t. 540; Cylchgronau Cymru, LlGC",
    "1903: at an early period, perhaps before the Norman occupation of Brycheiniog, Ystrad Yw was divided into two commotes or "
    "lordships, Ystrad Yw Uchaf and Ystrad Yw Isaf, ‘but also as Eglwys Iail and Crug Hywel, from two well-known places within "
    "them’. 1927: ‘Crug Hywel and Ystrad Yw in the kingdom of Brycheiniog’, in the diocese of St David’s.",
    "1903: yn gynnar, efallai cyn i’r Normaniaid feddiannu Brycheiniog, rhannwyd Ystrad Yw yn ddau gwmwd neu arglwyddiaeth, "
    "Ystrad Yw Uchaf ac Ystrad Yw Isaf, ond hefyd Eglwys Iail a Chrug Hywel, o ddau le adnabyddus ynddynt. 1927: Crug Hywel "
    "ac Ystrad Yw yn nheyrnas Brycheiniog, yn esgobaeth Tyddewi.",
    url=_WJ + "Ystrad+Yw+Crug+Hywel+commote")

CITES["crh-review1930"] = src(
    "Arch. Camb. 1930", "Arch. Camb. 1930", "Review: A History of the County of Brecknock by Theophilus Jones",
    "Archaeologia Cambrensis vol. 85 (1930), p. 483; Welsh Journals, NLW",
    "Archaeologia Cambrensis cyf. 85 (1930), t. 483; Cylchgronau Cymru, LlGC",
    "The reviewer: ‘Crickhowell (Crug Hywel) does not take its name from the British Camp at the top of the Table Hill but from "
    "the Castle Mound.’",
    "Yr adolygydd: nid o’r gaer Frythonig ar ben Bryn y Bwrdd y daw enw Crucywel (Crug Hywel) ond o domen y castell.",
    url=_WJ + "Crug+Hywel+inturned+entrance")

CITES["crh-travellers"] = src(
    "Cardiff Nat. 1893; Wales 1895", "Cardiff Nat. 1893; Wales 1895", "Two Victorian descriptions of Crug Hywel",
    "Reports and Transactions of the Cardiff Naturalists’ Society vol. 26 part 1 (1893–94), p. 66; Wales vol. 2 no. 13 (May 1895), p. 34; Welsh Journals, NLW",
    "Reports and Transactions Cymdeithas Naturiaethwyr Caerdydd cyf. 26 rhan 1 (1893–94), t. 66; Wales cyf. 2 rhif 13 (Mai 1895), t. 34; Cylchgronau Cymru, LlGC",
    "1893: ‘the fastness of Crug-hywel, on the Table Mountain, dominates the passage to the plains of Brecon’. 1895: ‘the old "
    "camp, Crug Hywel, perched on a bold spur of Pencerrig Calch, which spur the modern natives call the Table Mountain’.",
    "1893: mae amddiffynfa Crug Hywel, ar Fynydd y Bwrdd, yn tra-arglwyddiaethu ar y bwlch i wastadeddau Aberhonddu. 1895: yr "
    "hen wersyll, Crug Hywel, ar sbardun beiddgar Pen Cerrig-calch, a eilw’r brodorion heddiw yn Fynydd y Bwrdd.",
    url=_WJ + "Crug+Hywel+Table+Mountain+hut")

CITES["crh-coflein-penygaer"] = src(
    "Coflein 92190", "Coflein 92190", "Pen-y-Gaer Roman Fort (NPRN 92190)",
    "RCAHMW, 10 November 2003, from the Brecknock Inventory (1986) and the digs of 1966",
    "CBHC, 10 Tachwedd 2003, o Restr Brycheiniog (1986) a chloddio 1966",
    "A Roman auxiliary fort on a detached knoll, roughly midway between Brecon Gaer and Abergavenny; a platform about 130 m by "
    "90–100 m, about 1.2 ha; trenching in 1966 found three phases of building dated by pottery to AD 80–130, and coins of the "
    "fourth century; barrack blocks seen as parchmarks from the air in the drought of 1975; the fort faced east towards Tretower.",
    "Caer gynorthwyol Rufeinig ar fryncyn ar wahân, tua hanner ffordd rhwng Y Gaer, Aberhonddu, a’r Fenni; llwyfan tua 130 m "
    "wrth 90–100 m, tua 1.2 ha; cafwyd tri chyfnod adeiladu yn ffosydd 1966, wedi’u dyddio gan grochenwaith i 80–130 OC, a "
    "darnau arian o’r bedwaredd ganrif; gwelwyd barics fel olion sychder o’r awyr yn 1975; wynebai’r gaer tua’r dwyrain, tua "
    "Thretŵr.",
    url=_COF + "92190")

CITES["crh-guest"] = src(
    "Britannia, 2022", "Britannia, 2022", "The Forum-Basilica at Caerwent (Venta Silurum): A History of the Roman Silures",
    "Peter Guest, Britannia 53 (2022), pp. 227–267", "Peter Guest, Britannia 53 (2022), tt. 227–267",
    "The Silures, the people of south-east Wales, first met the Roman army as early as 47 or 48 in its pursuit of Caratacus, and "
    "‘resisted repeated efforts to subdue them’; by the time Frontinus arrived as governor in 73 or 74, Roman soldiers had been "
    "stationed in forts at Cardiff, Abergavenny, Pen-y-Gaer and Cefn-Brynich on the Usk and Clyro on the Wye for up to 20 "
    "years, with legionary bases at Usk, Gloucester and Wroxeter; Frontinus’s campaign seems to have ended by 77.",
    "Daeth y Silwriaid, pobl de-ddwyrain Cymru, ar draws y fyddin Rufeinig mor gynnar â 47 neu 48 wrth iddi ymlid Caradog, a "
    "gwrthsefyll ymdrechion mynych i’w darostwng; erbyn i Frontinus gyrraedd yn llywodraethwr yn 73 neu 74 roedd milwyr "
    "Rhufeinig wedi’u lleoli ers hyd at 20 mlynedd mewn caerau yng Nghaerdydd, y Fenni, Pen-y-Gaer a Chefn Brynich ar Wysg a "
    "Chleirwy ar Wy, gyda chaerau llengol ym Mrynbuga, Caerloyw a Wroxeter; mae’n ymddangos i ymgyrch Frontinus ddod i ben "
    "erbyn 77.",
    url="https://doi.org/10.1017/S0068113X21000489")

CITES["crh-tacitus"] = src(
    "Tacitus, Annals XII", "Tacitus, Annales XII", "The Annals, book XII, chapters 32–40",
    "Tacitus, about AD 116; translated by A. J. Church and W. J. Brodribb; Internet Classics Archive, MIT",
    "Tacitus, tua 116 OC; cyfieithiad A. J. Church a W. J. Brodribb; Internet Classics Archive, MIT",
    "‘On the Silures neither terror nor mercy had the least effect; they persisted in war and could be quelled only by legions "
    "encamped in their country’; ‘a naturally fierce people and now full of confidence in the might of Caractacus’; after his "
    "capture they rushed on ‘legionary cohorts left to establish fortified positions among the Silures’; ‘conspicuous above all "
    "in stubborn resistance were the Silures’.",
    "Ni chafodd na dychryn na thrugaredd unrhyw effaith ar y Silwriaid; daliasant ati i ryfela ac ni ellid eu tawelu ond gan "
    "lengoedd yn gwersylla yn eu gwlad; pobl ffyrnig wrth natur ac yn llawn hyder yn nerth Caradog; wedi ei ddal rhuthrasant "
    "ar y carfanau llengol a adawyd i godi caerau ymhlith y Silwriaid; y Silwriaid oedd amlycaf eu gwrthsafiad.",
    url="https://classics.mit.edu/Tacitus/annals.8.xii.html")

LONG["crug-hywel"] = dict(
    en=[
        "Crug Hywel stands on the skyline above Crickhowell like a great green table laid out on the mountain, and that is "
        "the name the people of the valley gave it: Table Mountain. On its flat top is a hillfort of the Britons, ringed by a "
        "stone wall and a deep rock-cut ditch, small in size but strong beyond its size, set on a spur of Pen Cerrig-calch "
        "above the River Usk.[[cite:crh-coflein,crh-travellers]] The fort did something few forts in Wales have done: it gave "
        "its name to the town below. Crickhowell is Crughywel, the crug of Hywel, and the name of the town is the name of the "
        "hill.[[cite:crh-lewis,crh-hpn]]",
        "|| Where | On a southern spur of Pen Cerrig-calch, about 1½ miles north-north-east of Crickhowell, Brycheiniog[[cite:crh-coflein]]",
        "|| Height | Between 437 and 451 metres (about 1,430 to 1,480 feet) above the sea[[cite:crh-coflein]]",
        "|| The fort | About 1½ acres inside a stone wall, a steep scarp, a rock-cut ditch and a strong outer bank[[cite:crh-coflein]]",
        "|| Entrance | One gate on the east, its ramparts turned inwards along a steep passage[[cite:crh-coflein,crh-savory]]",
        "|| Its people | The Silures, the Britons of south-east Wales[[cite:crh-guest]]",
        "|| Its name | Recorded from 1263; Cruc howel in 1291; the town of Crickhowell takes it[[cite:crh-hpn,crh-lewis]]",
        "## Where Is Crug Hywel?",
        "The Black Mountains end in the south in a line of steep fronts above the Usk, and Pen Cerrig-calch is one of the "
        "highest of them, rising to 701 metres, about 2,300 feet. From its summit a spur runs south towards the town, and at "
        "the end of that spur, about a mile from the peak, the ground lifts once more into a small, pear-shaped plateau with "
        "steep rock edges. That plateau is Crug Hywel. On every side but the one that joins the mountain, the slopes fall away "
        "steeply, to the valley of the Usk on one hand and the valley of the Grwyne Fechan on the other.[[cite:crh-coflein]]",
        "The top of the plateau rolls gently between 437 and 451 metres above the sea, about 1,430 to 1,480 feet. It is "
        "small, and it is easy to see why the Royal Commission on the Ancient and Historical Monuments of Wales called the "
        "place easily defended. Seen from the valley floor it is the shape that every child in Crickhowell knows, a flat-topped "
        "block against the sky, and a writer in 1895 recorded that the people of the district called the spur the Table "
        "Mountain.[[cite:crh-coflein,crh-travellers]]",
        "A naturalist crossing these hills in 1893 put its place in the landscape well: the fastness of Crug Hywel, he wrote, "
        "on the Table Mountain, dominates the passage to the plains of Brecon. The Usk valley here is the great road between "
        "the lowlands of Gwent and the heart of Brycheiniog, and Crug Hywel stands right over it.[[cite:crh-travellers]]",
        "## What Does the Name Mean?",
        "The name is Cymraeg (Welsh) and plain to read. A crug is a mound, a heap or a cairn, and in place names it is often "
        "used of a hill or a fortified mound. Crug Hywel is the crug of Hywel. Samuel Lewis, writing his Topographical "
        "Dictionary of Wales in 1849, set it down without doubt: the town of Crickhowell, he wrote, derives its name from an "
        "ancient British fortress called Crûg Hywel, about two miles to the north-north-east, which was of great strength and "
        "importance.[[cite:crh-lewis]]",
        "The written forms of the town’s name show how old the name is. The List of Historic Place Names of Wales, kept by "
        "the Royal Commission, dates the name from the year 1263. It was written Cruc howel in 1291, Crughowel in 1333, "
        "Crecowel in 1578 and Cryg Hywel in 1831, and in other records Crukhowel, Crikhoel, Kerrig Howell and Kirkowell, "
        "twenty-three forms in all. English clerks bent the sound of it every way they could, but through them all the old "
        "words come through: crug and Hywel.[[cite:crh-hpn]]",
        "Who was Hywel? No record names him, and I will not invent him. The name was already old when the clerks of the "
        "thirteenth century first wrote it down. What can be said is that the name belonged to the whole district as well as "
        "to the hill. When the land of Ystrad Yw in Brycheiniog was divided into two commotes, they were known by two "
        "well-known places within them, Eglwys Iail and Crug Hywel.[[cite:crh-ystradyw]]",
        "One writer gave a different account. Reviewing a new edition of Theophilus Jones’s History of Brecknock in 1930, he "
        "wrote that Crickhowell takes its name not from the British camp on top of the Table Hill but from the castle mound in "
        "the town.[[cite:crh-review1930]] Lewis and the long run of writers before and after him gave it to the hill, and the "
        "hill is the crug that stands over all.[[cite:crh-lewis,crh-travellers]]",
        "## The Fort on the Table",
        "The builders of Crug Hywel took a hill that was already strong and made it stronger. They cut back the sides of the "
        "plateau into a steep scarp, and around the top edge they built a wall of stone. At the foot of the scarp they cut a "
        "ditch into the rock, and beyond the ditch they raised a second bank, a strong counterscarp, so that an attacker "
        "faced two walls of stone and earth, one above the other.[[cite:crh-coflein]]",
        "The Royal Commission measured the inside at 162 metres from north-west to south-east and 59 metres across, about "
        "530 by 195 feet, an area of about 1½ acres. On the south and south-east the wall survives as a turfed stone bank, "
        "reaching about 5½ feet high just south of the entrance. Below the wall the scarp, masked by scree, is between 23 and "
        "26 feet high, and the outer face of the counterscarp is a further 13 to 23 feet. At its pointed northern tip, the "
        "top edge of the fort is a line of low cliffs of bare rock.[[cite:crh-coflein]]",
        "A later survey, for the Uplands Archaeology Initiative in 2007, measured the drop from the bottom of the outer rampart "
        "to the top of the inner wall at about 10 metres, some 33 feet: a climb that no attacker would want to make under "
        "stones and spears.[[cite:crh-coflein]] In places on the west, the base of the wall seems to have been built with "
        "stones set on edge in a shallow trench, the footing of a wall made to last.[[cite:crh-coflein]]",
        "Much of the wall has gone, and the reason is plain. Over the centuries people robbed the stone from the top of the "
        "rampart and built small stone shelters in the wall and the interior. Nature did the rest, loosening scree on the "
        "northern scarps. Even so, the shape of the fort is clear from every side, and it is protected today as a scheduled "
        "monument.[[cite:crh-coflein]]",
        "## The Gate on the East",
        "There was only one way in. On the east side both the main rampart and the counterscarp were turned inwards on either "
        "side of a steep passage, so that anyone coming in had to climb a narrowing lane with walls on both hands. At the top "
        "the passage narrowed to the site of a gate just 1.75 metres wide, under six feet, between the ends of the inner "
        "rampart. Immediately inside the gate is a distinctly sunken area. From the entrance a terraced track leads north and "
        "down around the hillside.[[cite:crh-coflein]]",
        "That inturned gate is what marked Crug Hywel out to H. N. Savory of the National Museum of Wales, who wrote a "
        "full account of prehistoric Brycheiniog in 1955. He placed it among the forts of the county that show careful, "
        "elaborate entrances even though they enclose only small areas, naming Castell Dinas with its oblique entrance and "
        "Crug Hywel with its inturned one.[[cite:crh-savory]] Savory linked sharp inturns like these with walls strengthened "
        "by frameworks of timber, horizontal and upright beams laced through the dry stone, and he set Crug Hywel among the "
        "forts that may belong to that phase of building.[[cite:crh-savory]]",
        "## Who Lived Here?",
        "The people of Crug Hywel lived inside the wall, not merely behind it in time of danger. Against the back of the wall "
        "the Royal Commission found four shallow oval hollows, probably the sites of round houses. The largest were about 38 "
        "by 33 feet and 38 by 36 feet, the others about 30 feet across and 26 by 21 feet. There are other faint hollows in the "
        "southern half of the interior, and another behind the northern side of the gate, that may be more house sites.[[cite:crh-coflein]] "
        "The 2007 survey recorded two hut platforms and a hut circle against the north-west side, and the traces of a round "
        "building just south of the entrance.[[cite:crh-coflein]]",
        "The Royal Commission once described the hill as an ideal temporary refuge. Its own archaeologist, Toby Driver, added "
        "a note in 2025 that sets the record straight: there is no reason why Crug Hywel could not have been a permanently "
        "occupied defended settlement.[[cite:crh-coflein]] The houses against the wall say the same. This was a home, a small "
        "community of the Britons living high above the river with their animals grazing the slopes below.",
        "On the slopes to the south-west of the fort are older and later works of many periods. Among the oldest is a small "
        "half-round enclosure about 62 by 39 feet, open on the uphill side and banked with sandstone rubble, the kind of pen "
        "that a farming people built for their stock.[[cite:crh-coflein]]",
        "## The Silures of the Usk",
        "The Britons who held Crug Hywel in the last centuries before Rome were the Silures, the people of south-east Wales. "
        "Their land ran from the coast of Gwent and Morgannwg up into the valleys of the Usk and the Wye, and the Usk at "
        "Crickhowell lay in the heart of it.[[cite:crh-guest]]",
        "They were the hardest enemy Rome met in Britain. The Roman army first came against them as early as AD 47 or 48, "
        "pursuing the king Caradog, and the Silures resisted every effort to subdue them for nearly thirty years.[[cite:crh-guest]] "
        "Tacitus, the Roman historian, wrote of them that neither terror nor mercy had the least effect: they persisted in war "
        "and could be quelled only by legions encamped in their own country. When Caradog was taken in AD 51 they did not lay "
        "down their arms; they fell on the Roman cohorts left to build forts among them, and Tacitus wrote that, above all "
        "others, the Silures were conspicuous in stubborn resistance.[[cite:crh-tacitus]]",
        "## Rome Comes to the Valley",
        "The answer Rome found was to plant forts along the rivers. By the time the governor Frontinus arrived in AD 73 or 74, "
        "Roman soldiers had been stationed in a chain of forts up the Usk, at Abergavenny, Pen-y-Gaer and Cefn-Brynich, for up "
        "to twenty years, with a legion behind them at Usk.[[cite:crh-guest]] Frontinus ended the war, and Tacitus records "
        "that he subdued the strong and warlike nation of the Silures only after a hard struggle with the courage of the enemy "
        "and the difficulty of the land.[[cite:crh-guest]]",
        "One of those forts, Pen-y-Gaer, stands on a knoll on the plain only a few miles up the valley from Crug Hywel, "
        "roughly midway between the Roman forts at Brecon Gaer and Abergavenny. It covered about 3 acres and faced east across "
        "the plain towards Tretower. Small digs there in 1966 found three phases of building, dated by pottery to between "
        "about AD 80 and 130, and coins show that people were still there in the fourth century.[[cite:crh-coflein-penygaer]] "
        "From the Table the people of Crug Hywel could see the soldiers’ road along the valley floor. The fort on the hill and "
        "the fort on the plain tell the two sides of one story: the Britons on their heights, and the army that came to hold "
        "the valley below them.",
        "## From Hill to Town",
        "The fort on the Table kept its name long after its people had come down from it. When the Normans took Brycheiniog in "
        "the 1090s, the lordship around the hill was still called after it, and a castle was built in the valley below. Lewis "
        "records that Crickhowell Castle was stormed in 1172 and its garrison made prisoners by Sitsyllt ab Rhirid, and that "
        "in 1403 King Henry IV ordered its lord to defend it against Owain Glyndŵr, by whom it was at last thrown down.[[cite:crh-lewis]] "
        "The town that grew beside the castle and the bridge of the Usk took the name of the hill, and so the crug of Hywel "
        "passed from a hillfort of the Britons to a market town of the Cymry.[[cite:crh-lewis,crh-hpn]]",
        "That is the thread that runs through the whole story. The district was Ystrad Yw, the commote was Crug Hywel, the "
        "castle was the castle of Crug Hywel, and the town is Crughywel to this day.[[cite:crh-ystradyw,crh-hpn]] Few places "
        "in Wales carry the memory of their hillfort so plainly in their everyday name.",
        "## What Is Still to Learn",
        "Crug Hywel has been surveyed with care, but it has never been excavated. No find from inside it has yet been dated, "
        "and the Royal Commission and the scheduling records call it Iron Age from its form and build, the age of the "
        "Silures.[[cite:crh-coflein]] The hollows of its houses, the sunken area inside the gate and the base of the wall all "
        "wait to tell their story. When a spade at last goes in, it will be asked how old the stone wall is, whether timber "
        "was laced through it as Savory thought, and how long families lived up on the Table.[[cite:crh-coflein,crh-savory]]",
        "## The Crug That Named a Town",
        "Crug Hywel is small. It holds about an acre and a half, the space of a single field. But its builders chose the one "
        "hill that every eye in the valley turns to, walled it with stone, cut its ditch into the living rock, and guarded its "
        "gate with turned-in ramparts and a narrow climbing lane. The Silures who lived there held the Usk against the "
        "greatest army in the world for a generation. Rome built its forts on the plain below, and the Normans built their "
        "castle in the valley, yet it is the name of the fort on the hill, Crug Hywel, that the town still carries, more than "
        "two thousand years after the first stones of its wall were laid.",
        "-> story-hillforts.html | The hill forts of Wales",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "-> story-caradog.html | King Caradog: the Briton who stood against Rome",
        "-> place-crickhowell-castle.html | Crickhowell Castle",
        "-> place-tretower.html | Tretower",
        "-> place-pen-y-crug.html | Pen y Crug, the hillfort above Brecon",
    ],
    cy=[
        "Saif Crug Hywel ar y gorwel uwchben Crucywel fel bwrdd gwyrdd mawr wedi’i osod ar y mynydd, a dyna’r enw a roddodd "
        "pobl y cwm arno: Mynydd y Bwrdd, neu Table Mountain. Ar ei ben gwastad mae bryngaer o eiddo’r Brythoniaid, wedi’i "
        "hamgylchynu gan fur cerrig a ffos ddofn wedi’i thorri yn y graig, bach o ran maint ond yn gryfach na’i maint, ar sbardun "
        "o Ben Cerrig-calch uwchben afon Wysg.[[cite:crh-coflein,crh-travellers]] Gwnaeth y gaer beth na wnaeth ond ychydig o "
        "gaerau Cymru: rhoddodd ei henw i’r dref islaw. Crughywel yw Crickhowell, crug Hywel, ac enw’r dref yw enw’r bryn.[[cite:crh-lewis,crh-hpn]]",
        "|| Ble | Ar sbardun deheuol Pen Cerrig-calch, tua milltir a hanner i’r gogledd-gogledd-ddwyrain o Grucywel, Brycheiniog[[cite:crh-coflein]]",
        "|| Uchder | Rhwng 437 a 451 metr (tua 1,430 i 1,480 troedfedd) uwch y môr[[cite:crh-coflein]]",
        "|| Y gaer | Tua erw a hanner o fewn mur cerrig, llethr serth, ffos wedi’i thorri yn y graig a gwrthglawdd cryf[[cite:crh-coflein]]",
        "|| Mynedfa | Un porth ar y dwyrain, ei ragfuriau wedi’u troi i mewn ar hyd llwybr serth[[cite:crh-coflein,crh-savory]]",
        "|| Ei phobl | Y Silwriaid, Brythoniaid de-ddwyrain Cymru[[cite:crh-guest]]",
        "|| Ei henw | Wedi’i gofnodi o 1263; Cruc howel yn 1291; mae tref Crucywel yn ei ddwyn[[cite:crh-hpn,crh-lewis]]",
        "## Ble Mae Crug Hywel?",
        "Daw’r Mynyddoedd Duon i ben yn y de mewn rhes o lethrau serth uwchben Wysg, ac mae Pen Cerrig-calch yn un o’r uchaf "
        "ohonynt, yn codi i 701 metr, tua 2,300 troedfedd. O’i gopa rhed sbardun tua’r de at y dref, ac ar ben y sbardun hwnnw, "
        "tua milltir o’r copa, mae’r tir yn codi unwaith eto yn llwyfandir bach siâp gellygen ag ymylon creigiog serth. Y "
        "llwyfandir hwnnw yw Crug Hywel. Ar bob ochr ond yr un sy’n ymuno â’r mynydd, mae’r llethrau’n disgyn yn serth, i "
        "ddyffryn Wysg ar un llaw ac i ddyffryn Grwyne Fechan ar y llall.[[cite:crh-coflein]]",
        "Mae pen y llwyfandir yn tonni’n dyner rhwng 437 a 451 metr uwch y môr, tua 1,430 i 1,480 troedfedd. Mae’n fach, ac mae’n "
        "hawdd gweld pam y galwodd Comisiwn Brenhinol Henebion Cymru y lle yn hawdd ei amddiffyn. O lawr y cwm dyma’r siâp y mae "
        "pob plentyn yng Nghrucywel yn ei adnabod, talp pen-gwastad yn erbyn yr awyr, a chofnododd awdur yn 1895 fod pobl yr "
        "ardal yn galw’r sbardun yn Fynydd y Bwrdd.[[cite:crh-coflein,crh-travellers]]",
        "Rhoddodd naturiaethwr a groesai’r bryniau hyn yn 1893 ei le yn y tirlun yn dda: mae amddiffynfa Crug Hywel, meddai, ar "
        "Fynydd y Bwrdd, yn tra-arglwyddiaethu ar y bwlch i wastadeddau Aberhonddu. Dyffryn Wysg yma yw’r ffordd fawr rhwng "
        "iseldiroedd Gwent a chalon Brycheiniog, ac mae Crug Hywel yn sefyll yn union uwch ei ben.[[cite:crh-travellers]]",
        "## Beth Yw Ystyr yr Enw?",
        "Cymraeg yw’r enw ac mae’n hawdd ei ddarllen. Twmpath, pentwr neu garnedd yw crug, a defnyddir ef yn aml mewn enwau lleoedd "
        "am fryn neu dwmpath caerog. Crug Hywel yw crug Hywel. Gosododd Samuel Lewis, wrth ysgrifennu ei Topographical Dictionary "
        "of Wales yn 1849, hyn heb amheuaeth: mae tref Crucywel, meddai, yn cael ei henw o gaer Frythonig hynafol o’r enw Crûg "
        "Hywel, tua dwy filltir i’r gogledd-gogledd-ddwyrain, a oedd o gryfder a phwys mawr.[[cite:crh-lewis]]",
        "Mae ffurfiau ysgrifenedig enw’r dref yn dangos mor hen yw’r enw. Mae Rhestr Enwau Lleoedd Hanesyddol Cymru, a gedwir gan "
        "y Comisiwn Brenhinol, yn dyddio’r enw o’r flwyddyn 1263. Fe’i hysgrifennwyd Cruc howel yn 1291, Crughowel yn 1333, "
        "Crecowel yn 1578 a Cryg Hywel yn 1831, ac mewn cofnodion eraill Crukhowel, Crikhoel, Kerrig Howell a Kirkowell, tair "
        "ffurf ar hugain i gyd. Plygodd clercod Saesneg y sain bob ffordd y gallent, ond drwyddynt i gyd daw’r hen eiriau drwodd: "
        "crug a Hywel.[[cite:crh-hpn]]",
        "Pwy oedd Hywel? Nid yw’r un cofnod yn ei enwi, ac ni wnaf ei ddyfeisio. Roedd yr enw eisoes yn hen pan ysgrifennodd "
        "clercod y drydedd ganrif ar ddeg ef gyntaf. Yr hyn y gellir ei ddweud yw bod yr enw’n perthyn i’r ardal gyfan yn ogystal "
        "ag i’r bryn. Pan rannwyd tir Ystrad Yw ym Mrycheiniog yn ddau gwmwd, fe’u hadwaenid wrth ddau le adnabyddus ynddynt, "
        "Eglwys Iail a Chrug Hywel.[[cite:crh-ystradyw]]",
        "Rhoddodd un awdur hanes gwahanol. Wrth adolygu argraffiad newydd o History of Brecknock Theophilus Jones yn 1930, "
        "ysgrifennodd mai nid o’r gaer Frythonig ar ben Bryn y Bwrdd y daw enw Crucywel ond o domen y castell yn y dref.[[cite:crh-review1930]] "
        "Rhoddodd Lewis a’r rhes hir o awduron o’i flaen ac ar ei ôl yr enw i’r bryn, a’r bryn yw’r crug sy’n sefyll dros y "
        "cyfan.[[cite:crh-lewis,crh-travellers]]",
        "## Y Gaer ar y Bwrdd",
        "Cymerodd adeiladwyr Crug Hywel fryn a oedd eisoes yn gryf a’i wneud yn gryfach. Naddasant ochrau’r llwyfandir yn llethr "
        "serth, ac o gwmpas yr ymyl uchaf codasant fur o gerrig. Wrth droed y llethr torasant ffos i’r graig, a thu hwnt i’r ffos "
        "codasant ail glawdd, gwrthglawdd cryf, fel bod ymosodwr yn wynebu dwy wal o garreg a phridd, y naill uwchben y "
        "llall.[[cite:crh-coflein]]",
        "Mesurodd y Comisiwn Brenhinol y tu mewn yn 162 metr o’r gogledd-orllewin i’r de-ddwyrain a 59 metr ar draws, tua 530 wrth "
        "195 troedfedd, arwynebedd o tua erw a hanner. Ar y de a’r de-ddwyrain mae’r mur wedi goroesi fel clawdd cerrig "
        "tywarchog, yn cyrraedd tua phum troedfedd a hanner o uchder ychydig i’r de o’r fynedfa. O dan y mur mae’r llethr, dan "
        "sgri, rhwng 23 a 26 troedfedd o uchder, ac mae wyneb allanol y gwrthglawdd yn 13 i 23 troedfedd arall. Ar ei flaen "
        "gogleddol pigfain, rhes o glogwyni isel o graig noeth yw ymyl uchaf y gaer.[[cite:crh-coflein]]",
        "Mesurodd arolwg diweddarach, ar gyfer Menter Archaeoleg yr Ucheldir yn 2007, y cwymp o waelod y rhagfur allanol i ben y "
        "mur mewnol yn tua 10 metr, rhyw 33 troedfedd: dringfa na fyddai’r un ymosodwr am ei gwneud dan gerrig a gwaywffyn.[[cite:crh-coflein]] "
        "Mewn mannau ar y gorllewin, ymddengys i waelod y mur gael ei adeiladu â cherrig ar eu cyllell mewn ffos fas, sylfaen mur "
        "a wnaed i bara.[[cite:crh-coflein]]",
        "Mae llawer o’r mur wedi mynd, ac mae’r rheswm yn amlwg. Dros y canrifoedd ysbeiliodd pobl y cerrig o ben y rhagfur a "
        "chodi cysgodfeydd cerrig bach yn y mur a’r tu mewn. Gwnaeth natur y gweddill, gan lacio sgri ar y llethrau gogleddol. Er "
        "hynny, mae siâp y gaer yn eglur o bob ochr, ac fe’i gwarchodir heddiw fel heneb gofrestredig.[[cite:crh-coflein]]",
        "## Y Porth ar y Dwyrain",
        "Un ffordd i mewn yn unig oedd. Ar yr ochr ddwyreiniol trowyd y prif ragfur a’r gwrthglawdd i mewn bob ochr i lwybr serth, "
        "fel bod rhaid i bwy bynnag a ddeuai i mewn ddringo lôn gul a waliau ar y ddwy law. Ar y brig culhâi’r llwybr at safle "
        "porth dim ond 1.75 metr o led, llai na chwe throedfedd, rhwng pennau’r rhagfur mewnol. Yn union y tu mewn i’r porth mae "
        "pant amlwg. O’r fynedfa mae llwybr teras yn arwain tua’r gogledd ac i lawr o gwmpas y llethr.[[cite:crh-coflein]]",
        "Y porth hwnnw wedi’i droi i mewn a wnaeth i Crug Hywel sefyll allan i H. N. Savory o Amgueddfa Genedlaethol Cymru, a "
        "ysgrifennodd hanes llawn o Frycheiniog cynhanesyddol yn 1955. Gosododd hi ymhlith caerau’r sir sy’n dangos "
        "mynedfeydd gofalus a chywrain er nad ydynt ond yn amgáu lleoedd bach, gan enwi Castell Dinas â’i fynedfa letraws a Chrug "
        "Hywel â’i mynedfa wedi’i throi i mewn.[[cite:crh-savory]] Cysylltodd Savory droadau siarp fel hyn â muriau wedi’u "
        "cryfhau â fframwaith o bren, trawstiau llorweddol ac unionsyth wedi’u gweu drwy’r garreg sych, a gosododd Grug Hywel "
        "ymhlith y caerau a all berthyn i’r cyfnod hwnnw o adeiladu.[[cite:crh-savory]]",
        "## Pwy a Fu’n Byw Yma?",
        "Roedd pobl Crug Hywel yn byw y tu mewn i’r mur, nid yn unig yn llochesu y tu ôl iddo adeg perygl. Yn erbyn cefn y mur "
        "cafodd y Comisiwn Brenhinol bedwar pant hirgrwn bas, safleoedd tai crwn mae’n debyg. Roedd y mwyaf tua 38 wrth 33 "
        "troedfedd a 38 wrth 36 troedfedd, a’r lleill tua 30 troedfedd ar draws a 26 wrth 21 troedfedd. Mae pantiau gwan eraill "
        "yn hanner deheuol y tu mewn, ac un arall y tu ôl i ochr ogleddol y porth, a all fod yn safleoedd tai eraill.[[cite:crh-coflein]] "
        "Cofnododd arolwg 2007 ddau lwyfan cwt a chylch cwt yn erbyn yr ochr ogledd-orllewinol, ac olion adeilad crwn ychydig "
        "i’r de o’r fynedfa.[[cite:crh-coflein]]",
        "Disgrifiodd y Comisiwn Brenhinol y bryn unwaith fel lloches dros dro ddelfrydol. Ychwanegodd ei archaeolegydd ei hun, "
        "Toby Driver, nodyn yn 2025 sy’n cywiro’r cofnod: nid oes rheswm pam na allai Crug Hywel fod yn anheddiad amddiffynedig a "
        "breswylid yn barhaol.[[cite:crh-coflein]] Mae’r tai yn erbyn y mur yn dweud yr un peth. Cartref oedd hwn, cymuned fach o "
        "Frythoniaid yn byw’n uchel uwchben yr afon a’u hanifeiliaid yn pori’r llethrau islaw.",
        "Ar y llethrau i’r de-orllewin o’r gaer mae gwaith hŷn a diweddarach o lawer cyfnod. Ymhlith yr hynaf mae lloc bach "
        "hanner crwn tua 62 wrth 39 troedfedd, yn agored ar yr ochr uchaf ac wedi’i gloddio â rwbel tywodfaen, y math o gorlan a "
        "godai pobl amaethyddol i’w hanifeiliaid.[[cite:crh-coflein]]",
        "## Silwriaid Wysg",
        "Y Brythoniaid a ddaliai Grug Hywel yn y canrifoedd olaf cyn Rhufain oedd y Silwriaid, pobl de-ddwyrain Cymru. Rhedai eu "
        "tir o arfordir Gwent a Morgannwg i fyny i ddyffrynnoedd Wysg a Gwy, ac roedd Wysg yng Nghrucywel yn ei chalon.[[cite:crh-guest]]",
        "Hwy oedd y gelyn caletaf a gyfarfu Rhufain ym Mhrydain. Daeth y fyddin Rufeinig yn eu herbyn gyntaf mor gynnar â 47 neu "
        "48 OC, wrth ymlid y brenin Caradog, a gwrthsafodd y Silwriaid bob ymdrech i’w darostwng am bron i ddeng mlynedd ar "
        "hugain.[[cite:crh-guest]] Ysgrifennodd Tacitus, yr hanesydd Rhufeinig, amdanynt na chafodd na dychryn na thrugaredd "
        "unrhyw effaith: daliasant ati i ryfela ac ni ellid eu tawelu ond gan lengoedd yn gwersylla yn eu gwlad eu hunain. Pan "
        "ddaliwyd Caradog yn 51 OC ni roesant eu harfau i lawr; syrthiasant ar y carfanau Rhufeinig a adawyd i godi caerau yn eu "
        "plith, ac ysgrifennodd Tacitus mai’r Silwriaid, uwchlaw pawb arall, oedd amlycaf eu gwrthsafiad ystyfnig.[[cite:crh-tacitus]]",
        "## Rhufain yn Dod i’r Cwm",
        "Yr ateb a gafodd Rhufain oedd plannu caerau ar hyd yr afonydd. Erbyn i’r llywodraethwr Frontinus gyrraedd yn 73 neu 74 "
        "OC, roedd milwyr Rhufeinig wedi’u lleoli mewn cadwyn o gaerau i fyny Wysg, yn y Fenni, Pen-y-Gaer a Chefn Brynich, ers "
        "hyd at ugain mlynedd, gyda lleng y tu ôl iddynt ym Mrynbuga.[[cite:crh-guest]] Daeth Frontinus â’r rhyfel i ben, ac mae "
        "Tacitus yn cofnodi iddo ddarostwng cenedl gref a rhyfelgar y Silwriaid dim ond ar ôl brwydr galed yn erbyn dewrder y "
        "gelyn ac anhawster y tir.[[cite:crh-guest]]",
        "Saif un o’r caerau hynny, Pen-y-Gaer, ar fryncyn ar y gwastadedd ychydig filltiroedd i fyny’r cwm o Grug Hywel, tua "
        "hanner ffordd rhwng y caerau Rhufeinig yn Y Gaer, Aberhonddu, a’r Fenni. Roedd yn cwmpasu tua 3 erw ac yn wynebu tua’r "
        "dwyrain ar draws y gwastadedd tua Thretŵr. Cafodd cloddio bach yno yn 1966 dri chyfnod adeiladu, wedi’u dyddio gan "
        "grochenwaith i rhwng tua 80 a 130 OC, ac mae darnau arian yn dangos bod pobl yno o hyd yn y bedwaredd ganrif.[[cite:crh-coflein-penygaer]] "
        "O’r Bwrdd gallai pobl Crug Hywel weld ffordd y milwyr ar hyd llawr y cwm. Mae’r gaer ar y bryn a’r gaer ar y gwastadedd "
        "yn adrodd dwy ochr un stori: y Brythoniaid ar eu huchelfannau, a’r fyddin a ddaeth i ddal y cwm islaw iddynt.",
        "## O’r Bryn i’r Dref",
        "Cadwodd y gaer ar y Bwrdd ei henw ymhell wedi i’w phobl ddod i lawr ohoni. Pan gipiodd y Normaniaid Frycheiniog yn y "
        "1090au, roedd yr arglwyddiaeth o gwmpas y bryn yn dal i gael ei galw ar ei ôl, a chodwyd castell yn y cwm islaw. Mae "
        "Lewis yn cofnodi i Gastell Crucywel gael ei gipio yn 1172 a’i wŷr eu gwneud yn garcharorion gan Sitsyllt ap Rhirid, ac "
        "i’r Brenin Harri IV yn 1403 orchymyn i’w arglwydd ei amddiffyn yn erbyn Owain Glyndŵr, a’i bwriodd i lawr yn y diwedd.[[cite:crh-lewis]] "
        "Cymerodd y dref a dyfodd wrth y castell a phont Wysg enw’r bryn, ac felly aeth crug Hywel o fod yn fryngaer i’r "
        "Brythoniaid i fod yn dref farchnad i’r Cymry.[[cite:crh-lewis,crh-hpn]]",
        "Dyna’r edau sy’n rhedeg drwy’r stori gyfan. Ystrad Yw oedd yr ardal, Crug Hywel oedd y cwmwd, castell Crug Hywel oedd y "
        "castell, a Chrughywel yw’r dref hyd heddiw.[[cite:crh-ystradyw,crh-hpn]] Ychydig o leoedd yng Nghymru sy’n cario cof eu "
        "bryngaer mor eglur yn eu henw bob dydd.",
        "## Beth Sydd i’w Ddysgu Eto",
        "Cafodd Crug Hywel ei harolygu’n ofalus, ond ni chafodd ei chloddio erioed. Nid oes yr un darganfyddiad o’i mewn wedi’i "
        "ddyddio eto, ac mae’r Comisiwn Brenhinol a’r cofnodion cofrestru yn ei galw’n Oes yr Haearn o’i ffurf a’i gwneuthuriad, "
        "oes y Silwriaid.[[cite:crh-coflein]] Mae pantiau ei thai, y pant y tu mewn i’r porth a gwaelod y mur i gyd yn aros i "
        "adrodd eu stori. Pan â rhaw i mewn o’r diwedd, gofynnir pa mor hen yw’r mur cerrig, a oedd pren wedi’i weu drwyddo fel y "
        "tybiai Savory, a pha mor hir y bu teuluoedd yn byw i fyny ar y Bwrdd.[[cite:crh-coflein,crh-savory]]",
        "## Y Crug a Enwodd Dref",
        "Mae Crug Hywel yn fach. Mae’n dal tua erw a hanner, maint un cae. Ond dewisodd ei hadeiladwyr yr un bryn y mae pob llygad "
        "yn y cwm yn troi ato, ei amgáu â charreg, torri ei ffos i’r graig fyw, a gwarchod ei phorth â rhagfuriau wedi’u troi i "
        "mewn a lôn gul ddringol. Daliodd y Silwriaid a fu’n byw yno Wysg yn erbyn byddin fwyaf y byd am genhedlaeth. Cododd "
        "Rhufain ei chaerau ar y gwastadedd islaw, a chododd y Normaniaid eu castell yn y cwm, ac eto enw’r gaer ar y bryn, Crug "
        "Hywel, y mae’r dref yn ei gario o hyd, fwy na dwy fil o flynyddoedd wedi gosod cerrig cyntaf ei mur.",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "-> story-caradog.html | Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain",
        "-> place-crickhowell-castle.html | Castell Crucywel",
        "-> place-tretower.html | Tretŵr",
        "-> place-pen-y-crug.html | Pen y Crug, y fryngaer uwchben Aberhonddu",
    ],
)
