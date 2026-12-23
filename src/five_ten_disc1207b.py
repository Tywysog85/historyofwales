# The weekly Welsh discoveries check, look-back over 2026 (Ifan, 7 December 2026: "Add them all today"): the Roman lead
# pigs of Llangynfelyn (Borth page; a line on the Roman Wales page, src/roman_wales.py), the new Wogan Cavern project
# (Pembroke Castle page) and the early cemetery and Iron Age ditch at Fonmon (Fonmon Castle page).
# Left out, told to Ifan: the Crymych fort digs are already on its long read; the 2026 heatwave crop marks near Lampeter
# and Llandysul could not be confirmed from any 2026 source. Log: /mnt/project-files/discoveries/log.md.
ADD, CITES = {}, {}


def _cite(key, short, t, by, en, cy, url):
    CITES["dz-" + key] = dict(short=short, t=t, by=by, note=(en, cy), url=url, lang="en")


def _c(*keys):
    return "[[cite:" + ",".join(k if k.startswith("g03-") else "dz-" + k for k in keys) + "]]"


_cite("pigs", ("Amgueddfa Cymru, Llangynfelyn lead pigs (2026)", "Amgueddfa Cymru, moch plwm Llangynfelyn (2026)"),
      "Rare Roman treasure found on dig in Ceredigion",
      ("Amgueddfa Cymru – Museum Wales, press release, 24 February 2026", "Amgueddfa Cymru, datganiad i’r wasg, 24 Chwefror 2026"),
      "Two Roman lead ingots, or pigs, found by the metal detectorists Nick Yallope and Peter Nicolas on grazing land of the farmer Geraint Jenkins in Llangynfelyn community, Ceredigion, about half a metre down and less than two metres apart, were declared treasure; their lettering names the emperor Domitian and dates them to AD 87, the first of their kind from west Wales, showing lead was mined there just over ten years after the final conquest of the mid-70s; the finders mean to give them to Amgueddfa Ceredigion, whose curator Carrie Canham hopes to show them in a new archaeology gallery opening in 2027.",
      "Cyhoeddwyd yn drysor ddau ingot plwm Rhufeinig, neu foch, a gafwyd gan y chwilwyr â synhwyrydd metel Nick Yallope a Peter Nicolas ar dir pori’r ffermwr Geraint Jenkins yng nghymuned Llangynfelyn, Ceredigion, tua hanner metr i lawr a llai na dau fetr oddi wrth ei gilydd; mae eu llythrennau’n enwi’r ymerawdwr Domitian ac yn eu dyddio i 87 OC, y cyntaf o’u bath o orllewin Cymru, gan ddangos y cloddid plwm yno ychydig dros ddeng mlynedd wedi’r goncwest olaf yng nghanol y 70au; bwriada’r darganfyddwyr eu rhoi i Amgueddfa Ceredigion, y gobeithia ei churadur Carrie Canham eu dangos mewn oriel archaeoleg newydd a agorir yn 2027.",
      "https://press.museum.wales/news/rare-roman-treasure-found-on-dig-in-ceredigion")
_cite("wogan", ("Nation.Cymru, Wogan Cavern (2026)", "Nation.Cymru, Ogof y Wogan (2026)"),
      "Cave hidden beneath Welsh castle could rewrite Britain’s prehistoric story",
      ("Nation.Cymru, 16 April 2026", "Nation.Cymru, 16 Ebrill 2026"),
      "A five-year project in the Wogan Cavern under Pembroke Castle, run by the University of Aberdeen and funded by the Calleva Foundation, led by Dr Rob Dinnis: earlier digs found mammoth, woolly rhinoceros, reindeer, wild horse and hippopotamus of about 120,000 years ago, with stone tools; people seem to have come back again and again, perhaps Neanderthals, early modern humans of 45,000 to 35,000 years ago, and hunters after the last Ice Age about 11,500 years ago; the new work adds close dating and ancient DNA, with the next season from the end of May 2026.",
      "Prosiect pum mlynedd yn Ogof y Wogan dan Gastell Penfro, gan Brifysgol Aberdeen ac wedi’i ariannu gan Sefydliad Calleva, dan arweiniad Dr Rob Dinnis: cafodd cloddiadau cynharach famoth, rhinoseros blewog, carw Llychlyn, ceffyl gwyllt a hipopotamws o tua 120,000 o flynyddoedd yn ôl, gydag offer carreg; ymddengys i bobl ddychwelyd dro ar ôl tro, Neanderthaliaid efallai, bodau dynol modern cynnar o 45,000 i 35,000 o flynyddoedd yn ôl, a helwyr wedi Oes yr Iâ ddiwethaf tua 11,500 o flynyddoedd yn ôl; ychwanega’r gwaith newydd ddyddio manwl a DNA hynafol, gyda’r tymor nesaf o ddiwedd Mai 2026.",
      "https://nation.cymru/news/cave-hidden-beneath-welsh-castle-could-rewrite-britains-prehistoric-story/")
_cite("fonmon25", ("Nation.Cymru, Fonmon (2025)", "Nation.Cymru, Ffwl-y-mwn (2025)"),
      "New clues uncovered from excavations at popular visitor attraction",
      ("Nation.Cymru, 24 April 2025", "Nation.Cymru, 24 Ebrill 2025"),
      "Nigel Ford bought Fonmon Castle in 2019, opened it to visitors and invited Cardiff University to study it; surveys began in 2021; an early medieval cemetery of about eighty burials, about half dug so far, with signs of feasting; isotopes show many of the people were local; a 2025 trench west of the castle found the entrance ditch of an Iron Age settlement, with a whole dog laid at the bottom, radiocarbon dated to 700–500 BC, a guardian of the entrance in the words of Dr Andy Seaman.",
      "Prynodd Nigel Ford Gastell Ffwl-y-mwn yn 2019, ei agor i ymwelwyr a gwahodd Prifysgol Caerdydd i’w astudio; dechreuodd arolygon yn 2021; mynwent o’r Oesoedd Canol cynnar o tua phedwar ugain o gladdedigaethau, tua’u hanner wedi’u cloddio, gydag arwyddion o wledda; dengys isotopau mai pobl leol oedd llawer ohonynt; cafodd ffos yn 2025 i’r gorllewin o’r castell ffos mynediad anheddiad o Oes yr Haearn, gyda chi cyfan wedi’i osod ar y gwaelod, a ddyddiwyd drwy radiocarbon i 700–500 CC, gwarcheidwad y fynedfa yng ngeiriau Dr Andy Seaman.",
      "https://nation.cymru/news/new-clues-uncovered-from-excavations-at-popular-visitor-attraction")
_cite("fonmon26", ("Ancient Origins, Fonmon cemetery (2026)", "Ancient Origins, mynwent Ffwl-y-mwn (2026)"),
      "New clues suggest early female monastery at medieval Welsh cemetery",
      ("Gary Manners, Ancient Origins, 3 January 2026 (from the BBC)", "Gary Manners, Ancient Origins, 3 Ionawr 2026 (o’r BBC)"),
      "Cardiff University’s dig at Fonmon, led by Dr Andy Seaman: 58 people of the sixth or seventh century, nearly all women, with a few men and children, in shallow graves cut into the limestone, some reused; graves cluster round what may be a small shrine or chapel; finds include a copper brooch gilded with gold and with green enamel ends, a carved bone pin, an antler comb, tiny glass beads, querns, pottery and glass; the place may have been one of the earliest communities of religious women in Wales; the dig goes on in 2026.",
      "Cloddiad Prifysgol Caerdydd yn Ffwl-y-mwn, dan arweiniad Dr Andy Seaman: 58 o bobl o’r chweched neu’r seithfed ganrif, bron i gyd yn fenywod, gydag ychydig o ddynion a phlant, mewn beddau bas wedi’u torri i’r calchfaen, rhai wedi’u hailddefnyddio; mae’r beddau’n crynhoi o gwmpas yr hyn a all fod yn gysegrfa neu gapel bach; mae’r darganfyddiadau’n cynnwys tlws copr wedi’i oreuro ac â phennau o enamel gwyrdd, pin asgwrn cerfiedig, crib corn carw, gleiniau gwydr bychain, breuanau, crochenwaith a gwydr; efallai mai dyma un o gymunedau cynharaf menywod crefyddol yng Nghymru; mae’r cloddio’n parhau yn 2026.",
      "https://www.ancient-origins.net/news-history-archaeology/fonmon-castle-medieval-cemetery-00102420")

ADD["town:town-borth"] = dict(en=[
    "## The Roman Lead of Llangynfelyn",
    "In the parish of Llangynfelyn, on the edge of Cors Fochno just north of Borth, two metal detectorists, Nick Yallope and Peter Nicolas, were searching the grazing land of the farmer Geraint Jenkins when they found two heavy blocks of metal, about half a metre down and lying less than two metres apart. They were Roman pigs of lead, the ingots into which the smelters of the Roman age cast the lead of the Welsh hills, and in February 2026 it was announced that they had been declared treasure." + _c("pigs"),
    "Their lettering names the emperor Domitian and dates them to AD 87. They are the first of their kind ever found in west Wales, and they show that the lead of northern Ceredigion was being dug and smelted little more than ten years after the last of the Britons here had been brought to terms in the middle of the 70s." + _c("pigs") + " This is the country of the Cardiganshire lead and silver mines, worked again and again from the Bronze Age to the twentieth century, and the two pigs carry that story back to the days of Rome.",
    "The finders mean to give them to Amgueddfa Ceredigion in Aberystwyth, and its curator, Carrie Canham, hopes to show them in the museum’s new archaeology gallery when it opens in 2027." + _c("pigs"),
    "-> story-ceredigion-lead-ingots.html | The emperor’s lead in Ceredigion: the full story of the two bars",
    "-> story-silver-and-lead.html | Silver in the hills: the lead and silver mines of mid Wales",
], cy=[
    "## Plwm Rhufeinig Llangynfelyn",
    "Ym mhlwyf Llangynfelyn, ar ymyl Cors Fochno ychydig i’r gogledd o’r Borth, roedd dau chwiliwr â synhwyrydd metel, Nick Yallope a Peter Nicolas, yn chwilio tir pori’r ffermwr Geraint Jenkins pan gawsant ddau floc trwm o fetel, tua hanner metr i lawr a llai na dau fetr oddi wrth ei gilydd. Moch plwm Rhufeinig oeddent, yr ingotau y bwriai toddwyr oes Rhufain blwm bryniau Cymru iddynt, ac ym mis Chwefror 2026 cyhoeddwyd eu bod wedi’u datgan yn drysor." + _c("pigs"),
    "Mae eu llythrennau’n enwi’r ymerawdwr Domitian ac yn eu dyddio i 87 OC. Hwy yw’r cyntaf o’u bath a gafwyd erioed yng ngorllewin Cymru, a dangosant fod plwm gogledd Ceredigion yn cael ei gloddio a’i doddi fawr mwy na deng mlynedd wedi i’r olaf o’r Brythoniaid yma ddod i delerau yng nghanol y 70au." + _c("pigs") + " Dyma wlad mwyngloddiau plwm ac arian Sir Aberteifi, a weithiwyd dro ar ôl tro o Oes yr Efydd hyd yr ugeinfed ganrif, ac mae’r ddau fochyn yn cario’r stori honno’n ôl i ddyddiau Rhufain.",
    "Bwriada’r darganfyddwyr eu rhoi i Amgueddfa Ceredigion yn Aberystwyth, ac mae ei churadur, Carrie Canham, yn gobeithio eu dangos yn oriel archaeoleg newydd yr amgueddfa pan agorir hi yn 2027." + _c("pigs"),
    "-> story-ceredigion-lead-ingots.html | Plwm yr ymerawdwr yng Ngheredigion: hanes llawn y ddau far",
    "-> story-silver-and-lead.html | Arian yn y bryniau: mwyngloddiau plwm ac arian canolbarth Cymru",
])

ADD["place:penfro"] = dict(en=[
    "## Deep Time in the Wogan",
    "The Wogan is not only part of the castle. It is one of the oldest homes of people in Wales. Small digs in the cave floor found the bones of mammoth, woolly rhinoceros, reindeer and wild horse, and those of a hippopotamus that lived here in a warm age about 120,000 years ago, with stone tools beside them." + _c("wogan", "g03-abdn-wogan"),
    "The tools show that people came back to the cave again and again across the ages: perhaps Neanderthals, then the first modern people of 45,000 to 35,000 years ago, and the hunters who returned when the ice of the last Ice Age melted, about 11,500 years ago. In 2026 the University of Aberdeen began a five-year project in the Wogan, led by Dr Rob Dinnis and paid for by the Calleva Foundation, to date the layers closely and to look for ancient DNA." + _c("wogan") + " Long before Arnulf of Montgomery raised his first castle on the rock, the cave beneath it was a shelter for the first people of the land that became Wales.",
], cy=[
    "## Amser Dwfn yn y Wogan",
    "Nid rhan o’r castell yn unig yw’r Wogan. Mae’n un o gartrefi hynaf pobl yng Nghymru. Cafodd cloddiadau bach yn llawr yr ogof esgyrn mamoth, rhinoseros blewog, carw Llychlyn a cheffyl gwyllt, a rhai hipopotamws a fu’n byw yma mewn oes gynnes tua 120,000 o flynyddoedd yn ôl, gydag offer carreg wrth eu hymyl." + _c("wogan", "g03-abdn-wogan"),
    "Dengys yr offer i bobl ddod yn ôl i’r ogof dro ar ôl tro ar draws yr oesoedd: Neanderthaliaid efallai, yna’r bobl fodern gyntaf o 45,000 i 35,000 o flynyddoedd yn ôl, a’r helwyr a ddychwelodd pan doddodd iâ Oes yr Iâ ddiwethaf, tua 11,500 o flynyddoedd yn ôl. Yn 2026 dechreuodd Prifysgol Aberdeen brosiect pum mlynedd yn y Wogan, dan arweiniad Dr Rob Dinnis ac wedi’i dalu gan Sefydliad Calleva, i ddyddio’r haenau’n fanwl ac i chwilio am DNA hynafol." + _c("wogan") + " Ymhell cyn i Arnulf o Montgomery godi ei gastell cyntaf ar y graig, roedd yr ogof oddi tani yn lloches i bobl gyntaf y wlad a ddaeth yn Gymru.",
])

ADD["place:fonmon-castle"] = dict(en=[
    "## Far Older Than the Castle",
    "Since Nigel Ford bought Fonmon in 2019 and opened it to visitors, he has invited the archaeologists of Cardiff University to look beneath its fields, and since their surveys began in 2021 they have found that the castle stands in a landscape lived in for nearly three thousand years." + _c("fonmon25"),
    "A trench dug west of the castle, announced in April 2025, found the entrance ditch of a settlement of the Iron Age. At the bottom of the ditch lay the whole skeleton of a dog, laid there with care and dated by radiocarbon to 700 to 500 BC. Dr Andy Seaman explains that the Britons of the Iron Age saw dogs as guardians: this one was set to keep the gateway of the settlement safe." + _c("fonmon25"),
    "Close by lies something rarer still: a cemetery of the early Christian centuries. By 2026 the team had raised fifty-eight people of the sixth or seventh century, the age of the saints, from shallow graves cut into the limestone, of every age, with many more women than men among those studied so far. The graves gather round what may have been a small shrine or chapel at the centre of the cemetery, the place where everyone wished to be laid. With them were lovely things: a copper brooch, probably once gilded, finished with green enamel, one of only two of its kind known, a carved bone pin, an antler comb and tiny beads of coloured glass. A quern, pottery and glass show that a community lived and worked here too." + _c("fonmon26", "fonmon25"),
    "One possibility is that this was among the earliest communities of religious women in Wales, women who gave their lives to prayer in the age when the monasteries of Illtud and Cadog were teaching in Glamorgan. The archaeologists are weighing it beside others, a settlement next door or a place where the people of the district gathered to feast. The digging goes on, and Fonmon may yet give Wales a new chapter in the story of its saints." + _c("fonmon26"),
    "-> story-llancadle-cemetery.html | The Llancadle cemetery: the full story of the people on the ridge",
], cy=[
    "## Llawer Hŷn na’r Castell",
    "Ers i Nigel Ford brynu Ffwl-y-mwn yn 2019 a’i agor i ymwelwyr, mae wedi gwahodd archaeolegwyr Prifysgol Caerdydd i edrych dan ei gaeau, ac ers i’w harolygon ddechrau yn 2021 maent wedi canfod fod y castell yn sefyll mewn tirwedd y bu pobl yn byw ynddi am bron i dair mil o flynyddoedd." + _c("fonmon25"),
    "Cafodd ffos a gloddiwyd i’r gorllewin o’r castell, ac a gyhoeddwyd yn Ebrill 2025, ffos mynediad anheddiad o Oes yr Haearn. Ar waelod y ffos gorweddai sgerbwd cyfan ci, wedi’i osod yno’n ofalus a’i ddyddio drwy radiocarbon i 700 hyd 500 CC. Eglura Dr Andy Seaman fod Brythoniaid Oes yr Haearn yn gweld cŵn fel gwarcheidwaid: gosodwyd hwn i gadw porth yr anheddiad yn ddiogel." + _c("fonmon25"),
    "Gerllaw mae rhywbeth prinnach eto: mynwent o ganrifoedd cynnar Cristnogaeth. Erbyn 2026 roedd y tîm wedi codi deunaw a deugain o bobl o’r chweched neu’r seithfed ganrif, oes y saint, o feddau bas wedi’u torri i’r calchfaen, o bob oed, a llawer mwy o fenywod nag o ddynion ymhlith y rhai a astudiwyd hyd yma. Mae’r beddau’n ymgasglu o gwmpas yr hyn a all fod yn gysegrfa neu gapel bach yng nghanol y fynwent, y man lle dymunai pawb gael eu gosod. Gyda hwy roedd pethau hyfryd: tlws copr, a oreurwyd gynt yn ôl pob tebyg, â phennau o enamel gwyrdd, un o ddau yn unig o’i fath y gwyddys amdanynt, pin asgwrn cerfiedig, crib o gorn carw a gleiniau bychain o wydr lliw. Dengys breuan, crochenwaith a gwydr fod cymuned yn byw ac yn gweithio yma hefyd." + _c("fonmon26", "fonmon25"),
    "Un posibilrwydd yw bod hon ymhlith cymunedau cynharaf menywod crefyddol Cymru, menywod a roddodd eu bywydau i weddi yn yr oes pan oedd mynachlogydd Illtud a Chadog yn dysgu ym Morgannwg. Mae’r archaeolegwyr yn ei bwyso ochr yn ochr â rhai eraill, anheddiad drws nesaf neu fan lle ymgynullai pobl yr ardal i wledda. Mae’r cloddio’n parhau, ac efallai y rhydd Ffwl-y-mwn eto bennod newydd i Gymru yn hanes ei saint." + _c("fonmon26"),
    "-> story-llancadle-cemetery.html | Mynwent Llancatal: hanes llawn pobl y gefnen",
])
