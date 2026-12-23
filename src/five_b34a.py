"""Five-minute top-ups, batch b34a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("f34a-lewis-llanbedrog", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Llanbedrog",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)"),
   ("Llanbedrog, Carnarvonshire, 4 miles south-west of Pwllheli, 512 people; on the north-western shore of Cardigan Bay "
    "near St Tudwal’s Roads, with a secure though small bay giving good anchorage; the village in a picturesque valley "
    "among the hills; on one of them, partly in Llangian, a walled well, Fynnon Dduw, ‘God’s well’, once esteemed for "
    "rheumatic complaints, where the people of the country round used to gather for sports; the church, dedicated to "
    "St Pedroc, son of Clement, Prince of Cornwall, a small neat building thoroughly repaired in 1827, with fragments of "
    "ancient stained glass in some of its windows; WernVawr the only house of any importance, a spacious and ancient "
    "mansion; places of worship for Calvinistic and Wesleyan Methodists and Independents, and four Sunday schools, one of "
    "the Church and three of the dissenters.",
    "Llanbedrog, sir Gaernarfon, 4 milltir i’r de-orllewin o Bwllheli, 512 o bobl; ar lan ogledd-orllewinol Bae Ceredigion "
    "ger angorfa Ynysoedd Sant Tudwal, gyda bae bach ond diogel a oedd yn angorfa dda; y pentref mewn dyffryn hardd ymysg y bryniau; "
    "ar un ohonynt, yn rhannol yn Llangian, ffynnon â mur o’i chwmpas, Ffynnon Dduw, a fu gynt yn uchel ei pharch at y "
    "gwynegon, lle byddai pobl y wlad o amgylch yn ymgynnull at chwaraeon; yr eglwys, a gysegrwyd i Sant Pedrog, mab "
    "Clement, Tywysog Cernyw, yn adeilad bach twt a atgyweiriwyd yn llwyr yn 1827, gyda darnau o hen wydr lliw yn rhai o’i "
    "ffenestri; Wern Fawr yr unig dŷ o bwys, plasty eang a hynafol; addoldai i’r Methodistiaid Calfinaidd a "
    "Wesleaidd a’r Annibynwyr, a phedair ysgol Sul, un yr Eglwys a thair yr anghydffurfwyr."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp478-493")


ADD["person:amr"] = dict(
    en=[
        "## Arthur the Soldier",
        "The same book that keeps the grave of Amr gives the fullest early account of his father. It calls Arthur the "
        "dux bellorum, the leader in battle, and names twelve battles he fought against the Saxons: at the mouth of the "
        "Glein, four on the Dubglas in the region of Linnuis, on the Bassas, in the forest of Celyddon, ‘that is Cat Coit "
        "Celidon’, at the fortress of Guinnion, where Arthur carried the image of holy Mary on his shoulders, in the City "
        "of the Legion, on the banks of the Tribruit, on the mountain called Agnet, and last on Mount Badon. There, the "
        "book says, 960 men fell in one day from one charge by Arthur, and in all his wars he came out the victor."
        "[[cite:g10-hb-fordham]]",
        "So when the writer turns to the Wonders and speaks of ‘Amr son of Arthur the soldier’, it is the son of the "
        "victor of Badon whose grave he means.[[cite:g10-hb-fordham,g1a-hb-wonders]]",
        "## The Sons of Arthur",
        "Amr is not the only son of Arthur whom Welsh tradition remembers. Llacheu is named twice in the Black Book of "
        "Carmarthen: in the poem ‘Who is the Porter?’, where ‘Cai Gwyn and Llacheu made slaughter’, and in the dialogue "
        "of Gwyddno Garanhir and Gwyn ap Nudd, ‘I have been where Llacheu was slain, Arthur’s son’. In the Dream of "
        "Rhonabwy he is one of Arthur’s forty-two counsellors, and the Welsh Grail book, Y Seint Greal, keeps his name "
        "too.[[cite:g45-wcd-llacheu]]",
        "A third son, Gwydre, fell in the great hunt of Twrch Trwyth in Culhwch and Olwen. The boar landed at Porth "
        "Clais in Dyfed and went to Preseli, and at Cwm Cerwyn he slew four of Arthur’s champions, and there he slew "
        "Gwydre son of Arthur.[[cite:g1a-culhwch3]]",
        "The Book of Llandaf names two streams near Caerllion, Lechou and Amir, and A Welsh Classical Dictionary reads "
        "them as Llacheu and Amhar, two sons of Arthur, so that the brothers are remembered side by side in the land of "
        "Gwent.[[cite:g45-wcd-amhar]]",
        "## Ergyng Between Wales and England",
        "Amr’s grave lay in a land that stayed Welsh long after the English had come close. When Offa made his dyke, he "
        "did not think it necessary to place any barrier between himself and the men of Ewias and Ergyng. Ergyng, the "
        "English Archenfield, was bounded by the Wye, the Worm and the Monnow, and the saints of Wales were honoured all "
        "through it: Saint David had a great church at Much Dewchurch, Dyfrig a group of churches along the banks of the "
        "Wye, and Kenderchurch is the Lann Cinitir of the Book of Llandaf.[[cite:r3a-lloyd1-erging]]",
        "Its bishops worked there too. In 915 a Danish fleet from Brittany sailed into the Severn, plundered along the "
        "coast of Wales and carried Cyfeiliog, bishop of Ergyng, off to their ships, and King Edward paid forty pounds to "
        "set him free. When the raiders came back, the men of Hereford, of Gloucester and of the nearest towns met them "
        "and put them to flight.[[cite:b3c-asc-914,b3c-wcd-cyfeiliog]]",
        "Even after the Normans came, Domesday Book shows the Welsh of Archenfield still paying the old renders of honey "
        "once paid to Welsh princes.[[cite:g11-lloyd-rhys]] The country of Amr’s grave kept its Welsh ways for "
        "centuries, and the spring the History calls Llygad Amr still rises there at Gamber Head."
        "[[cite:g45-wcd-amhar]]",
    ],
    cy=[
        "## Arthur y milwr",
        "Mae’r un llyfr sy’n cadw bedd Amr yn rhoi’r hanes cynnar llawnaf am ei dad. Mae’n galw Arthur yn dux bellorum, "
        "y pennaeth mewn brwydr, ac yn enwi deuddeg brwydr a ymladdodd yn erbyn y Saeson: yn aber y Glein, pedair ar y "
        "Dubglas yn ardal Linnuis, ar y Bassas, yng nghoedwig Celyddon, ‘sef Cat Coit Celidon’, yng nghaer Guinnion, lle "
        "cariodd Arthur ddelw’r Fair sanctaidd ar ei ysgwyddau, yn Ninas y Lleng, ar lannau’r Tribruit, ar y mynydd a "
        "elwir Agnet, ac yn olaf ar Fynydd Baddon. Yno, medd y llyfr, syrthiodd 960 o wŷr mewn un diwrnod o un rhuthr "
        "gan Arthur, ac yn ei holl ryfeloedd daeth allan yn fuddugol."
        "[[cite:g10-hb-fordham]]",
        "Felly pan dry’r awdur at y Rhyfeddodau a sôn am ‘Amr fab Arthur y milwr’, bedd mab buddugwr Baddon a olyga."
        "[[cite:g10-hb-fordham,g1a-hb-wonders]]",
        "## Meibion Arthur",
        "Nid Amr yw’r unig fab i Arthur a gofia traddodiad Cymru. Enwir Llacheu ddwywaith yn Llyfr Du Caerfyrddin: yn y "
        "gerdd ‘Pa Gur yv y Porthaur?’, lle ‘gwnaeth Cai Gwyn a Llacheu laddfa’, ac yn ymddiddan Gwyddno Garanhir a Gwyn "
        "ap Nudd, ‘Bûm lle lladdwyd Llacheu, mab Arthur’. Yn Breuddwyd Rhonabwy mae’n un o ddau gynghorwr a deugain "
        "Arthur, ac mae llyfr y Greal Cymraeg, Y Seint Greal, yn cadw ei enw hefyd.[[cite:g45-wcd-llacheu]]",
        "Syrthiodd trydydd mab, Gwydre, yn helfa fawr Twrch Trwyth yn Culhwch ac Olwen. Glaniodd y baedd ym Mhorth "
        "Clais yn Nyfed ac aeth i’r Preseli, ac yng Nghwm Cerwyn lladdodd bedwar o bencampwyr Arthur, ac yno lladdodd "
        "Wydre fab Arthur.[[cite:g1a-culhwch3]]",
        "Mae Llyfr Llandaf yn enwi dwy nant ger Caerllion, Lechou ac Amir, ac mae A Welsh Classical Dictionary yn eu "
        "darllen fel Llacheu ac Amhar, dau fab Arthur, fel bod y brodyr yn cael eu cofio ochr yn ochr yng ngwlad Gwent."
        "[[cite:g45-wcd-amhar]]",
        "## Ergyng rhwng Cymru a Lloegr",
        "Gorweddai bedd Amr mewn gwlad a arhosodd yn Gymreig ymhell wedi i’r Saeson ddod yn agos. Pan wnaeth Offa ei "
        "glawdd, ni welai fod angen codi dim rhwystr rhyngddo a gwŷr Ewias ac Ergyng. Ffiniau Ergyng, Archenfield y "
        "Saeson, oedd Gwy, Worm a Mynwy, ac anrhydeddid saint Cymru drwyddi i gyd: roedd gan Dewi Sant eglwys fawr yn "
        "Much Dewchurch, gan Ddyfrig gyfres o eglwysi ar hyd glannau Gwy, a Kenderchurch yw Lann Cinitir Llyfr Llandaf."
        "[[cite:r3a-lloyd1-erging]]",
        "Gweithiai ei hesgobion yno hefyd. Yn 915 hwyliodd llynges o Ddaniaid o Lydaw i mewn i Hafren, ysbeilio ar hyd "
        "arfordir Cymru a chipio Cyfeiliog, esgob Ergyng, i’w llongau, a thalodd y Brenin Edward ddeugain punt i’w "
        "ryddhau. Pan ddaeth yr ysbeilwyr yn ôl, cyfarfu gwŷr Henffordd, Caerloyw a’r trefi agosaf â hwy a’u gyrru ar ffo."
        "[[cite:b3c-asc-914,b3c-wcd-cyfeiliog]]",
        "Hyd yn oed wedi dyfodiad y Normaniaid, dengys Llyfr Domesday fod Cymry Ergyng yn dal i dalu’r hen renti o fêl a "
        "delid gynt i dywysogion Cymru.[[cite:g11-lloyd-rhys]] Cadwodd gwlad bedd Amr ei ffyrdd Cymreig am ganrifoedd, ac "
        "mae’r ffynnon a eilw’r Hanes yn Llygad Amr yn dal i darddu yno yn Gamber Head."
        "[[cite:g45-wcd-amhar]]",
    ],
)


ADD["person:caw-o-brydyn"] = dict(
    en=[
        "## Sons Across Môn and Powys",
        "The coming of Caw’s family to Wales is told in the Life of Gildas. Because of the raids of the Picts and the "
        "Scots, the sons of Caw left their land in the North and fled to Gwynedd, where Cadwallon Lawhir and his son "
        "Maelgwn received them well and gave them lands in Ynys Môn.[[cite:f21b-lbs-gildas]] One of them, Aneu, is the "
        "patron of Coedana in the island.[[cite:f24c-lbs-caw]]",
        "Another, Maelog, is the Meilig of the lists, named among Arthur’s men in Culhwch ac Olwen. He became a cleric "
        "under Cadog at Llancarfan and then joined Saint Cybi, and a short poem counts him among the twelve ‘seamen’ of "
        "Cybi’s family. In Môn he founded Llanfaelog, where Llyn Maelog and Ffynnon Faelog carry his name, a spring of "
        "very pure water once visited for rheumatism. The monk of Rhuys says that Mailocus came to Lyuhes in Elmail and "
        "built a monastery there, and the poet Lewis Glyn Cothi links his name with Elfael.[[cite:sp-maelog-lbs]]",
        "Gwrhai is said to have been a monk of Bangor Deiniol, who settled at Penstrowed in Arwystli, near Newtown, and "
        "founded the little church there.[[cite:sp-gwynog-gwrhai]] Gwenabwy, one of Caw’s daughters, is said to have a "
        "church in Môn; what is certain is that her great-nephews, Ffili and Eval, were saints in Cornwall."
        "[[cite:f21b-lbs-gwenabwy]]",
        "## The Grandsons of Caw",
        "Caw’s line went on through Gildas. The Welsh genealogies give Gildas five children: Cenydd, Gwynog, Nwython, "
        "Maidoc or Aidan, and Dolgan.[[cite:f21b-lbs-gildas]] Cenydd, the Iolo Manuscripts say, founded a church and "
        "choir at Llangennydd in Gower, and his son Ffili had a church near his father’s at Rhos Ffili, now Rhosili, and "
        "then went into Cornwall, where Philleigh church is under his patronage.[[cite:sp-ffili-cenydd,sp-ffili-lbs]]",
        "Gwynog’s chief church is Llanwnog, at the foot of Allt Wnog near Caersws, an old Roman town where three rivers "
        "meet; the church stands on the slope facing the sun, and glass of the fifteenth century there "
        "shows him as a bishop, with the words ‘Sancte Guinoce’. His uncle Gwrhai has Penstrowed, so uncle and nephew are "
        "both remembered in the upper valley of the Severn.[[cite:sp-gwynog-lbs]]",
        "He is probably the Genocus of the Latin Life of Finnian of Clonard. Finnian came to Llancarfan, was greeted by "
        "Gildas and Cadog, and went home to Ireland with his British disciples Buite and Genoc. Genoc founded Kilglin, "
        "near Kilcock in Meath, and the Irish martyrologies keep his feast on 26 December.[[cite:sp-gwynog-lbs]]",
        "## Caw in Caradog’s Life of Gildas",
        "In the twelfth century Caradog of Llancarfan wrote another Life of Gildas, and he too names him the son of Caw "
        "of Prydyn. He makes Gildas a contemporary of Arthur, king of the whole of Greater Britain, and tells how Gildas "
        "made peace at Glastonbury. Gwenhwyfar was held there by Melwas, king of the Summer Country, and Arthur came "
        "with the armies of Cornwall and Devon; then Gildas and the abbot went between the two kings, peace was made, "
        "and the queen was restored to Arthur.[[cite:ta-gildas]]",
        "So the house of Caw stood close to the king of the Britons: Caw himself in Arthur’s company in Culhwch ac "
        "Olwen, his son as the peacemaker of Glastonbury, and his grandsons and great-grandsons in the churches of Môn, "
        "Powys, Ireland and Cornwall.[[cite:ta-gildas,sp-gwynog-lbs,f21b-lbs-gwenabwy]]",
    ],
    cy=[
        "## Meibion ar draws Môn a Phowys",
        "Adroddir am ddyfodiad teulu Caw i Gymru ym Muchedd Gildas. Oherwydd cyrchoedd y Pictiaid a’r Scotiaid, gadawodd "
        "meibion Caw eu gwlad yn y Gogledd a ffoi i Wynedd, lle croesawodd Cadwallon Lawhir a’i fab Maelgwn hwy’n dda a "
        "rhoi iddynt diroedd yn Ynys Môn.[[cite:f21b-lbs-gildas]] Un ohonynt, Aneu, yw nawddsant Coedana yn yr ynys."
        "[[cite:f24c-lbs-caw]]",
        "Mae un arall, Maelog, yr un â Meilig y rhestrau, a enwir ymhlith gwŷr Arthur yn Culhwch ac Olwen. Daeth yn glerigwr "
        "dan Gadog yn Llancarfan ac yna ymuno â Sant Cybi, ac mae cerdd fer yn ei gyfrif ymhlith deuddeg ‘morwr’ teulu "
        "Cybi. Ym Môn sefydlodd Lanfaelog, lle mae Llyn Maelog a Ffynnon Faelog yn dwyn ei enw, ffynnon o ddŵr pur iawn yr "
        "âi pobl ati gynt at y gwynegon. Dywed mynach Rhuys i Mailocus ddod i Lyuhes yn Elmail a chodi mynachlog yno, ac "
        "mae’r bardd Lewis Glyn Cothi yn cysylltu ei enw ag Elfael.[[cite:sp-maelog-lbs]]",
        "Dywedir i Wrhai fod yn fynach ym Mangor Deiniol, ac iddo ymsefydlu ym Mhenystrywaid yn Arwystli, ger y Drenewydd, "
        "a sefydlu’r eglwys fach yno.[[cite:sp-gwynog-gwrhai]] Dywedir bod gan Wenabwy, un o ferched Caw, eglwys ym Môn; "
        "yr hyn sy’n sicr yw mai saint yng Nghernyw oedd ei gor-neiaint, Ffili ac Eval."
        "[[cite:f21b-lbs-gwenabwy]]",
        "## Wyrion Caw",
        "Aeth llinach Caw yn ei blaen drwy Gildas. Mae achau Cymru yn rhoi pump o blant i Gildas: Cenydd, Gwynog, Nwython, "
        "Maidoc neu Aidan, a Dolgan.[[cite:f21b-lbs-gildas]] Dywed Llawysgrifau Iolo i Genydd sefydlu eglwys a chôr yn "
        "Llangennydd ym Mro Gŵyr, ac roedd gan ei fab Ffili eglwys ger un ei dad yn Rhos Ffili, Rhosili heddiw, cyn mynd i "
        "Gernyw, lle mae eglwys Philleigh dan ei nawdd.[[cite:sp-ffili-cenydd,sp-ffili-lbs]]",
        "Prif eglwys Gwynog yw Llanwnog, wrth droed Allt Wnog ger Caersŵs, hen dref Rufeinig lle mae tair afon yn cwrdd; "
        "saif yr eglwys ar y llethr sy’n wynebu’r haul, ac mae gwydr o’r bymthegfed ganrif yno yn ei "
        "ddangos fel esgob, gyda’r geiriau ‘Sancte Guinoce’. Mae Penystrywaid gan ei ewythr Gwrhai, felly cofir ewythr a "
        "nai ill dau yn nyffryn uchaf Hafren.[[cite:sp-gwynog-lbs]]",
        "Mae’n debyg mai ef yw Genocus Buchedd Ladin Finnian o Clonard. Daeth Finnian i Lancarfan, cafodd groeso gan Gildas "
        "a Chadog, ac aeth adref i Iwerddon gyda’i ddisgyblion Brythonig Buite a Genoc. Sefydlodd Genoc Kilglin, ger "
        "Kilcock ym Meath, ac mae merthyrolegau Iwerddon yn cadw ei ŵyl ar 26 Rhagfyr.[[cite:sp-gwynog-lbs]]",
        "## Caw ym Muchedd Gildas gan Garadog",
        "Yn y ddeuddegfed ganrif ysgrifennodd Caradog o Lancarfan Fuchedd arall i Gildas, ac yntau hefyd yn ei enwi’n fab "
        "i Gaw o Brydyn. Mae’n gwneud Gildas yn gyfoeswr ag Arthur, brenin Prydain Fawr gyfan, ac yn adrodd sut y gwnaeth "
        "Gildas heddwch yng Nglastonbury. Roedd Gwenhwyfar yno yn nwylo Melwas, brenin Gwlad yr Haf, a daeth Arthur gyda "
        "byddinoedd Cernyw a Dyfnaint; yna aeth Gildas a’r abad rhwng y ddau frenin, gwnaed heddwch, a rhoddwyd y "
        "frenhines yn ôl i Arthur.[[cite:ta-gildas]]",
        "Felly safai tŷ Caw yn agos at frenin y Brythoniaid: Caw ei hun yng nghwmni Arthur yn Culhwch ac Olwen, ei fab yn "
        "dangnefeddwr Glastonbury, a’i wyrion a’i orwyrion yn eglwysi Môn, Powys, Iwerddon a Chernyw."
        "[[cite:ta-gildas,sp-gwynog-lbs,f21b-lbs-gwenabwy]]",
    ],
)


ADD["person:dunod-fawr"] = dict(
    en=[
        "## The King Who Did Not Retreat",
        "One line of the old poetry keeps Dunod in the battle-line. In a poem of the Llywarch Hen cycle on the death of "
        "Urien, the poet says: ‘Dunod ap Pabo does not retreat.’ Besides the Triad that made him a Pillar of Battle, "
        "another counts him among the seven who rode the horse Corfan to view the battle-fog of Gwenddoleu at Arfderydd."
        "[[cite:g64-wcd-dunod]]",
        "Arfderydd was one of the great battles of the North. Gwenddoleu son of Ceidio fought there against Gwrgi and "
        "Peredur, the sons of Eliffer Gosgorddfawr, ‘and perhaps Rhydderch Hael’, and fell. The Triads remember the "
        "immense cloud of dust raised by his host, and say that his war-band of twenty-one hundred men fought on for a "
        "fortnight and a month after their lord was slain, one of the Three Faithful War-Bands of the Island of Britain. "
        "In Welsh tradition his bard was Myrddin Wyllt.[[cite:b3a-wcd-gwenddolau]]",
        "## Gwallog of Elmet",
        "Dunod’s companion in the Triad of the Three Pillars of Battle was Gwallog son of Lleënog, and the two houses "
        "were joined by marriage: Bonedd y Saint makes Gwallog’s sister Dwywai the mother of Saint Deiniol, and Dwywai was "
        "Dunod’s wife. Later genealogies call her Gwallog’s daughter instead.[[cite:r3a-wcd-gwallawg,g45-lbs-dwywai]]",
        "The Historia Brittonum names Gwallog as one of the four kings who fought Hussa of Bernicia, who reigned about "
        "585 to 592. Two poems in the Book of Taliesin, probably Taliesin’s own, praise him: in one ‘he was named a judge "
        "over Elmet’, and from Caer Glud to Caer Garadawg ‘all the kings are silent and peaceful’.[[cite:r3a-wcd-gwallawg]]",
        "## Bangor on the Dee",
        "The Lives of the British Saints, following the Latin Life of Deiniol, say that Pabo’s family, having lost their "
        "lands in North Britain, were given lands in Wales by Cyngen ap Cadell, king of Powys, and that Dunod founded "
        "the monastery of Bangor Is-coed. Late documents of Glamorgan make his three sons disciples of Cadog "
        "at Llancarfan.[[cite:g63-lbs-deiniol]]",
        "Bangor Is-coed became one of the great houses of the Britons. When Augustine came from Rome, seven British "
        "bishops and many learned men went to meet him, above all from Bangor on the Dee under its abbot, whom Bede calls "
        "Dinoot, and the Britons would not take Augustine as their archbishop.[[cite:g29-lloyd-augustine]]",
        "Sir John Edward Lloyd held that Bede’s Dinoot, the Old Welsh Dunot, could not be Deiniol’s father, the son of "
        "Pabo, who belonged to an earlier generation, and that the sounder tradition gives the founding of Bangor "
        "Is-coed to Deiniol himself, whose name its old chapels of Marchwiel and Worthenbury bear. But he thought it "
        "quite possible, even likely, that the abbot was of Deiniol’s family.[[cite:g2b-dein-lloyd]]",
        "## The House of Pabo",
        "The family of Pabo reached into the royal houses of Wales. Dunod’s brother Sawyl was the father of Saint Asa, "
        "or Asaph, and a daughter of Sawyl was the wife of Maelgwn Gwynedd.[[cite:g64-wcd-sawyl]] Their sister Arddun "
        "Benasgell married Brochwel Ysgithrog of Powys, and Pabo himself is commemorated as the saint of Llanbabo on "
        "9 November.[[cite:g64-wcd-pabo]] The Welsh Annals record under 584 ‘the burial of Daniel of the Bangors’.[[cite:g28-ac]]",
        "So from one king of the North came the patrons of Bangor and Llanelwy and the wives of the kings of Gwynedd "
        "and Powys, and the name of Dunod, who would not retreat, lives on in the churches of Wales."
        "[[cite:g64-wcd-pabo,g64-wcd-sawyl,ps-deiniol]]",
    ],
    cy=[
        "## Y brenin na chiliai",
        "Mae un llinell o’r hen farddoniaeth yn cadw Dunod yn rheng y frwydr. Mewn cerdd o gylch Llywarch Hen ar farwolaeth "
        "Urien, dywed y bardd: ‘Nid ymgilia Dunod fab Pabo.’ Heblaw’r Triawd a’i gwnaeth yn Bost Cad, mae un arall yn ei "
        "gyfrif ymhlith y saith a farchogodd y march Corfan i weld mwg cad Gwenddoleu yn Arfderydd."
        "[[cite:g64-wcd-dunod]]",
        "Roedd Arfderydd yn un o frwydrau mawr y Gogledd. Ymladdodd Gwenddoleu fab Ceidio yno yn erbyn Gwrgi a Pheredur, "
        "meibion Eliffer Gosgorddfawr, ‘ac efallai Rhydderch Hael’, a syrthiodd. Mae’r Trioedd yn cofio’r cwmwl llwch "
        "enfawr a gododd ei lu, ac yn dweud i’w osgordd o un cant ar hugain o wŷr ymladd ymlaen am bythefnos a mis wedi "
        "lladd eu harglwydd, un o Dair Gosgordd Ffyddlon Ynys Prydain. Yn nhraddodiad Cymru Myrddin Wyllt oedd ei fardd."
        "[[cite:b3a-wcd-gwenddolau]]",
        "## Gwallog o Elfed",
        "Cydymaith Dunod yn Nhriawd Tri Phost Cad oedd Gwallog fab Lleënog, ac unwyd y ddau dŷ drwy briodas: mae Bonedd y "
        "Saint yn gwneud Dwywai, chwaer Gwallog, yn fam i Sant Deiniol, a Dwywai oedd gwraig Dunod. Mae achau diweddarach "
        "yn ei galw’n ferch i Wallog yn hytrach.[[cite:r3a-wcd-gwallawg,g45-lbs-dwywai]]",
        "Mae’r Historia Brittonum yn enwi Gwallog yn un o’r pedwar brenin a ymladdodd yn erbyn Hussa o Fernicia, a "
        "deyrnasodd tua 585 hyd 592. Mae dwy gerdd yn Llyfr Taliesin, rhai Taliesin ei hun yn ôl pob tebyg, yn ei foli: "
        "mewn un ‘fe’i henwyd yn farnwr dros Elfed’, ac o Gaer Glud hyd Gaer Garadawg ‘mae’r holl frenhinoedd yn dawel ac "
        "mewn hedd’.[[cite:r3a-wcd-gwallawg]]",
        "## Bangor ar Ddyfrdwy",
        "Dywed The Lives of the British Saints, gan ddilyn Buchedd Ladin Deiniol, i deulu Pabo, wedi colli eu tiroedd yng "
        "Ngogledd Prydain, gael tiroedd yng Nghymru gan Gyngen ap Cadell, brenin Powys, ac i Ddunod sefydlu mynachlog "
        "Bangor Is-coed ar Ddyfrdwy. Mae dogfennau diweddar o Forgannwg yn gwneud ei dri mab yn ddisgyblion i Gadog yn "
        "Llancarfan.[[cite:g63-lbs-deiniol]]",
        "Daeth Bangor Is-coed yn un o dai mawr y Brythoniaid. Pan ddaeth Awstin o Rufain, aeth saith o esgobion y "
        "Brythoniaid a llawer o wŷr dysgedig i’w gyfarfod, yn enwedig o Fangor ar Ddyfrdwy dan ei habad, a eilw Beda yn "
        "Dinoot, ac ni fynnai’r Brythoniaid dderbyn Awstin yn archesgob arnynt.[[cite:g29-lloyd-augustine]]",
        "Barn Syr John Edward Lloyd oedd na allai Dinoot Beda, Dunot yr Hen Gymraeg, fod yn dad i Ddeiniol, mab Pabo a "
        "berthynai i genhedlaeth gynharach, a bod y traddodiad cadarnach yn rhoi sefydlu Bangor Is-coed i Ddeiniol ei hun, "
        "y mae ei hen gapeli ym Marchwiail a Worthenbury yn dwyn ei enw. Ond credai ei bod yn ddigon posibl, yn debygol "
        "hyd yn oed, fod yr abad o deulu Deiniol.[[cite:g2b-dein-lloyd]]",
        "## Tŷ Pabo",
        "Estynnodd teulu Pabo i dai brenhinol Cymru. Sawyl, brawd Dunod, oedd tad Sant Asa, neu Asaff, ac roedd merch i "
        "Sawyl yn wraig i Faelgwn Gwynedd.[[cite:g64-wcd-sawyl]] Priododd eu chwaer Arddun Benasgell â Brochwel Ysgithrog "
        "o Bowys, a choffeir Pabo ei hun yn sant Llanbabo ar 9 Tachwedd.[[cite:g64-wcd-pabo]] Mae Annales Cambriae yn "
        "cofnodi dan 584 ‘claddu Daniel y Bangorau’.[[cite:g28-ac]]",
        "Felly o un brenin o’r Gogledd y daeth nawddsaint Bangor a Llanelwy a gwragedd brenhinoedd Gwynedd a Phowys, ac "
        "mae enw Dunod, na chiliai, yn byw o hyd yn eglwysi Cymru."
        "[[cite:g64-wcd-pabo,g64-wcd-sawyl,ps-deiniol]]",
    ],
)


ADD["person:gruffudd-ap-cynan"] = dict(
    en=[
        "## Angharad and Their Children",
        "The book of his life paints his queen as well. Gruffudd married Angharad, daughter of Owain ab Edwin, and the "
        "History praises her as ‘of noble birth, well-grown, with fair hair, large eyes’, ‘wise and prudent, and a woman "
        "of good counsel; merciful towards the kingdom, and charitable towards the needy’. Their sons were Cadwallon, "
        "Owain and Cadwaladr, and their daughters Gwenllian, Marared, Rhannillt, Susanna and Annest. On his deathbed "
        "Gruffudd gave Angharad half his goods and the harbour of Abermenai, the shore where he had first landed to win "
        "his kingdom.[[cite:kw-hanes-family,k3-gcynan-dwb]]",
        "## Orchards and Stone Churches",
        "The years of peace changed the face of the land. Men planted orchards and laid out gardens, set up fences and "
        "dug ditches, and built in stone where they had built in timber. Gruffudd himself raised great churches on the "
        "chief royal manors, and the Norman doorway at Aberffraw, Lloyd wrote, may well be a relic of his work."
        "[[cite:b3f-lloyd-gwynedd-peace]]",
        "## The Poet of Aberffraw",
        "At Aberffraw his chief court-poet was Meilyr Brydydd, the earliest of the Gogynfeirdd, the Poets of the Princes. "
        "Meilyr, his son Gwalchmai and his grandchildren held land in return for their praise of one royal line, and "
        "Trefeilyr and Trewalchmai are still names on the map of Môn. In Meilyr’s elegy for Gruffudd, Lloyd saw the "
        "first voice in Welsh poetry of the reawakening of Wales that came with the rise of the princes of Gwynedd."
        "[[cite:pm-meilyr-dwb]]",
    ],
    cy=[
        "## Angharad a’u plant",
        "Mae llyfr ei fuchedd yn darlunio ei frenhines hefyd. Priododd Gruffudd ag Angharad, merch Owain ab Edwin, ac mae’r "
        "Hanes yn ei chanmol yn ‘fonheddig o dras, yn dal ei thwf, â gwallt golau a llygaid mawr’, ‘yn ddoeth a "
        "phwyllog, ac yn wraig dda ei chyngor; yn drugarog wrth y deyrnas, ac yn hael wrth yr anghenus’. Eu meibion oedd "
        "Cadwallon, Owain a Chadwaladr, a’u merched Gwenllian, Marared, Rhanillt, Susanna ac Annest. Ar ei wely angau "
        "rhoddodd Gruffudd i Angharad hanner ei dda a phorthladd Abermenai, y lan lle glaniodd gyntaf i ennill ei "
        "deyrnas.[[cite:kw-hanes-family,k3-gcynan-dwb]]",
        "## Perllannau ac eglwysi maen",
        "Newidiodd y blynyddoedd o heddwch wyneb y wlad. Plannodd dynion berllannau a gosod gerddi, codi ffensys a chloddio "
        "ffosydd, ac adeiladu mewn maen lle buont yn adeiladu mewn pren. Cododd Gruffudd ei hun eglwysi mawr ar brif "
        "faenorau’r brenin, ac efallai, ysgrifennodd Lloyd, fod y drws Normanaidd yn Aberffraw yn olion o’i waith."
        "[[cite:b3f-lloyd-gwynedd-peace]]",
        "## Bardd Aberffraw",
        "Yn Aberffraw ei brif fardd llys oedd Meilyr Brydydd, y cynharaf o’r Gogynfeirdd, Beirdd y Tywysogion. Daliai "
        "Meilyr, ei fab Gwalchmai a’i wyrion dir yn dâl am eu mawl i un llinach frenhinol, ac mae Trefeilyr a Threwalchmai "
        "yn enwau ar fap Môn o hyd. Ym marwnad Meilyr i Ruffudd, gwelai Lloyd lais cyntaf barddoniaeth Gymraeg i’r "
        "deffroad a ddaeth i Gymru gyda thwf tywysogion Gwynedd."
        "[[cite:pm-meilyr-dwb]]",
    ],
)


ADD["person:lifris"] = dict(
    en=[
        "## The Son of Bishop Herewald",
        "Lifris belonged to a church family at the heart of south-east Wales. His father Herewald was Bishop of Llandaf "
        "from 1056 to 1104, and Lifris himself was ‘Archdeacon of Glamorgan and Master of S. Cadoc of Llancarfan’."
        "[[cite:g83-lbs-cadoc]] The Book of Llandaf remembers Herewald’s work: in Ystradyw he consecrated the church of "
        "St Michael, the church of Lann Cetguinn, Timm Petyr and Merthyr Issui, and gave them into the care of priests "
        "whom he had ordained.[[cite:sp-isho-llandaf]]",
        "Lifris appears in the same book. A grant made in the time of William the Conqueror, with the approval of Roger "
        "son of Osbern, Earl of Hereford and lord of Gwent from 1071 to 1075, names among its witnesses Abraham, "
        "archdeacon of Gwent, Ieuan, priest of Merthyr Tewdrig, and Lifris, master of Llancarfan. So he was already "
        "head of Cadog’s house in the first years of the Norman lords in Gwent.[[cite:lm-ll-edulf]]",
        "## Llancarfan in Lifris’s Pages",
        "His Life of Cadog is by far the most important of all the Lives of the Welsh saints written in Wales, and it "
        "gives a close picture of Cadog’s monastery.[[cite:g83-lbs-cadoc]] Lifris tells how Cadog threw up a large mound "
        "of earth to make a cemetery and laid four large paths over the rising ground about his cell. The first site "
        "was probably a little south of the present church, in a field called ‘The Cumery’, where traces of old "
        "buildings remain.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "For a refuge in time of war Cadog chose a hilltop, now Llanfeithin, and raised there a round mound with a castle "
        "called Castell Cadog. In Lent he and Gildas went out to Steep Holm and Flat Holm in the Severn to pray, and the "
        "Life says he fed every day a hundred clergy, a hundred soldiers, a hundred workmen, a hundred poor men and as "
        "many widows.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "## Cadog’s Last Journey",
        "Lifris carries the story to its end far from Wales. Cadog named his disciple Elli to follow him, and was carried "
        "in a cloud to Beneventum in southern Italy, where he was made abbot.[[cite:g83-lbs-cadoc,ps-cadog]] At home his "
        "churches and wells are thickest in the south-east, among them Llancarfan, Pendeulwyn, Caerllion and Rhaglan, "
        "with Llangadog in Carmarthenshire, and his chief feast in the Welsh calendars is 24 January."
        "[[cite:g1a-seintiadur-cadog]]",
        "Lifris’s Latin Life was printed in full, with an English translation, by W. J. Rees in his Lives of the "
        "Cambro-British Saints of 1853, and in that book Cadog of Llancarfan, and the Arthur whom Lifris set beside him, "
        "can still be read today.[[cite:sl-rees-cadog,te2711t-we-mss]]",
    ],
    cy=[
        "## Mab yr Esgob Herewald",
        "Perthynai Lifris i deulu eglwysig yng nghalon de-ddwyrain Cymru. Ei dad Herewald oedd Esgob Llandaf o 1056 hyd "
        "1104, a Lifris ei hun oedd ‘Archddiacon Morgannwg a Meistr Sant Cadog yn Llancarfan’."
        "[[cite:g83-lbs-cadoc]] Mae Llyfr Llandaf yn cofio gwaith Herewald: yn Ystradyw cysegrodd eglwys Sant Mihangel, "
        "eglwys Lann Cetguinn, Timm Petyr a Merthyr Issui, a rhoi eu gofal i offeiriaid a ordeiniodd ef ei hun."
        "[[cite:sp-isho-llandaf]]",
        "Mae Lifris yn ymddangos yn yr un llyfr. Mae rhodd a wnaed yn amser Gwilym Goncwerwr, gyda chaniatâd Roger fab "
        "Osbern, Iarll Henffordd ac arglwydd Gwent o 1071 hyd 1075, yn enwi ymhlith ei thystion Abraham, archddiacon Gwent, "
        "Ieuan, offeiriad Merthyr Tewdrig, a Lifris, meistr Llancarfan. Felly roedd eisoes yn ben ar dŷ Cadog ym "
        "mlynyddoedd cyntaf yr arglwyddi Normanaidd yng Ngwent.[[cite:lm-ll-edulf]]",
        "## Llancarfan yn nhudalennau Lifris",
        "Ei Fuchedd Cadog yw’r bwysicaf o bell ffordd o holl Fucheddau saint Cymru a ysgrifennwyd yng Nghymru, ac mae’n "
        "rhoi darlun agos o fynachlog Cadog.[[cite:g83-lbs-cadoc]] Mae Lifris yn adrodd sut y cododd Cadog dwmpath mawr o "
        "bridd i wneud mynwent a gosod pedwar llwybr mawr dros y tir codi o gwmpas ei gell. Roedd y safle cyntaf yn ôl pob "
        "tebyg ychydig i’r de o’r eglwys bresennol, mewn cae o’r enw ‘The Cumery’, lle mae olion hen adeiladau."
        "[[cite:t3e-lbs-cadoc-llancarfan]]",
        "Yn lloches adeg rhyfel dewisodd Cadog ben bryn, Llanfeithin heddiw, a chodi yno dwmpath crwn gyda chastell o’r "
        "enw Castell Cadog. Yn y Grawys âi ef a Gildas allan i Ynys Echni ac Ynys Rhonech yn Hafren i weddïo, a dywed y "
        "Fuchedd iddo fwydo bob dydd gant o glerigwyr, cant o filwyr, cant o weithwyr, cant o dlodion a chynifer o "
        "wragedd gweddwon.[[cite:t3e-lbs-cadoc-llancarfan]]",
        "## Taith olaf Cadog",
        "Mae Lifris yn dwyn yr hanes i’w derfyn ymhell o Gymru. Enwodd Cadog ei ddisgybl Elli i’w ddilyn, a chludwyd ef "
        "mewn cwmwl i Beneventum yn ne’r Eidal, lle gwnaed ef yn abad.[[cite:g83-lbs-cadoc,ps-cadog]] Gartref mae ei "
        "eglwysi a’i ffynhonnau amlaf yn y de-ddwyrain, yn eu plith Llancarfan, Pendeulwyn, Caerllion a Rhaglan, gyda "
        "Llangadog yn sir Gaerfyrddin, a’i brif ŵyl yng nghalendrau Cymru yw 24 Ionawr."
        "[[cite:g1a-seintiadur-cadog]]",
        "Argraffwyd Buchedd Ladin Lifris yn llawn, gyda chyfieithiad Saesneg, gan W. J. Rees yn ei Lives of the "
        "Cambro-British Saints yn 1853, ac yn y llyfr hwnnw gellir darllen o hyd am Gadog o Lancarfan, a’r Arthur a osododd "
        "Lifris wrth ei ochr.[[cite:sl-rees-cadog,te2711t-we-mss]]",
    ],
)


ADD["person:maredudd-ab-owain"] = dict(
    en=[
        "## The Raid on Maes Hyfaidd",
        "Maredudd’s war on the English border reached into Maes Hyfaidd, the plain of Radnor, where, Lloyd wrote, he no "
        "doubt sacked the Mercian villages.[[cite:b3d-lloyd1-maredudd]] At that time Mercia had no earl of its own: after "
        "the banishment of Ælfric, son of Ælfhere, in 985, the earldom was long left empty.[[cite:f17a-lloyd1-967]]",
        "## Godfrey Haroldson",
        "His great foe at sea came from the Norse house of Limerick, masters of the Hebrides and Man. Between 950 and "
        "1000 it was unusual for five years to pass without a Danish attack on some part of Wales, and the churches were "
        "the prize. Godfrey son of Harold led fleets to Wales four times: to Môn in 972 and again in 980, to Dyfed in 982, "
        "and in 987 to the battle in Môn that the Annals of Ulster also record. Lloyd judged that the Welsh of Maredudd’s "
        "age had no more persistent foe than Godfrey, and the raiders came to Mynyw even in the year of Maredudd’s death."
        "[[cite:b3d-lloyd1-norse]]",
        "## The King’s Children",
        "A Welsh Classical Dictionary names his children as Angharad, Cadwallon, Lleucu and perhaps Rhys, and records "
        "that Cadwallon died in 992.[[cite:b3d-wcd-gwynedd]] So it was through his daughter Angharad that the blood of "
        "Maredudd came down to the great kings who followed.[[cite:f20c-lloyd1-maredudd]]",
    ],
    cy=[
        "## Y cyrch ar Faes Hyfaidd",
        "Estynnodd rhyfel Maredudd ar y ffin â Lloegr i Faes Hyfaidd, gwastadedd Maesyfed, lle, ysgrifennodd Lloyd, yr "
        "ysbeiliodd bentrefi’r Mersiaid yn ddiau.[[cite:b3d-lloyd1-maredudd]] Bryd hynny nid oedd gan Fersia iarll ei hun: "
        "wedi alltudio Ælfric, mab Ælfhere, yn 985, gadawyd yr iarllaeth yn wag am amser hir.[[cite:f17a-lloyd1-967]]",
        "## Godfrey fab Harold",
        "Daeth ei elyn mawr ar y môr o dŷ Llychlynnaidd Limerick, meistri’r Ynysoedd Heledd a Manaw. Rhwng 950 a 1000 "
        "anarferol oedd i bum mlynedd fynd heibio heb ymosodiad gan y Daniaid ar ryw ran o Gymru, a’r eglwysi oedd y wobr. "
        "Arweiniodd Godfrey fab Harold lynges i Gymru bedair gwaith: i Fôn yn 972 ac eto yn 980, i Ddyfed yn 982, ac yn 987 "
        "i’r frwydr ym Môn a gofnodir hefyd yn Annales Ulster. Barnai Lloyd nad oedd gan Gymry oes Maredudd elyn mwy "
        "dyfal na Godfrey, a daeth yr ysbeilwyr i Fynyw hyd yn oed ym mlwyddyn marw Maredudd."
        "[[cite:b3d-lloyd1-norse]]",
        "## Plant y brenin",
        "Mae A Welsh Classical Dictionary yn enwi ei blant yn Angharad, Cadwallon, Lleucu ac efallai Rhys, ac yn cofnodi i "
        "Gadwallon farw yn 992.[[cite:b3d-wcd-gwynedd]] Felly drwy ei ferch Angharad y daeth gwaed Maredudd i lawr i’r "
        "brenhinoedd mawr a’i dilynodd.[[cite:f20c-lloyd1-maredudd]]",
    ],
)


ADD["person:mordaf-hael"] = dict(
    en=[
        "## Nudd Hael and His Line",
        "The Triad of the Three Generous Men names Nudd Hael son of Senyllt first, with Mordaf Hael son of Serwan and "
        "Rhydderch Hael son of Tudwal Tudglyd beside him.[[cite:g31-triads-hael]] Of the three, it is Nudd whose line ran "
        "deepest into the churches of Wales. The pedigrees of the saints trace it through Senyllt and Cedig back to "
        "Dyfnwal, and name four sons of Dingad son of Nudd Hael, by Tenoi, daughter of Lleuddun Luyddog of Dinas Eiddyn: "
        "Lleuddad in Enlli, Baglan in Coel, Eleri at Pennant Gwytherin in Rhufoniog, and Terygon Is-coed."
        "[[cite:sp-eleri-bonedd]]",
        "Eleri was abbot of a double monastery at Gwytherin, where the women were ruled by his own mother, and there, the "
        "Life of Saint Gwenfrewi says, he received Gwenfrewi with joy.[[cite:sp-eleri-lbs]] Lleuddad followed Cadfan as "
        "abbot on Ynys Enlli, and Lewis Glyn Cothi named him in a couplet.[[cite:sp-lleuddad-lbs]]",
        "Through Nudd’s daughter Tegau Eurfron, celebrated in the Triads for her beauty, came Saint Cawrdaf, son of "
        "Caradog Freichfras, the patron of Abererch on Llŷn, where Ffynnon Gawrdaf and Cadair Gawrdaf keep his name."
        "[[cite:sp-cawrdaf-lbs,g65-lbs-cawrdaf]] And at Abererch, say the Stanzas of the Graves, lies Rhydderch Hael "
        "himself.[[cite:g29-mj-graves]]",
        "## Clydno Eidyn",
        "The fourth king named with Mordaf in the law of Arfon was Clydno Eidyn, whose name suggests that he was lord of "
        "the country around Edinburgh. He is remembered most often as the father of Cynon son of Clydno, one of the "
        "followers of Mynyddog Mwynfawr. His halter was one of the Thirteen Treasures of the Island of Britain: it hung "
        "on a staple at the foot of his bed, and whatever horse he wished for he would find in it."
        "[[cite:g64-wcd-clydno]]",
        "His son Cynon was one of the heroes of the raid on Catraeth that Aneirin sang in Y Gododdin: ‘Son of Clydno of "
        "enduring fame, to you will I sing’. Rachel Bromwich held him one of the most distinguished of Mynyddog’s army. "
        "The Stanzas of the Graves give two stanzas to Cynon son of Clydno Eidyn, ‘the grave of a man extolled in song’ "
        "and ‘the grave of a man mighty in attack’, and in Owain, or the Lady of the Fountain, he is one of the warriors "
        "of Arthur’s court.[[cite:g64-wcd-cynon]]",
        "## The Treasures of the North",
        "The Thirteen Treasures, the earliest versions say, were all in the North, the country of Mordaf and his "
        "companions. First of them was Dyrnwyn, the sword of Rhydderch Hael; among the others were the hamper of "
        "Gwyddno, the halter of Clydno Eiddyn, the whetstone of Tudwal Tudglyd, Rhydderch’s father, and the gold "
        "gwyddbwyll board of Gwenddolau son of Ceidio, with men of silver that played by themselves."
        "[[cite:g43-mj-treasures,g31-triads-hael]] The hamper belonged to Gwyddno Garanhir, whose land, Maes Gwyddno, "
        "a poem of the Black Book of Carmarthen mourns as covered by the fury of the sea.[[cite:g65-wcd-gwyddno]]",
        "## Rhun’s Answer",
        "The law that keeps Mordaf’s name ends in honour for Gwynedd. Rhun son of Maelgwn, remembered as Rhun Hir, the "
        "Tall, and huge of frame, led the men of Gwynedd as far as the river Forth.[[cite:ps-rhun]] They stayed long "
        "under arms, the men of Arfon went in the van and were valiant, Taliesin sang of them, and Rhun gave them fourteen "
        "privileges, among them the van of the army of Gwynedd.[[cite:g45-owen-laws]]",
        "So the raid of the generous kings of the North became the root of the proud rights of Arfon, and Mordaf’s name "
        "was kept both by the lawyers of Gwynedd and by the poets who praised their princes as his equals."
        "[[cite:g45-owen-laws,g31-triads-hael]]",
    ],
    cy=[
        "## Nudd Hael a’i linach",
        "Mae Triawd y Tri Hael yn enwi Nudd Hael fab Senyllt yn gyntaf, gyda Mordaf Hael fab Serwan a Rhydderch Hael fab "
        "Tudwal Tudglyd wrth ei ochr.[[cite:g31-triads-hael]] O’r tri, llinach Nudd a dreiddiodd ddyfnaf i eglwysi Cymru. "
        "Mae achau’r saint yn ei holrhain drwy Senyllt a Chedig yn ôl at Ddyfnwal, ac yn enwi pedwar mab Dingad fab Nudd "
        "Hael, o Denoi, merch Lleuddun Luyddog o Ddinas Eiddyn: Lleuddad yn Enlli, Baglan yng Nghoel, Eleri ym Mhennant "
        "Gwytherin yn Rhufoniog, a Therygon Is-coed."
        "[[cite:sp-eleri-bonedd]]",
        "Roedd Eleri yn abad ar fynachlog ddwbl yng Ngwytherin, lle rheolid y gwragedd gan ei fam ei hun, ac yno, medd "
        "Buchedd Santes Gwenfrewi, y derbyniodd Wenfrewi yn llawen.[[cite:sp-eleri-lbs]] Dilynodd Lleuddad Gadfan yn abad "
        "ar Ynys Enlli, ac enwodd Lewis Glyn Cothi ef mewn cwpled.[[cite:sp-lleuddad-lbs]]",
        "Drwy Degau Eurfron, merch Nudd, a glodforir yn y Trioedd am ei harddwch, y daeth Sant Cawrdaf, mab Caradog "
        "Freichfras, nawddsant Abererch yn Llŷn, lle mae Ffynnon Gawrdaf a Chadair Gawrdaf yn cadw ei enw."
        "[[cite:sp-cawrdaf-lbs,g65-lbs-cawrdaf]] Ac yn Abererch, medd Englynion y Beddau, y gorwedd Rhydderch Hael ei hun."
        "[[cite:g29-mj-graves]]",
        "## Clydno Eidyn",
        "Y pedwerydd brenin a enwir gyda Mordaf yng nghyfraith Arfon oedd Clydno Eidyn, y mae ei enw’n awgrymu mai ef oedd "
        "arglwydd y wlad o gwmpas Caeredin. Fe’i cofir amlaf fel tad Cynon fab Clydno, un o ddilynwyr Mynyddog Mwynfawr. "
        "Roedd ei gebystr yn un o Dri Thlws ar Ddeg Ynys Prydain: crogai ar stwffwl wrth droed ei wely, a pha bynnag farch "
        "a ddymunai, fe’i câi ynddo."
        "[[cite:g64-wcd-clydno]]",
        "Roedd ei fab Cynon yn un o arwyr y cyrch ar Gatraeth a ganodd Aneirin yn Y Gododdin: ‘Mab Clydno clod hir, i ti "
        "y canaf’. Barnai Rachel Bromwich ei fod yn un o’r enwocaf ym myddin Mynyddog. Mae Englynion y Beddau yn rhoi dau "
        "englyn i Gynon fab Clydno Eidyn, ‘bedd gŵr a folwyd mewn cân’ a ‘bedd gŵr cadarn ei ymosod’, ac yn Owain, neu "
        "Iarlles y Ffynnon, mae’n un o ryfelwyr llys Arthur.[[cite:g64-wcd-cynon]]",
        "## Tlysau’r Gogledd",
        "Roedd y Tri Thlws ar Ddeg, medd y fersiynau cynharaf, i gyd yn y Gogledd, gwlad Mordaf a’i gymdeithion. Y cyntaf "
        "ohonynt oedd Dyrnwyn, cleddyf Rhydderch Hael; ymhlith y lleill roedd mwys Gwyddno, cebystr Clydno Eiddyn, hogalen "
        "Tudwal Tudglyd, tad Rhydderch, a bwrdd gwyddbwyll aur Gwenddolau fab Ceidio, gyda gwŷr o arian a chwaraeai ar eu "
        "pennau eu hunain."
        "[[cite:g43-mj-treasures,g31-triads-hael]] Roedd y mwys yn eiddo i Wyddno Garanhir, y mae cerdd yn Llyfr Du "
        "Caerfyrddin yn galaru am ei dir, Maes Gwyddno, wedi’i orchuddio gan gynddaredd y môr.[[cite:g65-wcd-gwyddno]]",
        "## Ateb Rhun",
        "Mae’r gyfraith sy’n cadw enw Mordaf yn gorffen ag anrhydedd i Wynedd. Arweiniodd Rhun fab Maelgwn, a gofir fel "
        "Rhun Hir, yn fawr o gorff, wŷr Gwynedd hyd at afon Gweryd.[[cite:ps-rhun]] Arhosasant yn hir dan arfau, aeth gwŷr "
        "Arfon yn y blaen a bod yn wrol, canodd Taliesin iddynt, a rhoddodd Rhun iddynt bedair braint ar ddeg, yn eu plith "
        "flaen byddin Gwynedd.[[cite:g45-owen-laws]]",
        "Felly daeth cyrch brenhinoedd hael y Gogledd yn wreiddyn i freintiau balch Arfon, a chadwyd enw Mordaf gan "
        "gyfreithwyr Gwynedd a chan y beirdd a folai eu tywysogion fel ei gydradd."
        "[[cite:g45-owen-laws,g31-triads-hael]]",
    ],
)


ADD["person:owain-ap-hywel"] = dict(
    en=[
        "## At the English Court",
        "Owain was not only a king of war. In 955 three leading Welsh kings, Morgan Hen of Morgannwg, Owain ap Hywel "
        "and Iago ab Idwal of Gwynedd, were at the court of the English king Edred.[[cite:b3c-lloyd-edgar,"
        "b3c-lloyd-morgannwg]] Under Edgar that changed, and no more Welsh names are found in English charters; ‘with no "
        "Hywel to advocate peace and friendship with the English’, Lloyd wrote, it was little likely to succeed. At "
        "Chester in 973 Edgar met six or eight kings who swore to be faithful to him, most probably Welsh kings among "
        "them.[[cite:b3c-lloyd-edgar]]",
        "## The Struggle With Gwynedd",
        "In Wales itself the years after Hywel’s death were hard. The men of Gwynedd marched under Iago and Ieuaf, the "
        "sons of Idwal Foel, against the sons of Hywel, and at Nant Carno in Arwystli the sons of Idwal won. In 952 Iago "
        "and Ieuaf led their men as far as Dyfed; in 954 the sons of Hywel struck back into the Conwy valley, but were "
        "checked near Llanrwst and followed into Ceredigion.[[cite:f17a-lloyd1-967]] In 960 Owain crossed the Tawe and "
        "raided the border cantref of Gorfynydd in Morgannwg.[[cite:b3d-lloyd1-maredudd]]",
        "## The Book in the British Library",
        "The manuscript that keeps Owain’s chronicle, Harleian MS 3859, holds far more than annals. It has a copy of the "
        "Historia Brittonum, the Latin annals, the genealogies of the princes of Wales and the North, a list of the "
        "cities of Britain and the Wonders of Britain. It was copied from an older book of the end of the tenth century, "
        "for its chief pedigree is Owain’s and its annals end in his reign: they count their years to 977, though the "
        "last event they record is under 954.[[cite:g34-lloyd-harl]]",
        "## Voteporix and the Line of Dyfed",
        "Owain held Dyfed through his mother, Elen, daughter of Llywarch,[[cite:b3a-wcd-dyfedkings]] and her pedigree "
        "in his book runs back to Voteporix of Dyfed, the king whom Gildas named Vortiporius.[[cite:b3c-lloyd-annals,"
        "g37-lloyd-vortipor]] That king’s own memorial survives. The Castell Dwyran stone, found in 1895 at "
        "Gwarmacwydd, is carved in Latin MEMORIA VOTEPORIGIS PROTICTORIS, the memorial of Voteporix the Protector, with "
        "his name in ogham as well, and it is kept at the Carmarthenshire Museum at Abergwili. The stone is Gwrthefyr’s "
        "(Vortipor’s) by tradition; the name carved on it is spelled Voteporix in Latin and Votecorigas in ogham.[[cite:st-voteporix,"
        "st-cofgar]]",
        "So the king whose scholars wrote down the history of Wales could trace his mother’s line to a king whose stone "
        "still stands in Dyfed’s own museum, and his father’s line to Rhodri Mawr.[[cite:b3c-lloyd-annals]]",
    ],
    cy=[
        "## Yn llys Lloegr",
        "Nid brenin rhyfel yn unig oedd Owain. Yn 955 roedd tri o brif frenhinoedd Cymru, Morgan Hen o Forgannwg, Owain ap "
        "Hywel ac Iago ab Idwal o Wynedd, yn llys y brenin Seisnig Edred.[[cite:b3c-lloyd-edgar,"
        "b3c-lloyd-morgannwg]] Dan Edgar newidiodd hynny, ac ni cheir mwy o enwau Cymreig yn siarteri Lloegr; ‘heb Hywel i "
        "ddadlau dros heddwch a chyfeillgarwch â’r Saeson’, ysgrifennodd Lloyd, prin y gallai lwyddo. Yng Nghaer yn 973 "
        "cyfarfu Edgar â chwech neu wyth o frenhinoedd a dyngodd i fod yn ffyddlon iddo, brenhinoedd Cymreig yn eu plith yn "
        "ôl pob tebyg.[[cite:b3c-lloyd-edgar]]",
        "## Yr ymdrech â Gwynedd",
        "Yng Nghymru ei hun bu’r blynyddoedd wedi marw Hywel yn galed. Gorymdeithiodd gwŷr Gwynedd dan Iago ac Ieuaf, "
        "meibion Idwal Foel, yn erbyn meibion Hywel, ac yn Nant Carno yn Arwystli enillodd meibion Idwal. Yn 952 arweiniodd "
        "Iago ac Ieuaf eu gwŷr cyn belled â Dyfed; yn 954 trawodd meibion Hywel yn ôl i mewn i ddyffryn Conwy, ond fe’u "
        "ataliwyd ger Llanrwst a’u hymlid i Geredigion.[[cite:f17a-lloyd1-967]] Yn 960 croesodd Owain afon Tawe a "
        "chyrchu cantref ffin Gorfynydd ym Morgannwg.[[cite:b3d-lloyd1-maredudd]]",
        "## Y llyfr yn y Llyfrgell Brydeinig",
        "Mae’r llawysgrif sy’n cadw cronicl Owain, Harleian MS 3859, yn dal llawer mwy nag annalau. Mae ynddi gopi o’r "
        "Historia Brittonum, yr annalau Lladin, achau tywysogion Cymru a’r Gogledd, rhestr o ddinasoedd Prydain a "
        "Rhyfeddodau Prydain. Fe’i copïwyd o lyfr hŷn o ddiwedd y ddegfed ganrif, gan mai ach Owain yw ei phrif ach a bod "
        "ei hannalau’n gorffen yn ei deyrnasiad: maent yn cyfrif eu blynyddoedd hyd 977, er mai dan 954 y mae’r digwyddiad "
        "olaf a gofnodant.[[cite:g34-lloyd-harl]]",
        "## Voteporix a llinach Dyfed",
        "Daliai Owain Ddyfed drwy ei fam, Elen ferch Llywarch,[[cite:b3a-wcd-dyfedkings]] ac mae ei hach hi yn ei lyfr "
        "yn mynd yn ôl at Voteporix o Ddyfed, y brenin a enwodd Gildas yn Vortiporius.[[cite:b3c-lloyd-annals,"
        "g37-lloyd-vortipor]] Mae cofeb y brenin hwnnw ei hun wedi goroesi. Mae carreg Castell Dwyran, a gafwyd yn 1895 yng "
        "Ngwarmacwydd, wedi’i cherfio yn Lladin MEMORIA VOTEPORIGIS PROTICTORIS, cofeb Voteporix yr Amddiffynnydd, gyda’i "
        "enw mewn ogam hefyd, ac fe’i cedwir yn Amgueddfa Sir Gâr yn Abergwili. Carreg Gwrthefyr (Vortipor) yw hon yn ôl "
        "traddodiad; sillefir yr enw a gerfiwyd arni yn Voteporix yn y Lladin ac yn Votecorigas yn yr ogam.[[cite:st-voteporix,"
        "st-cofgar]]",
        "Felly gallai’r brenin y cofnododd ei ysgolheigion hanes Cymru olrhain llinach ei fam at frenin y mae ei garreg yn "
        "sefyll o hyd yn amgueddfa Dyfed ei hun, a llinach ei dad at Rodri Mawr.[[cite:b3c-lloyd-annals]]",
    ],
)


ADD["person:pedrog"] = dict(
    en=[
        "## Constantine, King of Cornwall",
        "The king whose hunt brought him to Pedrog was a real ruler of the sixth century. Constantine, Cystennin in "
        "Welsh, was king of Domnonia, which took in Devon and Cornwall, and the Welsh Annals give 589 for his conversion. "
        "In the Life of Petroc by John of Tynemouth, Constantine was angered that the saint had sheltered a stag, but was "
        "humbled, and with twenty of his soldiers received the faith of Christ.[[cite:sp-custennin-gorneu-lbs]]",
        "After his conversion he is said to have gone to Mynyw, to Saint David. Rhygyfarch’s Life of David records that "
        "‘Constantine king of the Cornishmen left his kingdom’ and served a long time in a cell of the father, ‘and at "
        "length he built a monastery in a distant country’.[[cite:sp-custennin-gorneu-david]] Irish tradition takes him "
        "to Rathin, the monastery of Mochuda, where, unknown to all, he ground corn at the quern and carried sacks of "
        "grain for seven years before he was recognised, and in time he was ordained priest."
        "[[cite:sp-custennin-gorneu-lbs]]",
        "## Samson on the Way to Brittany",
        "Pedrog was not the only saint of Wales to work in that corner of Cornwall. Samson, the pupil of Illtud whom "
        "Dyfrig made bishop, is remembered in Cornwall at Padstow, Southill and Fowey, and went on to Brittany.[[cite:ps-samson]] "
        "His Life is the earliest saint’s life to survive for Cornwall, and it says that on his way from Wales to "
        "Brittany he visited a monastery in the parish of St Kew dedicated to Saint Docco, whose cult reached from "
        "Llandough in Wales to St Doac in Brittany.[[cite:te2711b-chct-kew]]",
        "## By the Strength of His Spear",
        "Wales also gave Pedrog a place at Camlan, Arthur’s last battle. The Welsh Annals record under 537 ‘the battle "
        "of Camlann, in which Arthur and Medraut fell’, and a later list in Mostyn MS 144 names seven men who came out "
        "of it alive, among them Saint Pedrog, ‘by the strength of his spear’, and Derfel Gadarn, ‘by his strength’."
        "[[cite:b3a-wcd-camlan,g28-ac]] So Wales remembered Pedrog among Arthur’s men as well as among the saints.",
        "The poets kept his name too. An ode to King Henry VII in the Iolo Manuscripts calls on the saints of the island "
        "to guard King Harri, and among Beuno, Padrig, Dwynwen and Padarn it names Pedrog.[[cite:lm-iolo-harri]]",
        "## Llanbedrog in 1849",
        "When Samuel Lewis described Llanbedrog in 1849, it was a parish of 512 people (from the census of 1841) on the north-western shore of "
        "Cardigan Bay, near St Tudwal’s Roads, 4 miles south-west of Pwllheli, with a small but secure bay that gave good "
        "anchorage. The village lay in a beautiful valley among the hills, and on one of them, partly in Llangian, was a "
        "walled well called Ffynnon Dduw, God’s Well, whose waters were once valued for rheumatism; the people of the "
        "country round used to gather there for games. Wern Fawr was the only house of any importance, a spacious and "
        "ancient mansion, and beside the parish church stood chapels of the Calvinistic and Wesleyan Methodists and of "
        "the Independents, with four Sunday schools, one of the Church and three of the chapels."
        "[[cite:f34a-lewis-llanbedrog]]",
        "Lewis wrote that the church was dedicated to Saint Pedroc, son of Clement, Prince of Cornwall. It was a small, "
        "neat building, thoroughly repaired in 1827, with fragments of ancient stained glass in some of its windows."
        "[[cite:f34a-lewis-llanbedrog]] It still bears the "
        "name of the prince’s son who crossed the sea to Padstow and Bodmin.[[cite:g45-cadw-llanbedrog]]",
    ],
    cy=[
        "## Cystennin, brenin Cernyw",
        "Roedd y brenin y daeth ei helfa ag ef at Bedrog yn rheolwr go iawn o’r chweched ganrif. Roedd Constantine, "
        "Cystennin yn Gymraeg, yn frenin Domnonia, a gynhwysai Ddyfnaint a Chernyw, ac mae Annales Cambriae yn rhoi 589 "
        "am ei dröedigaeth. Ym Muchedd Pedrog gan John o Tynemouth, digiodd Cystennin am i’r sant gysgodi carw, ond fe’i "
        "darostyngwyd, a chydag ugain o’i filwyr derbyniodd ffydd Crist.[[cite:sp-custennin-gorneu-lbs]]",
        "Wedi ei dröedigaeth dywedir iddo fynd i Fynyw, at Ddewi Sant. Mae Buchedd Dewi gan Rygyfarch yn adrodd i "
        "‘Gystennin brenin y Cernywiaid adael ei deyrnas’ a gwasanaethu’n hir mewn cell gan y tad, ‘ac o’r diwedd codi "
        "mynachlog mewn gwlad bell’.[[cite:sp-custennin-gorneu-david]] Mae traddodiad Iwerddon yn ei ddwyn i Rathin, "
        "mynachlog Mochuda, lle bu, heb i neb ei adnabod, yn malu ŷd â’r breuan ac yn cario sachau grawn am saith mlynedd "
        "cyn ei adnabod, ac ymhen amser ordeiniwyd ef yn offeiriad."
        "[[cite:sp-custennin-gorneu-lbs]]",
        "## Samson ar y ffordd i Lydaw",
        "Nid Pedrog oedd yr unig sant o Gymru i weithio yn y gornel honno o Gernyw. Cofir Samson, disgybl Illtud a wnaed "
        "yn esgob gan Ddyfrig, yng Nghernyw yn Padstow, Southill a Fowey, ac aeth yn ei flaen i Lydaw.[[cite:ps-samson]] "
        "Ei Fuchedd ef yw’r fuchedd sant gynharaf sydd wedi goroesi i Gernyw, ac mae’n adrodd iddo, ar ei ffordd o Gymru i "
        "Lydaw, ymweld â mynachlog ym mhlwyf St Kew a gysegrwyd i Sant Docco, yr estynnai ei gwlt o Landochau yng Nghymru "
        "hyd St Doac yn Llydaw.[[cite:te2711b-chct-kew]]",
        "## Trwy nerth ei waywffon",
        "Rhoddodd Cymru le i Bedrog hefyd yng Nghamlan, brwydr olaf Arthur. Mae Annales Cambriae yn cofnodi dan 537 ‘gwaith "
        "Camlann, lle syrthiodd Arthur a Medrawd’, ac mae rhestr ddiweddarach yn Llawysgrif Mostyn 144 yn enwi saith gŵr a "
        "ddaeth ohoni’n fyw, yn eu plith Sant Pedrog, ‘trwy nerth ei waywffon’, a Derfel Gadarn, ‘trwy ei nerth’."
        "[[cite:b3a-wcd-camlan,g28-ac]] Felly cofiai Cymru Bedrog ymhlith gwŷr Arthur yn ogystal ag ymhlith y saint.",
        "Cadwodd y beirdd ei enw hefyd. Mae awdl i’r Brenin Harri VII yn Llawysgrifau Iolo yn galw ar saint yr ynys i "
        "warchod y Brenin Harri, ac ymhlith Beuno, Padrig, Dwynwen a Phadarn mae’n enwi Pedrog.[[cite:lm-iolo-harri]]",
        "## Llanbedrog yn 1849",
        "Pan ddisgrifiodd Samuel Lewis Lanbedrog yn 1849, roedd yn blwyf o 512 o bobl (yn ôl cyfrifiad 1841) ar lan ogledd-orllewinol Bae "
        "Ceredigion, ger angorfa Ynysoedd Sant Tudwal, 4 milltir i’r de-orllewin o Bwllheli, gyda bae bach ond diogel a roddai "
        "angorfa dda. Gorweddai’r pentref mewn dyffryn hardd ymysg y bryniau, ac ar un ohonynt, yn rhannol yn Llangian, "
        "roedd ffynnon â mur o’i chwmpas o’r enw Ffynnon Dduw, y bu parch mawr gynt i’w dyfroedd at y gwynegon; arferai "
        "pobl y wlad o amgylch ymgynnull yno at chwaraeon. Wern Fawr oedd yr unig dŷ o bwys, plasty eang a hynafol, "
        "ac wrth ymyl eglwys y plwyf safai capeli’r Methodistiaid Calfinaidd a Wesleaidd a’r Annibynwyr, gyda phedair "
        "ysgol Sul, un yr Eglwys a thair y capeli."
        "[[cite:f34a-lewis-llanbedrog]]",
        "Ysgrifennodd Lewis fod yr eglwys wedi’i chysegru i Sant Pedrog, mab Clement, Tywysog Cernyw. Adeilad bach, twt "
        "ydoedd, a atgyweiriwyd yn llwyr yn 1827, gyda darnau o hen wydr lliw yn rhai o’i ffenestri."
        "[[cite:f34a-lewis-llanbedrog]] Mae’n dal "
        "i ddwyn enw mab y tywysog a groesodd y môr i Padstow a Bodmin.[[cite:g45-cadw-llanbedrog]]",
    ],
)


ADD["person:rhygyfarch"] = dict(
    en=[
        "## The Psalter Comes Home",
        "The Psalter keeps Rhygyfarch’s own voice. On one of its last leaves, in his own hand, he wrote the verses De "
        "psalterio, naming himself as their author, his brother Ieuan as the illuminator and Ithael as the scribe who "
        "copied the book.[[cite:k3-gameson]] Beside the Psalms, in Jerome’s translation from the Hebrew, it holds a "
        "martyrology, a calendar of the feasts of the saints.[[cite:k3-lawlor]]",
        "The book later belonged to James Ussher, whose library became one of the founding collections of Trinity "
        "College, Dublin. In November 2026 it came back on loan to the National Library of Wales in Aberystwyth, close to "
        "where it was made, for the exhibition ‘Normans: The Welsh Perspective’, open until 20 March 2027."
        "[[cite:te2711t-tcd]] His Life of Saint David is there too, in the British Library’s Vitae Sanctorum Wallensium, so "
        "that for a few months the psalter that closes with his verses and the Life that gave Wales its patron saint lie in "
        "the same room, a short walk from Llanbadarn." + "[[cite:nlw-normans-2026]]",
        "His brother Ieuan’s own book survives as well: a copy of Augustine’s De Trinitate, written at Llanbadarn at "
        "their father’s request, in which Ieuan names himself John, son of Sulgen and brother of Ricemarch, and wrote "
        "out his Latin and Cymraeg (Welsh) verses in his own hand.[[cite:parker-199,k3-gameson]]",
        "## How the Life Travelled",
        "The Life of David spread in many copies. Its best and fullest copy is in Cotton Vespasian A. xiv, written about "
        "1200, and it was first printed in full in 1853 by W. J. Rees, rector of Cascob. Many shorter versions were made "
        "from it by about 1200, and Gerald of Wales wrote his own Life of David from Rhygyfarch’s. The Cymraeg Life of "
        "Dewi, first found in a book written in 1346 by the anchorite of Llanddewi Brefi, is a shortened form of "
        "Rhygyfarch’s work. The scholar A. W. Wade-Evans wrote that much of what is thought and said of Saint David "
        "today comes from Gerald’s reading of Rhygyfarch.[[cite:te2711t-we-mss]]",
        "## The Kings at Dewi’s Door",
        "Rhygyfarch drew David as a saint whose fame brought kings to his door. ‘The fame of the sweet reputation of holy "
        "David having been heard,’ he wrote, ‘kings, princes, and laymen left their kingdoms, and came to his "
        "monastery’, and among them was Constantine, king of the Cornishmen, who served long in a cell there."
        "[[cite:sp-custennin-gorneu-david]]",
        "His Lament for Wales survives too, kept in a manuscript now in the British Library, Cotton Faustina C. i."
        "[[cite:k3-rhyg2-dwb,k3-lawlor]] So the scholar of Llanbadarn left Wales both a patron saint for the nation and "
        "a voice for its people in the hardest of times.[[cite:ki-rhyg-dwb]]",
    ],
    cy=[
        "## Y Sallwyr yn dod adref",
        "Mae’r Sallwyr yn cadw llais Rhygyfarch ei hun. Ar un o’i ddalennau olaf, yn ei law ei hun, ysgrifennodd y "
        "penillion De psalterio, gan ei enwi ei hun yn awdur, ei frawd Ieuan yn addurnwr ac Ithael yn ysgrifydd a gopïodd "
        "y llyfr.[[cite:k3-gameson]] Wrth ochr y Salmau, yng nghyfieithiad Jerôm o’r Hebraeg, mae ynddo ferthyroleg, "
        "calendr o wyliau’r saint.[[cite:k3-lawlor]]",
        "Yn ddiweddarach roedd y llyfr yn eiddo i James Ussher, y daeth ei lyfrgell yn un o gasgliadau sylfaenol Coleg y "
        "Drindod, Dulyn. Ym mis Tachwedd 2026 daeth yn ôl ar fenthyg i Lyfrgell Genedlaethol Cymru yn Aberystwyth, yn "
        "agos at y man lle’i gwnaed, ar gyfer yr arddangosfa ‘Normaniaid: Safbwynt y Cymry’, sydd ar agor hyd 20 Mawrth "
        "2027.[[cite:te2711t-tcd]] Mae ei Fuchedd Dewi yno hefyd, yn Vitae Sanctorum Wallensium o’r Llyfrgell Brydeinig, "
        "fel bod y sallwyr sy’n cloi â’i benillion a’r Fuchedd a roddodd i Gymru ei nawddsant, am ychydig fisoedd, yn yr un "
        "ystafell, dafliad carreg o Lanbadarn." + "[[cite:nlw-normans-2026]]",
        "Mae llyfr ei frawd Ieuan wedi goroesi hefyd: copi o De Trinitate Awstin, a ysgrifennwyd yn Llanbadarn ar gais eu "
        "tad, lle mae Ieuan yn ei alw ei hun yn John, mab Sulgen a brawd Ricemarch, ac yn ysgrifennu ei benillion Lladin a "
        "Chymraeg yn ei law ei hun.[[cite:parker-199,k3-gameson]]",
        "## Sut y teithiodd y Fuchedd",
        "Lledodd Buchedd Dewi mewn llawer copi. Mae ei chopi gorau a llawnaf yn Cotton Vespasian A. xiv, a ysgrifennwyd tua "
        "1200, ac fe’i hargraffwyd yn llawn gyntaf yn 1853 gan W. J. Rees, rheithor Casgob. Gwnaed llawer fersiwn byrrach "
        "ohoni erbyn tua 1200, ac ysgrifennodd Gerallt Gymro ei Fuchedd Dewi ei hun o un Rhygyfarch. Mae Buchedd Dewi yn "
        "Gymraeg, a geir gyntaf mewn llyfr a ysgrifennwyd yn 1346 gan ancr Llanddewi Brefi, yn ffurf fyrrach ar waith "
        "Rhygyfarch. Ysgrifennodd yr ysgolhaig A. W. Wade-Evans fod llawer o’r hyn a gredir ac a ddywedir am Ddewi Sant "
        "heddiw yn dod o ddarlleniad Gerallt o Rygyfarch.[[cite:te2711t-we-mss]]",
        "## Y brenhinoedd wrth ddrws Dewi",
        "Darluniodd Rhygyfarch Ddewi fel sant y daeth ei glod â brenhinoedd at ei ddrws. ‘Wedi clywed clod enw da melys y "
        "sanctaidd Ddewi,’ ysgrifennodd, ‘gadawodd brenhinoedd, tywysogion a lleygwyr eu teyrnasoedd, a dod i’w fynachlog’, "
        "ac yn eu plith roedd Cystennin, brenin y Cernywiaid, a wasanaethodd yn hir mewn cell yno."
        "[[cite:sp-custennin-gorneu-david]]",
        "Mae ei Gwynfan dros Gymru wedi goroesi hefyd, mewn llawysgrif sydd bellach yn y Llyfrgell Brydeinig, Cotton "
        "Faustina C. i.[[cite:k3-rhyg2-dwb,k3-lawlor]] Felly gadawodd ysgolhaig Llanbadarn i Gymru nawddsant i’r genedl a "
        "llais i’w phobl yn yr amseroedd caletaf.[[cite:ki-rhyg-dwb]]",
    ],
)
