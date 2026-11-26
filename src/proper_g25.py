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
    note=("Two round huts and several rectangular buildings inside a thick stone wall, covering more than a quarter of a football pitch; coins, pottery and glass date the settlement to the late Roman period, the 3rd and 4th centuries, though traces outside the enclosure suggest use since the Iron Age; probably a farming community, with the rectangular buildings perhaps barns and workshops; in Cadw’s care, 0.7 miles north of Llanallgo.",
          "Dau gwt crwn a sawl adeilad petryal o fewn mur carreg trwchus, dros fwy na chwarter cae pêl-droed; mae darnau arian, crochenwaith a gwydr yn dyddio’r anheddiad i ddiwedd cyfnod y Rhufeiniaid, y 3g a’r 4g, er bod olion y tu allan i’r lloc yn awgrymu defnydd ers Oes yr Haearn; cymuned ffermio, mae’n debyg, a’r adeiladau petryal efallai’n ysguboriau a gweithdai; yng ngofal Cadw, 0.7 milltir i’r gogledd o Lanallgo."),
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

# ======================================================================
# Second round (pages fetched for g25)
# ======================================================================
_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur")
_LLOYD_BY = ("John Edward Lloyd, Longmans, Green and Co., 1911", "John Edward Lloyd, Longmans, Green and Co., 1911")
_MORGAN_BY = ("Thomas Morgan, 2nd edition, Newport, 1912", "Thomas Morgan, ail argraffiad, Casnewydd, 1912")

def _dwbby(author):
    return (author + ", Dictionary of Welsh Biography, National Library of Wales",
            author + ", Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")

CITES["g25-morgan-placenames"] = dict(short=("Morgan, Place-names (1912)", "Morgan, Enwau lleoedd (1912)"), t="The Place-names of Wales", by=_MORGAN_BY,
    note=("Moelfre is moel, bare, and bre, hill, a name given to a treeless hill of short grass; Morgan takes Valley for a mangled form of Mael-dy, a house of trade; the Iolo Manuscripts, he says, make Padrig, St Patrick, the builder of the church of Llanbadrig; Pen-y-groes is named after a cottage that stood near a crossway; Beddgelert is variously traced to St Celert, a saint of the 600s also remembered at Llangeler, and to the tradition of Gelert, the faithful hound of Llywelyn the Great, whose grave is pointed out in a field by the churchyard; Trefriw is tref and rhiw, a town on a slope, on a small rise looking over the Vale of Llanrwst; the church of Llangernyw was founded by St Digain in the 400s and probably dedicated to his father, Cystennin Gorneu, a British king, son of Cadwr, prince of Cernyw; Dyserth’s castle rock was known of old as Dincolyn, Castell y Ffaidon and Castell Ceri, held to be the last of the chain of British posts on the Clwydian hills; Pennal lies on Sarn Helen, where the Romans are supposed to have had a station.",
          "Moelfre yw moel a bre, bryn, enw a roddir ar fryn heb goed a glaswellt byr arno; mae Morgan yn cymryd y Fali yn ffurf lygredig ar Mael-dy, tŷ masnach; yn ôl Llawysgrifau Iolo, meddai, Padrig, Sant Padrig, a gododd eglwys Llanbadrig; enwyd Pen-y-groes ar ôl bwthyn a safai ger croesffordd; olrheinir Beddgelert i Sant Celert, sant o’r 600au a gofir hefyd yn Llangeler, ac i draddodiad Gelert, ci ffyddlon Llywelyn Fawr, y dangosir ei fedd mewn cae ger y fynwent; Trefriw yw tref a rhiw, ar godiad bach uwchben Dyffryn Llanrwst; sefydlwyd eglwys Llangernyw gan Sant Digain yn y 400au a’i chysegru, mae’n debyg, i’w dad, Cystennin Gorneu, brenin o’r Brythoniaid, mab Cadwr, tywysog Cernyw; adwaenid craig castell Diserth gynt fel Dincolyn, Castell y Ffaidon a Chastell Ceri, y dywedir mai hi oedd yr olaf yng nghadwyn amddiffynfeydd y Brythoniaid ar fryniau Clwyd; mae Pennal ar Sarn Helen, lle tybir bod gan y Rhufeiniaid orsaf."),
    url="https://archive.org/stream/cu31924028086621/cu31924028086621_djvu.txt", lang="en")

# ---------- Newborough ----------
CITES["g25-lewis-newborough"] = dict(short=("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary"), t="Nangle – Newborough, in A Topographical Dictionary of Wales",
    by=("Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online"),
    note=("Newborough was made a free borough by Edward I; its people were partly employed in making matting, nets, ropes and cordage from the rushes that grew in plenty on the marsh, and a few in fishing.",
          "Gwnaed Niwbwrch yn fwrdeistref rydd gan Edward I; câi ei phobl waith yn rhannol yn gwneud matiau, rhwydi, rhaffau a chordeddau o’r brwyn a dyfai’n doreithiog ar y gors, ac ambell un yn pysgota."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp242-255", lang="en")
CITES["g25-lb-stpeter-newborough"] = dict(short=_CADW, t="Church of St Peter, Newborough (listed building 5553, Grade II*)", by=_LB_BY,
    note=("The chancel and the eastern part of the nave are probably of the early 1300s; the nave was lengthened westwards in the late 1400s or early 1500s and the south porch added; restored in 1850 and 1886; listed as a largely late medieval church with a font of the 1100s and a pair of gravestones of the 1300s.",
          "Mae’r gangell a rhan ddwyreiniol corff yr eglwys o ddechrau’r 1300au mae’n debyg; estynnwyd y corff tua’r gorllewin ddiwedd y 1400au neu ddechrau’r 1500au ac ychwanegu’r porth deheuol; adferwyd yn 1850 ac 1886; rhestredig fel eglwys o ddiwedd yr Oesoedd Canol gan mwyaf, gyda bedyddfaen o’r 1100au a phâr o gerrig beddau o’r 1300au."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=5553", lang="en")

# ---------- Valley ----------
CITES["g25-lb-stanley"] = dict(short=_CADW, t="Stanley Embankment, Valley (listed building 19231, Grade II)", by=_LB_BY,
    note=("Designed by Thomas Telford to carry his new London–Holyhead road across the strait to Holy Island; built by Gill and Hodges and completed in 1822; widened in the late 1840s for the railway; 1,189 m long; listed as a fine example of Telford’s work on the A5.",
          "Cynlluniwyd gan Thomas Telford i gario ei ffordd newydd o Lundain i Gaergybi dros y culfor i Ynys Gybi; codwyd gan Gill a Hodges a’i gwblhau yn 1822; lledwyd ddiwedd y 1840au ar gyfer y rheilffordd; 1,189 m o hyd; rhestredig fel enghraifft wych o waith Telford ar yr A5."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=19231", lang="en")
CITES["g25-coflein-stanley"] = dict(short=_COF, t="Stanley Embankment, A5 Holyhead Road (NPRN 43064)", by=_COF_BY,
    note=("Telford’s causeway between Valley and Holy Island, the last stage of his great road from London to Holyhead; 0.7 miles long and up to 4.8 m high; built by Gill and Hodges and opened in 1823.",
          "Sarn Telford rhwng y Fali ac Ynys Gybi, cam olaf ei ffordd fawr o Lundain i Gaergybi; 0.7 milltir o hyd a hyd at 4.8 m o uchder; codwyd gan Gill a Hodges a’i hagor yn 1823."),
    url="https://coflein.gov.uk/en/site/43064", lang="en")
CITES["g25-lb-valleysignal"] = dict(short=_CADW, t="Valley Station Signal Box (listed building 19233, Grade II)", by=_LB_BY,
    note=("A two-storey timber signal box at the south end of Valley by the level crossing, probably of the mid 1800s, unaltered inside with its lever frames; listed as a well-preserved timber signal box forming a group with the station.",
          "Blwch signal pren deulawr ym mhen deheuol y Fali wrth y groesfan reilffordd, o ganol y 1800au mae’n debyg, heb ei newid y tu mewn a’i fframiau liferi’n aros; rhestredig fel blwch signal pren wedi’i gadw’n dda, mewn grŵp gyda’r orsaf."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=19233", lang="en")
CITES["g25-raf-valley"] = dict(short=("Royal Air Force", "Yr Awyrlu Brenhinol"), t="RAF Valley", by=("Royal Air Force", "Yr Awyrlu Brenhinol"),
    note=("RAF Valley, opened in February 1941 as RAF Rhosneigr, is home to No 4 Flying Training School, which trains RAF and Royal Navy pilots to fly fast jets; the RAF Mountain Rescue Service is also based there.",
          "Mae RAF y Fali, a agorwyd ym mis Chwefror 1941 fel RAF Rhosneigr, yn gartref i Ysgol Hyfforddi Hedfan Rhif 4, sy’n hyfforddi peilotiaid yr Awyrlu a’r Llynges i hedfan jetiau cyflym; yno hefyd mae Gwasanaeth Achub Mynydd yr Awyrlu."),
    url="https://www.raf.mod.uk/our-organisation/stations/raf-valley/", lang="en")
CITES["g25-past-cerrigbach"] = dict(short=("Current Archaeology", "Current Archaeology"), t="The riddle of the lake: Llyn Cerrig Bach and Iron Age Anglesey",
    by=("Current Archaeology 273, published on The Past, 6 October 2016", "Current Archaeology 273, ar The Past, 6 Hydref 2016"),
    note=("The find, some 180 pieces of Iron Age metalwork with animal bones, was made over several weeks in 1942 and 1943 while peat was dredged to steady the dunes around the wartime airfield, and it is now recognised as a discovery of immense importance for understanding Iron Age Wales.",
          "Cafwyd y darganfyddiad, tua 180 o ddarnau o waith metel Oes yr Haearn gydag esgyrn anifeiliaid, dros sawl wythnos yn 1942 a 1943 wrth godi mawn i sadio’r twyni o gwmpas maes awyr y rhyfel, ac fe’i cydnabyddir bellach yn ddarganfyddiad o bwys aruthrol i ddeall Cymru Oes yr Haearn."),
    url="https://the-past.com/feature/the-riddle-of-the-lake-llyn-cerrig-bach-and-iron-age-anglesey/", lang="en")

# ---------- Cemaes ----------
CITES["g25-lb-llanbadrig"] = dict(short=_CADW, t="Church of St Padrig, Llanbadrig (listed building 5356)", by=_LB_BY,
    note=("The church may have origins in the 1100s: its font is of that century, and it is listed in the Norwich Taxation of 1254; the chancel arch may be early 1300s and the east window of the 1500s; in 1884 Henry, third Lord Stanley of Alderley, who had taken up the Muslim faith, paid £700 for a complete restoration, and its coloured glass and tiles are said to reflect his faith.",
          "Gall fod gwreiddiau’r eglwys yn y 1100au: mae ei bedyddfaen o’r ganrif honno, ac fe’i rhestrir yn Nhrethiad Norwich 1254; gall bwa’r gangell fod o ddechrau’r 1300au a’r ffenestr ddwyreiniol o’r 1500au; yn 1884 talodd Henry, trydydd Arglwydd Stanley o Alderley, a oedd wedi troi at y ffydd Fwslimaidd, £700 am ei hadfer yn llwyr, a dywedir bod ei gwydr lliw a’i theils yn adlewyrchu ei ffydd."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=5356", lang="en")
CITES["g25-cemaes-heritage"] = dict(short=("Cemaes Heritage Centre", "Canolfan Treftadaeth Cemaes"), t="Cemaes Heritage Centre", by=("Cwmni Cemaes Cyf.", "Cwmni Cemaes Cyf."),
    note=("The heritage centre in the village celebrates the heritage of Cemaes, the most northerly village and parish in Wales.",
          "Mae’r ganolfan dreftadaeth yn y pentref yn dathlu treftadaeth Cemaes, y pentref a’r plwyf mwyaf gogleddol yng Nghymru."),
    url="https://www.cemaesheritagecentre.org/", lang="en")
CITES["g25-lloyd2-llanbadrig"] = dict(short=("J. E. Lloyd", "J. E. Lloyd"), t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 746", by=_LLOYD_BY,
    note=("Llywelyn ap Gruffudd gave the abbey of Aberconwy the royal chapels of Llanbadrig and Llanbeblig, attached to his courts of Cemais and Caernarfon.",
          "Rhoddodd Llywelyn ap Gruffudd i abaty Aberconwy gapeli brenhinol Llanbadrig a Llanbeblig, a oedd ynghlwm wrth ei lysoedd yng Nghemais a Chaernarfon."),
    url="https://archive.org/details/historyofwalesfr02lloyuoft", lang="en")
CITES["g25-nt-cemlyn"] = dict(short=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), t="Cemlyn, Anglesey", by=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"),
    note=("The National Trust’s page for Cemlyn, Cemaes Bay: a nature reserve on the north coast of Anglesey with a coastline of rocks, small bays and headlands, a shingle ridge and a lagoon of water birds.",
          "Tudalen yr Ymddiriedolaeth Genedlaethol am Gemlyn, Bae Cemaes: gwarchodfa natur ar arfordir gogleddol Môn gydag arfordir o greigiau, baeau bach a phentiroedd, cefnen o raean a lagŵn o adar dŵr."),
    url="https://www.nationaltrust.org.uk/visit/wales/cemlyn", lang="en")

# ---------- Moelfre ----------
CITES["g25-museum-revans"] = dict(short=("Amgueddfa Cymru", "Amgueddfa Cymru"), t="Historic Hero: Lifeboat Coxswain Richard Evans of Moelfre",
    by=("Amgueddfa Cymru – Museum Wales blog, 11 May 2020", "Blog Amgueddfa Cymru, 11 Mai 2020"),
    note=("Richard Evans (1905–2001), coxswain of the Moelfre lifeboat, twice won the RNLI Gold Medal, its highest award for gallantry: first on 27 October 1959, when in hurricane winds he took the reserve lifeboat alongside the Hindlea ten times and saved all eight of her crew, and again in 1966; in 50 years as a lifeboatman he went on 179 launches that saved 281 lives, and in 1978 he was made an honorary bard of the National Eisteddfod.",
          "Enillodd Richard Evans (1905–2001), llywiwr bad achub Moelfre, Fedal Aur yr RNLI, ei gwobr uchaf am wroldeb, ddwywaith: gyntaf ar 27 Hydref 1959, pan aeth â’r bad wrth gefn at yr Hindlea ddeg gwaith mewn corwynt ac achub pob un o’i chriw o wyth, ac eto yn 1966; mewn 50 mlynedd ar y bad achub aeth allan 179 o weithiau ac achub 281 o fywydau, ac yn 1978 fe’i gwnaed yn fardd er anrhydedd gan yr Eisteddfod Genedlaethol."),
    url="https://museum.wales/blog/2177/Historic-Hero-Lifeboat-Coxwain-Richard-Evans-of-Moelfre", lang="en")
CITES["g25-rnli-revans"] = dict(short=("RNLI", "RNLI"), t="Obituary: Richard Evans BEM", by=("The Lifeboat, RNLI", "The Lifeboat, RNLI"),
    note=("Richard Evans, coxswain of the Moelfre lifeboat from 1954 to 1970, joined the crew in 1921 aged 16 and was only the fifth man in history to win two RNLI Gold Medals; for the Hindlea rescue of 1959 he launched with only five crew, in winds gusting to 104 mph, and it took ten attempts to take off her crew of eight.",
          "Bu Richard Evans yn llywiwr bad achub Moelfre o 1954 hyd 1970; ymunodd â’r criw yn 1921 yn 16 oed, a dim ond y pumed dyn erioed i ennill dwy Fedal Aur yr RNLI ydoedd; wrth achub yr Hindlea yn 1959 lansiodd gyda phump o griw yn unig, mewn gwyntoedd hyd at 104 milltir yr awr, a chymerodd ddeg cynnig i godi ei chriw o wyth."),
    url="https://lifeboatmagazinearchive.rnli.org/volume/58/558/obituary-richard-evans-bem", lang="en")
CITES["g25-cadw-llugwytomb"] = dict(short=_CADW, t="Llugwy Chambered Tomb", by=_CADW_BY,
    note=("A late Neolithic tomb roofed by a capstone 5.5 m long and 4.6 m wide, weighing an estimated 25 tons, one of the biggest in Britain; when it was dug in 1908 the bones of men, women and children were found with animal bones, shells, flints, pottery and a bone pin.",
          "Bedd o ddiwedd Oes Newydd y Cerrig â chapfaen 5.5 m o hyd a 4.6 m o led, yn pwyso tua 25 tunnell, un o’r mwyaf ym Mhrydain; pan gloddiwyd ef yn 1908 cafwyd esgyrn dynion, menywod a phlant gydag esgyrn anifeiliaid, cregyn, fflintiau, crochenwaith a phin asgwrn."),
    url="https://cadw.gov.wales/visit/places-to-visit/llugwy-chambered-tomb", lang="en")
CITES["g25-cadw-capelllugwy"] = dict(short=_CADW, t="Capel Llugwy", by=_CADW_BY,
    note=("A ruined chapel of the 1100s in a lonely spot overlooking Lligwy Bay, probably built in stone on the site of an older timber church, and likely the only remnant of a sizeable community.",
          "Capel adfeiliedig o’r 1100au mewn man unig uwchben Traeth Lligwy, a godwyd mewn carreg ar safle eglwys bren hŷn mae’n debyg, ac sy’n debygol o fod yr unig olion o gymuned go fawr."),
    url="https://cadw.gov.wales/visit/places-to-visit/capel-llugwy", lang="en")

# ---------- Y Felinheli ----------
CITES["g25-coflein-felinheli"] = dict(short=_COF, t="Y Felinheli Harbour (NPRN 96228)", by=_COF_BY,
    note=("The docks began in 1793, when the Assheton-Smith family of Vaynol built a small quay on a marshy inlet to ship the slate of their Dinorwic quarries, just below a corn mill worked by the tide which gave the place its Welsh name, Y Felinheli; the quays were extended in stages until the tidal ‘cei mawr’ was finished in 1844–5, and rebuilt for non-tidal working in 1897–1900; the quays have since been redeveloped for housing, though structures of the slate-shipping era survive.",
          "Dechreuodd y dociau yn 1793, pan gododd teulu Assheton-Smith o’r Faenol gei bach ar gilfach gorsiog i allforio llechi eu chwareli yn Ninorwig, ychydig islaw melin ŷd a weithiai ar y llanw ac a roddodd i’r lle ei enw Cymraeg, y Felinheli; estynnwyd y ceiau fesul cam nes cwblhau’r ‘cei mawr’ llanw yn 1844–5, a’u hailgodi ar gyfer gwaith heb lanw yn 1897–1900; mae’r ceiau wedi’u hailddatblygu’n dai, er bod adeiladwaith o oes allforio’r llechi wedi goroesi."),
    url="https://coflein.gov.uk/en/site/96228", lang="en")
CITES["g25-lb-felinhelidock"] = dict(short=_CADW, t="Dock System at Y Felinheli (listed building 17380, Grade II)", by=_LB_BY,
    note=("A complete dock system with entrance lock, long dock crossed by a bascule bridge and a dry dock, built between April 1897 and December 1900 to Frank Oswell’s design at a cost of £18,527; Port Dinorwic was developed from the 1790s by the Assheton-Smiths of Vaynol, whose quarries produced by the late 1890s almost a quarter of all Welsh slate; listed as a remarkable complete dock system built to serve a Welsh industry of world importance.",
          "System ddociau gyflawn gyda loc mynediad, doc hir a phont godi drosto a doc sych, a godwyd rhwng Ebrill 1897 a Rhagfyr 1900 i gynllun Frank Oswell am £18,527; datblygwyd Port Dinorwic o’r 1790au gan deulu Assheton-Smith o’r Faenol, a gynhyrchai eu chwareli erbyn diwedd y 1890au bron chwarter holl lechi Cymru; rhestredig fel system ddociau gyflawn ryfeddol a godwyd i wasanaethu diwydiant Cymreig o bwys byd-eang."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=17380", lang="en")
CITES["g25-gwynedd-census2021"] = dict(short=("Gwynedd Council", "Cyngor Gwynedd"), t="Census Results 2021 – the Welsh Language",
    by=("Emyr Edwards, report to Gwynedd Council’s Language Committee, 30 January 2023", "Emyr Edwards, adroddiad i Bwyllgor Iaith Cyngor Gwynedd, 30 Ionawr 2023"),
    note=("Census 2021 shares of people aged 3 and over able to speak Welsh, by neighbourhood (LSOA), with 2011 for comparison: Penygroes 83.0% (86.8% in 2011), one of the five highest in Gwynedd; Talysarn 69.8% (70.7%); Y Felinheli 68.3% (64.3%), one of the five greatest rises; Dyffryn Ardudwy and Llanbedr 46.7% (41.5%); and for the Bala and Penllyn area, which takes in Llanuwchllyn, 73.1%.",
          "Cyfran y bobl 3 oed a hŷn a fedrai siarad Cymraeg yng Nghyfrifiad 2021, fesul cymdogaeth (ACEHI), gyda 2011 i’w cymharu: Pen-y-groes 83.0% (86.8% yn 2011), un o’r pump uchaf yng Ngwynedd; Tal-y-sarn 69.8% (70.7%); y Felinheli 68.3% (64.3%), un o’r pum cynnydd mwyaf; Dyffryn Ardudwy a Llanbedr 46.7% (41.5%); ac ardal y Bala a Phenllyn, sy’n cynnwys Llanuwchllyn, 73.1%."),
    url="https://democracy.cyngor.gwynedd.gov.uk/documents/s36992/Report%20Census%20results%202021%20-%20the%20Welsh%20Language.pdf", lang="en")
CITES["g25-coflein-stmary-felinheli"] = dict(short=_COF, t="Eglwys Santes Fair, y Felinheli (NPRN 43784)", by=_COF_BY,
    note=("St Mary’s church was built in Early English style in 1865 to designs by J. G. Weightman, of grey rubble with yellow sandstone dressings; the south transept was added in 1890, and a planned west spire was never built because of poor ground; its stained glass is by O’Connor, Jones and Willis, and Percy Bacon Brothers.",
          "Codwyd eglwys y Santes Fair yn null y Gothig Cynnar yn 1865 i gynllun J. G. Weightman, o rwbel llwyd gyda manylion o dywodfaen melyn; ychwanegwyd y transept deheuol yn 1890, ac ni chodwyd y meindwr gorllewinol a fwriadwyd am fod y tir yn wael; mae ei gwydr lliw gan O’Connor, Jones a Willis, a Percy Bacon Brothers."),
    url="https://coflein.gov.uk/en/site/43784/", lang="en")

# ---------- Penygroes and Talysarn ----------
CITES["g25-mls-dyffrynnantlle"] = dict(short=("My Local School", "Fy Ysgol Leol"), t="Ysgol Dyffryn Nantlle (school 6614007)", by=("Welsh Government, My Local School", "Llywodraeth Cymru, Fy Ysgol Leol"),
    note=("Ysgol Dyffryn Nantlle, Penygroes, is a Welsh-medium secondary school for ages 11 to 19, maintained by Gwynedd Council.",
          "Ysgol uwchradd Gymraeg ar gyfer oedran 11 i 19 yw Ysgol Dyffryn Nantlle, Pen-y-groes, a gynhelir gan Gyngor Gwynedd."),
    url="https://mylocalschool.gov.wales/School/6614007?lang=en", lang="en")
CITES["g25-coflein-dorothea"] = dict(short=_COF, t="Dorothea Quarry (NPRN 40539)", by=_COF_BY,
    note=("One of the iconic slate quarries of north-west Wales (Gwynedd), opened in 1829, where smaller quarries grew together into one giant pit, now flooded; it closed in 1970; its Cornish beam engine was one of the last installed and is the youngest survivor in Britain; part of the Slate Landscape of Northwest Wales World Heritage Site, inscribed in July 2020.",
          "Un o chwareli llechi eiconig gogledd-orllewin Cymru (Gwynedd), a agorwyd yn 1829, lle tyfodd chwareli llai yn un twll anferth, dan ddŵr heddiw; caeodd yn 1970; roedd ei pheiriant trawst Cernywaidd yn un o’r olaf a osodwyd a hi yw’r ieuengaf sydd wedi goroesi ym Mhrydain; rhan o Safle Treftadaeth y Byd Tirwedd Llechi Gogledd-orllewin Cymru, a arysgrifwyd ym mis Gorffennaf 2020."),
    url="https://coflein.gov.uk/en/site/40539", lang="en")
CITES["g25-lb-dorotheaengine"] = dict(short=_CADW, t="Engine House, Boilerhouse, Bunker and remains of chimney, Dorothea Quarry (listed building 22901, Grade II*)", by=_LB_BY,
    note=("Dorothea quarry was opened in 1829 by William Turner and John Morgan and owned from 1853 by the Williams family until it closed in 1970; in 1904 a Cornish beam engine made by Holman Brothers of Camborne was installed, replacing water power, to lift wagons from the pits and pump the workings through a shaft about 140 m deep; it was in regular use until 1952; listed as the only engine house in the Gwynedd slate industry with its Cornish beam engine still in place.",
          "Agorwyd chwarel Dorothea yn 1829 gan William Turner a John Morgan, a bu’n eiddo i deulu Williams o 1853 nes iddi gau yn 1970; yn 1904 gosodwyd peiriant trawst Cernywaidd gan Holman Brothers o Camborne, yn lle pŵer dŵr, i godi wagenni o’r pyllau ac i bwmpio’r gweithfeydd drwy siafft tua 140 m o ddyfnder; bu mewn defnydd cyson hyd 1952; rhestredig fel yr unig dŷ injan yn niwydiant llechi Gwynedd a’i beiriant trawst Cernywaidd yn ei le o hyd."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=22901", lang="en")
CITES["g25-dwb-johnjones"] = dict(short=_DWB, t="JONES, JOHN (1796 – 1857), Calvinistic Methodist minister, a celebrated and unusually forceful preacher", by=_dwbby("Gwilym Arthur Edwards"),
    note=("Born 1 March 1796 at Tan-y-castell, Dolwyddelan; he worked in a quarry at Trefriw, where Ieuan Glan Geirionydd taught him; he began to preach in 1821; in 1823 he worked in the Tal-y-sarn and Llanllyfni quarry and married Fanny Edwards, and in 1824 left the quarry for his wife’s shop; in 1850–2 he and others bought the Dorothea quarry; ordained in 1829, he was one of the most powerful preachers ever known in Wales; he died 16 August 1857.",
          "Ganed 1 Mawrth 1796 yn Nhan-y-castell, Dolwyddelan; gweithiodd mewn chwarel yn Nhrefriw, lle cafodd addysg gan Ieuan Glan Geirionydd; dechreuodd bregethu yn 1821; yn 1823 gweithiai yn chwarel Tal-y-sarn a Llanllyfni a phriododd Fanny Edwards, ac yn 1824 gadawodd y chwarel am siop ei wraig; yn 1850–2 prynodd ef ac eraill chwarel Dorothea; ordeiniwyd ef yn 1829, ac roedd yn un o’r pregethwyr grymusaf a welodd Cymru erioed; bu farw 16 Awst 1857."),
    url="https://biography.wales/article/s-JONE-JOH-1796", url_cy="https://bywgraffiadur.cymru/article/s-JONE-JOH-1796")

# ---------- Beddgelert ----------
CITES["g25-hpn-bekelert"] = dict(short=("Historic Place Names", "Enwau Lleoedd Hanesyddol"), t="Bekelert – recorded name (Beddgelert)",
    by=("List of Historic Place Names of Wales, RCAHMW", "Rhestr o Enwau Lleoedd Hanesyddol Cymru, CBHC"),
    note=("The form Bekelert, for Beddgelert in Caernarfonshire, is recorded in 1258, from Littere Wallie.",
          "Cofnodir y ffurf Bekelert, am Feddgelert yn sir Gaernarfon, yn 1258, o Littere Wallie."),
    url="https://historicplacenames.rcahmw.gov.uk/placenames/recordedname/dc524023-1a5e-4756-a462-17ab19448994", lang="en")
CITES["g25-monasticwales-beddgelert"] = dict(short=("Monastic Wales", "Cymru Fynachaidd"), t="Beddgelert (Priory)", by=("Monastic Wales database", "Cronfa ddata Monastic Wales"),
    note=("Beddgelert Priory was founded about 1200 by or with the princes of Gwynedd on an early medieval religious site, and became Augustinian before 1240, under the patronage of Llywelyn the Great; its records were lost in a fire of 1283; no claustral buildings survive, but the parish church of St Mary keeps medieval work of the mid 1200s; dissolved in 1536.",
          "Sefydlwyd Priordy Beddgelert tua 1200 gan dywysogion Gwynedd neu gyda hwy ar safle crefyddol cynnar, a daeth yn Awstinaidd cyn 1240, dan nawdd Llywelyn Fawr; collwyd ei gofnodion mewn tân yn 1283; nid oes dim o adeiladau’r clas yn aros, ond mae eglwys blwyf y Santes Fair yn cadw gwaith canoloesol o ganol y 1200au; diddymwyd yn 1536."),
    url="https://monasticwales.org/site/42", lang="en")
CITES["g25-festrail-whr"] = dict(short=("Ffestiniog & Welsh Highland Railways", "Rheilffyrdd Ffestiniog ac Eryri"), t="Welsh Highland Railway History",
    by=("Ffestiniog & Welsh Highland Railways", "Rheilffyrdd Ffestiniog ac Eryri"),
    note=("The rebuilt Welsh Highland Railway reopened in stages from Caernarfon in 1997; public services reached Beddgelert in 2009 and the line opened through to Porthmadog in 2011, making the 26-mile line the UK’s longest heritage railway.",
          "Ailagorwyd Rheilffordd Eryri fesul cam o Gaernarfon o 1997; cyrhaeddodd gwasanaethau cyhoeddus Feddgelert yn 2009 ac agorwyd y lein yr holl ffordd i Borthmadog yn 2011, gan wneud y lein 26 milltir yn rheilffordd dreftadaeth hiraf y DU."),
    url="https://www.festrail.co.uk/welsh-highland-railway-history/", lang="en")

# ---------- Dyffryn Ardudwy, Llanuwchllyn, Pennal ----------
CITES["g25-cadw-dyffryntomb"] = dict(short=_CADW, t="Dyffryn Ardudwy Chambered Tomb", by=_CADW_BY,
    note=("A pair of Neolithic tombs on a hillside overlooking Cardigan Bay, built several generations apart: the smaller western chamber, a dolmen with two portal stones and a high blocking slab, came first; the larger eastern tomb was later built under a wedge-shaped cairn some 30 m long that took in its neighbour; both are very well preserved.",
          "Pâr o feddrodau o Oes Newydd y Cerrig ar lethr uwchben Bae Ceredigion, a godwyd sawl cenhedlaeth ar wahân: daeth y siambr orllewinol leiaf, cromlech â dau faen porth a llech gau uchel, gyntaf; codwyd y bedd dwyreiniol mwyaf wedyn dan garnedd ar ffurf lletem tua 30 m o hyd a gymerodd ei chymydog i mewn iddi; mae’r ddwy wedi’u cadw’n dda iawn."),
    url="https://cadw.gov.wales/visit/places-to-visit/dyffryn-ardudwy-chambered-tomb", lang="en")
CITES["g25-cadw-caergai"] = dict(short=_CADW, t="Caer Gai (listed building 4683, Grade II*)", by=_LB_BY,
    note=("A gentry house about 1 mile north of Llanuwchllyn, the seat of the Vaughans of Caer Gai, standing inside a large Roman camp whose ramparts and ditches are still well defined; by legend the camp became the seat of Cai Hir ap Cymyr, the foster-father of King Arthur, who is said to have been brought up here; the house was rebuilt about 1650 by the poet and translator Captain Rowland Vaughan after it was burned in 1645.",
          "Plasty tua 1 filltir i’r gogledd o Lanuwchllyn, cartref teulu Fychan Caer Gai, o fewn gwersyll Rhufeinig mawr y mae ei ragfuriau a’i ffosydd yn amlwg o hyd; yn ôl y chwedl daeth y gwersyll yn gartref i Gai Hir ap Cymyr, tad maeth y Brenin Arthur, y dywedir iddo gael ei fagu yma; ailgodwyd y tŷ tua 1650 gan y bardd a’r cyfieithydd Capten Rowland Fychan wedi iddo gael ei losgi yn 1645."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=4683", lang="en")
CITES["g25-blr"] = dict(short=("Bala Lake Railway", "Rheilffordd Llyn Tegid"), t="Bala Lake Railway – Rheilffordd Llyn Tegid", by=("Bala Lake Railway", "Rheilffordd Llyn Tegid"),
    note=("Rheilffordd Llyn Tegid runs narrow-gauge steam trains on a nine-mile return journey alongside Bala Lake, and its trust is raising over £4 million to carry the line into Bala town.",
          "Mae Rheilffordd Llyn Tegid yn rhedeg trenau stêm lein gul ar daith naw milltir yno ac yn ôl ar hyd glan Llyn Tegid, ac mae ei hymddiriedolaeth yn codi dros £4 miliwn i estyn y lein i dref y Bala."),
    url="https://www.bala-lake-railway.co.uk/", lang="en")
CITES["g25-lloyd1-cefncaer"] = dict(short=("J. E. Lloyd", "J. E. Lloyd"), t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 70 and 74", by=_LLOYD_BY,
    note=("The fort at Cefn Caer, a little south-east of Pennal, has yielded coins, small finds and, in 1866, the remains of a hypocaust; built of stone brought from a distance, it was plainly meant to guard the passage of the Dyfi, and a pitched way, a ‘sarn’, leads to the river bank; a road ran south from Cefn Caer into Ceredigion and, from the Wyre onwards, bears the name Sarn Helen.",
          "Cafwyd yn y gaer yng Nghefn Caer, ychydig i’r de-ddwyrain o Bennal, ddarnau arian, mân wrthrychau ac, yn 1866, olion hypocawst; fe’i codwyd o gerrig a gludwyd o bell, yn amlwg i warchod croesfan Dyfi, ac mae ffordd balmantog, ‘sarn’, yn arwain at lan yr afon; rhedai ffordd tua’r de o Gefn Caer i Geredigion ac, o’r Wyre ymlaen, mae’n dwyn yr enw Sarn Helen."),
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt", lang="en")

# ---------- Penmachno, Ysbyty Ifan ----------
CITES["g25-pc-penmachnomill"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="A worker at Penmachno Woollen Mill, 1952",
    by=("Geoff Charles, National Library of Wales, on People’s Collection Wales", "Geoff Charles, Llyfrgell Genedlaethol Cymru, ar Gasgliad y Werin Cymru"),
    note=("A photograph by Geoff Charles of a worker at Penmachno Woollen Mill, published in Y Cymro on 24 April 1952; held by the National Library of Wales.",
          "Ffotograff gan Geoff Charles o weithiwr ym Melin Wlân Penmachno, a gyhoeddwyd yn Y Cymro ar 24 Ebrill 1952; yng ngofal Llyfrgell Genedlaethol Cymru."),
    url="https://www.peoplescollection.wales/items/378", lang="en")
CITES["g25-cms-rhys"] = dict(short=("Church Monuments Society", "Church Monuments Society"), t="Hero of Bosworth: Rhys ap Maredudd of Ysbyty Ifan",
    by=("Church Monuments Society, Monument of the Month, October 2022", "Church Monuments Society, Cofeb y Mis, Hydref 2022"),
    note=("Rhys ap Maredudd of Ysbyty Ifan led a troop of local men to support Henry at Bosworth and rescued Henry’s banner, the Red Dragon of Cadwaladr, when it fell on the field; of the three alabaster effigies in St John’s church, the one in late medieval armour most likely shows Rhys, with members of his family; older sandstone slabs remember Cynwrig ap Llywarch (died about 1330) and Marured, daughter and co-heiress of Hywel of Rhoswnog, with (probably) her husband Hywel; the Knights of St John had a commandery here with the privilege of sanctuary.",
          "Arweiniodd Rhys ap Maredudd o Ysbyty Ifan fintai o wŷr lleol i gefnogi Harri yn Bosworth, ac achubodd faner Harri, Draig Goch Cadwaladr, pan syrthiodd ar y maes; o’r tair delw alabastr yn eglwys Sant Ioan, mae’r un mewn arfwisg o ddiwedd yr Oesoedd Canol yn dangos Rhys mae’n debyg, gydag aelodau o’i deulu; mae slabiau tywodfaen hŷn yn cofio Cynwrig ap Llywarch (bu farw tua 1330) a Marured, merch a chyd-aeres Hywel o Roswnog, gyda’i gŵr Hywel (mae’n debyg); roedd gan Farchogion Sant Ioan gomandri yma a braint nawdd."),
    url="https://churchmonumentssociety.org/monument-of-the-month/hero-of-bosworth-or-leader-of-outlaws-rhys-ap-maredudd-of-ysbyty-ifan", lang="en")

# ---------- Llangernyw, Trefriw ----------
CITES["g25-countryfile-yew"] = dict(short=("Countryfile", "Countryfile"), t="6 oldest trees in the UK", by=("Countryfile.com (BBC Countryfile Magazine)", "Countryfile.com (BBC Countryfile Magazine)"),
    note=("The Llangernyw Yew is believed by some to be between 4,000 and 5,000 years old; its trunk is split in two; it is the oldest known tree in Wales.",
          "Cred rhai fod Ywen Llangernyw rhwng 4,000 a 5,000 oed; mae ei boncyff wedi hollti’n ddau; hi yw’r goeden hynaf y gwyddys amdani yng Nghymru."),
    url="https://www.countryfile.com/wildlife/trees-plants/oldest-trees-uk", lang="en")
CITES["g25-lb-hafodunos"] = dict(short=_CADW, t="Hafodunos Hall, Llangernyw (listed building 262, Grade I)", by=_LB_BY,
    note=("Built in 1861–66 to the design of Sir George Gilbert Scott for H. R. Sandbach of Liverpool, in a Venetian-inspired Gothic style; Scott’s only domestic work in Wales and arguably his most important building here; the Sandbachs were among the chief patrons of the great Welsh sculptor John Gibson, and plaster reliefs by Gibson remain in the house; listed Grade I.",
          "Codwyd yn 1861–66 i gynllun Syr George Gilbert Scott i H. R. Sandbach o Lerpwl, mewn arddull Gothig o ysbrydoliaeth Fenisaidd; unig waith domestig Scott yng Nghymru a’i adeilad pwysicaf yma, gellid dadlau; roedd teulu Sandbach ymhlith prif noddwyr y cerflunydd mawr o Gymro John Gibson, ac mae cerfweddau plastr gan Gibson yn y tŷ o hyd; rhestredig Gradd I."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=262", lang="en")
CITES["g25-dwb-henryjones"] = dict(short=_DWB, t="JONES, Sir HENRY (1852 – 1922), philosopher", by=_dwbby("Daniel Davies"),
    note=("Born at Llangernyw on 30 November 1852, the son of a shoemaker, and apprenticed to his father at 12; after a hard struggle for education he became professor of moral philosophy at Glasgow in 1894, in succession to Edward Caird; knighted in 1912; in 1934 a memorial fund was set up to acquire and keep his birthplace at Llangernyw.",
          "Ganed yn Llangernyw ar 30 Tachwedd 1852, mab i grydd, a’i brentisio i’w dad yn 12 oed; wedi brwydr galed am addysg daeth yn athro athroniaeth foesol yn Glasgow yn 1894, yn olynydd i Edward Caird; urddwyd yn farchog yn 1912; yn 1934 sefydlwyd cronfa goffa i brynu a chadw ei fan geni yn Llangernyw."),
    url="https://biography.wales/article/s-JONE-HEN-1852", url_cy="https://bywgraffiadur.cymru/article/s-JONE-HEN-1852")
CITES["g25-welshmills-trefriw"] = dict(short=("Welsh Mills Society", "Cymdeithas Melinau Cymru"), t="Trefriw Woollen Mills", by=("Cymdeithas Melinau Cymru – Welsh Mills Society", "Cymdeithas Melinau Cymru"),
    note=("The mill began as a pandy, a fulling mill, on the fast-flowing river Crafnant, and had been working for over 30 years when Thomas Williams bought it in 1859; it is still owned and run by the same family, and a hydro-electric turbine of 1947 driven by the river powers its machinery.",
          "Dechreuodd y felin fel pandy ar afon gyflym Crafnant, ac roedd wedi gweithio ers dros 30 mlynedd pan brynodd Thomas Williams hi yn 1859; mae’r un teulu’n berchen arni ac yn ei rhedeg o hyd, ac mae tyrbin trydan dŵr o 1947 a yrrir gan yr afon yn rhoi pŵer i’w pheiriannau."),
    url="https://welshmills.org/mills-in-wales/mills-open/trefriw-woollen-mills-2/", lang="en")
CITES["g25-dwb-gwilymcowlyd"] = dict(short=_DWB, t="ROBERTS, WILLIAM JOHN (Gwilym Cowlyd; 1828 – 1904), poet, printer, bookseller, bibliophile", by=_dwbby("Henry Parry Jones"),
    note=("Born at Trefriw in 1828, a nephew of Ieuan Glan Geirionydd; in 1863 he founded the Gorsedd of Geirionydd, and under his presidency Arwest Glan Geirionydd, an eisteddfod with its own gorsedd, was held every year near Llyn Geirionydd, near the reputed birthplace of Taliesin; he died at Llanrwst in December 1904.",
          "Ganed yn Nhrefriw yn 1828, nai i Ieuan Glan Geirionydd; yn 1863 sefydlodd Orsedd Geirionydd, a than ei lywyddiaeth cynhelid Arwest Glan Geirionydd, eisteddfod â’i gorsedd ei hun, bob blwyddyn ger Llyn Geirionydd, ger man geni tybiedig Taliesin; bu farw yn Llanrwst ym mis Rhagfyr 1904."),
    url="https://biography.wales/article/s-ROBE-JOH-1828", url_cy="https://bywgraffiadur.cymru/article/s-ROBE-JOH-1828")

# ---------- Glan Conwy ----------
CITES["g25-lb-glanconwy-church"] = dict(short=_CADW, t="Parish Church of St Ffraid, Llansanffraid Glan Conwy (listed building 216, Grade II)", by=_LB_BY,
    note=("An early site associated with St Ffraid; the present church, by John Welch, of 1839–40, replaced a double-naved church of the Perpendicular period; its west window has figurative stained glass of about 1500, probably from the medieval church; a tablet from the old church remembers Ellen, wife of Edmund Williams of Conwy (died 1643), and another the Venerable Hugh Chambres Jones of Bryn Eisteddfod, Archdeacon of Essex; a sundial in the walled churchyard is dated 1736.",
          "Safle cynnar sy’n gysylltiedig â Santes Ffraid; codwyd yr eglwys bresennol gan John Welch yn 1839–40 yn lle eglwys ddeugorff o’r cyfnod Perpendicwlar; mae gan ei ffenestr orllewinol wydr lliw darluniadol o tua 1500, o’r eglwys ganoloesol mae’n debyg; mae llechen o’r hen eglwys yn cofio Ellen, gwraig Edmund Williams o Gonwy (bu farw 1643), ac un arall yr Hybarch Hugh Chambres Jones o Fryn Eisteddfod, Archddiacon Essex; mae deial haul yn y fynwent gaerog wedi’i ddyddio 1736."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=216", lang="en")
CITES["g25-lb-bryneisteddfod"] = dict(short=_CADW, t="Bryn Eisteddfod (listed building 17030, Grade II)", by=_LB_BY,
    note=("An early site on high ground at the mouth of the Conwy estuary, 1 mile north-east of the village; its name comes from an old stone said by tradition to have served as the seat of the elders at their meetings; the main house was built probably in the 1760s by Canon John Jones, and remodelled in Tudor style from 1833 by his grandson Hugh Chambres Jones, Archdeacon of Essex.",
          "Safle cynnar ar dir uchel wrth aber afon Conwy, 1 filltir i’r gogledd-ddwyrain o’r pentref; daw ei enw o hen garreg y dywedir yn ôl traddodiad iddi fod yn sedd i’r henuriaid yn eu cyfarfodydd; codwyd y prif dŷ yn y 1760au mae’n debyg gan y Canon John Jones, a’i ail-lunio yn null y Tuduriaid o 1833 gan ei ŵyr Hugh Chambres Jones, Archddiacon Essex."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=17030", lang="en")

# ---------- Dyserth, Bodelwyddan, Greenfield ----------
CITES["g25-lb-dyserth-church"] = dict(short=_CADW, t="Church of St Bridget, Dyserth (listed building 1394, Grade II*)", by=_LB_BY,
    note=("Dedicated to St Cwyfan and to St Ffraid or Bride, now St Bridget, with a well of St Cwyfan nearby; Domesday Book (1086) names a church with a priest; the fabric goes back to the 1100s and 1200s and the nave roof is dated 1579; Sir Gilbert Scott restored it in 1873–5; the east window keeps medieval glass: the twelve apostles in the tracery, given by Archdeacon Tubney in 1430, and a Jesse with the Virgin and Child at the top, given by Archdeacon Conwy in 1508–31.",
          "Cysegrwyd i Sant Cwyfan ac i Santes Ffraid, neu Bride, Santes Bridget heddiw, gyda ffynnon Sant Cwyfan gerllaw; enwir eglwys ag offeiriad yn Llyfr Domesday (1086); mae’r adeiladwaith yn mynd yn ôl i’r 1100au a’r 1200au ac mae to corff yr eglwys wedi’i ddyddio 1579; adferwyd hi gan Syr Gilbert Scott yn 1873–5; mae’r ffenestr ddwyreiniol yn cadw gwydr canoloesol: y deuddeg apostol yn y rhwyllwaith, rhodd yr Archddiacon Tubney yn 1430, a choeden Jesse gyda’r Forwyn a’r Plentyn ar y brig, rhodd yr Archddiacon Conwy yn 1508–31."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=1394", lang="en")
CITES["g25-lb-marblechurch"] = dict(short=_CADW, t="Church of St Margaret (The Marble Church), Bodelwyddan (listed building 1377, Grade II*)", by=_LB_BY,
    note=("Raised by Lady Margaret Willoughby de Broke as a memorial to her husband, to the design of John Gibson of Westminster; foundation stone laid 24 July 1856, consecrated 23 August 1860, at a cost of £60,000; the outside is of local limestone from the hills south of Abergele and the spire rises over 60 m; the inside earned it the name ‘the Marble Church’ from its many marbles, among them red Griotte, Belgian Red, Anglesey and Sicilian; many headstones of the Great War in the churchyard come from the hospital and camp at Kinmel Park.",
          "Codwyd gan yr Arglwyddes Margaret Willoughby de Broke er cof am ei gŵr, i gynllun John Gibson o Westminster; gosodwyd y garreg sylfaen 24 Gorffennaf 1856 a’i chysegru 23 Awst 1860, am £60,000; mae’r tu allan o galchfaen lleol o’r bryniau i’r de o Abergele ac mae’r meindwr dros 60 m; o’r tu mewn y cafodd yr enw ‘yr Eglwys Farmor’, o’i marmor niferus, yn eu plith Griotte coch, Coch Gwlad Belg, marmor Môn a Sisili; daw llawer o gerrig beddau’r Rhyfel Mawr yn y fynwent o’r ysbyty a’r gwersyll ym Mharc Cinmel."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=1377", lang="en")
CITES["g25-cadw-sam-trenches"] = dict(short=_CADW, t="First World War Practice Trenches at Bodelwyddan Park (scheduled monument FL186)", by=_SAM_BY,
    note=("Two firing trenches about 1 m deep and 1 m wide, the front one sharply traversed, joined by zig-zag communication trenches, with a possible command post uphill to the west; numerous shell holes show the trenches were used for live-firing training; scheduled in 1995 as of national importance.",
          "Dwy ffos danio tua 1 m o ddyfnder ac 1 m o led, y flaenaf yn igam-ogam siarp, wedi’u cysylltu gan ffosydd cyfathrebu igam-ogam, gyda safle gorchymyn posibl i fyny’r llethr i’r gorllewin; dengys tyllau sielau niferus i’r ffosydd gael eu defnyddio i hyfforddi â thanio byw; cofrestrwyd yn 1995 fel heneb o bwys cenedlaethol."),
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=2231", lang="en")
CITES["g25-coflein-trenches"] = dict(short=_COF, t="Bodelwyddan Park Army Practice Trenches (NPRN 268142)", by=_COF_BY,
    note=("First World War practice trenches in Bodelwyddan Park: two firing trenches linked by zig-zag communication trenches, surrounded by shell holes from live-ammunition training, with extensions to the south and south-east and a probable command post.",
          "Ffosydd ymarfer y Rhyfel Byd Cyntaf ym Mharc Bodelwyddan: dwy ffos danio wedi’u cysylltu gan ffosydd cyfathrebu igam-ogam, a thyllau sielau o hyfforddi â bwledi byw o’u cwmpas, gydag estyniadau i’r de a’r de-ddwyrain a safle gorchymyn tebygol."),
    url="https://coflein.gov.uk/en/site/268142", lang="en")
CITES["g25-bodelwyddan-castle"] = dict(short=("Bodelwyddan Castle", "Castell Bodelwyddan"), t="History of the Castle", by=("Bodelwyddan Castle Trust (archived page, 2012)", "Ymddiriedolaeth Castell Bodelwyddan (tudalen archif, 2012)"),
    note=("The history of the house and estate goes back before 1460, and its link with the Williams family from about 1690; the castle seen today is the work of Sir John Hay Williams between 1830 and 1852; in the First World War the house was a recuperation hospital and its grounds were used by Kinmel Camp for trench-warfare training; from 1920 to 1982 it was Lowther College, a girls’ school.",
          "Mae hanes y tŷ a’r stad yn mynd yn ôl cyn 1460, a’r cysylltiad â theulu Williams o tua 1690; gwaith Syr John Hay Williams rhwng 1830 a 1852 yw’r castell a welir heddiw; yn y Rhyfel Byd Cyntaf bu’r tŷ’n ysbyty adfer a defnyddiwyd ei diroedd gan Wersyll Cinmel i hyfforddi rhyfela mewn ffosydd; o 1920 hyd 1982 bu’n Goleg Lowther, ysgol i ferched."),
    url="https://web.archive.org/web/20121225231946/http://www.bodelwyddan-castle.co.uk/history.html", lang="en")
CITES["g25-coflein-greenfieldmills"] = dict(short=_COF, t="Greenfield Mills; Greenfield Copper and Brass Company, Greenfield Valley, Holywell (NPRN 41173)", by=_COF_BY,
    note=("The site of a large complex of copper works set up by the Parys Mine Company under Thomas Williams of Llanidan, the ‘Copper King’: ore from Parys Mountain was smelted elsewhere and made into goods at Greenfield, where a hammer mill was built in 1783, a copper rolling mill in 1787 and in 1788 a mill making copper rollers for printing cloth; by 1790 there were also a brass works, a wire mill and a forge; from 1787 to 1792 the Parys companies gave Williams virtual control of Britain’s copper industry.",
          "Safle cyfadeilad mawr o weithfeydd copr a sefydlwyd gan Gwmni Mwynglawdd Parys dan Thomas Williams o Lanidan, ‘Brenin Copr’: toddid mwyn Mynydd Parys mewn mannau eraill a’i wneud yn nwyddau ym Maes-glas, lle codwyd melin forthwylion yn 1783, melin rolio copr yn 1787 ac yn 1788 felin yn gwneud rholeri copr i argraffu brethyn; erbyn 1790 roedd yno hefyd waith pres, melin wifrau a gefail; o 1787 hyd 1792 rhoddai cwmnïau Parys reolaeth bron yn llwyr ar ddiwydiant copr Prydain i Williams."),
    url="https://coflein.gov.uk/en/site/41173/", lang="en")
CITES["g25-cadw-basingwerk"] = dict(short=_CADW, t="Basingwerk Abbey", by=_CADW_BY,
    note=("Part of the network of Cistercian houses in Wales, founded in 1131 and much remodelled in the 1200s; its oldest part is the chapter house of the 1100s, and its finest surviving room the monks’ dining hall; it is the starting point of the North Wales Pilgrim’s Way to Bardsey; it stands near Greenfield, a mile from St Winefride’s Chapel and Well.",
          "Rhan o rwydwaith tai’r Sistersiaid yng Nghymru, a sefydlwyd yn 1131 ac a ail-luniwyd yn helaeth yn y 1200au; ei ran hynaf yw’r cabidyldy o’r 1100au, a’i hystafell orau sydd wedi goroesi yw ffreutur y mynachod; dyma fan cychwyn Llwybr Pererinion Gogledd Cymru i Ynys Enlli; saif ger Maes-glas, filltir o Gapel a Ffynnon Gwenffrewi."),
    url="https://cadw.gov.wales/visit/places-to-visit/basingwerk-abbey", lang="en")
CITES["g25-greenfieldvalley"] = dict(short=("Greenfield Valley Heritage Park", "Parc Treftadaeth Dyffryn Maes Glas"), t="Greenfield Valley Heritage Park", by=("Greenfield Valley (registered charity 518532)", "Dyffryn Maes Glas (elusen gofrestredig 518532)"),
    note=("The heritage park has 70 acres of woodland with lakes, streams, ancient monuments and historic factories, and a museum of its collections, from about 2,000 years of agricultural, social and industrial history; its home is Basingwerk House, Greenfield.",
          "Mae gan y parc treftadaeth 70 erw o goetir gyda llynnoedd, nentydd, henebion a hen ffatrïoedd, ac amgueddfa o’i gasgliadau, o tua 2,000 o flynyddoedd o hanes amaethyddol, cymdeithasol a diwydiannol; ei gartref yw Tŷ Basingwerk, Maes-glas."),
    url="https://www.greenfieldvalley.com/", lang="en")
