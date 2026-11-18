"""Full pages for the medieval people whose short text is in src/long.py or data.py (3-minute pages, Ifan,
17 November 2026: "Yes, write all 55"). GROW[person id] = the new text, added after the short text. Loaded by
src/person_long.py (grow())."""

CITES = {}
GROW = {}

# Already three minutes or more: written up as they stand, so that they read like the other person pages.
for _k in ("geoffrey-of-monmouth", "owain-gwynedd", "owain-cyfeiliog", "gerallt-gymro", "llywelyn-fawr", "siwan", "llywelyn-ap-gruffudd"):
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

GROW["dafydd-ap-gruffudd"] = dict(en=[
    "## No surrender",
    "In November 1282 Archbishop John Peckham put forward terms: Llywelyn should take an estate in England and give up Wales, and Dafydd should go on crusade. The brothers and their people refused. After Llywelyn fell in December, Dafydd held out until June 1283; Dolwyddelan fell to Edward’s forces in January, but a month before he was betrayed Dafydd was still writing letters as Prince of Wales from his mountain stronghold of Dolbadarn.[[cite:ct-hurlock,ct-peckham,g05-dwb-dafydd3,g05-cadw-dolwyddelan]]",
    "Dafydd had been given to Henry III as a hostage in 1241, with his younger brother Rhodri, and by 1252 he was lord of Cymydmaen, at the western end of Llŷn. His two sons were taken too: Llywelyn died a prisoner in Bristol Castle in 1288, and Owain was still held there in 1305.[[cite:g05-dwb-dafydd3,g45-lloyd2-dafydd]]",
], cy=[
    "## Dim ildio",
    "Ym mis Tachwedd 1282 cynigiodd yr Archesgob John Peckham delerau: dylai Llywelyn dderbyn ystad yn Lloegr a rhoi Cymru i fyny, a dylai Dafydd fynd ar groesgad. Gwrthododd y brodyr a’u pobl. Wedi i Lywelyn syrthio ym mis Rhagfyr, daliodd Dafydd ati hyd fis Mehefin 1283; syrthiodd Dolwyddelan i luoedd Edward ym mis Ionawr, ond fis cyn ei fradychu roedd Dafydd yn dal i ysgrifennu llythyrau fel Tywysog Cymru o’i gadarnle mynyddig yn Nolbadarn.[[cite:ct-hurlock,ct-peckham,g05-dwb-dafydd3,g05-cadw-dolwyddelan]]",
    "Roedd Dafydd wedi’i roi i Harri III yn wystl yn 1241, gyda’i frawd iau Rhodri, ac erbyn 1252 roedd yn arglwydd Cymydmaen, ym mhen gorllewinol Llŷn. Daliwyd ei ddau fab hefyd: bu farw Llywelyn yn garcharor yng Nghastell Bryste yn 1288, ac roedd Owain yn dal yno yn 1305.[[cite:g05-dwb-dafydd3,g45-lloyd2-dafydd]]",
])

GROW["gwenllian-ferch-llywelyn"] = dict(en=[
    "## The court of her birth",
    "Aber, where Gwenllian was born, was the seat of her father, Llywelyn ap Gruffudd. It guarded the old crossing over the Lafan Sands to Ynys Môn, where the Roman road from Chester crossed the river. Archaeologists digging beside the castle mound of Pen y Mwd in 1993 and 2010 found the walls and floor plan of a great medieval hall with large wings either side, a high-status building of the time of the princes; the Royal Commission identifies it as the llys, the princely court recorded at Aber through the thirteenth century.[[cite:ct-coflein-aber,g05-coflein-penymwd,g45-bbc-aber2010]]",
    "It was at Aber, at Garth Celyn, in November 1282, when Gwenllian was five months old, that her father dated his proud answers to the Archbishop of Canterbury, and refused to give up the people his forefathers had protected since the days of Kamber son of Brutus.[[cite:ct-peckham,ct-hurlock]]",
    "Her uncle Dafydd was taken in June 1283, and his family too fell into the king’s hands. Like Gwenllian, who was kept in the priory of Sempringham in Lincolnshire until she died in 1337, his many daughters ended their days in nunneries.[[cite:g05-stephenson,g05-dwb-dafydd3,g07-bbc-gwenllian]]",
], cy=[
    "## Llys ei geni",
    "Aber, lle ganwyd Gwenllian, oedd llys ei thad, Llywelyn ap Gruffudd. Gwarchodai’r hen groesfan dros Draeth Lafan i Ynys Môn, lle croesai’r ffordd Rufeinig o Gaer yr afon. Wrth gloddio ger tomen gastell Pen y Mwd yn 1993 a 2010 daeth archaeolegwyr o hyd i waliau a chynllun llawr neuadd ganoloesol fawr gydag adenydd mawr bob ochr, adeilad statws uchel o oes y tywysogion; mae’r Comisiwn Brenhinol yn ei hadnabod fel y llys, llys y tywysogion a gofnodir yn Aber drwy’r drydedd ganrif ar ddeg.[[cite:ct-coflein-aber,g05-coflein-penymwd,g45-bbc-aber2010]]",
    "Yn Aber, yng Ngarth Celyn, ym mis Tachwedd 1282, pan oedd Gwenllian yn bum mis oed, y dyddiodd ei thad ei atebion balch i Archesgob Caergaint, a gwrthod cefnu ar y bobl a amddiffynnodd ei gyndadau ers dyddiau Camber fab Brutus.[[cite:ct-peckham,ct-hurlock]]",
    "Daliwyd ei hewythr Dafydd ym mis Mehefin 1283, a syrthiodd ei deulu yntau i ddwylo’r brenin. Fel Gwenllian, a gadwyd ym mhriordy Sempringham yn swydd Lincoln hyd ei marw yn 1337, gorffennodd ei ferched niferus eu dyddiau mewn lleiandai.[[cite:g05-stephenson,g05-dwb-dafydd3,g07-bbc-gwenllian]]",
])
