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
          "Yn OC 75 cododd y Rhufeiniaid gaer y lleng yng Nghaerllion. Mae Amgueddfa Lleng Rufeinig Cymru yno’n adrodd beth "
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
          "that is Chepstow, was granted to Gilbert de Clare; it passed to William Marshal in 1175, who added the "
          "twin-towered gatehouse, and under the Marshals the town grew wealthy as a busy port.",
          "Saif Cas-gwent ar dro yn afon Gwy ger ei chymer â Hafren, ac mae’r afon yn llifo mewn hanner cylch o gwmpas y dref "
          "a’r castell. Mae teils Rhufeinig wedi eu hailddefnyddio yn Nhŵr Mawr y castell. Yn 1115 rhoddwyd Arglwyddiaeth "
          "Striguil, sef Cas-gwent, i Gilbert de Clare; aeth i William Marshal yn 1175, a ychwanegodd y porthdy dau dŵr, a "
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
          "ransacked the church of St Woolos in 1063.",
          "Mae’n ymddangos mai ar ben Stow Hill yr oedd yr anheddiad cyntaf a arweiniodd at Gasnewydd heddiw, lle, yn ôl "
          "traddodiad, y sefydlodd Sant Gwynllyw eglwys yn y bumed neu’r chweched ganrif; dywedir i Harold Godwinson "
          "ysbeilio eglwys Gwynllyw yn 1063."),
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
          "David Davies o Flaengwawr, a suddodd y pyllau, neu gan ei brif ariannydd Delta Davies. Trawyd wythïen y Pedair "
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
          "defensive wall round it; hence it was called Caer Ffili”.",
          "Ar Gaerffili: mae barn yn amrywio am darddiad ‘phily’, ond mae Morgan yn tueddu at Ffili, mab Cenydd. Sefydlodd "
          "Cenydd athrofa yma, a phan symudodd i Benrhyn Gŵyr gadawodd hi yng ngofal ei fab Ffili, a gododd gaer neu fur "
          "amddiffynnol o’i chwmpas; dyna pam y’i galwyd yn Gaer Ffili."),
    url="https://archive.org/stream/handbookoriginp00morggoog/handbookoriginp00morggoog_djvu.txt", lang="en")

CITES["g09-morgan-placenames"] = dict(
    short=("Morgan, Place-names (1912)", "Morgan, Enwau lleoedd (1912)"), t="The Place-names of Wales",
    by=("Thomas Morgan, 2nd edition, Newport, 1912", "Thomas Morgan, ail argraffiad, Casnewydd, 1912"),
    note=("Places in Wales were often named after people: “Brecon was called after Brychan … Merthyr Tydfil after Tydfil, "
          "Brychan’s daughter”.",
          "Enwyd lleoedd yng Nghymru yn aml ar ôl pobl: Brycheiniog ar ôl Brychan, a Merthyr Tudful ar ôl Tudful, merch "
          "Brychan."),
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
          "1845 it employed 7,300 people and its 18 furnaces made 89,000 tonnes of iron a year. The Goat Mill, a powerful new "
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
