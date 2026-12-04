# More famous Welsh people, part T (4 December 2026): Theophilus Jones of Brecon (1759–1812), historian of
# Brecknockshire and grandson of Theophilus Evans of the Drych. His ten-minute page is in src/person_long_tudor_m.py.
# Era "tudor": ages12 moves anyone born after 1660 to the Age of Revival. Same format and house voice as people2a.py.
from people2a import P
import constantine as _CON

PEOPLE = [
 P("theophilus-jones", "tudor", "1759–1812", "Theophilus Jones", "Theophilus Jones", "Historian of Brecknockshire", "Hanesydd Brycheiniog", "", "learning",
   "Brecon lawyer and grandson of Theophilus Evans, who walked every parish of his county and wrote A History of the County of Brecknock (1805, 1809), the finest of the old Welsh county histories. He lies in his grandfather’s grave at Llangammarch.",
   "Cyfreithiwr o Aberhonddu ac ŵyr i Theophilus Evans, a gerddodd bob plwyf yn ei sir ac a ysgrifennodd Hanes Sir Frycheiniog (1805, 1809), y gorau o hen hanesion siroedd Cymru. Gorwedd ym medd ei daid yn Llangamarch.",
   ["Theophilus Jones was born in Brecon in 1759 and spent much of his boyhood at Llwyn Einion in Llangammarch, the home of his grandfather Theophilus Evans, whose papers he inherited.",
    "A lawyer and deputy registrar of the archdeaconry of Brecon, he gave up his practice to write the history of his county, visiting every parish. His History of Brecknockshire appeared in 1805 and 1809, and at his own wish he was buried in his grandfather’s grave at Llangammarch."],
   ["Ganed Theophilus Jones yn Aberhonddu yn 1759 a threuliodd ran helaeth o’i blentyndod yn Llwyn Einion, Llangamarch, cartref ei daid Theophilus Evans, ac ef a etifeddodd ei bapurau.",
    "Yn gyfreithiwr ac yn ddirprwy gofrestrydd archddiaconiaeth Brycheiniog, rhoes y gorau i’w bractis er mwyn ysgrifennu hanes ei sir, gan ymweld â phob plwyf. Daeth ei Hanes Sir Frycheiniog allan yn 1805 a 1809, ac yn ôl ei ddymuniad ei hun fe’i claddwyd ym medd ei daid yn Llangamarch."]),
]

# Person pages that link to one another (build.py see_links): grandfather, friends and helpers
for _k, _v in {"theophilus-jones": ["theophilus-evans", "gwallter-mechain", "carnhuanawc", "ellis-wynne", "aneirin"],
               "theophilus-evans": ["theophilus-jones"], "gwallter-mechain": ["theophilus-jones"],
               "carnhuanawc": ["theophilus-jones"]}.items():
    _CON.SEE.setdefault(_k, [])
    _CON.SEE[_k] += [x for x in _v if x not in _CON.SEE[_k]]
