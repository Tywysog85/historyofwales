"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g09: src/town_rich_south.py (33 town entries)."""
CITES = {}

_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur")


def _dwb(code, t, author, year, note_en, note_cy):
    if author:
        by = (f"{author}, Dictionary of Welsh Biography, National Library of Wales, {year}",
              f"{author}, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, {year}")
    else:
        by = ("Dictionary of Welsh Biography, National Library of Wales",
              "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
    return dict(short=_DWB, t=t, by=by, note=(note_en, note_cy),
                url="https://biography.wales/article/" + code, url_cy="https://bywgraffiadur.cymru/article/" + code)


_BBC = ("BBC News", "BBC News")
_MW = ("Museum Wales", "Amgueddfa Cymru")
_MWBY = ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru – Museum Wales")
_CADW = ("Cadw", "Cadw")
_CADWBY = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_GGAT = ("Historic landscape characterisation", "Nodweddu tirwedd hanesyddol")
_GGATBY = ("Glamorgan-Gwent Archaeological Trust for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent i Cadw")
_NATION = ("Nation.Cymru", "Nation.Cymru")


# ---------- the Rhondda and the Cynon ----------
CITES["g09-dwb-davis"] = _dwb(
    "s1-DAVI-HIR-1797", "DAVIS family, of Hirwaun, Aberdare, and Ferndale, coalowners", None, None,
    "David Davis (1797–1866), a shopkeeper of Hirwaun who turned to coal, sank pits at Aberaman and Aber-cwmboi and then "
    "turned to the Rhondda Fach, “hitherto not only unexploited, but almost trackless”. “After costly but at first "
    "unsuccessful sinkings, he finally struck a good seam at the place which is now called Ferndale”; the plant had to be "
    "hauled by horses over the ridge from Aberdare. After his death in 1866 the firm opened more pits at Ferndale, and his "
    "son Lewis Davis settled there in 1867.",
    "Siopwr o Hirwaun a drodd at y glo oedd David Davis (1797–1866). Suddodd byllau yn Aberaman ac Aber-cwmboi, ac yna "
    "troi at y Rhondda Fach, cwm heb ei gyffwrdd a bron heb lwybr ynddo. Wedi suddo’n gostus ac yn ofer ar y dechrau, "
    "trawodd o’r diwedd ar wythïen dda yn y lle a elwir heddiw yn Glynrhedynog; bu raid i geffylau dynnu’r peiriannau dros "
    "y grib o Aberdâr. Wedi ei farw yn 1866 agorodd y cwmni ragor o byllau yno, ac ymsefydlodd ei fab Lewis Davis yno yn 1867.")

CITES["g09-dwb-guto"] = _dwb(
    "s-MORG-GRI-1700", "MORGAN, GRIFFITH (‘Guto Nyth-brân’; 1700 - 1737), a fabulous cross-country runner",
    "Robert Thomas Jenkins", 1959,
    "Griffith Morgan, Guto Nyth-brân, of Llanwynno, is said to have been born in 1700 at Llwyncelyn, on the southern edge "
    "of Llanwynno parish, above Hafod near Pontypridd, but his family soon moved to the neighbouring farm of Nyth-brân. He "
    "died in 1737 after running the twelve miles from Newport to Bedwas church in fifty-three minutes, and there is a "
    "memorial on his grave at Llanwynno.",
    "Dywedir i Griffith Morgan, Guto Nyth-brân, o Lanwynno, gael ei eni yn 1700 yn Llwyncelyn, ar ymyl ddeheuol plwyf "
    "Llanwynno, uwchben yr Hafod ger Pontypridd, ond symudodd ei deulu’n fuan i fferm gyfagos Nyth-brân. Bu farw yn 1737 "
    "wedi rhedeg y deuddeng milltir o Gasnewydd i eglwys Bedwas mewn tri munud ar ddeg a deugain, ac mae cofeb ar ei fedd "
    "yn Llanwynno.")

CITES["g09-bbc-tower-2008"] = dict(
    short=_BBC, t="Coal mine closes with celebration", by=("BBC News, 25 January 2008", "BBC News, 25 Ionawr 2008"),
    note=("Miners at Wales’ last deep mine marked its closing with a march behind the colliery banner, like the parade "
          "they held when they bought the pit thirteen years before. Tower Colliery in Hirwaun was taken on by 239 of its "
          "men, each pooling £8,000 of redundancy money, after it closed in 1994; it reopened in January 1995, and now the "
          "coal had run out.",
          "Nododd glowyr pwll dwfn olaf Cymru ei gau â gorymdaith y tu ôl i faner y lofa, fel yr orymdaith a gawsant pan "
          "brynasant y pwll dair blynedd ar ddeg ynghynt. Wedi i Lofa’r Tŵr yn Hirwaun gau yn 1994 cymerwyd hi drosodd gan "
          "239 o’i gweithwyr, a phob un yn rhoi £8,000 o’i dâl diswyddo; ailagorodd ym mis Ionawr 1995, ac yn awr roedd y "
          "glo wedi darfod."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/7200432.stm", lang="en")

CITES["g09-bbc-tower-2006"] = dict(
    short=_BBC, t="Miner-owned pit is facing closure", by=("BBC News, 27 January 2006", "BBC News, 27 Ionawr 2006"),
    note=("Tower Colliery, near Hirwaun, was closed in April 1994, but 239 of its miners raised £2 million by each putting "
          "in £8,000 of their redundancy money, bought the colliery, and reopened it in January 1995. In 2006 it was the "
          "last mine left on the south Wales coalfield, with a workforce of 375, and its seams were expected to run out "
          "within two or three years.",
          "Caewyd Glofa’r Tŵr, ger Hirwaun, ym mis Ebrill 1994, ond cododd 239 o’i glowyr £2 filiwn drwy roi £8,000 yr un "
          "o’u tâl diswyddo, prynu’r lofa a’i hailagor ym mis Ionawr 1995. Yn 2006 hi oedd y pwll olaf ar faes glo’r de, "
          "gyda 375 o weithwyr, a disgwylid i’w gwythiennau ddarfod ymhen dwy neu dair blynedd."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/4653710.stm", lang="en")

CITES["g09-mw-trevithick"] = dict(
    short=_MW, t="Richard Trevithick’s steam locomotive", by=_MWBY,
    note=("On 21 February 1804 “the world’s first ever railway journey” ran nine miles from the Penydarren ironworks to "
          "the canal. Samuel Homfray had brought Trevithick to Penydarren in 1803, and the engine ran on the new tramroad "
          "to the canal wharf at Abercynon; Homfray and Richard Crawshay of Cyfarthfa are said to have wagered 500 guineas "
          "each on it. Trevithick wrote that it carried ten tons of iron in five wagons, with seventy men riding on them, "
          "at nearly five miles an hour.",
          "Ar 21 Chwefror 1804 rhedodd taith reilffordd gyntaf y byd naw milltir o waith haearn Penydarren i’r gamlas. "
          "Roedd Samuel Homfray wedi dod â Trevithick i Benydarren yn 1803, a rhedodd yr injan ar y dramffordd newydd i "
          "lanfa’r gamlas yn Abercynon; dywedir i Homfray a Richard Crawshay o Gyfarthfa fetio 500 gini yr un arni. "
          "Ysgrifennodd Trevithick iddi gludo deg tunnell o haearn mewn pum wagen, gyda saith deg o ddynion yn eistedd "
          "arnynt, ar bron i bum milltir yr awr."),
    url="https://museum.wales/blog/1012/Richard-Trevithickrsquos-steam-locomotive/", lang="en")

CITES["g09-bbc-shrine"] = dict(
    short=_BBC, t="Abercynon Catholic shrine restoration appeal", by=("BBC News, 2011", "BBC News, 2011"),
    note=("The riverbank grotto at the Roman Catholic church of St Thomas, Abercynon, was the idea of the town’s first "
          "priest, Father Carroll Baillie, and was built by miners during the coal strike of 1925, when the two local "
          "collieries stood idle; to keep the men occupied he planned a Welsh version of the shrine of Our Lady of Lourdes, "
          "and the miners hauled great blocks of stone from the riverbed.",
          "Syniad offeiriad cyntaf y dref, y Tad Carroll Baillie, oedd y groto ar lan yr afon wrth eglwys Gatholig Sant "
          "Thomas, Abercynon, a chodwyd hi gan lowyr yn ystod streic y glo yn 1925, pan oedd dwy lofa’r ardal yn segur; i "
          "gadw’r dynion yn brysur cynlluniodd fersiwn Gymreig o gysegrfa Ein Harglwyddes yn Lourdes, a llusgodd y glowyr "
          "flociau mawr o garreg o wely’r afon."),
    url="https://www.bbc.com/news/uk-wales-12750563", lang="en")

CITES["g09-bbc-abercynon-colliery"] = dict(
    short=_BBC, t="Metal theft mine memorial in Abercynon repaired", by=("BBC News, 2014", "BBC News, 2014"),
    note=("Abercynon colliery was opened by the Dowlais Iron Company in 1889 to serve its steelworks in Cardiff; nearly "
          "2,800 people worked there at its height, and it closed in February 1988. A memorial in Navigation Park marks "
          "the site.",
          "Agorwyd glofa Abercynon gan Gwmni Haearn Dowlais yn 1889 i wasanaethu ei waith dur yng Nghaerdydd; bu bron i "
          "2,800 yn gweithio yno ar ei hanterth, a chaeodd ym mis Chwefror 1988. Mae cofeb ym Mharc Navigation yn nodi’r "
          "safle."),
    url="https://www.bbc.com/news/uk-wales-south-east-wales-28452251", lang="en")

CITES["g09-coflein-tvr"] = dict(
    short=("Coflein", "Coflein"), t="Taff Vale Railway (NPRN 91550)",
    by=("B. A. Malaws, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2002",
        "B. A. Malaws, Comisiwn Brenhinol Henebion Cymru (CBHC), 2002"),
    note=("The Taff Vale Railway was begun at Pontypridd in 1837, with I. K. Brunel as chief engineer, and “was the first "
          "major locomotive railway in Wales”. It opened between Merthyr Tydfil and Cardiff in 1841, first to serve the "
          "ironworks of Merthyr and later to carry coal to the Cardiff docks.",
          "Dechreuwyd Rheilffordd Cwm Taf ym Mhontypridd yn 1837, gydag I. K. Brunel yn brif beiriannydd, a hi oedd y "
          "rheilffordd locomotif fawr gyntaf yng Nghymru. Agorodd rhwng Merthyr Tudful a Chaerdydd yn 1841, i wasanaethu "
          "gweithfeydd haearn Merthyr i ddechrau ac yn ddiweddarach i gludo glo i ddociau Caerdydd."),
    url="https://coflein.gov.uk/en/site/91550", lang="en")

CITES["g09-bbc-tunnel-2018"] = dict(
    short=_BBC, t="Councils on board to reopen Rhondda and Abernant railway tunnels", by=("BBC News, 2018", "BBC News, 2018"),
    note=("The disused Rhondda tunnel, 1.8 miles long, was built in 1890 to take coal to Swansea’s ports. It runs between "
          "Blaencwm and Blaengwynfi, closed in 1968, and its entrances were buried in 1979. Campaigners have worked to "
          "reopen it for walkers and cyclists since 2014, and the council says it would be Europe’s longest walking or "
          "cycling tunnel.",
          "Adeiladwyd twnnel segur y Rhondda, 1.8 milltir o hyd, yn 1890 i gludo glo i borthladdoedd Abertawe. Mae’n "
          "rhedeg rhwng Blaen-cwm a Blaengwynfi, caeodd yn 1968, a chladdwyd ei fynedfeydd yn 1979. Mae ymgyrchwyr wedi "
          "gweithio ers 2014 i’w ailagor i gerddwyr a beicwyr, a dywed y cyngor mai hwn fyddai twnnel cerdded neu feicio "
          "hiraf Ewrop."),
    url="https://www.bbc.co.uk/news/uk-wales-south-east-wales-44745159", lang="en")

CITES["g09-nation-tunnel-2026"] = dict(
    short=_NATION, t="First step approved to reopen Victorian railway tunnel",
    by=("Anthony Lewis, Local Democracy Reporter, Nation.Cymru, January 2026",
        "Anthony Lewis, Gohebydd Democratiaeth Leol, Nation.Cymru, Ionawr 2026"),
    note=("On Thursday 15 January Rhondda Cynon Taf council approved the Rhondda Tunnel Society’s plan to dig out the "
          "Blaencwm portal of the tunnel, the first step toward opening it to walkers and cyclists between the Rhondda and "
          "the upper Afan valley, as the longest walking and cycling tunnel in Europe. The tunnel closed to trains in 1968.",
          "Ddydd Iau 15 Ionawr cymeradwyodd cyngor Rhondda Cynon Taf gynllun Cymdeithas Twnnel y Rhondda i gloddio porth "
          "Blaen-cwm y twnnel, y cam cyntaf tuag at ei agor i gerddwyr a beicwyr rhwng y Rhondda a blaenau Cwm Afan, fel "
          "twnnel cerdded a beicio hiraf Ewrop. Caeodd y twnnel i drenau yn 1968."),
    url="https://nation.cymru/news/first-step-approved-to-reopen-victorian-railway-tunnel/", lang="en")

# ---------- Merthyr, Aberfan, Dowlais ----------
CITES["g09-pcw-industrial"] = dict(
    short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Wales: the first industrial nation in the world",
    by=("Amgueddfa Cymru – Museum Wales, People’s Collection Wales", "Amgueddfa Cymru – Museum Wales, Casgliad y Werin Cymru"),
    note=("“The world’s first successful steam locomotive ran at Merthyr Tydfil in 1804”; “the Red Flag was first hoisted "
          "during the Merthyr Riots in 1831”; and the ‘basic process’ of steel making “was pioneered in Blaenafon, South "
          "Wales in the 1870s”.",
          "Rhedodd locomotif stêm llwyddiannus cyntaf y byd ym Merthyr Tudful yn 1804; codwyd y Faner Goch am y tro cyntaf "
          "yn helyntion Merthyr yn 1831; ac arloeswyd y ‘broses fasig’ o wneud dur ym Mlaenafon yn y 1870au."),
    url="https://www.peoplescollection.wales/content/wales-first-industrial-nation-world", lang="en")

CITES["g09-mw-rhydycar"] = dict(
    short=_MW, t="Rhyd-y-car Terrace", by=_MWBY,
    note=("The terrace was built by Richard Crawshay about 1795 for the workers of his iron-ore mine, and now stands at St "
          "Fagans. “Merthyr was the largest town in Wales between 1800 and 1860”, but it had no basic facilities such as "
          "piped water and toilets.",
          "Codwyd y rhes gan Richard Crawshay tua 1795 i weithwyr ei bwll mwyn haearn, ac mae’n sefyll heddiw yn Sain "
          "Ffagan. Merthyr oedd tref fwyaf Cymru rhwng 1800 a 1860, ond nid oedd ganddi bethau sylfaenol fel dŵr tap a "
          "thoiledau."),
    url="https://museum.wales/collections/historic-buildings/29/Rhyd-y-car-Terrace/", lang="en")

CITES["g09-hansard-aberfan"] = dict(
    short=("Hansard", "Hansard"), t="Aberfan Disaster, HC Deb 26 October 1967 vol 751 cc1909-2014",
    by=("House of Commons; speech of the Secretary of State for Wales, Cledwyn Hughes",
        "Tŷ’r Cyffredin; araith Ysgrifennydd Gwladol Cymru, Cledwyn Hughes"),
    note=("Moving that the House take note of the Tribunal’s report, the Secretary of State recalled the tragedy “at "
          "Aberfan, a small mining village near Merthyr Tydfil”: hundreds of thousands of tons of colliery waste moved down "
          "the mountainside and “overwhelmed a large part of the junior school and a number of houses”; those nearby made "
          "desperate efforts at rescue and were joined by others “who poured into Aberfan from all over South Wales and "
          "beyond”.",
          "Wrth gynnig bod y Tŷ yn nodi adroddiad y Tribiwnlys, cofiodd yr Ysgrifennydd Gwladol am y drychineb yn Aberfan, "
          "pentref glofaol bychan ger Merthyr Tudful: symudodd cannoedd o filoedd o dunelli o wastraff glo i lawr y mynydd "
          "a gorchuddio rhan fawr o’r ysgol iau a nifer o dai; gwnaeth y rhai gerllaw ymdrechion taer i achub, a daeth "
          "eraill i’w helpu o bob rhan o’r De a thu hwnt."),
    url="https://api.parliament.uk/historic-hansard/commons/1967/oct/26/aberfan-disaster", lang="en")

# ---------- Senghenydd and Caerphilly ----------
CITES["g09-mw-senghenydd"] = dict(
    short=_MW, t="‘Miners’ lives at 5½p each’: the Government Enquiry into the 1913 Senghenydd mine disaster", by=_MWBY,
    note=("At ten past eight on the morning of 14 October 1913, as the 950 men of the day shift at the Universal Colliery "
          "began work, a huge explosion ripped through the workings. The men on the east side were all brought out safely, "
          "but the west side was “a raging inferno from which only a few escaped”. By 20 October the toll had reached 440, "
          "one of them a rescue worker: “the worst mining disaster in the history of the British coalfields”.",
          "Am ddeg munud wedi wyth fore 14 Hydref 1913, a 950 o ddynion shifft y dydd yn y Universal yn dechrau gweithio, "
          "rhwygodd ffrwydrad anferth drwy’r pwll. Daethpwyd â’r dynion ar yr ochr ddwyreiniol i gyd allan yn ddiogel, ond "
          "roedd yr ochr orllewinol yn uffern o dân na ddihangodd ond ychydig ohoni. Erbyn 20 Hydref roedd 440 wedi marw, "
          "un ohonynt yn achubwr: y drychineb waethaf yn hanes meysydd glo Prydain."),
    url="https://museum.wales/blog/1086/Miners-lives-at-5p-each-The-Government-Enquiry-into-the-1913-Senghenydd-mine-disaster/",
    lang="en")

CITES["g09-cadw-senghenydd"] = dict(
    short=_CADW, t="Site dedicated to thousands of lives lost officially recognised as the National Mining Disaster Memorial Garden of Wales",
    by=("Cadw, 2024", "Cadw, 2024"),
    note=("The garden of remembrance at Senghenydd was opened on the hundredth anniversary of the 1913 disaster, in which "
          "439 miners were killed. It has a bronze statue of a rescue worker coming to the aid of a survivor, a wall of "
          "remembrance for the Senghenydd disasters of 1901 and 1913, and a path of memory with a tile for each of the 152 "
          "mining disasters in Wales; in 2024 it was added to the register of historic parks and gardens as the National "
          "Mining Disaster Memorial Garden of Wales.",
          "Agorwyd yr ardd goffa yn Senghennydd ar ganmlwyddiant trychineb 1913, pan laddwyd 439 o lowyr. Mae ynddi gerflun "
          "efydd o achubwr yn dod i gymorth un a oroesodd, wal goffa i drychinebau Senghennydd yn 1901 a 1913, a llwybr "
          "cof gyda theilsen i bob un o’r 152 o drychinebau glofaol yng Nghymru; yn 2024 fe’i rhoddwyd ar gofrestr parciau "
          "a gerddi hanesyddol fel Gardd Goffa Genedlaethol Trychinebau Glofaol Cymru."),
    url="https://cadw.gov.wales/about-us/news/site-dedicated-to-thousands-lives-lost-officially-recognised-national-mining-disaster",
    lang="en")

CITES["g09-cardiffcastle-bren"] = dict(
    short=("Cardiff Castle", "Castell Caerdydd"), t="Llywelyn Bren", by=("Cardiff Castle, 2022", "Castell Caerdydd, 2022"),
    note=("Llywelyn Bren was a Welsh nobleman of the House of Senghenydd, a great-grandson of Ifor Bach and a descendant of "
          "Rhys ap Tewdwr, king of Deheubarth. Summoned before the king and in fear for his life, he fled home and began a "
          "revolt by laying siege to Caerphilly castle on 28 January 1316.",
          "Uchelwr Cymreig o Dŷ Senghennydd oedd Llywelyn Bren, gor-ŵyr i Ifor Bach ac un o ddisgynyddion Rhys ap Tewdwr, "
          "brenin Deheubarth. Wedi ei wysio gerbron y brenin, ac ofn am ei fywyd, ffodd adref a dechrau gwrthryfel drwy "
          "warchae ar gastell Caerffili ar 28 Ionawr 1316."),
    url="https://www.cardiffcastle.com/2022/12/llywelyn-bren/", lang="en")

CITES["g09-cadw-caerphilly-lb"] = dict(
    short=_CADW, t="Caerphilly Castle, listed building 13539", by=_CADWBY,
    note=("“Caerphilly is the largest medieval castle in Wales and one of the most impressive in Europe”, built between "
          "1268 and 1271 by Gilbert de Clare in answer to the advances of Llywelyn ap Gruffudd, Prince of Wales. In the "
          "rising of 1316 Llywelyn Bren attacked it, doing minor damage, mostly to the south gatehouse, but the town and "
          "mills were destroyed. The Bute family bought it in 1776; the 3rd Marquess began its restoration and the 4th "
          "carried it out in full; it passed to the state in 1950, and the lakes were flooded again by the late 1960s.",
          "Caerffili yw castell canoloesol mwyaf Cymru ac un o’r rhai mwyaf trawiadol yn Ewrop, a godwyd rhwng 1268 a 1271 "
          "gan Gilbert de Clare mewn ateb i ymgyrchoedd Llywelyn ap Gruffudd, Tywysog Cymru. Yng ngwrthryfel 1316 "
          "ymosododd Llywelyn Bren arno, gan wneud mân ddifrod, i’r porthdy deheuol yn bennaf, ond dinistriwyd y dref a’r "
          "melinau. Prynodd teulu Bute y castell yn 1776; dechreuodd y 3ydd Ardalydd ei adfer a chwblhaodd y 4ydd y gwaith; "
          "aeth i ddwylo’r wladwriaeth yn 1950, a llanwyd y llynnoedd eto erbyn diwedd y 1960au."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13539", lang="en")

CITES["g09-cadw-caerphilly-visit"] = dict(
    short=_CADW, t="Caerphilly Castle", by=_CADWBY,
    note=("Llywelyn ap Gruffudd did not build Caerphilly, but “he twice tried to knock it down before it was finished”. "
          "From 1268 Gilbert de Clare built “the biggest castle in Wales — second only to Windsor in the whole of Britain”, "
          "its walls and water defences covering 30 acres. Civil War gunpowder left the south-east tower at a precarious "
          "angle, “even wonkier than that of Pisa”.",
          "Nid Llywelyn ap Gruffudd a gododd Gaerffili, ond ceisiodd ei fwrw i lawr ddwywaith cyn ei orffen. O 1268 cododd "
          "Gilbert de Clare gastell mwyaf Cymru, yn ail yn unig i Windsor ym Mhrydain gyfan, a’i furiau a’i amddiffynfeydd "
          "dŵr yn gorchuddio 30 erw. Gadawodd powdr gwn y Rhyfel Cartref y tŵr de-ddwyreiniol ar ogwydd, yn gamach hyd yn "
          "oed na thŵr Pisa."),
    url="https://cadw.gov.wales/visit/places-to-visit/caerphilly-castle", lang="en")

# ---------- Nelson, Tredegar, Ebbw Vale, Blaenavon ----------
CITES["g09-nation-nelson"] = dict(
    short=_NATION, t="‘Just use the Welsh’ suggested as solution to Nelson village name’s ‘slave trade’ connections",
    by=("Nation.Cymru, 10 October 2021", "Nation.Cymru, 10 Hydref 2021"),
    note=("Meirion MacIntyre Huws, who looks after the old place names of Gwynedd, said that Nelson was a later name: the "
          "place on the drovers’ route was known as Ffos y Gerddinen, “‘Nelson’ was a public house built during the "
          "Trafalgar war (they say)”, and as the coal industry grew “the village grew around the pub until the whole "
          "village was recognized as ‘Nelson’”.",
          "Dywedodd Meirion MacIntyre Huws, sy’n gwarchod hen enwau lleoedd Gwynedd, mai enw diweddarach oedd Nelson: "
          "Ffos y Gerddinen oedd enw’r lle ar lwybr y porthmyn, tafarn a godwyd adeg rhyfel Trafalgar oedd y ‘Nelson’ "
          "(meddan nhw), ac wrth i’r diwydiant glo dyfu tyfodd y pentref o gwmpas y dafarn nes i’r lle i gyd gael ei "
          "adnabod fel ‘Nelson’."),
    url="https://nation.cymru/news/just-use-the-welsh-suggested-as-solution-to-nelson-village-names-slave-trade-connections/",
    lang="en")

CITES["g09-conv-tredegar"] = dict(
    short=("The Conversation", "The Conversation"), t="NHS was not solely modelled on a Welsh workmen’s medical society",
    by=("The Conversation, 2018", "The Conversation, 2018"),
    note=("The Tredegar Workmen’s Medical Aid Society was “one of the most robust, comprehensive and democratic” of the "
          "workers’ health schemes before the NHS. By the 1920s its members had the services of five doctors, one surgeon, "
          "two pharmacists, a physiotherapist, a dentist and a district nurse, and for four pence a week more it gave "
          "hospital care. When the committee sought a place in the new service, Bevan told them: “You have shown us the "
          "way and by your very efficiency you have brought about your own cessation.”",
          "Roedd Cymdeithas Cymorth Meddygol Gweithwyr Tredegar yn un o’r cynlluniau iechyd gweithwyr cadarnaf, ehangaf a "
          "mwyaf democrataidd cyn y Gwasanaeth Iechyd. Erbyn y 1920au roedd gan ei haelodau bum meddyg, llawfeddyg, dau "
          "fferyllydd, ffisiotherapydd, deintydd a nyrs ardal, ac am bedair ceiniog yr wythnos yn ychwanegol rhoddai ofal "
          "ysbyty. Pan geisiodd y pwyllgor le yn y gwasanaeth newydd, dywedodd Bevan wrthynt: “You have shown us the way "
          "and by your very efficiency you have brought about your own cessation.”"),
    url="https://theconversation.com/nhs-was-not-solely-modelled-on-a-welsh-workmens-medical-society-98024", lang="en")

CITES["g09-mw-ebbwvale"] = dict(
    short=_MW, t="200 Years of Industrial Innovation at Ebbw Vale", by=("Amgueddfa Cymru – Museum Wales, 2007", "Amgueddfa Cymru – Museum Wales, 2007"),
    note=("Industry at Ebbw Vale goes back to 1790, when the first blast furnace was built; the Harford family owned the "
          "works from 1796 to 1844, and it supplied rails for the Stockton and Darlington Railway in 1829. It put in one of "
          "the first steel plants in Britain in 1866, and by the early 1920s the company employed 34,000 men. After the "
          "works closed in 1929, Britain’s first steel strip mill was built there in 1936–38, and Europe’s first "
          "electrolytic tinplating line followed in 1947; the works closed in 2002.",
          "Mae diwydiant Glynebwy yn mynd yn ôl i 1790, pan godwyd y ffwrnais chwyth gyntaf; teulu Harford oedd biau’r "
          "gwaith o 1796 hyd 1844, a gwnaeth gledrau i Reilffordd Stockton a Darlington yn 1829. Codwyd un o weithfeydd dur "
          "cyntaf Prydain yno yn 1866, ac erbyn dechrau’r 1920au roedd y cwmni’n cyflogi 34,000 o ddynion. Wedi i’r gwaith "
          "gau yn 1929, codwyd melin stribed dur gyntaf Prydain yno yn 1936–38, a llinell dunplatio electrolytig gyntaf "
          "Ewrop yn 1947; caeodd y gwaith yn 2002."),
    url="https://museum.wales/blog/1384/200-Years-of-Industrial-Innovation-at-Ebbw-Vale/", lang="en")

CITES["g09-bbc-ebbwhospital"] = dict(
    short=_BBC, t="Hospital named after Aneurin Bevan opens in Ebbw Vale", by=("BBC News, 2010", "BBC News, 2010"),
    note=("Ysbyty Aneurin Bevan, named after the founder of the health service and the late MP for Ebbw Vale, has been "
          "built on the site of the old steelworks, as part of the long redevelopment of the former works.",
          "Codwyd Ysbyty Aneurin Bevan, a enwyd ar ôl sylfaenydd y gwasanaeth iechyd a diweddar AS Glynebwy, ar safle’r hen "
          "waith dur, yn rhan o’r gwaith hir o ailddatblygu’r safle."),
    url="https://www.bbc.co.uk/news/uk-wales-11530257", lang="en")

CITES["g09-cadw-blaenavon-whs"] = dict(
    short=_CADW, t="Blaenavon Industrial Landscape World Heritage Site", by=_CADWBY,
    note=("“The area around Blaenavon is one of the finest examples in the world of a landscape created by mining and "
          "ironmaking in the late eighteenth and early nineteenth centuries.” Its two key sites are the Blaenavon "
          "Ironworks, in production from 1789 until 1902, and Big Pit, run by Amgueddfa Cymru; the town, with its workers’ "
          "houses, church, institute and St Peter’s School, is part of the site too.",
          "Mae’r ardal o gwmpas Blaenafon yn un o’r enghreifftiau gorau yn y byd o dirwedd a grëwyd gan gloddio a gwneud "
          "haearn ar ddiwedd y ddeunawfed ganrif a dechrau’r bedwaredd ganrif ar bymtheg. Ei dau brif safle yw Gwaith Haearn "
          "Blaenafon, a fu’n cynhyrchu o 1789 hyd 1902, a’r Pwll Mawr, dan ofal Amgueddfa Cymru; mae’r dref, gyda’i thai "
          "gweithwyr, ei heglwys, ei sefydliad ac Ysgol San Pedr, yn rhan o’r safle hefyd."),
    url="https://web.archive.org/web/20160424062429/http://cadw.gov.wales/historicenvironment/protection/worldheritage/blaenavon/?lang=en",
    lang="en")

CITES["g09-dwb-gilchrist"] = _dwb(
    "s-THOM-GIL-1850", "THOMAS, SIDNEY GILCHRIST (1850 - 1885), metallurgist and inventor", "William Llewelyn Davies", 1959,
    "Toward the end of 1875 Sidney Gilchrist Thomas found a first answer to the problem of phosphorus in iron, and passed "
    "it to his cousin Percy Gilchrist, then chemist at a large ironworks at Blaenavon; the two carried out further "
    "experiments. In 1878 Thomas announced to the Iron and Steel Institute that he had dephosphorised iron in the Bessemer "
    "converter, and the method was put to use at once in Britain and abroad.",
    "Tua diwedd 1875 cafodd Sidney Gilchrist Thomas ateb cyntaf i broblem y ffosfforws mewn haearn, a’i rannu â’i gefnder "
    "Percy Gilchrist, cemegydd mewn gwaith haearn mawr ym Mlaenafon ar y pryd; gwnaeth y ddau ragor o arbrofion. Yn 1878 "
    "cyhoeddodd Thomas gerbron Sefydliad Haearn a Dur Prydain ei fod wedi tynnu’r ffosfforws o haearn yn y trawsnewidydd "
    "Bessemer, a defnyddiwyd y dull ar unwaith ym Mhrydain a thramor.")

CITES["g09-bbc-kenjones"] = dict(
    short=("BBC Sport", "BBC Sport"), t="Former Wales wing Ken Jones dies", by=("BBC Sport, 19 April 2006", "BBC Sport, 19 Ebrill 2006"),
    note=("Ken Jones began his rugby with his local side Blaenavon and with Pontypool before joining Newport. He won 44 caps "
          "for Wales and played three Tests for the Lions in 1950; he ran for Britain at the 1948 Olympics in London and won "
          "silver in the 4x100m relay; and he was Wales’ record cap holder for nearly twenty years.",
          "Dechreuodd Ken Jones chwarae rygbi gyda’i dîm lleol, Blaenafon, a chyda Phont-y-pŵl cyn ymuno â Chasnewydd. "
          "Enillodd 44 o gapiau dros Gymru a chwarae tair gêm brawf i’r Llewod yn 1950; rhedodd dros Brydain yng Ngemau "
          "Olympaidd Llundain 1948 ac ennill medal arian yn y ras gyfnewid 4x100m; a bu’n dal record capiau Cymru am bron i "
          "ugain mlynedd."),
    url="http://news.bbc.co.uk/sport2/hi/rugby_union/welsh/4922696.stm", lang="en")

# ---------- Caerleon, Chepstow, Tintern, Raglan, the Vale of Ewyas ----------
CITES["g09-mw-legion"] = dict(
    short=_MW, t="National Roman Legion Museum", by=_MWBY,
    note=("“In AD 75, the Romans built a fortress at Caerleon.” The National Roman Legion Museum there tells what made the "
          "Romans a formidable force.",
          "Yn 75 OC cododd y Rhufeiniaid gaer y lleng yng Nghaerllion. Mae Amgueddfa Lleng Rufeinig Cymru yno’n adrodd beth "
          "a wnaeth y Rhufeiniaid yn llu mor nerthol."),
    url="https://web.archive.org/web/20120703003338/http://www.museumwales.ac.uk/en/roman", lang="en")

CITES["g09-dwb-morgan-aph"] = _dwb(
    "s-MORG-APH-1210", "MORGAN ap HYWEL (fl. 1210-1248), Welsh lord of Gwynllwg or Caerleon", "Robert Thomas Jenkins", 1959,
    "A note on his family, from Lloyd’s History of Wales: Caradog ap Gruffudd was killed at Mynydd Carn in 1081; by 1140 "
    "his son Owain ap Caradog was in Gwynllŵg, and “in 1154 his son, Morgan ab Owain, was recognized by Henry II as lord "
    "of Caerleon”; this Morgan was killed by Ifor Bach in 1158 and was followed by his brother Iorwerth ab Owain.",
    "Nodyn ar ei deulu, o History of Wales Lloyd: lladdwyd Caradog ap Gruffudd ym Mynydd Carn yn 1081; erbyn 1140 roedd ei "
    "fab Owain ap Caradog yng Ngwynllŵg, ac yn 1154 cydnabu Harri II fab hwnnw, Morgan ab Owain, yn arglwydd Caerllion; "
    "lladdwyd y Morgan hwn gan Ifor Bach yn 1158 a’i ddilyn gan ei frawd Iorwerth ab Owain.")

CITES["g09-ggat-wye003"] = dict(
    short=_GGAT, t="Lower Wye Valley historic landscape: Chepstow (HLCA 003)", by=_GGATBY,
    note=("Chepstow lies at a bend in the Wye near its meeting with the Severn, and the river flows in a half circle around "
          "the town and castle. Reused Roman tile is found in the castle’s Great Tower. In 1115 the Lordship of Striguil, "
          "that is Chepstow, was granted to Gilbert de Clare; it passed to William Marshal, who added the "
          "twin-towered gatehouse, and under the Marshals the town grew wealthy as a busy port.",
          "Saif Cas-gwent ar dro yn afon Gwy ger ei chymer â Hafren, ac mae’r afon yn llifo mewn hanner cylch o gwmpas y dref "
          "a’r castell. Mae teils Rhufeinig wedi eu hailddefnyddio yn Nhŵr Mawr y castell. Yn 1115 rhoddwyd Arglwyddiaeth "
          "Striguil, sef Cas-gwent, i Gilbert de Clare; aeth i William Marshal, a ychwanegodd y porthdy dau dŵr, a "
          "than y Marshaliaid tyfodd y dref yn gyfoethog fel porthladd prysur."),
    url="https://www.ggat.org.uk/cadw/historic_landscape/wye_valley/english/wyevalley_003.htm", lang="en")

CITES["g09-cadw-chepstow"] = dict(
    short=_CADW, t="Chepstow Castle", by=_CADWBY,
    note=("“Building was started in 1067 by Earl William fitz Osbern, close friend of William the Conqueror, making it one "
          "of the first Norman strongholds in Wales”; William Marshal, Roger Bigod and Charles Somerset each left their mark "
          "on it.",
          "Dechreuwyd codi’r castell yn 1067 gan yr Iarll William fitz Osbern, cyfaill agos i Wilym Goncwerwr, gan ei wneud "
          "yn un o gadarnleoedd Normanaidd cyntaf Cymru; gadawodd William Marshal, Roger Bigod a Charles Somerset eu hôl "
          "arno."),
    url="https://cadw.gov.wales/visit/places-to-visit/chepstow-castle", lang="en")

CITES["g09-ggat-wye013"] = dict(
    short=_GGAT, t="Lower Wye Valley historic landscape: Tintern (HLCA 013)", by=_GGATBY,
    note=("The Wye Valley inspired artists including J. M. W. Turner, and most famously William Wordsworth, who first came "
          "in 1793, aged 23, and returned in the summer of 1798, when he wrote his ‘Lines Composed a Few Miles above Tintern "
          "Abbey’.",
          "Ysbrydolodd Dyffryn Gwy arlunwyr fel J. M. W. Turner, ac yn enwocaf oll y bardd William Wordsworth, a ddaeth "
          "gyntaf yn 1793, yn 23 oed, a dychwelyd yn haf 1798, pan ysgrifennodd ei ‘Lines Composed a Few Miles above Tintern "
          "Abbey’."),
    url="https://www.ggat.org.uk/cadw/historic_landscape/wye_valley/english/wyevalley_013.htm", lang="en")

CITES["g09-cadw-tintern-visit"] = dict(
    short=_CADW, t="Tintern Abbey", by=_CADWBY,
    note=("Founded in 1131 by Cistercian monks, who began in timber buildings; in 1269 they began a new abbey church, “one "
          "of the masterpieces of British Gothic architecture”, and they were so grateful to their powerful patron Roger "
          "Bigod that they still gave alms on his behalf in 1535.",
          "Sefydlwyd yn 1131 gan fynachod Sistersaidd, a ddechreuodd mewn adeiladau pren; yn 1269 dechreuasant eglwys abaty "
          "newydd, un o gampweithiau pensaernïaeth Gothig Prydain, ac roeddent mor ddiolchgar i’w noddwr grymus Roger Bigod "
          "nes eu bod yn dal i roi elusen ar ei ran yn 1535."),
    url="https://cadw.gov.wales/visit/places-to-visit/tintern-abbey", lang="en")

CITES["g09-cadw-raglan-lb"] = dict(
    short=_CADW, t="Raglan Castle, listed building 2101", by=_CADWBY,
    note=("Sir William ap Thomas fought at Agincourt in 1415, was knighted in 1426, bought the manor in 1432 and built the "
          "hexagonal Great Tower, “or ‘Yellow Tower of Gwent’”, and the south gate; his son William Herbert, who financed "
          "Edward IV’s bid for the throne, built most of the rest.",
          "Ymladdodd Syr William ap Thomas yn Agincourt yn 1415, cafodd ei urddo’n farchog yn 1426, prynodd y faenor yn 1432 "
          "a chododd y Tŵr Mawr chweochrog, ‘Tŵr Melyn Gwent’, a’r porth deheuol; ei fab William Herbert, a ariannodd "
          "ymgais Edward IV am yr orsedd, a gododd y rhan fwyaf o’r gweddill."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2101", lang="en")

CITES["g09-nt-skirrid"] = dict(
    short=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), t="The Skirrid trail in the Sugar Loaf and Usk Valley",
    by=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"),
    note=("Ysgyryd Fawr, the Skirrid, is also known as the Holy Mountain or the Sacred Hill. The church of St Michael on its "
          "summit dates back to medieval times, and in the 17th century it was used in secret for the Mass.",
          "Gelwir Ysgyryd Fawr hefyd y Mynydd Sanctaidd. Mae eglwys Sant Mihangel ar ei chopa yn dyddio o’r Oesoedd Canol, "
          "ac yn yr ail ganrif ar bymtheg defnyddid hi’n ddirgel i’r offeren."),
    url="https://web.archive.org/web/20230718233643/https://www.nationaltrust.org.uk/visit/wales/sugar-loaf-and-usk-valley/the-skirrid-trail-in-the-sugar-loaf-and-usk-valley",
    lang="en")

CITES["g09-walesonline-pub"] = dict(
    short=("WalesOnline", "WalesOnline"), t="In search of the oldest pub in Wales",
    by=("Joshua Knapman, WalesOnline, 28 June 2018", "Joshua Knapman, WalesOnline, 28 Mehefin 2018"),
    note=("Many pubs claim to be the oldest in Wales. Among the main contenders is the Skirrid Inn, near Abergavenny, which "
          "“is also said to date back around 900 years”; by popular belief it opened around 1110.",
          "Mae llawer o dafarnau’n honni mai nhw yw’r hynaf yng Nghymru. Un o’r prif ymgeiswyr yw tafarn yr Ysgyryd, ger y "
          "Fenni, y dywedir ei bod tua 900 mlwydd oed; yn ôl y gred gyffredin agorodd tua 1110."),
    url="https://www.walesonline.co.uk/whats-on/food-drink-news/search-oldest-pub-wales-14829901", lang="en")

CITES["g09-cadw-llanthony"] = dict(
    short=_CADW, t="Llanthony Priory, listed building 1939", by=_CADWBY,
    note=("Llanthony was a priory of Augustinian canons founded about 1108–1118. A church was dedicated to St John the "
          "Baptist in 1108, built by Hugh de Lacy, who had earlier built a hermitage “on the supposed site of a Chapel "
          "founded by St David himself”.",
          "Priordy o ganoniaid Awstinaidd oedd Llanddewi Nant Hodni, a sefydlwyd tua 1108–1118. Cysegrwyd eglwys i Ioan "
          "Fedyddiwr yn 1108, a godwyd gan Hugh de Lacy, a oedd cyn hynny wedi codi meudwyfa ar y man lle credid bod capel a "
          "sefydlwyd gan Ddewi Sant ei hun."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1939", lang="en")

# ---------- Monmouth and Newport ----------
CITES["g09-bbc-shirehall"] = dict(
    short=_BBC, t="Princess Anne opens revamped Monmouth Shire Hall", by=("BBC News, 2010", "BBC News, 2010"),
    note=("The Grade I listed Shire Hall in Monmouth “dates back to 1724”. Its restored courtroom is where the leaders of "
          "the Chartist movement, John Frost among them, were condemned to death for high treason in 1840, a sentence later "
          "changed to transportation for life.",
          "Mae Neuadd y Sir yn Nhrefynwy, adeilad rhestredig Gradd I, yn dyddio o 1724. Yn ei llys a adferwyd y dedfrydwyd "
          "arweinwyr y Siartwyr, John Frost yn eu plith, i farwolaeth am deyrnfradwriaeth yn 1840, dedfryd a newidiwyd yn "
          "ddiweddarach i alltudiaeth am oes."),
    url="https://www.bbc.co.uk/news/uk-wales-11416680", lang="en")

CITES["g09-trett-newport"] = dict(
    short=("Newport Past", "Newport Past"), t="A Summary of the Early History of Newport",
    by=("Bob Trett, 2010", "Bob Trett, 2010"),
    note=("The first settlement that led to modern Newport seems to have been on top of Stow Hill, “where by tradition St "
          "Gwynllyw (St Woolos) established a church in the fifth or sixth century”; Harold Godwinson is said to have "
          "ransacked the church of St Woolos in 1063. A charter of 1132 names the Novo Burgo, the new borough; Newport Castle "
          "became the centre of the lordship made from the cantref of Gwynllŵg; Hugh, second earl of Stafford, gave Newport "
          "its first charter in 1385; and in November 1469 the earl of Warwick authorised payments for the ‘making of the "
          "ship at Newport’.",
          "Mae’n ymddangos mai ar ben Stow Hill yr oedd yr anheddiad cyntaf a arweiniodd at Gasnewydd heddiw, lle, yn ôl "
          "traddodiad, y sefydlodd Sant Gwynllyw eglwys yn y bumed neu’r chweched ganrif; dywedir i Harold Godwinson "
          "ysbeilio eglwys Gwynllyw yn 1063. Mae siarter o 1132 yn enwi’r Novo Burgo, y fwrdeistref newydd; daeth Castell "
          "Casnewydd yn ganolfan i’r arglwyddiaeth a grëwyd o gantref Gwynllŵg; rhoddodd Hugh, ail iarll Stafford, ei "
          "siarter gyntaf i Gasnewydd yn 1385; ac ym mis Tachwedd 1469 awdurdododd iarll Warwick daliadau am ‘wneud y llong "
          "yng Nghasnewydd’."),
    url="https://www.newportpast.com/early/summary/index.htm", lang="en")

# ---------- second pass: the Rhondda and the Cynon ----------
_RCT = ("RCT heritage trail", "Llwybr treftadaeth RhCT")
_RCTBY = ("Rhondda Cynon Taf Libraries", "Llyfrgelloedd Rhondda Cynon Taf")

CITES["g09-ggat-rhondda020"] = dict(
    short=_GGAT, t="Rhondda historic landscape: Blaenllechau and Ferndale (HLCA 020)", by=_GGATBY,
    note=("In 1857 David Davies leased the mineral rights to 500 acres of Blaenllechau land and began sinking; in 1862 the "
          "four-foot seam was struck at 278 yards in Ferndale No. 1 shaft. The sinkers of 1857, about 40 of them, were housed "
          "in a single hostel, and the first miners and their families in wooden huts called the ‘Barracks’; the long "
          "terraces of stone houses were built by the colliery company. The colliery was closed in 1959.",
          "Yn 1857 cymerodd David Davies brydles ar yr hawliau mwynau i 500 erw o dir Blaenllechau a dechrau suddo; yn 1862 "
          "trawyd y wythïen bedair troedfedd ar 278 llath yn siafft Rhif 1 Glynrhedynog. Lletywyd y suddwyr, tua 40 ohonynt, "
          "mewn un hostel, a’r glowyr cyntaf a’u teuluoedd mewn cytiau pren a elwid y ‘Barracks’; cwmni’r lofa a gododd y "
          "terasau hir o dai cerrig. Caewyd y lofa yn 1959."),
    url="https://heneb.org.uk/archive/ggat/cadw/historic_landscape/Rhondda/English/Rhondda_020.htm", lang="en")

CITES["g09-rct-ferndale"] = dict(
    short=_RCT, t="Ferndale", by=_RCTBY,
    note=("Ferndale is an Anglicisation of the Welsh Glyn Rhedynog, first adopted in the 1860s by either David Davies of "
          "Blaengwawr, who sank the pits, or his chief cashier Delta Davies. The Four Feet seam was struck at 278 yards in "
          "1862, and that year the first load of steam coal went from Ferndale to Cardiff. The first miners lived in wooden "
          "huts, ‘The barracks’, until in the 1870s the colliery company built long terraces of stone houses. Ferndale became "
          "the main township of the Rhondda Fach, with its shops around The Strand, the Workmen’s General Hospital and Eye "
          "Infirmary of 1891, Darran Park and lake, an outdoor swimming pool and the Workmen’s Institute and Library.",
          "Ffurf Seisnigedig ar yr enw Cymraeg Glyn Rhedynog yw Ferndale, a fabwysiadwyd gyntaf yn y 1860au naill ai gan "
          "David Davies o Flaengwawr, a suddodd y pyllau, neu gan ei brif ariannydd Delta Davies. Trawyd gwythïen y Pedair "
          "Troedfedd ar 278 llath yn 1862, a’r flwyddyn honno aeth y llwyth cyntaf o lo ager o Lynrhedynog i Gaerdydd. Mewn "
          "cytiau pren, ‘The barracks’, y bu’r glowyr cyntaf yn byw nes i gwmni’r lofa godi terasau hir o dai cerrig yn y "
          "1870au. Daeth Glynrhedynog yn brif dref y Rhondda Fach, gyda’i siopau o gwmpas The Strand, Ysbyty Cyffredinol y "
          "Gweithwyr a’r Clafdy Llygaid (1891), Parc Darran a’i lyn, pwll nofio awyr agored a Sefydliad a Llyfrgell y Gweithwyr."),
    url="https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/ferndale.html", lang="en")

CITES["g09-gro-ferndale"] = dict(
    short=("Glamorgan Archives", "Archifau Morgannwg"), t="Valuation record of Ferndale Colliery (GB 0214 D413)",
    by=("Glamorgan Record Office", "Archifdy Morgannwg"),
    note=("“The first Ferndale Colliery was sunk in 1857 and was the first steam coal colliery in the Rhondda.” David Davis "
          "(1797–1866) was a pioneer of the coal industry in this part of the Rhondda.",
          "Suddwyd y lofa gyntaf yng Nglynrhedynog yn 1857, a hi oedd glofa glo ager gyntaf y Rhondda. Roedd David Davis "
          "(1797–1866) yn arloeswr y diwydiant glo yn y rhan hon o’r Rhondda."),
    url="https://discovery-cdn.nationalarchives.gov.uk/download/GB%200214%20D413_cld", lang="en")

CITES["g09-cadw-cymmer"] = dict(
    short=_CADW, t="Cymmer Independent Chapel, listed building 13129", by=_CADWBY,
    note=("Cymmer Independent Chapel was built in 1834 to replace a chapel of 1743, founded by the Rev. Henry Davies, which "
          "was the first Nonconformist chapel in the Rhondda. Its date plaque reads ‘Cymmer a Adeiladwyd ar y Flwyddyn 1743 "
          "ac a ail Adeiladwyd ar y Flwyddyn 1834’.",
          "Codwyd Capel Annibynnol y Cymer yn 1834 yn lle capel o 1743, a sefydlwyd gan y Parch. Henry Davies, sef capel "
          "Anghydffurfiol cyntaf y Rhondda. Mae ei lechen ddyddiad yn darllen ‘Cymmer a Adeiladwyd ar y Flwyddyn 1743 ac a ail "
          "Adeiladwyd ar y Flwyddyn 1834’."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13129", lang="en")

CITES["g09-rct-porth"] = dict(
    short=_RCT, t="Porth", by=_RCTBY,
    note=("Porth, ‘the gateway to the Rhondda’, takes its name from its place at the entrance to the Rhondda Fach and Rhondda "
          "Fawr, and Cymmer from the Welsh word for the spot where two rivers meet. It was one of the first districts of the "
          "Rhondda to be industrialised. In 1844 George Insole, a Cardiff coal shipper, leased 375 acres at Cymmer and opened "
          "the South Cymmer Level that December; he sank the Old Cymmer Pit in 1847, the Upper Cymmer Colliery followed in 1851 "
          "and the New Cymmer Colliery in 1855. The Rhondda Intermediate School, later Porth County School, opened on 22 "
          "September 1896.",
          "Mae’r Porth, ‘porth y Rhondda’, yn cael ei enw o’i le wrth fynedfa’r Rhondda Fach a’r Rhondda Fawr, a’r Cymer o’r "
          "gair Cymraeg am y man lle mae dwy afon yn cwrdd. Roedd yn un o ardaloedd cyntaf y Rhondda i’w diwydiannu. Yn 1844 "
          "cymerodd George Insole, llongwr glo o Gaerdydd, brydles ar 375 erw yn y Cymer ac agor Lefel De Cymer ym mis "
          "Rhagfyr; suddodd Hen Bwll y Cymer yn 1847, dilynodd Glofa Cymer Uchaf yn 1851 a Glofa Cymer Newydd yn 1855. "
          "Agorodd Ysgol Ganolraddol y Rhondda, Ysgol Sir y Porth yn ddiweddarach, ar 22 Medi 1896."),
    url="https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/porth.html", lang="en")

CITES["g09-mw-tynewydd"] = dict(
    short=_MW, t="The Tynewydd Mining Disaster", by=("Ceri Thompson, Amgueddfa Cymru – Museum Wales, 2012",
                                                    "Ceri Thompson, Amgueddfa Cymru – Museum Wales, 2012"),
    note=("On 11 April 1877 Tynewydd Colliery in Porth was flooded from the old workings of Cymmer Old Colliery, with fourteen "
          "miners underground. Five were reached through 12 yards of coal, one of them killed by the rushing air; a heading "
          "was then cut through 38 yards of coal, and on Friday 20 April, after ten days without food, five more men were "
          "reached alive. It was the first time Albert Medals were awarded for bravery on land.",
          "Ar 11 Ebrill 1877 gorlifwyd Glofa Tynewydd yn y Porth o hen weithfeydd Hen Lofa’r Cymer, a phedwar ar ddeg o "
          "lowyr dan ddaear. Cyrhaeddwyd pump drwy 12 llath o lo, ac un ohonynt wedi’i ladd gan ruthr yr aer; yna torrwyd "
          "ffordd drwy 38 llath o lo, ac ar ddydd Gwener 20 Ebrill, wedi deg diwrnod heb fwyd, cyrhaeddwyd pump arall yn fyw. "
          "Dyna’r tro cyntaf i Fedalau Albert gael eu rhoi am ddewrder ar dir."),
    url="https://museum.wales/blog/1087/The-Tynewydd-Mining-Disaster/", lang="en")

CITES["g09-rct-hirwaun"] = dict(
    short=_RCT, t="Hirwaun", by=_RCTBY,
    note=("Hirwaun Ironworks, “probably the first coke fired iron furnace in South Wales”, was founded in 1757 by John "
          "Mayberry of Brecon. Anthony Bacon of Cyfarthfa owned it until his death in 1786; William Crawshay bought it in "
          "1819, two more furnaces were built in 1824, and output rose to 9,370 tons a year by 1830. The Crawshays closed the "
          "works in 1859. St Lleurwg’s Church was consecrated in July 1858; the chapels of Nebo, Bethel and Soar had opened "
          "in the 1820s.",
          "Sefydlwyd Gwaith Haearn Hirwaun, y ffwrnais haearn golosg gyntaf yn ne Cymru yn ôl pob tebyg, yn 1757 gan John "
          "Mayberry o Aberhonddu. Anthony Bacon o Gyfarthfa oedd ei berchennog hyd ei farw yn 1786; prynodd William Crawshay "
          "ef yn 1819, codwyd dwy ffwrnais arall yn 1824, a chododd y cynnyrch i 9,370 tunnell y flwyddyn erbyn 1830. Caeodd "
          "y Crawshays y gwaith yn 1859. Cysegrwyd Eglwys Sant Lleurwg ym mis Gorffennaf 1858; roedd capeli Nebo, Bethel a "
          "Soar wedi agor yn y 1820au."),
    url="https://webapps.rctcbc.gov.uk/heritagetrail/english/cynon/hirwaun.html", lang="en")

CITES["g09-coflein-hirwaun"] = dict(
    short=("Coflein", "Coflein"), t="Hirwaun Ironworks, Hirwaun (NPRN 40381)",
    by=("B. A. Malaws, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2010",
        "B. A. Malaws, Comisiwn Brenhinol Henebion Cymru (CBHC), 2010"),
    note=("The present ironworks was commenced in 1757 by John Maybery. William Crawshay rebuilt it to a high standard after "
          "taking over in 1819, and by 1824 there were four furnaces blown by steam engine; the four furnaces survive as "
          "overgrown mounds.",
          "Dechreuwyd y gwaith haearn presennol yn 1757 gan John Maybery. Ailgododd William Crawshay ef i safon uchel wedi "
          "iddo ei gymryd yn 1819, ac erbyn 1824 roedd yno bedair ffwrnais a chwythid gan injan ager; mae’r pedair ffwrnais "
          "wedi goroesi yn dwmpathau wedi tyfu’n wyllt."),
    url="https://coflein.gov.uk/en/sites/40381", lang="en")

CITES["g09-rct-abercynon"] = dict(
    short=_RCT, t="Abercynon", by=_RCTBY,
    note=("Abercynon grew as a centre of traffic where the Glamorgan Canal, the Aberdare Canal and the Taff Vale Railway "
          "passed through. It was known as Navigation, Y Basin and Aberdare Junction, and the name Abercynon was introduced "
          "only in 1893, when a public meeting was held to find a permanent name. The collieries were sunk from 1889, and the "
          "Workmen’s Hall opened in 1905.",
          "Tyfodd Abercynon yn ganolfan trafnidiaeth lle’r âi Camlas Morgannwg, Camlas Aberdâr a Rheilffordd Dyffryn Taf "
          "drwyddi. Fe’i gelwid yn Navigation, Y Basin ac Aberdare Junction, a dim ond yn 1893 y daeth yr enw Abercynon, pan "
          "gynhaliwyd cyfarfod cyhoeddus i ddewis enw parhaol. Suddwyd y glofeydd o 1889 ymlaen, ac agorodd Neuadd y "
          "Gweithwyr yn 1905."),
    url="https://webapps.rctcbc.gov.uk/heritagetrail/english/cynon/abercynon.html", lang="en")

CITES["g09-dwb-gee"] = _dwb(
    "s6-EVAN-EWA-1909", "EVANS, GEORGE EWART (1909-1988), writer and oral historian", "Gareth W. Williams", 2008,
    "George Ewart Evans was born on 1 April 1909 in Abercynon, one of eleven children of a Welsh-speaking family who "
    "attended Calfaria, the Welsh Baptist chapel next to the family shop. He first saw the worth of people’s memories in "
    "talking to old and unemployed miners on the hills above Abercynon, and became a pioneer of oral history; when he died "
    "in 1988 his ashes were scattered on those hills.",
    "Ganed George Ewart Evans ar 1 Ebrill 1909 yn Abercynon, un o un ar ddeg o blant teulu Cymraeg a fynychai Calfaria, y "
    "capel Bedyddwyr Cymraeg drws nesaf i siop y teulu. Gwelodd werth atgofion pobl gyntaf wrth siarad â hen lowyr di-waith "
    "ar y bryniau uwchben Abercynon, a daeth yn un o arloeswyr hanes llafar; pan fu farw yn 1988 gwasgarwyd ei lwch ar y "
    "bryniau hynny.")

CITES["g09-rct-treherbert"] = dict(
    short=_RCT, t="Treherbert", by=_RCTBY,
    note=("In 1841 there were only 218 people in the hamlet; by 1861 there were 1,203. The trustees of the Marquess of Bute "
          "bought Cwmsaebren farm for £11,000 in August 1845 and sank the first steam-coal pit in the Rhondda; the seam was "
          "struck at 125 yards in April 1853 and production began in 1855. The name Treherbert, recalling one of the Bute "
          "family names, was first recorded in the parish records in January 1855, and the first 38 wagons of steam coal "
          "went to Cardiff on 21 December that year. The Rhigos road, then called the New Road, was built by the council in "
          "the 1920s.",
          "Yn 1841 dim ond 218 o bobl oedd yn y pentrefan; erbyn 1861 roedd 1,203. Prynodd ymddiriedolwyr Ardalydd Bute fferm "
          "Cwmsaebren am £11,000 ym mis Awst 1845 a suddo pwll glo ager cyntaf y Rhondda; trawyd y wythïen ar 125 llath ym "
          "mis Ebrill 1853 a dechreuwyd cynhyrchu yn 1855. Cofnodwyd yr enw Treherbert, sy’n coffáu un o enwau teulu Bute, "
          "gyntaf yng nghofrestri’r plwyf ym mis Ionawr 1855, ac aeth y 38 wagen gyntaf o lo ager i Gaerdydd ar 21 Rhagfyr y "
          "flwyddyn honno. Codwyd ffordd y Rhigos, y Ffordd Newydd bryd hynny, gan y cyngor yn y 1920au."),
    url="https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/treherbert.html", lang="en")

# ---------- second pass: Merthyr, the Taff and the Rhymney ----------
CITES["g09-morgan-handbook"] = dict(
    short=("Morgan, Place-names (1887)", "Morgan, Enwau lleoedd (1887)"),
    t="Handbook of the Origin of Place-names in Wales and Monmouthshire",
    by=("Rev. Thomas Morgan, Merthyr Tydfil, 1887", "Y Parch. Thomas Morgan, Merthyr Tudful, 1887"),
    note=("On Caerphili: opinions vary on the origin of ‘phily’, but Morgan inclines to Ffili, son of Cenydd. Cenydd founded a "
          "seminary here, and when he moved to Gower he left it in the care of his son Ffili, “who built a caer, fortress or "
          "defensive wall round it; hence it was called Caer Ffili”. On Hirwaun: the name signifies the long meadow, and its "
          "correct name is Hirwaun Gwrgan, Gwrgan’s meadow, which once stretched nearly ten miles, from near Rhydgroes to "
          "Mountain Ash; Gwrgan ab Ithel gave a portion of it, scot free, for raising corn and keeping sheep and cattle. On "
          "Merthyr Tydfil: the town takes its name from the martyr Tydfil, daughter of Brychan Brycheiniog, slain here by "
          "heathens on 23 August 420 by Morgan’s account, and some hold that the parish church stands on the place and so is "
          "dedicated to her; merthyr means martyr.",
          "Ar Gaerffili: mae barn yn amrywio am darddiad ‘phily’, ond mae Morgan yn tueddu at Ffili, mab Cenydd. Sefydlodd "
          "Cenydd athrofa yma, a phan symudodd i Benrhyn Gŵyr gadawodd hi yng ngofal ei fab Ffili, a gododd gaer neu fur "
          "amddiffynnol o’i chwmpas; dyna pam y’i galwyd yn Gaer Ffili. Ar Hirwaun: ystyr yr enw yw’r waun hir, a’i enw cywir "
          "yw Hirwaun Gwrgan, gwaun Gwrgan, a ymestynnai unwaith bron i ddeng milltir, o ymyl Rhydgroes hyd Aberpennar; rhoddodd "
          "Gwrgan ab Ithel ran ohoni, yn rhydd o dâl, i godi ŷd ac i gadw defaid a gwartheg. Ar Ferthyr Tudful: mae’r dref yn "
          "cymryd ei henw o’r ferthyres Tudful, merch Brychan Brycheiniog, a laddwyd yma gan baganiaid ar 23 Awst 420 yn ôl "
          "Morgan, a chred rhai fod eglwys y plwyf ar y fan ac felly wedi’i chysegru iddi; merthyr yw’r gair Cymraeg am martyr."),
    url="https://archive.org/stream/handbookoriginp00morggoog/handbookoriginp00morggoog_djvu.txt", lang="en")

CITES["g09-morgan-placenames"] = dict(
    short=("Morgan, Place-names (1912)", "Morgan, Enwau lleoedd (1912)"), t="The Place-names of Wales",
    by=("Thomas Morgan, 2nd edition, Newport, 1912", "Thomas Morgan, ail argraffiad, Casnewydd, 1912"),
    note=("Places in Wales were often named after people: “Brecon was called after Brychan … Merthyr Tydfil after Tydfil, "
          "Brychan’s daughter”. Bargod: the full name is Pont-aber-Bargod, “the bridge near where the river Bargod flows into the "
          "river Rhymney”, and the river-name originally means a boundary or march. Brynmawr was anciently called Waun Helygen, "
          "the willow-tree common, but when it became an important seat of the iron and coal trades the old name gave way to "
          "Brynmawr, the big hill.",
          "Enwyd lleoedd yng Nghymru yn aml ar ôl pobl: Brycheiniog ar ôl Brychan, a Merthyr Tudful ar ôl Tudful, merch "
          "Brychan. Bargod: yr enw llawn yw Pont-aber-Bargod, y bont ger y fan lle mae afon Bargod yn llifo i afon Rhymni, "
          "ac ystyr wreiddiol enw’r afon yw ffin neu gyffin. Gelwid Bryn-mawr gynt yn Waun Helygen, comin yr helyg, ond pan "
          "ddaeth yn ganolfan bwysig i’r fasnach haearn a glo rhoddodd yr hen enw le i Fryn-mawr, y bryn mawr."),
    url="https://archive.org/stream/cu31924028086621/cu31924028086621_djvu.txt", lang="en")

CITES["g09-cadw-cyfarthfa"] = dict(
    short=_CADW, t="Cyfarthfa Castle, listed building 11396", by=_CADWBY,
    note=("Cyfarthfa Castle was built in 1824–5 to the design of Robert Lugar, architect, of London, for the ironmaster "
          "William Crawshay II, at a cost of £30,000. It was sold to Merthyr Corporation in 1909, and its state rooms are now "
          "used as a museum and art gallery.",
          "Codwyd Castell Cyfarthfa yn 1824–5 i gynllun Robert Lugar, pensaer o Lundain, i’r meistr haearn William Crawshay II, "
          "ar gost o £30,000. Fe’i gwerthwyd i Gorfforaeth Merthyr yn 1909, ac mae ei ystafelloedd crand yn amgueddfa ac oriel "
          "gelf heddiw."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11396", lang="en")

CITES["g09-bbc-aberfan"] = dict(
    short=_BBC, t="Aberfan: The mistake that cost a village its children", by=("Ceri Jackson, BBC News, 2016",
                                                                           "Ceri Jackson, BBC News, 2016"),
    note=("The community had grown up around the Merthyr Vale colliery, begun in 1869; the workforce had fallen to about 800, "
          "in a population of some 8,000 in Aberfan, Merthyr Vale and Mount Pleasant, together known as Ynysowen. When the tip "
          "came down on 21 October 1966, miners ran to the school, where women were clawing at the slurry, and thousands of "
          "volunteers came. The disaster fund received 90,000 donations and reached £1,750,000. The villagers were told the "
          "remaining tips would not be removed, until the Secretary of State for Wales, George Thomas, gave way.",
          "Roedd y gymuned wedi tyfu o gwmpas glofa Merthyr Vale, a ddechreuwyd yn 1869; roedd y gweithlu wedi gostwng i tua "
          "800, mewn poblogaeth o ryw 8,000 yn Aberfan, Merthyr Vale a Mount Pleasant, a elwir gyda’i gilydd yn Ynysowen. Pan "
          "ddaeth y domen i lawr ar 21 Hydref 1966, rhedodd glowyr i’r ysgol, lle’r oedd menywod yn crafu’r slyri, a daeth "
          "miloedd o wirfoddolwyr. Cafodd y gronfa 90,000 o roddion a chyrraedd £1,750,000. Dywedwyd wrth y pentrefwyr na "
          "fyddai’r tomennydd eraill yn cael eu symud, nes i Ysgrifennydd Gwladol Cymru, George Thomas, ildio."),
    url="https://www.bbc.co.uk/news/resources/idt-150d11df-c541-44a9-9332-560a19828c47", lang="en")

CITES["g09-graces-dowlaisco"] = dict(
    short=("Grace’s Guide", "Grace’s Guide"), t="Dowlais Ironworks",
    by=("Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History"),
    note=("Founded in 1759 by a partnership of nine, Dowlais had the second coke-fuelled blast furnace in south Wales. By 1815 "
          "it was the largest iron producer in the world, and a contract for iron rail in 1821 did much for its success; in "
          "1845 it employed 7,300 people and its 18 furnaces made 89,000 tons of iron a year. The Goat Mill, a powerful new "
          "mill for large rails, was built in 1857–9. Dowlais was the first licensee of the Bessemer process, in the 1850s, "
          "and the first Bessemer steel was rolled there in 1865.",
          "Sefydlwyd Dowlais yn 1759 gan bartneriaeth o naw, ac yno yr oedd yr ail ffwrnais chwyth golosg yn ne Cymru. Erbyn "
          "1815 hwn oedd cynhyrchydd haearn mwyaf y byd, a gwnaeth contract am gledrau haearn yn 1821 lawer dros ei lwyddiant; "
          "yn 1845 cyflogai 7,300 o bobl a gwnâi ei 18 ffwrnais 89,000 tunnell o haearn y flwyddyn. Codwyd Melin y Gafr, melin "
          "newydd bwerus i wneud cledrau mawr, yn 1857–9. Dowlais oedd y cyntaf i gael trwydded proses Bessemer, yn y 1850au, "
          "a rholiwyd y dur Bessemer cyntaf yno yn 1865."),
    url="https://www.gracesguide.co.uk/Dowlais_Iron_Co", lang="en")

CITES["g09-coflein-deepnav"] = dict(
    short=("Coflein", "Coflein"), t="Ocean Deep Navigation Colliery, Treharris (NPRN 80489)",
    by=("B. A. Malaws, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2008",
        "B. A. Malaws, Comisiwn Brenhinol Henebion Cymru (CBHC), 2008"),
    note=("Sinking of the shafts of Harris’s Navigation Colliery began in 1872; by 1879 they were the deepest in the south "
          "Wales coalfield. By 1896 the Ocean Coal Company owned it as Deep Navigation, and the first pithead baths in Wales "
          "were opened there on 15 June 1916. The mine closed in 1991, and the site has been cleared and landscaped.",
          "Dechreuwyd suddo siafftiau Glofa Harris’s Navigation yn 1872; erbyn 1879 hwy oedd y dyfnaf ym maes glo’r de. Erbyn "
          "1896 yr Ocean Coal Company oedd biau’r lofa, dan yr enw Deep Navigation, ac agorwyd y baddonau pen pwll cyntaf yng "
          "Nghymru yno ar 15 Mehefin 1916. Caeodd y pwll yn 1991, a chliriwyd a thirluniwyd y safle."),
    url="https://coflein.gov.uk/en/sites/80489", lang="en")

CITES["g09-nmrs-deepnav"] = dict(
    short=("Northern Mine Research Society", "Northern Mine Research Society"), t="Deep Navigation Colliery",
    by=("Northern Mine Research Society", "Northern Mine Research Society"),
    note=("The colliery was first called Harris’ Navigation after its chief shareholder, F. W. Harris, the company chairman, "
          "who also gave his name to Treharris. Its downcast shaft went down 760 yards to the Nine Feet seam, 200 yards deeper "
          "than any other pit in the coalfield. The Ocean Coal Company bought it in 1893, and an Ocean advertisement claimed "
          "that its steam coal alone was used by Cunard’s Mauretania and Lusitania in their record Atlantic crossings. British "
          "Coal closed it on 29 March 1991.",
          "Enw cyntaf y lofa oedd Harris’ Navigation, ar ôl ei phrif gyfranddaliwr, F. W. Harris, cadeirydd y cwmni, a roddodd "
          "ei enw i Dreharris hefyd. Aeth ei siafft lawr 760 llath i’r Wythïen Naw Troedfedd, 200 llath yn ddyfnach nag "
          "unrhyw bwll arall yn y maes glo. Prynodd yr Ocean Coal Company hi yn 1893, a honnai hysbyseb Ocean mai ei glo ager "
          "hi yn unig a ddefnyddiodd y Mauretania a’r Lusitania, llongau Cunard, ar eu croesiadau record dros yr Iwerydd. "
          "Caeodd British Coal y lofa ar 29 Mawrth 1991."),
    url="https://nmrs.org.uk/mines-map/coal-mining-in-the-british-isles/swales/abercynon/deep-navigation-colliery/", lang="en")

CITES["g09-aber-universal"] = dict(
    short=("Aber Valley Heritage Group", "Grŵp Treftadaeth Cwm Aber"), t="1913 Universal Colliery Disaster",
    by=("Aber Valley Heritage Group, from the BBC Wales History blog", "Grŵp Treftadaeth Cwm Aber, o flog Hanes Cymru y BBC"),
    note=("The Universal Steam Coal Company sank the first shaft at Senghenydd in 1891, and full production from the "
          "Lancaster and York shafts began five years later. Before the First World War Welsh coal was in unprecedented "
          "demand, most of it to fuel the battleships of the Royal Navy. The explosion of 14 October 1913 killed 439 miners; "
          "twelve years earlier, on Friday 24 May 1901, an explosion had killed 81 men. The colliery closed in March 1928.",
          "Suddodd y Universal Steam Coal Company y siafft gyntaf yn Senghennydd yn 1891, a dechreuodd cynhyrchu llawn o "
          "siafftiau Lancaster ac York bum mlynedd yn ddiweddarach. Cyn y Rhyfel Byd Cyntaf roedd galw digynsail am lo Cymru, "
          "y rhan fwyaf ohono i yrru llongau rhyfel y Llynges Frenhinol. Lladdodd ffrwydrad 14 Hydref 1913 439 o lowyr; "
          "ddeuddeng mlynedd ynghynt, ddydd Gwener 24 Mai 1901, roedd ffrwydrad wedi lladd 81 o ddynion. Caeodd y lofa ym mis "
          "Mawrth 1928."),
    url="https://www.abervalleyheritage.co.uk/1913-universal-colliery-disaster/", lang="en")

CITES["g09-argus-bigcheese"] = dict(
    short=("South Wales Argus", "South Wales Argus"), t="Caerphilly’s Big Cheese draws thousands to town",
    by=("South Wales Argus, 2013", "South Wales Argus, 2013"),
    note=("The 16th Big Cheese Festival, an annual event begun in 1998, drew about 60,000 people to Caerphilly, down from more "
          "than 80,000 in 2012. In the Great Cheese Race teams carried a wooden replica cheese round a 600-metre course.",
          "Denodd yr 16eg Ŵyl y Caws Mawr, digwyddiad blynyddol a ddechreuodd yn 1998, tua 60,000 o bobl i "
          "Gaerffili, i lawr o fwy na 80,000 yn 2012. Yn Ras y Caws Fawr cariodd timau gaws pren o gwmpas cwrs 600 metr."),
    url="https://www.southwalesargus.co.uk/news/campaign_news/10582455.Caerphilly_s_Big_Cheese_draws_thousands_to_town/",
    lang="en")

CITES["g09-coflein-bargoed"] = dict(
    short=("Coflein", "Coflein"), t="Bargoed Colliery, Bargoed (NPRN 417676)",
    by=("B. A. Malaws, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2012",
        "B. A. Malaws, Comisiwn Brenhinol Henebion Cymru (CBHC), 2012"),
    note=("The Powell Duffryn Steam Coal Company began sinking in 1897; the Ras Las nine-foot seam was found at 625 yards in "
          "1901, and the north and south shafts were completed in November 1903. By 1910 the pit employed 1,943 miners and "
          "was the largest coalmine in the Rhymney Valley. It closed on 4 June 1977; the site has been cleared and landscaped "
          "and the tip made into a nature park.",
          "Dechreuodd y Powell Duffryn Steam Coal Company suddo yn 1897; cafwyd wythïen naw troedfedd y Ras Las ar 625 llath "
          "yn 1901, a chwblhawyd y siafftiau gogleddol a deheuol ym mis Tachwedd 1903. Erbyn 1910 cyflogai’r pwll 1,943 o "
          "lowyr, a hwn oedd pwll glo mwyaf Cwm Rhymni. Caeodd ar 4 Mehefin 1977; cliriwyd a thirluniwyd y safle a gwnaed y "
          "domen yn barc natur."),
    url="https://coflein.gov.uk/en/sites/417676", lang="en")

CITES["g09-co-austin"] = dict(
    short=("Caerphilly Observer", "Caerphilly Observer"), t="Tir y Berth: Blue plaque to remember Austin Pedal Cars factory",
    by=("Caerphilly Observer", "Caerphilly Observer"),
    note=("Between 1949 and 1971 the Austin Junior Car Factory at Tir y Berth, known as the Bargoed factory, made 32,098 "
          "pedal cars. It was first set up to give work to disabled former miners who had developed respiratory illnesses; "
          "car parts were made there until it closed in 1999.",
          "Rhwng 1949 a 1971 gwnaeth Ffatri Ceir Bach Austin yn Nhir y Berth, a elwid yn ffatri Bargod, 32,098 o geir pedal. "
          "Fe’i sefydlwyd i ddechrau i roi gwaith i gyn-lowyr anabl a oedd wedi datblygu salwch anadlol; gwnaed darnau ceir "
          "yno nes iddi gau yn 1999."),
    url="https://caerphilly.observer/news/1051577/tir-y-berth-blue-plaque-to-remember-austin-pedal-cars-factory/", lang="en")

CITES["g09-cadw-hanbury"] = dict(
    short=_CADW, t="Hanbury Road Baptist Chapel and Schoolrooms, listed building 21428", by=_CADWBY,
    note=("An English Baptist chapel of 1906, designed by James & Morgan of Cardiff to hold 1,000 people at a cost of £3,000, "
          "with an impressive, ornate and colourful interior and a very large organ. It is listed Grade II* as a remarkably "
          "complete and well-detailed early twentieth-century south Wales chapel, retaining all its furnishings.",
          "Capel Bedyddwyr Saesneg o 1906, a gynlluniwyd gan James & Morgan o Gaerdydd i ddal 1,000 o bobl ar gost o £3,000, "
          "gyda thu mewn trawiadol, addurnedig a lliwgar ac organ fawr iawn. Mae’n rhestredig Gradd II* fel capel hynod "
          "gyflawn o dde Cymru o ddechrau’r ugeinfed ganrif, sydd wedi cadw’i holl gelfi."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=21428", lang="en")

CITES["g09-dwb-phillips"] = _dwb(
    "s2-PHIL-WAL-1902", "PHILLIPS, MORGAN WALTER (1902 - 1963), general secretary of the Labour Party", "Mary Auronwy James",
    2001,
    "Born in Aberdare on 18 June 1902 and brought up in Bargoed, Morgan Phillips left school at twelve to work at a colliery, "
    "was secretary of the Labour Party in Bargoed in 1923–25 and chairman of the Bargoed Steam Coal Lodge in 1924–26. He "
    "rose to be secretary of the Labour Party and its general secretary in 1960, and chaired the Socialist International "
    "from 1948 to 1957.",
    "Ganed Morgan Phillips yn Aberdâr ar 18 Mehefin 1902 a’i fagu ym Margod. Gadawodd yr ysgol yn ddeuddeg oed i weithio "
    "mewn glofa, bu’n ysgrifennydd y Blaid Lafur ym Margod yn 1923–25 ac yn gadeirydd Cyfrinfa Bargoed Steam Coal yn "
    "1924–26. Daeth yn ysgrifennydd y Blaid Lafur ac yn ysgrifennydd cyffredinol yn 1960, a bu’n gadeirydd y Sosialaidd "
    "Ryngwladol o 1948 hyd 1957.")

CITES["g09-coflein-chartistbridge"] = dict(
    short=("Coflein", "Coflein"), t="Chartist Bridge, Sirhowy Enterprise Way, Blackwood (NPRN 408976)",
    by=("T. Driver, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2009",
        "T. Driver, Comisiwn Brenhinol Henebion Cymru (CBHC), 2009"),
    note=("The Chartist Bridge is a 227 m bridge built by Arup for the Sirhowy Enterprise Way, named for the area’s link "
          "with the Chartist rising; its single A-form tower carries the cable-stayed deck, and the road opened to traffic "
          "on 23 December 2005.",
          "Pont 227 m yw Pont y Siartwyr a godwyd gan Arup ar gyfer Ffordd Fenter Sirhywi, a’i henwi am gysylltiad yr ardal "
          "â gwrthryfel y Siartwyr; mae un tŵr ar ffurf A yn dal y dec ar geblau, ac agorodd y ffordd i draffig ar 23 "
          "Rhagfyr 2005."),
    url="https://coflein.gov.uk/en/sites/408976", lang="en")

# ---------- second pass: the Rhymney and the Sirhowy ----------
CITES["g09-cadw-rhymneychurch"] = dict(
    short=_CADW, t="Church of St David, Rhymney, listed building 13578", by=_CADWBY,
    note=("Built 1839–43 by Philip Hardwick, architect, of London, for Andrew Buchan (1787–1870), a carpenter who came to "
          "divert the river from the ironworks and was manager of the Rhymney Brewery, which served the Rhymney Iron Company, "
          "from 1838 to 1858; he also managed the Company Shop, which ran the truck system although it was outlawed. A plan of "
          "1838 shows the church among scattered terraces of the company’s housing between its tramways. A painted board "
          "records 847 sittings, 575 of them “free and unappropriated for ever”.",
          "Codwyd 1839–43 gan Philip Hardwick, pensaer o Lundain, i Andrew Buchan (1787–1870), saer a ddaeth i droi’r afon rhag "
          "y gwaith haearn ac a fu’n rheolwr Bragdy Rhymni, a wasanaethai Gwmni Haearn Rhymni, o 1838 hyd 1858; rheolai Siop y "
          "Cwmni hefyd, a weithredai’r system dryc er ei bod wedi’i gwahardd. Mae cynllun o 1838 yn dangos yr eglwys ymhlith "
          "terasau gwasgaredig tai’r cwmni rhwng ei dramffyrdd. Mae bwrdd wedi’i baentio yn cofnodi 847 o seddau, 575 ohonynt "
          "yn rhydd am byth."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13578", lang="en")

CITES["g09-cadw-llancaiach"] = dict(
    short=_CADW, t="Llancaiach-fawr, listed building 13562", by=_CADWBY,
    note=("A semi-fortified gentry house built in the early sixteenth century for the Prichard (ap Richard) family and "
          "mentioned in Leland’s Itinerary of 1537. In 1628 David Prichard, grandson of the first lord of the manor, added the "
          "rear staircase wing and panelled the first-floor chambers. Colonel Edward Prichard (d. 1655) was at first a "
          "Royalist — Charles I is reputed to have lunched at Llancaiach in 1645 — and later became Governor of Cardiff Castle "
          "and played a large part in the battle of St Fagans. Listed Grade I as an outstanding manor house, especially for "
          "its internal defensive arrangements.",
          "Tŷ bonedd lled-gaerog a godwyd ar ddechrau’r unfed ganrif ar bymtheg i deulu Prichard (ap Richard), ac y sonnir "
          "amdano yn Itinerary Leland yn 1537. Yn 1628 ychwanegodd David Prichard, ŵyr arglwydd cyntaf y faenor, yr adain "
          "grisiau yn y cefn a phanelu siambrau’r llawr cyntaf. Roedd y Cyrnol Edward Prichard (m. 1655) yn Frenhinwr ar y "
          "dechrau — dywedir i Siarl I gael cinio yn Llancaiach yn 1645 — a daeth yn ddiweddarach yn Llywodraethwr Castell "
          "Caerdydd a chwarae rhan fawr ym mrwydr Sain Ffagan. Rhestredig Gradd I fel plasty rhagorol, yn enwedig am ei "
          "amddiffynfeydd mewnol."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13562", lang="en")

CITES["g09-wessex-llancaiach"] = dict(
    short=("Wessex Archaeology", "Wessex Archaeology"),
    t="Llancaiach Fawr Manor, Treharris, Caerphilly: Archaeological Evaluation and Assessment of Results",
    by=("Wessex Archaeology, report 74156, February 2011", "Wessex Archaeology, adroddiad 74156, Chwefror 2011"),
    note=("The house is mainly early sixteenth-century and is mentioned in Leland’s Itinerary of 1537. “With its 1.2m thick "
          "walls, small ground floor windows, reinforced doors, multiple internal staircases and provision to divide it into "
          "two, the house was patently designed with the option for defence.”",
          "Mae’r tŷ o ddechrau’r unfed ganrif ar bymtheg gan mwyaf, a sonnir amdano yn Itinerary Leland yn 1537. Gyda’i "
          "furiau 1.2m o drwch, ffenestri bach ar y llawr isaf, drysau wedi’u cryfhau, sawl grisiau mewnol a modd i’w rannu’n "
          "ddau, roedd yn amlwg wedi’i gynllunio i’w amddiffyn."),
    url="https://www.wessexarch.co.uk/sites/default/files/74156_Llancaiach%20Fawr%2C%20S%20Wales.pdf", lang="en")

CITES["g09-cadw-handball"] = dict(
    short=_CADW, t="Handball Court, Nelson, listed building 13574", by=_CADWBY,
    note=("Believed built about 1860. The game was brought by Irish workers building the railways through Nelson; it was "
          "first played against a wall of the Nelson Inn, until the Royal Oak built a purpose-made three-sided court. It was "
          "most famous from 1880 to the Second World War, with an annual tournament from May to August, and is listed as one "
          "of only two surviving free-standing handball courts in the country.",
          "Credir iddo gael ei godi tua 1860. Daeth y gêm gyda gweithwyr o Iwerddon a oedd yn codi’r rheilffyrdd drwy Nelson; "
          "fe’i chwaraewyd gyntaf yn erbyn wal y Nelson Inn, nes i’r Royal Oak godi cwrt tair ochr pwrpasol. Roedd ar ei "
          "enwocaf o 1880 hyd yr Ail Ryfel Byd, gyda thwrnamaint blynyddol o Fai hyd Awst, ac fe’i rhestrwyd fel un o ddim ond "
          "dau gwrt pêl-law annibynnol sydd wedi goroesi yn y wlad."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13574", lang="en")

CITES["g09-cadw-tredegarclock"] = dict(
    short=_CADW, t="The Town Clock, Tredegar, listed building 1861", by=_CADWBY,
    note=("A cast-iron clock erected in 1858, cast by Charles Jordan of Newport, at the instance of a committee set up by "
          "Mrs Davies of Bedwellty House, wife of the Tredegar Ironworks manager. Lit by gas, it was to be seen by the "
          "ironworkers day and night. The foundations were dug in autumn 1858 and the clock finished in June 1859. The Circle "
          "began as a square in the early nineteenth century.",
          "Cloc haearn bwrw a godwyd yn 1858, a gastiwyd gan Charles Jordan o Gasnewydd, ar gais pwyllgor a sefydlwyd gan Mrs "
          "Davies o Dŷ Bedwellte, gwraig rheolwr Gwaith Haearn Tredegar. Wedi’i oleuo â nwy, roedd i’w weld gan y gweithwyr "
          "haearn ddydd a nos. Cloddiwyd y sylfeini yn hydref 1858 a gorffennwyd y cloc ym mis Mehefin 1859. Dechreuodd y "
          "Cylch fel sgwâr ar ddechrau’r bedwaredd ganrif ar bymtheg."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1861", lang="en")

CITES["g09-cadw-bedwellty"] = dict(
    short=_CADW, t="Bedwellty House, Tredegar, listed building 1862", by=_CADWBY,
    note=("Plas Bedwellty, a small house of the Morgans of Tredegar Park, was bought in 1800 by Samuel Homfray of Penydarren, "
          "who rebuilt it in 1825; it reached its present form by 1842. It later housed the managers of the Tredegar Iron and "
          "Coal Company, and in 1901 the Morgans gave the house and grounds to the people of Tredegar.",
          "Prynwyd Plas Bedwellte, tŷ bach a berthynai i Forganiaid Parc Tredegar, yn 1800 gan Samuel Homfray o Benydarren, "
          "a’i hailgododd yn 1825; cyrhaeddodd ei ffurf bresennol erbyn 1842. Yn ddiweddarach bu’n gartref i reolwyr Cwmni "
          "Haearn a Glo Tredegar, ac yn 1901 rhoddodd y Morganiaid y tŷ a’r tiroedd i bobl Tredegar."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1862", lang="en")

CITES["g09-bg-homfray"] = dict(
    short=("Blaenau Gwent Council", "Cyngor Blaenau Gwent"), t="The Homfray Trail (Tredegar heritage trail 1)",
    by=("Blaenau Gwent County Borough Council", "Cyngor Bwrdeistref Sirol Blaenau Gwent"),
    note=("Tredegar Ironworks was established in 1801 on land leased from Sir Charles Morgan of Tredegar Park and named in "
          "his honour; the first blast furnace was completed in 1801, and by 1841 the works employed over 2,700 people. At "
          "the Yard Level John Jones, ‘Colier Mawr’, cut the largest block of coal ever mined, for the Great Exhibition of "
          "1851; it weighed twenty tons and can still be seen in the grounds of Bedwellty House.",
          "Sefydlwyd Gwaith Haearn Tredegar yn 1801 ar dir ar brydles gan Syr Charles Morgan o Barc Tredegar ac fe’i henwyd er "
          "anrhydedd iddo; cwblhawyd y ffwrnais chwyth gyntaf yn 1801, ac erbyn 1841 cyflogai’r gwaith dros 2,700 o bobl. Yn "
          "Lefel yr Iard torrodd John Jones, y ‘Colier Mawr’, y talp mwyaf o lo a gloddiwyd erioed, ar gyfer Arddangosfa Fawr "
          "1851; pwysai ugain tunnell, ac mae i’w weld o hyd yng ngerddi Tŷ Bedwellte."),
    url="https://blaenau-gwent.gov.uk/media/n4wjgbmd/homfrey.pdf", lang="en")

CITES["rv8-cadw-coalblock"] = dict(short=("Cadw", "Cadw"), t="Block of coal in Bedwellty Park, Tredegar (listed building 1879)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("John Jones cut a block of twenty tons for the Great Exhibition of 1851; a five-ton piece broke away during transportation, it was decided that it would not survive the journey to the Crystal Palace, and it was set up at Bedwellty House.",
          "Torrodd John Jones dalp ugain tunnell ar gyfer Arddangosfa Fawr 1851; torrodd darn pum tunnell i ffwrdd wrth ei gludo, penderfynwyd na fyddai’n goroesi’r daith i’r Palas Grisial, a gosodwyd ef yn Nhŷ Bedwellte."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1879", lang="en")

CITES["rv8-ccbc-littlecheese"] = dict(short=("Caerphilly County Borough Council", "Cyngor Bwrdeistref Sirol Caerffili"), t="The Little Cheese Festival, 2022",
    by=("Caerphilly County Borough Council, 2022", "Cyngor Bwrdeistref Sirol Caerffili, 2022"),
    note=("With the Big Cheese unable to take place in its usual form while work went on at Caerphilly Castle, the council announced the Little Cheese Festival for 3 and 4 September 2022.",
          "Gan na allai’r Caws Mawr gael ei gynnal yn ei ffurf arferol tra oedd gwaith yn mynd rhagddo yng Nghastell Caerffili, cyhoeddodd y cyngor Ŵyl y Caws Bach ar gyfer 3 a 4 Medi 2022."),
    url="https://content.govdelivery.com/accounts/UKCAERPHILLY/bulletins/31bd3e4", lang="en")

# ---------- second pass: Blaenau Gwent and Torfaen ----------
CITES["g09-coflein-festival"] = dict(
    short=("Coflein", "Coflein"), t="Festival Park; Ebbw Vale Garden Festival (NPRN 415393)",
    by=("L. Osborne, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2011",
        "L. Osborne, Comisiwn Brenhinol Henebion Cymru (CBHC), 2011"),
    note=("Festival Park is built on the site of the Garden Festival of Wales, held at Ebbw Vale in 1992 as part of a "
          "Government answer to the decline of heavy industry. It was the last of the garden festivals, and drew more than "
          "two million visitors in its few months.",
          "Codwyd Parc yr Ŵyl ar safle Gŵyl Gerddi Cymru, a gynhaliwyd yng Nglynebwy yn 1992 yn rhan o ymateb y Llywodraeth i "
          "ddirywiad y diwydiannau trwm. Hi oedd yr olaf o’r gwyliau gerddi, a denodd dros ddwy filiwn o ymwelwyr yn ei "
          "hychydig fisoedd."),
    url="https://coflein.gov.uk/en/sites/415393", lang="en")

CITES["g09-bbc-gardenfest"] = dict(
    short=("BBC Radio Wales", "BBC Radio Cymru Wales"), t="I Was There: The Ebbw Vale Garden Festival",
    by=("BBC Radio Wales, 2022", "BBC Radio Wales, 2022"),
    note=("In 1986 Blaenau Gwent won the National Garden Festival against nineteen other Welsh authorities, for the site of "
          "Ebbw Vale’s derelict steelworks; six years of work turned slag heaps into flowers, trees and shrubs. The fourth and "
          "last British garden festival, it ran for seven months in 1992 and drew more than two million people.",
          "Yn 1986 enillodd Blaenau Gwent yr Ŵyl Gerddi Genedlaethol yn erbyn pedwar awdurdod ar bymtheg arall yng Nghymru, ar "
          "gyfer safle gwaith dur diffaith Glynebwy; trodd chwe blynedd o waith y tomennydd slag yn flodau, coed a llwyni. Y "
          "bedwaredd a’r olaf o wyliau gerddi Prydain, rhedodd am saith mis yn 1992 a denu dros ddwy filiwn o bobl."),
    url="https://www.bbc.co.uk/programmes/m0014lj4", lang="en")

CITES["g09-mw-brynmawr"] = dict(
    short=_MW, t="The Brynmawr Experiment, 1929-40", by=_MWBY,
    note=("The Brynmawr Experiment was an attempt by the Quakers to relieve mass unemployment in Brynmawr. Its furniture "
          "workshop began in 1929 with twelve untrained local men; its first order was for 400 chairs for a Quaker school in "
          "York, and its success was owed mainly to the designer Paul Matt. In 1938 it had a permanent showroom in Cavendish "
          "Square, London, and David Morgan’s store in Cardiff gave it exhibition space free; the war cut off its timber, and "
          "it ceased trading in 1940.",
          "Ymgais gan y Crynwyr i liniaru diweithdra mawr ym Mryn-mawr oedd Arbrawf Bryn-mawr. Dechreuodd ei weithdy dodrefn "
          "yn 1929 gyda deuddeg o ddynion lleol heb hyfforddiant; ei archeb gyntaf oedd 400 o gadeiriau i ysgol y Crynwyr yn "
          "Efrog, ac i’r cynllunydd Paul Matt yn bennaf yr oedd y diolch am ei lwyddiant. Yn 1938 roedd ganddo ystafell "
          "arddangos barhaol yn Cavendish Square, Llundain, a rhoddodd siop David Morgan yng Nghaerdydd le arddangos iddo’n "
          "rhad ac am ddim; rhwystrodd y rhyfel fewnforio’i bren, a daeth y masnachu i ben yn 1940."),
    url="https://museum.wales/blog/1362/The-Brynmawr-Experiment-1929-40/", lang="en")

CITES["g09-bhs-experiment"] = dict(
    short=("Brynmawr Museum", "Amgueddfa Bryn-mawr"), t="The Brynmawr Experiment",
    by=("Brynmawr & District Museum (Brynmawr Historical Society)", "Amgueddfa Bryn-mawr a’r Cylch (Cymdeithas Hanes Bryn-mawr)"),
    note=("In 1928 Peter Scott, Secretary of the Home Service Committee of the Society of Friends, came to Brynmawr, then in "
          "south Brecknockshire, with a group of young Quakers. From 1929 crafts and industries were set up for the people — "
          "weaving, stocking-knitting, quilting and farming among them — and the furniture workshop made thousands of "
          "distinctive pieces between 1930 and 1940. Volunteers also cleared tips and built a nursery school, playgrounds "
          "and a swimming pool.",
          "Yn 1928 daeth Peter Scott, Ysgrifennydd Pwyllgor Gwasanaeth Cartref Cymdeithas y Cyfeillion, i Fryn-mawr, a oedd "
          "bryd hynny yn ne Sir Frycheiniog, gyda chriw o Grynwyr ifanc. O 1929 ymlaen sefydlwyd crefftau a diwydiannau i’r "
          "bobl — gwehyddu, gwau hosanau, cwiltio a ffermio yn eu plith — a gwnaeth y gweithdy dodrefn filoedd o ddarnau "
          "nodedig rhwng 1930 a 1940. Bu gwirfoddolwyr hefyd yn clirio tomennydd ac yn codi ysgol feithrin, meysydd chwarae "
          "a phwll nofio."),
    url="https://www.brynmawrhistoricalsociety.org.uk/the-brynmawr-experiment", lang="en")

CITES["g09-coflein-brynpool"] = dict(
    short=("Coflein", "Coflein"), t="Open-Air Swimming Baths, Brynmawr (NPRN 411741)",
    by=("Daryl Leeworthy, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2010",
        "Daryl Leeworthy, Comisiwn Brenhinol Henebion Cymru (CBHC), 2010"),
    note=("Opened in July 1932, the Brynmawr Swimming Pool was the first international voluntary project in Britain. In the "
          "summer of 1931 the Quakers drew more than a hundred volunteers, 41 from abroad, to build an open-air pool and a "
          "park on an old rubbish tip; from it grew the International Voluntary Service for Peace.",
          "Wedi’i agor ym mis Gorffennaf 1932, Pwll Nofio Bryn-mawr oedd y prosiect gwirfoddol rhyngwladol cyntaf ym Mhrydain. "
          "Yn haf 1931 denodd y Crynwyr dros gant o wirfoddolwyr, 41 ohonynt o dramor, i godi pwll awyr agored a pharc ar hen "
          "domen sbwriel; ohono y tyfodd y Gwasanaeth Gwirfoddol Rhyngwladol dros Heddwch."),
    url="https://coflein.gov.uk/en/sites/411741", lang="en")

CITES["g09-bg-markethall"] = dict(
    short=("Blaenau Gwent Council", "Cyngor Blaenau Gwent"), t="Market Hall Cinema",
    by=("Blaenau Gwent County Borough Council", "Cyngor Bwrdeistref Sirol Blaenau Gwent"),
    note=("The Market Hall Cinema in Brynmawr is “the oldest cinema in Wales – welcoming visitors since 1894”.",
          "Sinema Neuadd y Farchnad ym Mryn-mawr yw’r sinema hynaf yng Nghymru, sy’n croesawu ymwelwyr ers 1894."),
    url="https://www.blaenau-gwent.gov.uk/visitors/theatres-cinemas/market-hall-cinema", lang="en")

CITES["g09-cadw-stpeter"] = dict(
    short=_CADW, t="St Peter’s Church, Blaenavon, listed building 15273", by=_CADWBY,
    note=("Built in 1804 by Thomas Hill and Samuel Hopkins, ironmasters and partners at the Blaenavon Works; Thomas Hill’s "
          "remains are in a vault beside the church. Its gallery stands on cast-iron pillars and its original font is of cast "
          "iron made to look like stone. Listed Grade II* for its links with the early ironworks community.",
          "Codwyd yn 1804 gan Thomas Hill a Samuel Hopkins, meistri haearn a phartneriaid yng Ngwaith Blaenafon; mae "
          "gweddillion Thomas Hill mewn claddgell wrth ochr yr eglwys. Saif ei horiel ar bileri haearn bwrw, ac mae ei "
          "bedyddfaen gwreiddiol o haearn bwrw wedi’i wneud i edrych fel carreg. Rhestredig Gradd II* am ei chysylltiad â "
          "chymuned gynnar y gwaith haearn."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=15273", lang="en")

CITES["g09-ggat-blaenavon"] = dict(
    short=_GGAT, t="Blaenavon historic landscape (HLCA 010)", by=_GGATBY,
    note=("Large-scale working of Blaenavon’s minerals began with the Blaenavon Ironworks in 1789, built as an early "
          "coke-fired works with its furnaces set into the hillside. The first core of the town, of the 1790s, keeps St "
          "Peter’s Church (1804), with its cast-iron tomb covers, window frames and font.",
          "Dechreuodd cloddio mwynau Blaenafon ar raddfa fawr gyda Gwaith Haearn Blaenafon yn 1789, a godwyd yn waith golosg "
          "cynnar a’i ffwrneisiau wedi’u gosod yn y llethr. Mae craidd cyntaf y dref, o’r 1790au, yn cadw Eglwys San Pedr "
          "(1804), gyda’i gorchuddion beddau, fframiau ffenestri a bedyddfaen o haearn bwrw."),
    url="https://heneb.org.uk/archive/ggat/cadw/historic_landscape/blaenavon/english/Blaenavon_Main.htm", lang="en")

CITES["g09-coflein-pontypool"] = dict(
    short=("Coflein", "Coflein"), t="Pontypool; Pont-y-Pwl (NPRN 268015)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2010",
        "Comisiwn Brenhinol Henebion Cymru (CBHC), 2010"),
    note=("Pontypool has been an area of iron mining since Roman times. Richard Hanbury acquired a small ironworks for "
          "osmund iron in 1578; in 1700 the world’s first water-powered rolling mill was built, and by the mid eighteenth "
          "century, with tin plating, the works was one of the most important in Europe. The Allgood family introduced "
          "japanning, and Pontypool japan ware was made as a cottage industry from 1730 to 1820. The Hanburys held the works "
          "until 1860. The public library was built by the Andrew Carnegie Trust in 1908; the town has about 36,000 people.",
          "Bu Pont-y-pŵl yn ardal cloddio haearn ers oes y Rhufeiniaid. Cafodd Richard Hanbury waith haearn bychan i wneud "
          "haearn osmwnd yn 1578; yn 1700 codwyd melin rolio gyntaf y byd a yrrid gan ddŵr, ac erbyn canol y ddeunawfed "
          "ganrif, gyda phlatio tun, roedd y gwaith yn un o’r pwysicaf yn Ewrop. Cyflwynodd teulu Allgood japanio, a gwnaed "
          "nwyddau japan Pont-y-pŵl fel diwydiant bwthyn o 1730 hyd 1820. Daliodd yr Hanburys y gwaith hyd 1860. Codwyd y "
          "llyfrgell gyhoeddus gan Ymddiriedolaeth Andrew Carnegie yn 1908; mae tua 36,000 o bobl yn y dref."),
    url="https://coflein.gov.uk/en/sites/268015", lang="en")

CITES["g09-mw-hanbury"] = dict(
    short=_MW, t="Portrait of Major John Hanbury (print on tinplate)", by=_MWBY,
    note=("A lithograph on tinplate of Major John Hanbury (1664–1734), about 1720, “commonly known as the father of the "
          "British tinplate industry” and reputed to have discovered the art of rolling iron bar at Pontypool.",
          "Lithograff ar dunplat o’r Uwchgapten John Hanbury (1664–1734), tua 1720, a elwir yn gyffredin yn dad diwydiant "
          "tunplat Prydain, ac y dywedir iddo ddarganfod y gelfyddyd o rolio barrau haearn ym Mhont-y-pŵl."),
    url="https://museum.wales/collections/online/object/444fe2c5-f862-3a03-a01c-6bf125bbecb9/", lang="en")

CITES["g09-monwales-llantarnam"] = dict(
    short=("Monastic Wales", "Cymru Fynachaidd"), t="Site details: Llantarnam",
    by=("Monastic Wales project", "Prosiect Cymru Fynachaidd"),
    note=("Llantarnam, first known as Caerleon, a Cistercian daughter of Strata Florida, was founded on 22 July 1179 by "
          "Hywel ab Iorwerth, lord of Caerleon. Its community supported Owain Glyndŵr’s rising, and in 1405 its abbot John ap "
          "Hywel was killed in an attack on Usk Castle. It was closed on 27 August 1536 in the first wave of suppressions. An "
          "early nineteenth-century house now stands on the site, with a barn thought to be of the early thirteenth century; "
          "the Sisters of St Joseph of Annecy lived there from 1946 until they moved out in October 2023.",
          "Sefydlwyd Llantarnam, a elwid Caerllion i ddechrau, yn ferch Sistersaidd i Ystrad Fflur, ar 22 Gorffennaf 1179 gan "
          "Hywel ab Iorwerth, arglwydd Caerllion. Cefnogodd ei chymuned wrthryfel Owain Glyndŵr, ac yn 1405 lladdwyd ei habad "
          "John ap Hywel mewn ymosodiad ar Gastell Brynbuga. Fe’i caewyd ar 27 Awst 1536 yn y don gyntaf o ddiddymiadau. Mae "
          "tŷ o ddechrau’r bedwaredd ganrif ar bymtheg ar y safle bellach, gydag ysgubor y credir ei bod o ddechrau’r drydedd "
          "ganrif ar ddeg; bu Chwiorydd Sant Joseff o Annecy yn byw yno o 1946 nes iddynt symud allan ym mis Hydref 2023."),
    url="https://monasticwales.org/site/29", lang="en")

# ---------- second pass: Monmouth, Abergavenny and Chepstow ----------
CITES["g09-ggat-wye011"] = dict(
    short=_GGAT, t="Lower Wye Valley historic landscape: Monmouth (HLCA 011)", by=_GGATBY,
    note=("Monmouth stands on a low hill where the Wye and the Monnow meet. It is largely accepted that the Roman fort of "
          "Blestium, in the Antonine Itinerary, was at Monmouth. William fitz Osbern founded the castle before 1071, and the "
          "burgesses fortified the river crossings, the Monnow Bridge among them, and built the town walls. Under the Act of "
          "Union of 1535 Monmouth became the shire town of the new county of Monmouth. Among the famous names linked with the "
          "town are Henry V, born at the castle in 1387, Admiral Horatio Nelson, and Charles Rolls, co-founder of Rolls-Royce, "
          "who grew up at the Hendre nearby.",
          "Saif Trefynwy ar fryn isel lle mae Gwy a Mynwy’n cwrdd. Derbynnir yn gyffredinol mai yn Nhrefynwy yr oedd y gaer "
          "Rufeinig Blestium, a enwir yn Itinerari Antoninus. Sefydlodd William fitz Osbern y castell cyn 1071, a chaerogodd y "
          "bwrdeisiaid groesfannau’r afonydd, Pont Mynwy yn eu plith, a chodi muriau’r dref. Dan Ddeddf Uno 1535 daeth "
          "Trefynwy’n dref sirol sir newydd Fynwy. Ymhlith yr enwau enwog sy’n gysylltiedig â’r dref mae Harri V, a aned yn y "
          "castell yn 1387, y Llyngesydd Horatio Nelson, a Charles Rolls, cyd-sylfaenydd Rolls-Royce, a fagwyd yn yr Hendre "
          "gerllaw."),
    url="https://heneb.org.uk/archive/ggat/cadw/historic_landscape/wye_valley/english/wyevalley_011.htm", lang="en")

CITES["g09-cadw-monmouthcastle"] = dict(
    short=_CADW, t="Monmouth Castle", by=_CADWBY,
    note=("Monmouth Castle was founded in the eleventh century by the Norman lord William fitz Osbern; fragments of its "
          "twelfth-century Great Tower and thirteenth-century hall remain. “The most notable event in the tower’s history "
          "occurred on 16 September 1386, when King Henry V of Battle of Agincourt fame was born here.”",
          "Sefydlwyd Castell Trefynwy yn yr unfed ganrif ar ddeg gan yr arglwydd Normanaidd William fitz Osbern; erys darnau o’r "
          "Tŵr Mawr o’r ddeuddegfed ganrif a’r neuadd o’r drydedd ganrif ar ddeg. Y digwyddiad pwysicaf yn hanes y tŵr oedd "
          "geni’r Brenin Harri V, arwr Agincourt, yma ar 16 Medi 1386."),
    url="https://cadw.gov.wales/visit/places-to-visit/monmouth-castle", lang="en")

CITES["g09-cadw-monnow"] = dict(
    short=_CADW, t="Monnow Bridge and Gateway, listed building 2218", by=_CADWBY,
    note=("A medieval bridge and gateway built in the late thirteenth century (traditionally 1272) to replace a Norman "
          "timber bridge of the 1170s, part of the strengthening of the town’s defences and walls about 1297–1315. Listed as "
          "“an outstanding medieval fortified bridge, now unique in Britain”.",
          "Pont a phorth canoloesol a godwyd ar ddiwedd y drydedd ganrif ar ddeg (1272 yn ôl traddodiad) yn lle pont bren "
          "Normanaidd o’r 1170au, yn rhan o gryfhau amddiffynfeydd a muriau’r dref tua 1297–1315. Fe’i rhestrwyd fel pont "
          "gaerog ganoloesol ragorol, sy’n unigryw ym Mhrydain bellach."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2218", lang="en")

CITES["g09-cadw-shirehall-mon"] = dict(
    short=_CADW, t="The Shire Hall, Monmouth, listed building 2228", by=_CADWBY,
    note=("Built in 1724 on the site of its predecessor of 1571; the statue of Henry V by Charles Peart, in a niche at the "
          "centre of the front, was added in 1792. The listing takes in the cobbled square in front, with the statue of C. S. "
          "Rolls.",
          "Codwyd yn 1724 ar safle’r adeilad blaenorol o 1571; ychwanegwyd cerflun Harri V gan Charles Peart, mewn cilfach yng "
          "nghanol y ffrynt, yn 1792. Mae’r rhestru’n cynnwys y sgwâr coblog o’i flaen, gyda cherflun C. S. Rolls."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2228", lang="en")

CITES["g09-coflein-abgfort"] = dict(
    short=("Coflein", "Coflein"), t="Abergavenny Roman fort (NPRN 306295)",
    by=("J. Wiles, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2004",
        "J. Wiles, Comisiwn Brenhinol Henebion Cymru (CBHC), 2004"),
    note=("A Roman fort of about 120 by 110 m stood on a bluff above the meeting of the Usk and the Gavenny. Its first phase "
          "was in existence by AD 60, rebuilt between AD 65 and 70, with a third military phase after AD 250; then a civilian "
          "settlement took its place, lived in until at least the end of the fourth century.",
          "Safai caer Rufeinig tua 120 wrth 110 m ar dwyn uwchben man cyfarfod Wysg a Gafenni. Roedd ei chyfnod cyntaf yn bod "
          "erbyn 60 OC, a’i hailgodi rhwng 65 a 70 OC, gyda thrydydd cyfnod milwrol wedi 250 OC; yna daeth anheddiad sifil yn "
          "ei lle, a fu’n byw hyd ddiwedd y bedwaredd ganrif o leiaf."),
    url="https://coflein.gov.uk/en/sites/306295", lang="en")

CITES["g09-cadw-stmary-abg"] = dict(
    short=_CADW, t="Church of St Mary, Abergavenny, listed building 2373", by=_CADWBY,
    note=("The church of the Benedictine priory founded before 1100 by Hamelin de Ballon, lord of Abergavenny and first "
          "builder of its castle. At the Dissolution in 1536 St Mary’s became the town church, and St John’s became the King "
          "Henry VIII Grammar School. Listed for its outstanding interest as a medieval and Victorian church “with a nationally "
          "important collection of monuments”.",
          "Eglwys y priordy Benedictaidd a sefydlwyd cyn 1100 gan Hamelin de Ballon, arglwydd y Fenni a chodwr cyntaf ei "
          "chastell. Yn y Diddymiad yn 1536 daeth y Santes Fair yn eglwys y dref, a throwyd eglwys Sant Ioan yn Ysgol Ramadeg y "
          "Brenin Harri VIII. Rhestredig am ei diddordeb rhagorol fel eglwys ganoloesol a Fictoraidd gyda chasgliad o gofebion "
          "o bwys cenedlaethol."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2373", lang="en")

CITES["g09-nct-abg"] = dict(
    short=("National Churches Trust", "National Churches Trust"), t="Abergavenny St Mary",
    by=("National Churches Trust", "National Churches Trust"),
    note=("The church holds a remarkable number of monuments: the oldest is to Eva de Braose, who died in the mid 1200s; the "
          "Herbert Chapel is filled with effigies of the 1400s to the 1600s; the wooden effigy of Sir John de Hastings is of "
          "about 1325. Even more remarkable is the larger-than-life wooden figure of Jesse, of the 1400s, once the root of an "
          "enormous Tree of Jesse — “a unique work of art, unlike anything else in Britain”.",
          "Mae yn yr eglwys nifer rhyfeddol o gofebion: yr hynaf yw un Eva de Braose, a fu farw yng nghanol y 1200au; mae "
          "Capel Herbert yn llawn delwau o’r 1400au i’r 1600au; mae delw bren Syr John de Hastings o tua 1325. Mwy rhyfeddol "
          "fyth yw ffigur pren Jesse, mwy na maint bywyd, o’r 1400au, gwreiddyn Coeden Jesse enfawr unwaith — gwaith celf "
          "unigryw, heb ddim tebyg iddo ym Mhrydain."),
    url="https://www.nationalchurchestrust.org/church/st-mary-abergavenny", lang="en")

CITES["g09-cadw-portwall-visit"] = dict(
    short=_CADW, t="Chepstow Port Wall", by=_CADWBY,
    note=("Built by Roger Bigod III between 1272 and 1278, the walls stand up to 13 ft (4 m) high and once ran for almost "
          "three quarters of a mile from the castle to the Wye, enclosing the medieval town, port and orchards and meadows. "
          "Long sections still stand, with the town gate and remains of several of the ten half-round towers.",
          "Codwyd y muriau gan Roger Bigod III rhwng 1272 a 1278; maent hyd at 13 troedfedd (4 m) o uchder a rhedent unwaith am "
          "bron i dri chwarter milltir o’r castell i afon Gwy, gan gau’r dref ganoloesol, y porthladd a’r perllannau a’r dolydd. "
          "Mae darnau hir yn sefyll o hyd, gyda phorth y dref ac olion sawl un o’r deg tŵr hanner crwn."),
    url="https://cadw.gov.wales/visit/places-to-visit/chepstow-port-wall", lang="en")

CITES["g09-cadw-portwall-lb"] = dict(
    short=_CADW, t="Port Wall, Chepstow, listed building 2477", by=_CADWBY,
    note=("Probably built between 1272 and 1278 by Roger Bigod III. The railway broke through the wall in 1846, and the "
          "section down to the Wye was destroyed in 1916 when the shipyards were developed. Listed Grade I as an important "
          "medieval town wall.",
          "Fe’i codwyd, mae’n debyg, rhwng 1272 a 1278 gan Roger Bigod III. Torrodd y rheilffordd drwy’r mur yn 1846, a "
          "dinistriwyd y darn i lawr at afon Gwy yn 1916 pan ddatblygwyd yr iardiau llongau. Rhestredig Gradd I fel mur tref "
          "canoloesol pwysig."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2477", lang="en")

CITES["g09-cadw-chepstowcastle-lb"] = dict(
    short=_CADW, t="Chepstow Castle, listed building 2475", by=_CADWBY,
    note=("William Marshal (1189–1219) rebuilt much of the castle, and tree-ring dating has shown that the doors of the main "
          "gatehouse are no later than the 1190s. In the last quarter of the thirteenth century Roger Bigod built the lower "
          "bailey apartments and Marten’s Tower; in the seventeenth century the castle was refortified against artillery.",
          "Ailgododd William Marshal (1189–1219) lawer o’r castell, ac mae dyddio cylchoedd coed wedi dangos nad yw drysau’r "
          "prif borthdy yn hwyrach na’r 1190au. Yn chwarter olaf y drydedd ganrif ar ddeg cododd Roger Bigod y fflatiau yn y "
          "beili isaf a Thŵr Marten; yn yr ail ganrif ar bymtheg atgyfnerthwyd y castell rhag magnelau."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2475", lang="en")


# ---- Caerleon, Caerwent, Usk ----
CITES["g09-cadw-caerleon-baths"] = dict(
    short=_CADW, t="Caerleon Roman Fortress and Baths", by=_CADWBY,
    note=("Isca was one of just three permanent legionary fortresses in Britain. Its barracks are the only Roman legionary "
          "barracks still on view in Europe, and its amphitheatre is the most complete Roman amphitheatre in Britain, "
          "where 6,000 people could gather; the fortress baths can be seen too.",
          "Roedd Isca yn un o ddim ond tair caer llengol barhaol ym Mhrydain. Ei barics yw’r unig farics llengol Rhufeinig "
          "sydd i’w gweld o hyd yn Ewrop, a’i hamffitheatr yw’r amffitheatr Rufeinig fwyaf cyflawn ym Mhrydain, lle gallai "
          "6,000 o bobl ymgynnull; gellir gweld baddonau’r gaer hefyd."),
    url="https://cadw.gov.wales/visit/places-to-visit/caerleon-roman-baths", lang="en")

CITES["g09-coflein-lodgewood"] = dict(
    short=("Coflein", "Coflein"), t="Lodge Wood Camp (NPRN 93396)",
    by=("J. Wiles, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2007",
        "J. Wiles, Comisiwn Brenhinol Henebion Cymru (CBHC), 2007"),
    note=("A great Iron Age hillfort on a hill overlooking Caerleon, enclosing some 2.2 hectares within three lines of "
          "massive ramparts and ditches. Excavation in 2000 showed that it was established in the fifth century BC and was "
          "still in use, with breaks and changes, in the fourth century AD.",
          "Bryngaer fawr o Oes yr Haearn ar fryn uwchlaw Caerllion, yn cau tua 2.2 hectar o fewn tair llinell o ragfuriau a "
          "ffosydd anferth. Dangosodd cloddio yn 2000 iddi gael ei sefydlu yn y bumed ganrif CC a’i bod yn dal yn cael ei "
          "defnyddio, gyda bylchau a newidiadau, yn y bedwaredd ganrif OC."),
    url="https://coflein.gov.uk/en/sites/93396", lang="en")

CITES["g09-dwb-machen"] = _dwb(
    "s2-MACH-ART-1863", "MACHEN, ARTHUR (1863 - 1947), formerly JONES, ARTHUR LLEWELLIN, writer", "Cecil John Layton Price", 2001,
    "Born 3 March 1863, Arthur Machen spent his early years at Llanddewi Fach rectory, three miles north of Caerleon-on-Usk; "
    "he became celebrated for his stories of the other-world, among them The Hill of Dreams.",
    "Ganed Arthur Machen ar 3 Mawrth 1863, a threuliodd ei flynyddoedd cynnar yn rheithordy Llanddewi Fach, dair milltir i’r "
    "gogledd o Gaerllion-ar-Wysg; daeth yn enwog am ei storïau am y byd arall, yn eu plith The Hill of Dreams.")

CITES["g09-cadw-caerwent"] = dict(
    short=_CADW, t="Caerwent Roman Town", by=_CADWBY,
    note=("Caerwent, Venta Silurum, was established in about AD 75–80 as a settlement of the Silures, who became Romanised "
          "after the conquest: a busy market town with public baths, laid out on a well-ordered Roman grid. Its walls still "
          "stand up to 17 ft (5 m) high, with excavated houses, the market-place and a Romano-British temple.",
          "Sefydlwyd Caer-went, Venta Silurum, tua 75–80 OC yn anheddiad i’r Silwriaid, a ddaeth yn Rhufeinig eu ffordd "
          "wedi’r goresgyniad: tref farchnad brysur â baddonau cyhoeddus, wedi’i gosod ar grid Rhufeinig trefnus. Mae ei "
          "muriau’n sefyll hyd at 17 troedfedd (5 m) o hyd, gyda thai a gloddiwyd, y farchnadfa a theml Rufeinig-Brydeinig."),
    url="https://cadw.gov.wales/visit/places-to-visit/caer-went-roman-town", lang="en")

CITES["g09-mw-usk"] = dict(
    short=_MW, t="Roman fortress discovered underneath town centre", by=_MWBY,
    note=("William Camden first linked Usk with the Romans, identifying it as Burrium. The legionary fortress found beneath "
          "the town in the late 1960s was built in about AD 55, probably by the Twentieth Legion, as a base for the conquest "
          "of south Wales, and covered 19.5 hectares (48 acres).",
          "William Camden oedd y cyntaf i gysylltu Brynbuga â’r Rhufeiniaid, gan ei hadnabod fel Burrium. Codwyd y gaer "
          "llengol a gafwyd dan y dref ddiwedd y 1960au tua 55 OC, gan yr Ugeinfed Leng mae’n debyg, yn ganolfan i oresgyn "
          "de Cymru, ac roedd yn 19.5 hectar (48 erw)."),
    url="https://museum.wales/blog/1319/Roman-fortress-discovered-underneath-town-centre/", lang="en")

CITES["g09-coflein-usk"] = dict(
    short=("Coflein", "Coflein"), t="Usk Roman Site, ‘Burrium’ (NPRN 93470)",
    by=("John Wiles, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2007",
        "John Wiles, Comisiwn Brenhinol Henebion Cymru (CBHC), 2007"),
    note=("A vast Roman fortress was established at Usk in the AD 50s, covering 19.5 hectares from the Priory to beyond the "
          "prison, the base for a legion of 5,000; a civil settlement grew up on its old streets and lasted until the end of "
          "Roman rule.",
          "Sefydlwyd caer Rufeinig enfawr ym Mrynbuga yn y 50au OC, yn 19.5 hectar o’r Priordy hyd y tu hwnt i’r carchar, "
          "yn ganolfan i leng o 5,000; tyfodd anheddiad sifil ar ei hen strydoedd a pharhaodd hyd ddiwedd rheolaeth Rhufain."),
    url="https://coflein.gov.uk/en/sites/93470", lang="en")

CITES["g09-usk-civic"] = dict(
    short=("Usk Civic Society", "Cymdeithas Ddinesig Brynbuga"), t="Roman Usk",
    by=("Usk Civic Society", "Cymdeithas Ddinesig Brynbuga"),
    note=("The fortress of Burrium was built by the governor Didius Gallus in about AD 55; the warlike Silures of south "
          "Wales, according to Tacitus, could be ‘turned neither by brutality nor by clemency from pursuing war’.",
          "Codwyd caer Burrium gan y llywodraethwr Didius Gallus tua 55 OC; ni ellid troi Silwriaid rhyfelgar de Cymru, yn "
          "ôl Tacitus, ‘na thrwy greulondeb na thrwy drugaredd rhag dilyn rhyfel’."),
    url="https://uskcivicsociety.org.uk/roman-usk/", lang="en")

CITES["g09-beacon-bloom"] = dict(
    short=("Monmouthshire Beacon", "Monmouthshire Beacon"), t="Awards evening completes golden summer for Usk in Bloom",
    by=("Jake Chown, Monmouthshire Beacon, 9 November 2016", "Jake Chown, Monmouthshire Beacon, 9 Tachwedd 2016"),
    note=("At the 35th annual Usk in Bloom awards, the chairman praised everyone whose Wales in Bloom effort had brought a "
          "35th consecutive title and the highest points total for eight years.",
          "Yn 35ain seremoni wobrwyo flynyddol Usk in Bloom, canmolodd y cadeirydd bawb a fu’n rhan o ymdrech Cymru yn ei "
          "Blodau a ddaeth â’r 35ain teitl yn olynol a’r cyfanswm pwyntiau uchaf ers wyth mlynedd."),
    url="https://www.monmouthshirebeacon.co.uk/news/awards-evening-completes-golden-summer-for-usk-in-bloom-292547", lang="en")

# ---- Llanfihangel Crucorney, Caldicot, Newport ----
CITES["g09-cadw-crucorneychurch"] = dict(
    short=_CADW, t="Church of St Michael, Llanvihangel Crucorney, listed building 1943", by=_CADWBY,
    note=("There are signs of a Norman origin in the twelfth century in the west wall of the nave; the tower base and "
          "chancel may be of the thirteenth or fourteenth century. Listed as a historic church with surviving medieval "
          "fabric, including a good tower.",
          "Mae arwyddion o darddiad Normanaidd yn y ddeuddegfed ganrif ym mur gorllewinol corff yr eglwys; gall sylfaen y "
          "tŵr a’r gangell fod o’r drydedd neu’r bedwaredd ganrif ar ddeg. Rhestredig fel eglwys hanesyddol ac iddi "
          "wead canoloesol, gan gynnwys tŵr da."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1943", lang="en")

CITES["g09-llanvcourt"] = dict(
    short=("Llanvihangel Court", "Llys Llanfihangel"), t="Llanvihangel Court",
    by=("Llanvihangel Court", "Llanvihangel Court"),
    note=("In the time of Nicholas Arnold and his son John the Southern Annexe was built, in about 1673, with its "
          "magnificent staircase of yew; at the turn of the twentieth century the Bennetts restored the house to its Tudor "
          "appearance.",
          "Yng nghyfnod Nicholas Arnold a’i fab John codwyd yr Adain Ddeheuol, tua 1673, gyda’i grisiau gwych o bren ywen; "
          "ar droad yr ugeinfed ganrif adferodd teulu Bennett y tŷ i’w olwg Duduraidd."),
    url="https://www.llanvihangelcourt.com/", lang="en")

CITES["g09-coflein-caldicotlake"] = dict(
    short=("Coflein", "Coflein"), t="Caldicot Castle Lake, Caldicot (Excavation 1988-92) (NPRN 402110)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW)",
        "Comisiwn Brenhinol Henebion Cymru (CBHC)"),
    note=("Digging a small lake in the floodplain across the Nedern Brook from Caldicot Castle, investigated in 1988–92, "
          "revealed waterlogged prehistoric deposits; the earliest object was a fragment of a plank-sewn boat dated to about "
          "2,500 BC.",
          "Datgelodd cloddio llyn bach ar orlifdir dros nant Nedern o Gastell Cil-y-coed, a archwiliwyd yn 1988–92, "
          "ddyddodion cynhanesyddol dan ddŵr; y gwrthrych cynharaf oedd darn o gwch o estyll wedi’u gwnïo, a ddyddiwyd i "
          "tua 2,500 CC."),
    url="https://coflein.gov.uk/en/sites/402110", lang="en")

CITES["i-intarch-plankboats"] = dict(
    short=("Internet Archaeology", "Internet Archaeology"), t="Gary Robinson, ‘A Sea of Small Boats’: 3.2 Plank-built boats (Internet Archaeology 34)",
    by=("Gary Robinson, Bangor University", "Gary Robinson, Prifysgol Bangor"),
    note=("Table of dated sewn-plank boats from Britain: Caldicot 1, from the River Nedern, Gwent, 1870–1680 cal BC "
          "(Nayling and Caseldine 1997); Caldicot 2, c. 1000 cal BC (McGrail 1997).",
          "Tabl o gychod estyll wedi’u gwnïo o Brydain a ddyddiwyd: Caldicot 1, o afon Nedern, Gwent, 1870–1680 CC "
          "(Nayling a Caseldine 1997); Caldicot 2, tua 1000 CC (McGrail 1997)."),
    url="https://intarch.ac.uk/journal/issue34/2/3-2.html", lang="en")

CITES["g09-cadw-caldicot"] = dict(
    short=_CADW, t="Caldicot Castle, listed building 2006", by=_CADWBY,
    note=("Milo Fitzwalter, High Constable to King Stephen, first fortified the site in the early twelfth century; the keep "
          "was probably built by Humphrey de Bohun, who inherited in 1221; Thomas of Woodstock spent heavily in 1384–9, and the "
          "castle was complete in its medieval form by about 1389. J. R. Cobb, who had restored Pembroke and Manorbier, "
          "bought it in 1885 (Bradney says 1891) to restore as his home; the Cobbs lived there until 1963, when Chepstow "
          "Rural District Council bought it.",
          "Milo Fitzwalter, Prif Gwnstabl y Brenin Steffan, a gododd yr amddiffynfeydd cyntaf ar ddechrau’r ddeuddegfed "
          "ganrif; Humphrey de Bohun, a etifeddodd yn 1221, a gododd y gorthwr, mae’n debyg; gwariodd Thomas o Woodstock yn "
          "helaeth yn 1384–9, ac roedd y castell yn gyflawn yn ei ffurf ganoloesol erbyn tua 1389. Prynodd J. R. Cobb, a "
          "oedd wedi adfer Penfro a Maenorbŷr, ef yn 1885 (dywed Bradney 1891) i’w adfer yn gartref; bu’r Cobbiaid yno hyd "
          "1963, pan brynodd Cyngor Dosbarth Gwledig Cas-gwent ef."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2006", lang="en")

CITES["g09-newportship"] = dict(
    short=("Newport Medieval Ship", "Llong Ganoloesol Casnewydd"), t="Brief History of The Ship",
    by=("Friends of the Newport Ship", "Cyfeillion Llong Casnewydd"),
    note=("A fifteenth-century merchant ship unearthed in Newport in 2002 during work on the Riverfront arts centre: "
          "three-masted, over 30 metres long, able to carry about 200 tons. Its trees were felled in the late 1450s in the "
          "Basque Country; it came to Newport for repair about 1469 and was taken apart there.",
          "Llong fasnach o’r bymthegfed ganrif a ddatgelwyd yng Nghasnewydd yn 2002 yn ystod gwaith ar ganolfan gelfyddydau’r "
          "Riverfront: tri hwylbren, dros 30 metr o hyd, yn gallu cario tua 200 tunnell. Torrwyd ei choed ddiwedd y 1450au "
          "yng Ngwlad y Basg; daeth i Gasnewydd i’w thrwsio tua 1469 a’i datgymalu yno."),
    url="https://www.newportship.org/brief-history-of-the-ship", lang="en")

CITES["g09-cadw-transporter"] = dict(
    short=_CADW, t="Transporter Bridge, Newport, listed building 3076", by=_CADWBY,
    note=("Opened 12 September 1906; engineers R. H. Haynes, Newport’s Borough Engineer, and Ferdinand Arnodin. About 72 m "
          "high with a clear span of 196 m, so that tall-masted ships could pass. Graded I as the finest and largest "
          "transporter bridge in Great Britain.",
          "Agorwyd 12 Medi 1906; y peirianwyr oedd R. H. Haynes, Peiriannydd Bwrdeistref Casnewydd, a Ferdinand Arnodin. "
          "Tua 72 m o uchder gyda rhychwant clir o 196 m, er mwyn i longau â hwylbrenni uchel fynd heibio. Gradd I fel y "
          "bont gludo orau a mwyaf ym Mhrydain Fawr."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=3076", lang="en")

CITES["g09-newportpast-docks"] = dict(
    short=("Newport Past", "Newport Past"), t="The Construction of the Alexandra Docks 1865 - 1914",
    by=("Peter Brown, Newport’s Maritime History, 2024", "Peter Brown, Newport’s Maritime History, 2024"),
    note=("The Alexandra Dock opened on 13 April 1875 in the presence of 40,000 people. After 1883 Newport ranked fourth in "
          "the kingdom for coastal coal exports, and by the time the South Dock was completed in December 1892 it had risen "
          "to third.",
          "Agorodd Doc Alexandra ar 13 Ebrill 1875 o flaen 40,000 o bobl. Wedi 1883 Casnewydd oedd y pedwerydd porthladd "
          "yn y deyrnas am allforio glo ar hyd yr arfordir, ac erbyn cwblhau’r Doc De ym mis Rhagfyr 1892 roedd wedi codi "
          "i’r trydydd."),
    url="https://www.newportpast.com/maritime/10alexandra_docks.php", lang="en")

CITES["g09-bbc-stasaph"] = dict(
    short=_BBC, t="St Asaph in north Wales named Diamond Jubilee city",
    by=("BBC News, March 2012", "BBC News, Mawrth 2012"),
    note=("Reporting St Asaph’s new city status, the BBC notes that the last civic honours competition was held in 2002, "
          "for the Golden Jubilee, when Newport was made a city.",
          "Wrth adrodd am statws dinas newydd Llanelwy, noda’r BBC mai yn 2002 y cynhaliwyd y gystadleuaeth anrhydeddau "
          "dinesig ddiwethaf, ar gyfer y Jiwbilî Aur, pan wnaed Casnewydd yn ddinas."),
    url="https://www.bbc.co.uk/news/uk-wales-north-east-wales-17365580", lang="en")


# ---- round 3: the last fetched pages ----
CITES["g09-coflein-penydarren"] = dict(
    short=("Coflein", "Coflein"), t="Penydarren Roman Military Settlement (NPRN 301352)",
    by=("John Wiles, Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 2004",
        "John Wiles, Comisiwn Brenhinol Henebion Cymru (CBHC), 2004"),
    note=("An auxiliary fort of about 2.3 hectares on a steep-sided ridge above the floor of the Taf valley, which probably held "
          "a garrison of at least 500; its pottery fits a foundation in the Flavian period, lasting until about AD 140. Roman "
          "remains were first found when Penydarren House was built in 1786.",
          "Caer gynorthwyol o tua 2.3 hectar ar grib serth uwchlaw llawr dyffryn Taf, a ddaliai, mae’n debyg, garsiwn o 500 o "
          "leiaf; mae ei chrochenwaith yn gweddu i’w sefydlu yn y cyfnod Fflafaidd a’i defnyddio hyd tua 140 OC. Cafwyd olion "
          "Rhufeinig gyntaf pan godwyd Tŷ Penydarren yn 1786."),
    url="https://coflein.gov.uk/en/sites/301352", lang="en")

CITES["g09-bbc-manics"] = dict(
    short=("BBC Wales Music", "BBC Cymru Cerddoriaeth"), t="Manic Street Preachers – Biography",
    by=("BBC Wales Music, last updated 17 November 2008", "BBC Wales Music, diweddarwyd ddiwethaf 17 Tachwedd 2008"),
    note=("The Manic Street Preachers came from Blackwood. Their album Everything Must Go, released on 20 May 1996, met critical "
          "acclaim, went double platinum and gave them four top ten singles: A Design For Life, the title track, Kevin Carter "
          "and Australia.",
          "O’r Coed-duon y daeth y Manic Street Preachers. Rhyddhawyd eu halbwm Everything Must Go ar 20 Mai 1996; cafodd "
          "ganmoliaeth fawr, aeth yn blatinwm dwbl a rhoi iddynt bedair sengl yn y deg uchaf: A Design For Life, y gân deitl, "
          "Kevin Carter ac Australia."),
    url="https://www.bbc.co.uk/wales/music/sites/manic-street-preachers/pages/biography.shtml", lang="en")

CITES["g09-wshof-jackson"] = dict(
    short=("Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru"), t="Colin Jackson",
    by=("Welsh Sports Hall of Fame (inducted 2005)", "Oriel Anfarwolion Chwaraeon Cymru (derbyniwyd 2005)"),
    note=("The Cardiff-born hurdler was world champion in 1993 and 1999 and held the 110 m hurdles world record (12.91 sec) from "
          "1993 to 2006. Among his records are Welsh all-comers’ marks of 13.51 sec set at Cwmbran in 1986 and again in 1987.",
          "Bu’r clwydwr o Gaerdydd yn bencampwr y byd yn 1993 ac 1999, a daliodd record y byd dros 110 m dros y clwydi (12.91 "
          "eiliad) o 1993 hyd 2006. Ymhlith ei recordiau mae recordiau agored Cymru o 13.51 eiliad a osododd yng Nghwmbrân yn "
          "1986 ac eto yn 1987."),
    url="https://welsh-sports-hall-of-fame.wales/hall-of-fame/colin-jackson/", lang="en")

CITES["g09-pcw-fourseasons"] = dict(
    short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Black and white photograph of the Four Seasons mosaic in situ",
    by=("Newport Museum and Art Gallery, on People’s Collection Wales", "Amgueddfa ac Oriel Gelf Casnewydd, ar Gasgliad y Werin Cymru"),
    note=("A photograph of the Caerwent Four Seasons mosaic in place in House 7 South, about 1901, from the Caerwent "
          "Exploration Fund Roman archive held by Newport Museum and Art Gallery.",
          "Ffotograff o frithwaith y Pedwar Tymor yng Nghaer-went yn ei le yn Nhŷ 7 De, tua 1901, o archif Rufeinig Cronfa "
          "Archwilio Caer-went sydd gan Amgueddfa ac Oriel Gelf Casnewydd."),
    url="https://www.peoplescollection.wales/items/1544701", lang="en")

CITES["g09-mw-buckle"] = dict(
    short=_MW, t="A Roman belt-buckle that escaped the Edwardians", by=("Evan Chapman, Museum Wales, 14 September 2010", "Evan Chapman, Amgueddfa Cymru, 14 Medi 2010"),
    note=("The forum-basilica at Caerwent was first dug early in the twentieth century; when Museum staff dug it again they "
          "found items that had been overlooked, among them a late fourth-century copper-alloy belt-buckle with dolphins’ and "
          "horses’ heads and what may be peacocks.",
          "Cloddiwyd y fforwm-basilica yng Nghaer-went gyntaf yn gynnar yn yr ugeinfed ganrif; pan gloddiodd staff yr Amgueddfa "
          "yno eto cawsant bethau a fethwyd, yn eu plith fwcl gwregys aloi copr o ddiwedd y bedwaredd ganrif â phennau dolffiniaid "
          "a cheffylau ac, efallai, beunod."),
    url="https://museum.wales/blog/1120/A-Roman-belt-buckle-that-escaped-the-Edwardians/", lang="en")

CITES["g09-monwales-usk"] = dict(
    short=("Monastic Wales", "Cymru Fynachaidd"), t="Usk (Priory)",
    by=("Monastic Wales", "Monastic Wales"),
    note=("Richard de Clare settled Benedictine nuns at Usk before 1135. The priory of St Mary was famed for its shrine of St "
          "Radegund, a popular pilgrim site; it was dissolved on 29 August 1536, and since then the nave and north aisle of the "
          "priory church have served as the parish church.",
          "Gosododd Richard de Clare leianod Benedictaidd ym Mrynbuga cyn 1135. Roedd priordy’r Santes Fair yn enwog am ei "
          "greirfa i’r Santes Radegund, cyrchfan boblogaidd i bererinion; fe’i diddymwyd ar 29 Awst 1536, ac ers hynny mae "
          "corff ac eil ogleddol eglwys y priordy wedi gwasanaethu’n eglwys blwyf."),
    url="https://monasticwales.org/site/40", lang="en")

CITES["g09-cadw-lowerwireworks"] = dict(
    short=_CADW, t="Lower or Abbey Wireworks, Tintern, scheduled monument 3779", by=_CADWBY,
    note=("The first water-powered wire-drawing works in Britain, established in 1566. From 1568 to 1631 it was taken over by "
          "the Society of Mineral and Battery Works, who built a series of water-power sites up the Angiddy valley; wire was "
          "made here until about 1900.",
          "Y gwaith tynnu gwifren cyntaf ym Mhrydain a yrrid gan ddŵr, a sefydlwyd yn 1566. O 1568 hyd 1631 fe’i cymerwyd gan "
          "Gymdeithas y Mwynau a’r Gwaith Curo, a gododd gyfres o safleoedd pŵer dŵr i fyny cwm Angiddy; gwnaed gwifren yma "
          "hyd tua 1900."),
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=3779", lang="en")

CITES["g09-wvg-wireworks"] = dict(
    short=("Wye Valley Greenway", "Wye Valley Greenway"), t="Wireworks: History of the Wye Valley Railway",
    by=("Wye Valley Greenway", "Wye Valley Greenway"),
    note=("The first wire mill in Great Britain was set up in the Anghiddy valley above Tintern in about 1568, with furnaces and "
          "forges supplying the iron; it is said that by 1597 some 5,000 workers around the country made goods from Tintern wire. "
          "The Wireworks branch and its bridge over the Wye were built from 5 June 1874 to 6 August 1875, but could not be used "
          "until the main line was finished in October 1876.",
          "Sefydlwyd y felin wifren gyntaf ym Mhrydain Fawr yng nghwm Angiddy uwchlaw Tyndyrn tua 1568, gyda ffwrneisi a "
          "gefeiliau’n cyflenwi’r haearn; dywedir bod tua 5,000 o weithwyr ledled y wlad erbyn 1597 yn gwneud nwyddau o wifren "
          "Tyndyrn. Codwyd cangen y Gwaith Gwifrau a’i phont dros afon Gwy o 5 Mehefin 1874 hyd 6 Awst 1875, ond ni ellid ei "
          "defnyddio nes gorffen y brif lein ym mis Hydref 1876."),
    url="https://www.wyevalleygreenway.org/wireworks", lang="en")

CITES["g09-monlife-station"] = dict(
    short=("MonLife", "MonLife"), t="Old Station, Tintern",
    by=("MonLife, Monmouthshire County Council", "MonLife, Cyngor Sir Fynwy"),
    note=("The Old Station at Tintern is one of the area’s top visitor centres, with restored railway carriages full of local "
          "information and history, and a video on the history of the Wye Valley Railway.",
          "Mae’r Hen Orsaf yn Nhyndyrn yn un o ganolfannau ymwelwyr gorau’r ardal, gyda cherbydau rheilffordd wedi’u hadfer yn "
          "llawn gwybodaeth a hanes lleol, a fideo am hanes Rheilffordd Dyffryn Gwy."),
    url="https://www.monlife.co.uk/heritage/old-station-tintern/", lang="en")

CITES["g09-bbc-llanthonysecunda"] = dict(
    short=_BBC, t="Llanthony Secunda Manor",
    by=("Ron Lapthorn, BBC South East Wales, 5 December 2005 (archived)", "Ron Lapthorn, BBC De-ddwyrain Cymru, 5 Rhagfyr 2005 (archif)"),
    note=("Milo FitzWalter, who held the manor of Caldicot in the reign of the Empress Maud, endowed the new priory of Llanthony "
          "at Gloucester with land at Caldicot, where the monks built the first manor house and farmed until 1536. The Royal "
          "Commission called its features ‘almost unparalleled and of great importance architecturally’.",
          "Rhoddodd Milo FitzWalter, a ddaliai faenor Cil-y-coed yn nheyrnasiad yr Ymerodres Matilda, dir yng Nghil-y-coed i "
          "briordy newydd Llanddewi Nant Hodni yng Nghaerloyw, lle cododd y mynaich y maenordy cyntaf a ffermio hyd 1536. "
          "Galwodd y Comisiwn Brenhinol ei nodweddion bron yn ddigymar ac o bwys pensaernïol mawr."),
    url="https://web.archive.org/web/20081206133040/http://www.bbc.co.uk/wales/southeast/sites/caldicot/pages/article_rlapthorn.shtml",
    lang="en")

CITES["g09-brook-wroth"] = dict(
    short=("Brook, Lives of the Puritans", "Brook, Lives of the Puritans"), t="Mr. Wroth",
    by=("Benjamin Brook, The Lives of the Puritans, volume 2", "Benjamin Brook, The Lives of the Puritans, cyfrol 2"),
    note=("Once given to mirth and music, Wroth brought a new violin to a feast for a neighbour coming home from a lawsuit won "
          "in London; when news came that the man had died on the road, Wroth cast away his violin and fell on his knees in "
          "prayer, and from then on was a changed man and a faithful preacher. People would go from Bristol to hear him "
          "preach in his own country, and he died about the beginning of 1642.",
          "Bu Wroth unwaith yn hoff o hwyl a cherddoriaeth, a daeth â ffidil newydd i wledd i gymydog a ddôi adref wedi ennill "
          "achos cyfraith yn Llundain; pan ddaeth newydd fod y gŵr wedi marw ar y ffordd, taflodd Wroth ei ffidil o’r neilltu "
          "a syrthio ar ei liniau mewn gweddi, ac o hynny ymlaen bu’n ddyn newydd ac yn bregethwr ffyddlon. Âi pobl o Fryste i’w "
          "glywed yn pregethu yn ei wlad ei hun, a bu farw tua dechrau 1642."),
    url="https://www.biblestudytools.com/history/brook-lives-puritans-vol-2/mr-wroth.html", lang="en")

CITES["g09-rees-tathan"] = dict(
    short=("Life of St Tathan", "Buchedd Sant Tathan"), t="Lives of the Cambro British Saints: Life of Saint Tathan, and notes",
    by=("W. J. Rees (ed. and trans.), Welsh MSS Society, Llandovery, 1853", "W. J. Rees (gol. a chyf.), Cymdeithas Llawysgrifau Cymreig, Llanymddyfri, 1853"),
    note=("The Life of St Tathan tells of the maiden Machuta, who kept the saint’s sheep and was beheaded by two thieving "
          "brothers for a fat ram; Tathan founded a church on the place of her martyrdom and had her buried in the church at "
          "Caerwent. Rees’s notes say Llanvaches is called Llandathan in the records, and takes its other name from Maches, "
          "virgin and martyr, sister of St Cadog, probably the Machuta of the Life.",
          "Mae Buchedd Sant Tathan yn adrodd am y forwyn Machuta, a gadwai ddefaid y sant ac a dorrwyd ei phen gan ddau frawd o "
          "ladron er mwyn hwrdd tew; sefydlodd Tathan eglwys ar fan ei merthyrdod a’i chladdu yn eglwys Caer-went. Dywed nodiadau "
          "Rees mai Llandathan yw enw Llanfaches yn y cofnodion, a’i bod yn cael ei henw arall o Faches, morwyn a merthyr, "
          "chwaer Sant Cadog, sef Machuta’r Fuchedd, mae’n debyg."),
    url="https://archive.org/stream/livesofthecambro00reesuoft/livesofthecambro00reesuoft_djvu.txt", lang="en")

CITES["g09-gerald-caerleon"] = dict(
    short=("Gerald of Wales", "Gerallt Gymro"),
    t="The Itinerary through Wales, book I, chapter V: Of the progress by the castle of Usk and Caerleon (Everyman edition, translated by Sir Richard Colt Hoare)",
    by=("Gerald of Wales (Giraldus Cambrensis), journey of 1188", "Gerallt Gymro (Giraldus Cambrensis), taith 1188"),
    note=("Gerald passed through Caerleon, the city of the legions, and describes its Roman palaces, tower, hot baths, temples "
          "and theatres within fine walls; Julius and Aaron were buried there, and “the Roman ambassadors here received their "
          "audience at the court of the great king Arthur”.",
          "Teithiodd Gerallt drwy Gaerllion, dinas y llengoedd, a disgrifio’i phlasau Rhufeinig, ei thŵr, ei baddonau poeth, "
          "ei themlau a’i theatrau o fewn muriau cain; claddwyd Iŵl ac Aaron yno, ac yno y derbyniodd llysgenhadon Rhufain "
          "wrandawiad yn llys y brenin mawr Arthur."),
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt", lang="en")

CITES["g09-gerald-llanthony"] = dict(
    short=("Gerald of Wales", "Gerallt Gymro"),
    t="The Itinerary through Wales, book I, chapter III: Ewyas and Llanthoni (Everyman edition, translated by Sir Richard Colt Hoare)",
    by=("Gerald of Wales (Giraldus Cambrensis), journey of 1188", "Gerallt Gymro (Giraldus Cambrensis), taith 1188"),
    note=("In the deep vale of Ewyas, encircled by lofty mountains, stands the church of St John the Baptist, on the very spot "
          "where the humble chapel of David, decorated only with moss and ivy, had stood; the place, Landewi Nanthodeni, was "
          "first found by William, a knight, and his companion Ervistus, a priest, and its ‘cloister of mountains’ was praised "
          "before the king.",
          "Yn nyffryn dwfn Euas, wedi’i amgylchynu gan fynyddoedd uchel, saif eglwys Ioan Fedyddiwr, ar yr union fan lle safai "
          "capel diymhongar Dewi, wedi’i addurno â mwsogl ac eiddew yn unig; William, marchog, a’i gydymaith Ervistus, offeiriad, "
          "a gafodd y lle gyntaf, Llanddewi Nant Hodni, a chanmolwyd ei ‘glas o fynyddoedd’ gerbron y brenin."),
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt", lang="en")

CITES["g09-guardian-capel"] = dict(
    short=("The Guardian", "The Guardian"), t="A spiritual journey",
    by=("Ben Mallalieu, The Guardian, 3 May 2006", "Ben Mallalieu, The Guardian, 3 Mai 2006"),
    note=("The monastery and chapel at Capel-y-ffin were built in 1870 by Joseph Leycester Lyne, Father Ignatius; every "
          "August a pilgrimage, the only Marian pilgrimage in the Anglican calendar, follows the route of the vision seen there "
          "by three boys; in 1924 the monastery was sold to a religious community led by the artist, stonemason and writer "
          "Eric Gill.",
          "Codwyd y fynachlog a’r capel yng Nghapel-y-ffin yn 1870 gan Joseph Leycester Lyne, y Tad Ignatius; bob mis Awst mae "
          "pererindod, yr unig bererindod Fair yng nghalendr yr Eglwys Anglicanaidd, yn dilyn llwybr y weledigaeth a welodd "
          "tri bachgen yno; yn 1924 gwerthwyd y fynachlog i gymuned grefyddol dan arweiniad yr artist, y saer maen a’r awdur "
          "Eric Gill."),
    url="https://www.theguardian.com/travel/2006/may/03/unitedkingdom.onlocationfilminspiredtravel.culturaltrips", lang="en")
