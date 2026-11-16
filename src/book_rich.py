"""Fuller pages for the old books of Wales: new headed sections, each with a source, added to the pages in src/oldbooks.py
(before a closing "Read more" section, if there is one). ADD[<book id>] = dict(en=[...], cy=[...]) in the rich-line format
("## heading", paragraphs with [[cite:key]]). EDITORIAL.md applies."""
from person_long_common import wp, src  # noqa: F401

CITES = {}
ADD = {}

CITES["bk-black-wiki"] = wp("Black Book of Carmarthen", "Black_Book_of_Carmarthen",
    "54 leaves of vellum, 170 by 125 mm, in eight gatherings, some leaves missing; the work of one scribe writing over a long time; announced in 2002 as scanned and online; in 2015 Professor Paul Russell and Myriah Williams, using ultraviolet light, found erased notes in the margins, drawings of a fish and two human faces, and a Welsh poem not known before; editions by J. Gwenogvryn Evans (1906) and A. O. H. Jarman, Llyfr Du Caerfyrddin (1982).",
    "54 o ddail memrwn, 170 wrth 125 mm, mewn wyth casgliad, rhai dail ar goll; gwaith un copïydd dros amser hir; cyhoeddwyd yn 2002 ei fod wedi’i sganio ac ar-lein; yn 2015 cafodd yr Athro Paul Russell a Myriah Williams, â golau uwchfioled, nodiadau wedi’u dileu ar yr ymylon, lluniau o bysgodyn a dau wyneb, a cherdd Gymraeg nad oedd neb yn ei hadnabod; argraffiadau gan J. Gwenogvryn Evans (1906) ac A. O. H. Jarman, Llyfr Du Caerfyrddin (1982).")
CITES["bk-aneirin-wiki"] = wp("Book of Aneirin", "Book_of_Aneirin",
    "38 pages, written in Wales around 1265, probably in a monastery, likely a copy of a lost 9th-century original, in Old and Middle Welsh; owned by Dafydd Nanmor in the 15th century; bought by Cardiff Free Library in 1896, now at the National Library of Wales, where it was restored and rebound; put online by the National Library in December 2013; Peis Dinogat, a lullaby that Ifor Williams thought was first written in the margin of the original; the Gorchanau of Adrefon and Maeldderw are given to Taliesin.",
    "38 tudalen, a ysgrifennwyd yng Nghymru tua 1265, mewn mynachlog yn ôl pob tebyg, copi o lyfr coll o’r 9fed ganrif mae’n debyg, mewn Hen Gymraeg a Chymraeg Canol; yn eiddo i Ddafydd Nanmor yn y 15fed ganrif; prynwyd gan Lyfrgell Rydd Caerdydd yn 1896, a heddiw yn Llyfrgell Genedlaethol Cymru, lle cafodd ei adfer a’i ailrwymo; rhoddwyd ar-lein gan y Llyfrgell Genedlaethol ym mis Rhagfyr 2013; Peis Dinogat, hwiangerdd y tybiai Ifor Williams iddi gael ei hysgrifennu gyntaf ar ymyl y llyfr gwreiddiol; rhoddir Gorchanau Adrefon a Maeldderw i Daliesin.")
CITES["bk-taliesin-wiki"] = wp("Book of Taliesin", "Book_of_Taliesin",
    "Peniarth MS 2, National Library of Wales, its first leaf lost; dated by Daniel Huws to the first quarter of the 14th century; named Llyfr Taliessin by Edward Lhuyd; of its poems, twelve, the Canu Taliesin, are accepted as the work of a historical Taliesin; among the others Kat Godeu, Armes Prydein Vawr of the 10th century, Preiddeu Annwfn and Marwnat Cunedda; J. Gwenogvryn Evans, Facsimile and Text of the Book of Taliesin (1910); Ifor Williams, The Poems of Taliesin (1968); colour images online at the National Library.",
    "Peniarth 2, Llyfrgell Genedlaethol Cymru, ei ddalen gyntaf ar goll; dyddiwyd gan Daniel Huws i chwarter cyntaf y 14eg ganrif; enwyd yn Llyfr Taliessin gan Edward Lhuyd; o’i gerddi, derbynnir deuddeg, Canu Taliesin, yn waith Taliesin hanesyddol; ymhlith y lleill Kat Godeu, Armes Prydein Vawr o’r 10fed ganrif, Preiddeu Annwfn a Marwnat Cunedda; J. Gwenogvryn Evans, Facsimile and Text of the Book of Taliesin (1910); Ifor Williams, The Poems of Taliesin (1968); delweddau lliw ar-lein yn y Llyfrgell Genedlaethol.")
CITES["bk-red-wiki"] = wp("Red Book of Hergest", "Red_Book_of_Hergest",
    "34 by 21 cm, 362 leaves, no original binding; Daniel Huws calls it “by far the heaviest of the medieval books in Welsh”; named from the colour of its leather binding and from Hergest Court, its home from the late 15th to the early 17th century; its poetry mainly the verse of the Poets of the Princes; kept by Jesus College on deposit at the Bodleian Library, with full-colour images on Digital Bodleian; J. Gwenogvryn Evans, The Poetry in the Red Book of Hergest (1911).",
    "34 wrth 21 cm, 362 o ddail, heb ei rwymiad gwreiddiol; geilw Daniel Huws ef y trymaf o bell ffordd o lyfrau canoloesol Cymraeg; cafodd ei enw o liw ei rwymiad lledr ac o Lys Hergest, ei gartref o ddiwedd y 15fed ganrif hyd ddechrau’r 17eg; ei farddoniaeth yn bennaf yn waith Beirdd y Tywysogion; cedwir gan Goleg Iesu ar adnau yn Llyfrgell Bodley, gyda delweddau lliw llawn ar Digital Bodleian; J. Gwenogvryn Evans, The Poetry in the Red Book of Hergest (1911).")
CITES["bk-white-wiki"] = wp("White Book of Rhydderch", "White_Book_of_Rhydderch",
    "Named for its white binding; divided in two in the Middle Ages, now Peniarth MSS 4 and 5: Peniarth 5, the first part, holds religious texts translated mostly from Latin and French, among them saints’ Lives and a tale of Charlemagne, and Peniarth 4 the tales now called the Mabinogion; Rhydderch ab Ieuan Llwyd lived about 1325–1400; copied by Richard Langford in 1573, before some text was lost, by Thomas Wiliems in 1596 (British Library, Add. MS 31055) and by John Jones of Gellilyfdy in 1607 (Peniarth 111).",
    "Wedi’i enwi am ei rwymiad gwyn; rhannwyd yn ddau yn yr Oesoedd Canol, Peniarth 4 a 5 heddiw: mae Peniarth 5, y rhan gyntaf, yn dal testunau crefyddol a gyfieithwyd yn bennaf o’r Lladin a’r Ffrangeg, gan gynnwys bucheddau saint a stori am Siarlymaen, a Pheniarth 4 y storïau a elwir heddiw’n Fabinogion; bu Rhydderch ab Ieuan Llwyd fyw tua 1325–1400; copïwyd gan Richard Langford yn 1573, cyn colli peth o’r testun, gan Thomas Wiliems yn 1596 (Llyfrgell Brydeinig, Add. MS 31055) a chan John Jones o Gellilyfdy yn 1607 (Peniarth 111).")
CITES["bk-hendregadredd-wiki"] = wp("Hendregadredd Manuscript", "Hendregadredd_Manuscript",
    "210 by 155 mm, 130 leaves of vellum, some missing; begun by one main scribe, with nearly forty hands working in two later stages into the mid-14th century; one poem probably in Dafydd ap Gwilym’s own hand; found in 1910 in a cupboard in a disused bedroom at Hendregadredd, near Porthmadog, with a note by Archdeacon Richard Newcombe (1779–1857): “I have long been in possession of this Welsh MS. but forget where or how I obtained it”; John Davies of Mallwyd copied parts of it in 1617, and his copy was used for the Myvyrian Archaiology; NLW MS 6680B, online in full colour.",
    "210 wrth 155 mm, 130 o ddail memrwn, rhai ar goll; dechreuwyd gan un prif gopïydd, a bu bron i ddeugain llaw yn gweithio arno mewn dau gyfnod diweddarach hyd ganol y 14eg ganrif; un gerdd yn llaw Dafydd ap Gwilym ei hun yn ôl pob tebyg; cafwyd yn 1910 mewn cwpwrdd mewn ystafell wely segur yn Hendregadredd, ger Porthmadog, gyda nodyn gan yr Archddiacon Richard Newcombe (1779–1857) yn dweud iddo fod yn berchen arno ers tro ond wedi anghofio ble a sut y’i cafodd; copïodd John Davies o Fallwyd rannau ohono yn 1617, a defnyddiwyd ei gopi ar gyfer y Myvyrian Archaiology; NLW MS 6680B, ar-lein mewn lliw llawn.")
CITES["bk-llandaf-wiki"] = wp("Book of Llandaff", "Book_of_Llandaff",
    "Oak boards, the lower probably the 12th-century original with traces of a thin silver layer; a gilt-bronze figure of Christ in Majesty, 17.1 by 11.4 cm, added in the mid-13th century, which Neil Stratford of the British Museum called “a unique survival of major English bronze-casting of the third quarter of the 13th century”, kept in its own box since 1981; rebound for Robert Davies of Gwysaney in 1696, the date set in brass nails on the upper board; Fraint Teilo in Middle Welsh with a Latin version beside it, its spelling older than the copy; The Text of the Book of Llan Dâv, ed. J. Rhys and J. G. Evans (Oxford, 1893); Wendy Davies, The Llandaff Charters (1980).",
    "Byrddau derw, yr isaf yn wreiddiol o’r 12fed ganrif yn ôl pob tebyg gydag olion haen denau o arian; delw efydd euraid o Grist mewn Mawrhydi, 17.1 wrth 11.4 cm, a ychwanegwyd yng nghanol y 13eg ganrif, a alwodd Neil Stratford o’r Amgueddfa Brydeinig yn enghraifft unigryw o gastio efydd mawr Seisnig ei chyfnod, mewn blwch ei hun ers 1981; ailrwymwyd i Robert Davies o Wysane yn 1696, a’r dyddiad mewn hoelion pres ar y bwrdd uchaf; Braint Teilo mewn Cymraeg Canol gyda fersiwn Lladin wrth ei ochr, ei orgraff yn hŷn na’r copi; The Text of the Book of Llan Dâv, gol. J. Rhys a J. G. Evans (Rhydychen, 1893); Wendy Davies, The Llandaff Charters (1980).")
CITES["bk-hb-wiki"] = wp("Historia Brittonum", "Historia_Brittonum",
    "At least five manuscripts: Chartres 98 (about 900), Vatican Reg. Lat. 1964 (11th century), Harley 3859 (about 1100), Corpus Christi 139 (1164) and Cotton Caligula A VIII (12th century); in chapter 56 Arthur is the dux bellorum, and his twelve battles are named: the mouth of the Glein, four on the Dubglas in Linnuis, the Bassas, the forest of Celidon, the fort of Guinnion, the City of the Legion, the Tribruit, Mount Agnet and Mount Badon, where 960 men fell in one charge; the Mirabilia list thirteen marvels of Britain with those of Anglesey and Ireland, among them the paw print of Cabal; the Lebor Bretnach is an Irish version.",
    "O leiaf bum llawysgrif: Chartres 98 (tua 900), Vatican Reg. Lat. 1964 (11eg ganrif), Harley 3859 (tua 1100), Corpus Christi 139 (1164) a Cotton Caligula A VIII (12fed ganrif); ym mhennod 56 Arthur yw’r dux bellorum, ac enwir ei ddeuddeg brwydr: aber y Glein, pedair ar y Dubglas yn Linnuis, y Bassas, coed Celidon, caer Guinnion, Dinas y Lleng, y Tribruit, Mynydd Agned a Mynydd Baddon, lle cwympodd 960 o wŷr mewn un rhuthr; mae’r Mirabilia yn rhestru tri rhyfeddod ar ddeg Prydain gyda rhai Môn ac Iwerddon, yn eu plith ôl pawen Cabal; fersiwn Gwyddeleg yw’r Lebor Bretnach.")
CITES["bk-annales-wiki"] = wp("Annales Cambriae", "Annales_Cambriae",
    "A text, Harley 3859, about 1100–1130; B, The National Archives E 164/1, probably written at Neath, to 1286; C, Cotton Domitian A. i, written at St Davids, to 1288; D and E in Exeter Cathedral Library MS 3514, written at the Cistercian abbey of Whitland in the later 13th century, D running to 1285 and E, the Cronica de Wallia, from 1190 to 1266; editions by John Williams ab Ithel (1860), Egerton Phillimore, with the Old Welsh genealogies, in Y Cymmrodor 9 (1888), and David Dumville, texts A–C in parallel (2002).",
    "Testun A, Harley 3859, tua 1100–1130; B, yr Archifau Cenedlaethol E 164/1, a ysgrifennwyd yng Nghastell-nedd yn ôl pob tebyg, hyd 1286; C, Cotton Domitian A. i, a ysgrifennwyd yn Nhyddewi, hyd 1288; D ac E yn Llyfrgell Eglwys Gadeiriol Caerwysg MS 3514, a ysgrifennwyd yn abaty Sistersaidd Hendy-gwyn yn niwedd y 13eg ganrif, D hyd 1285 ac E, y Cronica de Wallia, o 1190 hyd 1266; argraffiadau gan John Williams ab Ithel (1860), Egerton Phillimore, gyda’r achau Hen Gymraeg, yn Y Cymmrodor 9 (1888), a David Dumville, testunau A–C ochr yn ochr (2002).")
CITES["bk-chad-wiki"] = wp("St Chad Gospels", "St_Chad_Gospels",
    "Pages 30.8 by 23.5 cm; 236 pages survive, eight illuminated; Matthew, Mark and the early part of Luke; Peter Lord dates it to 730; the second volume probably lost in 1672 or 1673; trimmed in 1707, rebound by Roger Powell in 1962, on public display from 1982; three of the margin notes name lands within fifteen miles of Llandeilo Fawr; Gelhi bought it for his best horse; digitised from 2010 by Bill Endres, who returned in 2014 to capture the drypoint writing.",
    "Tudalennau 30.8 wrth 23.5 cm; erys 236 tudalen, wyth ohonynt wedi’u goliwio; Mathew, Marc a rhan gyntaf Luc; dyddia Peter Lord ef i 730; collwyd yr ail gyfrol yn 1672 neu 1673 yn ôl pob tebyg; tociwyd yn 1707, ailrwymwyd gan Roger Powell yn 1962, i’w weld gan y cyhoedd o 1982; mae tri o’r nodiadau ymyl yn enwi tiroedd o fewn pymtheng milltir i Landeilo Fawr; prynodd Gelhi ef am ei geffyl gorau; digideiddiwyd o 2010 gan Bill Endres, a ddychwelodd yn 2014 i ddal yr ysgrifen bigfain.")
CITES["bk-juvencus-wiki"] = wp("Juvencus Manuscript", "Juvencus_Manuscript",
    "Cambridge University Library MS Ff. 4.42, made somewhere in Wales by more than ten scribes about 900; one scribe had the Irish name Nuadu, and another hid the Welsh name Cemelliauc in Greek letters; the ‘Juvencus nine’, on the wonders of God’s creation, and the ‘Juvencus three’, a warrior’s lament, are the earliest surviving englynion; Ifor Williams, ‘Tri Englyn y Juvencus’ and ‘Naw Englyn y Juvencus’ (1933); a digital facsimile is online at Cambridge University Library.",
    "Llyfrgell Prifysgol Caergrawnt MS Ff. 4.42, a wnaed rywle yng Nghymru gan fwy na deg copïydd tua 900; roedd gan un copïydd yr enw Gwyddeleg Nuadu, a chuddiodd un arall yr enw Cymraeg Cemelliauc mewn llythrennau Groeg; y naw englyn, ar ryfeddodau creadigaeth Duw, a’r tri englyn, galar rhyfelwr, yw’r englynion cynharaf sydd wedi goroesi; Ifor Williams, ‘Tri Englyn y Juvencus’ a ‘Naw Englyn y Juvencus’ (1933); mae ffacsimili digidol ar-lein yn Llyfrgell Prifysgol Caergrawnt.")
CITES["bk-hywel-wiki"] = wp("Cyfraith Hywel", "Cyfraith_Hywel",
    "The prologue of the Book of Blegywryd tells of Hywel gathering six men from each commote at the White House on the Taf; Aneurin Owen’s Ancient laws and institutes of Wales (1841) first named the three families of the law; Carmarthenshire County Council set up the Hywel Dda Centre at Whitland, with an interpretative centre and garden; a wife who found her husband with another woman received six score pence the first time and a pound the second, and the third time could divorce him; after seven years of marriage she was entitled to half the common property; the last recorded case under Welsh law, about land in Carmarthenshire, was in 1540.",
    "Mae rhaglith Llyfr Blegywryd yn sôn am Hywel yn galw chwe gŵr o bob cwmwd i’r Tŷ Gwyn ar Daf; Ancient laws and institutes of Wales Aneurin Owen (1841) a enwodd dri theulu’r gyfraith gyntaf; sefydlodd Cyngor Sir Caerfyrddin Ganolfan Hywel Dda yn Hendy-gwyn, gyda chanolfan ddehongli a gardd; câi gwraig a ddaliai ei gŵr gyda menyw arall chwe ugain ceiniog y tro cyntaf a phunt yr ail, a’r trydydd tro gallai ysgaru; wedi saith mlynedd o briodas roedd ganddi hawl i hanner yr eiddo cyffredin; bu’r achos olaf a gofnodwyd dan gyfraith Cymru, am dir yn Sir Gaerfyrddin, yn 1540.")

# ---------- batch 1: the oldest and greatest books ----------
ADD["black"] = dict(en=[
    "## A small book, seen anew",
    "The Black Book has 54 leaves of vellum, only 17 cm by 12.5 cm. In 2002 it was scanned and put online for anyone to read, and in 2015 Professor Paul Russell and Myriah Williams studied it under ultraviolet light. They found notes that had been rubbed out of its margins, drawings of a fish and two human faces, and a Welsh poem no one had known before.[[cite:bk-black-wiki]]",
    "## In print",
    "John Gwenogvryn Evans printed the whole book, line for line, in 1906, and A. O. H. Jarman published his edition, Llyfr Du Caerfyrddin, at Cardiff in 1982.[[cite:bk-black-wiki]]",
], cy=[
    "## Llyfr bach, a welwyd o’r newydd",
    "Mae gan y Llyfr Du 54 o ddail memrwn, dim ond 17 cm wrth 12.5 cm. Yn 2002 cafodd ei sganio a’i roi ar-lein i bawb ei ddarllen, ac yn 2015 astudiodd yr Athro Paul Russell a Myriah Williams ef dan olau uwchfioled. Cawsant nodiadau a ddilëwyd o’r ymylon, lluniau o bysgodyn a dau wyneb, a cherdd Gymraeg nad oedd neb yn ei hadnabod o’r blaen.[[cite:bk-black-wiki]]",
    "## Mewn print",
    "Argraffodd John Gwenogvryn Evans y llyfr cyfan, llinell am linell, yn 1906, a chyhoeddodd A. O. H. Jarman ei argraffiad, Llyfr Du Caerfyrddin, yng Nghaerdydd yn 1982.[[cite:bk-black-wiki]]",
])

ADD["aneirin"] = dict(en=[
    "## Taliesin in the Book of Aneirin",
    "Two of the Gorchanau, Gorchan Adrefon and Gorchan Maeldderw, are given in the book to Taliesin, so the two great poets of the Old North meet in its pages. Ifor Williams thought that Pais Dinogad was first written in the margin of the older book from which it was copied.[[cite:bk-aneirin-wiki]]",
    "## Online for the world",
    "After it came to Aberystwyth the book was restored and rebound, and in December 2013 the National Library put every page online.[[cite:bk-aneirin-wiki]]",
], cy=[
    "## Taliesin yn Llyfr Aneirin",
    "Rhoddir dau o’r Gorchanau, Gorchan Adrefon a Gorchan Maeldderw, i Daliesin yn y llyfr, felly mae dau fardd mawr yr Hen Ogledd yn cwrdd yn ei dudalennau. Tybiai Ifor Williams i Bais Dinogad gael ei hysgrifennu gyntaf ar ymyl y llyfr hŷn y copïwyd ef ohono.[[cite:bk-aneirin-wiki]]",
    "## Ar-lein i’r byd",
    "Wedi iddo ddod i Aberystwyth cafodd y llyfr ei adfer a’i ailrwymo, ac ym mis Rhagfyr 2013 rhoddodd y Llyfrgell Genedlaethol bob tudalen ar-lein.[[cite:bk-aneirin-wiki]]",
])

ADD["taliesin"] = dict(en=[
    "## The twelve songs of Taliesin",
    "Of all the poems in the book, twelve, the Canu Taliesin, are accepted as the work of the historical Taliesin. Among the others are Marwnad Cunedda, the elegy for Cunedda, and Armes Prydein Fawr, a prophecy of the tenth century.[[cite:bk-taliesin-wiki]]",
    "## Read it today",
    "J. Gwenogvryn Evans printed a facsimile and text of the book in 1910, Ifor Williams’s The Poems of Taliesin followed in 1968, and the National Library of Wales shows its pages in colour online.[[cite:bk-taliesin-wiki]]",
], cy=[
    "## Deuddeg cân Taliesin",
    "O’r holl gerddi yn y llyfr, derbynnir deuddeg, Canu Taliesin, yn waith y Taliesin hanesyddol. Ymhlith y lleill mae Marwnad Cunedda ac Armes Prydein Fawr, proffwydoliaeth o’r ddegfed ganrif.[[cite:bk-taliesin-wiki]]",
    "## Ei ddarllen heddiw",
    "Argraffodd J. Gwenogvryn Evans ffacsimili a thestun o’r llyfr yn 1910, dilynodd The Poems of Taliesin Ifor Williams yn 1968, ac mae Llyfrgell Genedlaethol Cymru yn dangos ei dudalennau mewn lliw ar-lein.[[cite:bk-taliesin-wiki]]",
])

ADD["red"] = dict(en=[
    "## Hergest Court",
    "The book takes its name from the colour of its leather binding and from Hergest Court, its home from the late 1400s to the early 1600s. No original binding survives today.[[cite:bk-red-wiki]]",
    "## Every page in colour",
    "The scholar Daniel Huws called it ‘by far the heaviest of the medieval books in Welsh’. J. Gwenogvryn Evans printed The Poetry in the Red Book of Hergest in 1911, and now every page can be seen in full colour on Digital Bodleian.[[cite:bk-red-wiki]]",
], cy=[
    "## Llys Hergest",
    "Cafodd y llyfr ei enw o liw ei rwymiad lledr ac o Lys Hergest, ei gartref o ddiwedd y 1400au hyd ddechrau’r 1600au. Nid oes dim o’r rhwymiad gwreiddiol wedi goroesi heddiw.[[cite:bk-red-wiki]]",
    "## Pob tudalen mewn lliw",
    "Galwodd yr ysgolhaig Daniel Huws ef y trymaf o bell ffordd o lyfrau canoloesol Cymraeg. Argraffodd J. Gwenogvryn Evans The Poetry in the Red Book of Hergest yn 1911, a heddiw gellir gweld pob tudalen mewn lliw llawn ar Digital Bodleian.[[cite:bk-red-wiki]]",
])

ADD["white"] = dict(en=[
    "## Two books in one",
    "The book takes its name from its white binding. It was divided in two in the Middle Ages: Peniarth 5, once the first part, holds religious writing translated mostly from Latin and French, among it saints’ Lives and a tale of Charlemagne, and Peniarth 4 holds the tales. Rhydderch himself lived until about 1400.[[cite:bk-white-wiki]]",
    "## The copies",
    "Before some of its text was lost, Richard Langford copied it in 1573. Thomas Wiliems made a copy in 1596, now in the British Library, and John Jones of Gellilyfdy made another in 1607, now Peniarth 111.[[cite:bk-white-wiki]]",
], cy=[
    "## Dau lyfr yn un",
    "Cafodd y llyfr ei enw o’i rwymiad gwyn. Fe’i rhannwyd yn ddau yn yr Oesoedd Canol: mae Peniarth 5, y rhan gyntaf unwaith, yn dal ysgrifau crefyddol a gyfieithwyd yn bennaf o’r Lladin a’r Ffrangeg, yn eu plith bucheddau saint a stori am Siarlymaen, a Pheniarth 4 yn dal y storïau. Bu Rhydderch ei hun fyw hyd tua 1400.[[cite:bk-white-wiki]]",
    "## Y copïau",
    "Cyn colli peth o’i destun, copïodd Richard Langford ef yn 1573. Gwnaeth Thomas Wiliems gopi yn 1596, sydd yn y Llyfrgell Brydeinig heddiw, a gwnaeth John Jones o Gellilyfdy un arall yn 1607, sef Peniarth 111.[[cite:bk-white-wiki]]",
])

ADD["hendregadredd"] = dict(en=[
    "## Found in a bedroom cupboard",
    "In 1910 the book was found in a cupboard in a disused bedroom at Hendregadredd. Inside was a note by Archdeacon Richard Newcombe: ‘I have long been in possession of this Welsh MS. but forget where or how I obtained it.’[[cite:bk-hendregadredd-wiki]]",
    "## A copy that kept its poems alive",
    "In 1617 John Davies of Mallwyd copied parts of it, and his copy was used for the Myvyrian Archaiology while the book itself was lost. It has 130 leaves of vellum, 21 cm by 15.5 cm, and every page can now be seen in colour online.[[cite:bk-hendregadredd-wiki]]",
], cy=[
    "## Wedi’i gael mewn cwpwrdd llofft",
    "Yn 1910 cafwyd y llyfr mewn cwpwrdd mewn ystafell wely segur yn Hendregadredd. Ynddo roedd nodyn gan yr Archddiacon Richard Newcombe yn dweud iddo fod yn berchen ar y llawysgrif Gymraeg ers tro, ond iddo anghofio ble a sut y’i cafodd.[[cite:bk-hendregadredd-wiki]]",
    "## Copi a gadwodd ei gerddi’n fyw",
    "Yn 1617 copïodd John Davies o Fallwyd rannau ohono, a defnyddiwyd ei gopi ar gyfer y Myvyrian Archaiology tra oedd y llyfr ei hun ar goll. Mae ganddo 130 o ddail memrwn, 21 cm wrth 15.5 cm, a gellir gweld pob tudalen mewn lliw ar-lein heddiw.[[cite:bk-hendregadredd-wiki]]",
])

ADD["llandaf"] = dict(en=[
    "## Christ in Majesty",
    "A gilt-bronze figure of Christ in Majesty, 17.1 cm tall, was set on its cover in the mid-1200s. Neil Stratford of the British Museum called it ‘a unique survival of major English bronze-casting’ of its age, and since 1981 it has been kept in a box of its own. Robert Davies of Gwysaney had the book rebound in 1696, and the date is set in brass nails on its upper board.[[cite:bk-llandaf-wiki]]",
    "## Braint Teilo and the scholars",
    "Braint Teilo, the Privilege of Teilo, is written in Middle Welsh with a Latin version beside it, and its spelling shows it is older than the copy. John Rhys and J. Gwenogvryn Evans printed The Text of the Book of Llan Dâv in 1893, and Wendy Davies studied its charters in The Llandaff Charters in 1980.[[cite:bk-llandaf-wiki]]",
], cy=[
    "## Crist mewn Mawrhydi",
    "Gosodwyd delw efydd euraid o Grist mewn Mawrhydi, 17.1 cm o uchder, ar ei glawr yng nghanol y 1200au. Galwodd Neil Stratford o’r Amgueddfa Brydeinig hi’n enghraifft unigryw o gastio efydd mawr Seisnig ei chyfnod, ac ers 1981 fe’i cedwir mewn blwch ei hun. Ailrwymwyd y llyfr i Robert Davies o Wysane yn 1696, a gosodwyd y dyddiad mewn hoelion pres ar ei fwrdd uchaf.[[cite:bk-llandaf-wiki]]",
    "## Braint Teilo a’r ysgolheigion",
    "Mae Braint Teilo wedi’i ysgrifennu mewn Cymraeg Canol gyda fersiwn Lladin wrth ei ochr, ac mae ei orgraff yn dangos ei fod yn hŷn na’r copi. Argraffodd John Rhys a J. Gwenogvryn Evans The Text of the Book of Llan Dâv yn 1893, ac astudiodd Wendy Davies ei siartrau yn The Llandaff Charters yn 1980.[[cite:bk-llandaf-wiki]]",
])

ADD["historia"] = dict(en=[
    "## The twelve battles of Arthur",
    "In chapter 56 Arthur is the dux bellorum, the leader in battle, and his twelve battles are named: at the mouth of the Glein, four on the Dubglas in Linnuis, on the Bassas, in the forest of Celidon, at the fort of Guinnion, at the City of the Legion, on the Tribruit, on Mount Agned, and at Mount Badon, where 960 men fell in one charge.[[cite:bk-hb-wiki]]",
    "## The wonders of Britain",
    "With the History travel the Mirabilia, the Wonders of Britain, thirteen marvels of the island and more of Anglesey and Ireland; one is the print of the paw of Arthur’s hound Cabal on a stone in Buellt. At least five old manuscripts keep the History, and it was also put into Irish as the Lebor Bretnach.[[cite:bk-hb-wiki]]",
], cy=[
    "## Deuddeg brwydr Arthur",
    "Ym mhennod 56 Arthur yw’r dux bellorum, yr arweinydd mewn brwydr, ac enwir ei ddeuddeg brwydr: yn aber y Glein, pedair ar y Dubglas yn Linnuis, ar y Bassas, yng nghoed Celidon, yng nghaer Guinnion, yn Ninas y Lleng, ar y Tribruit, ar Fynydd Agned, ac ar Fynydd Baddon, lle cwympodd 960 o wŷr mewn un rhuthr.[[cite:bk-hb-wiki]]",
    "## Rhyfeddodau Prydain",
    "Gyda’r Hanes daw’r Mirabilia, Rhyfeddodau Prydain, tri rhyfeddod ar ddeg yr ynys a rhagor o Fôn ac Iwerddon; un yw ôl pawen Cabal, ci Arthur, ar garreg ym Muellt. Mae o leiaf bum hen lawysgrif yn cadw’r Hanes, a chafodd ei roi yn Wyddeleg hefyd fel y Lebor Bretnach.[[cite:bk-hb-wiki]]",
])

ADD["annales"] = dict(en=[
    "## The Whitland chronicles",
    "Two more chronicles of the same family, the D and E texts, were written at the Cistercian abbey of Whitland in the later 1200s and are kept today in Exeter Cathedral Library. One runs to 1285, and the other, the Cronica de Wallia, covers the years 1190 to 1266.[[cite:bk-annales-wiki]]",
    "## In print",
    "John Williams ab Ithel printed the annals in 1860, Egerton Phillimore published the A text with the Old Welsh genealogies in Y Cymmrodor in 1888, and David Dumville set the A, B and C texts side by side in 2002.[[cite:bk-annales-wiki]]",
], cy=[
    "## Croniclau Hendy-gwyn",
    "Ysgrifennwyd dau gronicl arall o’r un teulu, testunau D ac E, yn abaty Sistersaidd Hendy-gwyn yn niwedd y 1200au, ac fe’u cedwir heddiw yn Llyfrgell Eglwys Gadeiriol Caerwysg. Mae un yn rhedeg hyd 1285, a’r llall, y Cronica de Wallia, yn cwmpasu’r blynyddoedd 1190 i 1266.[[cite:bk-annales-wiki]]",
    "## Mewn print",
    "Argraffodd John Williams ab Ithel yr anodau yn 1860, cyhoeddodd Egerton Phillimore destun A gyda’r achau Hen Gymraeg yn Y Cymmrodor yn 1888, a gosododd David Dumville destunau A, B ac C ochr yn ochr yn 2002.[[cite:bk-annales-wiki]]",
])

ADD["llandeilo"] = dict(en=[
    "## A great book of the gospels",
    "Its pages are 30.8 cm by 23.5 cm, and it holds Matthew, Mark and the first part of Luke. The art historian Peter Lord dates it to about 730, and three of the notes in its margins name lands within fifteen miles of Llandeilo Fawr.[[cite:bk-chad-wiki]]",
    "## Writing scratched in the vellum",
    "Roger Powell rebound the book in 1962, and it has been on show to the public since 1982. In 2010 Bill Endres began to photograph every page, and in 2014 he came back to capture the faint writing scratched into the vellum with a dry point.[[cite:bk-chad-wiki]]",
], cy=[
    "## Llyfr mawr yr efengylau",
    "Mae ei dudalennau’n 30.8 cm wrth 23.5 cm, ac mae’n dal Mathew, Marc a rhan gyntaf Luc. Dyddia’r hanesydd celf Peter Lord ef i tua 730, ac mae tri o’r nodiadau ar ei ymylon yn enwi tiroedd o fewn pymtheng milltir i Landeilo Fawr.[[cite:bk-chad-wiki]]",
    "## Ysgrifen wedi’i chrafu yn y memrwn",
    "Ailrwymodd Roger Powell y llyfr yn 1962, ac mae i’w weld gan y cyhoedd ers 1982. Yn 2010 dechreuodd Bill Endres dynnu llun o bob tudalen, ac yn 2014 daeth yn ôl i ddal yr ysgrifen wan a grafwyd yn y memrwn â phin sych.[[cite:bk-chad-wiki]]",
])

ADD["juvencus"] = dict(en=[
    "## The scribes",
    "More than ten scribes worked on the book in Wales about the year 900. One had the Irish name Nuadu, and another hid his Welsh name, Cemelliauc, in Greek letters.[[cite:bk-juvencus-wiki]]",
    "## Ifor Williams and the englynion",
    "Ifor Williams published the two poems in 1933 as ‘Tri Englyn y Juvencus’ and ‘Naw Englyn y Juvencus’, the three englynion and the nine. The whole book can now be seen online at Cambridge University Library.[[cite:bk-juvencus-wiki]]",
], cy=[
    "## Y copïwyr",
    "Bu mwy na deg copïydd yn gweithio ar y llyfr yng Nghymru tua’r flwyddyn 900. Roedd gan un yr enw Gwyddeleg Nuadu, a chuddiodd un arall ei enw Cymraeg, Cemelliauc, mewn llythrennau Groeg.[[cite:bk-juvencus-wiki]]",
    "## Ifor Williams a’r englynion",
    "Cyhoeddodd Ifor Williams y ddwy gerdd yn 1933 fel ‘Tri Englyn y Juvencus’ a ‘Naw Englyn y Juvencus’. Gellir gweld y llyfr cyfan ar-lein heddiw yn Llyfrgell Prifysgol Caergrawnt.[[cite:bk-juvencus-wiki]]",
])

ADD["laws"] = dict(en=[
    "## The law of the wife",
    "The law of Hywel looked after women. A wife who found her husband with another woman was paid six score pence the first time and a pound the second, and the third time she could divorce him. After seven years of marriage she had a right to half of all they owned together.[[cite:bk-hywel-wiki]]",
    "## Aneurin Owen and Whitland",
    "Aneurin Owen printed the laws in 1841 as Ancient Laws and Institutes of Wales, and he was the first to name their three families. At Whitland the Hywel Dda Centre and its garden remember the gathering at the White House on the Taf, and the last case recorded under the law of Wales, about land in Carmarthenshire, was heard in 1540.[[cite:bk-hywel-wiki]]",
], cy=[
    "## Cyfraith y wraig",
    "Roedd cyfraith Hywel yn gofalu am fenywod. Câi gwraig a ddaliai ei gŵr gyda menyw arall chwe ugain ceiniog y tro cyntaf a phunt yr ail, a’r trydydd tro gallai ei ysgaru. Wedi saith mlynedd o briodas roedd ganddi hawl i hanner popeth a oedd ganddynt gyda’i gilydd.[[cite:bk-hywel-wiki]]",
    "## Aneurin Owen a Hendy-gwyn",
    "Argraffodd Aneurin Owen y cyfreithiau yn 1841 fel Ancient Laws and Institutes of Wales, a fe oedd y cyntaf i enwi eu tri theulu. Yn Hendy-gwyn mae Canolfan Hywel Dda a’i gardd yn cofio’r cynulliad yn y Tŷ Gwyn ar Daf, a chlywyd yr achos olaf a gofnodwyd dan gyfraith Cymru, am dir yn Sir Gaerfyrddin, yn 1540.[[cite:bk-hywel-wiki]]",
])

# ---------- batch 2: chronicles, collections and the printed books ----------
CITES["bk-brut-tyw-wiki"] = wp("Brut y Tywysogion", "Brut_y_Tywysogion",
    "The Peniarth version begins in 682 with the death of Cadwaladr and ends in 1332; in 768 Elfodd, bishop of Bangor, brought the Easter of the Welsh church into line with Rome; the early entries are brief, recording deaths, eclipses, plagues and earthquakes, the later ones much fuller; its focus is the rulers of Gwynedd, Powys and Deheubarth, with news of England, Ireland, Scotland, Brittany and sometimes France; the annals may have been kept at Llanbadarn Fawr in the 11th century, and the original Latin is thought to have been written at Strata Florida.",
    "Mae fersiwn Peniarth yn dechrau yn 682 â marwolaeth Cadwaladr ac yn gorffen yn 1332; yn 768 daeth Elfodd, esgob Bangor, â Phasg eglwys Cymru i gytuno â Rhufain; mae’r cofnodion cynnar yn fyr, gan gofnodi marwolaethau, diffygion, pla a daeargrynfeydd, a’r rhai diweddarach yn llawer llawnach; mae’n canolbwyntio ar reolwyr Gwynedd, Powys a Deheubarth, gyda newyddion o Loegr, Iwerddon, yr Alban, Llydaw ac weithiau Ffrainc; efallai i’r anodau gael eu cadw yn Llanbadarn Fawr yn yr 11eg ganrif, a chredir i’r Lladin gwreiddiol gael ei ysgrifennu yn Ystrad Fflur.")
CITES["bk-brut-bren-wiki"] = wp("Brut y Brenhinedd", "Brut_y_Brenhinedd",
    "About 60 versions survive, the earliest of the mid-13th century; Brynley F. Roberts, after J. J. Parry, sorts them into six classes: Dingestow, Peniarth 44, Llanstephan 1, Peniarth 21, Cotton Cleopatra B. v and Brut Tysilio; Peniarth 44, of the mid-13th century, is the first to include Lludd and Llefelys; Brut Dingestow (NLW MS 5266), of the later 13th century, may come from Gwynedd; printed in the Myvyrian Archaiology (1801–1807) and put into English by Peter Roberts in 1811; Henry Lewis edited Brut Dingestow in 1942.",
    "Erys tua 60 fersiwn, y cynharaf o ganol y 13eg ganrif; mae Brynley F. Roberts, ar ôl J. J. Parry, yn eu rhannu’n chwe dosbarth: Dingestow, Peniarth 44, Llanstephan 1, Peniarth 21, Cotton Cleopatra B. v a Brut Tysilio; Peniarth 44, o ganol y 13eg ganrif, yw’r cyntaf i gynnwys Lludd a Llefelys; efallai fod Brut Dingestow (NLW MS 5266), o ddiwedd y 13eg ganrif, yn dod o Wynedd; argraffwyd yn y Myvyrian Archaiology (1801–1807) a’i roi yn Saesneg gan Peter Roberts yn 1811; golygodd Henry Lewis Brut Dingestow yn 1942.")
CITES["bk-gutun-dwb"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "Gutun Owain, or Gruffudd ap Huw ab Owain (fl. c. 1460 – c. 1498), poet, transcriber of manuscripts, and genealogist",
    "Thomas Roberts, Dictionary of Welsh Biography (1959), National Library of Wales", "Thomas Roberts, Y Bywgraffiadur Cymreig (1959), Llyfrgell Genedlaethol Cymru",
    "A gentleman of Dudleston in the lordship of Oswestry, a bardic disciple of Dafydd ab Edmwnd who became a pencerdd; his eight manuscripts, none older than 1470, hold Bruts, saints’ lives and pedigrees, bardic grammars, religious prose, medicine, astronomy, proverbs and calendars; his is the earliest known copy of the Welsh Book of Heraldry, and his grammar of the bardic rules shaped the treatises of the 16th century; he stayed at Basingwerk and wrote much of the Black Book of Basingwerk; one of the main sources of the commission that traced the Welsh descent of Henry VII; poems to Dafydd ab Ieuan, abbot of Valle Crucis, and eleven elegies of 1476–1498.",
    "Bonheddwr o Dudleston yn arglwyddiaeth Croesoswallt, disgybl barddol i Ddafydd ab Edmwnd a ddaeth yn bencerdd; mae ei wyth llawysgrif, dim un yn hŷn na 1470, yn dal Brutiau, bucheddau saint ac achau, gramadegau’r beirdd, rhyddiaith grefyddol, meddygaeth, seryddiaeth, diarhebion a chalendrau; ef biau’r copi cynharaf y gwyddys amdano o Lyfr Arfau Cymraeg, a’i ramadeg o reolau’r beirdd a luniodd draethodau’r 16eg ganrif; arhosodd yn Ninas Basing ac ysgrifennodd lawer o Lyfr Du Basing; un o brif ffynonellau’r comisiwn a olrheiniodd dras Gymreig Harri VII; cerddi i Ddafydd ab Ieuan, abad Glyn y Groes, ac un ar ddeg o farwnadau 1476–1498.",
    url="https://biography.wales/article/s-GUTU-OWA-1450")
CITES["bk-peniarth-wiki"] = wp("Peniarth Manuscripts", "Peniarth_Manuscripts",
    "Gathered by Robert Vaughan of Hengwrt (about 1592–1667); inherited in 1859 by W. W. E. Wynne and kept at Peniarth Mansion, Llanegryn; it holds the Hengwrt Chaucer and two Latin copies of Geoffrey of Monmouth’s Historia Regum Britanniae; parts of the Four Branches survive in texts of about 1225–75; Sir John Williams gave the collection to the National Library on condition that the Library be at Aberystwyth.",
    "Casglwyd gan Robert Vaughan o’r Hengwrt (tua 1592–1667); etifeddwyd yn 1859 gan W. W. E. Wynne a’u cadw ym Mhlas Peniarth, Llanegryn; mae’n cynnwys Chaucer Hengwrt a dau gopi Lladin o Historia Regum Britanniae Sieffre o Fynwy; erys rhannau o’r Pedair Cainc mewn testunau tua 1225–75; rhoddodd Syr John Williams y casgliad i’r Llyfrgell Genedlaethol ar yr amod mai yn Aberystwyth y byddai’r Llyfrgell.")
CITES["bk-hengwrt-wiki"] = wp("Hengwrt Chaucer", "Hengwrt_Chaucer",
    "NLW MS Peniarth 392D, of the early 15th century, 250 folios of about 29 by 20.5 cm, decorated in blue, gold and pink; Linne Mooney identified its scribe as Adam Pinkhurst, a scrivener of London; owned by Fouke Dutton of Chester (died 1558) and Andrew Brereton (by 1625) before Robert Vaughan; came to the National Library in 1909; part of the Peniarth Manuscripts, which are on UNESCO’s UK Memory of the World Register.",
    "NLW MS Peniarth 392D, o ddechrau’r 15fed ganrif, 250 o ddail tua 29 wrth 20.5 cm, wedi’u haddurno mewn glas, aur a phinc; nododd Linne Mooney mai Adam Pinkhurst, ysgrifwr o Lundain, oedd ei gopïydd; yn eiddo i Fouke Dutton o Gaer (bu farw 1558) ac Andrew Brereton (erbyn 1625) cyn Robert Vaughan; daeth i’r Llyfrgell Genedlaethol yn 1909; rhan o Lawysgrifau Peniarth, sydd ar Gofrestr Cof y Byd UNESCO y Deyrnas Unedig.")
CITES["bk-yny-nlw"] = src("National Library of Wales", "Llyfrgell Genedlaethol Cymru",
    "The earliest Welsh printed book", "National Library of Wales, Digital Gallery", "Llyfrgell Genedlaethol Cymru, yr Oriel Ddigidol",
    "Named from its first words; the author is not named in the book, but Bishop Richard Davies’s preface to the New Testament of 1567 names Sir John Prise; printed by Edward Whitchurch, known by his device; a small quarto of seventeen leaves; the calendar gives monthly farming directions and rules for finding Easter; the Tree of Vices takes up much of it; a careful reproduction was published by Principal J. H. Davies in 1902; the only known copy is at the National Library.",
    "Wedi’i enwi o’i eiriau cyntaf; nid enwir yr awdur yn y llyfr, ond mae rhagair yr Esgob Richard Davies i Destament Newydd 1567 yn enwi Syr Siôn Prys; argraffwyd gan Edward Whitchurch, a adwaenir wrth ei nod; cwarto bach o ddwy ddalen ar bymtheg; mae’r calendr yn rhoi cyfarwyddiadau ffermio fesul mis a rheolau i ganfod y Pasg; mae Pren y Pechodau’n llenwi llawer ohono; cyhoeddodd y Prifathro J. H. Davies atgynhyrchiad gofalus yn 1902; mae’r unig gopi y gwyddys amdano yn y Llyfrgell Genedlaethol.",
    url="https://www.library.wales/discover/digital-gallery/printed-material/yny-lhyvyr-hwnn/the-earliest-welsh-printed-book")
CITES["bk-prise-wiki"] = wp("John Prise", "John_Prise",
    "Sir John Prise, Syr Siôn ap Rhys (about 1501–1555), born at Brecon; knighted on 22 February 1547; MP for Breconshire in 1547; secretary of the Council in the Marches from 1551; a collector of manuscripts; his Historiae Britannicae Defensio, written about 1553 and published by his son Richard in 1573, defended the history of Brutus and of King Arthur against Polydore Vergil; his Description of Cambria, enlarged by Humphrey Lhuyd, was printed in David Powel’s Historie of Cambria in 1584.",
    "Syr Siôn Prys, Syr Siôn ap Rhys (tua 1501–1555), a anwyd yn Aberhonddu; urddwyd yn farchog ar 22 Chwefror 1547; aelod seneddol Sir Frycheiniog yn 1547; ysgrifennydd Cyngor y Gororau o 1551; casglwr llawysgrifau; amddiffynnodd ei Historiae Britannicae Defensio, a ysgrifennwyd tua 1553 ac a gyhoeddwyd gan ei fab Richard yn 1573, hanes Brutus a’r Brenin Arthur yn erbyn Polydore Vergil; argraffwyd ei Ddisgrifiad o Gymru, wedi’i ehangu gan Humphrey Llwyd, yn Historie of Cambria David Powel yn 1584.")
CITES["bk-welshbible-wiki"] = wp("Bible translations into Welsh", "Bible_translations_into_Welsh",
    "Salesbury’s Kynniver llith a ban of 1551 was the first large portion of Scripture in Welsh; the Prayer Book and Psalms appeared on 6 May 1567 and the New Testament on 7 October 1567, published by Humphrey Toy and printed in London by Henry Denham; Morgan’s Y Beibl cyssegr-lan of 1588, a scanned copy of which is online at the National Library; the 1620 revision by Richard Parry and John Davies, closer to the King James Version, the standard Welsh Bible until the late 20th century; Y Beibl Bach, 1630, for the home; Y Beibl Cymraeg Newydd, 1988, revised in 2004; beibl.net online from 2002 and in print from 2015.",
    "Kynniver llith a ban Salesbury yn 1551 oedd y gyfran fawr gyntaf o’r Ysgrythur yn Gymraeg; ymddangosodd y Llyfr Gweddi a’r Salmau ar 6 Mai 1567 a’r Testament Newydd ar 7 Hydref 1567, a gyhoeddwyd gan Humphrey Toy ac a argraffwyd yn Llundain gan Henry Denham; Y Beibl cyssegr-lan Morgan yn 1588, y mae copi wedi’i sganio ohono ar-lein yn y Llyfrgell Genedlaethol; diwygiad 1620 gan Richard Parry a John Davies, yn nes at Fersiwn y Brenin Iago, Beibl safonol Cymru hyd ddiwedd yr 20fed ganrif; Y Beibl Bach, 1630, i’r cartref; Y Beibl Cymraeg Newydd, 1988, a ddiwygiwyd yn 2004; beibl.net ar-lein o 2002 ac mewn print o 2015.")
CITES["bk-wynne-wiki"] = wp("Ellis Wynne", "Ellis_Wynne",
    "Born 7 March 1671 at Lasynys Fawr near Harlech, died 13 July 1734; entered Jesus College, Oxford, on 1 March 1692; ordained priest in December 1704, he held the livings of Llandanwg, Llanbedr and Llanfair; his Welsh translation of Jeremy Taylor’s Holy Living appeared in London in 1701; Gweledigaetheu y Bardd Cwsc, first published in London in 1703, adapts L’Estrange’s English version of Quevedo’s Sueños; at least 32 editions by 1932 and at least three English translations; buried under the altar at Llanfair.",
    "Ganwyd 7 Mawrth 1671 yn Lasynys Fawr ger Harlech, bu farw 13 Gorffennaf 1734; aeth i Goleg Iesu, Rhydychen, ar 1 Mawrth 1692; ordeiniwyd yn offeiriad ym mis Rhagfyr 1704, a bu’n dal bywiolaethau Llandanwg, Llanbedr a Llanfair; ymddangosodd ei gyfieithiad Cymraeg o Holy Living Jeremy Taylor yn Llundain yn 1701; mae Gweledigaetheu y Bardd Cwsc, a gyhoeddwyd gyntaf yn Llundain yn 1703, yn addasu fersiwn Saesneg L’Estrange o Sueños Quevedo; o leiaf 32 argraffiad erbyn 1932 ac o leiaf dri chyfieithiad Saesneg; claddwyd dan yr allor yn Llanfair.")
CITES["bk-theophilus-wiki"] = wp("Theophilus Evans", "Theophilus_Evans",
    "Born in February 1693, christened at Llandygwydd, the fifth son of Charles Evans of Pen-y-wenallt near Newcastle Emlyn; died 11 September 1767; ordained deacon in 1718 and priest in 1719; rector of Llangammarch from 1738 and at St David’s, Llanfaes, Brecon, from 1739; Llwybr hyffordd y plentyn bach (perhaps 1715), Drych y Prif Oesoedd (1716; revised 1740) and Pwyll y Pader (1739); his grandson, the historian Theophilus Jones, inherited his books and papers.",
    "Ganwyd ym mis Chwefror 1693, bedyddiwyd yn Llandygwydd, pumed mab Charles Evans o Ben-y-wenallt ger Castellnewydd Emlyn; bu farw 11 Medi 1767; ordeiniwyd yn ddiacon yn 1718 ac yn offeiriad yn 1719; rheithor Llangamarch o 1738 ac yn Eglwys Dewi Sant, Llan-faes, Aberhonddu, o 1739; Llwybr hyffordd y plentyn bach (1715 efallai), Drych y Prif Oesoedd (1716; diwygiwyd 1740) a Pwyll y Pader (1739); etifeddodd ei ŵyr, yr hanesydd Theophilus Jones, ei lyfrau a’i bapurau.")
CITES["bk-myvyrian-wiki"] = wp("Myvyrian Archaiology of Wales", "Myvyrian_Archaiology_of_Wales",
    "Published in three volumes by the Gwyneddigion Society, I and II in 1801 and III in 1807: volume I set out to gather all Welsh poetry before 1370, apart from Dafydd ap Gwilym, already in print; volume II the Triads, the chronicles and other historical prose; volume III teaching, the laws and music; reprinted in one volume by Thomas Gee at Denbigh in 1870, with an English index; until J. Gwenogvryn Evans’s editions it was the source text for many translators of medieval Welsh.",
    "Cyhoeddwyd mewn tair cyfrol gan Gymdeithas y Gwyneddigion, I a II yn 1801 a III yn 1807: ceisiodd cyfrol I gasglu holl farddoniaeth Gymraeg cyn 1370, ac eithrio Dafydd ap Gwilym, a oedd eisoes mewn print; cyfrol II y Trioedd, y croniclau a rhyddiaith hanesyddol arall; cyfrol III dysgeidiaeth, y cyfreithiau a cherddoriaeth; ailargraffwyd mewn un gyfrol gan Thomas Gee yn Ninbych yn 1870, gyda mynegai Saesneg; hyd argraffiadau J. Gwenogvryn Evans hon oedd y testun i lawer o gyfieithwyr Cymraeg yr Oesoedd Canol.")

ADD["brut-tywysogion"] = dict(en=[
    "## What the chronicle notices",
    "The Peniarth version begins in 682 with the death of Cadwaladr and runs on to 1332. Its first entries are short, with deaths, eclipses, plagues and earthquakes; later they grow full and rich. Under 768 it records how Elfodd, bishop of Bangor, brought the Easter of the Welsh church into line with Rome.[[cite:bk-brut-tyw-wiki]]",
    "## Llanbadarn and Strata Florida",
    "The chronicle follows above all the rulers of Gwynedd, Powys and Deheubarth, with news from England, Ireland, Scotland, Brittany and sometimes France. Its Latin annals may have been kept at Llanbadarn Fawr in the eleventh century, before Strata Florida took up the work.[[cite:bk-brut-tyw-wiki]]",
], cy=[
    "## Beth mae’r cronicl yn ei nodi",
    "Mae fersiwn Peniarth yn dechrau yn 682 â marwolaeth Cadwaladr ac yn rhedeg hyd 1332. Mae ei gofnodion cyntaf yn fyr, gyda marwolaethau, diffygion, pla a daeargrynfeydd; yn ddiweddarach maent yn llawn a chyfoethog. Dan 768 mae’n cofnodi sut y daeth Elfodd, esgob Bangor, â Phasg eglwys Cymru i gytuno â Rhufain.[[cite:bk-brut-tyw-wiki]]",
    "## Llanbadarn ac Ystrad Fflur",
    "Mae’r cronicl yn dilyn rheolwyr Gwynedd, Powys a Deheubarth yn anad dim, gyda newyddion o Loegr, Iwerddon, yr Alban, Llydaw ac weithiau Ffrainc. Efallai i’w anodau Lladin gael eu cadw yn Llanbadarn Fawr yn yr unfed ganrif ar ddeg, cyn i Ystrad Fflur ymgymryd â’r gwaith.[[cite:bk-brut-tyw-wiki]]",
])

ADD["brut-brenhinedd"] = dict(en=[
    "## Sixty copies, six families",
    "About sixty versions of the Brut survive, the oldest from the middle of the 1200s. Brynley F. Roberts sorts them into six families: Dingestow, Peniarth 44, Llanstephan 1, Peniarth 21, Cotton Cleopatra and Brut Tysilio. Peniarth 44 is the first to set the tale of Lludd and Llefelys inside the history, and Brut Dingestow, of the later 1200s, may come from Gwynedd.[[cite:bk-brut-bren-wiki]]",
    "## Into print",
    "The Brut was printed in the Myvyrian Archaiology between 1801 and 1807, Peter Roberts put it into English in 1811, and Henry Lewis edited Brut Dingestow in 1942.[[cite:bk-brut-bren-wiki]]",
], cy=[
    "## Trigain copi, chwe theulu",
    "Erys tua thrigain fersiwn o’r Brut, yr hynaf o ganol y 1200au. Mae Brynley F. Roberts yn eu rhannu’n chwe theulu: Dingestow, Peniarth 44, Llanstephan 1, Peniarth 21, Cotton Cleopatra a Brut Tysilio. Peniarth 44 yw’r cyntaf i osod stori Lludd a Llefelys yn yr hanes, ac efallai fod Brut Dingestow, o ddiwedd y 1200au, yn dod o Wynedd.[[cite:bk-brut-bren-wiki]]",
    "## I brint",
    "Argraffwyd y Brut yn y Myvyrian Archaiology rhwng 1801 a 1807, rhoddodd Peter Roberts ef yn Saesneg yn 1811, a golygodd Henry Lewis Brut Dingestow yn 1942.[[cite:bk-brut-bren-wiki]]",
])

ADD["basingwerk"] = dict(en=[
    "## A master poet and scholar",
    "Gutun Owain was a gentleman of Dudleston, in the lordship of Oswestry, who learned his art from Dafydd ab Edmwnd and became a pencerdd, a master poet. His eight manuscripts hold histories, saints’ lives, pedigrees, the grammar of the poets, medicine, astronomy, proverbs and calendars, and his is the oldest copy known of the Welsh Book of Heraldry.[[cite:bk-gutun-dwb]]",
    "## The king’s Welsh ancestors",
    "He was one of the chief sources for the commission that traced the Welsh ancestry of Henry VII. He sang to Dafydd ab Ieuan, abbot of Valle Crucis, and his grammar of the poets’ rules shaped the books on Welsh verse of the following century.[[cite:bk-gutun-dwb]]",
], cy=[
    "## Pencerdd ac ysgolhaig",
    "Bonheddwr o Dudleston, yn arglwyddiaeth Croesoswallt, oedd Gutun Owain, a ddysgodd ei grefft gan Ddafydd ab Edmwnd a dod yn bencerdd. Mae ei wyth llawysgrif yn dal hanes, bucheddau saint, achau, gramadeg y beirdd, meddygaeth, seryddiaeth, diarhebion a chalendrau, ac ef biau’r copi hynaf y gwyddys amdano o Lyfr Arfau Cymraeg.[[cite:bk-gutun-dwb]]",
    "## Hynafiaid Cymreig y brenin",
    "Roedd yn un o brif ffynonellau’r comisiwn a olrheiniodd dras Gymreig Harri VII. Canodd i Ddafydd ab Ieuan, abad Glyn y Groes, a lluniodd ei ramadeg o reolau’r beirdd y llyfrau ar gerdd dafod yn y ganrif ddilynol.[[cite:bk-gutun-dwb]]",
])

ADD["peniarth"] = dict(en=[
    "## Peniarth, Llanegryn",
    "Peniarth is a mansion at Llanegryn, where W. W. E. Wynne kept the collection after 1859. Besides the Welsh treasures it holds two Latin copies of Geoffrey of Monmouth’s History of the Kings of Britain, and Sir John Williams gave it to the nation on the condition that the National Library be at Aberystwyth.[[cite:bk-peniarth-wiki]]",
    "## The Hengwrt Chaucer",
    "Peniarth 392D, the Hengwrt Chaucer, has 250 leaves decorated in blue, gold and pink. Linne Mooney identified its scribe as Adam Pinkhurst, a London scrivener, and before it came to Robert Vaughan it belonged to Fouke Dutton of Chester and Andrew Brereton. The Peniarth manuscripts are on UNESCO’s UK Memory of the World Register.[[cite:bk-hengwrt-wiki]]",
], cy=[
    "## Peniarth, Llanegryn",
    "Plasty yn Llanegryn yw Peniarth, lle cadwodd W. W. E. Wynne y casgliad wedi 1859. Yn ogystal â’r trysorau Cymraeg mae’n dal dau gopi Lladin o Hanes Brenhinoedd Prydain Sieffre o Fynwy, a rhoddodd Syr John Williams ef i’r genedl ar yr amod mai yn Aberystwyth y byddai’r Llyfrgell Genedlaethol.[[cite:bk-peniarth-wiki]]",
    "## Chaucer Hengwrt",
    "Mae gan Peniarth 392D, Chaucer Hengwrt, 250 o ddail wedi’u haddurno mewn glas, aur a phinc. Nododd Linne Mooney mai Adam Pinkhurst, ysgrifwr o Lundain, oedd ei gopïydd, a chyn iddo ddod i Robert Vaughan roedd yn eiddo i Fouke Dutton o Gaer ac Andrew Brereton. Mae llawysgrifau Peniarth ar Gofrestr Cof y Byd UNESCO y Deyrnas Unedig.[[cite:bk-hengwrt-wiki]]",
])

ADD["yny"] = dict(en=[
    "## Seventeen leaves",
    "It is a small quarto of seventeen leaves, printed by Edward Whitchurch, whose printer’s mark is in it. The book does not name its maker, but Bishop Richard Davies named Sir John Prise in his preface to the New Testament of 1567. Its calendar gives the farmer’s work month by month and the rules for finding Easter, and in 1902 Principal J. H. Davies published a careful copy of it.[[cite:bk-yny-nlw]]",
    "## Sir John Prise, defender of Britain’s story",
    "Prise was knighted in 1547 and became secretary of the Council in the Marches in 1551. His Historiae Britannicae Defensio, published by his son in 1573, defended the history of Brutus and of King Arthur against Polydore Vergil, and his Description of Wales was printed in David Powel’s Historie of Cambria in 1584.[[cite:bk-prise-wiki]]",
], cy=[
    "## Dwy ddalen ar bymtheg",
    "Cwarto bach o ddwy ddalen ar bymtheg yw’r llyfr, a argraffwyd gan Edward Whitchurch, y mae ei nod argraffydd ynddo. Nid yw’r llyfr yn enwi ei wneuthurwr, ond enwodd yr Esgob Richard Davies Syr Siôn Prys yn ei ragair i Destament Newydd 1567. Mae ei galendr yn rhoi gwaith y ffermwr fesul mis a’r rheolau i ganfod y Pasg, ac yn 1902 cyhoeddodd y Prifathro J. H. Davies gopi gofalus ohono.[[cite:bk-yny-nlw]]",
    "## Syr Siôn Prys, amddiffynnwr hanes Prydain",
    "Urddwyd Prys yn farchog yn 1547 a daeth yn ysgrifennydd Cyngor y Gororau yn 1551. Amddiffynnodd ei Historiae Britannicae Defensio, a gyhoeddwyd gan ei fab yn 1573, hanes Brutus a’r Brenin Arthur yn erbyn Polydore Vergil, ac argraffwyd ei Ddisgrifiad o Gymru yn Historie of Cambria David Powel yn 1584.[[cite:bk-prise-wiki]]",
])

ADD["testament"] = dict(en=[
    "## Six months of 1567",
    "Salesbury had already printed Kynniver llith a ban in 1551, the first large part of Scripture in Welsh. The Prayer Book and the Psalms came out on 6 May 1567 and the New Testament on 7 October, published by Humphrey Toy and printed in London by Henry Denham.[[cite:bk-welshbible-wiki]]",
], cy=[
    "## Chwe mis yn 1567",
    "Roedd Salesbury eisoes wedi argraffu Kynniver llith a ban yn 1551, y rhan fawr gyntaf o’r Ysgrythur yn Gymraeg. Daeth y Llyfr Gweddi a’r Salmau allan ar 6 Mai 1567 a’r Testament Newydd ar 7 Hydref, a gyhoeddwyd gan Humphrey Toy ac a argraffwyd yn Llundain gan Henry Denham.[[cite:bk-welshbible-wiki]]",
])

ADD["bible"] = dict(en=[
    "## The Bible of 1620",
    "The revision of 1620 by Bishop Richard Parry and Dr John Davies brought the Welsh closer to the King James Version, and it stayed the standard Welsh Bible until the late twentieth century. A scanned copy of Morgan’s Bible of 1588 can be read online at the National Library of Wales.[[cite:bk-welshbible-wiki]]",
    "## New Bibles for a new age",
    "Y Beibl Cymraeg Newydd came out in 1988, four hundred years after Morgan, and a revised edition followed in 2004. beibl.net, in everyday Welsh, went online in 2002 and into print in 2015.[[cite:bk-welshbible-wiki]]",
], cy=[
    "## Beibl 1620",
    "Daeth diwygiad 1620 gan yr Esgob Richard Parry a Dr John Davies â’r Gymraeg yn nes at Fersiwn y Brenin Iago, a pharhaodd yn Feibl safonol Cymru hyd ddiwedd yr ugeinfed ganrif. Gellir darllen copi wedi’i sganio o Feibl Morgan yn 1588 ar-lein yn Llyfrgell Genedlaethol Cymru.[[cite:bk-welshbible-wiki]]",
    "## Beiblau newydd i oes newydd",
    "Daeth Y Beibl Cymraeg Newydd allan yn 1988, bedwar can mlynedd wedi Morgan, a dilynodd argraffiad diwygiedig yn 2004. Aeth beibl.net, mewn Cymraeg bob dydd, ar-lein yn 2002 ac i brint yn 2015.[[cite:bk-welshbible-wiki]]",
])

ADD["bardd-cwsc"] = dict(en=[
    "## The parson of Lasynys",
    "Ellis Wynne was born at Lasynys Fawr on 7 March 1671, went up to Jesus College, Oxford, in 1692, and was ordained priest in 1704, serving Llandanwg, Llanbedr and Llanfair. In 1701 he had already put Jeremy Taylor’s Holy Living into Welsh. He died on 13 July 1734 and lies beneath the altar at Llanfair.[[cite:bk-wynne-wiki]]",
    "## Thirty-two editions",
    "By 1932 the Bardd Cwsc had appeared in at least thirty-two editions, and it has been put into English at least three times.[[cite:bk-wynne-wiki]]",
], cy=[
    "## Person Lasynys",
    "Ganwyd Ellis Wynne yn Lasynys Fawr ar 7 Mawrth 1671, aeth i Goleg Iesu, Rhydychen, yn 1692, ac fe’i hordeiniwyd yn offeiriad yn 1704, gan wasanaethu Llandanwg, Llanbedr a Llanfair. Yn 1701 roedd eisoes wedi rhoi Holy Living Jeremy Taylor yn Gymraeg. Bu farw ar 13 Gorffennaf 1734 ac mae’n gorwedd dan yr allor yn Llanfair.[[cite:bk-wynne-wiki]]",
    "## Deuddeg argraffiad ar hugain",
    "Erbyn 1932 roedd y Bardd Cwsc wedi ymddangos mewn o leiaf deuddeg argraffiad ar hugain, ac fe’i rhoddwyd yn Saesneg o leiaf dair gwaith.[[cite:bk-wynne-wiki]]",
])

ADD["drych"] = dict(en=[
    "## The son of Pen-y-wenallt",
    "Theophilus Evans was the fifth son of Charles Evans of Pen-y-wenallt, near Newcastle Emlyn, and was christened at Llandygwydd in February 1693. He was ordained priest in 1719, became rector of Llangammarch in 1738 and served St David’s, Llanfaes, in Brecon from 1739 until his death on 11 September 1767.[[cite:bk-theophilus-wiki]]",
    "## His other books and his heir",
    "Besides the Drych he wrote Llwybr hyffordd y plentyn bach, a guide for little children, and Pwyll y Pader, sermons on the Lord’s Prayer, in 1739. His grandson, Theophilus Jones, the historian of Brecknockshire, inherited his books and papers.[[cite:bk-theophilus-wiki]]",
], cy=[
    "## Mab Pen-y-wenallt",
    "Pumed mab Charles Evans o Ben-y-wenallt, ger Castellnewydd Emlyn, oedd Theophilus Evans, ac fe’i bedyddiwyd yn Llandygwydd ym mis Chwefror 1693. Fe’i hordeiniwyd yn offeiriad yn 1719, daeth yn rheithor Llangamarch yn 1738, a gwasanaethodd Eglwys Dewi Sant, Llan-faes, yn Aberhonddu o 1739 hyd ei farw ar 11 Medi 1767.[[cite:bk-theophilus-wiki]]",
    "## Ei lyfrau eraill a’i etifedd",
    "Heblaw’r Drych ysgrifennodd Llwybr hyffordd y plentyn bach, a Pwyll y Pader, pregethau ar Weddi’r Arglwydd, yn 1739. Etifeddodd ei ŵyr, Theophilus Jones, hanesydd Sir Frycheiniog, ei lyfrau a’i bapurau.[[cite:bk-theophilus-wiki]]",
])

ADD["myvyrian"] = dict(en=[
    "## Three volumes",
    "The Gwyneddigion Society published the work. The first volume set out to gather all Welsh poetry from before 1370, apart from Dafydd ap Gwilym, who was already in print. The second held the Triads, the chronicles and other history, and the third, in 1807, the teaching texts, the laws and music.[[cite:bk-myvyrian-wiki]]",
    "## A storehouse for translators",
    "Thomas Gee’s one-volume edition of 1870 added an index in English, and until J. Gwenogvryn Evans printed the great manuscripts line for line, the Myvyrian was the text that most translators of medieval Welsh worked from.[[cite:bk-myvyrian-wiki]]",
], cy=[
    "## Tair cyfrol",
    "Cymdeithas y Gwyneddigion a gyhoeddodd y gwaith. Ceisiodd y gyfrol gyntaf gasglu holl farddoniaeth Gymraeg cyn 1370, ac eithrio Dafydd ap Gwilym, a oedd eisoes mewn print. Daliai’r ail y Trioedd, y croniclau a hanes arall, a’r drydedd, yn 1807, destunau dysg, y cyfreithiau a cherddoriaeth.[[cite:bk-myvyrian-wiki]]",
    "## Stordy i gyfieithwyr",
    "Ychwanegodd argraffiad un gyfrol Thomas Gee yn 1870 fynegai Saesneg, a hyd nes i J. Gwenogvryn Evans argraffu’r llawysgrifau mawr llinell am linell, y Myvyrian oedd y testun y gweithiai’r rhan fwyaf o gyfieithwyr Cymraeg yr Oesoedd Canol ohono.[[cite:bk-myvyrian-wiki]]",
])

# ---- batch 3 ----
CITES["bk-lewys-wiki"] = wp("Lewys Glyn Cothi", "Lewys_Glyn_Cothi",
    "Born about 1420, perhaps at Pwllcynbyd near Rhydycymerau in the parish of Llanybydder, died around 1490; his own name Llywelyn, his bardic name from the forest of Glyn Cothi; about 230 of his poems survive; among his patrons Jasper Tudor and Henry Tudor, and one of his last poems was to Henry VII after his crowning; he sang to the Vaughans of Hergest; elegy for his son, Marwnad Siôn y Glyn; thought to have written much of the White Book of Hergest, and to have painted the arms of families in Peniarth 109; works edited by E. D. Jones (1953).",
    "Ganwyd tua 1420, efallai ym Mhwllcynbyd ger Rhydcymerau ym mhlwyf Llanybydder, bu farw tua 1490; Llywelyn oedd ei enw ei hun, a daw ei enw barddol o fforest Glyn Cothi; erys tua 230 o’i gerddi; ymhlith ei noddwyr Siasbar Tudur a Harri Tudur, ac roedd un o’i gerddi olaf i Harri VII wedi ei goroni; canodd i Fychaniaid Hergest; marwnad i’w fab, Marwnad Siôn y Glyn; credir iddo ysgrifennu llawer o Lyfr Gwyn Hergest, a phaentio arfau teuluoedd yn Peniarth 109; golygwyd ei waith gan E. D. Jones (1953).")
CITES["bk-sulien-wiki"] = wp("Sulien", "Sulien",
    "Bishop of St Davids 1073–1078 and again from about 1080 to about 1085; died about 1091; linked with the clas, the community of clergy, at Llanbadarn Fawr, which had a name for learning; his son Rhygyfarch wrote the Life of Saint David. With the Wikipedia article on the Ricemarch Psalter: Sulien had studied thirteen years in Ireland.",
    "Esgob Tyddewi 1073–1078 ac eto o tua 1080 hyd tua 1085; bu farw tua 1091; cysylltir ef â chlas Llanbadarn Fawr, cymuned o glerigwyr ag enw am ddysg; ysgrifennodd ei fab Rhygyfarch Fuchedd Dewi Sant. Gydag erthygl Wikipedia ar Sallwyr Rhygyfarch: bu Sulien yn astudio dair blynedd ar ddeg yn Iwerddon.")
CITES["bk-rhygyfarch-wiki"] = wp("Rhygyfarch", "Rhygyfarch",
    "Lived 1057–1099, Ricemarch in Old Welsh; the eldest son of Sulien; wrote the earliest surviving Life of Saint David, in Latin, which became the standard Life and was turned into Welsh in the Middle Ages as Buchedd Dewi; also a Latin poem on the different versions of the Psalter.",
    "Bu fyw 1057–1099, Ricemarch mewn Hen Gymraeg; mab hynaf Sulien; ysgrifennodd y Fuchedd Dewi gynharaf sydd wedi goroesi, yn Lladin, a ddaeth yn Fuchedd safonol ac a drowyd i’r Gymraeg yn yr Oesoedd Canol fel Buchedd Dewi; hefyd gerdd Ladin ar wahanol fersiynau’r Sallwyr.")
CITES["bk-hgk-wiki"] = wp("Historia Gruffud vab Kenan", "Historia_Gruffud_vab_Kenan",
    "The Middle Welsh History is a translation of a Latin life, Vita Griffini Filii Conani, written in the lifetime of Owain Gwynedd; Paul Russell (2004) showed that the Latin text in Peniarth MS 434E is the original; editions by Arthur Jones (1910) and D. Simon Evans, A Mediaeval Prince of Wales (1990).",
    "Cyfieithiad yw’r Historia Cymraeg Canol o fuchedd Ladin, Vita Griffini Filii Conani, a ysgrifennwyd yn oes Owain Gwynedd; dangosodd Paul Russell (2004) mai’r testun Lladin yn Peniarth 434E yw’r gwreiddiol; argraffiadau gan Arthur Jones (1910) a D. Simon Evans, A Mediaeval Prince of Wales (1990).")
CITES["bk-bromwich-wiki"] = wp("Rachel Bromwich", "Rachel_Bromwich",
    "Born 30 July 1915, died at Aberystwyth on 15 December 2010; studied under Ifor Williams at Bangor from 1938; taught at Cambridge from 1945 to 1976; Trioedd Ynys Prydein, first edition 1961, third edition, revised, 2006; D.Litt. of the University of Wales, 1985.",
    "Ganwyd 30 Gorffennaf 1915, bu farw yn Aberystwyth ar 15 Rhagfyr 2010; astudiodd dan Ifor Williams ym Mangor o 1938; dysgodd yng Nghaergrawnt o 1945 hyd 1976; Trioedd Ynys Prydein, argraffiad cyntaf 1961, trydydd argraffiad, diwygiedig, 2006; D.Litt. Prifysgol Cymru, 1985.")
CITES["bk-jesus-wiki"] = wp("Jesus College, Oxford", "Jesus_College,_Oxford",
    "Founded on 27 June 1571 by Elizabeth I at the petition of Hugh Price of Brecon, for ‘certain scholars of Wales’; known as the Welsh college; its manuscripts on deposit at the Bodleian Library since 1886; John Rhys the first holder of its chair in 1877; Meyrick scholarships from a bequest of 1713; Evensong sung in Welsh in the chapel on St David’s Day.",
    "Sefydlwyd ar 27 Mehefin 1571 gan Elisabeth I ar gais Hugh Price o Aberhonddu, i ‘rai o ysgolheigion Cymru’; fe’i gelwir yn goleg y Cymry; ei lawysgrifau ar adnau yn Llyfrgell Bodley er 1886; John Rhys oedd deiliad cyntaf ei gadair yn 1877; ysgoloriaethau Meyrick o gymynrodd 1713; Gosber yn Gymraeg yn y capel ar Ddydd Gŵyl Dewi.")
CITES["bk-myddfai-wiki"] = wp("Physicians of Myddfai", "Physicians_of_Myddfai",
    "Rhiwallon and his sons Cadwgan, Gruffudd and Einion, physicians to Rhys Gryg; the Red Book of Hergest keeps treatises on the humours and on herbs under Rhiwallon’s name; the story of the lady of Llyn y Fan Fach first noted by Richard Fenton on his visit in 1808, and gathered in 1841 by William Rees of Tonn, Llandovery, from three old people of the district; the lady and her husband lived at Esgair Llaethdy, near Myddfai; David Jones, surgeon, died 1719, and his eldest son John Jones, surgeon, died 1739, both remembered on a gravestone in the porch of St Michael’s, Myddfai; in 1971 the Welsh Medical Gazette wrote of Surgeon-Major Edward Hopkins of Carreg Cennen and Dr John Powell of Tenby, both of David Jones’s line.",
    "Rhiwallon a’i feibion Cadwgan, Gruffudd ac Einion, meddygon i Rys Gryg; ceidw Llyfr Coch Hergest draethodau ar y gwlybyroedd ac ar lysiau dan enw Rhiwallon; nodwyd stori arglwyddes Llyn y Fan Fach gyntaf gan Richard Fenton ar ei ymweliad yn 1808, a’i chasglu yn 1841 gan William Rees o’r Tonn, Llanymddyfri, gan dri hen berson o’r ardal; bu’r arglwyddes a’i gŵr yn byw yn Esgair Llaethdy, ger Myddfai; bu farw David Jones, llawfeddyg, yn 1719, a’i fab hynaf John Jones, llawfeddyg, yn 1739, a chofir y ddau ar garreg fedd ym mhorth Eglwys Sant Mihangel, Myddfai; yn 1971 ysgrifennodd y Welsh Medical Gazette am y Llawfeddyg-Uwchgapten Edward Hopkins o Garreg Cennen a Dr John Powell o Ddinbych-y-pysgod, ill dau o linach David Jones.")
CITES["bk-hopcyn-dwb"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", "Hopcyn ap Tomas (c. 1330 – after 1403), gentleman",
    "G. J. Williams, Dictionary of Welsh Biography, National Library of Wales (1959)", "G. J. Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru (1959)",
    "Born about 1330, son of Tomas ab Einion, of Ynysdawy in the parish of Llangyfelach, Glamorgan; one of the chief patrons of the poets of south Wales and a collector of Welsh manuscripts; five awdlau to him are in the Red Book of Hergest; in 1403, when Owain Glyndŵr was at Carmarthen, he sent for Hopcyn to tell him what the old prophecies said of his fortune, for Hopcyn was known as ‘Maister of Brut’.",
    "Ganwyd tua 1330, mab Tomas ab Einion, o Ynysdawy ym mhlwyf Llangyfelach, Morgannwg; un o brif noddwyr beirdd y de a chasglwr llawysgrifau Cymraeg; mae pum awdl iddo yn Llyfr Coch Hergest; yn 1403, pan oedd Owain Glyndŵr yng Nghaerfyrddin, anfonodd am Hopcyn i ddweud wrtho beth a ddywedai’r hen ddaroganau am ei ffawd, gan mai Hopcyn oedd ‘Maister of Brut’.",
    url="https://biography.wales/article/s-HOPC-APT-1330")
CITES["bk-moses-dwb"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", "Williams, Moses (1685 – 1742), cleric and scholar",
    "Geraint Bowen, Dictionary of Welsh Biography, National Library of Wales (1959)", "Geraint Bowen, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru (1959)",
    "Born 2 March 1685 at Glaslwyn, Cellan, Cardiganshire; Carmarthen grammar school and University College, Oxford (B.A. 1708); assistant to Edward Lhuyd at the Ashmolean Museum, then on the staff of the Bodleian; vicar of Defynnog from 1716; Fellow of the Royal Society 1719; in 1717 a register of all books printed in Welsh, Cofrestr o’r holl lyfrau printjedig; edited the Welsh Bible and Prayer Book of 1718 and the laws of Hywel Dda in 1730; travelled Wales copying manuscripts in the houses of the gentry; with his father Samuel Williams gathered the Llanstephan manuscripts; died at Bridgwater in 1742.",
    "Ganwyd 2 Mawrth 1685 yng Nglaslwyn, Cellan, Sir Aberteifi; ysgol ramadeg Caerfyrddin a Choleg y Brifysgol, Rhydychen (B.A. 1708); cynorthwyydd i Edward Lhuyd yn Amgueddfa Ashmole, yna ar staff Llyfrgell Bodley; ficer Defynnog o 1716; Cymrawd y Gymdeithas Frenhinol 1719; yn 1717 cofrestr o’r holl lyfrau a argraffwyd yn Gymraeg, Cofrestr o’r holl lyfrau printjedig; golygodd Feibl a Llyfr Gweddi Cymraeg 1718 a chyfreithiau Hywel Dda yn 1730; teithiodd Gymru yn copïo llawysgrifau yn nhai’r boneddigion; gyda’i dad Samuel Williams casglodd lawysgrifau Llansteffan; bu farw yn Bridgwater yn 1742.",
    url="https://biography.wales/article/s-WILL-MOS-1685")

ADD["lewys-glyn-cothi"] = dict(en=[
    "## The poet of Glyn Cothi",
    "Lewys was born about the year 1420, perhaps at Pwllcynbyd, near Rhydcymerau in the parish of Llanybydder. His own name was Llywelyn, and his bardic name came from the forest of Glyn Cothi in Carmarthenshire. About 230 of his poems survive, and their style is fluent and natural.[[cite:bk-lewys-wiki]]",
    "## A poet of the Tudors",
    "Among the patrons he sang to were Jasper Tudor and his nephew Henry Tudor, and one of his last poems was written to Henry VII after his crowning. He also sang to the Vaughans of Hergest, and wrote an elegy for his own son, Marwnad Siôn y Glyn. He died around 1490.[[cite:bk-lewys-wiki]]",
], cy=[
    "## Bardd Glyn Cothi",
    "Ganwyd Lewys tua’r flwyddyn 1420, efallai ym Mhwllcynbyd, ger Rhydcymerau ym mhlwyf Llanybydder. Llywelyn oedd ei enw ei hun, a daeth ei enw barddol o fforest Glyn Cothi yn Sir Gaerfyrddin. Erys tua 230 o’i gerddi, ac mae eu harddull yn llithrig a naturiol.[[cite:bk-lewys-wiki]]",
    "## Bardd y Tuduriaid",
    "Ymhlith y noddwyr y canodd iddynt roedd Siasbar Tudur a’i nai Harri Tudur, ac ysgrifennwyd un o’i gerddi olaf i Harri VII wedi ei goroni. Canodd hefyd i Fychaniaid Hergest, ac ysgrifennodd farwnad i’w fab ei hun, Marwnad Siôn y Glyn. Bu farw tua 1490.[[cite:bk-lewys-wiki]]",
])

ADD["gwyn-hergest"] = dict(en=[
    "## The poet of the house",
    "Lewys Glyn Cothi, who is thought to have written much of the White Book, sang to the Vaughans of Hergest in his poems. He knew the arms of the noble families as well as their poems: in his own book, Peniarth 109, he painted the coats of arms of the families he praised, and the Book of Arms in the White Book belongs to the same learning.[[cite:bk-lewys-wiki]]",
], cy=[
    "## Bardd y tŷ",
    "Roedd Lewys Glyn Cothi, y credir iddo ysgrifennu llawer o’r Llyfr Gwyn, canodd i Fychaniaid Hergest yn ei gerddi. Roedd yn adnabod arfau’r teuluoedd bonheddig yn ogystal â’u cerddi: yn ei lyfr ei hun, Peniarth 109, paentiodd arfau’r teuluoedd a folai, ac mae’r Llyfr Arfau yn y Llyfr Gwyn yn perthyn i’r un ddysg.[[cite:bk-lewys-wiki]]",
])

ADD["ricemarch-psalter"] = dict(en=[
    "## Sulien the teacher",
    "Sulien, the father of the family, had spent thirteen years studying in Ireland before he came home to teach. The clas of Llanbadarn Fawr, its community of clergy, had a name for learning, and Sulien was twice made bishop of St Davids, from 1073 to 1078 and again from about 1080 to about 1085. He died about 1091, and his school lived on in his sons.[[cite:bk-sulien-wiki]]",
], cy=[
    "## Sulien yr athro",
    "Bu Sulien, tad y teulu, yn astudio dair blynedd ar ddeg yn Iwerddon cyn dod adref i ddysgu. Roedd gan glas Llanbadarn Fawr, ei gymuned o glerigwyr, enw am ddysg, a gwnaed Sulien yn esgob Tyddewi ddwywaith, o 1073 hyd 1078 ac eto o tua 1080 hyd tua 1085. Bu farw tua 1091, a bu ei ysgol fyw yn ei feibion.[[cite:bk-sulien-wiki]]",
])

ADD["de-trinitate"] = dict(en=[
    "## Rhygyfarch, the elder brother",
    "Ieuan’s elder brother Rhygyfarch, Ricemarch in Old Welsh, lived from 1057 to 1099. He wrote the earliest Life of Saint David that survives, in Latin. It became the standard Life of the patron saint of Wales, and in the Middle Ages it was turned into Welsh as Buchedd Dewi. He also wrote a Latin poem on the different versions of the Psalter.[[cite:bk-rhygyfarch-wiki]]",
], cy=[
    "## Rhygyfarch, y brawd hŷn",
    "Bu brawd hŷn Ieuan, Rhygyfarch, Ricemarch mewn Hen Gymraeg, fyw o 1057 hyd 1099. Ysgrifennodd y Fuchedd Dewi gynharaf sydd wedi goroesi, yn Lladin. Daeth yn Fuchedd safonol nawddsant Cymru, ac yn yr Oesoedd Canol fe’i trowyd i’r Gymraeg fel Buchedd Dewi. Ysgrifennodd hefyd gerdd Ladin ar wahanol fersiynau’r Sallwyr.[[cite:bk-rhygyfarch-wiki]]",
])

ADD["peniarth-17"] = dict(en=[
    "## First written in Latin",
    "The Welsh History is a translation. Its first form was a Latin life, Vita Griffini Filii Conani, written while Gruffudd’s son Owain Gwynedd was still alive. In 2004 Paul Russell showed that the Latin text in another National Library book, Peniarth 434E, is that original. The Welsh was edited by Arthur Jones in 1910, and by D. Simon Evans in 1990 as A Mediaeval Prince of Wales.[[cite:bk-hgk-wiki]]",
], cy=[
    "## Yn Lladin gyntaf",
    "Cyfieithiad yw’r Historia Cymraeg. Ei ffurf gyntaf oedd buchedd Ladin, Vita Griffini Filii Conani, a ysgrifennwyd tra oedd Owain Gwynedd, mab Gruffudd, yn fyw. Yn 2004 dangosodd Paul Russell mai’r testun Lladin mewn llyfr arall yn y Llyfrgell Genedlaethol, Peniarth 434E, yw’r gwreiddiol hwnnw. Golygwyd y Gymraeg gan Arthur Jones yn 1910, a chan D. Simon Evans yn 1990 fel A Mediaeval Prince of Wales.[[cite:bk-hgk-wiki]]",
])

ADD["peniarth-16"] = dict(en=[
    "## The scholar of the Triads",
    "The Triads were brought to the world by Rachel Bromwich, born on 30 July 1915. She studied under Ifor Williams at Bangor from 1938 and taught at Cambridge from 1945 to 1976. Her edition, Trioedd Ynys Prydein, first appeared in 1961, and she was still revising it for its third edition in 2006. The University of Wales made her a Doctor of Letters in 1985, and she died at Aberystwyth on 15 December 2010.[[cite:bk-bromwich-wiki]]",
], cy=[
    "## Ysgolhaig y Trioedd",
    "Rachel Bromwich, a anwyd ar 30 Gorffennaf 1915, a ddaeth â’r Trioedd i sylw’r byd. Astudiodd dan Ifor Williams ym Mangor o 1938 a dysgodd yng Nghaergrawnt o 1945 hyd 1976. Ymddangosodd ei hargraffiad, Trioedd Ynys Prydein, gyntaf yn 1961, ac roedd yn dal i’w ddiwygio ar gyfer ei drydydd argraffiad yn 2006. Gwnaeth Prifysgol Cymru hi’n Ddoethur mewn Llên yn 1985, a bu farw yn Aberystwyth ar 15 Rhagfyr 2010.[[cite:bk-bromwich-wiki]]",
])

ADD["jesus-20"] = dict(en=[
    "## The Welsh college",
    "Jesus College was founded on 27 June 1571 by Elizabeth I, at the asking of Hugh Price of Brecon, for ‘certain scholars of Wales’, and it has been known ever since as the Welsh college. Its Meyrick scholarships come from a gift of 1713, and on St David’s Day Evensong is sung in Welsh in its chapel. Its manuscripts have been kept at the Bodleian Library since 1886.[[cite:bk-jesus-wiki]]",
], cy=[
    "## Coleg y Cymry",
    "Sefydlwyd Coleg Iesu ar 27 Mehefin 1571 gan Elisabeth I, ar gais Hugh Price o Aberhonddu, i ‘rai o ysgolheigion Cymru’, ac fe’i gelwir byth er hynny yn goleg y Cymry. Daw ei ysgoloriaethau Meyrick o rodd yn 1713, ac ar Ddydd Gŵyl Dewi cenir y Gosber yn Gymraeg yn ei gapel. Cedwir ei lawysgrifau yn Llyfrgell Bodley er 1886.[[cite:bk-jesus-wiki]]",
])

ADD["myddfai"] = dict(en=[
    "## Remembered at Myddfai",
    "The story of the lady of Llyn y Fan Fach was first noted by Richard Fenton when he visited the parish in 1808, and in 1841 William Rees of Tonn, Llandovery, wrote it down from three old people of the district. In it the lady and her husband made their home at Esgair Llaethdy, near Myddfai. In the porch of St Michael’s church at Myddfai a gravestone still remembers David Jones, surgeon, who died in 1719, and his eldest son John, surgeon, who died in 1739. In 1971 the Welsh Medical Gazette wrote of two later doctors of David Jones’s line, Surgeon-Major Edward Hopkins of Carreg Cennen and Dr John Powell of Tenby.[[cite:bk-myddfai-wiki]]",
], cy=[
    "## Cofio ym Myddfai",
    "Nodwyd stori arglwyddes Llyn y Fan Fach gyntaf gan Richard Fenton pan ymwelodd â’r plwyf yn 1808, ac yn 1841 ysgrifennodd William Rees o’r Tonn, Llanymddyfri, hi i lawr gan dri hen berson o’r ardal. Ynddi bu’r arglwyddes a’i gŵr yn byw yn Esgair Llaethdy, ger Myddfai. Ym mhorth Eglwys Sant Mihangel ym Myddfai mae carreg fedd yn dal i gofio David Jones, llawfeddyg, a fu farw yn 1719, a’i fab hynaf John, llawfeddyg, a fu farw yn 1739. Yn 1971 ysgrifennodd y Welsh Medical Gazette am ddau feddyg diweddarach o linach David Jones, y Llawfeddyg-Uwchgapten Edward Hopkins o Garreg Cennen a Dr John Powell o Ddinbych-y-pysgod.[[cite:bk-myddfai-wiki]]",
])

ADD["talgarth"] = dict(en=[
    "## Hopcyn ap Tomas, Master of Brut",
    "Hopcyn ap Tomas, the patron of the scribe of this book, was born about 1330 and lived at Ynysdawy, in the parish of Llangyfelach in Glamorgan. He was one of the chief patrons of the poets of south Wales and a collector of Welsh books, and five awdlau to him are in the Red Book of Hergest. His knowledge of the old prophecies was so famous that in 1403, when Owain Glyndŵr was at Carmarthen, he sent for Hopcyn, the ‘Maister of Brut’, to tell him what they foretold for him.[[cite:bk-hopcyn-dwb]]",
], cy=[
    "## Hopcyn ap Tomas, Meistr y Brut",
    "Ganwyd Hopcyn ap Tomas, noddwr copïydd y llyfr hwn, tua 1330 a bu’n byw yn Ynysdawy, ym mhlwyf Llangyfelach ym Morgannwg. Roedd yn un o brif noddwyr beirdd y de ac yn gasglwr llyfrau Cymraeg, ac mae pum awdl iddo yn Llyfr Coch Hergest. Roedd ei wybodaeth am yr hen ddaroganau mor enwog nes i Owain Glyndŵr, pan oedd yng Nghaerfyrddin yn 1403, anfon am Hopcyn, ‘Maister of Brut’, i ddweud wrtho beth a ddaroganent iddo.[[cite:bk-hopcyn-dwb]]",
])

ADD["llanstephan-1"] = dict(en=[
    "## Moses Williams, the collector",
    "Moses Williams was born on 2 March 1685 at Glaslwyn, Cellan, in Cardiganshire. After Oxford he worked beside Edward Lhuyd at the Ashmolean Museum and then at the Bodleian Library, became vicar of Defynnog in 1716, and was made a Fellow of the Royal Society in 1719. In 1717 he published Cofrestr, a list of all the books ever printed in Welsh; he edited the Welsh Bible of 1718 and the laws of Hywel Dda in 1730; and he travelled Wales copying the manuscripts in the houses of the gentry. With his father Samuel he gathered the books that are now the Llanstephan manuscripts.[[cite:bk-moses-dwb]]",
], cy=[
    "## Moses Williams, y casglwr",
    "Ganwyd Moses Williams ar 2 Mawrth 1685 yng Nglaslwyn, Cellan, yn Sir Aberteifi. Wedi Rhydychen bu’n gweithio wrth ochr Edward Lhuyd yn Amgueddfa Ashmole ac yna yn Llyfrgell Bodley, daeth yn ficer Defynnog yn 1716, ac fe’i gwnaed yn Gymrawd y Gymdeithas Frenhinol yn 1719. Yn 1717 cyhoeddodd Cofrestr, rhestr o’r holl lyfrau a argraffwyd erioed yn Gymraeg; golygodd Feibl Cymraeg 1718 a chyfreithiau Hywel Dda yn 1730; a theithiodd Gymru yn copïo’r llawysgrifau yn nhai’r boneddigion. Gyda’i dad Samuel casglodd y llyfrau sydd heddiw’n llawysgrifau Llansteffan.[[cite:bk-moses-dwb]]",
])
