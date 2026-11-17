"""The old Welsh texts (src/welshtexts.py), part six: the histories, family lines, foreign tales and the work of Iolo
Morganwg that the site only named until now. The Seven Sages of Rome, the Holy Grail, the Land of Prester John, the
descent of the men of the North, the Harleian genealogies, the descent of the saints, the history of Dares, the Brut of
Tysilio, Elis Gruffydd's chronicle, the annals of Owain Glyndŵr, the privilege of Teilo, and Iolo's triads, Book of
Cadog and poems. Translations are the site's own; quotations stay short.
"""
from person_long_common import wp, src
from refs import P, B, W, TRIADS
from welshtexts_d import _mj, _MJ


def _cy(title, slug, note_en, note_cy):
    return src("Wicipedia", "Wicipedia", title, "Welsh Wikipedia", "Wicipedia Cymraeg", note_en, note_cy,
               "https://cy.wikipedia.org/wiki/" + slug, lang="cy")


CITES = {
    "wt-sages-wici": _cy("Chwedleu Seith Doethon Rufein", "Chwedleu_Seith_Doethon_Rufein", "The Welsh Seven Sages, its source and its story.",
                         "Y Saith Doethion Cymraeg, ei ffynhonnell a’i stori."),
    "wt-sages-wiki": wp("Seven Wise Masters", "Seven_Wise_Masters", "The tale of the seven sages in all its languages, east and west.",
                        "Chwedl y saith doethion yn ei holl ieithoedd, yn y dwyrain a’r gorllewin."),
    "wt-greal-wiki": wp("Perlesvaus", "Perlesvaus", "The French Grail romance that makes the second part of the Welsh Seint Greal.",
                        "Y rhamant Greal Ffrangeg sy’n ail ran y Seint Greal Cymraeg."),
    "wt-dwb-rwilliams": src("DWB, Robert Williams", "Y Bywgraffiadur, Robert Williams", "WILLIAMS, ROBERT (1810–1881)",
                            "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The scholar who first printed Y Seint Greal, in 1876.",
                            "Yr ysgolhaig a argraffodd Y Seint Greal gyntaf, yn 1876.", "https://biography.wales/article/s-WILL-ROB-1810"),
    "wt-prester-wici": _cy("Y Preutur Siôn", "Y_Preutur_Siôn", "Prester John, and the Welsh Ystorya Gwlat Ieuan Vendigeit.",
                           "Y Preutur Siôn, a’r Ystorya Gwlat Ieuan Vendigeit Gymraeg."),
    "wt-prester-wiki": wp("Prester John", "Prester_John", "The priest-king of the East and the famous letter in his name.",
                          "Brenin-offeiriad y Dwyrain a’r llythyr enwog yn ei enw."),
    "wt-mj-bonedd": _mj("Mary Jones, Bonedd Gwŷr y Gogledd", "Mary Jones, Bonedd Gwŷr y Gogledd", "The Descent of the Men of the North", "bonedd",
                        "from Peniarth MS 45", "o Lawysgrif Peniarth 45", "The tract in Welsh with an English translation and notes.",
                        "Y traethawd yn Gymraeg gyda chyfieithiad Saesneg a nodiadau."),
    "wt-bonedd-wiki": wp("Bonedd Gwŷr y Gogledd", "Bonedd_Gw%C5%B7r_y_Gogledd", "The descent of the men of the North and its manuscripts.",
                         "Bonedd Gwŷr y Gogledd a’i lawysgrifau."),
    "wt-harleian-wiki": wp("Harleian genealogies", "Harleian_genealogies", "The oldest Welsh royal genealogies, in Harley MS 3859.",
                           "Yr achau brenhinol Cymreig hynaf, yn Llawysgrif Harley 3859."),
    "wt-bsaint-wici": _cy("Bonedd y Saint", "Bonedd_y_Saint", "The descent of the saints and every copy of it.",
                          "Bonedd y Saint a phob copi ohono."),
    "wt-dares-wici": _cy("Ystorya Dared", "Ystorya_Dared", "The Welsh history of Troy, its manuscripts and its date.",
                         "Hanes Cymraeg Caerdroea, ei lawysgrifau a’i ddyddiad."),
    "wt-dares-wiki": wp("Dares Phrygius", "Dares_Phrygius", "The Latin history of Troy said to be by Dares of Phrygia.",
                        "Yr hanes Lladin am Gaerdroea y dywedir ei fod gan Dares o Phrygia."),
    "wt-brut-wiki": wp("Brut y Brenhinedd", "Brut_y_Brenhinedd", "The Welsh versions of the history of the kings of Britain, the Brut Tysilio among them.",
                       "Fersiynau Cymraeg hanes brenhinoedd Prydain, gyda Brut Tysilio yn eu plith."),
    "wt-elis-wici": _cy("Elis Gruffydd", "Elis_Gruffydd", "The soldier of Calais and his chronicle of the six ages of the world.",
                        "Milwr Calais a’i gronicl o chwe oes y byd."),
    "wt-elis-wiki": wp("Elis Gruffydd", "Elis_Gruffydd", "Elis Gruffydd’s life and his great chronicle.", "Bywyd Elis Gruffydd a’i gronicl mawr."),
    "wt-glyndwr-wiki": wp("Owain Glyndŵr", "Owain_Glynd%C5%B5r", "The prince, his rising and what was written of him.",
                          "Y tywysog, ei wrthryfel a’r hyn a ysgrifennwyd amdano."),
    "wt-llandaf-wiki": wp("Book of Llandaff", "Book_of_Llandaff", "The Book of Llandaf, its charters, its saints’ lives and the Welsh of Braint Teilo.",
                          "Llyfr Llandaf, ei siarteri, bucheddau ei saint a Chymraeg Braint Teilo."),
    "wt-iolo-wiki": wp("Iolo Morganwg", "Iolo_Morganwg", "Iolo’s life, his poems, the Myvyrian Archaiology and the Iolo Manuscripts.",
                       "Bywyd Iolo, ei gerddi, y Myvyrian Archaiology a’r Iolo Manuscripts."),
    "wt-iolo-wici": _cy("Iolo Morganwg", "Iolo_Morganwg", "Iolo, the Gorsedd and his work for the literature of Wales.",
                        "Iolo, yr Orsedd a’i waith dros lenyddiaeth Cymru."),
}

FIGS = {}

TEXTS = [
    dict(id="sages", en="The Seven Sages of Rome", cy="Chwedleu Seith Doethon Rufein", date="Put into Welsh in the 1300s", dateCy="Fe’i rhoddwyd yn Gymraeg yn y 1300au", era="medieval",
         sumEn="A tale told across the world from India to Wales: an emperor’s son bound to silence, and seven wise men who save him with their stories.",
         sumCy="Chwedl a adroddwyd ar draws y byd o India i Gymru: mab ymerawdwr dan rwymyn tawelwch, a saith gŵr doeth sy’n ei achub â’u straeon.",
         kept=("The Red Book of Hergest and other copies", "Llyfr Coch Hergest a chopïau eraill"), pic="book-jesus-20.html"),
    dict(id="greal", en="The Holy Grail", cy="Y Seint Greal", date="Copied about 1400", dateCy="Copïwyd tua 1400", era="medieval",
         sumEn="The great Welsh book of the quest for the Grail, with Galahad, Peredur and Gwalchmai, put into fine Welsh prose from two French romances.",
         sumCy="Llyfr Cymraeg mawr y chwest am y Greal, gyda Galath, Peredur a Gwalchmai, wedi’i roi mewn rhyddiaith Gymraeg gain o ddwy ramant Ffrangeg.",
         kept=("National Library of Wales, Peniarth MS 11", "Llyfrgell Genedlaethol Cymru, Llawysgrif Peniarth 11"), pic="story-joseph.html"),
    dict(id="prester", en="The Land of Prester John", cy="Ystorya Gwlat Ieuan Vendigeit", date="Copied in 1346", dateCy="Copïwyd yn 1346", era="medieval",
         sumEn="The famous letter of the priest-king of the East, with its wonders, put into Welsh and copied into the Book of the Anchorite of Llanddewibrefi.",
         sumCy="Llythyr enwog brenin-offeiriad y Dwyrain, gyda’i ryfeddodau, wedi’i roi yn Gymraeg a’i gopïo i Lyfr Ancr Llanddewibrefi.",
         kept=("Jesus College, Oxford, MS 119, the Book of the Anchorite", "Coleg Iesu, Rhydychen, Llawysgrif 119, Llyfr Ancr Llanddewibrefi"), pic="book-llyfr-ancr.html"),
    dict(id="bonedd", en="The descent of the men of the North", cy="Bonedd Gwŷr y Gogledd", date="Copied in the 1200s", dateCy="Copïwyd yn y 1200au", era="saints",
         sumEn="The family lines of the kings of the Old North: Urien, Llywarch Hen, Rhydderch the Generous, Gwenddolau and their kin, back to Coel and Dyfnwal Hen.",
         sumCy="Achau brenhinoedd yr Hen Ogledd: Urien, Llywarch Hen, Rhydderch Hael, Gwenddolau a’u tylwyth, yn ôl at Goel a Dyfnwal Hen.",
         kept=("National Library of Wales, Peniarth MS 45", "Llyfrgell Genedlaethol Cymru, Llawysgrif Peniarth 45"), pic="p:urien-rheged"),
    dict(id="harleian", en="The Harleian genealogies", cy="Achau Harley", date="Gathered in the 900s; copied about 1100", dateCy="Fe’u casglwyd yn y 900au; copïwyd tua 1100", era="kings",
         sumEn="The oldest family lines of the kings of Wales, gathered in the time of Owain son of Hywel Dda and reaching back to Cunedda, Beli Mawr and the kings of the Britons before Rome.",
         sumCy="Achau hynaf brenhinoedd Cymru, a gasglwyd yn oes Owain ap Hywel Dda ac sy’n cyrraedd yn ôl at Gunedda, Beli Mawr a brenhinoedd y Brythoniaid cyn Rhufain.",
         kept=("British Library, Harley MS 3859", "Y Llyfrgell Brydeinig, Llawysgrif Harley 3859"), pic="book-historia.html"),
    dict(id="saints-descent", en="The descent of the saints", cy="Bonedd y Saint", date="Copied from the 1200s onwards", dateCy="Copïwyd o’r 1200au ymlaen", era="saints",
         sumEn="The family lines of the saints of Wales, Dewi and Teilo, Padarn and Cadog among them, showing how the saints were born of the royal houses.",
         sumCy="Achau seintiau Cymru, Dewi a Theilo, Padarn a Chadog yn eu plith, yn dangos sut y ganed y saint o’r tai brenhinol.",
         kept=("Peniarth MS 16, Peniarth MS 45 and many later copies", "Llawysgrif Peniarth 16, Llawysgrif Peniarth 45 a llawer o gopïau diweddarach"), pic="saints.html"),
    dict(id="dares", en="The history of Dares", cy="Ystorya Dared", date="Put into Welsh about 1300", dateCy="Fe’i rhoddwyd yn Gymraeg tua 1300", era="medieval",
         sumEn="The fall of Troy in Welsh prose, told as the first chapter of the history of the Britons, before Brutus sailed to the island.",
         sumCy="Cwymp Caerdroea mewn rhyddiaith Gymraeg, a adroddwyd fel pennod gyntaf hanes y Brythoniaid, cyn i Brutus hwylio i’r ynys.",
         kept=("The Red Book of Hergest and Peniarth MS 19", "Llyfr Coch Hergest a Llawysgrif Peniarth 19"), pic="book-red.html"),
    dict(id="tysilio", en="The Brut of Tysilio", cy="Brut Tysilio", date="Copied in the 1400s; printed in 1801", dateCy="Copïwyd yn y 1400au; argraffwyd yn 1801", era="medieval",
         sumEn="A Welsh history of the kings of Britain named after Saint Tysilio of Meifod, printed in the Myvyrian Archaiology and put into English in 1811.",
         sumCy="Hanes Cymraeg brenhinoedd Prydain a enwyd ar ôl Sant Tysilio o Feifod, a argraffwyd yn y Myvyrian Archaiology ac a roddwyd yn Saesneg yn 1811.",
         kept=("Jesus College, Oxford, MS 28, and other copies", "Coleg Iesu, Rhydychen, Llawysgrif 28, a chopïau eraill"), pic="story-bruts.html"),
    dict(id="six-ages", en="Elis Gruffydd’s chronicle of the six ages", cy="Cronicl Chwe Oes y Byd", date="Written 1548–1552", dateCy="Ysgrifennwyd 1548–1552", era="tudor",
         sumEn="The longest work of prose in Welsh: the history of the world from the Creation to the author’s own day, written by a Welsh soldier in the garrison of Calais.",
         sumCy="Y gwaith rhyddiaith hwyaf yn Gymraeg: hanes y byd o’r Creu hyd ddyddiau’r awdur, a ysgrifennwyd gan filwr o Gymro yng ngarsiwn Calais.",
         kept=("National Library of Wales, NLW MS 5276D and Mostyn MS 158", "Llyfrgell Genedlaethol Cymru, Llawysgrif LlGC 5276D a Llawysgrif Mostyn 158"), pic="p:elis-gruffydd"),
    dict(id="annales-glyndwr", en="The annals of Owain Glyndŵr", cy="Annales Oweni Glyndwr", date="The rising 1400–1415; copied in the 1500s", dateCy="Y gwrthryfel 1400–1415; copïwyd yn y 1500au", era="tudor",
         sumEn="A short Latin chronicle of Owain’s rising, year by year, from the first attack on Ruthin to the last words about the prince: that the seers say he did not die.",
         sumCy="Cronicl Lladin byr o wrthryfel Owain, flwyddyn wrth flwyddyn, o’r ymosodiad cyntaf ar Ruthun hyd y geiriau olaf am y tywysog: bod y brudwyr yn dweud na fu farw.",
         kept=("National Library of Wales, Peniarth MS 135", "Llyfrgell Genedlaethol Cymru, Llawysgrif Peniarth 135"), pic="g:trea-seal-glyndwr"),
    dict(id="teilo", en="The privilege of Teilo", cy="Breint Teilo", date="Written down about 1130", dateCy="Ysgrifennwyd tua 1130", era="kings",
         sumEn="The rights of Teilo’s church at Llandaf, written in Welsh beside the Latin in the Book of Llandaf: one of the oldest pieces of Welsh prose.",
         sumCy="Hawliau eglwys Teilo yn Llandaf, wedi’u hysgrifennu yn Gymraeg wrth ochr y Lladin yn Llyfr Llandaf: un o’r darnau hynaf o ryddiaith Gymraeg.",
         kept=("National Library of Wales, the Book of Llandaf (NLW MS 17110E)", "Llyfrgell Genedlaethol Cymru, Llyfr Llandaf (Llawysgrif LlGC 17110E)"), pic="book-llandaf.html"),
    dict(id="third-triads", en="The third series of Triads", cy="Y drydedd gyfres o Drioedd", date="Printed in 1801", dateCy="Argraffwyd yn 1801", era="revival",
         sumEn="Iolo Morganwg’s great series of 126 triads of the Island of Britain, printed in the Myvyrian Archaiology, with Hu Gadarn, the bards and the first laws of the Cymry.",
         sumCy="Cyfres fawr Iolo Morganwg o 126 o drioedd Ynys Prydain, a argraffwyd yn y Myvyrian Archaiology, gyda Hu Gadarn, y beirdd a chyfreithiau cyntaf y Cymry.",
         kept=("The Myvyrian Archaiology of Wales, volume II, 1801", "The Myvyrian Archaiology of Wales, cyfrol II, 1801"), pic="p:iolo-morganwg"),
    dict(id="cattwg", en="The Book of Saint Cadog", cy="Llyfr Sant Catwg", date="Printed in 1807 and 1848", dateCy="Argraffwyd yn 1807 a 1848", era="revival",
         sumEn="The wisdom of Cadog the Wise, gathered by Iolo Morganwg: sayings, triads and counsel in the name of the great saint of Llancarfan.",
         sumCy="Doethineb Catwg Ddoeth, a gasglwyd gan Iolo Morganwg: dywediadau, trioedd a chyngor yn enw sant mawr Llancarfan.",
         kept=("The Myvyrian Archaiology, volume III, 1807, and the Iolo Manuscripts, 1848", "The Myvyrian Archaiology, cyfrol III, 1807, a’r Iolo Manuscripts, 1848"), pic="g:person-cadog"),
    dict(id="iolo-poems", en="Poems, Lyric and Pastoral", cy="Poems, Lyric and Pastoral", date="Published in 1794", dateCy="Cyhoeddwyd yn 1794", era="revival",
         sumEn="Iolo Morganwg’s own poems in English, published in London in two volumes, with the first printed account of the Gorsedd of the Bards.",
         sumCy="Cerddi Saesneg Iolo Morganwg ei hun, a gyhoeddwyd yn Llundain mewn dwy gyfrol, gyda’r hanes cyntaf mewn print am Orsedd y Beirdd.",
         kept=("Printed in London, 1794", "Argraffwyd yn Llundain, 1794"), pic="story-iolo.html"),
]

PAGES = {}

PAGES["sages"] = dict(pEn=[
    "|| Put into Welsh | in the fourteenth century, from the French Les Sept Sages de Rome",
    "|| Kept | in the Red Book of Hergest, and copied again by Elis Gruffydd in the 1500s",
    "|| Story | an emperor’s son, his stepmother, and seven wise men who each tell a tale",
    "The Seven Sages is one of the most travelled stories in the world. It began in the East, as the Book of Sindbad, and passed through Persian, Arabic, Syriac, Greek and Hebrew before it reached Latin and French, and in all it was told in more than thirty languages.[[cite:wt-sages-wiki]] In the fourteenth century a Welsh writer put it into Welsh as Chwedleu Seith Doethon Rufein, and it was copied into the Red Book of Hergest beside the Mabinogion.[[cite:wt-sages-wici]]",
    "## The story",
    "The emperor of Rome sends his son to be taught the seven liberal arts by seven wise masters. When the young man comes home, the stars warn that he must not speak for seven days. His stepmother accuses him falsely to the emperor, and each day she tells a tale to have him put to death. Each day one of the seven sages answers with a tale of his own to save him, until the seventh day passes, the prince speaks, and the truth comes out.[[cite:wt-sages-wiki]]",
    "## A Welsh telling",
    "The Welsh version is not a word-for-word copy. It is about a third of the length of the French, told briskly in the manner of Welsh storytelling, and the Welsh writer added a whole story of his own that is in no other version.[[cite:wt-sages-wici]] The tale was loved in Wales for centuries: Elis Gruffydd copied it again in London in the 1520s.[[cite:wt-elis-wici]]",
], pCy=[
    "|| Rhoddwyd yn Gymraeg | yn y bedwaredd ganrif ar ddeg, o’r Ffrangeg Les Sept Sages de Rome",
    "|| Cadwyd | yn Llyfr Coch Hergest, ac fe’i copïwyd eto gan Elis Gruffydd yn y 1500au",
    "|| Stori | mab ymerawdwr, ei lysfam, a saith gŵr doeth sydd bob un yn adrodd chwedl",
    "Mae’r Saith Doethion yn un o storïau mwyaf teithiol y byd. Dechreuodd yn y Dwyrain, fel Llyfr Sindbad, ac aeth drwy’r Bersieg, yr Arabeg, y Syrieg, y Roeg a’r Hebraeg cyn cyrraedd Lladin a Ffrangeg, ac i gyd fe’i hadroddwyd mewn mwy na deg ar hugain o ieithoedd.[[cite:wt-sages-wiki]] Yn y bedwaredd ganrif ar ddeg rhoddodd awdur o Gymro hi yn Gymraeg fel Chwedleu Seith Doethon Rufein, a chopïwyd hi i Lyfr Coch Hergest wrth ochr y Mabinogion.[[cite:wt-sages-wici]]",
    "## Y stori",
    "Mae ymerawdwr Rhufain yn anfon ei fab i ddysgu’r saith gelfyddyd gan saith athro doeth. Pan ddaw’r gŵr ifanc adref, mae’r sêr yn rhybuddio na ddylai siarad am saith diwrnod. Mae ei lysfam yn ei gyhuddo ar gam wrth yr ymerawdwr, a phob dydd mae hi’n adrodd chwedl i’w gael i’w ladd. Bob dydd mae un o’r saith doethion yn ateb â chwedl ei hun i’w achub, nes i’r seithfed dydd fynd heibio, i’r tywysog siarad, ac i’r gwir ddod i’r golwg.[[cite:wt-sages-wiki]]",
    "## Fersiwn Gymraeg",
    "Nid copi gair am air yw’r fersiwn Gymraeg. Mae tua thraean hyd y Ffrangeg, wedi’i hadrodd yn sionc yn null chwedleua Cymru, ac ychwanegodd yr awdur Cymraeg stori gyfan o’i eiddo ei hun nad yw mewn unrhyw fersiwn arall.[[cite:wt-sages-wici]] Carwyd y chwedl yng Nghymru am ganrifoedd: copïodd Elis Gruffydd hi eto yn Llundain yn y 1520au.[[cite:wt-elis-wici]]",
], people=["elis-gruffydd"], links=[("book-red.html", "The Red Book of Hergest", "Llyfr Coch Hergest"), ("text-six-ages.html", "Elis Gruffydd’s chronicle", "Cronicl Elis Gruffydd"), ("text-charlemagne.html", "Charlemagne in Welsh", "Siarlymaen yn Gymraeg")])

PAGES["greal"] = dict(pEn=[
    "|| Copied | about 1400, in Peniarth MS 11",
    "|| From | two French romances: the Queste del Saint Graal and Perlesvaus",
    "|| First printed | by Robert Williams, in 1876",
    "Y Seint Greal is the great Welsh book of the Holy Grail. A Welsh writer of the fourteenth century put two French romances into Welsh, one after the other: the Quest of the Holy Grail, in which Galahad, the purest of knights, achieves the Grail, and Perlesvaus, the High Book of the Grail, whose hero is Perceval, whom the Welsh knew as Peredur.[[cite:wt-greal-wiki]]",
    "## A Welsh book of knighthood",
    "The Welsh is some of the finest prose of the Middle Ages, rich and stately, and the translator gave the knights their Welsh names: Gwalchmai for Gawain, Peredur for Perceval, Cai for Kay. The book was kept at Hengwrt among the treasures of Robert Vaughan, and the Welsh scholar Robert Williams printed it with an English translation in 1876.[[cite:wt-dwb-rwilliams]]",
    "## The Grail in Wales",
    "The Welsh had their own tales of a wondrous vessel long before the French romances, in the cauldron of Annwfn in the Book of Taliesin and in the tale of Peredur son of Efrog. Y Seint Greal brought the great European story of the Grail into Welsh, and its knights joined the old heroes of the Island of Britain in the twenty-four knights of Arthur’s court.[[cite:wt-greal-wiki]]",
], pCy=[
    "|| Copïwyd | tua 1400, yn Llawysgrif Peniarth 11",
    "|| O | ddwy ramant Ffrangeg: y Queste del Saint Graal a Perlesvaus",
    "|| Argraffwyd gyntaf | gan Robert Williams, yn 1876",
    "Y Seint Greal yw llyfr Cymraeg mawr y Greal Sanctaidd. Rhoddodd awdur o Gymro yn y bedwaredd ganrif ar ddeg ddwy ramant Ffrangeg yn Gymraeg, y naill ar ôl y llall: Chwest y Greal Sanctaidd, lle mae Galath, y puraf o’r marchogion, yn cael y Greal, a Perlesvaus, Llyfr Uchel y Greal, a’i arwr yw Perceval, a adwaenai’r Cymry fel Peredur.[[cite:wt-greal-wiki]]",
    "## Llyfr Cymraeg am farchogaeth",
    "Mae’r Gymraeg ymhlith rhyddiaith orau’r Oesoedd Canol, yn gyfoethog ac urddasol, a rhoddodd y cyfieithydd eu henwau Cymraeg i’r marchogion: Gwalchmai am Gawain, Peredur am Perceval, Cai am Kay. Cadwyd y llyfr yn Hengwrt ymhlith trysorau Robert Vaughan, ac argraffodd yr ysgolhaig Robert Williams ef gyda chyfieithiad Saesneg yn 1876.[[cite:wt-dwb-rwilliams]]",
    "## Y Greal yng Nghymru",
    "Roedd gan y Cymry eu chwedlau eu hunain am lestr rhyfeddol ymhell cyn y rhamantau Ffrangeg, ym mhair Annwfn yn Llyfr Taliesin ac yn chwedl Peredur fab Efrog. Daeth Y Seint Greal â stori fawr Ewrop am y Greal i’r Gymraeg, ac ymunodd ei marchogion ag hen arwyr Ynys Prydain ym mhedwar marchog ar hugain llys Arthur.[[cite:wt-greal-wiki]]",
], people=["peredur", "gwalchmai", "cai"], links=[("story-joseph.html", "Joseph of Arimathea and the Grail", "Joseff o Arimathea a’r Greal"), ("mabinogi-peredur.html", "Peredur son of Efrog", "Peredur fab Efrog"), ("text-knights.html", "The twenty-four knights of Arthur’s court", "Pedwar marchog ar hugain llys Arthur")])

PAGES["prester"] = dict(pEn=[
    "|| Copied | in 1346, in the Book of the Anchorite of Llanddewibrefi",
    "|| From | the Latin letter of Prester John, which spread across Europe from about 1165",
    "|| Welsh title | Ystorya Gwlat Ieuan Vendigeit, the story of the land of Blessed John",
    "About 1165 a letter began to pass from court to court in Europe, said to have been sent by Prester John, a Christian priest and king ruling a vast realm in the East. It told of rivers of jewels, a fountain of youth, strange peoples and beasts, and a palace of wonders. It was copied in Latin and put into French, German, Hebrew, Old Slavonic and Welsh.[[cite:wt-prester-wiki]][[cite:wt-prester-wici]]",
    "## The Welsh letter",
    "The Welsh version, Ystorya Gwlat Ieuan Vendigeit, was copied in 1346 into the Book of the Anchorite of Llanddewibrefi, a great book of devotion made for an anchorite at the church of Dewi. It sits among saints’ lives and works of faith, because to its Welsh readers Prester John was a Christian king whose land showed the glory of God at the far edge of the world.[[cite:wt-prester-wici]]",
    "It is a sign of how far the learning of medieval Wales reached: the scribes of Ceredigion were reading the same marvels of the East as the courts of France and Germany, in their own language.",
], pCy=[
    "|| Copïwyd | yn 1346, yn Llyfr Ancr Llanddewibrefi",
    "|| O | lythyr Lladin y Preutur Siôn, a ledodd ar draws Ewrop o tua 1165",
    "|| Teitl Cymraeg | Ystorya Gwlat Ieuan Vendigeit, hanes gwlad Ieuan Fendigaid",
    "Tua 1165 dechreuodd llythyr fynd o lys i lys yn Ewrop, y dywedid iddo gael ei anfon gan y Preutur Siôn, offeiriad a brenin Cristnogol a deyrnasai dros wlad fawr yn y Dwyrain. Soniai am afonydd o emau, ffynnon ieuenctid, pobloedd a bwystfilod rhyfedd, a phalas o ryfeddodau. Fe’i copïwyd yn Lladin a’i roi yn Ffrangeg, Almaeneg, Hebraeg, Hen Slafoneg a Chymraeg.[[cite:wt-prester-wiki]][[cite:wt-prester-wici]]",
    "## Y llythyr Cymraeg",
    "Copïwyd y fersiwn Gymraeg, Ystorya Gwlat Ieuan Vendigeit, yn 1346 i Lyfr Ancr Llanddewibrefi, llyfr defosiwn mawr a wnaed i ancr yn eglwys Dewi. Saif ymhlith bucheddau’r saint a gweithiau ffydd, oherwydd i’w ddarllenwyr Cymraeg brenin Cristnogol oedd y Preutur Siôn, a’i wlad yn dangos gogoniant Duw ar ymyl bellaf y byd.[[cite:wt-prester-wici]]",
    "Mae’n arwydd o ba mor bell yr ymestynnai dysg Cymru’r Oesoedd Canol: roedd copïwyr Ceredigion yn darllen yr un rhyfeddodau o’r Dwyrain â llysoedd Ffrainc a’r Almaen, yn eu hiaith eu hunain.",
], people=["dewi-sant"], links=[("book-llyfr-ancr.html", "The Book of the Anchorite", "Llyfr Ancr Llanddewibrefi"), ("text-sages.html", "The Seven Sages of Rome", "Chwedleu Seith Doethon Rufein"), ("text-greal.html", "The Holy Grail", "Y Seint Greal")])

PAGES["bonedd"] = dict(pEn=[
    "|| Copied | in the thirteenth century, in Peniarth MS 45, perhaps from a text of the twelfth",
    "|| Covers | the kings of the Old North in the sixth century",
    "|| Begins | Urien son of Cynfarch son of Meirchion son of Gorwst Lledlwm son of Ceneu son of Coel",
    "Bonedd Gwŷr y Gogledd, the Descent of the Men of the North, sets out the family lines of the British kings who ruled between the Clyde and the Pennines in the sixth century, the age of Arthur and of the first poets. Its oldest copy is in Peniarth MS 45, of the thirteenth century.[[cite:wt-mj-bonedd]][[cite:wt-bonedd-wiki]]",
    "## The heroes of the North",
    "Almost every hero of the Old North is here. Urien of Rheged, the patron of Taliesin, and Llywarch Hen, the old poet-warrior, both descend from Coel Hen. So do Clydno Eiddyn, Pabo Post Prydain and his sons, Peredur son of Eliffer, and Gwenddolau son of Ceidio, the lord of Myrddin. Rhydderch the Generous, Elffin son of Gwyddno, the patron of Taliesin in the tale, and Elidir Mwynfawr descend from Dyfnwal Hen.[[cite:wt-mj-bonedd]]",
    "## The three hundred",
    "In the middle of the list stands a line of praise for the three great families: the three hundred swords of the Cynferchyn, the three hundred shields of the Cynwydion and the three hundred spears of the Coeling, who never failed on any errand they went on together.[[cite:wt-mj-bonedd]]",
], pCy=[
    "|| Copïwyd | yn y drydedd ganrif ar ddeg, yn Llawysgrif Peniarth 45, efallai o destun o’r ddeuddegfed",
    "|| Yn trafod | brenhinoedd yr Hen Ogledd yn y chweched ganrif",
    "|| Yn dechrau | Urien fab Cynfarch fab Meirchion fab Gorwst Lledlwm fab Ceneu fab Coel",
    "Mae Bonedd Gwŷr y Gogledd yn gosod achau’r brenhinoedd Brythonig a deyrnasai rhwng afon Clud a’r Pennines yn y chweched ganrif, oes Arthur a’r beirdd cyntaf. Yn Llawysgrif Peniarth 45, o’r drydedd ganrif ar ddeg, y mae ei gopi hynaf.[[cite:wt-mj-bonedd]][[cite:wt-bonedd-wiki]]",
    "## Arwyr y Gogledd",
    "Mae bron pob un o arwyr yr Hen Ogledd yma. Mae Urien Rheged, noddwr Taliesin, a Llywarch Hen, yr hen fardd-ryfelwr, ill dau’n disgyn o Goel Hen. Felly hefyd Clydno Eiddyn, Pabo Post Prydain a’i feibion, Peredur fab Eliffer, a Gwenddolau fab Ceidio, arglwydd Myrddin. Mae Rhydderch Hael, Elffin fab Gwyddno, noddwr Taliesin yn y chwedl, ac Elidir Mwynfawr yn disgyn o Ddyfnwal Hen.[[cite:wt-mj-bonedd]]",
    "## Y trichant",
    "Yng nghanol y rhestr saif llinell o fawl i’r tri theulu mawr: trichant cleddyf y Cynferchyn, trichant ysgwyd y Cynwydion a thrichant gwaywffon y Coeling, na fethent byth ar unrhyw neges yr aent arni gyda’i gilydd.[[cite:wt-mj-bonedd]]",
], people=["urien-rheged", "llywarch-hen", "rhydderch-hael", "coel-hen", "elidir-mwynfawr", "gwyddno-garanhir"], links=[("story-hen-ogledd.html", "The Old North", "Yr Hen Ogledd"), ("text-harleian.html", "The Harleian genealogies", "Achau Harley"), ("text-treasures.html", "The Thirteen Treasures", "Tri Thlws ar Ddeg Ynys Prydain")])

PAGES["harleian"] = dict(pEn=[
    "|| Kept | in British Library, Harley MS 3859, with the History of the Britons and the Annales Cambriae",
    "|| Copied | about 1100",
    "|| Gathered | probably in the reign of Owain son of Hywel Dda, who died in 988",
    "The Harleian genealogies are the oldest family lines of the kings of Wales. They open with the lines of Owain son of Hywel Dda, through his father and his mother, so they were most likely gathered at his court in the tenth century. They trace the house of Gwynedd back through Cunedda to Beli Mawr, and they give the lines of the lesser kingdoms of Wales and of the Old North.[[cite:wt-harleian-wiki]]",
    "## Older than Rome",
    "Some of the memory in these lines is very old indeed. One genealogy keeps the names of British kings of the Iron Age who ruled before the Roman conquest: Caratacus, Cunobelinus and one called Teuhant. Teuhant was known nowhere else until coins were found in the nineteenth century struck with his British name, Tasciovanus, which showed that the Welsh genealogists had kept a true name for more than a thousand years.[[cite:wt-harleian-wiki]]",
    "## The book they are in",
    "They share their manuscript with the History of the Britons and the oldest copy of the Annales Cambriae, the chronicle that names the battles of Badon and Camlan. Together they are the foundation of the early history of Wales.[[cite:wt-harleian-wiki]]",
], pCy=[
    "|| Cadwyd | yn y Llyfrgell Brydeinig, Llawysgrif Harley 3859, gyda Historia Brittonum ac Annales Cambriae",
    "|| Copïwyd | tua 1100",
    "|| Casglwyd | yn ôl pob tebyg yn nheyrnasiad Owain ap Hywel Dda, a fu farw yn 988",
    "Achau Harley yw achau hynaf brenhinoedd Cymru. Maent yn agor ag achau Owain ap Hywel Dda, drwy ei dad a’i fam, felly yn ei lys ef yn y ddegfed ganrif y’u casglwyd yn fwyaf tebyg. Maent yn olrhain tŷ Gwynedd yn ôl drwy Gunedda at Feli Mawr, ac yn rhoi achau teyrnasoedd llai Cymru a’r Hen Ogledd.[[cite:wt-harleian-wiki]]",
    "## Yn hŷn na Rhufain",
    "Mae peth o’r cof yn yr achau hyn yn hen iawn. Mae un ach yn cadw enwau brenhinoedd Brythonig Oes yr Haearn a deyrnasai cyn y goncwest Rufeinig: Caratacus, Cunobelinus ac un o’r enw Teuhant. Nid oedd sôn am Teuhant yn unman arall nes cael hyd i ddarnau arian yn y bedwaredd ganrif ar bymtheg wedi’u bathu â’i enw Brythonig, Tasciovanus, a ddangosodd fod achyddion Cymru wedi cadw enw gwir am fwy na mil o flynyddoedd.[[cite:wt-harleian-wiki]]",
    "## Y llyfr y maent ynddo",
    "Maent yn rhannu eu llawysgrif â Historia Brittonum a chopi hynaf Annales Cambriae, y cronicl sy’n enwi brwydrau Baddon a Chamlan. Gyda’i gilydd maent yn sylfaen hanes cynnar Cymru.[[cite:wt-harleian-wiki]]",
], people=["owain-ap-hywel", "hywel-dda", "cunedda"], links=[("book-historia.html", "The History of the Britons", "Historia Brittonum"), ("text-bonedd.html", "The descent of the men of the North", "Bonedd Gwŷr y Gogledd"), ("text-saints-descent.html", "The descent of the saints", "Bonedd y Saint")])

PAGES["saints-descent"] = dict(pEn=[
    "|| Oldest copy | Peniarth MS 16, early thirteenth century",
    "|| Other copies | Peniarth MS 45, the White Book of Rhydderch’s companion Peniarth 12, Hafod 2, and many more into the 1500s",
    "|| Perhaps first written | in Ceredigion about 1140",
    "Bonedd y Saint, the Descent of the Saints, sets out the family lines of the saints of Wales. Many of the names are written in Old Welsh forms, which shows that the lists are much older than the copies, and the first of them may have been written in Ceredigion about 1140, when Dewi was honoured as the great saint of the nation.[[cite:wt-bsaint-wici]]",
    "## Saints of royal blood",
    "Its lesson is that the saints of the sixth and seventh centuries were born of the royal houses of Wales. Dewi is the son of Sant son of Ceredig son of Cunedda; others descend from Brychan of Brycheiniog, from Caw of Prydyn, from Cunedda and from the kings of Brittany. The lists show the close bonds between the churches of Wales and Ireland too.[[cite:wt-bsaint-wici]]",
    "## Copied again and again",
    "No other Welsh family list was copied so often. There are copies of the thirteenth, fourteenth and fifteenth centuries, and the scribes of the sixteenth century were still copying it, because to know the kin of a saint was to know where Wales came from.[[cite:wt-bsaint-wici]]",
], pCy=[
    "|| Copi hynaf | Llawysgrif Peniarth 16, dechrau’r drydedd ganrif ar ddeg",
    "|| Copïau eraill | Llawysgrif Peniarth 45, Peniarth 12, Hafod 2, a llawer mwy hyd at y 1500au",
    "|| Efallai iddo gael ei ysgrifennu gyntaf | yng Ngheredigion tua 1140",
    "Mae Bonedd y Saint yn gosod achau seintiau Cymru. Mae llawer o’r enwau ar ffurfiau Hen Gymraeg, sy’n dangos bod y rhestrau’n llawer hŷn na’r copïau, ac efallai i’r cyntaf ohonynt gael ei ysgrifennu yng Ngheredigion tua 1140, pan anrhydeddid Dewi fel sant mawr y genedl.[[cite:wt-bsaint-wici]]",
    "## Saint o waed brenhinol",
    "Ei wers yw mai o dai brenhinol Cymru y ganed saint y chweched a’r seithfed ganrif. Mae Dewi’n fab i Sant fab Ceredig fab Cunedda; mae eraill yn disgyn o Frychan Brycheiniog, o Gaw o Brydyn, o Gunedda ac o frenhinoedd Llydaw. Mae’r rhestrau’n dangos y cwlwm agos rhwng eglwysi Cymru ac Iwerddon hefyd.[[cite:wt-bsaint-wici]]",
    "## Wedi’i gopïo dro ar ôl tro",
    "Ni chopïwyd yr un rhestr achau Gymraeg arall mor aml. Mae copïau o’r drydedd, y bedwaredd a’r bymthegfed ganrif ar ddeg, ac roedd copïwyr yr unfed ganrif ar bymtheg yn dal i’w gopïo, oherwydd adnabod tylwyth sant oedd adnabod o ble y daeth Cymru.[[cite:wt-bsaint-wici]]",
], people=["dewi-sant", "teilo", "cadog", "cunedda"], links=[("saints.html", "Saints of Wales", "Seintiau Cymru"), ("text-harleian.html", "The Harleian genealogies", "Achau Harley"), ("text-teilo.html", "The privilege of Teilo", "Breint Teilo")])

PAGES["dares"] = dict(pEn=[
    "|| Put into Welsh | about the start of the fourteenth century, in a Cistercian house in Wales",
    "|| Kept | in the Red Book of Hergest and Peniarth MS 19",
    "|| From | the Latin History of the Fall of Troy said to be by Dares of Phrygia",
    "The Britons traced their descent from Troy: Brutus, the first king of the Island of Britain, was the great-grandson of Aeneas. So in the Welsh manuscripts the history of the kings of Britain is often set straight after a history of Troy, Ystorya Dared, the story of Dares, which tells how the city fell.[[cite:wt-dares-wici]]",
    "## A Welsh Troy",
    "The Welsh version was made from the Latin of Dares, said to have been a Trojan priest who saw the war himself. It was written in the Cistercian abbeys of Wales at the start of the fourteenth century, before any of the English versions of the story, and unlike them it was made straight from the Latin.[[cite:wt-dares-wici]][[cite:wt-dares-wiki]]",
    "In the Red Book of Hergest it stands first among the histories, so that the reader goes from the fall of Troy to Brutus, from Brutus to the kings of Britain, and from them to the princes of Wales: one long story of the Britons.[[cite:wt-dares-wici]]",
], pCy=[
    "|| Rhoddwyd yn Gymraeg | tua dechrau’r bedwaredd ganrif ar ddeg, mewn tŷ Sistersaidd yng Nghymru",
    "|| Cadwyd | yn Llyfr Coch Hergest a Llawysgrif Peniarth 19",
    "|| O | Hanes Lladin Cwymp Caerdroea y dywedir ei fod gan Dares o Phrygia",
    "Olrheiniai’r Brythoniaid eu tras o Gaerdroea: roedd Brutus, brenin cyntaf Ynys Prydain, yn or-ŵyr i Aeneas. Felly yn y llawysgrifau Cymraeg gosodir hanes brenhinoedd Prydain yn aml yn syth ar ôl hanes Caerdroea, Ystorya Dared, sy’n adrodd sut y cwympodd y ddinas.[[cite:wt-dares-wici]]",
    "## Caerdroea Gymraeg",
    "Gwnaed y fersiwn Gymraeg o Ladin Dares, y dywedir ei fod yn offeiriad o Gaerdroea a welodd y rhyfel ei hun. Fe’i hysgrifennwyd yn abatai Sistersaidd Cymru ar ddechrau’r bedwaredd ganrif ar ddeg, cyn yr un o’r fersiynau Saesneg o’r stori, ac yn wahanol iddynt fe’i gwnaed yn syth o’r Lladin.[[cite:wt-dares-wici]][[cite:wt-dares-wiki]]",
    "Yn Llyfr Coch Hergest saif yn gyntaf ymhlith yr hanesion, fel bod y darllenydd yn mynd o gwymp Caerdroea at Frutus, o Frutus at frenhinoedd Prydain, ac oddi wrthynt at dywysogion Cymru: un stori hir am y Brythoniaid.[[cite:wt-dares-wici]]",
], people=[], links=[("story-brutus.html", "Brutus of Troy", "Brutus o Gaerdroea"), ("book-brut-brenhinedd.html", "Brut y Brenhinedd", "Brut y Brenhinedd"), ("text-tysilio.html", "The Brut of Tysilio", "Brut Tysilio")])

PAGES["tysilio"] = dict(pEn=[
    "|| Copied | in the fifteenth century, in Jesus College, Oxford, MS 28 and other copies",
    "|| Printed | in the Myvyrian Archaiology, 1801, and in English by Peter Roberts, 1811",
    "|| Named for | Saint Tysilio of Meifod, prince and saint of Powys",
    "The history of the kings of Britain was told in Welsh in several versions, known together as Brut y Brenhinedd. One of them is called Brut Tysilio, after Saint Tysilio, the son of Brochwel Ysgithrog, king of Powys, and the founder of the church at Meifod.[[cite:wt-brut-wiki]]",
    "## A book of the Welsh revival",
    "The scholars of the eighteenth-century revival, Lewis Morris among them, held this Brut in high honour as a Welsh history of the Britons, and believed it might stand behind the Latin of Geoffrey of Monmouth. The editors of the Myvyrian Archaiology printed it in 1801, and Peter Roberts put it into English in 1811 as The Chronicle of the Kings of Britain.[[cite:wt-brut-wiki]]",
    "## What it is",
    "Modern scholars read it as one of the Welsh versions of Geoffrey’s History, with its own changes and additions. It tells the same great story: Brutus and the giants of Albion, Lear and his daughters, Caswallon against Julius Caesar, Arthur and his conquests, and Cadwaladr, the last king of the Britons, who was promised that his people would win back the island.[[cite:wt-brut-wiki]]",
], pCy=[
    "|| Copïwyd | yn y bymthegfed ganrif, yn Llawysgrif Coleg Iesu, Rhydychen, 28 a chopïau eraill",
    "|| Argraffwyd | yn y Myvyrian Archaiology, 1801, ac yn Saesneg gan Peter Roberts, 1811",
    "|| Yn enw | Sant Tysilio o Feifod, tywysog a sant Powys",
    "Adroddwyd hanes brenhinoedd Prydain yn Gymraeg mewn sawl fersiwn, a adwaenir gyda’i gilydd fel Brut y Brenhinedd. Gelwir un ohonynt yn Frut Tysilio, ar ôl Sant Tysilio, mab Brochwel Ysgithrog, brenin Powys, a sylfaenydd yr eglwys ym Meifod.[[cite:wt-brut-wiki]]",
    "## Llyfr y dadeni Cymreig",
    "Rhoddodd ysgolheigion y dadeni yn y ddeunawfed ganrif, Lewis Morris yn eu plith, anrhydedd mawr i’r Brut hwn fel hanes Cymraeg y Brythoniaid, a chredent y gallai fod y tu ôl i Ladin Sieffre o Fynwy. Argraffodd golygyddion y Myvyrian Archaiology ef yn 1801, a rhoddodd Peter Roberts ef yn Saesneg yn 1811 fel The Chronicle of the Kings of Britain.[[cite:wt-brut-wiki]]",
    "## Beth ydyw",
    "Mae ysgolheigion heddiw yn ei ddarllen fel un o fersiynau Cymraeg Historia Sieffre, gyda’i newidiadau a’i ychwanegiadau ei hun. Mae’n adrodd yr un stori fawr: Brutus a chewri Albion, Llŷr a’i ferched, Caswallon yn erbyn Iŵl Cesar, Arthur a’i goncwestau, a Chadwaladr, brenin olaf y Brythoniaid, a gafodd addewid y byddai ei bobl yn ennill yr ynys yn ôl.[[cite:wt-brut-wiki]]",
], people=["lewis-morris"], links=[("story-bruts.html", "The Bruts", "Y Brutiau"), ("book-brut-brenhinedd.html", "Brut y Brenhinedd", "Brut y Brenhinedd"), ("text-dares.html", "The history of Dares", "Ystorya Dared")])

PAGES["six-ages"] = dict(pEn=[
    "|| Written | 1548–1552, in Calais, by Elis Gruffydd, ‘the soldier of Calais’",
    "|| Kept | in the National Library of Wales, NLW MS 5276D and Mostyn MS 158",
    "|| Honoured | on the UK Memory of the World Register of UNESCO",
    "Elis Gruffydd was born about 1490 at Llanasa in Flintshire. He served the Wingfield family in London, saw the Field of the Cloth of Gold in 1520, and became a soldier in the English garrison of Calais. There, in the last years of his life, he wrote the greatest chronicle in the Welsh language: the history of the world in six ages, from the Creation to his own day.[[cite:wt-elis-wici]]",
    "## The longest work of prose in Welsh",
    "The chronicle fills four great volumes. The National Library of Wales has called it the most ambitious narrative chronicle ever made in Welsh and the longest single work of Welsh prose, and it has been placed on the UK Memory of the World Register.[[cite:wt-elis-wici]] It mixes history with the tales of Wales, and with things Elis saw and heard himself in the courts and camps of Henry VIII.",
    "## The tales it saved",
    "Many old Welsh tales survive only, or first, in Elis Gruffydd’s chronicle. It has the oldest text of the Tale of Taliesin, and the stories of Myrddin the Wild, of Huail son of Caw and Arthur, and of Maelgwn’s wife and the ring.[[cite:wt-elis-wici]][[cite:wt-elis-wiki]] His Welsh, the scholar J. Gwenogvryn Evans said, was the most readable prose in Welsh after the Mabinogion.",
], pCy=[
    "|| Ysgrifennwyd | 1548–1552, yng Nghalais, gan Elis Gruffydd, ‘y milwr o Galais’",
    "|| Cadwyd | yn Llyfrgell Genedlaethol Cymru, Llawysgrif LlGC 5276D a Llawysgrif Mostyn 158",
    "|| Anrhydeddwyd | ar Gofrestr Cof y Byd y Deyrnas Unedig gan UNESCO",
    "Ganed Elis Gruffydd tua 1490 yn Llanasa yn Sir y Fflint. Bu yng ngwasanaeth teulu Wingfield yn Llundain, gwelodd Faes y Brethyn Euraid yn 1520, a daeth yn filwr yng ngarsiwn Seisnig Calais. Yno, ym mlynyddoedd olaf ei oes, ysgrifennodd y cronicl mwyaf yn yr iaith Gymraeg: hanes y byd mewn chwe oes, o’r Creu hyd ei ddydd ei hun.[[cite:wt-elis-wici]]",
    "## Y gwaith rhyddiaith hwyaf yn Gymraeg",
    "Mae’r cronicl yn llenwi pedair cyfrol fawr. Galwodd Llyfrgell Genedlaethol Cymru ef y cronicl naratif mwyaf uchelgeisiol a wnaed erioed yn Gymraeg a’r gwaith rhyddiaith unigol hwyaf yn yr iaith, ac fe’i gosodwyd ar Gofrestr Cof y Byd y Deyrnas Unedig.[[cite:wt-elis-wici]] Mae’n cymysgu hanes â chwedlau Cymru, ac â phethau a welodd ac a glywodd Elis ei hun yn llysoedd a gwersylloedd Harri VIII.",
    "## Y chwedlau a achubodd",
    "Mae llawer o hen chwedlau Cymru wedi goroesi yng nghronicl Elis Gruffydd yn unig, neu ynddo gyntaf. Ynddo y mae’r testun hynaf o Hanes Taliesin, a straeon Myrddin Wyllt, Huail fab Caw ac Arthur, a gwraig Maelgwn a’r fodrwy.[[cite:wt-elis-wici]][[cite:wt-elis-wiki]] Ei Gymraeg ef, meddai’r ysgolhaig J. Gwenogvryn Evans, oedd y rhyddiaith fwyaf darllenadwy yn Gymraeg ar ôl y Mabinogion.",
], people=["elis-gruffydd", "taliesin", "myrddin"], links=[("person-elis-gruffydd.html", "Elis Gruffydd", "Elis Gruffydd"), ("text-myrddin-wyllt.html", "Myrddin the Wild", "Myrddin Wyllt"), ("text-huail.html", "Arthur and Huail son of Caw", "Arthur a Huail fab Caw")])

PAGES["annales-glyndwr"] = dict(pEn=[
    "|| Covers | the rising of Owain Glyndŵr, 1400 to about 1415",
    "|| Kept | in Peniarth MS 135, in the hand of the poet Gruffudd Hiraethog, in the sixteenth century",
    "|| Language | Latin",
    "Annales Oweni Glyndwr, the Annals of Owain Glyndŵr, is a short chronicle of the war for the freedom of Wales, set down year by year. It was copied in the sixteenth century by Gruffudd Hiraethog, one of the great poets and heralds of his age, into a manuscript now in the National Library of Wales.[[cite:wt-glyndwr-wiki]]",
    "## The rising, year by year",
    "It begins with the day in September 1400 when Owain and his men rose and came to Ruthin, and follows the war through its great years: the victory at Bryn Glas, the taking of Harlech and Aberystwyth, the parliaments of the prince, and the long years of fighting in the hills.[[cite:wt-glyndwr-wiki]]",
    "## The last words",
    "Its ending is the most famous thing in it. It says that Owain went into hiding in 1415, and that very many say he died; but the seers, the vates, say that he did not. Six hundred years later, no one knows where the prince lies, and the old words still hold.[[cite:wt-glyndwr-wiki]]",
], pCy=[
    "|| Yn trafod | gwrthryfel Owain Glyndŵr, 1400 hyd tua 1415",
    "|| Cadwyd | yn Llawysgrif Peniarth 135, yn llaw y bardd Gruffudd Hiraethog, yn yr unfed ganrif ar bymtheg",
    "|| Iaith | Lladin",
    "Cronicl byr o’r rhyfel dros ryddid Cymru, wedi’i osod flwyddyn wrth flwyddyn, yw Annales Oweni Glyndwr. Fe’i copïwyd yn yr unfed ganrif ar bymtheg gan Gruffudd Hiraethog, un o feirdd ac herodron mawr ei oes, i lawysgrif sydd heddiw yn Llyfrgell Genedlaethol Cymru.[[cite:wt-glyndwr-wiki]]",
    "## Y gwrthryfel, flwyddyn wrth flwyddyn",
    "Mae’n dechrau â’r diwrnod ym mis Medi 1400 pan gododd Owain a’i wŷr a dod i Ruthun, ac yn dilyn y rhyfel drwy ei flynyddoedd mawr: y fuddugoliaeth ym Mryn Glas, cipio Harlech ac Aberystwyth, seneddau’r tywysog, a blynyddoedd hir yr ymladd yn y bryniau.[[cite:wt-glyndwr-wiki]]",
    "## Y geiriau olaf",
    "Ei ddiweddglo yw’r peth enwocaf ynddo. Dywed i Owain fynd i guddio yn 1415, a bod llawer iawn yn dweud iddo farw; ond mae’r brudwyr, y vates, yn dweud na fu. Chwe chan mlynedd yn ddiweddarach, nid oes neb yn gwybod ble mae’r tywysog yn gorwedd, ac mae’r hen eiriau’n dal yn wir.[[cite:wt-glyndwr-wiki]]",
], people=["owain-glyndwr"], links=[("person-owain-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr"), ("event-glyndwrs-rising.html", "Glyndŵr’s rising", "Gwrthryfel Glyndŵr"), ("event-the-pennal-letter.html", "The Pennal letter", "Llythyr Pennal")])

PAGES["teilo"] = dict(pEn=[
    "|| Written down | about 1130, in the Book of Llandaf",
    "|| Language | Welsh, with a Latin version beside it",
    "|| Kept | in the National Library of Wales",
    "The Book of Llandaf was made about 1125–1130 at the cathedral of Llandaf. It holds the Lives of the saints of the church, Dyfrig, Teilo and Euddogwy, and 149 charters recording gifts of land to the church from the late sixth century to the eleventh. Among its pages is Breint Teilo, the Privilege of Teilo, written in Welsh, with a Latin version facing it.[[cite:wt-llandaf-wiki]]",
    "## The rights of Teilo’s church",
    "Breint Teilo sets out the freedoms of the church of Teilo at Llandaf: that its land and its people are free from the demands of any king, that it has its own court and the right to give sanctuary, and that whoever wrongs it must make amends to the church. It is the voice of a Welsh church that stood beside the kings, not beneath them.[[cite:wt-llandaf-wiki]]",
    "## Some of the oldest Welsh prose",
    "Though it was written down early in the twelfth century, its spelling shows that the Welsh is older, and Breint Teilo is one of the most important texts for the study of early Welsh prose, standing between the Old Welsh of the Surexit memorandum and the Welsh of the Mabinogion.[[cite:wt-llandaf-wiki]]",
], pCy=[
    "|| Ysgrifennwyd | tua 1130, yn Llyfr Llandaf",
    "|| Iaith | Cymraeg, gyda fersiwn Lladin wrth ei hochr",
    "|| Cadwyd | yn Llyfrgell Genedlaethol Cymru",
    "Gwnaed Llyfr Llandaf tua 1125–1130 yn eglwys gadeiriol Llandaf. Mae’n cynnwys bucheddau saint yr eglwys, Dyfrig, Teilo ac Euddogwy, a 149 o siarteri sy’n cofnodi rhoddion o dir i’r eglwys o ddiwedd y chweched ganrif hyd yr unfed ar ddeg. Ymhlith ei dudalennau mae Breint Teilo, wedi’i ysgrifennu yn Gymraeg, gyda fersiwn Lladin gyferbyn.[[cite:wt-llandaf-wiki]]",
    "## Hawliau eglwys Teilo",
    "Mae Breint Teilo yn gosod rhyddid eglwys Teilo yn Llandaf: bod ei thir a’i phobl yn rhydd rhag gofynion unrhyw frenin, bod ganddi ei llys ei hun a’r hawl i roi nawdd, a bod rhaid i bwy bynnag a wnêl gam â hi wneud iawn i’r eglwys. Llais eglwys Gymreig a safai wrth ochr y brenhinoedd, nid oddi tanynt, ydyw.[[cite:wt-llandaf-wiki]]",
    "## Peth o’r rhyddiaith Gymraeg hynaf",
    "Er iddo gael ei ysgrifennu’n gynnar yn y ddeuddegfed ganrif, mae ei orgraff yn dangos bod y Gymraeg yn hŷn, ac mae Breint Teilo yn un o’r testunau pwysicaf i astudio rhyddiaith Gymraeg gynnar, gan sefyll rhwng Hen Gymraeg cofnod Surexit a Chymraeg y Mabinogion.[[cite:wt-llandaf-wiki]]",
], people=["teilo"], links=[("book-llandaf.html", "The Book of Llandaf", "Llyfr Llandaf"), ("book-llandeilo.html", "The Llandeilo Gospels", "Efengylau Llandeilo"), ("text-saints-descent.html", "The descent of the saints", "Bonedd y Saint")])

PAGES["third-triads"] = dict(pEn=[
    "|| Printed | in the Myvyrian Archaiology of Wales, volume II, 1801",
    "|| From | the manuscripts of Iolo Morganwg",
    "|| Number | 126 triads",
    "Iolo Morganwg worked with Owen Jones and William Owen Pughe on the Myvyrian Archaiology of Wales, the three great volumes of 1801–1807 that first put the old literature of Wales into print.[[cite:wt-iolo-wiki]] In the second volume, beside the triads of the old manuscripts, they printed a third series of 126 triads of the Island of Britain from Iolo’s own collection.",
    "## A history of the Cymry in threes",
    "Iolo’s triads tell the whole story of the nation. They begin with Hu Gadarn, who led the Cymry to the Island of Britain from the Summer Country and taught them to plough, and with Prydain son of Aedd the Great, who first ruled the island. They tell of the three pillars of the nation, of the bards and their privileges, of the laws of Dyfnwal Moelmud, and of the three peaceful nations who came to the island.",
    "## Their place today",
    "Modern scholars read the third series as Iolo’s own great reworking of the old triads, and Rachel Bromwich’s edition of the medieval triads leaves it aside. But for a century it shaped how the Welsh saw their past, and its pride in the nation, the bards and the language echoes still in the Gorsedd and the Eisteddfod that Iolo helped to create.[[cite:wt-iolo-wici]]",
], pCy=[
    "|| Argraffwyd | yn y Myvyrian Archaiology of Wales, cyfrol II, 1801",
    "|| O | lawysgrifau Iolo Morganwg",
    "|| Nifer | 126 o drioedd",
    "Bu Iolo Morganwg yn gweithio gydag Owen Jones a William Owen Pughe ar y Myvyrian Archaiology of Wales, tair cyfrol fawr 1801–1807 a roddodd hen lenyddiaeth Cymru mewn print am y tro cyntaf.[[cite:wt-iolo-wiki]] Yn yr ail gyfrol, wrth ochr trioedd yr hen lawysgrifau, argraffwyd trydedd gyfres o 126 o drioedd Ynys Prydain o gasgliad Iolo ei hun.",
    "## Hanes y Cymry fesul tri",
    "Mae trioedd Iolo’n adrodd holl stori’r genedl. Maent yn dechrau â Hu Gadarn, a arweiniodd y Cymry i Ynys Prydain o Wlad yr Haf ac a’u dysgodd i aredig, ac â Phrydain fab Aedd Mawr, a deyrnasodd gyntaf dros yr ynys. Maent yn sôn am dair colofn y genedl, am y beirdd a’u breintiau, am gyfreithiau Dyfnwal Moelmud, ac am y tair cenedl heddychlon a ddaeth i’r ynys.",
    "## Eu lle heddiw",
    "Mae ysgolheigion heddiw yn darllen y drydedd gyfres fel ailwampiad mawr Iolo ei hun o’r hen drioedd, ac mae golygiad Rachel Bromwich o’r trioedd canoloesol yn ei gadael o’r neilltu. Ond am ganrif bu’n llunio sut y gwelai’r Cymry eu gorffennol, ac mae ei balchder yn y genedl, y beirdd a’r iaith yn atseinio o hyd yn yr Orsedd a’r Eisteddfod y bu Iolo’n helpu i’w creu.[[cite:wt-iolo-wici]]",
], people=["iolo-morganwg"], links=[("story-iolo.html", "Iolo Morganwg", "Iolo Morganwg"), ("triads.html", "The Welsh Triads", "Trioedd Ynys Prydain"), ("text-cattwg.html", "The Book of Saint Cadog", "Llyfr Sant Catwg")])

PAGES["cattwg"] = dict(pEn=[
    "|| Printed | in the Myvyrian Archaiology, volume III, 1807, and in the Iolo Manuscripts, 1848",
    "|| From | the collections of Iolo Morganwg",
    "|| In the name of | Cadog, the great saint of Llancarfan, called Catwg Ddoeth, Cadog the Wise",
    "Cadog son of Gwynllyw founded the monastery of Llancarfan in the Vale of Glamorgan, one of the great schools of the early Welsh church. In the tradition of Glamorgan he was Catwg Ddoeth, Cadog the Wise, and Iolo Morganwg, a man of the Vale himself, gathered a whole book of wisdom in his name.[[cite:wt-iolo-wiki]]",
    "## The wisdom of Cadog",
    "Doethineb Catwg Ddoeth, the Wisdom of Cadog the Wise, was printed in the third volume of the Myvyrian Archaiology in 1807. It is a treasury of Welsh sayings, triads and counsel on how to live: on truth and justice, on learning and the language, on the duties of a good man to his family, his neighbours and his country. After Iolo’s death his son Taliesin ab Iolo printed more of the collection in the Iolo Manuscripts of 1848.[[cite:wt-iolo-wiki]]",
    "## Its place",
    "As with the third series of triads, modern scholars see Iolo’s own hand in much of the Book of Cadog, and many of its sayings have no older copy. But it gathers the wisdom of Glamorgan as Iolo heard and loved it, and its proverbs have been quoted in Welsh homes and chapels ever since.[[cite:wt-iolo-wici]]",
], pCy=[
    "|| Argraffwyd | yn y Myvyrian Archaiology, cyfrol III, 1807, ac yn yr Iolo Manuscripts, 1848",
    "|| O | gasgliadau Iolo Morganwg",
    "|| Yn enw | Cadog, sant mawr Llancarfan, a elwid Catwg Ddoeth",
    "Sefydlodd Cadog fab Gwynllyw fynachlog Llancarfan ym Mro Morgannwg, un o ysgolion mawr yr eglwys Gymreig gynnar. Yn nhraddodiad Morgannwg ef oedd Catwg Ddoeth, a chasglodd Iolo Morganwg, gŵr o’r Fro ei hun, lyfr cyfan o ddoethineb yn ei enw.[[cite:wt-iolo-wiki]]",
    "## Doethineb Catwg",
    "Argraffwyd Doethineb Catwg Ddoeth yn nhrydedd gyfrol y Myvyrian Archaiology yn 1807. Mae’n drysorfa o ddywediadau, trioedd a chyngor Cymraeg ar sut i fyw: ar wirionedd a chyfiawnder, ar ddysg a’r iaith, ar ddyletswyddau gŵr da i’w deulu, ei gymdogion a’i wlad. Wedi marw Iolo argraffodd ei fab Taliesin ab Iolo ragor o’r casgliad yn yr Iolo Manuscripts yn 1848.[[cite:wt-iolo-wiki]]",
    "## Ei le",
    "Fel gyda’r drydedd gyfres o drioedd, mae ysgolheigion heddiw yn gweld llaw Iolo ei hun mewn llawer o Lyfr Catwg, ac nid oes copi hŷn o lawer o’i ddywediadau. Ond mae’n casglu doethineb Morgannwg fel y clywodd ac y carodd Iolo hi, a dyfynnwyd ei ddiarhebion mewn cartrefi a chapeli Cymru byth oddi ar hynny.[[cite:wt-iolo-wici]]",
], people=["cadog", "iolo-morganwg"], links=[("person-cadog.html", "Saint Cadog", "Sant Cadog"), ("story-iolo.html", "Iolo Morganwg", "Iolo Morganwg"), ("text-third-triads.html", "The third series of Triads", "Y drydedd gyfres o Drioedd")])

PAGES["iolo-poems"] = dict(pEn=[
    "|| Published | in London in 1794, in two volumes",
    "|| Written | in English, by Edward Williams, Iolo Morganwg, ‘the Bard of Liberty’",
    "|| Subscribers | among them the Prince of Wales and George Washington",
    "Iolo Morganwg, the stonemason of Flemingston in the Vale of Glamorgan, was a poet in Welsh and in English. In 1794 he published his English verse in London as Poems, Lyric and Pastoral, in two volumes.[[cite:wt-iolo-wiki]] Its list of subscribers shows how far his name had travelled: the Prince of Wales was among them, and so was George Washington, the President of the United States.",
    "## The Bard of Liberty",
    "The poems sing of the Vale of Glamorgan, of love and the countryside, and of freedom. Iolo was a friend of liberty in an age of revolution, and he called himself Bardd Rhyddid, the Bard of Liberty. He put into the book his notes on the ancient bards of the Island of Britain and on the Gorsedd, the gathering of bards that he had held on Primrose Hill in London in 1792, the first account of the Gorsedd ever printed.[[cite:wt-iolo-wiki]][[cite:wt-iolo-wici]]",
    "## A beginning",
    "From that book, and from the Gorsedd it described, came the ceremonies that still crown and chair the poets of the National Eisteddfod of Wales. Few books of poems have left so living a mark on a nation.[[cite:wt-iolo-wici]]",
], pCy=[
    "|| Cyhoeddwyd | yn Llundain yn 1794, mewn dwy gyfrol",
    "|| Ysgrifennwyd | yn Saesneg, gan Edward Williams, Iolo Morganwg, ‘Bardd Rhyddid’",
    "|| Tanysgrifwyr | yn eu plith Tywysog Cymru a George Washington",
    "Roedd Iolo Morganwg, y saer maen o Drefflemin ym Mro Morgannwg, yn fardd yn Gymraeg ac yn Saesneg. Yn 1794 cyhoeddodd ei gerddi Saesneg yn Llundain fel Poems, Lyric and Pastoral, mewn dwy gyfrol.[[cite:wt-iolo-wiki]] Mae ei restr o danysgrifwyr yn dangos pa mor bell yr oedd ei enw wedi teithio: roedd Tywysog Cymru yn eu plith, a George Washington, Arlywydd yr Unol Daleithiau, hefyd.",
    "## Bardd Rhyddid",
    "Mae’r cerddi’n canu am Fro Morgannwg, am serch a chefn gwlad, ac am ryddid. Roedd Iolo’n gyfaill i ryddid mewn oes o chwyldro, a galwai ei hun yn Fardd Rhyddid. Rhoddodd yn y llyfr ei nodiadau ar hen feirdd Ynys Prydain ac ar yr Orsedd, y cynulliad o feirdd a gynhaliodd ar Fryn y Briallu yn Llundain yn 1792, yr hanes cyntaf am yr Orsedd a argraffwyd erioed.[[cite:wt-iolo-wiki]][[cite:wt-iolo-wici]]",
    "## Dechreuad",
    "O’r llyfr hwnnw, ac o’r Orsedd a ddisgrifiodd, y daeth y seremonïau sy’n dal i goroni a chadeirio beirdd Eisteddfod Genedlaethol Cymru. Ychydig o lyfrau barddoniaeth sydd wedi gadael ôl mor fyw ar genedl.[[cite:wt-iolo-wici]]",
], people=["iolo-morganwg"], links=[("story-iolo.html", "Iolo Morganwg", "Iolo Morganwg"), ("text-third-triads.html", "The third series of Triads", "Y drydedd gyfres o Drioedd"), ("text-cattwg.html", "The Book of Saint Cadog", "Llyfr Sant Catwg")])

_MYV = (P, "Owen Jones, Iolo Morganwg and William Owen Pughe (eds)", "The Myvyrian Archaiology of Wales", "three volumes, London, 1801–1807",
        "The first great printing of the old Welsh texts, with Iolo’s triads and the Wisdom of Cadog.",
        "Argraffiad mawr cyntaf yr hen destunau Cymraeg, gyda thrioedd Iolo a Doethineb Catwg.")
_GJW = (B, "G. J. Williams", "Iolo Morganwg", "University of Wales Press, 1956",
        "The great study of Iolo’s life and work, by the scholar who knew his manuscripts best.",
        "Yr astudiaeth fawr o fywyd a gwaith Iolo, gan yr ysgolhaig a adwaenai ei lawysgrifau orau.")
_JENKINS = (B, "Geraint H. Jenkins (ed.)", "A Rattleskull Genius: The Many Faces of Iolo Morganwg", "University of Wales Press, 2005",
            "Iolo the poet, the radical, the stonemason and the scholar.", "Iolo’r bardd, y radical, y saer maen a’r ysgolhaig.")
_BARTRUM = (B, "P. C. Bartrum (ed.)", "Early Welsh Genealogical Tracts", "University of Wales Press, 1966",
            "The Harleian genealogies, Bonedd Gwŷr y Gogledd and Bonedd y Saint, edited together.",
            "Achau Harley, Bonedd Gwŷr y Gogledd a Bonedd y Saint, wedi’u golygu gyda’i gilydd.")

REFS = {
    "text-sages": dict(items=[(P, "Henry Lewis (ed.)", "Chwedleu Seith Doethon Rufein", "University of Wales Press, 1925",
                               "The Welsh text of the Red Book of Hergest.", "Testun Cymraeg Llyfr Coch Hergest.")]),
    "text-greal": dict(items=[(P, "Robert Williams (ed. and trans.)", "Y Seint Greal", "London, 1876",
                               "The Welsh Holy Grail with an English translation.", "Y Seint Greal Cymraeg gyda chyfieithiad Saesneg.")]),
    "text-prester": dict(items=[(P, "J. Morris Jones and John Rhys (eds)", "The Elucidarium and Other Tracts in Welsh from Llyvyr Agkyr Llandewivrevi", "Oxford, 1894",
                                 "The Book of the Anchorite in print, with the land of Prester John.", "Llyfr Ancr Llanddewibrefi mewn print, gyda gwlad Ieuan Fendigaid.")]),
    "text-bonedd": dict(items=[_BARTRUM, TRIADS, _MJ]),
    "text-harleian": dict(items=[_BARTRUM]),
    "text-saints-descent": dict(items=[_BARTRUM]),
    "text-dares": dict(items=[(B, "Geraint Bowen (ed.)", "Y Traddodiad Rhyddiaith yn yr Oesau Canol", "Gwasg Gomer, 1974",
                               "Essays on medieval Welsh prose, its histories among them.", "Ysgrifau ar ryddiaith Gymraeg yr Oesoedd Canol, ei hanesion yn eu plith.")]),
    "text-tysilio": dict(items=[_MYV, (P, "Peter Roberts (trans.)", "The Chronicle of the Kings of Britain", "London, 1811",
                                       "The Brut Tysilio in English.", "Brut Tysilio yn Saesneg.")]),
    "text-six-ages": dict(dwb=["elis-gruffydd"], items=[]),
    "text-annales-glyndwr": dict(items=[(B, "R. R. Davies", "The Revolt of Owain Glyn Dŵr", "Oxford University Press, 1995",
                                          "The great history of the rising, with the annals among its sources.", "Hanes mawr y gwrthryfel, gyda’r annales ymhlith ei ffynonellau.")]),
    "text-teilo": dict(items=[(P, "J. Gwenogvryn Evans and John Rhys (eds)", "The Text of the Book of Llan Dâv", "Oxford, 1893",
                               "The whole Book of Llandaf in print, with Breint Teilo.", "Holl Lyfr Llandaf mewn print, gyda Breint Teilo.")]),
    "text-third-triads": dict(items=[_MYV, _GJW, TRIADS]),
    "text-cattwg": dict(items=[_MYV, (P, "Taliesin Williams (ed.)", "Iolo Manuscripts", "Welsh Manuscripts Society, Llandovery, 1848",
                                       "A selection from Iolo’s collections, made by his son.", "Detholiad o gasgliadau Iolo, a wnaed gan ei fab."), _GJW]),
    "text-iolo-poems": dict(items=[(P, "Edward Williams (Iolo Morganwg)", "Poems, Lyric and Pastoral", "two volumes, London, 1794",
                                    "Iolo’s English poems, with his notes on the bards and the Gorsedd.", "Cerddi Saesneg Iolo, gyda’i nodiadau ar y beirdd a’r Orsedd."), _JENKINS, _GJW]),
}
