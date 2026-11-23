"""The fuller person pages of the Age of Kings (800 to 1100), part two: Cadwgan ap Bleddyn, king of Powys (died 1111),
from the Dictionary of Welsh Biography research of 23 November 2026 (_research/day1/). Same format as src/person_long.py;
his P(...) entry is in src/people2j.py. House rules (EDITORIAL.md): kings are kings; nothing negative about the figures
of Welsh history.

Sources: J. E. Lloyd's Dictionary article (new key, prefix d1r-), and chips already checked by earlier threads and kept
in other files: Brut y Tywysogion (b3e-brut-*, me-brut-ithel), the History of Gruffudd ap Cynan (b3e-hgc-9) and Lloyd's
History of Wales (b3e-lloyd-*, pb-lloyd-*). Left out for lack of a source beside Wikipedia: his birth year, the line of
Nannau from his son Madog, and any claim that he led the taking of Montgomery in 1095.
"""
from refs import P, BRUT_Y_TYWYSOGYON, JOHN_DAVIES
from refs2 import LLOYD, TURVEY, R_R_DAVIES_AGE, DWB
from person_long_common import src

CITES, LONG = {}, {}

CITES["d1r-cadwgan-dwb"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "CADWGAN (died 1111), prince",
    "J. E. Lloyd, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "J. E. Lloyd, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "Second son of Bleddyn ap Cynfyn; first heard of in 1088, when with his brothers Madog and Rhiryd he drove Rhys ap "
    "Tewdwr into exile, and escaped the battle in which they fell; about 1093 he married the daughter of Picot de Sai, lord "
    "of Clun; he beat the Normans at Coed Yspwys in 1094 and joined Gruffudd ap Cynan in the defence of Anglesey and the "
    "flight to Ireland in 1098; in 1099 he received his share of Powys and Ceredigion from Earl Robert of Shrewsbury; he "
    "came through the fall of the Montgomery family in 1102–3 with his lands; after his son Owain carried off Nest in 1109 "
    "he was left only the vill he held through his wife, then had Ceredigion back, and lost it in 1110 to Gilbert fitz "
    "Richard; in 1111, when his brother Iorwerth was killed, the king gave him back southern Powys, and that year he was "
    "killed by his nephew Madog ap Rhiryd at Welshpool while he planned a castle there; the Anglo-Saxon Chronicle called him "
    "the ‘worthiest’ of the Welsh leaders in 1097; his sons were Owain, Madog, Einion, Morgan, Maredudd, Henry and Gruffudd.",
    "Ail fab Bleddyn ap Cynfyn; clywir amdano gyntaf yn 1088, pan yrrodd ef a’i frodyr Madog a Rhiryd Rys ap Tewdwr yn "
    "alltud, a dihangodd o’r frwydr y syrthiasant ynddi; tua 1093 priododd ferch Picot de Sai, arglwydd Clun; gorchfygodd y "
    "Normaniaid yng Nghoed Yspwys yn 1094 ac ymunodd â Gruffudd ap Cynan i amddiffyn Môn ac yn y ffoi i Iwerddon yn 1098; yn "
    "1099 cafodd ei ran o Bowys a Cheredigion gan yr iarll Robert o Amwythig; daeth drwy gwymp teulu Montgomery yn 1102–3 "
    "gyda’i diroedd; wedi i’w fab Owain gipio Nest yn 1109 ni adawyd iddo ond y faenor a ddaliai drwy ei wraig, yna cafodd "
    "Geredigion yn ôl, a’i cholli yn 1110 i Gilbert fitz Richard; yn 1111, pan laddwyd ei frawd Iorwerth, rhoddodd y brenin "
    "dde Powys yn ôl iddo, a’r flwyddyn honno fe’i lladdwyd gan ei nai Madog ap Rhiryd yn y Trallwng wrth gynllunio castell "
    "yno; galwodd y Cronicl Eingl-Sacsonaidd ef y ‘mwyaf teilwng’ o arweinwyr Cymru yn 1097; ei feibion oedd Owain, Madog, "
    "Einion, Morgan, Maredudd, Henry a Gruffudd.",
    url="https://biography.wales/article/s-CADW-ABB-1111", lang=None)
CITES["d1r-cadwgan-dwb"]["url_cy"] = "https://bywgraffiadur.cymru/article/s-CADW-ABB-1111"

HGC = (P, "Arthur Jones (ed. and trans.)", "The History of Gruffydd ap Cynan", "Manchester University Press, 1910",
       "The twelfth-century Life of Gruffudd ap Cynan, which tells of the defence of Môn in 1098 with Cadwgan beside him.",
       "Buchedd Gruffudd ap Cynan o’r ddeuddegfed ganrif, sy’n adrodd am amddiffyn Môn yn 1098 gyda Chadwgan wrth ei ochr.")

LONG["cadwgan-ap-bleddyn"] = dict(
    refs=[BRUT_Y_TYWYSOGYON, HGC, LLOYD, TURVEY, R_R_DAVIES_AGE, JOHN_DAVIES, DWB],
    en=[
        "Cadwgan ap Bleddyn was king of Powys in the hardest years the Welsh kingdoms had yet known, when the Normans who had taken England in five years came over the border to take Wales too. For almost a quarter of a century he fought them, made terms with them and fought them again. He beat a Norman army in the field in 1094, stood beside Gruffudd ap Cynan in the defence of Môn, and ruled Ceredigion as well as Powys. An English chronicle of his own day called him the worthiest of the Welsh leaders.[[cite:d1r-cadwgan-dwb,b3e-lloyd-403]]",
        "|| Name | Cadwgan ap Bleddyn[[cite:d1r-cadwgan-dwb]]",
        "|| Father | Bleddyn ap Cynfyn, king of Gwynedd and Powys[[cite:d1r-cadwgan-dwb,b3e-lloyd-376]]",
        "|| Kingdom | Powys, with Ceredigion from 1099[[cite:d1r-cadwgan-dwb,b3e-brut-1096]]",
        "|| Great victory | Coed Yspwys, 1094[[cite:b3e-brut-1092,b3e-lloyd-403]]",
        "|| Wife | A daughter of Picot de Sai, lord of Clun[[cite:d1r-cadwgan-dwb]]",
        "|| Sons | Owain, Madog, Einion, Morgan, Maredudd, Henry and Gruffudd[[cite:d1r-cadwgan-dwb]]",
        "|| Died | 1111, at Welshpool[[cite:d1r-cadwgan-dwb]]",
        "## A son of Bleddyn",
        "Cadwgan was the second son of Bleddyn ap Cynfyn.[[cite:d1r-cadwgan-dwb]] His father had ruled Gwynedd and Powys for twelve years and, in J. E. Lloyd’s words, ‘not ingloriously’. Lloyd put Bleddyn among the gentle and high-minded kings of the line of Hywel Dda. He was one of the very few Welsh rulers known to have amended the laws of Hywel, and he founded a dynasty in Powys that lasted until the fourteenth century.[[cite:b3e-lloyd-376]]",
        "Bleddyn was killed in 1075 by Rhys ab Owain and the nobles of Ystrad Tywi. The chronicle mourned him as the man who after his brother Gruffudd had nobly upheld the whole kingdom of the Britons.[[cite:b3e-brut-1073,b3e-lloyd-376]] His sons grew up with that memory, and with the old royal seat of Powys at Mathrafal, above Meifod in the heart of the kingdom, where its princes could find refuge in their direst need.[[cite:t3b-lloyd-caereinion]]",
        "-> person-bleddyn-ap-cynfyn.html | Bleddyn ap Cynfyn, his father",
        "## The war for the south",
        "Cadwgan first comes into the record in 1088. With his brothers Madog and Rhiryd he struck at Deheubarth and drove its king, Rhys ap Tewdwr, out of his kingdom to Ireland.[[cite:d1r-cadwgan-dwb,b3e-brut-1087]] Rhys came back almost at once with a fleet from Ireland. In the battle that followed, which the Brut calls Llych Crei, Madog and Rhiryd were killed, and Cadwgan escaped with his life.[[cite:b3e-brut-1087,b3e-lloyd-398]]",
        "In Easter week 1093 Rhys ap Tewdwr was killed by the Normans of Brycheiniog. The Brut put it in one line: ‘and then fell the kingdom of the Britons’.[[cite:b3e-brut-1091,b3e-lloyd-398]] Within little more than a week Cadwgan was in Dyfed, hoping, as Lloyd saw it, that the fall of his rival would raise up Powys.[[cite:b3e-lloyd-400]]",
        "It was the Normans who gained. In July Earl Roger of Montgomery came down from Arwystli into Ceredigion and built a castle near the mouth of the Teifi, and from there his men poured into Dyfed.[[cite:b3e-lloyd-400]] About this time Cadwgan married the daughter of his Norman neighbour Picot de Sai, the lord of Clun, as a guard for his own border.[[cite:d1r-cadwgan-dwb]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, king of Deheubarth",
        "## The rising of 1094",
        "Lloyd called the years 1093 to 1099 the crisis of the Norman attempt to conquer Wales.[[cite:b3e-lloyd-400]] In 1094, while William Rufus was in Normandy, the Welsh rose. In Gwynedd every castle the earl of Chester had built west of the Conwy was taken, and Môn was won back.[[cite:b3e-lloyd-403]]",
        "A Norman army came to win them back, and Cadwgan met it. The Brut says that he attacked them and put them to flight with great slaughter, ‘and that battle was fought in the wood of Yspwys’.[[cite:b3e-brut-1092]] Nobody now knows where Coed Yspwys was, but the victory was his.[[cite:b3e-lloyd-403,d1r-cadwgan-dwb]]",
        "The rising spread. At the end of the year the Welsh threw down the castles of Ceredigion and Dyfed, all but Pembroke and Rhyd-y-gors.[[cite:b3e-brut-1092]] In 1095 the border castle of Montgomery was taken. The king himself came into Wales that autumn, but the Welsh drew their cattle into Môn and Eryri, struck at his army from the woods, and sent him back to Chester without having checked the storm.[[cite:b3e-lloyd-403]]",
        "-> event-the-welsh-rise-against-the-normans.html | The Welsh rise against the Normans, 1094",
        "-> battle-montgomery-castle-taken.html | Montgomery Castle taken, 1095",
        "## Pembroke and Môn",
        "In 1096 Cadwgan’s war band, his teulu, went south with Uchtryd ab Edwin and Hywel ap Goronwy to Pembroke, the last Norman hold in the west. They took its cattle, ravaged the country round it and came home with great booty.[[cite:b3e-brut-1094,b3e-lloyd-407]] The castle held out, and Lloyd counted that failure the turning point of the rising in the south.[[cite:b3e-lloyd-407]]",
        "-> battle-the-siege-of-pembroke.html | The siege of Pembroke, 1096",
        "In 1098 the two earls named Hugh, of Chester and of Shrewsbury, came against Gwynedd by sea. Cadwgan went to Môn to stand with Gruffudd ap Cynan, king of Gwynedd; the History of Gruffudd ap Cynan calls him Gruffudd’s son-in-law. They had hired sixteen ships from Ireland, but the earls bought the fleet over, and the two kings crossed to Ireland in a small boat.[[cite:b3e-hgc-9,d1r-cadwgan-dwb]]",
        "Then a fleet from Norway came into the strait. Its king, Magnus, wounded Earl Hugh of Shrewsbury with his own hand, and the Normans fell back.[[cite:b3e-brut-1096,b3e-hgc-9]] The next year Cadwgan and Gruffudd came home and made peace. ‘Cadwgan, son of Bleddyn, took Ceredigion and a portion of Powys,’ the Brut says, ‘and Gruffudd obtained Mona.’[[cite:b3e-brut-1096,k3-brut-late11]]",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, king of Gwynedd",
        "-> battle-the-menai-1098.html | The Menai, 1098",
        "## King of Powys and Ceredigion",
        "Cadwgan held his lands now from Robert of Bellême, the new earl of Shrewsbury.[[cite:d1r-cadwgan-dwb]] When the Montgomery family rose against Henry I in 1102 he was drawn in with them, but when the earl fell in 1103 Cadwgan kept his lands.[[cite:d1r-cadwgan-dwb]]",
        "With the earl gone, Cadwgan stood stronger. When Hywel ap Goronwy, lord of Ystrad Tywi, was killed in 1106, Lloyd wrote that one possible rival to him had been removed, and that in the north he was ‘even more securely established’.[[cite:pb-lloyd-416]] Uchtryd ab Edwin became his man and held Meirionnydd and Cyfeiliog from him, promising to be faithful and to help him against all his enemies. Lloyd took it for the first bond of its kind in Welsh history.[[cite:pb-lloyd-416]]",
        "He kept a royal court. The Brut remembers ‘that feast he made at Christmas in honour of God’.[[cite:me-brut-ithel]]",
        "## The last years",
        "His last years were troubled by quarrels within the house of Powys.[[cite:d1r-cadwgan-dwb]] In 1109 his son Owain came by night to the castle of Cenarth Bychan and carried off Nest, daughter of Rhys ap Tewdwr and wife of Gerald of Windsor.[[cite:pb-lloyd-418,g04-dwb-owaincad]] Henry I’s anger fell on the father. Cadwgan and Owain got away in a ship from Aberdyfi, and for a time Cadwgan was left only the land he held through his wife.[[cite:b3e-brut-1106,d1r-cadwgan-dwb]]",
        "He won Ceredigion back, but lost it again in 1110, and the king gave it to Gilbert fitz Richard, who built castles at the mouth of the Ystwyth and at Cardigan. For a while the king of Powys lived as a pensioner of the English crown, with no land of his own.[[cite:d1r-cadwgan-dwb,b3e-brut-1106]]",
        "-> person-nest.html | Nest, daughter of Rhys ap Tewdwr",
        "His fortune turned once more. In 1111 his brother Iorwerth was killed by their nephew Madog ap Rhiryd, and the king gave Cadwgan back southern Powys. He went to Welshpool, then called Trallwng Llywelyn, meaning to build a castle there. In the same year Madog came upon him there and killed him.[[cite:d1r-cadwgan-dwb]]",
        "-> place-powis.html | Powis Castle, Welshpool",
        "## His sons and his line",
        "His son Owain followed him as king in Powys. After Henry I’s great expedition of 1114 Owain went with the king to Normandy and was knighted there, and he was killed in 1116 while campaigning in the south.[[cite:g04-dwb-owaincad,b3f-brut-1114]] Cadwgan left six other sons: Madog, Einion, Morgan and Maredudd, and Henry and Gruffudd, the sons of his Norman wife.[[cite:d1r-cadwgan-dwb]]",
        "His brother Maredudd ap Bleddyn outlived him, and Maredudd’s son Madog ap Maredudd, who followed his father in 1132, was the last of the line to rule as king over the whole of Powys.[[cite:pm-madogm-dwb]] So the dynasty of Bleddyn, which Cadwgan had defended through the worst of the Norman storm, held Powys until the fourteenth century.[[cite:b3e-lloyd-376]]",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, last king of all Powys",
        "## How he is remembered",
        "Cadwgan’s war was fought in the years that decided whether the Welsh would keep their own rulers. By 1099, Lloyd wrote, it had been decreed that North Wales was to keep its Welsh kings and its independence.[[cite:b3e-lloyd-400]] Cadwgan, with Gruffudd ap Cynan, did much to make it so.",
        "The English saw it too. The Anglo-Saxon Chronicle, written by his enemies, called Cadwgan in 1097 the ‘worthiest’ of the Welsh leaders, and the Dictionary of Welsh Biography judges his record as a ruler one that does him credit.[[cite:d1r-cadwgan-dwb]]",
        "-> kings-powys.html | The kings of Powys",
        "-> era-kings.html | The Age of Kings 800 – 1100",
    ],
    cy=[
        "Cadwgan ap Bleddyn oedd brenin Powys yn y blynyddoedd caletaf a welsai teyrnasoedd Cymru hyd hynny, pan ddaeth y Normaniaid a gipiodd Loegr mewn pum mlynedd dros y ffin i gipio Cymru hefyd. Am bron chwarter canrif bu’n eu hymladd, yn gwneud cytundeb â hwy ac yn eu hymladd eto. Gorchfygodd fyddin Normanaidd mewn brwydr yn 1094, safodd wrth ochr Gruffudd ap Cynan i amddiffyn Môn, a rheolodd Geredigion yn ogystal â Phowys. Galwodd cronicl Saesneg o’i oes ei hun ef y mwyaf teilwng o arweinwyr Cymru.[[cite:d1r-cadwgan-dwb,b3e-lloyd-403]]",
        "|| Enw | Cadwgan ap Bleddyn[[cite:d1r-cadwgan-dwb]]",
        "|| Tad | Bleddyn ap Cynfyn, brenin Gwynedd a Phowys[[cite:d1r-cadwgan-dwb,b3e-lloyd-376]]",
        "|| Teyrnas | Powys, gyda Cheredigion o 1099[[cite:d1r-cadwgan-dwb,b3e-brut-1096]]",
        "|| Buddugoliaeth fawr | Coed Yspwys, 1094[[cite:b3e-brut-1092,b3e-lloyd-403]]",
        "|| Gwraig | Merch Picot de Sai, arglwydd Clun[[cite:d1r-cadwgan-dwb]]",
        "|| Meibion | Owain, Madog, Einion, Morgan, Maredudd, Henry a Gruffudd[[cite:d1r-cadwgan-dwb]]",
        "|| Bu farw | 1111, yn y Trallwng[[cite:d1r-cadwgan-dwb]]",
        "## Mab i Fleddyn",
        "Cadwgan oedd ail fab Bleddyn ap Cynfyn.[[cite:d1r-cadwgan-dwb]] Bu ei dad yn rheoli Gwynedd a Phowys am ddeuddeng mlynedd ac, yng ngeiriau J. E. Lloyd, ‘nid yn ddiglod’. Rhoddodd Lloyd Fleddyn ymhlith brenhinoedd addfwyn ac uchelfryd llinach Hywel Dda. Roedd yn un o’r ychydig iawn o reolwyr Cymru y gwyddys iddynt ddiwygio cyfreithiau Hywel, a sefydlodd linach ym Mhowys a barhaodd hyd y bedwaredd ganrif ar ddeg.[[cite:b3e-lloyd-376]]",
        "Lladdwyd Bleddyn yn 1075 gan Rys ab Owain a gwŷr mawr Ystrad Tywi. Galarodd y cronicl amdano fel y gŵr a gynhaliodd yn urddasol, ar ôl ei frawd Gruffudd, holl deyrnas y Brytaniaid.[[cite:b3e-brut-1073,b3e-lloyd-376]] Tyfodd ei feibion gyda’r cof hwnnw, a chyda hen lys brenhinol Powys ym Mathrafal, uwchben Meifod yng nghalon y deyrnas, lle gallai ei thywysogion gael lloches yn eu hangen mwyaf.[[cite:t3b-lloyd-caereinion]]",
        "-> person-bleddyn-ap-cynfyn.html | Bleddyn ap Cynfyn, ei dad",
        "## Y rhyfel am y de",
        "Daw Cadwgan i’r cofnodion gyntaf yn 1088. Gyda’i frodyr Madog a Rhiryd trawodd ar Ddeheubarth a gyrru ei brenin, Rhys ap Tewdwr, o’i deyrnas i Iwerddon.[[cite:d1r-cadwgan-dwb,b3e-brut-1087]] Daeth Rhys yn ôl bron ar unwaith gyda llynges o Iwerddon. Yn y frwydr a ddilynodd, a elwir yn y Brut yn Llych Crei, lladdwyd Madog a Rhiryd, a dihangodd Cadwgan â’i fywyd.[[cite:b3e-brut-1087,b3e-lloyd-398]]",
        "Yn wythnos y Pasg 1093 lladdwyd Rhys ap Tewdwr gan Normaniaid Brycheiniog. Dywedodd y Brut y cyfan mewn un llinell: ‘Ac yna y dygwydawd teyrnas y Brytanyeit’.[[cite:b3e-brut-1091,b3e-lloyd-398]] O fewn ychydig dros wythnos roedd Cadwgan yn Nyfed, yn gobeithio, fel y gwelai Lloyd, y byddai cwymp ei wrthwynebydd yn codi Powys.[[cite:b3e-lloyd-400]]",
        "Y Normaniaid a enillodd. Ym mis Gorffennaf daeth yr iarll Roger o Drefaldwyn i lawr o Arwystli i Geredigion a chodi castell ger aber Teifi, ac oddi yno llifodd ei wŷr i Ddyfed.[[cite:b3e-lloyd-400]] Tua’r adeg honno priododd Cadwgan ferch ei gymydog Normanaidd Picot de Sai, arglwydd Clun, i warchod ei ffin ei hun.[[cite:d1r-cadwgan-dwb]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin Deheubarth",
        "## Gwrthryfel 1094",
        "Galwodd Lloyd y blynyddoedd 1093 hyd 1099 yn argyfwng ymgais y Normaniaid i oresgyn Cymru.[[cite:b3e-lloyd-400]] Yn 1094, tra oedd Gwilym Rufus yn Normandi, cododd y Cymry. Yng Ngwynedd cipiwyd pob castell a godasai iarll Caer i’r gorllewin o afon Conwy, ac enillwyd Môn yn ôl.[[cite:b3e-lloyd-403]]",
        "Daeth byddin Normanaidd i’w hennill yn ôl, a Chadwgan a’i cyfarfu. Dywed y Brut iddo ymosod arnynt a’u gyrru ar ffo gyda lladdfa fawr, a bod y frwydr honno wedi ei hymladd ‘ygkoet Yspwys’.[[cite:b3e-brut-1092]] Ni ŵyr neb heddiw ble roedd Coed Yspwys, ond ef biau’r fuddugoliaeth.[[cite:b3e-lloyd-403,d1r-cadwgan-dwb]]",
        "Lledodd y gwrthryfel. Ar ddiwedd y flwyddyn bwriodd y Cymry i lawr gestyll Ceredigion a Dyfed, pob un ond Penfro a Rhyd-y-gors.[[cite:b3e-brut-1092]] Yn 1095 cipiwyd castell Trefaldwyn ar y ffin. Daeth y brenin ei hun i Gymru’r hydref hwnnw, ond tynnodd y Cymry eu gwartheg i Fôn ac Eryri, taro ar ei fyddin o’r coedydd, a’i yrru’n ôl i Gaer heb iddo atal y storm o gwbl.[[cite:b3e-lloyd-403]]",
        "-> event-the-welsh-rise-against-the-normans.html | Y Cymry yn codi yn erbyn y Normaniaid, 1094",
        "-> battle-montgomery-castle-taken.html | Cipio castell Trefaldwyn, 1095",
        "## Penfro a Môn",
        "Yn 1096 aeth teulu Cadwgan, ei osgordd ryfel, i’r de gydag Uchtryd ab Edwin a Hywel ap Goronwy i Benfro, yr olaf o gaerau’r Normaniaid yn y gorllewin. Cymerasant ei wartheg, anrheithio’r wlad o’i chwmpas a dod adref ag ysbail fawr.[[cite:b3e-brut-1094,b3e-lloyd-407]] Daliodd y castell, a chyfrifai Lloyd y methiant hwnnw’n drobwynt y gwrthryfel yn y de.[[cite:b3e-lloyd-407]]",
        "-> battle-the-siege-of-pembroke.html | Gwarchae Penfro, 1096",
        "Yn 1098 daeth y ddau iarll o’r enw Hugh, iarll Caer ac iarll Amwythig, yn erbyn Gwynedd dros y môr. Aeth Cadwgan i Fôn i sefyll gyda Gruffudd ap Cynan, brenin Gwynedd; mae Hanes Gruffudd ap Cynan yn ei alw’n fab-yng-nghyfraith i Ruffudd. Roeddent wedi cyflogi un llong ar bymtheg o Iwerddon, ond prynodd yr ieirll y llynges drosodd, a chroesodd y ddau frenin i Iwerddon mewn cwch bach.[[cite:b3e-hgc-9,d1r-cadwgan-dwb]]",
        "Yna daeth llynges o Norwy i’r culfor. Clwyfodd ei brenin, Magnus, yr iarll Hugh o Amwythig â’i law ei hun, a chiliodd y Normaniaid.[[cite:b3e-brut-1096,b3e-hgc-9]] Y flwyddyn wedyn daeth Cadwgan a Gruffudd adref a gwneud heddwch. ‘Cymerodd Cadwgan fab Bleddyn Geredigion a rhan o Bowys,’ medd y Brut, ‘a chafodd Gruffudd Fôn.’[[cite:b3e-brut-1096,k3-brut-late11]]",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, brenin Gwynedd",
        "-> battle-the-menai-1098.html | Y Fenai, 1098",
        "## Brenin Powys a Cheredigion",
        "Daliai Cadwgan ei diroedd yn awr gan Robert de Bellême, iarll newydd Amwythig.[[cite:d1r-cadwgan-dwb]] Pan gododd teulu Montgomery yn erbyn Harri I yn 1102 tynnwyd ef i mewn gyda hwy, ond pan gwympodd yr iarll yn 1103 cadwodd Cadwgan ei diroedd.[[cite:d1r-cadwgan-dwb]]",
        "Gyda’r iarll wedi mynd, safai Cadwgan yn gryfach. Pan laddwyd Hywel ap Goronwy, arglwydd Ystrad Tywi, yn 1106, ysgrifennodd Lloyd fod un gwrthwynebydd posibl iddo wedi ei symud, a’i fod yn y gogledd ‘wedi ei sefydlu’n fwy diogel fyth’.[[cite:pb-lloyd-416]] Daeth Uchtryd ab Edwin yn ŵr iddo a dal Meirionnydd a Chyfeiliog ganddo, gan addo bod yn ffyddlon iddo a’i helpu yn erbyn ei holl elynion. Cymerai Lloyd mai hwn oedd y cwlwm cyntaf o’i fath yn hanes Cymru.[[cite:pb-lloyd-416]]",
        "Cadwai lys brenhinol. Mae’r Brut yn cofio’r wledd a wnaeth adeg y Nadolig er anrhydedd i Dduw.[[cite:me-brut-ithel]]",
        "## Y blynyddoedd olaf",
        "Blinwyd ei flynyddoedd olaf gan gwerylon o fewn tŷ Powys.[[cite:d1r-cadwgan-dwb]] Yn 1109 daeth ei fab Owain liw nos i gastell Cenarth Bychan a chipio Nest, merch Rhys ap Tewdwr a gwraig Gerald o Windsor.[[cite:pb-lloyd-418,g04-dwb-owaincad]] Syrthiodd llid Harri I ar y tad. Dihangodd Cadwgan ac Owain mewn llong o Aberdyfi, ac am gyfnod ni adawyd i Gadwgan ond y tir a ddaliai drwy ei wraig.[[cite:b3e-brut-1106,d1r-cadwgan-dwb]]",
        "Enillodd Geredigion yn ôl, ond fe’i collodd eto yn 1110, a rhoddodd y brenin hi i Gilbert fitz Richard, a gododd gestyll wrth aber Ystwyth ac yn Aberteifi. Am gyfnod bu brenin Powys yn byw ar bensiwn coron Lloegr, heb dir o gwbl yn eiddo iddo.[[cite:d1r-cadwgan-dwb,b3e-brut-1106]]",
        "-> person-nest.html | Nest, merch Rhys ap Tewdwr",
        "Trodd ei ffawd unwaith eto. Yn 1111 lladdwyd ei frawd Iorwerth gan eu nai Madog ap Rhiryd, a rhoddodd y brenin dde Powys yn ôl i Gadwgan. Aeth i’r Trallwng, a elwid bryd hynny yn Drallwng Llywelyn, gan fwriadu codi castell yno. Yn yr un flwyddyn daeth Madog arno yno a’i ladd.[[cite:d1r-cadwgan-dwb]]",
        "-> place-powis.html | Castell Powis, y Trallwng",
        "## Ei feibion a’i linach",
        "Dilynodd ei fab Owain ef yn frenin ym Mhowys. Wedi ymgyrch fawr Harri I yn 1114 aeth Owain gyda’r brenin i Normandi a’i urddo’n farchog yno, a lladdwyd ef yn 1116 wrth ymgyrchu yn y de.[[cite:g04-dwb-owaincad,b3f-brut-1114]] Gadawodd Cadwgan chwe mab arall: Madog, Einion, Morgan a Maredudd, a Henry a Gruffudd, meibion ei wraig Normanaidd.[[cite:d1r-cadwgan-dwb]]",
        "Bu ei frawd Maredudd ap Bleddyn fyw ar ei ôl, a mab Maredudd, Madog ap Maredudd, a ddilynodd ei dad yn 1132, oedd yr olaf o’r llinach i deyrnasu’n frenin ar Bowys gyfan.[[cite:pm-madogm-dwb]] Felly daliodd llinach Bleddyn, a amddiffynnodd Cadwgan drwy waethaf storm y Normaniaid, Bowys hyd y bedwaredd ganrif ar ddeg.[[cite:b3e-lloyd-376]]",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, brenin olaf Powys gyfan",
        "## Sut y’i cofir",
        "Ymladdwyd rhyfel Cadwgan yn y blynyddoedd a benderfynodd a fyddai’r Cymry’n cadw eu rheolwyr eu hunain. Erbyn 1099, ysgrifennodd Lloyd, roedd wedi ei bennu fod Gogledd Cymru i gadw ei brenhinoedd Cymreig a’i hannibyniaeth.[[cite:b3e-lloyd-400]] Gwnaeth Cadwgan, gyda Gruffudd ap Cynan, lawer i sicrhau hynny.",
        "Gwelai’r Saeson hynny hefyd. Galwodd y Cronicl Eingl-Sacsonaidd, a ysgrifennwyd gan ei elynion, Gadwgan yn 1097 y ‘mwyaf teilwng’ o arweinwyr Cymru, ac mae’r Bywgraffiadur Cymreig yn barnu ei hanes fel rheolwr yn un sy’n dwyn clod iddo.[[cite:d1r-cadwgan-dwb]]",
        "-> kings-powys.html | Brenhinoedd Powys",
        "-> era-kings.html | Oes y Brenhinoedd 800 – 1100",
    ],
)
