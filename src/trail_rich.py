"""Fuller trail pages (/en/trails/<id>): one or two headed sections after each trail's opening, telling the thread that
joins its stops, each with sources (most of them already used on the pages the trail visits). ADD[<trail id>] =
dict(en=[...], cy=[...]) in the rich-line format ("## heading", paragraphs with [[cite:key]]). The opening and these
sections are what the trail's Listen box reads; the list of stops is not read. EDITORIAL.md applies."""

ADD = {}

ADD["kings"] = dict(en=[
    "## A family of kingdoms",
    "The oldest record of the name Gwynedd is the Cantiorix stone at Penmachno, carved in the fifth century. From the House of Aberffraw, founded when Merfyn Frych married Nest ferch Cadell, came Rhodri Mawr, the first ruler since Cunedda to hold most of Wales, and through him Hywel Dda, the lawgiver.[[cite:rm-gwynedd-wiki]] Hywel made Deheubarth about 920 from Seisyllwg and Dyfed, ruling from Dinefwr above the Tywi.[[cite:rm-deheubarth-wiki]] In Powys, King Cyngen raised the Pillar of Eliseg in the ninth century to honour his great-grandfather, who joined together the inheritance of Powys.[[cite:rm-eliseg-wiki]]",
    "Two centuries later the Lord Rhys built the first recorded stone castle raised by a Welsh ruler, at Cardigan, and held the first recorded eisteddfod there at Christmas 1176.[[cite:rm-rhys-wiki]] And on 29 September 1267, by the Treaty of Montgomery, Llywelyn ap Gruffudd was recognised as Prince of Wales.[[cite:rm-gwynedd-wiki]]",
], cy=[
    "## Teulu o deyrnasoedd",
    "Y cofnod hynaf o’r enw Gwynedd yw carreg Cantiorix ym Mhenmachno, a gerfiwyd yn y bumed ganrif. O Dŷ Aberffraw, a sefydlwyd pan briododd Merfyn Frych Nest ferch Cadell, y daeth Rhodri Mawr, y rheolwr cyntaf ers Cunedda i ddal y rhan fwyaf o Gymru, a thrwyddo ef Hywel Dda, y deddfwr.[[cite:rm-gwynedd-wiki]] Lluniodd Hywel Ddeheubarth tua 920 o Seisyllwg a Dyfed, gan reoli o Ddinefwr uwchben y Tywi.[[cite:rm-deheubarth-wiki]] Ym Mhowys, cododd y Brenin Cyngen Biler Eliseg yn y nawfed ganrif i anrhydeddu ei hen daid, a unodd etifeddiaeth Powys.[[cite:rm-eliseg-wiki]]",
    "Ddwy ganrif yn ddiweddarach adeiladodd yr Arglwydd Rhys y castell carreg cyntaf y gwyddys amdano a godwyd gan reolwr Cymreig, yn Aberteifi, a chynhaliodd yno’r eisteddfod gyntaf a gofnodwyd adeg Nadolig 1176.[[cite:rm-rhys-wiki]] Ac ar 29 Medi 1267, trwy Gytundeb Trefaldwyn, cydnabuwyd Llywelyn ap Gruffudd yn Dywysog Cymru.[[cite:rm-gwynedd-wiki]]",
])

ADD["arthur"] = dict(en=[
    "## The twelve battles",
    "The Historia Brittonum calls Arthur the dux bellorum, the leader in battle of the Britons, and names his twelve battles: at the mouth of the Glein; four on the Dubglas in Linnuis; on the Bassas; in the forest of Celidon; at the fort of Guinnion; at the City of the Legion; on the Tribruit; on Mount Agned; and at Mount Badon, where 960 men fell in one charge.[[cite:bk-hb-wiki]] The same book lists the wonders of Britain, among them the print of the paw of Cabal, Arthur’s hound.[[cite:bk-hb-wiki]]",
    "Welsh tradition holds that Arthur was Athrwys ap Meurig, king of Gwent and Glywysing, whose mother Onbrawst was a daughter of the royal house of Ergyng.[[cite:rm-ergyng-wiki]]",
], cy=[
    "## Y deuddeg brwydr",
    "Mae’r Historia Brittonum yn galw Arthur yn dux bellorum, arweinydd y Brythoniaid mewn brwydr, ac yn enwi ei ddeuddeg brwydr: yn aber y Glein; pedair ar y Dubglas yn Linnuis; ar y Bassas; yng nghoed Celidon; yng nghaer Guinnion; yn Ninas y Lleng; ar y Tribruit; ar Fynydd Agned; ac ar Fynydd Baddon, lle cwympodd 960 o wŷr mewn un rhuthr.[[cite:bk-hb-wiki]] Mae’r un llyfr yn rhestru rhyfeddodau Prydain, yn eu plith ôl pawen Cabal, ci Arthur.[[cite:bk-hb-wiki]]",
    "Yn ôl traddodiad Cymru, Arthur oedd Athrwys ap Meurig, brenin Gwent a Glywysing, a’i fam Onbrawst yn ferch i dŷ brenhinol Ergyng.[[cite:rm-ergyng-wiki]]",
])

ADD["saints"] = dict(en=[
    "## Houses of learning",
    "The saints of Wales were teachers as well as hermits. Dyfrig, grandson of King Peibio of Ergyng, founded great houses of learning at Llanfrother and at Moccas.[[cite:rm-ergyng-wiki]] Non, the mother of Dewi, was a nun at Tŷ Gwyn near Whitesands Bay, and Capel Non, with her holy well beside it, still marks the place of his birth.[[cite:ps-non-wiki]] Dewi’s Life was written about 1095 by Rhygyfarch, son of Bishop Sulien.[[cite:ps-non-wiki,bk-rhygyfarch-wiki]]",
    "In the Tanat valley, Melangell founded a sanctuary at Pennant. Her shrine there is the oldest surviving Romanesque shrine in northern Europe, and the rood screen of the late fifteenth century has the earliest picture of Melangell and her hare.[[cite:sa-melangell-wiki]]",
], cy=[
    "## Tai dysg",
    "Roedd saint Cymru yn athrawon yn ogystal â meudwyaid. Sefydlodd Dyfrig, ŵyr y Brenin Peibio o Ergyng, dai dysg mawr yn Llanfrother ac ym Mochros.[[cite:rm-ergyng-wiki]] Roedd Non, mam Dewi, yn lleian yn y Tŷ Gwyn ger Porth Mawr, ac mae Capel Non, a’i ffynnon sanctaidd wrth ei ochr, yn dal i nodi man ei eni.[[cite:ps-non-wiki]] Ysgrifennwyd Buchedd Dewi tua 1095 gan Rygyfarch, mab yr Esgob Sulien.[[cite:ps-non-wiki,bk-rhygyfarch-wiki]]",
    "Yn nyffryn Tanat, sefydlodd Melangell noddfa ym Mhennant. Ei chreirfa yno yw’r greirfa Romanésg hynaf sydd wedi goroesi yng ngogledd Ewrop, ac ar y groglen o ddiwedd y bymthegfed ganrif mae’r llun cynharaf o Felangell a’i sgwarnog.[[cite:sa-melangell-wiki]]",
])

ADD["language"] = dict(en=[
    "## Readers, writers and the law",
    "The fight for Welsh was won first by teaching people to read it. From 1731 Griffith Jones’s circulating schools moved from place to place, about three months at a time, teaching in Welsh, ‘the language of the people’, and by his death in 1761 over 200,000 people had learnt to read in them.[[cite:rv-gjones-wiki]] Welsh held on even beyond the border: in Ergyng, now in Herefordshire, it was still commonly spoken in the first half of the nineteenth century.[[cite:rm-ergyng-wiki]]",
    "On 13 February 1962 Saunders Lewis gave the radio lecture Tynged yr Iaith, warning that Welsh would end as a living language about the beginning of the twenty-first century if nothing changed.[[cite:mb-tynged-wiki]] It did change. On 7 December 2010 the Assembly passed the Welsh Language Measure unanimously, giving Welsh official status in Wales and laying down that it must not be treated less favourably than English.[[cite:ta-measure-wiki]]",
], cy=[
    "## Darllenwyr, ysgrifenwyr a’r gyfraith",
    "Enillwyd y frwydr dros y Gymraeg yn gyntaf trwy ddysgu pobl i’w darllen. O 1731 symudai ysgolion cylchynol Griffith Jones o le i le, tua thri mis ar y tro, gan ddysgu yn Gymraeg, ‘iaith y bobl’, ac erbyn ei farw yn 1761 roedd dros 200,000 wedi dysgu darllen ynddynt.[[cite:rv-gjones-wiki]] Daliodd y Gymraeg ei thir hyd yn oed dros y ffin: yn Ergyng, yn Swydd Henffordd heddiw, roedd yn dal i’w siarad yn gyffredin yn hanner cyntaf y bedwaredd ganrif ar bymtheg.[[cite:rm-ergyng-wiki]]",
    "Ar 13 Chwefror 1962 traddododd Saunders Lewis y ddarlith radio Tynged yr Iaith, gan rybuddio y byddai’r Gymraeg yn darfod fel iaith fyw tua dechrau’r unfed ganrif ar hugain oni bai fod pethau’n newid.[[cite:mb-tynged-wiki]] Fe newidiasant. Ar 7 Rhagfyr 2010 pasiodd y Cynulliad Fesur y Gymraeg yn unfrydol, gan roi statws swyddogol i’r Gymraeg yng Nghymru a gosod na ddylid ei thrin yn llai ffafriol na’r Saesneg.[[cite:ta-measure-wiki]]",
])

ADD["castles"] = dict(en=[
    "## Castles of the Welsh",
    "The Welsh princes were castle-builders too. The Lord Rhys built Cardigan Castle, the earliest recorded stone castle raised by a Welsh ruler, and Carreg Cennen high on its crag.[[cite:rm-rhys-wiki]] Owain Gwynedd took the castle at Mold in 1146.[[cite:rm-gwynedd-wiki]] In Meirionnydd the commote of Ystumanner was ruled from Castell y Bere at Llanfihangel-y-Pennant.[[cite:rm-meirionnydd-wiki]] And in 1404 Owain Glyndŵr took both Aberystwyth and Harlech.[[cite:gl-owain-dwb]]",
], cy=[
    "## Cestyll y Cymry",
    "Roedd tywysogion Cymru hefyd yn adeiladwyr cestyll. Adeiladodd yr Arglwydd Rhys Gastell Aberteifi, y castell carreg cynharaf y gwyddys amdano a godwyd gan reolwr Cymreig, a Charreg Cennen yn uchel ar ei chlogwyn.[[cite:rm-rhys-wiki]] Cipiodd Owain Gwynedd y castell yn yr Wyddgrug yn 1146.[[cite:rm-gwynedd-wiki]] Ym Meirionnydd rheolid cwmwd Ystumanner o Gastell y Bere yn Llanfihangel-y-Pennant.[[cite:rm-meirionnydd-wiki]] Ac yn 1404 cipiodd Owain Glyndŵr Aberystwyth a Harlech ill dau.[[cite:gl-owain-dwb]]",
])

ADD["roman"] = dict(en=[
    "## What Rome left behind",
    "The kingdoms that rose after Rome kept its memory. Gwent took its name from Venta Silurum, the Roman town of the Silures that became Caerwent.[[cite:rm-gwent-wiki]] In Powys the Roman town of Viroconium, Wroxeter, lived on well into the sixth century,[[cite:rm-powys-wiki]] and the Pillar of Eliseg traced the royal line of Powys back to Sevira, daughter of Macsen Wledig.[[cite:rm-eliseg-wiki]] In the north, at Traprain Law, the home of the Gododdin, Alexander Curle found in 1919 more than 24 kilograms of cut Roman silver.[[cite:rm-traprain-wiki]] And at York, Caer Efrog, the troops proclaimed Constantine the Great emperor.[[cite:rm-ebrauc-wiki]]",
], cy=[
    "## Yr hyn a adawodd Rhufain",
    "Cadwodd y teyrnasoedd a gododd wedi Rhufain ei chof. Cafodd Gwent ei henw o Venta Silurum, tref Rufeinig y Silwriaid a ddaeth yn Gaer-went.[[cite:rm-gwent-wiki]] Ym Mhowys parhaodd tref Rufeinig Viroconium, Wroxeter, ymhell i’r chweched ganrif,[[cite:rm-powys-wiki]] ac olrheiniai Piler Eliseg linach frenhinol Powys yn ôl at Sevira, merch Macsen Wledig.[[cite:rm-eliseg-wiki]] Yn y gogledd, ar Traprain Law, cartref y Gododdin, cafodd Alexander Curle yn 1919 dros 24 cilogram o arian Rhufeinig wedi’i dorri.[[cite:rm-traprain-wiki]] Ac yn Efrog, Caer Efrog, cyhoeddodd y milwyr Gystennin Fawr yn ymerawdwr.[[cite:rm-ebrauc-wiki]]",
])

ADD["mabinogi"] = dict(en=[
    "## The books that kept the tales",
    "The tales were kept in two great books. The White Book of Rhydderch, named for its white binding, was divided in two in the Middle Ages: Peniarth 4 holds the tales now called the Mabinogion. Rhydderch ab Ieuan Llwyd, its owner, lived about 1325 to 1400.[[cite:bk-white-wiki]] The Red Book of Hergest, named from its leather binding and from Hergest Court, is by far the heaviest of the medieval books in Welsh, and it is kept today by Jesus College, Oxford, on deposit at the Bodleian Library.[[cite:bk-red-wiki]] One of the tales that travels with the Four Branches is Peredur son of Efrog, whose father’s name is an old form of York.[[cite:rm-ebrauc-wiki]]",
], cy=[
    "## Y llyfrau a gadwodd y storïau",
    "Cadwyd y storïau mewn dau lyfr mawr. Rhannwyd Llyfr Gwyn Rhydderch, a enwyd am ei rwymiad gwyn, yn ddau yn yr Oesoedd Canol: mae Peniarth 4 yn dal y storïau a elwir heddiw’n Fabinogion. Bu Rhydderch ab Ieuan Llwyd, ei berchennog, fyw tua 1325 hyd 1400.[[cite:bk-white-wiki]] Llyfr Coch Hergest, a enwyd am ei rwymiad lledr ac am Lys Hergest, yw’r trymaf o bell ffordd o lyfrau canoloesol Cymraeg, ac fe’i cedwir heddiw gan Goleg Iesu, Rhydychen, ar adnau yn Llyfrgell Bodley.[[cite:bk-red-wiki]] Un o’r storïau sy’n teithio gyda’r Pedair Cainc yw Peredur fab Efrog, ac enw ei dad yn hen ffurf ar Efrog.[[cite:rm-ebrauc-wiki]]",
])

ADD["rebels"] = dict(en=[
    "## Prince, prophecy and Rebecca",
    "Owain Glyndŵr was the heir of two royal houses: of Madog ap Maredudd, the last king of all Powys, through his father, and of the senior line of Deheubarth through his mother Elen. He took the title Prince of Wales and the royal arms of Gwynedd, and held to the ideas of a Welsh parliament and an independent Welsh church.[[cite:gl-owain-dwb]] When he was at Carmarthen in 1403 he sent for Hopcyn ap Tomas, the ‘Maister of Brut’, to tell him what the old prophecies foretold.[[cite:bk-hopcyn-dwb]]",
    "Four centuries later the farmers of the west rose as Merched Beca, Rebecca’s daughters, between 1839 and 1843, taking their name from Genesis 24:60. Their protest led to the South Wales Turnpike Trusts Act of 1844, which joined the trusts together and halved the toll on lime.[[cite:in-rebecca-wiki]]",
], cy=[
    "## Tywysog, darogan a Becca",
    "Roedd Owain Glyndŵr yn etifedd dau dŷ brenhinol: Madog ap Maredudd, brenin olaf Powys gyfan, trwy ei dad, a llinach hynaf Deheubarth trwy ei fam Elen. Cymerodd y teitl Tywysog Cymru ac arfau brenhinol Gwynedd, a glynodd wrth y syniadau o senedd Gymreig ac eglwys Gymreig annibynnol.[[cite:gl-owain-dwb]] Pan oedd yng Nghaerfyrddin yn 1403 anfonodd am Hopcyn ap Tomas, ‘Maister of Brut’, i ddweud wrtho beth a ddaroganai’r hen ddaroganau.[[cite:bk-hopcyn-dwb]]",
    "Bedair canrif yn ddiweddarach cododd ffermwyr y gorllewin fel Merched Beca, rhwng 1839 a 1843, gan gymryd eu henw o Genesis 24:60. Arweiniodd eu protest at Ddeddf Ymddiriedolaethau Tyrpeg De Cymru 1844, a unodd yr ymddiriedolaethau a haneru’r doll ar galch.[[cite:in-rebecca-wiki]]",
])

ADD["poets"] = dict(en=[
    "## The poets and their books",
    "Eight of Taliesin’s songs to Urien of Rheged survive, calling him ruler of Rheged, of Llwyfenydd and of Catraeth.[[cite:rm-rheged-wiki]] They were kept in Wales in the Book of Taliesin, and Aneirin’s Gododdin in the Book of Aneirin, written about 1265, which also holds Peis Dinogat, a lullaby.[[cite:bk-taliesin-wiki,bk-aneirin-wiki]] The poets kept writing their own books too: Lewys Glyn Cothi, born about 1420, left about 230 poems, and sang to Jasper Tudor and to Henry VII after his crowning.[[cite:bk-lewys-wiki]]",
], cy=[
    "## Y beirdd a’u llyfrau",
    "Erys wyth o ganeuon Taliesin i Urien Rheged, sy’n ei alw’n ben Rheged, Llwyfenydd a Chatraeth.[[cite:rm-rheged-wiki]] Fe’u cadwyd yng Nghymru yn Llyfr Taliesin, a Gododdin Aneirin yn Llyfr Aneirin, a ysgrifennwyd tua 1265, sydd hefyd yn dal Peis Dinogat, hwiangerdd.[[cite:bk-taliesin-wiki,bk-aneirin-wiki]] Daliodd y beirdd i ysgrifennu eu llyfrau eu hunain hefyd: gadawodd Lewys Glyn Cothi, a anwyd tua 1420, tua 230 o gerddi, a chanodd i Siasbar Tudur ac i Harri VII wedi ei goroni.[[cite:bk-lewys-wiki]]",
])

ADD["world"] = dict(en=[
    "## Little Wales beyond Wales",
    "About 1681 Welsh Quakers met William Penn to secure some 40,000 acres in Pennsylvania, where they could run their affairs in Welsh, and the names Merion, Radnor, Haverford, Gwynedd, Narberth and Bala Cynwyd still mark the land.[[cite:tu-tract-wiki]] In 1865 Michael D. Jones’s dream of a ‘little Wales beyond Wales’ came true when the Mimosa reached Patagonia on 28 July with 153 settlers. Aaron Jenkins, from an idea of his wife Rachel, led the watering of the lower Chubut valley, the first such system in Argentina, and Trelew is named after Lewis Jones. In 2019 a record 1,411 people there took Welsh classes.[[cite:ib-wladfa-wiki]]",
], cy=[
    "## Cymru fach y tu hwnt i Gymru",
    "Tua 1681 cyfarfu Crynwyr Cymreig â William Penn i sicrhau tua 40,000 erw ym Mhennsylvania, lle gallent drin eu materion yn Gymraeg, ac mae’r enwau Merion, Radnor, Haverford, Gwynedd, Narberth a Bala Cynwyd yn dal i nodi’r tir.[[cite:tu-tract-wiki]] Yn 1865 daeth breuddwyd Michael D. Jones am ‘Gymru fach y tu hwnt i Gymru’ yn wir pan gyrhaeddodd y Mimosa Batagonia ar 28 Gorffennaf gyda 153 o ymsefydlwyr. Arweiniodd Aaron Jenkins, o syniad ei wraig Rachel, ddyfrhau dyffryn isaf y Chubut, y gyfundrefn gyntaf o’i bath yn yr Ariannin, ac enwyd Trelew ar ôl Lewis Jones. Yn 2019 cymerodd y nifer uchaf erioed, 1,411, wersi Cymraeg yno.[[cite:ib-wladfa-wiki]]",
])

ADD["first-peoples"] = dict(en=[
    "## The oldest Welsh",
    "From 1978 to 1995 the National Museum dug Pontnewydd Cave in the Elwy valley and found 19 teeth, the oldest human remains known from Wales, about 230,000 years old, from at least five people, from young children to adults.[[cite:pont-museum]] On the Great Orme, Bronze Age miners dug for copper from about 1800 BC, leaving at least 8 kilometres of tunnels, the largest Bronze Age copper mine known.[[cite:orme-guinness]]",
], cy=[
    "## Y Cymry hynaf",
    "O 1978 hyd 1995 cloddiodd yr Amgueddfa Genedlaethol Ogof Bontnewydd yn nyffryn Elwy a chael 19 dant, yr olion dynol hynaf y gwyddys amdanynt o Gymru, tua 230,000 o flynyddoedd oed, o o leiaf bump o bobl, o blant ifanc i oedolion.[[cite:pont-museum]] Ar y Gogarth bu mwynwyr yr Oes Efydd yn cloddio am gopr o tua 1800 CC, gan adael o leiaf 8 cilometr o dwneli, y gloddfa gopr fwyaf o’r Oes Efydd y gwyddys amdani.[[cite:orme-guinness]]",
])

ADD["firsts"] = dict(en=[
    "## A habit of going first",
    "Robert Recorde of Tenby brought in the sign = in his algebra book of 1557, ‘because no two things can be more equal’.[[cite:dwb-recorde]] On 21 February 1804 Richard Trevithick’s engine, built at Penydarren, hauled 10 tons of iron and 70 men the 9¾ miles to Abercynon.[[cite:graces-penydarren]] In 1861 Pryce Jones of Newtown used the new national post to begin the first mail order business.[[cite:pryce-storipowys]] On 13 May 1897 Marconi sent the first wireless message over open sea, from Lavernock Point: ‘Are you ready?’[[cite:marconi-veterans]] And in 2015 Wales became the first country in the world to pass a law in the interests of future generations.[[cite:tb-fg-commissioner]]",
], cy=[
    "## Arfer o fynd yn gyntaf",
    "Cyflwynodd Robert Recorde o Ddinbych-y-pysgod yr arwydd = yn ei lyfr algebra yn 1557, ‘am na all dau beth fod yn fwy cyfartal’.[[cite:dwb-recorde]] Ar 21 Chwefror 1804 tynnodd injan Richard Trevithick, a adeiladwyd ym Mhenydarren, 10 tunnell o haearn a 70 o ddynion y 9¾ milltir i Abercynon.[[cite:graces-penydarren]] Yn 1861 defnyddiodd Pryce Jones o’r Drenewydd y post cenedlaethol newydd i ddechrau’r busnes archebu drwy’r post cyntaf.[[cite:pryce-storipowys]] Ar 13 Mai 1897 anfonodd Marconi y neges ddiwifr gyntaf dros fôr agored, o Drwyn Larnog: ‘Are you ready?’[[cite:marconi-veterans]] Ac yn 2015 Cymru oedd y wlad gyntaf yn y byd i basio deddf er lles cenedlaethau’r dyfodol.[[cite:tb-fg-commissioner]]",
])

ADD["tudors"] = dict(en=[
    "## From Penmynydd to the throne",
    "Owen Tudor was born about 1400 on Ynys Môn, of the family of Penmynydd, who traced their line to Ednyfed Fychan. About 1428 he married Queen Catherine of Valois, and their sons were Edmund, father of Henry VII, and Jasper.[[cite:gl-tudor-wiki]] The poet Lewys Glyn Cothi sang to both Jasper and Henry, and one of his last poems was to Henry VII after his crowning.[[cite:bk-lewys-wiki]] In 1571 Elizabeth I founded Jesus College, Oxford, at the asking of Hugh Price of Brecon, for ‘certain scholars of Wales’.[[cite:bk-jesus-wiki]]",
], cy=[
    "## O Benmynydd i’r orsedd",
    "Ganed Owain Tudur tua 1400 ym Môn, o deulu Penmynydd, a olrheiniai eu llinach i Ednyfed Fychan. Tua 1428 priododd y Frenhines Catrin o Valois, a’u meibion oedd Edmwnd, tad Harri VII, a Siasbar.[[cite:gl-tudor-wiki]] Canodd y bardd Lewys Glyn Cothi i Siasbar ac i Harri, ac roedd un o’i gerddi olaf i Harri VII wedi ei goroni.[[cite:bk-lewys-wiki]] Yn 1571 sefydlodd Elisabeth I Goleg Iesu, Rhydychen, ar gais Hugh Price o Aberhonddu, i ‘rai o ysgolheigion Cymru’.[[cite:bk-jesus-wiki]]",
])

ADD["sport"] = dict(en=[
    "## Clubs, caps and the yellow jersey",
    "On 12 March 1881 eleven clubs met at the Castle Hotel in Neath to form a union for Wales; called the Welsh Football Union at first, it took the name Welsh Rugby Union in 1934, and today it has 320 member clubs.[[cite:ib-wru-wiki]] Gareth Bale, born in Cardiff in 1989, won 111 caps and scored 41 goals, and led Wales to the semi-finals of Euro 2016 and to the 2022 World Cup, their first since 1958.[[cite:otd-bale]] In 2018 Geraint Thomas, who began cycling at ten with the Maindy Flyers, became the first Welshman to win the Tour de France, and 8,000 people greeted him at Cardiff Castle.[[cite:tb-gt-wiki]]",
], cy=[
    "## Clybiau, capiau a’r crys melyn",
    "Ar 12 Mawrth 1881 cyfarfu un clwb ar ddeg yng Ngwesty’r Castell yng Nghastell-nedd i ffurfio undeb i Gymru; Undeb Pêl-droed Cymru oedd ei enw ar y dechrau, cymerodd yr enw Undeb Rygbi Cymru yn 1934, a heddiw mae ganddo 320 o glybiau.[[cite:ib-wru-wiki]] Enillodd Gareth Bale, a anwyd yng Nghaerdydd yn 1989, 111 o gapiau a sgorio 41 o goliau, ac arweiniodd Gymru i rownd gynderfynol Euro 2016 ac i Gwpan y Byd 2022, y cyntaf ers 1958.[[cite:otd-bale]] Yn 2018 Geraint Thomas, a ddechreuodd seiclo yn ddeg oed gyda’r Maindy Flyers, oedd y Cymro cyntaf i ennill y Tour de France, a chroesawyd ef gan 8,000 o bobl yng Nghastell Caerdydd.[[cite:tb-gt-wiki]]",
])

ADD["women"] = dict(en=[
    "## Captain Cranogwen",
    "Sarah Jane Rees, Cranogwen, was born at Llangrannog on 9 January 1839, the daughter of a sea captain, and sailed with her father as a girl. She studied navigation in London and won her master’s certificate, which allowed her to command a ship in any part of the world, and in 1859 opened her own school at Llangrannog, teaching navigation. At the Aberystwyth eisteddfod of 1865 she beat Islwyn and Ceiriog for a major prize; she edited Y Frythones from 1878 to 1889, and in 1901 founded a women’s temperance union that had 140 branches by her death. Her statue was unveiled at Llangrannog on 10 June 2023.[[cite:ib-cranogwen-wiki]]",
], cy=[
    "## Capten Cranogwen",
    "Ganed Sarah Jane Rees, Cranogwen, yn Llangrannog ar 9 Ionawr 1839, merch i gapten llong, a hwyliodd gyda’i thad yn ferch. Astudiodd fordwyo yn Llundain ac ennill ei thystysgrif meistr, a’i caniatâi i reoli llong mewn unrhyw ran o’r byd, ac yn 1859 agorodd ei hysgol ei hun yn Llangrannog, yn dysgu mordwyo. Yn eisteddfod Aberystwyth 1865 curodd Islwyn a Cheiriog am brif wobr; golygodd Y Frythones o 1878 hyd 1889, ac yn 1901 sefydlodd undeb dirwest i ferched a oedd â 140 o ganghennau erbyn ei marw. Dadorchuddiwyd ei cherflun yn Llangrannog ar 10 Mehefin 2023.[[cite:ib-cranogwen-wiki]]",
])

ADD["sea"] = dict(en=[
    "## A path round a whole country",
    "On 5 May 2012 the Wales Coast Path was opened: 870 miles from Chepstow to the border near Chester, the world’s first coastal path to cover an entire country. With Offa’s Dyke Path it makes a walk of 1,030 miles around almost the whole of Wales, and that same year Lonely Planet put the coast of Wales first among its top ten regions of the world to visit.[[cite:tb-coast-wiki]] Along it, Cranogwen of Llangrannog, who held a master’s certificate to command a ship anywhere in the world, opened her own school there in 1859, teaching navigation.[[cite:ib-cranogwen-wiki]]",
], cy=[
    "## Llwybr o gwmpas gwlad gyfan",
    "Ar 5 Mai 2012 agorwyd Llwybr Arfordir Cymru: 870 milltir o Gas-gwent hyd y ffin ger Caer, y llwybr arfordir cyntaf yn y byd i gwmpasu gwlad gyfan. Gyda Llwybr Clawdd Offa mae’n gwneud taith gerdded o 1,030 milltir o gwmpas bron y cyfan o Gymru, a’r un flwyddyn rhoddodd Lonely Planet arfordir Cymru yn gyntaf ymhlith ei deg rhanbarth gorau yn y byd i ymweld â nhw.[[cite:tb-coast-wiki]] Ar ei hyd, bu Cranogwen o Langrannog, a ddaliai dystysgrif meistr i reoli llong yn unrhyw le yn y byd, yn agor ei hysgol ei hun yno yn 1859, yn dysgu mordwyo.[[cite:ib-cranogwen-wiki]]",
])

ADD["song"] = dict(en=[
    "## From Cardigan to Capel Tabor",
    "At Christmas 1176 the Lord Rhys held a festival of poetry and song at Cardigan, announced a year before, with two chairs as prizes, one for poetry and one for music: the first recorded eisteddfod.[[cite:rm-rhys-wiki]] Seven centuries later, in January 1856, Evan James of Pontypridd wrote the words of Hen Wlad Fy Nhadau and his son James James the tune. It was first sung in the vestry of Capel Tabor, Maesteg, by Elizabeth John, and slowed from a dance to an anthem as great crowds took it up.[[cite:pi-anthem-wiki]] The revival of 1904–05, led by Evan Roberts, a young former collier, counted 100,000 converts in Wales and spread to Europe, North America, India, Africa and Latin America.[[cite:ic-revival-wiki]]",
], cy=[
    "## O Aberteifi i Gapel Tabor",
    "Adeg Nadolig 1176 cynhaliodd yr Arglwydd Rhys ŵyl barddoniaeth a cherdd yn Aberteifi, a gyhoeddwyd flwyddyn ymlaen llaw, gyda dwy gadair yn wobrau, un i farddoniaeth ac un i gerddoriaeth: yr eisteddfod gyntaf a gofnodwyd.[[cite:rm-rhys-wiki]] Saith canrif yn ddiweddarach, ym mis Ionawr 1856, ysgrifennodd Evan James o Bontypridd eiriau Hen Wlad Fy Nhadau a’i fab James James yr alaw. Fe’i canwyd gyntaf yn festri Capel Tabor, Maesteg, gan Elizabeth John, ac arafwyd hi o ddawns i anthem wrth i dyrfaoedd mawr ei chanu.[[cite:pi-anthem-wiki]] Cyfrifodd diwygiad 1904–05, dan arweiniad Evan Roberts, cyn-löwr ifanc, 100,000 o droëdigion yng Nghymru a lledaenodd i Ewrop, Gogledd America, India, Affrica ac America Ladin.[[cite:ic-revival-wiki]]",
])

ADD["coal"] = dict(en=[
    "## The coalfield at its height",
    "In 1898 the South Wales Miners’ Federation was formed, and in 1900 Merthyr Tydfil sent Keir Hardie to Parliament, the first Labour member from Wales. Output rose from 40 million tons in 1899 to 55 million in 1908, and in 1913 the coalfield reached its peak: 56 million tons, dug by 232,800 men.[[cite:ic-agor-time]] Long before, on 21 February 1804, Trevithick’s engine had carried iron from Penydarren to Abercynon, the first steam locomotive to run on rails.[[cite:guinness-loco]]",
], cy=[
    "## Y maes glo ar ei anterth",
    "Yn 1898 ffurfiwyd Ffederasiwn Glowyr De Cymru, ac yn 1900 anfonodd Merthyr Tudful Keir Hardie i’r Senedd, yr aelod Llafur cyntaf o Gymru. Cododd y cynnyrch o 40 miliwn tunnell yn 1899 i 55 miliwn yn 1908, ac yn 1913 cyrhaeddodd y maes glo ei anterth: 56 miliwn tunnell, wedi’u cloddio gan 232,800 o ddynion.[[cite:ic-agor-time]] Ymhell cyn hynny, ar 21 Chwefror 1804, roedd injan Trevithick wedi cario haearn o Benydarren i Abercynon, yr injan stêm gyntaf i redeg ar gledrau.[[cite:guinness-loco]]",
])
