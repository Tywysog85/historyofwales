"""Full pages for the medieval people whose short text is in src/long.py or data.py (3-minute pages, Ifan,
17 November 2026: "Yes, write all 55"). GROW[person id] = the new text, added after the short text. Loaded by
src/person_long.py (grow())."""

CITES = {}
GROW = {}

# Already three minutes or more: written up as they stand, so that they read like the other person pages.
for _k in ("geoffrey-of-monmouth", "owain-gwynedd", "owain-cyfeiliog", "gerallt-gymro", "llywelyn-fawr", "siwan", "llywelyn-ap-gruffudd"):
    GROW[_k] = dict(en=[], cy=[])

GROW["dafydd-ap-llywelyn"] = dict(en=[
    "## Coleshill and Rome",
    "Dafydd was born at Castell Hen Blas, at Coleshill near Bagillt in Flintshire, the only son of Llywelyn and Siwan. Through all his years as prince his father’s great seneschal, Ednyfed Fychan, stood at his side.[[cite:k4-dafydd2-wiki]]",
    "His envoys to Rome did their work: Pope Innocent IV recognised Dafydd’s right to rule North Wales. After his death his nephews Llywelyn ap Gruffudd and Owain Goch shared Gwynedd between them and went to meet Henry III at Woodstock in April 1247 to make terms.[[cite:k4-dafydd2-wiki]]",
], cy=[
    "## Cwnsyllt a Rhufain",
    "Ganwyd Dafydd yng Nghastell Hen Blas, yng Nghwnsyllt ger Bagillt yn Sir y Fflint, unig fab Llywelyn a Siwan. Drwy ei holl flynyddoedd yn dywysog safodd distain mawr ei dad, Ednyfed Fychan, wrth ei ochr.[[cite:k4-dafydd2-wiki]]",
    "Gwnaeth ei negeswyr i Rufain eu gwaith: cydnabu’r Pab Innocent IV hawl Dafydd i reoli Gogledd Cymru. Wedi ei farw rhannodd ei neiaint Llywelyn ap Gruffudd ac Owain Goch Wynedd rhyngddyn nhw, ac aethant i gyfarfod Harri III yn Woodstock ym mis Ebrill 1247 i wneud telerau.[[cite:k4-dafydd2-wiki]]",
])

GROW["dafydd-ap-gruffudd"] = dict(en=[
    "## No surrender",
    "During the war Archbishop John Peckham put forward terms: Llywelyn should take lands in England and submit to Edward, and Dafydd should go on crusade at the king’s expense. Both brothers refused. Early in 1283 the exiled princes of Powys Fadog and Deheubarth stood beside Dafydd at Dolwyddelan, and it took more than three thousand men to besiege Castell y Bere, held for him by Cynfrig ap Madog.[[cite:k4-dafydd3-wiki]]",
    "Dafydd had been given to Henry III as a hostage in 1241, with his brother Rhodri, and in 1252 his brother Owain made him lord of Cymydmaen, at the western end of Llŷn. His elder son Llywelyn was taken six days after him, on 28 June 1283.[[cite:k4-dafydd3-wiki]]",
], cy=[
    "## Dim ildio",
    "Yn ystod y rhyfel cynigiodd yr Archesgob John Peckham delerau: dylai Llywelyn dderbyn tiroedd yn Lloegr ac ymostwng i Edward, a dylai Dafydd fynd ar groesgad ar draul y brenin. Gwrthododd y ddau frawd. Yn gynnar yn 1283 safodd tywysogion alltud Powys Fadog a Deheubarth gyda Dafydd yn Nolwyddelan, a bu angen mwy na thair mil o wŷr i warchae ar Gastell y Bere, a ddaliwyd drosto gan Gynfrig ap Madog.[[cite:k4-dafydd3-wiki]]",
    "Roedd Dafydd wedi’i roi i Harri III yn wystl yn 1241, gyda’i frawd Rhodri, ac yn 1252 gwnaeth ei frawd Owain ef yn arglwydd Cymydmaen, ym mhen gorllewinol Llŷn. Daliwyd ei fab hynaf Llywelyn chwe diwrnod ar ei ôl, ar 28 Mehefin 1283.[[cite:k4-dafydd3-wiki]]",
])

GROW["gwenllian-ferch-llywelyn"] = dict(en=[
    "## The court of her birth",
    "Aber, where Gwenllian was born, was one of the chief courts of the princes of Gwynedd. It guarded the old crossing over the Lafan Sands to Ynys Môn, where the Roman road from Chester ran on to Segontium. Archaeologists digging beside the mound of Y Mŵd in 1993 and 2010 found a great stone hall, 11.2 metres by 8 metres inside, with large wings, perhaps built under the last princes.[[cite:lp-garthcelyn-wiki,lp-garthcelyn-cy]]",
    "It was at Aber, in November 1282, when Gwenllian was five months old, that her father and his court gave their proud answer to the Archbishop of Canterbury and refused to become lords under the English king.[[cite:lp-garthcelyn-cy]]",
    "When her uncle Dafydd was taken in June 1283, Gwenllian was taken too, with his wife Elizabeth and his daughter Gwladys. Gwladys was sent to the convent of Sixhills, also in Lincolnshire, and died there in 1336, a year before her cousin.[[cite:k4-dafydd3-wiki]]",
], cy=[
    "## Llys ei geni",
    "Roedd Aber, lle ganwyd Gwenllian, yn un o brif lysoedd tywysogion Gwynedd. Gwarchodai’r hen groesfan dros Draeth Lafan i Ynys Môn, lle’r âi’r ffordd Rufeinig o Gaer ymlaen i Segontium. Wrth gloddio ger tomen Y Mŵd yn 1993 a 2010 daeth archaeolegwyr o hyd i neuadd fawr o gerrig, 11.2 metr wrth 8 metr y tu mewn, gydag adenydd mawr, a godwyd efallai dan y tywysogion olaf.[[cite:lp-garthcelyn-wiki,lp-garthcelyn-cy]]",
    "Yn Aber, ym mis Tachwedd 1282, pan oedd Gwenllian yn bum mis oed, y rhoddodd ei thad a’i lys eu hateb balch i Archesgob Caergaint a gwrthod dod yn arglwyddi dan frenin Lloegr.[[cite:lp-garthcelyn-cy]]",
    "Pan ddaliwyd ei hewythr Dafydd ym mis Mehefin 1283, daliwyd Gwenllian hefyd, gyda’i wraig Elizabeth a’i ferch Gwladys. Anfonwyd Gwladys i leiandy Sixhills, yn swydd Lincoln hithau, a bu farw yno yn 1336, flwyddyn o flaen ei chyfnither.[[cite:k4-dafydd3-wiki]]",
])
