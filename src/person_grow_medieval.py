"""Full pages for the medieval people whose short text is in src/long.py or data.py (3-minute pages, Ifan,
17 November 2026: "Yes, write all 55"). GROW[person id] = the new text, added after the short text. Loaded by
src/person_long.py (grow())."""

CITES = {}
GROW = {}

# Already three minutes or more: written up as they stand, so that they read like the other person pages.
for _k in ("geoffrey-of-monmouth", "owain-gwynedd", "owain-cyfeiliog", "gerallt-gymro"):
    GROW[_k] = dict(en=[], cy=[])

GROW["dafydd-ap-llywelyn"] = dict(en=[
    "## Rome and Woodstock",
    "His plea to Pope Innocent IV was that his parents had placed him under the special protection of the Holy See, and the pope took up his cause against the English king. After his death his nephews Llywelyn ap Gruffudd and Owain Goch shared Gwynedd between them, and on 30 April 1247 they met Henry III at Woodstock to make terms.[[cite:g45-lloyd2-dafydd,g05-dwb-dafydd1]]",
], cy=[
    "## Rhufain a Woodstock",
    "Ei ble at y Pab Innocent IV oedd bod ei rieni wedi’i osod dan nawdd arbennig y Sanctaidd Le, a chymerodd y Pab ei ochr yn erbyn brenin Lloegr. Wedi ei farw rhannodd ei neiaint Llywelyn ap Gruffudd ac Owain Goch Wynedd rhyngddyn nhw, ac ar 30 Ebrill 1247 cyfarfuant â Harri III yn Woodstock i wneud telerau.[[cite:g45-lloyd2-dafydd,g05-dwb-dafydd1]]",
])

GROW["gwenllian-ferch-llywelyn"] = dict(en=[], cy=[])  # 28 Nov 2026: folded into her full page in src/princes3.py
