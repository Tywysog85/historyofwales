"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g23: src/town_rich_north.py (Môn, Gwynedd and Conwy town pages)."""
CITES = {}
LEWIS_BY = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
            "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")

CITES["g23-lewis-amlwch"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Amlwch, in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("Amlwch, once a hamlet of fishermen, grew into a populous town from the copper of Parys Mountain; the ancient miners heated the rock and poured water on it to split it; on 2 March 1768 the great body of ore was found only seven feet down, and the day was for many years kept as a festival by the miners; towards the close of the 18th century Parys produced more than all the other copper mines in the kingdom together; an Act of 1793 improved the port, with a pier of 1814 and a breakwater of 1822; breweries and other works grew up; the church of St Elaeth was built in 1800 at the cost of the Earl of Uxbridge, the Rev. Edward Hughes and Mr Williams; the parish had 6,217 people.",
          "Tyfodd Amlwch, a fu’n bentrefan pysgotwyr, yn dref boblog o gopr Mynydd Parys; byddai’r hen fwynwyr yn poethi’r graig a thywallt dŵr arni i’w hollti; ar 2 Mawrth 1768 cafwyd y corff mawr o fwyn ddim ond saith troedfedd dan yr wyneb, a chadwyd y dydd am flynyddoedd yn ŵyl gan y mwynwyr; tua diwedd y 18fed ganrif cynhyrchai Parys fwy na holl fwyngloddiau copr eraill y deyrnas gyda’i gilydd; gwellwyd y porthladd dan Ddeddf 1793, gyda phier yn 1814 a morglawdd yn 1822; tyfodd bragdai a gweithfeydd eraill; codwyd eglwys Sant Elaeth yn 1800 ar draul Iarll Uxbridge, y Parch. Edward Hughes a Mr Williams; roedd 6,217 o bobl yn y plwyf."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp25-52", lang="en")

CITES["g23-trinity-southstack"] = dict(short=("Trinity House", "Trinity House"), t="South Stack Lighthouse",
    by=("Trinity House, the lighthouse authority, on its own lighthouse", "Trinity House, awdurdod y goleudai, am ei goleudy ei hun"),
    note=("South Stack Rock is cut off from Holy Island by 30 metres of turbulent sea; a lighthouse was first proposed in 1665, but the first light shone on 9 February 1809; it was designed by Daniel Alexander; the station was electrified in 1938 and automated in 1984.",
          "Mae 30 metr o fôr cythryblus yn gwahanu craig Ynys Lawd oddi wrth Ynys Gybi; cynigiwyd goleudy gyntaf yn 1665, ond ni ddisgleiriodd y golau cyntaf tan 9 Chwefror 1809; Daniel Alexander a’i cynlluniodd; trydanwyd yr orsaf yn 1938 a’i hawtomeiddio yn 1984."),
    url="https://www.trinityhouse.co.uk/lighthouses-and-lightvessels/south-stack-lighthouse", lang="en")

CITES["g23-cadw-more-beaumaris"] = dict(short=("Cadw", "Cadw"), t="More about Beaumaris Castle",
    by=("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru"),
    note=("In the early 13th century Llanfaes grew up under the patronage of Llywelyn the Great, near his llys, and by the 1280s it was a busy port trading with other towns in Britain and on the Continent; it lay a mile from the site Edward I chose for Beaumaris, and from 1295 his troops demolished it; many of its people were resettled at Newborough; Beaumaris had its first royal charter in 1296, had 132 burgages by 1305, the biggest borough in north Wales, and remained the most important town on Anglesey for most of its history.",
          "Yn gynnar yn y 13eg ganrif tyfodd Llan-faes dan nawdd Llywelyn Fawr, ger ei lys, ac erbyn yr 1280au roedd yn borthladd prysur yn masnachu â threfi eraill ym Mhrydain ac ar y Cyfandir; safai filltir o’r safle a ddewisodd Edward I i Fiwmares, ac o 1295 dymchwelodd ei filwyr hi; ailgartrefwyd llawer o’i phobl yn Niwbwrch; cafodd Biwmares ei siarter frenhinol gyntaf yn 1296, roedd ganddi 132 o fwrdeisiaethau erbyn 1305, y fwrdeistref fwyaf yng ngogledd Cymru, a hi fu tref bwysicaf Môn am y rhan fwyaf o’i hanes."),
    url="https://cadw.gov.wales/more-about-beaumaris-castle", lang="en")

CITES["g23-coflein-trwyndu"] = dict(short=("Coflein", "Coflein"), t="Trwyn Du Cairn near Aberffraw, Overlying a Mesolithic Site (NPRN 302323)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
    note=("A well-kept kerbed cairn, probably of the Bronze Age, almost buried by blown sand, dug in 1956 and 1974; it lay over a layer with many worked flint microliths, dated by burnt hazelnut shells to the seventh millennium BC, in the Mesolithic.",
          "Carnedd gylchfaen dda, o’r Oes Efydd mae’n debyg, wedi’i chladdu bron yn llwyr gan dywod, a gloddiwyd yn 1956 ac 1974; gorweddai ar haen yn llawn o ficrolithau callestr, a ddyddiwyd gan blisg cnau cyll llosg i’r seithfed mileniwm cyn Crist, yn Oes Ganol y Cerrig."),
    url="https://coflein.gov.uk/en/site/302323/", lang="en")

CITES["g23-coflein-dindryfol"] = dict(short=("Coflein", "Coflein"), t="Din Dryfol Chambered Tomb, Aberffraw (NPRN 93831)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
    note=("The ruined Neolithic chambered tomb of Din Dryfol, on a ledge of the steep hill of Din Dryfol, once with four chambers and about 14.6 m long; digs in 1969–70 and 1980 found traces of the cairn, cremated bone and Neolithic pottery.",
          "Beddrod siambr Neolithig adfeiliedig Din Dryfol, ar silff ar fryn serth Din Dryfol, a fu unwaith â phedair siambr ac yn tua 14.6 m o hyd; cafodd cloddiadau yn 1969–70 ac 1980 olion y garnedd, esgyrn wedi’u hamlosgi a chrochenwaith Neolithig."),
    url="https://coflein.gov.uk/en/site/93831/", lang="en")

CITES["g23-coflein-porthaethwy-ferry"] = dict(short=("Coflein", "Coflein"), t="Porthaethwy Ferry Crossing (Main Crossing), Menai Straits (NPRN 240476)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
    note=("The Porthaethwy ferry is first named in 1193, in a poem by Prydydd y Moch praising Llywelyn ap Iorwerth, where an armed force crosses at ‘Porth Aethwy’ swimming its horses; in 1294 a Crown survey valued its revenue at £2 13s 4d; the main crossing ran from a pier near Ynys y Moch, where the suspension bridge’s main pier now stands, to the rocks below Bodlondeb on the mainland.",
          "Enwir fferi Porthaethwy gyntaf yn 1193, mewn cerdd gan Brydydd y Moch i Lywelyn ap Iorwerth, lle mae llu arfog yn croesi ym ‘Mhorth Aethwy’ gan nofio’u meirch; yn 1294 prisiwyd ei hincwm gan arolwg y Goron yn £2 13s 4c; rhedai’r brif groesfan o bier ger Ynys y Moch, lle saif prif biler y bont grog heddiw, i’r creigiau islaw Bodlondeb ar y tir mawr."),
    url="https://coflein.gov.uk/en/site/240476", lang="en")

CITES["g23-cadw-menaibridge"] = dict(short=("Cadw, listed building 4049", "Cadw, adeilad rhestredig 4049"), t="Menai Suspension Bridge (listed building 4049, grade I)",
    by=("Cadw, the Welsh Government’s historic environment service: full report for listed buildings", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: adroddiad llawn adeiladau rhestredig"),
    note=("Built 1818 to 1826 by Thomas Telford, completing the London to Holyhead road; the steep banks allowed a high bridge to meet the Admiralty’s needs; opened 30 January 1826, 100 ft high, with a single suspended span of 579 ft, 130 ft longer than any bridge built before; towers of coursed Penmon masonry; reconstructed 1938–40.",
          "Codwyd 1818 hyd 1826 gan Thomas Telford, gan gwblhau’r ffordd o Lundain i Gaergybi; caniataodd y glannau serth bont uchel i fodloni gofynion y Morlys; agorwyd 30 Ionawr 1826, 100 troedfedd o uchder, ag un rhychwant crog o 579 troedfedd, 130 troedfedd yn hwy nag unrhyw bont flaenorol; tyrau o waith maen Penmon; ailadeiladwyd 1938–40."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4049", lang="en")

CITES["g23-bangor-madog"] = dict(short=("Bangor University", "Prifysgol Bangor"), t="The RV Prince Madog",
    by=("Bangor University, School of Ocean Sciences, on its own ship", "Prifysgol Bangor, Ysgol Gwyddorau Eigion, am ei llong ei hun"),
    note=("The Prince Madog, a research ship built for Bangor University and in service since July 2001, carries up to ten scientists and twenty students; it is berthed at Menai Bridge pier outside the School of Ocean Sciences.",
          "Mae’r Prince Madog, llong ymchwil a godwyd i Brifysgol Bangor ac mewn gwasanaeth ers Gorffennaf 2001, yn cario hyd at ddeg gwyddonydd ac ugain myfyriwr; mae’n angori wrth bier Porthaethwy y tu allan i’r Ysgol Gwyddorau Eigion."),
    url="https://www.bangor.ac.uk/oceansciences/about/facilities/madog/index.php.en", lang="en")

CITES["g23-gwynedd-lgmuseum"] = dict(short=("Cyngor Gwynedd", "Cyngor Gwynedd"), t="The Lloyd George Museum",
    by=("Cyngor Gwynedd, which runs the museum", "Cyngor Gwynedd, sy’n rhedeg yr amgueddfa"),
    note=("The museum at Llanystumdwy and Highgate, his childhood home, tell the life and times of the Prime Minister from 1863 to 1945; on show are the caskets and scrolls of his freedoms, among them a silver model of Cricieth Castle given by the town, medals, paintings, documents such as the Versailles Treaty, and ‘Lloyd George’s crown’, the first old age pension paid in Wales; visitors see the garden where he grew vegetables as a boy and Uncle Lloyd’s shoemaking workshop.",
          "Mae’r amgueddfa yn Llanystumdwy a Highgate, cartref ei blentyndod, yn adrodd bywyd ac oes y Prif Weinidog o 1863 hyd 1945; i’w gweld mae cistiau a sgroliau ei ryddfreiniau, yn eu plith fodel arian o Gastell Cricieth a roddwyd gan y dref, medalau, lluniau, dogfennau megis Cytundeb Versailles, a ‘choron Lloyd George’, y pensiwn henoed cyntaf a dalwyd yng Nghymru; gwêl ymwelwyr yr ardd lle tyfai lysiau’n blentyn a gweithdy crydd Yncl Lloyd."),
    url="https://www.gwynedd.llyw.cymru/en-gb/libraries-archives-and-culture/museums-and-the-arts/the-lloyd-george-museum", lang="en")

CITES["g23-coflein-bangor"] = dict(short=("Coflein", "Coflein"), t="Bangor (NPRN 33003)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
    note=("Bangor grew round the oldest cathedral foundation in Britain, founded about 525 on the site of a clas and dedicated to St Deiniol; the name comes from the wattle fence, the ‘bangor’, round Deiniol’s settlement; a cathedral city since the 12th century, it grew into an industrial town with the Bethesda slate quarries and Telford’s Menai bridge; the Normal College opened in 1862, the University College in 1884 and St Mary’s College in 1893, making it the centre of higher education for north Wales; the pier, 1,550 ft long and opened in 1896, is the longest surviving in Wales.",
          "Tyfodd Bangor o amgylch sefydliad eglwys gadeiriol hynaf Prydain, a sefydlwyd tua 525 ar safle clas a’i chysegru i Sant Deiniol; daw’r enw o’r ffens o wiail plethedig, y ‘bangor’, o amgylch anheddiad Deiniol; yn ddinas eglwys gadeiriol ers y 12fed ganrif, tyfodd yn dref ddiwydiannol gyda chwareli llechi Bethesda a phont Telford dros y Fenai; agorodd y Coleg Normal yn 1862, Coleg y Brifysgol yn 1884 a Choleg y Santes Fair yn 1893, gan ei gwneud yn ganolfan addysg uwch y gogledd; y pier, 1,550 troedfedd o hyd ac a agorwyd yn 1896, yw’r hiraf sydd wedi goroesi yng Nghymru."),
    url="https://coflein.gov.uk/en/site/33003/", lang="en")

CITES["g23-cadw-bangorcath"] = dict(short=("Cadw, listed building 4027", "Cadw, adeilad rhestredig 4027"), t="Cathedral church of St Deiniol, Bangor (listed building 4027, grade I)",
    by=("Cadw, the Welsh Government’s historic environment service: full report for listed buildings", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: adroddiad llawn adeiladau rhestredig"),
    note=("Grade I; the oldest cathedral foundation in Britain, founded about 525 on the site of a clas and dedicated to St Deiniol about 546; the present building goes back to the early 12th century, when the church had an eastern apse; Bishop Skevington built the nave and west tower in 1532; Gilbert Scott restored it from 1868 to 1880; a tomb recess in the south transept is traditionally held to contain the body of Owain Gwynedd; the Mostyn Christ hangs in the nave.",
          "Gradd I; sefydliad eglwys gadeiriol hynaf Prydain, a sefydlwyd tua 525 ar safle clas a’i chysegru i Sant Deiniol tua 546; mae’r adeilad presennol yn mynd yn ôl i ddechrau’r 12fed ganrif, pan oedd gan yr eglwys apse ddwyreiniol; cododd yr Esgob Skevington gorff yr eglwys a’r tŵr gorllewinol yn 1532; adferwyd hi gan Gilbert Scott o 1868 hyd 1880; yn ôl traddodiad mae corff Owain Gwynedd mewn cilfach fedd yn y transept deheuol; mae Crist Mostyn yn crogi yng nghorff yr eglwys."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4027", lang="en")

CITES["g23-gerald-gwynedd"] = dict(short=("Gerald of Wales, 1188", "Gerallt Gymro, 1188"), t="The Itinerary through Wales, book II, chapters VI and VIII (Everyman edition)",
    by=("Giraldus Cambrensis, translated by Sir Richard Colt Hoare, Everyman’s Library, Internet Archive", "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare, Everyman’s Library, Internet Archive"),
    note=("Gerald’s own account of Lent 1188: the party crossed the Traeth Mawr and Traeth Bychan and slept at Nefyn on the eve of Palm Sunday, where the archdeacon found the writings of Myrddin; beyond Llŷn lies the island of Enlli, Bardsey, of very devout monks, where very many bodies of saints are said to be buried, Deiniol bishop of Bangor among them; they passed through Caernarfon, ‘the castle of Arvon’, Arfon being the province opposite Môn; at Bangor, the see of north Wales, the archbishop said mass before the high altar; returning from Môn they were shown the tombs of Owain Gwynedd and his brother Cadwaladr, buried in a double vault before the high altar.",
          "Hanes Gerallt ei hun am y Grawys 1188: croesodd y fintai’r Traeth Mawr a’r Traeth Bychan a chysgu yn Nefyn noswyl Sul y Blodau, lle cafodd yr archddiacon ysgrifeniadau Myrddin; y tu hwnt i Lŷn mae ynys Enlli, o fynachod duwiol iawn, lle dywedir bod cyrff llawer iawn o saint wedi’u claddu, Deiniol esgob Bangor yn eu plith; aethant drwy Gaernarfon, ‘castell Arfon’, ac Arfon yn dalaith gyferbyn â Môn; ym Mangor, esgobaeth y gogledd, canodd yr archesgob offeren o flaen yr allor fawr; wrth ddychwelyd o Fôn dangoswyd iddynt feddau Owain Gwynedd a’i frawd Cadwaladr, a gladdwyd mewn cromgell ddwbl o flaen yr allor fawr."),
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt", lang="en")

CITES["g23-mj-deiniol"] = dict(short=("The Life of St Deiniol", "Buchedd Deiniol"), t="The Life of St. Deiniol (Peniarth MS 225, 1602): The Legend in Nine Lessons of S. Daniel, Bishop of Bangor",
    by=("Translated text on the Celtic Literature Collective (maryjones.us)", "Testun wedi’i gyfieithu ar y Celtic Literature Collective (maryjones.us)"),
    note=("The nine lessons for St Daniel (Deiniol), bishop of Bangor: when the see of Bangor fell vacant the electors were told from heaven to choose the hermit Daniel, and when he came to the city all its bells rang without the hand of man; he was consecrated bishop and enthroned to the great joy of the people.",
          "Y naw llith i Sant Daniel (Deiniol), esgob Bangor: pan aeth esgobaeth Bangor yn wag dywedwyd wrth yr etholwyr o’r nef am ddewis y meudwy Daniel, a phan ddaeth i’r ddinas canodd ei holl glychau heb law dyn; fe’i cysegrwyd yn esgob a’i orseddu er llawenydd mawr i’r bobl."),
    url="https://www.maryjones.us/ctexts/deiniol.html", lang="en")

CITES["g23-cadw-cymer"] = dict(short=("Cadw, listed building 4738", "Cadw, adeilad rhestredig 4738"), t="Cymer Abbey, Llanelltyd (listed building 4738; scheduled monument ME 001)",
    by=("Cadw, the Welsh Government’s historic environment service: full report for listed buildings", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: adroddiad llawn adeiladau rhestredig"),
    note=("A Cistercian abbey dedicated to the Virgin Mary, founded in 1198 and first settled by a party of monks from Cwm-hir; Llywelyn the Great granted its charter in 1209 to the first abbot, Esau, and Edward I and Edward II later confirmed it; a west tower was added in the mid 14th century; the last abbot, Lewis Thomas, became suffragan bishop of Shrewsbury in 1537.",
          "Abaty Sistersaidd wedi’i gysegru i’r Forwyn Fair, a sefydlwyd yn 1198 gan fintai o fynaich o Gwm-hir; rhoddodd Llywelyn Fawr ei siarter yn 1209 i’r abad cyntaf, Esau, a chadarnhaodd Edward I ac Edward II hi wedyn; ychwanegwyd tŵr gorllewinol yng nghanol y 14eg ganrif; daeth yr abad olaf, Lewis Thomas, yn esgob cynorthwyol Amwythig yn 1537."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4738", lang="en")

CITES["g23-mw-cymer"] = dict(short=("Monastic Wales: Cymer", "Monastic Wales: Cymer"), t="Site details: Cymer (Abbey), also known as Cymmer and Mynachlog Faner",
    by=("Monastic Wales, a database of the religious houses of medieval Wales (Bangor, Cardiff, Aberystwyth and Swansea universities)", "Monastic Wales, cronfa ddata tai crefydd Cymru’r Oesoedd Canol (prifysgolion Bangor, Caerdydd, Aberystwyth ac Abertawe)"),
    note=("Cistercian Cymer, ‘the meeting of the waters’, was founded about 1198 under the patronage of Gruffudd ap Cynan, prince of north Wales, and his brother Maredudd ap Cynan, lord of Meirionnydd, and was affiliated to Cwm-hir; in 1209 Llywelyn the Great confirmed all its grants and privileges and took the monks under his protection; Llywelyn ap Gruffudd lent the abbot £12 in 1274 and made his headquarters at the abbey in 1275 and 1279; a 13th-century silver-gilt chalice and paten of the abbey were found in 1890.",
          "Sefydlwyd Cymer Sistersaidd, ‘cyfarfod y dyfroedd’, tua 1198 dan nawdd Gruffudd ap Cynan, tywysog y gogledd, a’i frawd Maredudd ap Cynan, arglwydd Meirionnydd, ac roedd yn ferch-abaty i Gwm-hir; yn 1209 cadarnhaodd Llywelyn Fawr ei holl roddion a’i breintiau a chymryd y mynaich dan ei nawdd; rhoddodd Llywelyn ap Gruffudd fenthyg £12 i’r abad yn 1274 a gwnaeth ei bencadlys yn yr abaty yn 1275 ac 1279; cafwyd caregl a phaten arian goreuraid o’r 13eg ganrif yn eiddo i’r abaty yn 1890."),
    url="https://www.monasticwales.org/site/27", lang="en")

CITES["g23-coflein-pwllheli"] = dict(short=("Coflein", "Coflein"), t="Pwllheli (NPRN 702)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein, February 2011", "Comisiwn Brenhinol Henebion Cymru, Coflein, Chwefror 2011"),
    note=("Pwllheli is the main market town of Llŷn, and its name means ‘saltwater basin’; Edward gave it its charter as a borough in 1355, and a market is still held each Wednesday in the town centre; it grew with shipbuilding and fishing, and in the 1890s Solomon Andrews, a Cardiff businessman, built the promenade, the roads and houses of the West End and a tramway to Llanbedrog, whose trams ran until a storm badly damaged the track in 1927.",
          "Pwllheli yw prif dref farchnad Llŷn, ac ystyr ei henw yw ‘pwll dŵr hallt’; rhoddodd Edward ei siarter fel bwrdeistref iddi yn 1355, ac mae marchnad yn dal i gael ei chynnal bob dydd Mercher yng nghanol y dref; tyfodd gydag adeiladu llongau a physgota, ac yn yr 1890au cododd Solomon Andrews, gŵr busnes o Gaerdydd, y promenâd, ffyrdd a thai’r West End a thramffordd i Lanbedrog, a redodd nes i storm ddifrodi’r cledrau’n ddrwg yn 1927."),
    url="https://coflein.gov.uk/en/site/702/", lang="en")

CITES["g23-coflein-ffrly"] = dict(short=("Coflein", "Coflein"), t="Festiniog Railway (NPRN 34660)",
    by=("Hannah Genders Boyd, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein, March 2022", "Hannah Genders Boyd, Comisiwn Brenhinol Henebion Cymru, Coflein, Mawrth 2022"),
    note=("A 2-foot gauge railway, the oldest independent railway company in the world, authorised by Act of Parliament in 1832 and built as a gravity and horse-drawn line to carry slate from the quarries round Blaenau Ffestiniog to the harbour at Porthmadog; adapted for steam and passengers in the 1860s and 1870s; its trials of 1870 helped spread low-cost narrow-gauge railways across the world; closed to all traffic in 1946, it was reopened in stages by enthusiasts from the early 1950s, reaching Blaenau again in 1982; it runs between Blaenau Ffestiniog Central and Porthmadog Harbour, and is part of the Slate Landscape of Northwest Wales World Heritage Site.",
          "Rheilffordd 2 droedfedd o led, y cwmni rheilffordd annibynnol hynaf yn y byd, a awdurdodwyd gan Ddeddf Seneddol yn 1832 a’i hadeiladu i redeg drwy ddisgyrchiant a cheffylau i gario llechi o’r chwareli o amgylch Blaenau Ffestiniog i’r harbwr ym Mhorthmadog; fe’i haddaswyd ar gyfer stêm a theithwyr yn yr 1860au a’r 1870au; helpodd ei threialon yn 1870 i ledu rheilffyrdd cul rhad ar draws y byd; caeodd i bob traffig yn 1946, a’i hailagor fesul cam gan selogion o ddechrau’r 1950au, gan gyrraedd Blaenau eto yn 1982; mae’n rhedeg rhwng Blaenau Ffestiniog Canolog a Harbwr Porthmadog, ac mae’n rhan o Safle Treftadaeth y Byd Tirwedd Llechi Gogledd-orllewin Cymru."),
    url="https://coflein.gov.uk/en/site/34660", lang="en")

CITES["g23-cadw-dolbadarn"] = dict(short=("Cadw: Castell Dolbadarn", "Cadw: Castell Dolbadarn"), t="Castell Dolbadarn: Welsh castle and solitary guardian of Eryri’s Llanberis Pass",
    by=("Cadw, the Welsh Government’s historic environment service: places to visit", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: lleoedd i ymweld â nhw"),
    note=("Native-built Castell Dolbadarn, on a lofty spot above Llyn Padarn, was once a vital link in the defences of the kingdom of Gwynedd; most likely built by Llywelyn ap Iorwerth (Llywelyn the Great) in the late 12th or early 13th century, it watched over the route inland from Caernarfon to the upper Conwy valley; its sturdy round tower stands 50 ft (15.2 m) high.",
          "Roedd Castell Dolbadarn, castell a godwyd gan y Cymry mewn man uchel uwchben Llyn Padarn, unwaith yn ddolen hanfodol yn amddiffynfeydd teyrnas Gwynedd; Llywelyn ap Iorwerth (Llywelyn Fawr) a’i cododd yn fwy na thebyg, ddiwedd y 12fed ganrif neu ddechrau’r 13eg, a gwyliai’r ffordd o Gaernarfon i flaenau Dyffryn Conwy; mae ei dŵr crwn cadarn yn 50 troedfedd (15.2 m) o uchder."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-dolbadarn", lang="en")

CITES["g23-dp-smr"] = dict(short=("Daily Post: Snowdon Mountain Railway", "Daily Post: Rheilffordd yr Wyddfa"), t="Snowdon Mountain Railway carriage to be named after legendary Welsh singer",
    by=("North Wales Live (Daily Post), 2018", "North Wales Live (Daily Post), 2018"),
    note=("On the naming of the railway’s last carriage after Dame Shirley Bassey: the Snowdon Mountain Railway is the UK’s only rack and pinion railway, travels the five miles from Llanberis to the summit of Snowdon, and was opened in 1896; its manager spoke of the railway’s ‘122-year history’.",
          "Wrth enwi cerbyd olaf y rheilffordd ar ôl y Fonesig Shirley Bassey: Rheilffordd yr Wyddfa yw’r unig reilffordd rac a phiniwn yn y Deyrnas Unedig, mae’n teithio’r pum milltir o Lanberis i gopa’r Wyddfa, ac fe’i hagorwyd yn 1896; soniodd ei rheolwr am ‘hanes 122 mlynedd’ y rheilffordd."),
    url="https://www.dailypost.co.uk/news/north-wales-news/snowdon-mountain-railway-carriage-named-14457343", lang="en")

CITES["g23-bbc-hafod"] = dict(short=("BBC News, 12 June 2009", "BBC News, 12 Mehefin 2009"), t="£8.4m Snowdon summit cafe opens",
    by=("BBC News, Wales, 12 June 2009", "BBC News, Cymru, 12 Mehefin 2009"),
    note=("The new £8.4m visitor centre on the summit of Snowdon, Hafod Eryri, 3,560 ft (1,085 m) above sea level, was officially opened by the First Minister, Rhodri Morgan, after nearly three years of demolition and building work; he called Snowdon ‘one of the wonders of Wales’.",
          "Agorwyd canolfan ymwelwyr newydd £8.4m ar gopa’r Wyddfa, Hafod Eryri, 3,560 troedfedd (1,085 m) uwchben y môr, yn swyddogol gan y Prif Weinidog, Rhodri Morgan, wedi bron i dair blynedd o ddymchwel ac adeiladu; galwodd yr Wyddfa’n ‘un o ryfeddodau Cymru’."),
    url="https://news.bbc.co.uk/2/hi/uk_news/wales/north_west/8095531.stm", lang="en")

CITES["g23-cadw-cricieth"] = dict(short=("Cadw, listed building 4396", "Cadw, adeilad rhestredig 4396"), t="Criccieth Castle (listed building 4396, Grade I)",
    by=("Cadw, the Welsh Government’s historic environment service: full report for listed buildings", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: adroddiad llawn adeiladau rhestredig"),
    note=("Grade I; founded as a royal residence by the princes of Gwynedd, and its form is substantially Welsh: the inner ward, with its gatehouse of paired D-shaped towers, probably built by Llywelyn ab Iorwerth about 1230 (the castle is first named in 1239), and the outer ward, with towers to the north and south-west and a gatehouse on the seaward side, by Llywelyn ap Gruffudd about 1260–70; taken by Edward I in 1283 and remodelled; slighted by Owain Glyndŵr in 1403 and never reoccupied; in the care of the State since 1933.",
          "Gradd I; fe’i sefydlwyd yn breswylfa frenhinol gan dywysogion Gwynedd, ac mae ei ffurf yn Gymreig yn bennaf: y ward fewnol, a’i phorthdy o ddau dŵr siâp D, a godwyd gan Lywelyn ab Iorwerth tua 1230 yn ôl pob tebyg (enwir y castell gyntaf yn 1239), a’r ward allanol, gyda thyrau i’r gogledd a’r de-orllewin a phorthdy ar ochr y môr, gan Lywelyn ap Gruffudd tua 1260–70; cipiwyd gan Edward I yn 1283 a’i ailwampio; difrodwyd gan Owain Glyndŵr yn 1403 ac ni chafodd ei ailfeddiannu; yng ngofal y Wladwriaeth ers 1933."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4396", lang="en")

CITES["g23-dwb-hywel-fwyall"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="HYWEL ap GRUFFYDD or SYR HYWEL Y FWYALL (of the Battleaxe) (died c. 1381)",
    by=("Thomas Jones Pierce, Dictionary of Welsh Biography (1959), National Library of Wales", "Thomas Jones Pierce, Y Bywgraffiadur Cymreig (1959), Llyfrgell Genedlaethol Cymru"),
    note=("Son of Gruffydd ap Hywel of Bron-y-foel, Ystumllyn, Eifionydd, and great-grandson through his grandmother of Ednyfed Fychan; he won fame in the French wars of Edward III, by tradition leading a corps of Welshmen at Crécy (1346), where he was made a knight-banneret on the field, and he was at Poitiers, where his famous axe made a great impression; about 1359 he became constable of Criccieth castle and lived there in his later years, life in the castle in his day being vividly described in a poem by Iolo Goch.",
          "Mab Gruffydd ap Hywel o Fron-y-foel, Ystumllyn, Eifionydd, a gor-ŵyr i Ednyfed Fychan drwy ei nain; enillodd fri yn rhyfeloedd Ffrainc Edward III, gan arwain, yn ôl traddodiad, fintai o Gymry yn Crécy (1346), lle’i gwnaed yn farchog baneret ar y maes, a bu yn Poitiers, lle gwnaeth ei fwyell enwog argraff fawr; tua 1359 daeth yn gwnstabl castell Cricieth a byw yno yn ei flynyddoedd olaf, a disgrifiwyd bywyd y castell yn ei ddydd yn fyw mewn cerdd gan Iolo Goch."),
    url="https://biography.wales/article/s-HYWE-APG-1381")

CITES["g23-bbc-duffy2008"] = dict(short=("BBC News, 3 January 2008", "BBC News, 3 Ionawr 2008"), t="Sound of 2008: Duffy",
    by=("BBC News, Entertainment, 3 January 2008", "BBC News, Adloniant, 3 Ionawr 2008"),
    note=("The BBC’s profile of Duffy as its Sound of 2008 names Nefyn, in north-west Wales, as her home town.",
          "Mae proffil y BBC o Duffy fel ei Sain 2008 yn enwi Nefyn, yng ngogledd-orllewin Cymru, fel ei thref enedigol."),
    url="https://news.bbc.co.uk/1/hi/entertainment/7167746.stm", lang="en")

CITES["g23-bbc-duffy2009"] = dict(short=("BBC News, 21 January 2009", "BBC News, 21 Ionawr 2009"), t="Duffy and Coldplay top Brits nods",
    by=("BBC News, Entertainment, 21 January 2009", "BBC News, Adloniant, 21 Ionawr 2009"),
    note=("Duffy’s debut album Rockferry was the biggest-selling album in the UK in 2008, with 1.685 million sold, and the Welsh singer was nominated for best British female, album and single at the Brit Awards.",
          "Rockferry, albwm cyntaf Duffy, oedd yr albwm a werthodd orau yn y Deyrnas Unedig yn 2008, gydag 1.685 miliwn wedi’u gwerthu, ac enwebwyd y gantores o Gymru am y fenyw Brydeinig orau, yr albwm a’r sengl yng Ngwobrau’r Brit."),
    url="https://news.bbc.co.uk/2/hi/entertainment/7839505.stm", lang="en")

CITES["g23-lloyd-aberdaron"] = dict(short=("Lloyd, History of Wales", "Lloyd, History of Wales"), t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 433–434",
    by=("J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911"),
    note=("In 1115 the young Gruffudd ap Rhys, heir of the royal line of Deheubarth, came north to Gwynedd and took refuge with the clas of Aberdaron, whose sanctuary was upheld; from Aberdaron he crossed Cardigan Bay to the south, and in the spring of 1116 he destroyed the castle of Narberth and attacked Llandovery.",
          "Yn 1115 daeth Gruffudd ap Rhys ifanc, etifedd llinach frenhinol Deheubarth, i’r gogledd i Wynedd a cheisio noddfa gyda chlas Aberdaron, a pharchwyd y noddfa honno; o Aberdaron croesodd Fae Ceredigion i’r de, ac yng ngwanwyn 1116 dinistriodd gastell Arberth ac ymosod ar Lanymddyfri."),
    url="https://archive.org/details/historyofwalesfr02lloyuoft", lang="en")

CITES["g23-golwg-enlli"] = dict(short=("Golwg360", "Golwg360"), t="Ynys Enlli’n dod yn noddfa awyr dywyll gyntaf Ewrop",
    by=("Golwg360, Welsh-language news", "Golwg360, newyddion"),
    note=("Ynys Enlli is the first place in Europe to be given the status of an International Dark Sky Sanctuary, granted by the International Dark-Sky Association to remote places with few threats to the quality of the night sky; it joined only sixteen other such sites in the world, after a four-year programme of monitoring the night sky.",
          "Ynys Enlli yw’r safle cyntaf yn Ewrop i dderbyn statws Noddfa Awyr Dywyll Ryngwladol, a roddir gan y Gymdeithas Awyr Dywyll Ryngwladol i leoliadau anghysbell heb fawr o fygythiad i ansawdd awyr y nos; ymunodd â dim ond 16 o safleoedd tebyg eraill yn y byd, wedi rhaglen bedair blynedd o fonitro awyr y nos."),
    url="https://golwg.360.cymru/newyddion/cymru/2115752-ynys-enlli-noddfa-awyr-dywyll-gyntaf-ewrop", lang="cy")

CITES["g23-bbc-enwau"] = dict(short=("BBC Cymru: Beth sy mewn enw?", "BBC Cymru: Beth sy mewn enw?"), t="Y dylanwad mae’r iaith Saesneg wedi ei gael ar leoedd yng Nghymru",
    by=("BBC Cymru, Beth sy mewn enw? (archived page)", "BBC Cymru, Beth sy mewn enw? (tudalen wedi’i harchifo)"),
    note=("The name Barmouth looks English but is not ‘mouth’ at all: Mawdd was the old name of the river, and Abermawdd was the town’s Welsh name long ago, before it became Abermo, or Y Bermo in speech; Barmouth is the shadow of that old Welsh form.",
          "Mae’r enw Barmouth yn edrych yn Saesneg ond nid ‘mouth’ sydd yma o gwbl: Mawdd oedd hen enw’r afon, ac Abermawdd oedd enw Cymraeg y dref ers talwm, cyn iddo ddatblygu’n Abermo, neu’r Bermo ar lafar; cysgod yr hen ffurf Gymraeg yw Barmouth."),
    url="https://www.bbc.co.uk/cymru/cymraeg/safle/bethsymewnenw/tudalen/saesneg.shtml", lang="cy")

CITES["g23-cadw-conwy-visit"] = dict(short=("Cadw: Conwy Castle", "Cadw: Castell Conwy"), t="Conwy Castle",
    by=("Cadw, the Welsh Government’s historic environment service: places to visit", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: lleoedd i ymweld â nhw"),
    note=("From the castle the mountains of Eryri rise in the distance, and below lie the harbour and narrow streets of Conwy, still protected by an unbroken 1,400-yard (1.3 km) ring of town walls; the Conwy town walls are part of the Castles and Town Walls of King Edward in Gwynedd World Heritage Site.",
          "O’r castell mae mynyddoedd Eryri’n codi yn y pellter, ac oddi tano mae harbwr a strydoedd cul Conwy, a’r rheini’n dal i gael eu gwarchod gan gylch di-dor o furiau tref, 1,400 llath (1.3 km) o hyd; mae muriau tref Conwy yn rhan o Safle Treftadaeth y Byd Cestyll a Muriau Tref y Brenin Edward yng Ngwynedd."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-conwy", lang="en")

CITES["g23-cadw-plasmawr"] = dict(short=("Cadw, listed building 3634", "Cadw, adeilad rhestredig 3634"), t="Plas Mawr, High Street, Conwy (listed building 3634)",
    by=("Cadw, the Welsh Government’s historic environment service: full report for listed buildings", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: adroddiad llawn adeiladau rhestredig"),
    note=("Plas Mawr was built in stages between 1576 and about 1585: Robert Wynn bought a ‘mansion house’ in 1570, added the north wing in 1576–77, replaced the old house with an entrance range and south wing in 1580, and in 1585 built the gatehouse on High Street; it is among the earliest houses with crow-stepped gables, lavishly decorated with plasterwork; later a courthouse, tenements, a school (1839–86) and from 1887 the home of the Royal Cambrian Academy of Art; in the guardianship of the state since 1993.",
          "Codwyd Plas Mawr fesul cam rhwng 1576 a thua 1585: prynodd Robert Wynn ‘dŷ plas’ yn 1570, ychwanegodd yr adain ogleddol yn 1576–77, rhoddodd res fynediad ac adain ddeheuol yn lle’r hen dŷ yn 1580, ac yn 1585 cododd y porthdy ar y Stryd Fawr; mae ymhlith y tai cynharaf â thalcenni grisiog, wedi’i addurno’n hael â gwaith plastr; yn ddiweddarach bu’n llys, yn dai, yn ysgol (1839–86) ac o 1887 yn gartref i Academi Frenhinol Gymreig y Celfyddydau; yng ngwarchodaeth y wladwriaeth ers 1993."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=3634", lang="en")

CITES["g23-cadw-plasmawr-visit"] = dict(short=("Cadw: Plas Mawr", "Cadw: Plas Mawr"), t="Plas Mawr: Britain’s finest town house of the golden Elizabethan age",
    by=("Cadw, the Welsh Government’s historic environment service: places to visit", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: lleoedd i ymweld â nhw"),
    note=("Plas Mawr, the Great Hall, is ‘quite simply the finest surviving Elizabethan town house anywhere in Britain’; Robert Wynn, third son of a local landowner, served Tudor diplomats at the royal courts of Europe, bought a mansion house in Conwy for £200 and between 1576 and 1585 made it a celebration of his life, times and wealth, with his initials R.W. all over its painted plasterwork.",
          "Plas Mawr yw ‘yn syml y tŷ tref Elisabethaidd gorau sydd wedi goroesi yn unman ym Mhrydain’; prynodd Robert Wynn, trydydd mab tirfeddiannwr lleol a fu yng ngwasanaeth diplomyddion y Tuduriaid yn llysoedd brenhinol Ewrop, dŷ plas yng Nghonwy am £200 a rhwng 1576 ac 1585 ei droi’n ddathliad o’i fywyd, ei oes a’i gyfoeth, a’i lythrennau R.W. ar hyd ei waith plastr lliwgar."),
    url="https://cadw.gov.wales/visit/places-to-visit/plas-mawr?lang=en", lang="en")

CITES["g23-visitwales-conwy"] = dict(short=("Visit Wales: Conwy", "Croeso Cymru: Conwy"), t="Explore Conwy: top activities and attractions",
    by=("Visit Wales, Welsh Government", "Croeso Cymru, Llywodraeth Cymru"),
    note=("Built in the 14th century, Aberconwy House is the only medieval merchant’s house in Conwy to have survived the turbulent history of the walled town; Plas Mawr is one of the finest Elizabethan town houses in Britain; on the quay stands the Smallest House in Britain.",
          "Tŷ Aberconwy, a godwyd yn y 14eg ganrif, yw’r unig dŷ masnachwr canoloesol yng Nghonwy a oroesodd hanes cythryblus y dref gaerog; mae Plas Mawr yn un o dai tref Elisabethaidd gorau Prydain; ar y cei saif y Tŷ Lleiaf ym Mhrydain."),
    url="https://www.visitwales.com/destinations/north-wales/llandudno-colwyn-bay/10-brilliant-places-visit-conwy", lang="en")
CITES["g23-mostyn-tudno"] = dict(short=("Mostyn Estates: St Tudno", "Ystadau Mostyn: Sant Tudno"), t="St. Tudno (6th Century)",
    by=("Mostyn Estates, Llandudno (heritage pages)", "Ystadau Mostyn, Llandudno (tudalennau treftadaeth)"),
    note=("The name of the church, parish and town of Llandudno comes from St Tudno, commemorated on 5 June since medieval times and presumably living in the 6th century; he founded the ancient parish church on the northern slopes of the Great Orme, and a cave there, Ogof Llech, is said to have been his cell.",
          "O enw Sant Tudno y daw enw eglwys, plwyf a thref Llandudno; fe’i coffeir ar 5 Mehefin ers yr Oesoedd Canol ac mae’n debyg ei fod yn byw yn y 6ed ganrif; sefydlodd yr hen eglwys blwyf ar lethrau gogleddol y Gogarth, a dywedir mai ogof yno, Ogof Llech, oedd ei gell."),
    url="https://www.mostynestates.co.uk/st-tudno-6th-century/", lang="en")
CITES["g23-dp-llanrwst"] = dict(short=("North Wales Live, 2019", "North Wales Live, 2019"), t="National Eisteddfod visitors to be offered free ‘passport’ to Llanrwst",
    by=("Eryl Crump, Daily Post / North Wales Live, 4 August 2019", "Eryl Crump, Daily Post / North Wales Live, 4 Awst 2019"),
    note=("For the National Eisteddfod of 2019 at Llanrwst, an art project celebrated the town as an important crossing point between the two parts of Gwynedd; the saying ‘Cymru, Lloegr a Llanrwst’ is thought to come from Llywelyn ap Gruffydd acknowledging the town as a free borough in 1276; the Eisteddfod’s previous visit to Llanrwst was in 1989.",
          "Ar gyfer Eisteddfod Genedlaethol 2019 yn Llanrwst, dathlodd prosiect celf y dref fel croesfan bwysig rhwng dwy ran Gwynedd; credir bod y dywediad ‘Cymru, Lloegr a Llanrwst’ yn deillio o Lywelyn ap Gruffudd yn cydnabod y dref yn fwrdeistref rydd yn 1276; yn 1989 y bu’r Eisteddfod yn Llanrwst cyn hynny."),
    url="https://www.dailypost.co.uk/news/north-wales-news/national-eisteddfod-visitors-offered-free-16696601", lang="en")
CITES["g23-bbc-almshouses"] = dict(short=("BBC News, 2011", "BBC News, 2011"), t="Llanrwst Almshouse Museum rent rise blamed for closure",
    by=("BBC News, North West Wales", "BBC News, Gogledd Orllewin Cymru"),
    note=("The almshouses of Llanrwst were built in 1610 by Sir John Wynn of Gwydir to shelter twelve poor older men of the parish, and later women; they closed in 1976 and were restored by the Sir John Wynn of Gwydir Trust.",
          "Codwyd elusendai Llanrwst yn 1610 gan Syr John Wynn o Wydir i roi lloches i ddeuddeg o hen ddynion tlawd y plwyf, a merched yn ddiweddarach; caeodd yn 1976 a chawsant eu hadfer gan Ymddiriedolaeth Syr John Wynn o Wydir."),
    url="https://www.bbc.co.uk/news/uk-wales-north-west-wales-15477456", lang="en")
CITES["g23-coflein-betws"] = dict(short=("Coflein: Betws-y-Coed", "Coflein: Betws-y-Coed"), t="Betws-y-Coed (NPRN 33007)",
    by=("RCAHMW, 2009; R. Singer (Bangor University) and S. Fielding (RCAHMW), 2017, Coflein", "CBHC, 2009; R. Singer (Prifysgol Bangor) ac S. Fielding (CBHC), 2017, Coflein"),
    note=("Betws-y-Coed lies near where the Llugwy joins the Conwy and grew around a small monastery of the sixth century; in 1815 Thomas Telford built the Waterloo Bridge, as part of the London to Holyhead road, to carry the road through the village, which became a major coaching centre; the railway from Llandudno arrived in 1868; through the nineteenth century the village drew landscape artists of international renown, among them the Norwegian Hans Frederik Gude, who lived here with his family in the 1860s, and the Italian Onorato Carlandi, who came back for some thirty years after his first visit in 1880.",
          "Saif Betws-y-Coed ger y man lle mae’r Llugwy’n ymuno â’r Gonwy, a thyfodd o amgylch mynachlog fechan o’r chweched ganrif; yn 1815 cododd Thomas Telford Bont Waterloo, yn rhan o ffordd Llundain i Gaergybi, i gario’r ffordd drwy’r pentref, a ddaeth yn ganolfan goetsys bwysig; cyrhaeddodd y rheilffordd o Landudno yn 1868; drwy’r bedwaredd ganrif ar bymtheg denodd y pentref arlunwyr tirlun o fri rhyngwladol, yn eu plith y Norwyad Hans Frederik Gude, a fu’n byw yma gyda’i deulu yn yr 1860au, a’r Eidalwr Onorato Carlandi, a ddychwelodd am ryw ddeng mlynedd ar hugain ar ôl ei ymweliad cyntaf yn 1880."),
    url="https://coflein.gov.uk/en/site/33007/", lang="en")
CITES["g23-cadw-betws-stmary"] = dict(short=("Cadw: St Mary’s, Betws-y-Coed", "Cadw: Eglwys y Santes Fair, Betws-y-Coed"), t="St. Mary’s Church, Betws-y-Coed (listed building 3640, Grade II*)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("St Mary’s was built in 1873 at a cost of £5,000 to replace the medieval church of St Michael, which had become too small for the fast-growing parish; it was designed by E. G. Paley and J. H. Austin of Lancaster and built by O. Gethin Jones of Penmachno, and its tower was finished in 1907.",
          "Codwyd Eglwys y Santes Fair yn 1873 am £5,000 yn lle eglwys ganoloesol Sant Mihangel, a oedd wedi mynd yn rhy fach i’r plwyf a dyfai’n gyflym; fe’i cynlluniwyd gan E. G. Paley a J. H. Austin o Lancaster a’i chodi gan O. Gethin Jones o Benmachno, a gorffennwyd ei thŵr yn 1907."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=3640", lang="en")
CITES["g23-lewis-holyhead"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Holyhead, in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("The Welsh name Caer Gybi means the fortified place of Cybi, from the saint who lived on the small island at the western end of Anglesey called Ynys Gybi; Roman work survives in the churchyard; Holyhead is the chief station for the mails to Dublin; the arch of Mona marble, opened in August 1824, marks George IV’s landing in 1821; the steam packets of the Admiralty and the Holyhead Railway Company cross to Kingstown in about four hours, where the voyage had often taken twenty hours or more.",
          "Ystyr yr enw Caer Gybi yw lle caerog Cybi, o enw’r sant a fu’n byw ar yr ynys fach ym mhen gorllewinol Môn a elwir Ynys Gybi; mae gwaith Rhufeinig yn aros yn y fynwent; Caergybi yw prif orsaf y post i Ddulyn; mae’r bwa o farmor Môn, a agorwyd ym mis Awst 1824, yn nodi glaniad Siôr IV yn 1821; mae llongau stêm y Morlys a Chwmni Rheilffordd Caergybi yn croesi i Kingstown mewn tua phedair awr, lle cymerai’r fordaith ugain awr neu fwy gynt."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp418-430", lang="en")
CITES["g23-coflein-breakwater"] = dict(short=("Coflein: Holyhead Breakwater", "Coflein: Morglawdd Caergybi"), t="Holyhead Breakwater (NPRN 41258)",
    by=("J. Hill and B. A. Malaws, RCAHMW, Coflein", "J. Hill a B. A. Malaws, CBHC, Coflein"),
    note=("Begun in 1848 and completed in 1873, the breakwater runs some 2.16 km from its landing stage to the lighthouse at its north-east end, enclosing the New Harbour; a railway along it brought stone from the quarries.",
          "Dechreuwyd y morglawdd yn 1848 a’i orffen yn 1873; mae’n rhedeg tua 2.16 km o’r lanfa i’r goleudy yn ei ben gogledd-ddwyreiniol, gan gau’r Harbwr Newydd; daeth rheilffordd ar ei hyd â cherrig o’r chwareli."),
    url="https://coflein.gov.uk/en/site/41258", lang="en")
CITES["g23-cadw-georgeiv"] = dict(short=("Cadw: George IV Arch", "Cadw: Bwa Siôr IV"), t="George IV Arch, Salt Island, Holyhead (listed building 5773, Grade II*)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("Built in 1822–24 by Thomas Harrison of Chester, paid for by public subscription, to mark George IV’s landing at Holyhead on 7 August 1821 on his way to Ireland; a Doric gateway of Mona marble from Red Wharf, with inscriptions in Welsh facing the town and Latin facing the pier.",
          "Codwyd yn 1822–24 gan Thomas Harrison o Gaer, drwy danysgrifiad cyhoeddus, i nodi glaniad Siôr IV yng Nghaergybi ar 7 Awst 1821 ar ei ffordd i Iwerddon; porth Dorig o farmor Môn o Draeth Coch, gydag arysgrifau yn Gymraeg tua’r dref ac yn Lladin tua’r pier."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=5773", lang="en")
CITES["g23-life-cybi"] = dict(short=("The Life of St Cybi", "Buchedd Cybi"), t="The Life of St. Cybi (Vita Sancti Kebii), versions one and two",
    by=("From Vitae Sanctorum Britanniae et Genealogiae, ed. A. W. Wade-Evans (1944), on the Celtic Literature Collective (maryjones.us)", "O Vitae Sanctorum Britanniae et Genealogiae, gol. A. W. Wade-Evans (1944), ar y Celtic Literature Collective (maryjones.us)"),
    note=("Cybi’s father was Salomon son of Erbin son of Gereint; when King Maelgwn, ruler of Gwynedd, hunted a goat to Cybi’s cell, he granted the saint the land the goat ran round, and in the end conveyed his fortress to God and to Cybi as a perpetual alms.",
          "Tad Cybi oedd Salomon fab Erbin fab Gereint; pan hela’r Brenin Maelgwn, rheolwr Gwynedd, afr hyd at gell Cybi, rhoddodd i’r sant y tir y rhedodd yr afr o’i amgylch, ac yn y diwedd rhoddodd ei gaer i Dduw ac i Gybi yn elusen dragwyddol."),
    url="https://www.maryjones.us/ctexts/cybi1.html", lang="en")
CITES["g23-ucheldre"] = dict(short=("Ucheldre Centre", "Canolfan Ucheldre"), t="Canolfan Ucheldre Centre: centre for the performing and visual arts in Anglesey",
    by=("Ucheldre Centre, Millbank, Holyhead (its own website)", "Canolfan Ucheldre, Millbank, Caergybi (ei gwefan ei hun)"),
    note=("The Ucheldre in Holyhead is one of the leading arts centres in the country, with dance, exhibitions, film, music, opera, pantomime and theatre, bringing performers of international standing to Anglesey alongside community events.",
          "Mae’r Ucheldre yng Nghaergybi yn un o brif ganolfannau’r celfyddydau yn y wlad, gyda dawns, arddangosfeydd, ffilm, cerddoriaeth, opera, pantomeim a theatr, gan ddod â pherfformwyr o fri rhyngwladol i Fôn ochr yn ochr â digwyddiadau cymunedol."),
    url="https://ucheldre.org/", lang="en")
CITES["g23-cadw-beaumaris-court"] = dict(short=("Cadw: Beaumaris Courthouse", "Cadw: Llys Barn Biwmares"), t="Beaumaris Courthouse (listed building 5581, Grade II*)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("A courthouse built in 1614, with ‘1614’ on a tablet in its gable, standing on Mona Place opposite Beaumaris Castle; enlarged in the early 19th century, when it also served as the County Hall; it remained an assize court until 1971 and is now kept as a museum.",
          "Llys barn a godwyd yn 1614, gyda ‘1614’ ar lechen yn ei dalcen, yn sefyll ar Mona Place gyferbyn â Chastell Biwmares; fe’i helaethwyd ar ddechrau’r 19eg ganrif, pan oedd hefyd yn Neuadd y Sir; bu’n llys y sesiwn fawr hyd 1971 ac fe’i cedwir bellach yn amgueddfa."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=5581", lang="en")
CITES["g23-lewis-beaumaris"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Beaumaris, in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("In the last few years the town council has built a fine pier for landing passengers and goods from the steamers; the church has a north aisle called St Mary’s chapel and a south aisle called St Nicholas’, and keeps an alabaster altar-tomb of a knight and his lady brought from the priory of Llanfaes at its dissolution.",
          "Yn yr ychydig flynyddoedd diwethaf mae’r cyngor tref wedi codi pier gwych i lanio teithwyr a nwyddau o’r llongau stêm; mae gan yr eglwys ystlys ogleddol a elwir capel y Santes Fair ac ystlys ddeheuol a elwir capel Sant Nicolas, ac mae’n cadw beddrod alabastr marchog a’i wraig a ddygwyd o briordy Llan-faes adeg ei ddiddymu."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp68-81", lang="en")
CANRIF_BY = ("BBC Cymru Arlein, Canrif o Brifwyl, with notes by Alan Llwyd", "BBC Cymru Arlein, Canrif o Brifwyl, gyda sylwadau Alan Llwyd")
CITES["g23-canrif-1957"] = dict(short=("BBC Cymru: Canrif o Brifwyl", "BBC Cymru: Canrif o Brifwyl"), t="Canrif o Brifwyl: 1957", by=CANRIF_BY,
    note=("The National Eisteddfod of 1957 was held at Llangefni; Gwilym R. Tilsley won the Chair and Dyfnallt Morgan the Crown, and the archdruid was William Morris.",
          "Cynhaliwyd Eisteddfod Genedlaethol 1957 yn Llangefni; enillodd Gwilym R. Tilsley y Gadair a Dyfnallt Morgan y Goron, a William Morris oedd yr archdderwydd."),
    url="https://www.bbc.co.uk/cymru/canrif/1957.shtml", lang="cy")
CITES["g23-canrif-1983"] = dict(short=("BBC Cymru: Canrif o Brifwyl", "BBC Cymru: Canrif o Brifwyl"), t="Canrif o Brifwyl: 1983", by=CANRIF_BY,
    note=("The National Eisteddfod of 1983 was the Eisteddfod of Ynys Môn; Einion Evans won the Chair and Eluned Phillips the Crown.",
          "Eisteddfod Ynys Môn oedd Eisteddfod Genedlaethol 1983; enillodd Einion Evans y Gadair ac Eluned Phillips y Goron."),
    url="https://www.bbc.co.uk/cymru/canrif/1983.shtml", lang="cy")
CITES["g23-canrif-1925"] = dict(short=("BBC Cymru: Canrif o Brifwyl", "BBC Cymru: Canrif o Brifwyl"), t="Canrif o Brifwyl: 1925", by=CANRIF_BY,
    note=("The National Eisteddfod of 1925 was held at Pwllheli; Dewi Morgan won the Chair and Wil Ifan the Crown; in the same year the founding meeting of Plaid Genedlaethol Cymru was held at the Maesgwyn hotel, Pwllheli.",
          "Cynhaliwyd Eisteddfod Genedlaethol 1925 ym Mhwllheli; enillodd Dewi Morgan y Gadair a Wil Ifan y Goron; yr un flwyddyn cynhaliwyd cyfarfod sefydlu Plaid Genedlaethol Cymru yng ngwesty’r Maesgwyn, Pwllheli."),
    url="https://www.bbc.co.uk/cymru/canrif/1925.shtml", lang="cy")
CITES["g23-canrif-1949"] = dict(short=("BBC Cymru: Canrif o Brifwyl", "BBC Cymru: Canrif o Brifwyl"), t="Canrif o Brifwyl: 1949", by=CANRIF_BY,
    note=("The National Eisteddfod of 1949 was held at Dolgellau; Roland Jones won the Chair with an awdl on ‘Y Graig’, and John Eilian the Crown with a pryddest on ‘Meirionnydd’, one of the best pryddestau of the National Eisteddfod.",
          "Cynhaliwyd Eisteddfod Genedlaethol 1949 yn Nolgellau; enillodd Roland Jones y Gadair am awdl ar ‘Y Graig’, a John Eilian y Goron am bryddest ar ‘Meirionnydd’, un o bryddestau gorau’r Eisteddfod Genedlaethol."),
    url="https://www.bbc.co.uk/cymru/canrif/1949.shtml", lang="cy")
CITES["g23-lewis-llangefni"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Llangevni, in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("Llangefni takes its name from the river Cefni, which nearly encircles it; towards the close of the 18th century it was only two or three houses, but thanks to its central situation and its market, founded in 1785, it grew into one of the best market towns in Anglesey, with six great cattle markets before Christmas; the church of St Cyngar was built in 1824; Tregarnedd, a mile from the town, was the home of Ednyfed Fychan, chief councillor of Llywelyn the Great.",
          "Mae Llangefni yn cymryd ei henw o afon Cefni, sydd bron yn ei hamgylchynu; tua diwedd y 18fed ganrif dim ond dau neu dri thŷ oedd yno, ond diolch i’w safle canolog a’i marchnad, a sefydlwyd yn 1785, tyfodd yn un o drefi marchnad gorau Môn, gyda chwe ffair wartheg fawr cyn y Nadolig; codwyd eglwys Sant Cyngar yn 1824; Tregarnedd, filltir o’r dref, oedd cartref Ednyfed Fychan, prif gynghorwr Llywelyn Fawr."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp36-47", lang="en")
CITES["g23-dwb-elias"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="ELIAS, JOHN (1774 - 1841), Calvinistic Methodist minister, and famous preacher",
    by=("John Edward Hughes, Dictionary of Welsh Biography, 1959", "John Edward Hughes, Y Bywgraffiadur Cymreig"),
    note=("Christened 6 May 1774 at Abererch near Pwllheli; ‘undoubtedly the most popular and powerful’ preacher of the age in Wales; after his second marriage on 10 February 1830 he moved to Fron, Llangefni, where he died on 8 June 1841.",
          "Fe’i bedyddiwyd 6 Mai 1774 yn Abererch ger Pwllheli; ‘yn ddiau y mwyaf poblogaidd a grymus’ o bregethwyr ei oes yng Nghymru; ar ôl ei ail briodas ar 10 Chwefror 1830 symudodd i’r Fron, Llangefni, lle bu farw ar 8 Mehefin 1841."),
    url="https://biography.wales/article/s-ELIA-JOH-1774", url_cy="https://bywgraffiadur.cymru/article/s-ELIA-JOH-1774")
CITES["g23-orielmon"] = dict(short=("Oriel Môn", "Oriel Môn"), t="Oriel Môn: History",
    by=("Oriel Môn, Llangefni (its own website)", "Oriel Môn, Llangefni (ei gwefan ei hun)"),
    note=("In 1981 the county council bought the studio collection of Charles Tunnicliffe, who had lived at Malltraeth from 1947; Oriel Môn opened in 1991 as a museum and gallery for the art and artefacts of Anglesey, with large collections of Sir Kyffin Williams’s work, and in 2008 it added the Oriel Kyffin Williams gallery.",
          "Yn 1981 prynodd y cyngor sir gasgliad stiwdio Charles Tunnicliffe, a fu’n byw ym Malltraeth o 1947; agorodd Oriel Môn yn 1991 yn amgueddfa ac oriel i gelf ac arteffactau Môn, gyda chasgliadau mawr o waith Syr Kyffin Williams, ac yn 2008 ychwanegodd oriel Oriel Kyffin Williams."),
    url="https://www.orielmon.org/en", lang="en")
CITES["g23-cadw-aberffraw-beuno"] = dict(short=("Cadw: St Beuno’s, Aberffraw", "Cadw: Eglwys Sant Beuno, Aberffraw"), t="Church of St. Beuno, Aberffraw (listed building 5270)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("The oldest parts of the church date from the 12th century; its west wall holds a re-set 12th-century arch of two orders, the inner carved with chevrons and the outer with a series of animal heads, which probably formed the chancel arch of the first church and was found during the restorations of 1840; a rare Anglesey example of a double-naved church.",
          "Mae rhannau hynaf yr eglwys yn dyddio o’r 12fed ganrif; yn ei mur gorllewinol mae bwa o’r 12fed ganrif wedi’i ailosod, o ddwy res, y fewnol wedi’i cherfio â chevronau a’r allanol â chyfres o bennau anifeiliaid; mae’n debyg mai bwa’r gangell yn yr eglwys gyntaf oedd, ac fe’i cafwyd yn ystod adferiad 1840; enghraifft brin ym Môn o eglwys ddwy gorff."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=5270", lang="en")
CITES["g23-cadw-cwyfan"] = dict(short=("Cadw: St Cwyfan’s", "Cadw: Eglwys Sant Cwyfan"), t="Church of St. Cwyfan, Llangwyfan (listed building 5273)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("A church built in the 12th century, with walls of the 14th, on an island about 150 m off the coast at Porth Cwyfan, reached by a rough causeway at low tide; restored in 1893–4 under Harold Hughes.",
          "Eglwys a godwyd yn y 12fed ganrif, gyda muriau o’r 14eg, ar ynys tua 150 m oddi ar yr arfordir ym Mhorth Cwyfan, a gyrhaeddir ar sarn arw adeg trai; fe’i hadferwyd yn 1893–4 dan Harold Hughes."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=5273", lang="en")
CITES["g23-lewis-aberffraw"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Aberfraw, in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("Aberffraw was the seat of the palace of the princes of Gwynedd; no remains of the palace survive, though the people kept a faint tradition of old foundations once seen in the field north of the church of St Beuno, where a richly ornamented round-headed doorway, the oldest part of the building, was uncovered during recent repairs.",
          "Yn Aberffraw yr oedd llys tywysogion Gwynedd; nid oes dim o’r llys yn aros, er bod gan y trigolion draddodiad gwan am hen sylfeini a welwyd unwaith yn y cae i’r gogledd o eglwys Sant Beuno, lle dadorchuddiwyd drws crwn addurnedig, rhan hynaf yr adeilad, yn ystod atgyweiriadau diweddar."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp1-12", lang="en")
CITES["g23-lewis-llanfairpwll"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Llanvair-Pwllgwyngyll, in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("The name comes from the church of St Mary and from Pwllgwyngyll, from its place nearly opposite the whirlpool formed by the Swelly rocks in the Menai, called Pwll Ceris, the Scylla and Charybdis of Welsh mariners; the village lies on the Holyhead road near the Chester and Holyhead railway; a lofty column on a crag honours Henry William, Marquess of Anglesey, for his deeds in Spain and at Waterloo; the church, with its round apse, is unique among the churches of Anglesey and its chancel was thought older than the Anglo-Norman conquest; near Tŷ Mawr are the remains of a large cromlech.",
          "Daw’r enw o eglwys y Santes Fair ac o Bwllgwyngyll, o’i safle bron gyferbyn â’r trobwll a ffurfir gan greigiau’r Swelly yn y Fenai, a elwir Pwll Ceris, Scylla a Charybdis morwyr Cymru; saif y pentref ar ffordd Caergybi ger rheilffordd Caer a Chaergybi; mae colofn uchel ar graig yn anrhydeddu Henry William, Ardalydd Môn, am ei gampau yn Sbaen ac yn Waterloo; mae’r eglwys, â’i hapse crwn, yn unigryw ymhlith eglwysi Môn a thybid bod ei changell yn hŷn na’r goncwest Eingl-Normanaidd; ger Tŷ Mawr mae olion cromlech fawr."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp115-124", lang="en")
CITES["g23-coflein-britannia"] = dict(short=("Coflein: Britannia Bridge", "Coflein: Pont Britannia"), t="Britannia Bridge, Menai Strait (NPRN 34614)",
    by=("B. A. Malaws, RCAHMW, 1999; R. Singer (Bangor University) and S. Fielding (RCAHMW), 2017, Coflein", "B. A. Malaws, CBHC, 1999; R. Singer (Prifysgol Bangor) ac S. Fielding (CBHC), 2017, Coflein"),
    note=("Robert Stephenson’s tubular railway bridge over the Menai Strait was begun in 1846 and opened in 1850, following Telford’s Menai Suspension Bridge, which had revolutionised coach travel between Holyhead and London; its four great lions in Egyptian style guard the entrances; after the fire of 1970 it was rebuilt, and since 1980 an upper deck carries the A55.",
          "Dechreuwyd pont reilffordd diwbaidd Robert Stephenson dros y Fenai yn 1846 a’i hagor yn 1850, ar ôl Pont Grog Telford, a chwyldrôdd deithio mewn coets rhwng Caergybi a Llundain; mae ei phedwar llew mawr yn null yr Aifft yn gwarchod y mynedfeydd; wedi tân 1970 fe’i hailgodwyd, ac er 1980 mae dec uchaf yn cario’r A55."),
    url="https://coflein.gov.uk/en/site/34614", lang="en")
CITES["g23-menai-timeline"] = dict(short=("Menai Heritage: town timeline", "Treftadaeth Menai: llinell amser"), t="Menai Bridge Town Timeline",
    by=("Menai Heritage, Porthaethwy (its own website)", "Treftadaeth Menai, Porthaethwy (ei gwefan ei hun)"),
    note=("The settlement was first called Porthaethwy, and still is in Welsh; the battle of Porthaethwy in 1194, when Llywelyn ap Iorwerth defeated his uncle Rhodri, is its first written record; the church on Church Island was built in the early 1400s; the ferry was leased in 1594 and held by the Williams family from 1630 to 1826; the Cambria Inn, founded as the ferry house in 1688, is the oldest building in the town; Telford’s suspension bridge opened in 1826; the Davies family’s ships carried emigrants to America and Canada from 1850; the promenade was opened by David Lloyd George in 1904, and Belgian refugees built the Belgian Promenade in the First World War.",
          "Porthaethwy oedd enw cyntaf y lle, ac felly y mae yn Gymraeg o hyd; brwydr Porthaethwy yn 1194, pan drechodd Llywelyn ap Iorwerth ei ewythr Rhodri, yw’r cofnod ysgrifenedig cyntaf; codwyd yr eglwys ar Ynys Tysilio ar ddechrau’r 1400au; prydleswyd y fferi yn 1594 a bu yn nwylo teulu Williams o 1630 hyd 1826; Tafarn y Cambria, a sefydlwyd yn dŷ fferi yn 1688, yw adeilad hynaf y dref; agorodd pont grog Telford yn 1826; cludodd llongau teulu Davies ymfudwyr i America a Chanada o 1850; agorwyd y promenâd gan David Lloyd George yn 1904, a chododd ffoaduriaid o Wlad Belg y Belgian Promenade yn y Rhyfel Byd Cyntaf."),
    url="https://menaibridges.co.uk/history/menai-bridge-timeline/", lang="en")
CITES["g23-lewis-llandysilio"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Llandysillio (Anglesey), in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("The parish lies on the Menai at the northern end of the suspension bridge, on the route from London to Holyhead; Cadnant was the most ancient ferry across this part of the Menai; the church is dedicated to St Tysilio, one of the most celebrated saints of Wales, of the sixth century, and stands on a rocky peninsula cut off by the water at every tide; its east window is in the style of the late 14th and early 15th centuries.",
          "Saif y plwyf ar lan y Fenai ym mhen gogleddol y bont grog, ar y ffordd o Lundain i Gaergybi; Cadnant oedd y fferi hynaf dros y rhan hon o’r Fenai; mae’r eglwys wedi’i chysegru i Sant Tysilio, un o saint enwocaf Cymru, o’r chweched ganrif, ac mae’n sefyll ar benrhyn creigiog a ynysir gan y dŵr gyda phob llanw; mae ei ffenestr ddwyreiniol yn null diwedd y 14eg a dechrau’r 15fed ganrif."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp536-559", lang="en")
CITES["g23-lewis-penmynydd"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Penmynedd, in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("The name, ‘the summit of the mountain’, comes from the church’s place on a lofty eminence; the lordship belonged to the ancestors of Owain ap Maredudd ap Tudur, husband of Catherine of France and grandfather of Henry VII, and Owain was born here; the church of Credifael, of the end of the 14th or beginning of the 15th century, has a burial chapel holding a superb 14th-century alabaster tomb of the Tudor family, brought from Llan-faes at the dissolution; ten almshouses were founded under the will of Lewis Rogers in 1617 and further endowed in 1623.",
          "Daw’r enw, ‘pen y mynydd’, o safle’r eglwys ar fryn uchel; perthynai’r arglwyddiaeth i hynafiaid Owain ap Maredudd ap Tudur, gŵr Catrin o Ffrainc a thaid Harri VII, a ganed Owain yma; mae gan eglwys Credifael, o ddiwedd y 14eg neu ddechrau’r 15fed ganrif, gapel claddu sy’n dal beddrod alabastr gwych o’r 14eg ganrif i deulu’r Tuduriaid, a ddygwyd o Lan-faes adeg y diddymu; sefydlwyd deg elusendy dan ewyllys Lewis Rogers yn 1617 a’u gwaddoli ymhellach yn 1623."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp308-318", lang="en")
CITES["g23-cadw-penmynydd-church"] = dict(short=("Cadw: St Gredifael’s, Penmynydd", "Cadw: Eglwys Sant Gredifael, Penmynydd"), t="Church of St. Gredifael, Penmynydd (listed building 5555)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("Chancel and nave built about 1400, the north chapel (the Tudor Chapel) added in the early 15th century; the chapel holds a late 14th-century alabaster tomb with the effigies of Gronw Fychan and his wife, thought to have come from the friary church at Llanfaes after the dissolution; its early 15th-century window bears a Tudor rose, with the motto ‘Undeb fel rhosyn yw ar lan afonydd ac fel tŷ dur ar ben y mynydd’, a pun on the name Tudor.",
          "Codwyd y gangell a chorff yr eglwys tua 1400, ac ychwanegwyd y capel gogleddol (Capel y Tuduriaid) ar ddechrau’r 15fed ganrif; mae’r capel yn dal beddrod alabastr o ddiwedd y 14eg ganrif gyda delwau Gronw Fychan a’i wraig, y credir iddo ddod o eglwys y brodyr yn Llan-faes wedi’r diddymu; mae ei ffenestr o ddechrau’r 15fed ganrif yn dwyn rhosyn Tuduraidd, gyda’r arwyddair ‘Undeb fel rhosyn yw ar lan afonydd ac fel tŷ dur ar ben y mynydd’, chwarae ar yr enw Tudur."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=5555", lang="en")
CITES["g23-dwb-ednyfed"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="EDNYFED FYCHAN (EDNYFED ap CYNWRIG) and his descendants, noble family of Gwynedd",
    by=("Glyn Roberts, Dictionary of Welsh Biography", "Glyn Roberts, Y Bywgraffiadur Cymreig"),
    note=("Tudur ap Goronwy’s sons Goronwy of Penmynydd, Ednyfed, Rhys, Gwilym and Maredudd, father of Owain Tudur; the three surviving brothers and their near kinsmen were prominent supporters of Owain Glyndŵr; Rhys was executed at Chester in 1412.",
          "Meibion Tudur ap Goronwy oedd Goronwy o Benmynydd, Ednyfed, Rhys, Gwilym a Maredudd, tad Owain Tudur; roedd y tri brawd a oroesodd a’u perthnasau agos yn gefnogwyr amlwg i Owain Glyndŵr; dienyddiwyd Rhys yng Nghaer yn 1412."),
    url="https://biography.wales/article/s-EDNY-FYC-1246")
CITES["g23-lewis-caernarfon"] = dict(short=("Lewis, Topographical Dictionary, 1849", "Lewis, Topographical Dictionary, 1849"),
    t="Carnarvon, in A Topographical Dictionary of Wales", by=LEWIS_BY,
    note=("Segontium, at the mouth of the Seiont, was the most important Roman post in North Wales; from its place opposite Môn it took the British name Caer yn Arfon, ‘the stronghold in the land opposite Mona’, which passed to the present town; after the Romans left it was often the home of the princes of North Wales; a tramroad nine miles long brings slate and copper ore from the quarries of the Vale of Nantlle to wharfs on the Seiont.",
          "Segontium, yn aber Seiont, oedd safle Rhufeinig pwysicaf Gogledd Cymru; o’i safle gyferbyn â Môn cafodd yr enw Brythoneg Caer yn Arfon, ‘y gaer yn y tir gyferbyn â Môn’, a basiodd i’r dref bresennol; wedi i’r Rhufeiniaid adael bu’n aml yn gartref i dywysogion Gogledd Cymru; mae tramffordd naw milltir o hyd yn dod â llechi a mwyn copr o chwareli Dyffryn Nantlle i lanfeydd ar afon Seiont."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp202-228", lang="en")
CITES["g23-lloyd-arfon"] = dict(short=("Lloyd, History of Wales, 1911", "Lloyd, History of Wales, 1911"), t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 234–235",
    by=("John Edward Lloyd (1911), full text on the Internet Archive", "John Edward Lloyd (1911), y testun llawn ar yr Internet Archive"),
    note=("Carnarvon, the Segontium of the Romans, was known to the Welsh as Caer Saint yn Arfon, and more briefly as ‘Y Gaer yn Arfon’, the source of the modern name; legend made it the burial-place of Constantine and the home of Elen of the Hosts, the British wife of the Emperor Maximus; the fort on the hill of Llanbeblig was the ancient centre of the cantref.",
          "Caernarfon, Segontium y Rhufeiniaid, a adwaenid gan y Cymry fel Caer Saint yn Arfon, ac yn fyrrach ‘Y Gaer yn Arfon’, ffynhonnell yr enw modern; yn ôl y chwedl yno y claddwyd Cystennin ac yno yr oedd cartref Elen Luyddog, gwraig Frythonig yr Ymerawdwr Macsen; y gaer ar fryn Llanbeblig oedd hen ganolfan y cantref."),
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt", lang="en")
CITES["g23-cadw-caernarfon-walls"] = dict(short=("Cadw: Caernarfon Town Walls", "Cadw: Muriau Tref Caernarfon"), t="Caernarfon Town Walls and Porth Mawr Tower",
    by=("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
    note=("The circuit of town walls, part of Edward I’s plan for a fortress town, survives almost complete, studded with eight towers and two gateways and extending for almost half a mile; the East Gate was the main landward entrance and the West or Water Gate faced the sea.",
          "Mae cylch muriau’r dref, rhan o gynllun Edward I am dref gaerog, wedi goroesi bron yn gyfan, ag wyth tŵr a dau borth, ac yn ymestyn am bron i hanner milltir; Porth y Dwyrain oedd y brif fynedfa o’r tir a’r Porth Gorllewinol neu Borth y Dŵr yn wynebu’r môr."),
    url="https://cadw.gov.wales/visit/places-to-visit/caernarfon-town-walls-and-porth-mawr-tower", lang="en")
CITES["g23-cadw-lg-statue"] = dict(short=("Cadw: Lloyd George statue", "Cadw: Cerflun Lloyd George"), t="Statue of David Lloyd George, Castle Square, Caernarfon (listed building 3843)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("Lloyd George was Liberal MP for Caernarfon Boroughs from 1890 to 1945; his bronze statue by W. Goscombe John, on the west side of Castle Square opposite the castle, was put up in 1921 while he was Prime Minister, with panels showing the village school at Llanystumdwy and the Paris Peace Conference of 1919.",
          "Roedd Lloyd George yn AS Rhyddfrydol dros Fwrdeistrefi Caernarfon o 1890 hyd 1945; codwyd ei gerflun efydd gan W. Goscombe John, ar ochr orllewinol y Maes gyferbyn â’r castell, yn 1921 pan oedd yn Brif Weinidog, gyda phaneli’n dangos ysgol y pentref yn Llanystumdwy a Chynhadledd Heddwch Paris 1919."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=3843", lang="en")
CITES["g23-galeri"] = dict(short=("Galeri Caernarfon", "Galeri Caernarfon"), t="Galeri Caernarfon",
    by=("Galeri Caernarfon Cyf, Doc Victoria (its own website)", "Galeri Caernarfon Cyf, Doc Victoria (ei gwefan ei hun)"),
    note=("Galeri, on Victoria Dock in Caernarfon, runs a cinema, stages theatre, music and exhibitions, and has a café bar.",
          "Mae Galeri, ar Ddoc Victoria yng Nghaernarfon, yn rhedeg sinema, yn llwyfannu theatr, cerddoriaeth ac arddangosfeydd, ac mae ganddi gaffi bar."),
    url="https://www.galericaernarfon.com/", lang="cy")
CITES["g23-gwynedd-census2021"] = dict(short=("Gwynedd Council: Census 2021", "Cyngor Gwynedd: Cyfrifiad 2021"), t="Census Results 2021 – the Welsh Language (report to the Language Committee, 30 January 2023)",
    by=("Emyr Edwards, Research and Information Manager, Gwynedd Council", "Emyr Edwards, Rheolwr Ymchwil a Gwybodaeth, Cyngor Gwynedd"),
    note=("The share of Welsh speakers by area of Gwynedd in 2021: Caernarfon area 81.5% (the highest), Bro Peris 74.6%, Bro Ffestiniog 74.4%, Pwllheli area 74.3%, Bala and Penllyn 73.1%, Bro Ogwen 70.4%, Pen Llŷn 69.0%, Porthmadog and Penrhyndeudraeth 66.8%, Dolgellau area 57.7%, Bro Ardudwy 47.3%, Bro Dysynni 40.1%; Gwynedd as a whole 64.4%.",
          "Cyfran y siaradwyr Cymraeg fesul ardal yng Ngwynedd yn 2021: ardal Caernarfon 81.5% (yr uchaf), Bro Peris 74.6%, Bro Ffestiniog 74.4%, ardal Pwllheli 74.3%, Y Bala a Phenllyn 73.1%, Bro Ogwen 70.4%, Pen Llŷn 69.0%, Porthmadog a Phenrhyndeudraeth 66.8%, ardal Dolgellau 57.7%, Bro Ardudwy 47.3%, Bro Dysynni 40.1%; Gwynedd gyfan 64.4%."),
    url="https://democracy.cyngor.gwynedd.gov.uk/documents/s36992/Report%20Census%20results%202021%20-%20the%20Welsh%20Language.pdf", lang="en")
