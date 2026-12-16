"""Ffridd Faldwyn, Montgomery, Powys: the great hillfort on the spur above Montgomery, dug by B. H. St J. O'Neil in
1937-39, who found Neolithic settlers, a double palisade, a timber-laced rampart burned until its stones turned to
clinker, and the later works of the outer fort; Montgomery Castle and Hen Domen lie below it by the ford of Rhyd Whiman.
A ten-minute hillfort page (batch 2, writer c, 15 December 2026); the place id is "ffridd-faldwyn", so the page is
place-ffridd-faldwyn.html.

Sources read 15 Dec 2026 (prefix ffw-): Coflein NPRN 92480 (device browser, with T. Driver's note of October 2025);
B. H. St J. O'Neil, "Excavations at Ffridd Faldwyn Camp, Montgomery, 1937-39", Archaeologia Cambrensis 97 (1942), 1-63,
with the finds reports of W. F. Grimes and A. J. E. Cave (Welsh Journals OCR, read page by page through search
snippets); Willoughby Gardner, "Ffridd Faldwyn Hill Fort, near Montgomery", Archaeologia Cambrensis 87 (1932), 364-371,
and the Cambrian Archaeological Association's report of its 1932 visit (Gardner on the fort, J. E. Lloyd on Hen Domen and
Montgomery Castle), same volume (Welsh Journals); Cadw, Montgomery Castle visitor page.
Notes:
 - Coflein speaks of "four phases" of the Iron Age fort after the Neolithic; O'Neil numbers them Periods II to V, with
   Period I the Neolithic. The page follows O'Neil's numbering and says so.
 - Areas: Gardner gives the main fort "about eleven acres" inside and the inner work about 3 to 3½ acres (3½ in his paper,
   "about three" in the 1932 visit notes); the page says "about three and a half". Coflein's overall size is 503 m by
   254 m, given in feet (about 1,650 by 830).
 - Hen Domen: Lloyd in 1932 dated Earl Roger's castle "about 1075"; the page says only that Roger built it after the
   Norman conquest, in a forest Domesday says three English thegns had used for hunting (O'Neil).
 - O'Neil's remark on the "low material culture" of the people is left out (EDITORIAL.md: nothing negative); the page
   says plainly that the camp gave few datable finds.
 - No dig since 1939 was found in the sources read; the page says O'Neil's work was the only excavation recorded."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/view/4718179/"

CITES["ffw-coflein"] = src(
    "Coflein 92480", "Coflein 92480", "Ffridd Faldwyn Hillfort, Montgomery (NPRN 92480)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2007; note by Dr Toby Driver, October 2025",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), 2007; nodyn gan Dr Toby Driver, Hydref 2025",
    "A complex multivallate enclosure, about 503 m by 254 m overall; excavations between 1937 and 1939 showed Neolithic "
    "occupation before the four phases of the Iron Age defended enclosure; the defences are still visible, though partly "
    "under woodland, with slight traces of hut platforms inside. In October 2025 the family of Professor Daryll Forde gave "
    "the Commission a draft phasing manuscript for the southern entrance excavation and a series of excavation "
    "photographs, which O’Neil appears to have sent to Forde for comment while preparing his 1942 report. Grid reference "
    "SO 21670 96900; Powys (Montgomeryshire).",
    "Lloc cymhleth â sawl llinell o amddiffynfeydd, tua 503 m wrth 254 m i gyd; dangosodd cloddio rhwng 1937 a 1939 fod "
    "pobl yn byw yno yn Oes Newydd y Cerrig cyn pedwar cyfnod y lloc amddiffynedig o Oes yr Haearn; mae’r amddiffynfeydd "
    "i’w gweld o hyd, er eu bod yn rhannol dan goed, gydag olion gwan llwyfannau cytiau y tu mewn. Ym mis Hydref 2025 "
    "rhoddodd teulu’r Athro Daryll Forde i’r Comisiwn lawysgrif ddrafft o gyfnodau cloddiad y fynedfa ddeheuol a chyfres "
    "o luniau’r cloddio, y mae’n debyg i O’Neil eu hanfon at Forde am ei farn wrth baratoi ei adroddiad yn 1942. "
    "Cyfeirnod grid SO 21670 96900; Powys (Sir Drefaldwyn).",
    url="https://coflein.gov.uk/en/site/92480")

CITES["ffw-oneil"] = src(
    "O’Neil, Arch. Camb. 1942", "O’Neil, Arch. Camb. 1942",
    "Excavations at Ffridd Faldwyn Camp, Montgomery, 1937-39",
    "B. H. St J. O’Neil, Archaeologia Cambrensis 97 (1942), pp. 1-63, with reports on the finds by W. F. Grimes and on "
    "the human bones by A. J. E. Cave; Welsh Journals, National Library of Wales",
    "B. H. St J. O’Neil, Archaeologia Cambrensis 97 (1942), tt. 1-63, gydag adroddiadau ar y darganfyddiadau gan W. F. "
    "Grimes ac ar yr esgyrn dynol gan A. J. E. Cave; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The camp lies half a mile west of Montgomery on a hill of Wenlock shale, commanding Rhyd Whiman, the most vital "
    "river crossing of the district, named in 1288 as a boundary on the Severn; ‘ffridd’ can mean woodland or rough "
    "pasture, and Faldwyn is the mutated form of Baldwin, probably Baldwin de Boilers; Earl Roger built his castle, now "
    "Hen Domen, in a forest that three English thegns had used as a chase (Domesday), and Henry III was shown the crag "
    "for the new castle in 1223. The dig was inspired by J. D. K. Lloyd, then Mayor of Montgomery, and Canon J. E. "
    "Morgan, permitted by the Earl of Powis, and ran for three seasons of about a month in 1937, 1938 and 1939 with six to "
    "eight men, at a cost of £202, with grants above all from the Cambrian Archaeological Association; "
    "air photographs by Group Captain G. E. Livock. Period I: Neolithic A pottery and flint, including two good "
    "implements, rubbish from huts yet to be found; an open settlement. A sterile layer then shows no use of the hill in "
    "the Bronze Age. Period II: a double palisade of posts with no bank or ditch, its entrance a double gate recessed "
    "between inturned arms; a hut inside; tentatively Iron Age A. "
    "Period III: a rampart of soil and stones laid on and laced with horizontal timbers, inturned to a fairway and single "
    "gate; it caught fire, ‘either accidentally or deliberately’, and burned slowly until parts were vitrified, leaving "
    "clinker in the ditches; no stone revetment found. Period IV: the inner ditch recut, a massive new gate in deep "
    "rock-cut ‘coffin-shaped’ pits, a maze of post-holes behind it compared with Bersu’s racks for drying corn or hay and "
    "four-post granaries at Little Woodbury, a low bank and palisade outside the ditch; the inner camp was forgotten when "
    "the outer camp was built. Period V: the defences enlarged or restored in view of a warlike threat such as the Roman "
    "invasion. The skeleton of a youngish adult, perhaps a woman, was found in a ditch, of pre-Roman date; the bones were "
    "given by the Earl of Powis to the Royal College of Surgeons. No evidence of use in Roman times, nor any certain "
    "reuse after; one hut at Site 2 gave two spindle-whorls. O’Neil judged the work only begun, and its continuation "
    "imperative.",
    "Saif y gaer hanner milltir i’r gorllewin o Drefaldwyn ar fryn o siâl Wenlock, yn rheoli Rhyd Whiman, croesfan "
    "afon bwysicaf yr ardal, a enwyd yn 1288 yn ffin ar Hafren; gall ‘ffridd’ olygu coetir neu borfa arw, a Faldwyn yw "
    "ffurf dreigledig Baldwin, Baldwin de Boilers yn ôl pob tebyg; cododd yr Iarll Roger ei gastell, Hen Domen heddiw, "
    "mewn fforest a ddefnyddiodd tri thegn Seisnig i hela (Domesday), a dangoswyd y graig ar gyfer y castell newydd i "
    "Harri III yn 1223. Ysbrydolwyd y cloddio gan J. D. K. Lloyd, maer Trefaldwyn ar y pryd, a’r Canon J. E. Morgan, "
    "gyda chaniatâd Iarll Powis, a pharhaodd am dri thymor o ryw fis yn 1937, 1938 a 1939 gyda chwech i wyth o ddynion, "
    "am £202, gyda grantiau yn anad dim gan Gymdeithas Hynafiaethau Cymru; lluniau o’r awyr gan y "
    "Capten Grŵp G. E. Livock. Cyfnod I: crochenwaith a fflint Neolithig A, gan gynnwys dau offeryn da, sbwriel o gytiau "
    "sydd eto i’w cael; anheddiad agored. Mae haen ddiffrwyth wedyn yn dangos na ddefnyddiwyd y bryn yn Oes yr Efydd. "
    "Cyfnod II: palis dwbl o byst heb glawdd na ffos, ei fynedfa’n borth dwbl wedi’i osod yn ôl rhwng breichiau’n troi i "
    "mewn; cwt y tu mewn; Oes yr Haearn A, o bosibl. "
    "Cyfnod III: rhagfur o bridd a cherrig wedi’i osod ar brennau llorweddol a’i gydblethu â hwy, yn troi i mewn at "
    "lwybr a phorth sengl; aeth ar dân, ‘naill ai drwy ddamwain neu’n fwriadol’, a llosgi’n araf nes troi rhannau’n "
    "wydrog, gan adael clincer yn y ffosydd; ni chafwyd wyneb cerrig. Cyfnod IV: ail-dorri’r ffos fewnol, porth newydd "
    "anferth mewn pydewau dwfn ‘siâp arch’ wedi’u torri yn y graig, drysfa o dyllau pyst y tu ôl iddo a gymharwyd â "
    "rhesel Bersu i sychu ŷd neu wair ac ysguboriau pedwar post yn Little Woodbury, clawdd isel a phalis y tu allan i’r "
    "ffos; roedd y gaer fewnol yn angof pan godwyd y gaer allanol. Cyfnod V: chwyddo neu adfer yr amddiffynfeydd yn "
    "wyneb bygythiad rhyfel megis goresgyniad Rhufain. Cafwyd ysgerbwd oedolyn gweddol ifanc, gwraig efallai, mewn ffos, "
    "o’r cyfnod cyn Rhufain; rhoddodd Iarll Powis yr esgyrn i Goleg Brenhinol y Llawfeddygon. Dim tystiolaeth o "
    "ddefnydd yn oes Rhufain, na sicrwydd o ddefnydd wedyn; rhoddodd un cwt ar Safle 2 ddau droell gwerthyd. Barnai "
    "O’Neil mai dechrau’r gwaith yn unig oedd hyn, a bod rhaid ei barhau.",
    url=_WJ + "4739638/23")

CITES["ffw-gardner"] = src(
    "Gardner, Arch. Camb. 1932", "Gardner, Arch. Camb. 1932",
    "Ffridd Faldwyn Hill Fort, near Montgomery",
    "Willoughby Gardner, Archaeologia Cambrensis 87 (1932), pp. 364-371, with plans, sections and photographs; Welsh Journals, National Library of Wales",
    "Willoughby Gardner, Archaeologia Cambrensis 87 (1932), tt. 364-371, gyda chynlluniau, trychiadau a lluniau; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "A large hill-fort on the top of a rocky spur at the northern end of a triangular mountain mass on the right bank of "
    "the Severn between Kerry and the gap of Montgomery, joined by a neck to higher ground rising 1½ miles to the south to "
    "1,150 feet; northwards the ground drops 550 feet to the plain, where the ford of Rhyd Whiman crosses the Severn a mile "
    "north-north-east, with the Norman motte and bailey of Hen Domen, ‘Old Montgomery’, and the Roman fort of Y Gaer "
    "close by it; the original name of the fort has not come down to us, Ffridd Faldwyn, ‘Baldwyn’s Wood’, being the "
    "medieval name of the hill; the main fort pear-shaped, with a ridge running through it, about 11 acres inside; a "
    "small annexe of nearly two acres to the south, mostly ploughed down; within, a kidney-shaped earthwork of about 3½ "
    "acres crowning the highest part of the ridge; springs round the foot of the hill, notably on the south-east and "
    "south-west; no finds then recorded; by analogy a native British stronghold of pre-Roman days, its southern defences "
    "altered and strengthened; plans marked ‘unexcavated’.",
    "Bryngaer fawr ar ben ysbardun creigiog ym mhen gogleddol mynydd trionglog ar lan dde Hafren rhwng Ceri a bwlch "
    "Trefaldwyn, wedi’i chysylltu gan wddf â thir uwch sy’n codi filltir a hanner i’r de i 1,150 troedfedd; tua’r "
    "gogledd mae’r tir yn disgyn 550 troedfedd i’r gwastatir, lle mae Rhyd Whiman yn croesi Hafren filltir i’r "
    "gogledd-gogledd-ddwyrain, gyda mwnt a beili Normanaidd Hen Domen, ‘yr Hen Drefaldwyn’, a’r gaer Rufeinig, y Gaer, "
    "gerllaw; ni ddaeth enw gwreiddiol y gaer i lawr inni, a Ffridd Faldwyn, ‘coed Baldwin’, yw enw canoloesol y bryn; "
    "mae’r brif gaer ar ffurf gellygen, â chefnen yn rhedeg drwyddi, tua 11 erw y tu mewn; atodiad bach o bron i ddwy "
    "erw i’r de, wedi’i aredig gan mwyaf; y tu mewn, gwrthglawdd ar ffurf aren o tua 3½ erw ar ran uchaf y gefnen; "
    "ffynhonnau o gwmpas troed y bryn, yn enwedig ar y de-ddwyrain a’r de-orllewin; dim darganfyddiadau eto; o’i "
    "chymharu, cadarnle Brythonig brodorol o’r cyfnod cyn Rhufain, a’i hamddiffynfeydd deheuol wedi’u newid a’u "
    "cryfhau; nodir y cynlluniau ‘heb eu cloddio’.",
    url=_WJ + "4735292/400")

CITES["ffw-cambrian1932"] = src(
    "Arch. Camb. 1932, the Montgomery visit", "Arch. Camb. 1932, yr ymweliad â Threfaldwyn",
    "Report of the annual meeting: Ffridd Faldwyn, Hen Domen and Montgomery Castle",
    "Cambrian Archaeological Association, Archaeologia Cambrensis 87 (1932), society notes, with Willoughby Gardner on the fort and J. E. Lloyd on the castles; Welsh Journals, National Library of Wales",
    "Cymdeithas Hynafiaethau Cymru, Archaeologia Cambrensis 87 (1932), nodiadau’r gymdeithas, gyda Willoughby Gardner ar y gaer a J. E. Lloyd ar y cestyll; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Gardner: the fort is on the summit of the spur that forms the northernmost end of the range along the right bank "
    "of the Severn from opposite Caersws to the gap of Montgomery with its ford at Rhyd Whiman, about a quarter of a mile "
    "west of Montgomery Castle and town, at 700 to 830 feet and some 200 feet above the town; roughly pear-shaped, about "
    "eleven acres inside, rising to a ridge along its main axis; inside, a small kidney-shaped entrenchment of about "
    "three acres on the highest part of the ridge, with two causeway entrances. Lloyd: Hen Domen is the probable site of "
    "Old Montgomery, the castle founded by Roger of Montgomery, first Earl of Shrewsbury, in ‘the hunting ground in the "
    "wilderness’ that had belonged to three Saxon thegns; taken by the Welsh in 1095 and recovered; granted by Henry I in "
    "1102 to Baldwin de Bollers, whose family held it; replaced by Henry III’s New Montgomery of 1223.",
    "Gardner: saif y gaer ar gopa’r ysbardun sy’n ffurfio pen mwyaf gogleddol y gadwyn ar hyd glan dde Hafren o "
    "gyferbyn â Chaersŵs hyd fwlch Trefaldwyn a’i rhyd yn Rhyd Whiman, tua chwarter milltir i’r gorllewin o gastell a "
    "thref Trefaldwyn, rhwng 700 a 830 troedfedd a rhyw 200 troedfedd uwchben y dref; ar ffurf gellygen yn fras, tua "
    "un erw ar ddeg y tu mewn, yn codi at gefnen ar hyd ei phrif echel; y tu mewn, ffos fach ar ffurf aren o tua thair "
    "erw ar ran uchaf y gefnen, â dwy fynedfa sarn. Lloyd: Hen Domen yw safle tebygol yr Hen Drefaldwyn, y castell a "
    "sefydlodd Roger o Montgomery, Iarll cyntaf Amwythig, yn ‘y tir hela yn y diffeithwch’ a fu’n eiddo i dri thegn "
    "Sacsonaidd; cipiwyd gan y Cymry yn 1095 a’i adennill; rhoddwyd gan Harri I yn 1102 i Baldwin de Bollers, a’i "
    "deulu’n ei ddal; daeth Trefaldwyn Newydd Harri III yn 1223 yn ei le.",
    url=_WJ + "4735292/481")

CITES["ffw-cadw-castle"] = src(
    "Cadw, Montgomery Castle", "Cadw, Castell Trefaldwyn", "Montgomery Castle",
    "Cadw, Welsh Government, places to visit", "Cadw, Llywodraeth Cymru, lleoedd i ymweld â hwy",
    "Begun around 1223 on the orders of Henry III, in answer to the growing power of Llywelyn ap Iorwerth (Llywelyn the "
    "Great); it replaced the nearby timber castle of Hen Domen; it withstood attacks by Llywelyn in 1228 and 1231 and by "
    "his son Dafydd in 1245; it fell to Parliament in the Civil War and was demolished in 1649.",
    "Fe’i dechreuwyd tua 1223 ar orchymyn Harri III, mewn ateb i rym cynyddol Llywelyn ap Iorwerth (Llywelyn Fawr); "
    "daeth yn lle castell pren cyfagos Hen Domen; gwrthsafodd ymosodiadau gan Lywelyn yn 1228 a 1231 a chan ei fab "
    "Dafydd yn 1245; syrthiodd i’r Senedd yn y Rhyfel Cartref a’i ddymchwel yn 1649.",
    url="https://cadw.gov.wales/visit/places-to-visit/montgomery-castle")

LONG["ffridd-faldwyn"] = dict(
    en=[
        "Ffridd Faldwyn is the great hillfort on the wooded hill just west of Montgomery, on the edge of Wales where the "
        "Severn comes out of the hills into the plain. Long before there was a castle or a town at Montgomery, people "
        "lived and built on this hill, and the dig made here in the three summers before the Second World War filled sixty "
        "pages of Archaeologia Cambrensis.[[cite:ffw-oneil,ffw-coflein]] It found the rubbish of the first "
        "farmers, a fence of posts with a double gate, a rampart of earth and timber that burned so hot that its stones "
        "melted, and the great banks of a later and larger fort.[[cite:ffw-oneil]]",
        "|| Where | The spur above Montgomery (Trefaldwyn), Powys, at 700 to 830 feet, some 200 feet above the town[[cite:ffw-cambrian1932]]",
        "|| The fort | A main fort of about 11 acres, pear-shaped, with an inner fort of about 3½ acres; about 1,650 by 830 feet overall[[cite:ffw-gardner,ffw-coflein]]",
        "|| Excavated | By B. H. St J. O’Neil, three seasons in 1937, 1938 and 1939[[cite:ffw-oneil]]",
        "|| Oldest finds | Pottery and flint of the first farmers, the Neolithic[[cite:ffw-oneil,ffw-coflein]]",
        "|| Its periods | The Neolithic, then four phases of the Iron Age fort[[cite:ffw-coflein]]",
        "|| Below it | Rhyd Whiman, the ford of the Severn; Hen Domen; Montgomery Castle[[cite:ffw-gardner,ffw-cadw-castle]]",
        "## The Hill Above the Ford",
        "South of the Severn, between Kerry and Montgomery, rises a long, triangular block of high ground. Its northern tip "
        "is a rocky spur, joined by a neck to the hills behind it, which climb a mile and a half to the south to 1,150 "
        "feet. Northwards from the spur the land drops 550 feet to the broad plain of the Severn. In the middle of that "
        "plain, a mile to the north-north-east, the ford of Rhyd Whiman crosses the river.[[cite:ffw-gardner]] Whoever held "
        "the ford held the way between the hills of Powys and the lowlands of the border, and O’Neil, the excavator, called "
        "it the most vital river crossing of the district.[[cite:ffw-oneil]]",
        "Everything in the history of Montgomery turns on that ford. The Romans built their fort of Y Gaer beside it, the "
        "Normans their castle of Hen Domen, and when the Severn was made a boundary of the diocese in 1288, the ford was "
        "named in the line.[[cite:ffw-gardner,ffw-oneil]] On the spur above them all is the fort the Britons built, Ffridd "
        "Faldwyn. From its ramparts every one of those later works can be seen.",
        "## What Does Ffridd Faldwyn Mean?",
        "No one knows what the builders called their fort. Its old name has not come down to us, and Ffridd Faldwyn is the "
        "name of the hill, given to it in the Middle Ages.[[cite:ffw-gardner]] Ffridd is the Cymraeg word for mountain "
        "pasture or woodland on a hillside, and it suits the hill still, with trees on its steep slopes and open grazing "
        "on top. Faldwyn is Baldwin, softened by the Welsh mutation after ffridd, and the Baldwin meant is probably Baldwin "
        "de Boilers, to whom Henry I granted the castle of Montgomery in 1102.[[cite:ffw-oneil,ffw-cambrian1932]] It is "
        "the same Baldwin who gave the town its Cymraeg name, Trefaldwyn, Baldwin’s town.",
        "## The Shape of the Fort",
        "Willoughby Gardner surveyed the fort for the Cambrian Archaeological Association in 1932. The main fort is shaped "
        "roughly like a pear, with its narrow end to the north, and a raised ridge runs through it from north-east to "
        "south-west. Inside its banks are about eleven acres.[[cite:ffw-gardner,ffw-cambrian1932]] Round it runs a great "
        "scarped rampart with a ditch outside, and across the level neck to the south, the one easy way in, the ditch was "
        "dug wider and deeper still. Beyond that ditch lies a small annexe of nearly two acres, most of it now ploughed "
        "away.[[cite:ffw-gardner]] The Royal Commission gives the whole work as about 503 metres by 254 metres, some 1,650 "
        "feet by 830, and notes that its banks are still plain to see, though partly under trees.[[cite:ffw-coflein]]",
        "Inside the big fort Gardner traced a second, smaller one: a kidney-shaped earthwork crowning the highest part of "
        "the ridge, of about three and a half acres, with two gaps for entrances, one to the north and one to the "
        "south.[[cite:ffw-gardner,ffw-cambrian1932]] He knew that a small fort inside a larger one could be either the "
        "older or the younger of the two, and that only the spade could tell. Water was close at hand, from springs round "
        "the foot of the hill on the south-east and south-west.[[cite:ffw-gardner]]",
        "## The Dig of 1937 to 1939",
        "The spade came five years later. The dig was the idea of J. D. K. Lloyd, then Mayor of Montgomery, and Canon J. E. "
        "Morgan, once rector of Newtown, and the Earl of Powis, who owned most of the hill, gave it his leave and his help. It "
        "was led by B. H. St J. O’Neil, and ran for three seasons of about a month each, in 1937, 1938 and 1939, with six to "
        "eight men digging. The whole cost was £202, paid largely by grants, above all from the Cambrian Archaeological "
        "Association.[[cite:ffw-oneil]] Group Captain G. E. Livock took photographs from the air, which "
        "showed dark rings in the grass on the western side of the outer fort.[[cite:ffw-oneil]]",
        "The work centred on the southern gate of the inner fort, with long trenches cut across the banks and ditches of "
        "both forts. The report came out in Archaeologia Cambrensis in 1942.[[cite:ffw-oneil]] Its story has been followed "
        "ever since, and new papers from it still turn up: in October 2025 the family of Professor Daryll Forde gave the "
        "Royal Commission O’Neil’s draft of the phases of the southern entrance and a set of photographs of the dig, which "
        "O’Neil seems to have sent to Forde for his opinion while writing the report.[[cite:ffw-coflein]]",
        "## The First Farmers",
        "At the very bottom of the trenches at the gate, lying on the rock and in its cracks, were broken pieces of "
        "Neolithic pottery and worked flints, among them two good tools.[[cite:ffw-oneil]] They were rubbish scattered from "
        "huts that have not yet been found, and they show that the first farmers of Wales had a settlement on this hill, "
        "open and without defences, thousands of years before any rampart was raised. W. F. Grimes, who studied the "
        "pottery, found it like the finds from Gwaenysgor in Flintshire, the nearest site of its kind, and O’Neil set the "
        "open settlement beside those at Gwaenysgor and Dyserth.[[cite:ffw-oneil]]",
        "Above that layer lay a band of clean soil with nothing in it. O’Neil read it as the slow growth of the ground "
        "during the long Bronze Age, when, so far as the dig could show, nobody lived or was buried on this part of the "
        "hill.[[cite:ffw-oneil]] Then the builders came.",
        "## A Fence of Posts and a Double Gate",
        "The first defence of Ffridd Faldwyn was not a bank at all. Cut into the rock were two parallel rows of small "
        "post-holes, following the line of the later rampart. They had held two rows of upright timbers, a double "
        "palisade, with no bank and no ditch in front of it. Where the rows reached the entrance they turned inwards at a "
        "right angle, and between their arms, set back from the line of the fence, stood the gate, a double gate on large "
        "posts. Anyone attacking it would be caught in the narrow way between the arms of the fence.[[cite:ffw-oneil]]",
        "Inside the palisade there was a hut, with a floor that gave burnt animal bone and charcoal of oak and "
        "hazel.[[cite:ffw-oneil]] O’Neil "
        "dated it to the earlier part of the Iron Age. It was the first sign of the fort that was to come.[[cite:ffw-oneil]]",
        "## The Rampart That Burned",
        "In the next period the palisade went out of use and a real rampart was built. It was made of soil and stones "
        "laid on a bed of horizontal timbers and laced with more timbers higher up, and like the fence before it, it "
        "turned inwards at the entrance to make a passage leading to a single gate.[[cite:ffw-oneil]] Good building stone "
        "is scarce on the hill, which is made of a crumbling shale, so the builders made their rampart strong with wood.",
        "Then the rampart caught fire, whether by accident or on purpose. Where the timbers burned out, they left "
        "channels that drew the air in like a chimney, and the bank smouldered until the shale in parts of it was baked "
        "red and even fused into a glassy clinker.[[cite:ffw-oneil]] The diggers found that clinker everywhere: in the "
        "ditches below, spread down the slope by later ploughing, and built back into the walls of later periods. One "
        "piece had the holes of the burned timbers running through it. A rampart burned like this is called vitrified, a "
        "name best known from the forts of Scotland.[[cite:ffw-oneil]]",
        "## The Great Gate and the Granaries",
        "After the fire the fort was built again, larger and stronger. The inner ditch was dug out anew, and the old gate "
        "was remade on a grand scale, its posts set in deep pits cut into the solid rock with straight, square sides. Behind "
        "the gate the diggers found a maze of post-holes, many set in pairs or fours.[[cite:ffw-oneil]] O’Neil compared "
        "them with the post-holes that Gerhard Bersu had just found at Little Woodbury in Wiltshire, where pairs of posts "
        "held racks for drying corn or hay and sets of four held raised granaries. Ffridd Faldwyn, he concluded, was now "
        "more than a camp of refuge: people lived here and stored their harvest within its walls.[[cite:ffw-oneil]]",
        "At some time the much larger outer fort was built round the inner one, its great banks running on below. By then "
        "the inner fort’s ditch had silted so firmly that it stood unaided, and Bersu, seeing the banks, remarked that the "
        "inner fort must have been forgotten when the outer one was made.[[cite:ffw-oneil]] Its rampart near the southern "
        "entrance hides the view from the inner fort completely, the clearest sign of all that the two were never used "
        "together.[[cite:ffw-oneil]]",
        "## The Last Defence",
        "In the last period the defences were made bigger again. New material was heaped on the rampart and the great "
        "ditch was dug out once more. O’Neil read this as work done in the face of war, and the war that came was "
        "Rome’s. Here on the border the Britons of the Severn valley strengthened their fort once more against the "
        "legions, and O’Neil himself turned to Tacitus’s account of the last battle of Caradog against Rome when he "
        "discussed these works.[[cite:ffw-oneil]]",
        "In one of the ditches, among the fallen stones, lay the bones of a fully grown adult, perhaps a woman, in no "
        "order, as if they had slipped down with the rampart into the ditch. O’Neil judged them to be from before the "
        "Romans came. They were studied by Dr A. J. E. Cave of the Royal College of Surgeons, and the Earl of Powis gave "
        "them to the College.[[cite:ffw-oneil]] There was no sign at all that the fort was used in Roman times, nor any "
        "certain sign of its use after Rome left, apart from one hut built into the back of the last rampart, with two "
        "spindle-whorls for spinning wool.[[cite:ffw-oneil]]",
        "-> story-caradog.html | King Caradog: the Briton who stood against Rome",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "## A Fort Among Forts",
        "Ffridd Faldwyn is one of a chain of strongholds along the upper Severn. O’Neil set it beside the Breiddin, a "
        "dozen miles to the north, where an earlier dig had found a hut floor of the same early Iron Age, and he traced the "
        "old way that must have climbed from Rhyd Whiman to the gate.[[cite:ffw-oneil]] He also counted the forts strung "
        "out along the route beyond the ford, by Berriew, Castle Caereinion and Meifod, and concluded that the fort stood "
        "on the main road of the fort builders into the hills, both a strong point and a market for the district.[[cite:ffw-oneil]]",
        "O’Neil also showed that every fort may hold more than one fort inside it. On the surface Ffridd Faldwyn looked "
        "like one great work; under the turf were five periods, each built on the ruins of the last. His report, he "
        "wrote, was only a beginning, and he hoped the work would go on.[[cite:ffw-oneil]] Much of the outer fort has still "
        "never been dug, and the Royal Commission records slight traces of hut platforms inside it to this "
        "day.[[cite:ffw-coflein]]",
        "-> place-breiddin.html | The Breiddin, the great fort above the Severn",
        "## Hen Domen and Montgomery Castle",
        "From the hill, the later story of the place lies spread below. Beside the ford stands Hen Domen, ‘the old mound’, "
        "the timber castle that Roger of Montgomery, first Earl of Shrewsbury, raised after the Norman conquest in a forest "
        "that three English thegns had used as their hunting ground, and named after his home in "
        "Normandy.[[cite:ffw-cambrian1932,ffw-oneil]] The Cymry took it in 1095. In 1102 Henry I granted it to Baldwin de "
        "Bollers, whose name the hill still carries.[[cite:ffw-cambrian1932]]",
        "In 1223 the young Henry III was brought to Montgomery and shown a high crag as the place for a castle that could "
        "not be taken.[[cite:ffw-oneil]] The stone castle he began there, on the next ridge to Ffridd Faldwyn, replaced "
        "Hen Domen. It was built against the rising power of Llywelyn ap Iorwerth, Llywelyn the Great, who attacked it in "
        "1228 and 1231, and his son Dafydd struck at it again in 1245.[[cite:ffw-cadw-castle]] The castle fell to "
        "Parliament in the Civil War and was pulled down in 1649.[[cite:ffw-cadw-castle]] The banks of the Britons’ fort on "
        "the hill beside it are still standing.",
        "-> place-hen-domen.html | Hen Domen, the first castle of Montgomery",
        "-> place-montgomery-castle.html | Montgomery Castle",
        "## The Fort Today",
        "Ffridd Faldwyn is a quiet hill today. Its top is open pasture, trees cover its steep slopes, and its banks still "
        "run round the summit, partly under the woodland, with faint traces of hut platforms inside.[[cite:ffw-coflein,ffw-oneil]] "
        "From the hill the whole of the Severn plain lies open below: the ford of Rhyd Whiman, Hen Domen and the Roman "
        "fort beside it.[[cite:ffw-gardner]]",
        "-> story-hillforts.html | The hill forts of Wales",
        "## Five Thousand Years on One Hill",
        "Few hills in Wales tell so long a story in one place. The first farmers left their pots and flints on the bare "
        "rock. The Britons fenced the hilltop with a double palisade, raised a timber-laced rampart that burned until its "
        "stones melted, built it again with a great gate and granaries behind it, and threw a bigger fort round the old "
        "one.[[cite:ffw-oneil,ffw-coflein]] When Rome came to the border they made it stronger still. Then the Normans "
        "built their castles below, the Welsh princes fought for them, and the town took Baldwin’s name, "
        "Trefaldwyn.[[cite:ffw-cambrian1932,ffw-cadw-castle]] Above it all the banks of Ffridd Faldwyn still stand, the "
        "fort that guarded the ford of the Severn long before the first castle was raised.",
    ],
    cy=[
        "Ffridd Faldwyn yw’r fryngaer fawr ar y bryn coediog ychydig i’r gorllewin o Drefaldwyn, ar ymyl Cymru lle mae "
        "Hafren yn dod allan o’r bryniau i’r gwastatir. Ymhell cyn bod castell na thref yn Nhrefaldwyn, roedd pobl yn byw "
        "ac yn adeiladu ar y bryn hwn, a llanwodd y cloddio a wnaed yma yn y tri haf cyn yr Ail Ryfel Byd drigain tudalen "
        "o Archaeologia Cambrensis.[[cite:ffw-oneil,ffw-coflein]] Cafodd sbwriel y ffermwyr cyntaf, ffens o byst â "
        "phorth dwbl, rhagfur o bridd a phren a losgodd mor boeth nes toddi ei gerrig, a chloddiau mawr caer ddiweddarach "
        "a mwy.[[cite:ffw-oneil]]",
        "|| Ble | Yr ysbardun uwchben Trefaldwyn, Powys, rhwng 700 a 830 troedfedd, rhyw 200 troedfedd uwchben y dref[[cite:ffw-cambrian1932]]",
        "|| Y gaer | Prif gaer o tua 11 erw, ar ffurf gellygen, â chaer fewnol o tua 3½ erw; tua 1,650 wrth 830 troedfedd i gyd[[cite:ffw-gardner,ffw-coflein]]",
        "|| Cloddiwyd | Gan B. H. St J. O’Neil, tri thymor yn 1937, 1938 a 1939[[cite:ffw-oneil]]",
        "|| Y darganfyddiadau hynaf | Crochenwaith a fflint y ffermwyr cyntaf, Oes Newydd y Cerrig[[cite:ffw-oneil,ffw-coflein]]",
        "|| Ei chyfnodau | Oes Newydd y Cerrig, yna pedwar cyfnod y gaer o Oes yr Haearn[[cite:ffw-coflein]]",
        "|| Oddi tani | Rhyd Whiman, rhyd Hafren; Hen Domen; Castell Trefaldwyn[[cite:ffw-gardner,ffw-cadw-castle]]",
        "## Y Bryn uwchben y Rhyd",
        "I’r de o Hafren, rhwng Ceri a Threfaldwyn, mae darn hir, trionglog o dir uchel. Ei flaen gogleddol yw ysbardun "
        "creigiog, wedi’i gysylltu gan wddf â’r bryniau y tu ôl iddo, sy’n dringo filltir a hanner i’r de i 1,150 "
        "troedfedd. Tua’r gogledd o’r ysbardun mae’r tir yn disgyn 550 troedfedd i wastatir llydan Hafren. Yng nghanol y "
        "gwastatir hwnnw, filltir i’r gogledd-gogledd-ddwyrain, mae Rhyd Whiman yn croesi’r afon.[[cite:ffw-gardner]] Pwy "
        "bynnag a ddaliai’r rhyd a ddaliai’r ffordd rhwng bryniau Powys ac iseldir y gororau, a galwodd O’Neil, y "
        "cloddiwr, hi’n groesfan afon bwysicaf yr ardal.[[cite:ffw-oneil]]",
        "Mae holl hanes Trefaldwyn yn troi ar y rhyd honno. Cododd y Rhufeiniaid eu caer, y Gaer, wrth ei hymyl, y "
        "Normaniaid eu castell, Hen Domen, a phan wnaed Hafren yn ffin esgobaeth yn 1288, enwyd y rhyd yn y "
        "llinell.[[cite:ffw-gardner,ffw-oneil]] Ar yr ysbardun uwchben y rhain i gyd mae’r gaer a gododd y Brythoniaid, "
        "Ffridd Faldwyn. O’i rhagfuriau gellir gweld pob un o’r gweithfeydd diweddarach hynny.",
        "## Beth yw Ystyr Ffridd Faldwyn?",
        "Nid oes neb yn gwybod beth a alwai’r adeiladwyr eu caer. Ni ddaeth ei hen enw i lawr inni, a Ffridd Faldwyn yw "
        "enw’r bryn, a roddwyd iddo yn yr Oesoedd Canol.[[cite:ffw-gardner]] Ffridd yw’r gair Cymraeg am borfa fynydd "
        "neu goetir ar lethr, ac mae’n gweddu i’r bryn o hyd, â choed ar ei lethrau serth a phorfa agored ar ei ben. "
        "Baldwin yw Faldwyn, wedi’i feddalu gan y treiglad ar ôl ffridd, a’r Baldwin a olygir yn ôl pob tebyg yw Baldwin "
        "de Boilers, y rhoddodd Harri I gastell Trefaldwyn iddo yn 1102.[[cite:ffw-oneil,ffw-cambrian1932]] Yr un Baldwin "
        "a roddodd i’r dref ei henw Cymraeg, Trefaldwyn, tref Baldwin.",
        "## Ffurf y Gaer",
        "Arolygodd Willoughby Gardner y gaer ar ran Cymdeithas Hynafiaethau Cymru yn 1932. Mae’r brif gaer ar ffurf "
        "gellygen yn fras, a’i phen cul i’r gogledd, ac mae cefnen uchel yn rhedeg drwyddi o’r gogledd-ddwyrain i’r "
        "de-orllewin. Y tu mewn i’w chloddiau mae tua un erw ar ddeg.[[cite:ffw-gardner,ffw-cambrian1932]] O’i chwmpas "
        "rhed rhagfur mawr serth a ffos y tu allan, ac ar draws y gwddf gwastad i’r de, yr unig ffordd hawdd i mewn, "
        "torrwyd y ffos yn lletach ac yn ddyfnach fyth. Y tu hwnt i’r ffos honno mae atodiad bach o bron i ddwy erw, y rhan "
        "fwyaf ohono wedi’i aredig ymaith erbyn hyn.[[cite:ffw-gardner]] Mae’r Comisiwn Brenhinol yn rhoi’r gwaith cyfan "
        "fel tua 503 metr wrth 254 metr, rhyw 1,650 troedfedd wrth 830, ac yn nodi bod ei chloddiau’n dal yn amlwg, er eu "
        "bod yn rhannol dan goed.[[cite:ffw-coflein]]",
        "Y tu mewn i’r gaer fawr olrheiniodd Gardner ail gaer, lai: gwrthglawdd ar ffurf aren ar ran uchaf y gefnen, o "
        "tua thair erw a hanner, â dau fwlch yn fynedfeydd, un i’r gogledd ac un i’r de.[[cite:ffw-gardner,ffw-cambrian1932]] "
        "Gwyddai y gallai caer fach y tu mewn i un fwy fod yr hynaf neu’r ieuengaf o’r ddwy, ac mai’r rhaw’n unig a allai "
        "ddweud. Roedd dŵr wrth law, o ffynhonnau o gwmpas troed y bryn ar y de-ddwyrain a’r de-orllewin.[[cite:ffw-gardner]]",
        "## Cloddio 1937 hyd 1939",
        "Daeth y rhaw bum mlynedd yn ddiweddarach. Syniad J. D. K. Lloyd, maer Trefaldwyn ar y pryd, a’r Canon J. E. "
        "Morgan, rheithor y Drenewydd gynt, oedd y cloddio, a rhoddodd Iarll Powis, a oedd yn berchen ar y rhan fwyaf o’r bryn, "
        "ei ganiatâd a’i gymorth. Fe’i harweiniwyd gan B. H. St J. O’Neil, a pharhaodd am dri thymor o ryw fis yr un, yn "
        "1937, 1938 a 1939, gyda chwech i wyth o ddynion yn cloddio. £202 oedd y gost i gyd, a dalwyd yn bennaf gan grantiau, yn anad dim "
        "gan Gymdeithas Hynafiaethau Cymru.[[cite:ffw-oneil]] Tynnodd y Capten Grŵp G. E. "
        "Livock luniau o’r awyr, a ddangosodd gylchoedd tywyll yn y glaswellt ar ochr orllewinol y gaer "
        "allanol.[[cite:ffw-oneil]]",
        "Canolbwyntiodd y gwaith ar borth deheuol y gaer fewnol, gyda ffosydd hir wedi’u torri ar draws cloddiau a ffosydd "
        "y ddwy gaer. Cyhoeddwyd yr adroddiad yn Archaeologia Cambrensis yn 1942.[[cite:ffw-oneil]] Dilynwyd ei stori byth "
        "ers hynny, ac mae papurau newydd ohono’n dal i ddod i’r golwg: ym mis Hydref 2025 rhoddodd teulu’r Athro Daryll "
        "Forde i’r Comisiwn Brenhinol ddrafft O’Neil o gyfnodau’r fynedfa ddeheuol a set o luniau’r cloddio, y mae’n "
        "debyg i O’Neil eu hanfon at Forde am ei farn wrth ysgrifennu’r adroddiad.[[cite:ffw-coflein]]",
        "## Y Ffermwyr Cyntaf",
        "Ar waelod un y ffosydd wrth y porth, yn gorwedd ar y graig ac yn ei holltau, roedd darnau toredig o grochenwaith "
        "Neolithig a fflintiau wedi’u gweithio, yn eu plith ddau offeryn da.[[cite:ffw-oneil]] Sbwriel oeddent wedi’i "
        "wasgaru o gytiau nas cafwyd eto, ac maent yn dangos bod gan ffermwyr cyntaf Cymru anheddiad ar y bryn hwn, yn "
        "agored a heb amddiffynfeydd, filoedd o flynyddoedd cyn codi unrhyw ragfur. Cafodd W. F. Grimes, a astudiodd y "
        "crochenwaith, ei fod yn debyg i ddarganfyddiadau Gwaunysgor yn Sir y Fflint, y safle agosaf o’i fath, a gosododd "
        "O’Neil yr anheddiad agored wrth ochr rhai Gwaunysgor a Diserth.[[cite:ffw-oneil]]",
        "Uwchben yr haen honno roedd band o bridd glân heb ddim ynddo. Darllenodd O’Neil ef fel tyfiant araf y tir yn "
        "ystod Oes hir yr Efydd, pan na fu neb, cyn belled ag y gallai’r cloddio ddangos, yn byw nac yn cael ei gladdu ar "
        "y rhan hon o’r bryn.[[cite:ffw-oneil]] Yna daeth yr adeiladwyr.",
        "## Ffens o Byst a Phorth Dwbl",
        "Nid clawdd o gwbl oedd amddiffyn cyntaf Ffridd Faldwyn. Wedi’u torri yn y graig roedd dwy res gyfochrog o dyllau "
        "pyst bach, yn dilyn llinell y rhagfur diweddarach. Roeddent wedi dal dwy res o bostiau pren ar eu sefyll, palis "
        "dwbl, heb glawdd na ffos o’i flaen. Lle cyrhaeddai’r rhesi’r fynedfa troent i mewn ar ongl sgwâr, a rhwng eu "
        "breichiau, wedi’i osod yn ôl o linell y ffens, safai’r porth, porth dwbl ar byst mawr. Byddai unrhyw un a "
        "ymosodai arno’n cael ei ddal yn y ffordd gul rhwng breichiau’r ffens.[[cite:ffw-oneil]]",
        "Y tu mewn i’r palis roedd cwt, â llawr a roddodd esgyrn anifeiliaid wedi’u llosgi a siarcol derw a "
        "chyll.[[cite:ffw-oneil]] Dyddiodd O’Neil ef "
        "i ran gynharaf Oes yr Haearn. Dyma’r arwydd cyntaf o’r gaer a oedd i ddod.[[cite:ffw-oneil]]",
        "## Y Rhagfur a Losgodd",
        "Yn y cyfnod nesaf aeth y palis o ddefnydd a chodwyd rhagfur go iawn. Fe’i gwnaed o bridd a cherrig wedi’u gosod "
        "ar wely o brennau llorweddol a’u cydblethu â rhagor o brennau yn uwch i fyny, ac fel y ffens o’i flaen, troai i "
        "mewn wrth y fynedfa i wneud llwybr at borth sengl.[[cite:ffw-oneil]] Mae cerrig adeiladu da’n brin ar y bryn, sydd "
        "o siâl briwsionllyd, felly gwnaeth yr adeiladwyr eu rhagfur yn gryf â phren.",
        "Yna aeth y rhagfur ar dân, naill ai drwy ddamwain neu’n fwriadol. Lle llosgodd y prennau allan, gadawsant "
        "sianeli a dynnai’r awyr i mewn fel simnai, a mudlosgodd y clawdd nes i’r siâl mewn rhannau ohono gael ei grasu’n "
        "goch a hyd yn oed ei asio’n glincer gwydrog.[[cite:ffw-oneil]] Cafodd y cloddwyr y clincer hwnnw ym mhobman: yn y "
        "ffosydd islaw, wedi’i wasgaru i lawr y llethr gan aredig diweddarach, ac wedi’i godi’n ôl i furiau cyfnodau "
        "diweddarach. Roedd tyllau’r prennau a losgwyd yn rhedeg drwy un darn. Gelwir rhagfur a losgwyd fel hyn yn "
        "rhagfur gwydrog, enw sy’n fwyaf adnabyddus o gaerau’r Alban.[[cite:ffw-oneil]]",
        "## Y Porth Mawr a’r Ysguboriau",
        "Wedi’r tân codwyd y gaer eto, yn fwy ac yn gryfach. Torrwyd y ffos fewnol o’r newydd, ac ailwnaed yr hen borth ar "
        "raddfa fawr, ei byst wedi’u gosod mewn pydewau dwfn wedi’u torri yn y graig solet ag ochrau syth, sgwâr. Y tu ôl "
        "i’r porth cafodd y cloddwyr ddrysfa o dyllau pyst, llawer ohonynt mewn parau neu bedwarau.[[cite:ffw-oneil]] "
        "Cymharodd O’Neil hwy â’r tyllau pyst yr oedd Gerhard Bersu newydd eu cael yn Little Woodbury yn Wiltshire, lle "
        "daliai parau o byst resel i sychu ŷd neu wair a setiau o bedwar ysguboriau uchel. Roedd Ffridd Faldwyn bellach, "
        "meddai, yn fwy na gwersyll lloches: roedd pobl yn byw yma ac yn cadw eu cynhaeaf o fewn ei muriau.[[cite:ffw-oneil]]",
        "Rywbryd codwyd y gaer allanol lawer mwy o gwmpas yr un fewnol, a’i chloddiau mawr yn rhedeg islaw. Erbyn hynny "
        "roedd ffos y gaer fewnol wedi llenwi mor gadarn nes sefyll heb gymorth, a nododd Bersu, wrth weld y cloddiau, fod "
        "rhaid bod y gaer fewnol yn angof pan wnaed yr un allanol.[[cite:ffw-oneil]] Mae ei rhagfur ger y fynedfa ddeheuol "
        "yn cuddio’r olygfa o’r gaer fewnol yn llwyr, yr arwydd cliriaf oll na ddefnyddiwyd y ddwy erioed "
        "gyda’i gilydd.[[cite:ffw-oneil]]",
        "## Yr Amddiffyn Olaf",
        "Yn y cyfnod olaf gwnaed yr amddiffynfeydd yn fwy eto. Pentyrrwyd deunydd newydd ar y rhagfur a thorrwyd y ffos "
        "fawr unwaith eto. Darllenodd O’Neil hyn fel gwaith yn wyneb rhyfel, a rhyfel Rhufain a ddaeth. Yma ar y "
        "ffin cryfhaodd Brythoniaid dyffryn Hafren eu caer unwaith eto yn erbyn y llengoedd, a throdd O’Neil ei hun at "
        "hanes Tacitus am frwydr olaf Caradog yn erbyn Rhufain wrth drafod y gwaith hwn.[[cite:ffw-oneil]]",
        "Yn un o’r ffosydd, ymhlith y cerrig a syrthiodd, gorweddai esgyrn oedolyn llawn dwf, gwraig efallai, blith "
        "draphlith, fel pe baent wedi llithro i lawr gyda’r rhagfur i’r ffos. Barnodd O’Neil eu bod o’r cyfnod cyn i’r "
        "Rhufeiniaid ddod. Fe’u hastudiwyd gan Dr A. J. E. Cave o Goleg Brenhinol y Llawfeddygon, a rhoddodd Iarll Powis "
        "hwy i’r Coleg.[[cite:ffw-oneil]] Nid oedd dim arwydd o gwbl i’r gaer gael ei defnyddio yn oes Rhufain, na sicrwydd "
        "o’i defnyddio wedi i Rufain adael, ar wahân i un cwt a godwyd i gefn y rhagfur olaf, â dau droell gwerthyd i "
        "nyddu gwlân.[[cite:ffw-oneil]]",
        "-> story-caradog.html | Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "## Caer ymhlith Caerau",
        "Mae Ffridd Faldwyn yn un o gadwyn o gadarnleoedd ar hyd Hafren uchaf. Gosododd O’Neil hi wrth ochr y Breiddin, "
        "rhyw ddwsin o filltiroedd i’r gogledd, lle cafodd cloddio cynharach lawr cwt o’r un cyfnod cynnar yn Oes yr "
        "Haearn, ac olrheiniodd yr hen ffordd a fu’n dringo o Rhyd Whiman at y porth.[[cite:ffw-oneil]] Cyfrifodd hefyd y "
        "caerau ar hyd y llwybr y tu hwnt i’r rhyd, ger Aberriw, Castell Caereinion a Meifod, a daeth i’r casgliad bod y "
        "gaer yn sefyll ar brif ffordd adeiladwyr y caerau i’r bryniau, yn gadarnle ac yn farchnad i’r ardal.[[cite:ffw-oneil]]",
        "Dangosodd O’Neil hefyd y gall pob caer ddal mwy nag un gaer ynddi. Ar yr wyneb edrychai Ffridd Faldwyn fel un "
        "gwaith mawr; dan y dywarchen roedd pum cyfnod, pob un wedi’i godi ar adfeilion yr olaf. Dechreuad yn unig oedd ei "
        "adroddiad, meddai, a gobeithiai y byddai’r gwaith yn parhau.[[cite:ffw-oneil]] Ni chloddiwyd llawer o’r gaer "
        "allanol erioed, ac mae’r Comisiwn Brenhinol yn cofnodi olion gwan llwyfannau cytiau y tu mewn iddi hyd "
        "heddiw.[[cite:ffw-coflein]]",
        "-> place-breiddin.html | Y Breiddin, y gaer fawr uwchben Hafren",
        "## Hen Domen a Chastell Trefaldwyn",
        "O’r bryn, mae hanes diweddarach y lle’n gorwedd islaw. Wrth y rhyd saif Hen Domen, y castell pren a gododd Roger o "
        "Montgomery, Iarll cyntaf Amwythig, wedi’r goncwest Normanaidd mewn fforest a ddefnyddiodd tri thegn Seisnig yn "
        "dir hela, ac a enwodd ar ôl ei gartref yn Normandi.[[cite:ffw-cambrian1932,ffw-oneil]] Cipiodd y Cymry ef yn "
        "1095. Yn 1102 rhoddodd Harri I ef i Baldwin de Bollers, y mae’r bryn yn dal i ddwyn ei enw.[[cite:ffw-cambrian1932]]",
        "Yn 1223 dygwyd Harri III ifanc i Drefaldwyn a dangos iddo graig uchel fel y lle i gastell na ellid ei "
        "gipio.[[cite:ffw-oneil]] Daeth y castell carreg a ddechreuodd yno, ar y gefnen nesaf at Ffridd Faldwyn, yn lle Hen "
        "Domen. Fe’i codwyd yn erbyn grym cynyddol Llywelyn ap Iorwerth, Llywelyn Fawr, a ymosododd arno yn 1228 a 1231, a "
        "tharodd ei fab Dafydd arno eto yn 1245.[[cite:ffw-cadw-castle]] Syrthiodd y castell i’r Senedd yn y Rhyfel "
        "Cartref a’i dynnu i lawr yn 1649.[[cite:ffw-cadw-castle]] Mae cloddiau caer y Brythoniaid ar y bryn wrth ei ymyl "
        "yn dal i sefyll.",
        "-> place-hen-domen.html | Hen Domen, castell cyntaf Trefaldwyn",
        "-> place-montgomery-castle.html | Castell Trefaldwyn",
        "## Y Gaer Heddiw",
        "Bryn tawel yw Ffridd Faldwyn heddiw. Porfa agored yw ei ben, mae coed yn gorchuddio ei lethrau serth, ac mae ei "
        "chloddiau’n dal i redeg o gwmpas y copa, yn rhannol dan y coed, gydag olion gwan llwyfannau cytiau y tu "
        "mewn.[[cite:ffw-coflein,ffw-oneil]] O’r bryn mae gwastatir Hafren i gyd yn agored islaw: Rhyd Whiman, Hen Domen "
        "a’r gaer Rufeinig wrth ei hymyl.[[cite:ffw-gardner]]",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "## Pum Mil o Flynyddoedd ar Un Bryn",
        "Ychydig o fryniau yng Nghymru sy’n adrodd stori mor hir mewn un lle. Gadawodd y ffermwyr cyntaf eu potiau a’u "
        "fflintiau ar y graig noeth. Amgylchynodd y Brythoniaid ben y bryn â phalis dwbl, codi rhagfur wedi’i gydblethu â "
        "phren a losgodd nes toddi ei gerrig, ei godi eto â phorth mawr ac ysguboriau y tu ôl iddo, a thaflu caer fwy o "
        "gwmpas yr hen un.[[cite:ffw-oneil,ffw-coflein]] Pan ddaeth Rhufain i’r ffin gwnaethant hi’n gryfach fyth. Yna "
        "cododd y Normaniaid eu cestyll islaw, ymladdodd tywysogion Cymru amdanynt, a chafodd y dref ei henw gan Baldwin, "
        "sef Trefaldwyn.[[cite:ffw-cambrian1932,ffw-cadw-castle]] Uwchben y cyfan saif cloddiau Ffridd Faldwyn o hyd, y gaer a "
        "warchododd ryd Hafren ymhell cyn codi’r castell cyntaf.",
    ],
)
