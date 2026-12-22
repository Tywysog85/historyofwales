# Kings of Rhos, Arthurian night 5, part A (23 December 2026; /mnt/project-files/arthurian-mine/brief.md): two new
# people of the line of Cunedda. Cynlas Goch, king of Rhos, the Cuneglasus of Gildas, whose fortress, the bear's den,
# is held to be Din Eirth on Bryn Euryn; and his father Owain Ddantgwyn, king in Rhos, brother of Cadwallon Lawhir and
# father of the saints Einion Frenin, Seiriol and Meirion. Fuller pages in src/person_long_saints_n.py; In Brief in
# src/inbrief_am5a.py; questions in src/faq_am5a.py. Same format and house voice as people2a.py. Era "saints"; dates
# are the recorded floruits (Cynlas when Gildas wrote, c. 540; Owain c. 480, as in the Rhos list in src/royal.py;
# Bartrum's reckoned births, 440 and 470, are told in the pages).
from people2a import P

PEOPLE = [
 P("cynlas-goch", "saints", "fl. c. 540", "Cynlas Goch", "Cynlas Goch",
   "King of Rhos, one of the five kings named by Gildas", "Brenin Rhos, un o’r pum brenin a enwodd Gildas", "", "rulers",
   "King of Rhos in Gwynedd, great-grandson of Cunedda and first cousin of Maelgwn Gwynedd. Gildas named him Cuneglasus among the five kings of Britain and set him in a chariot from the bear’s den, held to be Din Eirth on Bryn Euryn above Rhos-on-Sea.",
   "Brenin Rhos yng Ngwynedd, gor-ŵyr Cunedda a chefnder cyntaf Maelgwn Gwynedd. Enwodd Gildas ef yn Guneglasus ymhlith pum brenin Prydain a’i osod mewn cerbyd o ffau’r arth, y credir mai Din Eirth ar Fryn Euryn uwchben Llandrillo-yn-Rhos ydyw.",
   ["Cynlas Goch, Cinglas in the oldest Welsh pedigrees, was the son of Owain Ddantgwyn, son of Einion Yrth, son of Cunedda Wledig, and so a first cousin of Maelgwn Gwynedd. He ruled Rhos, the land between the Conwy and the Clwyd, and his line ruled in Gwynedd until Hywel ap Caradog died in 825.",
    "Gildas named him Cuneglasus among the five kings of Britain in The Ruin of Britain, a leader from his youth who drove a chariot from the bear’s den. That den is held to be Dinerth or Din Eirth, the fort of the bear, on Bryn Euryn. His brothers were the saints Einion Frenin, Seiriol and Meirion."],
   ["Roedd Cynlas Goch, Cinglas yn yr achau Cymreig hynaf, yn fab i Owain Ddantgwyn fab Einion Yrth fab Cunedda Wledig, ac felly’n gefnder cyntaf i Faelgwn Gwynedd. Teyrnasodd ar Ros, y wlad rhwng Conwy a Chlwyd, a theyrnasodd ei linach yng Ngwynedd nes i Hywel ap Caradog farw yn 825.",
    "Enwodd Gildas ef yn Guneglasus ymhlith pum brenin Prydain yn Dinistr Prydain, arweinydd o’i ieuenctid a yrrai gerbyd o ffau’r arth. Credir mai’r ffau honno yw Dinerth neu Din Eirth, caer yr arth, ar Fryn Euryn. Ei frodyr oedd y saint Einion Frenin, Seiriol a Meirion."]),
 P("owain-ddantgwyn", "saints", "fl. c. 480", "Owain Ddantgwyn", "Owain Ddantgwyn",
   "King in Rhos, father of Cynlas and of Saint Seiriol", "Brenin yn Rhos, tad Cynlas a Sant Seiriol", "", "rulers",
   "Owain White-tooth, king in Rhos, son of Einion Yrth and grandson of Cunedda, brother of Cadwallon Lawhir. The pedigrees make him the father of Cynlas, king of Rhos, and of the saints Einion Frenin, Seiriol and Meirion.",
   "Owain Ddantgwyn, brenin yn Rhos, mab Einion Yrth ac ŵyr Cunedda, brawd Cadwallon Lawhir. Mae’r achau’n ei wneud yn dad i Gynlas, brenin Rhos, ac i’r saint Einion Frenin, Seiriol a Meirion.",
   ["Owain Ddantgwyn, ‘Eugein dant guin’ in the oldest Welsh pedigrees, was the son of Einion Yrth, son of Cunedda Wledig, and the brother of Cadwallon Lawhir, father of Maelgwn Gwynedd. He stands at the head of the line of the kings of Rhos, whose last king in the pedigrees, Hywel ap Caradog, died in 825.",
    "His son Cynlas was one of the five kings named by Gildas. Bonedd y Saint names three more sons, the saints Einion Frenin of Llanengan, Seiriol of Penmon and Meirion of Merthyr Meirion, and some copies add Hawystl Gloff, father of the saints Tyfrydog, Teyrnog and Tudur."],
   ["Roedd Owain Ddantgwyn, ‘Eugein dant guin’ yn yr achau Cymreig hynaf, yn fab i Einion Yrth fab Cunedda Wledig, ac yn frawd i Gadwallon Lawhir, tad Maelgwn Gwynedd. Saif ar ben llinach brenhinoedd Rhos, y bu farw ei brenin olaf yn yr achau, Hywel ap Caradog, yn 825.",
    "Roedd ei fab Cynlas yn un o’r pum brenin a enwodd Gildas. Mae Bonedd y Saint yn enwi tri mab arall, y saint Einion Frenin o Lanengan, Seiriol o Benmon a Meirion o Ferthyr Meirion, ac mae rhai copïau’n ychwanegu Hawystl Gloff, tad y saint Tyfrydog, Teyrnog a Thudur."]),
]
