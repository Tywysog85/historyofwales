# Arthur's circle, Arthurian night 1, part A (22 December 2026; /mnt/project-files/arthurian-mine/brief.md): two new
# people of Arthur's family in the Welsh stories and pedigrees. Amlawdd Wledig, father of Eigr and so Arthur's
# grandfather in Culhwch ac Olwen, the Brut and the genealogies; and Gwrfoddw Hen, Arthur's uncle, his mother's brother,
# who fell in the hunting of the Twrch Trwyth, with Gwrfoddw king of Ergyng of the Book of Llandaff, whom Anscombe and
# Wade-Evans took to be the same man. Fuller pages in src/person_long_saints_f.py; In Brief in src/inbrief_am1a.py;
# questions in src/faq_am1a.py. Same format and house voice as people2a.py and arthur_circle.py. Era "saints", date
# "Age of Arthur" (story people, as Eigr and Llacheu); the king's charters (c. 615 and c. 619) are told in the text.
from people2a import P

PEOPLE = [
 P("amlawdd-wledig", "saints", "Age of Arthur", "Amlawdd Wledig", "Amlawdd Wledig",
   "Father of Eigr and grandfather of King Arthur", "Tad Eigr a thaid y Brenin Arthur", "", "rulers",
   "The prince whom the Welsh pedigrees, the Brut and the story of Culhwch and Olwen make the father of Eigr, Arthur’s mother. Through his many daughters Arthur was cousin to Culhwch, to Saint Illtud and to a whole household of saints.",
   "Y tywysog y mae’r achau Cymreig, y Brut a stori Culhwch ac Olwen yn ei wneud yn dad i Eigr, mam Arthur. Drwy ei ferched niferus roedd Arthur yn gefnder i Gulhwch, i Sant Illtud ac i deulu cyfan o saint.",
   ["Amlawdd Wledig, Prince Anlawdd in Lady Charlotte Guest’s English, is the father of Eigr, mother of King Arthur, in the Welsh Brut and the Welsh pedigrees. The story of Culhwch and Olwen makes his daughter Goleuddydd the mother of Culhwch, and so Culhwch is Arthur’s cousin. The Life of Saint Illtud calls him Anblaud, king of Britain, and makes his daughter Rieinwylydd the mother of Illtud.",
    "Bonedd y Saint names another daughter, Tywanwedd, as the mother of the saints Tyfrydog, Deifer, Teyrnog, Tudur and Marchell, and a later copy makes his daughter Gwyar the wife of Geraint ab Erbin. His wife, in the genealogies, was Gwen, daughter of Cunedda Wledig. Culhwch and Olwen names four of his sons as Arthur’s uncles at Arthur’s court."],
   ["Amlawdd Wledig, y Tywysog Anlawdd yn Saesneg yr Arglwyddes Charlotte Guest, yw tad Eigr, mam y Brenin Arthur, yn y Brut Cymraeg ac yn yr achau Cymreig. Mae stori Culhwch ac Olwen yn gwneud ei ferch Goleuddydd yn fam i Gulhwch, ac felly mae Culhwch yn gefnder i Arthur. Mae Buchedd Sant Illtud yn ei alw’n Anblaud, brenin Prydain, ac yn gwneud ei ferch Rieinwylydd yn fam i Illtud.",
    "Mae Bonedd y Saint yn enwi merch arall, Tywanwedd, yn fam i’r saint Tyfrydog, Deifer, Teyrnog, Tudur a Marchell, ac mae copi diweddarach yn gwneud ei ferch Gwyar yn wraig i Geraint ab Erbin. Ei wraig, yn yr achau, oedd Gwen, merch Cunedda Wledig. Mae Culhwch ac Olwen yn enwi pedwar o’i feibion yn ewythrod i Arthur yn llys Arthur."]),
 P("gwrfoddw-hen", "saints", "Age of Arthur", "Gwrfoddw Hen", "Gwrfoddw Hen",
   "Arthur’s uncle, who fell in the hunting of the Twrch Trwyth", "Ewythr Arthur, a syrthiodd yn hela’r Twrch Trwyth", "", "rulers",
   "Arthur’s uncle, his mother’s brother, at Arthur’s court in Culhwch and Olwen, who fell at Ystrad Yw in the hunting of the Twrch Trwyth. A king Gwrfoddw of Ergyng gave Bolgros on the Wye to the church after a victory over the Saxons, and two scholars took the two to be one man.",
   "Ewythr Arthur, brawd ei fam, yn llys Arthur yn Culhwch ac Olwen, a syrthiodd yn Ystrad Yw wrth hela’r Twrch Trwyth. Rhoddodd brenin o’r enw Gwrfoddw yn Ergyng Folgros ar lan Gwy i’r eglwys wedi buddugoliaeth dros y Saeson, ac fe gymerodd dau ysgolhaig mai’r un gŵr oedd y ddau.",
   ["Gwrfoddw Hen, Gwrbothu Hen in the Red Book of Hergest, stands at Arthur’s court in the story of Culhwch and Olwen beside his brother Llygadrudd Emys: ‘uncles unto Arthur were they, his mother’s brothers’. In the hunting of the great boar Twrch Trwyth, the young boar Llwydog killed them both at Ystrad Yw, where the men of Llydaw had come to meet him.",
    "The Book of Llandaff records a king Gwrfoddw of Ergyng who, after a victory in battle over the Saxons, gave Bolgros on the banks of the Wye to Bishop Ufelwy, and founded a church of the Holy Trinity in Ergyng. Alfred Anscombe and A. W. Wade-Evans took Arthur’s uncle and the king of Ergyng to be one man."],
   ["Saif Gwrfoddw Hen, Gwrbothu Hen yn Llyfr Coch Hergest, yn llys Arthur yn stori Culhwch ac Olwen wrth ochr ei frawd Llygadrudd Emys: ‘ewythred Arthur oeddynt, brodyr ei fam’. Wrth hela’r baedd mawr Twrch Trwyth, lladdodd y baedd ifanc Llwydog y ddau yn Ystrad Yw, lle roedd gwŷr Llydaw wedi dod i’w gyfarfod.",
    "Mae Llyfr Llandaf yn cofnodi brenin o’r enw Gwrfoddw yn Ergyng a roddodd, wedi buddugoliaeth mewn brwydr dros y Saeson, Folgros ar lan Gwy i’r Esgob Ufelwy, ac a sefydlodd eglwys y Drindod Sanctaidd yn Ergyng. Cymerodd Alfred Anscombe ac A. W. Wade-Evans mai’r un gŵr oedd ewythr Arthur a brenin Ergyng."]),
]
