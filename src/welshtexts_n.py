"""The old Welsh texts (src/welshtexts.py), part fourteen: the poems of Meilyr Brydydd and Gwalchmai ap Meilyr in full.

Ifan (17 November 2026): "i want every old welsh poem on the site. all of them", every poem up to 1282, and for the
Poets of the Princes he chose "Welsh in full, plus my guide" (no old English translation of them was printed). This part
gives 12 new pages, one for each poem of Meilyr Brydydd and his son Gwalchmai that had no page yet, and adds the whole
Welsh text to the three pages already on the site (Meilyr's elegy for Gruffudd ap Cynan, his deathbed poem, and
Gwalchmai's Gorhoffedd): see EXTRA, which src/welshtexts.py adds to those pages.

The Welsh is the text of The Myvyrian Archaiology of Wales (1870), as Edward Anwyl reprinted it in 1909; both are out of
copyright. The texts are in src/welshtexts_n_text.py. Every guide says only what the poem itself, or its heading in the
printed book, says.
"""
from person_long_common import src
from poembox import full
from refs import P, B
from welshtexts_n_text import FULL

_MYV = "https://archive.org/details/myvyrianarchaiol00joneuoft"
_ANW = "https://archive.org/details/poetryofgogynfei00anwyuoft"

CITES = {
    "gg-myv": src("Myvyrian Archaiology 1870", "Myvyrian Archaiology 1870", "The Myvyrian Archaiology of Wales",
                  "Owen Jones, Edward Williams and William Owen Pughe, second edition, 1870",
                  "Owen Jones, Edward Williams a William Owen Pughe, ail argraffiad, 1870",
                  "The poems of the Poets of the Princes printed in full, with the headings of the old copies.",
                  "Cerddi Beirdd y Tywysogion wedi’u hargraffu’n llawn, gyda phenawdau’r hen gopïau.", _MYV, lang="cy"),
    "gg-lloyd2": src("Lloyd 1911", "Lloyd 1911", "A History of Wales, vol. 2",
                     "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, 1911",
                     "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, 1911",
                     "The history of the princes of Gwynedd and Powys in the 1100s.",
                     "Hanes tywysogion Gwynedd a Phowys yn y 1100au.", "https://archive.org/details/historyofwalesfr02lloyuoft"),
    "gg-dwb-owain": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Owain Gwynedd",
                        "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Owain Gwynedd.", "Bywyd Owain Gwynedd.",
                        "https://biography.wales/article/s-OWAI-GWY-1100"),
    "gg-dwb-madog": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Madog ap Maredudd",
                        "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Madog ap Maredudd, king of Powys.", "Bywyd Madog ap Maredudd, brenin Powys.",
                        "https://biography.wales/article/s-MADO-APM-1160"),
    "gg-dwb-gruffudd": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Gruffudd ap Cynan",
                           "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Gruffudd ap Cynan.", "Bywyd Gruffudd ap Cynan.",
                           "https://biography.wales/article/s-GRUF-APC-1055"),
    "gg-dwb-meilyr": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Meilyr Brydydd",
                         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Meilyr Brydydd and the poets of his family.", "Meilyr Brydydd a beirdd ei deulu.",
                         "https://biography.wales/article/s-MEIL-BRY-1100"),
    "gg-anwyl": src("Anwyl 1909", "Anwyl 1909", "The Poetry of the Gogynfeirdd from the Myvyrian Archaiology of Wales",
                    "Edward Anwyl, 1909", "Edward Anwyl, 1909",
                    "The poems of the Poets of the Princes reprinted from the Myvyrian, with a grammar of the old poetry.",
                    "Cerddi Beirdd y Tywysogion wedi’u hailargraffu o’r Myvyrian, gyda gramadeg yr hen farddoniaeth.", _ANW, lang="cy"),
}

_WHERE = ("The Myvyrian Archaiology of Wales, second edition, 1870, as Edward Anwyl reprinted it in 1909",
          "The Myvyrian Archaiology of Wales, ail argraffiad, 1870, fel yr ailargraffodd Edward Anwyl ef yn 1909")

_C = "[[cite:gg-myv,gg-anwyl]]"
_OG = "owain-gwynedd"

# id: (English title, Welsh title, date EN, date CY, poet EN, poet CY, for EN, for CY, summary EN, summary CY,
#      paragraph EN, paragraph CY, paragraph EN, paragraph CY, people)
_P = {
    "meilyr-mynydd-carn": (
        "Meilyr’s song before Mynydd Carn", "Awdl Meilyr cyn Mynydd Carn", "Made in 1081", "Fe’i lluniwyd yn 1081",
        "Meilyr Brydydd", "Meilyr Brydydd", "the fight for the throne of Gwynedd", "yr ymladd am orsedd Gwynedd",
        "Meilyr Brydydd’s short song of the battle of Mynydd Carn: a battle is coming, he says, and Trahaearn will fall.",
        "Awdl fer Meilyr Brydydd am frwydr Mynydd Carn: mae brwydr ar ddod, meddai, a bydd Trahaearn yn syrthio.",
        "The heading in the printed book says Meilyr Brydydd sang this awdl in the host, in the days of Trahaearn son of Caradog and Meilyr son of Rhiwallon son of Cynfyn. Meilyr greets God, ‘Rex’ of the sky, and says he is full of care for his lord. He speaks of the Irish and the Scots who have come over the sea." + _C,
        "Mae’r pennawd yn y llyfr printiedig yn dweud i Feilyr Brydydd ganu’r awdl hon yn y llu, yn nyddiau Trahaearn fab Caradog a Meilyr fab Rhiwallon fab Cynfyn. Mae Meilyr yn cyfarch Duw, ‘Rex’ yr awyr, ac yn dweud ei fod yn llawn pryder am ei arglwydd. Mae’n sôn am y Gwyddyl a’r Ysgotiaid a ddaeth dros y môr." + _C,
        "Then he foretells it: ‘Cad a fydd ym Mynydd Carn’, a battle will be fought on Mynydd Carn, and Trahaearn will be slain, and the son of Rhiwallon with him, on a Thursday at the end of three weeks. At Mynydd Carn in 1081 Gruffudd ap Cynan won back his kingdom of Gwynedd, and Meilyr became the chief poet of his court." + _C,
        "Yna mae’n ei darogan: ‘Cad a fydd ym Mynydd Carn’, a lleddir Trahaearn, a mab Rhiwallon gydag ef, ar ddydd Iau ymhen tair wythnos. Ym Mynydd Carn yn 1081 enillodd Gruffudd ap Cynan ei deyrnas, Gwynedd, yn ôl, a daeth Meilyr yn bencerdd ei lys." + _C,
        ["meilyr-brydydd", "gruffudd-ap-cynan"]),
    "gwalchmai-o-hil-eneas": (
        "To Owain, of the line of Aeneas", "I Owain, o hil Eneas", "Made between 1137 and 1170", "Fe’i lluniwyd rhwng 1137 a 1170",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Owain Gwynedd", "Owain Gwynedd",
        "Gwalchmai lifts up Owain Gwynedd, ‘of the line of Aeneas’, and remembers that his own father Meilyr sang to Owain’s father.",
        "Mae Gwalchmai yn dyrchafu Owain Gwynedd, ‘o hil Eneas’, ac yn cofio i’w dad ei hun, Meilyr, ganu i dad Owain.",
        "The first lines open ‘Ardwyreaf’, ‘I will exalt’. Gwalchmai exalts the generous lord ‘of the line of Aeneas’, the fairest of the rulers of Britain. Then he says that his father exalted Owain’s royal father before him, so the gift of song passes from father to son on both sides." + _C,
        "Mae’r llinellau cyntaf yn agor ag ‘Ardwyreaf’. Mae Gwalchmai yn dyrchafu’r arglwydd hael ‘o hil Eneas’, y tecaf o deyrnedd Prydain. Yna mae’n dweud i’w dad ddyrchafu tad brenhinol Owain o’i flaen, felly mae dawn y gân yn mynd o dad i fab ar y ddwy ochr." + _C,
        "He remembers that Owain loved his songs when he was a young man and gave him a strong horse, and he speaks of the court of Cadwallon. The poem ends by calling Owain ‘mab Grufud’, the son of Gruffudd, and saying that he will praise him with all the honour he deserves." + _C,
        "Mae’n cofio i Owain garu ei gerddi pan oedd yn llanc a rhoi march cryf iddo, ac mae’n sôn am lys Cadwallon. Mae’r gerdd yn gorffen drwy alw Owain yn ‘fab Grufud’, a dweud y bydd yn ei foli â’r holl urddas a haedda." + _C,
        [_OG, "gruffudd-ap-cynan", "meilyr-brydydd"]),
    "gwalchmai-o-hil-gruffudd": (
        "Owain’s battles, of the line of Gruffudd", "Arwyrain Owain, o hil Gruffudd", "Made between 1137 and 1170", "Fe’i lluniwyd rhwng 1137 a 1170",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Owain Gwynedd", "Owain Gwynedd",
        "A song of Owain Gwynedd’s battles: two battles in one day, the great battle of Maes Carned, and victory over the warriors of England.",
        "Cân i frwydrau Owain Gwynedd: dwy frwydr mewn un dydd, cad fawr Maes Carned, a buddugoliaeth ar gedwyr Lloegr.",
        "It opens ‘Ardwyreaf hael o hil Grufud’, I exalt the generous one of the line of Gruffudd, of the stock of Cynan: Owain, a lord of long life. In the fight he is a lion, and his enemies fall back before him in fear." + _C,
        "Mae’n agor ag ‘Ardwyreaf hael o hil Grufud’, o hil Cynan: Owain, arglwydd hir ei hoedl. Yn y frwydr mae’n llew, ac mae ei elynion yn cilio o’i flaen mewn ofn." + _C,
        "Then comes a roll of battles, line after line beginning ‘Cad’: two battles fought in one day, the great battle of Maes Carned, the battle of Ystrad Astyrwed, battle upon battle, and last the battle with the warriors of England, which ended, the poem says, in victory for the son of Gruffudd." + _C,
        "Yna daw rhes o frwydrau, llinell ar ôl llinell yn dechrau â ‘Cad’: dwy gad mewn undydd, cad fawr Maes Carned, cad Ystrad Astyrwed, cad ar ôl cad, ac yn olaf y gad â chedwyr Lloegr, a ddaeth i ben, medd y gerdd, â gorfod i fab Gruffudd." + _C,
        [_OG, "gruffudd-ap-cynan"]),
    "gwalchmai-tal-moelfre": (
        "Owain and the battle of Tal Moelfre", "Owain a brwydr Tal Moelfre", "Made between 1137 and 1170", "Fe’i lluniwyd rhwng 1137 a 1170",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Owain Gwynedd", "Owain Gwynedd",
        "Three fleets came against Gwynedd, from Ireland, from Llychlyn and from Normandy, and Owain met them at Tal Moelfre.",
        "Daeth tair llynges yn erbyn Gwynedd, o Iwerddon, o Lychlyn ac o Normandi, ac fe’u cyfarfu Owain yn Nhal Moelfre.",
        "‘Teir lleng y daethant’, they came in three legions, three great fleets: one from Ireland, one of armed men of Llychlyn, the Norse, and the third over the sea from Normandy. Against them stood ‘draig Môn’, the dragon of Môn, Owain, so daring in battle." + _C,
        "‘Teir lleng y daethant’, tair prif lynges: un o Iwerddon, un o wŷr arfog Llychlyn, a’r drydedd dros y môr o Normandi. Yn eu herbyn safai ‘draig Môn’, Owain, mor ddewr yn y frwydr." + _C,
        "Around Tal Moelfre there were a thousand banners. The poem says the Menai had no ebb for the flood of blood, and the colour of men’s blood was in the brine. It ends with the fame of Owain’s sword, praised in seven score languages." + _C,
        "Am Dal Moelfre roedd mil o faneri. Mae’r gerdd yn dweud bod Menai heb drai o drallanw’r gwaed, a lliw gwaed gwŷr yn yr heli. Mae’n gorffen â chlod cleddyf Owain, a folir mewn saith ugain iaith." + _C,
        [_OG]),
    "gwalchmai-o-hil-iago": (
        "Owain, of the line of Iago", "Owain, o hil Iago", "Made between 1137 and 1170", "Fe’i lluniwyd rhwng 1137 a 1170",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Owain Gwynedd", "Owain Gwynedd",
        "A short song of Owain’s march south: Cors Fochno, the Flemings driven from their land, and tribute taken from Pembroke.",
        "Cân fer am daith Owain i’r de: Cors Fochno, y Fflemiaid wedi’u gyrru o’u bro, a threth o Dŵr Penfro.",
        "Eight lines lift up the generous lord ‘of the line of Iago’, the king of Gwynedd who was Owain’s great-grandfather. The poem names Cors Fochno, the great bog by the Dyfi, and says Owain attacked the lord of the Flemings and set their land ablaze." + _C,
        "Mae wyth llinell yn dyrchafu’r arglwydd hael ‘o hil Iago’, brenin Gwynedd a oedd yn hen daid i Owain. Mae’r gerdd yn enwi Cors Fochno, y gors fawr ger y Ddyfi, ac yn dweud i Owain gyrchu arglwydd y Fflemiaid a rhoi eu bro ar dân." + _C,
        "He drove his enemies before him and fed the ravens, and he forced tribute out of Tŵr Penfro, the tower of Pembroke. The last line gives him the highest praise a Welsh poet could give: he is truly called ‘gorau Cymro’, the best of the Welsh." + _C,
        "Gyrrodd ei elynion o’i flaen a phorthi’r brain, a chymhellodd dreth o Dŵr Penfro. Mae’r llinell olaf yn rhoi iddo’r mawl uchaf y gallai bardd Cymraeg ei roi: fe’i gelwir yn wir yn ‘orau Cymro’." + _C,
        [_OG]),
    "gwalchmai-o-hil-rhun": (
        "Owain, of the line of proud Rhun", "Owain, o hil balch Run", "Made between 1137 and 1170", "Fe’i lluniwyd rhwng 1137 a 1170",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Owain Gwynedd", "Owain Gwynedd",
        "Four lines that trace Owain Gwynedd back through Maelgwn Gwynedd and Cadwallon Lawhir.",
        "Pedair llinell sy’n olrhain Owain Gwynedd yn ôl drwy Faelgwn Gwynedd a Chadwallon Lawhir.",
        "In the printed book this piece is only four lines long. It lifts up Owain as one ‘of the line of proud Rhun’, and names his forefathers: Maelgwn Gwynedd, and Cadwallon Lawhir, son of Einion Yrth." + _C,
        "Yn y llyfr printiedig dim ond pedair llinell yw’r darn hwn. Mae’n dyrchafu Owain fel un ‘o hil balch Run’, ac yn enwi ei hynafiaid: Maelgwn Gwynedd, a Chadwallon Lawhir fab Einion Yrth." + _C,
        "It shows how the poets saw a prince: as the newest link in a chain of kings reaching back six hundred years to the first kings of Gwynedd. Einion Yrth was a son of Cunedda, Cadwallon Lawhir was Einion’s son, Maelgwn was Cadwallon’s son, and Rhun was the son of Maelgwn." + _C,
        "Mae’n dangos sut y gwelai’r beirdd dywysog: fel y ddolen ddiweddaraf mewn cadwyn o frenhinoedd yn ymestyn chwe chan mlynedd yn ôl at frenhinoedd cyntaf Gwynedd. Mab i Gunedda oedd Einion Yrth, mab Einion oedd Cadwallon Lawhir, mab Cadwallon oedd Maelgwn, a mab Maelgwn oedd Rhun." + _C,
        [_OG, "maelgwn-gwynedd", "cadwallon-lawhir"]),
    "gwalchmai-dafydd": (
        "Gwalchmai’s awdl to Dafydd ab Owain", "Awdl Gwalchmai i Ddafydd ab Owain", "Made in the 1170s", "Fe’i lluniwyd yn y 1170au",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Dafydd ab Owain Gwynedd", "Dafydd ab Owain Gwynedd",
        "In a slow summer Gwalchmai mourns the lords he has lost, and prays to Christ for Dafydd son of Owain.",
        "Mewn haf araf mae Gwalchmai yn galaru am yr arglwyddi a gollodd, ac yn gweddïo ar Grist dros Ddafydd fab Owain.",
        "It opens with a slow summer and a sea in motion: ‘Araf haf, hear gweilgi’. Gwalchmai asks God to hear his prayer, and he speaks of his love for Dafydd and the deep honour of Dafydd’s kin." + _C,
        "Mae’n agor â haf araf a môr ar symud: ‘Araf haf, hear gweilgi’. Mae Gwalchmai yn gofyn i Dduw glywed ei weddi, ac mae’n sôn am ei gariad at Ddafydd a dyfn fri carennydd Dafydd." + _C,
        "Then he remembers the lords who kept him: Owain, Cadwallon, Cadwaladr and Madog, ‘one son of Maredudd and three sons of Gruffudd’, who gave the bards their living. The death of so many kings, he says, makes his heart burn. He ends asking Christ to give Dafydd men and land and long life." + _C,
        "Yna mae’n cofio’r arglwyddi a’i cynhaliodd: Owain, Cadwallon, Cadwaladr a Madog, ‘un mab Maredud a thri meib Grufud’, a roddai fywoliaeth i’r beirdd. Mae marw cynifer o deyrnedd, meddai, yn llosgi ei galon. Mae’n gorffen gan ofyn i Grist roi i Ddafydd wŷr a thir a hir hoedl." + _C,
        [_OG, "cadwaladr", "madog-ap-maredudd"]),
    "gwalchmai-rhodri": (
        "Gwalchmai’s song to Rhodri ab Owain", "Canu Gwalchmai i Rodri ab Owain", "Made in the 1170s", "Fe’i lluniwyd yn y 1170au",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Rhodri ab Owain Gwynedd", "Rhodri ab Owain Gwynedd",
        "‘Who is the best ruler in the lands?’ Gwalchmai asks, and answers: Rhodri, whose name he will sing in Hebrew, in Latin and in every tongue.",
        "‘Pwy gorau gwledig yn y gwladoedd?’ medd Gwalchmai, ac mae’n ateb: Rhodri, y bydd yn canu ei enw yn Hebraeg, yn Lladin ac ym mhob iaith.",
        "God has given him the gift of song, Gwalchmai says, and the north and the south and the hosts of every place hear his praise. Then he asks who is the best ruler in all the lands, and answers that it is Rhodri, tall Rhodri, a wall to his people." + _C,
        "Rhoddodd Duw ddawn y gân iddo, medd Gwalchmai, ac mae’r gogledd a’r de a lluoedd pob lle yn clywed ei glod. Yna mae’n gofyn pwy yw’r gwledig gorau yn yr holl wledydd, ac mae’n ateb mai Rhodri yw, Rhodri hir, mur i’w bobl." + _C,
        "He says he loves Rhodri, and will praise his name in Hebrew and in Latin and in every tongue, as far as the June sun shines. Near the end Gwalchmai names his own poem, ‘eur falchwawd Walchmai’, the golden proud song of Gwalchmai, faultless and finely made." + _C,
        "Mae’n dweud ei fod yn caru Rhodri, ac y bydd yn moli ei enw yn Hebraeg ac yn Lladin ac ym mhob iaith, hyd y tywynna haul Mehefin. Tua’r diwedd mae Gwalchmai yn enwi ei gerdd ei hun, ‘eur falchwawd Walchmai’, yn ddifai ac yn goeth." + _C,
        [_OG]),
    "gwalchmai-arwyrain-madog": (
        "In praise of Madog ap Maredudd", "Arwyrain Madog ap Maredudd", "Made before 1160", "Fe’i lluniwyd cyn 1160",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Madog ap Maredudd, king of Powys", "Madog ap Maredudd, brenin Powys",
        "Gwalchmai lifts up Madog ap Maredudd of Powys, giving him the strength of Arthur, feared to the ends of the world.",
        "Mae Gwalchmai yn dyrchafu Madog ap Maredudd o Bowys, gan roi iddo gadernid Arthur, a’i ofn hyd eithafoedd byd.",
        "‘Ardwyreaf deyrn eurgyrn adawd’: I exalt the king of the golden horns. Madog is lord over Britain and the feeder of poets, and the fear of him reaches ‘yn eithafoedd byd’, the ends of the world. Gwalchmai gives him ‘Arthur gadernyd’, the strength of Arthur." + _C,
        "‘Ardwyreaf deyrn eurgyrn adawd’. Mae Madog yn arglwydd ar Brydain ac yn borthiant y prydyddion, ac mae ei ergryd ‘yn eithafoedd byd’. Mae Gwalchmai yn rhoi iddo ‘Arthur gadernyd’." + _C,
        "Madog, ‘mygrfab Maredud’, the fair son of Maredudd, is as hard to escape as an eagle is to outfly. There is none so generous as he among all the baptised, the poem says, and none like him will come until Cynan and the great Cadwaladr return, the deliverers of the old prophecies." + _C,
        "Mae Madog, ‘mygrfab Maredud’, mor anodd dianc rhagddo ag eryr. Nid oes neb mor hael ag ef ymhlith yr holl rai bedyddiedig, medd y gerdd, ac ni ddaw neb tebyg iddo ‘hyd pan del Cynan’ a Chadwaladr mawr, gwaredwyr yr hen ddaroganau." + _C,
        ["madog-ap-maredudd", "arthur"]),
    "gwalchmai-marwnad-madog": (
        "Gwalchmai’s elegy for Madog ap Maredudd", "Marwnad Madog ap Maredudd, gan Walchmai", "Sung in 1160", "Canwyd yn 1160",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Madog ap Maredudd, king of Powys", "Madog ap Maredudd, brenin Powys",
        "Gwalchmai’s lament for Madog of Powys, whose land ran from Pumlumon to the gate of Caerlleon: ‘I saw’, he says, again and again.",
        "Galarnad Gwalchmai am Fadog o Bowys, yr ymestynnai ei wlad o Bumlumon hyd borth Caerlleon: ‘Gwelais’, meddai, dro ar ôl tro.",
        "‘Cerais ud Powys’, I loved the lord of Powys, Gwalchmai says. Madog’s land, the poem says, ran from the top of Pumlumon to the gate of Caerlleon, and from Bangor to the edge of Meirionnydd. Now the poet’s grief is heavy, and he grieves for Llywelyn, Madog’s son, as well." + _C,
        "‘Cerais ud Powys’, medd Gwalchmai. Ymestynnai gwlad Madog, medd y gerdd, ‘o ben Pumlumon hyd borth Caerlleon’, ac o Fangor hyd ffiniau Meirionnydd. Nawr mae galar y bardd yn drwm, ac mae’n galaru am Lywelyn, mab Madog, hefyd." + _C,
        "Line after line begins ‘Gwelais’, I saw: the host about the tower, the men about their lord, Lloegr in a ring. Then line after line begins ‘Lliaws’, many: many poets fed at his call, many swords and spears, many horses, grey, bay and black. The poem ends praying that God will give Madog a place on the bank of Paradise among the bright angels." + _C,
        "Mae llinell ar ôl llinell yn dechrau â ‘Gwelais’: y dorf am y tŵr, y gwŷr am eu gŵr, Lloegr yn grwn. Yna mae llinell ar ôl llinell yn dechrau â ‘Lliaws’: lliaws bardd a borthid ar ei wŷs, lliaws cleddyf a gwaywffon, lliaws march, llwyd, gwinau a du. Mae’r gerdd yn gorffen gan weddïo y rhydd Duw le i Fadog ‘y nglan Baradwys, gan engylion gloywon glwys’." + _C,
        ["madog-ap-maredudd"]),
    "breuddwyd-gwalchmai": (
        "Gwalchmai’s dream", "Breuddwyd Gwalchmai", "Made after 1160", "Fe’i lluniwyd ar ôl 1160",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "God, and the lords the poet had lost", "Duw, a’r arglwyddi a gollodd y bardd",
        "A troubled dream after the fall of Madog and the death of Goronwy, which ends in a prayer to keep God’s law.",
        "Breuddwyd blin ar ôl cwymp Madog a marw Goronwy, sy’n gorffen â gweddi i gadw cyfraith Duw.",
        "‘Boed ym dysgwy Duw’: may God teach me, as God taught David the prophet. Gwalchmai remembers the great fall of Madog, and the death of Goronwy, a man with a shield, and says the dream came when he slept and took the joy from him." + _C,
        "‘Boed ym dysgwy Duw … mal y dysgws Duw Dafyd brophwyd.’ Mae Gwalchmai yn cofio cwymp mawr Madog, a lleas Goronwy, gŵr yn ysgwyd, ac yn dweud i’r breuddwyd ddod pan gysgai a dwyn ei hoen." + _C,
        "The poem turns to the good a man should do: food and drink for God’s sake, clothes for the naked against the cold, a bed and a house and a warm hearth. It ends asking God to keep him in his law until he meets his death." + _C,
        "Mae’r gerdd yn troi at y da y dylai dyn ei wneud: bwyd a diod er mwyn Duw, dillad i’r noeth rhag anwyd, ‘a gwely a thŷ a thes aelwyd’. Mae’n gorffen gan ofyn i Dduw ei gadw yn ei gyfraith hyd ei gyfranc â’i laith." + _C,
        ["madog-ap-maredudd"]),
    "gwalchmai-efa": (
        "Gwalchmai’s awdl to Efa", "Awdl Gwalchmai i Efa", "Made in the 1100s", "Fe’i lluniwyd yn y 1100au",
        "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Efa, whom the old heading calls his wife", "Efa, y mae’r hen bennawd yn ei galw’n wraig iddo",
        "A love poem to Efa, whom the old heading calls his wife, full of the sayings of autumn and of longing.",
        "Cerdd serch i Efa, y mae’r hen bennawd yn ei galw’n wraig iddo, yn llawn dywediadau’r hydref a hiraeth.",
        "The heading in the printed book calls Efa ‘ei wraig’, his wife. The poem opens at the start of autumn, ‘Calan hydfre’, beside the water, and the poet says he is given over to true love." + _C,
        "Mae’r pennawd yn y llyfr printiedig yn galw Efa yn ‘ei wraig’. Mae’r gerdd yn agor ar ddechrau’r hydref, ‘Calan hydfre’, wrth y dŵr, ac mae’r bardd yn dweud ei fod ‘ar gywir garu’." + _C,
        "Line after line begins ‘Gnawd’ or ‘Gnaws’, it is the way of things: longing comes, and a morning sigh; a bold horse comes from the best of stallions. It ends with the flood that will come at Doomsday." + _C,
        "Mae llinell ar ôl llinell yn dechrau â ‘Gnawd’ neu ‘Gnaws’: daw hiraeth, ac ‘uchenaid fore’; daw march dewr o’r meirch gorau. Mae’n gorffen â’r dilyw a ddaw ddydd brawd." + _C,
        []),
}

_LL = "[[cite:gg-lloyd2]]"

# Who the poem was for: (heading EN, heading CY, paragraph EN, paragraph CY)
_WHO = {
    "owain": ("Who it was for", "I bwy y canwyd hi",
              "Owain ap Gruffudd, known as Owain Gwynedd, was the son of Gruffudd ap Cynan, and he ruled Gwynedd from his father’s death in 1137 until his own death in 1170. He pushed the borders of Gwynedd east to the river Dee and south into Ceredigion, and in 1165 he led the princes of Wales together against the great army of King Henry II, which turned back in the storms of the Berwyn. He was the first ruler to call himself prince of the Welsh, in his letters to the king of France. Gwalchmai was his court poet for much of his reign, and his poems are some of the oldest praise of Owain that we have.[[cite:gg-dwb-owain,gg-lloyd2]]",
              "Owain ap Gruffudd, a elwir Owain Gwynedd, oedd mab Gruffudd ap Cynan, a rheolodd Wynedd o farw ei dad yn 1137 hyd ei farw ei hun yn 1170. Gwthiodd ffiniau Gwynedd tua’r dwyrain hyd afon Dyfrdwy ac i’r de i Geredigion, ac yn 1165 arweiniodd dywysogion Cymru ynghyd yn erbyn byddin fawr y Brenin Harri II, a drodd yn ôl yn stormydd y Berwyn. Ef oedd y cyntaf i’w alw ei hun yn dywysog y Cymry, yn ei lythyrau at frenin Ffrainc. Gwalchmai oedd ei fardd llys am lawer o’i deyrnasiad, ac mae ei gerddi ymhlith y mawl hynaf i Owain sydd gennym.[[cite:gg-dwb-owain,gg-lloyd2]]"),
    "madog": ("Who it was for", "I bwy y canwyd hi",
              "Madog ap Maredudd was the last king of the whole of Powys. He ruled from about 1132 until his death in 1160, and in his day Powys stretched from the hills of Pumlumon to the borders of Chester. His court drew the best poets of Wales: Gwalchmai came to him from Gwynedd, and Cynddelw Brydydd Mawr was his chief poet. After his death Powys was shared among his heirs and was never one kingdom again.[[cite:gg-dwb-madog,gg-lloyd2]]",
              "Madog ap Maredudd oedd brenin olaf Powys gyfan. Rheolodd o tua 1132 hyd ei farw yn 1160, ac yn ei ddydd ymestynnai Powys o fryniau Pumlumon hyd ffiniau Caer. Denai ei lys feirdd gorau Cymru: daeth Gwalchmai ato o Wynedd, a Chynddelw Brydydd Mawr oedd ei bencerdd. Wedi ei farw rhannwyd Powys rhwng ei etifeddion, ac ni fu’n un deyrnas byth wedyn.[[cite:gg-dwb-madog,gg-lloyd2]]"),
    "madog-dream": ("Madog, whom he mourned", "Madog, y galarai amdano",
              "The dream comes after the death of Madog ap Maredudd, the last king of the whole of Powys, who died in 1160 after ruling for nearly thirty years. Gwalchmai had sung his praise and made his elegy. Goronwy, whose death the poem also mourns, is not named further in the printed text.[[cite:gg-dwb-madog,gg-myv]]",
              "Daw’r breuddwyd ar ôl marw Madog ap Maredudd, brenin olaf Powys gyfan, a fu farw yn 1160 wedi teyrnasu am bron i ddeng mlynedd ar hugain. Roedd Gwalchmai wedi canu ei glod a llunio ei farwnad. Nid yw’r testun printiedig yn dweud rhagor am Oronwy, y mae’r gerdd yn galaru am ei farw hefyd.[[cite:gg-dwb-madog,gg-myv]]"),
    "dafydd": ("Who it was for", "I bwy y canwyd hi",
               "Dafydd ab Owain was one of the sons of Owain Gwynedd. After his father died in 1170 he ruled much of Gwynedd, above all the lands east of the river Conwy, until 1195, and in 1174 he married Emma of Anjou, the half-sister of King Henry II of England. Gwalchmai had sung to the father for many years, and in this poem the old poet turns to the son.[[cite:gg-lloyd2]]",
               "Roedd Dafydd ab Owain yn un o feibion Owain Gwynedd. Wedi marw ei dad yn 1170 rheolodd lawer o Wynedd, yn enwedig y tiroedd i’r dwyrain o afon Conwy, hyd 1195, ac yn 1174 priododd Emma o Anjou, hanner chwaer y Brenin Harri II o Loegr. Roedd Gwalchmai wedi canu i’r tad am flynyddoedd lawer, ac yn y gerdd hon mae’r hen fardd yn troi at y mab.[[cite:gg-lloyd2]]"),
    "rhodri": ("Who it was for", "I bwy y canwyd hi",
               "Rhodri ab Owain was another son of Owain Gwynedd. In the years after his father’s death in 1170 he ruled in the west of Gwynedd, in Môn and Arfon, and he died in 1195. Gwalchmai, who had been his father’s poet, made this long song for him, and in it he gives Rhodri every title of a great ruler.[[cite:gg-lloyd2,gg-myv]]",
               "Roedd Rhodri ab Owain yn fab arall i Owain Gwynedd. Yn y blynyddoedd wedi marw ei dad yn 1170 rheolodd yng ngorllewin Gwynedd, ym Môn ac Arfon, a bu farw yn 1195. Lluniodd Gwalchmai, a fu’n fardd i’w dad, y gân hir hon iddo, ac ynddi mae’n rhoi i Rodri bob teitl a berthyn i reolwr mawr.[[cite:gg-lloyd2,gg-myv]]"),
    "efa": ("Who it was for", "I bwy y canwyd hi",
            "The heading in the old copy reads ‘Awdyl a gant Gwalchmai i Efa ei wraig’, an awdl that Gwalchmai sang to Efa his wife, and that is all the printed book tells of her. Love poems are rare among the Poets of the Princes, who sang above all to their lords, so this awdl is a precious one: a court poet of the 1100s speaking of his own heart.[[cite:gg-myv,gg-anwyl]]",
            "Mae’r pennawd yn yr hen gopi yn darllen ‘Awdyl a gant Gwalchmai i Efa ei wraig’, a dyna’r cyfan a ddywed y llyfr printiedig amdani. Prin yw cerddi serch Beirdd y Tywysogion, a ganai yn bennaf i’w harglwyddi, felly mae’r awdl hon yn un werthfawr: bardd llys o’r 1100au yn sôn am ei galon ei hun.[[cite:gg-myv,gg-anwyl]]"),
    "carn": ("The battle", "Y frwydr",
             "Gruffudd ap Cynan was born in Ireland, of the old royal line of Gwynedd, and came over the sea to win back the kingdom of his fathers. In 1081 he and Rhys ap Tewdwr of Deheubarth met Trahaearn ap Caradog, king of Gwynedd, at Mynydd Carn, and won the day. Gruffudd ruled Gwynedd until his death in 1137, and Meilyr Brydydd was his chief poet.[[cite:gg-dwb-gruffudd,gg-lloyd2]]",
             "Ganed Gruffudd ap Cynan yn Iwerddon, o hen linach frenhinol Gwynedd, a daeth dros y môr i ennill teyrnas ei dadau yn ôl. Yn 1081 cyfarfu ef a Rhys ap Tewdwr o’r Deheubarth â Thrahaearn ap Caradog, brenin Gwynedd, ym Mynydd Carn, ac ennill y dydd. Rheolodd Gruffudd Wynedd hyd ei farw yn 1137, a Meilyr Brydydd oedd ei bencerdd.[[cite:gg-dwb-gruffudd,gg-lloyd2]]"),
}
_WHO_OF = {"meilyr-mynydd-carn": "carn", "gwalchmai-dafydd": "dafydd", "gwalchmai-rhodri": "rhodri",
           "gwalchmai-arwyrain-madog": "madog", "gwalchmai-marwnad-madog": "madog", "breuddwyd-gwalchmai": "madog-dream",
           "gwalchmai-efa": "efa"}

_HIL = {"gwalchmai-o-hil-eneas": ("Aeneas, the Trojan from whom the old histories said the Britons came", "Eneas, y Troead y dywedai’r hen hanesion i’r Brythoniaid ddod ohono"),
        "gwalchmai-o-hil-gruffudd": ("Gruffudd ap Cynan, Owain’s own father", "Gruffudd ap Cynan, tad Owain ei hun"),
        "gwalchmai-tal-moelfre": ("Rhodri Mawr, the great king of the 800s", "Rhodri Mawr, y brenin mawr yn yr 800au"),
        "gwalchmai-o-hil-iago": ("Iago ab Idwal, king of Gwynedd in the 1000s", "Iago ab Idwal, brenin Gwynedd yn y 1000au"),
        "gwalchmai-o-hil-rhun": ("Rhun son of Maelgwn", "Rhun fab Maelgwn")}
_THIRD = {k: ("Five of Gwalchmai’s poems to Owain open the same way, ‘Ardwyreaf hael o hil…’, I exalt the generous one of the line of…, and each names a different forefather: Aeneas, Gruffudd, Rhodri, Iago and Rhun. In this one it is " + en + ". Together they make a roll of Owain’s descent, from the Trojans of the old histories to his own father." + _C,
              "Mae pump o gerddi Gwalchmai i Owain yn agor yr un ffordd, ‘Ardwyreaf hael o hil…’, ac mae pob un yn enwi hynafiad gwahanol: Eneas, Gruffudd, Rhodri, Iago a Rhun. Yn hon " + cy + " yw. Gyda’i gilydd maent yn rhestr o dras Owain, o Droeaid yr hen hanesion hyd ei dad ei hun." + _C)
          for k, (en, cy) in _HIL.items()}
_THIRD["gwalchmai-arwyrain-madog"] = (
    "The Arthur of this poem is the Arthur of the old poems, the measure of every hero, and to give a king ‘Arthur’s strength’ was the highest praise. Cynan and Cadwaladr are the two deliverers who, in the old prophecies, would come again to win back the Island of Britain for the Cymry." + _C,
    "Arthur yr hen gerddi yw Arthur y gerdd hon, mesur pob arwr, a rhoi ‘cadernid Arthur’ i frenin oedd y mawl uchaf. Cynan a Chadwaladr yw’r ddau waredwr a fyddai, yn yr hen ddaroganau, yn dod eto i ennill Ynys Prydain yn ôl i’r Cymry." + _C)
_THIRD["gwalchmai-marwnad-madog"] = (
    "Cynddelw Brydydd Mawr also made an elegy for Madog, so two of the greatest poets of the age mourned him. Gwalchmai builds his on lists: the long runs of ‘Gwelais’ and ‘Lliaws’ gather up all the glory of Madog’s court, the poets, the war bands and the horses, as if to count all that Powys had lost.[[cite:gg-myv]]",
    "Lluniodd Cynddelw Brydydd Mawr farwnad i Fadog hefyd, felly galarodd dau o feirdd mwyaf yr oes amdano. Mae Gwalchmai yn adeiladu ei farwnad ar restrau: mae rhesi hir ‘Gwelais’ a ‘Lliaws’ yn casglu holl ogoniant llys Madog, y beirdd, y gosgorddion a’r meirch, fel petai’n cyfrif y cyfan a gollodd Powys.[[cite:gg-myv]]")

_POET = {
    "Gwalchmai ap Meilyr": (
        "Gwalchmai ap Meilyr was the son of Meilyr Brydydd, and the township of Trewalchmai in Môn bears his name. He was court poet to Owain Gwynedd for much of his reign, and he sang to Madog ap Maredudd of Powys and to Owain’s sons. About a dozen of his poems survive, and his sons Meilyr and Einion were poets too.[[cite:gg-dwb-meilyr]]",
        "Mab Meilyr Brydydd oedd Gwalchmai ap Meilyr, ac mae treflan Trewalchmai ym Môn yn dwyn ei enw. Ef oedd bardd llys Owain Gwynedd am lawer o’i deyrnasiad, a chanodd i Fadog ap Maredudd o Bowys ac i feibion Owain. Mae tua dwsin o’i gerddi wedi goroesi, ac roedd ei feibion Meilyr ac Einion yn feirdd hefyd.[[cite:gg-dwb-meilyr]]"),
    "Meilyr Brydydd": (
        "Meilyr Brydydd is the first of the Poets of the Princes whose work survives. He was chief poet to Gruffudd ap Cynan, and his son Gwalchmai and his grandsons Meilyr and Einion carried on his craft. Three of his poems are kept: this one, his elegy for Gruffudd, and the deathbed poem in which he asks to be buried on Ynys Enlli.[[cite:gg-dwb-meilyr]]",
        "Meilyr Brydydd yw’r cyntaf o Feirdd y Tywysogion y mae ei waith wedi goroesi. Ef oedd pencerdd Gruffudd ap Cynan, a pharhaodd ei fab Gwalchmai a’i wyrion Meilyr ac Einion ei grefft. Cedwir tair o’i gerddi: hon, ei farwnad i Ruffudd, a’r farwysgafn lle mae’n gofyn am gael ei gladdu ar Ynys Enlli.[[cite:gg-dwb-meilyr]]"),
}

_PIC = {"meilyr-mynydd-carn": "g:person-gruffudd-ap-cynan", "gwalchmai-arwyrain-madog": "p:madog-ap-maredudd",
        "gwalchmai-marwnad-madog": "p:madog-ap-maredudd", "breuddwyd-gwalchmai": "p:madog-ap-maredudd",
        "gwalchmai-rhodri": "g:place-aberffraw", "gwalchmai-efa": "g:place-aberffraw"}

FIGS = {}
TEXTS = []
PAGES = {}

_NOTE_EN = ("The Welsh is the text printed in The Myvyrian Archaiology of Wales, from copies of the old manuscripts of the "
            "Poets of the Princes, as it stands in the second edition of 1870 and in Edward Anwyl’s reprint of 1909. The old "
            "spelling of the printed book is kept, so d is often written t, and dd is often written d. Where the old copy was damaged, "
            "a few lines break off, and they are printed here as the editors printed them. No English translation stands beside it: "
            "the guide at the top of the page says what the poem is about." + _C)
_NOTE_CY = ("Y Gymraeg yw’r testun a argraffwyd yn The Myvyrian Archaiology of Wales, o gopïau o hen lawysgrifau Beirdd y "
            "Tywysogion, fel y mae yn ail argraffiad 1870 ac yn ailargraffiad Edward Anwyl yn 1909. Cedwir hen orgraff y llyfr "
            "printiedig, felly mae d yn aml yn cael ei hysgrifennu’n t, a dd yn aml yn d. Lle’r oedd yr hen gopi wedi’i ddifrodi, mae "
            "ambell linell yn torri i ffwrdd, ac fe’u hargreffir yma fel yr argraffodd y golygyddion hwy. Nid oes cyfieithiad Saesneg "
            "wrth ei ochr: mae’r arweiniad ar ben y dudalen yn dweud am beth y mae’r gerdd." + _C)

_LINKS = [("book-hendregadredd.html", "The Hendregadredd Manuscript", "Llawysgrif Hendregadredd"),
          ("texts.html#poems-meilyr-gwalchmai", "Every poem of Meilyr and Gwalchmai", "Pob cerdd gan Feilyr a Gwalchmai")]
_EXTRA_LINKS = {"meilyr-mynydd-carn": [("event-battle-of-mynydd-carn.html", "The battle of Mynydd Carn", "Brwydr Mynydd Carn"),
                                       ("person-meilyr-brydydd.html", "Meilyr Brydydd", "Meilyr Brydydd")],
                "gwalchmai-marwnad-madog": [("text-marwnad-madog.html", "Cynddelw’s elegy for Madog ap Maredudd", "Marwnad Madog ap Maredudd gan Gynddelw")],
                "gwalchmai-o-hil-eneas": [("text-meilyr-gruffudd.html", "Meilyr’s elegy for Gruffudd ap Cynan", "Marwnad Gruffudd ap Cynan")]}
_ORDER = list(_P)


def _next(i):
    """A link to the next poem of Gwalchmai, so a reader can walk through them all."""
    g = [x for x in _ORDER if x != "meilyr-mynydd-carn"]
    if i not in g:
        return [("text-gorhoffedd-gwalchmai.html", "Gwalchmai’s boast", "Gorhoffedd Gwalchmai")]
    n = g[(g.index(i) + 1) % len(g)]
    return [(f"text-{n}.html", _P[n][0], _P[n][1])]


for _id, (_en, _cy, _den, _dcy, _pen, _pcy, _fen, _fcy, _sen, _scy, _a_en, _a_cy, _b_en, _b_cy, _ppl) in _P.items():
    _w = FULL[_id]
    FIGS[f"gg-{_id}"] = full((_en, _cy), _w, [], _WHERE, _MYV)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date=_den, dateCy=_dcy, era="medieval", sumEn=_sen, sumCy=_scy,
                      kept=("The Hendregadredd Manuscript (NLW MS 6680B) and other copies, National Library of Wales",
                            "Llawysgrif Hendregadredd (LlGC 6680B) a chopïau eraill, Llyfrgell Genedlaethol Cymru"),
                      pic=_PIC.get(_id, "g:person-owain-gwynedd")))
    _wh = _WHO[_WHO_OF.get(_id, "owain")]
    _th = _THIRD.get(_id)
    _pt = _POET[_pen]
    PAGES[_id] = dict(pEn=[
        f"|| Poet | {_pen}",
        f"|| For | {_fen}",
        f"|| Length | {len(_w)} lines in the printed Welsh",
        f"## {_wh[0]}", _wh[2],
        "## What it says", _a_en, _b_en] + ([_th[0]] if _th else []) + [
        f"!! gg-{_id}",
        "## The poet", _pt[0],
        "## The text on this page",
        _NOTE_EN,
    ], pCy=[
        f"|| Bardd | {_pcy}",
        f"|| I | {_fcy}",
        f"|| Hyd | {len(_w)} o linellau yn y Gymraeg brintiedig",
        f"## {_wh[1]}", _wh[3],
        "## Beth mae’n ei ddweud", _a_cy, _b_cy] + ([_th[1]] if _th else []) + [
        f"!! gg-{_id}",
        "## Y bardd", _pt[1],
        "## Y testun ar y dudalen hon",
        _NOTE_CY,
    ], people=_ppl, links=_LINKS + _EXTRA_LINKS.get(_id, []) + _next(_id))

# The whole Welsh of three poems that already have pages (src/welshtexts_g.py): src/welshtexts.py adds these
# paragraphs to the end of each page.
_OLD = {"meilyr-gruffudd": ("Meilyr’s elegy for Gruffudd ap Cynan", "Marwnad Gruffudd ap Cynan"),
        "marwysgafn-meilyr": ("Meilyr’s deathbed poem", "Marwysgafn Meilyr Brydydd"),
        "gorhoffedd-gwalchmai": ("Gwalchmai’s boast", "Gorhoffedd Gwalchmai")}
EXTRA = {}
for _id, _t in _OLD.items():
    FIGS[f"gg-{_id}"] = full(_t, FULL[_id], [], _WHERE, _MYV)
    EXTRA[_id] = (["## The whole poem in Welsh", f"!! gg-{_id}", _NOTE_EN], ["## Y gerdd gyfan yn Gymraeg", f"!! gg-{_id}", _NOTE_CY])

_MYVR = (P, "Owen Jones, Edward Williams and William Owen Pughe (eds.)", "The Myvyrian Archaiology of Wales",
         "second edition, Thomas Gee, Denbigh, 1870",
         "The poems of the Poets of the Princes in Welsh, with the headings of the old copies. The Welsh these pages print.",
         "Cerddi Beirdd y Tywysogion yn Gymraeg, gyda phenawdau’r hen gopïau. Y Gymraeg a argreffir ar y tudalennau hyn.", _MYV)
_ANWYL = (P, "Edward Anwyl (ed.)", "The Poetry of the Gogynfeirdd from the Myvyrian Archaiology of Wales", "Hughes and Son, Denbigh, 1909",
          "The Myvyrian text of the Poets of the Princes reprinted, with a grammar and notes on the old poetry.",
          "Testun y Myvyrian o Feirdd y Tywysogion wedi’i ailargraffu, gyda gramadeg a nodiadau ar yr hen farddoniaeth.", _ANW)
_GBT = (B, "J. E. Caerwyn Williams and others (eds.)", "Gwaith Meilyr Brydydd a’i Ddisgynyddion", "Cyfres Beirdd y Tywysogion I, University of Wales Press, Cardiff, 1994",
        "The modern edition of the poems of Meilyr, Gwalchmai and their sons, with notes.",
        "Yr argraffiad modern o gerddi Meilyr, Gwalchmai a’u meibion, gyda nodiadau.")

REFS = {f"text-{_id}": dict(dwb=["meilyr-brydydd"] if _id.startswith("meilyr") else [], items=[_MYVR, _ANWYL, _GBT]) for _id in _P}
