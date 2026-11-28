"""Full pages for the medieval people whose short text is in src/long.py or data.py (3-minute pages, Ifan,
17 November 2026: "Yes, write all 55"). GROW[person id] = the new text, added after the short text. Loaded by
src/person_long.py (grow())."""

CITES = {}
GROW = {}

# Already three minutes or more: written up as they stand, so that they read like the other person pages.
for _k in ("geoffrey-of-monmouth", "owain-gwynedd", "owain-cyfeiliog", "gerallt-gymro"):
    GROW[_k] = dict(en=[], cy=[])

GROW["dafydd-ap-llywelyn"] = dict(en=[
    "## The heir and Rome",
    "Dafydd was born about 1208, the only son of Llywelyn and Siwan, and from his birth he was seen as the heir. When he came to rule in 1240, his father’s chief counsellor, Ednyfed Fychan, stood at his side.[[cite:g05-dwb-dafydd1,me-dafydd-dwb]]",
    "In a bold stroke he appealed to Pope Innocent IV, pleading that his parents had placed him under the special protection of the Holy See, and the pope took up his cause against the English king. After his death his nephews Llywelyn ap Gruffudd and Owain Goch shared Gwynedd between them, and on 30 April 1247 they met Henry III at Woodstock to make terms.[[cite:g45-lloyd2-dafydd,g05-dwb-dafydd1]]",
], cy=[
    "## Yr etifedd a Rhufain",
    "Ganwyd Dafydd tua 1208, unig fab Llywelyn a Siwan, ac o’i eni fe’i hystyrid yn etifedd. Pan ddaeth i deyrnasu yn 1240, safodd prif gynghorwr ei dad, Ednyfed Fychan, wrth ei ochr.[[cite:g05-dwb-dafydd1,me-dafydd-dwb]]",
    "Mewn cam beiddgar apeliodd at y Pab Innocent IV, gan bledio bod ei rieni wedi’i osod dan nawdd arbennig y Sanctaidd Le, a chymerodd y Pab ei ochr yn erbyn brenin Lloegr. Wedi ei farw rhannodd ei neiaint Llywelyn ap Gruffudd ac Owain Goch Wynedd rhyngddyn nhw, ac ar 30 Ebrill 1247 cyfarfuant â Harri III yn Woodstock i wneud telerau.[[cite:g45-lloyd2-dafydd,g05-dwb-dafydd1]]",
])

GROW["gwenllian-ferch-llywelyn"] = dict(en=[], cy=[])  # 28 Nov 2026: folded into her full page in src/princes3.py
