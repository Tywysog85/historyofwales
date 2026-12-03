# More famous Welsh people, part S (3 December 2026): four poets and men of letters of the age of the Gwyneddigion and
# the first provincial eisteddfodau, from the Dictionary of Welsh Biography research of _research/day5/ (a page for every
# important Dictionary person the site lacks): Gwallter Mechain, Joseph Harris (Gomer) of Seren Gomer, Dafydd Ddu Eryri
# and Robert ap Gwilym Ddu. Their five-minute pages are in src/person_long_tudor_l.py. Era "tudor": ages12 moves anyone
# born after 1660 to the Age of Revival. Same format and house voice as people2a.py (EDITORIAL.md: proud, nothing
# negative about Welsh figures).
from people2a import P

PEOPLE = [
 P("gwallter-mechain", "tudor", "1761 – 1849", "Walter Davies (Gwallter Mechain)", "Walter Davies (Gwallter Mechain)", "Poet, scholar and eisteddfod champion", "Bardd, ysgolhaig a phencampwr eisteddfodol", "", "learning",
   "A cooper’s boy from Llanfechain who won the silver medal at Corwen in 1789 and the chief prize at Carmarthen in 1819, became a scholar parson, surveyed the farming of all Wales and edited Huw Morys and Lewys Glyn Cothi.",
   "Bachgen cowper o Lanfechain a enillodd y fedal arian yng Nghorwen yn 1789 a’r brif wobr yng Nghaerfyrddin yn 1819, a ddaeth yn offeiriad ysgolheigaidd, a ddisgrifiodd amaethyddiaeth Cymru gyfan ac a olygodd waith Huw Morys a Lewys Glyn Cothi.",
   ["Walter Davies was born at Y Wern, Llanfechain, in 1761, left school at twelve to learn the cooper’s craft and won his first fame in the eisteddfodau. With Owain Myfyr’s support he went to Oxford in 1791, took holy orders and served Montgomeryshire parishes for more than fifty years.",
    "He won at Corwen in 1789 and at Carmarthen in 1819, helped to found the provincial eisteddfod societies, wrote the Board of Agriculture’s surveys of north and south Wales, and edited Huw Morys and Lewys Glyn Cothi. He died at Llanrhaeadr-ym-Mochnant in 1849."],
   ["Ganed Walter Davies yn y Wern, Llanfechain, yn 1761, gadawodd yr ysgol yn ddeuddeg oed i ddysgu crefft y cowper, ac enillodd ei glod cyntaf yn yr eisteddfodau. Gyda chefnogaeth Owain Myfyr aeth i Rydychen yn 1791, cymerodd urddau eglwysig a gwasanaethu plwyfi Sir Drefaldwyn am dros hanner can mlynedd.",
    "Enillodd yng Nghorwen yn 1789 ac yng Nghaerfyrddin yn 1819, helpodd i sefydlu’r cymdeithasau eisteddfodol taleithiol, ysgrifennodd arolygon y Bwrdd Amaeth ar ogledd a de Cymru, a golygodd waith Huw Morys a Lewys Glyn Cothi. Bu farw yn Llanrhaeadr-ym-Mochnant yn 1849."]),
 P("joseph-harris-gomer", "tudor", "1773 – 1825", "Joseph Harris (Gomer)", "Joseph Harris (Gomer)", "Founder of Seren Gomer", "Sylfaenydd Seren Gomer", "", "learning",
   "Baptist minister of Back Street, Swansea, who on 1 January 1814 founded Seren Gomer, the first weekly newspaper wholly in Cymraeg, and is called the father of the Welsh newspaper.",
   "Gweinidog y Bedyddwyr yn yr Heol Gefn, Abertawe, a sefydlodd Seren Gomer ar 1 Ionawr 1814, y papur wythnosol cyntaf yn gyfan gwbl yn Gymraeg, ac a elwir yn dad y newyddiadur Cymraeg.",
   ["Joseph Harris was born in 1773 at Llantydewi, near Wolfscastle in Pembrokeshire, the son of a farm bailiff. He began to preach after the revival at Puncheston in 1795, and in 1801 he became minister of the Back Street chapel in Swansea, where he also kept a school and a bookshop.",
    "In 1814 he founded Seren Gomer, a weekly newspaper in Cymraeg for the whole of Wales, and in 1818 he made it a lasting success as a fortnightly. He wrote hymns, defended the faith in print and helped translate Gill’s Commentary. He died in 1825."],
   ["Ganed Joseph Harris yn 1773 yn Llantydewi, ger Cas-blaidd yn Sir Benfro, yn fab i hwsmon. Dechreuodd bregethu wedi diwygiad Cas-mael yn 1795, ac yn 1801 daeth yn weinidog capel yr Heol Gefn yn Abertawe, lle cadwai hefyd ysgol a siop lyfrau.",
    "Yn 1814 sefydlodd Seren Gomer, papur newydd wythnosol Cymraeg i Gymru gyfan, ac yn 1818 fe’i gwnaeth yn llwyddiant parhaol fel papur pythefnosol. Ysgrifennodd emynau, amddiffynnodd y ffydd mewn print a helpodd i gyfieithu Esboniad Gill. Bu farw yn 1825."]),
 P("dafydd-ddu-eryri", "tudor", "1759 – 1822", "David Thomas (Dafydd Ddu Eryri)", "David Thomas (Dafydd Ddu Eryri)", "Teacher of the poets of Eryri", "Athro beirdd Eryri", "", "learning",
   "Weaver’s son of Waunfawr who taught the rules of Welsh poetry to a whole school of young poets in Caernarfonshire, won the Gwyneddigion’s medals, ran their eisteddfodau in the north and published Corff y Gainc in 1810.",
   "Mab i wehydd o’r Waunfawr a ddysgodd reolau barddoniaeth Gymraeg i ysgol gyfan o feirdd ifainc yn Sir Gaernarfon, a enillodd fedalau’r Gwyneddigion, a drefnodd eu heisteddfodau yn y gogledd ac a gyhoeddodd Corff y Gainc yn 1810.",
   ["David Thomas was born at Waunfawr in 1759, the son of a weaver and Methodist exhorter. He learnt the old poets from borrowed books, and from 1784 he gathered the poets of Caernarfonshire to teach them the strict metres. He kept school in many parishes from 1787.",
    "He won the Gwyneddigion’s medals at St Asaph and Llanrwst, organised eisteddfodau for them, and was the surest authority of his day on cynghanedd. His book Corff y Gainc came out in 1810. He drowned crossing the river Cegin in 1822."],
   ["Ganed David Thomas yn y Waunfawr yn 1759, yn fab i wehydd a chynghorwr Methodistaidd. Dysgodd yr hen feirdd o lyfrau benthyg, ac o 1784 casglodd feirdd Sir Gaernarfon ynghyd i ddysgu’r mesurau caeth iddynt. Cadwodd ysgol mewn llawer plwyf o 1787.",
    "Enillodd fedalau’r Gwyneddigion yn Llanelwy a Llanrwst, trefnodd eisteddfodau iddynt, ac ef oedd awdurdod sicraf ei ddydd ar y gynghanedd. Daeth ei lyfr Corff y Gainc allan yn 1810. Boddodd wrth groesi afon Cegin yn 1822."]),
 P("robert-ap-gwilym-ddu", "tudor", "1766 – 1850", "Robert Williams (Robert ap Gwilym Ddu)", "Robert Williams (Robert ap Gwilym Ddu)", "Poet and hymn-writer of Eifionydd", "Bardd ac emynydd Eifionydd", "", "learning",
   "Farmer-poet of Betws Fawr, Llanystumdwy, a master of the englyn, whose home was a meeting-place of cultured Wales and whose hymn ‘Mae’r gwaed a redodd ar y groes’ is still sung.",
   "Bardd-amaethwr y Betws Fawr, Llanystumdwy, meistr ar yr englyn, yr oedd ei gartref yn gyrchfan Cymry diwylliedig, ac y mae ei emyn ‘Mae’r gwaed a redodd ar y groes’ yn dal i gael ei ganu.",
   ["Robert Williams was born in 1766 at Betws Fawr, a farm in the parish of Llanystumdwy, and learnt the poet’s craft from the poets of Eifionydd. He farmed all his life and gave his leisure to Welsh literature, theology, music and the past.",
    "He was a master of the strict metres, a friend of Dewi Wyn and of John Richard Jones of Ramoth, and above all a religious poet. His elegy for his daughter is among the most moving in Cymraeg. He died in 1850 and lies at Aber-erch."],
   ["Ganed Robert Williams yn 1766 yn y Betws Fawr, fferm ym mhlwyf Llanystumdwy, a dysgodd grefft y bardd gan feirdd Eifionydd. Bu’n amaethu ar hyd ei oes a rhoddodd ei hamdden i lenyddiaeth Gymraeg, diwinyddiaeth, cerddoriaeth a hynafiaethau.",
    "Roedd yn feistr ar y mesurau caeth, yn gyfaill i Ddewi Wyn ac i John Richard Jones o Ramoth, ac yn fwy na dim yn fardd crefyddol. Mae ei alarnad i’w ferch ymhlith y dwysaf yn y Gymraeg. Bu farw yn 1850 ac mae’n gorwedd yn Aber-erch."]),
]
