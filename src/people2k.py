# More famous Welsh people, part K (23 November 2026): poets from the Dictionary of Welsh Biography research of
# _research/day1/ (Ifan: a page for every important Dictionary person the site lacks). Their five-minute pages are in
# src/person_long_medieval_c.py (Gwalchmai ap Meilyr, Dafydd Benfras) and src/person_long_glyndwr_d.py (Madog Benfras,
# Siôn Cent). The id "gwalchmai" is Gwalchmai fab Gwyar, so the poet is "gwalchmai-ap-meilyr".
# Same format and house voice as people2a.py (EDITORIAL.md: proud, nothing negative about Welsh figures).
from people2a import P

PEOPLE = [
 P("gwalchmai-ap-meilyr", "medieval", "fl. 1130–1180", "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr", "Poet of Owain Gwynedd", "Bardd Owain Gwynedd", "", "words",
   "Court poet of Môn, son of Meilyr Brydydd, who sang for Owain Gwynedd and Madog ap Maredudd and made the Gorhoffedd, a masterpiece of the twelfth century.",
   "Bardd llys o Fôn, mab Meilyr Brydydd, a ganodd i Owain Gwynedd ac i Fadog ap Maredudd ac a luniodd y Gorhoffedd, un o uchelgampau’r ddeuddegfed ganrif.",
   ["Gwalchmai was the son of Meilyr Brydydd, chief poet of Gruffudd ap Cynan, and he was already singing before 1132. He sang to Owain Gwynedd and his brothers, to Owain’s sons Dafydd and Rhodri, and to Madog ap Maredudd of Powys.",
    "His poems tell of Owain’s wars in the south in 1136 to 1138 and of the battle of Tal Moelfre in 1157, and his Gorhoffedd joins nature, love and boast. His sons Meilyr and Einion were poets too, and the village of Trewalchmai in Môn still carries his name."],
   ["Roedd Gwalchmai yn fab i Feilyr Brydydd, pencerdd Gruffudd ap Cynan, ac roedd eisoes yn canu cyn 1132. Canodd i Owain Gwynedd a’i frodyr, i Ddafydd a Rhodri feibion Owain, ac i Fadog ap Maredudd o Bowys.",
    "Mae ei gerddi’n sôn am ryfeloedd Owain yn y de rhwng 1136 a 1138 ac am frwydr Tal Moelfre yn 1157, ac mae ei Orhoffedd yn uno natur, serch ac ymffrost. Roedd ei feibion Meilyr ac Einion yn feirdd hefyd, ac mae pentref Trewalchmai ym Môn yn dwyn ei enw o hyd."]),
 P("dafydd-benfras", "medieval", "fl. 1230–1260", "Dafydd Benfras", "Dafydd Benfras", "Chief poet of Gwynedd", "Pencerdd Gwynedd", "", "words",
   "The poet of Môn who praised Llywelyn the Great, made the elegies of Llywelyn and his sons Gruffudd and Dafydd, and called himself pencerdd of Llywelyn ap Gruffudd.",
   "Bardd o Fôn a folodd Lywelyn Fawr, a luniodd farwnadau Llywelyn a’i feibion Gruffudd a Dafydd, ac a’i galwodd ei hun yn bencerdd Llywelyn ap Gruffudd.",
   ["Dafydd Benfras was the son of Llywarch, and his home was in Môn. He sang the praise of Llywelyn ab Iorwerth and his elegy in 1240, and elegies too for Gruffudd ap Llywelyn in 1244 and Dafydd ap Llywelyn in 1246.",
    "He praised the young Llywelyn ap Gruffudd and his first victories, in Ceredigion in 1256 and in Dyfed and Glamorgan in 1257. Bleddyn Fardd’s elegy for him tells that he was killed in Deheubarth and buried at Llangadog."],
   ["Roedd Dafydd Benfras yn fab i Lywarch, a Môn oedd ei gartref. Canodd fawl i Lywelyn ab Iorwerth a’i farwnad yn 1240, a marwnadau hefyd i Ruffudd ap Llywelyn yn 1244 ac i Ddafydd ap Llywelyn yn 1246.",
    "Canodd glod Llywelyn ap Gruffudd ifanc a’i fuddugoliaethau cyntaf, yng Ngheredigion yn 1256 ac yn Nyfed a Morgannwg yn 1257. Mae marwnad Bleddyn Fardd iddo yn dweud iddo gael ei ladd yn y Deheubarth a’i gladdu yn Llangadog."]),
 P("madog-benfras", "medieval", "fl. c. 1320–1360", "Madog Benfras", "Madog Benfras", "Poet of the cywydd", "Bardd y cywydd", "", "words",
   "Love poet of Marchwiail, near Wrexham, one of the first poets of the cywydd and a close friend of Dafydd ap Gwilym, for whom he made an elegy.",
   "Bardd serch o Farchwiail, ger Wrecsam, un o feirdd cyntaf y cywydd a chyfaill agos i Ddafydd ap Gwilym, y lluniodd farwnad iddo.",
   ["Madog Benfras came of a family of Marchwiail in Denbighshire, and his two brothers, Llywelyn Llogell, the parish priest, and Ednyfed, were poets too. In 1340 he was a plaintiff in cases tried at Wrexham.",
    "He and Dafydd ap Gwilym each made an elegy for the other. A few of his poems survive: love poems, a cywydd to the salt merchant, and his elegy for Dafydd."],
   ["Roedd Madog Benfras o deulu o Farchwiail yn sir Ddinbych, ac roedd ei ddau frawd, Llywelyn Llogell, person y plwyf, ac Ednyfed, yn feirdd hefyd. Yn 1340 roedd yn erlynydd mewn achosion yn llysoedd Wrecsam.",
    "Lluniodd ef a Dafydd ap Gwilym farwnad y naill i’r llall. Mae ychydig o’i gerddi ar gael: cerddi serch, cywydd i’r Halaenwr, a’i farwnad i Ddafydd."]),
 P("sion-cent", "medieval", "c. 1367–c. 1430", "Siôn Cent", "Siôn Cent", "Poet of the vanity of the world", "Bardd gwagedd y byd", "", "words",
   "The poet of the age of Glyndŵr who sang, not of feasts and patrons, but of the shortness of life, of death and of the last judgement.",
   "Bardd oes Glyndŵr a ganodd, nid am wleddoedd a noddwyr, ond am fyrder bywyd, am angau ac am y farn olaf.",
   ["Siôn Cent wrote his poems between about 1400 and 1430. He praised Brycheiniog, which he knew and loved, and his other cywyddau are religious poems on the uncertainty of life, death and judgement.",
    "He answered Rhys Goch Eryri and Llywelyn ap y Moel in a famous debate on the awen, the gift of poetry, and his cywyddau are divided into stanzas, each ending with the same line."],
   ["Canodd Siôn Cent ei gerddi rhwng tua 1400 a 1430. Canodd fawl i Frycheiniog, gwlad yr oedd yn ei hadnabod ac yn ei charu, a cherddi crefyddol am ansicrwydd bywyd, angau a’r farn yw ei gywyddau eraill.",
    "Atebodd Rys Goch Eryri a Llywelyn ap y Moel mewn dadl enwog am yr awen, a rhennir ei gywyddau’n benillion, a’r un llinell yn cloi pob un."]),
]
