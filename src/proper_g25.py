"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g25: src/village_rich_north.py."""
CITES = {}

_CADW = ("Cadw", "Cadw")
_CADW_BY = ("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru")
_LB_BY = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_SAM_BY = ("Cadw, Scheduled Monuments Full Report", "Cadw, Adroddiad Llawn ar Henebion Cofrestredig")
_COF = ("Coflein", "Coflein")
_COF_BY = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")
_BBC = ("BBC News", "BBC News")

# ---------- Newborough: Llys Rhosyr, Llanddwyn ----------
CITES["g25-coflein-caellys"] = dict(short=_COF, t="Cae Llys, Rhosyr, Newborough (NPRN 306904)", by=_COF_BY,
    note=("Cae Llys, Rhosyr, is the site of a 13th-century llys, a court of the princes of Gwynedd: digs from 1993 found stone buildings, among them a hall 11 m by 17 m, inside a stone-walled enclosure about 85 m by 65 m; the court is first named in 1237, its pottery and coins date mostly from about 1247 to 1314, and it went out of use early in the 14th century; the new borough of Newborough was founded on the Rhosyr demesne in 1303; in 2018 it was the model for Llys Llywelyn at St Fagans.",
          "Cae Llys, Rhosyr, yw safle llys o’r 13g, un o lysoedd tywysogion Gwynedd: cafodd cloddio o 1993 ymlaen adeiladau carreg, yn eu plith neuadd 11 m wrth 17 m, o fewn lloc â mur carreg tua 85 m wrth 65 m; enwir y llys gyntaf yn 1237, mae ei grochenwaith a’i ddarnau arian o tua 1247 i 1314 gan mwyaf, ac aeth allan o ddefnydd ddechrau’r 14g; sefydlwyd bwrdeistref newydd Niwbwrch ar dir Rhosyr yn 1303; yn 2018 bu’n batrwm i Lys Llywelyn yn Sain Ffagan."),
    url="https://coflein.gov.uk/en/site/306904/", lang="en")
CITES["g25-cadw-sam-llysrhosyr"] = dict(short=_CADW, t="Llys Rhosyr (scheduled monument AN129)", by=_SAM_BY,
    note=("The site of a court of the medieval princes of Gwynedd, 100 m south-west of St Peter’s Church, Newborough; Llywelyn ap Iorwerth signed a charter there in 1237; first known by the field name Cae Llys, ‘field of the court’; dug by the Gwynedd Archaeological Trust in the 1990s, which found several buildings, among them a great hall with a central hearth, inside a well-built perimeter wall; wind-blown sand sealed and kept the remains, which have been conserved and opened to the public; the model for ‘Llywelyn’s Court’ at St Fagans.",
          "Safle llys tywysogion Gwynedd yn yr Oesoedd Canol, 100 m i’r de-orllewin o Eglwys Sant Pedr, Niwbwrch; llofnododd Llywelyn ap Iorwerth siarter yno yn 1237; fe’i hadwaenid gyntaf wrth enw’r cae, Cae Llys; cloddiwyd gan Ymddiriedolaeth Archaeolegol Gwynedd yn y 1990au, a gafodd sawl adeilad, yn eu plith neuadd fawr ag aelwyd ganolog, o fewn mur amgylchynol cadarn; seliwyd a chadwyd yr olion gan dywod a chwythwyd gan y gwynt, ac maent wedi’u diogelu a’u hagor i’r cyhoedd; patrwm ‘Llys Llywelyn’ yn Sain Ffagan."),
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=14", lang="en")
CITES["g25-bbc-llysrhosyr"] = dict(short=_BBC, t="Llys Rhosyr medieval court of Welsh princes bought by Cadw", by=_BBC,
    note=("Llys Rhosyr near Newborough is the only court of the Welsh princes in Wales with visible remains open to the public; in use about 1237 to 1314, one of the royal courts of Llywelyn the Great, at the heart of the commote of Menai; a sandstorm buried it about 1330; discovered in 1992 by Neil Johnstone, and the Gwynedd Archaeological Trust began digging that year, finding the enclosure wall and the foundations of three large buildings, possibly the hall, a chamber and storage barns; two of its buildings are rebuilt at St Fagans as Llys Llywelyn; Cadw bought the site for £17,000.",
          "Llys Rhosyr ger Niwbwrch yw’r unig lys gan dywysogion Cymru yng Nghymru ag olion gweladwy y gall y cyhoedd ymweld â nhw; ar waith tua 1237 i 1314, un o lysoedd brenhinol Llywelyn Fawr, yng nghanol cwmwd Menai; claddwyd ef gan storm dywod tua 1330; fe’i darganfuwyd yn 1992 gan Neil Johnstone, a dechreuodd Ymddiriedolaeth Archaeolegol Gwynedd gloddio’r flwyddyn honno, gan gael y mur amgylchynol a sylfeini tri adeilad mawr, y neuadd, siambr ac ysguboriau efallai; ailgodwyd dau o’i adeiladau yn Sain Ffagan fel Llys Llywelyn; prynodd Cadw’r safle am £17,000."),
    url="https://www.bbc.co.uk/news/uk-wales-65197383", lang="en")
CITES["g25-visitwales-dwynwen"] = dict(short=("Visit Wales", "Croeso Cymru"), t="Celebrate St Dwynwen’s Day",
    by=("Visit Wales, Welsh Government", "Croeso Cymru, Llywodraeth Cymru"),
    note=("St Dwynwen is the Welsh patron saint of lovers, and her day is kept on 25 January; she set up a convent on Ynys Llanddwyn, beyond the village of Niwbwrch; on the island stand the ruins of Eglwys Santes Dwynwen, built on the site of her nunnery, and Ffynnon Dwynwen, her well.",
          "Santes Dwynwen yw nawddsant cariadon Cymru, a chedwir ei dydd ar 25 Ionawr; sefydlodd leiandy ar Ynys Llanddwyn, y tu hwnt i bentref Niwbwrch; ar yr ynys mae adfeilion Eglwys Santes Dwynwen, a godwyd ar safle ei lleiandy, a Ffynnon Dwynwen, ei ffynnon."),
    url="https://www.visitwales.com/info/history-heritage-and-traditions/st-dwynwens-day", lang="en")
CITES["g25-bbc-dwynwen2003"] = dict(short=_BBC, t="Cards for rival love saint", by=("BBC News, 22 January 2003", "BBC News, 22 Ionawr 2003"),
    note=("St Dwynwen’s Day, 25 January, is named after a 5th-century Welsh heroine, the Welsh patron saint of lovers; she founded a convent on Llanddwyn, off the west coast of Anglesey, where a well named after her became a place of pilgrimage.",
          "Enwir Dydd Santes Dwynwen, 25 Ionawr, ar ôl arwres o Gymru yn y 5g, nawddsant cariadon Cymru; sefydlodd leiandy ar Landdwyn, oddi ar arfordir gorllewinol Môn, lle daeth ffynnon a enwyd ar ei hôl yn gyrchfan i bererinion."),
    url="https://news.bbc.co.uk/2/hi/uk_news/wales/2683117.stm", lang="en")

# ---------- Valley: Llyn Cerrig Bach ----------
CITES["g25-museum-cerrigbach"] = dict(short=("Amgueddfa Cymru", "Amgueddfa Cymru"), t="Artefacts from Llyn Cerrig Bach (Iron Age teachers’ pack)",
    by=("Amgueddfa Cymru – National Museum Wales (archived page, 2010)", "Amgueddfa Cymru (tudalen wedi’i harchifo, 2010)"),
    note=("The Llyn Cerrig Bach hoard is over a hundred and fifty objects of bronze and iron, found during the Second World War when workmen building the RAF airfield at Valley dug peat from the edge of a former lake; among them seven swords, six spearheads, part of a shield and a bronze trumpet, two gang chains, wagon tyres, horse gear, smiths’ tools and parts of two cauldrons; they are taken to be offerings to the gods, made at a religious site in many small deposits between about 300 BC and AD 100, and the collection is of great importance for understanding the Iron Age.",
          "Mae celc Llyn Cerrig Bach yn fwy na chant a hanner o wrthrychau efydd a haearn, a gafwyd yn yr Ail Ryfel Byd pan dorrodd gweithwyr a oedd yn codi maes awyr yr RAF yn y Fali fawn o lan hen lyn; yn eu plith saith cleddyf, chwe phen gwaywffon, darn o darian ac utgorn efydd, dwy gadwyn gaethion, teiars wagenni, harnais ceffylau, offer gof a darnau o ddau grochan; credir mai offrymau i’r duwiau oeddent, a roddwyd mewn llawer o adneuon bychain mewn safle crefyddol rhwng tua 300 CC ac OC 100, ac mae’r casgliad o bwys mawr i ddeall Oes yr Haearn."),
    url="https://web.archive.org/web/20100608005048/http://www.museumwales.ac.uk/en/2363/", lang="en")
CITES["g25-museum-gangchain"] = dict(short=("Amgueddfa Cymru", "Amgueddfa Cymru"), t="Iron Age iron gang chain (44.32/59)",
    by=("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
    note=("A complete gang chain of 100 BC – AD 50, with five neck rings, 3.1 m long; found at Llyn Cerrig Bach, Cae Ifan farm, in 1942–43 during the building of the airfield at RAF Valley; a few objects were found on the spot after the peat was dug from the boggy edge of the lake, and the rest on the part of the aerodrome where that peat had been spread; recorded as a votive deposit.",
          "Cadwyn gaethion gyflawn o 100 CC – OC 50, â phum coler gwddf, 3.1 m o hyd; fe’i cafwyd yn Llyn Cerrig Bach, fferm Cae Ifan, yn 1942–43 wrth godi maes awyr RAF y Fali; cafwyd ychydig o wrthrychau yn y fan a’r lle wedi torri’r mawn o lan gorsiog y llyn, a’r gweddill ar y rhan o’r maes awyr lle taenwyd y mawn hwnnw; cofnodir fel offrwm."),
    url="https://museum.wales/collections/online/object/3d333bab-eb3a-378c-97f0-a1ca1caf8765/Iron-Age-iron-gang-chain/", lang="en")

# ---------- Moelfre: the Royal Charter, Din Lligwy ----------
CITES["g25-telegraph-charter"] = dict(short=("The Telegraph", "The Telegraph"), t="Gold rush shipwreck offers up treasures off Welsh coast after 150 years",
    by=("Jasper Copping, The Daily Telegraph, 17 July 2011", "Jasper Copping, The Daily Telegraph, 17 Gorffennaf 2011"),
    note=("The steam clipper Royal Charter, bringing gold prospectors home from Melbourne to Liverpool, was wrecked on the rocks just off Moelfre on 26 October 1859, in 100 mph winds and 60 ft waves, after her anchor chain broke; a Maltese seaman got ashore with a lifeline, but only 39 of the estimated 490 on board were saved; the storm became known as the ‘Royal Charter gale’, and Charles Dickens went to north Wales to report on the aftermath.",
          "Drylliwyd y llong stêm Royal Charter, a oedd yn dod â chwilwyr aur adref o Melbourne i Lerpwl, ar y creigiau ger Moelfre ar 26 Hydref 1859, mewn gwyntoedd 100 mya a thonnau 60 troedfedd, wedi i gadwyn ei hangor dorri; cyrhaeddodd morwr o Falta y lan â rhaff achub, ond dim ond 39 o’r tua 490 ar ei bwrdd a achubwyd; daeth y storm i’w hadnabod fel ‘storm y Royal Charter’, ac aeth Charles Dickens i ogledd Cymru i ysgrifennu am yr hyn a ddigwyddodd."),
    url="https://www.telegraph.co.uk/news/uknews/8642353/Gold-rush-shipwreck-offers-up-treasures-off-Welsh-coast-after-150-years.html", lang="en")
CITES["g25-cadw-dinllugwy"] = dict(short=_CADW, t="Din Llugwy Romano-British Village", by=_CADW_BY,
    note=("Two round huts and several rectangular buildings inside a thick stone wall, covering more than a quarter of a football pitch; coins, pottery and glass date the settlement to the late Roman period, the 3rd and 4th centuries, though traces outside the enclosure suggest use since the Iron Age; probably a farming community, with the rectangular buildings perhaps barns and workshops; in Cadw’s care, 1.2 km north of Llanallgo.",
          "Dau gwt crwn a sawl adeilad petryal o fewn mur carreg trwchus, dros fwy na chwarter cae pêl-droed; mae darnau arian, crochenwaith a gwydr yn dyddio’r anheddiad i ddiwedd cyfnod y Rhufeiniaid, y 3g a’r 4g, er bod olion y tu allan i’r lloc yn awgrymu defnydd ers Oes yr Haearn; cymuned ffermio, mae’n debyg, a’r adeiladau petryal efallai’n ysguboriau a gweithdai; yng ngofal Cadw, 1.2 km i’r gogledd o Lanallgo."),
    url="https://cadw.gov.wales/visit/places-to-visit/din-llugwy-romano-british-village", lang="en")

# ---------- Beddgelert: Dinas Emrys ----------
CITES["g25-hb-dragons"] = dict(short=("Historia Brittonum", "Historia Brittonum"), t="History of the Britons (Historia Brittonum), chapters 40–42",
    by=("translated by J. A. Giles; Internet Medieval Sourcebook, Fordham University", "cyfieithiad Saesneg J. A. Giles; Internet Medieval Sourcebook, Prifysgol Fordham"),
    note=("Vortigern (Gwrtheyrn) seeks a place for a citadel and finds one on a summit among the mountains of Heremus in Gwynedd, but his building materials vanish three times; the fatherless boy brought to be put to death tells the wise men there is a pool under the pavement, with two vases, a folded tent and two sleeping serpents, one white and one red; the red drives out the white, and the boy explains that the red is the king’s dragon and the white the dragon of the Saxons, whom ‘our people shall rise and drive away’; the boy is called Ambrose, in British Embresguletic, and the king gives him that city with all the western provinces of Britain.",
          "Mae Gwrtheyrn yn chwilio am le i gaer ac yn cael un ar gopa ymhlith mynyddoedd Eryri yng Ngwynedd, ond mae ei ddefnyddiau adeiladu’n diflannu deirgwaith; mae’r bachgen heb dad a ddygwyd i’w ladd yn dweud wrth y doethion fod llyn dan y palmant, â dau lestr, pabell wedi’i phlygu a dwy sarff yn cysgu, un wen ac un goch; mae’r goch yn gyrru’r wen allan, ac eglura’r bachgen mai draig y brenin yw’r goch a’r wen yw draig y Saeson, y bydd ‘ein pobl ni’n codi ac yn eu gyrru ymaith’; Emrys yw enw’r bachgen, Embreis Guletic yn y Frythoneg, ac mae’r brenin yn rhoi’r gaer honno iddo gyda holl daleithiau gorllewin Prydain."),
    url="https://sourcebooks.web.fordham.edu/basis/nennius-full.asp", lang="en")

# ---------- Dyffryn Ardudwy ----------
CITES["g25-antiquity-dyffryn"] = dict(short=("Antiquity", "Antiquity"), t="The Chambered Cairn at Dyffryn Ardudwy",
    by=("T. G. E. Powell, Antiquity 37, no. 145 (March 1963), pp. 19–24", "T. G. E. Powell, Antiquity 37, rhif 145 (Mawrth 1963), tt. 19–24"),
    note=("Powell’s report of the digging: the chambered cairn stands close to the village school and is one of the principal tombs in a group of six between Harlech and Barmouth; the unsafe capstone of the larger chamber was the main reason for digging and consolidating it, work done by the University of Liverpool with the Inspectorate of Ancient Monuments for Wales.",
          "Adroddiad Powell ar y cloddio: saif y garnedd siambr yn agos at ysgol y pentref ac mae’n un o brif feddrodau grŵp o chwech rhwng Harlech ac Abermaw; capfaen anniogel y siambr fwyaf oedd y prif reswm dros ei chloddio a’i chryfhau, gwaith a wnaed gan Brifysgol Lerpwl gydag Arolygiaeth Henebion Cymru."),
    url="https://doi.org/10.1017/S0003598X0003698X", lang="en")

# ---------- Llanuwchllyn: Caer Gai ----------
CITES["g25-lb-caergai"] = dict(short=_CADW, t="Caer Gai, including adjoining forecourt walls to the NE, Llanuwchllyn (listed building 4683)",
    by=("Cadw listing text, published by British Listed Buildings", "Testun rhestru Cadw, a gyhoeddwyd gan British Listed Buildings"),
    note=("A sub-medieval gentry house, seat of the Vaughans of Caer Gai, sacked in 1645 and rebuilt by Captain Rowland Vaughan about 1650; it stands within a large Roman camp of rectangular plan, whose ramparts and ditches remain well defined; according to legend this became the seat of Cai Hir ap Cymyr, foster-father of King Arthur, who is said to have been brought up here.",
          "Plasty bonedd is-ganoloesol, cartref teulu Fychan Caer Gai, a ysbeiliwyd yn 1645 ac a ailgodwyd gan y Capten Rowland Fychan tua 1650; saif o fewn gwersyll Rhufeinig mawr petryal, a’i ragfuriau a’i ffosydd yn amlwg o hyd; yn ôl traddodiad daeth yn gartref i Gai Hir ap Cymyr, tad maeth y Brenin Arthur, y dywedir iddo gael ei fagu yma."),
    url="https://britishlistedbuildings.co.uk/300004683-caer-gai-including-adjoining-forecourt-walls-to-the-ne-llanuwchllyn", lang="en")

# ---------- Pennal: the Pennal Letter ----------
CITES["g25-bbc-pennal2000"] = dict(short=_BBC, t="Glyndwr letter back in Wales", by=("BBC News, 5 April 2000", "BBC News, 5 Ebrill 2000"),
    note=("The Pennal Letter, written in Latin in 1406 to the French king to ask for help and for recognition of Wales as a state separate from England, came back to Wales from the French archives after 600 years to be the centrepiece of the National Library’s Owain Glyndŵr exhibition at Aberystwyth; in it he set out his hopes for an independent Welsh church and university system, and it carries a copy of his seal.",
          "Daeth Llythyr Pennal, a ysgrifennwyd yn Lladin yn 1406 at frenin Ffrainc i ofyn am gymorth ac am gydnabod Cymru’n wladwriaeth ar wahân i Loegr, yn ôl i Gymru o archifau Ffrainc ar ôl 600 mlynedd i fod yn ganolbwynt arddangosfa Owain Glyndŵr y Llyfrgell Genedlaethol yn Aberystwyth; ynddo gosododd ei obeithion am eglwys a phrifysgolion annibynnol i Gymru, ac mae’n dwyn copi o’i sêl."),
    url="https://news.bbc.co.uk/2/hi/uk_news/wales/701779.stm", lang="en")
CITES["g25-guardian-pennal"] = dict(short=("The Guardian", "The Guardian"), t="Mark Drakeford moved by historic letter asking French to help fight ‘barbarous’ English",
    by=("The Guardian, 17 March 2023", "The Guardian, 17 Mawrth 2023"),
    note=("The Pennal Letter was sent by Owain Glyndŵr to Charles VI of France in 1406; in it he wanted a Welsh church free from the authority of Canterbury, with its seat at St Davids and clergy who could speak Welsh, and two universities, one in the north and one in the south.",
          "Anfonwyd Llythyr Pennal gan Owain Glyndŵr at Siarl VI, brenin Ffrainc, yn 1406; ynddo mynnai eglwys Gymreig yn rhydd o awdurdod Caergaint, â’i chanolfan yn Nhyddewi a chlerigwyr a fedrai’r Gymraeg, a dwy brifysgol, un yn y gogledd ac un yn y de."),
    url="https://www.theguardian.com/uk-news/2023/mar/17/mark-drakeford-pennal-letter-owain-glyndwr-welsh-french-help-fighting-english", lang="en")
CITES["g25-canolfan-pennal"] = dict(short=("Canolfan Glyndŵr", "Canolfan Glyndŵr"), t="Pennal Letter",
    by=("Canolfan Owain Glyndŵr, Machynlleth (archived page)", "Canolfan Owain Glyndŵr, Machynlleth (tudalen wedi’i harchifo)"),
    note=("The Pennal Letter was written in Latin in 1406 to ally Owain with Charles VI of France, and in return Owain pledged his allegiance to Pope Benedict XIII of Avignon; it is held in the National Archives of France in two parts, the second a formal document endorsed with his great seal; the page gives the letter in English translation.",
          "Ysgrifennwyd Llythyr Pennal yn Lladin yn 1406 i greu cynghrair rhwng Owain a Siarl VI, brenin Ffrainc, ac yn gyfnewid addawodd Owain ei ufudd-dod i’r Pab Bened XIII yn Avignon; fe’i cedwir yn Archifau Cenedlaethol Ffrainc mewn dwy ran, a’r ail yn ddogfen ffurfiol dan ei sêl fawr; rhoddir y llythyr mewn cyfieithiad Saesneg."),
    url="https://web.archive.org/web/20201211192007/http://www.canolfanglyndwr.org/pennal-letter.php", lang="en")
CITES["g25-golwg-pennal"] = dict(short=("Golwg360", "Golwg360"), t="Gwilym Bowen Rhys eisiau gweld llythyr Owain Glyndŵr yn dychwelyd i Gymru",
    by=("Golwg360", "Golwg360"),
    note=("Copies of the historic letter were given to six Welsh institutions, among them the National Library at Aberystwyth, in 2009 by Alun Ffred Jones, then Heritage Minister.",
          "Cafodd copïau o’r llythyr hanesyddol eu rhoi i chwe sefydliad Cymreig, gan gynnwys y Llyfrgell Genedlaethol yn Aberystwyth, yn 2009 gan Alun Ffred Jones, y Gweinidog Treftadaeth ar y pryd."),
    url="https://golwg.360.cymru/newyddion/cymru/2105255-gwilym-bowen-rhys-eisiau-gweld-llythyr-owain", lang="cy")

# ---------- Ysbyty Ifan: the Hospitallers ----------
CITES["g25-vch-dolgynwal"] = dict(short=("Victoria County History", "Victoria County History"), t="House of Knights Hospitallers: Preceptory of Halston",
    by=("A History of the County of Shropshire, vol. 2, ed. A. T. Gaydon and R. B. Pugh (London, 1973), pp. 87–88; British History Online", "A History of the County of Shropshire, cyf. 2, gol. A. T. Gaydon ac R. B. Pugh (Llundain, 1973), tt. 87–88; British History Online"),
    note=("The Hospitaller preceptory of Dolgynwal (Yspytty Ifan, Denbighshire) was founded about 1190; it had Ellesmere church from Llywelyn the Great in 1225, and its estates took in the chapel of Penmachno; by 1294 it was united with Halston, probably after the Edwardian conquest; its domestic buildings were still in use in 1338, though no brethren then lived there.",
          "Sefydlwyd preceptori’r Ysbytywyr yn Nolgynwal (Ysbyty Ifan, sir Ddinbych) tua 1190; cafodd eglwys Ellesmere gan Lywelyn Fawr yn 1225, ac roedd capel Penmachno ymhlith ei stadau; erbyn 1294 roedd wedi’i uno â Halston, wedi’r goresgyniad Edwardaidd mae’n debyg; roedd ei adeiladau’n dal mewn defnydd yn 1338, er nad oedd brodyr yn byw yno mwyach."),
    url="https://www.british-history.ac.uk/vch/salop/vol2/pp87-88", lang="en")

# ---------- Clynnog Fawr ----------
CITES["g25-lb-clynnog"] = dict(short=_CADW, t="Church of St Beuno, with attached Chapel of St Beuno, Clynnog-fawr (listed building 3758, Grade I)", by=_LB_BY,
    note=("Beuno is said to have founded the community at Clynnog about 616 and died, probably here, about 640–2; the church became one of the two great clas communities of Arfon and drew wealth from standing on the main pilgrimage route to Bardsey; the eastern crossing was built about 1480–86, the nave extended some twenty years later and the west tower added in the early 16th century; St Beuno’s chapel was rebuilt about 1500–10 as a shrine chapel and linked to the church by a vaulted passage in the early 17th century; inside are a rood screen of 1531 and fine choir stalls of about 1500.",
          "Dywedir i Beuno sefydlu’r gymuned yng Nghlynnog tua 616 a marw, yma mae’n debyg, tua 640–2; daeth yr eglwys yn un o ddwy gymuned glas fawr Arfon a chafodd gyfoeth o sefyll ar brif lwybr y pererinion i Enlli; codwyd y groesfa ddwyreiniol tua 1480–86, estynnwyd corff yr eglwys ryw ugain mlynedd yn ddiweddarach ac ychwanegwyd y tŵr gorllewinol ddechrau’r 16g; ailgodwyd capel Beuno tua 1500–10 yn gapel creirfa a’i gysylltu â’r eglwys gan dramwyfa gromennog ddechrau’r 17g; y tu mewn mae croglen o 1531 a seddau côr cain o tua 1500."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=3758", lang="en")

# ---------- Dyserth ----------
CITES["g25-lloyd-diserth"] = dict(short=("J. E. Lloyd", "J. E. Lloyd"), t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 700 and 732",
    by=("John Edward Lloyd, Longmans, Green and Co., 1911", "John Edward Lloyd, Longmans, Green and Co., 1911"),
    note=("In 1241 a new castle was built by Henry III’s orders on the rock of Maelan above the church of Diserth, called in Brut y Tywysogion ‘castell y garrec yn ymyl y Disserth’; in 1263 Llywelyn ap Gruffudd, with Gruffudd ap Madog, laid siege to it about 1 July, took it by storm on 4 August and utterly destroyed it, ending its brief history of twenty-two years.",
          "Yn 1241 codwyd castell newydd ar orchymyn Harri III ar graig Maelan uwchben eglwys Diserth, ‘castell y garrec yn ymyl y Disserth’ ym Mrut y Tywysogion; yn 1263 gosododd Llywelyn ap Gruffudd, gyda Gruffudd ap Madog, warchae arno tua 1 Gorffennaf, ei gipio drwy ymosodiad ar 4 Awst a’i ddinistrio’n llwyr, gan ddod â’i hanes byr o ddwy flynedd ar hugain i ben."),
    url="https://archive.org/details/historyofwalesfr02lloyuoft", lang="en")

# ---------- Bodelwyddan ----------
CITES["g25-bbc-canadians"] = dict(short=_BBC, t="Canadian war graves at St Margaret’s Church, Bodelwyddan given QR code", by=_BBC,
    note=("More than 80 Canadian servicemen are buried outside St Margaret’s Church, Bodelwyddan; more than 17,000 Canadian servicemen and women were stationed at the nearby Kinmel Park camp for months after the end of the First World War, and most of those buried at the church died in the flu pandemic of 1918–19.",
          "Mae mwy nag 80 o filwyr o Ganada wedi’u claddu y tu allan i Eglwys y Santes Marged, Bodelwyddan; roedd mwy na 17,000 o filwyr Canada yng ngwersyll Parc Cinmel gerllaw am fisoedd wedi diwedd y Rhyfel Byd Cyntaf, a bu farw’r rhan fwyaf o’r rhai a gladdwyd yn yr eglwys yn y pandemig ffliw 1918–19."),
    url="https://www.bbc.co.uk/news/uk-wales-north-east-wales-20881406", lang="en")

# ---------- Greenfield: Basingwerk ----------
CITES["g25-lb-basingwerk"] = dict(short=_CADW, t="Basingwerk Abbey, Holywell (listed building 505, Grade I)", by=_LB_BY,
    note=("The abbey was founded in 1131 as a Savignac house and moved to this site before 1157, when it became affiliated to the Cistercian abbey of Buildwas; its plan is typical of Cistercian houses; dissolved in 1536 and then owned by the Mostyns of Talacre; listed Grade I as an important Welsh example of a Cistercian abbey.",
          "Sefydlwyd yr abaty yn 1131 yn dŷ Safinaidd a symudodd i’r safle hwn cyn 1157, pan ddaeth yn gysylltiedig ag abaty Sistersaidd Buildwas; mae ei gynllun yn nodweddiadol o dai’r Sistersiaid; diddymwyd yn 1536 ac yna bu’n eiddo i deulu Mostyn, Talacre; rhestredig Gradd I fel enghraifft bwysig yng Nghymru o abaty Sistersaidd."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=505", lang="en")

# ---------- Dyffryn Ardudwy: Tomen y Mur and Sarn Helen ----------
CITES["g25-lloyd1-tomen"] = dict(short=("J. E. Lloyd", "J. E. Lloyd"), t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, p. 68",
    by=("John Edward Lloyd, Longmans, Green and Co., 1911", "John Edward Lloyd, Longmans, Green and Co., 1911"),
    note=("The Roman fort near Trawsfynydd was known in the Middle Ages as Mur y Castell and now bears the name Castell Tomen y Mur; its northern and southern approaches are each known by the traditional name of Sarn Helen, ‘Helen’s Causeway’: the northern, no doubt starting from Conovium (Caerhun), is a well-marked track over the hills between Dolwyddelan and Ffestiniog, and the southern, running due south, is visible at Pen y Stryd and for many miles along the ridge between the valleys of the Eden and the Cain.",
          "Adwaenid y gaer Rufeinig ger Trawsfynydd yn yr Oesoedd Canol fel Mur y Castell, a’i henw heddiw yw Castell Tomen y Mur; gelwir y ffyrdd tuag ati o’r gogledd ac o’r de wrth yr enw traddodiadol Sarn Helen: mae’r ffordd ogleddol, a gychwynnai’n ddiau o Conovium (Caerhun), yn llwybr amlwg dros y bryniau rhwng Dolwyddelan a Ffestiniog, ac mae’r ffordd ddeheuol, sy’n rhedeg yn syth tua’r de, i’w gweld ym Mhen y Stryd ac am filltiroedd ar hyd y grib rhwng dyffrynnoedd Eden a Chain."),
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt", lang="en")
