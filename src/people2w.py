# More famous Welsh people, part W (5 December 2026): two of the defenders of Iolo Morganwg named on the Iolo debate
# long read (src/iolo_debate.py, "His Defenders"): John Williams ab Ithel (1811–1862), rector of Llanymawddwy, who
# published Barddas, and W. Llewelyn Williams (1867–1922), historian and Member of Parliament, who answered for Iolo in
# 1921. Their ten-minute pages are in src/person_long_tudor_p.py. Same format and house voice as people2a.py
# (EDITORIAL.md: proud, nothing negative about Welsh figures; Iolo proud).
# Morgan Llewelyn of Neath, the third name asked for, has no page: almost nothing is on record about him beyond Iolo's
# naming of him as a source, so a page could not honestly reach even five minutes.
from people2a import P
import constantine as _CON

PEOPLE = [
 P("john-williams-ab-ithel", "tudor", "1811–1862", "John Williams ab Ithel", "John Williams ab Ithel", "Priest, patriot and keeper of the old records", "Offeiriad, gwladgarwr a cheidwad yr hen gofnodion", "", "learning",
   "Rector of Llanymawddwy under the Aran mountains, co-founder of Archaeologia Cambrensis and founder of the Cambrian Journal, editor of the chronicles of the princes, maker of the great Llangollen Eisteddfod of 1858 and publisher of Barddas, the teaching of the bards from Iolo Morganwg’s papers.",
   "Rheithor Llanymawddwy dan yr Aran, un o sefydlwyr Archaeologia Cambrensis a sefydlydd y Cambrian Journal, golygydd croniclau’r tywysogion, gwneuthurwr Eisteddfod fawr Llangollen 1858 a chyhoeddwr Barddas, dysgeidiaeth y beirdd o bapurau Iolo Morganwg.",
   ["John Williams was born at Tynant, Llangynhafal, in the Vale of Clwyd in 1811, and took the old family name ab Ithel. He was schooled at Ruthin and Jesus College, Oxford, and served Llanfor, Nercwys and from 1849 Llanymawddwy, the parish of Saint Tydecho.",
    "He founded Archaeologia Cambrensis in 1846, edited Brut y Tywysogion and Annales Cambriae for the Master of the Rolls, called the Llangollen Eisteddfod of 1858 and published Barddas in 1862. He died rector of Llanenddwyn and Llanddwywe in August 1862."],
   ["Ganed John Williams yn Nhynant, Llangynhafal, yn Nyffryn Clwyd yn 1811, a chymerodd hen enw’r teulu, ab Ithel. Cafodd ei addysg yn Rhuthun ac yng Ngholeg Iesu, Rhydychen, a gwasanaethodd Llanfor, Nercwys ac o 1849 Lanymawddwy, plwyf Tydecho Sant.",
    "Sefydlodd Archaeologia Cambrensis yn 1846, golygodd Frut y Tywysogion ac Annales Cambriae i Feistr y Rholiau, galwodd Eisteddfod Llangollen 1858 a chyhoeddodd Barddas yn 1862. Bu farw’n rheithor Llanenddwyn a Llanddwywe ym mis Awst 1862."]),
 P("w-llewelyn-williams", "industrial", "1867–1922", "W. Llewelyn Williams", "W. Llewelyn Williams", "Historian, barrister and Member for Carmarthen", "Hanesydd, bargyfreithiwr ac Aelod dros Gaerfyrddin", "", "politics",
   "Farmer’s son of Brownhill, Llansadwrn, in the Tywi valley, who wrote The Making of Modern Wales, sat for the Carmarthen Boroughs from 1906 to 1918, stood for home rule for Wales and for the rights of conscience, and in 1921 rose to the defence of Iolo Morganwg.",
   "Mab fferm Brownhill, Llansadwrn, yn Nyffryn Tywi, a ysgrifennodd The Making of Modern Wales, a fu’n Aelod dros Fwrdeistrefi Caerfyrddin o 1906 hyd 1918, a safodd dros ymreolaeth i Gymru a thros hawliau cydwybod, ac a gododd yn 1921 i amddiffyn Iolo Morganwg.",
   ["William Llewelyn Williams was born at Brownhill, Llansadwrn, in 1867, and schooled at Llandovery and Brasenose College, Oxford, where he was a student when the Dafydd ap Gwilym Society was founded. He was a journalist, then a barrister, a King’s Counsel and Recorder of Cardiff.",
    "He sat for the Carmarthen Boroughs from 1906 to 1918, a nationalist all his days. He wrote stories in Cymraeg, essays on Tudor Wales and The Making of Modern Wales (1919), and in 1921 answered for Iolo Morganwg in the Welsh Outlook. He died in 1922."],
   ["Ganed William Llewelyn Williams yn Brownhill, Llansadwrn, yn 1867, a chafodd ei addysg yn Llanymddyfri ac yng Ngholeg Brasenose, Rhydychen, lle’r oedd yn fyfyriwr pan sefydlwyd Cymdeithas Dafydd ap Gwilym. Bu’n newyddiadurwr, yna’n fargyfreithiwr, yn Gwnsler y Brenin ac yn Gofiadur Caerdydd.",
    "Bu’n Aelod dros Fwrdeistrefi Caerfyrddin o 1906 hyd 1918, yn genedlaetholwr ar hyd ei oes. Ysgrifennodd storïau yn Gymraeg, ysgrifau ar Gymru’r Tuduriaid a The Making of Modern Wales (1919), ac yn 1921 atebodd dros Iolo Morganwg yn y Welsh Outlook. Bu farw yn 1922."]),
]

# Person pages that link to one another (build.py see_links): Iolo, his son and his defenders
for _k, _v in {"john-williams-ab-ithel": ["iolo-morganwg", "taliesin-ab-iolo", "w-llewelyn-williams", "tydecho", "llywarch-hen", "bridget-bevan", "r-w-morgan", "aneirin"],
               "w-llewelyn-williams": ["iolo-morganwg", "taliesin-ab-iolo", "john-williams-ab-ithel", "om-edwards", "tom-ellis", "lloyd-george", "gerallt-gymro", "gruffydd-robert"],
               "iolo-morganwg": ["taliesin-ab-iolo", "john-williams-ab-ithel", "w-llewelyn-williams"],
               "taliesin-ab-iolo": ["john-williams-ab-ithel", "w-llewelyn-williams"],
               "tydecho": ["john-williams-ab-ithel"], "r-w-morgan": ["john-williams-ab-ithel"]}.items():
    _CON.SEE.setdefault(_k, [])
    _CON.SEE[_k] += [x for x in _v if x not in _CON.SEE[_k]]
