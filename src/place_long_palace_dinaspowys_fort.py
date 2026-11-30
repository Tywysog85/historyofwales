"""Dinas Powys hillfort, the court of a king of the Britons in the 400s to 600s: the ten-minute page for "The Royal
Palaces of Wales" (30 November 2026). Same format as src/place_long.py; the place id is "dinaspowys-fort", so the page
is place-dinaspowys-fort.html. The village has its own page (town-dinas-powys.html, with the Norman stone castle in
Castle Wood and Leland's visit); this page keeps to the fort on the hill and links there rather than repeating it.

New sources, prefix dpf- (all opened and read 30 Nov 2026):
  - Campbell, Seaman, Lane and Noble, 'A new chronology for the Welsh hillfort of Dinas Powys', Antiquity 97 (2023),
    open access: the finds, the phases, the radiocarbon dates, the banks redated from Norman to early medieval.
  - Davies, Seaman and Rippon, Medieval Settlement Research 40 (2025): feasting, food renders, the petty kingdom.
  - J. E. Lloyd, A History of Wales (1911), vol. I, ch. VIII, pp. 273-275 (Internet Archive text): Glywysing.
  - Brut y Tywysogion, the Aberpergwm (Gwentian) copy, in the Myvyrian Archaiology: 'Castell Denis Powys' among the
    castles of Iestyn ap Gwrgan.
Reused: f11a-cadw-dinascastle, f11a-leland-dinaspowys (five_b11a.py), g70-coflein-dinaspowys (proper_g70.py),
sic-lewis-church (place_long_cathedral_stilltud_church.py).
House rules (EDITORIAL.md): kings are kings (Alcock's word "chieftain" is not used or quoted); never "Celts"; Arthur is
named as Welsh tradition holds; the Gwentian Brut's harsh words about Iestyn are left out.
Not used: the brief's "feasting on pig" (no source opened gives pig as the main animal; the bones are cattle,
sheep/goat and pigs) and "the later Norman ringwork" (the 2023 dating shows the banks are early medieval, not Norman;
the Norman castle is the stone one on the next ridge)."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["dpf-antiquity"] = src(
    "Antiquity, 2023", "Antiquity, 2023", "A new chronology for the Welsh hillfort of Dinas Powys",
    "Ewan Campbell, Andy Seaman, Alan Lane and Gordon Noble, Antiquity 97, no. 396 (December 2023), pp. 1548–1563, open access",
    "Ewan Campbell, Andy Seaman, Alan Lane a Gordon Noble, Antiquity 97, rhif 396 (Rhagfyr 2023), tt. 1548–1563, mynediad agored",
    "Leslie Alcock’s 1953–58 digs at Dinas Powys recovered what remains the largest assemblage of fifth- to seventh-century "
    "material from Wales, and his 1963 report made it the type site for post-Roman western Britain; Alcock saw it as the "
    "court (llys) and hall (neuadd) of a ruler of the emergent kingdom of Glywysing, and phase 4 as a ‘princely household’ "
    "importing wine and pottery from the Mediterranean and hosting craftworkers who made fine objects of bronze and gold. "
    "The fort is a small inland promontory fort of about 0.35 ha at the tip of a whaleback ridge, its inside only 0.1 ha, "
    "with four banks and ditches on the south, three of them at least 6 m wide and 4 m high; finds include Phocaean red "
    "slipware, a lead mould die for a penannular brooch, a copper-alloy mount, a millefiori glass rod, crucibles and glass "
    "of Atlantic and Anglo-Saxon tradition; hearths, gullies and postholes were taken as two buildings, with an infant "
    "burial. Flint (169 pieces) shows Neolithic and Early Bronze Age activity; pottery of the later Bronze Age and Early "
    "Iron Age lay on the promontory; the Ty’n-y-Coed bank B enclosure, 140 m south, held South West Decorated Ware of the "
    "late second century BC to the mid first century AD and was abandoned by the early Roman period. Phase 4a, from the "
    "fifth century, had metalworking and Mediterranean imports (LR1, LR2 and LR4 amphorae, Phocaean and African red "
    "slipwares); phase 4b, a developed fort of the sixth and seventh centuries, had E ware, DSPA ware and glass from a "
    "later trade with France. Alcock dated banks 1, 3 and 4 to a Norman-period ringwork; all eight new radiocarbon dates "
    "fall in the fifth to seventh centuries, the start modelled at cal AD 510–600 and the end at cal AD 590–680, so the "
    "banks are early medieval, bank 1 most likely of the late sixth or seventh century, and the defences ‘far from "
    "puny’. Charters point to a small kingdom in the Cardiff area; Llandough, about a mile and a quarter east, may have formed part of "
    "its centre; some 30 such sites are known in Wales and south-west England; the hill was abandoned in the later "
    "seventh century, perhaps with the growth of the Church, larger kingdoms and the Justinianic Plague; the animal "
    "bones are the largest such group from western Britain.",
    "Rhoddodd cloddio Leslie Alcock yn Ninas Powys yn 1953–58 y casgliad mwyaf o hyd o bethau’r bumed i’r seithfed ganrif "
    "yng Nghymru, a gwnaeth ei adroddiad yn 1963 hi’n safle teip i orllewin Prydain wedi Rhufain; gwelai Alcock hi fel llys "
    "a neuadd un o reolwyr teyrnas newydd Glywysing, a chyfnod 4 fel ‘aelwyd dywysogaidd’ a fewnforiai win a chrochenwaith "
    "o Fôr y Canoldir ac a gynhaliai grefftwyr a wnâi bethau cain o efydd ac aur. Caer bentir fewndirol fechan yw hi, tua "
    "0.35 ha ar flaen cefnen, a’r tu mewn yn ddim ond 0.1 ha, gyda phedwar clawdd a ffos ar y de, tri ohonynt o leiaf 6 m "
    "o led a 4 m o uchder; ymhlith y darganfyddiadau mae llestri coch Phocaea, mowld plwm ar gyfer tlws penagored, addurn "
    "aloi copr, rhoden wydr millefiori, crwsiblau a gwydr o draddodiad yr Iwerydd a’r Eingl-Sacsoniaid; cymerwyd aelwydydd, "
    "ffosydd a thyllau pyst yn ddau adeilad, gyda bedd baban. Dengys fflint (169 darn) weithgarwch yn yr Oes Neolithig a’r "
    "Oes Efydd gynnar; roedd crochenwaith o’r Oes Efydd ddiweddar a’r Oes Haearn gynnar ar y pentir; roedd crochenwaith "
    "addurnedig y De-orllewin, o ddiwedd yr ail ganrif CC hyd ganol y ganrif gyntaf OC, yng nghlostir clawdd B Ty’n-y-Coed, "
    "140 m i’r de, a adawyd erbyn dechrau cyfnod y Rhufeiniaid. Yng nghyfnod 4a, o’r bumed ganrif, roedd gwaith metel a "
    "mewnforion o Fôr y Canoldir (amfforâu LR1, LR2 ac LR4, llestri coch Phocaea ac Affrica); yng nghyfnod 4b, caer lawn "
    "o’r chweched a’r seithfed ganrif, roedd crochenwaith E, crochenwaith DSPA a gwydr o fasnach ddiweddarach â Ffrainc. "
    "Dyddiodd Alcock gloddiau 1, 3 a 4 i gylchgaer o gyfnod y Normaniaid; mae pob un o’r wyth dyddiad radiocarbon newydd "
    "yn y bumed i’r seithfed ganrif, y dechrau tua 510–600 OC a’r diwedd tua 590–680 OC, felly mae’r cloddiau’n perthyn "
    "i’r Oesoedd Canol cynnar, clawdd 1 yn fwyaf tebyg o ddiwedd y chweched ganrif neu’r seithfed, a’r amddiffynfeydd ‘ymhell "
    "o fod yn wan’. Dengys siarteri deyrnas fechan yn ardal Caerdydd; efallai fod Llandochau, tua milltir a chwarter i’r dwyrain, yn rhan "
    "o’i chanol; mae tua 30 o safleoedd tebyg yng Nghymru a de-orllewin Lloegr; gadawyd y bryn yn niwedd y seithfed ganrif, "
    "efallai gyda thwf yr Eglwys, teyrnasoedd mwy a Phla Justinian; yr esgyrn anifeiliaid yw’r casgliad mwyaf o’u bath yng "
    "ngorllewin Prydain.",
    url="https://doi.org/10.15184/aqy.2023.156")

CITES["dpf-msr"] = src(
    "Medieval Settlement Research, 2025", "Medieval Settlement Research, 2025",
    "Rural landscape and settlement in the Dinas Powys environs: high-resolution analysis of a Roman and medieval pollen "
    "sequence at Nant yr Argae in the eastern Vale of Glamorgan",
    "Tudur Davies, Andy Seaman and Stephen Rippon, Medieval Settlement Research 40 (2025), pp. 107–119",
    "Tudur Davies, Andy Seaman a Stephen Rippon, Medieval Settlement Research 40 (2025), tt. 107–119",
    "Dinas Powys is an internationally significant settlement; early medieval occupation began about 480/500 and went on "
    "to about 650, with impressive earthwork defences and high-status imported pottery and glass; large groups of animal "
    "bone and non-ferrous metalworking debris indicate regular feasting and the making of prestige items, including "
    "brooches; it was an elite residence, most likely of local rulers, in a ‘petty kingdom’ of the eastern Vale and the "
    "Cardiff basin; the bones are mostly cattle, sheep/goat and pigs, and it has been argued that the site received food "
    "renders from the farms around, a mark of early medieval kingship; the monasteries of Llandough and Llancarfan are "
    "thought to have begun about the same time; the pollen shows cultivation went on close by after Rome, and a sustained "
    "rise in grazing from about 550, after the high-status settlement began.",
    "Mae Dinas Powys yn anheddiad o bwys rhyngwladol; dechreuodd pobl fyw yno yn yr Oesoedd Canol cynnar tua 480/500 a "
    "pharhau hyd tua 650, gydag amddiffynfeydd pridd trawiadol a chrochenwaith a gwydr gwerthfawr o dramor; dengys "
    "casgliadau mawr o esgyrn anifeiliaid a gweddillion gwaith metel anfferrus wledda cyson a gwneud pethau o fri, yn eu "
    "plith dlysau; cartref uchelwyr ydoedd, rheolwyr lleol yn fwyaf tebyg, mewn ‘teyrnas fechan’ yn nwyrain y Fro a basn "
    "Caerdydd; gwartheg, defaid/geifr a moch yw’r esgyrn gan mwyaf, a dadleuwyd bod y safle’n derbyn bwyd-dâl o’r ffermydd "
    "o’i chwmpas, un o nodau brenhiniaeth yr Oesoedd Canol cynnar; credir i fynachlogydd Llandochau a Llancarfan ddechrau "
    "tua’r un adeg; dengys y paill fod tir yn cael ei drin gerllaw wedi Rhufain, a chynnydd parhaus mewn pori o tua 550, "
    "wedi i’r anheddiad uchel ei statws ddechrau.",
    url="https://www.archaeopresspublishing.com/ojs/index.php/msr/article/download/3270/2838/20606")

CITES["dpf-lloyd-glywysing"] = src(
    "Lloyd, A History of Wales", "Lloyd, A History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter VIII, pp. 273–275",
    "J. E. Lloyd, London: Longmans, Green, 1911; Internet Archive", "J. E. Lloyd, Llundain: Longmans, Green, 1911; Internet Archive",
    "Morgannwg kept its independence under its own princes until the eve of the Norman Conquest, with its own bishop at "
    "Llandaff; tradition spoke of a King Glywys who ruled the land between the Tawe and the Usk, afterwards known as "
    "Glywysing, whose sons, among them Gwynllyw, father of St Cadog, divided his realm; about 630 Meurig ap Tewdrig held "
    "both Glywysing and Gwent, and the old account ran that Tewdrig was mortally wounded fighting the English at the ford of "
    "Tintern; Meurig was followed by his grandson Morgan ab Athrwys, Morgan Mwynfawr, about 730, from whom the realm "
    "pretty certainly gained the name Morgannwg; it was reputed a land of seven cantrefs, Gorfynydd, Penychen, the Cantref "
    "Breiniol, Gwynllŵg, Gwent Is Coed and Gwent Uwch Coed among them, each with its fertile ‘bro’ along the coast.",
    "Cadwodd Morgannwg ei hannibyniaeth dan ei thywysogion ei hun hyd at drothwy’r Goresgyniad Normanaidd, gyda’i hesgob ei "
    "hun yn Llandaf; soniai traddodiad am Frenin Glywys a reolai’r tir rhwng Tawe ac Wysg, a elwid wedyn yn Glywysing, ac "
    "y rhannodd ei feibion, Gwynllyw tad Cadog Sant yn eu plith, ei deyrnas; tua 630 daliai Meurig ap Tewdrig Glywysing a "
    "Gwent ill dwy, a dywedai’r hanes i Tewdrig gael ei glwyfo’n angheuol yn ymladd â’r Saeson ger rhyd Tyndyrn; dilynwyd "
    "Meurig gan ei ŵyr Morgan ab Athrwys, Morgan Mwynfawr, tua 730, ac ohono ef, bron yn sicr, y cafodd y deyrnas yr enw "
    "Morgannwg; dywedid bod iddi saith cantref, yn eu plith Gorfynydd, Penychen, y Cantref Breiniol, Gwynllŵg, Gwent Is Coed "
    "a Gwent Uwch Coed, pob un â’i fro ffrwythlon ar hyd yr arfordir.",
    url="https://archive.org/details/historyofwalesfr01lloyuoft")

CITES["dpf-brut-aberpergwm"] = src(
    "Brut Aberpergwm", "Brut Aberpergwm",
    "Brut y Tywysogion as the wars were (the Aberpergwm copy), in The Myvyrian Archaiology of Wales",
    "Owen Jones, Edward Williams (Iolo Morganwg) and William Owen Pughe, 1801–07 (Denbigh edition, 1870); in the History of Wales library",
    "Owen Jones, Edward Williams (Iolo Morganwg) a William Owen Pughe, 1801–07 (argraffiad Dinbych, 1870); yn llyfrgell History of Wales",
    "Under the year 1080 (‘Oed Crist 1080’ and ‘in the same year’) the chronicle says the men of Rhys ap Tewdwr came "
    "against Iestyn ap Gwrgan and broke ‘Castell Denis Powys, a Chastell Llanilltyd, a Chastell Dindryfan’, which were "
    "the castles of Iestyn ap Gwrgan; Iestyn then built a strong castle at Cardiff and made the castles of Cynffig and "
    "Trefufered stronger than before. Under 1050 it says that while Caradog and Rhys, sons of Rhydderch ab Iestyn, were "
    "at war with Gruffudd ap Llywelyn, the Saxons came from Somerset and burned the castles of Caradog ap Rhydderch, "
    "Dindryfan and Trefufered in Morgannwg, against the peace sworn between the prince of Morgannwg and the English.",
    "Dan y flwyddyn 1080 (‘Oed Crist 1080’ ac ‘yn yr un flwyddyn’) dywed y cronicl i wŷr Rhys ap Tewdwr ddod yn erbyn Iestyn "
    "ap Gwrgan a thorri ‘Castell Denis Powys, a Chastell Llanilltyd, a Chastell Dindryfan’, a oedd yn gestyll Iestyn ap "
    "Gwrgan; yna cododd Iestyn gastell cadarn yng Nghaerdydd a gwneud cestyll Cynffig a Threfufered yn gadarnach nag o’r "
    "blaen. Dan 1050 dywed, tra oedd Caradog a Rhys, meibion Rhydderch ab Iestyn, yn rhyfela â Gruffudd ap Llywelyn, i’r "
    "Saeson ddod o Wlad yr Haf a llosgi cestyll Caradog ap Rhydderch, Dindryfan a Threfufered ym Morgannwg, yn groes i’r "
    "heddwch a dyngwyd rhwng tywysog Morgannwg a’r Saeson.",
    url="https://historyofwales.cymru/en/library/myvyrian-archaiology-aberpergwm-1", lang="cy")

LONG["dinaspowys-fort"] = dict(
    en=[
        "High on a wooded ridge above the village of Dinas Powys, a few miles south-west of Cardiff, lies the best-known royal "
        "court of the age after Rome in all of Wales. Here, between about AD 500 and AD 650, a king of the Britons and his "
        "household lived behind four great banks, drank wine shipped from the eastern Mediterranean, ate from fine red "
        "tableware, and kept craftsmen who made brooches of bronze and gold. No other place in Wales has given so many things "
        "from those centuries.[[cite:dpf-antiquity,dpf-msr]]",
        "|| Where | The northern tip of a ridge in Cwrt-yr-Ala woods, above Cwm George and Dinas Powys, Vale of Glamorgan[[cite:g70-coflein-dinaspowys,dpf-antiquity]]",
        "|| The court | Lived in from about AD 500 to the later 600s[[cite:dpf-antiquity,dpf-msr]]",
        "|| Dug | By Leslie Alcock in the 1950s; his report came out in 1963[[cite:dpf-antiquity]]",
        "|| The finds | Wine jars, red tableware and glass from overseas; brooch moulds and crucibles[[cite:dpf-antiquity]]",
        "## A Ridge Above the Vale",
        "The hill is a long, narrow ridge, shaped like the back of a whale, and the ground drops away steeply on every side. "
        "At its northern tip, where it is highest, the builders of the court cut it off from the rest of the ridge with bank "
        "after bank. On the south side there are four banks, each with its ditch, and three of them are still at least 6 metres "
        "wide and 4 metres high from the top of the bank to the bottom of the ditch. The whole fort covers less than an acre, "
        "and the space inside is only about a quarter of an acre: small, but defended far beyond its size.[[cite:dpf-antiquity]]",
        "The Royal Commission records the fort as an oval enclosure crowning the highest northern spur of an isolated hill, the "
        "innermost of the southern ramparts faced with stone.[[cite:g70-coflein-dinaspowys]] Today the ridge is thick with trees, "
        "and a walker could pass the banks without knowing what they hold, but a laser scan of recent years shows how massive "
        "they are against the little space they guard.[[cite:dpf-antiquity]] About 140 metres to the south lie more banks, the "
        "Ty’n-y-Coed earthworks, which are part of the same story.[[cite:dpf-antiquity]]",
        "## Before the Court: Flint, Pottery and an Iron Age Enclosure",
        "People came to this hill long before any king. The diggers found 169 pieces of worked flint, cores and flakes from "
        "many separate moments of knapping, which point to people living or camping on the high ground in the New Stone Age and "
        "the early Bronze Age.[[cite:dpf-antiquity]] Sherds of pottery from the later Bronze Age lay on the promontory too, and "
        "thinner pots with fingertip decoration from the early Iron Age, so the ridge was used again and again over many "
        "centuries.[[cite:dpf-antiquity]]",
        "In the late Iron Age, in the days of the Silures, the Britons of this land, there was a farm or settlement enclosure at "
        "Ty’n-y-Coed, just south of the later fort. Digging there in 2011 to 2014 found an almost complete pot of South West "
        "Decorated Ware in its ditch, a kind of pottery used in south Wales from the late second century BC to the middle of the "
        "first century AD. A sherd of Roman samian ware of the second century lay higher in the same ditch. The enclosure seems "
        "to have been left by the early Roman years, and after that the hill was quiet for centuries.[[cite:dpf-antiquity]]",
        "## Leslie Alcock Opens the Hill",
        "When Leslie Alcock began digging here in the 1950s, people thought the earthworks were an Iron Age fort. Almost at once "
        "he found pieces of imported pottery of the age after Rome, just like the pottery that had lately been found at "
        "Tintagel in Cornwall, and fragments of glass from Merovingian and Anglo-Saxon vessels. In those years hardly anything "
        "of that age was known from Wales.[[cite:dpf-antiquity]] Alcock dug out a large part of the inside of the fort, which "
        "is still rare on a site of this kind, and in 1963 he published Dinas Powys: an Iron Age, Dark Age and Early Medieval "
        "Settlement in Glamorgan.[[cite:dpf-antiquity,g70-coflein-dinaspowys]]",
        "The book made Dinas Powys famous. For thirty years it was the only site of the age after Rome in Britain dug and "
        "published to modern standards, and a whole generation of students learned from it what a court of the Britons looked "
        "like. Alcock also read the old Welsh laws and other early texts beside his finds, and he called the place the llys and "
        "neuadd, the court and hall, of a ruler of the young kingdom of Glywysing.[[cite:dpf-antiquity]] He saw in it ‘a "
        "princely household’, importing wine and pottery from the Mediterranean and keeping craftsmen who made fine things of "
        "bronze and gold.[[cite:dpf-antiquity]] It is still one of the most written-about sites of early Wales, in books on "
        "the whole of early medieval Europe as well as in Welsh history.[[cite:dpf-antiquity]]",
        "## The Hall and the Hearths",
        "Timber halls leave little behind on a hill like this, but Alcock found enough. Inside the banks there were several "
        "hearths, drainage gullies and the holes where posts had stood. He read the gullies as the drip-trenches round two "
        "buildings of the later court, and found traces of an earlier timber building, with hearths and perhaps a palisade, "
        "from the first years of the settlement. Among them lay the grave of a baby.[[cite:dpf-antiquity]] These were the "
        "buildings of a royal household: a hall where the king sat with his warband, and the houses and workshops around it, "
        "set close together inside the banks.[[cite:dpf-antiquity,dpf-msr]]",
        "Behind the innermost bank the household threw its rubbish, and that heap, the midden, is one of the great treasures of "
        "the site. It was long thought to have been scraped up and moved by later builders, but the careful study of where each "
        "broken pot lies has shown that it is still where the people of the court left it.[[cite:dpf-antiquity]]",
        "## Wine and Red Tableware From the Mediterranean",
        "In the first age of the court, from the later 400s into the early 500s, ships came all the way from the eastern "
        "Mediterranean to the western shores of Britain. They brought amphorae, the great jars that carried wine and oil, of the "
        "kinds archaeologists call LR1, LR2 and LR4, and red-slipped tableware made at Phocaea in what is now Turkey and in "
        "North Africa.[[cite:dpf-antiquity]] The same goods reached Tintagel and other western sites, and this trade ended "
        "about the middle of the 500s.[[cite:dv-campbell]]",
        "That such things came to a hill in the Vale of Glamorgan tells us a great deal about the king who lived here. Wine "
        "from the far end of the Roman world, poured at his table from jars that had crossed thousands of miles of sea, was a "
        "sign of rank that every guest would understand. The kings of the Britons were not cut off from Europe when the Roman "
        "army left: they traded with it, on their own terms.[[cite:dpf-antiquity,dv-campbell]]",
        "## E Ware and Glass From Gaul",
        "In the later life of the court, in the late 500s and the 600s, the goods came from nearer at hand. Now it was the "
        "hard, pale pottery called E ware, and the grey DSPA ware, and glass vessels, all from a trade that ran to France "
        "rather than to the Mediterranean.[[cite:dpf-antiquity,dv-campbell]] In one cutting through the bank on the south-east "
        "side, the sherds lie in order: the Mediterranean pots lower down, the later wares from France higher up, just as the "
        "story of the trade would lead us to expect.[[cite:dpf-antiquity]]",
        "The glass is of two kinds, glass of the Atlantic tradition and glass of the Anglo-Saxon tradition, and there is a rod "
        "of millefiori glass, the many-coloured glass that craftsmen cut into slices and set into brooches and fittings.[[cite:dpf-antiquity]] "
        "A king of Glywysing could drink from glass that had been blown in Gaul and wear jewellery inlaid with glass worked on "
        "his own hill.",
        "## The Craftsmen of the Court",
        "Dinas Powys was not only a place where fine things arrived; it was a place where they were made. The diggers found "
        "crucibles, the little clay pots in which metal was melted, and a fragment of a lead die used to press the shape of a "
        "penannular brooch into a clay mould. National Museum Wales has drawn the brooch that this die would have made, a ring "
        "brooch of the kind that fastened a cloak at the shoulder.[[cite:dpf-antiquity]] There is a copper-alloy mount too, and "
        "a great deal of other metalwork, of iron and of bronze.[[cite:dpf-antiquity]]",
        "The newest study puts it plainly: the large heaps of non-ferrous metalworking waste show the making of prestige items, "
        "brooches among them.[[cite:dpf-msr]] Such gifts were made close to the king, on his own hill. One of the charcoal samples dated in recent "
        "years came from a metalworking deposit with the fragment of the brooch die, sealed beneath the inner bank.[[cite:dpf-antiquity]]",
        "## Feasting at the King’s Table",
        "A king’s hall was a place of feasting, and the animal bones from Dinas Powys are the largest such collection from "
        "western Britain.[[cite:dpf-antiquity]] They are mostly cattle, sheep or goats, and pigs.[[cite:dpf-msr]] It has been "
        "argued from the ages at which the animals were killed that the court did not raise them itself but received them "
        "from the farms of the land around, as food renders, the dues that the people owed their king. The giving of such "
        "renders was one of the marks of early medieval kingship.[[cite:dpf-msr]]",
        "Taken together, the bones and the metalworking waste tell of regular feasting and the making of fine gifts, the two "
        "things that bound a warband to its lord.[[cite:dpf-msr]] The pollen from a bog not far away shows that the farms of "
        "the eastern Vale went on growing crops after the Romans left, and that grazing rose steadily from about AD 550, after "
        "the court on the hill was founded. The fields round about fed the king, and the king’s hall gave the land a centre.[[cite:dpf-msr]]",
        "## The Great Banks Are the King’s",
        "Alcock believed that the court of the 500s had only a single small bank, bank 2, and that the great banks round it, "
        "banks 1, 3 and 4, were built much later, in the Norman age: first, he thought, as a Welsh ringwork castle, and then "
        "rebuilt against the coming of the Normans. He rested that on five sherds of one Norman pot found in the disturbed top "
        "of bank 1.[[cite:dpf-antiquity]] From that he went on to say that the forts of this age were small, with ‘only puny "
        "defences’.[[cite:dpf-antiquity]]",
        "From the late 1980s Ewan Campbell showed that this could not be right. There were no other Welsh strongholds of just "
        "before the Norman coming in the Vale; the pottery came from loose upper layers and was itself later than the Norman "
        "conquest of south Wales; and stone-faced banks, a palisade and a steep, narrow path to the gate belong to the old "
        "tradition of hillfort building in this land.[[cite:dpf-antiquity]] Then, with the help of National Museum Wales, eight "
        "pieces of charcoal from Alcock’s digs were dated by radiocarbon. Every one of them, six of them from Alcock’s "
        "‘Norman’ phase, fell in the 400s to the 600s.[[cite:dpf-antiquity]]",
        "So the great banks belong to the court. The modelling of the dates puts the start of this activity between AD 510 and "
        "AD 600 and its end between AD 590 and AD 680. Bank 1 was most likely raised in the late 500s or the 600s, and banks 3 "
        "and 4 most likely belong to the same time. In the words of the scholars who did the work, the defences of the early "
        "medieval fort ‘were far from puny’, greatly out of proportion to the space they enclose, a show of power as well as a "
        "defence.[[cite:dpf-antiquity]] The four banks on the ridge are the work of a king of Glywysing, and they now give Dinas "
        "Powys the best understood and best dated story of any fort of this age in Wales.[[cite:dpf-antiquity,g82-antiquity-dinaspowys]]",
        "## A Kingdom in Glywysing",
        "Dinas Powys stood in the land between the Tawe and the Usk which Welsh tradition gave to King Glywys, and which was "
        "afterwards called Glywysing after him; his sons, among them Gwynllyw, the father of St Cadog, shared out his realm "
        "between them.[[cite:dpf-lloyd-glywysing]] About AD 630 Meurig ap Tewdrig held both Glywysing and Gwent, and his father "
        "Tewdrig, the old account ran, was mortally wounded fighting the English at the ford of Tintern on the Wye. Meurig’s "
        "grandson Morgan Mwynfawr, about AD 730, gave the realm the name it bore ever after, Morgannwg.[[cite:dpf-lloyd-glywysing]] "
        "Welsh tradition also names Arthur among these kings: the great school of Illtud at Llanilltud Fawr, the old accounts "
        "say, was endowed by Meurig, Arthur and Morgan, kings one after another.[[cite:sic-lewis-church]]",
        "The land of Glywysing was not ruled from one place only. The charters of Llandaf show a small kingdom in the Cardiff "
        "area in the 600s or 700s, and the scholars of today place Dinas Powys at its heart, in a kingdom of the eastern Vale "
        "and the Cardiff basin.[[cite:dpf-antiquity,dpf-msr]] The important early church at Llandough lies only about a mile "
        "and a quarter to the east, and the court on the hill and the church by the river may together have formed the centre "
        "of that little kingdom, the king’s hall and the saints’ community side by side.[[cite:dpf-antiquity]] The monasteries "
        "of Llandough and Llancarfan are thought to have begun at about the same time as the court.[[cite:dpf-msr]]",
        "We do not know the name of the king who feasted here. No inscription or chronicle names him. But we know his world: a "
        "land of farms that sent him their dues, churches that prayed for him, ships that brought him wine, and craftsmen who "
        "made the brooches he gave his men.[[cite:dpf-msr,dpf-antiquity]]",
        "## Hill Courts Across Europe",
        "Dinas Powys was not alone. About thirty hillforts and enclosed settlements of the same age are now known in Wales and "
        "south-west England, and it is still one of the most important of them all for the quality and number of its "
        "finds.[[cite:dpf-antiquity]] Across Europe, between the 300s and the 600s, people went back up to the hilltops, and the "
        "courts of the Britons were part of that great movement.[[cite:dpf-antiquity]] The scholars who redated the fort also "
        "point to Llanvithyn near Llancarfan, Parkmill in Gower and North Hill Tor as forts much like it, all close to early "
        "churches and burial grounds, and all waiting to be dug.[[cite:dpf-antiquity]]",
        "The new dates also show that the court on the hill did not last for centuries. It flourished for a few generations "
        "and was left in the later 600s, at much the same time as many other hill courts in western Britain.[[cite:dpf-antiquity,dpf-msr]] "
        "The growth of larger kingdoms, the spread of the Church and the great plague of Justinian’s reign may all have played "
        "a part.[[cite:dpf-antiquity]] After that, only a few sherds of later pottery, dropped by passing farmers, show that "
        "anyone climbed the ridge.[[cite:dpf-antiquity]]",
        "## Dinas Powys After the Kings",
        "The name and the power of the place lived on. In the Norman age a castle was built on the next ridge, first as a "
        "ringwork and then in stone, the headquarters of the Somery family; it stands in Castle Wood above the village, and "
        "its story belongs to the village page.[[cite:f11a-cadw-dinascastle]] John Leland, riding by in the 1530s, found ‘the "
        "castel of Dinas Poys’ already in ruin.[[cite:f11a-leland-dinaspowys]] The Welsh chronicle of Glamorgan kept in the "
        "Aberpergwm book remembers it too: under the year 1080 it tells how the men of Rhys ap Tewdwr broke ‘Castell Denis "
        "Powys’, together with Llanilltud and Dindryfan, the castles of Iestyn ap Gwrgan, the last king of Morgannwg.[[cite:dpf-brut-aberpergwm]]",
        "-> town-dinas-powys.html | Dinas Powys, the village below the fort",
        "-> person-meurig-ap-tewdrig.html | Meurig ap Tewdrig, king of Glywysing and Gwent",
        "-> person-morgan-mwynfawr.html | Morgan Mwynfawr, who gave Morgannwg its name",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last king of Morgannwg",
        "-> place-dinasemrys.html | Dinas Emrys, another hill court of the Britons",
        "-> place-deganwy.html | Deganwy, the hill of Maelgwn Gwynedd",
        "So the ridge in Cwrt-yr-Ala woods holds the whole long story of the kings of the Britons in one place: an Iron Age "
        "farm of the Silures below it, a king’s hall of the 500s and 600s on its tip, with wine from the Mediterranean and "
        "brooches made on the spot, and a name that the chroniclers still linked with the last king of Morgannwg five hundred "
        "years later. When I stand on those banks, among the trees, I am standing in the court of a king of Glywysing, one of "
        "the first kings of Wales.[[cite:dpf-antiquity,dpf-lloyd-glywysing,dpf-brut-aberpergwm]]",
        "-> royal-palaces.html | The Royal Palaces of Wales",
    ],
    cy=[
        "Yn uchel ar gefnen goediog uwchben pentref Dinas Powys, ychydig filltiroedd i’r de-orllewin o Gaerdydd, mae llys "
        "brenhinol enwocaf yr oes wedi Rhufain yng Nghymru gyfan. Yma, rhwng tua 500 OC a 650 OC, roedd un o frenhinoedd y "
        "Brythoniaid a’i aelwyd yn byw y tu ôl i bedwar clawdd mawr, yn yfed gwin a gludwyd o ddwyrain Môr y Canoldir, yn bwyta "
        "oddi ar lestri coch cain, ac yn cadw crefftwyr a wnâi dlysau o efydd ac aur. Ni roddodd unman arall yng Nghymru gymaint "
        "o bethau o’r canrifoedd hynny.[[cite:dpf-antiquity,dpf-msr]]",
        "|| Ble | Pen gogleddol cefnen yng nghoed Cwrt-yr-Ala, uwchben Cwm George a Dinas Powys, Bro Morgannwg[[cite:g70-coflein-dinaspowys,dpf-antiquity]]",
        "|| Y llys | Bu pobl yn byw yno o tua 500 OC hyd ddiwedd y 600au[[cite:dpf-antiquity,dpf-msr]]",
        "|| Cloddio | Gan Leslie Alcock yn y 1950au; cyhoeddwyd ei adroddiad yn 1963[[cite:dpf-antiquity]]",
        "|| Y darganfyddiadau | Jariau gwin, llestri coch a gwydr o dramor; mowldiau tlysau a chrwsiblau[[cite:dpf-antiquity]]",
        "## Cefnen Uwchben y Fro",
        "Cefnen hir, gul yw’r bryn, ar lun cefn morfil, ac mae’r tir yn disgyn yn serth ar bob ochr. Ar ei blaen gogleddol, lle "
        "mae uchaf, torrodd adeiladwyr y llys hi oddi wrth weddill y gefnen â chlawdd ar ôl clawdd. Ar yr ochr ddeheuol mae "
        "pedwar clawdd, pob un â’i ffos, ac mae tri ohonynt o hyd o leiaf 6 metr o led a 4 metr o uchder o ben y clawdd i waelod "
        "y ffos. Mae’r gaer gyfan yn llai nag erw, a’r gofod y tu mewn yn ddim ond rhyw chwarter erw: bychan, ond wedi’i "
        "hamddiffyn ymhell y tu hwnt i’w maint.[[cite:dpf-antiquity]]",
        "Mae’r Comisiwn Brenhinol yn cofnodi’r gaer fel clostir hirgrwn ar gefnen ogleddol uchaf bryn unig, a’r mwyaf mewnol o’r "
        "rhagfuriau deheuol ag wyneb o garreg.[[cite:g70-coflein-dinaspowys]] Heddiw mae’r gefnen yn drwch o goed, a gallai "
        "cerddwr fynd heibio i’r cloddiau heb wybod beth sydd ynddynt, ond dengys sgan laser diweddar mor anferth ydynt o’u "
        "cymharu â’r gofod bach a warchodant.[[cite:dpf-antiquity]] Tua 140 metr i’r de mae rhagor o gloddiau, gwrthgloddiau "
        "Ty’n-y-Coed, sy’n rhan o’r un hanes.[[cite:dpf-antiquity]]",
        "## Cyn y Llys: Fflint, Crochenwaith a Chlostir o’r Oes Haearn",
        "Daeth pobl i’r bryn hwn ymhell cyn unrhyw frenin. Cafodd y cloddwyr 169 darn o fflint wedi’i weithio, creiddiau a "
        "fflawiau o lawer adeg wahanol o naddu, sy’n dangos bod pobl yn byw neu’n gwersylla ar y tir uchel yn Oes Newydd y "
        "Cerrig a dechrau’r Oes Efydd.[[cite:dpf-antiquity]] Roedd darnau o grochenwaith o’r Oes Efydd ddiweddar ar y pentir "
        "hefyd, a photiau teneuach ag addurn blaen bys o ddechrau’r Oes Haearn, felly defnyddiwyd y gefnen dro ar ôl tro dros "
        "ganrifoedd lawer.[[cite:dpf-antiquity]]",
        "Yn yr Oes Haearn ddiweddar, yn nyddiau’r Silwriaid, Brythoniaid y wlad hon, roedd fferm neu glostir anheddu yn "
        "Nhy’n-y-Coed, ychydig i’r de o’r gaer ddiweddarach. Wrth gloddio yno yn 2011 i 2014 cafwyd pot bron yn gyflawn o "
        "grochenwaith addurnedig y De-orllewin yn ei ffos, math o grochenwaith a ddefnyddid yn ne Cymru o ddiwedd yr ail ganrif "
        "CC hyd ganol y ganrif gyntaf OC. Roedd darn o grochenwaith samian Rhufeinig o’r ail ganrif yn uwch yn yr un ffos. "
        "Ymddengys i’r clostir gael ei adael erbyn blynyddoedd cynnar y Rhufeiniaid, ac wedi hynny bu’r bryn yn dawel am "
        "ganrifoedd.[[cite:dpf-antiquity]]",
        "## Leslie Alcock yn Agor y Bryn",
        "Pan ddechreuodd Leslie Alcock gloddio yma yn y 1950au, credid mai caer o’r Oes Haearn oedd y gwrthgloddiau. Bron ar "
        "unwaith cafodd ddarnau o grochenwaith o dramor o’r oes wedi Rhufain, yn union fel y crochenwaith a gafwyd yn "
        "ddiweddar yn Nhintagel yng Nghernyw, a darnau o wydr o lestri Merofingaidd ac Eingl-Sacsonaidd. Yn y blynyddoedd hynny "
        "prin y gwyddid am ddim o’r oes honno yng Nghymru.[[cite:dpf-antiquity]] Cloddiodd Alcock ran helaeth o du mewn y gaer, "
        "peth prin o hyd ar safle o’r math hwn, ac yn 1963 cyhoeddodd Dinas Powys: an Iron Age, Dark Age and Early Medieval "
        "Settlement in Glamorgan.[[cite:dpf-antiquity,g70-coflein-dinaspowys]]",
        "Gwnaeth y llyfr Ddinas Powys yn enwog. Am ddeng mlynedd ar hugain hi oedd yr unig safle o’r oes wedi Rhufain ym Mhrydain "
        "a gloddiwyd ac a gyhoeddwyd i safonau modern, a dysgodd cenhedlaeth gyfan o fyfyrwyr ohoni sut olwg oedd ar un o "
        "lysoedd y Brythoniaid. Darllenodd Alcock hefyd hen gyfreithiau Cymru a thestunau cynnar eraill ochr yn ochr â’i "
        "ddarganfyddiadau, a galwodd y lle yn llys a neuadd un o reolwyr teyrnas ifanc Glywysing.[[cite:dpf-antiquity]] Gwelai "
        "ynddi ‘aelwyd dywysogaidd’, yn mewnforio gwin a chrochenwaith o Fôr y Canoldir ac yn cadw crefftwyr a wnâi bethau cain "
        "o efydd ac aur.[[cite:dpf-antiquity]] Mae hi’n dal yn un o’r safleoedd yr ysgrifennwyd fwyaf amdanynt yng Nghymru "
        "gynnar, mewn llyfrau ar Ewrop gyfan yr Oesoedd Canol cynnar yn ogystal ag yn hanes Cymru.[[cite:dpf-antiquity]]",
        "## Y Neuadd a’r Aelwydydd",
        "Ychydig a adewir gan neuaddau pren ar fryn fel hwn, ond cafodd Alcock ddigon. Y tu mewn i’r cloddiau roedd sawl aelwyd, "
        "ffosydd draenio a’r tyllau lle bu pyst yn sefyll. Darllenodd y ffosydd fel ffosydd diferion o gwmpas dau adeilad o’r "
        "llys diweddarach, a chafodd olion adeilad pren cynharach, gydag aelwydydd ac efallai balis, o flynyddoedd cyntaf yr "
        "anheddiad. Yn eu plith roedd bedd baban.[[cite:dpf-antiquity]] Dyma adeiladau aelwyd frenhinol: neuadd lle eisteddai’r "
        "brenin gyda’i osgordd, a’r tai a’r gweithdai o’i chwmpas, wedi’u gosod yn glòs y tu mewn i’r cloddiau.[[cite:dpf-antiquity,dpf-msr]]",
        "Y tu ôl i’r clawdd mwyaf mewnol taflai’r aelwyd ei sbwriel, a’r domen honno, y domen ysbwriel, yw un o drysorau mawr y "
        "safle. Credid yn hir iddi gael ei chrafu i fyny a’i symud gan adeiladwyr diweddarach, ond dangosodd astudiaeth ofalus o "
        "ble mae pob pot toredig yn gorwedd ei bod hi o hyd lle gadawodd pobl y llys hi.[[cite:dpf-antiquity]]",
        "## Gwin a Llestri Coch o Fôr y Canoldir",
        "Yn oes gyntaf y llys, o ddiwedd y 400au i ddechrau’r 500au, deuai llongau yr holl ffordd o ddwyrain Môr y Canoldir i "
        "lannau gorllewinol Prydain. Dygent amfforâu, y jariau mawr a gariai win ac olew, o’r mathau a elwir gan archaeolegwyr "
        "yn LR1, LR2 ac LR4, a llestri bwrdd â haen goch a wnaed yn Phocaea, yn Nhwrci heddiw, ac yng Ngogledd Affrica.[[cite:dpf-antiquity]] "
        "Cyrhaeddodd yr un nwyddau Dintagel a mannau gorllewinol eraill, a daeth y fasnach hon i ben tua chanol y 500au.[[cite:dv-campbell]]",
        "Mae’r ffaith i bethau o’r fath ddod i fryn ym Mro Morgannwg yn dweud llawer wrthym am y brenin a fu’n byw yma. Roedd "
        "gwin o ben pellaf y byd Rhufeinig, wedi’i dywallt wrth ei fwrdd o jariau a groesodd filoedd o filltiroedd o fôr, yn "
        "arwydd o fri y byddai pob gwestai’n ei ddeall. Nid oedd brenhinoedd y Brythoniaid wedi’u torri i ffwrdd oddi wrth Ewrop "
        "pan adawodd y fyddin Rufeinig: roeddent yn masnachu â hi, ar eu telerau eu hunain.[[cite:dpf-antiquity,dv-campbell]]",
        "## Crochenwaith E a Gwydr o Âl",
        "Ym mywyd diweddarach y llys, yn niwedd y 500au a’r 600au, deuai’r nwyddau o’n nes. Yn awr y crochenwaith caled, golau a "
        "elwir yn grochenwaith E oedd yn dod, a chrochenwaith llwyd DSPA, a llestri gwydr, i gyd o fasnach a redai i Ffrainc yn "
        "hytrach nag i Fôr y Canoldir.[[cite:dpf-antiquity,dv-campbell]] Mewn un toriad drwy’r clawdd ar yr ochr dde-ddwyreiniol, "
        "mae’r darnau’n gorwedd mewn trefn: potiau Môr y Canoldir yn is i lawr, y llestri diweddarach o Ffrainc yn uwch, yn union "
        "fel y byddai hanes y fasnach yn ei awgrymu.[[cite:dpf-antiquity]]",
        "Mae’r gwydr o ddau fath, gwydr o draddodiad yr Iwerydd a gwydr o draddodiad yr Eingl-Sacsoniaid, ac mae rhoden o wydr "
        "millefiori, y gwydr amryliw a dorrai crefftwyr yn dafelli a’u gosod mewn tlysau ac addurniadau.[[cite:dpf-antiquity]] "
        "Gallai un o frenhinoedd Glywysing yfed o wydr a chwythwyd yng Ngâl a gwisgo tlysau wedi’u mewnosod â gwydr a weithiwyd "
        "ar ei fryn ei hun.",
        "## Crefftwyr y Llys",
        "Nid lle i bethau cain gyrraedd yn unig oedd Dinas Powys; roedd yn lle i’w gwneud. Cafodd y cloddwyr grwsiblau, y potiau "
        "clai bach y toddid metel ynddynt, a darn o fowld plwm a ddefnyddid i wasgu siâp tlws penagored i fowld clai. Mae "
        "Amgueddfa Cymru wedi tynnu llun o’r tlws y byddai’r mowld hwn wedi’i wneud, tlws cylch o’r math a glymai fantell ar yr "
        "ysgwydd.[[cite:dpf-antiquity]] Mae addurn o aloi copr hefyd, a llawer iawn o waith metel arall, o haearn ac o efydd.[[cite:dpf-antiquity]]",
        "Mae’r astudiaeth newydd yn ei ddweud yn blaen: mae’r tomenni mawr o weddillion gwaith metel anfferrus yn dangos gwneud "
        "pethau o fri, tlysau yn eu plith.[[cite:dpf-msr]] Gwnaed rhoddion o’r fath yn agos at y brenin, ar ei fryn ei hun. Daeth un o’r samplau siarcol a "
        "ddyddiwyd yn ddiweddar o ddyddodyn gwaith metel gyda darn y mowld tlws, wedi’i selio o dan y clawdd mewnol.[[cite:dpf-antiquity]]",
        "## Gwledda wrth Fwrdd y Brenin",
        "Lle i wledda oedd neuadd brenin, ac esgyrn anifeiliaid Dinas Powys yw’r casgliad mwyaf o’u bath yng ngorllewin "
        "Prydain.[[cite:dpf-antiquity]] Gwartheg, defaid neu eifr, a moch ydynt gan mwyaf.[[cite:dpf-msr]] Dadleuwyd o’r oedran "
        "y lladdwyd yr anifeiliaid na fagai’r llys hwy ei hun ond eu derbyn o ffermydd y wlad o’i gwmpas, fel bwyd-dâl, y "
        "dyledion a oedd ar y bobl i’w brenin. Roedd rhoi bwyd-dâl o’r fath yn un o nodau brenhiniaeth yr Oesoedd Canol cynnar.[[cite:dpf-msr]]",
        "Gyda’i gilydd, mae’r esgyrn a’r gweddillion gwaith metel yn sôn am wledda cyson a gwneud rhoddion cain, y ddau beth a "
        "rwymai osgordd wrth ei harglwydd.[[cite:dpf-msr]] Dengys y paill o gors heb fod ymhell fod ffermydd dwyrain y Fro wedi "
        "dal i dyfu cnydau wedi i’r Rhufeiniaid adael, a bod pori wedi cynyddu’n gyson o tua 550 OC, wedi sefydlu’r llys ar y "
        "bryn. Bwydai’r caeau o gwmpas y brenin, a rhoddai neuadd y brenin ganolbwynt i’r wlad.[[cite:dpf-msr]]",
        "## Eiddo’r Brenin yw’r Cloddiau Mawr",
        "Credai Alcock nad oedd gan lys y 500au ond un clawdd bach, clawdd 2, ac mai’n llawer diweddarach, yn oes y Normaniaid, "
        "y codwyd y cloddiau mawr o’i gwmpas, cloddiau 1, 3 a 4: yn gyntaf, tybiai, fel cylchgaer Gymreig, ac yna wedi’u hailgodi "
        "yn erbyn dyfodiad y Normaniaid. Seiliodd hynny ar bum darn o un pot Normanaidd a gafwyd ym mhen aflonydd clawdd 1.[[cite:dpf-antiquity]] "
        "O hynny aeth ymlaen i ddweud mai bychain oedd caerau’r oes hon, ag ‘amddiffynfeydd gwan yn unig’.[[cite:dpf-antiquity]]",
        "O ddiwedd y 1980au dangosodd Ewan Campbell na allai hyn fod yn gywir. Nid oedd cadarnleoedd Cymreig eraill o’r cyfnod "
        "ychydig cyn dyfodiad y Normaniaid yn y Fro; daethai’r crochenwaith o haenau uchaf rhydd ac roedd ei hun yn ddiweddarach "
        "na goresgyniad y Normaniaid ar dde Cymru; ac mae cloddiau ag wyneb o garreg, palis a llwybr serth, cul at y porth yn "
        "perthyn i hen draddodiad codi bryngaerau yn y wlad hon.[[cite:dpf-antiquity]] Yna, gyda chymorth Amgueddfa Cymru, "
        "dyddiwyd wyth darn o siarcol o gloddio Alcock drwy radiocarbon. Syrthiodd pob un ohonynt, chwech ohonynt o gyfnod "
        "‘Normanaidd’ Alcock, yn y 400au i’r 600au.[[cite:dpf-antiquity]]",
        "Felly eiddo’r llys yw’r cloddiau mawr. Mae modelu’r dyddiadau’n gosod dechrau’r gweithgarwch hwn rhwng 510 OC a 600 OC "
        "a’i ddiwedd rhwng 590 OC a 680 OC. Codwyd clawdd 1 yn fwyaf tebyg yn niwedd y 500au neu’r 600au, ac mae cloddiau 3 a 4 "
        "yn fwyaf tebyg yn perthyn i’r un cyfnod. Yng ngeiriau’r ysgolheigion a wnaeth y gwaith, roedd amddiffynfeydd y gaer "
        "gynnar ‘ymhell o fod yn wan’, yn llawer mwy na’r gofod a amgaeant, yn arddangosiad o rym yn ogystal ag yn amddiffyn.[[cite:dpf-antiquity]] "
        "Gwaith un o frenhinoedd Glywysing yw’r pedwar clawdd ar y gefnen, ac maent yn awr yn rhoi i Ddinas Powys yr hanes a "
        "ddeellir orau ac a ddyddiwyd orau o unrhyw gaer o’r oes hon yng Nghymru.[[cite:dpf-antiquity,g82-antiquity-dinaspowys]]",
        "## Teyrnas yng Nglywysing",
        "Safai Dinas Powys yn y tir rhwng Tawe ac Wysg a roddodd traddodiad Cymru i’r Brenin Glywys, ac a elwid wedyn yn "
        "Glywysing ar ei ôl; rhannodd ei feibion, Gwynllyw tad Cadog Sant yn eu plith, ei deyrnas rhyngddynt.[[cite:dpf-lloyd-glywysing]] "
        "Tua 630 OC daliai Meurig ap Tewdrig Glywysing a Gwent ill dwy, a’i dad Tewdrig, meddai’r hen hanes, a glwyfwyd yn "
        "angheuol yn ymladd â’r Saeson ger rhyd Tyndyrn ar afon Gwy. Rhoddodd ŵyr Meurig, Morgan Mwynfawr, tua 730 OC, i’r "
        "deyrnas yr enw a fu arni byth wedyn, Morgannwg.[[cite:dpf-lloyd-glywysing]] Mae traddodiad Cymru hefyd yn enwi Arthur "
        "ymhlith y brenhinoedd hyn: gwaddolwyd ysgol fawr Illtud yn Llanilltud Fawr, medd yr hen hanesion, gan Feurig, Arthur a "
        "Morgan, brenhinoedd y naill ar ôl y llall.[[cite:sic-lewis-church]]",
        "Nid o un lle yn unig y rheolid gwlad Glywysing. Dengys siarteri Llandaf deyrnas fechan yn ardal Caerdydd yn y 600au neu’r "
        "700au, ac mae ysgolheigion heddiw’n gosod Dinas Powys yn ei chanol, mewn teyrnas yn nwyrain y Fro a basn Caerdydd.[[cite:dpf-antiquity,dpf-msr]] "
        "Mae’r eglwys gynnar bwysig yn Llandochau ddim ond rhyw filltir a chwarter i’r dwyrain, ac efallai fod y llys ar y bryn "
        "a’r eglwys ger yr afon gyda’i gilydd yn ganol y deyrnas fechan honno, neuadd y brenin a chymuned y saint ochr yn "
        "ochr.[[cite:dpf-antiquity]] Credir i fynachlogydd Llandochau a Llancarfan ddechrau tua’r un adeg â’r llys.[[cite:dpf-msr]]",
        "Ni wyddom enw’r brenin a fu’n gwledda yma. Nid oes arysgrif na chronicl yn ei enwi. Ond gwyddom am ei fyd: gwlad o "
        "ffermydd a anfonai iddo eu dyledion, eglwysi a weddïai drosto, llongau a ddygai win iddo, a chrefftwyr a wnâi’r tlysau a "
        "roddai i’w wŷr.[[cite:dpf-msr,dpf-antiquity]]",
        "## Llysoedd ar Fryniau ar Draws Ewrop",
        "Nid oedd Dinas Powys ar ei phen ei hun. Gwyddys bellach am ryw ddeg ar hugain o fryngaerau ac aneddiadau caeedig o’r "
        "un oes yng Nghymru a de-orllewin Lloegr, ac mae hi’n dal yn un o’r pwysicaf ohonynt i gyd am ansawdd a nifer ei "
        "darganfyddiadau.[[cite:dpf-antiquity]] Ar draws Ewrop, rhwng y 300au a’r 600au, aeth pobl yn ôl i fyny i bennau’r "
        "bryniau, ac roedd llysoedd y Brythoniaid yn rhan o’r symudiad mawr hwnnw.[[cite:dpf-antiquity]] Mae’r ysgolheigion a "
        "ail-ddyddiodd y gaer hefyd yn cyfeirio at Lanfythin ger Llancarfan, Parkmill yng Ngŵyr a North Hill Tor fel caerau "
        "tebyg iawn iddi, pob un yn agos at eglwysi a mynwentydd cynnar, a phob un yn aros i gael ei chloddio.[[cite:dpf-antiquity]]",
        "Dengys y dyddiadau newydd hefyd na pharhaodd y llys ar y bryn am ganrifoedd. Ffynnodd am ychydig genedlaethau a’i adael "
        "yn niwedd y 600au, tua’r un pryd â llawer o lysoedd bryn eraill yng ngorllewin Prydain.[[cite:dpf-antiquity,dpf-msr]] "
        "Efallai fod twf teyrnasoedd mwy, lledaeniad yr Eglwys a phla mawr teyrnasiad Justinian i gyd wedi chwarae eu rhan.[[cite:dpf-antiquity]] "
        "Wedi hynny, dim ond ambell ddarn o grochenwaith diweddarach, a ollyngwyd gan ffermwyr wrth fynd heibio, sy’n dangos i "
        "neb ddringo’r gefnen.[[cite:dpf-antiquity]]",
        "## Dinas Powys Wedi’r Brenhinoedd",
        "Parhaodd enw a grym y lle. Yn oes y Normaniaid codwyd castell ar y gefnen nesaf, yn gylchgaer i ddechrau ac yna mewn "
        "carreg, pencadlys teulu Somery; saif yng Nghoed y Castell uwchben y pentref, ac mae ei hanes yn perthyn i dudalen y "
        "pentref.[[cite:f11a-cadw-dinascastle]] Cafodd John Leland, wrth farchogaeth heibio yn y 1530au, ‘the castel of Dinas "
        "Poys’ eisoes yn adfail.[[cite:f11a-leland-dinaspowys]] Mae cronicl Cymraeg Morgannwg a gadwyd yn llyfr Aberpergwm yn ei "
        "gofio hefyd: dan y flwyddyn 1080 mae’n adrodd sut y torrodd gwŷr Rhys ap Tewdwr ‘Gastell Denis Powys’, ynghyd â "
        "Llanilltud a Dindryfan, cestyll Iestyn ap Gwrgan, brenin olaf Morgannwg.[[cite:dpf-brut-aberpergwm]]",
        "-> town-dinas-powys.html | Dinas Powys, y pentref islaw’r gaer",
        "-> person-meurig-ap-tewdrig.html | Meurig ap Tewdrig, brenin Glywysing a Gwent",
        "-> person-morgan-mwynfawr.html | Morgan Mwynfawr, a roddodd ei enw i Forgannwg",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "-> place-dinasemrys.html | Dinas Emrys, llys bryn arall y Brythoniaid",
        "-> place-deganwy.html | Degannwy, bryn Maelgwn Gwynedd",
        "Felly mae’r gefnen yng nghoed Cwrt-yr-Ala yn dal holl hanes hir brenhinoedd y Brythoniaid mewn un lle: fferm o’r Oes "
        "Haearn gan y Silwriaid islaw iddi, neuadd brenin o’r 500au a’r 600au ar ei blaen, gyda gwin o Fôr y Canoldir a thlysau a "
        "wnaed yn y fan a’r lle, ac enw a gysylltai’r croniclwyr o hyd â brenin olaf Morgannwg bum can mlynedd yn ddiweddarach. "
        "Pan safaf ar y cloddiau hynny, ymhlith y coed, rwy’n sefyll yn llys un o frenhinoedd Glywysing, un o frenhinoedd cyntaf "
        "Cymru.[[cite:dpf-antiquity,dpf-lloyd-glywysing,dpf-brut-aberpergwm]]",
        "-> royal-palaces.html | Llysoedd Brenhinol Cymru",
    ],
)
