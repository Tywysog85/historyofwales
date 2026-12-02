# More famous Welsh people, part Q (2 December 2026): four people of the eighteenth-century awakening from the
# Dictionary of Welsh Biography research of _research/day4/ (a page for every important Dictionary person the site
# lacks): Madam Bridget Bevan, Richard and William Morris of Anglesey, and Peter Williams the Bible commentator.
# Their five-minute pages are in src/person_long_tudor_j.py. Era "tudor": ages12 moves anyone born after 1660 to the
# Age of Revival. Same format and house voice as people2a.py (EDITORIAL.md: proud, nothing negative about Welsh figures).
from people2a import P

PEOPLE = [
 P("bridget-bevan", "tudor", "1698 – 1779", "Madam Bridget Bevan", "Madam Bridget Bevan", "Patron of the circulating schools", "Noddwraig yr ysgolion cylchynol", "", "learning",
   "Lady of Laugharne who was the chief patron and adviser of Griffith Jones’s Welsh circulating schools and, after his death in 1761, led them herself for eighteen years, to their best year of all in 1773.",
   "Boneddiges o Dalacharn a fu’n brif noddwraig a chynghorwraig ysgolion cylchynol Cymraeg Griffith Jones ac, wedi ei farw yn 1761, a’u harweiniodd ei hun am ddeunaw mlynedd, hyd at eu blwyddyn orau oll yn 1773.",
   ["Bridget Vaughan was the youngest daughter of John Vaughan of Derllys Court, who ran the charity schools of Carmarthenshire, and in 1721 she married Arthur Bevan of Laugharne, MP and judge. She founded schools of her own and became Griffith Jones’s chief patron and adviser.",
    "Griffith Jones died in her home in 1761 and left her the schools’ funds. Under her care they reached 242 schools and 13,205 pupils in 1773. She died in 1779 and lies beside him in Llanddowror church."],
   ["Merch ieuengaf John Vaughan o Gwrt Derllys, trefnydd ysgolion elusennol Sir Gaerfyrddin, oedd Bridget Vaughan, ac yn 1721 priododd Arthur Bevan o Dalacharn, aelod seneddol a barnwr. Sefydlodd ysgolion ei hun a daeth yn brif noddwraig a chynghorwraig Griffith Jones.",
    "Bu farw Griffith Jones yn ei chartref yn 1761 a gadawodd iddi gronfa’r ysgolion. Dan ei gofal hi cyrhaeddwyd 242 o ysgolion a 13,205 o ddisgyblion yn 1773. Bu farw yn 1779 ac mae’n gorwedd wrth ei ochr yn eglwys Llanddowror."]),
 P("richard-morris", "tudor", "1703 – 1779", "Richard Morris", "Richard Morris", "Founder of the Cymmrodorion", "Sylfaenydd y Cymmrodorion", "", "learning",
   "The second of the Morris brothers of Anglesey, a London clerk who edited the Welsh Bible of 1746, founded the Cymmrodorion Society in 1751, led it for twenty-eight years and dreamed of a national library for Wales.",
   "Yr ail o Forrisiaid Môn, clerc yn Llundain a olygodd Feibl Cymraeg 1746, a sefydlodd Gymdeithas y Cymmrodorion yn 1751, a’i llywyddodd am wyth mlynedd ar hugain ac a freuddwydiodd am lyfrgell genedlaethol i Gymru.",
   ["Richard Morris was born in 1703 at Y Fferem, Llanfihangel Tre’r Beirdd, Anglesey, and went to London in 1722 as a clerk. He oversaw the S.P.C.K. Welsh Bible of 1746 and rose to be Chief Clerk for Foreign Accounts in the Navy Office.",
    "In September 1751 he founded the Cymmrodorion, and was its president until his death in 1779. He helped Goronwy Owen and Ieuan Fardd, saved his brother Lewis’s manuscripts, and left his own books to the Welsh School in London."],
   ["Ganed Richard Morris yn 1703 yn y Fferem, Llanfihangel Tre’r Beirdd, Môn, ac aeth i Lundain yn 1722 yn glerc. Arolygodd Feibl Cymraeg y S.P.C.K. yn 1746 a chododd yn Brif Glerc y Cyfrifon Tramor yn Swyddfa’r Llynges.",
    "Ym mis Medi 1751 sefydlodd y Cymmrodorion, a bu’n llywydd hyd ei farw yn 1779. Helpodd Oronwy Owen a Ieuan Fardd, achubodd lawysgrifau ei frawd Lewis, a gadawodd ei lyfrau ei hun i’r Ysgol Gymraeg yn Llundain."]),
 P("william-morris-anglesey", "tudor", "1705 – 1763", "William Morris of Anglesey", "William Morris o Fôn", "Botanist and letter-writer of Holyhead", "Llysieuegwr a llythyrwr Caergybi", "", "learning",
   "The third of the Morris brothers of Anglesey, customs officer at Holyhead, botanist, choirmaster and collector of manuscripts, whose letters are the richest record we have of life in Anglesey in the eighteenth century.",
   "Y trydydd o Forrisiaid Môn, swyddog tollau yng Nghaergybi, llysieuegwr, côrfeistr a chasglwr llawysgrifau, y mae ei lythyrau’n gofnod cyfoethocaf sydd gennym o fywyd Môn yn y ddeunawfed ganrif.",
   ["William Morris was born in 1705 at Y Fferem, Llanfihangel Tre’r Beirdd. From 1737 until his death he served the customs at Holyhead, where he was also choirmaster, country doctor and adviser to all.",
    "He knew the plants of Anglesey better than anyone, collected the old manuscripts, chose the Cymmrodorion’s first corresponding members and helped Goronwy Owen. Two-thirds of the Morris Letters are his. He died in 1763."],
   ["Ganed William Morris yn 1705 yn y Fferem, Llanfihangel Tre’r Beirdd. O 1737 hyd ei farw gwasanaethodd y tollau yng Nghaergybi, lle bu hefyd yn gôrfeistr, yn feddyg gwlad ac yn gynghorwr i bawb.",
    "Adwaenai blanhigion Môn yn well na neb, casglodd yr hen lawysgrifau, dewisodd aelodau gohebol cyntaf y Cymmrodorion a helpodd Oronwy Owen. Ei eiddo ef yw dwy ran o dair o Lythyrau’r Morrisiaid. Bu farw yn 1763."]),
 P("peter-williams", "tudor", "1723 – 1796", "Peter Williams", "Peter Williams", "Bible commentator of the revival", "Esboniwr Beiblaidd y diwygiad", "", "faith",
   "Methodist preacher of Carmarthenshire whose Welsh Bible of 1770, with a commentary on every chapter, was loved in Wales for generations; he also gave the world the English words of ‘Guide me, O thou great Jehovah’.",
   "Pregethwr Methodistaidd o Sir Gaerfyrddin y bu ei Feibl Cymraeg yn 1770, gydag esboniad ar bob pennod, yn annwyl yng Nghymru am genedlaethau; ef hefyd a roddodd i’r byd eiriau Saesneg ‘Guide me, O thou great Jehovah’.",
   ["Peter Williams was born in 1723 at Llansadyrnin and was won to the revival by a sermon of George Whitefield while at school in Carmarthen in 1743. From 1747 he travelled Wales as one of the leaders of the Methodists, and he settled at Gelli Lednais, Llandyfaelog.",
    "Beibl Peter Williams, first published in 1770, went into edition after edition, and his concordance of 1773 helped the ordinary people of Wales to study the Bible. He wrote hymns and many books, and died in 1796."],
   ["Ganed Peter Williams yn 1723 yn Llansadyrnin a’i ennill i’r diwygiad gan bregeth George Whitefield tra oedd yn yr ysgol yng Nghaerfyrddin yn 1743. O 1747 teithiodd Gymru yn un o arweinwyr y Methodistiaid, ac ymsefydlodd yn y Gelli Lednais, Llandyfaelog.",
    "Aeth Beibl Peter Williams, a gyhoeddwyd gyntaf yn 1770, i argraffiad ar ôl argraffiad, a helpodd ei fynegair yn 1773 werin Cymru i astudio’r Beibl. Ysgrifennodd emynau a llawer o lyfrau, a bu farw yn 1796."]),
]
