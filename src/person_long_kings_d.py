"""The fuller person pages of three twelfth-century Welsh lords, from the Dictionary of Welsh Biography research of day 13
(21 December 2026, _research/day13/): Iorwerth Drwyndwn (died about 1174), father of Llywelyn Fawr; Rhodri ab Owain
Gwynedd (died 1195), lord of Anglesey and Arfon; and Morgan ab Owain (died 1158), lord of Gwynllŵg and Caerleon. Same
format as src/person_long.py; their P(...) entries are in src/people2zj.py, their In Brief boxes in src/inbrief_d13a.py
and their questions in src/faq_d13a.py. Era "medieval" (the Age of Princes), like Owain Gwynedd and Ifor Bach.

Sources (new keys d13a-*): Thomas Jones Pierce's Dictionary articles on Iorwerth Drwyndwn and Rhodri ab Owain, and R. T.
Jenkins's Dictionary article on MORGAN ap HYWEL, which carries the note on his family that covers Morgan ab Owain (he has
no article of his own), each with its Cymraeg article. Beside them, chips already checked by earlier threads and kept in
other files: J. E. Lloyd's History of Wales (t3d-, f24a-, b3f-, gfd-, cb18-, cb25-, f22b-, w3a-, w3b-, t1217a7- keys),
Brut y Tywysogion (b3f-brut-1194, cb18-brut-caerleon), Gerald's Itinerary (g2a-itin-gwynedd,
bk-glastonbury-grave-1191-hoare), Sir John Wynn (dw-wynn-iorwerth, e8a-gwydir-chapel), Thomas Pennant (dw-pennant,
gfd-pennant), Samuel Lewis (f16b-, f25a-lewis-pennant), Cadw, Coflein, Monastic Wales, the Lives of the British Saints and
the Myvyrian Archaiology.
Left out (no source beside Wikipedia, or house rules): any birth year; the name of the daughter of the Lord Rhys whom
Rhodri married; the reason for the quarrel in which Morgan ab Owain was killed; Gerald's age-slip about the young Llywelyn.
"""
from refs import BRUT_Y_TYWYSOGYON, GERALD, CADW, COFLEIN, JOHN_DAVIES
from refs2 import LLOYD, DWB, BARING
from person_long_common import src

CITES, LONG = {}, {}

CITES["d13a-iorw"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "IORWERTH DRWYNDWN (The Flat-nosed) (died probably c. 1174), prince of Gwynedd",
    "Thomas Jones Pierce, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Thomas Jones Pierce, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "Elder son of Owain Gwynedd by Gwladus, daughter of Llywarch ap Trahaearn; he married a princess of Powys, Marared, "
    "daughter of Madog ap Maredudd, and their one son was the future Llywelyn ap Iorwerth; in the partition of his "
    "father’s lands he received Arfon and Nanconwy; he then disappears from view, dying about the time his "
    "half-brother Dafydd took power in Upper Gwynedd in 1174. Sources: J. E. Lloyd, A History of Wales (1911).",
    "Mab hŷn Owain Gwynedd a Gwladus ferch Llywarch ap Trahaearn; priododd dywysoges o Bowys, Marared ferch Madog ap "
    "Maredudd, a’u hunig fab oedd Llywelyn Fawr; pan rannwyd tiroedd ei dad cafodd Arfon a Nantconwy; "
    "wedi hynny diflanna o’r hanes, gan farw tua’r adeg y cipiodd ei hanner brawd Dafydd yr awenau yng Ngwynedd Uwch "
    "Conwy yn 1174. Ffynonellau: J. E. Lloyd, A History of Wales (1911).",
    url="https://biography.wales/article/s-IORW-DRW-1174", lang=None)
CITES["d13a-iorw"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-IORW-DRW-1174"

CITES["d13a-rhod"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "RHODRI ab OWAIN (died 1195), a prince of Gwynedd",
    "Thomas Jones Pierce, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Thomas Jones Pierce, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "Son of Owain Gwynedd by Christina and younger brother of Dafydd ab Owain Gwynedd; his share of Owain’s lands lay in "
    "Anglesey and Arfon, from which his nephews Gruffudd and Maredudd, sons of Cynan, drove him in 1190; in 1193 he held "
    "Anglesey again for a time with a Manx force, having agreed to marry a daughter of Reginald, king of Man; he died in "
    "1195 and was buried, it is said, at Holyhead; he had earlier married a daughter of the Lord Rhys; his son Gruffudd "
    "left no heirs. Sources: J. E. Lloyd, A History of Wales (1911); Oxford Dictionary of National Biography.",
    "Mab Owain Gwynedd a Christina, a brawd iau Dafydd; roedd ei gyfran o diroedd Owain ym Môn ac Arfon, ac fe’i "
    "gyrrwyd oddi yno yn 1190 gan ei neiaint Gruffudd a Maredudd, meibion Cynan; yn 1193 adenillodd Fôn dros dymor gyda "
    "llu o Ynys Manaw, wedi ymrwymo i briodi merch i Reginald, brenin Manaw; bu farw yn 1195 a’i gladdu, meddir, yng "
    "Nghaergybi; roedd wedi priodi’n gynharach ferch i’r Arglwydd Rhys; ni adawodd ei fab Gruffudd etifeddion. "
    "Ffynonellau: J. E. Lloyd, A History of Wales (1911); Oxford Dictionary of National Biography.",
    url="https://biography.wales/article/s-RHOD-ABO-1195", lang=None)
CITES["d13a-rhod"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-RHOD-ABO-1195"

CITES["d13a-morg"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "MORGAN ap HYWEL (fl. 1210-1248), Welsh lord of Gwynllwg or Caerleon",
    "Robert Thomas Jenkins, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Robert Thomas Jenkins, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "The article carries a note on the whole family, from Lloyd’s History of Wales: Caradog ap Gruffudd, grandson of "
    "Rhydderch ap Iestyn, was killed at Mynydd Carn in 1081; by 1140 his son Owain ap Caradog was in Gwynllŵg; in 1154 "
    "Owain’s son Morgan ab Owain was recognised by Henry II as lord of Caerleon, and this Morgan was killed by Ifor Bach "
    "in 1158; his brother Iorwerth ab Owain followed him, lost Caerleon in 1171, took it again in 1173 and had it back "
    "by 1175 through his friendship with the Lord Rhys; Iorwerth’s son Hywel held castles for the king in 1184–5; "
    "Hywel’s son Morgan ap Hywel lost Caerleon to William Marshal in 1217, kept Machen castle and died a little before "
    "15 March 1248; the lordship passed in the end to the Clares and the Mortimers.",
    "Mae’r erthygl yn cynnwys nodyn ar yr holl deulu, o History of Wales Lloyd: lladdwyd Caradog ap Gruffudd, ŵyr "
    "Rhydderch ap Iestyn, ym mrwydr Mynydd Carn yn 1081; erbyn 1140 roedd ei fab Owain ap Caradog yng Ngwynllŵg; yn 1154 "
    "cydnabuwyd Morgan ab Owain, mab Owain, gan Harri II yn arglwydd Caerllion, a’r Morgan hwn a laddwyd gan Ifor Bach "
    "yn 1158; fe’i dilynwyd gan ei frawd Iorwerth ab Owain, a gollodd Gaerllion yn 1171, a’i cipiodd yn ôl yn 1173 ac a’i cafodd "
    "drachefn erbyn 1175 drwy ei gyfeillgarwch â’r Arglwydd Rhys; daliai Hywel, mab Iorwerth, gestyll i’r brenin yn "
    "1184–5; collodd Morgan ap Hywel, mab Hywel, Gaerllion i William Marshal yn 1217, cadwodd gastell Machen a bu farw "
    "ychydig cyn 15 Mawrth 1248; aeth yr arglwyddiaeth yn y pen draw i’r Clariaid a’r Mortimeriaid.",
    url="https://biography.wales/article/s-MORG-APH-1210", lang=None)
CITES["d13a-morg"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-MORG-APH-1210"


LONG["iorwerth-drwyndwn"] = dict(
    refs=[DWB, LLOYD, GERALD, BARING, CADW, COFLEIN, JOHN_DAVIES],
    en=[
        "Iorwerth Drwyndwn was the eldest son of Owain Gwynedd, the great king of Gwynedd, and the father of Llywelyn ab Iorwerth, Llywelyn Fawr, who would rule most of Wales. When his father’s lands were shared out after 1170 he became lord of Arfon and of Nant Conwy, with its home at Dolwyddelan, and a court poet of the day mourned him as ‘ruler of Arfon’. He died about 1174, when his only son was still a baby. His byname, Trwyndwn, means ‘the flat-nosed’.[[cite:d13a-iorw,t3d-lloyd-iorwerth]]",
        "|| Name | Iorwerth ab Owain Gwynedd, called Iorwerth Drwyndwn[[cite:d13a-iorw,t3d-lloyd-iorwerth]]",
        "|| Father | Owain Gwynedd, king of Gwynedd[[cite:d13a-iorw,g04-dwb-owaingwynedd]]",
        "|| Mother | Gwladus, daughter of Llywarch ap Trahaearn of Arwystli[[cite:d13a-iorw,w3b-lloyd2-poets]]",
        "|| Wife | Marared, daughter of Madog ap Maredudd, king of Powys[[cite:d13a-iorw,pm-madogm-dwb]]",
        "|| Son | Llywelyn ab Iorwerth, Llywelyn Fawr, born in 1173[[cite:d13a-iorw,t3a-lloyd-llywelyn-young]]",
        "|| Lands | Arfon, and Nant Conwy with Dolwyddelan[[cite:d13a-iorw,t3d-lloyd-iorwerth]]",
        "|| Died | About 1174[[cite:d13a-iorw]]",
        "|| Grave | Llandudclud, now Penmachno, at the head of the Conwy valley[[cite:t3d-lloyd-iorwerth,sp-tudclyd-seisyll]]",
        "## The Eldest Son of Owain Gwynedd",
        "Iorwerth was born into the royal house of Aberffraw. His father, Owain Gwynedd, was the second son of Gruffudd ap Cynan, and between 1120 and 1130 he led the armies of Gwynedd for his ageing father, adding Meirionnydd, Rhos, Rhufoniog and Dyffryn Clwyd to the kingdom. In 1136 he shared in the great victory at Crug Mawr near Cardigan, and the next year he became king.[[cite:g04-dwb-owaingwynedd,n187-dwb-owain]]",
        "Owain took Mold in 1146 and Tegeingl and Iâl in 1149. After Henry II marched into North Wales in 1157 he did homage, and after the rising of 1165 he threw down the royal castles of Tegeingl and set the power of Aberffraw along the Dee estuary once more. He died on 28 November 1170 and was buried in Bangor cathedral. The Dictionary of Welsh Biography credits much of the progress of the arts of peace and war in twelfth-century Wales to ‘Owain the Great’.[[cite:g04-dwb-owaingwynedd,n187-dwb-owain]]",
        "Owain’s first wife was Gwladus, daughter of Llywarch ap Trahaearn of Arwystli, and she was the mother of Iorwerth and of his brother Maelgwn. By his second wife, his cousin Christina, Owain had Dafydd and Rhodri. Among his other sons were Hywel, the warrior poet, whose mother Pyfog was Irish, and Cynan.[[cite:d13a-iorw,w3b-lloyd2-poets,b3f-lloyd-1170]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, his father",
        "## A Princess of Powys",
        "Iorwerth married a princess of the neighbouring kingdom. His wife was Marared, daughter of Madog ap Maredudd, king of Powys.[[cite:d13a-iorw]] Madog was the last of his line to rule the whole of Powys. He came to the throne in 1132, he defended his kingdom against Owain Gwynedd himself, and he was buried at St Tysilio’s church at Meifod, the mother church of Powys.[[cite:pm-madogm-dwb]]",
        "Madog’s court was a home of poetry. Cynddelw Brydydd Mawr, the leading court poet of the age, was his chief poet, and from that court came his praise of Efa, Madog’s daughter, and his eighteen englynion of lament for Madog and his son Llywelyn.[[cite:g1a-dwb-cynddelw]] The marriage joined two royal houses, and the poets did not forget it. Prydydd y Moch later called Iorwerth’s son ‘wyr ywein’, grandson of Owain, and also ‘wyr madawc’, grandson of Madog.[[cite:g3a-lloyd-llywelyn]]",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, his father-in-law",
        "## The Sharing of Gwynedd",
        "When Owain Gwynedd died at the end of 1170, his realm was shared among his sons. First came a struggle, and before the year was out Hywel, the poet prince, fell in battle near Pentraeth in Anglesey. After that, J. E. Lloyd wrote, ‘peace reigned in Gwynedd for a season’, and the sons of Owain agreed on a partition of their father’s lands.[[cite:b3f-lloyd-1170]]",
        "In that partition Iorwerth received Arfon and Nant Conwy.[[cite:d13a-iorw]] An elegy for him by the court poet Seisyll Bryffwrch styles him ‘ruler of Arfon’, and Lloyd found good ground for the tradition that he held the commote of Nant Conwy with its castle of Dolwyddelan.[[cite:t3d-lloyd-iorwerth,f24a-lloyd2-pentraeth]] Sir John Wynn of Gwydir, writing about 1600, gave his share as the hundreds of Nanconwy and Ardudwy.[[cite:dw-wynn-iorwerth]]",
        "His brother Maelgwn received Anglesey, and Cynan, as Lloyd judged, held Ardudwy, Eifionydd and Meirionnydd, which his sons held after him. When Owain’s brother Cadwaladr died on the night of 29 February 1172, his lands were added to the share.[[cite:f24a-lloyd2-pentraeth]]",
        "## Dolwyddelan",
        "Nant Conwy is the upland country of the upper Conwy and its side valleys, and its royal home was Dolwyddelan. Sir John Wynn wrote that Iorwerth ‘dwelled at the castle of Dolwyddelan, where it is thought credible his son Llewelyn the Great, or prince Llewelyn, was borne, whose mother was Maryett the daughter of Madog ap Meredydd prince of Powys’.[[cite:dw-wynn-iorwerth]]",
        "Thomas Pennant, who toured Wales in the 1770s, described Dolwyddelan as standing in a rocky valley watered by the Lledr, under ‘the great bending mountain Siabod’, on a high rock that falls sheer on one side. He wrote: ‘Jorwerth Drwyndwn made this place his residence; and here is said to have been born his son, Llewelyn the Great’.[[cite:dw-pennant]] The stone castle that stands there now was begun in the early thirteenth century by that same son, Llywelyn ab Iorwerth, as one of three castles to guard the passes into Eryri, with Dolbadarn and Castell y Bere.[[cite:lp-dolbadarn-coflein]]",
        "-> place-dolwyddelan.html | Dolwyddelan Castle",
        "## The Birth of Llywelyn",
        "Iorwerth and Marared had one son, Llywelyn, born early in 1173.[[cite:d13a-iorw,t3a-lloyd-llywelyn-young]] Iorwerth died while the boy was still an infant, and Llywelyn was taken for safety from his first home at Dolwyddelan to his mother’s land of Powys. There, as he grew up, he learnt of the inheritance that was his by right.[[cite:t3a-lloyd-llywelyn-young,n187-dwb-llywelyn]]",
        "Those were hard years in Gwynedd. In 1173 Dafydd drove Maelgwn out of Anglesey; Maelgwn went to Ireland, came back later that year and was made a prisoner.[[cite:g04-dwb-maelgwnab]] Iorwerth died about the time that Dafydd took power in Upper Gwynedd, in 1174.[[cite:d13a-iorw]]",
        "## Pennant Melangell",
        "One account of his last days belongs to Pennant Melangell, at the head of the Tanat valley in the Berwyn hills. Samuel Lewis, in his Topographical Dictionary of Wales of 1849, wrote that Iorwerth Drwyndwn, eldest son of Owain Gwynedd, fled there for shelter, and that he died not far away, at a place called Bwlch Croes Iorwerth.[[cite:f16b-lewis-pennant,f25a-lewis-pennant]]",
        "The valley was a place of refuge. In the story of the saint, Melangell lived fifteen years among the hills of Pennant, and when Brochwel Ysgithrog, king of Powys, chased a hare into her thicket, she sheltered it under her robe and his hounds would not go near. Brochwel gave her the land as a sanctuary for ever.[[cite:g64-lbs-melangell,g29-lewis-pennant]] Her shrine, a fine Norman monument of 1160–70, was new in Iorwerth’s own lifetime, and the church that held it was built by Rhirid Flaidd, who died in 1189.[[cite:g63-cadw-melangell]]",
        "Two worn stone figures lie at the church. Local tradition, as Lewis recorded it, holds one to be Iorwerth Drwyndwn and the other Melangell herself.[[cite:f25a-lewis-pennant,f16b-lewis-pennant]]",
        "-> place-pennantmelangell.html | Pennant Melangell",
        "-> person-melangell.html | Saint Melangell",
        "## The Grave at Penmachno",
        "The poet who mourned him names another resting place. Seisyll Bryffwrch’s elegy for Iorwerth son of Owain speaks of earth and stone at ‘Llan dutchyd’, and ends with the words ‘Rhwyf Arfon Iorwerth fab Ewain’, ‘ruler of Arfon, Iorwerth son of Owain’.[[cite:sp-tudclyd-seisyll,t3d-lloyd-iorwerth]] Lloyd took Llandudclud to be the church at the head of the Conwy valley now known as Penmachno, where Iorwerth’s grave is said to be.[[cite:t3d-lloyd-iorwerth]]",
        "Penmachno is the only church dedicated to Saint Tudclyd, one of the sons of Seithennin of Maes Gwyddno, whose low lands were drowned under Cardigan Bay, and a brother of Saint Tudno. The Lives of the British Saints notes that Seisyll Bryffwrch’s elegy on Iorwerth Drwyndwn calls the church ‘Llan dutchyd’.[[cite:sp-tudclyd-lbs]] So the poet of his own day placed his lord in the church of his own lordship, among the mountains of Nant Conwy.",
        "## The Father of Llywelyn Fawr",
        "Iorwerth’s greatest legacy was his son. By 1188, when Gerald of Wales passed through North Wales, the young Llywelyn had already begun to press his uncles Dafydd and Rhodri, who held most of their father’s realm.[[cite:b3f-lloyd-1194]] In 1194, with his cousins Gruffudd and Maredudd, the sons of Cynan, he beat Dafydd in a hard battle at the mouth of the Conwy, and the poets were loud in his praise.[[cite:b3f-lloyd-1194,n187-dwb-llywelyn]]",
        "On 6 January 1199 Llywelyn took the castle of Mold, a deed that, in Lloyd’s words, ‘recalled the glories of Owain Gwynedd’.[[cite:b3f-lloyd-1194]] Between 1199 and 1203 he restored the undivided rule of his grandfather over all Gwynedd. He went on to take Carmarthen, Cardigan and Montgomery, and after 1230 he called himself Prince of Aberffraw and Lord of Snowdon. He died on 11 April 1240 at Aberconwy and was buried in the abbey there.[[cite:n187-dwb-llywelyn,t1217a7-lloyd-llywelyn]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, his son",
        "## How He Is Remembered",
        "Iorwerth Drwyndwn ruled for only a few years, and the records of his life are few. But the threads of his story run through the land: the lordship of Arfon that his poet praised, the rock of Dolwyddelan where his son was born, the sanctuary of Melangell where the people of the Tanat valley kept his name, and the church of Tudclyd at Penmachno where his grave is said to lie. He was the son of Owain Gwynedd and the son-in-law of Madog ap Maredudd, and through his marriage the blood of the royal houses of Gwynedd and Powys met in one child. That child, Llywelyn ab Iorwerth, grew up to win back his grandfather’s kingdom and to become the greatest Welsh prince of his age. Every time the poets hailed Llywelyn as ‘grandson of Owain’, they named Iorwerth’s line, and the name Llywelyn ab Iorwerth carries his father’s name for ever.[[cite:d13a-iorw,g3a-lloyd-llywelyn,n187-dwb-llywelyn]]",
    ],
    cy=[
        "Iorwerth Drwyndwn oedd mab hynaf Owain Gwynedd, brenin mawr Gwynedd, a thad Llywelyn ab Iorwerth, Llywelyn Fawr, a fyddai’n rheoli’r rhan fwyaf o Gymru. Pan rannwyd tiroedd ei dad ar ôl 1170 daeth yn arglwydd Arfon a Nant Conwy, a’i gartref yn Nolwyddelan, a galarodd un o feirdd llys y dydd amdano fel ‘Rhwyf Arfon’. Bu farw tua 1174, pan nad oedd ei unig fab ond baban. Ystyr ei lysenw, Trwyndwn, yw ‘â’r trwyn fflat’.[[cite:d13a-iorw,t3d-lloyd-iorwerth]]",
        "|| Enw | Iorwerth ab Owain Gwynedd, a elwid Iorwerth Drwyndwn[[cite:d13a-iorw,t3d-lloyd-iorwerth]]",
        "|| Tad | Owain Gwynedd, brenin Gwynedd[[cite:d13a-iorw,g04-dwb-owaingwynedd]]",
        "|| Mam | Gwladus ferch Llywarch ap Trahaearn o Arwystli[[cite:d13a-iorw,w3b-lloyd2-poets]]",
        "|| Gwraig | Marared ferch Madog ap Maredudd, brenin Powys[[cite:d13a-iorw,pm-madogm-dwb]]",
        "|| Mab | Llywelyn ab Iorwerth, Llywelyn Fawr, a aned yn 1173[[cite:d13a-iorw,t3a-lloyd-llywelyn-young]]",
        "|| Tiroedd | Arfon, a Nant Conwy gyda Dolwyddelan[[cite:d13a-iorw,t3d-lloyd-iorwerth]]",
        "|| Bu farw | Tua 1174[[cite:d13a-iorw]]",
        "|| Bedd | Llandudclud, sef Penmachno heddiw, ym mhen uchaf dyffryn Conwy[[cite:t3d-lloyd-iorwerth,sp-tudclyd-seisyll]]",
        "## Mab Hynaf Owain Gwynedd",
        "Ganed Iorwerth i dŷ brenhinol Aberffraw. Roedd ei dad, Owain Gwynedd, yn ail fab i Ruffudd ap Cynan, a rhwng 1120 a 1130 arweiniodd fyddinoedd Gwynedd dros ei dad oedrannus, gan ychwanegu Meirionnydd, Rhos, Rhufoniog a Dyffryn Clwyd at y deyrnas. Yn 1136 cafodd ran yn y fuddugoliaeth fawr yng Nghrug Mawr ger Aberteifi, a’r flwyddyn wedyn daeth yn frenin.[[cite:g04-dwb-owaingwynedd,n187-dwb-owain]]",
        "Cipiodd Owain yr Wyddgrug yn 1146 a Thegeingl ac Iâl yn 1149. Wedi i Harri II ymdeithio i Ogledd Cymru yn 1157 talodd wrogaeth, ac ar ôl gwrthryfel 1165 chwalodd gestyll y brenin yn Nhegeingl a gosod grym Aberffraw ar hyd aber afon Dyfrdwy unwaith eto. Bu farw ar 28 Tachwedd 1170 a’i gladdu yn eglwys gadeiriol Bangor. Mae’r Bywgraffiadur yn priodoli llawer o gynnydd celfyddydau heddwch a rhyfel yng Nghymru’r ddeuddegfed ganrif i ‘Owain Fawr’.[[cite:g04-dwb-owaingwynedd,n187-dwb-owain]]",
        "Gwraig gyntaf Owain oedd Gwladus ferch Llywarch ap Trahaearn o Arwystli, a hi oedd mam Iorwerth a’i frawd Maelgwn. O’i ail wraig, ei gyfnither Christina, cafodd Owain Ddafydd a Rhodri. Ymhlith ei feibion eraill roedd Hywel, y milwr-fardd, yr oedd ei fam Pyfog yn Wyddeles, a Chynan.[[cite:d13a-iorw,w3b-lloyd2-poets,b3f-lloyd-1170]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, ei dad",
        "## Tywysoges o Bowys",
        "Priododd Iorwerth dywysoges o’r deyrnas gyfagos. Ei wraig oedd Marared, merch Madog ap Maredudd, brenin Powys.[[cite:d13a-iorw]] Madog oedd yr olaf o’i linach i reoli Powys gyfan. Daeth i’r orsedd yn 1132, amddiffynnodd ei deyrnas yn erbyn Owain Gwynedd ei hun, a chladdwyd ef yn eglwys Sant Tysilio ym Meifod, mam-eglwys Powys.[[cite:pm-madogm-dwb]]",
        "Roedd llys Madog yn gartref i farddoniaeth. Cynddelw Brydydd Mawr, prif fardd llys yr oes, oedd ei bencerdd, ac o’r llys hwnnw y daeth ei foliant i Efa, merch Madog, a’i ddeunaw englyn marwnad i Fadog a’i fab Llywelyn.[[cite:g1a-dwb-cynddelw]] Unodd y briodas ddau dŷ brenhinol, ac ni anghofiodd y beirdd hynny. Yn ddiweddarach galwodd Prydydd y Moch fab Iorwerth yn ‘wyr ywein’, ŵyr Owain, a hefyd yn ‘wyr madawc’, ŵyr Madog.[[cite:g3a-lloyd-llywelyn]]",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, ei dad-yng-nghyfraith",
        "## Rhannu Gwynedd",
        "Pan fu farw Owain Gwynedd ar ddiwedd 1170, rhannwyd ei deyrnas rhwng ei feibion. Yn gyntaf daeth ymrafael, a chyn diwedd y flwyddyn syrthiodd Hywel, y tywysog-fardd, mewn brwydr ger Pentraeth ym Môn. Wedi hynny, ysgrifennodd J. E. Lloyd, bu heddwch yng Ngwynedd am dymor, a chytunodd meibion Owain ar raniad o diroedd eu tad.[[cite:b3f-lloyd-1170]]",
        "Yn y rhaniad hwnnw cafodd Iorwerth Arfon a Nant Conwy.[[cite:d13a-iorw]] Mae marwnad iddo gan fardd y llys Seisyll Bryffwrch yn ei alw’n ‘Rhwyf Arfon’, a chafodd Lloyd sail dda i’r traddodiad mai ef a ddaliai gwmwd Nant Conwy a’i gastell yn Nolwyddelan.[[cite:t3d-lloyd-iorwerth,f24a-lloyd2-pentraeth]] Rhoddodd Syr John Wynn o Wydir, wrth ysgrifennu tua 1600, ei gyfran fel cantrefi Nanconwy ac Ardudwy.[[cite:dw-wynn-iorwerth]]",
        "Cafodd ei frawd Maelgwn Fôn, a daliai Cynan, ym marn Lloyd, Ardudwy, Eifionydd a Meirionnydd, a ddaliwyd gan ei feibion ar ei ôl. Pan fu farw Cadwaladr, brawd Owain, ar noson 29 Chwefror 1172, ychwanegwyd ei diroedd at y gyfran.[[cite:f24a-lloyd2-pentraeth]]",
        "## Dolwyddelan",
        "Nant Conwy yw gwlad fynyddig rhan uchaf afon Conwy a’i chymoedd, a’i chartref brenhinol oedd Dolwyddelan. Ysgrifennodd Syr John Wynn fod Iorwerth yn byw yng nghastell Dolwyddelan, ‘where it is thought credible his son Llewelyn the Great, or prince Llewelyn, was borne, whose mother was Maryett the daughter of Madog ap Meredydd prince of Powys’ (lle credir yn ddigon tebygol y ganed ei fab Llywelyn Fawr, a’i fam oedd Marared ferch Madog ap Maredudd, tywysog Powys).[[cite:dw-wynn-iorwerth]]",
        "Disgrifiodd Thomas Pennant, a deithiodd drwy Gymru yn y 1770au, Ddolwyddelan yn sefyll mewn dyffryn creigiog a ddyfrheir gan afon Lledr, dan ‘the great bending mountain Siabod’ (mynydd mawr crwm Siabod), ar graig uchel sy’n syrthio’n serth ar un ochr. Ysgrifennodd: ‘Jorwerth Drwyndwn made this place his residence; and here is said to have been born his son, Llewelyn the Great’ (gwnaeth Iorwerth Drwyndwn y lle hwn yn gartref iddo; a dywedir mai yma y ganed ei fab, Llywelyn Fawr).[[cite:dw-pennant]] Dechreuwyd y castell carreg sy’n sefyll yno heddiw ar ddechrau’r drydedd ganrif ar ddeg gan yr un mab hwnnw, Llywelyn ab Iorwerth, yn un o dri chastell i warchod y bylchau i Eryri, gyda Dolbadarn a Chastell y Bere.[[cite:lp-dolbadarn-coflein]]",
        "-> place-dolwyddelan.html | Castell Dolwyddelan",
        "## Geni Llywelyn",
        "Cafodd Iorwerth a Marared un mab, Llywelyn, a aned yn gynnar yn 1173.[[cite:d13a-iorw,t3a-lloyd-llywelyn-young]] Bu farw Iorwerth pan oedd y bachgen yn faban o hyd, a chludwyd Llywelyn er diogelwch o’i gartref cyntaf yn Nolwyddelan i wlad ei fam ym Mhowys. Yno, wrth dyfu, y dysgodd am yr etifeddiaeth a oedd yn eiddo iddo drwy hawl.[[cite:t3a-lloyd-llywelyn-young,n187-dwb-llywelyn]]",
        "Blynyddoedd caled oedd y rheini yng Ngwynedd. Yn 1173 gyrrodd Dafydd Faelgwn o Fôn; aeth Maelgwn i Iwerddon, daeth yn ôl yn ddiweddarach y flwyddyn honno a’i gymryd yn garcharor.[[cite:g04-dwb-maelgwnab]] Bu farw Iorwerth tua’r adeg y cipiodd Dafydd yr awenau yng Ngwynedd Uwch Conwy, yn 1174.[[cite:d13a-iorw]]",
        "## Pennant Melangell",
        "Mae un hanes am ei ddyddiau olaf yn perthyn i Bennant Melangell, ym mhen uchaf dyffryn Tanat ym mryniau’r Berwyn. Ysgrifennodd Samuel Lewis, yn ei Topographical Dictionary of Wales yn 1849, fod Iorwerth Drwyndwn, mab hynaf Owain Gwynedd, wedi ffoi yno am loches, a’i fod wedi marw heb fod ymhell, mewn lle o’r enw Bwlch Croes Iorwerth.[[cite:f16b-lewis-pennant,f25a-lewis-pennant]]",
        "Roedd y cwm yn lle noddfa. Yn hanes y santes, bu Melangell fyw bymtheng mlynedd ymhlith bryniau Pennant, a phan erlidiodd Brochwel Ysgithrog, brenin Powys, ysgyfarnog i’w llwyn, cysgododd hi’r creadur dan ei gwisg ac ni âi ei gŵn yn agos. Rhoddodd Brochwel y tir iddi’n noddfa am byth.[[cite:g64-lbs-melangell,g29-lewis-pennant]] Roedd ei chreirfa, cofeb Normanaidd gain o 1160–70, yn newydd yn oes Iorwerth ei hun, a chodwyd yr eglwys a’i daliai gan Ririd Flaidd, a fu farw yn 1189.[[cite:g63-cadw-melangell]]",
        "Mae dwy ddelw garreg dreuliedig yn yr eglwys. Mae traddodiad lleol, fel y’i cofnodwyd gan Lewis, yn dal mai Iorwerth Drwyndwn yw un a Melangell ei hun yw’r llall.[[cite:f25a-lewis-pennant,f16b-lewis-pennant]]",
        "-> place-pennantmelangell.html | Pennant Melangell",
        "-> person-melangell.html | Santes Melangell",
        "## Y Bedd ym Mhenmachno",
        "Mae’r bardd a alarodd amdano yn enwi man gorffwys arall. Mae marwnad Seisyll Bryffwrch i Iorwerth fab Owain yn sôn am bridd a maen yn ‘Llan dutchyd’, ac yn gorffen â’r geiriau ‘Rhwyf Arfon Iorwerth fab Ewain’.[[cite:sp-tudclyd-seisyll,t3d-lloyd-iorwerth]] Barnodd Lloyd mai Llandudclud yw’r eglwys ym mhen uchaf dyffryn Conwy a elwir heddiw yn Benmachno, lle dywedir bod bedd Iorwerth.[[cite:t3d-lloyd-iorwerth]]",
        "Penmachno yw’r unig eglwys a gysegrwyd i Sant Tudclyd, un o feibion Seithennin o Faes Gwyddno, y boddwyd ei dir isel dan Fae Ceredigion, a brawd i Sant Tudno. Noda The Lives of the British Saints fod marwnad Seisyll Bryffwrch i Iorwerth Drwyndwn yn galw’r eglwys yn ‘Llan dutchyd’.[[cite:sp-tudclyd-lbs]] Felly gosododd bardd ei oes ei hun ei arglwydd yn eglwys ei arglwyddiaeth ei hun, ymhlith mynyddoedd Nant Conwy.",
        "## Tad Llywelyn Fawr",
        "Ei fab oedd etifeddiaeth fwyaf Iorwerth. Erbyn 1188, pan deithiodd Gerallt Gymro drwy Ogledd Cymru, roedd y Llywelyn ifanc eisoes wedi dechrau pwyso ar ei ewythrod Dafydd a Rhodri, a ddaliai’r rhan fwyaf o deyrnas eu tad.[[cite:b3f-lloyd-1194]] Yn 1194, gyda’i gefndyr Gruffudd a Maredudd, meibion Cynan, trechodd Ddafydd mewn brwydr galed yn aber afon Conwy, a bu’r beirdd yn uchel eu clod iddo.[[cite:b3f-lloyd-1194,n187-dwb-llywelyn]]",
        "Ar 6 Ionawr 1199 cipiodd Llywelyn gastell yr Wyddgrug, camp a oedd, yng ngeiriau Lloyd, yn dwyn i gof ogoniannau Owain Gwynedd.[[cite:b3f-lloyd-1194]] Rhwng 1199 a 1203 adferodd reolaeth ddi-ran ei daid dros Wynedd gyfan. Aeth ymlaen i gipio Caerfyrddin, Aberteifi a Threfaldwyn, ac ar ôl 1230 galwodd ei hun yn Dywysog Aberffraw ac Arglwydd Eryri. Bu farw ar 11 Ebrill 1240 yn Aberconwy a’i gladdu yn yr abaty yno.[[cite:n187-dwb-llywelyn,t1217a7-lloyd-llywelyn]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, ei fab",
        "## Sut y’i Cofir",
        "Am ychydig flynyddoedd yn unig y bu Iorwerth Drwyndwn yn rheoli, a phrin yw cofnodion ei fywyd. Ond mae edafedd ei hanes yn rhedeg drwy’r tir: arglwyddiaeth Arfon a glodforwyd gan ei fardd, craig Dolwyddelan lle ganed ei fab, noddfa Melangell lle cadwodd pobl dyffryn Tanat ei enw, ac eglwys Tudclyd ym Mhenmachno lle dywedir bod ei fedd. Roedd yn fab i Owain Gwynedd ac yn fab-yng-nghyfraith i Fadog ap Maredudd, a thrwy ei briodas cyfarfu gwaed tai brenhinol Gwynedd a Phowys mewn un plentyn. Tyfodd y plentyn hwnnw, Llywelyn ab Iorwerth, i adennill teyrnas ei daid ac i fod yn dywysog Cymreig mwyaf ei oes. Bob tro y cyfarchodd y beirdd Lywelyn yn ‘ŵyr Owain’, enwasant linach Iorwerth, ac mae’r enw Llywelyn ab Iorwerth yn cario enw ei dad am byth.[[cite:d13a-iorw,g3a-lloyd-llywelyn,n187-dwb-llywelyn]]",
    ],
)


LONG["rhodri-ab-owain-gwynedd"] = dict(
    refs=[DWB, LLOYD, BRUT_Y_TYWYSOGYON, GERALD, COFLEIN, JOHN_DAVIES],
    en=[
        "Rhodri ab Owain Gwynedd was a prince of Gwynedd, a son of Owain Gwynedd and his wife Christina, and for nearly twenty years the lord of Anglesey and Arfon, with the royal seat of Aberffraw. He married a daughter of the Lord Rhys of Deheubarth, and later a daughter of the king of Man. When his nephews drove him from Anglesey in 1190 he came back over the sea with Manx help in 1193, a year remembered in Welsh as haf y Gwyddyl, the ‘Gaelic Summer’. He died in 1195, and tradition holds that he was buried at Holyhead.[[cite:d13a-rhod,t1217a7-lloyd-llywelyn]]",
        "|| Name | Rhodri ab Owain Gwynedd[[cite:d13a-rhod]]",
        "|| Father | Owain Gwynedd, king of Gwynedd[[cite:d13a-rhod,g04-dwb-owaingwynedd]]",
        "|| Mother | Christina, Owain’s second wife[[cite:d13a-rhod,n187-dwb-owain]]",
        "|| Brother | Dafydd ab Owain Gwynedd, the elder[[cite:d13a-rhod]]",
        "|| Lands | Anglesey and Arfon, with Aberffraw[[cite:d13a-rhod,t1217a7-lloyd-llywelyn]]",
        "|| Marriages | A daughter of the Lord Rhys; a daughter of Reginald, king of Man[[cite:d13a-rhod,gfd-lloyd-rhodri]]",
        "|| Son | Gruffudd ap Rhodri[[cite:d13a-rhod]]",
        "|| Died | 1195[[cite:d13a-rhod,b3f-lloyd-1194]]",
        "|| Grave | Holyhead, by tradition[[cite:d13a-rhod]]",
        "## The Sons of Christina",
        "Rhodri was born into the house of Aberffraw, the royal line of Gwynedd. His father, Owain Gwynedd, was king from 1137 until his death on 28 November 1170, and the Dictionary of Welsh Biography gives him the name ‘Owain the Great’.[[cite:n187-dwb-owain,g04-dwb-owaingwynedd]] Owain married first Gwladus, daughter of Llywarch ap Trahaearn, the mother of Iorwerth Drwyndwn and Maelgwn, and then his cousin Christina, to whom he stayed faithful despite the disapproval of the Church. Christina was the mother of Dafydd and of Rhodri, the younger of the two.[[cite:n187-dwb-owain,d13a-rhod]]",
        "Owain had other sons too: Hywel, the warrior poet, son of Pyfog, an Irishwoman, and Cynan, whose sons would play a great part in Rhodri’s story.[[cite:b3f-lloyd-1170]] Rhodri grew up in a court of poets. Gwalchmai ap Meilyr of Anglesey, one of the earliest of the Gogynfeirdd, the poets of the princes, sang to Owain and his brothers and then to Owain’s sons Dafydd and Rhodri.[[cite:g04-dwb-gwalchmai]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, his father",
        "-> person-dafydd-ab-owain-gwynedd.html | Dafydd ab Owain Gwynedd, his brother",
        "## After Owain, 1170",
        "When Owain died, his sons were left to share his kingdom, and the sharing began with a struggle. Before the end of 1170 their half-brother Hywel was overwhelmed in a battle near Pentraeth in Anglesey, facing Christina and her sons Dafydd and Rhodri.[[cite:b3f-lloyd-1170,g50-lloyd2-hywel]] Seven sons of Cadifor, Hywel’s foster-brothers, stood by him and were cut down beside him ‘in the hollow above Pentraeth’, as a poem of the day mourns. Graves found in 1903 on the farm of Rhos y Gad, near Pentraeth, are thought to be those of men who fell there.[[cite:b3f-lloyd-1170,f22b-dwb-peryf]]",
        "After Pentraeth, Lloyd wrote, ‘peace reigned in Gwynedd for a season’.[[cite:b3f-lloyd-1170]] The two brothers did not always agree: Dafydd held Rhodri prisoner for a time, but Rhodri escaped and won Anglesey and Eryri. By 1175 the brothers had divided Gwynedd between them, with the river Conwy as the boundary.[[cite:gfd-lloyd-partition]]",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, the poet prince",
        "## Lord of Anglesey and Arfon",
        "Rhodri’s share of his father’s lands lay in Anglesey and Arfon, the heart of the old kingdom west of the Conwy.[[cite:d13a-rhod]] The sons of Cynan held Meirionnydd, Ardudwy and Eifionydd, and Dafydd ruled east of the river.[[cite:gfd-lloyd-partition]] In 1188 Llŷn too belonged to ‘the sons of Owain’, which Lloyd read as meaning Rhodri.[[cite:gfd-lloyd-rhodri]]",
        "His court poet answered him in praise. Gwalchmai hailed Rhodri as the ‘great rampart of his people’.[[cite:gfd-lloyd-partition]] The Dictionary of Welsh Biography notes that Gwalchmai once complained that Rhodri did not love him, but that he lived to sing Rhodri’s praise.[[cite:d1p-gwalchmai-dwb]]",
        "In Llŷn stands Carn Fadryn, a high rocky hill. When Gerald of Wales passed by in 1188 he noted the stone castle newly built there, ‘Carn Madryn of the sons of Owen’.[[cite:g2a-itin-gwynedd]] Thomas Pennant, who rode out to it in the 1770s, called it ‘a strong hold of the sons of Owen Gwynedd, Roderick and Malgwyn’, with the cells of the people on its sides and a wall around its summit.[[cite:gfd-pennant]]",
        "-> person-gwalchmai-ap-meilyr.html | Gwalchmai ap Meilyr, his poet",
        "## Aberffraw",
        "Anglesey held Aberffraw, the principal seat of the kings and princes of Gwynedd. The old Gwynedd law said that gold, as the payment for an insult, was paid only to the king of Aberffraw, and Lloyd called the lord of Aberffraw ‘foremost figure of the race, its pride and its delight’.[[cite:t1217a7-lloyd-llywelyn]] Rhodri’s nephew Llywelyn later took the title Prince of Aberffraw and Lord of Snowdon, to stress that he held this chief seat.[[cite:t1217a7-lloyd-llywelyn]]",
        "-> place-aberffraw.html | Aberffraw",
        "## Gerald and the Archbishop, 1188",
        "In the spring of 1188 Archbishop Baldwin of Canterbury travelled through Wales to preach the crusade, with Gerald of Wales beside him. At the river Dyfi the Lord Rhys, who had come with them through all Ceredigion, turned home. The travellers crossed into Meirionnydd, the land of the sons of Cynan, and went on through Llŷn to Nefyn and across to Anglesey.[[cite:g2a-itin-gwynedd]]",
        "There, Gerald wrote, ‘Roderic, the younger son of Owen’, came to meet them with nearly all the people of the island, and many took the cross at a place by the shore where the rocks formed a natural theatre.[[cite:g2a-itin-gwynedd]] Rhodri welcomed the archbishop as the lord of the island, at the head of his people.",
        "## The Lord Rhys and Aberconwy",
        "Earlier in his life Rhodri had married a daughter of the Lord Rhys, the great prince of Deheubarth, so joining the royal houses of north and south.[[cite:d13a-rhod,gfd-lloyd-partition]] The Lord Rhys was the same prince who rode with Gerald and the archbishop through Ceredigion in the spring of 1188.[[cite:g2a-itin-gwynedd]]",
        "Rhodri was also a patron of the church. On 24 July 1186 monks from Strata Florida founded a new Cistercian house at Rhedynog Felen, near Caernarfon, and about 1192 they moved to the mouth of the Conwy, the abbey of Aberconwy. The Monastic Wales record names Rhodri ab Owain Gwynedd first among its patrons and benefactors, before Gruffudd ap Cynan, Llywelyn ab Iorwerth and the princes who came after.[[cite:abc-mw-site,cf-arl-lloyd-v2]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> place-aberconwy-abbey.html | Aberconwy Abbey",
        "## Exile and the Gaelic Summer",
        "About 1190 Rhodri’s nephews, Gruffudd and Maredudd, the sons of Cynan, drove him out of Anglesey.[[cite:d13a-rhod,cb25-lloyd-cynan]] He looked across the sea for help. He agreed to marry a daughter of Reginald, king of Man, and in 1193, with a Manx force, he won back Anglesey and Aberffraw.[[cite:d13a-rhod,t1217a7-lloyd-llywelyn]]",
        "Brut y Tywysogion records it: ‘Rhodri, son of Owain, subjugated the isle of Mona, through the aid of the sons of Godrich, king of Man’. Before the year was out the sons of Cynan drove him out again.[[cite:b3f-brut-1194]] Lloyd gave the year its old name, haf y Gwyddyl, the ‘Gaelic Summer’: ‘Thus passed the Gaelic Summer’.[[cite:t1217a7-lloyd-llywelyn,b3f-lloyd-1194]]",
        "## 1194",
        "The next year the princes of Gwynedd joined together against Dafydd. Brut y Tywysogion names Rhodri among them: ‘And then Llywelyn son of Iorwerth and Rhodri, son of Owain, and the two sons of Cynan, son of Owain, combined against David, son of Owain Gwynedd, and oppugned all the territory of David, except three castles’.[[cite:b3f-brut-1194]] In a hard battle at the mouth of the Conwy the young Llywelyn, with the sons of Cynan, defeated Dafydd.[[cite:cb25-lloyd-cynan,b3f-lloyd-1194]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, his nephew",
        "## Death and Burial, 1195",
        "Rhodri died in 1195, and it is said that he was buried at Holyhead.[[cite:d13a-rhod]] Holyhead, Caergybi, is named from the fort of Saint Cybi. Its stout walls, on a low cliff above the harbour, are those of a late Roman stronghold of the third or fourth century, and in the Middle Ages a monastery was founded within them, which grew into a great collegiate church.[[cite:lp-caergybi-coflein,g37-cadw-caergybi]] The walls still stand up to 4 metres high, with towers at the corners.[[cite:g37-cadw-caergybi]]",
        "-> place-caergybi.html | Caer Gybi",
        "## What Came After",
        "Rhodri left a son, Gruffudd, who had no heirs.[[cite:d13a-rhod]] After 1195 Gruffudd ap Cynan, the elder of the sons of Cynan, ruled Anglesey, Arfon, Arllechwedd and Llŷn, and when he died in 1200 Llywelyn ab Iorwerth took Arfon, Anglesey and Arllechwedd, bringing them back under one prince.[[cite:cb25-lloyd-cynan,gfd-lloyd-rhodri]]",
        "Rhodri’s name lived on in the pedigrees of north Wales. In the Gwydir Chapel at Llanrwst, a marble tablet put up by Sir Richard Wynn in 1633 sets out the line of the Wynns of Gwydir over five hundred years, and runs it back to ‘Rhodri, lord of Anglesey, son of Owain Gwynedd, prince of Wales’.[[cite:e8a-gwydir-chapel]]",
        "## A Prince of Anglesey",
        "Rhodri ab Owain Gwynedd lived through the hardest years of the house of Aberffraw, when the sons and grandsons of Owain Gwynedd shared and fought over his kingdom. He held Anglesey and Arfon for nearly twenty years, he kept the royal seat of Aberffraw, he welcomed the archbishop with the whole island at his back, and he gave his support to the new abbey that became Aberconwy. When he lost his island he did not give it up: he crossed the sea, married into the royal house of Man and came back to win it again, and in 1194 he stood with his nephews against Dafydd. His poet called him the great rampart of his people. Within a few years of his death the young Llywelyn, son of his half-brother Iorwerth, brought all of Gwynedd under one rule again, and Rhodri’s lands of Anglesey and Arfon became the heart of the greatest Welsh principality of the age.[[cite:d13a-rhod,gfd-lloyd-partition,g2a-itin-gwynedd,abc-mw-site,b3f-brut-1194,n187-dwb-llywelyn]]",
    ],
    cy=[
        "Roedd Rhodri ab Owain Gwynedd yn dywysog yng Ngwynedd, yn fab i Owain Gwynedd a’i wraig Christina, ac am bron i ugain mlynedd yn arglwydd Môn ac Arfon, gyda llys brenhinol Aberffraw. Priododd ferch i’r Arglwydd Rhys o Ddeheubarth, ac yn ddiweddarach ferch i frenin Manaw. Pan yrrodd ei neiaint ef o Fôn yn 1190 daeth yn ôl dros y môr gyda chymorth o Fanaw yn 1193, blwyddyn a gofir yn Gymraeg fel ‘haf y Gwyddyl’. Bu farw yn 1195, ac mae traddodiad yn dal iddo gael ei gladdu yng Nghaergybi.[[cite:d13a-rhod,t1217a7-lloyd-llywelyn]]",
        "|| Enw | Rhodri ab Owain Gwynedd[[cite:d13a-rhod]]",
        "|| Tad | Owain Gwynedd, brenin Gwynedd[[cite:d13a-rhod,g04-dwb-owaingwynedd]]",
        "|| Mam | Christina, ail wraig Owain[[cite:d13a-rhod,n187-dwb-owain]]",
        "|| Brawd | Dafydd ab Owain Gwynedd, yr hynaf[[cite:d13a-rhod]]",
        "|| Tiroedd | Môn ac Arfon, gydag Aberffraw[[cite:d13a-rhod,t1217a7-lloyd-llywelyn]]",
        "|| Priodasau | Merch i’r Arglwydd Rhys; merch i Reginald, brenin Manaw[[cite:d13a-rhod,gfd-lloyd-rhodri]]",
        "|| Mab | Gruffudd ap Rhodri[[cite:d13a-rhod]]",
        "|| Bu farw | 1195[[cite:d13a-rhod,b3f-lloyd-1194]]",
        "|| Bedd | Caergybi, yn ôl traddodiad[[cite:d13a-rhod]]",
        "## Meibion Christina",
        "Ganed Rhodri i dŷ Aberffraw, llinach frenhinol Gwynedd. Bu ei dad, Owain Gwynedd, yn frenin o 1137 hyd ei farw ar 28 Tachwedd 1170, ac mae’r Bywgraffiadur yn rhoi iddo’r enw ‘Owain Fawr’.[[cite:n187-dwb-owain,g04-dwb-owaingwynedd]] Priododd Owain yn gyntaf Wladus ferch Llywarch ap Trahaearn, mam Iorwerth Drwyndwn a Maelgwn, ac yna ei gyfnither Christina, y bu’n ffyddlon iddi er gwaethaf anfodlonrwydd yr Eglwys. Christina oedd mam Dafydd a Rhodri, yr ieuengaf o’r ddau.[[cite:n187-dwb-owain,d13a-rhod]]",
        "Roedd gan Owain feibion eraill hefyd: Hywel, y milwr-fardd, mab Pyfog, Gwyddeles, a Chynan, y byddai ei feibion yn chwarae rhan fawr yn hanes Rhodri.[[cite:b3f-lloyd-1170]] Tyfodd Rhodri mewn llys beirdd. Canodd Gwalchmai ap Meilyr o Fôn, un o’r cynharaf o’r Gogynfeirdd, beirdd y tywysogion, i Owain a’i frodyr ac yna i feibion Owain, Dafydd a Rhodri.[[cite:g04-dwb-gwalchmai]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, ei dad",
        "-> person-dafydd-ab-owain-gwynedd.html | Dafydd ab Owain Gwynedd, ei frawd",
        "## Wedi Owain, 1170",
        "Pan fu farw Owain, gadawyd ei feibion i rannu ei deyrnas, a dechreuodd y rhannu ag ymrafael. Cyn diwedd 1170 llethwyd eu hanner brawd Hywel mewn brwydr ger Pentraeth ym Môn, yn wynebu Christina a’i meibion Dafydd a Rhodri.[[cite:b3f-lloyd-1170,g50-lloyd2-hywel]] Safodd saith mab Cadifor, brodyr maeth Hywel, gydag ef a’u torri i lawr wrth ei ochr ‘yn y pant uwchben Pentraeth’, fel y galara cerdd o’r cyfnod. Credir mai beddau gwŷr a syrthiodd yno yw’r beddau a gafwyd yn 1903 ar fferm Rhos y Gad, ger Pentraeth.[[cite:b3f-lloyd-1170,f22b-dwb-peryf]]",
        "Wedi Pentraeth, ysgrifennodd Lloyd, bu heddwch yng Ngwynedd am dymor.[[cite:b3f-lloyd-1170]] Nid oedd y ddau frawd yn cytuno bob amser: carcharodd Dafydd Rodri am gyfnod, ond dihangodd Rhodri ac enillodd Fôn ac Eryri. Erbyn 1175 roedd y brodyr wedi rhannu Gwynedd rhyngddynt, ac afon Conwy yn ffin.[[cite:gfd-lloyd-partition]]",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, y tywysog-fardd",
        "## Arglwydd Môn ac Arfon",
        "Roedd cyfran Rhodri o diroedd ei dad ym Môn ac Arfon, calon yr hen deyrnas i’r gorllewin o afon Conwy.[[cite:d13a-rhod]] Daliai meibion Cynan Feirionnydd, Ardudwy ac Eifionydd, a rheolai Dafydd i’r dwyrain o’r afon.[[cite:gfd-lloyd-partition]] Yn 1188 roedd Llŷn hefyd yn eiddo i ‘feibion Owain’, a deallodd Lloyd mai Rhodri a olygid.[[cite:gfd-lloyd-rhodri]]",
        "Atebodd bardd ei lys ef â moliant. Cyfarchodd Gwalchmai Rodri fel ‘mur mawr ei bobl’.[[cite:gfd-lloyd-partition]] Noda’r Bywgraffiadur i Walchmai gwyno unwaith nad oedd Rhodri yn ei garu, ond iddo fyw i ganu clod Rhodri.[[cite:d1p-gwalchmai-dwb]]",
        "Yn Llŷn saif Carn Fadryn, bryn creigiog uchel. Pan aeth Gerallt Gymro heibio yn 1188 nododd y castell carreg a godwyd yno o’r newydd, ‘Carn Madryn of the sons of Owen’ (Carn Fadryn meibion Owain).[[cite:g2a-itin-gwynedd]] Galwodd Thomas Pennant, a farchogodd ato yn y 1770au, ef yn ‘a strong hold of the sons of Owen Gwynedd, Roderick and Malgwyn’ (cadarnle meibion Owain Gwynedd, Rhodri a Maelgwn), gyda chelloedd y bobl ar ei lethrau a mur o amgylch ei gopa.[[cite:gfd-pennant]]",
        "-> person-gwalchmai-ap-meilyr.html | Gwalchmai ap Meilyr, ei fardd",
        "## Aberffraw",
        "Ym Môn yr oedd Aberffraw, prif lys brenhinoedd a thywysogion Gwynedd. Dywedai hen gyfraith Gwynedd mai i frenin Aberffraw yn unig y telid aur yn sarhad, a galwodd Lloyd arglwydd Aberffraw yn ‘foremost figure of the race, its pride and its delight’ (prif ffigur y genedl, ei balchder a’i hyfrydwch).[[cite:t1217a7-lloyd-llywelyn]] Yn ddiweddarach cymerodd Llywelyn, nai Rhodri, y teitl Tywysog Aberffraw ac Arglwydd Eryri, i bwysleisio mai ef a ddaliai’r prif lys hwn.[[cite:t1217a7-lloyd-llywelyn]]",
        "-> place-aberffraw.html | Aberffraw",
        "## Gerallt a’r Archesgob, 1188",
        "Yng ngwanwyn 1188 teithiodd yr Archesgob Baldwin o Gaergaint drwy Gymru i bregethu’r groesgad, gyda Gerallt Gymro wrth ei ochr. Wrth afon Dyfi trodd yr Arglwydd Rhys, a ddaeth gyda hwy drwy holl Geredigion, adref. Croesodd y teithwyr i Feirionnydd, gwlad meibion Cynan, ac aethant ymlaen drwy Lŷn i Nefyn a throsodd i Fôn.[[cite:g2a-itin-gwynedd]]",
        "Yno, ysgrifennodd Gerallt, daeth ‘Roderic, the younger son of Owen’ (Rhodri, mab ieuengaf Owain) i’w cyfarfod gyda bron holl bobl yr ynys, a chymerodd llawer y groes mewn lle ar y lan lle ffurfiai’r creigiau theatr naturiol.[[cite:g2a-itin-gwynedd]] Croesawodd Rhodri yr archesgob fel arglwydd yr ynys, ar ben ei bobl.",
        "## Yr Arglwydd Rhys ac Aberconwy",
        "Yn gynharach yn ei fywyd roedd Rhodri wedi priodi merch i’r Arglwydd Rhys, tywysog mawr Deheubarth, gan uno tai brenhinol y gogledd a’r de.[[cite:d13a-rhod,gfd-lloyd-partition]] Yr Arglwydd Rhys oedd yr un tywysog a farchogodd gyda Gerallt a’r archesgob drwy Geredigion yng ngwanwyn 1188.[[cite:g2a-itin-gwynedd]]",
        "Roedd Rhodri hefyd yn noddwr i’r eglwys. Ar 24 Gorffennaf 1186 sefydlodd mynachod o Ystrad Fflur dŷ Sistersaidd newydd yn Rhedynog Felen, ger Caernarfon, a thua 1192 symudasant i aber afon Conwy, abaty Aberconwy. Mae cofnod Monastic Wales yn enwi Rhodri ab Owain Gwynedd yn gyntaf ymhlith ei noddwyr a’i gymwynaswyr, o flaen Gruffudd ap Cynan, Llywelyn ab Iorwerth a’r tywysogion a ddaeth wedyn.[[cite:abc-mw-site,cf-arl-lloyd-v2]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> place-aberconwy-abbey.html | Abaty Aberconwy",
        "## Alltudiaeth a Haf y Gwyddyl",
        "Tua 1190 gyrrodd neiaint Rhodri, Gruffudd a Maredudd, meibion Cynan, ef allan o Fôn.[[cite:d13a-rhod,cb25-lloyd-cynan]] Edrychodd dros y môr am gymorth. Ymrwymodd i briodi merch i Reginald, brenin Manaw, ac yn 1193, gyda llu o Fanaw, adenillodd Fôn ac Aberffraw.[[cite:d13a-rhod,t1217a7-lloyd-llywelyn]]",
        "Mae Brut y Tywysogion yn ei gofnodi: darostyngodd Rhodri ab Owain ynys Môn drwy gymorth meibion Gwrthrych, brenin Manaw. Cyn diwedd y flwyddyn gyrrodd meibion Cynan ef allan eto.[[cite:b3f-brut-1194]] Rhoddodd Lloyd ei hen enw i’r flwyddyn, haf y Gwyddyl: ‘Thus passed the Gaelic Summer’ (felly yr aeth haf y Gwyddyl heibio).[[cite:t1217a7-lloyd-llywelyn,b3f-lloyd-1194]]",
        "## 1194",
        "Y flwyddyn wedyn unodd tywysogion Gwynedd yn erbyn Dafydd. Mae Brut y Tywysogion yn enwi Rhodri yn eu plith: ‘Ac yna kyfunawd Llywelyn ab Iorwoerth a Rodri uab Owein, a deu uab Kynan ab Owein, yn erbyn Davyd uab Owein … eithyr tri chastell’ (ac yna unodd Llywelyn ab Iorwerth a Rhodri ab Owain, a dau fab Cynan ab Owain, yn erbyn Dafydd ab Owain Gwynedd, ac ymosod ar holl diriogaeth Dafydd ond tri chastell).[[cite:b3f-brut-1194]] Mewn brwydr galed yn aber afon Conwy trechodd y Llywelyn ifanc, gyda meibion Cynan, Ddafydd.[[cite:cb25-lloyd-cynan,b3f-lloyd-1194]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, ei nai",
        "## Marw a Chladdu, 1195",
        "Bu farw Rhodri yn 1195, a dywedir iddo gael ei gladdu yng Nghaergybi.[[cite:d13a-rhod]] Mae Caergybi wedi’i henwi ar ôl caer Sant Cybi. Muriau caer Rufeinig hwyr o’r drydedd neu’r bedwaredd ganrif yw ei muriau cadarn, ar glogwyn isel uwchben yr harbwr, ac yn yr Oesoedd Canol sefydlwyd mynachlog o’u mewn, a dyfodd yn eglwys golegol fawr.[[cite:lp-caergybi-coflein,g37-cadw-caergybi]] Mae’r muriau’n sefyll hyd at 4 metr o uchder o hyd, gyda thyrau ar y corneli.[[cite:g37-cadw-caergybi]]",
        "-> place-caergybi.html | Caer Gybi",
        "## Yr Hyn a Ddaeth Wedyn",
        "Gadawodd Rhodri fab, Gruffudd, na chafodd etifeddion.[[cite:d13a-rhod]] Ar ôl 1195 rheolodd Gruffudd ap Cynan, yr hynaf o feibion Cynan, Fôn, Arfon, Arllechwedd a Llŷn, a phan fu farw yn 1200 cymerodd Llywelyn ab Iorwerth Arfon, Môn ac Arllechwedd, gan eu dwyn yn ôl dan un tywysog.[[cite:cb25-lloyd-cynan,gfd-lloyd-rhodri]]",
        "Bu enw Rhodri fyw yn achau gogledd Cymru. Yng Nghapel Gwydir yn Llanrwst, mae llechen farmor a osodwyd gan Syr Richard Wynn yn 1633 yn gosod allan linach Wyniaid Gwydir dros bum can mlynedd, ac yn ei holrhain yn ôl at ‘Rodri, arglwydd Môn, mab Owain Gwynedd, tywysog Cymru’.[[cite:e8a-gwydir-chapel]]",
        "## Tywysog Môn",
        "Bu Rhodri ab Owain Gwynedd fyw drwy flynyddoedd caletaf tŷ Aberffraw, pan rannodd ac ymladdodd meibion ac wyrion Owain Gwynedd dros ei deyrnas. Daliodd Fôn ac Arfon am bron i ugain mlynedd, cadwodd lys brenhinol Aberffraw, croesawodd yr archesgob gyda’r ynys gyfan y tu cefn iddo, a rhoddodd ei gefnogaeth i’r abaty newydd a ddaeth yn Aberconwy. Pan gollodd ei ynys nid ildiodd: croesodd y môr, priododd i dŷ brenhinol Manaw a daeth yn ôl i’w hennill eto, ac yn 1194 safodd gyda’i neiaint yn erbyn Dafydd. Galwodd ei fardd ef yn fur mawr ei bobl. O fewn ychydig flynyddoedd i’w farw dygodd y Llywelyn ifanc, mab ei hanner brawd Iorwerth, Wynedd gyfan dan un rheolaeth eto, a daeth tiroedd Rhodri ym Môn ac Arfon yn galon i dywysogaeth Gymreig fwyaf yr oes.[[cite:d13a-rhod,gfd-lloyd-partition,g2a-itin-gwynedd,abc-mw-site,b3f-brut-1194,n187-dwb-llywelyn]]",
    ],
)


LONG["morgan-ab-owain"] = dict(
    refs=[DWB, LLOYD, BRUT_Y_TYWYSOGYON, GERALD, CADW, JOHN_DAVIES],
    en=[
        "Morgan ab Owain was the Welsh lord of Gwynllŵg and Caerleon in the middle of the twelfth century. Grandson of Caradog ap Gruffudd, of the line of Rhydderch ap Iestyn, he seized the castle of Usk in the great rising after 1135 and made himself lord of Caerleon, the ancient city on the Usk. In 1154 the new king, Henry II, recognised him as lord of Caerleon. He was killed in 1158 with his chief poet, Gwrgant ap Rhys. The Dictionary of Welsh Biography tells his story in its article on his family’s later lord, Morgan ap Hywel.[[cite:d13a-morg,cb25-lloyd-morgan,cb18-lloyd-gwynllwg]]",
        "|| Name | Morgan ab Owain[[cite:d13a-morg]]",
        "|| Father | Owain ap Caradog, in Gwynllŵg by 1140[[cite:d13a-morg]]",
        "|| Grandfather | Caradog ap Gruffudd, killed at Mynydd Carn in 1081[[cite:d13a-morg,k3-caradog-dwb]]",
        "|| Lord of | Gwynllŵg and Caerleon[[cite:d13a-morg,cb18-lloyd-gwynllwg]]",
        "|| Recognised | By Henry II as lord of Caerleon, 1154[[cite:d13a-morg]]",
        "|| Brother | Iorwerth ab Owain, who followed him[[cite:d13a-morg,cb25-lloyd-morgan]]",
        "|| His poet | Gwrgant ap Rhys[[cite:cb18-lloyd-gwynllwg,f22b-lloyd2-caerleon]]",
        "|| Died | 1158[[cite:d13a-morg,f22b-lloyd2-caerleon]]",
        "## The Line of Rhydderch ap Iestyn",
        "Morgan came of a line of powerful rulers of south Wales. The Dictionary of Welsh Biography traces the family to Rhydderch ap Iestyn, who was powerful in south Wales until 1033.[[cite:d13a-morg,psk-dwb-caradog]] Rhydderch’s grandson Caradog ap Gruffudd made his home in Gwynllŵg and Upper Gwent. In 1065 he swooped on Earl Harold’s new hunting lodge at Portskewett and destroyed it, and in 1072 he won a battle on the Rhymney against the reigning prince of Deheubarth.[[cite:vp20c7-dwb-caradog,psk-dwb-caradog]]",
        "In 1081 Caradog met Rhys ap Tewdwr and Gruffudd ap Cynan at Mynydd Carn and fell there.[[cite:k3-caradog-dwb,d13a-morg]] His son Owain held on in Gwynllŵg, and by 1140 Owain ap Caradog was established there. Morgan was Owain’s son.[[cite:d13a-morg,vp20c7-dwb-caradog]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, the victor of Mynydd Carn",
        "## Gwynllŵg",
        "Gwynllŵg was the cantref between the Rhymney and the Usk, the flat land of the Severn shore and the hills behind it. The Normans made it part of the lordship of Glamorgan, and below the old church of Gwynllyw, St Woolos, they raised its chief castle, which the Welsh called ‘Y Castell Newydd ar Wysg’, the new castle on the Usk: the beginning of Newport.[[cite:cb18-lloyd-gwynllwg]]",
        "In the hills of the cantref, though, the descendants of Caradog still led their people. The family held Machen in the uplands, and the Dictionary records that Morgan’s great-nephew, Morgan ap Hywel, kept his hold on Machen castle even when Caerleon was taken from him.[[cite:d13a-morg]]",
        "-> place-castell-machen.html | Castell Machen",
        "## The Rising of 1136",
        "Henry I died on 1 December 1135, and all over Wales the Welsh lords rose. In Gwent the first great blow was struck by Morgan’s brother. On 15 April 1136 Richard fitz Gilbert, lord of Ceredigion, rode into the woods of Coed Grwyne and was cut down by the men of Gwent under Iorwerth ab Owain, grandson of Caradog ap Gruffudd.[[cite:b3f-lloyd-1136,w3a-lloyd-1136,cb18-lloyd-gwynllwg]]",
        "Morgan took his own part. Lloyd wrote that in the valley of the lower Usk ‘Morgan ab Owain was bold and aggressive; he seized the castle of Usk and contrived in the confusion of the time to make himself lord of Caerleon’.[[cite:cb25-lloyd-morgan,f28a-lloyd-uskcastle]] The confusion grew. The Empress Matilda landed at Arundel on 30 September 1139, and civil war followed in England between her and King Stephen, with the marcher lords nearly all on her side.[[cite:f22b-lloyd2-caerleon]]",
        "## Lincoln, 1141",
        "On 2 February 1141 the two sides met at Lincoln. A great host of Welshmen fought there, and the battle ended in the rout that made Stephen a prisoner.[[cite:g50-lloyd2-madogm]] The historian Sean Davies names the leaders of the Welsh at Lincoln as Morgan ab Owain, Madog ap Maredudd of Powys and Cadwaladr ap Gruffudd of Gwynedd.[[cite:bk-welsh-art-of-war-abroad]] So the lord of Caerleon stood beside the princes of Powys and Gwynedd on one of the great battlefields of the age.",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, who fought beside him",
        "## Caerleon",
        "Caerleon was the prize. Its castle stood on an enormous mound, known locally as ‘The Mynde’, raised over the south-eastern corner of the Roman legionary fortress of Isca. It was there before 1086, and it rises some 10 metres above its old bailey. Early in the twelfth century it was held by Robert de Chandos; then it passed to the Welsh lords of Caerleon.[[cite:cb24-cadw-caerleon]] William Coxe, writing in 1801, recorded that ‘Iorwerth and Morgan, the sons of Owain’, won it from Robert de Chandos.[[cite:cb24-coxe-caerleon]]",
        "Before Newport castle was built there was no other strong fortress between Chepstow and Cardiff, so whoever held Caerleon held the rule of a wide country. The great tower on the mound was still standing in Queen Elizabeth’s reign, when the poet Thomas Churchyard called it ‘A castle very old, / That may not be forgot, / It stands upon a forced hill, / Not far from flowing flood’.[[cite:cb24-coxe-caerleon]] It was also a city of great name. Gerald of Wales, who saw it later in the century, wrote of Caerleon: ‘The Roman ambassadors here received their audience at the court of the great king Arthur’.[[cite:bk-glastonbury-grave-1191-hoare]]",
        "-> place-caerleon.html | Caerleon",
        "-> place-caerleon-castle.html | Caerleon Castle",
        "## Lord of Caerleon",
        "In 1154 King Henry II recognised Morgan ab Owain as lord of Caerleon.[[cite:d13a-morg]] What Morgan had won with the sword in Stephen’s day was now his by the king’s word. Lloyd calls him ‘Morgan ab Owain of Gwynllwg and Caerleon’, and later records show that Caerleon had been a possession of the family since Stephen’s day.[[cite:cb25-lloyd-morgan,f22b-lloyd2-caerleon]]",
        "## His Poet",
        "Like the princes of Gwynedd and Powys, Morgan kept a chief poet at his court. His name was Gwrgant ap Rhys.[[cite:cb18-lloyd-gwynllwg,f22b-lloyd2-caerleon]] Gwrgant was with Morgan at the end.",
        "## 1158",
        "In 1158 Morgan ab Owain of Gwynllŵg and Caerleon was waylaid and slain, and his chief poet Gwrgant ap Rhys died with him.[[cite:cb18-lloyd-gwynllwg,f22b-lloyd2-caerleon]] The Dictionary of Welsh Biography records that it was Ifor Bach who killed him.[[cite:d13a-morg]]",
        "It was the same year in which Ifor Bach, lord of Senghennydd, climbed the walls of Cardiff Castle by night and carried off the earl and countess of Gloucester.[[cite:cf-margam,cf-lloyd-507]] The hills of Glamorgan and Gwent were still full of Welsh lords holding their own, each with his own household and his own cause. Lloyd saw in Ifor’s deed proof that the Welsh of Glamorgan, ‘though conquered, were not yet crushed’.[[cite:cf-lloyd-507]]",
        "-> person-ifor-bach.html | Ifor Bach, lord of Senghennydd",
        "## The House of Caerleon",
        "Morgan was followed by his brother Iorwerth ab Owain, who held Caerleon under the king’s protection.[[cite:d13a-morg,f22b-lloyd2-caerleon]] In 1171 Henry II took Caerleon from him on the way to Ireland, and in the great revolt of 1173 Iorwerth won back the keep of Caerleon on 21 July, while his son Hywel rode through Nether Went to the walls of Chepstow.[[cite:cb18-lloyd-caerleon,cb24-coxe-caerleon,cs-lloyd-1173]] At the council of Gloucester in 1175 the Lord Rhys brought Iorwerth with the princes of the South, and Brut y Tywysogion says they came home in peace, ‘after restoring Caerleon back to Iorwerth’.[[cite:cb18-brut-caerleon,cb18-lloyd-caerleon]]",
        "Iorwerth’s son Hywel ab Iorwerth followed a path of moderation. In 1184–5 he was one of the six men who kept the castles of Glamorgan and Gwynllŵg for the king, and Gerald of Wales praised him as a man who had won the trust and respect of both nations by his fairness.[[cite:cb18-lloyd-caerleon,d13a-morg]] By Hywel’s gift the Cistercian abbey of Caerleon, later called Llantarnam, was founded in 1179, in the Glen of Teyrnon.[[cite:cb18-lloyd-caerleon,cb18-brut-caerleon]]",
        "Hywel’s son, Morgan ap Hywel, followed about 1210. In 1217 William Marshal seized Caerleon from him; the king’s court found Morgan to be its rightful owner, and he fought for it into the 1230s, but the family never won Caerleon back. He kept Machen and died a little before 15 March 1248.[[cite:d13a-morg,cb24-cadw-caerleon]]",
        "-> place-llantarnam-abbey.html | Llantarnam Abbey",
        "## A Lord of Gwent Remembered",
        "Morgan ab Owain was one of the Welsh lords who turned the wars of the 1130s into a new beginning. Grandson of a king who fell at Mynydd Carn, he took the castle of Usk, made Caerleon his own, led his men to Lincoln beside the princes of Powys and Gwynedd, and won from Henry II the king’s recognition of his lordship. He kept a court with a chief poet, as the great princes did. After his death his brother, his nephew and his great-nephew held Caerleon and Gwynllŵg for sixty years more, founded the abbey of Llantarnam and kept a Welsh lordship alive in the lowlands of Gwent, under the shadow of the great mound by the Usk. Morgan ab Owain began that story.[[cite:d13a-morg,cb25-lloyd-morgan,bk-welsh-art-of-war-abroad,cb18-lloyd-caerleon]]",
    ],
    cy=[
        "Morgan ab Owain oedd arglwydd Cymreig Gwynllŵg a Chaerllion yng nghanol y ddeuddegfed ganrif. Yn ŵyr i Garadog ap Gruffudd, o linach Rhydderch ab Iestyn, cipiodd gastell Brynbuga yn y gwrthryfel mawr wedi 1135 a’i wneud ei hun yn arglwydd Caerllion, y ddinas hynafol ar afon Wysg. Yn 1154 cydnabu’r brenin newydd, Harri II, ef yn arglwydd Caerllion. Fe’i lladdwyd yn 1158 gyda’i bencerdd, Gwrgant ap Rhys. Mae’r Bywgraffiadur yn adrodd ei hanes yn ei erthygl ar arglwydd diweddarach ei deulu, Morgan ap Hywel.[[cite:d13a-morg,cb25-lloyd-morgan,cb18-lloyd-gwynllwg]]",
        "|| Enw | Morgan ab Owain[[cite:d13a-morg]]",
        "|| Tad | Owain ap Caradog, yng Ngwynllŵg erbyn 1140[[cite:d13a-morg]]",
        "|| Taid | Caradog ap Gruffudd, a laddwyd ym Mynydd Carn yn 1081[[cite:d13a-morg,k3-caradog-dwb]]",
        "|| Arglwydd | Gwynllŵg a Chaerllion[[cite:d13a-morg,cb18-lloyd-gwynllwg]]",
        "|| Cydnabod | Gan Harri II yn arglwydd Caerllion, 1154[[cite:d13a-morg]]",
        "|| Brawd | Iorwerth ab Owain, a’i olynodd[[cite:d13a-morg,cb25-lloyd-morgan]]",
        "|| Ei fardd | Gwrgant ap Rhys[[cite:cb18-lloyd-gwynllwg,f22b-lloyd2-caerleon]]",
        "|| Bu farw | 1158[[cite:d13a-morg,f22b-lloyd2-caerleon]]",
        "## Llinach Rhydderch ab Iestyn",
        "Hanai Morgan o linach o reolwyr grymus yn ne Cymru. Mae’r Bywgraffiadur yn olrhain y teulu at Rydderch ab Iestyn, a fu’n rymus yn ne Cymru hyd 1033.[[cite:d13a-morg,psk-dwb-caradog]] Gwnaeth Caradog ap Gruffudd, ŵyr Rhydderch, ei gartref yng Ngwynllŵg a Gwent Uwch Coed. Yn 1065 ymosododd ar gaban hela newydd yr Iarll Harold ym Mhorth Sgiwed a’i ddinistrio, ac yn 1072 enillodd frwydr ar lan afon Rhymni yn erbyn tywysog Deheubarth.[[cite:vp20c7-dwb-caradog,psk-dwb-caradog]]",
        "Yn 1081 cyfarfu Caradog â Rhys ap Tewdwr a Gruffudd ap Cynan ym Mynydd Carn a syrthiodd yno.[[cite:k3-caradog-dwb,d13a-morg]] Daliodd ei fab Owain ei dir yng Ngwynllŵg, ac erbyn 1140 roedd Owain ap Caradog wedi ymsefydlu yno. Mab Owain oedd Morgan.[[cite:d13a-morg,vp20c7-dwb-caradog]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, buddugwr Mynydd Carn",
        "## Gwynllŵg",
        "Gwynllŵg oedd y cantref rhwng afon Rhymni ac afon Wysg, tir gwastad glan Môr Hafren a’r bryniau y tu ôl iddo. Gwnaeth y Normaniaid ef yn rhan o arglwyddiaeth Morgannwg, ac islaw hen eglwys Gwynllyw codasant ei brif gastell, a alwai’r Cymry yn ‘Y Castell Newydd ar Wysg’: dechrau Casnewydd.[[cite:cb18-lloyd-gwynllwg]]",
        "Ym mryniau’r cantref, serch hynny, roedd disgynyddion Caradog yn dal i arwain eu pobl. Daliai’r teulu Fachen yn yr ucheldir, ac mae’r Bywgraffiadur yn cofnodi i Forgan ap Hywel, gor-nai Morgan, gadw ei afael ar gastell Machen hyd yn oed pan gymerwyd Caerllion oddi arno.[[cite:d13a-morg]]",
        "-> place-castell-machen.html | Castell Machen",
        "## Gwrthryfel 1136",
        "Bu farw Harri I ar 1 Rhagfyr 1135, a chododd yr arglwyddi Cymreig drwy Gymru gyfan. Yng Ngwent brawd Morgan a drawodd yr ergyd fawr gyntaf. Ar 15 Ebrill 1136 marchogodd Richard fitz Gilbert, arglwydd Ceredigion, i goedwig Coed Grwyne a’i dorri i lawr gan wŷr Gwent dan Iorwerth ab Owain, ŵyr Caradog ap Gruffudd.[[cite:b3f-lloyd-1136,w3a-lloyd-1136,cb18-lloyd-gwynllwg]]",
        "Cymerodd Morgan ei ran ei hun. Ysgrifennodd Lloyd fod Morgan ab Owain, yn nyffryn isaf afon Wysg, ‘bold and aggressive; he seized the castle of Usk and contrived in the confusion of the time to make himself lord of Caerleon’ (yn eofn ac ymosodol; cipiodd gastell Brynbuga a llwyddo yn nryswch y cyfnod i’w wneud ei hun yn arglwydd Caerllion).[[cite:cb25-lloyd-morgan,f28a-lloyd-uskcastle]] Tyfodd y dryswch. Glaniodd yr Ymerodres Matilda yn Arundel ar 30 Medi 1139, a dilynodd rhyfel cartref yn Lloegr rhyngddi hi a’r Brenin Stephen, gyda bron pob un o arglwyddi’r Mers o’i phlaid.[[cite:f22b-lloyd2-caerleon]]",
        "## Lincoln, 1141",
        "Ar 2 Chwefror 1141 cyfarfu’r ddwy ochr yn Lincoln. Ymladdodd llu mawr o Gymry yno, a daeth y frwydr i ben â’r chwalfa a wnaeth Stephen yn garcharor.[[cite:g50-lloyd2-madogm]] Mae’r hanesydd Sean Davies yn enwi arweinwyr y Cymry yn Lincoln fel Morgan ab Owain, Madog ap Maredudd o Bowys a Chadwaladr ap Gruffudd o Wynedd.[[cite:bk-welsh-art-of-war-abroad]] Felly safodd arglwydd Caerllion wrth ochr tywysogion Powys a Gwynedd ar un o feysydd brwydr mawr yr oes.",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, a ymladdodd wrth ei ochr",
        "## Caerllion",
        "Caerllion oedd y wobr. Safai ei gastell ar domen enfawr, a elwir yn lleol yn ‘The Mynde’, a godwyd dros gornel dde-ddwyreiniol caer y lleng Rufeinig yn Isca. Roedd yno cyn 1086, ac mae’n codi tua 10 metr uwchlaw ei hen feili. Yn gynnar yn y ddeuddegfed ganrif fe’i daliwyd gan Robert de Chandos; yna aeth i arglwyddi Cymreig Caerllion.[[cite:cb24-cadw-caerleon]] Cofnododd William Coxe, wrth ysgrifennu yn 1801, mai ‘Iorwerth and Morgan, the sons of Owain’ (Iorwerth a Morgan, meibion Owain) a’i henillodd oddi ar Robert de Chandos.[[cite:cb24-coxe-caerleon]]",
        "Cyn codi castell Casnewydd nid oedd caer gadarn arall rhwng Cas-gwent a Chaerdydd, felly pwy bynnag a ddaliai Gaerllion a ddaliai reolaeth dros wlad eang. Roedd y tŵr mawr ar y domen yn sefyll o hyd yn nheyrnasiad y Frenhines Elisabeth, pan alwodd y bardd Thomas Churchyard ef yn ‘A castle very old, / That may not be forgot, / It stands upon a forced hill, / Not far from flowing flood’ (castell hen iawn, / na ellir ei anghofio, / saif ar fryn a godwyd, / heb fod ymhell o’r llif).[[cite:cb24-coxe-caerleon]] Roedd hefyd yn ddinas o fri mawr. Ysgrifennodd Gerallt Gymro, a’i gwelodd yn ddiweddarach yn y ganrif, am Gaerllion: ‘The Roman ambassadors here received their audience at the court of the great king Arthur’ (yma y cafodd llysgenhadon Rhufain wrandawiad yn llys y brenin mawr Arthur).[[cite:bk-glastonbury-grave-1191-hoare]]",
        "-> place-caerleon.html | Caerllion",
        "-> place-caerleon-castle.html | Castell Caerllion",
        "## Arglwydd Caerllion",
        "Yn 1154 cydnabu’r Brenin Harri II Forgan ab Owain yn arglwydd Caerllion.[[cite:d13a-morg]] Roedd yr hyn a enillodd Morgan â’r cleddyf yn nyddiau Stephen bellach yn eiddo iddo drwy air y brenin. Mae Lloyd yn ei alw’n ‘Morgan ab Owain of Gwynllwg and Caerleon’, ac mae cofnodion diweddarach yn dangos bod Caerllion yn eiddo i’r teulu ers dyddiau Stephen.[[cite:cb25-lloyd-morgan,f22b-lloyd2-caerleon]]",
        "## Ei Fardd",
        "Fel tywysogion Gwynedd a Phowys, cadwai Morgan bencerdd yn ei lys. Ei enw oedd Gwrgant ap Rhys.[[cite:cb18-lloyd-gwynllwg,f22b-lloyd2-caerleon]] Roedd Gwrgant gyda Morgan ar y diwedd.",
        "## 1158",
        "Yn 1158 daliwyd Morgan ab Owain o Wynllŵg a Chaerllion mewn rhagod a’i ladd, a bu farw ei bencerdd Gwrgant ap Rhys gydag ef.[[cite:cb18-lloyd-gwynllwg,f22b-lloyd2-caerleon]] Mae’r Bywgraffiadur yn cofnodi mai Ifor Bach a’i lladdodd.[[cite:d13a-morg]]",
        "Hon oedd yr un flwyddyn y dringodd Ifor Bach, arglwydd Senghennydd, furiau Castell Caerdydd liw nos a chipio iarll ac iarlles Caerloyw.[[cite:cf-margam,cf-lloyd-507]] Roedd bryniau Morgannwg a Gwent yn dal yn llawn o arglwyddi Cymreig yn dal eu tir, pob un â’i deulu a’i achos ei hun. Gwelodd Lloyd yng nghamp Ifor brawf fod Cymry Morgannwg, ‘though conquered, were not yet crushed’ (er eu gorchfygu, heb eu llethu eto).[[cite:cf-lloyd-507]]",
        "-> person-ifor-bach.html | Ifor Bach, arglwydd Senghennydd",
        "## Tŷ Caerllion",
        "Dilynwyd Morgan gan ei frawd Iorwerth ab Owain, a ddaliai Gaerllion dan nawdd y brenin.[[cite:d13a-morg,f22b-lloyd2-caerleon]] Yn 1171 cymerodd Harri II Gaerllion oddi arno ar ei ffordd i Iwerddon, ac yng ngwrthryfel mawr 1173 adenillodd Iorwerth dŵr Caerllion ar 21 Gorffennaf, tra marchogodd ei fab Hywel drwy Went Is Coed hyd at furiau Cas-gwent.[[cite:cb18-lloyd-caerleon,cb24-coxe-caerleon,cs-lloyd-1173]] Yng nghyngor Caerloyw yn 1175 daeth yr Arglwydd Rhys ag Iorwerth gyda thywysogion y De, a dywed Brut y Tywysogion iddynt ddod adref mewn heddwch, wedi rhoi Caerllion yn ôl i Iorwerth.[[cite:cb18-brut-caerleon,cb18-lloyd-caerleon]]",
        "Dilynodd Hywel ab Iorwerth, mab Iorwerth, lwybr cymedrol. Yn 1184–5 roedd yn un o’r chwe gŵr a gadwai gestyll Morgannwg a Gwynllŵg i’r brenin, a chanmolodd Gerallt Gymro ef fel gŵr a enillodd ymddiriedaeth a pharch y ddwy genedl drwy ei degwch.[[cite:cb18-lloyd-caerleon,d13a-morg]] Drwy rodd Hywel sefydlwyd abaty Sistersaidd Caerllion, a elwid wedyn yn Llantarnam, yn 1179, yng Nglyn Teyrnon.[[cite:cb18-lloyd-caerleon,cb18-brut-caerleon]]",
        "Dilynodd Morgan ap Hywel, mab Hywel, tua 1210. Yn 1217 cipiodd William Marshal Gaerllion oddi arno; cafodd llys y brenin mai Morgan oedd ei pherchennog cyfreithlon, ac ymladdodd drosti hyd y 1230au, ond nid adenillodd y teulu Gaerllion byth. Cadwodd Fachen a bu farw ychydig cyn 15 Mawrth 1248.[[cite:d13a-morg,cb24-cadw-caerleon]]",
        "-> place-llantarnam-abbey.html | Abaty Llantarnam",
        "## Arglwydd o Went a Gofir",
        "Roedd Morgan ab Owain yn un o’r arglwyddi Cymreig a drodd ryfeloedd y 1130au yn ddechrau newydd. Yn ŵyr i frenin a syrthiodd ym Mynydd Carn, cipiodd gastell Brynbuga, gwnaeth Gaerllion yn eiddo iddo’i hun, arweiniodd ei wŷr i Lincoln wrth ochr tywysogion Powys a Gwynedd, ac enillodd gan Harri II gydnabyddiaeth y brenin i’w arglwyddiaeth. Cadwodd lys gyda phencerdd, fel y gwnâi’r tywysogion mawr. Wedi ei farw daliodd ei frawd, ei nai a’i or-nai Gaerllion a Gwynllŵg am drigain mlynedd arall, sefydlasant abaty Llantarnam a chadw arglwyddiaeth Gymreig yn fyw yn iseldir Gwent, dan gysgod y domen fawr ger afon Wysg. Morgan ab Owain a ddechreuodd yr hanes hwnnw.[[cite:d13a-morg,cb25-lloyd-morgan,bk-welsh-art-of-war-abroad,cb18-lloyd-caerleon]]",
    ],
)
