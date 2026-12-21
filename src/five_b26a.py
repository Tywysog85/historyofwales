"""Five-minute top-ups, batch b26a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")
_LS = ("Lewis, 1849", "Lewis, 1849")
_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (London, 1911)",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Llundain, 1911)")
_LL = ("Lloyd, 1911", "Lloyd, 1911")
_L1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_L2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_DWB = ("Dictionary of Welsh Biography, National Library of Wales",
        "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_DS = ("DWB", "Y Bywgraffiadur")
_WCD = ("P. C. Bartrum, A Welsh Classical Dictionary (National Library of Wales, 1993)",
        "P. C. Bartrum, A Welsh Classical Dictionary (Llyfrgell Genedlaethol Cymru, 1993)")
_WS = ("Bartrum, WCD", "Bartrum, WCD")
_WCDU = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"

# ---------------------------------------------------------------- Lewis
_c("f26a-lewis-aber", _LS, "Aber, or Aber-Gwyngregyn, in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 556 people in 1841, anciently a residence of the native princes of North Wales; from Aber "
    "Llywelyn the Great sent his princess to Conwy to intercede with her father King John; Llywelyn ap Gruffudd "
    "made it his principal residence, able either to retire into the mountains or to take ship in the bay; the "
    "village lies near the Lafan sands at the end of a glen a mile and a half long, with the rock of Maes-y-Gaer "
    "and a cataract whose lower fall drops in one broad sheet from more than sixty feet; the sands are said to have "
    "been a habitable hundred until the sea overspread them in the sixth century, the lands of Helig Voel ab "
    "Glanog, and were called Traeth Wylofain, ‘the place of weeping’; the ferry to Beaumaris is four miles and a "
    "half, four of them sands that may be walked at low water, though since the suspension bridge at Bangor opened "
    "in 1826 few carriages cross; a station on the Holyhead railway; the church of St Bodfan, spacious, with a good "
    "square tower, greatly improved in 1811.",
    "Plwyf o 556 o bobl yn 1841, gynt yn breswylfa i dywysogion brodorol Gogledd Cymru; o Aber yr anfonodd "
    "Llywelyn Fawr ei dywysoges i Gonwy i eiriol â’i thad y Brenin John; gwnaeth Llywelyn ap Gruffudd ef yn brif "
    "breswylfa iddo, gan allu naill ai encilio i’r mynyddoedd neu fynd ar long yn y bae; saif y pentref ger Traeth "
    "Lafan ar ben glyn milltir a hanner o hyd, gyda chraig Maes-y-Gaer a rhaeadr y mae ei chwymp isaf yn disgyn yn "
    "un llen lydan o fwy na thrigain troedfedd; dywedir mai cantref cyfannedd oedd y tywod nes i’r môr ei orchuddio "
    "yn y chweched ganrif, tiroedd Helig Foel ap Glannog, ac y’u gelwid yn Draeth Wylofain; mae’r fferi i Fiwmares "
    "yn bedair milltir a hanner, pedair ohonynt yn dywod y gellir ei gerdded ar drai, er mai ychydig o gerbydau "
    "sy’n croesi ers agor y bont grog ym Mangor yn 1826; gorsaf ar reilffordd Caergybi; eglwys Sant Bodfan, yn "
    "eang, gyda thŵr sgwâr da, wedi’i gwella’n fawr yn 1811."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp1-12")

_c("f26a-lewis-cwmhir", _LS, "Abbey Cwm Hîr, in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 589 people in 1841, its name meaning ‘the abbey in the long dingle’; the abbey of St Mary was "
    "designed for sixty Cistercian brethren; at the Dissolution the house had only three monks and a revenue of "
    "£28 17s. 4d.; in the 37th year of Henry VIII the site was granted to Walter Henley and John Williams, passing "
    "later to the Fowler family and to Thomas Wilson, who built a house in the Elizabethan style with materials "
    "from the ruins; the ruins are portions of the four walls of the unfinished church, enclosing a space 238 feet "
    "long and 64 broad, from four to twelve feet high, with the pedestals and shafts of twelve clustered pillars; "
    "the ground holds fragments of richly carved freestone with details as perfect as when first carved; the parish "
    "of 7,000 acres was until recently the upper part of Llanbister, to which the church of Cwm Hir was a chapel of "
    "ease; St Mary’s church had 120 sittings.",
    "Plwyf o 589 o bobl yn 1841, a’i enw’n golygu ‘yr abaty yn y cwm hir’; cynlluniwyd abaty Mair i drigain o "
    "frodyr Sistersaidd; adeg y Diddymu dim ond tri mynach oedd yn y tŷ a’i incwm yn £28 17s. 4c.; ym "
    "mlwyddyn 37 Harri VIII rhoddwyd y safle i Walter Henley a John Williams, ac aeth wedyn i deulu Fowler ac i "
    "Thomas Wilson, a gododd dŷ yn null Elisabeth â deunydd o’r adfeilion; darnau o bedair wal yr eglwys "
    "anorffenedig yw’r adfeilion, yn amgáu lle 238 troedfedd o hyd a 64 o led, rhwng pedair a deuddeg troedfedd o "
    "uchder, gyda gwaelodion a choesau deuddeg piler clwstwr; mae’r tir yn dal darnau o garreg nadd wedi’u cerfio’n "
    "gyfoethog, mor berffaith â phan gerfiwyd hwy gyntaf; tan yn ddiweddar roedd y plwyf o 7,000 erw yn rhan uchaf "
    "Llanbister, a’r eglwys yng Nghwm Hir yn gapel anwes iddi; roedd 120 o seddau yn eglwys Fair."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp1-12")

_c("f26a-lewis-llanberis", _LS, "Llanberis (Llan-Beris), in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 1,024 people in 1841, named from its church of St Peris, who is said to have lived in this "
    "sequestered spot with Padarn, whose cell stood in a meadow between Dolbadarn Castle and the Dolbadarn Inn; "
    "half of Snowdon is in the parish; the village has only three or four houses with an inn; the vale is five "
    "miles long, with no more than eighty or a hundred acres of arable land, oats the only grain; Llyn Peris is a "
    "mile long and a quarter broad, Llyn Padarn about two miles long and half a mile broad, parted by an isthmus "
    "200 yards wide; the Dinorwig quarry employs about 2,000 men and raises nearly 100,000 tons of slate a year in "
    "nine colours, carried by a railway of about eight miles built in 1843; a British school at Dinorwig is "
    "supported by the quarrymen; two Calvinistic Methodist chapels and one Independent, with three Sunday schools; "
    "fairs on 18 and 27 September; the church of St Peris, in a deeply sequestered glen about a quarter of a mile "
    "above Llyn Peris, is small, low and cruciform, its newer part thought to be of the reign of Henry VI, with "
    "older work of a previous building, two small chapels opening into the chancel and curious timber work, "
    "restored from 1848 under Henry Kennedy; the well of St Peris near the church is enclosed with a wall; the "
    "Gorphwysfa, ‘resting-place’, at the head of the pass is the highest point of the new road, looking down the "
    "pass of Llanberis.",
    "Plwyf o 1,024 o bobl yn 1841, wedi’i enwi o’i eglwys i Sant Peris, y dywedir iddo fyw yn y fan neilltuedig "
    "hon gyda Phadarn, yr oedd ei gell mewn dôl rhwng Castell Dolbadarn a Gwesty Dolbadarn; mae hanner yr Wyddfa yn "
    "y plwyf; dim ond tri neu bedwar tŷ a gwesty sydd yn y pentref; mae’r dyffryn yn bum milltir o hyd, heb fwy "
    "nag wyth deg neu gant o erwau o dir âr, a cheirch yr unig ŷd; mae Llyn Peris yn filltir o hyd a chwarter "
    "milltir o led, Llyn Padarn tua dwy filltir o hyd a hanner milltir o led, a gwddf o dir 200 llath o led "
    "rhyngddynt; mae chwarel Dinorwig yn cyflogi tua 2,000 o ddynion ac yn codi bron 100,000 tunnell o lechi’r "
    "flwyddyn mewn naw lliw, a’u cario ar reilffordd o tua wyth milltir a godwyd yn 1843; cynhelir ysgol "
    "Frutanaidd yn Ninorwig gan y chwarelwyr; dau gapel y Methodistiaid Calfinaidd ac un yr Annibynwyr, gyda thair "
    "ysgol Sul; ffeiriau ar 18 a 27 Medi; mae eglwys Sant Peris, mewn glyn neilltuedig tua chwarter milltir uwchlaw "
    "Llyn Peris, yn fach, yn isel ac ar ffurf croes, a thybir bod ei rhan newydd o deyrnasiad Harri VI, gyda "
    "gwaith hŷn o adeilad cynharach, dau gapel bach yn agor i’r gangell a gwaith coed hynod, ac fe’i hadferwyd o "
    "1848 dan Henry Kennedy; mae ffynnon Sant Peris ger yr eglwys wedi’i chau â mur; y Gorffwysfa ar ben y bwlch "
    "yw man uchaf y ffordd newydd, yn edrych i lawr Bwlch Llanberis."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp493-505")

_c("f26a-lewis-carnarvon", _LS, "Carnarvon (Caer-yn-Arfon), in A Topographical Dictionary of Wales", _LEWIS,
   ("A sea-port, borough and market town of 8,001 people in 1841, the county town; a charter of Llywelyn ab "
    "Iorwerth to the priory of Penmon is dated from Carnarvon in 1221, and Gerald of Wales mentions the place in "
    "1188; for the castle, stone from the walls of Segontium was used, limestone brought from Anglesey and gritstone "
    "from near Vaenol, both carried by the Menai; the Eagle Tower was roofed in November 1316, floored in February "
    "1317 and the eagle placed in March, and the royal figure over the gateway fixed in April 1320, dates brought "
    "forward by the Rev. C. H. Hartshorne at the meeting of the Cambrian Archaeological Association at Carnarvon in "
    "1848; the walls had a walk along the whole circuit and at first only two gates, one towards the mountains and "
    "one towards the Menai and the Anglesey ferry; a museum of coins and remains from Segontium; the port trades "
    "with Liverpool, Bristol and Dublin, shipping about 30,000 tons of slate a year, with copper ore, and bringing "
    "timber from the American colonies and coal; some twenty vessels in the foreign trade and about 1,100 in the "
    "coasting trade, of 51,226 tons with 3,500 men; a breakwater at Llanddwyn Point, seven miles off, with two "
    "beacons, and harbour offices on the slate quay; a broad terrace under the wall from the Eagle Tower along the Menai made "
    "a promenade with a view of Anglesey at high water; the principal market was on Saturday, with others almost daily.",
    "Porthladd, bwrdeistref a thref farchnad o 8,001 o bobl yn 1841, tref y sir; mae siarter Llywelyn ab Iorwerth "
    "i briordy Penmon wedi’i dyddio o Gaernarfon yn 1221, ac mae Gerallt Gymro yn sôn am y lle yn 1188; i’r castell "
    "defnyddiwyd cerrig o furiau Segontium, calchfaen o Fôn a grutfaen o gyffiniau’r Faenol, a’r ddau’n cael eu "
    "cario ar y Fenai; towyd Tŵr yr Eryr ym mis Tachwedd 1316, rhoddwyd llawr iddo ym mis Chwefror 1317 a gosod "
    "yr eryr ym mis Mawrth, a gosodwyd y ddelw frenhinol uwchben y porth ym mis Ebrill 1320, dyddiadau a ddangoswyd "
    "gan y Parch. C. H. Hartshorne yng nghyfarfod Cymdeithas Hynafiaethau Cymru yng Nghaernarfon yn 1848; roedd "
    "rhodfa ar hyd y muriau i gyd ac ar y dechrau ddau borth yn unig, un tua’r mynyddoedd ac un tua’r Fenai a "
    "fferi Môn; amgueddfa o ddarnau arian a gweddillion o Segontium; mae’r porthladd yn masnachu â Lerpwl, Bryste "
    "a Dulyn, gan allforio tua 30,000 tunnell o lechi’r flwyddyn, gyda mwyn copr, a dod â choed o drefedigaethau "
    "America a glo; tua ugain llong yn y fasnach dramor a thua 1,100 yn y fasnach arfordirol, o 51,226 tunnell gyda "
    "3,500 o ddynion; morglawdd ym Mhwynt Llanddwyn, saith milltir i ffwrdd, gyda dau oleufa, a swyddfeydd yr "
    "harbwr ar y cei llechi; gwnâi teras llydan dan y mur o Dŵr yr Eryr ar hyd y Fenai rodfa gyda golygfa o Fôn ar "
    "benllanw; ar ddydd Sadwrn roedd y brif farchnad, gydag eraill bron bob dydd."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp202-228")

_c("f26a-lewis-newtown", _LS, "Newtown, in A Topographical Dictionary of Wales", _LEWIS,
   ("A newly created borough and market town of about 7,000 people in 1841 with its suburb in Llanllwchaiarn, risen "
    "into importance through its flannel; the manufacture was first brought in about sixty years before, at first "
    "no more than ten pieces a week, but the fineness of the Welsh wool, the softness of the Severn water and the "
    "skill of the masters in finishing made Newtown flannel of unrivalled excellence, employing some thousands in "
    "the town and round about; flannel was sold every other Thursday in the Public Rooms, opened in 1832 to bring "
    "the market from Welshpool, and was brought in from Radnor, Merioneth, Shropshire, Cardigan, Flint and Denbigh; "
    "the western branch of the Montgomeryshire canal, eight miles from Garthmill, opened on 1 March 1819, with a "
    "basin 300 feet long; the Long Bridge of three arches over the Severn was finished in 1827.",
    "Bwrdeistref newydd a thref farchnad o tua 7,000 o bobl yn 1841 gyda’i maestref yn Llanllwchaiarn, a ddaeth "
    "yn bwysig drwy ei gwlanen; dygwyd y gwaith i mewn gyntaf tua thrigain mlynedd ynghynt, heb fod yn fwy na deg "
    "darn yr wythnos ar y dechrau, ond gwnaeth manylder gwlân Cymru, meddalwch dŵr Hafren a medr y meistri wrth "
    "orffen y brethyn wlanen y Drenewydd yn ddigymar, gan gyflogi rhai miloedd yn y dref a’r cylch; gwerthid y "
    "wlanen bob yn ail ddydd Iau yn yr Ystafelloedd Cyhoeddus, a agorwyd yn 1832 i ddod â’r farchnad o’r "
    "Trallwng, a deuid â hi o Faesyfed, Meirionnydd, Swydd Amwythig, Ceredigion, y Fflint a Dinbych; agorwyd "
    "cangen orllewinol camlas Trefaldwyn, wyth milltir o Garthmyl, ar 1 Mawrth 1819, gyda basn 300 troedfedd o hyd; "
    "gorffennwyd y Bont Hir o dri bwa dros Hafren yn 1827."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp255-271")

# ---------------------------------------------------------------- Lloyd, vol. I
_c("f26a-lloyd1-dewi", _LL, "A History of Wales, vol. I, chapter V, ‘The Age of the Saints’ (pp. 152–156)", _LLOYD,
   ("The Life of St David was written about 1090 by Rhygyfarch, son of Bishop Sulien of St Davids, of a family of "
    "scholars with access to the cathedral’s records, and seems to embody ancient material on the early monastic "
    "discipline of St Davids; it makes David son of Sanctus and Non, born on the north shore of St Brides Bay at the "
    "spot marked by St Non’s Chapel, about AD 520, a date probably not far wrong; the honour paid to Non in Wales, "
    "Cornwall, Devon and Brittany gives her an assured historical place; he was baptised by St Ailbe of Emly, spent "
    "his early years at Henfynyw in a school taught by his cousin Guistilianus, and went on to the school of "
    "Paulinus; at Mynyw he contended with Boia, whose fort is still shown at Clegyr Boia, before settling in Glyn "
    "Rhosyn; he was honoured in Devon (Thelbridge, Ashprington), Cornwall (Davidstow) and Brittany (Saint-Divy near "
    "Landerneau) and was close to Irish founders such as Maedhog of Ferns and Senan; his influence was as abbot of "
    "Mynyw and founder of daughter houses in south Wales; he was called Dewi Ddyfrwr, the Waterdrinker, and his "
    "successors were bound to abstain from meat; Rhygyfarch shows monks yoked to the plough in place of oxen; the "
    "Annales call him ‘Dauid episcopus moni iudeorum’, and that he was a bishop may be believed without hesitation.",
    "Ysgrifennwyd Buchedd Dewi tua 1090 gan Rhygyfarch, mab yr Esgob Sulien o Dyddewi, o deulu o ysgolheigion a "
    "chanddynt gofnodion yr eglwys gadeiriol, ac ymddengys ei bod yn cynnwys deunydd hynafol am ddisgyblaeth "
    "fynachaidd gynnar Tyddewi; gwna Dewi’n fab i Sant a Non, wedi’i eni ar lan ogleddol Bae Sain Ffraid yn y fan a "
    "nodir gan Gapel Non, tua 520 OC, dyddiad nad yw’n debyg o fod ymhell o’i le; mae’r parch i Non yng Nghymru, "
    "Cernyw, Dyfnaint a Llydaw yn rhoi lle hanesyddol sicr iddi; bedyddiwyd ef gan Sant Ailbe o Emly, treuliodd ei "
    "flynyddoedd cynnar yn Henfynyw mewn ysgol a gedwid gan ei gefnder Guistilianus, ac aeth ymlaen i ysgol "
    "Peulin; ym Mynyw bu’n ymryson â Boia, y dangosir ei gaer o hyd yng Nghlegyr Boia, cyn ymsefydlu yng Nglyn "
    "Rhosyn; anrhydeddwyd ef yn Nyfnaint (Thelbridge, Ashprington), Cernyw (Davidstow) a Llydaw (Saint-Divy ger "
    "Landerneau) ac roedd yn agos at sefydlwyr Gwyddelig fel Maedhog o Ferns a Senan; ei ddylanwad oedd fel abad "
    "Mynyw a sefydlydd tai merch yn ne Cymru; gelwid ef yn Ddewi Ddyfrwr, a rhwymid ei olynwyr i ymwrthod â chig; "
    "dengys Rhygyfarch fynachod dan yr iau wrth yr aradr yn lle ychen; geilw’r Annales ef yn ‘Dauid episcopus moni "
    "iudeorum’, a gellir credu’n ddibetrus ei fod yn esgob."),
   _L1)

_c("f26a-lloyd1-catamanus", _LL, "A History of Wales, vol. I, chapter VI (pp. 181–182)", _LLOYD,
   ("Nothing is known of Cadfan, father of Cadwallon, from any ancient literary source, but his tombstone has "
    "survived: long the lintel of the south door, it is now inside the church of Llangadwaladr in Anglesey and reads "
    "‘Catamanus rex sapientisimus opinatisimus omnium regum’, the wisest and most renowned of all kings, which is "
    "reasonably taken to mean that he claimed, as hereditary ‘gwledig’, a primacy among the rulers of the Cymry; "
    "the form of the name and the letters point to the seventh century.",
    "Ni wyddys dim am Gadfan, tad Cadwallon, o unrhyw ffynhonnell lenyddol hynafol, ond goroesodd ei garreg fedd: "
    "bu’n hir yn gapan drws y de, ac mae bellach y tu mewn i eglwys Llangadwaladr ym Môn a darllenir arni "
    "‘Catamanus rex sapientisimus opinatisimus omnium regum’, y doethaf a’r enwocaf o’r holl frenhinoedd, a "
    "deellir hynny’n rhesymol i olygu ei fod yn hawlio, fel gwledig etifeddol, flaenoriaeth ymhlith llywodraethwyr y "
    "Cymry; mae ffurf yr enw a’r llythrennau’n pwyntio at y seithfed ganrif."),
   _L1)

_c("f26a-lloyd1-penda", _LL, "A History of Wales, vol. I, chapter VI (pp. 188–190)", _LLOYD,
   ("Penda of Mercia slew Oswald in AD 642 at Maserfeld, which a local tradition placed at Oswestry, Croes Oswallt; "
    "Penda’s name is kept in Llannerch Banna near Ellesmere; so far as can be judged he had at all times the support "
    "of the Cymry; in AD 655 their leaders marched with him on Bernicia, shut Oswy up in the fortress of Iudeu near "
    "the Firth of Forth and forced him to give up the royal treasure, including the spoils of many victories over "
    "the Britons, and the delight of the Cymry at recovering their old possessions made the ‘Restoration of Iudeu’ "
    "memorable for years to come; Cadwallon’s son Cadwaladr was probably young at his father’s death.",
    "Lladdodd Penda o Fersia Oswallt yn 642 OC ym Maserfeld, a osodid gan draddodiad lleol yng Nghroesoswallt; "
    "cedwir enw Penda yn Llannerch Banna ger Ellesmere; hyd y gellir barnu cafodd gefnogaeth y Cymry bob amser; yn "
    "655 OC gorymdeithiodd eu harweinwyr gydag ef ar Fernicia, caeasant Oswy yng nghaer Iudeu ger Moryd Forth a’i "
    "orfodi i ildio’r drysor brenhinol, gan gynnwys ysbail llawer buddugoliaeth dros y Brythoniaid, a gwnaeth "
    "llawenydd y Cymry o adennill eu hen eiddo ‘Atbret Iudeu’ yn gofiadwy am flynyddoedd; mae’n debyg mai ifanc "
    "oedd Cadwaladr fab Cadwallon pan fu farw ei dad."),
   _L1)

_c("f26a-lloyd1-cadwaladr", _LL, "A History of Wales, vol. I, chapter VII (pp. 230–231)", _LLOYD,
   ("After Cadwallon fell, the house of Cunedda was represented by his son Cadwaladr, king among the Britons in the "
    "days of Oswy; the bards of later ages held his name one to conjure with and foretold his return to lead the "
    "Cymry to victory, as in the lines of the Hoianau, ‘And when Cadwaladr comes to seize Anglesey, the English will "
    "be driven from the pleasant isle of Britain’; he died in the great plague of AD 664; the church of "
    "Llangadwaladr, two miles from Aberffraw, claims him as patron and founder, which with Cadfan’s stone there "
    "suggests that Aberffraw was already the chief home of the family, and it was henceforth the principal seat of "
    "Gwynedd.",
    "Wedi cwymp Cadwallon, cynrychiolid tŷ Cunedda gan ei fab Cadwaladr, brenin ymhlith y Brythoniaid yn nyddiau "
    "Oswy; daliai beirdd oesoedd diweddarach ei enw’n un grymus a phroffwydent y deuai’n ôl i arwain y Cymry i "
    "fuddugoliaeth, fel yn llinellau’r Hoianau, ‘A phan del Kadualadir y orescin mon, dileaur Saeson o tirion "
    "prydein’; bu farw yn y pla mawr yn 664 OC; mae eglwys Llangadwaladr, ddwy filltir o Aberffraw, yn ei hawlio’n "
    "nawddsant a sefydlydd, a chyda charreg Cadfan yno mae hynny’n awgrymu mai Aberffraw oedd prif gartref y teulu "
    "eisoes, a dyna o hynny ymlaen brif lys Gwynedd."),
   _L1)

_c("f26a-lloyd1-ingimund", _LL, "A History of Wales, vol. I, chapter IX, ‘The Age of the Sea-Rovers’ (pp. 330–331)", _LLOYD,
   ("In AD 902 Dublin was cleared of its Norse folk and many of them, under Ingimund, made their way to Anglesey "
    "meaning to settle there; they were stoutly resisted by the people of the island and forced to look elsewhere, "
    "finding a foothold, by an Irish account, near Chester, where Aethelflaed, Lady of the Mercians, held the old "
    "fortress against them; the Harleian chronicle records ‘Igmunt in insula mon uenit et tenuit maes osmeliavn’.",
    "Yn 902 OC cliriwyd Dulyn o’i Llychlynwyr ac aeth llawer ohonynt, dan Ingimund, i Fôn gan fwriadu ymsefydlu "
    "yno; fe’u gwrthwynebwyd yn gadarn gan bobl yr ynys a’u gorfodi i chwilio mewn man arall, a chawsant droedle, "
    "yn ôl hanes Gwyddelig, ger Caer, lle daliodd Aethelflaed, Arglwyddes y Mersiaid, yr hen gaer yn eu herbyn; "
    "cofnoda cronicl Harley ‘Igmunt in insula mon uenit et tenuit maes osmeliavn’."),
   _L1)

_c("f26a-lloyd1-rome", _LL, "A History of Wales, vol. I, chapter IX (p. 334)", _LLOYD,
   ("Hywel Dda’s visit to Rome in AD 928, ‘Higuel rex perrexit ad romam’ in the Harleian chronicle, finds no true "
    "parallel in the life of any other Welsh prince: earlier pilgrims, Cyngen of Powys and a Hywel of 886, died at "
    "Rome, but Hywel returned to rule with vigour and marked intelligence for twenty years, a man then in the full "
    "prime of his career; Lloyd saw in it his breadth of sympathy and interest in other nations, and thought he made "
    "Alfred, who had twice been to Rome as a boy, his model; the historic memories of the city must have cast their "
    "spell over ‘the wanderer from distant Dyfed’.",
    "Nid oes cyffelyb gwirioneddol i ymweliad Hywel Dda â Rhufain yn 928 OC, ‘Higuel rex perrexit ad romam’ yng "
    "nghronicl Harley, ym mywyd unrhyw dywysog Cymreig arall: bu farw pererinion cynharach, Cyngen o Bowys a Hywel "
    "yn 886, yn Rhufain, ond dychwelodd Hywel i lywodraethu’n egnïol a deallus am ugain mlynedd, yn ŵr ym mlodau ei "
    "yrfa; gwelai Lloyd ynddo ehangder ei gydymdeimlad a’i ddiddordeb mewn cenhedloedd eraill, a thybiai iddo wneud "
    "Alfred, a fu ddwywaith yn Rhufain yn fachgen, yn batrwm iddo; rhaid bod atgofion hanesyddol y ddinas wedi "
    "swyno’r ‘crwydryn o Ddyfed bell’."),
   _L1)

_c("f26a-lloyd1-maredudd", _LL, "A History of Wales, vol. I, chapter IX (pp. 346–347)", _LLOYD,
   ("The thirteen years of Maredudd ab Owain (AD 986 to 999) stood out from the confusion before: he held both "
    "north and south, raided Maes Hyfaidd near Radnor, and redeemed captives of the sea-rovers with a large ransom, "
    "‘not undeserving’ of the Bruts’ title ‘most famous king of the Britons’; after him Cynan ap Hywel ruled Gwynedd "
    "for six years; what is most noteworthy in the age that followed is the success of men outside the direct line "
    "of Rhodri, such as Aeddan ap Blegywryd, overthrown by Llywelyn ap Seisyll in 1018, and Rhydderch ab Iestyn, "
    "king of south Wales from 1023 to 1033; Llywelyn married Angharad, daughter of King Maredudd, and by his own "
    "energy and force of character won a commanding position, long remembered, which gave his son Gruffudd a great "
    "start; the date of his death, 1023, is fixed by the Irish evidence, where ‘Leobelin’, king of the Britons, is "
    "entered in the Chronicon Scotorum, the Annals of Ulster and Tigernach.",
    "Safai tair blynedd ar ddeg Maredudd ab Owain (986 i 999 OC) allan o’r dryswch o’u blaen: daliodd y gogledd a’r "
    "de, ysbeiliodd Faes Hyfaidd ger Maesyfed, a phrynodd yn ôl gaethion y môr-ladron â phridwerth mawr, ‘heb fod "
    "yn annheilwng’ o deitl y Brutiau, ‘clotuorussaf vrenhin y brytanyeit’; ar ei ôl teyrnasodd Cynan ap Hywel yng "
    "Ngwynedd am chwe blynedd; yr hyn sydd fwyaf nodedig yn yr oes a ddilynodd yw llwyddiant gwŷr y tu allan i "
    "linach uniongyrchol Rhodri, fel Aeddan ap Blegywryd, a ddymchwelwyd gan Lywelyn ap Seisyll yn 1018, a Rhydderch "
    "ab Iestyn, brenin de Cymru o 1023 i 1033; priododd Llywelyn Angharad, merch y Brenin Maredudd, a thrwy ei "
    "egni a’i gadernid ei hun enillodd safle blaenllaw, hir ei gofio, a roes i’w fab Gruffudd gychwyn mawr; "
    "pennir dyddiad ei farw, 1023, gan y dystiolaeth Wyddelig, lle cofnodir ‘Leobelin’, brenin y Brythoniaid, yn y "
    "Chronicon Scotorum, Annals of Ulster a Tigernach."),
   _L1)

# ---------------------------------------------------------------- Lloyd, vol. II
_c("f26a-lloyd2-gruffudd", _LL, "A History of Wales, vol. II, chapter XII (pp. 358–360)", _LLOYD,
   ("After the ‘meteoric careers’ of Llywelyn ap Seisyll and Rhydderch ab Iestyn the old lines returned, Iago ab "
    "Idwal in Gwynedd and the grandsons of Einion ab Owain in Deheubarth; in 1039 Iago was slain by his own men and "
    "Gruffudd, only son of Llywelyn ap Seisyll, stepped into the place his father had filled with such distinction; "
    "Walter Map tells how the young Gruffudd, overhearing a cook say that one piece of beef always rose to the top of "
    "the cauldron, took it as a sign of his own future and became a bold warrior; Map also tells how, when Gruffudd "
    "and King Edward met by the Severn, Gruffudd waded into the water and carried the king ashore on his shoulders; "
    "in 1039 Gruffudd became king of Gwynedd and Powys and fell upon a Mercian army at Rhyd y Groes on the Severn, a "
    "ford near Welshpool which Lloyd placed near Gungrog and Cefn Digoll, killing its leader Edwin, brother of Earl "
    "Leofric, a stroke that made him the terror of the border.",
    "Wedi ‘gyrfaoedd fel seren wib’ Llywelyn ap Seisyll a Rhydderch ab Iestyn dychwelodd yr hen linachau, Iago ab "
    "Idwal yng Ngwynedd ac wyrion Einion ab Owain yn Neheubarth; yn 1039 lladdwyd Iago gan ei wŷr ei hun a chamodd "
    "Gruffudd, unig fab Llywelyn ap Seisyll, i’r lle a lanwodd ei dad mor nodedig; mae Walter Map yn adrodd sut y "
    "clywodd y Gruffudd ifanc gogydd yn dweud bod un darn o gig eidion yn codi i ben y crochan bob tro, a’i gymryd "
    "yn arwydd o’i ddyfodol ei hun a dod yn rhyfelwr eofn; dywed Map hefyd, pan gyfarfu Gruffudd a’r Brenin Edward "
    "ger Hafren, i Ruffudd gerdded i’r dŵr a chario’r brenin i’r lan ar ei ysgwyddau; yn 1039 daeth Gruffudd yn "
    "frenin Gwynedd a Phowys ac ymosod ar fyddin Fersaidd yn Rhyd y Groes ar Hafren, rhyd ger y Trallwng a osodai "
    "Lloyd ger Gungrog a Chefn Digoll, gan ladd ei harweinydd Edwin, brawd yr Iarll Leofric, ergyd a’i gwnaeth yn "
    "arswyd y gororau."),
   _L2)

_c("f26a-lloyd2-carn", _LL, "A History of Wales, vol. II, chapter XII (pp. 383–384, 393)", _LLOYD,
   ("In 1081 Rhys ap Tewdwr, king of Deheubarth, had taken refuge in the church of St Davids; Gruffudd ap Cynan "
    "joined him at Porth Clais with troops from Ireland, and the host marched out from St Davids with the solemn "
    "blessing of Bishop Sulien and his clergy to the victory of Mynydd Carn, which firmly set Rhys on his throne; in "
    "the same year William the Conqueror made his one visit to Wales, as far as St Davids, a pilgrimage, by the "
    "account of the monks of St Davids, made out of respect for the memory of their saint.",
    "Yn 1081 roedd Rhys ap Tewdwr, brenin Deheubarth, wedi ceisio nawdd yn eglwys Tyddewi; ymunodd Gruffudd ap Cynan "
    "ag ef ym Mhorth Clais gyda milwyr o Iwerddon, ac aeth y llu allan o Dyddewi dan fendith ddwys yr Esgob Sulien "
    "a’i glerigwyr i fuddugoliaeth Mynydd Carn, a osododd Rhys yn gadarn ar ei orsedd; yn yr un flwyddyn gwnaeth "
    "Gwilym Goncwerwr ei unig ymweliad â Chymru, hyd at Dyddewi, pererindod, yn ôl hanes mynachod Tyddewi, o barch "
    "i goffadwriaeth eu sant."),
   _L2)

_c("f26a-lloyd2-cistercian", _LL, "A History of Wales, vol. II, chapter XV (pp. 594, 600)", _LLOYD,
   ("An early rule of the Cistercians said their houses should not be built near cities, castles or villages but "
    "far from the concourse of men, and no description could be truer of Cwm Hir, ‘hidden in a mountain glen in "
    "Maelienydd’; these monks were no allies of the Norman conqueror but sought the solitudes of Wales to save their "
    "souls, and the Welsh came to love them; on 1 August 1176 the community of Cwm Hir was restored to its seat on "
    "the Clywedog, and the death of an abbot Meurig in 1184 shows that there, as elsewhere, the Welsh element was in "
    "the ascendant.",
    "Dywedai rheol gynnar y Sistersiaid na ddylid codi eu tai ger dinasoedd, cestyll na phentrefi ond ymhell o "
    "dyrfa dynion, ac ni allai’r disgrifiad fod yn fwy gwir am Gwm Hir, ‘yn guddiedig mewn glyn mynyddig ym "
    "Maelienydd’; nid cynghreiriaid y concwerwr Normanaidd oedd y mynachod hyn ond ceisient unigeddau Cymru i achub "
    "eu heneidiau, a daeth y Cymry i’w caru; ar 1 Awst 1176 adferwyd cymuned Cwm Hir i’w chartref ar y Clywedog, ac "
    "mae marw abad o’r enw Meurig yn 1184 yn dangos mai’r elfen Gymreig oedd ar y blaen yno, fel mewn mannau eraill."),
   _L2)

_c("f26a-lloyd2-kerry", _LL, "A History of Wales, vol. II, chapter XVIII (p. 668)", _LLOYD,
   ("In the Kerry campaign of 1228 the Welsh had the help of the country folk, including the men of Cwm Hir’s grange "
    "at Gwern y Gof, who had their house burnt to the ground by the English for their pains; the king’s army failed, "
    "Kerry was restored to Welsh rule and the half-built castle the justiciar had called ‘Hubert’s Folly’ was razed; "
    "Cwm Hir held, as part of its first endowment, lands at Gwern y Gof, Caeliber, Gwenrhiw and Bahaithlon, which "
    "formed its grange in the lordship of Kerry.",
    "Yn ymgyrch Ceri yn 1228 cafodd y Cymry gymorth gwerin y wlad, gan gynnwys gwŷr grange Cwm Hir yng Ngwern y Gof, "
    "a gafodd eu tŷ wedi’i losgi i’r llawr gan y Saeson am eu trafferth; methodd byddin y brenin, adferwyd Ceri i "
    "lywodraeth Gymreig a chwalwyd y castell hanner-adeiledig a alwodd yr ustus yn ‘Ffolineb Hubert’; daliai Cwm Hir, "
    "yn rhan o’i waddol cyntaf, diroedd yng Ngwern y Gof, Caeliber, Gwenrhiw a Bahaithlon, a ffurfiai ei grange yn "
    "arglwyddiaeth Ceri."),
   _L2)

_c("f26a-lloyd2-1274", _LL, "A History of Wales, vol. II, chapter XX (p. 746)", _LLOYD,
   ("Llywelyn ap Gruffudd was on the best of terms with the religious orders: in 1274 the abbots of Whitland, Strata "
    "Florida, Cwm Hir, Strata Marcella, Aberconwy, Cymer and Valle Crucis joined in his defence and assured the pope "
    "that he was a prominent and vigorous champion of their order; he gave Aberconwy the royal chapels of Llanbadrig "
    "and Llanbeblig, attached to his courts of Cemais and Caernarfon.",
    "Roedd Llywelyn ap Gruffudd ar delerau rhagorol â’r urddau crefyddol: yn 1274 ymunodd abadau Hendy-gwyn, Ystrad "
    "Fflur, Cwm Hir, Ystrad Marchell, Aberconwy, Cymer a Glyn-y-groes i’w amddiffyn gan sicrhau’r pab ei fod yn "
    "bencampwr amlwg ac egnïol i’w hurdd; rhoes i Aberconwy gapeli brenhinol Llanbadrig a Llanbeblig, a berthynai i’w "
    "lysoedd yng Nghemais a Chaernarfon."),
   _L2)

_c("f26a-lloyd2-aber", _LL, "A History of Wales, vol. II, chapter XVIII (pp. 671, 686)", _LLOYD,
   ("Aber was the royal seat of the commote of Arllechwedd Uchaf, in Siwan’s day becoming a favourite residence of "
    "the princes of Gwynedd; Lloyd warns against the notion that Llywelyn’s court was always at Aber, for the prince "
    "moved between his courts.",
    "Aber oedd llys brenhinol cwmwd Arllechwedd Uchaf, ac yn nydd Siwan roedd yn dod yn hoff breswylfa i dywysogion "
    "Gwynedd; mae Lloyd yn rhybuddio rhag y syniad fod llys Llywelyn yn Aber bob amser, gan fod y tywysog yn symud "
    "rhwng ei lysoedd."),
   _L2)

_c("f26a-lloyd2-john1211", _LL, "A History of Wales, vol. II, chapter XVII (pp. 634–635)", _LLOYD,
   ("In July 1211 King John set out again from Oswestry and made for the mouth of the Conwy, driving Llywelyn into "
    "the wilds of Arllechwedd; at Aber he turned on Bishop Robert of Bangor, who had refused to meet an excommunicated "
    "king, sending troops who set fire to Bangor and seized the bishop in his robes at the high altar of his "
    "cathedral.",
    "Ym mis Gorffennaf 1211 cychwynnodd y Brenin John eto o Groesoswallt gan anelu am aber Conwy, a gyrru Llywelyn "
    "i anialwch Arllechwedd; yn Aber trodd ar yr Esgob Robert o Fangor, a wrthodasai gyfarfod â brenin "
    "esgymun, gan anfon milwyr a roes Fangor ar dân a chipio’r esgob yn ei wisgoedd wrth allor uchel ei eglwys "
    "gadeiriol."),
   _L2)

_c("f26a-lloyd2-pope", _LL, "A History of Wales, vol. II, chapter XIX (pp. 701–702)", _LLOYD,
   ("In a bold stroke of policy that shows a mind of some originality, Dafydd ap Llywelyn appealed to Pope Innocent "
    "IV against the king; the abbots of Cymer and Aberconwy, as papal commissioners, summoned Henry to the border "
    "church of Caerwys to answer the charge of casting aside arbitration for war in 1241; the king’s envoy came back "
    "in 1245 with a new document moving the case into English hands.",
    "Mewn ergyd feiddgar o bolisi sy’n dangos meddwl gwreiddiol, apeliodd Dafydd ap Llywelyn at y Pab Innocent IV yn "
    "erbyn y brenin; gwysiodd abadau Cymer ac Aberconwy, fel comisiynwyr y pab, Harri i eglwys Caerwys ar y ffin i "
    "ateb y cyhuddiad o daflu cyflafareddu o’r neilltu er mwyn rhyfel yn 1241; daeth cennad y brenin yn ôl yn 1245 "
    "gyda dogfen newydd yn symud yr achos i ddwylo Seisnig."),
   _L2)

_c("f26a-lloyd2-benfras", _LL, "A History of Wales, vol. II, chapter XIX (p. 706)", _LLOYD,
   ("Lloyd’s verdict on Dafydd ap Llywelyn: during his brief reign he showed himself, in courage, prudence and "
    "leadership, no unworthy son of the great Llywelyn; the chronicler mourned the loss of the ‘buckler of Wales’ "
    "(‘clipeus Wallie’), and Dafydd Benfras’s elegy, in Lloyd’s translation, ends: ‘The hand that last year kept the "
    "pass of Aberconwy’.",
    "Barn Lloyd am Ddafydd ap Llywelyn: yn ystod ei deyrnasiad byr dangosodd ei hun, mewn dewrder, pwyll ac "
    "arweiniad, yn fab nid annheilwng i Lywelyn Fawr; galarodd y croniclwr am golli ‘tarian Cymru’ (‘clipeus "
    "Wallie’), a cheir yn Lloyd gyfieithiad o farwnad Dafydd Benfras sy’n cloi â’r llaw a gadwodd fwlch Aberconwy "
    "y llynedd."),
   _L2)

_c("f26a-lloyd2-woodstock", _LL, "A History of Wales, vol. II, chapter XIX (pp. 706–708)", _LLOYD,
   ("Wise counsellors, perhaps among them Ednyfed Fychan, persuaded Owain and Llywelyn, sons of Gruffudd, to divide "
    "Gwynedd between them; in 1246 Nicholas de Meules led an army from the south across the Dyfi to Degannwy; on 30 "
    "April 1247 the young princes agreed terms with the king at Woodstock, recognised as rulers of Gwynedd above "
    "Conwy but giving up the Four Cantrefs of the Middle Country, Rhos, Rhufoniog, Tegeingl and Dyffryn Clwyd; Lloyd "
    "called it a painful humiliation, but necessary if the main body of the land was to keep its independent life, "
    "and ‘the ruthless surgery was ultimately followed by a complete recovery of strength’; the king held the Middle "
    "Country with its strong castles of Diserth and Degannwy.",
    "Perswadiodd cynghorwyr doeth, Ednyfed Fychan efallai yn eu plith, Owain a Llywelyn, meibion Gruffudd, i rannu "
    "Gwynedd rhyngddynt; yn 1246 arweiniodd Nicholas de Meules fyddin o’r de dros y Ddyfi i Ddegannwy; ar 30 Ebrill "
    "1247 cytunodd y tywysogion ifanc ar delerau â’r brenin yn Woodstock, gan eu cydnabod yn llywodraethwyr Gwynedd "
    "uwch Conwy ond yn ildio Pedwar Cantref y Berfeddwlad, Rhos, Rhufoniog, Tegeingl a Dyffryn Clwyd; galwodd Lloyd "
    "hyn yn gywilydd poenus, ond yn angenrheidiol os oedd prif gorff y wlad i gadw ei fywyd annibynnol, ac i’r "
    "llawdriniaeth lem gael ei dilyn yn y pen draw gan adferiad llwyr o nerth; daliai’r brenin y Berfeddwlad gyda’i "
    "chestyll cryf yn Niserth a Degannwy."),
   _L2)

_c("f26a-lloyd2-1257", _LL, "A History of Wales, vol. II, chapter XX (pp. 722–723)", _LLOYD,
   ("In 1257 Henry III was at Degannwy from 26 August to 4 September but did not venture beyond it; after waiting in "
    "vain for help from Ireland he withdrew ‘ingloriously’ to Chester, with Llywelyn hanging upon the skirts of his "
    "army; it was the king’s last invasion of Wales and the most unprofitable.",
    "Yn 1257 roedd Harri III yn Negannwy o 26 Awst hyd 4 Medi ond ni fentrodd y tu hwnt iddi; wedi aros yn ofer am "
    "gymorth o Iwerddon ciliodd yn ddi-glod i Gaer, gyda Llywelyn yn hongian wrth gwt ei fyddin; dyna ymgyrch olaf y "
    "brenin i Gymru a’r fwyaf di-fudd."),
   _L2)

_c("f26a-lloyd2-1263", _LL, "A History of Wales, vol. II, chapter XX (pp. 732–733)", _LLOYD,
   ("In 1263 both parties in England pressed Llywelyn for a truce to save Degannwy; it was agreed that the castle be "
    "revictualled, but the compact was not carried out, and on 28 September the garrison, brought to the direst straits "
    "by famine, threw open their gates, so that not a foot of land remained to the Lord Edward in north Wales; the "
    "fall of Degannwy, after that of Diserth, had its share in changing the balance of parties in England.",
    "Yn 1263 pwysodd y ddwy blaid yn Lloegr ar Lywelyn am gadoediad i achub Degannwy; cytunwyd i ail-lenwi’r castell "
    "â bwyd, ond ni chadwyd y cytundeb, ac ar 28 Medi agorodd y garsiwn, a newyn wedi’u dwyn i’r cyfyngder eithaf, "
    "eu pyrth, fel nad oedd troedfedd o dir yn aros i’r Arglwydd Edward yng ngogledd Cymru; bu i gwymp Degannwy, ar ôl "
    "cwymp Diserth, ei ran yn newid cydbwysedd y pleidiau yn Lloegr."),
   _L2)

_c("f26a-lloyd2-1278", _LL, "A History of Wales, vol. II, chapter XX (pp. 760–761)", _LLOYD,
   ("Straight after the treaty of 1277 Edward remitted the war indemnity of 50,000 marks and the yearly render of "
    "1,000 marks for Anglesey; on 4 January 1278 the king was asking what dower Llywelyn meant to give Eleanor; the "
    "quiet summer of 1278 and a meeting with the prince near Rhuddlan in September (the king was at Rhuddlan from 8 "
    "to 12 September) showed him he had nothing to fear; on 13 October the marriage took place in Worcester Cathedral "
    "before the king, the queen and a brilliant gathering of magnates; Edward bore the cost of the festivities and "
    "carried the bride’s luggage as far as Oswestry.",
    "Yn syth wedi cytundeb 1277 maddeuodd Edward yr iawndal rhyfel o 50,000 marc a’r tâl blynyddol o 1,000 marc am "
    "Fôn; ar 4 Ionawr 1278 roedd y brenin yn holi pa waddol y bwriadai Llywelyn ei roi i Elinor; dangosodd haf "
    "tawel 1278 a chyfarfod â’r tywysog ger Rhuddlan ym mis Medi (roedd y brenin yn Rhuddlan o 8 hyd 12 Medi) nad "
    "oedd ganddo ddim i’w ofni; ar 13 Hydref bu’r briodas yn Eglwys Gadeiriol Caerwrangon gerbron y brenin, y "
    "frenhines a chynulliad disglair o fawrion; talodd Edward am y dathlu a chario paciau’r briodferch hyd "
    "Groesoswallt."),
   _L2)

_c("f26a-lloyd2-1282", _LL, "A History of Wales, vol. II, chapter XX (pp. 761–764)", _LLOYD,
   ("The final breach came suddenly, and Edward was taken by surprise at Devizes by news of the outbreak of March "
    "1282; the cause was the oppressive rule of royal officials in the lands taken from Llywelyn, and the prince was "
    "drawn into the field less by his own wrongs than by those of his former subjects; Dafydd took Hawarden on the "
    "eve of Palm Sunday and the chieftains of the south attacked Aberystwyth, Llandovery and Carreg Cennen; Eleanor "
    "died in childbirth in June in the midst of the conflict and was buried at Llanfaes; Gruffudd ab yr Ynad Coch "
    "lamented the prince; ‘it was for a far distant generation to see that the last Prince had not lived in vain, "
    "but by his life-work had helped to build solidly the enduring fabric of Welsh nationality’.",
    "Daeth y rhwyg terfynol yn sydyn, a synnwyd Edward yn Devizes gan newydd y codiad ym mis Mawrth 1282; yr achos "
    "oedd gormes swyddogion y brenin yn y tiroedd a gymerwyd oddi ar Lywelyn, a thynnwyd y tywysog i’r maes yn llai "
    "gan ei gamweddau ei hun na chan rai ei hen ddeiliaid; cipiodd Dafydd Benarlâg ar noswyl Sul y Blodau ac "
    "ymosododd penaethiaid y de ar Aberystwyth, Llanymddyfri a Charreg Cennen; bu Elinor farw wrth eni plentyn ym "
    "mis Mehefin ynghanol y rhyfel a’i chladdu yn Llan-faes; galarodd Gruffudd ab yr Ynad Coch am y tywysog; ‘roedd "
    "i genhedlaeth bell weld nad yn ofer y bu fyw’r Tywysog olaf, ond iddo drwy waith ei oes helpu i adeiladu’n "
    "gadarn wead parhaol cenedligrwydd Cymru’ (yn ôl geiriau Lloyd)."),
   _L2)

# ---------------------------------------------------------------- DWB
_c("f26a-dwb-jphillips", _DS, "PHILLIPS, JOHN (1810–1867), Calvinistic Methodist minister and first principal of the Normal College, Bangor", _DWB,
   ("Born in 1810 at Pontrhydfendigaid; in 1843 he was appointed representative of the British and Foreign Schools "
    "Society for North Wales at the suggestion of Sir Hugh Owen; he moved to Bangor in 1847 and worked unstintingly "
    "to convince his countrymen of the need to build schools and to give them competent teachers; it was mainly "
    "through him that the training college was set up at Bangor: the building cost about £13,000, the government gave "
    "only £2,000, and Phillips collected the other £11,000; when the college opened in August 1863 he was elected its "
    "first principal; he died on 9 October 1867.",
    "Ganed yn 1810 ym Mhontrhydfendigaid; yn 1843 fe’i penodwyd yn gynrychiolydd y Gymdeithas Ysgolion Brutanaidd a "
    "Thramor yng Ngogledd Cymru ar awgrym Syr Hugh Owen; symudodd i Fangor yn 1847 a gweithio’n ddiflino i "
    "argyhoeddi ei gyd-wladwyr o’r angen i godi ysgolion a rhoi athrawon cymwys iddynt; drwyddo ef yn bennaf y "
    "sefydlwyd y coleg hyfforddi ym Mangor: costiodd yr adeilad tua £13,000, rhoes y llywodraeth £2,000 yn unig, a "
    "chasglodd Phillips yr £11,000 arall; pan agorodd y coleg ym mis Awst 1863 fe’i hetholwyd yn brifathro cyntaf; "
    "bu farw ar 9 Hydref 1867."),
   "https://biography.wales/article/s-PHIL-JOH-1810")

_c("f26a-dwb-tcedwards", _DS, "EDWARDS, THOMAS CHARLES (1837–1900), minister, exegete and preacher", _DWB,
   ("First principal of the University College of Wales, Aberystwyth (1872–91); born at Bala on 22 September 1837, "
    "son of Lewis Edwards; a scholar of Lincoln College, Oxford, with first-class honours; minister in Liverpool "
    "1866–72; the college’s early years were hard, through shortage of money until 1888, a fire in 1885 and the "
    "opening of the colleges at Bangor and Cardiff; the verdict quoted: ‘If it is no exaggeration to say that without "
    "Sir Hugh Owen the University College of Wales would never have been established, it is certainly less to say "
    "that it would never have reached its twentieth birthday but for Thomas Charles Edwards’.",
    "Prifathro cyntaf Coleg Prifysgol Cymru, Aberystwyth (1872–91); ganed yn y Bala ar 22 Medi 1837, mab Lewis "
    "Edwards; ysgolor yng Ngholeg Lincoln, Rhydychen, gydag anrhydedd dosbarth cyntaf; gweinidog yn Lerpwl "
    "1866–72; caled fu blynyddoedd cynnar y coleg, oherwydd prinder arian hyd 1888, tân yn 1885 ac agor colegau "
    "Bangor a Chaerdydd; y dyfarniad a ddyfynnir: os nad gormodiaith yw dweud na fyddai Coleg Prifysgol Cymru wedi’i "
    "sefydlu heb Syr Hugh Owen, llai fyth yw dweud na fyddai wedi cyrraedd ei ugain oed oni bai am Thomas Charles "
    "Edwards."),
   "https://biography.wales/article/s-EDWA-CHA-1837")

_c("f26a-dwb-howen", _DS, "OWEN, Sir HUGH (1804–1881), educationist", _DWB,
   ("A clerk in the Poor Law Commission from 22 February 1836 and chief clerk from 1853, he kept the post when the "
    "commission’s work passed to the Local Government Board; in November 1843 he secured an agent of the British and "
    "Foreign Schools Society for North Wales, and on 17 March 1847 published another letter urging British schools "
    "for Wales; the North Wales Scholarship Association did valuable work until it was dissolved in 1894; he married "
    "Ann Wade, and his eldest son became Sir Hugh Owen, K.C.B., permanent secretary of the Local Government Board.",
    "Clerc yng Nghomisiwn Deddf y Tlodion o 22 Chwefror 1836 a phrif glerc o 1853, cadwodd y swydd pan aeth gwaith "
    "y comisiwn i Fwrdd y Llywodraeth Leol; ym mis Tachwedd 1843 sicrhaodd asiant i’r Gymdeithas Ysgolion Brutanaidd "
    "a Thramor yng Ngogledd Cymru, ac ar 17 Mawrth 1847 cyhoeddodd lythyr arall yn annog ysgolion Brutanaidd i "
    "Gymru; gwnaeth Cymdeithas Ysgoloriaethau Gogledd Cymru waith gwerthfawr nes ei diddymu yn 1894; priododd Ann "
    "Wade, a daeth ei fab hynaf yn Syr Hugh Owen, K.C.B., ysgrifennydd parhaol Bwrdd y Llywodraeth Leol."),
   "https://biography.wales/article/s-OWEN-HUG-1804")

_c("f26a-dwb-gwenallt", _DS, "JONES, DAVID JAMES (‘Gwenallt’; 1899–1968), poet, critic and scholar", _DWB,
   ("A pupil-teacher in 1916–17; his essay on Rhydcymerau appeared in the D. J. Williams presentation volume (ed. J. "
    "Gwyn Griffiths, 1965); he took his M.A. in 1929; he married Nel Edwards in 1937 and they had one daughter; his "
    "first fields of research were the lives of the saints and rhetoric in the bardic schools (Yr Areithiau Pros, "
    "1934), but he is best known as a literary historian of the nineteenth century, with Detholiad o ryddiaith "
    "Gymraeg R. J. Derfel (1945), Bywyd a Gwaith Islwyn (1948) and Y Storm (1954); he edited Taliesin to 1964 (vol. "
    "9); his awdl ‘Y Sant’, though judged the best at the Treorchy National Eisteddfod of 1928, was not awarded the "
    "chair; as his response to materialistic, industrial society and to the crisis in Wales grew more intense, his "
    "style became ever more uncompromising and rougher; the novel Ffwrneisiau (1982) draws on his boyhood in the "
    "Swansea valley.",
    "Disgybl-athro yn 1916–17; ymddangosodd ei ysgrif ar Rydcymerau yng nghyfrol deyrnged D. J. Williams (gol. J. "
    "Gwyn Griffiths, 1965); cymerodd ei M.A. yn 1929; priododd Nel Edwards yn 1937 a bu iddynt un ferch; bucheddau’r "
    "saint a rhethreg ysgolion y beirdd oedd ei feysydd ymchwil cyntaf (Yr Areithiau Pros, 1934), ond fel hanesydd "
    "llên y bedwaredd ganrif ar bymtheg yr adwaenir ef orau, gyda Detholiad o ryddiaith Gymraeg R. J. Derfel (1945), "
    "Bywyd a Gwaith Islwyn (1948) a Y Storm (1954); golygodd Taliesin hyd 1964 (cyf. 9); er i’w awdl ‘Y Sant’ gael "
    "ei barnu’n orau yn Eisteddfod Genedlaethol Treorci 1928, ni chafodd y gadair; wrth i’w ymateb i gymdeithas "
    "faterol, ddiwydiannol ac i’r argyfwng yng Nghymru ddwysáu aeth ei arddull yn fwyfwy digyfaddawd a garw; mae’r "
    "nofel Ffwrneisiau (1982) yn tynnu ar ei fachgendod yng Nghwm Tawe."),
   "https://biography.wales/article/s2-JONE-JAM-1899")

_c("f26a-dwb-brunt", _DS, "BRUNT, Sir DAVID (1886–1965), meteorologist and vice-president of the Royal Society", _DWB,
   ("In 1904 he won a distinction in additional mathematics at Higher School Certificate level and a county "
    "exhibition of £30 a year for three years, then the top entrance scholarship of £40 for the same period at "
    "Aberystwyth; after the war he entered the Meteorological Office, which in 1921 became part of the Air Ministry; "
    "two years after leaving his chair he was elected a Fellow of Imperial College; his books were Combination of "
    "observations (1917), Meteorology (1928), Physical and dynamical meteorology (1934), Weather science for "
    "everybody (1936) and Weather study (1942); president of the Royal Meteorological Society 1942–44, with its Buchan "
    "prize and Symons gold medal; president of the Physical Society 1945–47; chairman of the British Gliding "
    "Association 1935–46 and of the Electricity Supply Research Council 1952–59; Sc.D. of Cambridge in 1940 and "
    "honorary D.Sc. of London in 1960.",
    "Yn 1904 enillodd ragoriaeth mewn mathemateg ychwanegol ar lefel Tystysgrif Ysgol Uwch ac arddangosfa sirol o "
    "£30 y flwyddyn am dair blynedd, ac yna brif ysgoloriaeth fynediad o £40 am yr un cyfnod yn Aberystwyth; wedi’r "
    "rhyfel aeth i’r Swyddfa Feteorolegol, a ddaeth yn rhan o’r Weinyddiaeth Awyr yn 1921; ddwy flynedd ar ôl gadael "
    "ei gadair etholwyd ef yn Gymrawd Coleg Imperial; ei lyfrau oedd Combination of observations (1917), Meteorology "
    "(1928), Physical and dynamical meteorology (1934), Weather science for everybody (1936) a Weather study (1942); "
    "llywydd y Gymdeithas Feteorolegol Frenhinol 1942–44, gyda’i gwobr Buchan a’i medal aur Symons; llywydd y "
    "Gymdeithas Ffiseg 1945–47; cadeirydd Cymdeithas Gleidio Prydain 1935–46 a Chyngor Ymchwil y Cyflenwad Trydan "
    "1952–59; Sc.D. Caergrawnt yn 1940 a D.Sc. er anrhydedd Llundain yn 1960."),
   "https://biography.wales/article/s2-BRUN-DAV-1886")

_c("f26a-dwb-rhys", _DS, "RHYS ap GRUFFYDD or ‘Syr RHYS’ (died 1356), nobleman", _DWB,
   ("The wealthiest and most influential of the native gentry of the fourteenth century, with estates centred on "
    "Llansadwrn in Cantref Mawr; in the Scottish expeditions and afterwards the French campaigns he was the organiser "
    "of the native levies of south-west Wales, an active campaigner and the most prominent of the Welsh captains; he "
    "was knighted between June and November 1346, possibly after Crécy, at which battle he was present; he died at "
    "Carmarthen on 10 May 1356, a few months before Poitiers, and was buried there; his son was Sir Rhys the younger, "
    "and his line led in time to Sir Rhys ap Thomas; the poet Dafydd ap Gwilym, son of his maternal cousin, refers to "
    "Sir Rhys in a poem of about 1346, and Iolo Goch wrote a poem in his honour.",
    "Y cyfoethocaf a’r mwyaf dylanwadol o fonedd brodorol y bedwaredd ganrif ar ddeg, gyda’i stadau yn Llansadwrn "
    "yn y Cantref Mawr; yn ymgyrchoedd yr Alban ac wedyn rhyfeloedd Ffrainc ef oedd trefnydd mintai brodorol "
    "de-orllewin Cymru, ymgyrchwr gweithgar ac amlycaf o gapteiniaid Cymru; urddwyd ef yn farchog rhwng Mehefin a "
    "Thachwedd 1346, efallai ar ôl Crécy, lle bu’n bresennol; bu farw yng Nghaerfyrddin ar 10 Mai 1356, ychydig "
    "fisoedd cyn Poitiers, a’i gladdu yno; ei fab oedd Syr Rhys yr ieuengaf, ac arweiniodd ei linach maes o law at "
    "Syr Rhys ap Thomas; cyfeiria’r bardd Dafydd ap Gwilym, mab cefnder iddo ar ochr ei fam, at Syr Rhys mewn cerdd o "
    "tua 1346, a chanodd Iolo Goch gerdd er clod iddo."),
   "https://biography.wales/article/s-RHYS-APG-1356")

# ---------------------------------------------------------------- Bartrum
_c("f26a-wcd-cynfarch", _WS, "Cynfarch Oer ap Meirchion Gul, in A Welsh Classical Dictionary", _WCD,
   ("Father of Urien Rheged in the genealogies; his wife was Nyfain ferch Brychan, mother of Urien and of Efrddyl; a "
    "triad (TYP 70, Peniarth 50) says Nyfain bore twins, Urien and Efrddyl, one of the ‘Three Fair Womb-Burdens’ of "
    "the Isle of Britain, while the Peniarth 47 version makes it triplets, Urien, Llew and Arawn; the Hanesyn Hen "
    "tract gives him four sons, Llew, Arawn, Urien and Anarawn, ‘archesgob Llydaw’; he was also the father of "
    "Enynny; Cynfarch is unknown in Welsh tradition except as a link in the genealogies, but his descendants were "
    "known as the Cynferchyn, and the Three Hundred Swords of the Cynferchyn belong to his grandson Owain ab Urien in "
    "the text of Owain and Luned.",
    "Tad Urien Rheged yn yr achau; ei wraig oedd Nyfain ferch Brychan, mam Urien ac Efrddyl; dywed triawd (TYP 70, "
    "Peniarth 50) i Nyfain esgor ar efeilliaid, Urien ac Efrddyl, un o ‘Dri Gwyndorllwyth’ Ynys Prydain, tra gwna "
    "fersiwn Peniarth 47 hwy’n dripledi, Urien, Llew ac Arawn; rhydd tract Hanesyn Hen bedwar mab iddo, Llew, "
    "Arawn, Urien ac Anarawn, ‘archesgob Llydaw’; ef hefyd oedd tad Enynny; nid adwaenir Cynfarch yn nhraddodiad "
    "Cymru ond fel dolen yn yr achau, ond gelwid ei ddisgynyddion yn Gynferchyn, a pherthyn Trichant Cleddyf y "
    "Cynferchyn i’w ŵyr Owain ab Urien yn nhestun Owain a Luned."),
   _WCDU)

_c("f26a-wcd-arawn", _WS, "Arawn ap Cynfarch, in A Welsh Classical Dictionary", _WCD,
   ("Named among the sons of Cynfarch in Hanesyn Hen; when Brut y Brenhinedd was made, the Welsh translators, knowing "
    "the tradition that Urien had brothers Llew and Arawn, set them in Geoffrey’s story, so that Brut Dingestow has "
    "‘Araun uab Kynuarch urenhin Yscothlond’, Arawn son of Cynfarch, king of Scotland (Rachel Bromwich).",
    "Fe’i henwir ymhlith meibion Cynfarch yn Hanesyn Hen; pan luniwyd Brut y Brenhinedd, gosododd y cyfieithwyr "
    "Cymraeg, a wyddai’r traddodiad fod gan Urien frodyr o’r enw Llew ac Arawn, hwy yn stori Sieffre, fel bod gan "
    "Frut Dingestow ‘Araun uab Kynuarch urenhin Yscothlond’ (Rachel Bromwich)."),
   _WCDU)

_c("f26a-wcd-efrddyl", _WS, "Efrddyl ferch Cynfarch, in A Welsh Classical Dictionary", _WCD,
   ("Daughter of Cynfarch by Nyfain ferch Brychan, twin sister of Urien Rheged, wife of Eliffer Gosgorddfawr and "
    "mother of the triplets Gwrgi, Peredur and Ceindrech Benasgell; she is named in two stanzas of the Llywarch Hen "
    "poetry on the death of her brother, one translated by Ifor Williams: ‘Sad is Efrddyl because of her loss "
    "tonight / And because of the fate ordained her. / At Aber Lleu her brother was slain.’",
    "Merch Cynfarch o Nyfain ferch Brychan, gefeilles Urien Rheged, gwraig Eliffer Gosgorddfawr a mam y tripledi "
    "Gwrgi, Peredur a Cheindrech Benasgell; fe’i henwir mewn dau englyn o ganu Llywarch Hen am farw ei brawd, a "
    "gyfieithwyd un ohonynt gan Ifor Williams: ‘Sad is Efrddyl because of her loss tonight / And because of the fate "
    "ordained her. / At Aber Lleu her brother was slain.’"),
   _WCDU)

_c("f26a-wcd-enynny", _WS, "Enynny ferch Cynfarch, in A Welsh Classical Dictionary", _WCD,
   ("In the Life of St Cadog she is Enhinti, and later Henninni daughter of Cynfarch ap Meirchion, mother of the "
    "Meurig who was ‘given’ to Cadog as a king; Jesus College MS 20 calls her Emminni daughter of Cynfarch and mother "
    "of Meurig, and another passage suggests that her husband was Caradog Freichfras.",
    "Ym Muchedd Sant Cadog hi yw Enhinti, ac wedyn Henninni ferch Cynfarch ap Meirchion, mam y Meurig a ‘roddwyd’ i "
    "Gadog yn frenin; geilw llawysgrif Coleg Iesu 20 hi’n Emminni ferch Cynfarch a mam Meurig, ac mae darn arall yn "
    "awgrymu mai Caradog Freichfras oedd ei gŵr."),
   _WCDU)

_c("f26a-wcd-brude", _WS, "Beli ap Neithon and Brude son of Bile, in A Welsh Classical Dictionary", _WCD,
   ("Beli ap Neithon, king of Strathclyde, father of Owain, is almost certainly the Bile who was father of Brude, king "
    "of the Picts from 672 to 693; a verse in the Irish Life of Adomnán makes Brude’s father a king of Ail Cluaithe, "
    "Dumbarton; Pictish succession normally passed through the sister’s son, and Brude’s mother was probably a "
    "sister of Talargan, king of the Picts (653–657), son of Eanfrith of Bernicia; when Brude defeated Ecgfrith at "
    "Dunnichen in 685 he was fighting for ‘the heritage of his grandfather’; Owain was his half-brother by a different "
    "mother.",
    "Mae Beli ap Neithon, brenin Ystrad Clud, tad Owain, bron yn sicr yr un â’r Bile a oedd yn dad i Brude, brenin y "
    "Pictiaid o 672 hyd 693; gwna pennill ym Muchedd Wyddeleg Adomnán dad Brude yn frenin Ail Cluaithe, Dumbarton; "
    "âi olyniaeth y Pictiaid fel arfer drwy fab y chwaer, ac mae’n debyg mai chwaer i Talargan, brenin y Pictiaid "
    "(653–657), mab Eanfrith o Fernicia, oedd mam Brude; pan drechodd Brude Ecgfrith yn Dunnichen yn 685 roedd yn "
    "ymladd dros ‘etifeddiaeth ei daid’; hanner brawd iddo o fam wahanol oedd Owain."),
   _WCDU)

_c("f26a-wcd-neithon", _WS, "Neithon ap Gwyddno and Dyfnwal Hen ap Cynwyd, in A Welsh Classical Dictionary", _WCD,
   ("Neithon ap Gwyddno, of the line of the kings of Strathclyde, was father of Beli and grandfather of Owain; Molly "
    "Miller suggested he was the same as the Pictish king Nechtan II (c. 594–614); the line went back through "
    "Gwyddno to Dyfnwal Hen ap Cynwyd, whose sons in the Harleian genealogies were Gwyddno, Clynog and Cynfelyn; later "
    "writers almost always made Dyfnwal Hen a son of Ednyfed ap Macsen Wledig.",
    "Roedd Neithon ap Gwyddno, o linach brenhinoedd Ystrad Clud, yn dad i Beli ac yn daid i Owain; awgrymodd Molly "
    "Miller mai ef oedd y brenin Pictaidd Nechtan II (tua 594–614); âi’r llinach yn ôl drwy Wyddno at Ddyfnwal Hen ap "
    "Cynwyd, a’i feibion yn achau Harley oedd Gwyddno, Clynog a Chynfelyn; bron bob amser gwnâi awduron diweddarach "
    "Ddyfnwal Hen yn fab i Ednyfed ap Macsen Wledig."),
   _WCDU)

_c("f26a-wcd-gwriad", _WS, "Gwriad, king of Strathclyde (d. 658), in A Welsh Classical Dictionary", _WCD,
   ("Owain ap Beli seems to have been followed by a king named Gwriad, whose death the Annals of Ulster record as ‘Mors "
    "Gureit regis Alochluaithe’, the king of Alclud, Dumbarton on the Clyde; he does not appear in the Harleian "
    "pedigree of the kings of Strathclyde and seems not to have been of the royal line; in the twelfth century the "
    "poet Cynddelw remembered him in his elegy on Cadwallon ap Madog as ‘the renowned ruler of Clud and Aeron’.",
    "Ymddengys mai brenin o’r enw Gwriad a ddilynodd Owain ap Beli, a chofnoda Annals of Ulster ei farw fel ‘Mors "
    "Gureit regis Alochluaithe’, brenin Alclud, Dumbarton ar Clud; nid yw yn ach Harley brenhinoedd Ystrad Clud ac "
    "ymddengys nad oedd o’r llinach frenhinol; yn y ddeuddegfed ganrif cofiodd y bardd Cynddelw ef yn ei farwnad i "
    "Gadwallon ap Madog fel ‘Priodawr clodvawr Clud ac Aeron’."),
   _WCDU)

_c("f26a-wcd-dyfnwal", _WS, "Dyfnwal ab Owain, king of Strathclyde (d. 975), in A Welsh Classical Dictionary", _WCD,
   ("Dyfnwal ab Owain, Domnall mac Eogain, succeeded his father as king of Strathclyde about 962; he is probably the "
    "Dufnal among the lesser kings said to have rowed Edgar on the Dee in 973; the Annals of Ulster record that "
    "Domnall son of Eogan, king of the Britons, died on pilgrimage, and Brut y Tywysogion (Peniarth 20) says "
    "‘Dwnwallon, king of Strathclyde, went to Rome’; the line of Owain ap Dyfnwal ap Tewdwr (born about 730), father "
    "of Rhydderch, also stands in the Harleian genealogy of the kings of Strathclyde.",
    "Olynodd Dyfnwal ab Owain, Domnall mac Eogain, ei dad yn frenin Ystrad Clud tua 962; mae’n debyg mai ef yw’r "
    "Dufnal ymhlith y mân frenhinoedd y dywedir iddynt rwyfo Edgar ar afon Dyfrdwy yn 973; cofnoda Annals of Ulster "
    "i Domnall fab Eogan, brenin y Brythoniaid, farw ar bererindod, a dywed Brut y Tywysogion (Peniarth 20) i "
    "Ddwnwallon, brenin Ystrad Clud, fynd i Rufain; saif llinach Owain ap Dyfnwal ap Tewdwr (a aned tua 730), tad "
    "Rhydderch, hefyd yn ach Harley brenhinoedd Ystrad Clud."),
   _WCDU)

# ---------------------------------------------------------------- others
_c("f26a-aberfan-tech", ("Welsh Office, 1969", "Y Swyddfa Gymreig, 1969"),
   "A Selection of Technical Reports Submitted to the Aberfan Tribunal (HMSO, 1969)",
   ("Welsh Office; Item 1, ‘Geotechnical Investigation into the Causes and Circumstances of the Disaster of 21st "
    "October 1966’, by A. W. Bishop, J. N. Hutchinson, A. D. M. Penman and H. E. Evans",
    "Y Swyddfa Gymreig; Eitem 1, ymchwiliad geodechnegol i achosion ac amgylchiadau trychineb 21 Hydref 1966, gan A. "
    "W. Bishop, J. N. Hutchinson, A. D. M. Penman a H. E. Evans"),
   ("The foreword, signed by Edmund Davies, Harold Harding and Vernon Lawrence, with R. Lloyd Thomas as secretary, "
    "says the Tribunal set scientific investigations going under Professor A. W. Bishop of London University, while "
    "the Aberfan Parents’ and Residents’ Association engaged independent expert advisers of its own; seven reports "
    "were published; the geotechnical report found that Tip 7 had been unstable and sliding at intervals for years "
    "before the final failure, that a slip in the latter part of 1963 sent a flow of rubbish over 700 feet down the "
    "mountainside, that in the final slip some 140,000 cubic yards were deposited on the lower slopes and in the "
    "village, about 50,000 of them crossing the embankment, that some 320,000 cubic yards had been tipped in all, "
    "that the tip stood about 220 feet high from crest to toe in June 1965, and that the rise in water pressure "
    "followed heavy but not unusually high rainfall.",
    "Dywed y rhagair, a lofnodwyd gan Edmund Davies, Harold Harding a Vernon Lawrence, gyda R. Lloyd Thomas yn "
    "ysgrifennydd, i’r Tribiwnlys gychwyn ymchwiliadau gwyddonol dan yr Athro A. W. Bishop o Brifysgol Llundain, "
    "tra cyflogodd Cymdeithas Rhieni a Thrigolion Aberfan ei chynghorwyr arbenigol annibynnol ei hun; cyhoeddwyd saith "
    "adroddiad; canfu’r adroddiad geodechnegol fod Tomen 7 wedi bod yn ansefydlog ac yn llithro bob hyn a hyn am "
    "flynyddoedd cyn y methiant olaf, i lithriad yn rhan olaf 1963 anfon llif o rwbel dros 700 troedfedd i lawr y "
    "mynydd, i ryw 140,000 llathen giwbig gael eu taflu ar y llethrau isaf ac i’r pentref yn y llithriad olaf, tua "
    "50,000 ohonynt dros yr arglawdd, i ryw 320,000 llathen giwbig gael eu tipio i gyd, fod y domen tua 220 "
    "troedfedd o uchder o’r crib i’r troed ym Mehefin 1965, ac i’r codiad yng ngwasgedd y dŵr ddilyn glaw trwm ond "
    "nid anarferol o drwm."),
   "https://archive.org/details/op1268228-1001")

_c("f26a-cmhq-goch", ("Stacey, 1960", "Stacey, 1960"),
   "The Victory Campaign: The Operations in North-West Europe, 1944–1945, chapter XVIII, ‘The Battle of the Rhineland, Part I’ (pp. 488–489)",
   ("C. P. Stacey, Official History of the Canadian Army in the Second World War, vol. III (Ottawa, 1960)",
    "C. P. Stacey, hanes swyddogol Byddin Canada yn yr Ail Ryfel Byd, cyf. III (Ottawa, 1960)"),
   ("The final act of Veritable on the 30th Corps front was the struggle for Goch, a bulwark of the German defence "
    "east of the Reichswald: a town of 10,000 people divided by the Niers and guarded on all sides but the south-east "
    "by an inner and an outer anti-tank ditch about 1,000 yards apart; by 17 February the 53rd Welsh and 43rd Wessex "
    "Divisions were closing in from the north and north-east and the 51st Highland from the north-west; in "
    "Horrocks’s corps plan the 53rd Division was to wait on the high ground west of the railway, ready to commit one "
    "or more brigades at short notice; by the night of 19 February the 71st Brigade of the 53rd Division had moved up "
    "to secure the factory area in the north-west corner of the town; the garrison commander surrendered on the 19th, "
    "and by the evening of 21 February the battered town was free of German troops; the chapter’s notes cite Brig. C. "
    "N. Barclay, The History of the 53rd (Welsh) Division in the Second World War (London, 1956).",
    "Act olaf Veritable ar ffrynt y 30ain Corfflu oedd y frwydr am Goch, rhagfur yn amddiffynfa’r Almaenwyr i’r "
    "dwyrain o’r Reichswald: tref o 10,000 o bobl wedi’i rhannu gan afon Niers a’i gwarchod ar bob ochr ond y "
    "de-ddwyrain gan ffos wrth-danc fewnol ac allanol tua 1,000 llath oddi wrth ei gilydd; erbyn 17 Chwefror roedd "
    "yr Adran Gymreig (53ain) ac Adran Wessex (43ain) yn cau i mewn o’r gogledd a’r gogledd-ddwyrain a’r Adran "
    "Ucheldirol (51ain) o’r gogledd-orllewin; yng nghynllun corfflu Horrocks roedd y 53ain i aros ar y tir uchel i’r "
    "gorllewin o’r rheilffordd, yn barod i yrru un neu ragor o frigadau i mewn ar fyr rybudd; erbyn nos 19 Chwefror "
    "roedd y 71ain Frigâd o’r 53ain Adran wedi symud i sicrhau ardal y ffatrïoedd yng nghornel ogledd-orllewinol y "
    "dref; ildiodd pennaeth y garsiwn ar y 19eg, ac erbyn nos 21 Chwefror roedd y dref ddrylliedig yn rhydd o filwyr "
    "Almaenig; mae nodiadau’r bennod yn cyfeirio at Brig. C. N. Barclay, The History of the 53rd (Welsh) Division in "
    "the Second World War (Llundain, 1956)."),
   "https://ibiblio.org/hyperwar/UN/Canada/CA/Victory/Victory-18.html")

# ================================================================ pages
ADD["place:garthcelyn"] = dict(
    en=[
        "## The Royal Seat of Arllechwedd",
        "From the friary across the water the story turns back to Aber itself, and to what made it a royal place. J. E. Lloyd describes Aber as the royal seat of the commote of Arllechwedd Uchaf, and in Siwan’s lifetime it was becoming a favourite home of the princes of Gwynedd. The princes did not stay in one house. They moved from court to court with their household, and Lloyd warns against the old belief that Llywelyn’s court was always at Aber. Yet Aber was a court they came back to again and again.[[cite:f26a-lloyd2-aber]]",
        "Samuel Lewis, writing in 1849, saw why. Llywelyn ap Gruffudd, he wrote, made Aber his principal residence in the years of his struggle with Edward I. The place suited a prince who had to be ready for anything: in danger he could fall back into his strongholds in the mountains behind, or take ship in the fine bay a short way from the village.[[cite:f26a-lewis-aber]]",
        "## King John at Aber, 1211",
        "The court was tested long before 1282. In July 1211 King John set out from Oswestry with a great army and made for the mouth of the Conwy, driving Llywelyn the Great back into the wild country of Arllechwedd. When the king reached Aber, he turned his anger on the Bishop of Bangor, Robert, who had refused to meet a king under the Church’s ban. John’s troops set fire to Bangor and seized the bishop in his robes at the high altar of his own cathedral.[[cite:f26a-lloyd2-john1211]]",
        "It was from Aber, Lewis wrote, that Llywelyn sent his princess, Siwan, the king’s own daughter, to her father’s headquarters at Conwy to plead for peace, and she won a treaty for her husband. The hills behind the court had sheltered the men of Gwynedd while the princess went down to the king.[[cite:f26a-lewis-aber]]",
        "## Across the Lafan Sands",
        "In front of the court lay the sea and the great flat sands. Aber village, Lewis wrote, sits close to the Lafan sands at the end of a fine glen, where the river Gwyngregyn runs out into Beaumaris bay. The old belief was that the sands had once been a whole cantref of dry and peopled land, until the sea broke over it in the sixth century. Tradition gave those lost lands to Helig Foel ap Glannog, the same Helig whose sons were remembered as saints, and called the sands Traeth Wylofain, ‘the shore of weeping’, for the cries of the people when the water came.[[cite:f26a-lewis-aber]]",
        "The sands were also a road. The ferry from Aber to Beaumaris was four and a half miles, and four of those miles were firm sand that could be walked at low water. Travellers went that way for centuries, until the suspension bridge at Bangor opened in 1826; after that, Lewis noted, few carriages were taken over the sands, though walkers still crossed.[[cite:f26a-lewis-aber]]",
        "## The Falls and the Church of Bodfan",
        "Behind the village the glen runs a mile and a half into the mountains, with the tall wooded rock of Maes-y-Gaer on one side. At its head a stream comes down from a hollow in the hills in two great falls: the upper one broken by rocks into many torrents, the lower dropping in one broad sheet from more than sixty feet. These are the falls that still draw visitors up the path from the village today.[[cite:f26a-lewis-aber]]",
        "In the village stood the parish church of Saint Bodfan, a spacious church with a good square tower, much improved in 1811, and in 1849 the parish had 556 people (from the census of 1841) and a station on the new Holyhead railway. The princes were long gone, but the place they loved kept its saint, its sands and its falls, and the memory of the court where Llywelyn ap Gruffudd and his people gave their answer to Canterbury.[[cite:f26a-lewis-aber]]",
    ],
    cy=[
        "## Llys brenhinol Arllechwedd",
        "O’r brodordy dros y dŵr mae’r hanes yn troi’n ôl at Aber ei hun, ac at yr hyn a’i gwnaeth yn lle brenhinol. Disgrifia J. E. Lloyd Aber fel llys brenhinol cwmwd Arllechwedd Uchaf, ac yn oes Siwan roedd yn dod yn hoff gartref i dywysogion Gwynedd. Nid mewn un tŷ yr arhosai’r tywysogion. Symudent o lys i lys gyda’u llys-osgordd, ac mae Lloyd yn rhybuddio rhag yr hen gred fod llys Llywelyn yn Aber bob amser. Eto i Aber y dychwelent dro ar ôl tro.[[cite:f26a-lloyd2-aber]]",
        "Gwelodd Samuel Lewis, yn ysgrifennu yn 1849, pam. Gwnaeth Llywelyn ap Gruffudd, meddai, Aber yn brif breswylfa iddo ym mlynyddoedd ei frwydr ag Edward I. Gweddai’r lle i dywysog a oedd yn gorfod bod yn barod am bopeth: mewn perygl gallai encilio i’w gadarnleoedd yn y mynyddoedd y tu ôl, neu fynd ar long yn y bae braf heb fod ymhell o’r pentref.[[cite:f26a-lewis-aber]]",
        "## Y Brenin John yn Aber, 1211",
        "Profwyd y llys ymhell cyn 1282. Ym mis Gorffennaf 1211 cychwynnodd y Brenin John o Groesoswallt gyda byddin fawr gan anelu am aber Conwy, a gyrru Llywelyn Fawr yn ôl i wlad wyllt Arllechwedd. Pan gyrhaeddodd y brenin Aber, trodd ei ddicter ar Esgob Bangor, Robert, a wrthodasai gyfarfod â brenin dan esgymundod yr Eglwys. Rhoes milwyr John Fangor ar dân a chipio’r esgob yn ei wisgoedd wrth allor uchel ei eglwys gadeiriol ei hun.[[cite:f26a-lloyd2-john1211]]",
        "O Aber, meddai Lewis, yr anfonodd Llywelyn ei dywysoges, Siwan, merch y brenin ei hun, at bencadlys ei thad yng Nghonwy i ymbil am heddwch, ac enillodd hi gytundeb i’w gŵr. Roedd y bryniau y tu ôl i’r llys wedi cysgodi gwŷr Gwynedd tra âi’r dywysoges i lawr at y brenin.[[cite:f26a-lewis-aber]]",
        "## Dros Draeth Lafan",
        "O flaen y llys gorweddai’r môr a’r tywod gwastad mawr. Saif pentref Aber, meddai Lewis, yn agos at Draeth Lafan ar ben glyn braf, lle rhed afon Gwyngregyn allan i fae Biwmares. Yr hen gred oedd mai cantref cyfan o dir sych a phoblog fu’r tywod unwaith, nes i’r môr dorri drosto yn y chweched ganrif. Rhoddai traddodiad y tiroedd coll hynny i Helig Foel ap Glannog, yr un Helig y cofid ei feibion yn saint, a galwai’r tywod yn Draeth Wylofain, am waedd y bobl pan ddaeth y dŵr.[[cite:f26a-lewis-aber]]",
        "Roedd y tywod hefyd yn ffordd. Roedd y fferi o Aber i Fiwmares yn bedair milltir a hanner, a phedair o’r milltiroedd hynny’n dywod cadarn y gellid ei gerdded ar drai. Âi teithwyr y ffordd honno am ganrifoedd, nes agor y bont grog ym Mangor yn 1826; wedi hynny, sylwodd Lewis, ychydig o gerbydau a âi dros y tywod, er bod cerddwyr yn dal i groesi.[[cite:f26a-lewis-aber]]",
        "## Y rhaeadr ac eglwys Bodfan",
        "Y tu ôl i’r pentref rhed y glyn filltir a hanner i’r mynyddoedd, gyda chraig uchel goediog Maes-y-Gaer ar un ochr. Ar ei ben daw nant i lawr o bant yn y bryniau mewn dau gwymp mawr: yr uchaf wedi’i dorri gan greigiau’n llawer llifeiriant, a’r isaf yn disgyn yn un llen lydan o fwy na thrigain troedfedd. Dyma’r rhaeadr sy’n dal i ddenu ymwelwyr i fyny’r llwybr o’r pentref heddiw.[[cite:f26a-lewis-aber]]",
        "Yn y pentref safai eglwys y plwyf i Sant Bodfan, eglwys eang gyda thŵr sgwâr da, wedi’i gwella’n fawr yn 1811, ac yn 1849 roedd 556 o bobl (yn ôl cyfrifiad 1841) yn y plwyf a gorsaf ar reilffordd newydd Caergybi. Roedd y tywysogion wedi hen fynd, ond cadwodd y lle a garent ei sant, ei dywod a’i raeadr, a’r cof am y llys lle rhoes Llywelyn ap Gruffudd a’i bobl eu hateb i Gaergaint.[[cite:f26a-lewis-aber]]",
    ],
)

ADD["person:peris"] = dict(
    en=[
        "## The Church in the Glen",
        "The feast of Peris was kept in his own church at the head of the valley, and Samuel Lewis described that church as it stood in 1849. It lay in a deeply sheltered glen about a quarter of a mile above Llyn Peris: a small, low church in the shape of a cross. Most of it was thought to have been built in the reign of Henry VI, but some parts were much older, left from an earlier church on the same spot. Two small chapels opened into the chancel, one on each side, each with its own east window, and some of the old timber work in the roof was, in Lewis’s word, highly curious.[[cite:f26a-lewis-llanberis]]",
        "Work to restore the church began in 1848 under the architect Henry Kennedy, with larger windows, the old roof repaired and new benches for the people. Two fairs were held in the parish each year, on 18 and 27 September.[[cite:f26a-lewis-llanberis]]",
        "## Two Lakes Below the Saint",
        "Below the church lie the two lakes that make the valley famous. Llyn Peris, the upper lake, is about a mile long and a quarter of a mile broad; Llyn Padarn, the lower, is about two miles long and half a mile broad, and a narrow neck of land only two hundred yards wide parts them. Lewis wrote that Peris was said to have lived in this quiet place with Padarn, an anchorite whose cell stood in a meadow between Dolbadarn Castle and the old Dolbadarn Inn, so that the two lakes carry the names of the two holy men.[[cite:f26a-lewis-llanberis]]",
        "The parish was wide and wild. Half of Snowdon lay within it, and the narrow vale ran for five miles between mountains whose tops were often in the clouds. There were rich meadows on the valley floor, but no more than eighty or a hundred acres of ploughland, and oats were the only grain the people grew.[[cite:f26a-lewis-llanberis]]",
        "## The Quarrymen of Llanberis",
        "By Lewis’s day the valley of the saint had become a valley of slate. The great Dinorwig quarry, across the boundary of Llanberis and Llanddeiniolen, gave work to about two thousand men and sent out nearly a hundred thousand tons of slate a year, in nine different colours. A railway of about eight miles, built in 1843, ran beside the lakes to carry the slate down to the Menai.[[cite:f26a-lewis-llanberis]]",
        "Yet in 1849 the village of Llanberis itself was still only three or four houses and an inn, in a parish of 1,024 people (from the census of 1841). The quarrymen kept a British school at Dinorwig for the children of both parishes, and there were two Calvinistic Methodist chapels and one Independent chapel, each with its Sunday school.[[cite:f26a-lewis-llanberis]]",
        "## The Resting-Place on the Pass",
        "Lewis followed the road up the pass to the place that still bears the saint’s name. Just above Bwlch-yr-Eisteddfa, where Snowdon suddenly bursts into view, he came to the Gorffwysfa, ‘the resting-place’, at the head of the pass and the highest point of the new road. From there he looked down the pass of Llanberis, with the two lakes far below and the tower of Dolbadarn between them.[[cite:f26a-lewis-llanberis]]",
        "So the traveller of 1849 stood where Edward Lhuyd had seen a man walk round the cairn, and where the people of the valley believed Peris rested after the steep climb. Near the church below, Lewis noted, the well of Saint Peris was still there, now closed in by a wall, and still remembered for the cures it had given.[[cite:f26a-lewis-llanberis]]",
    ],
    cy=[
        "## Yr eglwys yn y glyn",
        "Cedwid gŵyl Peris yn ei eglwys ei hun ar ben y dyffryn, a disgrifiodd Samuel Lewis yr eglwys honno fel yr oedd yn 1849. Safai mewn glyn cysgodol iawn tua chwarter milltir uwchlaw Llyn Peris: eglwys fach, isel ar ffurf croes. Tybid bod y rhan fwyaf ohoni wedi’i chodi yn nheyrnasiad Harri VI, ond roedd rhai rhannau’n llawer hŷn, yn weddill o eglwys gynharach ar yr un fan. Agorai dau gapel bach i’r gangell, un bob ochr, a ffenestr ddwyreiniol i bob un, ac roedd peth o’r hen waith coed yn y to, yng ngair Lewis, yn hynod iawn.[[cite:f26a-lewis-llanberis]]",
        "Dechreuodd y gwaith o adfer yr eglwys yn 1848 dan y pensaer Henry Kennedy, gyda ffenestri mwy, atgyweirio’r hen do a meinciau newydd i’r bobl. Cynhelid dwy ffair yn y plwyf bob blwyddyn, ar 18 a 27 Medi.[[cite:f26a-lewis-llanberis]]",
        "## Dau lyn islaw’r sant",
        "Islaw’r eglwys gorwedd y ddau lyn sy’n gwneud y dyffryn yn enwog. Mae Llyn Peris, y llyn uchaf, tua milltir o hyd a chwarter milltir o led; mae Llyn Padarn, yr isaf, tua dwy filltir o hyd a hanner milltir o led, a gwddf cul o dir dim ond dau gan llath o led sydd rhyngddynt. Ysgrifennodd Lewis y dywedid i Peris fyw yn y lle tawel hwn gyda Phadarn, meudwy yr oedd ei gell mewn dôl rhwng Castell Dolbadarn a hen Westy Dolbadarn, fel bod y ddau lyn yn dwyn enwau’r ddau ŵr sanctaidd.[[cite:f26a-lewis-llanberis]]",
        "Roedd y plwyf yn eang a gwyllt. Roedd hanner yr Wyddfa ynddo, a rhedai’r dyffryn cul am bum milltir rhwng mynyddoedd yr oedd eu copaon yn aml yn y cymylau. Roedd dolydd breision ar lawr y dyffryn, ond dim mwy nag wyth deg neu gant o erwau o dir âr, a cheirch oedd yr unig ŷd a dyfai’r bobl.[[cite:f26a-lewis-llanberis]]",
        "## Chwarelwyr Llanberis",
        "Erbyn dydd Lewis roedd dyffryn y sant wedi troi’n ddyffryn llechi. Rhoddai chwarel fawr Dinorwig, ar draws y ffin rhwng Llanberis a Llanddeiniolen, waith i tua dwy fil o ddynion ac anfonai allan bron gan mil o dunelli o lechi’r flwyddyn, mewn naw lliw gwahanol. Rhedai rheilffordd o tua wyth milltir, a godwyd yn 1843, ar hyd glan y llynnoedd i gario’r llechi i lawr at y Fenai.[[cite:f26a-lewis-llanberis]]",
        "Eto yn 1849 dim ond tri neu bedwar tŷ a gwesty oedd pentref Llanberis ei hun, mewn plwyf o 1,024 o bobl (yn ôl cyfrifiad 1841). Cadwai’r chwarelwyr ysgol Frutanaidd yn Ninorwig i blant y ddau blwyf, ac roedd dau gapel gan y Methodistiaid Calfinaidd ac un gan yr Annibynwyr, a’i ysgol Sul gan bob un.[[cite:f26a-lewis-llanberis]]",
        "## Yr orffwysfa ar y bwlch",
        "Dilynodd Lewis y ffordd i fyny’r bwlch at y fan sy’n dal i ddwyn enw’r sant. Ychydig uwchlaw Bwlch-yr-Eisteddfa, lle daw’r Wyddfa’n sydyn i’r golwg, daeth at y Gorffwysfa ar ben y bwlch, man uchaf y ffordd newydd. Oddi yno edrychodd i lawr Bwlch Llanberis, gyda’r ddau lyn ymhell islaw a thŵr Dolbadarn rhyngddynt.[[cite:f26a-lewis-llanberis]]",
        "Felly safai teithiwr 1849 lle gwelsai Edward Lhuyd ŵr yn cerdded o amgylch y garnedd, a lle credai pobl y dyffryn y gorffwysai Peris wedi’r dringo serth. Ger yr eglwys islaw, nododd Lewis, roedd ffynnon Sant Peris yno o hyd, wedi’i chau bellach â mur, ac yn dal yn enwog am yr iachâd a roesai.[[cite:f26a-lewis-llanberis]]",
    ],
)

ADD["battle:dinmeir906"] = dict(
    en=[
        "## Ingimund Turned Away",
        "If the annal is silent on who broke Mynyw, it is clear about the danger that hung over every Welsh shore in these years. In AD 902 the Irish drove the Norsemen out of Dublin, and a great many of them, under a leader named Ingimund, sailed for Anglesey, meaning to make a new home there. J. E. Lloyd tells what happened next: they were stoutly resisted by the people of the island and forced to look elsewhere. By an Irish account they found a foothold near Chester instead, where Aethelflaed, the Lady of the Mercians, held the old fortress against them. The Welsh chronicle of these years keeps its own short line on Ingimund’s coming to Môn.[[cite:f26a-lloyd1-ingimund]]",
        "Môn had held. Four years later the church at the other end of Wales was not so fortunate, and the same chronicle sets down the breaking of Mynyw.",
        "## Hywel Goes to Rome",
        "The man who gathered up Dyfed in these years was Hywel ap Cadell, and he gave the south-west a new kind of king. In AD 928 the Welsh Annals record simply that ‘King Hywel went to Rome’. Lloyd thought the journey had no true parallel in the life of any other Welsh prince. Two earlier Welsh rulers had made the pilgrimage, but both died in Rome, at the end of their reigns. Hywel went in the full prime of his life, and came home to rule with vigour and marked intelligence for twenty more years.[[cite:f26a-lloyd1-rome]]",
        "Lloyd saw in the journey Hywel’s breadth of mind and his interest in the life of other nations, and he believed Hywel took King Alfred, who had twice been to Rome as a boy, as his model. Whatever drew him there, Lloyd wrote, the great memories of the city must have worked their spell on ‘the wanderer from distant Dyfed’. A king of the land where Mynyw stood had carried the faith of Dewi’s people to the heart of the Church.[[cite:f26a-lloyd1-rome]]",
        "## The Blessing of Bishop Sulien",
        "The church that was broken in 906 became, less than two centuries later, the place where the fate of Wales was settled. In 1081 Rhys ap Tewdwr, king of Deheubarth and of the line of Hywel Dda, had been driven to take refuge in the church of St Davids. There Gruffudd ap Cynan, seeking his own crown in Gwynedd, came to join him at Porth Clais with a band of fighting men from Ireland.[[cite:f26a-lloyd2-carn]]",
        "The two kings marched out from St Davids with the solemn blessing of Bishop Sulien and his clergy, and that evening they came upon their enemies at Mynydd Carn. Their victory set Rhys firmly on his throne. In the same year, Lloyd tells, William the Conqueror made his one journey into Wales and came as far as St Davids; the monks of St Davids remembered it as a pilgrimage, made out of respect for the memory of their saint.[[cite:f26a-lloyd2-carn]]",
        "So the house that the annal had seen ‘broken’ stood again at the centre of Wales, blessing the armies of its kings and receiving the conqueror of England as a pilgrim at the shrine of Dewi. The men who wrote the short line of 906 could not have known it, but the church they mourned had centuries of greatness still to come.",
    ],
    cy=[
        "## Troi Ingimund ymaith",
        "Os yw’r cofnod yn ddistaw am bwy a dorrodd Fynyw, mae’n glir am y perygl a hongiai uwch pob glan yng Nghymru yn y blynyddoedd hyn. Yn 902 OC gyrrodd y Gwyddelod y Llychlynwyr allan o Ddulyn, a hwyliodd llawer iawn ohonynt, dan arweinydd o’r enw Ingimund, am Fôn, gan fwriadu gwneud cartref newydd yno. Mae J. E. Lloyd yn adrodd beth a ddigwyddodd wedyn: fe’u gwrthwynebwyd yn gadarn gan bobl yr ynys a’u gorfodi i chwilio mewn man arall. Yn ôl hanes Gwyddelig cawsant droedle ger Caer yn lle hynny, lle daliodd Aethelflaed, Arglwyddes y Mersiaid, yr hen gaer yn eu herbyn. Ceidw cronicl Cymreig y blynyddoedd hyn ei linell fer ei hun am ddyfodiad Ingimund i Fôn.[[cite:f26a-lloyd1-ingimund]]",
        "Roedd Môn wedi dal. Bedair blynedd yn ddiweddarach nid oedd yr eglwys ym mhen arall Cymru mor ffodus, ac mae’r un cronicl yn cofnodi torri Mynyw.",
        "## Hywel yn mynd i Rufain",
        "Y gŵr a gasglodd Ddyfed ynghyd yn y blynyddoedd hyn oedd Hywel ap Cadell, a rhoes ef fath newydd o frenin i’r de-orllewin. Yn 928 OC cofnoda Annales Cambriae yn syml i’r ‘Brenin Hywel fynd i Rufain’. Tybiai Lloyd nad oedd cyffelyb gwirioneddol i’r daith ym mywyd unrhyw dywysog Cymreig arall. Roedd dau reolwr Cymreig cynharach wedi mynd ar y bererindod, ond bu farw’r ddau yn Rhufain, ar ddiwedd eu teyrnasiad. Aeth Hywel ym mlodau ei ddyddiau, a dychwelodd i deyrnasu’n egnïol ac yn ddeallus am ugain mlynedd arall.[[cite:f26a-lloyd1-rome]]",
        "Gwelai Lloyd yn y daith ehangder meddwl Hywel a’i ddiddordeb ym mywyd cenhedloedd eraill, a chredai i Hywel gymryd y Brenin Alfred, a fu ddwywaith yn Rhufain yn fachgen, yn batrwm. Beth bynnag a’i denodd yno, meddai Lloyd, rhaid bod atgofion mawr y ddinas wedi swyno’r ‘crwydryn o Ddyfed bell’. Roedd brenin y wlad lle safai Mynyw wedi cario ffydd pobl Dewi i galon yr Eglwys.[[cite:f26a-lloyd1-rome]]",
        "## Bendith yr Esgob Sulien",
        "Daeth yr eglwys a dorrwyd yn 906, lai na dwy ganrif yn ddiweddarach, yn fan lle penderfynwyd tynged Cymru. Yn 1081 roedd Rhys ap Tewdwr, brenin Deheubarth ac o linach Hywel Dda, wedi’i yrru i geisio nawdd yn eglwys Tyddewi. Yno daeth Gruffudd ap Cynan, a geisiai ei goron ei hun yng Ngwynedd, i ymuno ag ef ym Mhorth Clais gyda mintai o ymladdwyr o Iwerddon.[[cite:f26a-lloyd2-carn]]",
        "Aeth y ddau frenin allan o Dyddewi dan fendith ddwys yr Esgob Sulien a’i glerigwyr, a’r noson honno daethant ar eu gelynion ym Mynydd Carn. Gosododd eu buddugoliaeth Rhys yn gadarn ar ei orsedd. Yn yr un flwyddyn, medd Lloyd, gwnaeth Gwilym Goncwerwr ei unig daith i Gymru a dod hyd at Dyddewi; cofiai mynachod Tyddewi hynny fel pererindod, a wnaed o barch i goffadwriaeth eu sant.[[cite:f26a-lloyd2-carn]]",
        "Felly safai’r tŷ a welsai’r cofnod yn cael ei ‘dorri’ eto yng nghanol Cymru, yn bendithio byddinoedd ei brenhinoedd ac yn derbyn concwerwr Lloegr yn bererin wrth gysegr Dewi. Ni allai’r gwŷr a ysgrifennodd linell fer 906 wybod hynny, ond roedd canrifoedd o fawredd eto i ddod i’r eglwys y galarent amdani.",
    ],
)

ADD["person:hugh-owen"] = dict(
    en=[
        "## The Man He Sent North",
        "Hugh Owen’s work was done through people as much as through letters and committees, and the first of them was a preacher from Ceredigion. In 1843, at Hugh Owen’s suggestion, John Phillips, a Calvinistic Methodist minister born at Pontrhydfendigaid in 1810, was made the representative of the British and Foreign Schools Society for North Wales. He moved to Bangor in 1847 and worked without rest to convince his fellow Cymry that they needed schools, and good teachers to staff them.[[cite:f26a-dwb-jphillips]]",
        "## The College at Bangor",
        "Hugh Owen had been one of the chief supporters of the movement for a training college at Bangor, and Phillips made it real. The building cost about £13,000. The government gave only £2,000, and Phillips himself gathered the other £11,000 from the people of Wales. When the college opened in August 1863, he was chosen as its first principal. He did not have long to lead it: he died on 9 October 1867.[[cite:f26a-dwb-jphillips]]",
        "Hugh Owen had kept pressing the cause from London all the while. In November 1843 he had won the Society’s agent for the north, and on 17 March 1847 he published a second letter, setting out the case for British schools across Wales.[[cite:f26a-dwb-howen]]",
        "## The First Principal",
        "The college at Aberystwyth needed a leader too, and the man Hugh Owen helped to bring there was Thomas Charles Edwards. He was born at Bala on 22 September 1837, the son of Lewis Edwards, the founder of the college there. He took first-class honours at Lincoln College, Oxford, and was a minister in Liverpool from 1866 to 1872, when he was chosen as the first principal at Aberystwyth.[[cite:f26a-dwb-tcedwards]]",
        "The early years were hard. Money was short until 1888, fire struck the college in 1885, and new colleges opened at Bangor and Cardiff. The Dictionary of Welsh Biography gives the verdict of the historians of the University of Wales on the two men who carried it through: if it is no exaggeration to say that without Sir Hugh Owen the University College of Wales would never have been founded, it is even truer to say that it would never have reached its twentieth birthday but for Thomas Charles Edwards.[[cite:f26a-dwb-tcedwards]]",
        "## A Family of Public Servants",
        "Through all these years Hugh Owen also kept his place in public service. He had joined the Poor Law Commission as a clerk on 22 February 1836 and became its chief clerk in 1853, and he kept that post when the Commission’s work passed to the new Local Government Board. His scholarship scheme for the boys of the north did valuable work until 1894.[[cite:f26a-dwb-howen]]",
        "He married Ann Wade, and their eldest son followed him into the service of the state, becoming Sir Hugh Owen, K.C.B., permanent secretary of the Local Government Board. So the boy from Llangeinwen left behind him a son at the head of the office where he had worked, and in Wales the schools, colleges and university that he and his friends had built.[[cite:f26a-dwb-howen]]",
    ],
    cy=[
        "## Y gŵr a anfonodd i’r gogledd",
        "Drwy bobl lawn cymaint â thrwy lythyrau a phwyllgorau y gwnaed gwaith Hugh Owen, a’r cyntaf ohonynt oedd pregethwr o Geredigion. Yn 1843, ar awgrym Hugh Owen, gwnaed John Phillips, gweinidog gyda’r Methodistiaid Calfinaidd a aned ym Mhontrhydfendigaid yn 1810, yn gynrychiolydd y Gymdeithas Ysgolion Brutanaidd a Thramor yng Ngogledd Cymru. Symudodd i Fangor yn 1847 a gweithio’n ddiorffwys i argyhoeddi ei gyd-Gymry fod arnynt angen ysgolion, ac athrawon da i’w staffio.[[cite:f26a-dwb-jphillips]]",
        "## Y coleg ym Mangor",
        "Bu Hugh Owen yn un o brif gefnogwyr y mudiad am goleg hyfforddi ym Mangor, a gwnaeth Phillips ef yn ffaith. Costiodd yr adeilad tua £13,000. Rhoes y llywodraeth £2,000 yn unig, a chasglodd Phillips ei hun yr £11,000 arall gan bobl Cymru. Pan agorodd y coleg ym mis Awst 1863, fe’i dewiswyd yn brifathro cyntaf. Ni chafodd hir i’w arwain: bu farw ar 9 Hydref 1867.[[cite:f26a-dwb-jphillips]]",
        "Roedd Hugh Owen wedi dal i bwyso’r achos o Lundain drwy’r amser. Ym mis Tachwedd 1843 roedd wedi ennill asiant y Gymdeithas i’r gogledd, ac ar 17 Mawrth 1847 cyhoeddodd ail lythyr, yn gosod yr achos dros ysgolion Brutanaidd ledled Cymru.[[cite:f26a-dwb-howen]]",
        "## Y prifathro cyntaf",
        "Roedd ar y coleg yn Aberystwyth angen arweinydd hefyd, a’r gŵr y helpodd Hugh Owen i’w ddwyn yno oedd Thomas Charles Edwards. Fe’i ganed yn y Bala ar 22 Medi 1837, yn fab i Lewis Edwards, sefydlydd y coleg yno. Cafodd anrhydedd dosbarth cyntaf yng Ngholeg Lincoln, Rhydychen, a bu’n weinidog yn Lerpwl o 1866 hyd 1872, pan ddewiswyd ef yn brifathro cyntaf Aberystwyth.[[cite:f26a-dwb-tcedwards]]",
        "Caled fu’r blynyddoedd cynnar. Roedd arian yn brin hyd 1888, trawodd tân y coleg yn 1885, ac agorodd colegau newydd ym Mangor a Chaerdydd. Rhydd y Bywgraffiadur ddyfarniad haneswyr Prifysgol Cymru ar y ddau ŵr a’i dygodd drwodd: os nad gormodiaith yw dweud na fyddai Coleg Prifysgol Cymru wedi’i sefydlu heb Syr Hugh Owen, mwy gwir fyth yw dweud na fyddai wedi cyrraedd ei ugain oed oni bai am Thomas Charles Edwards.[[cite:f26a-dwb-tcedwards]]",
        "## Teulu o weision cyhoeddus",
        "Drwy’r holl flynyddoedd hyn cadwodd Hugh Owen hefyd ei le yn y gwasanaeth cyhoeddus. Ymunodd â Chomisiwn Deddf y Tlodion yn glerc ar 22 Chwefror 1836 a daeth yn brif glerc iddo yn 1853, a chadwodd y swydd honno pan aeth gwaith y Comisiwn i Fwrdd newydd y Llywodraeth Leol. Gwnaeth ei gynllun ysgoloriaethau i fechgyn y gogledd waith gwerthfawr hyd 1894.[[cite:f26a-dwb-howen]]",
        "Priododd Ann Wade, a dilynodd eu mab hynaf ef i wasanaeth y wladwriaeth, gan ddod yn Syr Hugh Owen, K.C.B., ysgrifennydd parhaol Bwrdd y Llywodraeth Leol. Felly gadawodd y bachgen o Langeinwen ar ei ôl fab ar ben y swyddfa lle bu’n gweithio, ac yng Nghymru yr ysgolion, y colegau a’r brifysgol a gododd ef a’i gyfeillion.[[cite:f26a-dwb-howen]]",
    ],
)

ADD["person:llywelyn-ap-seisyll"] = dict(
    en=[
        "## The House of Maredudd",
        "From the hill above Abergwili the story goes back a generation, to the king whose daughter Llywelyn married. Maredudd ab Owain ruled for thirteen years, from AD 986 to AD 999, and J. E. Lloyd saw his reign as a contrast to the confusion before it. Maredudd held both north and south, led a raid to Maes Hyfaidd near Radnor, and dealt boldly with the sea-raiders, paying a great ransom to free the captives they had taken. Lloyd judged him not undeserving of the title the chronicles gave him, ‘most famous king of the Britons’.[[cite:f26a-lloyd1-maredudd]]",
        "When Maredudd died, his work fell apart. Cynan ap Hywel won back Gwynedd for the old line of the north, and a dark time followed in the south. It was Maredudd’s daughter Angharad who carried his name into the next age, as Llywelyn’s wife, and through her their son Gruffudd could claim the blood of Hywel Dda.[[cite:f26a-lloyd1-maredudd]]",
        "## Kings From Outside the Old Line",
        "Lloyd thought the most remarkable thing about these years was the rise of men who stood outside the direct line of Rhodri the Great and yet won royal power in Gwynedd and Deheubarth. Aeddan ap Blegywryd was one, until Llywelyn overthrew him in 1018. Another was Rhydderch ab Iestyn, who ruled the south from 1023 to 1033 and founded a house that played a great part in the eleventh and twelfth centuries. Of wider fame than either, Lloyd wrote, was Llywelyn himself, who rose by his own energy and force of character.[[cite:f26a-lloyd1-maredudd]]",
        "The date of his death is fixed by the Irish chroniclers. The Welsh chronicle gives a year too early, but the death of ‘Leobelin’, king of the Britons, is entered in the Chronicon Scotorum, the Annals of Ulster and the annals of Tigernach, and they agree on 1023. A king of Wales had been mourned across the Irish Sea.[[cite:f26a-lloyd1-maredudd]]",
        "## The Only Son",
        "After the swift careers of Llywelyn and Rhydderch, the old royal lines came back: Iago ab Idwal in Gwynedd and the grandsons of Einion ab Owain in the south. But in 1039 Iago was killed by his own men, and Gruffudd, the only son of Llywelyn ap Seisyll, stepped into the place his father had filled with such distinction.[[cite:f26a-lloyd2-gruffudd]]",
        "The border writer Walter Map kept stories of Gruffudd’s youth. One New Year’s Eve, it was said, he stood outside a house and heard a cook complain that one piece of beef in the cauldron kept rising to the top however hard he pushed it down. Gruffudd took the words as a sign of his own future, and from that night he was another man. Map tells too how, when Gruffudd and King Edward met to make peace across the Severn, Gruffudd waded into the river, took hold of the king’s boat and carried him ashore on his shoulders.[[cite:f26a-lloyd2-gruffudd]]",
        "## Rhyd y Groes",
        "In that same year, 1039, Gruffudd became king of Gwynedd and Powys, and he struck at once. At Rhyd y Groes, a ford on the Severn near Welshpool, he fell upon a Mercian army and crushed it; its leader Edwin, brother of Earl Leofric, was killed. Lloyd says the blow raised the Welsh king at once to the place he held for the rest of his life, the terror of the border.[[cite:f26a-lloyd2-gruffudd]]",
        "Llywelyn ap Seisyll had held the north and the south for only a few years. Yet by his own energy and force of character, Lloyd wrote, he won a commanding position, long remembered, which gave his son Gruffudd a great start.[[cite:f26a-lloyd1-maredudd]]",
    ],
    cy=[
        "## Tŷ Maredudd",
        "O’r bryn uwchlaw Abergwili mae’r hanes yn mynd yn ôl genhedlaeth, at y brenin y priododd Llywelyn ei ferch. Teyrnasodd Maredudd ab Owain am dair blynedd ar ddeg, o 986 hyd 999 OC, a gwelai J. E. Lloyd ei deyrnasiad yn wrthgyferbyniad i’r dryswch o’i flaen. Daliai Maredudd y gogledd a’r de, arweiniodd gyrch i Faes Hyfaidd ger Maesyfed, a delio’n eofn â’r môr-ladron, gan dalu pridwerth mawr i ryddhau’r caethion a gymerasent. Barnai Lloyd nad oedd yn annheilwng o’r teitl a roes y croniclau iddo, ‘clotuorussaf vrenhin y brytanyeit’.[[cite:f26a-lloyd1-maredudd]]",
        "Pan fu farw Maredudd, datododd ei waith. Enillodd Cynan ap Hywel Wynedd yn ôl i hen linach y gogledd, a dilynodd cyfnod tywyll yn y de. Angharad, merch Maredudd, a gariodd ei enw i’r oes nesaf, fel gwraig Llywelyn, a thrwyddi hi gallai eu mab Gruffudd hawlio gwaed Hywel Dda.[[cite:f26a-lloyd1-maredudd]]",
        "## Brenhinoedd o’r tu allan i’r hen linach",
        "Tybiai Lloyd mai’r peth mwyaf rhyfeddol am y blynyddoedd hyn oedd codiad gwŷr a safai y tu allan i linach uniongyrchol Rhodri Fawr ac eto a enillodd rym brenhinol yng Ngwynedd a Deheubarth. Un oedd Aeddan ap Blegywryd, nes i Lywelyn ei ddymchwel yn 1018. Un arall oedd Rhydderch ab Iestyn, a deyrnasodd ar y de o 1023 hyd 1033 a sefydlu tŷ a chwaraeodd ran fawr yn yr unfed a’r ddeuddegfed ganrif. Mwy ei fri na’r naill na’r llall, meddai Lloyd, oedd Llywelyn ei hun, a gododd drwy ei egni a’i gadernid ei hun.[[cite:f26a-lloyd1-maredudd]]",
        "Pennir dyddiad ei farw gan y croniclwyr Gwyddelig. Rhydd y cronicl Cymreig flwyddyn rhy gynnar, ond cofnodir marw ‘Leobelin’, brenin y Brythoniaid, yn y Chronicon Scotorum, Annals of Ulster ac annalau Tigernach, ac maent yn cytuno ar 1023. Roedd brenin o Gymru wedi’i alaru ar draws Môr Iwerddon.[[cite:f26a-lloyd1-maredudd]]",
        "## Yr unig fab",
        "Wedi gyrfaoedd chwim Llywelyn a Rhydderch, dychwelodd yr hen linachau brenhinol: Iago ab Idwal yng Ngwynedd ac wyrion Einion ab Owain yn y de. Ond yn 1039 lladdwyd Iago gan ei wŷr ei hun, a chamodd Gruffudd, unig fab Llywelyn ap Seisyll, i’r lle a lanwodd ei dad mor nodedig.[[cite:f26a-lloyd2-gruffudd]]",
        "Cadwodd awdur y gororau Walter Map storïau am ieuenctid Gruffudd. Un Nos Galan, meddid, safodd y tu allan i dŷ a chlywed cogydd yn cwyno bod un darn o gig eidion yn y crochan yn codi i’r wyneb pa mor galed bynnag y gwthiai ef i lawr. Cymerodd Gruffudd y geiriau’n arwydd o’i ddyfodol ei hun, ac o’r noson honno roedd yn ddyn arall. Dywed Map hefyd, pan gyfarfu Gruffudd a’r Brenin Edward i wneud heddwch dros Hafren, i Ruffudd gerdded i’r afon, gafael yng nghwch y brenin a’i gario i’r lan ar ei ysgwyddau.[[cite:f26a-lloyd2-gruffudd]]",
        "## Rhyd y Groes",
        "Yn yr un flwyddyn, 1039, daeth Gruffudd yn frenin Gwynedd a Phowys, a tharodd ar unwaith. Yn Rhyd y Groes, rhyd ar Hafren ger y Trallwng, ymosododd ar fyddin Fersaidd a’i dryllio; lladdwyd ei harweinydd Edwin, brawd yr Iarll Leofric. Dywed Lloyd i’r ergyd godi’r brenin Cymreig ar unwaith i’r lle a ddaliodd weddill ei oes, arswyd y gororau.[[cite:f26a-lloyd2-gruffudd]]",
        "Dim ond am ychydig flynyddoedd y daliodd Llywelyn ap Seisyll y gogledd a’r de. Eto drwy ei egni a’i gryfder cymeriad ei hun, ysgrifennodd Lloyd, enillodd safle blaenllaw, a gofiwyd yn hir, a roes gychwyn mawr i’w fab Gruffudd.[[cite:f26a-lloyd1-maredudd]]",
    ],
)

ADD["person:w-j-parry"] = dict(
    en=[
        "## A Bethesda Upbringing",
        "Parry’s gifts to the libraries of Wales were the last chapter of a life that had begun in a shop on the High Street of Bethesda. He was the son of John and Elizabeth Parry of 58 High Street, and he went to school at the grammar school in Llanrwst. As a young man he was secretary of the Bethesda Cymreigyddion Society until 1868, and from 1863 to 1879 he was the Liberal agent for Arfon, the work that lay behind his part in the election of 1868.[[cite:g49-llechi-wjparry]]",
        "The town he served was a town the quarrymen had made for themselves. Bethesda grew up on the Cefnfaes freehold, outside the Penrhyn estate, and took its name from the Independent chapel of about 1821, built where Telford’s new post road entered the freehold. With its long High Street of inns and shops and its great chapels, Capel Bethesda and Capel Jerusalem, it became the centre of the life of the whole Ogwen valley.[[cite:g12-coflein-bethesda]]",
        "## The Quarries of Pennsylvania",
        "Parry crossed the Atlantic twice, in 1871 and again in 1879, and sent home a valuable report on the slate industry of Pennsylvania, where many quarrymen from north Wales had settled. In the union he helped to found, he was secretary until 1876, its umpire until 1898, and its president in 1877 and again from 1881 to 1889. For forty years he was also the auditor of the University College at Bangor, and a benefactor of its library.[[cite:g49-llechi-wjparry]]",
        "## The Relief Fund",
        "When nearly three thousand men walked out of the Penrhyn quarry on 22 November 1900, they began a struggle that would last three years.[[cite:pd-bangor-pqs]] Parry served as chairman of the Penrhyn Relief Fund, which raised money for the families of the quarrymen through the long dispute.[[cite:pd-pcw-appeal]] The quarrymen’s own choir took their cause across Britain, singing for the Lock-Out Fund at Brighton, at Mountsorrel and in London, and newspapers of March 1901 told of the support they found wherever they went.[[cite:tb10-bangor-choir1]]",
        "Others looked for work for the men who stood out. In 1903 a co-operative company, North Wales Quarries Limited, set out to take three quarries near Bethesda, Pantdreiniog, Moel Faban and Tanybwlch, so that those left without work by the dispute could earn a living.[[cite:g45-bangor-coopquarries]] In November 1903 the quarrymen went back to work, without winning recognition of their union, the question at the heart of the struggle.[[cite:pd-bangor-pqs]]",
        "## Coetmor",
        "Through all these years Parry’s home at Coetmor was, as the story of the slate industry remembers it, a hive of political, cultural and religious life, where the cause of the quarrymen, the chapel and the language met. The name the quarrymen gave him, ‘the Quarryman’s Champion’, stayed with him until his death in 1927.[[cite:g49-llechi-wjparry]]",
    ],
    cy=[
        "## Magwraeth yn Methesda",
        "Rhoddion Parry i lyfrgelloedd Cymru oedd pennod olaf bywyd a ddechreuodd mewn siop ar Stryd Fawr Bethesda. Roedd yn fab i John ac Elizabeth Parry, 58 Stryd Fawr, ac aeth i’r ysgol ramadeg yn Llanrwst. Yn ŵr ifanc bu’n ysgrifennydd Cymdeithas Cymreigyddion Bethesda hyd 1868, ac o 1863 hyd 1879 ef oedd asiant y Rhyddfrydwyr yn Arfon, y gwaith a oedd y tu ôl i’w ran yn etholiad 1868.[[cite:g49-llechi-wjparry]]",
        "Tref a wnaeth y chwarelwyr iddynt eu hunain oedd y dref a wasanaethai. Tyfodd Bethesda ar rydd-ddaliad Cefnfaes, y tu allan i stad y Penrhyn, a chymryd ei henw o gapel yr Annibynwyr a godwyd tua 1821, lle’r âi ffordd bost newydd Telford i mewn i’r rhydd-ddaliad. Gyda’i Stryd Fawr hir o dafarnau a siopau a’i chapeli mawr, Capel Bethesda a Chapel Jerwsalem, daeth yn ganolfan bywyd holl Ddyffryn Ogwen.[[cite:g12-coflein-bethesda]]",
        "## Chwareli Pennsylvania",
        "Croesodd Parry Fôr Iwerydd ddwywaith, yn 1871 ac eto yn 1879, ac anfon adref adroddiad gwerthfawr ar ddiwydiant llechi Pennsylvania, lle roedd llawer o chwarelwyr o ogledd Cymru wedi ymsefydlu. Yn yr undeb a helpodd i’w sefydlu, bu’n ysgrifennydd hyd 1876, yn ganolwr hyd 1898, ac yn llywydd yn 1877 ac eto o 1881 hyd 1889. Am ddeugain mlynedd hefyd bu’n archwilydd cyfrifon Coleg y Brifysgol ym Mangor, ac yn gymwynaswr i’w lyfrgell.[[cite:g49-llechi-wjparry]]",
        "## Y gronfa gynhaliaeth",
        "Pan gerddodd bron dair mil o ddynion allan o chwarel y Penrhyn ar 22 Tachwedd 1900, dechreusant frwydr a barhâi dair blynedd.[[cite:pd-bangor-pqs]] Bu Parry’n gadeirydd Cronfa Gynhaliaeth y Penrhyn, a godai arian i deuluoedd y chwarelwyr drwy’r anghydfod hir.[[cite:pd-pcw-appeal]] Aeth côr y chwarelwyr ei hun â’u hachos ar draws Prydain, gan ganu dros Gronfa’r Cloi Allan yn Brighton, ym Mountsorrel ac yn Llundain, a soniai papurau newydd Mawrth 1901 am y gefnogaeth a gawsant ble bynnag yr aent.[[cite:tb10-bangor-choir1]]",
        "Chwiliai eraill am waith i’r dynion a safai allan. Yn 1903 aeth cwmni cydweithredol, North Wales Quarries Limited, ati i gymryd tair chwarel ger Bethesda, Pantdreiniog, Moel Faban a Thanybwlch, er mwyn i’r rhai a adawyd heb waith gan yr anghydfod ennill bywoliaeth.[[cite:g45-bangor-coopquarries]] Ym mis Tachwedd 1903 aeth y chwarelwyr yn ôl i’w gwaith, heb ennill cydnabod eu hundeb, y cwestiwn a oedd wrth galon y frwydr.[[cite:pd-bangor-pqs]]",
        "## Coetmor",
        "Drwy’r holl flynyddoedd hyn roedd cartref Parry yng Nghoetmor, fel y cofia hanes y diwydiant llechi amdano, yn gwch gwenyn o fywyd gwleidyddol, diwylliannol a chrefyddol, lle cyfarfyddai achos y chwarelwyr, y capel a’r iaith. Arhosodd yr enw a roes y chwarelwyr iddo, ‘Pencampwr y Chwarelwr’, gydag ef hyd ei farw yn 1927.[[cite:g49-llechi-wjparry]]",
    ],
)

ADD["battle:cefndigoll"] = dict(
    en=[
        "## His Father’s Stone",
        "The poets set Cadwallon’s first battle on the top of Digoll, but the house he fought for had its roots far to the north-west, in Môn. Of his father Cadfan no ancient writer tells anything, yet by a chance of time his gravestone has survived. For long it served as the lintel of the south door of the church of Llangadwaladr in Anglesey, and it now stands inside the church. Its words read ‘Catamanus rex sapientisimus opinatisimus omnium regum’, ‘King Cadfan, wisest and most renowned of all kings’. J. E. Lloyd took this to mean that Cadfan claimed, as the hereditary gwledig, the first place among the rulers of the Cymry, and he dated the stone by its lettering to the seventh century.[[cite:f26a-lloyd1-catamanus]]",
        "It was that claim to lead all the Britons that Cadwallon carried to Digoll and on into the north.",
        "## Penda, the Ally",
        "After Cadwallon fell in AD 634, his ally Penda carried on the war. In AD 642 Penda killed Oswald of Northumbria at the battle of Maserfeld, which an old tradition placed at Oswestry, Croes Oswallt in Cymraeg, the cross of Oswald. Penda’s name may still be kept in Llannerch Banna, near Ellesmere. So far as can be judged, Lloyd wrote, Penda had at all times the support of the Cymry.[[cite:f26a-lloyd1-penda]]",
        "In AD 655 the leaders of the Cymry marched with him again into Bernicia. Oswy, Oswald’s brother, was shut up in the fortress of Iudeu near the Firth of Forth and forced to give up the treasure of his house, the heirlooms of his fathers and the spoils of many victories over the Britons. Penda shared it among his followers, and the joy of the Cymry at winning back their old possessions made the ‘Restoration of Iudeu’ remembered for years to come.[[cite:f26a-lloyd1-penda]]",
        "## Cadwaladr, His Son",
        "Cadwallon left a son, Cadwaladr, who was probably still a child when his father died, and who in time became king among the Britons in the days of Oswy.[[cite:f26a-lloyd1-penda]] None of his deeds were written down, Lloyd noted, yet he must have been a figure of real distinction, for the poets of later ages held his name in honour and, in hard times, foretold his return to lead the Cymry to victory. An old poem in the Black Book of Carmarthen looks to the day ‘when Cadwaladr comes to seize Anglesey’. He died in the great plague of AD 664.[[cite:f26a-lloyd1-cadwaladr]]",
        "The church of Llangadwaladr, two miles from Aberffraw, claims Cadwaladr as its patron and founder, and with Cadfan’s stone in the same church it shows that Aberffraw was already the chief home of the family. From then on it was the principal court of Gwynedd.[[cite:f26a-lloyd1-cadwaladr]]",
        "## Digoll Again",
        "The long ridge above the Severn saw Welsh arms again four centuries later. In 1039 Gruffudd ap Llywelyn fell upon a Mercian army at Rhyd y Groes, a ford on the Severn which Lloyd placed near Gungrog and Cefn Digoll, and crushed it, killing its leader Edwin, the brother of Earl Leofric. As Cadwallon’s victory had once opened the way into the north, so Gruffudd’s at the foot of the same mountain made him the terror of the border.[[cite:f26a-lloyd2-gruffudd]]",
    ],
    cy=[
        "## Carreg ei dad",
        "Gosododd y beirdd frwydr gyntaf Cadwallon ar ben Digoll, ond roedd gwreiddiau’r tŷ yr ymladdai drosto ymhell i’r gogledd-orllewin, ym Môn. Am ei dad Cadfan ni ddywed unrhyw awdur hynafol ddim, eto drwy hap amser goroesodd ei garreg fedd. Am hir bu’n gapan drws y de yn eglwys Llangadwaladr ym Môn, ac mae bellach y tu mewn i’r eglwys. Darllenir arni ‘Catamanus rex sapientisimus opinatisimus omnium regum’, ‘y Brenin Cadfan, doethaf ac enwocaf o’r holl frenhinoedd’. Deallai J. E. Lloyd hynny i olygu bod Cadfan yn hawlio, fel y gwledig etifeddol, y lle blaenaf ymhlith llywodraethwyr y Cymry, a dyddiodd y garreg wrth ei llythrennau i’r seithfed ganrif.[[cite:f26a-lloyd1-catamanus]]",
        "Yr hawl honno i arwain y Brythoniaid oll a gariodd Cadwallon i Ddigoll ac ymlaen i’r gogledd.",
        "## Penda, y cynghreiriad",
        "Wedi i Gadwallon syrthio yn 634 OC, parhaodd ei gynghreiriad Penda â’r rhyfel. Yn 642 OC lladdodd Penda Oswallt o Northumbria ym mrwydr Maserfeld, a osodid gan hen draddodiad yng Nghroesoswallt, croes Oswallt. Efallai fod enw Penda’n dal ar gof yn Llannerch Banna, ger Ellesmere. Hyd y gellir barnu, meddai Lloyd, cafodd Penda gefnogaeth y Cymry bob amser.[[cite:f26a-lloyd1-penda]]",
        "Yn 655 OC gorymdeithiodd arweinwyr y Cymry gydag ef eto i Fernicia. Caewyd Oswy, brawd Oswallt, yng nghaer Iudeu ger Moryd Forth a’i orfodi i ildio trysor ei dŷ, creiriau ei dadau ac ysbail llawer buddugoliaeth dros y Brythoniaid. Rhannodd Penda ef ymhlith ei ddilynwyr, a gwnaeth llawenydd y Cymry o ennill yn ôl eu hen eiddo ‘Atbret Iudeu’ yn gofiadwy am flynyddoedd.[[cite:f26a-lloyd1-penda]]",
        "## Cadwaladr, ei fab",
        "Gadawodd Cadwallon fab, Cadwaladr, a oedd yn ôl pob tebyg yn blentyn o hyd pan fu farw ei dad, ac a ddaeth maes o law yn frenin ymhlith y Brythoniaid yn nyddiau Oswy.[[cite:f26a-lloyd1-penda]] Ni chofnodwyd yr un o’i weithredoedd, meddai Lloyd, eto rhaid ei fod yn ŵr o fri gwirioneddol, oherwydd parchai beirdd oesoedd diweddarach ei enw ac, ar adegau caled, proffwydent y deuai’n ôl i arwain y Cymry i fuddugoliaeth. Mae hen gerdd yn Llyfr Du Caerfyrddin yn edrych at y dydd ‘A phan del Kadualadir y orescin mon’. Bu farw yn y pla mawr yn 664 OC.[[cite:f26a-lloyd1-cadwaladr]]",
        "Mae eglwys Llangadwaladr, ddwy filltir o Aberffraw, yn hawlio Cadwaladr yn nawddsant ac yn sefydlydd, a chyda charreg Cadfan yn yr un eglwys mae’n dangos mai Aberffraw oedd prif gartref y teulu eisoes. O hynny ymlaen dyna brif lys Gwynedd.[[cite:f26a-lloyd1-cadwaladr]]",
        "## Digoll eto",
        "Gwelodd y grib hir uwchlaw Hafren arfau’r Cymry eto bedair canrif yn ddiweddarach. Yn 1039 ymosododd Gruffudd ap Llywelyn ar fyddin Fersaidd yn Rhyd y Groes, rhyd ar Hafren a osodai Lloyd ger Gungrog a Chefn Digoll, a’i dryllio, gan ladd ei harweinydd Edwin, brawd yr Iarll Leofric. Fel yr agorasai buddugoliaeth Cadwallon y ffordd i’r gogledd gynt, felly gwnaeth buddugoliaeth Gruffudd wrth droed yr un mynydd ef yn arswyd y gororau.[[cite:f26a-lloyd2-gruffudd]]",
    ],
)

ADD["person:gwenallt"] = dict(
    en=[
        "## Y Sant, 1928",
        "Between his two Chairs came the competition that made Gwenallt’s name known across Wales. Even before Aberystwyth he had taught for a year, as a pupil-teacher in 1916–17, dividing his days between the elementary school at Pontardawe and the sixth form of the county school.[[cite:f26a-dwb-gwenallt]] In 1928, at the National Eisteddfod at Treorchy, the subject for the Chair was ‘The Saint’, and Gwenallt’s awdl Y Sant was judged by far the best. Its frank images troubled the adjudicators, and they would not give him the Chair. The decision caused a sensation in Wales, and that same year he published Y Mynach and Y Sant together in a single booklet.[[cite:t3c-swansea-gwenallt,f26a-dwb-gwenallt]]",
        "Even so, the Dictionary of Welsh Biography records plainly that Y Sant, though it was not awarded the Chair, had been judged the best awdl at the Treorchy National Eisteddfod of 1928.[[cite:f26a-dwb-gwenallt]]",
        "## The Scholar of Aberystwyth",
        "At Aberystwyth Gwenallt took his M.A. in 1929, and in 1937 he married Nel Edwards; they had one daughter. His first fields of research were the lives of the saints and the art of rhetoric in the bardic schools at the end of the Middle Ages, which he published as Yr Areithiau Pros in 1934. Later he became best known as a historian of the literature of the nineteenth century.[[cite:f26a-dwb-gwenallt]]",
        "He made a selection of the prose in Cymraeg of R. J. Derfel, Detholiad o ryddiaith Gymraeg R. J. Derfel, in 1945, wrote Bywyd a Gwaith Islwyn, the life and work of the poet Islwyn, in 1948, and edited Y Storm, two poems by Islwyn, in 1954. When Yr Academi Gymreig began its magazine Taliesin, he edited it until 1964, through its first nine volumes.[[cite:f26a-dwb-gwenallt]]",
        "## Roots and Furnaces",
        "Gwenallt always kept close to the place he came from. In 1965 he wrote an essay on Rhydcymerau, the home of his parents, for the volume presented to his friend D. J. Williams, edited by J. Gwyn Griffiths and published that year. As his answer to the materialism of industrial society and to the crisis in Wales grew deeper, the Dictionary of Welsh Biography says, his style grew ever more uncompromising and rougher.[[cite:f26a-dwb-gwenallt]]",
        "His boyhood in the Swansea valley also became the ground of a novel, Ffwrneisiau, ‘Furnaces’, which was published in 1982, long after his death.[[cite:f26a-dwb-gwenallt]] So the poet from Alltwen, who took his bardic name from his village, carried both his worlds with him to the end: the farms of Carmarthenshire and the works of the Tawe, the faith of the chapel and the fire of the tinplate.[[cite:f26a-dwb-gwenallt]]",
    ],
    cy=[
        "## Y Sant, 1928",
        "Rhwng ei ddwy Gadair daeth y gystadleuaeth a wnaeth enw Gwenallt yn hysbys drwy Gymru. Hyd yn oed cyn Aberystwyth roedd wedi dysgu am flwyddyn, yn ddisgybl-athro yn 1916–17, gan rannu ei ddyddiau rhwng ysgol elfennol Pontardawe a chweched dosbarth yr ysgol sir.[[cite:f26a-dwb-gwenallt]] Yn 1928, yn Eisteddfod Genedlaethol Treorci, testun y Gadair oedd ‘Y Sant’, a barnwyd awdl Gwenallt yn orau o bell ffordd. Poenwyd y beirniaid gan ei delweddau plaen, ac ni roddent y Gadair iddo. Creodd y penderfyniad gyffro drwy Gymru, a’r un flwyddyn cyhoeddodd Y Mynach a Y Sant gyda’i gilydd mewn un llyfryn.[[cite:t3c-swansea-gwenallt,f26a-dwb-gwenallt]]",
        "Er hynny, mae’r Bywgraffiadur yn cofnodi’n blaen i Y Sant, er na chafodd y Gadair, gael ei barnu’n awdl orau Eisteddfod Genedlaethol Treorci yn 1928.[[cite:f26a-dwb-gwenallt]]",
        "## Ysgolhaig Aberystwyth",
        "Yn Aberystwyth cymerodd Gwenallt ei M.A. yn 1929, ac yn 1937 priododd Nel Edwards; bu iddynt un ferch. Ei feysydd ymchwil cyntaf oedd bucheddau’r saint a chelfyddyd rhethreg yn ysgolion y beirdd ar ddiwedd yr Oesoedd Canol, a gyhoeddodd fel Yr Areithiau Pros yn 1934. Yn ddiweddarach daeth yn fwyaf adnabyddus fel hanesydd llenyddiaeth y bedwaredd ganrif ar bymtheg.[[cite:f26a-dwb-gwenallt]]",
        "Lluniodd y gyfrol Detholiad o ryddiaith Gymraeg R. J. Derfel yn 1945, ysgrifennodd Bywyd a Gwaith Islwyn yn 1948, a golygu Y Storm, dwy gerdd gan Islwyn, yn 1954. Pan ddechreuodd Yr Academi Gymreig ei chylchgrawn Taliesin, ef a’i golygodd hyd 1964, drwy ei naw cyfrol gyntaf.[[cite:f26a-dwb-gwenallt]]",
        "## Gwreiddiau a ffwrneisiau",
        "Ni anghofiodd Gwenallt erioed o ble y daeth. Yn 1965 ysgrifennodd ysgrif ar Rydcymerau, cartref ei rieni, i’r gyfrol a gyflwynwyd i’w gyfaill D. J. Williams, dan olygyddiaeth J. Gwyn Griffiths, a gyhoeddwyd y flwyddyn honno. Wrth i’w ateb i fateroliaeth y gymdeithas ddiwydiannol ac i’r argyfwng yng Nghymru ddyfnhau, medd y Bywgraffiadur, aeth ei arddull yn fwyfwy digyfaddawd a garw.[[cite:f26a-dwb-gwenallt]]",
        "Daeth ei fachgendod yng Nghwm Tawe hefyd yn sail i nofel, Ffwrneisiau, a gyhoeddwyd yn 1982, ymhell wedi ei farw.[[cite:f26a-dwb-gwenallt]] Felly cariodd y bardd o’r Alltwen, a gymerodd ei enw barddol o’i bentref, ei ddau fyd gydag ef hyd y diwedd: ffermydd Sir Gâr a gweithfeydd Tawe, ffydd y capel a thân y tunplat.[[cite:f26a-dwb-gwenallt]]",
    ],
)

ADD["saints:dyfed"] = dict(
    en=[
        "## The Life Written at Mynyw",
        "Of all the Lives that tell of these saints, the one that matters most for Dyfed was written in Dewi’s own church. J. E. Lloyd called the Life of Saint David the oldest and most trustworthy of its group. It was written about 1090 by Rhygyfarch, son of Bishop Sulien of St Davids, who came of a family of scholars and could use whatever records the cathedral held. In its account of the early discipline of the monks of St Davids, Lloyd believed, it keeps very old material and describes customs that had long since passed away.[[cite:f26a-lloyd1-dewi]]",
        "Rhygyfarch makes David the son of Sanctus, a king of Ceredigion, and of Non, and has him born on the north shore of St Brides Bay at the spot now marked by Saint Non’s Chapel, about AD 520, a date Lloyd thought probably not far wrong. The honour paid to Non, not only in Wales but in Cornwall, Devon and Brittany, gives her, in Lloyd’s words, an assured place in history.[[cite:f26a-lloyd1-dewi]]",
        "## Henfynyw and Clegyr Boia",
        "The Life records that David was baptised by Saint Ailbe of Emly, and spent his first years at Henfynyw in Ceredigion, in a school taught by his cousin, a bishop named Guistilianus. After he became a priest he went to the school of Paulinus and stayed there for many years.[[cite:f26a-lloyd1-dewi]]",
        "When he came back to Mynyw, Menevia in its Latin form, he had to deal with the ruler of that country, a man called Boia, whose fort is still pointed out at Clegyr Boia, the rocks of Boia, a short walk from the city. Only after that struggle was David able to settle in peace in Glyn Rhosyn, the little valley that has belonged to his name ever since.[[cite:f26a-lloyd1-dewi]]",
        "## The Waterdrinker",
        "The monks of St Davids lived the hardest life of any in the land. Their abbot was known as Dewi Ddyfrwr, David the Waterdrinker, and for ages afterwards those who followed him as abbot were bound never to eat meat. In Rhygyfarch’s picture of the old life of the community, monks are yoked to the plough in place of oxen, while others dig and hoe the ground.[[cite:f26a-lloyd1-dewi]]",
        "That David was a bishop, Lloyd wrote, may be believed without hesitation, and the Welsh Annals call him ‘Dauid episcopus moni iudeorum’, David, bishop of Mynyw. His power came from his place as abbot of Mynyw and as founder of daughter houses across south Wales.[[cite:f26a-lloyd1-dewi]]",
        "## Friends Across the Sea",
        "The saints of Dyfed looked out over the western sea, and the sea joined them to others. David was in close touch with the founders of the Irish monasteries, men like Saint Maedhog of Ferns and Saint Senan, and he was honoured in Devon, at Thelbridge and Ashprington, in Cornwall at Davidstow, and in Brittany at Saint-Divy near Landerneau.[[cite:f26a-lloyd1-dewi]]",
        "So the little valley under the cliffs of Pebidiog became the heart of a fellowship that reached from Ireland to Brittany, and the pilgrims who came to the shrine of Dewi in later ages were following roads that the saints themselves had first travelled.",
    ],
    cy=[
        "## Y fuchedd a ysgrifennwyd ym Mynyw",
        "O’r holl fucheddau sy’n sôn am y saint hyn, yr un bwysicaf i Ddyfed a ysgrifennwyd yn eglwys Dewi ei hun. Galwodd J. E. Lloyd Fuchedd Dewi y hynaf a’r fwyaf dibynadwy o’i grŵp. Ysgrifennwyd hi tua 1090 gan Rhygyfarch, mab yr Esgob Sulien o Dyddewi, a oedd o deulu o ysgolheigion ac a allai ddefnyddio pa gofnodion bynnag oedd gan yr eglwys gadeiriol. Yn ei hanes am ddisgyblaeth gynnar mynachod Tyddewi, credai Lloyd, mae’n cadw deunydd hen iawn ac yn disgrifio arferion a oedd wedi hen ddiflannu.[[cite:f26a-lloyd1-dewi]]",
        "Gwna Rhygyfarch Ddewi’n fab i Sant, brenin Ceredigion, ac i Non, a’i eni ar lan ogleddol Bae Sain Ffraid yn y fan a nodir heddiw gan Gapel Non, tua 520 OC, dyddiad y tybiai Lloyd nad oedd ymhell o’i le. Mae’r parch a roddwyd i Non, nid yn unig yng Nghymru ond yng Nghernyw, Dyfnaint a Llydaw, yn rhoi iddi, yng ngeiriau Lloyd, le sicr mewn hanes.[[cite:f26a-lloyd1-dewi]]",
        "## Henfynyw a Chlegyr Boia",
        "Dywed y Fuchedd i Ddewi gael ei fedyddio gan Sant Ailbe o Emly, a threulio’i flynyddoedd cyntaf yn Henfynyw yng Ngheredigion, mewn ysgol a gadwai ei gefnder, esgob o’r enw Guistilianus. Wedi iddo ddod yn offeiriad aeth i ysgol Peulin ac aros yno am flynyddoedd lawer.[[cite:f26a-lloyd1-dewi]]",
        "Pan ddaeth yn ôl i Fynyw, Menevia yn Lladin, bu’n rhaid iddo ddelio â llywodraethwr y wlad honno, gŵr o’r enw Boia, y dangosir ei gaer o hyd yng Nghlegyr Boia, ychydig o daith gerdded o’r ddinas. Dim ond wedi’r frwydr honno y gallodd Dewi ymsefydlu mewn heddwch yng Nglyn Rhosyn, y cwm bach a fu’n eiddo i’w enw byth wedyn.[[cite:f26a-lloyd1-dewi]]",
        "## Y Dyfrwr",
        "Bywyd caletaf y wlad oedd bywyd mynachod Tyddewi. Adwaenid eu habad fel Dewi Ddyfrwr, ac am oesoedd wedyn rhwymid y rhai a’i dilynai’n abad i beidio byth â bwyta cig. Yn narlun Rhygyfarch o hen fywyd y gymuned, mae mynachod dan yr iau wrth yr aradr yn lle ychen, tra bo eraill yn palu a chwynnu’r tir.[[cite:f26a-lloyd1-dewi]]",
        "Gellir credu’n ddibetrus, meddai Lloyd, fod Dewi’n esgob, ac mae Annales Cambriae yn ei alw’n ‘Dauid episcopus moni iudeorum’, Dewi, esgob Mynyw. Deuai ei rym o’i le fel abad Mynyw ac fel sefydlydd tai merch ar draws de Cymru.[[cite:f26a-lloyd1-dewi]]",
        "## Cyfeillion dros y môr",
        "Edrychai saint Dyfed allan dros fôr y gorllewin, a’r môr a’u hunai ag eraill. Roedd Dewi mewn cysylltiad agos â sefydlwyr mynachlogydd Iwerddon, gwŷr fel Sant Maedhog o Ferns a Sant Senan, ac fe’i hanrhydeddwyd yn Nyfnaint, yn Thelbridge ac Ashprington, yng Nghernyw yn Davidstow, ac yn Llydaw yn Saint-Divy ger Landerneau.[[cite:f26a-lloyd1-dewi]]",
        "Felly daeth y cwm bach dan glogwyni Pebidiog yn galon cymdeithas a ymestynnai o Iwerddon i Lydaw, a’r pererinion a ddeuai at gysegr Dewi mewn oesoedd diweddarach yn dilyn ffyrdd a deithiwyd gyntaf gan y saint eu hunain.",
    ],
)

ADD["event:Aberfan"] = dict(
    en=[
        "## The Tribunal",
        "The grief of Aberfan was followed by the search for the truth, and it began within days. On 26 October 1966 the Secretary of State for Wales appointed a Tribunal of Inquiry under Lord Justice Edmund Davies.[[cite:g16-gov-aberfaninquiry]] In the House of Commons the Secretary of State later described its chairman as ‘a Welshman born and bred in a neighbouring valley’.[[cite:g16-hansard-aberfan1967]] The Tribunal heard 136 witnesses, examined 300 exhibits and sat for 76 days, the longest inquiry of its kind in Britain up to that time. The evidence ran from the history of mining in the valley to its geology, and from schoolboys to professors.[[cite:g16-gov-aberfaninquiry]]",
        "Its report was published on 3 August 1967.[[cite:g16-gov-aberfaninquiry]] Its first finding was plain: ‘Blame for the disaster rests upon the National Coal Board.’[[cite:aberfan-1967]]",
        "## What the Scientists Found",
        "Behind the report lay months of careful scientific work. The Tribunal set investigations going under Professor A. W. Bishop of London University, and the Aberfan Parents’ and Residents’ Association engaged independent experts of its own, so that the families had their own voice in the science. Seven of the reports were later published together in 1969.[[cite:f26a-aberfan-tech]]",
        "The geotechnical report found that Tip 7 had been unstable, and sliding from time to time, for years before the morning of the disaster. In the latter part of 1963 a slip had sent a flow of rubbish more than seven hundred feet down the mountainside. In the final slide some 140,000 cubic yards of waste came down onto the lower slopes and into the village, and about 50,000 cubic yards of it crossed the embankment. In all some 320,000 cubic yards had been tipped there, and in June 1965 the tip stood about 220 feet high from its crest to its toe. The rise in water pressure that set it moving followed rain that was heavy, but not unusually so.[[cite:f26a-aberfan-tech]]",
        "## The Tips Taken Away",
        "Other tips still stood above the village, and the people of Aberfan would not live beneath them. At first they were told the remaining tips would not be removed, until the Secretary of State for Wales, George Thomas, gave way.[[cite:g09-bbc-aberfan]] Even then the disaster fund was made to give £150,000 towards the cost, after the Coal Board and the Treasury refused to bear it all, a sum not repaid until 1997.[[cite:g17-gov-aberfan-fund]]",
        "The work of taking away and reshaping the tips was itself a pioneering feat of earth-moving, draining and landscaping on a huge scale, and today the hillside above Aberfan has grown green again and blends into the mountain.[[cite:t3c-cadw-aberfan]]",
        "## A School for Ynysowen",
        "Aberfan, Merthyr Vale and Mount Pleasant together make up the community of Ynysowen, some eight thousand people, which grew up around the Merthyr Vale colliery begun in 1869.[[cite:g09-bbc-aberfan]] After the disaster the Queen promised a bereaved mother, Elaine Richards, that she would come back to open the school when it was rebuilt, and on her Diamond Jubilee tour she kept that promise and opened Ynysowen Community Primary School, her fourth visit to the village since 21 October 1966. The school choir sang ‘Hand in Hand’.[[cite:t3c-dailypost-aberfanqueen]] The children of the valley were in school again, and the village that lost so many of its young had made sure the next generation would grow up in its care.",
    ],
    cy=[
        "## Y Tribiwnlys",
        "Dilynwyd galar Aberfan gan y chwilio am y gwir, a dechreuodd hynny o fewn dyddiau. Ar 26 Hydref 1966 penododd Ysgrifennydd Gwladol Cymru Dribiwnlys Ymchwiliad dan yr Arglwydd Ustus Edmund Davies.[[cite:g16-gov-aberfaninquiry]] Yn Nhŷ’r Cyffredin disgrifiodd yr Ysgrifennydd Gwladol ei gadeirydd yn ddiweddarach fel ‘Cymro wedi’i eni a’i fagu mewn cwm cyfagos’.[[cite:g16-hansard-aberfan1967]] Clywodd y Tribiwnlys 136 o dystion, archwilio 300 o arddangosion ac eistedd am 76 diwrnod, yr ymchwiliad hwyaf o’i fath ym Mhrydain hyd hynny. Rhedai’r dystiolaeth o hanes mwyngloddio yn y cwm i’w ddaeareg, ac o fechgyn ysgol i athrawon prifysgol.[[cite:g16-gov-aberfaninquiry]]",
        "Cyhoeddwyd ei adroddiad ar 3 Awst 1967.[[cite:g16-gov-aberfaninquiry]] Roedd ei ganfyddiad cyntaf yn blaen: ar y Bwrdd Glo Cenedlaethol y mae’r bai am y trychineb.[[cite:aberfan-1967]]",
        "## Yr hyn a ganfu’r gwyddonwyr",
        "Y tu ôl i’r adroddiad roedd misoedd o waith gwyddonol gofalus. Cychwynnodd y Tribiwnlys ymchwiliadau dan yr Athro A. W. Bishop o Brifysgol Llundain, a chyflogodd Cymdeithas Rhieni a Thrigolion Aberfan ei harbenigwyr annibynnol ei hun, fel bod gan y teuluoedd eu llais eu hunain yn y wyddoniaeth. Cyhoeddwyd saith o’r adroddiadau gyda’i gilydd yn 1969.[[cite:f26a-aberfan-tech]]",
        "Canfu’r adroddiad geodechnegol fod Tomen 7 wedi bod yn ansefydlog, ac yn llithro o bryd i’w gilydd, am flynyddoedd cyn bore’r trychineb. Yn rhan olaf 1963 roedd llithriad wedi anfon llif o rwbel fwy na saith can troedfedd i lawr y mynydd. Yn y llithriad olaf daeth rhyw 140,000 llathen giwbig o wastraff i lawr ar y llethrau isaf ac i’r pentref, ac aeth tua 50,000 llathen giwbig ohono dros yr arglawdd. Ar y cyfan roedd rhyw 320,000 llathen giwbig wedi’u tipio yno, ac ym Mehefin 1965 safai’r domen tua 220 troedfedd o uchder o’i chrib i’w throed. Dilynodd y codiad yng ngwasgedd y dŵr a’i symudodd law a oedd yn drwm, ond nid yn anarferol felly.[[cite:f26a-aberfan-tech]]",
        "## Symud y tomenni",
        "Safai tomenni eraill uwchlaw’r pentref o hyd, ac ni fynnai pobl Aberfan fyw danynt. Ar y dechrau dywedwyd wrthynt na fyddai’r tomenni eraill yn cael eu symud, nes i Ysgrifennydd Gwladol Cymru, George Thomas, ildio.[[cite:g09-bbc-aberfan]] Hyd yn oed wedyn gorfodwyd cronfa’r trychineb i roi £150,000 at y gost, wedi i’r Bwrdd Glo a’r Trysorlys wrthod ei thalu’n llawn, swm na thalwyd yn ôl tan 1997.[[cite:g17-gov-aberfan-fund]]",
        "Roedd y gwaith o symud ac ail-lunio’r tomenni ei hun yn gamp arloesol o symud pridd, draenio a thirlunio ar raddfa enfawr, a heddiw mae’r llethr uwchlaw Aberfan wedi glasu eto ac yn ymdoddi i’r mynydd.[[cite:t3c-cadw-aberfan]]",
        "## Ysgol i Ynysowen",
        "Mae Aberfan, Merthyr Vale a Mount Pleasant gyda’i gilydd yn ffurfio cymuned Ynysowen, rhyw wyth mil o bobl, a dyfodd o gwmpas glofa Merthyr Vale a ddechreuwyd yn 1869.[[cite:g09-bbc-aberfan]] Wedi’r trychineb addawodd y Frenhines i fam mewn galar, Elaine Richards, y deuai’n ôl i agor yr ysgol pan godid hi eto, ac ar ei thaith y Jiwbilî Ddiemwnt cadwodd yr addewid ac agor Ysgol Gynradd Gymunedol Ynysowen, ei phedwerydd ymweliad â’r pentref ers 21 Hydref 1966. Canodd côr yr ysgol ‘Hand in Hand’.[[cite:t3c-dailypost-aberfanqueen]] Roedd plant y cwm yn yr ysgol eto, a’r pentref a gollodd gynifer o’i rai ifanc wedi gofalu y byddai’r genhedlaeth nesaf yn tyfu yn ei gofal.",
    ],
)

ADD["battle:crecy"] = dict(
    en=[
        "## Syr Rhys ap Gruffudd",
        "Hywel of the Axe was not the only Welsh captain on the field. The greatest of the Welsh gentry of his age, Rhys ap Gruffudd, was there too. The Dictionary of Welsh Biography calls him the wealthiest and most influential of the native gentry of the fourteenth century, with lands centred on Llansadwrn in Cantref Mawr. In the Scottish wars, and afterwards in the French campaigns, he raised and led the fighting men of south-west Wales; he was an active campaigner himself, and the most prominent of all the Welsh captains.[[cite:f26a-dwb-rhys]]",
        "He was made a knight between June and November 1346, possibly after Crécy, at which battle he was present. From then on he was Syr Rhys. He did not live to see the second great victory of the reign: he died at Carmarthen on 10 May 1356, a few months before Poitiers, and was buried in the town.[[cite:f26a-dwb-rhys]]",
        "## Remembered by the Poets",
        "The poets of Wales knew him well. Dafydd ap Gwilym, the son of his mother’s cousin, refers to Sir Rhys in a poem made about 1346, the very year of Crécy.[[cite:f26a-dwb-rhys]] When he died, Iolo Goch sang his elegy, describing the funeral at Carmarthen in 1356; it is Iolo’s only surviving poem to a nobleman of the south. Iolo delighted, the Dictionary of Welsh Biography says, in the feats of arms of his patrons, and he even sang to King Edward III himself.[[cite:g46-dwb-iolo]]",
        "Through Sir Rhys’s son, Sir Rhys the younger, the family’s great estates passed down the generations, until in time they came to Sir Rhys ap Thomas, who would stand beside Henry Tudor at Bosworth.[[cite:f26a-dwb-rhys]]",
        "## Hywel of the Axe at Criccieth",
        "The other hero of Crécy came home to the north. About 1359 Hywel ap Gruffudd became constable of Criccieth castle, and he lived there in his later years. Life in the castle in his day is described vividly in a poem by Iolo Goch, who counted Sir Hywel among his patrons.[[cite:g23-dwb-hywel-fwyall,g46-dwb-iolo]]",
        "So the men of Crécy lived on in Cymraeg, in the poems of the cywyddwyr, at a time when the battle itself was told in French by Froissart.",
        "## Thousands From Wales",
        "Rhys and Hywel were the captains, but behind them stood the ordinary men of Wales. In the long wars with France, A. G. Bradley wrote, Welsh soldiers as well as Welsh gentlemen served by thousands in the king’s armies, and about a third of the victorious army at Crécy were Welshmen.[[cite:g19-bradley-intro]] The longbowmen in green and white who stood fast against the charge, and the spearmen beside them, came from the farms and valleys of Gwent and Flint, Cantref Mawr and Eifionydd, and their names, unlike those of their captains, were never written down.",
    ],
    cy=[
        "## Syr Rhys ap Gruffudd",
        "Nid Hywel y Fwyall oedd yr unig gapten Cymreig ar y maes. Roedd y mwyaf o fonedd Cymru yn ei oes, Rhys ap Gruffudd, yno hefyd. Geilw’r Bywgraffiadur ef y cyfoethocaf a’r mwyaf dylanwadol o’r bonedd brodorol yn y bedwaredd ganrif ar ddeg, gyda’i diroedd yn Llansadwrn yn y Cantref Mawr. Yn rhyfeloedd yr Alban, ac wedyn yn ymgyrchoedd Ffrainc, ef a godai ac a arweiniai wŷr ymladd de-orllewin Cymru; roedd yn ymgyrchwr gweithgar ei hun, ac yn amlycaf o holl gapteiniaid Cymru.[[cite:f26a-dwb-rhys]]",
        "Fe’i gwnaed yn farchog rhwng Mehefin a Thachwedd 1346, efallai ar ôl Crécy, lle bu’n bresennol. O hynny ymlaen ef oedd Syr Rhys. Ni fu fyw i weld ail fuddugoliaeth fawr y teyrnasiad: bu farw yng Nghaerfyrddin ar 10 Mai 1356, ychydig fisoedd cyn Poitiers, a’i gladdu yn y dref.[[cite:f26a-dwb-rhys]]",
        "## Cofio gan y beirdd",
        "Roedd beirdd Cymru’n ei adnabod yn dda. Mae Dafydd ap Gwilym, mab cefnder i’w fam, yn cyfeirio at Syr Rhys mewn cerdd a wnaed tua 1346, union flwyddyn Crécy.[[cite:f26a-dwb-rhys]] Pan fu farw, canodd Iolo Goch ei farwnad, gan ddisgrifio’r angladd yng Nghaerfyrddin yn 1356; dyma unig gerdd Iolo i uchelwr o’r de sydd wedi goroesi. Ymhyfrydai Iolo, medd y Bywgraffiadur, yng nghampau milwrol ei noddwyr, a chanodd hyd yn oed i’r Brenin Edward III ei hun.[[cite:g46-dwb-iolo]]",
        "Drwy fab Syr Rhys, Syr Rhys yr ieuengaf, aeth stadau mawr y teulu i lawr y cenedlaethau, nes dod maes o law i Syr Rhys ap Thomas, a safai wrth ochr Harri Tudur yn Bosworth.[[cite:f26a-dwb-rhys]]",
        "## Hywel y Fwyall yng Nghricieth",
        "Daeth arwr arall Crécy adref i’r gogledd. Tua 1359 daeth Hywel ap Gruffudd yn gwnstabl castell Cricieth, a bu’n byw yno yn ei flynyddoedd olaf. Disgrifir bywyd y castell yn ei ddydd yn fyw mewn cerdd gan Iolo Goch, a gyfrifai Syr Hywel ymhlith ei noddwyr.[[cite:g23-dwb-hywel-fwyall,g46-dwb-iolo]]",
        "Felly bu gwŷr Crécy fyw yn y Gymraeg, yng ngherddi’r cywyddwyr, ar adeg pan adroddid y frwydr ei hun yn Ffrangeg gan Froissart.",
        "## Miloedd o Gymru",
        "Rhys a Hywel oedd y capteiniaid, ond y tu ôl iddynt safai gwŷr cyffredin Cymru. Yn rhyfeloedd hir Ffrainc, ysgrifennodd A. G. Bradley, gwasanaethodd milwyr Cymreig yn ogystal ag uchelwyr Cymreig wrth y miloedd ym myddinoedd y brenin, ac roedd tua thraean o’r fyddin fuddugol yn Crécy yn Gymry.[[cite:g19-bradley-intro]] O ffermydd a chymoedd Gwent a’r Fflint, y Cantref Mawr ac Eifionydd y daeth y saethwyr bwa hir mewn gwyrdd a gwyn a safodd yn gadarn yn erbyn y rhuthr, a’r gwaywffonwyr wrth eu hochr, ac yn wahanol i enwau eu capteiniaid, ni chofnodwyd eu henwau hwy erioed.",
    ],
)

ADD["person:david-brunt"] = dict(
    en=[
        "## Two Prizes in One Year",
        "That long roll of honours began with two prizes won in a single year. In 1904 the young man from Llanhilleth won a distinction in additional mathematics at Higher School Certificate level, and with it a county exhibition worth £30 a year for three years.[[cite:f26a-dwb-brunt]]",
        "In the same year he took the top entrance scholarship at Aberystwyth, worth £40 a year for the same three years. For the son of a farm worker who had gone down the pit, those two awards opened the way to the university, and to everything that followed.[[cite:f26a-dwb-brunt]]",
        "## From the Front to the Air Ministry",
        "When the war ended he did not go back to teaching. He entered the Meteorological Office, which in 1921 became part of the Air Ministry, and he went on with his own research there.[[cite:f26a-dwb-brunt]]",
        "His study of the lowest layers of the air, the BBC says, had been spurred by the use of poison gas in that war. He was brilliant at mathematics, and he saw early how statistics could master great piles of data.[[cite:f26a-dwb-brunt]][[cite:g52-bbc-brunt]]",
        "His first book, Combination of Observations, came out in 1917, while the war was still being fought. It was followed in 1928 by Meteorology, and then by the great Physical and Dynamical Meteorology of 1934 and the two books he wrote for everyone.[[cite:f26a-dwb-brunt]]",
        "## Leader of the Learned Societies",
        "His fellow scientists trusted him to lead them. He was president of the Royal Meteorological Society from 1942 to 1944, and that society gave him both its Buchan prize and its Symons gold medal.[[cite:f26a-dwb-brunt]]",
        "He was president of the Physical Society from 1945 to 1947. He chaired the British Gliding Association from 1935 to 1946.[[cite:f26a-dwb-brunt]]",
        "In the year he left his chair, 1952, he became chairman of the Electricity Supply Research Council, and he led it until 1959, giving his science to the needs of industry as well as of the forecasters.[[cite:f26a-dwb-brunt]]",
        "## A Scholar to the End",
        "The universities kept honouring him. Cambridge, where he had taken his firsts, made him a Doctor of Science in 1940, and London gave him an honorary D.Sc. in 1960. Two years after he left his chair, he was elected a Fellow of Imperial College, where he had taught for so long.[[cite:f26a-dwb-brunt]]",
        "So the boy who had his first lessons in Cymraeg from a single teacher in the school at Staylittle became, in the words of his biographer, the most distinguished meteorologist in Britain in the first half of the twentieth century. The BBC remembers him as the father of meteorology.[[cite:f26a-dwb-brunt]][[cite:g52-bbc-brunt]]",
    ],
    cy=[
        "## Dwy wobr mewn un flwyddyn",
        "Dechreuodd y rhestr hir honno o anrhydeddau â dwy wobr a enillwyd mewn un flwyddyn. Yn 1904 enillodd y llanc o Lanhiledd ragoriaeth mewn mathemateg ychwanegol ar lefel Tystysgrif Ysgol Uwch, a chyda hi arddangosfa sirol werth £30 y flwyddyn am dair blynedd.[[cite:f26a-dwb-brunt]]",
        "Yn yr un flwyddyn cipiodd brif ysgoloriaeth fynediad Aberystwyth, gwerth £40 y flwyddyn am yr un tair blynedd. I fab gwas fferm a aethai i lawr y pwll, agorodd y ddwy wobr honno’r ffordd i’r brifysgol, ac i bopeth a ddilynodd.[[cite:f26a-dwb-brunt]]",
        "## O’r ffrynt i’r Weinyddiaeth Awyr",
        "Wedi i’r rhyfel ddod i ben nid aeth yn ôl i ddysgu. Aeth i’r Swyddfa Dywydd, a ddaeth yn rhan o’r Weinyddiaeth Awyr yn 1921, a pharhaodd â’i ymchwil ei hun yno.[[cite:f26a-dwb-brunt]]",
        "Ysgogwyd ei astudiaeth o haenau isaf yr awyr, medd y BBC, gan y defnydd o nwy gwenwynig yn y rhyfel hwnnw. Roedd yn ddisglair mewn mathemateg, a gwelodd yn gynnar sut y gallai ystadegaeth feistroli tomenni o ddata.[[cite:f26a-dwb-brunt]][[cite:g52-bbc-brunt]]",
        "Daeth ei lyfr cyntaf, Combination of Observations, allan yn 1917, a’r rhyfel yn dal i gael ei ymladd. Fe’i dilynwyd yn 1928 gan Meteorology, ac wedyn gan y gwaith mawr Physical and Dynamical Meteorology yn 1934 a’r ddau lyfr a ysgrifennodd i bawb.[[cite:f26a-dwb-brunt]]",
        "## Arweinydd y cymdeithasau dysgedig",
        "Roedd ei gyd-wyddonwyr yn ymddiried ynddo i’w harwain. Bu’n llywydd y Gymdeithas Feteorolegol Frenhinol o 1942 hyd 1944, a rhoddodd y gymdeithas honno iddo ei gwobr Buchan a’i medal aur Symons.[[cite:f26a-dwb-brunt]]",
        "Bu’n llywydd y Gymdeithas Ffiseg o 1945 hyd 1947. Cadeiriodd Gymdeithas Gleidio Prydain o 1935 hyd 1946.[[cite:f26a-dwb-brunt]]",
        "Yn y flwyddyn y gadawodd ei gadair, 1952, daeth yn gadeirydd Cyngor Ymchwil y Cyflenwad Trydan, a’i arwain hyd 1959, gan roi ei wyddoniaeth at anghenion diwydiant yn ogystal â’r daroganwyr.[[cite:f26a-dwb-brunt]]",
        "## Ysgolhaig hyd y diwedd",
        "Daliodd y prifysgolion i’w anrhydeddu. Gwnaeth Caergrawnt, lle cawsai ei raddau dosbarth cyntaf, ef yn Ddoethur mewn Gwyddoniaeth yn 1940, a rhoddodd Llundain D.Sc. er anrhydedd iddo yn 1960. Ddwy flynedd wedi iddo adael ei gadair, etholwyd ef yn Gymrawd Coleg Imperial, lle bu’n dysgu cyhyd.[[cite:f26a-dwb-brunt]]",
        "Felly daeth y bachgen a gafodd ei wersi cyntaf yn Gymraeg gan un athro yn ysgol Penffordd-las, yng ngeiriau ei gofiannydd, yn feteorolegydd mwyaf nodedig Prydain yn hanner cyntaf yr ugeinfed ganrif. Mae’r BBC yn ei gofio fel tad meteoroleg.[[cite:f26a-dwb-brunt]][[cite:g52-bbc-brunt]]",
    ],
)

ADD["person:cynfarch-oer"] = dict(
    en=[
        "## Nyfain, Daughter of Brychan",
        "The Britons of the North lived on in memory as well as in names, and Welsh tradition remembered the household of Cynfarch too. His wife, the genealogies say, was Nyfain, daughter of Brychan, and she was the mother of Urien and of his sister Efrddyl.[[cite:f26a-wcd-cynfarch]]",
        "A triad, one of the old groups of three in which Welsh learning was kept, names her among the ‘Three Fair Womb-Burdens’ of the Isle of Britain, for she bore twins, Urien and Efrddyl. That is the version in the manuscript Peniarth 50. The Peniarth 47 version makes it triplets, Urien, Llew and Arawn.[[cite:f26a-wcd-cynfarch]]",
        "## Four Sons in Hanesyn Hen",
        "Another old tract, Hanesyn Hen, gives Cynfarch four sons: Llew, Arawn, Urien and Anarawn, who is called ‘archesgob Llydaw’, archbishop of Brittany. Cynfarch was also the father of a daughter, Enynny.[[cite:f26a-wcd-cynfarch]]",
        "The brothers of Urien were well enough known that when Geoffrey of Monmouth’s history was turned into Cymraeg as Brut y Brenhinedd, the translators, who knew that Urien had brothers named Llew and Arawn, set them into the story. So the Brut Dingestow text speaks of ‘Araun uab Kynuarch urenhin Yscothlond’, Arawn son of Cynfarch, king of Scotland, as Rachel Bromwich showed.[[cite:f26a-wcd-arawn]]",
        "## Efrddyl and Enynny",
        "Efrddyl, the twin sister of Urien, married Eliffer Gosgorddfawr, Eliffer of the Great Retinue, and was the mother of triplets, Gwrgi, Peredur and Ceindrech Benasgell.[[cite:f26a-wcd-efrddyl]]",
        "She is named in two stanzas of the Llywarch Hen poetry on the death of her brother. Ifor Williams translated one of them: ‘Sad is Efrddyl because of her loss tonight / And because of the fate ordained her. / At Aber Lleu her brother was slain.’[[cite:f26a-wcd-efrddyl]]",
        "Her sister Enynny appears in the Life of Saint Cadog, as Enhinti and later Henninni, daughter of Cynfarch son of Meirchion. She was the mother of the Meurig who was ‘given’ to Cadog as a king. Jesus College manuscript 20 calls her Emminni, daughter of Cynfarch and mother of Meurig, and another passage suggests that her husband was Caradog Freichfras.[[cite:f26a-wcd-enynny]]",
        "## A Link That Held a Nation’s Memory",
        "Cynfarch himself, Peter Bartrum wrote, is known in Welsh tradition only as a link in the genealogies. Yet that link held a great deal: through him the poets and genealogists tied Rheged to Brycheiniog through Nyfain, and to Gwent and the saints of the south through Enynny and Meurig.[[cite:f26a-wcd-cynfarch]][[cite:f26a-wcd-enynny]]",
        "His descendants were known by his name as the Cynferchyn, and in the text of Owain and Luned the Three Hundred Swords of the Cynferchyn belong to his grandson Owain son of Urien. So the name of Cynfarch Oer rode on with the swords of his grandson, wherever the Cymry told of the Men of the North.[[cite:f26a-wcd-cynfarch]]",
    ],
    cy=[
        "## Nyfain ferch Brychan",
        "Bu Brythoniaid y Gogledd fyw yn y cof yn ogystal â mewn enwau, a chofiai traddodiad Cymru deulu Cynfarch hefyd. Ei wraig, medd yr achau, oedd Nyfain ferch Brychan, a hi oedd mam Urien a’i chwaer Efrddyl.[[cite:f26a-wcd-cynfarch]]",
        "Mae triawd, un o’r hen grwpiau o dri y cedwid dysg Cymru ynddynt, yn ei henwi ymhlith ‘Tri Gwyndorllwyth’ Ynys Prydain, gan iddi esgor ar efeilliaid, Urien ac Efrddyl. Dyna’r fersiwn yn llawysgrif Peniarth 50. Gwna fersiwn Peniarth 47 hwy’n dripledi, Urien, Llew ac Arawn.[[cite:f26a-wcd-cynfarch]]",
        "## Pedwar mab yn Hanesyn Hen",
        "Rhydd hen dract arall, Hanesyn Hen, bedwar mab i Gynfarch: Llew, Arawn, Urien ac Anarawn, a elwir yn ‘archesgob Llydaw’. Roedd Cynfarch hefyd yn dad i ferch, Enynny.[[cite:f26a-wcd-cynfarch]]",
        "Roedd brodyr Urien mor adnabyddus nes i’r cyfieithwyr, pan droswyd hanes Sieffre o Fynwy i’r Gymraeg fel Brut y Brenhinedd, a hwythau’n gwybod fod gan Urien frodyr o’r enw Llew ac Arawn, eu gosod yn yr hanes. Felly mae testun Brut Dingestow yn sôn am ‘Araun uab Kynuarch urenhin Yscothlond’, Arawn fab Cynfarch, brenin yr Alban, fel y dangosodd Rachel Bromwich.[[cite:f26a-wcd-arawn]]",
        "## Efrddyl ac Enynny",
        "Priododd Efrddyl, gefeilles Urien, ag Eliffer Gosgorddfawr, a hi oedd mam y tripledi Gwrgi, Peredur a Cheindrech Benasgell.[[cite:f26a-wcd-efrddyl]]",
        "Fe’i henwir mewn dau englyn o ganu Llywarch Hen am farw ei brawd. Cyfieithodd Ifor Williams un ohonynt i’r Saesneg: ‘Sad is Efrddyl because of her loss tonight / And because of the fate ordained her. / At Aber Lleu her brother was slain.’[[cite:f26a-wcd-efrddyl]]",
        "Mae ei chwaer Enynny yn ymddangos ym Muchedd Sant Cadog, fel Enhinti ac wedyn Henninni, merch Cynfarch ap Meirchion. Hi oedd mam y Meurig a ‘roddwyd’ i Gadog yn frenin. Geilw llawysgrif Coleg Iesu 20 hi’n Emminni, merch Cynfarch a mam Meurig, ac mae darn arall yn awgrymu mai Caradog Freichfras oedd ei gŵr.[[cite:f26a-wcd-enynny]]",
        "## Dolen a ddaliodd gof cenedl",
        "Nid adwaenir Cynfarch ei hun yn nhraddodiad Cymru, ysgrifennodd Peter Bartrum, ond fel dolen yn yr achau. Eto daliai’r ddolen honno lawer: drwyddo ef clymodd y beirdd a’r achwyr Reged wrth Frycheiniog drwy Nyfain, ac wrth Went a seintiau’r de drwy Enynny a Meurig.[[cite:f26a-wcd-cynfarch]][[cite:f26a-wcd-enynny]]",
        "Gelwid ei ddisgynyddion ar ei enw yn Gynferchyn, ac yn nhestun Owain a Luned perthyn Trichant Cleddyf y Cynferchyn i’w ŵyr Owain ab Urien. Felly marchogodd enw Cynfarch Oer ymlaen gyda chleddyfau ei ŵyr, lle bynnag y soniai’r Cymry am Wŷr y Gogledd.[[cite:f26a-wcd-cynfarch]]",
    ],
)

ADD["battle:reichswald1945"] = dict(
    en=[
        "## Goch, the Last Bulwark",
        "With the forest in their hands, the Welsh Division looked east to the next prize. The final act of Operation Veritable on the front of the 30th Corps was the struggle for Goch, which the Canadian official history calls a bulwark of the German defence east of the Reichswald.[[cite:f26a-cmhq-goch]]",
        "Goch was a town of 10,000 people, divided by the river Niers. On every side but the south-east it was guarded by two anti-tank ditches, an inner and an outer, about 1,000 yards apart, so that any attacker had to cross one great trench and then another.[[cite:f26a-cmhq-goch]]",
        "In General Horrocks’s plan for his corps, the 53rd Division was to wait on the high ground west of the railway, ready to send in one brigade or more at short notice wherever it was needed. By 17 February the 53rd Welsh and the 43rd Wessex Divisions were closing in on the town from the north and north-east, and the 51st Highland Division from the north-west.[[cite:f26a-cmhq-goch]]",
        "## The 71st Brigade in Goch",
        "The three divisions closed in through the days that followed, the Welsh among them. By the night of 19 February the 71st Brigade of the 53rd Division had moved up to secure the factory area in the north-western corner of Goch.[[cite:f26a-cmhq-goch]]",
        "The commander of the German garrison surrendered on the 19th, but the fighting in the streets went on. Only by the evening of 21 February, the official history records, was the battered town free of German troops.[[cite:f26a-cmhq-goch]]",
        "With Goch taken, the struggle for the bulwark east of the Reichswald, the last act of Veritable on that front, was over. The men who had fought through the mud of the forest had played their part in that final act as well.[[cite:f26a-cmhq-goch]]",
        "## On to Hamburg",
        "The Reichswald was one long stage on a road that had begun on the beaches of Normandy. The 53rd (Welsh) Division had landed there on 28 June 1944 and fought in the Odon salient that summer, and it went on fighting until the end of the war, which found it at Hamburg.[[cite:f26a-cmhq-goch]][[cite:ww-53div]]",
        "The division’s own story was written down soon afterwards by Brigadier C. N. Barclay, whose History of the 53rd (Welsh) Division in the Second World War came out in London in 1956. The notes of the Canadian official history cite it for Goch, so the Welsh Division’s own record stands among the sources for the whole battle.[[cite:f26a-cmhq-goch]]",
        "From the Stoppel-Berg to the factories of Goch, the men of the Welsh Division had cleared the forest, held it against the German counter-blow, and helped to break the last bulwark beyond it. It was hard, slow work in rain and mud, and they did it to the end.[[cite:f26a-cmhq-goch]][[cite:ww-53div]]",
    ],
    cy=[
        "## Goch, y rhagfur olaf",
        "A’r goedwig yn eu dwylo, edrychodd yr Adran Gymreig tua’r dwyrain at y nod nesaf. Act olaf Ymgyrch Veritable ar ffrynt y 30ain Corfflu oedd y frwydr am Goch, a elwir gan hanes swyddogol Canada yn rhagfur yn amddiffynfa’r Almaenwyr i’r dwyrain o’r Reichswald.[[cite:f26a-cmhq-goch]]",
        "Tref o 10,000 o bobl oedd Goch, wedi’i rhannu gan afon Niers. Ar bob ochr ond y de-ddwyrain fe’i gwarchodid gan ddwy ffos wrth-danc, un fewnol ac un allanol, tua 1,000 llath oddi wrth ei gilydd, fel bod rhaid i unrhyw ymosodwr groesi un ffos fawr ac yna un arall.[[cite:f26a-cmhq-goch]]",
        "Yng nghynllun y Cadfridog Horrocks i’w gorfflu, roedd yr 53ain Adran i aros ar y tir uchel i’r gorllewin o’r rheilffordd, yn barod i anfon un frigâd neu fwy i mewn ar fyr rybudd lle bynnag y byddai’r angen. Erbyn 17 Chwefror roedd yr Adran Gymreig (53ain) ac Adran Wessex (43ain) yn cau am y dref o’r gogledd a’r gogledd-ddwyrain, ac Adran yr Ucheldir (51ain) o’r gogledd-orllewin.[[cite:f26a-cmhq-goch]]",
        "## Yr 71ain Frigâd yn Goch",
        "Caeodd y tair adran i mewn drwy’r dyddiau a ddilynodd, a’r Cymry yn eu plith. Erbyn nos 19 Chwefror roedd 71ain Frigâd yr 53ain Adran wedi symud i fyny i sicrhau ardal y ffatrïoedd yng nghornel ogledd-orllewinol Goch.[[cite:f26a-cmhq-goch]]",
        "Ildiodd pennaeth y garsiwn Almaenig ar y 19eg, ond aeth yr ymladd yn y strydoedd yn ei flaen. Dim ond erbyn noswaith 21 Chwefror, medd yr hanes swyddogol, roedd y dref friwedig yn rhydd o filwyr yr Almaen.[[cite:f26a-cmhq-goch]]",
        "Gyda chipio Goch, roedd y frwydr am y rhagfur i’r dwyrain o’r Reichswald, act olaf Veritable ar y ffrynt hwnnw, ar ben. Roedd y dynion a ymladdodd drwy laid y goedwig wedi chwarae eu rhan yn yr act olaf honno hefyd.[[cite:f26a-cmhq-goch]]",
        "## Ymlaen i Hamburg",
        "Un cymal hir oedd y Reichswald ar ffordd a ddechreuodd ar draethau Normandi. Glaniodd yr Adran Gymreig (53ain) yno ar 28 Mehefin 1944 ac ymladd ym mhenrhyn yr Odon yr haf hwnnw, ac aeth yn ei blaen i ymladd hyd ddiwedd y rhyfel, a’i cafodd yn Hamburg.[[cite:f26a-cmhq-goch]][[cite:ww-53div]]",
        "Ysgrifennwyd hanes yr adran ei hun yn fuan wedyn gan y Brigadydd C. N. Barclay, y daeth ei History of the 53rd (Welsh) Division in the Second World War allan yn Llundain yn 1956. Mae nodiadau hanes swyddogol Canada yn ei ddyfynnu am Goch, felly saif cofnod yr Adran Gymreig ei hun ymhlith ffynonellau’r frwydr gyfan.[[cite:f26a-cmhq-goch]]",
        "O’r Stoppel-Berg i ffatrïoedd Goch, roedd gwŷr yr Adran Gymreig wedi clirio’r goedwig, ei dal yn erbyn gwrthymosod yr Almaenwyr, a helpu i dorri’r rhagfur olaf y tu hwnt iddi. Gwaith caled ac araf ydoedd mewn glaw a llaid, a gwnaethant ef hyd y diwedd.[[cite:f26a-cmhq-goch]][[cite:ww-53div]]",
    ],
)

ADD["battle:deganwy1245"] = dict(
    en=[
        "## Dafydd Appeals to the Pope",
        "Before the king’s castle on the two hills fell, its story ran on for many years, and it began with a weapon Dafydd had tried besides the sword. In a bold stroke of policy that, in J. E. Lloyd’s words, shows a mind of some originality, he appealed to Pope Innocent IV against the king.[[cite:f26a-lloyd2-pope]]",
        "The abbots of Cymer and Aberconwy, acting as the pope’s commissioners, summoned Henry to the border church of Caerwys, to answer the charge that in 1241 he had cast aside arbitration and gone to war. The king’s envoy came back from the papal court in 1245 with a new document that moved the case into English hands.[[cite:f26a-lloyd2-pope]]",
        "## The Buckler of Wales",
        "Dafydd did not live to see the end of the struggle. Lloyd’s verdict on his short reign is that in courage, prudence and leadership he showed himself no unworthy son of the great Llywelyn. The chronicler mourned him as the ‘buckler of Wales’, clipeus Wallie.[[cite:f26a-lloyd2-benfras]]",
        "The poet Dafydd Benfras sang his elegy, and in Lloyd’s translation it ends with the deed of this very war: ‘The hand that last year kept the pass of Aberconwy’.[[cite:f26a-lloyd2-benfras]]",
        "## The Peace of Woodstock",
        "In 1246 Nicholas de Meules led an army from the south across the Dyfi to Degannwy. Wise counsellors, perhaps Ednyfed Fychan among them, persuaded the young princes Owain and Llywelyn, sons of Gruffudd, to share Gwynedd between them, and on 30 April 1247 they made terms with the king at Woodstock.[[cite:f26a-lloyd2-woodstock]]",
        "They were recognised as rulers of Gwynedd above the Conwy, but they gave up the Four Cantrefs of the Middle Country, Rhos, Rhufoniog, Tegeingl and Dyffryn Clwyd, which the king held with his strong castles of Diserth and Degannwy. Lloyd called it a painful humiliation, but a necessary one if the heart of the land was to keep its independent life, and ‘the ruthless surgery was ultimately followed by a complete recovery of strength’.[[cite:f26a-lloyd2-woodstock]]",
        "## The Gates Thrown Open",
        "That recovery came under Llywelyn ap Gruffudd. In 1257 Henry III was at Degannwy again, from 26 August to 4 September, but he did not venture beyond it. After waiting in vain for help from Ireland he withdrew ‘ingloriously’ to Chester, with Llywelyn hanging on the skirts of his army. It was, Lloyd wrote, the king’s last invasion of Wales and the most unprofitable.[[cite:f26a-lloyd2-1257]]",
        "In 1263 both parties in England pressed Llywelyn for a truce to save Degannwy. It was agreed that the castle should be supplied with food, but the bargain was never kept. On 28 September the garrison, brought to the direst straits by famine, threw open their gates, and not a foot of land remained to the Lord Edward in north Wales.[[cite:f26a-lloyd2-1263]]",
        "So the castle that Henry had built in the hungry autumn of 1245, while Dafydd held the mountains, fell at last to Dafydd’s nephew. The pass of Aberconwy that the buckler of Wales had kept was kept again.[[cite:f26a-lloyd2-1263]][[cite:f26a-lloyd2-benfras]]",
    ],
    cy=[
        "## Dafydd yn apelio at y Pab",
        "Cyn i gastell y brenin ar y ddau fryn syrthio, parhaodd ei hanes am flynyddoedd lawer, a dechreuodd ag arf y rhoes Dafydd gynnig arno heblaw’r cleddyf. Mewn ergyd feiddgar o bolisi sydd, yng ngeiriau J. E. Lloyd, yn dangos meddwl gwreiddiol, apeliodd at y Pab Innocent IV yn erbyn y brenin.[[cite:f26a-lloyd2-pope]]",
        "Gwysiodd abadau Cymer ac Aberconwy, fel comisiynwyr y pab, Harri i eglwys Caerwys ar y ffin, i ateb y cyhuddiad iddo yn 1241 daflu cyflafareddu o’r neilltu a mynd i ryfel. Daeth cennad y brenin yn ôl o lys y pab yn 1245 gyda dogfen newydd a symudodd yr achos i ddwylo Seisnig.[[cite:f26a-lloyd2-pope]]",
        "## Tarian Cymru",
        "Ni fu Dafydd fyw i weld diwedd yr ymdrech. Barn Lloyd am ei deyrnasiad byr yw iddo, mewn dewrder, pwyll ac arweiniad, ddangos ei hun yn fab nid annheilwng i Lywelyn Fawr. Galarodd y croniclwr amdano fel ‘tarian Cymru’, clipeus Wallie.[[cite:f26a-lloyd2-benfras]]",
        "Canodd y bardd Dafydd Benfras ei farwnad, ac yng nghyfieithiad Saesneg Lloyd mae’n cloi â gorchest y rhyfel hwn: ‘The hand that last year kept the pass of Aberconwy’.[[cite:f26a-lloyd2-benfras]]",
        "## Cytundeb Woodstock",
        "Yn 1246 arweiniodd Nicholas de Meules fyddin o’r de dros y Ddyfi i Ddegannwy. Perswadiodd cynghorwyr doeth, Ednyfed Fychan efallai yn eu plith, y tywysogion ifanc Owain a Llywelyn, meibion Gruffudd, i rannu Gwynedd rhyngddynt, ac ar 30 Ebrill 1247 daethant i delerau â’r brenin yn Woodstock.[[cite:f26a-lloyd2-woodstock]]",
        "Fe’u cydnabuwyd yn llywodraethwyr Gwynedd uwch Conwy, ond ildiasant Bedwar Cantref y Berfeddwlad, Rhos, Rhufoniog, Tegeingl a Dyffryn Clwyd, a ddaliai’r brenin gyda’i gestyll cryf yn Niserth a Degannwy. Galwodd Lloyd hyn yn gywilydd poenus, ond yn un angenrheidiol os oedd calon y wlad i gadw ei bywyd annibynnol, ac meddai i’r llawdriniaeth lem gael ei dilyn yn y pen draw gan adferiad llwyr o nerth.[[cite:f26a-lloyd2-woodstock]]",
        "## Agor y pyrth",
        "Daeth yr adferiad hwnnw dan Lywelyn ap Gruffudd. Yn 1257 roedd Harri III yn Negannwy eto, o 26 Awst hyd 4 Medi, ond ni fentrodd y tu hwnt iddi. Wedi aros yn ofer am gymorth o Iwerddon ciliodd yn ddi-glod i Gaer, gyda Llywelyn yn hongian wrth gwt ei fyddin. Dyna, ysgrifennodd Lloyd, ymgyrch olaf y brenin i Gymru a’r fwyaf di-fudd.[[cite:f26a-lloyd2-1257]]",
        "Yn 1263 pwysodd y ddwy blaid yn Lloegr ar Lywelyn am gadoediad i achub Degannwy. Cytunwyd y dylid rhoi bwyd i’r castell, ond ni chadwyd y fargen. Ar 28 Medi agorodd y garsiwn, a newyn wedi’u dwyn i’r cyfyngder eithaf, eu pyrth, ac nid oedd troedfedd o dir yn aros i’r Arglwydd Edward yng ngogledd Cymru.[[cite:f26a-lloyd2-1263]]",
        "Felly syrthiodd y castell a gododd Harri yn hydref newynog 1245, tra daliai Dafydd y mynyddoedd, o’r diwedd i nai Dafydd. Cadwyd eto fwlch Aberconwy a gadwasai tarian Cymru.[[cite:f26a-lloyd2-1263]][[cite:f26a-lloyd2-benfras]]",
    ],
)

ADD["battle:strathcarron"] = dict(
    en=[
        "## Brude, King of the Picts",
        "That one memory reached beyond the Britons themselves, for Owain’s family ran into the royal houses of their neighbours. His father Beli son of Neithon, king of Strathclyde, is almost certainly the Bile who was father of Brude, king of the Picts from AD 672 to 693, and a verse in the Irish Life of Adomnán makes Brude’s father a king of Ail Cluaithe, Dumbarton.[[cite:f26a-wcd-brude]]",
        "Among the Picts the kingship normally passed through the sister’s son, and Brude’s mother was probably a sister of Talargan, king of the Picts from AD 653 to 657. So when Brude defeated Ecgfrith of Northumbria at Dunnichen in AD 685, he was fighting, in the old words, for ‘the heritage of his grandfather’. Owain was his half-brother, by a different mother.[[cite:f26a-wcd-brude]]",
        "## Neithon and Dyfnwal Hen",
        "The grandfather from whom Owain was named in the Gododdin stanza was Neithon son of Gwyddno, of the line of the kings of Strathclyde. The historian Molly Miller suggested that he was the same man as the Pictish king Nechtan II, who reigned about AD 594 to 614.[[cite:f26a-wcd-neithon]]",
        "The line went back through Gwyddno to Dyfnwal Hen son of Cynwyd, whose sons in the Harleian genealogies were Gwyddno, Clynog and Cynfelyn. Later Welsh writers almost always made Dyfnwal Hen a son of Ednyfed son of Macsen Wledig, tying the kings of the Clyde to the emperor remembered in Wales.[[cite:f26a-wcd-neithon]]",
        "## Gwriad, King of Alclud",
        "After Owain, the kingdom seems to have passed to a king named Gwriad. The Annals of Ulster record his death in AD 658 as ‘Mors Gureit regis Alochluaithe’, the death of Gwriad, king of Alclud. He does not appear in the Harleian pedigree and seems not to have been of the royal line.[[cite:f26a-wcd-gwriad]]",
        "Even so, Wales still remembered him. In the twelfth century the poet Cynddelw, in his elegy on Cadwallon ap Madog, remembered Gwriad as ‘Priodawr clodvawr Clud ac Aeron’, the renowned ruler of Clud and Aeron.[[cite:f26a-wcd-gwriad]]",
        "## Dyfnwal Who Went to Rome",
        "The kingdom that Owain had defended lived on for centuries. Dyfnwal son of Owain, Domnall mac Eogain, followed his father as king of Strathclyde about AD 962. He is probably the Dufnal named among the lesser kings who are said to have rowed King Edgar on the Dee in AD 973.[[cite:f26a-wcd-dyfnwal]]",
        "The Annals of Ulster record that Domnall son of Eogan, king of the Britons, died on pilgrimage, and the Welsh chronicle Brut y Tywysogion says simply that Dwnwallon, king of Strathclyde, went to Rome.[[cite:f26a-wcd-dyfnwal]]",
        "That a Welsh chronicle kept the pilgrimage of a king of the Clyde shows the same bond as the Gododdin stanza on Strathcarron. From Owain’s victory to Dyfnwal’s last journey, the Cymry of Wales went on writing down the deeds of the Britons of the North as the story of their own people.[[cite:f26a-wcd-dyfnwal]][[cite:f26a-wcd-gwriad]]",
    ],
    cy=[
        "## Brude, brenin y Pictiaid",
        "Cyrhaeddai’r un cof hwnnw y tu hwnt i’r Brythoniaid eu hunain, oherwydd rhedai teulu Owain i dai brenhinol eu cymdogion. Mae ei dad Beli ap Neithon, brenin Ystrad Clud, bron yn sicr yr un â’r Bile a oedd yn dad i Brude, brenin y Pictiaid o 672 hyd 693 OC, ac mae pennill ym Muchedd Wyddeleg Adomnán yn gwneud tad Brude yn frenin Ail Cluaithe, Dumbarton.[[cite:f26a-wcd-brude]]",
        "Ymhlith y Pictiaid âi’r frenhiniaeth fel arfer drwy fab y chwaer, ac mae’n debyg mai chwaer i Talargan, brenin y Pictiaid o 653 hyd 657 OC, oedd mam Brude. Felly pan drechodd Brude Ecgfrith o Northumbria yn Dunnichen yn 685 OC, roedd yn ymladd, yn yr hen eiriau, dros ‘etifeddiaeth ei daid’. Hanner brawd iddo oedd Owain, o fam wahanol.[[cite:f26a-wcd-brude]]",
        "## Neithon a Dyfnwal Hen",
        "Y taid y’i henwir Owain ar ei ôl ym mhennill y Gododdin oedd Neithon ap Gwyddno, o linach brenhinoedd Ystrad Clud. Awgrymodd yr hanesydd Molly Miller mai’r un dyn ydoedd â’r brenin Pictaidd Nechtan II, a deyrnasodd tua 594 hyd 614 OC.[[cite:f26a-wcd-neithon]]",
        "Âi’r llinach yn ôl drwy Wyddno at Ddyfnwal Hen ap Cynwyd, a’i feibion yn achau Harley oedd Gwyddno, Clynog a Chynfelyn. Gwnâi awduron diweddarach yng Nghymru Ddyfnwal Hen bron bob amser yn fab i Ednyfed ap Macsen Wledig, gan glymu brenhinoedd Clud wrth yr ymerawdwr a gofiwyd yng Nghymru.[[cite:f26a-wcd-neithon]]",
        "## Gwriad, brenin Alclud",
        "Wedi Owain, ymddengys i’r deyrnas fynd i frenin o’r enw Gwriad. Cofnoda Annals of Ulster ei farw yn 658 OC fel ‘Mors Gureit regis Alochluaithe’, marw Gwriad, brenin Alclud. Nid yw yn ach Harley ac ymddengys nad oedd o’r llinach frenhinol.[[cite:f26a-wcd-gwriad]]",
        "Er hynny, nid anghofiodd Cymru ef. Yn y ddeuddegfed ganrif cofiodd y bardd Cynddelw, yn ei farwnad i Gadwallon ap Madog, Wriad fel ‘Priodawr clodvawr Clud ac Aeron’, rheolwr clodfawr Clud ac Aeron.[[cite:f26a-wcd-gwriad]]",
        "## Dyfnwal a aeth i Rufain",
        "Parhaodd y deyrnas a amddiffynnodd Owain am ganrifoedd. Olynodd Dyfnwal ab Owain, Domnall mac Eogain, ei dad yn frenin Ystrad Clud tua 962 OC. Mae’n debyg mai ef yw’r Dufnal a enwir ymhlith y mân frenhinoedd y dywedir iddynt rwyfo’r Brenin Edgar ar afon Dyfrdwy yn 973 OC.[[cite:f26a-wcd-dyfnwal]]",
        "Cofnoda Annals of Ulster i Domnall fab Eogan, brenin y Brythoniaid, farw ar bererindod, a dywed y cronicl Cymraeg Brut y Tywysogion yn syml i Ddwnwallon, brenin Ystrad Clud, fynd i Rufain.[[cite:f26a-wcd-dyfnwal]]",
        "Mae’r ffaith i gronicl Cymraeg gadw pererindod brenin o Glud yn dangos yr un cwlwm â phennill y Gododdin am Strathcarron. O fuddugoliaeth Owain hyd daith olaf Dyfnwal, daliodd Cymry Cymru i gofnodi gorchestion Brythoniaid y Gogledd fel hanes eu pobl eu hunain.[[cite:f26a-wcd-dyfnwal]][[cite:f26a-wcd-gwriad]]",
    ],
)

ADD["event:Llywelyn marries Eleanor"] = dict(
    en=[
        "## The Road to Worcester",
        "Gwenllian’s long life began in the peace that her parents’ wedding had sealed, and that peace had been built step by step. Straight after the treaty of 1277, J. E. Lloyd writes, Edward remitted the war indemnity of 50,000 marks laid on Llywelyn, and the yearly render of 1,000 marks for Môn.[[cite:f26a-lloyd2-1278]]",
        "On 4 January 1278 the king was already asking what dower Llywelyn meant to give Eleanor, the lands that would be hers for life. The summer of 1278 passed quietly, and a meeting with the prince near Rhuddlan in September, when the king was at Rhuddlan from the 8th to the 12th, showed Edward that he had nothing to fear.[[cite:f26a-lloyd2-1278]]",
        "On 13 October the marriage took place in Worcester Cathedral before the king, the queen and a brilliant gathering of magnates. Edward bore the cost of the festivities, and he had the bride’s luggage carried as far as Oswestry, on the road into Wales.[[cite:f26a-lloyd2-1278]]",
        "## The Breach of 1282",
        "For a few years after the wedding the prince and his wife lived in peace. The final breach, Lloyd says, came suddenly: Edward was at Devizes when the news of the rising of March 1282 took him by surprise.[[cite:f26a-lloyd2-1282]]",
        "The cause was the oppressive rule of the royal officials in the lands that had been taken from Llywelyn. In Lloyd’s judgement the prince was drawn into the field less by his own wrongs than by the wrongs done to his former subjects.[[cite:f26a-lloyd2-1282]]",
        "Dafydd, the prince’s brother, took Hawarden on the eve of Palm Sunday, and the chieftains of the south attacked Aberystwyth, Llandovery and Carreg Cennen. In June, in the midst of the war, Eleanor died in childbirth, and she was buried at Llan-faes.[[cite:f26a-lloyd2-1282]]",
        "## Not in Vain",
        "Llywelyn himself was killed in that same war, and the poet Gruffudd ab yr Ynad Coch sang the great lament for him. The peace that the wedding at Worcester had crowned did not outlast the year 1282.[[cite:f26a-lloyd2-1282]]",
        "Yet Lloyd ended his history with a different verdict. ‘It was for a far distant generation’, he wrote, ‘to see that the last Prince had not lived in vain, but by his life-work had helped to build solidly the enduring fabric of Welsh nationality.’[[cite:f26a-lloyd2-1282]]",
        "The wedding at Worcester belongs to that life’s work. It was won after years of patient effort, and the Lady of Wales who came to him from her long captivity at Windsor shared his last years and gave him his only lawful child.[[cite:f26a-lloyd2-1278]][[cite:f26a-lloyd2-1282]]",
    ],
    cy=[
        "## Y ffordd i Gaerwrangon",
        "Dechreuodd oes hir Gwenllian yn yr heddwch a seliwyd gan briodas ei rhieni, a chodwyd yr heddwch hwnnw gam wrth gam. Yn syth wedi cytundeb 1277, ysgrifenna J. E. Lloyd, maddeuodd Edward yr iawndal rhyfel o 50,000 marc a osodwyd ar Lywelyn, a’r tâl blynyddol o 1,000 marc am Fôn.[[cite:f26a-lloyd2-1278]]",
        "Ar 4 Ionawr 1278 roedd y brenin eisoes yn holi pa waddol y bwriadai Llywelyn ei roi i Elinor, y tiroedd a fyddai’n eiddo iddi am oes. Aeth haf 1278 heibio’n dawel, a dangosodd cyfarfod â’r tywysog ger Rhuddlan ym mis Medi, pan oedd y brenin yn Rhuddlan o’r 8fed hyd y 12fed, nad oedd gan Edward ddim i’w ofni.[[cite:f26a-lloyd2-1278]]",
        "Ar 13 Hydref bu’r briodas yn Eglwys Gadeiriol Caerwrangon gerbron y brenin, y frenhines a chynulliad disglair o fawrion. Talodd Edward am y dathlu, a pheri cario paciau’r briodferch hyd Groesoswallt, ar y ffordd i Gymru.[[cite:f26a-lloyd2-1278]]",
        "## Rhwyg 1282",
        "Am rai blynyddoedd wedi’r briodas bu’r tywysog a’i wraig fyw mewn heddwch. Daeth y rhwyg terfynol, medd Lloyd, yn sydyn: roedd Edward yn Devizes pan synnwyd ef gan newydd codiad Mawrth 1282.[[cite:f26a-lloyd2-1282]]",
        "Yr achos oedd gormes swyddogion y brenin yn y tiroedd a gymerwyd oddi ar Lywelyn. Ym marn Lloyd tynnwyd y tywysog i’r maes yn llai gan ei gamweddau ei hun na chan y camweddau a wnaed i’w hen ddeiliaid.[[cite:f26a-lloyd2-1282]]",
        "Cipiodd Dafydd, brawd y tywysog, Benarlâg ar noswyl Sul y Blodau, ac ymosododd penaethiaid y de ar Aberystwyth, Llanymddyfri a Charreg Cennen. Ym mis Mehefin, ynghanol y rhyfel, bu Elinor farw wrth eni plentyn, a’i chladdu yn Llan-faes.[[cite:f26a-lloyd2-1282]]",
        "## Nid yn ofer",
        "Lladdwyd Llywelyn ei hun yn yr un rhyfel, a chanodd y bardd Gruffudd ab yr Ynad Coch y farwnad fawr iddo. Ni pharhaodd yr heddwch a goronwyd gan y briodas yng Nghaerwrangon y tu hwnt i 1282.[[cite:f26a-lloyd2-1282]]",
        "Eto gorffennodd Lloyd ei hanes â barn wahanol. Cenhedlaeth bell, ysgrifennodd, a welai nad yn ofer y bu’r Tywysog olaf fyw, ond iddo drwy waith ei oes helpu i godi’n gadarn adeiladwaith parhaol cenedligrwydd Cymru.[[cite:f26a-lloyd2-1282]]",
        "Mae’r briodas yng Nghaerwrangon yn rhan o waith yr oes honno. Fe’i henillwyd wedi blynyddoedd o ymdrech amyneddgar, a rhannodd Arglwyddes Cymru, a ddaeth ato o’i chaethiwed hir yn Windsor, ei flynyddoedd olaf a rhoi iddo ei unig blentyn cyfreithlon.[[cite:f26a-lloyd2-1278]][[cite:f26a-lloyd2-1282]]",
    ],
)

ADD["event:Mail order is born"] = dict(
    en=[
        "## An Old Market Town",
        "The Royal Welsh Warehouse stands in a town far older than the business it housed. Newtown was founded with a motte and bailey to take the place of the settlement around Llywelyn ap Gruffudd’s castle of Dolforwyn, after that castle was destroyed in 1277.[[cite:g02-coflein-newtown]]",
        "Edward I’s charter of 1279 allowed the town a weekly market every Tuesday, and that market goes on to this day. Long before, the Cistercian monks had pioneered the wool industry of Wales, and by the nineteenth century Newtown had become a key place in it.[[cite:g02-coflein-newtown]][[cite:g02-bbc-legacies-wool]]",
        "## The Flannel Town",
        "When Samuel Lewis described Newtown in 1849, it was a newly made borough and market town of about 7,000 people (from the census of 1841), with its suburb in Llanllwchaiarn, and it had risen into importance through its flannel.[[cite:f26a-lewis-newtown]]",
        "The making of flannel had been brought in only about sixty years before, at first no more than ten pieces a week. But the fineness of the Welsh wool, the softness of the Severn water and the skill of the masters in finishing the cloth made Newtown flannel, Lewis wrote, of unrivalled excellence, and it gave work to some thousands of people in the town and round about.[[cite:f26a-lewis-newtown]]",
        "Flannel was sold every other Thursday in the Public Rooms, opened in 1832 to bring the market from Welshpool, and it came in from Radnorshire, Meirionnydd, Shropshire, Ceredigion, Flintshire and Denbighshire. The western branch of the Montgomeryshire canal, eight miles from Garthmill, had opened on 1 March 1819, and the Long Bridge of three arches over the Severn was finished in 1827.[[cite:f26a-lewis-newtown]]",
        "The town was a great centre of handloom weaving, its people more than quadrupled in number, and a Flannel Exchange was built. Newtown was a place of new ideas as well as new cloth: the first Chartist meeting in Wales was held there in 1838.[[cite:g02-coflein-newtown]]",
        "## Three Vans to Euston",
        "This was the trade that Pryce Jones carried out into the world. His orders went out first by stage coach and later by train, a convenient way to shop for people who lived in isolated places and could not easily travel to a town.[[cite:g41-bbc-legacies-ppj]]",
        "The London and North Western Railway gave him three parcel vans for daily deliveries on the line from Newtown to Euston, so that he could promise next-day delivery to most of England.[[cite:g41-bbc-legacies-ppj]]",
        "In time his customers numbered more than 300,000. Coflein, the record of the Royal Commission, calls Pryce Jones the first mail-order firm in the world. It grew from a market town that took the place of Llywelyn’s Dolforwyn, from the soft water of the Severn and the skill of its weavers, and it carried the name of Newtown wherever the post could reach.[[cite:dwb-pryce]][[cite:g02-coflein-newtown]]",
    ],
    cy=[
        "## Hen dref farchnad",
        "Saif y Warws Frenhinol Gymreig mewn tref sy’n llawer hŷn na’r busnes a gartrefai. Sefydlwyd y Drenewydd gyda mwnt a beili yn lle’r anheddiad o gwmpas castell Llywelyn ap Gruffudd yn Nolforwyn, wedi i’r castell hwnnw gael ei ddinistrio yn 1277.[[cite:g02-coflein-newtown]]",
        "Caniataodd siarter Edward I yn 1279 farchnad wythnosol i’r dref bob dydd Mawrth, ac mae’r farchnad honno’n parhau hyd heddiw. Ymhell cyn hynny roedd y mynachod Sistersaidd wedi arloesi diwydiant gwlân Cymru, ac erbyn y bedwaredd ganrif ar bymtheg roedd y Drenewydd yn lle pwysig ynddo.[[cite:g02-coflein-newtown]][[cite:g02-bbc-legacies-wool]]",
        "## Tref y wlanen",
        "Pan ddisgrifiodd Samuel Lewis y Drenewydd yn 1849, roedd yn fwrdeistref newydd ac yn dref farchnad o tua 7,000 o bobl (yn ôl cyfrifiad 1841), gyda’i maestref yn Llanllwchaiarn, ac roedd wedi codi’n bwysig drwy ei gwlanen.[[cite:f26a-lewis-newtown]]",
        "Dim ond tua thrigain mlynedd ynghynt y dygwyd gwneud gwlanen i mewn, heb fod yn fwy na deg darn yr wythnos ar y dechrau. Ond gwnaeth manylder gwlân Cymru, meddalwch dŵr Hafren a medr y meistri wrth orffen y brethyn wlanen y Drenewydd, ysgrifennodd Lewis, yn ddigymar, a rhoddai waith i rai miloedd o bobl yn y dref a’r cylch.[[cite:f26a-lewis-newtown]]",
        "Gwerthid y wlanen bob yn ail ddydd Iau yn yr Ystafelloedd Cyhoeddus, a agorwyd yn 1832 i ddod â’r farchnad o’r Trallwng, a deuid â hi o Faesyfed, Meirionnydd, Swydd Amwythig, Ceredigion, Sir y Fflint a Sir Ddinbych. Agorwyd cangen orllewinol camlas Maldwyn, wyth milltir o Garthmyl, ar 1 Mawrth 1819, a gorffennwyd y Bont Hir o dri bwa dros Hafren yn 1827.[[cite:f26a-lewis-newtown]]",
        "Roedd y dref yn ganolfan fawr gwehyddu â llaw, cynyddodd ei phobl fwy na phedair gwaith, a chodwyd Cyfnewidfa Wlanen. Lle syniadau newydd yn ogystal â brethyn newydd oedd y Drenewydd: yno y cynhaliwyd y cyfarfod Siartaidd cyntaf yng Nghymru, yn 1838.[[cite:g02-coflein-newtown]]",
        "## Tair fan i Euston",
        "Dyma’r fasnach a gariodd Pryce Jones allan i’r byd. Âi ei archebion allan ar y goets fawr i ddechrau ac yn ddiweddarach ar y trên, ffordd gyfleus i siopa i bobl a oedd yn byw mewn mannau anghysbell ac na allent deithio’n hawdd i dref.[[cite:g41-bbc-legacies-ppj]]",
        "Rhoddodd Rheilffordd y London and North Western dair fan parseli iddo ar gyfer danfon bob dydd ar y lein o’r Drenewydd i Euston, fel y gallai addo danfon drannoeth i’r rhan fwyaf o Loegr.[[cite:g41-bbc-legacies-ppj]]",
        "Ymhen amser roedd ei gwsmeriaid yn fwy na 300,000. Geilw Coflein, cofnod y Comisiwn Brenhinol, Pryce Jones yn gwmni archebu drwy’r post cyntaf y byd. Tyfodd o dref farchnad a ddaeth yn lle Dolforwyn Llywelyn, o ddŵr meddal Hafren a medr ei gwehyddion, a chariodd enw’r Drenewydd lle bynnag y gallai’r post gyrraedd.[[cite:dwb-pryce]][[cite:g02-coflein-newtown]]",
    ],
)

ADD["place:cwmhir"] = dict(
    en=[
        "## Far From the Concourse of Men",
        "The quiet valley that the model shows was chosen for its quiet. An early rule of the Cistercians said that their houses should not be built near cities, castles or villages, but far from the concourse of men, and J. E. Lloyd thought no description could be truer of Cwm Hir, ‘hidden in a mountain glen in Maelienydd’.[[cite:f26a-lloyd2-cistercian]]",
        "These white monks, Lloyd wrote, were no allies of the Norman conqueror. They sought the solitudes of Wales to save their souls, and the Cymry came to love them. The death of an abbot named Meurig in 1184 shows that at Cwm Hir, as elsewhere, the Welsh element was in the ascendant.[[cite:f26a-lloyd2-cistercian]]",
        "## The Grange at Gwern y Gof",
        "Part of the abbey’s first endowment lay over the hills in the lordship of Kerry: lands at Gwern y Gof, Caeliber, Gwenrhiw and Bahaithlon, which together formed its grange there, the farm worked for the monks.[[cite:f26a-lloyd2-kerry]]",
        "In the Kerry campaign of 1228 the Welsh had the help of the country folk, among them the men of the grange at Gwern y Gof, and for their pains the English burned their house to the ground. But the king’s army failed, Kerry was restored to Welsh rule, and the half-built castle that the justiciar Hubert had begun, which came to be called ‘Hubert’s Folly’, was razed.[[cite:f26a-lloyd2-kerry]]",
        "## Champion of Their Order",
        "The friendship of the abbey with the princes of Gwynedd lasted to the end. Llywelyn ap Gruffudd, Lloyd wrote, was on the best of terms with the religious orders, and in 1274 the abbot of Cwm Hir joined the abbots of Whitland, Strata Florida, Strata Marcella, Aberconwy, Cymer and Valle Crucis in writing in his defence.[[cite:f26a-lloyd2-1274]]",
        "Together they assured the pope that Llywelyn was a prominent and vigorous champion of their order. And in 1282 it was at Cwm Hir that the prince was buried.[[cite:f26a-lloyd2-1274]][[cite:g05-cadw-cwmhir]]",
        "## The Ruins in 1849",
        "When Samuel Lewis wrote of Abbey Cwm Hir in 1849 it was a parish of 589 people (from the census of 1841) and some 7,000 acres, until lately the upper part of Llanbister. The abbey of St Mary had been designed for sixty brethren, but at the Dissolution there were only three monks, with a revenue of £28 17s. 4d.[[cite:f26a-lewis-cwmhir]]",
        "In the 37th year of Henry VIII the site was granted to Walter Henley and John Williams. It passed later to the Fowler family, and then to Thomas Wilson, who built a house in the Elizabethan style with stone taken from the ruins.[[cite:f26a-lewis-cwmhir]]",
        "What remained were parts of the four walls of the unfinished church, enclosing a space 238 feet long and 64 feet broad, from four to twelve feet high, with the bases and shafts of twelve clustered pillars. Lewis saw on the ground fragments of richly carved freestone with their details as perfect as when they were first carved.[[cite:f26a-lewis-cwmhir]]",
        "Those carved stones and broken walls are what is left of the great church begun early in the thirteenth century, and of the house where the last prince was laid to rest.[[cite:f26a-lewis-cwmhir]][[cite:g05-cadw-cwmhir]]",
    ],
    cy=[
        "## Ymhell o dyrfa dynion",
        "Dewiswyd y cwm tawel a ddengys y model am ei dawelwch. Dywedai rheol gynnar y Sistersiaid na ddylid codi eu tai ger dinasoedd, cestyll na phentrefi, ond ymhell o dyrfa dynion, a barnai J. E. Lloyd na allai’r disgrifiad fod yn fwy gwir am Gwm Hir, yn guddiedig mewn glyn mynyddig ym Maelienydd.[[cite:f26a-lloyd2-cistercian]]",
        "Nid cynghreiriaid y concwerwr Normanaidd oedd y mynachod gwynion hyn, ysgrifennodd Lloyd. Ceisient unigeddau Cymru i achub eu heneidiau, a daeth y Cymry i’w caru. Mae marw abad o’r enw Meurig yn 1184 yn dangos mai’r elfen Gymreig oedd ar y blaen yng Nghwm Hir, fel mewn mannau eraill.[[cite:f26a-lloyd2-cistercian]]",
        "## Y grange yng Ngwern y Gof",
        "Gorweddai rhan o waddol cyntaf yr abaty dros y bryniau yn arglwyddiaeth Ceri: tiroedd yng Ngwern y Gof, Caeliber, Gwenrhiw a Bahaithlon, a ffurfiai gyda’i gilydd ei grange yno, y fferm a weithid i’r mynachod.[[cite:f26a-lloyd2-kerry]]",
        "Yn ymgyrch Ceri yn 1228 cafodd y Cymry gymorth gwerin y wlad, yn eu plith wŷr y grange yng Ngwern y Gof, ac am eu trafferth llosgodd y Saeson eu tŷ i’r llawr. Ond methodd byddin y brenin, adferwyd Ceri i lywodraeth Gymreig, a chwalwyd y castell hanner-adeiledig a ddechreuodd yr ustus Hubert, a ddaeth i’w alw’n ‘Ffolineb Hubert’.[[cite:f26a-lloyd2-kerry]]",
        "## Pencampwr eu hurdd",
        "Parhaodd cyfeillgarwch yr abaty â thywysogion Gwynedd hyd y diwedd. Roedd Llywelyn ap Gruffudd, ysgrifennodd Lloyd, ar delerau rhagorol â’r urddau crefyddol, ac yn 1274 ymunodd abad Cwm Hir ag abadau Hendy-gwyn, Ystrad Fflur, Ystrad Marchell, Aberconwy, Cymer a Glyn-y-groes i ysgrifennu i’w amddiffyn.[[cite:f26a-lloyd2-1274]]",
        "Gyda’i gilydd sicrhasant y pab fod Llywelyn yn bencampwr amlwg ac egnïol i’w hurdd. Ac yn 1282 yng Nghwm Hir y claddwyd y tywysog.[[cite:f26a-lloyd2-1274]][[cite:g05-cadw-cwmhir]]",
        "## Yr adfeilion yn 1849",
        "Pan ysgrifennodd Samuel Lewis am Abaty Cwm Hir yn 1849 roedd yn blwyf o 589 o bobl (yn ôl cyfrifiad 1841) a rhyw 7,000 erw, a fu tan yn ddiweddar yn rhan uchaf Llanbister. Cynlluniwyd abaty Mair i drigain o frodyr, ond adeg y Diddymu dim ond tri mynach oedd yno, gydag incwm o £28 17s. 4c.[[cite:f26a-lewis-cwmhir]]",
        "Ym mlwyddyn 37 Harri VIII rhoddwyd y safle i Walter Henley a John Williams. Aeth wedyn i deulu Fowler, ac yna i Thomas Wilson, a gododd dŷ yn null Elisabeth â cherrig a gymerwyd o’r adfeilion.[[cite:f26a-lewis-cwmhir]]",
        "Yr hyn a arhosai oedd darnau o bedair wal yr eglwys anorffenedig, yn amgáu lle 238 troedfedd o hyd a 64 troedfedd o led, rhwng pedair a deuddeg troedfedd o uchder, gyda gwaelodion a choesau deuddeg piler clwstwr. Gwelodd Lewis ar y tir ddarnau o garreg nadd wedi’u cerfio’n gyfoethog, a’u manylion mor berffaith â phan gerfiwyd hwy gyntaf.[[cite:f26a-lewis-cwmhir]]",
        "Y cerrig cerfiedig a’r muriau drylliedig hynny yw’r hyn sy’n weddill o’r eglwys fawr a ddechreuwyd yn gynnar yn y drydedd ganrif ar ddeg, ac o’r tŷ lle rhoddwyd y tywysog olaf i orffwys.[[cite:f26a-lewis-cwmhir]][[cite:g05-cadw-cwmhir]]",
    ],
)

ADD["town:town-caernarfon"] = dict(
    en=[
        "## The Princes’ Court",
        "Lloyd George’s town had been a seat of Welsh rulers long before it sent him to Parliament. Gerald of Wales mentions the place in 1188, and a charter of Llywelyn ab Iorwerth to the priory of Penmon is dated from Caernarfon in 1221.[[cite:f26a-lewis-carnarvon]]",
        "Llywelyn ap Gruffudd kept a court here too. To the abbey of Aberconwy he gave the royal chapel of Llanbeblig, which was attached to his court at Caernarfon, as he gave it the chapel of Llanbadrig by his court at Cemais.[[cite:f26a-lloyd2-1274]]",
        "## Stone From Segontium",
        "When Edward I’s great castle was built, its builders took stone from the walls of the old Roman fort of Segontium. They brought limestone from Môn and gritstone from near the Faenol, both carried along the Menai.[[cite:f26a-lewis-carnarvon]]",
        "The work went on for many years. The Eagle Tower was roofed in November 1316 and floored in February 1317, and its stone eagle was put in place that March. The royal figure over the gateway was fixed in April 1320. These dates were brought to light by the Reverend C. H. Hartshorne at the meeting of the Cambrian Archaeological Association held at Caernarfon in 1848.[[cite:f26a-lewis-carnarvon]]",
        "The town walls had a walk along the whole circuit, and at first there were only two gates, one facing the mountains and one facing the Menai and the ferry to Môn.[[cite:f26a-lewis-carnarvon]]",
        "## The Slate Port",
        "By 1849, when Samuel Lewis described it, Caernarfon was the county town, a sea-port, borough and market town of 8,001 people (from the census of 1841). A museum held coins and other remains found at Segontium.[[cite:f26a-lewis-carnarvon]]",
        "The port traded with Liverpool, Bristol and Dublin. It shipped out about 30,000 tons of slate a year, with copper ore, and brought in timber from the American colonies, and coal. Some twenty of its vessels sailed in the foreign trade and about 1,100 in the coasting trade, of 51,226 tons, with 3,500 men.[[cite:f26a-lewis-carnarvon]]",
        "Seven miles off, at Llanddwyn Point, a breakwater with two beacons guarded the way in, and the harbour offices stood on the slate quay.[[cite:f26a-lewis-carnarvon]] Under the wall running from the Eagle Tower along the shore of the Menai was a broad terrace, a pleasant promenade with a view across to Môn at high water. The chief market was held on Saturday, but there were others almost every day, well supplied with meat, fish and vegetables.[[cite:f26a-lewis-carnarvon]]",
        "So the town grew in layers, from the Roman fort, through the courts of the princes and the castle built of Segontium’s own stone, to the quays where the slate of the quarrymen of Arfon went out across the sea.[[cite:f26a-lewis-carnarvon]][[cite:f26a-lloyd2-1274]]",
    ],
    cy=[
        "## Llys y tywysogion",
        "Roedd tref Lloyd George yn gartref i reolwyr Cymreig ymhell cyn iddi ei anfon i’r Senedd. Mae Gerallt Gymro yn sôn am y lle yn 1188, ac mae siarter Llywelyn ab Iorwerth i briordy Penmon wedi’i dyddio o Gaernarfon yn 1221.[[cite:f26a-lewis-carnarvon]]",
        "Cadwai Llywelyn ap Gruffudd lys yma hefyd. I abaty Aberconwy rhoes gapel brenhinol Llanbeblig, a berthynai i’w lys yng Nghaernarfon, fel y rhoes iddo gapel Llanbadrig ger ei lys yng Nghemais.[[cite:f26a-lloyd2-1274]]",
        "## Cerrig o Segontium",
        "Pan godwyd castell mawr Edward I, cymerodd ei adeiladwyr gerrig o furiau hen gaer Rufeinig Segontium. Daethant â chalchfaen o Fôn a grutfaen o gyffiniau’r Faenol, a’r ddau’n cael eu cario ar hyd y Fenai.[[cite:f26a-lewis-carnarvon]]",
        "Parhaodd y gwaith am flynyddoedd lawer. Toewyd Tŵr yr Eryr ym mis Tachwedd 1316 a rhoddwyd llawr iddo ym mis Chwefror 1317, a gosodwyd ei eryr carreg yn ei le y mis Mawrth hwnnw. Gosodwyd y ddelw frenhinol uwchben y porth ym mis Ebrill 1320. Daeth y dyddiadau hyn i’r golwg drwy’r Parchedig C. H. Hartshorne yng nghyfarfod Cymdeithas Hynafiaethau Cymru a gynhaliwyd yng Nghaernarfon yn 1848.[[cite:f26a-lewis-carnarvon]]",
        "Roedd rhodfa ar hyd muriau’r dref i gyd, ac ar y dechrau dau borth yn unig oedd, un yn wynebu’r mynyddoedd ac un yn wynebu’r Fenai a’r fferi i Fôn.[[cite:f26a-lewis-carnarvon]]",
        "## Y porthladd llechi",
        "Erbyn 1849, pan ddisgrifiodd Samuel Lewis hi, Caernarfon oedd tref y sir, yn borthladd, yn fwrdeistref ac yn dref farchnad o 8,001 o bobl (yn ôl cyfrifiad 1841). Cadwai amgueddfa ddarnau arian a gweddillion eraill a gafwyd yn Segontium.[[cite:f26a-lewis-carnarvon]]",
        "Masnachai’r porthladd â Lerpwl, Bryste a Dulyn. Allforiai tua 30,000 tunnell o lechi’r flwyddyn, gyda mwyn copr, a deuai â choed o drefedigaethau America, a glo. Hwyliai rhyw ugain o’i llongau yn y fasnach dramor a thua 1,100 yn y fasnach arfordirol, o 51,226 tunnell, gyda 3,500 o ddynion.[[cite:f26a-lewis-carnarvon]]",
        "Saith milltir i ffwrdd, ym Mhwynt Llanddwyn, gwarchodai morglawdd â dau oleufa’r ffordd i mewn, a safai swyddfeydd yr harbwr ar y cei llechi.[[cite:f26a-lewis-carnarvon]] O dan y mur a redai o Dŵr yr Eryr ar hyd glan y Fenai roedd teras llydan, rhodfa braf gyda golygfa draw i Fôn ar benllanw. Cynhelid y brif farchnad ar ddydd Sadwrn, ond roedd eraill bron bob dydd, yn llawn cig, pysgod a llysiau.[[cite:f26a-lewis-carnarvon]]",
        "Felly tyfodd y dref yn haenau, o’r gaer Rufeinig, drwy lysoedd y tywysogion a’r castell a godwyd o gerrig Segontium ei hun, i’r ceiau lle’r âi llechi chwarelwyr Arfon allan dros y môr.[[cite:f26a-lewis-carnarvon]][[cite:f26a-lloyd2-1274]]",
    ],
)
