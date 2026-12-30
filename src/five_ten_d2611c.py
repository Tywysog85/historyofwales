"""Ten-minute top-ups, batch d2611c (26 November 2026): Owain Glyndŵr and Neanderthals at Pontnewydd.
Format as src/five_b8c.py; see the src/five.py docstring."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")

# ---------------------------------------------------------------- Owain Glyndŵr sources
_c("td2611c-iolo", ("Dictionary of Welsh Biography", "Y Bywgraffiadur"), "IOLO GOCH (c. 1325 – c. 1400), poet", _DWB,
   ("The older article (1959) says there are three cywyddau which Iolo sang to Owain Glyndŵr, and that the last of them cannot very well have been written later than 1386; the newer article by Dafydd Johnston names Owain among his prominent patrons, with the Penmynydd family, Sir Hywel y Fwyall and two bishops of St Asaph, and cites his picture of Owain’s court at Sycharth.",
    "Dywed yr erthygl hŷn (1959) fod tri chywydd a ganodd Iolo i Owain Glyndŵr, ac na ellid yn hawdd fod wedi canu’r olaf ohonynt yn ddiweddarach na 1386; mae’r erthygl newydd gan Dafydd Johnston yn enwi Owain ymhlith ei brif noddwyr, gyda theulu Penmynydd, Syr Hywel y Fwyall a dau esgob Llanelwy, ac yn sôn am ei ddarlun o lys Owain yn Sycharth."),
   "https://biography.wales/article/s14-IOLO-GOC-1320")

_c("td2611c-gllwyd", ("Dictionary of Welsh Biography", "Y Bywgraffiadur"), "GRUFFUDD LLWYD ap DAFYDD ab EINION LLYGLIW (fl. c. 1380–1410), a poet", _DWB,
   ("A native of the parish of Llangadfan, Montgomeryshire, nephew of the poet Hywel ab Einion Llygliw; he was entertained at some of the famous courts of his period; his work includes poems to Owain Glyndŵr, Sir David Hanmer, Owain ap Maredudd of Neuadd Wen and Hywel and Meurig Llwyd of Nannau, with love and religious poetry; Rhys Goch Eryri sang his elegy.",
    "Brodor o blwyf Llangadfan, Sir Drefaldwyn, nai i’r bardd Hywel ab Einion Llygliw; fe’i croesawyd yn rhai o lysoedd enwog ei gyfnod; mae ei waith yn cynnwys cerddi i Owain Glyndŵr, Syr Dafydd Hanmer, Owain ap Maredudd o’r Neuadd Wen a Hywel a Meurig Llwyd o Nannau, gyda chanu serch a chrefyddol; canodd Rhys Goch Eryri ei farwnad."),
   "https://biography.wales/article/s-GRUF-LLW-1380")

_c("td2611c-ifans", ("Rhiannon Ifans, 2000", "Rhiannon Ifans, 2000"), "Gwaith Gruffudd Llwyd a’r Llygliwiaid Eraill",
   ("Rhiannon Ifans (ed.), Cyfres Beirdd yr Uchelwyr 16, University of Wales Centre for Advanced Welsh and Celtic Studies, 2000",
    "Rhiannon Ifans (gol.), Cyfres Beirdd yr Uchelwyr 16, Canolfan Uwchefrydiau Cymreig a Cheltaidd Prifysgol Cymru, 2000"),
   ("The standard edition of Gruffudd Llwyd’s poems; its contents list two poems ‘I Owain Glyndŵr’, numbers 11 and 12.",
    "Yr argraffiad safonol o gerddi Gruffudd Llwyd; mae ei restr gynnwys yn nodi dwy gerdd ‘I Owain Glyndŵr’, rhifau 11 a 12."),
   "https://repository.uwtsd.ac.uk/id/eprint/2557/")

_c("td2611c-seal", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Seal impression: Owain Glyn Dwr Great Seal (92.76H/1)",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("A complete wax replica of both faces of the Great Seal, in use 1404–06, 91 mm across. On one face Owain sits under a Gothic canopy with a forked beard and a small coronet, a sceptre in his right hand, on a throne ending in dragons’ heads, his feet on two lions, with two angels holding up a mantle scattered with lions rampant; on the other he rides armed with sword and shield, the shield and the horse’s trapper bearing four lions rampant, the ancient arms of Gwynedd, which summed up Owain’s aspirations; his helmet bears a crown and a winged dragon; the legend includes ‘princeps wallie’.",
    "Atgynhyrchiad cwyr cyflawn o ddau wyneb y Sêl Fawr, a ddefnyddiwyd 1404–06, 91 mm ar draws. Ar un wyneb mae Owain yn eistedd dan ganopi Gothig gyda barf fforchog a choronig fach, teyrnwialen yn ei law dde, ar orsedd sy’n gorffen mewn pennau dreigiau, ei draed ar ddau lew, a dau angel yn dal mantell a llewod rhemp drosti; ar y llall mae’n marchogaeth yn arfog gyda chleddyf a tharian, a’r darian a gwisg y march yn dwyn pedwar llew rhemp, hen arfau Gwynedd, a grynhoai uchelgais Owain; ar ei helm mae coron a draig asgellog; mae’r arysgrif yn cynnwys ‘princeps wallie’."),
   "https://museum.wales/collections/online/object/c6b1a516-5cc0-3173-a5e9-5b764dd82af1")

_c("td2611c-folger", ("Folger Shakespeare Library", "Llyfrgell Shakespeare Folger"), "Henry IV, Part 1, Act 3, scene 1",
   ("William Shakespeare, Henry IV, Part 1, Folger Shakespeare edition (Barbara Mowat and Paul Werstine)",
    "William Shakespeare, Henry IV, Part 1, argraffiad Folger Shakespeare (Barbara Mowat a Paul Werstine)"),
   ("Glendower says that at his nativity the front of heaven was full of fiery shapes; he says ‘I can call spirits from the vasty deep’; he tells Hotspur he was trained up in the English court, where being young he framed to the harp many an English ditty lovely well and gave the tongue a helpful ornament; Mortimer calls him ‘a worthy gentleman, / Exceedingly well read and profited’, and goes on to praise his courage, his kindness and his generosity.",
    "Dywed Glendower fod wyneb y nef, adeg ei eni, yn llawn o ffurfiau tanllyd; dywed ‘I can call spirits from the vasty deep’; dywed wrth Hotspur iddo gael ei fagu yn y llys Seisnig, lle y cyfansoddodd i’r delyn, yn ifanc, lawer cân Saesneg hyfryd gan roi addurn i’r iaith; geilw Mortimer ef yn ‘a worthy gentleman, / Exceedingly well read and profited’, a mynd ymlaen i ganmol ei ddewrder, ei garedigrwydd a’i haelioni."),
   "https://www.folger.edu/explore/shakespeares-works/henry-iv-part-1/read/3/1/")

_c("td2611c-corwen", ("Denbighshire Free Press", "Denbighshire Free Press"), "Corwen celebrates Owain Glyndŵr Day",
   ("Denbighshire Free Press", "Denbighshire Free Press"),
   ("16 September, the anniversary of Owain’s proclamation as Prince of Wales in 1400, is kept every year as Owain Glyndŵr Day; the people of Corwen gathered beside the town’s statue and laid a wreath on his memorial, and Welsh flags and Glyndŵr flags were flown throughout the town; the life-size bronze statue of Owain on horseback, by Colin Spofforth, dates from 2007 and stands on an eight-ton plinth.",
    "Cedwir 16 Medi, dyddiad cyhoeddi Owain yn Dywysog Cymru yn 1400, bob blwyddyn yn Ddiwrnod Owain Glyndŵr; ymgasglodd pobl Corwen wrth gerflun y dref a gosod torch ar ei gofeb, a chwifiwyd baneri Cymru a baneri Glyndŵr drwy’r dref; mae’r cerflun efydd maint llawn o Owain ar gefn ei farch, gan Colin Spofforth, yn dyddio o 2007 ac yn sefyll ar blinth wyth tunnell."),
   "https://www.denbighshirefreepress.co.uk/news/18727900.corwen-celebrates-owain-glyndwr-day/")

_c("td2611c-spofforth", ("Colin Spofforth", "Colin Spofforth"), "Owain Glyndŵr, Corwen (2007)",
   ("Colin Spofforth, sculptor, portfolio", "Colin Spofforth, cerflunydd, portffolio"),
   ("The statue in Corwen, of 2007, is bronze on Welsh granite; Owain is mounted on a historically accurate steed, and the statue was put up after a four-year campaign by the sculptor and the community.",
    "Mae’r cerflun yng Nghorwen, o 2007, yn efydd ar wenithfaen Cymreig; mae Owain ar gefn march sy’n gywir yn hanesyddol, a chodwyd y cerflun wedi ymgyrch bedair blynedd gan y cerflunydd a’r gymuned."),
   "https://www.colinspofforth.com/portfolio-collections/my-portfolio/owain-glyndwr")

_c("td2611c-way", ("GOV.UK / Natural Resources Wales", "GOV.UK / Cyfoeth Naturiol Cymru"), "Glyndŵr’s Way National Trail",
   ("Visit a National Trail in Wales, GOV.UK", "Ymweld â Llwybr Cenedlaethol yng Nghymru, GOV.UK"),
   ("Glyndŵr’s Way is a 135-mile National Trail in mid-Wales between Knighton, Machynlleth and Welshpool, all in Powys, named after Owain Glyndŵr, Prince of Wales; it passes Llanidloes, Llanbrynmair, Llanwddyn and Meifod, and takes about nine days at some 15 miles a day; most walkers start at the town clock in Knighton and finish by the canal in Welshpool.",
    "Llwybr Cenedlaethol 135 milltir yng nghanolbarth Cymru yw Llwybr Glyndŵr, rhwng Trefyclo, Machynlleth a’r Trallwng, i gyd ym Mhowys, ac wedi’i enwi ar ôl Owain Glyndŵr, Tywysog Cymru; mae’n mynd heibio i Lanidloes, Llanbrynmair, Llanwddyn a Meifod, ac yn cymryd tua naw diwrnod ar ryw 15 milltir y dydd; mae’r rhan fwyaf yn cychwyn wrth gloc y dref yn Nhrefyclo ac yn gorffen wrth y gamlas yn y Trallwng."),
   "https://www.gov.uk/government/publications/visit-a-national-trail-in-wales/glyndwrs-way-national-trail")

# ---------------------------------------------------------------- Pontnewydd sources
_c("td2611c-island", ("Natural History Museum", "Amgueddfa Hanes Natur"), "The making of an island",
   ("Natural History Museum, London", "Amgueddfa Hanes Natur, Llundain"),
   ("About 950,000 years ago a broad land bridge joined south-east Britain to mainland Europe; about 400,000 years ago early Neanderthals colonised Britain, and over the next 350,000 years they retreated and returned as temperatures changed; by about 125,000 years ago Britain was cut off and the Neanderthals did not make it in time, leaving Britain deserted by humans; about 60,000 years ago Neanderthals returned, and within 20,000 years Homo sapiens arrived; Chris Stringer says changing climates were a major driving force.",
    "Tua 950,000 o flynyddoedd yn ôl roedd pont dir lydan yn cysylltu de-ddwyrain Prydain â thir mawr Ewrop; tua 400,000 o flynyddoedd yn ôl daeth Neanderthaliaid cynnar i Brydain, a thros y 350,000 o flynyddoedd nesaf ciliasant a dychwelyd wrth i’r tymheredd newid; erbyn tua 125,000 o flynyddoedd yn ôl roedd Prydain wedi’i thorri i ffwrdd ac ni lwyddodd y Neanderthaliaid i gyrraedd mewn pryd, gan adael Prydain heb bobl; tua 60,000 o flynyddoedd yn ôl dychwelodd y Neanderthaliaid, ac o fewn 20,000 o flynyddoedd cyrhaeddodd Homo sapiens; dywed Chris Stringer mai’r hinsawdd newidiol oedd un o’r prif ysgogiadau."),
   "https://www.nhm.ac.uk/discover/the-making-of-an-island.html")

_c("td2611c-who", ("Natural History Museum", "Amgueddfa Hanes Natur"), "Who were the Neanderthals?",
   ("Natural History Museum, London", "Amgueddfa Hanes Natur, Llundain"),
   ("The best-known Neanderthals lived between about 130,000 and 40,000 years ago, and the earliest Neanderthal-like fossils are about 430,000 years old; they ranged from Portugal and Wales in the west to the Altai Mountains of Siberia in the east; their short, stocky build suited the cold; late Neanderthal brains ranged from at least 1,200 to 1,750 cubic centimetres; they developed the Levallois technique around 300,000 years ago and could make fire from at least 200,000 years ago; some looked after their sick and buried their dead, and they made jewellery from eagle talons; the latest evidence is about 40,000 years old; many people today have inherited around 2% Neanderthal DNA.",
    "Roedd y Neanderthaliaid mwyaf adnabyddus yn byw rhwng tua 130,000 a 40,000 o flynyddoedd yn ôl, ac mae’r ffosilau cynharaf tebyg i Neanderthaliaid tua 430,000 oed; roeddent yn crwydro o Bortiwgal a Chymru yn y gorllewin hyd fynyddoedd Altai yn Siberia yn y dwyrain; roedd eu cyrff byr, cydnerth yn gweddu i’r oerfel; roedd ymennydd y Neanderthaliaid diweddar rhwng o leiaf 1,200 a 1,750 centimetr ciwbig; datblygwyd dull Levallois tua 300,000 o flynyddoedd yn ôl a gallent gynnau tân ers o leiaf 200,000 o flynyddoedd; gofalai rhai am eu cleifion a chladdu eu meirw, a gwnaent emau o grafangau eryrod; mae’r dystiolaeth olaf tua 40,000 oed; mae llawer o bobl heddiw wedi etifeddu tua 2% o DNA Neanderthal."),
   "https://www.nhm.ac.uk/discover/who-were-the-neanderthals.html")

_c("td2611c-maxilla", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Lower Palaeolithic Neanderthal maxilla (83.107H/5)",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("A fragment of the right upper jaw of a Neanderthal child, with its teeth, about 230,000 years old, from Pontnewydd Cave, St Asaph; bone and tooth, 21.1 mm long, 29.7 mm wide, 23.7 mm thick, weighing 6.8 g; excavated in 1982 and given to the museum on 11 October 1983; the catalogue describes the teeth as those of an eight-year-old Neanderthal boy.",
    "Darn o ên uchaf dde plentyn Neanderthal, gyda’i ddannedd, tua 230,000 oed, o Ogof Bontnewydd, Llanelwy; asgwrn a dant, 21.1 mm o hyd, 29.7 mm o led, 23.7 mm o drwch, yn pwyso 6.8 g; cloddiwyd yn 1982 a’i roi i’r amgueddfa ar 11 Hydref 1983; mae’r catalog yn disgrifio’r dannedd fel rhai bachgen Neanderthal wyth oed."),
   "https://museum.wales/collections/online/object/627c8e9b-40ee-3a8d-bac8-0c063363c480")

_c("td2611c-paviland", ("Antiquity, 2001", "Antiquity, 2001"),
   "Review of Stephen Aldhouse-Green (ed.), Paviland Cave and the ‘Red Lady’: a definitive report",
   ("Antiquity (Cambridge University Press)", "Antiquity (Gwasg Prifysgol Caergrawnt)"),
   ("The report, edited by Stephen Aldhouse-Green, was published in Bristol by Western Academic & Specialist Press in 2000, with xli + 314 pages, 132 figures and 122 tables; over forty radiocarbon dates show the site’s importance for the period from about 30,000 to 21,000 years ago.",
    "Cyhoeddwyd yr adroddiad, dan olygyddiaeth Stephen Aldhouse-Green, ym Mryste gan Western Academic & Specialist Press yn 2000, gyda xli + 314 o dudalennau, 132 o ffigurau a 122 o dablau; mae dros ddeugain o ddyddiadau radiocarbon yn dangos pwysigrwydd y safle i’r cyfnod rhwng tua 30,000 a 21,000 o flynyddoedd yn ôl."),
   "https://www.cambridge.org/core/journals/antiquity/article/stephen-aldhousegreen-ed-paviland-cave-and-the-red-lady-a-definitive-report-xli314-pages-132-figures-122-tables-2000-bristol-western-academic-specialist-press-0953541819-hardback-40/5E90CB7A9AD956C54F2FBD948F009E5E")

_c("td2611c-ubss", ("UBSS Proceedings", "Trafodion UBSS"), "Review of Paviland Cave and the ‘Red Lady’",
   ("Proceedings of the University of Bristol Spelaeological Society 22 (2), pp. 239–244", "Trafodion Cymdeithas Ogofeydd Prifysgol Bryste 22 (2), tt. 239–244"),
   ("The radiocarbon dates for the report were made by the Oxford Radiocarbon Accelerator Unit: 45 for Goat’s Hole, the Paviland cave, and 8 for nearby Foxhole Cave.",
    "Gwnaed dyddiadau radiocarbon yr adroddiad gan Uned Gyflymydd Radiocarbon Rhydychen: 45 ar gyfer Twll yr Afr, ogof Paviland, ac 8 ar gyfer Ogof Foxhole gerllaw."),
   "https://ubss.org.uk/resources/proceedings/vol22/UBSS_Proc_22_2_239-244.pdf")

_c("td2611c-jacobi", ("Jacobi and Higham, 2008", "Jacobi a Higham, 2008"),
   "The ‘Red Lady’ ages gracefully: new ultrafiltration AMS determinations from Paviland",
   ("Roger Jacobi and Thomas Higham, Journal of Human Evolution 55 (2008)", "Roger Jacobi a Thomas Higham, Journal of Human Evolution 55 (2008)"),
   ("New ultrafiltered radiocarbon dates show that the Paviland burial is, by a significant margin, the oldest of a group of ‘rich’ Mid-Upper Palaeolithic burials.",
    "Mae dyddiadau radiocarbon newydd wedi’u hidlo’n fân yn dangos mai claddedigaeth Paviland, o gryn dipyn, yw’r hynaf o grŵp o gladdedigaethau ‘cyfoethog’ canol Hen Oes Ddiweddar y Cerrig."),
   "https://pubmed.ncbi.nlm.nih.gov/18929395/")

_c("td2611c-thames", ("Thames & Hudson", "Thames & Hudson"), "Stephen Aldhouse-Green",
   ("Thames & Hudson, author page", "Thames & Hudson, tudalen awdur"),
   ("Stephen Aldhouse-Green was an archaeologist; among his publications are Pontnewydd Cave and Paviland Cave and the ‘Red Lady’, and with his wife Miranda Aldhouse-Green he wrote The Quest for the Shaman.",
    "Archaeolegydd oedd Stephen Aldhouse-Green; ymhlith ei gyhoeddiadau mae Pontnewydd Cave a Paviland Cave and the ‘Red Lady’, a chyda’i wraig Miranda Aldhouse-Green ysgrifennodd The Quest for the Shaman."),
   "https://www.thamesandhudson.com/blogs/authors/stephen-aldhouse-green")


# ---------------------------------------------------------------- Owain Glyndŵr
ADD["person:owain-glyndwr"] = dict(
    en=[
        "## The Poets Who Sang for Owain",
        "Long before his banners were raised in 1400, Owain’s name was already being carried through Wales by the poets who knew his hall. Iolo Goch, a poet of the Vale of Clwyd and one of the first masters of the cywydd, sang three cywyddau to Owain, and the last of them, in the judgement of the Dictionary of Welsh Biography, can hardly have been made later than 1386.[[cite:td2611c-iolo]] So Owain was being praised as a lord of ancient royal blood while he was still a young man at Glyndyfrdwy and Sycharth.",
        "Iolo’s other patrons show the company Owain kept. They included two bishops of St Asaph, the Penmynydd family in Anglesey, and Sir Hywel y Fwyall, the constable of Criccieth Castle, and it is Iolo who has left the finest picture of Owain’s court at Sycharth.[[cite:td2611c-iolo]]",
        "A second great poet followed him. Gruffudd Llwyd ap Dafydd ab Einion Llygliw, from the parish of Llangadfan in Montgomeryshire, sang between about 1380 and 1410 and was welcomed at the famous courts of his day. Among his poems are poems to Owain Glyndŵr and to Sir David Hanmer, the father of Owain’s wife Margaret.[[cite:td2611c-gllwyd]] Two of his poems to Owain are printed in Rhiannon Ifans’s edition of his work, published in 2000 in the series of the Poets of the Nobility.[[cite:td2611c-ifans]]",
        "The poets carried Owain’s name from hall to hall across the land, so that when he was proclaimed prince, the gentry of Wales already knew the man and his line.",
        "-> person-gruffudd-llwyd-poet.html | Gruffudd Llwyd the poet, ap Dafydd ab Einion Llygliw",
        "!! place-sycharth",
        "## The Great Seal of a Prince",
        "A prince who sent his envoys to Paris and called parliaments of his own needed a seal worthy of his title, and Owain had a great one made. It was in use from 1404 to 1406, the years of the parliaments and the French alliance.[[cite:td2611c-seal]]",
        "On one face Owain sits in majesty under a Gothic canopy, with a forked beard and a small coronet, a cloak over his girdled robe and a sceptre in his right hand. His throne ends in the heads of dragons, his feet rest on two lions, and behind him two angels hold up a mantle scattered with lions rampant.[[cite:td2611c-seal]]",
        "On the other face he rides out in armour, sword in his right hand and shield in his left. The shield is quartered with a lion rampant in each quarter, and the same four lions are worked on the trapper of his horse; on his helmet are a crown and a winged dragon. The four lions rampant were the ancient arms of Gwynedd, and in the words of Amgueddfa Cymru they summed up Owain’s aspirations. Around the edge run the words ‘princeps wallie’, Prince of Wales.[[cite:td2611c-seal]]",
        "Amgueddfa Cymru keeps a full wax replica of both faces, 91 millimetres across, so that the seal of the last native Prince of Wales can still be seen in his own country.[[cite:td2611c-seal]]",
        "!! trea-seal-glyndwr",
        "## Owain on the Stage",
        "Two centuries after that seal was cut, Owain’s fame reached the London stage. In William Shakespeare’s play Henry IV, Part 1 he appears as ‘Owen Glendower’, a prince of mystery and learning. He tells his allies that at his birth ‘The front of heaven was full of fiery shapes’, and he declares, ‘I can call spirits from the vasty deep.’[[cite:td2611c-folger]]",
        "Shakespeare’s Owain is no rough prince. He reminds the hot-headed Hotspur that he was trained up in the English court, where as a young man he set many an English song to the harp, and so gave the English tongue ‘a helpful ornament’, a grace that Hotspur himself lacks.[[cite:td2611c-folger]]",
        "And it is Mortimer, his own son-in-law in the play as in life, who gives him the warmest words of all: ‘In faith, he is a worthy gentleman, / Exceedingly well read and profited’. He goes on to praise Owain’s courage, his kindness and his generosity.[[cite:td2611c-folger]]",
        "So the prince who held parliaments at Machynlleth and Harlech became one of the great figures of the English stage, and audiences have met him there ever since.",
        "## Remembering Owain Today",
        "The stage carried Owain’s name far beyond Wales, but at home his memory has never needed reviving. Every year 16 September, the anniversary of his proclamation as Prince of Wales in 1400, is kept as Owain Glyndŵr Day. In Corwen, close to Glyndyfrdwy where he was proclaimed, the people gather beside his statue, lay a wreath on his memorial and fly the flags of Wales and of Glyndŵr throughout the town.[[cite:td2611c-corwen]]",
        "The statue itself is a life-size bronze by the sculptor Colin Spofforth, put up in 2007 after a four-year campaign by the sculptor and the people of the town. It shows Owain on horseback in battle dress, on a horse true to his time, and it stands on Welsh granite.[[cite:td2611c-spofforth,td2611c-corwen]]",
        "His name also runs across the heart of Wales. Glyndŵr’s Way is a National Trail of 135 miles, named after Owain Glyndŵr, Prince of Wales. It runs from the town clock in Knighton by way of Llanidloes and Llanbrynmair to Machynlleth, the town of his parliament, and back east through Llanwddyn and Meifod to the canal at Welshpool, a walk of about nine days.[[cite:td2611c-way]]",
        "So the prince who was never captured is met today in the square at Corwen, on the hills of Powys, and in the poems that first sang his praise.",
    ],
    cy=[
        "## Y beirdd a ganodd i Owain",
        "Ymhell cyn codi ei faneri yn 1400 roedd enw Owain eisoes yn cael ei gludo drwy Gymru gan y beirdd a adwaenai ei neuadd. Canodd Iolo Goch, bardd o Ddyffryn Clwyd ac un o feistri cyntaf y cywydd, dri chywydd i Owain, ac ni ellid yn hawdd fod wedi canu’r olaf ohonynt yn ddiweddarach na 1386, yn ôl barn y Bywgraffiadur Cymreig.[[cite:td2611c-iolo]] Felly roedd Owain yn cael ei foli fel arglwydd o hen waed brenhinol pan oedd yn ŵr ifanc o hyd yng Nglyndyfrdwy a Sycharth.",
        "Mae noddwyr eraill Iolo yn dangos y cwmni a gadwai Owain. Yn eu plith roedd dau esgob Llanelwy, teulu Penmynydd ym Môn, a Syr Hywel y Fwyall, cwnstabl Castell Cricieth, ac Iolo a adawodd y darlun gorau o lys Owain yn Sycharth.[[cite:td2611c-iolo]]",
        "Dilynodd ail fardd mawr ef. Canai Gruffudd Llwyd ap Dafydd ab Einion Llygliw, o blwyf Llangadfan yn Sir Drefaldwyn, rhwng tua 1380 a 1410, a châi groeso yn llysoedd enwog ei ddydd. Ymhlith ei gerddi mae cerddi i Owain Glyndŵr ac i Syr Dafydd Hanmer, tad Marged, gwraig Owain.[[cite:td2611c-gllwyd]] Argraffwyd dwy o’i gerddi i Owain yn argraffiad Rhiannon Ifans o’i waith, a gyhoeddwyd yn 2000 yng Nghyfres Beirdd yr Uchelwyr.[[cite:td2611c-ifans]]",
        "Cludodd y beirdd enw Owain o neuadd i neuadd ar draws y wlad, fel bod uchelwyr Cymru eisoes yn adnabod y gŵr a’i linach pan gyhoeddwyd ef yn dywysog.",
        "-> person-gruffudd-llwyd-poet.html | Gruffudd Llwyd y bardd, ap Dafydd ab Einion Llygliw",
        "!! place-sycharth",
        "## Sêl Fawr tywysog",
        "Roedd ar dywysog a anfonai ei genhadon i Baris ac a alwai ei seneddau ei hun angen sêl a weddai i’w deitl, a gwnaed sêl fawr i Owain. Fe’i defnyddiwyd o 1404 hyd 1406, blynyddoedd y seneddau a’r gynghrair â Ffrainc.[[cite:td2611c-seal]]",
        "Ar un wyneb mae Owain yn eistedd yn ei fawredd dan ganopi Gothig, gyda barf fforchog a choronig fach, mantell dros ei wisg wregysog a theyrnwialen yn ei law dde. Mae ei orsedd yn gorffen mewn pennau dreigiau, mae ei draed yn gorffwys ar ddau lew, a thu ôl iddo mae dau angel yn dal mantell a llewod rhemp drosti.[[cite:td2611c-seal]]",
        "Ar yr wyneb arall mae’n marchogaeth allan yn ei arfwisg, cleddyf yn ei law dde a tharian yn ei law chwith. Mae’r darian wedi’i rhannu’n bedair, a llew rhemp ym mhob chwarter, ac mae’r un pedwar llew ar wisg ei farch; ar ei helm mae coron a draig asgellog. Pedwar llew rhemp oedd hen arfau Gwynedd, ac yng ngeiriau Amgueddfa Cymru roeddent yn crynhoi uchelgais Owain. O amgylch yr ymyl mae’r geiriau ‘princeps wallie’, Tywysog Cymru.[[cite:td2611c-seal]]",
        "Mae Amgueddfa Cymru yn cadw atgynhyrchiad cwyr cyflawn o’r ddau wyneb, 91 milimetr ar draws, fel y gellir gweld sêl tywysog brodorol olaf Cymru yn ei wlad ei hun o hyd.[[cite:td2611c-seal]]",
        "!! trea-seal-glyndwr",
        "## Owain ar y llwyfan",
        "Ddwy ganrif wedi torri’r sêl honno cyrhaeddodd enwogrwydd Owain lwyfan Llundain. Yn nrama William Shakespeare, Henry IV, Part 1, mae’n ymddangos fel ‘Owen Glendower’, tywysog dirgel a dysgedig. Dywed wrth ei gynghreiriaid fod ‘The front of heaven was full of fiery shapes’ adeg ei eni, a chyhoedda, ‘I can call spirits from the vasty deep.’[[cite:td2611c-folger]]",
        "Nid tywysog garw yw Owain Shakespeare. Mae’n atgoffa’r Hotspur penboeth iddo gael ei fagu yn y llys Seisnig, lle y gosododd, yn ŵr ifanc, lawer cân Saesneg ar y delyn, gan roi i’r iaith Saesneg ‘a helpful ornament’, gras nad oedd gan Hotspur ei hun.[[cite:td2611c-folger]]",
        "A Mortimer, ei fab-yng-nghyfraith yn y ddrama fel mewn bywyd, sy’n rhoi’r geiriau cynhesaf oll iddo: ‘In faith, he is a worthy gentleman, / Exceedingly well read and profited’. Â ymlaen i ganmol dewrder Owain, ei garedigrwydd a’i haelioni.[[cite:td2611c-folger]]",
        "Felly daeth y tywysog a gynhaliodd seneddau ym Machynlleth a Harlech yn un o ffigurau mawr llwyfan Lloegr, ac mae cynulleidfaoedd wedi cwrdd ag ef yno byth ers hynny.",
        "## Cofio Owain heddiw",
        "Cludodd y llwyfan enw Owain ymhell y tu hwnt i Gymru, ond gartref ni fu erioed angen adfywio’r cof amdano. Bob blwyddyn cedwir 16 Medi, dyddiad ei gyhoeddi’n Dywysog Cymru yn 1400, yn Ddiwrnod Owain Glyndŵr. Yng Nghorwen, gerllaw Glyndyfrdwy lle y’i cyhoeddwyd, mae’r bobl yn ymgasglu wrth ei gerflun, yn gosod torch ar ei gofeb ac yn chwifio baneri Cymru a baneri Glyndŵr drwy’r dref.[[cite:td2611c-corwen]]",
        "Cerflun efydd maint llawn gan y cerflunydd Colin Spofforth yw’r cerflun ei hun, a godwyd yn 2007 wedi ymgyrch bedair blynedd gan y cerflunydd a phobl y dref. Mae’n dangos Owain ar gefn ei farch yn ei wisg frwydr, ar farch sy’n driw i’w oes, ac mae’n sefyll ar wenithfaen Cymreig.[[cite:td2611c-spofforth,td2611c-corwen]]",
        "Mae ei enw hefyd yn rhedeg ar draws calon Cymru. Llwybr Cenedlaethol 135 milltir, yw Llwybr Glyndŵr, wedi’i enwi ar ôl Owain Glyndŵr, Tywysog Cymru. Mae’n rhedeg o gloc y dref yn Nhrefyclo heibio i Lanidloes a Llanbrynmair i Fachynlleth, tref ei senedd, ac yn ôl tua’r dwyrain drwy Lanwddyn a Meifod at y gamlas yn y Trallwng, taith o ryw naw diwrnod.[[cite:td2611c-way]]",
        "Felly gellir cwrdd heddiw â’r tywysog na ddaliwyd erioed yn sgwâr Corwen, ar fryniau Powys, ac yn y cerddi a ganodd ei glod gyntaf.",
    ],
)

# ---------------------------------------------------------------- Neanderthals at Pontnewydd
ADD["event:Neanderthals at Pontnewydd"] = dict(
    en=[
        "## Wales on the Edge of a Continent",
        "The child of Pontnewydd grew up in a land that the sea had not yet cut off, and the story of the cave makes full sense only on the map of that older world. For hundreds of thousands of years a broad land bridge joined the south-east of Britain to mainland Europe, so that people and animals could walk here from the continent.[[cite:td2611c-island]]",
        "Early Neanderthals first came into Britain about 400,000 years ago. Over the next 350,000 years they withdrew and returned again and again as the climate grew colder and warmer.[[cite:td2611c-island]] The people of the Elwy valley were among those who came in one of the warm spells, about 230,000 years ago.[[cite:pont-museum]]",
        "By about 125,000 years ago rising seas had cut Britain off from the continent. The Neanderthals did not make it back in time, and Britain was left without people. Only about 60,000 years ago did the Neanderthals return, and within another 20,000 years Homo sapiens, the species of every person alive today, arrived as well.[[cite:td2611c-island]]",
        "Chris Stringer of the Natural History Museum, the scientist who first recognised the Pontnewydd tooth as a Neanderthal’s, says that changing climates were a major driving force behind all these comings and goings.[[cite:td2611c-island,pont-book]] That is why the cave above the Elwy is so precious: it caught one of the earliest of these arrivals, and kept its traces safe.",
        "## Who the Neanderthals Were",
        "The hunters in the cave belonged to a people who would go on to spread across a great part of the old world. The best-known Neanderthals lived between about 130,000 and 40,000 years ago, but the earliest fossils that look like Neanderthals are about 430,000 years old.[[cite:td2611c-who]] At their widest they ranged from Portugal and Wales in the west to the Altai Mountains of Siberia in the east, so that Wales stood at one end of their whole world.[[cite:td2611c-who]]",
        "They were short and stocky, with bodies that held their heat in the cold. The brains of the later Neanderthals were as large as those of people today, from at least 1,200 to 1,750 cubic centimetres.[[cite:td2611c-who]]",
        "They were skilled. The Levallois way of shaping stone, which the toolmakers of Pontnewydd used, was developed around 300,000 years ago, and Neanderthals could make fire from at least 200,000 years ago.[[cite:td2611c-who]] Some of them looked after their sick and buried their dead, and they made ornaments from the talons of eagles.[[cite:td2611c-who]]",
        "The last traces of the Neanderthals are about 40,000 years old. Yet they did not vanish altogether: many people alive today have inherited around two per cent of their DNA from them.[[cite:td2611c-who]]",
        "!! buil-national-museum",
        "## A Child’s Jaw in the National Collection",
        "Of all the finds from the cave, the one that brings these people closest is a small piece of a child’s jaw, and anyone can look it up in the catalogue of the national museum. Amgueddfa Cymru lists it in its Collections Online as a Lower Palaeolithic Neanderthal maxilla: part of the right upper jaw of a child, with the teeth still in place, from Pontnewydd Cave near St Asaph.[[cite:td2611c-maxilla]]",
        "It was dug from the cave in 1982 and came into the nation’s collection on 11 October 1983. It is about 230,000 years old.[[cite:td2611c-maxilla]] It is tiny: 21.1 millimetres long and 29.7 millimetres wide, and it weighs only 6.8 grams.[[cite:td2611c-maxilla]]",
        "The catalogue describes the teeth as those of a boy of about eight, while the museum’s article on the teeth speaks of a child of about nine; either way, the age is read from the teeth themselves, with the milk tooth worn and the new adult molar just through.[[cite:td2611c-maxilla,pont-museum]]",
        "So a child who lived in the Elwy valley before the last two ice ages now rests in the care of the people of Wales, in the museum in Cardiff.",
        "!! place-paviland",
        "## From Pontnewydd to Paviland",
        "The work at Pontnewydd did not end the search for the first people of Wales; it led on to the cliffs of Gower. Stephen Aldhouse-Green, who had led the dig in the Elwy valley, went on to edit the full report on Paviland Cave and its ‘Red Lady’, published in Bristol in 2000, a great book of more than 300 pages, 132 figures and 122 tables.[[cite:td2611c-paviland,td2611c-thames]]",
        "For it the Oxford Radiocarbon Accelerator Unit made 45 dates for Goat’s Hole, the cave at Paviland, and 8 more for Foxhole Cave nearby.[[cite:td2611c-ubss]] Together they showed how important the site was for the long stretch from about 30,000 to 21,000 years ago.[[cite:td2611c-paviland]]",
        "The work went on after him. In 2008 Roger Jacobi and Thomas Higham dated the bones again with a finer method, and found that the burial at Paviland is, by a clear margin, the oldest of the richly furnished burials of its age.[[cite:td2611c-jacobi]]",
        "Between them the two caves, one above the river Elwy and one above the sea at Gower, hold the opening chapters of the story of Wales: the early Neanderthals of some 230,000 years ago, and the modern people who came tens of thousands of years later. Stephen Aldhouse-Green’s own list of books names them side by side: Pontnewydd Cave, and Paviland Cave and the ‘Red Lady’.[[cite:td2611c-thames]]",
    ],
    cy=[
        "## Cymru ar ymyl cyfandir",
        "Tyfodd plentyn Pontnewydd mewn gwlad nad oedd y môr eto wedi’i thorri i ffwrdd, ac ar fap yr hen fyd hwnnw yn unig y mae hanes yr ogof yn gwneud synnwyr llawn. Am gannoedd o filoedd o flynyddoedd roedd pont dir lydan yn cysylltu de-ddwyrain Prydain â thir mawr Ewrop, fel y gallai pobl ac anifeiliaid gerdded yma o’r cyfandir.[[cite:td2611c-island]]",
        "Daeth Neanderthaliaid cynnar i Brydain gyntaf tua 400,000 o flynyddoedd yn ôl. Dros y 350,000 o flynyddoedd nesaf ciliasant a dychwelyd dro ar ôl tro wrth i’r hinsawdd oeri a chynhesu.[[cite:td2611c-island]] Roedd pobl dyffryn Elwy ymhlith y rhai a ddaeth yn un o’r cyfnodau cynnes, tua 230,000 o flynyddoedd yn ôl.[[cite:pont-museum]]",
        "Erbyn tua 125,000 o flynyddoedd yn ôl roedd y môr yn codi wedi torri Prydain oddi wrth y cyfandir. Ni lwyddodd y Neanderthaliaid i ddychwelyd mewn pryd, a gadawyd Prydain heb bobl. Dim ond tua 60,000 o flynyddoedd yn ôl y dychwelodd y Neanderthaliaid, ac o fewn 20,000 o flynyddoedd eraill cyrhaeddodd Homo sapiens, rhywogaeth pob un sy’n fyw heddiw, hefyd.[[cite:td2611c-island]]",
        "Dywed Chris Stringer o’r Amgueddfa Hanes Natur, y gwyddonydd a adnabu ddant Pontnewydd gyntaf fel dant Neanderthal, mai’r hinsawdd newidiol oedd un o’r prif ysgogiadau y tu ôl i’r holl fynd a dod hwn.[[cite:td2611c-island,pont-book]] Dyna pam mae’r ogof uwchben Elwy mor werthfawr: daliodd un o’r cyrraeddiadau cynharaf hyn, a chadw ei olion yn ddiogel.",
        "## Pwy oedd y Neanderthaliaid",
        "Perthynai’r helwyr yn yr ogof i bobl a fyddai’n ymledu ar draws rhan fawr o’r hen fyd. Roedd y Neanderthaliaid mwyaf adnabyddus yn byw rhwng tua 130,000 a 40,000 o flynyddoedd yn ôl, ond mae’r ffosilau cynharaf sy’n debyg i Neanderthaliaid tua 430,000 oed.[[cite:td2611c-who]] Ar eu heithaf roeddent yn crwydro o Bortiwgal a Chymru yn y gorllewin hyd fynyddoedd Altai yn Siberia yn y dwyrain, fel bod Cymru’n sefyll ar un pen i’w byd cyfan.[[cite:td2611c-who]]",
        "Roeddent yn fyr a chydnerth, a’u cyrff yn cadw’u gwres yn yr oerfel. Roedd ymennydd y Neanderthaliaid diweddar cyn fwyed ag ymennydd pobl heddiw, rhwng o leiaf 1,200 a 1,750 centimetr ciwbig.[[cite:td2611c-who]]",
        "Roeddent yn fedrus. Datblygwyd dull Levallois o drin carreg, a ddefnyddiai gwneuthurwyr offer Pontnewydd, tua 300,000 o flynyddoedd yn ôl, a gallai Neanderthaliaid gynnau tân ers o leiaf 200,000 o flynyddoedd.[[cite:td2611c-who]] Gofalai rhai ohonynt am eu cleifion a chladdu eu meirw, a gwnaent addurniadau o grafangau eryrod.[[cite:td2611c-who]]",
        "Mae olion olaf y Neanderthaliaid tua 40,000 oed. Eto ni ddiflannodd y bobl yn llwyr: mae llawer o bobl sy’n fyw heddiw wedi etifeddu tua dau y cant o’u DNA ganddynt.[[cite:td2611c-who]]",
        "!! buil-national-museum",
        "## Gên plentyn yn y casgliad cenedlaethol",
        "O holl ddarganfyddiadau’r ogof, yr un sy’n dod â’r bobl hyn agosaf yw darn bach o ên plentyn, a gall unrhyw un chwilio amdano yng nghatalog yr amgueddfa genedlaethol. Mae Amgueddfa Cymru yn ei restru yn ei Chasgliadau Ar-lein fel gên uchaf Neanderthal o Hen Oes y Cerrig Isaf: rhan o ên uchaf dde plentyn, a’r dannedd yn eu lle o hyd, o Ogof Bontnewydd ger Llanelwy.[[cite:td2611c-maxilla]]",
        "Fe’i cloddiwyd o’r ogof yn 1982 a daeth i gasgliad y genedl ar 11 Hydref 1983. Mae tua 230,000 oed.[[cite:td2611c-maxilla]] Mae’n fychan iawn: 21.1 milimetr o hyd a 29.7 milimetr o led, ac yn pwyso dim ond 6.8 gram.[[cite:td2611c-maxilla]]",
        "Mae’r catalog yn disgrifio’r dannedd fel rhai bachgen tua wyth oed, tra bo erthygl yr amgueddfa am y dannedd yn sôn am blentyn tua naw oed; y naill ffordd neu’r llall, o’r dannedd eu hunain y darllenir yr oed, gyda’r dant llaeth wedi treulio a’r cilddant oedolyn newydd dorri drwodd.[[cite:td2611c-maxilla,pont-museum]]",
        "Felly mae plentyn a fu’n byw yn nyffryn Elwy cyn y ddwy oes iâ ddiwethaf bellach yng ngofal pobl Cymru, yn yr amgueddfa yng Nghaerdydd.",
        "!! place-paviland",
        "## O Bontnewydd i Paviland",
        "Ni ddaeth y chwilio am bobl gyntaf Cymru i ben gyda’r gwaith ym Mhontnewydd; arweiniodd ymlaen at glogwyni Gŵyr. Aeth Stephen Aldhouse-Green, a arweiniodd y cloddio yn nyffryn Elwy, ymlaen i olygu’r adroddiad llawn ar Ogof Paviland a’i ‘Harglwyddes Goch’, a gyhoeddwyd ym Mryste yn 2000, llyfr mawr o dros 300 o dudalennau, 132 o ffigurau a 122 o dablau.[[cite:td2611c-paviland,td2611c-thames]]",
        "Ar ei gyfer gwnaeth Uned Gyflymydd Radiocarbon Rhydychen 45 o ddyddiadau ar gyfer Twll yr Afr, yr ogof ym Mhaviland, ac 8 arall ar gyfer Ogof Foxhole gerllaw.[[cite:td2611c-ubss]] Gyda’i gilydd dangosent mor bwysig oedd y safle i’r cyfnod hir rhwng tua 30,000 a 21,000 o flynyddoedd yn ôl.[[cite:td2611c-paviland]]",
        "Aeth y gwaith yn ei flaen ar ei ôl. Yn 2008 dyddiodd Roger Jacobi a Thomas Higham yr esgyrn eto drwy ddull manylach, a chanfod mai’r gladdedigaeth ym Mhaviland, o gryn dipyn, yw’r hynaf o gladdedigaethau cyfoethog ei hoes.[[cite:td2611c-jacobi]]",
        "Rhyngddynt mae’r ddwy ogof, un uwchben afon Elwy ac un uwchben y môr yng Ngŵyr, yn dal penodau agoriadol hanes Cymru: Neanderthaliaid cynnar tua 230,000 o flynyddoedd yn ôl, a’r bobl fodern a ddaeth ddegau o filoedd o flynyddoedd yn ddiweddarach. Mae rhestr llyfrau Stephen Aldhouse-Green ei hun yn eu henwi ochr yn ochr: Pontnewydd Cave, a Paviland Cave and the ‘Red Lady’.[[cite:td2611c-thames]]",
    ],
)
