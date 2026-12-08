"""Fuller trail pages (/en/trails/<id>): one or two headed sections after each trail's opening, telling the thread that
joins its stops, each with sources (most of them already used on the pages the trail visits). ADD[<trail id>] =
dict(en=[...], cy=[...]) in the rich-line format ("## heading", paragraphs with [[cite:key]]). The opening and these
sections are what the trail's Listen box reads; the list of stops is not read. EDITORIAL.md applies."""

ADD = {}

ADD["kings"] = dict(en=[
    "## A family of kingdoms",
    "The name Gwynedd is carved on the Cantiorix stone at Penmachno, which remembers ‘a citizen of Gwynedd’. Merfyn Frych married Nest ferch Cadell of Powys, and their son Rhodri Mawr was the first to join Gwynedd, Powys and the southern kingdom of Seisyllwg under one rule; through Rhodri’s son Cadell came Hywel Dda, the lawgiver.[[cite:pk-rhodri-dwb,st-cantiorix]] In 920 Hywel took the whole of Seisyllwg, and his wife Elen brought him Dyfed; of the three books of his law, one was made for the court at Dinefwr, for the South.[[cite:g82-dwb-hywel]] In Powys, King Cyngen raised the Pillar of Eliseg in the ninth century to honour his great-grandfather Eliseg, who had enlarged the kingdom by taking land held by the English.[[cite:g10-cadw-eliseg,lp-eliseg-coflein]]",
    "Two centuries later the Lord Rhys rebuilt Cardigan castle in stone and mortar, believed to be the first stone castle built by a Welsh ruler, and held the first eisteddfod there over Christmas 1176.[[cite:g02-brut-cardigan,g02-cardigancastle-history,g07-bbc-1176]] And on 29 September 1267, by the Treaty of Montgomery, Llywelyn ap Gruffudd was recognised as Prince of Wales.[[cite:g02-dwb-llywelyn2,g05-lloyd-1267]]",
], cy=[
    "## Teulu o deyrnasoedd",
    "Mae’r enw Gwynedd wedi’i naddu ar garreg Cantiorix ym Mhenmachno, sy’n cofio ‘dinesydd o Wynedd’. Priododd Merfyn Frych Nest ferch Cadell o Bowys, a’u mab Rhodri Mawr oedd y cyntaf i uno Gwynedd, Powys a theyrnas ddeheuol Seisyllwg dan un rheolwr; trwy Gadell fab Rhodri y daeth Hywel Dda, y deddfwr.[[cite:pk-rhodri-dwb,st-cantiorix]] Yn 920 cymerodd Hywel Seisyllwg i gyd, a daeth ei wraig Elen â Dyfed iddo; o dri llyfr ei gyfraith, gwnaed un i’r llys yn Ninefwr, dros y De.[[cite:g82-dwb-hywel]] Ym Mhowys, cododd y Brenin Cyngen Biler Eliseg yn y nawfed ganrif i anrhydeddu ei hen daid Eliseg, a helaethodd y deyrnas trwy gipio tir a ddelid gan y Saeson.[[cite:g10-cadw-eliseg,lp-eliseg-coflein]]",
    "Ddwy ganrif yn ddiweddarach ailadeiladodd yr Arglwydd Rhys gastell Aberteifi â cherrig a morter, y castell carreg cyntaf a godwyd gan reolwr Cymreig yn ôl y gred, a chynhaliodd yno’r eisteddfod gyntaf dros Nadolig 1176.[[cite:g02-brut-cardigan,g02-cardigancastle-history,g07-bbc-1176]] Ac ar 29 Medi 1267, trwy Gytundeb Trefaldwyn, cydnabuwyd Llywelyn ap Gruffudd yn Dywysog Cymru.[[cite:g02-dwb-llywelyn2,g05-lloyd-1267]]",
])

ADD["arthur"] = dict(en=[
    "## The twelve battles",
    "The Historia Brittonum calls Arthur the dux bellorum, the leader in battle of the Britons, and names his twelve battles: at the mouth of the Glein; four on the Dubglas in Linnuis; on the Bassas; in the forest of Celidon; at the fort of Guinnion; at the City of the Legion; on the Tribruit; on Mount Agned; and at Mount Badon, where 960 men fell in one charge.[[cite:g10-hb-fordham]] The same book lists the wonders of Britain, among them the print of the paw of Cabal, Arthur’s hound.[[cite:g10-hb-fordham]]",
    "Welsh tradition holds that Arthur was Athrwys ap Meurig, king of Gwent and Glywysing, whose mother Onbrawst was a daughter of the royal house of Ergyng.[[cite:holy-kingdom,g82-hereford-ergyng,g63-wcd-gwrgan]]",
], cy=[
    "## Y deuddeg brwydr",
    "Mae’r Historia Brittonum yn galw Arthur yn dux bellorum, arweinydd y Brythoniaid mewn brwydr, ac yn enwi ei ddeuddeg brwydr: yn aber y Glein; pedair ar y Dubglas yn Linnuis; ar y Bassas; yng nghoed Celidon; yng nghaer Guinnion; yn Ninas y Lleng; ar y Tribruit; ar Fynydd Agned; ac ar Fynydd Baddon, lle cwympodd 960 o wŷr mewn un rhuthr.[[cite:g10-hb-fordham]] Mae’r un llyfr yn rhestru rhyfeddodau Prydain, yn eu plith ôl pawen Cabal, ci Arthur.[[cite:g10-hb-fordham]]",
    "Yn ôl traddodiad Cymru, Arthur oedd Athrwys ap Meurig, brenin Gwent a Glywysing, a’i fam Onbrawst yn ferch i dŷ brenhinol Ergyng.[[cite:holy-kingdom,g82-hereford-ergyng,g63-wcd-gwrgan]]",
])

ADD["saints"] = dict(en=[
    "## Houses of learning",
    "The saints of Wales were teachers as well as hermits. Dyfrig, grandson of King Peibio of Ergyng, founded great houses of learning at Llanfrother and at Moccas.[[cite:ps-dyfrig,g82-hereford-ergyng]] Non, the mother of Dewi, was a nun at Tŷ Gwyn, on the side of Carn Llidi, and St Non’s Chapel above the bay that bears her name, with a holy well on the path up to it, is held to mark the place of his birth.[[cite:g63-lbs-david-birth,g63-cadw-stnon,ps-non]] Dewi’s Life was written about 1090 by Rhygyfarch, son of Bishop Sulien.[[cite:ki-rhyg-dwb,sa-dewi-dwb]]",
    "In the Tanat valley, Brochwel Ysgithrog of Powys gave Melangell lands at Pennant, with the right of sanctuary for all who fled there. Her shrine there is the earliest surviving Romanesque shrine in northern Europe, and the screen of the fifteenth century is carved with the story of Melangell and her hare.[[cite:g29-lewis-pennant,oc-mel-cadw]]",
], cy=[
    "## Tai dysg",
    "Roedd saint Cymru yn athrawon yn ogystal â meudwyaid. Sefydlodd Dyfrig, ŵyr y Brenin Peibio o Ergyng, dai dysg mawr yn Llanfrother ac ym Mochros.[[cite:ps-dyfrig,g82-hereford-ergyng]] Roedd Non, mam Dewi, yn lleian yn y Tŷ Gwyn, ar lethr Carn Llidi, a chredir mai Capel Non uwchben y bae sy’n dwyn ei henw, gyda ffynnon sanctaidd ar y llwybr ato, yw man ei eni.[[cite:g63-lbs-david-birth,g63-cadw-stnon,ps-non]] Ysgrifennwyd Buchedd Dewi tua 1090 gan Rygyfarch, mab yr Esgob Sulien.[[cite:ki-rhyg-dwb,sa-dewi-dwb]]",
    "Yn nyffryn Tanat, rhoddodd Brochwel Ysgithrog o Bowys diroedd ym Mhennant i Felangell, gyda hawl noddfa i bawb a ffoai yno. Ei chreirfa yno yw’r greirfa Romanésg gynharaf sydd wedi goroesi yng ngogledd Ewrop, ac mae hanes Melangell a’i sgwarnog wedi’i gerfio ar y groglen o’r bymthegfed ganrif.[[cite:g29-lewis-pennant,oc-mel-cadw]]",
])

ADD["language"] = dict(en=[
    "## Readers, writers and the law",
    "The fight for Welsh was won first by teaching people to read it. From 1731 Griffith Jones’s circulating schools moved from place to place, about three months at a time, teaching the Welsh Bible, and by his death in 1761 almost 200,000 people had learnt to read in them.[[cite:g61-bbc-gjones,pv-gjones-dwb]] The Welsh held on even beyond the border: Domesday Book shows the Welsh of Ergyng, now in Herefordshire, still paying the old renders of honey once due to Welsh princes.[[cite:g11-lloyd-rhys]]",
    "On 13 February 1962 Saunders Lewis gave the radio lecture Tynged yr Iaith, warning that Welsh would end as a living language about the beginning of the twenty-first century if nothing changed.[[cite:g82-nlw-tynged,g15-cymdeithas-hanes]] It did change. On 7 December 2010 the Assembly passed the Welsh Language Measure unanimously, giving Welsh official status in Wales and laying down that it must not be treated less favourably than English.[[cite:g17-bbc-measure-vote,g17-leg-measure2011,g16-wlc-about]]",
], cy=[
    "## Darllenwyr, ysgrifenwyr a’r gyfraith",
    "Enillwyd y frwydr dros y Gymraeg yn gyntaf trwy ddysgu pobl i’w darllen. O 1731 symudai ysgolion cylchynol Griffith Jones o le i le, tua thri mis ar y tro, gan ddysgu’r Beibl Cymraeg, ac erbyn ei farw yn 1761 roedd bron 200,000 wedi dysgu darllen ynddynt.[[cite:g61-bbc-gjones,pv-gjones-dwb]] Daliodd y Cymry eu tir hyd yn oed dros y ffin: dengys Llyfr Domesday fod Cymry Ergyng, yn Swydd Henffordd heddiw, yn dal i dalu’r hen roddion o fêl a oedd unwaith yn ddyledus i dywysogion Cymru.[[cite:g11-lloyd-rhys]]",
    "Ar 13 Chwefror 1962 traddododd Saunders Lewis y ddarlith radio Tynged yr Iaith, gan rybuddio y byddai’r Gymraeg yn darfod fel iaith fyw tua dechrau’r unfed ganrif ar hugain oni bai fod pethau’n newid.[[cite:g82-nlw-tynged,g15-cymdeithas-hanes]] Fe newidiasant. Ar 7 Rhagfyr 2010 pasiodd y Cynulliad Fesur y Gymraeg yn unfrydol, gan roi statws swyddogol i’r Gymraeg yng Nghymru a gosod na ddylid ei thrin yn llai ffafriol na’r Saesneg.[[cite:g17-bbc-measure-vote,g17-leg-measure2011,g16-wlc-about]]",
])

ADD["castles"] = dict(en=[
    "## Castles of the Welsh",
    "The Welsh princes were castle-builders too. The Lord Rhys rebuilt Cardigan Castle in stone, believed to be the first stone castle built by a Welsh ruler, and Carreg Cennen, high on its crag, was part of the inheritance of the princes of Deheubarth.[[cite:g02-cardigancastle-history,g03-cadw-carregcennen]] Mold and its lands submitted to Owain Gwynedd in 1146.[[cite:g07-dwb-owain]] In Meirionnydd, Llywelyn ap Iorwerth began Castell y Bere in 1221, in the Dysynni valley at the foot of Cader Idris, to guard the southern frontier of Gwynedd.[[cite:g05-cadw-ybere]] And in 1404 Owain Glyndŵr took both Aberystwyth and Harlech.[[cite:gl-owain-dwb]]",
], cy=[
    "## Cestyll y Cymry",
    "Roedd tywysogion Cymru hefyd yn adeiladwyr cestyll. Ailadeiladodd yr Arglwydd Rhys Gastell Aberteifi mewn carreg, y castell carreg cyntaf a godwyd gan reolwr Cymreig yn ôl y gred, ac roedd Carreg Cennen, yn uchel ar ei chlogwyn, yn rhan o etifeddiaeth tywysogion Deheubarth.[[cite:g02-cardigancastle-history,g03-cadw-carregcennen]] Ymostyngodd yr Wyddgrug a’i thiroedd i Owain Gwynedd yn 1146.[[cite:g07-dwb-owain]] Ym Meirionnydd dechreuodd Llywelyn ap Iorwerth Gastell y Bere yn 1221, yn nyffryn Dysynni wrth droed Cadair Idris, i warchod ffin ddeheuol Gwynedd.[[cite:g05-cadw-ybere]] Ac yn 1404 cipiodd Owain Glyndŵr Aberystwyth a Harlech ill dau.[[cite:gl-owain-dwb]]",
])

ADD["roman"] = dict(en=[
    "## What Rome left behind",
    "The kingdoms that rose after Rome kept its memory. Gwent took its name from Venta, the Roman town that became Caerwent, and the forerunner of Powys was probably centred on the Roman city of Viroconium, Wroxeter.[[cite:g82-hereford-ergyng]] The Pillar of Eliseg traced the royal line of Powys back to Vortigern and to the emperor Magnus Maximus, Macsen Wledig.[[cite:lp-eliseg-coflein]] In the north, on the hillfort of Traprain Law, beyond the edge of the Empire, more than 23 kilograms of chopped-up Roman silver were buried in the early fifth century, the biggest hoard of its kind from anywhere in the Roman world.[[cite:fin3-nms-traprain]] And at York, Caer Efrog, Constantine the Great was proclaimed emperor.[[cite:g71-rchme-york]]",
], cy=[
    "## Yr hyn a adawodd Rhufain",
    "Cadwodd y teyrnasoedd a gododd wedi Rhufain ei chof. Cafodd Gwent ei henw o Venta, y dref Rufeinig a ddaeth yn Gaer-went, ac mae’n debyg mai yn ninas Rufeinig Viroconium, Wroxeter, yr oedd canolfan rhagflaenydd Powys.[[cite:g82-hereford-ergyng]] Olrheiniai Piler Eliseg linach frenhinol Powys yn ôl at Wrtheyrn ac at yr ymerawdwr Magnus Maximus, Macsen Wledig.[[cite:lp-eliseg-coflein]] Yn y gogledd, ar fryngaer Traprain Law, y tu hwnt i ffin yr Ymerodraeth, claddwyd dros 23 cilogram o arian Rhufeinig wedi’i dorri ddechrau’r bumed ganrif, y celc mwyaf o’i fath o unrhyw ran o’r byd Rhufeinig.[[cite:fin3-nms-traprain]] Ac yn Efrog, Caer Efrog, cyhoeddwyd Cystennin Fawr yn ymerawdwr.[[cite:g71-rchme-york]]",
])

ADD["mabinogi"] = dict(en=[
    "## The books that kept the stories",
    "The stories were kept in two great books. The White Book of Rhydderch was made about the middle of the fourteenth century for Rhydderch ab Ieuan Llwyd, who lived from about 1325 to before 1399; it holds the earliest complete texts of the Mabinogi and is kept in two parts, Peniarth 4 and Peniarth 5.[[cite:g11-dwb-rhydderch,nlw-white]] The Red Book of Hergest, named from its old home at Hergest, is by far the heaviest of the medieval books in Welsh, and Jesus College, Oxford, has kept it on loan at the Bodleian Library since 1886.[[cite:g71-rhydd-jesus111,g19-evans-redbook,g26-vch-jesus]] One of the stories that travels with the Four Branches is Peredur son of Efrog, and Efrog, in Geoffrey of Monmouth, is the king who built Caer Efrog, York.[[cite:g65-wcd-gwgon]]",
], cy=[
    "## Y llyfrau a gadwodd y storïau",
    "Cadwyd y storïau mewn dau lyfr mawr. Gwnaed Llyfr Gwyn Rhydderch tua chanol y bedwaredd ganrif ar ddeg i Rydderch ab Ieuan Llwyd, a fu fyw o tua 1325 hyd cyn 1399; ynddo mae’r testunau cyflawn cynharaf o’r Mabinogi, ac fe’i cedwir yn ddwy ran, Peniarth 4 a Pheniarth 5.[[cite:g11-dwb-rhydderch,nlw-white]] Llyfr Coch Hergest, a enwyd ar ôl ei hen gartref yn Hergest, yw’r trymaf o bell ffordd o lyfrau canoloesol Cymraeg, ac mae Coleg Iesu, Rhydychen, wedi’i gadw ar fenthyg yn Llyfrgell Bodley er 1886.[[cite:g71-rhydd-jesus111,g19-evans-redbook,g26-vch-jesus]] Un o’r storïau sy’n teithio gyda’r Pedair Cainc yw Peredur fab Efrog, ac Efrog, yn ôl Sieffre o Fynwy, yw’r brenin a adeiladodd Gaer Efrog.[[cite:g65-wcd-gwgon]]",
])

ADD["rebels"] = dict(en=[
    "## Prince, prophecy and Rebecca",
    "Owain Glyndŵr was the heir of two royal houses: of Madog ap Maredudd, the last king of all Powys, through his father, and of the senior line of Deheubarth through his mother Elen. He took the title Prince of Wales and the royal arms of Gwynedd, and held to the ideas of a Welsh parliament and an independent Welsh church.[[cite:gl-owain-dwb]] When he was at Carmarthen in 1403 he sent for Hopcyn ap Tomas, the ‘Maister of Brut’, to tell him what the old prophecies foretold.[[cite:bk-hopcyn-dwb]]",
    "Four centuries later the farmers of the west rose as Merched Beca, Rebecca’s daughters, from the attack on the tollgate at Efailwen on 13 May 1839 until 1844, when the farmers, disguised as women, had made almost 300 attacks. The government inquiry that followed led to a change in the turnpike laws of Wales that lightened the burden of the tollgates.[[cite:g03-pcw-rebecca,g03-bangor-rebecca]]",
], cy=[
    "## Tywysog, darogan a Becca",
    "Roedd Owain Glyndŵr yn etifedd dau dŷ brenhinol: Madog ap Maredudd, brenin olaf Powys gyfan, trwy ei dad, a llinach hynaf Deheubarth trwy ei fam Elen. Cymerodd y teitl Tywysog Cymru ac arfau brenhinol Gwynedd, a glynodd wrth y syniadau o senedd Gymreig ac eglwys Gymreig annibynnol.[[cite:gl-owain-dwb]] Pan oedd yng Nghaerfyrddin yn 1403 anfonodd am Hopcyn ap Tomas, ‘Maister of Brut’, i ddweud wrtho beth a ddaroganai’r hen ddaroganau.[[cite:bk-hopcyn-dwb]]",
    "Bedair canrif yn ddiweddarach cododd ffermwyr y gorllewin fel Merched Beca, o’r ymosodiad ar y tollborth yn Efail-wen ar 13 Mai 1839 hyd 1844, pan oedd y ffermwyr, wedi’u gwisgo fel merched, wedi gwneud bron 300 o ymosodiadau. Arweiniodd ymchwiliad y llywodraeth a ddilynodd at newid yng nghyfreithiau tyrpeg Cymru a ysgafnhaodd faich y tollbyrth.[[cite:g03-pcw-rebecca,g03-bangor-rebecca]]",
])

ADD["poets"] = dict(en=[
    "## The poets and their books",
    "Eight of Taliesin’s songs to Urien of Rheged survive, calling him ruler of Rheged, of Llwyfenydd and of Catraeth.[[cite:g65-wcd-urien]] They were kept in Wales in the Book of Taliesin, and Aneirin’s Gododdin in the Book of Aneirin, written about 1265.[[cite:nlw-taliesin,g05-gtj-aneirin]] The poets kept writing their own books too: Lewys Glyn Cothi, whose poems run from 1447 to about 1486, left about 230, much of it in his own hand, and Jasper Tudor was his hero; some manuscripts say he was thrown out of Chester for prophesying that Henry Tudor would take the throne.[[cite:pg-lewys-dwb,g82-chester-lewys]]",
], cy=[
    "## Y beirdd a’u llyfrau",
    "Erys wyth o ganeuon Taliesin i Urien Rheged, sy’n ei alw’n ben Rheged, Llwyfenydd a Chatraeth.[[cite:g65-wcd-urien]] Fe’u cadwyd yng Nghymru yn Llyfr Taliesin, a Gododdin Aneirin yn Llyfr Aneirin, a ysgrifennwyd tua 1265.[[cite:nlw-taliesin,g05-gtj-aneirin]] Daliodd y beirdd i ysgrifennu eu llyfrau eu hunain hefyd: gadawodd Lewys Glyn Cothi, y mae ei gerddi’n rhedeg o 1447 hyd tua 1486, tua 230 ohonynt, llawer yn ei law ei hun, a Siasbar Tudur oedd ei arwr; dywed rhai llawysgrifau iddo gael ei daflu o Gaer am broffwydo y byddai Harri Tudur yn cipio’r goron.[[cite:pg-lewys-dwb,g82-chester-lewys]]",
])

ADD["world"] = dict(en=[
    "## Little Wales beyond Wales",
    "In 1681 Welsh Quakers met William Penn in London and obtained some 40,000 acres in Pennsylvania, a barony where they hoped to govern themselves and keep their language and customs, and the names Merion, Radnor and Haverford still mark the land.[[cite:g82-phmc-welsh]] In 1865 Michael D. Jones’s dream of a Welsh colony came true when the Mimosa landed about 150 settlers at New Bay, Porth Madryn, on 28 July. A great irrigation system made the lower Chubut valley one of the most fertile farming lands in Argentina, Trelew is named after Lewis Jones, and perhaps as many as 5,000 people in Chubut still speak Welsh.[[cite:g33-bbc-patagonia,g33-dp-lewisjones,g33-bbc-mag-wladfa]]",
], cy=[
    "## Cymru fach y tu hwnt i Gymru",
    "Yn 1681 cyfarfu Crynwyr Cymreig â William Penn yn Llundain a chael tua 40,000 erw ym Mhennsylvania, barwniaeth lle gobeithient eu llywodraethu eu hunain a chadw eu hiaith a’u harferion, ac mae’r enwau Merion, Radnor a Haverford yn dal i nodi’r tir.[[cite:g82-phmc-welsh]] Yn 1865 daeth breuddwyd Michael D. Jones am wladfa Gymreig yn wir pan laniodd y Mimosa tua 150 o ymsefydlwyr ym Mhorth Madryn ar 28 Gorffennaf. Gwnaeth cyfundrefn ddyfrhau fawr ddyffryn isaf y Chubut yn un o diroedd ffermio ffrwythlonaf yr Ariannin, enwyd Trelew ar ôl Lewis Jones, ac efallai fod cymaint â 5,000 o bobl yn Chubut yn dal i siarad Cymraeg.[[cite:g33-bbc-patagonia,g33-dp-lewisjones,g33-bbc-mag-wladfa]]",
])

ADD["first-peoples"] = dict(en=[
    "## The oldest Welsh",
    "From 1978 to 1995 the National Museum dug Pontnewydd Cave in the Elwy valley and found 19 teeth, the oldest human remains known from Wales, about 230,000 years old, from at least five people, from young children to adults.[[cite:pont-museum]] On the Great Orme, Bronze Age miners dug for copper from about 1800 BC, leaving at least 5 miles of tunnels, the largest Bronze Age copper mine known.[[cite:orme-guinness]]",
], cy=[
    "## Y Cymry hynaf",
    "O 1978 hyd 1995 cloddiodd yr Amgueddfa Genedlaethol Ogof Bontnewydd yn nyffryn Elwy a chael 19 dant, yr olion dynol hynaf y gwyddys amdanynt o Gymru, tua 230,000 o flynyddoedd oed, o o leiaf bump o bobl, o blant ifanc i oedolion.[[cite:pont-museum]] Ar y Gogarth bu mwynwyr yr Oes Efydd yn cloddio am gopr o tua 1800 CC, gan adael o leiaf 5 milltir o dwneli, y gloddfa gopr fwyaf o’r Oes Efydd y gwyddys amdani.[[cite:orme-guinness]]",
])

ADD["firsts"] = dict(en=[
    "## A habit of going first",
    "Robert Recorde of Tenby brought in the sign = in his algebra book of 1557, ‘because no two things can be more equal’.[[cite:dwb-recorde]] On 21 February 1804 Richard Trevithick’s engine, built at Penydarren, hauled 10 tons of iron and 70 men the 9¾ miles to Abercynon.[[cite:graces-penydarren]] In 1861 Pryce Jones of Newtown used the new national post to become a world pioneer of mail order.[[cite:pryce-storipowys]] On 13 May 1897 Marconi sent the first wireless message over open sea, from Lavernock Point: ‘Are you ready?’[[cite:marconi-veterans]] And in 2015 Wales passed a law in the interests of future generations, the first law of its kind in the world.[[cite:tb-fg-commissioner]]",
], cy=[
    "## Arfer o fynd yn gyntaf",
    "Cyflwynodd Robert Recorde o Ddinbych-y-pysgod yr arwydd = yn ei lyfr algebra yn 1557, ‘am na all dau beth fod yn fwy cyfartal’.[[cite:dwb-recorde]] Ar 21 Chwefror 1804 tynnodd injan Richard Trevithick, a adeiladwyd ym Mhenydarren, 10 tunnell o haearn a 70 o ddynion y 9¾ milltir i Abercynon.[[cite:graces-penydarren]] Yn 1861 defnyddiodd Pryce Jones o’r Drenewydd y post cenedlaethol newydd i ddod yn arloeswr byd ym maes archebu drwy’r post.[[cite:pryce-storipowys]] Ar 13 Mai 1897 anfonodd Marconi y neges ddiwifr gyntaf dros fôr agored, o Drwyn Larnog: ‘Are you ready?’[[cite:marconi-veterans]] Ac yn 2015 pasiodd Cymru ddeddf er lles cenedlaethau’r dyfodol, y ddeddf gyntaf o’i bath yn y byd.[[cite:tb-fg-commissioner]]",
])

ADD["tudors"] = dict(en=[
    "## From Penmynydd to the throne",
    "Owen Tudor was born about 1400, son of Maredudd of the family of Penmynydd on Ynys Môn, of the line of Ednyfed Fychan. The evidence points to his secret marriage to Queen Catherine of Valois in 1429, and their sons were Edmund, father of Henry VII, and Jasper.[[cite:pg-otudur-dwb,g20-cadw-plaspenmynydd]] The poet Lewys Glyn Cothi took Jasper as his hero, and some manuscripts say he was thrown out of Chester for prophesying that Henry Tudor would take the throne.[[cite:pg-lewys-dwb,g82-chester-lewys]] In 1571 Elizabeth I founded Jesus College, Oxford, at the asking of Hugh Price of Brecon, a college that has always been almost entirely Welsh.[[cite:g02-dwb-hughprice,g26-vch-jesus]]",
], cy=[
    "## O Benmynydd i’r orsedd",
    "Ganed Owain Tudur tua 1400, mab Maredudd o deulu Penmynydd ym Môn, o linach Ednyfed Fychan. Mae’r dystiolaeth yn awgrymu iddo briodi’r Frenhines Catrin o Valois yn ddirgel yn 1429, a’u meibion oedd Edmwnd, tad Harri VII, a Siasbar.[[cite:pg-otudur-dwb,g20-cadw-plaspenmynydd]] Siasbar oedd arwr y bardd Lewys Glyn Cothi, a dywed rhai llawysgrifau iddo gael ei daflu o Gaer am broffwydo y byddai Harri Tudur yn cipio’r goron.[[cite:pg-lewys-dwb,g82-chester-lewys]] Yn 1571 sefydlodd Elisabeth I Goleg Iesu, Rhydychen, ar gais Hugh Price o Aberhonddu, coleg a fu erioed bron yn gyfan gwbl Gymreig.[[cite:g02-dwb-hughprice,g26-vch-jesus]]",
])

ADD["sport"] = dict(en=[
    "## Clubs, caps and the yellow jersey",
    "On 12 March 1881 eleven clubs met at the Castle Hotel in Neath and formed the Welsh Rugby Union.[[cite:g21-wru-about,g08-castlehotel-wru]] Gareth Bale, born in 1989, won 111 caps and scored 41 goals, and led Wales to the semi-finals of Euro 2016 and to the 2022 World Cup, their first since 1958.[[cite:g39-rte-bale,g68-bbc-gbal-home,g18-bbc-wal-bel]] In 2018 Geraint Thomas, who began cycling at ten with the Maindy Flyers, became the first Welshman to win the Tour de France, and 8,000 people lined Cardiff’s streets to greet him at the Castle.[[cite:g39-bbc-gt-home,g18-cw-gt21]]",
], cy=[
    "## Clybiau, capiau a’r crys melyn",
    "Ar 12 Mawrth 1881 cyfarfu un clwb ar ddeg yng Ngwesty’r Castell yng Nghastell-nedd a ffurfio Undeb Rygbi Cymru.[[cite:g21-wru-about,g08-castlehotel-wru]] Enillodd Gareth Bale, a anwyd yn 1989, 111 o gapiau a sgorio 41 o goliau, ac arweiniodd Gymru i rownd gynderfynol Euro 2016 ac i Gwpan y Byd 2022, y cyntaf ers 1958.[[cite:g39-rte-bale,g68-bbc-gbal-home,g18-bbc-wal-bel]] Yn 2018 Geraint Thomas, a ddechreuodd seiclo yn ddeg oed gyda’r Maindy Flyers, oedd y Cymro cyntaf i ennill y Tour de France, a daeth 8,000 o bobl i strydoedd Caerdydd i’w groesawu wrth y Castell.[[cite:g39-bbc-gt-home,g18-cw-gt21]]",
])

ADD["women"] = dict(en=[
    "## Captain Cranogwen",
    "Sarah Jane Rees, Cranogwen, was born at Llangrannog on 9 January 1839, the daughter of a sea captain, and sailed with her father as a girl. She studied navigation in London and won her master’s certificate, which allowed her to command a ship in any part of the world, and back at Llangrannog she taught navigation in her own school. At the Aberystwyth eisteddfod of 1865 she beat Islwyn and Ceiriog for a major prize; she edited Y Frythones from 1878, and in 1901 founded a women’s temperance union that had 140 branches by her death. Her statue at Llangrannog, unveiled in 2023, is only the third in Wales of a real woman.[[cite:pi-cran-dwb,g82-bbc-cran2018,g06-bbc-cran2023]]",
], cy=[
    "## Capten Cranogwen",
    "Ganed Sarah Jane Rees, Cranogwen, yn Llangrannog ar 9 Ionawr 1839, merch i gapten llong, a hwyliodd gyda’i thad yn ferch. Astudiodd fordwyo yn Llundain ac ennill ei thystysgrif meistr, a’i caniatâi i reoli llong mewn unrhyw ran o’r byd, ac yn ôl yn Llangrannog dysgodd fordwyo yn ei hysgol ei hun. Yn eisteddfod Aberystwyth 1865 curodd Islwyn a Cheiriog am brif wobr; golygodd Y Frythones o 1878, ac yn 1901 sefydlodd undeb dirwest i ferched a oedd â 140 o ganghennau erbyn ei marw. Ei cherflun yn Llangrannog, a ddadorchuddiwyd yn 2023, yw’r trydydd yn unig yng Nghymru o fenyw go iawn.[[cite:pi-cran-dwb,g82-bbc-cran2018,g06-bbc-cran2023]]",
])

ADD["sea"] = dict(en=[
    "## A path round a whole country",
    "In May 2012 the Wales Coast Path was opened: 870 miles from Chepstow to the border near Chester, the world’s first coastal path to cover an entire country. With Offa’s Dyke Path it makes a walk of 1,030 miles around almost the whole of Wales, and that same year Lonely Planet put the coast of Wales first among its top ten regions of the world to visit.[[cite:g17-bbc-coast-2012,g29-walesonline-lonelyplanet]] Along it, Cranogwen of Llangrannog, who held a master’s certificate to command a ship anywhere in the world, taught navigation in her own school there.[[cite:g82-bbc-cran2018,pi-cran-dwb]]",
], cy=[
    "## Llwybr o gwmpas gwlad gyfan",
    "Ym mis Mai 2012 agorwyd Llwybr Arfordir Cymru: 870 milltir o Gas-gwent hyd y ffin ger Caer, y llwybr arfordir cyntaf yn y byd i gwmpasu gwlad gyfan. Gyda Llwybr Clawdd Offa mae’n gwneud taith gerdded o 1,030 milltir o gwmpas bron y cyfan o Gymru, a’r un flwyddyn rhoddodd Lonely Planet arfordir Cymru yn gyntaf ymhlith ei deg rhanbarth gorau yn y byd i ymweld â nhw.[[cite:g17-bbc-coast-2012,g29-walesonline-lonelyplanet]] Ar ei hyd, bu Cranogwen o Langrannog, a ddaliai dystysgrif meistr i reoli llong yn unrhyw le yn y byd, yn dysgu mordwyo yn ei hysgol ei hun yno.[[cite:g82-bbc-cran2018,pi-cran-dwb]]",
])

ADD["song"] = dict(en=[
    "## From Cardigan to Capel Tabor",
    "At Christmas 1176 the Lord Rhys held a festival of poetry and song at Cardigan, announced a year before, with two chairs as prizes, one for poetry and one for music: the first recorded eisteddfod.[[cite:g07-bbc-1176,g02-brut-cardigan]] Seven centuries later, in January 1856, Evan James of Pontypridd wrote the words of Hen Wlad Fy Nhadau and his son James James the tune. It was first sung in the vestry of Capel Tabor, Maesteg, by Elizabeth John, and grew popular first in the district and then across Wales.[[cite:g08-bbc-anthem,pi-ejames-dwb]] The revival of 1904–05, with Evan Roberts, a young former collier, as its leading figure, brought by some estimates 150,000 people in Wales to Christ, and spread to other parts of Britain and to the mission fields across the world.[[cite:g33-dwb-evanroberts,g33-chi-evan]]",
], cy=[
    "## O Aberteifi i Gapel Tabor",
    "Adeg Nadolig 1176 cynhaliodd yr Arglwydd Rhys ŵyl barddoniaeth a cherdd yn Aberteifi, a gyhoeddwyd flwyddyn ymlaen llaw, gyda dwy gadair yn wobrau, un i farddoniaeth ac un i gerddoriaeth: yr eisteddfod gyntaf a gofnodwyd.[[cite:g07-bbc-1176,g02-brut-cardigan]] Saith canrif yn ddiweddarach, ym mis Ionawr 1856, ysgrifennodd Evan James o Bontypridd eiriau Hen Wlad Fy Nhadau a’i fab James James yr alaw. Fe’i canwyd gyntaf yn festri Capel Tabor, Maesteg, gan Elizabeth John, a daeth yn boblogaidd yn y fro yn gyntaf ac yna ledled Cymru.[[cite:g08-bbc-anthem,pi-ejames-dwb]] Dan Evan Roberts, cyn-löwr ifanc, yn brif ffigur iddo, daeth diwygiad 1904–05, yn ôl rhai amcangyfrifon, â 150,000 o bobl yng Nghymru at Grist, a lledaenodd i rannau eraill o Brydain ac i’r meysydd cenhadol ar draws y byd.[[cite:g33-dwb-evanroberts,g33-chi-evan]]",
])

ADD["coal"] = dict(en=[
    "## The coalfield at its height",
    "In 1898 the South Wales Miners’ Federation was formed, and in 1900 Merthyr Tydfil sent Keir Hardie to Parliament, the first Labour member from Wales. Output rose from 40 million tons in 1899 to 55 million in 1908, and in 1913 the coalfield reached its peak: 56 million tons, dug by 232,800 men.[[cite:ic-agor-time]] Long before, on 21 February 1804, Trevithick’s engine had carried iron from Penydarren to Abercynon, the first steam locomotive to run on rails.[[cite:guinness-loco]]",
], cy=[
    "## Y maes glo ar ei anterth",
    "Yn 1898 ffurfiwyd Ffederasiwn Glowyr De Cymru, ac yn 1900 anfonodd Merthyr Tudful Keir Hardie i’r Senedd, yr aelod Llafur cyntaf o Gymru. Cododd y cynnyrch o 40 miliwn tunnell yn 1899 i 55 miliwn yn 1908, ac yn 1913 cyrhaeddodd y maes glo ei anterth: 56 miliwn tunnell, wedi’u cloddio gan 232,800 o ddynion.[[cite:ic-agor-time]] Ymhell cyn hynny, ar 21 Chwefror 1804, roedd injan Trevithick wedi cario haearn o Benydarren i Abercynon, yr injan stêm gyntaf i redeg ar gledrau.[[cite:guinness-loco]]",
])

# More for the trail pages still under a three-minute read (Ifan, 18 November 2026: "all pages are meant to be at least
# a 3 minute read"): src/trail_more_3min.py holds ADD[trail id] = dict(en, cy) plus CITES, added after the above.
CITES = {}
try:
    import trail_more_3min as _m
    for _k, _v in _m.ADD.items():
        _o = ADD.get(_k, dict(en=[], cy=[]))
        ADD[_k] = dict(en=list(_o["en"]) + list(_v["en"]), cy=list(_o["cy"]) + list(_v["cy"]))
    CITES.update(_m.CITES)
except ModuleNotFoundError as _err:
    if _err.name != "trail_more_3min":
        raise

# Five-minute top-ups (Ifan, 23 November 2026), src/five_*.py, added after the text above
import five as _five  # noqa: E402
_five.merge(ADD, "trail")
