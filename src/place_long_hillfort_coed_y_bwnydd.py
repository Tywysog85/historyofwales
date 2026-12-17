"""Coed y Bwnydd, near Bettws Newydd, Gwent: the largest hillfort in Monmouthshire, on the southern tip of Clytha Hill
above the Usk, dug in 1969-71 and given to the National Trust. Ten-minute hillfort page, batch 3 (17 December 2026),
writer b. Place id "coed-y-bwnydd", so the page is place-coed-y-bwnydd.html. Same format as
src/place_long_hillfort_mynydd_y_gaer.py.

Sources read 17 Dec 2026 (prefix cyb-): Cadw scheduling record MM075 (Cadw public report id 3358); Coflein (RCAHMW) 306420;
William Coxe, An Historical Tour in Monmouthshire (1801), pp. 134-135 (Internet Archive); Archaeologia Cambrensis via Welsh
Journals, NLW: 1876 (programme), 1970, 1973 and 1981 (lists of Babbidge's reports), 1971 (society notes on the 1970 visit,
pp. 160-162) and 1995 (society notes, p. 274); National Trust pages on the Clytha estate and the Clytha and Coed y Bwnydd
walk; Peter Guest, Britannia 53 (2022); Tacitus, Annals XII (MIT).
Not read: Babbidge's own report (Monmouthshire Antiquary 3, 1977, pp. 159-178); the page uses only what the records above
say of it. House rules (EDITORIAL.md): the Silures are Britons; distances in miles; heights in metres and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/search?query="

CITES["cyb-cadw"] = src(
    "Cadw MM075", "Cadw MM075", "Coed y Bwnydd Camp, scheduled monument MM075",
    "Cadw, scheduling record (designated 24 January 1936)", "Cadw, cofnod cofrestru (dynodwyd 24 Ionawr 1936)",
    "A multivallate hillfort of the Iron Age (about 800 BC to AD 74), on a wooded hilltop with views in all directions; roughly "
    "oval, 230 m north to south by 180 m east to west, with an entrance on the north-east; north of the entrance three banks "
    "with wide flattish ditches, the outer 2 m, the middle 3 m and the inner 1.8 m high; on the north-west the ground drops "
    "steeply and the defences become two scarps, 2–3 m and 5 m high; on the south a third bank, 1.5 m inside and 2.5 m outside; "
    "on the east and south-east the defences are greatest, the largest bank 1.5 m high inside and 3.5 m outside, with a further "
    "outer bank, separated by wide U-shaped ditches; excavations of 1969–71 showed the defences built in at least two phases, "
    "the outer bank added later, and found evidence for four roundhouses inside.",
    "Bryngaer amlgloddiog o Oes yr Haearn (tua 800 CC i 74 OC), ar gopa coediog â golygfeydd i bob cyfeiriad; hirgrwn yn "
    "fras, 230 m o’r gogledd i’r de wrth 180 m o’r dwyrain i’r gorllewin, â mynedfa ar y gogledd-ddwyrain; i’r gogledd o’r "
    "fynedfa tri chlawdd â ffosydd llydan gwastad, yr allanol 2 m, y canol 3 m a’r mewnol 1.8 m o uchder; ar y gogledd-orllewin "
    "mae’r tir yn disgyn yn serth a’r amddiffynfeydd yn ddau lethr, 2–3 m a 5 m o uchder; ar y de trydydd clawdd, 1.5 m y tu "
    "mewn a 2.5 m y tu allan; ar y dwyrain a’r de-ddwyrain mae’r amddiffynfeydd ar eu mwyaf, y clawdd mwyaf 1.5 m o uchder y tu "
    "mewn a 3.5 m y tu allan, â chlawdd allanol arall, wedi’u gwahanu gan ffosydd llydan siâp U; dangosodd cloddio 1969–71 i’r "
    "amddiffynfeydd gael eu codi mewn o leiaf dau gyfnod, y clawdd allanol wedi’i ychwanegu’n ddiweddarach, a chafwyd tystiolaeth "
    "o bedwar tŷ crwn y tu mewn.",
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=3358")

CITES["cyb-coflein"] = src(
    "Coflein 306420", "Coflein 306420", "Coed-y-Bwnyff, Enclosure; Coed y Bwnydd Camp (NPRN 306420)",
    "RCAHMW, J. Wiles, 11 September 2002, from Babbidge 1977 (Monmouthshire Antiquary 3, pp. 159–78)",
    "CBHC, J. Wiles, 11 Medi 2002, o Babbidge 1977 (Monmouthshire Antiquary 3, tt. 159–78)",
    "An oval enclosure, about 170 m by 114 m, on the southern tip of Clytha Hill; multivallate except on the north-west, where "
    "there are severe natural slopes; the entrance faces an open ridge to the north-east; excavation in 1969–71 uncovered a "
    "medieval longhouse along with much evidence of Iron Age occupation.",
    "Lloc hirgrwn, tua 170 m wrth 114 m, ar ben deheuol Bryn Clytha; amlgloddiog ac eithrio ar y gogledd-orllewin, lle mae "
    "llethrau naturiol serth; mae’r fynedfa’n wynebu crib agored i’r gogledd-ddwyrain; datgelodd cloddio 1969–71 dŷ hir "
    "canoloesol ynghyd â llawer o dystiolaeth o breswylio yn Oes yr Haearn.",
    url="https://coflein.gov.uk/en/site/306420")

CITES["cyb-coxe"] = src(
    "Coxe, 1801", "Coxe, 1801", "An Historical Tour in Monmouthshire",
    "William Coxe (London, 1801), pp. 134–135; Internet Archive", "William Coxe (Llundain, 1801), tt. 134–135; Internet Archive",
    "Near Usk are three ancient encampments, Craeg y Gaercyd, Campwood and Coed y Bunedd; ‘The encampment of Coed y Bunedd is "
    "formed on the summit of a commanding eminence, at the extremity of the Clytha hills, about four miles from Usk’; ‘a small "
    "camp of 480 yards in circumference within the ramparts, but of considerable strength’; the western and northern sides, "
    "being precipitous, have a single entrenchment, ‘the other sides are fortified with triple ditches and ramparts’; ‘The "
    "entrance is covered by a tumulus, which rendered the access extremely difficult, and appears to have been fortified at "
    "each extremity with towers, of which the foundations still remain. It was originally strengthened with walls, and many of "
    "the stones lie scattered on the sides and tops of the ramparts’; the inner area ‘nearly resembles the shape of a D’; the "
    "western side overhangs the Usk and commands a view of the north of the county; a tuft of trees just beyond its northern "
    "end; ‘most admirably calculated for an exploratory camp’, connected by roads with Campwood (oval, a single ditch, two miles "
    "from Usk) and, over a ford of the Usk near Kemeys Commander, with Craeg y Gaercyd; straight roads with vestiges of paved "
    "causeways diverge from it, which favour a conjecture that the Romans once occupied it; ‘The character is British’. Coxe "
    "passed some agreeable days at Clytha House, the seat of William Jones.",
    "Ger Brynbuga mae tri hen wersyll, Craeg y Gaercyd, Campwood a Choed y Bunedd; mae gwersyll Coed y Bunedd ar gopa bryncyn "
    "tra-arglwyddiaethol, ar ben eithaf bryniau Clytha, tua phedair milltir o Frynbuga; gwersyll bach 480 llath o gylchedd y tu "
    "mewn i’r rhagfuriau, ond o gryfder mawr; mae gan yr ochrau gorllewinol a gogleddol, gan eu bod yn serth, un ffos, ac mae’r "
    "ochrau eraill wedi’u cryfhau â ffosydd a rhagfuriau triphlyg; mae’r fynedfa wedi’i chuddio gan dwmpath, a wnâi fynd i mewn "
    "yn anodd iawn, ac ymddengys iddi gael tyrau ar bob pen, y mae eu sylfeini’n aros; fe’i cryfhawyd yn wreiddiol â muriau, a "
    "gorwedd llawer o’r cerrig ar ochrau a phennau’r rhagfuriau; mae’r tu mewn bron ar siâp D; mae’r ochr orllewinol yn crogi "
    "dros Wysg; twffyn o goed y tu hwnt i’w phen gogleddol; yn gymwys iawn yn wylfa, wedi’i chysylltu gan ffyrdd â Campwood ac, dros ryd ar Wysg ger Cemais Comawndwr, â Chraeg y Gaercyd; ffyrdd syth ag olion sarnau palmantog yn ymwahanu ohoni; ‘The character is British’. Treuliodd Coxe ddyddiau dymunol yn Nhŷ Clytha gyda William Jones.",
    url="https://archive.org/details/historicaltourin00coxe")

CITES["cyb-cambrians"] = src(
    "Arch. Camb. 1876, 1971, 1995", "Arch. Camb. 1876, 1971, 1995",
    "Visits of the Cambrian Archaeological Association to Coed y Bwnydd",
    "Archaeologia Cambrensis 4th series no. 27 (1876), p. 100; vol. 120 (1971), pp. 160–162; vol. 144 (1995), p. 274; Welsh Journals, NLW",
    "Archaeologia Cambrensis 4edd gyfres rhif 27 (1876), t. 100; cyf. 120 (1971), tt. 160–162; cyf. 144 (1995), t. 274; Cylchgronau Cymru, LlGC",
    "1876: the programme of the Abergavenny meeting included ‘Coed y Bwnydd.—Camp.—Bettws Newydd Church, rood-loft.—Usk "
    "(Burrium)’. 1971 (visit of 1970): ‘Coed-y-bwnydd Hillfort (SO 3606) where excavations were in progress directed by Mr. A. V. "
    "Babbidge who conducted the visit. The four impressive ramparts with ditches enclose 6.5 acres, with an entrance in the "
    "north-east defended by a transverse barring mound’; the Association thanked the National Trust for Clytha House and "
    "Coed-y-bwnydd hillfort. 1995: Alan Probert spoke at ‘this fine multivallate fort, built on a spur of a small plateau. The "
    "defences are strongest at the entrance and along the eastern side, consisting of four banks and three ditches’, with "
    "scarping on the western side; the crescentic earthwork noted by Coxe is still visible north-east of the entrance; "
    "‘Excavation by A.V Babbidge in 1969-71 produced evidence of timbering in the inner rampart and several round houses, with "
    "radiocarbon dating close to 400 cal. BC. No Iron Age artefacts were found.’",
    "1876: roedd rhaglen cyfarfod y Fenni yn cynnwys Coed y Bwnydd, y gwersyll, eglwys Betws Newydd a’i chroglofft, a Brynbuga "
    "(Burrium). 1971 (ymweliad 1970): Bryngaer Coed y Bwnydd, lle roedd cloddio ar y gweill dan gyfarwyddyd Mr A. V. Babbidge, a "
    "dywysodd yr ymweliad; mae’r pedwar rhagfur trawiadol a’u ffosydd yn amgáu 6.5 erw, â mynedfa ar y gogledd-ddwyrain wedi’i "
    "hamddiffyn gan dwmpath croes; diolchodd y Gymdeithas i’r Ymddiriedolaeth Genedlaethol am Dŷ Clytha a bryngaer Coed y "
    "Bwnydd. 1995: siaradodd Alan Probert yn y gaer amlgloddiog gain hon, a godwyd ar sbardun llwyfandir bach; mae’r "
    "amddiffynfeydd gryfaf wrth y fynedfa ac ar hyd yr ochr ddwyreiniol, yn bedwar clawdd a thair ffos, â llethrau wedi’u "
    "naddu ar yr ochr orllewinol; mae’r gwaith cilgant a nododd Coxe i’w weld o hyd i’r gogledd-ddwyrain o’r fynedfa; cafodd "
    "cloddio A. V. Babbidge yn 1969–71 dystiolaeth o bren yn y rhagfur mewnol a sawl tŷ crwn, â dyddiad radiocarbon yn agos at "
    "400 CC; ni chafwyd unrhyw arteffactau o Oes yr Haearn.",
    url=_WJ + "Bwnydd")

CITES["cyb-reports"] = src(
    "Arch. Camb. 1970, 1973, 1981", "Arch. Camb. 1970, 1973, 1981", "Periodical literature in Wales, 1969, 1972 and 1980",
    "Archaeologia Cambrensis vol. 119 (1970), p. 194; vol. 122 (1973), p. 243; vol. 130 (1981), p. 159; Welsh Journals, NLW",
    "Archaeologia Cambrensis cyf. 119 (1970), t. 194; cyf. 122 (1973), t. 243; cyf. 130 (1981), t. 159; Cylchgronau Cymru, LlGC",
    "Lists of Adrian Babbidge’s reports in The Monmouthshire Antiquary: ‘Excavations at Coed-y-bwnydd, an interim report’ "
    "(1969 list); ‘Excavations at Coed-y-bwnydd, Bettws Newydd, 1970 season’ (1972 list); and ‘Reconnaissance excavations at "
    "Coed y Bwnydd, Bettws Newydd, 1969–1971’, vol. III parts 3 and 4, 1977 (1980 list).",
    "Rhestrau o adroddiadau Adrian Babbidge yn The Monmouthshire Antiquary: adroddiad interim ar gloddio Coed y Bwnydd (rhestr "
    "1969); cloddio Coed y Bwnydd, Betws Newydd, tymor 1970 (rhestr 1972); a ‘Reconnaissance excavations at Coed y Bwnydd, "
    "Bettws Newydd, 1969–1971’, cyf. III rhannau 3 a 4, 1977 (rhestr 1980).",
    url=_WJ + "Coed-y-bwnydd")

CITES["cyb-nt"] = src(
    "National Trust: Clytha", "Yr Ymddiriedolaeth Genedlaethol: Clytha", "Visiting the Clytha Estate; Clytha and Coed y Bwnydd walk",
    "National Trust (owner of the site)", "Yr Ymddiriedolaeth Genedlaethol (perchennog y safle)",
    "Coed y Bwnydd is ‘the largest and possibly best-preserved Iron Age hillfort in Monmouthshire’, with a history of human "
    "involvement stretching back more than 2,000 years; on a wooded promontory 196 m above sea level overlooking Bettws "
    "Newydd; a trivallate fort whose well-preserved ramparts enclose a circular wooded centre; a Scheduled Ancient Monument; "
    "given to the Trust by Captain Geoffrey Crawshaw in memory of his friend Sergeant Arthur Owen, who died in a flying "
    "accident in the Second World War; bluebells, red campion and orchids in spring; nearby Clytha Castle, built in the 1790s "
    "by William Jones of Clytha House ‘relieving a mind afflicted by the loss of a most excellent wife’, Elizabeth, designed by "
    "John Davenport; Clytha House rebuilt in the Greek style in the 1830s by Edward Haycock; the walled garden of the 1780s and a lodge of about 1840; views of the Sugar Loaf and "
    "Skirrid.",
    "Coed y Bwnydd yw’r fryngaer Oes yr Haearn fwyaf ac efallai’r orau ei chadw yn Sir Fynwy, â hanes o waith dyn yn ymestyn "
    "dros 2,000 o flynyddoedd yn ôl; ar bentir coediog 196 m uwch y môr uwchben Betws Newydd; caer driphlyg y mae ei rhagfuriau "
    "da eu cadw yn amgáu canol crwn coediog; Heneb Gofrestredig; rhoddwyd i’r Ymddiriedolaeth gan y Capten Geoffrey Crawshaw er "
    "cof am ei gyfaill y Rhingyll Arthur Owen, a fu farw mewn damwain hedfan yn yr Ail Ryfel Byd; clychau’r gog, blodau neidr "
    "a thegeirianau yn y gwanwyn; gerllaw mae Castell Clytha, a godwyd yn y 1790au gan William Jones o Dŷ Clytha i leddfu meddwl "
    "a gystuddiwyd gan golli gwraig ragorol, Elizabeth, i gynllun John Davenport; ailgodwyd Tŷ Clytha yn null Groeg yn y "
    "1830au gan Edward Haycock; golygfeydd o’r Pen-y-fâl a’r Ysgyryd.",
    url="https://www.nationaltrust.org.uk/visit/wales/sugar-loaf-skirrid-and-usk-valley/visiting-the-clytha-estate")

CITES["cyb-guest"] = src(
    "Britannia, 2022", "Britannia, 2022", "The Forum-Basilica at Caerwent (Venta Silurum): A History of the Roman Silures",
    "Peter Guest, Britannia 53 (2022), pp. 227–267", "Peter Guest, Britannia 53 (2022), tt. 227–267",
    "The Silures, the people of south-east Wales, first met the Roman army as early as 47 or 48 in its pursuit of Caratacus, and "
    "‘resisted repeated efforts to subdue them’; Roman soldiers were stationed for up to 20 years before 73 or 74 in forts at "
    "Cardiff, Abergavenny, Pen-y-Gaer and Cefn-Brynich, with a legionary base at Usk; Frontinus ended the war by 77; the "
    "fortress at Caerleon is most often dated to 74 or 75; the hillfort at Llanmelin, inhabited in the second half of the first "
    "century, has been suggested as a tribal centre, but several other hillforts in south Wales are similar in size, form and "
    "date; the Silures later became a self-governing civitas with its forum at Caerwent.",
    "Daeth y Silwriaid, pobl de-ddwyrain Cymru, ar draws y fyddin Rufeinig mor gynnar â 47 neu 48 wrth iddi ymlid Caradog, a "
    "gwrthsefyll ymdrechion mynych i’w darostwng; bu milwyr Rhufeinig wedi’u lleoli am hyd at 20 mlynedd cyn 73 neu 74 mewn "
    "caerau yng Nghaerdydd, y Fenni, Pen-y-Gaer a Chefn Brynich, â chaer llengol ym Mrynbuga; daeth Frontinus â’r rhyfel i ben "
    "erbyn 77; rhoddir 74 neu 75 amlaf yn ddyddiad caer Caerllion; awgrymwyd bryngaer Llanmelin, a breswylid yn ail hanner y "
    "ganrif gyntaf, yn ganolfan llwyth, ond mae sawl bryngaer arall yn ne Cymru o faint, ffurf a dyddiad tebyg; daeth y "
    "Silwriaid yn ddiweddarach yn civitas hunanlywodraethol â’i fforwm yng Nghaer-went.",
    url="https://doi.org/10.1017/S0068113X21000489")

CITES["cyb-tacitus"] = src(
    "Tacitus, Annals XII", "Tacitus, Annales XII", "The Annals, book XII, chapters 32–40",
    "Tacitus, about AD 116; translated by A. J. Church and W. J. Brodribb; Internet Classics Archive, MIT",
    "Tacitus, tua 116 OC; cyfieithiad A. J. Church a W. J. Brodribb; Internet Classics Archive, MIT",
    "‘On the Silures neither terror nor mercy had the least effect; they persisted in war and could be quelled only by legions "
    "encamped in their country’; ‘conspicuous above all in stubborn resistance were the Silures’; ‘they cut off two of our "
    "auxiliary cohorts’; ‘the legion under the command of Manlius Valens had meanwhile been defeated … This loss too had been "
    "inflicted on us by the Silures’.",
    "Ni chafodd na dychryn na thrugaredd unrhyw effaith ar y Silwriaid; daliasant ati i ryfela ac ni ellid eu tawelu ond gan "
    "lengoedd yn gwersylla yn eu gwlad; y Silwriaid oedd amlycaf eu gwrthsafiad ystyfnig; torasant ymaith ddwy garfan "
    "gynorthwyol; trechwyd y lleng dan Manlius Valens, a’r Silwriaid hefyd a achosodd y golled honno.",
    url="https://classics.mit.edu/Tacitus/annals.8.xii.html")

LONG["coed-y-bwnydd"] = dict(
    en=[
        "Coed y Bwnydd crowns the southern tip of Clytha Hill above the Usk, between Abergavenny and Raglan. Under its trees "
        "lies the largest hillfort in Monmouthshire, and one of the best kept: ring upon ring of banks and ditches around a "
        "round wooded top, with its gate on the north-east.[[cite:cyb-nt,cyb-cadw]] It was a home of the Silures, the Britons "
        "of Gwent, and it is one of the few forts in their country where the spade has been put in. Between 1969 and 1971 a "
        "dig found the timbers of its rampart, the round houses of its people, and a date close to 400 BC.[[cite:cyb-cambrians]] "
        "Today it belongs to the National Trust, and every spring its ramparts are blue with bluebells.[[cite:cyb-nt]]",
        "|| Where | The southern tip of Clytha Hill, above Bettws Newydd and the Usk, Gwent (Monmouthshire)[[cite:cyb-coflein,cyb-nt]]",
        "|| Height | About 196 metres (about 640 feet) above the sea[[cite:cyb-nt]]",
        "|| The fort | Oval, about 755 by 590 feet over all its banks; about 6½ acres inside the ramparts[[cite:cyb-cadw,cyb-cambrians]]",
        "|| Dug | 1969 to 1971, by Adrian Babbidge; radiocarbon date close to 400 BC[[cite:cyb-cambrians,cyb-reports]]",
        "|| Its people | The Silures, the Britons of south-east Wales[[cite:cyb-guest]]",
        "|| Today | National Trust; a scheduled monument since 24 January 1936[[cite:cyb-nt,cyb-cadw]]",
        "## Where Is Coed y Bwnydd?",
        "The Usk runs south from Abergavenny through a broad green vale towards Usk town, and on its east bank the ground rises "
        "into the long ridge of Clytha Hill. At the southern end of that ridge, on a wooded promontory about 196 metres, some "
        "640 feet, above the sea, stands the fort, looking down on the village of Bettws Newydd.[[cite:cyb-nt]] On the "
        "north-west the hill falls away in steep natural slopes; on the north-east a level ridge runs back towards the rest "
        "of the hill, and that is where the gate was set.[[cite:cyb-coflein]]",
        "It is a place of wide views. William Coxe, who toured Monmouthshire at the end of the eighteenth century, wrote that "
        "its western side overhangs the winding Usk and commands a beautiful view of the north of the county. From the hill "
        "the Sugar Loaf and the Skirrid stand up at the end of the Black Mountains.[[cite:cyb-coxe,cyb-nt]]",
        "## Coxe’s Camp on the Clytha Hills",
        "Coxe wrote a full account of the fort in his Historical Tour in Monmouthshire, published in 1801. "
        "He listed three ancient camps near Usk, and the third was Coed y Bunedd, as he spelt it, on the summit of a commanding "
        "eminence at the end of the Clytha hills, about four miles from Usk. It was, he wrote, a small camp of 480 yards round "
        "inside the ramparts, but of considerable strength.[[cite:cyb-coxe]]",
        "Coxe saw details that are hard to see now. The western and northern sides, being steep, had a single line of "
        "entrenchment, and the other sides were fortified with triple ditches and ramparts. The entrance, he wrote, was "
        "covered by a mound which made the way in extremely difficult, and seemed to have been fortified at each end with "
        "towers whose foundations still remained. The fort had once been strengthened with walls, and many of their stones "
        "lay scattered on the sides and tops of the ramparts. The inner area, bare of trees in his day, was shaped nearly like "
        "a letter D. He gave his judgement plainly: the character is British.[[cite:cyb-coxe]]",
        "Coxe saw the fort as one of a group. Just beyond its northern end stood a tuft of trees that could be seen from all the "
        "country below, and he judged the place admirably fitted to be a look-out. It was linked, he wrote, by roads on one side "
        "with the camp in Campwood, an oval of a single ditch two miles from Usk, and on the other, over a ford of the Usk near "
        "Kemeys Commander, with Craeg y Gaercyd on the cliff above the river. Straight roads with traces of paved causeways ran "
        "out from it in all directions, and these made him wonder whether the Romans had once used it too; but the fort itself, "
        "he held, was the work of the Britons.[[cite:cyb-coxe]]",
        "## Ring Upon Ring",
        "Cadw’s scheduling record describes the fort as it stands today. It is roughly oval, about 230 metres from north to "
        "south and 180 metres from east to west over all its defences, some 755 by 590 feet, with its entrance on the "
        "north-east.[[cite:cyb-cadw]] The Royal Commission measures the enclosure itself at about 170 by 114 metres, about 560 "
        "by 375 feet.[[cite:cyb-coflein]] When the Cambrian Archaeological Association visited in 1970, while the dig was going "
        "on, they were told that its four impressive ramparts with their ditches enclose 6½ acres.[[cite:cyb-cambrians]]",
        "The banks change their shape all the way round, fitted to the ground. North of the entrance there are three banks "
        "with wide, flattish ditches between them, the outer about 6½ feet high, the middle about 10 feet and the inner about "
        "6 feet. Along the north-west, where the hill drops steeply, the defences become two great scarps, the upper 6½ to "
        "10 feet high and the lower about 16 feet. On the south a third bank rises between them, about 8 feet high on its "
        "outer face.[[cite:cyb-cadw]]",
        "On the east and south-east, facing the open ridge, the defences reach their greatest height. Outside the inner scarp "
        "is one bank, then the largest bank of all, about 11½ feet high on its outer face, and a further outer bank beyond it, "
        "the whole separated by wide U-shaped ditches that run round to the entrance.[[cite:cyb-cadw]] Alan Probert, speaking "
        "to the Cambrian Archaeological Association on the hill in a visit recorded in 1995, put it simply: the defences are strongest at the "
        "entrance and along the eastern side, where there are four banks and three ditches.[[cite:cyb-cambrians]]",
        "## The Gate and the Barring Mound",
        "The entrance faces the open ridge on the north-east, the one side from which an enemy could walk up on level "
        "ground.[[cite:cyb-coflein]] The builders guarded it with care. The account of the 1970 visit describes the entrance "
        "as defended by a transverse barring mound, a bank thrown across the approach so that no one could come straight at "
        "the gate.[[cite:cyb-cambrians]] That is the mound that Coxe saw covering the entrance in 1801, with what he took for "
        "the foundations of towers at its ends.[[cite:cyb-coxe]] In the field north-east of the entrance there is also a "
        "crescent-shaped earthwork that Coxe noted, still visible in 1995 despite heavy ploughing.[[cite:cyb-cambrians]]",
        "## The Dig of 1969 to 1971",
        "Between 1969 and 1971 Adrian Babbidge led excavations at Coed y Bwnydd to learn how the defences were built and to "
        "find what lay inside.[[cite:cyb-cadw,cyb-reports]] He published his work in The Monmouthshire Antiquary, first as an interim "
        "report, then a note on the season of 1970, and finally as Reconnaissance Excavations at Coed y Bwnydd, Bettws "
        "Newydd, 1969–1971, in 1977.[[cite:cyb-reports]] When the Cambrian Archaeological Association came in 1970, the "
        "excavations were in progress and Babbidge himself led the visit.[[cite:cyb-cambrians]]",
        "The trenches cut across the defences on the south-east showed that the rampart had been built in at least two "
        "phases, and that the outer bank was added later.[[cite:cyb-cadw]] So Coed y Bwnydd grew over time: a fort first "
        "raised, then made stronger by a people who stayed long enough to rebuild it.",
        "The dig also found evidence of timbering in the inner rampart.[[cite:cyb-cambrians]] The great bank was not simply "
        "a heap of earth: timber was built into it, to hold it firm. "
        "Coxe’s scattered stones show that stone walling played its part too.[[cite:cyb-coxe]]",
        "## The Houses of the Silures",
        "Inside the ramparts the trenches found the round houses of the people who lived there. Cadw’s record counts evidence "
        "for four roundhouses uncovered in the trenches; the account of 1995 speaks of several round houses; and the Royal "
        "Commission records much evidence of Iron Age occupation.[[cite:cyb-cadw,cyb-cambrians,cyb-coflein]] This was a "
        "settled home, not a place to run to only in time of war.",
        "The dig gave Coed y Bwnydd a date. Radiocarbon dating placed it close to 400 BC, in the heart of the Iron Age.[[cite:cyb-cambrians]] "
        "That is more than four hundred years before the first Roman soldier came up the Usk.",
        "One fact from the dig stands out. No Iron Age artefacts were found: no pots, no tools, no ornaments of the people "
        "who built the fort.[[cite:cyb-cambrians]] The Silures of Gwent left few things in the ground for archaeologists "
        "anywhere, and Peter Guest has written that the evidence for life just before the Romans in south Wales is sparse, "
        "with little that can be dated on its own.[[cite:cyb-guest]] At Coed y Bwnydd their story is written instead in the "
        "earth and timber of their ramparts and the rings of their house floors.",
        "## A Longhouse of the Middle Ages",
        "The hill did not empty when the Iron Age ended. The dig also uncovered a medieval longhouse inside the fort, a long "
        "farmhouse of the Middle Ages built within the old ramparts.[[cite:cyb-coflein]] Families of the Cymry farmed on "
        "Clytha Hill a thousand years and more after the Silures, and used the shelter of the banks their forebears had "
        "raised.",
        "## The Silures and Rome",
        "The people of Coed y Bwnydd were the Silures, the Britons of south-east Wales. They first met the Roman army as early "
        "as AD 47 or 48, when it came in pursuit of Caradog, and they resisted every effort to subdue them.[[cite:cyb-guest]] "
        "Tacitus wrote that on the Silures neither terror nor mercy had the least effect, and that they could be quelled only "
        "by legions camped in their own country. They cut off two auxiliary cohorts, and they defeated a whole legion under "
        "Manlius Valens.[[cite:cyb-tacitus]]",
        "Rome’s answer came close to Clytha Hill. A legion was based at Usk, only a few miles down the river from the fort, "
        "and other forts were set at Abergavenny, a few miles up the valley, and further up the Usk at Pen-y-Gaer and "
        "Cefn-Brynich.[[cite:cyb-guest]] When the Cambrians came in 1876, their day took them from Coed y Bwnydd camp to Usk, "
        "which they called by its Roman name, Burrium.[[cite:cyb-cambrians]] The war ended only under the governor Frontinus, "
        "by about AD 77, and the new legionary fortress at Caerleon, lower down the Usk, was built about AD 74 or 75.[[cite:cyb-guest]] "
        "The Silures became in time a self-governing people with their own council and forum at Caerwent.[[cite:cyb-guest]]",
        "Coed y Bwnydd is one of many forts of the Silures. Guest notes that Llanmelin, near Caerwent, has often been called "
        "their tribal centre, but that several other hillforts in south Wales are much like it in size, form and date.[[cite:cyb-guest]] "
        "Coed y Bwnydd, the largest fort in Monmouthshire, stands among the greatest of them.[[cite:cyb-nt]]",
        "## Clytha and the National Trust",
        "The fort lies close to the Clytha estate, an eighteenth-century landscaped park now in the care of the National Trust. "
        "In the 1790s William Jones of Clytha House built Clytha Castle, a mock castle of towers and battlements, after the "
        "death of his wife Elizabeth, for the purpose, in the words the National Trust records, of relieving a mind afflicted by the loss of a "
        "most excellent wife. It is counted one of the outstanding follies of Wales.[[cite:cyb-nt]] Coxe spent some agreeable days "
        "at Clytha House as the guest of William Jones while he made his tour.[[cite:cyb-coxe]]",
        "Clytha House itself was rebuilt in the Greek style in the 1830s by the architect Edward Haycock, and the walled garden of "
        "the 1780s and the lodge of about 1840 belong to the same long improving age.[[cite:cyb-nt]] Fort, folly and mansion stand within a short walk of one "
        "another, three ages of the Usk vale side by side.",
        "Coed y Bwnydd itself was given to the National Trust by Captain Geoffrey Crawshaw in memory of his friend Sergeant "
        "Arthur Owen, who died in a flying accident in the Second World War.[[cite:cyb-nt]] So the fort of the Silures is also "
        "a memorial to a young man of the twentieth century, and it was already scheduled as an ancient monument, protected by "
        "law, from 24 January 1936.[[cite:cyb-cadw]] The National Trust welcomed the Cambrian Archaeological Association there "
        "in 1970.[[cite:cyb-cambrians]]",
        "Today a path runs right around the fort, and in spring its ramparts carry a carpet of bluebells, red campion and "
        "orchids.[[cite:cyb-nt]] The trees that now cover the banks were not there in Coxe’s day, when the inner area was "
        "without a single tree, but they have kept the earthworks safe from the plough.[[cite:cyb-coxe,cyb-nt]]",
        "## What Is Still to Learn",
        "Babbidge’s trenches were, in his own word, reconnaissance: a first look.[[cite:cyb-reports]] Most of the interior has "
        "never been dug, and Cadw counts the fort as well preserved and of great archaeological potential, with a strong "
        "probability that more evidence lies there for its dating, its building and its daily life.[[cite:cyb-cadw]] The "
        "barring mound at the gate, the towers that Coxe saw, and the houses beyond the four already found all wait for their "
        "turn.",
        "## The Fort Under the Bluebells",
        "Coed y Bwnydd is the greatest fort of the Silures in the Usk vale of Gwent: about 6½ acres inside four ramparts, "
        "strongest where the open ridge comes up to its gate, with timber laced into its inner bank and a barring mound thrown "
        "across its approach. Its people were living there close to 400 BC, and they rebuilt and strengthened their home over "
        "the generations. Their descendants stood against Rome while a legion lay a few miles down the river, and long after "
        "them the Cymry farmed inside the old banks. Given in memory of a young airman and cared for by the National Trust, the "
        "fort still keeps its rings under the trees of Clytha Hill, blue with bluebells every spring, more than two thousand "
        "years after the Silures raised them.",
        "-> story-hillforts.html | The hill forts of Wales",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "-> place-llanmelin.html | Llanmelin hillfort",
        "-> place-caerwent.html | Caerwent, the town of the Silures",
        "-> place-usk-castle.html | Usk Castle",
        "-> place-abergavenny-castle.html | Abergavenny Castle",
    ],
    cy=[
        "Mae Coed y Bwnydd yn coroni pen deheuol Bryn Clytha uwchben Wysg, rhwng y Fenni a Rhaglan. O dan ei goed gorwedd "
        "bryngaer fwyaf Sir Fynwy, ac un o’r rhai gorau eu cadw: cylch ar gylch o gloddiau a ffosydd o gwmpas pen crwn coediog, "
        "a’i phorth ar y gogledd-ddwyrain.[[cite:cyb-nt,cyb-cadw]] Cartref i’r Silwriaid oedd hi, Brythoniaid Gwent, ac mae’n "
        "un o’r ychydig gaerau yn eu gwlad lle rhoddwyd rhaw yn y ddaear. Rhwng 1969 a 1971 cafodd cloddio bren ei rhagfur, "
        "tai crwn ei phobl, a dyddiad yn agos at 400 CC.[[cite:cyb-cambrians]] Heddiw mae’n eiddo i’r Ymddiriedolaeth "
        "Genedlaethol, a phob gwanwyn mae ei rhagfuriau’n las gan glychau’r gog.[[cite:cyb-nt]]",
        "|| Ble | Pen deheuol Bryn Clytha, uwchben Betws Newydd ac Wysg, Gwent (Sir Fynwy)[[cite:cyb-coflein,cyb-nt]]",
        "|| Uchder | Tua 196 metr (tua 640 troedfedd) uwch y môr[[cite:cyb-nt]]",
        "|| Y gaer | Hirgrwn, tua 755 wrth 590 troedfedd dros ei holl gloddiau; tua 6½ erw y tu mewn i’r rhagfuriau[[cite:cyb-cadw,cyb-cambrians]]",
        "|| Cloddio | 1969 i 1971, gan Adrian Babbidge; dyddiad radiocarbon yn agos at 400 CC[[cite:cyb-cambrians,cyb-reports]]",
        "|| Ei phobl | Y Silwriaid, Brythoniaid de-ddwyrain Cymru[[cite:cyb-guest]]",
        "|| Heddiw | Yr Ymddiriedolaeth Genedlaethol; heneb gofrestredig ers 24 Ionawr 1936[[cite:cyb-nt,cyb-cadw]]",
        "## Ble Mae Coed y Bwnydd?",
        "Mae Wysg yn llifo tua’r de o’r Fenni drwy ddyffryn llydan gwyrdd tua thref Brynbuga, ac ar ei glan ddwyreiniol mae’r tir "
        "yn codi’n grib hir Bryn Clytha. Ar ben deheuol y grib honno, ar bentir coediog tua 196 metr, rhyw 640 troedfedd, uwch y "
        "môr, saif y gaer, yn edrych i lawr ar bentref Betws Newydd.[[cite:cyb-nt]] Ar y gogledd-orllewin mae’r bryn yn disgyn "
        "mewn llethrau naturiol serth; ar y gogledd-ddwyrain mae crib wastad yn rhedeg yn ôl tuag at weddill y bryn, a dyna lle "
        "gosodwyd y porth.[[cite:cyb-coflein]]",
        "Mae’n lle o olygfeydd llydan. Ysgrifennodd William Coxe, a deithiodd Sir Fynwy ddiwedd y ddeunawfed ganrif, fod ei "
        "hochr orllewinol yn crogi dros Wysg droellog ac yn rhoi golygfa hardd o ogledd y sir. O’r bryn mae’r Pen-y-fâl a’r "
        "Ysgyryd yn codi ym mhen draw’r Mynyddoedd Duon.[[cite:cyb-coxe,cyb-nt]]",
        "## Gwersyll Coxe ar Fryniau Clytha",
        "Ysgrifennodd Coxe hanes llawn o’r gaer yn ei Historical Tour in Monmouthshire, a gyhoeddwyd yn 1801. Rhestrodd "
        "dri hen wersyll ger Brynbuga, a’r trydydd oedd Coed y Bunedd, fel y sillafodd ef, ar gopa bryncyn tra-arglwyddiaethol ym "
        "mhen draw bryniau Clytha, tua phedair milltir o Frynbuga. Gwersyll bach oedd, meddai, 480 llath o gwmpas y tu mewn i’r "
        "rhagfuriau, ond o gryfder mawr.[[cite:cyb-coxe]]",
        "Gwelodd Coxe fanylion sy’n anodd eu gweld heddiw. Roedd gan yr ochrau gorllewinol a gogleddol, gan eu bod yn serth, un "
        "llinell o ffos, a chryfhawyd yr ochrau eraill â ffosydd a rhagfuriau triphlyg. Roedd y fynedfa, meddai, wedi’i chuddio "
        "gan dwmpath a wnâi fynd i mewn yn anodd iawn, ac ymddangosai iddi gael tyrau ar bob pen, y mae eu sylfeini’n aros. "
        "Cryfhawyd y gaer unwaith â muriau, a gorweddai llawer o’u cerrig ar ochrau a phennau’r rhagfuriau. Roedd y tu mewn, heb "
        "goed yn ei ddydd ef, bron ar siâp y llythyren D. Rhoddodd ei farn yn blaen: Brythonig yw ei chymeriad.[[cite:cyb-coxe]]",
        "Gwelai Coxe y gaer yn un o grŵp. Ychydig y tu hwnt i’w phen gogleddol safai twffyn o goed y gellid ei weld o’r holl wlad "
        "islaw, a barnodd fod y lle yn gymwys iawn yn wylfa. Roedd wedi’i chysylltu, meddai, gan ffyrdd ar un ochr â’r gwersyll yn "
        "Campwood, hirgrwn ag un ffos ddwy filltir o Frynbuga, ac ar y llall, dros ryd ar Wysg ger Cemais Comawndwr, â Chraeg y "
        "Gaercyd ar y clogwyn uwchben yr afon. Rhedai ffyrdd syth ag olion sarnau palmantog allan ohoni i bob cyfeiriad, a "
        "gwnaeth y rhain iddo feddwl tybed a fu’r Rhufeiniaid yn ei defnyddio hefyd; ond gwaith y Brythoniaid oedd y gaer ei hun, "
        "yn ei farn ef.[[cite:cyb-coxe]]",
        "## Cylch ar Gylch",
        "Mae cofnod cofrestru Cadw yn disgrifio’r gaer fel y saif heddiw. Mae’n hirgrwn yn fras, tua 230 metr o’r gogledd i’r de "
        "a 180 metr o’r dwyrain i’r gorllewin dros ei holl amddiffynfeydd, rhyw 755 wrth 590 troedfedd, a’i mynedfa ar y "
        "gogledd-ddwyrain.[[cite:cyb-cadw]] Mae’r Comisiwn Brenhinol yn mesur y lloc ei hun yn tua 170 wrth 114 metr, tua 560 "
        "wrth 375 troedfedd.[[cite:cyb-coflein]] Pan ymwelodd Cymdeithas Hynafiaethau Cymru yn 1970, tra oedd y cloddio ar y "
        "gweill, dywedwyd wrthynt fod ei phedwar rhagfur trawiadol a’u ffosydd yn amgáu 6½ erw.[[cite:cyb-cambrians]]",
        "Mae’r cloddiau’n newid eu siâp yr holl ffordd o gwmpas, wedi’u gosod i’r tir. I’r gogledd o’r fynedfa mae tri chlawdd â "
        "ffosydd llydan, gweddol wastad rhyngddynt, yr allanol tua 6½ troedfedd o uchder, y canol tua 10 troedfedd a’r mewnol tua "
        "6 troedfedd. Ar hyd y gogledd-orllewin, lle mae’r bryn yn disgyn yn serth, daw’r amddiffynfeydd yn ddau lethr mawr, yr "
        "uchaf 6½ i 10 troedfedd o uchder a’r isaf tua 16 troedfedd. Ar y de mae trydydd clawdd yn codi rhyngddynt, tua 8 "
        "troedfedd o uchder ar ei wyneb allanol.[[cite:cyb-cadw]]",
        "Ar y dwyrain a’r de-ddwyrain, yn wynebu’r grib agored, mae’r amddiffynfeydd ar eu huchaf. Y tu allan i’r llethr mewnol mae "
        "un clawdd, yna’r clawdd mwyaf oll, tua 11½ troedfedd o uchder ar ei wyneb allanol, a chlawdd allanol arall y tu hwnt "
        "iddo, y cyfan wedi’u gwahanu gan ffosydd llydan siâp U sy’n rhedeg o gwmpas at y fynedfa.[[cite:cyb-cadw]] Dywedodd Alan "
        "Probert, wrth siarad â Chymdeithas Hynafiaethau Cymru ar y bryn mewn ymweliad a gofnodwyd yn 1995, yn syml: mae’r amddiffynfeydd gryfaf wrth y "
        "fynedfa ac ar hyd yr ochr ddwyreiniol, lle mae pedwar clawdd a thair ffos.[[cite:cyb-cambrians]]",
        "## Y Porth a’r Twmpath Croes",
        "Mae’r fynedfa’n wynebu’r grib agored ar y gogledd-ddwyrain, yr un ochr y gallai gelyn gerdded i fyny ati ar dir "
        "gwastad.[[cite:cyb-coflein]] Gwarchododd yr adeiladwyr hi’n ofalus. Mae hanes ymweliad 1970 yn disgrifio’r fynedfa fel un "
        "wedi’i hamddiffyn gan dwmpath croes, clawdd wedi’i daflu ar draws y ffordd i mewn fel na allai neb ddod yn syth at y "
        "porth.[[cite:cyb-cambrians]] Dyna’r twmpath a welodd Coxe yn cuddio’r fynedfa yn 1801, â’r hyn a dybiai oedd sylfeini "
        "tyrau ar ei bennau.[[cite:cyb-coxe]] Yn y cae i’r gogledd-ddwyrain o’r fynedfa mae hefyd waith pridd siâp cilgant a "
        "nododd Coxe, i’w weld o hyd yn 1995 er gwaethaf aredig trwm.[[cite:cyb-cambrians]]",
        "## Cloddio 1969 i 1971",
        "Rhwng 1969 a 1971 arweiniodd Adrian Babbidge gloddio yng Nghoed y Bwnydd i ddysgu sut y codwyd yr amddiffynfeydd ac i "
        "ganfod beth oedd y tu mewn.[[cite:cyb-cadw,cyb-reports]] Cyhoeddodd ei waith yn The Monmouthshire Antiquary, yn gyntaf fel adroddiad "
        "interim, yna nodyn ar dymor 1970, ac yn olaf fel Reconnaissance Excavations at Coed y Bwnydd, Bettws Newydd, 1969–1971, "
        "yn 1977.[[cite:cyb-reports]] Pan ddaeth Cymdeithas Hynafiaethau Cymru yn 1970, roedd y cloddio ar y gweill ac arweiniodd "
        "Babbidge ei hun yr ymweliad.[[cite:cyb-cambrians]]",
        "Dangosodd y ffosydd a dorrwyd ar draws yr amddiffynfeydd ar y de-ddwyrain i’r rhagfur gael ei godi mewn o leiaf dau "
        "gyfnod, ac i’r clawdd allanol gael ei ychwanegu’n ddiweddarach.[[cite:cyb-cadw]] Felly tyfodd Coed y Bwnydd dros amser: "
        "caer a godwyd gyntaf, yna a wnaed yn gryfach gan bobl a arhosodd yn ddigon hir i’w hailgodi.",
        "Cafodd y cloddio hefyd dystiolaeth o bren yn y rhagfur mewnol.[[cite:cyb-cambrians]] Nid pentwr o bridd yn unig oedd y "
        "clawdd mawr: adeiladwyd pren i mewn iddo, i’w ddal yn gadarn. "
        "Mae cerrig gwasgaredig Coxe yn dangos bod waliau cerrig wedi chwarae eu rhan hefyd.[[cite:cyb-coxe]]",
        "## Tai’r Silwriaid",
        "Y tu mewn i’r rhagfuriau cafodd y ffosydd dai crwn y bobl a fu’n byw yno. Mae cofnod Cadw yn cyfrif tystiolaeth o bedwar "
        "tŷ crwn a ddatgelwyd yn y ffosydd; mae hanes 1995 yn sôn am sawl tŷ crwn; ac mae’r Comisiwn Brenhinol yn cofnodi llawer o "
        "dystiolaeth o breswylio yn Oes yr Haearn.[[cite:cyb-cadw,cyb-cambrians,cyb-coflein]] Cartref sefydlog oedd hwn, nid lle "
        "i ffoi iddo adeg rhyfel yn unig.",
        "Rhoddodd y cloddio ddyddiad i Goed y Bwnydd. Gosododd dyddio radiocarbon hi yn agos at 400 CC, yng nghanol Oes yr "
        "Haearn.[[cite:cyb-cambrians]] Mae hynny dros bedwar can mlynedd cyn i’r milwr Rhufeinig cyntaf ddod i fyny Wysg.",
        "Mae un ffaith o’r cloddio yn sefyll allan. Ni chafwyd unrhyw arteffactau o Oes yr Haearn: dim potiau, dim offer, dim "
        "addurniadau gan y bobl a gododd y gaer.[[cite:cyb-cambrians]] Ychydig o bethau a adawodd Silwriaid Gwent yn y ddaear i "
        "archaeolegwyr yn unman, ac mae Peter Guest wedi ysgrifennu bod y dystiolaeth am fywyd ychydig cyn y Rhufeiniaid yn ne "
        "Cymru yn brin, heb fawr ddim y gellir ei ddyddio ar ei ben ei hun.[[cite:cyb-guest]] Yng Nghoed y Bwnydd mae eu stori "
        "wedi’i hysgrifennu yn hytrach ym mhridd a phren eu rhagfuriau a chylchoedd lloriau eu tai.",
        "## Tŷ Hir o’r Oesoedd Canol",
        "Ni wagiodd y bryn pan ddaeth Oes yr Haearn i ben. Datgelodd y cloddio hefyd dŷ hir canoloesol y tu mewn i’r gaer, "
        "ffermdy hir o’r Oesoedd Canol a godwyd o fewn yr hen ragfuriau.[[cite:cyb-coflein]] Bu teuluoedd o Gymry’n ffermio ar "
        "Fryn Clytha fil o flynyddoedd a mwy wedi’r Silwriaid, gan ddefnyddio cysgod y cloddiau a gododd eu hynafiaid.",
        "## Y Silwriaid a Rhufain",
        "Pobl Coed y Bwnydd oedd y Silwriaid, Brythoniaid de-ddwyrain Cymru. Cyfarfuant â’r fyddin Rufeinig gyntaf mor gynnar â 47 "
        "neu 48 OC, pan ddaeth i ymlid Caradog, a gwrthsefyll pob ymdrech i’w darostwng.[[cite:cyb-guest]] Ysgrifennodd Tacitus na "
        "chafodd na dychryn na thrugaredd unrhyw effaith ar y Silwriaid, ac na ellid eu tawelu ond gan lengoedd yn gwersylla yn "
        "eu gwlad eu hunain. Torasant ymaith ddwy garfan gynorthwyol, a threchu lleng gyfan dan Manlius Valens.[[cite:cyb-tacitus]]",
        "Daeth ateb Rhufain yn agos at Fryn Clytha. Roedd lleng wedi’i lleoli ym Mrynbuga, dim ond ychydig filltiroedd i lawr yr "
        "afon o’r gaer, a gosodwyd caerau eraill yn y Fenni, ychydig filltiroedd i fyny’r cwm, ac ymhellach i fyny Wysg ym "
        "Mhen-y-Gaer a Chefn Brynich.[[cite:cyb-guest]] Pan ddaeth Cymdeithas Hynafiaethau Cymru yn 1876, aeth eu diwrnod â hwy o "
        "wersyll Coed y Bwnydd i Frynbuga, a alwent wrth ei henw Rhufeinig, Burrium.[[cite:cyb-cambrians]] Dim ond dan y "
        "llywodraethwr Frontinus y daeth y rhyfel i ben, erbyn tua 77 OC, a chodwyd y gaer lengol newydd yng Nghaerllion, yn is i "
        "lawr Wysg, tua 74 neu 75 OC.[[cite:cyb-guest]] Daeth y Silwriaid ymhen amser yn bobl hunanlywodraethol â’u cyngor a’u "
        "fforwm eu hunain yng Nghaer-went.[[cite:cyb-guest]]",
        "Mae Coed y Bwnydd yn un o lawer o gaerau’r Silwriaid. Mae Guest yn nodi i Lanmelin, ger Caer-went, gael ei galw’n aml yn "
        "ganolfan eu llwyth, ond bod sawl bryngaer arall yn ne Cymru yn debyg iawn iddi o ran maint, ffurf a dyddiad.[[cite:cyb-guest]] "
        "Saif Coed y Bwnydd, caer fwyaf Sir Fynwy, ymhlith y mwyaf ohonynt.[[cite:cyb-nt]]",
        "## Clytha a’r Ymddiriedolaeth Genedlaethol",
        "Mae’r gaer yn agos at stad Clytha, parc tirluniedig o’r ddeunawfed ganrif sydd bellach yng ngofal yr Ymddiriedolaeth "
        "Genedlaethol. Yn y 1790au cododd William Jones o Dŷ Clytha Gastell Clytha, castell ffug o dyrau a bylchfuriau, wedi marw "
        "ei wraig Elizabeth, i’r diben, yng ngeiriau’r Ymddiriedolaeth Genedlaethol, o leddfu meddwl a gystuddiwyd gan golli gwraig ragorol. Fe’i "
        "cyfrifir yn un o ffoleddau rhagorol Cymru.[[cite:cyb-nt]] Treuliodd Coxe rai dyddiau dymunol yn Nhŷ Clytha "
        "yn westai i William Jones ar ei daith.[[cite:cyb-coxe]]",
        "Ailgodwyd Tŷ Clytha ei hun yn null Groeg yn y 1830au gan y pensaer Edward Haycock, ac mae’r ardd furiog o’r 1780au a’r porthordy o tua 1840 yn "
        "perthyn i’r un oes hir o wella.[[cite:cyb-nt]] Saif y gaer, y ffoledd a’r plasty o fewn tro byr i’w gilydd, tair oes yn "
        "nyffryn Wysg ochr yn ochr.",
        "Rhoddwyd Coed y Bwnydd ei hun i’r Ymddiriedolaeth Genedlaethol gan y Capten Geoffrey Crawshaw er cof am ei gyfaill y "
        "Rhingyll Arthur Owen, a fu farw mewn damwain hedfan yn yr Ail Ryfel Byd.[[cite:cyb-nt]] Felly mae caer y Silwriaid hefyd "
        "yn gofeb i ddyn ifanc o’r ugeinfed ganrif, ac roedd eisoes wedi’i chofrestru’n heneb, wedi’i gwarchod gan y gyfraith, o "
        "24 Ionawr 1936.[[cite:cyb-cadw]] Croesawodd yr Ymddiriedolaeth Genedlaethol Gymdeithas Hynafiaethau Cymru yno yn "
        "1970.[[cite:cyb-cambrians]]",
        "Heddiw mae llwybr yn rhedeg yr holl ffordd o gwmpas y gaer, ac yn y gwanwyn mae ei rhagfuriau’n cario carped o glychau’r "
        "gog, blodau neidr a thegeirianau.[[cite:cyb-nt]] Nid oedd y coed sy’n gorchuddio’r cloddiau heddiw yno yn nydd Coxe, pan "
        "oedd y tu mewn heb un goeden, ond maent wedi cadw’r gwrthgloddiau’n ddiogel rhag yr aradr.[[cite:cyb-coxe,cyb-nt]]",
        "## Beth Sydd i’w Ddysgu Eto",
        "Rhagchwilio oedd ffosydd Babbidge, yn ei air ei hun: golwg gyntaf.[[cite:cyb-reports]] Ni chloddiwyd y rhan fwyaf o’r tu "
        "mewn erioed, ac mae Cadw yn cyfrif y gaer yn dda ei chadw ac o werth archaeolegol mawr, â thebygolrwydd cryf fod rhagor o "
        "dystiolaeth yno am ei dyddiad, ei hadeiladu a’i bywyd bob dydd.[[cite:cyb-cadw]] Mae’r twmpath croes wrth y porth, y tyrau "
        "a welodd Coxe, a’r tai y tu hwnt i’r pedwar a gafwyd eisoes i gyd yn aros eu tro.",
        "## Y Gaer dan Glychau’r Gog",
        "Coed y Bwnydd yw caer fwyaf y Silwriaid yn nyffryn Wysg yng Ngwent: tua 6½ erw o fewn pedwar rhagfur, gryfaf lle daw’r "
        "grib agored at ei phorth, â phren wedi’i weu i’w chlawdd mewnol a thwmpath croes wedi’i daflu ar draws y ffordd ati. Roedd "
        "ei phobl yn byw yno yn agos at 400 CC, ac fe ailgodasant a chryfhau eu cartref dros y cenedlaethau. Safodd eu disgynyddion "
        "yn erbyn Rhufain tra gorweddai lleng ychydig filltiroedd i lawr yr afon, ac ymhell wedyn bu’r Cymry’n ffermio y tu mewn "
        "i’r hen gloddiau. Wedi’i rhoi er cof am awyrennwr ifanc ac yng ngofal yr Ymddiriedolaeth Genedlaethol, mae’r gaer yn dal i "
        "gadw ei chylchoedd dan goed Bryn Clytha, yn las gan glychau’r gog bob gwanwyn, dros ddwy fil o flynyddoedd wedi i’r "
        "Silwriaid eu codi.",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "-> place-llanmelin.html | Bryngaer Llanmelin",
        "-> place-caerwent.html | Caer-went, tref y Silwriaid",
        "-> place-usk-castle.html | Castell Brynbuga",
        "-> place-abergavenny-castle.html | Castell y Fenni",
    ],
)
