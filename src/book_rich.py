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
    "The Black Book has 54 leaves of vellum, only 17 cm by 12.5 cm. In 2002 the National Library photographed every page and put it online for anyone to read, and in 2015 Professor Paul Russell and Myriah Williams studied it under ultraviolet light. They found notes that had been rubbed out of its margins, drawings of a fish and two human faces, and a page of Welsh poetry no one had seen before.[[cite:g05-bbc-black2015,g05-bbc-black2002]]",
    "## In print",
    "John Gwenogvryn Evans printed the whole book, letter for letter, in 1906, and A. O. H. Jarman published his edition, Llyfr Du Caerfyrddin, at Cardiff in 1982.[[cite:g05-evans-black,g05-ol-jarman]]",
], cy=[
    "## Llyfr bach, a welwyd o’r newydd",
    "Mae gan y Llyfr Du 54 o ddail memrwn, dim ond 17 cm wrth 12.5 cm. Yn 2002 tynnodd y Llyfrgell Genedlaethol lun o bob tudalen a’i roi ar-lein i bawb ei ddarllen, ac yn 2015 astudiodd yr Athro Paul Russell a Myriah Williams ef dan olau uwchfioled. Cawsant nodiadau a ddilëwyd o’r ymylon, lluniau o bysgodyn a dau wyneb, a thudalen o farddoniaeth Gymraeg nad oedd neb wedi’i gweld o’r blaen.[[cite:g05-bbc-black2015,g05-bbc-black2002]]",
    "## Mewn print",
    "Argraffodd John Gwenogvryn Evans y llyfr cyfan, llythyren am lythyren, yn 1906, a chyhoeddodd A. O. H. Jarman ei argraffiad, Llyfr Du Caerfyrddin, yng Nghaerdydd yn 1982.[[cite:g05-evans-black,g05-ol-jarman]]",
])

ADD["aneirin"] = dict(en=[
    "## More than the Gododdin",
    "Besides the Gododdin, the book keeps three other old songs, gwarchanau, that are ascribed to Aneirin. One stanza calls the Gododdin itself ‘the gwarchan of the son of Dwywei’, an early witness to Aneirin’s own family, and the Triads call him Aneirin Gwawdrydd, Mechdeyrn Beirdd, the chief king of the bards.[[cite:ps-aneirin,g05-dwb-aneirin-cy]]",
    "## Online for the world",
    "At the National Library in Aberystwyth the book was photographed and then repaired and rebound, and in 2013 the Library put every page online, the last of the Four Ancient Books of Wales to go online.[[cite:g05-bbc-aneirin2013]]",
], cy=[
    "## Mwy na’r Gododdin",
    "Heblaw’r Gododdin, mae’r llyfr yn cadw tair hen gerdd arall, gwarchanau, a briodolir i Aneirin. Mae un pennill yn galw’r Gododdin ei hun yn ‘warchan mab Dwywei’, tyst cynnar i deulu Aneirin ei hun, ac mae’r Trioedd yn ei alw’n Aneirin Gwawdrydd, Mechdeyrn Beirdd, prif frenin y beirdd.[[cite:ps-aneirin,g05-dwb-aneirin-cy]]",
    "## Ar-lein i’r byd",
    "Yn y Llyfrgell Genedlaethol yn Aberystwyth tynnwyd lluniau o’r llyfr ac yna cafodd ei atgyweirio a’i ailrwymo, ac yn 2013 rhoddodd y Llyfrgell bob tudalen ar-lein, yr olaf o Bedwar Llyfr Hynafol Cymru i fynd ar-lein.[[cite:g05-bbc-aneirin2013]]",
])

ADD["taliesin"] = dict(en=[
    "## The twelve songs of Taliesin",
    "Of all the poems in the book, about a dozen, the Canu Taliesin, to Urien, his son Owain, Gwallawg and Cynan Garwyn, are held to be the work of the historical Taliesin. Among the others are the death-song of Cunedda and Armes Prydein Fawr, a prophecy of the tenth century.[[cite:g10-dwb-taliesin,tl-evans10,armes-williams]]",
    "## Read it today",
    "J. Gwenogvryn Evans printed a facsimile and text of the book in 1910, line for line as the scribe wrote it, and the National Library of Wales shows its pages online.[[cite:tl-evans10,g10-dwb-taliesin,nlw-taliesin]]",
], cy=[
    "## Deuddeg cân Taliesin",
    "O’r holl gerddi yn y llyfr, derbynnir tua dwsin, Canu Taliesin, i Urien, ei fab Owain, Gwallawg a Chynan Garwyn, yn waith y Taliesin hanesyddol. Ymhlith y lleill mae Marwnad Cunedda ac Armes Prydein Fawr, proffwydoliaeth o’r ddegfed ganrif.[[cite:g10-dwb-taliesin,tl-evans10,armes-williams]]",
    "## Ei ddarllen heddiw",
    "Argraffodd J. Gwenogvryn Evans ffacsimili a thestun o’r llyfr yn 1910, llinell am linell fel yr ysgrifennodd y copïydd ef, ac mae Llyfrgell Genedlaethol Cymru yn dangos ei dudalennau ar-lein.[[cite:tl-evans10,g10-dwb-taliesin,nlw-taliesin]]",
])

ADD["red"] = dict(en=[
    "## Hergest Court",
    "The book is named after its old home, Hergest in Herefordshire. Its binding today is of red morocco leather, put on it in 1851, and in 1701 it was given to Jesus College, Oxford.[[cite:g19-evans-redbook]]",
    "## Every page in colour",
    "The scholar Daniel Huws called it ‘by far the heaviest of the medieval books in Welsh’. J. Gwenogvryn Evans printed The Poetry in the Red Book of Hergest in 1911, and now every page can be seen on Digital Bodleian.[[cite:g19-rhyddiaith-redbook-en,rb-evans,g11-bodleian-redbook]]",
], cy=[
    "## Llys Hergest",
    "Mae’r llyfr wedi’i enwi ar ôl ei hen gartref, Hergest yn Swydd Henffordd. Lledr morocco coch a roddwyd arno yn 1851 yw ei rwymiad heddiw, ac yn 1701 fe’i rhoddwyd i Goleg Iesu, Rhydychen.[[cite:g19-evans-redbook]]",
    "## Pob tudalen mewn lliw",
    "Galwodd yr ysgolhaig Daniel Huws ef y trymaf o bell ffordd o lyfrau canoloesol Cymraeg. Argraffodd J. Gwenogvryn Evans The Poetry in the Red Book of Hergest yn 1911, a heddiw gellir gweld pob tudalen ar Digital Bodleian.[[cite:g19-rhyddiaith-redbook-en,rb-evans,g11-bodleian-redbook]]",
])

ADD["white"] = dict(en=[
    "## Two books in one",
    "By the late sixteenth century the book was known as Llyfr Gwyn Rhydderch, the White Book of Rhydderch. It is kept today in two parts, Peniarth 4 and Peniarth 5. Besides the tales it holds Welsh translations of religious writing, saints’ Lives and tales of Charlemagne, with early poetry and triads. Rhydderch himself was still serving as a judge of Welsh law in 1392.[[cite:g19-dwb-rhydderch,g11-dwb-rhydderch,nlw-white]]",
    "## From house to house",
    "Over the centuries the book passed from house to house in Wales. In later days it was at Rhiwedog, and then with John Jones of Gellilyfdy, who gathered poems from many sources into his own books, before it came to Hengwrt and to Peniarth.[[cite:nlw-white,wt-nlw-pen112]]",
], cy=[
    "## Dau lyfr yn un",
    "Erbyn diwedd yr unfed ganrif ar bymtheg gelwid y llyfr yn Llyfr Gwyn Rhydderch. Fe’i cedwir heddiw mewn dwy ran, Peniarth 4 a Pheniarth 5. Heblaw’r storïau mae’n dal cyfieithiadau Cymraeg o ysgrifau crefyddol, bucheddau saint a storïau am Siarlymaen, gyda hen farddoniaeth a thrioedd. Roedd Rhydderch ei hun yn dal i wasanaethu fel dosbarthwr cyfraith Cymru yn 1392.[[cite:g19-dwb-rhydderch,g11-dwb-rhydderch,nlw-white]]",
    "## O dŷ i dŷ",
    "Dros y canrifoedd aeth y llyfr o dŷ i dŷ yng Nghymru. Yn ddiweddarach bu yn Rhiwedog, ac yna gyda John Jones o Gellilyfdy, a gasglodd gerddi o lawer ffynhonnell i’w lyfrau ei hun, cyn dod i’r Hengwrt ac i Beniarth.[[cite:nlw-white,wt-nlw-pen112]]",
])

ADD["hendregadredd"] = dict(en=[
    "## Found in a wardrobe",
    "In 1910 the book came to light at Hendregadredd, a house near Porthmadog, found, it was said, ‘in an old bachelor’s wardrobe in a disused bedroom’.[[cite:nlw-hendregadredd,huws-hmc]] It had once been in Robert Vaughan’s library at Hengwrt, but in the eighteenth century, when that library was badly neglected, it was borrowed, if not stolen, and never came back.[[cite:huws-hmc]]",
    "## A book made in three stages",
    "Around 1300 a compiler, whom scholars call Alpha, gave each of the Poets of the Princes his own quires, from Meilyr, poet of Gruffudd ap Cynan, down to 1282. Other scribes filled them out in the next quarter-century, and later twenty more, in a lay household whose poems were for Ieuan Llwyd ab Ieuan of Llangeitho and his wife Angharad in the 1330s, filled the last blank leaves. Daniel Huws called it the most valuable record of handwriting from the Welsh Middle Ages.[[cite:huws-hmc]]",
], cy=[
    "## Wedi’i gael mewn wardrob",
    "Yn 1910 daeth y llyfr i’r golwg yn Hendregadredd, tŷ ger Porthmadog, wedi’i gael, meddid, ‘yn wardrob hen lanc mewn ystafell wely segur’.[[cite:nlw-hendregadredd,huws-hmc]] Bu unwaith yn llyfrgell Robert Vaughan yn yr Hengwrt, ond yn y ddeunawfed ganrif, pan esgeuluswyd y llyfrgell honno’n fawr, fe’i benthyciwyd, os nad ei ddwyn, ac ni ddaeth yn ôl.[[cite:huws-hmc]]",
    "## Llyfr a wnaed mewn tri cham",
    "Tua 1300 neilltuodd casglwr, y mae ysgolheigion yn ei alw’n Alpha, ei blygion ei hun i bob un o Feirdd y Tywysogion, o Feilyr, bardd Gruffudd ap Cynan, hyd 1282. Llanwodd copïwyr eraill hwy yn y chwarter canrif nesaf, ac yn ddiweddarach llanwodd ugain arall y dail gwag olaf, ar aelwyd leyg yr oedd ei cherddi i Ieuan Llwyd ab Ieuan o Langeitho a’i wraig Angharad yn y 1330au. Galwodd Daniel Huws ef y cofnod mwyaf gwerthfawr o lawysgrifen Oesoedd Canol Cymru.[[cite:huws-hmc]]",
])

ADD["llandaf"] = dict(en=[
    "## The figure on the cover",
    "The book is bound in oak boards, and on its cover is a bronze figure in high relief. An old catalogue of the Hengwrt books in the 1650s called it ‘Teilio’s picture in brass on the lid’, and John Gwenogvryn Evans too thought it more likely Teilo than Christ, holding a book that may stand for Teilo’s Book, the old name of the manuscript. Robert Davies of Llanerch and Gwysaney had the book rebound in 1696, and the date is set in small brass nails on its cover.[[cite:g04-evans-llandav-pref]]",
    "## Braint Teilo and the scholars",
    "Braint Teilo, the Privilege of Teilo, is written in Welsh, and John Gwenogvryn Evans held that no one in Geoffrey of Monmouth’s day could have written the Welsh of it, or of the boundaries of the lands. Evans printed The Text of the Book of Llan Dâv between 1890 and 1893, with John Rhys reading the original beside him.[[cite:g07-evans-llandav,g04-evans-llandav-pref]]",
], cy=[
    "## Y ddelw ar y clawr",
    "Mae’r llyfr wedi’i rwymo mewn byrddau derw, ac ar ei glawr mae delw efydd mewn cerfwedd uchel. Galwodd hen gatalog o lyfrau Hengwrt yn y 1650au hi’n ‘Teilio’s picture in brass on the lid’, ac roedd John Gwenogvryn Evans yntau’n credu mai Teilo yn hytrach na Christ oedd hi, yn dal llyfr a all fod yn arwydd o Lyfr Teilo, hen enw’r llawysgrif. Ailrwymwyd y llyfr i Robert Davies o Lannerch a Gwysane yn 1696, a gosodwyd y dyddiad mewn hoelion pres bach ar ei glawr.[[cite:g04-evans-llandav-pref]]",
    "## Braint Teilo a’r ysgolheigion",
    "Mae Braint Teilo wedi’i ysgrifennu yn Gymraeg, a daliai John Gwenogvryn Evans na allai neb yn oes Sieffre o Fynwy fod wedi ysgrifennu ei Chymraeg, na Chymraeg ffiniau’r tiroedd. Argraffodd Evans The Text of the Book of Llan Dâv rhwng 1890 a 1893, gyda John Rhys yn darllen y gwreiddiol wrth ei ochr.[[cite:g07-evans-llandav,g04-evans-llandav-pref]]",
])

ADD["historia"] = dict(en=[
    "## The twelve battles of Arthur",
    "In chapter 56 Arthur is the dux bellorum, the leader in battle, and his twelve battles are named: at the mouth of the Glein, four on the Dubglas in Linnuis, on the Bassas, in the forest of Celidon, at the fort of Guinnion, at the City of the Legion, on the Tribruit, on Mount Agned, and at Mount Badon, where 960 men fell in one charge.[[cite:g10-hb-fordham]]",
    "## The wonders of Britain",
    "With the History travel the Mirabilia, the Wonders of Britain. One is in the region called Buellt: the print of the paw of Arthur’s hound Cabal, left on a stone when he hunted the boar Troynt, under a cairn that Arthur raised and called Carn Cabal. Another wonder is a tomb in Ercing.[[cite:g10-hb-fordham]]",
], cy=[
    "## Deuddeg brwydr Arthur",
    "Ym mhennod 56 Arthur yw’r dux bellorum, yr arweinydd mewn brwydr, ac enwir ei ddeuddeg brwydr: yn aber y Glein, pedair ar y Dubglas yn Linnuis, ar y Bassas, yng nghoed Celidon, yng nghaer Guinnion, yn Ninas y Lleng, ar y Tribruit, ar Fynydd Agned, ac ar Fynydd Baddon, lle cwympodd 960 o wŷr mewn un rhuthr.[[cite:g10-hb-fordham]]",
    "## Rhyfeddodau Prydain",
    "Gyda’r Hanes daw’r Mirabilia, Rhyfeddodau Prydain. Mae un yn y wlad a elwir Buellt: ôl pawen Cabal, ci Arthur, a adawyd ar garreg pan oedd yn hela’r baedd Troynt, dan garnedd a gododd Arthur ac a alwodd yn Garn Cabal. Rhyfeddod arall yw bedd yn Erging.[[cite:g10-hb-fordham]]",
])

ADD["annales"] = dict(en=[
    "## The Whitland chronicle",
    "Another chronicle of the same family was put together at the Cistercian abbey of Whitland in the later 1200s, and it is kept today in Exeter Cathedral Library. It is the Cronica de Wallia, and it covers the years 1190 to 1266. A further version, ending in 1286, was probably compiled at Neath Abbey.[[cite:g10-mw-whitland,g10-mw-neath]]",
    "## In print",
    "John Williams ab Ithel printed the annals in the Rolls Series in 1860, and the oldest copy, from the Harleian manuscript 3859, was printed in Y Cymmrodor in 1888.[[cite:g10-lloyd1,g10-ac]]",
], cy=[
    "## Cronicl Hendy-gwyn",
    "Lluniwyd cronicl arall o’r un teulu yn abaty Sistersaidd Hendy-gwyn yn niwedd y 1200au, ac fe’i cedwir heddiw yn Llyfrgell Eglwys Gadeiriol Caerwysg. Y Cronica de Wallia yw hwnnw, ac mae’n cwmpasu’r blynyddoedd 1190 i 1266. Lluniwyd fersiwn arall, sy’n gorffen yn 1286, yn abaty Castell-nedd yn ôl pob tebyg.[[cite:g10-mw-whitland,g10-mw-neath]]",
    "## Mewn print",
    "Argraffodd John Williams ab Ithel yr anodau yng nghyfres y Rolls yn 1860, ac argraffwyd y copi hynaf, o lawysgrif Harley 3859, yn Y Cymmrodor yn 1888.[[cite:g10-lloyd1,g10-ac]]",
])

ADD["llandeilo"] = dict(en=[
    "## A great book of the gospels",
    "It has 236 leaves, written in Latin in the style of Lindisfarne. The art historian Peter Lord dates it to about 730, and other notes in its margins name lands within fifteen miles of Llandeilo Fawr.[[cite:g10-lichfieldlive-chad,g03-llandeilo-gospels,g11-lichfield-chad]]",
    "## Writing scratched in the vellum",
    "Its pages were flattened, treated and rebound in 1962, and it is usually on show in the Chapter House of Lichfield Cathedral. In 2010 Bill Endres of the University of Kentucky photographed every page, and in 2014 he came back to capture the faint writing scratched into the vellum with a stylus but no ink.[[cite:g10-uky-chad,g10-lichfieldlive-chad]]",
], cy=[
    "## Llyfr mawr yr efengylau",
    "Mae ganddo 236 o ddail, wedi’u hysgrifennu mewn Lladin yn null Lindisfarne. Dyddia’r hanesydd celf Peter Lord ef i tua 730, ac mae nodiadau eraill ar ei ymylon yn enwi tiroedd o fewn pymtheng milltir i Landeilo Fawr.[[cite:g10-lichfieldlive-chad,g03-llandeilo-gospels,g11-lichfield-chad]]",
    "## Ysgrifen wedi’i chrafu yn y memrwn",
    "Cafodd ei dudalennau eu gwastatáu, eu trin a’u hailrwymo yn 1962, ac fel arfer mae i’w weld yn Nhŷ’r Cabidwl yn Eglwys Gadeiriol Caerlwytgoed. Yn 2010 tynnodd Bill Endres o Brifysgol Kentucky lun o bob tudalen, ac yn 2014 daeth yn ôl i ddal yr ysgrifen wan a grafwyd yn y memrwn â phin heb inc.[[cite:g10-uky-chad,g10-lichfieldlive-chad]]",
])

ADD["juvencus"] = dict(en=[
    "## The scribes",
    "More than ten scribes worked on the book in Wales in the late ninth century and the century after. The main scribe had the Irish name Núadu, and another hid a Welsh name, Cymelliauc, in a code written in Greek letters.[[cite:g30-cul-juvencus]]",
    "## Ifor Williams and the englynion",
    "The two poems are known as the Juvencus Three and the Juvencus Nine, ‘Tri Englyn y Juvencus’ and ‘Naw Englyn y Juvencus’, the earliest pieces of verse in Old Welsh. Edward Lhuyd once cut the three from the margins, but they were found among his papers and put back, and since 2015 the whole book can be seen online in the Cambridge Digital Library.[[cite:g30-cul-juvencus]]",
], cy=[
    "## Y copïwyr",
    "Bu mwy na deg copïydd yn gweithio ar y llyfr yng Nghymru ddiwedd y nawfed ganrif a’r ganrif wedyn. Roedd gan y prif gopïydd yr enw Gwyddeleg Núadu, a chuddiodd un arall enw Cymraeg, Cymelliauc, mewn cod wedi’i ysgrifennu mewn llythrennau Groeg.[[cite:g30-cul-juvencus]]",
    "## Ifor Williams a’r englynion",
    "Gelwir y ddwy gerdd yn ‘Tri Englyn y Juvencus’ a ‘Naw Englyn y Juvencus’, y darnau cynharaf o farddoniaeth yn yr Hen Gymraeg. Torrodd Edward Lhuyd y tri englyn o’r ymylon unwaith, ond cafwyd hwy ymhlith ei bapurau a’u rhoi’n ôl, ac er 2015 gellir gweld y llyfr cyfan ar-lein yn Llyfrgell Ddigidol Caergrawnt.[[cite:g30-cul-juvencus]]",
])

ADD["laws"] = dict(en=[
    "## The law of the wife",
    "The law of Hywel looked after women. The first seven years of a marriage were counted a trial. After seven years a couple could part, and all they owned was split half and half, with the law laying down who got what, so that a wife would not be left with nothing.[[cite:g30-bbc-hywel2012]]",
    "## Aneurin Owen and the long life of the law",
    "Aneurin Owen printed the laws in 1841 as Ancient Laws and Institutes of Wales, with an English translation, and he was the first to tell apart their three families, of Gwynedd, Dyfed and Gwent. The laws of Hywel lasted in Wales until the middle of the 1500s, and about forty manuscripts of them survive at the National Library.[[cite:g05-dwb-aneurinowen,g30-bbc-hywel2012]]",
], cy=[
    "## Cyfraith y wraig",
    "Roedd cyfraith Hywel yn gofalu am fenywod. Cyfrifid saith mlynedd gyntaf priodas yn gyfnod prawf. Wedi saith mlynedd gallai pâr wahanu, a rhennid popeth a oedd ganddynt hanner a hanner, gyda’r gyfraith yn pennu pwy a gâi beth, fel na fyddai gwraig yn cael ei gadael heb ddim.[[cite:g30-bbc-hywel2012]]",
    "## Aneurin Owen a hir oes y gyfraith",
    "Argraffodd Aneurin Owen y cyfreithiau yn 1841 fel Ancient Laws and Institutes of Wales, gyda chyfieithiad Saesneg, a fe oedd y cyntaf i wahaniaethu rhwng eu tri theulu, Gwynedd, Dyfed a Gwent. Parhaodd cyfraith Hywel yng Nghymru hyd ganol y 1500au, ac mae tua deugain llawysgrif ohoni wedi goroesi yn y Llyfrgell Genedlaethol.[[cite:g05-dwb-aneurinowen,g30-bbc-hywel2012]]",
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
    "The chronicle begins in 681, the year of the great mortality, when Cadwaladr died at Rome, and one copy runs on to 1332. Its first entries are short, with deaths, plagues, an earthquake and a moon turned to blood; later they grow full and rich. Under 768 it records how the Easter of the Britons was changed at the command of Elfodd, a man of God.[[cite:g30-brut-ithel]]",
    "## Strata Florida",
    "The chronicle follows above all the rulers of Gwynedd, Powys and Deheubarth, with news of the Saxons, Ireland, Brittany and France. It is the Welsh translation of a lost Latin chronicle of the princes, and its editor, John Williams ab Ithel, judged from the chronicle itself that it was kept at the abbey of Strata Florida.[[cite:nlw-chronicle,g30-brut-ithel]]",
], cy=[
    "## Beth mae’r cronicl yn ei nodi",
    "Mae’r cronicl yn dechrau yn 681, blwyddyn y farwolaeth fawr, pan fu farw Cadwaladr yn Rhufain, ac mae un copi’n rhedeg hyd 1332. Mae ei gofnodion cyntaf yn fyr, gyda marwolaethau, pla, daeargryn a lleuad wedi troi’n waed; yn ddiweddarach maent yn llawn a chyfoethog. Dan 768 mae’n cofnodi sut y newidiwyd Pasg y Brytaniaid drwy orchymyn Elfodd, gŵr Duw.[[cite:g30-brut-ithel]]",
    "## Ystrad Fflur",
    "Mae’r cronicl yn dilyn rheolwyr Gwynedd, Powys a Deheubarth yn anad dim, gyda newyddion am y Saeson, Iwerddon, Llydaw a Ffrainc. Cyfieithiad Cymraeg yw o gronicl Lladin coll am y tywysogion, a barnodd ei olygydd, John Williams ab Ithel, o’r cronicl ei hun mai yn abaty Ystrad Fflur y’i cadwyd.[[cite:nlw-chronicle,g30-brut-ithel]]",
])

ADD["brut-brenhinedd"] = dict(en=[
    "## Nine early copies",
    "Geoffrey’s History was soon turned into Welsh as Brut y Brenhinedd, by three different translators, and nine Welsh copies older than the end of the fourteenth century survive. One of the oldest, Llanstephan 1 in the National Library, was written in the second quarter of the 1200s by three scribes of the same school, and the hand of one of them also forms part of Peniarth 44; it holds the earliest copy of the tale of Lludd and Llefelys. Later the Brut was copied into the Red Book of Hergest and the Black Book of Basingwerk.[[cite:g07-dwb-geoffrey,nlw-llst1,g01-guest-lludd,g11-rhyddiaith-redbook,nlw-basingwerk]]",
    "## Into print",
    "The Brut was printed in the Myvyrian Archaiology in 1801, Peter Roberts put it into English as The Chronicles of the Kings of Britain in 1811, and Henry Lewis edited Brut Dingestow in 1942.[[cite:pv-myfyr-dwb,g30-dwb-proberts,g30-dwb-hlewis]]",
], cy=[
    "## Naw copi cynnar",
    "Trowyd Hanes Sieffre yn fuan i’r Gymraeg fel Brut y Brenhinedd, gan dri chyfieithydd gwahanol, ac erys naw copi Cymraeg sy’n hŷn na diwedd y bedwaredd ganrif ar ddeg. Un o’r hynaf yw Llansteffan 1 yn y Llyfrgell Genedlaethol, a ysgrifennwyd yn ail chwarter y 1200au gan dri chopïydd o’r un ysgol, ac mae llaw un ohonynt hefyd yn rhan o Peniarth 44; ynddo mae’r copi cynharaf o chwedl Lludd a Llefelys. Yn ddiweddarach copïwyd y Brut i Lyfr Coch Hergest a Llyfr Du Basing.[[cite:g07-dwb-geoffrey,nlw-llst1,g01-guest-lludd,g11-rhyddiaith-redbook,nlw-basingwerk]]",
    "## I brint",
    "Argraffwyd y Brut yn y Myvyrian Archaiology yn 1801, rhoddodd Peter Roberts ef yn Saesneg fel The Chronicles of the Kings of Britain yn 1811, a golygodd Henry Lewis Brut Dingestow yn 1942.[[cite:pv-myfyr-dwb,g30-dwb-proberts,g30-dwb-hlewis]]",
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
    "## From Hengwrt to Peniarth",
    "Old books such as the Black Book of Carmarthen and the Book of Taliesin were kept first at Hengwrt, where Robert Vaughan bought the Book of Taliesin for his library, and then at Peniarth with W. W. E. Wynne. In 1898 Sir John Williams bought the right to the great Peniarth collection, meaning to give it to a National Library if the Library were placed at Aberystwyth. Aberystwyth was chosen in 1905, and in January 1909 he handed over the Peniarth manuscripts.[[cite:pi-sjw-dwb,g03-nlw-black,g10-mj-taliesin]]",
    "## The Hengwrt Chaucer",
    "The Hengwrt Chaucer is the earliest surviving copy of the Canterbury Tales. In 2004 Professor Linne Mooney identified its scribe as Adam Pinkhurst, a London scrivener, from the oath he signed on joining the Scriveners’ Company in the 1390s. The same Adam wrote the Ellesmere manuscript, and Chaucer himself, in a short poem, chided his scribe Adam for careless copying.[[cite:g30-ap-pinkhurst,g30-mooney-speculum]] This manuscript of the Canterbury Tales by Geoffrey Chaucer, the best-known English poet of the Middle Ages, is on UNESCO’s UK Memory of the World Register.[[cite:g22-walescom-nlw]]",
], cy=[
    "## O’r Hengwrt i Beniarth",
    "Cedwid hen lyfrau fel Llyfr Du Caerfyrddin a Llyfr Taliesin yn gyntaf yn yr Hengwrt, lle prynodd Robert Vaughan Lyfr Taliesin i’w lyfrgell, ac yna ym Mheniarth gyda W. W. E. Wynne. Yn 1898 prynodd Syr John Williams yr hawl i gasgliad mawr Peniarth, gyda’r bwriad o’i roi i Lyfrgell Genedlaethol pe gosodid y Llyfrgell yn Aberystwyth. Dewiswyd Aberystwyth yn 1905, ac ym mis Ionawr 1909 trosglwyddodd lawysgrifau Peniarth.[[cite:pi-sjw-dwb,g03-nlw-black,g10-mj-taliesin]]",
    "## Chaucer Hengwrt",
    "Chaucer Hengwrt yw’r copi hynaf sydd wedi goroesi o Chwedlau Caergaint. Yn 2004 dangosodd yr Athro Linne Mooney mai Adam Pinkhurst, ysgrifwr o Lundain, oedd ei gopïydd, o’r llw a lofnododd wrth ymuno â Chwmni’r Ysgrifwyr yn y 1390au. Yr un Adam a ysgrifennodd lawysgrif Ellesmere, ac mewn cerdd fer ceryddodd Chaucer ei hun ei gopïydd Adam am ei gopïo diofal.[[cite:g30-ap-pinkhurst,g30-mooney-speculum]] Mae’r llawysgrif hon o Chwedlau Caergaint gan Geoffrey Chaucer, bardd Saesneg enwocaf yr Oesoedd Canol, ar Gofrestr Cof y Byd UNESCO y Deyrnas Unedig.[[cite:g22-walescom-nlw]]",
])

ADD["yny"] = dict(en=[
    "## Seventeen leaves",
    "It is a small quarto of seventeen leaves, printed by Edward Whitchurch, whose printer’s mark is in it. The book does not name its maker, but Bishop Richard Davies named Sir John Prise in his preface to the New Testament of 1567. Its calendar gives the farmer’s work month by month and the rules for finding Easter, and in 1902 Principal J. H. Davies published a careful copy of it.[[cite:bk-yny-nlw]]",
    "## Sir John Prise, defender of Britain’s story",
    "Prise was made secretary of the affairs of the Crown in Wales and the Marches in 1540, was knighted in 1547 and became a member of the Council in the Marches in 1551. His Historiae Britannicae Defensio, published by his son in 1573, defended the history of Brutus and of King Arthur against Polydore Vergil, and his Description of Wales was printed in David Powel’s Historie of Cambria in 1584.[[cite:pt-price-dwb]]",
], cy=[
    "## Dwy ddalen ar bymtheg",
    "Cwarto bach o ddwy ddalen ar bymtheg yw’r llyfr, a argraffwyd gan Edward Whitchurch, y mae ei nod argraffydd ynddo. Nid yw’r llyfr yn enwi ei wneuthurwr, ond enwodd yr Esgob Richard Davies Syr Siôn Prys yn ei ragair i Destament Newydd 1567. Mae ei galendr yn rhoi gwaith y ffermwr fesul mis a’r rheolau i ganfod y Pasg, ac yn 1902 cyhoeddodd y Prifathro J. H. Davies gopi gofalus ohono.[[cite:bk-yny-nlw]]",
    "## Syr Siôn Prys, amddiffynnwr hanes Prydain",
    "Gwnaed Prys yn ysgrifennydd materion y Goron yng Nghymru a’r Gororau yn 1540, fe’i hurddwyd yn farchog yn 1547 a daeth yn aelod o Gyngor y Gororau yn 1551. Amddiffynnodd ei Historiae Britannicae Defensio, a gyhoeddwyd gan ei fab yn 1573, hanes Brutus a’r Brenin Arthur yn erbyn Polydore Vergil, ac argraffwyd ei Ddisgrifiad o Gymru yn Historie of Cambria David Powel yn 1584.[[cite:pt-price-dwb]]",
])

ADD["testament"] = dict(en=[
    "## The work of 1567",
    "Salesbury’s first Welsh scripture was Kynniver llith a ban, printed in 1551, the lessons of the Communion service. After the law of 1563 he was invited to help Richard Davies, bishop of St Davids, and the Prayer Book and the New Testament were published in 1567. Salesbury did the greater part, translating the Prayer Book and all the New Testament except Revelation, which was the work of Thomas Huet, and five letters translated by Richard Davies.[[cite:pt-sales-dwb]]",
], cy=[
    "## Gwaith 1567",
    "Ysgrythur Gymraeg gyntaf Salesbury oedd Kynniver llith a ban, a argraffwyd yn 1551, llithoedd gwasanaeth y Cymun. Wedi deddf 1563 fe’i gwahoddwyd i gynorthwyo Richard Davies, esgob Tyddewi, a chyhoeddwyd y Llyfr Gweddi a’r Testament Newydd yn 1567. Salesbury a wnaeth y rhan fwyaf, gan gyfieithu’r Llyfr Gweddi a’r Testament Newydd i gyd ac eithrio’r Datguddiad, gwaith Thomas Huet, a phum epistol a gyfieithwyd gan Richard Davies.[[cite:pt-sales-dwb]]",
])

ADD["bible"] = dict(en=[
    "## The Bible of 1620",
    "The revised Bible of 1620 is remembered as the work of Bishop Richard Parry of St Asaph, though his brother-in-law Dr John Davies of Mallwyd did most of it, and much of the credit for the even and correct Welsh of that Bible is now given to Davies. No new Welsh Bible followed it for 368 years, until 1988, and since William Morgan’s Bible of 1588 the Welsh Bible has been seen as having done more than anything to keep the Welsh language alive.[[cite:k6-parry-dwb,pt-jdm-dwb,g26-walesonline-bible2004]]",
    "## New Bibles for a new age",
    "Y Beibl Cymraeg Newydd came out in 1988, four hundred years after Morgan, and a revised edition followed in 2004. beibl.net, in everyday Welsh, went online in 2002 and into print in 2015.[[cite:g26-walesonline-bible2004,g26-walesonline-apbeibl]]",
], cy=[
    "## Beibl 1620",
    "Cofir Beibl diwygiedig 1620 fel gwaith yr Esgob Richard Parry o Lanelwy, er mai ei frawd-yng-nghyfraith Dr John Davies o Fallwyd a wnaeth y rhan fwyaf ohono, a rhoddir i Davies heddiw lawer o’r clod am Gymraeg gyson a chywir y Beibl hwnnw. Ni ddaeth Beibl Cymraeg newydd ar ei ôl am 368 o flynyddoedd, hyd 1988, ac ers Beibl William Morgan yn 1588 ystyrir mai’r Beibl Cymraeg a wnaeth fwy na dim i gadw’r Gymraeg yn fyw.[[cite:k6-parry-dwb,pt-jdm-dwb,g26-walesonline-bible2004]]",
    "## Beiblau newydd i oes newydd",
    "Daeth Y Beibl Cymraeg Newydd allan yn 1988, bedwar can mlynedd wedi Morgan, a dilynodd argraffiad diwygiedig yn 2004. Aeth beibl.net, mewn Cymraeg bob dydd, ar-lein yn 2002 ac i brint yn 2015.[[cite:g26-walesonline-bible2004,g26-walesonline-apbeibl]]",
])

ADD["bardd-cwsc"] = dict(en=[
    "## The parson of Lasynys",
    "Ellis Wynne was born at Lasynys Fawr on 7 March 1671, went up to Jesus College, Oxford, in 1692, and was ordained priest in 1704, serving Llandanwg, Llanbedr and Llanfair. In 1701 he had already put Jeremy Taylor’s Holy Living into Welsh. He died on 13 July 1734 and lies beneath the altar at Llanfair.[[cite:pt-wynne-dwb,rv-wynne-dwb,k7-lasynys-cadw]]",
    "## Thirty-two editions",
    "By 1932 the Bardd Cwsc had appeared in at least thirty-two editions, and it has been put into English at least three times.[[cite:rv-wynne-dwb]]",
], cy=[
    "## Person Lasynys",
    "Ganwyd Ellis Wynne yn Lasynys Fawr ar 7 Mawrth 1671, aeth i Goleg Iesu, Rhydychen, yn 1692, ac fe’i hordeiniwyd yn offeiriad yn 1704, gan wasanaethu Llandanwg, Llanbedr a Llanfair. Yn 1701 roedd eisoes wedi rhoi Holy Living Jeremy Taylor yn Gymraeg. Bu farw ar 13 Gorffennaf 1734 ac mae’n gorwedd dan yr allor yn Llanfair.[[cite:pt-wynne-dwb,rv-wynne-dwb,k7-lasynys-cadw]]",
    "## Deuddeg argraffiad ar hugain",
    "Erbyn 1932 roedd y Bardd Cwsc wedi ymddangos mewn o leiaf deuddeg argraffiad ar hugain, ac fe’i rhoddwyd yn Saesneg o leiaf dair gwaith.[[cite:rv-wynne-dwb]]",
])

ADD["drych"] = dict(en=[
    "## The son of Pen-y-wenallt",
    "Theophilus Evans was the son of Charles Evans of Pen-y-wenallt, near Newcastle Emlyn, and was christened at Llandygwydd on 21 February 1693. He was ordained priest in 1718, held Llangammarch from 1738 and served St David’s, Llanfaes, in Brecon from 1739 until his death on 11 September 1767.[[cite:pt-theo-dwb]]",
    "## His other books and his heir",
    "Besides the Drych he wrote Llwybr hyffordd y plentyn bach, a guide for little children, and in English a History of Modern Enthusiasm in 1752. His grandson, Theophilus Jones, the historian of Brecknockshire, spent much of his boyhood at his grandfather’s home and inherited his historical papers.[[cite:g12-dwb-theo,pt-theo-dwb,g12-dwb-theojones]]",
], cy=[
    "## Mab Pen-y-wenallt",
    "Mab Charles Evans o Ben-y-wenallt, ger Castellnewydd Emlyn, oedd Theophilus Evans, ac fe’i bedyddiwyd yn Llandygwydd ar 21 Chwefror 1693. Fe’i hordeiniwyd yn offeiriad yn 1718, cafodd Langamarch yn 1738, a gwasanaethodd Eglwys Dewi Sant, Llan-faes, yn Aberhonddu o 1739 hyd ei farw ar 11 Medi 1767.[[cite:pt-theo-dwb]]",
    "## Ei lyfrau eraill a’i etifedd",
    "Heblaw’r Drych ysgrifennodd Llwybr hyffordd y plentyn bach, a History of Modern Enthusiasm yn Saesneg yn 1752. Treuliodd ei ŵyr, Theophilus Jones, hanesydd Sir Frycheiniog, lawer o’i fachgendod yng nghartref ei daid, ac etifeddodd ei bapurau hanes.[[cite:g12-dwb-theo,pt-theo-dwb,g12-dwb-theojones]]",
])

ADD["myvyrian"] = dict(en=[
    "## Three volumes",
    "The work grew out of the Gwyneddigion Society in London. Owain Myfyr, its guiding force, paid for it, and William Owen Pughe did almost all the work of preparing it for the press. Two large volumes, with the poetry of the Cynfeirdd and the Gogynfeirdd and the Bruts, came out in 1801, and a third in 1807.[[cite:pv-myfyr-dwb,pv-pughe-dwb]]",
    "## The edition of 1870",
    "Thomas Gee of Denbigh printed the Myvyrian again in one volume in 1870, with Aneurin Owen’s English translation of the laws of Hywel the Good and the old music of the Britons, and it can be read online today.[[cite:gg-myv]]",
], cy=[
    "## Tair cyfrol",
    "Tyfodd y gwaith o Gymdeithas y Gwyneddigion yn Llundain. Owain Myfyr, ei grym arweiniol, a dalodd amdano, a William Owen Pughe a wnaeth bron y cyfan o’r gwaith o’i baratoi i’r wasg. Daeth dwy gyfrol fawr, gyda barddoniaeth y Cynfeirdd a’r Gogynfeirdd a’r Brutiau, allan yn 1801, a thrydedd yn 1807.[[cite:pv-myfyr-dwb,pv-pughe-dwb]]",
    "## Argraffiad 1870",
    "Argraffodd Thomas Gee o Ddinbych y Myvyrian eto mewn un gyfrol yn 1870, gyda chyfieithiad Saesneg Aneurin Owen o gyfreithiau Hywel Dda a hen gerddoriaeth y Brytaniaid, a gellir ei ddarllen ar-lein heddiw.[[cite:gg-myv]]",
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
    "Lewys took his bardic name from the forest of Glyn Cothi, within which he was probably born, perhaps at Pwllcynbyd in the parish of Llanybydder, and he was also known as Llywelyn y Glyn. About 230 of his poems survive, and few poets have spread their praise so widely over Wales.[[cite:pg-lewys-dwb]]",
    "## A poet of the Tudors",
    "In the Wars of the Roses he stood with Lancaster, and Jasper Tudor was his hero: for his loyalty to Jasper he became an outlaw after the battle of Mortimer’s Cross in 1461, and towards the end of his life his zeal for Jasper came back and prophecy grew in his poetry. His best work is in his poems to the gentry of Carmarthenshire, south Cardiganshire and Radnorshire. He had a son, John, who died at the age of five, and there is a tradition that the poet was buried at Abergwili.[[cite:pg-lewys-dwb]]",
], cy=[
    "## Bardd Glyn Cothi",
    "Cymerodd Lewys ei enw barddol o fforest Glyn Cothi, ac yno, yn ôl pob tebyg, y’i ganed, efallai ym Mhwllcynbyd ym mhlwyf Llanybydder, ac fe’i gelwid hefyd yn Llywelyn y Glyn. Erys tua 230 o’i gerddi, a phrin fod bardd a daenodd ei fawl mor eang dros Gymru.[[cite:pg-lewys-dwb]]",
    "## Bardd y Tuduriaid",
    "Yn Rhyfeloedd y Rhosynnau safodd gyda Lancaster, a Siasbar Tudur oedd ei arwr: am ei ffyddlondeb i Siasbar aeth yn herwr wedi brwydr Mortimer’s Cross yn 1461, a thua diwedd ei oes adfywiodd ei sêl dros Siasbar a thyfodd y daroganau yn ei farddoniaeth. Mae ei waith gorau yn ei gerddi i foneddigion Sir Gaerfyrddin, de Sir Aberteifi a Sir Faesyfed. Roedd ganddo fab, Siôn, a fu farw yn bump oed, ac mae traddodiad i’r bardd gael ei gladdu yn Abergwili.[[cite:pg-lewys-dwb]]",
])

ADD["gwyn-hergest"] = dict(en=[
    "## The poet’s own hand",
    "Lewys Glyn Cothi is said to have written most of the White Book of Hergest himself, and he also wrote a few columns of the Red Book of Hergest. His books show that he knew heraldry as well as poetry: Peniarth 109, a book of his poems written in the 1470s, holds 106 of them, with the arms of the noble families of Wales.[[cite:pg-lewys-dwb,nlw-lewys]]",
], cy=[
    "## Llaw’r bardd ei hun",
    "Dywedir mai Lewys Glyn Cothi ei hun a ysgrifennodd y rhan fwyaf o Lyfr Gwyn Hergest, ac ysgrifennodd hefyd ychydig golofnau o Lyfr Coch Hergest. Dengys ei lyfrau ei fod yn deall herodraeth yn ogystal â barddoniaeth: mae Peniarth 109, llyfr o’i gerddi a ysgrifennwyd yn y 1470au, yn dal 106 ohonynt, gydag arfau teuluoedd bonheddig Cymru.[[cite:pg-lewys-dwb,nlw-lewys]]",
])

ADD["ricemarch-psalter"] = dict(en=[
    "## Sulien the teacher",
    "Sulien, the father of the family, was born at Llanbadarn Fawr. After long study in the schools of Wales, five years in Scotland and thirteen in Ireland, he came home to Ceredigion and won great fame as a teacher. He was twice bishop of St Davids, from 1072 or 1073 to 1078 and again from 1080 to 1085, and he died in 1091, aged eighty. He guided the learning of his four sons, Rhygyfarch, Arthen, Daniel and Ieuan, and in the eleventh century Llanbadarn was a noted centre of learning under Sulien and his sons.[[cite:pk-sulien-dwb,g11-lloyd-church,g11-cadw-llanbadarn]]",
], cy=[
    "## Sulien yr athro",
    "Ganed Sulien, tad y teulu, yn Llanbadarn Fawr. Wedi astudio’n hir yn ysgolion Cymru, bum mlynedd yn yr Alban a thair ar ddeg yn Iwerddon, daeth adref i Geredigion ac ennill bri mawr fel athro. Bu’n esgob Tyddewi ddwywaith, o 1072 neu 1073 hyd 1078 ac eto o 1080 hyd 1085, a bu farw yn 1091, yn bedwar ugain oed. Ef a lywiodd addysg ei bedwar mab, Rhygyfarch, Arthen, Daniel ac Ieuan, ac yn yr unfed ganrif ar ddeg roedd Llanbadarn yn ganolfan dysg nodedig dan Sulien a’i feibion.[[cite:pk-sulien-dwb,g11-lloyd-church,g11-cadw-llanbadarn]]",
])

ADD["de-trinitate"] = dict(en=[
    "## Rhygyfarch, the elder brother",
    "Ieuan’s elder brother Rhygyfarch, the eldest of Sulien’s four sons, was born in 1056 or 1057. His chief work was the Latin Life of Saint David, probably written about 1090, which showed St Davids to be the mother church of Wales, owing nothing to Canterbury; the earliest version of the Life in Welsh is in the Book of the Anchorite of Llanddewi Brefi, of 1346. He also wrote the Latin verses on the psalter, De psalterio, in which he names his brother Ieuan as the book’s illuminator. He died in 1099, in his forty-third year.[[cite:ki-rhyg-dwb,g29-dwb-dewi,k3-gameson]]",
], cy=[
    "## Rhygyfarch, y brawd hŷn",
    "Ganed Rhygyfarch, brawd hŷn Ieuan a’r hynaf o bedwar mab Sulien, yn 1056 neu 1057. Ei brif waith oedd Buchedd Ladin Dewi Sant, a ysgrifennwyd tua 1090 yn ôl pob tebyg, a ddangosai mai Tyddewi oedd mam-eglwys Cymru, heb fod yn ddyledus i Gaergaint; mae’r fersiwn cynharaf o’r Fuchedd yn Gymraeg yn Llyfr Ancr Llanddewibrefi, o 1346. Ysgrifennodd hefyd y penillion Lladin ar y sallwyr, De psalterio, lle mae’n enwi ei frawd Ieuan yn addurnwr y llyfr. Bu farw yn 1099, yn ei dair a deugeinfed flwyddyn.[[cite:ki-rhyg-dwb,g29-dwb-dewi,k3-gameson]]",
])

ADD["peniarth-17"] = dict(en=[
    "## First written in Latin",
    "The Welsh History is a translation. Its first form was a Latin Life of Gruffudd, Vita Griffini Filii Conani, which was long thought lost, and in 2012 Paul Russell published a critical edition of the Latin with an English translation facing it. The Welsh was edited, with an English translation, by Arthur Jones in 1910.[[cite:g04-uwp-vita,g30-jones-hgk1910]]",
], cy=[
    "## Yn Lladin gyntaf",
    "Cyfieithiad yw’r Historia Cymraeg. Ei ffurf gyntaf oedd Buchedd Ladin Gruffudd, Vita Griffini Filii Conani, y tybid ers tro ei bod ar goll, ac yn 2012 cyhoeddodd Paul Russell olygiad beirniadol o’r Lladin gyda chyfieithiad Saesneg gyferbyn. Golygwyd y Gymraeg, gyda chyfieithiad Saesneg, gan Arthur Jones yn 1910.[[cite:g04-uwp-vita,g30-jones-hgk1910]]",
])

ADD["peniarth-16"] = dict(en=[
    "## The scholar of the Triads",
    "The Triads were brought to the world by Rachel Bromwich, born on 30 July 1915. After Cambridge she went in 1938 to study under Sir Ifor Williams at Bangor, where she began her work on the Triads, and from 1945 until she retired in 1976 she taught at Cambridge. Her great work, Trioedd Ynys Prydein, first appeared in 1961, with a second edition in 1978 and a third in 2006, and it is one of the major works of Welsh scholarship of the twentieth century. She died at Aberystwyth on 15 December 2010.[[cite:g30-dwb-bromwich,g30-asnc-bromwich]]",
], cy=[
    "## Ysgolhaig y Trioedd",
    "Rachel Bromwich, a anwyd ar 30 Gorffennaf 1915, a ddaeth â’r Trioedd i sylw’r byd. Wedi Caergrawnt aeth yn 1938 i astudio dan Syr Ifor Williams ym Mangor, lle dechreuodd ar ei gwaith ar y Trioedd, ac o 1945 hyd ei hymddeoliad yn 1976 bu’n dysgu yng Nghaergrawnt. Ymddangosodd ei champwaith, Trioedd Ynys Prydein, gyntaf yn 1961, gydag ail argraffiad yn 1978 a thrydydd yn 2006, ac mae’n un o brif weithiau ysgolheictod Cymraeg yr ugeinfed ganrif. Bu farw yn Aberystwyth ar 15 Rhagfyr 2010.[[cite:g30-dwb-bromwich,g30-asnc-bromwich]]",
])

ADD["jesus-20"] = dict(en=[
    "## The Welsh college",
    "Jesus College was founded on 27 June 1571 by Elizabeth I, at the asking of Hugh Price of Brecon, and by 1600 its students were almost all Welsh: it has been known ever since as the Welsh college. Its Meyricke scholarships come from a gift of the early eighteenth century, and every year it keeps St David’s Day to mark its Welsh roots. Its manuscripts, the Red Book of Hergest among them, are now kept in the Bodleian Library.[[cite:g02-dwb-hughprice,g39-jesus-welsh,g26-vch-jesus,g26-jesus-about,g11-bodleian-redbook]]",
], cy=[
    "## Coleg y Cymry",
    "Sefydlwyd Coleg Iesu ar 27 Mehefin 1571 gan Elisabeth I, ar gais Hugh Price o Aberhonddu, ac erbyn 1600 roedd ei fyfyrwyr bron i gyd yn Gymry: fe’i gelwir byth er hynny yn goleg y Cymry. Daw ei ysgoloriaethau Meyricke o rodd ddechrau’r ddeunawfed ganrif, a bob blwyddyn mae’n cadw Gŵyl Dewi i nodi ei wreiddiau Cymreig. Cedwir ei lawysgrifau, a Llyfr Coch Hergest yn eu plith, bellach yn Llyfrgell Bodley.[[cite:g02-dwb-hughprice,g39-jesus-welsh,g26-vch-jesus,g26-jesus-about,g11-bodleian-redbook]]",
])

ADD["myddfai"] = dict(en=[
    "## Remembered at Myddfai",
    "The story of the lady of Llyn y Fan Fach was first noted by Richard Fenton when he visited the parish in 1809, and in 1841 William Rees of Tonn, Llandovery, wrote it down from three old people of the district; it was printed in 1861 as the preface to Meddygon Myddvai. In the porch of St Michael’s church at Myddfai a memorial still remembers David Jones, who died in 1719, and John Jones, who died in 1739, physicians of Myddfai.[[cite:g30-james-myddfai,g06-lb-myddfai]]",
], cy=[
    "## Cofio ym Myddfai",
    "Nodwyd stori arglwyddes Llyn y Fan Fach gyntaf gan Richard Fenton pan ymwelodd â’r plwyf yn 1809, ac yn 1841 ysgrifennodd William Rees o’r Tonn, Llanymddyfri, hi i lawr gan dri hen berson o’r ardal; fe’i hargraffwyd yn 1861 yn rhagair i Meddygon Myddvai. Ym mhorth Eglwys Sant Mihangel ym Myddfai mae cofeb yn dal i gofio David Jones, a fu farw yn 1719, a John Jones, a fu farw yn 1739, meddygon Myddfai.[[cite:g30-james-myddfai,g06-lb-myddfai]]",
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
