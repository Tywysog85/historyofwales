"""More for the town pages still under a three-minute read (Ifan, 18 November 2026). Loaded by src/town_long.py."""
CITES = {}
ADD = {}

MORGAN = ("Thomas Morgan, Handbook of the Origin of Place-Names in Wales and Monmouthshire (1912), Internet Archive",
          "Thomas Morgan, Handbook of the Origin of Place-Names in Wales and Monmouthshire (1912), Internet Archive")
MORGAN_URL = "https://archive.org/stream/cu31924028086621/cu31924028086621_djvu.txt"
DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
CADW_LB = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
COFLEIN = ("Coflein, Royal Commission on the Ancient and Historical Monuments of Wales",
           "Coflein, Comisiwn Brenhinol Henebion Cymru")
NMRS = ("Northern Mine Research Society, Coal Mining in the British Isles", "Northern Mine Research Society, Coal Mining in the British Isles")
RCT = ("Rhondda Cynon Taf County Borough Council, Heritage Trail", "Cyngor Bwrdeistref Sirol Rhondda Cynon Taf, Llwybr Treftadaeth")

# ---------------------------------------------------------------- Treharris
ADD["town-treharris"] = dict(en=[
    "## Sinking the pit",
    "Sinking began in February 1873. The two shafts, sixty yards apart and eighteen feet across, cost £300,000 and took 168 men, seven of whom were killed in the work. More than 200 yards of Pennant rock had to be cut through, and the Cornish pumping engine that kept the shafts dry was the largest in South Wales. At the end of June 1879 the prized Four Feet seam was won at 698 yards, more than twice the usual depth of the pits around, and the coal proved 5 feet 10 inches thick.[[cite:g09-nmrs-deepnav]]",
    "## A new town",
    "Treharris was then “a small but fast-increasing district”, ten minutes’ walk from Quaker’s Yard station. The colliery company planned from 250 to 500 houses, and a local contractor, D. E. Jones, built a hotel on land leased from it; his daughter, Martha Jane Jones, cut the first sod amid cheers from the workmen. By 1896 the pit gave work to 1,513 men underground and 333 on the surface, and in 1905 there were 150 horses below ground.[[cite:g09-nmrs-deepnav]]",
    "## The pithead baths",
    "Miss Davies of Llandinam opened the baths in 1916. Each miner’s change of clothes hung from the ceiling on a chain padlocked to the benches, and he wore the key around his neck. New baths opened in 1933 for 1,824 men, each with two lockers, one for clean clothes and one for pit clothes, and a councillor at the opening said that the baths stood for cleaner homes and a higher standard of life.[[cite:g09-coflein-deepnav,g09-nmrs-deepnav]]",
    "## A stone tree and a hundred years",
    "In 1925 men following the Six Feet seam found a fossil tree still standing upright, fifteen feet long, and it was given to the National Museum of Wales. In 1976 Crown Prince Akihito of Japan, later its emperor, went underground here. The pit marked its hundredth year in 1979 with a medal and an open day for 2,000 visitors, and in May 1981 its 780 men set a record of 9,750 tonnes of coal in a single week.[[cite:g09-nmrs-deepnav]]",
], cy=[
    "## Suddo’r pwll",
    "Dechreuwyd suddo ym mis Chwefror 1873. Costiodd y ddwy siafft, drigain llath oddi wrth ei gilydd a deunaw troedfedd ar draws, £300,000, a bu 168 o ddynion wrth y gwaith, a lladdwyd saith ohonynt. Bu’n rhaid torri trwy dros 200 llath o garreg Pennant, a’r injan bwmpio Gernywaidd a gadwai’r siafftiau’n sych oedd y fwyaf yn Ne Cymru. Ddiwedd Mehefin 1879 cyrhaeddwyd y wythïen Pedair Troedfedd werthfawr ar 698 llath, dros ddwywaith dyfnder arferol pyllau’r ardal, ac roedd y glo yn 5 troedfedd 10 modfedd o drwch.[[cite:g09-nmrs-deepnav]]",
    "## Tref newydd",
    "Roedd Treharris bryd hynny yn “ardal fechan ond yn tyfu’n gyflym”, ddeng munud o gerdded o orsaf Mynwent y Crynwyr. Bwriadai’r cwmni glo godi rhwng 250 a 500 o dai, ac adeiladodd contractwr lleol, D. E. Jones, westy ar dir a brydlesodd gan y cwmni; torrodd ei ferch, Martha Jane Jones, y dywarchen gyntaf i fonllefau’r gweithwyr. Erbyn 1896 roedd 1,513 o ddynion yn gweithio dan y ddaear a 333 ar yr wyneb, ac yn 1905 roedd 150 o geffylau dan ddaear.[[cite:g09-nmrs-deepnav]]",
    "## Y baddonau pen pwll",
    "Agorwyd y baddonau yn 1916 gan Miss Davies o Landinam. Roedd dillad newid pob glöwr yn hongian o’r nenfwd ar gadwyn wedi’i chloi wrth y meinciau, a gwisgai’r glöwr yr allwedd am ei wddf. Agorodd baddonau newydd yn 1933 i 1,824 o ddynion, a dau locer i bob un, un i’r dillad glân ac un i ddillad y pwll, a dywedodd cynghorydd yn yr agoriad fod y baddonau’n golygu cartrefi glanach a byw gwell.[[cite:g09-coflein-deepnav,g09-nmrs-deepnav]]",
    "## Coeden o garreg a chan mlynedd",
    "Yn 1925 daeth dynion a ddilynai’r wythïen Chwe Throedfedd ar draws coeden ffosil yn dal i sefyll yn syth, pymtheg troedfedd o hyd, a rhoddwyd hi i Amgueddfa Genedlaethol Cymru. Yn 1976 aeth Tywysog Coronog Japan, Akihito, ymerawdwr yn ddiweddarach, dan ddaear yma. Dathlodd y pwll ei ganmlwyddiant yn 1979 â medal a diwrnod agored i 2,000 o ymwelwyr, ac ym mis Mai 1981 gosododd ei 780 o ddynion record o 9,750 tunnell o lo mewn un wythnos.[[cite:g09-nmrs-deepnav]]",
])

# ---------------------------------------------------------------- Pontarddulais
CITES["t3c-morgan-pontarddulais"] = dict(short=("Morgan, Place-Names", "Morgan, Enwau Lleoedd"), t="Pontarddulais; Dowlais", by=MORGAN,
    note=("Pontarddulais is “the bridge on the river Dulais or Dulas”; of Dulais some say du, black, and dais, a little rivulet, others a corruption of dwylais, two brooks; Morgan offers du, black, and glas, blue, for the livid water, and notes at least five rivers called Dulas in Wales, with Douglas in Scotland, Ireland and the Isle of Man.",
          "Pontarddulais yw “y bont ar afon Dulais neu Dulas”; o Dulais dywed rhai du a dais, nant fechan, eraill mai llygriad o dwylais, dwy nant, yw; cynigia Morgan du a glas, am y dŵr glasddu, a noda o leiaf bum afon o’r enw Dulas yng Nghymru, a Douglas yn yr Alban, Iwerddon ac Ynys Manaw."),
    url=MORGAN_URL, lang="en")
CITES["t3c-mw-bontfawr"] = dict(short=("Museum Wales", "Amgueddfa Cymru"), t="Pontarddulais, plan (item 46.39)",
    by=("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
    note=("A plan and north elevation of the bridge, headed “Y Bont Fawr – Pontarddulais”, dated 1945, kept in the museum’s industry collection.",
          "Cynllun a golwg ogleddol o’r bont, dan y pennawd “Y Bont Fawr – Pontarddulais”, dyddiedig 1945, yng nghasgliad diwydiant yr amgueddfa."),
    url="https://museum.wales/collections/online/object/06a752ed-102b-3fb6-8dcb-50a2820e33ae", lang="en")
CITES["t3c-dwb-gwynfor"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="EVANS, GWYNFOR RICHARD (1912-2005), Welsh nationalist and politician",
    by=("Cynog Dafis, Dictionary of Welsh Biography, National Library of Wales", "Cynog Dafis, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("In February 1962 Saunders Lewis gave his radio lecture Tynged yr Iaith, calling for an organised campaign of direct action for official status for Welsh; the result was the setting up of Cymdeithas yr Iaith Gymraeg at the fringe of Plaid Cymru’s Pontarddulais conference in August 1962, where Gwynfor also held the presidency against a challenge.",
          "Ym mis Chwefror 1962 traddododd Saunders Lewis ei ddarlith radio Tynged yr Iaith, yn galw am ymgyrch drefnus o weithredu uniongyrchol dros statws swyddogol i’r Gymraeg; y canlyniad oedd sefydlu Cymdeithas yr Iaith Gymraeg ar ymylon cynhadledd Plaid Cymru ym Mhontarddulais ym mis Awst 1962, lle cadwodd Gwynfor hefyd y llywyddiaeth yn wyneb her."),
    url="https://biography.wales/article/s10-EVAN-RIC-1912", lang="en")
CITES["t3c-bbc-bolgoed"] = dict(short=("BBC South West Wales", "BBC De Orllewin Cymru"), t="Pontarddulais – Rebecca Riots – Part 2",
    by=("Ivor Griffiths, BBC South West Wales (archived)", "Ivor Griffiths, BBC De Orllewin Cymru (archifwyd)"),
    note=("The movement spilled over into West Glamorgan at midnight on 6 July 1843, when about two hundred men attacked and destroyed the Bolgoed tollgate near the Fountain Inn on the outskirts of Pontarddulais; the ‘Rebecca’ leading them was Daniel Lewis the weaver, who wrote poetry under the bardic name ‘Petrys Bach’; the Chief Constable of Glamorgan, Charles Frederick Napier, came the next morning and went from cottage to cottage and farm to farm asking questions, but obtained little or no information.",
          "Lledodd y mudiad i Orllewin Morgannwg am hanner nos ar 6 Gorffennaf 1843, pan ymosododd tua dau gant o ddynion ar dollborth Bolgoed ger Tafarn y Fountain ar gyrion Pontarddulais a’i dinistrio; y ‘Becca’ a’u harweiniai oedd Daniel Lewis y gwehydd, a ysgrifennai farddoniaeth dan yr enw barddol ‘Petrys Bach’; daeth Prif Gwnstabl Morgannwg, Charles Frederick Napier, y bore wedyn a mynd o fwthyn i fwthyn ac o fferm i fferm yn holi, ond cafodd fawr ddim gwybodaeth, os dim."),
    url="https://web.archive.org/web/2010/http://www.bbc.co.uk/wales/southwest/sites/pontarddulais/pages/rebecca_riots2.shtml", lang="en")

ADD["town-pontarddulais"] = dict(en=[
    "## The name",
    "Pontarddulais is “the bridge on the river Dulais”. Thomas Morgan, who gathered the meanings of Welsh place-names, read Dulais as du, black, and glas, blue: dark, deep-coloured water. He counted at least five rivers called Dulas in Wales, and found the same name as Douglas in Scotland, Ireland and the Isle of Man.[[cite:t3c-morgan-pontarddulais]]",
    "## Y Bont Fawr",
    "The bridge that gave the town its name is still called Y Bont Fawr, the Great Bridge. The National Museum of Wales keeps a plan and north elevation of “Y Bont Fawr – Pontarddulais” drawn in 1945, and at The National Archives in Kew the Ministry of Transport’s file on its rebuilding holds ten photographs of Glamorgan County Council building the new bridge in the 1930s.[[cite:t3c-mw-bontfawr,g08-tna-pontbridge]]",
    "## Tynged yr Iaith",
    "The road to Pontarddulais began with a radio lecture. In February 1962 Saunders Lewis broadcast Tynged yr Iaith, The Fate of the Language, calling for an organised campaign of direct action to win official status for Welsh. The answer came in August that year at Plaid Cymru’s conference in Pontarddulais, where Cymdeithas yr Iaith Gymraeg was set up at the fringe of the meeting; at the same conference Gwynfor Evans was kept as the party’s president.[[cite:t3c-dwb-gwynfor]]",
    "## Rebecca at Bolgoed",
    "It was here that the Rebecca movement first spilled over into West Glamorgan. At midnight on 6 July 1843 about two hundred men fell on the Bolgoed tollgate, near the Fountain Inn on the edge of Pontarddulais, and destroyed it. Their ‘Rebecca’ was Daniel Lewis, a weaver who wrote poetry under the bardic name Petrys Bach. The next morning the Chief Constable of Glamorgan came and went from cottage to cottage and farm to farm, but the people told him little or nothing.[[cite:t3c-bbc-bolgoed]]",
], cy=[
    "## Yr enw",
    "Ystyr Pontarddulais yw “y bont ar afon Dulais”. Darllenai Thomas Morgan, a gasglodd ystyron enwau lleoedd Cymru, Dulais fel du a glas: dŵr tywyll, dwfn ei liw. Cyfrifodd o leiaf bum afon o’r enw Dulas yng Nghymru, a chafodd yr un enw, Douglas, yn yr Alban, Iwerddon ac Ynys Manaw.[[cite:t3c-morgan-pontarddulais]]",
    "## Y Bont Fawr",
    "Y Bont Fawr yw enw’r bont a roddodd ei henw i’r dref o hyd. Mae Amgueddfa Genedlaethol Cymru yn cadw cynllun a golwg ogleddol o “Y Bont Fawr – Pontarddulais” a dynnwyd yn 1945, ac yn yr Archifau Cenedlaethol yn Kew mae ffeil y Weinyddiaeth Drafnidiaeth ar ei hailadeiladu yn cynnwys deg ffotograff o Gyngor Sir Morgannwg yn codi’r bont newydd yn yr 1930au.[[cite:t3c-mw-bontfawr,g08-tna-pontbridge]]",
    "## Tynged yr Iaith",
    "Darlith radio a arweiniodd at Bontarddulais. Ym mis Chwefror 1962 darlledodd Saunders Lewis Tynged yr Iaith, yn galw am ymgyrch drefnus o weithredu uniongyrchol i ennill statws swyddogol i’r Gymraeg. Daeth yr ateb ym mis Awst y flwyddyn honno yng nghynhadledd Plaid Cymru ym Mhontarddulais, lle sefydlwyd Cymdeithas yr Iaith Gymraeg ar ymylon y cyfarfod; yn yr un gynhadledd cadwyd Gwynfor Evans yn llywydd y blaid.[[cite:t3c-dwb-gwynfor]]",
    "## Becca ym Molgoed",
    "Yma y lledodd mudiad Becca gyntaf i Orllewin Morgannwg. Am hanner nos ar 6 Gorffennaf 1843 ymosododd tua dau gant o ddynion ar dollborth Bolgoed, ger Tafarn y Fountain ar gyrion Pontarddulais, a’i dinistrio. Eu ‘Becca’ oedd Daniel Lewis, gwehydd a ysgrifennai farddoniaeth dan yr enw barddol Petrys Bach. Fore trannoeth daeth Prif Gwnstabl Morgannwg a mynd o fwthyn i fwthyn ac o fferm i fferm, ond ychydig neu ddim a ddywedodd y bobl wrtho.[[cite:t3c-bbc-bolgoed]]",
])

# the National Eisteddfod's own list of the places it has visited (used on several pages below)
CITES["t3c-eisteddfod-places"] = dict(short=("National Eisteddfod", "Eisteddfod Genedlaethol"), t="Previous Eisteddfodau",
    by=("Eisteddfod Genedlaethol Cymru", "Eisteddfod Genedlaethol Cymru"),
    note=("The Eisteddfod’s own list of the places it has visited, among them Aberdare 1885 and 1956, Mountain Ash 1905, 1940 (by radio) and 1946, Abergavenny 1913 and 2016, Neath 1918, 1934 and 1994, Barry 1920 and 1968, Pontypool 1924, Treorchy 1928, Aberavon 1932 and 1966, Bridgend 1948, Caerphilly 1950, Ebbw Vale 1958 and 2010.",
          "Rhestr yr Eisteddfod ei hun o’r lleoedd y bu ynddynt, yn eu plith Aberdâr 1885 ac 1956, Aberpennar 1905, 1940 (ar y radio) ac 1946, y Fenni 1913 a 2016, Castell-nedd 1918, 1934 ac 1994, y Barri 1920 ac 1968, Pont-y-pŵl 1924, Treorci 1928, Aberafan 1932 ac 1966, Pen-y-bont ar Ogwr 1948, Caerffili 1950, Glynebwy 1958 a 2010."),
    url="https://eisteddfod.wales/node/1428", lang="en")

# ---------------------------------------------------------------- Ebbw Vale
ADD["town-ebbw-vale"] = dict(en=[
    "## A century and more of steel",
    "The Harford family owned the works from 1796 to 1844, the years when its rails went out to the first railways. When the old works closed in 1929 the town did not give up: in 1936–38 Britain’s first steel strip mill rose on the site, and in 1947 Ebbw Vale put in the first electrolytic tinplating line in Europe. Steel was made and finished here until the works closed in 2002.[[cite:g09-mw-ebbwvale]]",
    "## Thomas Richards",
    "Thomas Richards was born at Beaufort, Ebbw Vale, on 8 June 1859 and went to work in a colliery at twelve. When the South Wales Miners’ Federation was formed in 1898 he became its secretary and held the post for the rest of his life. He sat in Parliament for West Monmouthshire from 1904 and for Ebbw Vale from 1918 to 1920, became a Privy Councillor in 1918, and from 1929 to 1931 was president of the Miners’ Federation of Great Britain.[[cite:g33-dwb-trichards]]",
    "## Bevan’s stones",
    "On the hillside of Bryn Serth stand the Aneurin Bevan Memorial Stones, where Bevan spoke to great gatherings of his people. The tall central stone stands for Bevan himself, and the three smaller stones around it for Ebbw Vale, Tredegar and Rhymney, the three towns of his seat. The stones also mark the start of the Sirhowy Valley Walk.[[cite:g35-bg-bevanstones]]",
    "## The town’s festivals",
    "The National Eisteddfod came to Ebbw Vale in 1958 and again in 2010. In 1986 Blaenau Gwent had won the Garden Festival against nineteen other Welsh councils, and six years of work turned the slag heaps into gardens; Ebbw Vale’s was the fourth and last of the British garden festivals and the most successful of them all, and a sixteen-year-old spent the summer as its mascot, Gryff the dragon.[[cite:t3c-eisteddfod-places,g09-bbc-gardenfest]]",
], cy=[
    "## Canrif a mwy o ddur",
    "Teulu Harford oedd biau’r gwaith o 1796 hyd 1844, y blynyddoedd pan âi ei gledrau allan i’r rheilffyrdd cyntaf. Pan gaeodd yr hen waith yn 1929 ni roddodd y dref y gorau iddi: yn 1936–38 codwyd melin stribed dur gyntaf Prydain ar y safle, ac yn 1947 gosododd Glynebwy linell dunplatio electrolytig gyntaf Ewrop. Gwnaed a gorffennwyd dur yma nes i’r gwaith gau yn 2002.[[cite:g09-mw-ebbwvale]]",
    "## Thomas Richards",
    "Ganed Thomas Richards yng Nghendl, Glynebwy, ar 8 Mehefin 1859, ac aeth i weithio mewn glofa yn ddeuddeg oed. Pan ffurfiwyd Ffederasiwn Glowyr De Cymru yn 1898 daeth yn ysgrifennydd iddo a chadwodd y swydd weddill ei oes. Bu’n Aelod Seneddol Gorllewin Mynwy o 1904 ac yn Aelod Glynebwy o 1918 hyd 1920, daeth yn Gyfrin Gynghorydd yn 1918, ac o 1929 hyd 1931 bu’n llywydd Ffederasiwn Glowyr Prydain Fawr.[[cite:g33-dwb-trichards]]",
    "## Meini Bevan",
    "Ar lethr Bryn Serth saif Meini Coffa Aneurin Bevan, lle siaradai Bevan â thyrfaoedd mawr o’i bobl. Mae’r maen tal yn y canol yn sefyll dros Bevan ei hun, a’r tri maen llai o’i gwmpas dros Lynebwy, Tredegar a Rhymni, tair tref ei etholaeth. Mae’r meini hefyd yn nodi man cychwyn Taith Cwm Sirhywi.[[cite:g35-bg-bevanstones]]",
    "## Gwyliau’r dref",
    "Daeth yr Eisteddfod Genedlaethol i Lynebwy yn 1958 ac eto yn 2010. Yn 1986 roedd Blaenau Gwent wedi ennill yr Ŵyl Erddi yn erbyn pedwar ar bymtheg o gynghorau eraill Cymru, a throdd chwe blynedd o waith y tomenni slag yn erddi; Gŵyl Glynebwy oedd y bedwaredd a’r olaf o wyliau gerddi Prydain a’r fwyaf llwyddiannus ohonynt i gyd, a threuliodd merch un ar bymtheg oed yr haf yn fasgot iddi, Gryff y ddraig.[[cite:t3c-eisteddfod-places,g09-bbc-gardenfest]]",
])

# ---------------------------------------------------------------- Caldicot
CITES["t3c-visitmon-caldicot"] = dict(short=("Visit Monmouthshire", "Croeso Sir Fynwy"), t="Caldicot Castle and Country Park",
    by=("Monmouthshire County Council, Visit Monmouthshire", "Cyngor Sir Fynwy, Croeso Sir Fynwy"),
    note=("Founded by the Normans, developed in royal hands and restored as a Victorian family home; built on a spur of sandstone to control the River Nedern, once a tidal estuary navigable for several miles upstream; the tower is one of the best places to view the Severn estuary; a 12-pounder muzzle-loading cannon from HMS Foudroyant stands in the courtyard; the country park covers 55 acres of woodland and parkland along the Nedern; entry is free.",
          "Sefydlwyd gan y Normaniaid, datblygwyd yn nwylo’r Goron ac adferwyd yn gartref teulu Fictoraidd; codwyd ar drwyn o dywodfaen i reoli afon Nedern, a fu unwaith yn aber lanw y gellid ei mordwyo am filltiroedd i fyny; mae’r tŵr yn un o’r mannau gorau i weld aber Hafren; saif magnel 12 pwys o HMS Foudroyant yn y cwrt; mae’r parc gwledig yn 55 erw o goed a pharcdir ar hyd y Nedern; mae mynediad am ddim."),
    url="https://www.visitmonmouthshire.com/things-to-do/caldicot-castle-and-country-park-p1502531", lang="en")
ADD["town-caldicot"] = dict(en=[
    "## Castle on the Nedern",
    "The castle stands on a spur of sandstone chosen to command the Nedern, which was once a tidal river that boats could follow for several miles inland. From its tower there is one of the best views of the Severn estuary, and a 12-pounder cannon from the warship HMS Foudroyant stands in the courtyard.[[cite:t3c-visitmon-caldicot]]",
    "## Hall, Crown and war",
    "The Great Hall seems to date from the 1340s. Thomas of Woodstock came to Caldicot by marrying the daughter of the last de Bohun, who died in 1373. The castle was twice in the hands of the Crown in the 1400s and 1500s, and after it was held for the king in the Civil War it was made useless for war. An engraving by the Buck brothers in the 1740s still shows it much as it looks today.[[cite:g09-cadw-caldicot]]",
    "## A home again",
    "J. R. Cobb was his own architect. Over twenty years he made the keep and the north and west walls safe, and rebuilt the Woodstock Tower and the Great Gatehouse in a full and fanciful style, with his own house in the gatehouse. It was the local historian T. T. Birbeck, clerk to the council, who had Chepstow Rural District buy the castle in 1963, and it passed to Monmouthshire County Council in 1996. The castle now stands free to all in a country park of 55 acres along the Nedern.[[cite:g09-cadw-caldicot,t3c-visitmon-caldicot]]",
    "## The priory manor",
    "At Llanthony Secunda Manor the monks farmed until Henry VIII seized the priory manor in 1536 and made Clement Dace his bailiff. The front of the house is Norman, with an entrance on the first floor, a plan of which only a few examples survive in Britain, and the back wing is medieval. One family, the Howards, owned it from about 1869 to 1942.[[cite:g09-bbc-llanthonysecunda]]",
], cy=[
    "## Castell ar y Nedern",
    "Saif y castell ar drwyn o dywodfaen a ddewiswyd i reoli’r Nedern, a fu unwaith yn afon lanw y gallai cychod ei dilyn am filltiroedd i’r tir. O’i dŵr ceir un o’r golygfeydd gorau o aber Hafren, ac mae magnel 12 pwys o’r llong ryfel HMS Foudroyant yn sefyll yn y cwrt.[[cite:t3c-visitmon-caldicot]]",
    "## Neuadd, Coron a rhyfel",
    "Mae’n debyg fod y Neuadd Fawr yn perthyn i’r 1340au. Daeth Thomas o Woodstock i Gil-y-coed trwy briodi merch yr olaf o’r de Bohun, a fu farw yn 1373. Bu’r castell ddwywaith yn nwylo’r Goron yn y 1400au a’r 1500au, ac wedi iddo gael ei ddal dros y brenin yn y Rhyfel Cartref fe’i gwnaed yn ddiwerth i ryfel. Mae ysgythriad gan y brodyr Buck yn yr 1740au yn ei ddangos yn debyg iawn i’w olwg heddiw.[[cite:g09-cadw-caldicot]]",
    "## Yn gartref unwaith eto",
    "J. R. Cobb oedd ei bensaer ei hun. Dros ugain mlynedd diogelodd y gorthwr a’r muriau gogleddol a gorllewinol, ac ailgododd Dŵr Woodstock a’r Porthdy Mawr mewn dull llawn a ffansïol, gyda’i gartref ei hun yn y porthdy. Yr hanesydd lleol T. T. Birbeck, clerc y cyngor, a gafodd gan Gyngor Dosbarth Gwledig Cas-gwent brynu’r castell yn 1963, ac aeth i ddwylo Cyngor Sir Fynwy yn 1996. Saif y castell heddiw yn agored i bawb am ddim mewn parc gwledig o 55 erw ar hyd y Nedern.[[cite:g09-cadw-caldicot,t3c-visitmon-caldicot]]",
    "## Maenor y priordy",
    "Ym Maenor Llanthony Secunda bu’r mynachod yn ffermio nes i Harri VIII gipio maenor y priordy yn 1536 a gwneud Clement Dace yn feili iddo. Normanaidd yw blaen y tŷ, gyda’i fynedfa ar y llawr cyntaf, cynllun nad oes ond ychydig enghreifftiau ohono ar ôl ym Mhrydain, a chanoloesol yw’r adain gefn. Bu un teulu, y Howardiaid, yn berchen arno o tua 1869 hyd 1942.[[cite:g09-bbc-llanthonysecunda]]",
])

# ---------------------------------------------------------------- Rhymney
ADD["town-rhymney"] = dict(en=[
    "## St David’s church",
    "St David’s is a listed building of the second grade with a star. It looks much like a chapel of its time, but for the bell-tower at its entrance, and its plan is turned round, with the tower at the east and the sanctuary at the west. Inside, painted iron Doric columns hold up the gallery, the organ was built by Joseph Walker of London in 1860, and the original pews with their doors are still in place. Andrew Buchan lies in the vaults beneath, and on the walls are monuments to his family and to Henry Valentine Trump of Rhymney House, manager of the Rhymney Ironworks.[[cite:g09-cadw-rhymneychurch]]",
    "## The making of a poet",
    "Idris Davies worked in the Abertysswg and Rhymney Mardy pits until he lost a finger at the coalface, and he took an active part in the General Strike of 1926. Then came four years of what he called “the long and lonely self-tuition game”, followed by Loughborough Training College and Nottingham University. He taught in London from 1932 to 1947, and in 1947 he came home to teach at the junior school at Cwmsyfiog in his own valley.[[cite:pm-idav-dwb]]",
    "## Home to Rhymney",
    "He read, broadcast, lectured and wrote in the valley until he died at 7 Victoria Road, Rhymney, on Easter Monday, 6 April 1953, and he lies in the town’s public cemetery. His work, in English and in Welsh, carries the idealism and the protest of the people of the valleys in his time. His grave memorial has since been restored, and the choir of Rhymney Comprehensive School came to the rededication service held by Rhymney Community Council.[[cite:pm-idav-dwb,g54-walesonline-idav]]",
], cy=[
    "## Eglwys Dewi Sant",
    "Mae Eglwys Dewi Sant yn adeilad rhestredig gradd II*. Mae’n debyg iawn i gapel o’i chyfnod, ond am y clochdy wrth y fynedfa, ac mae ei chynllun wedi’i droi o chwith, gyda’r tŵr yn y dwyrain a’r cysegr yn y gorllewin. Y tu mewn, colofnau Dorig haearn wedi’u peintio sy’n dal yr oriel, adeiladwyd yr organ gan Joseph Walker o Lundain yn 1860, ac mae’r seddau gwreiddiol a’u drysau yno o hyd. Gorwedd Andrew Buchan yn y claddgelloedd odani, ac ar y muriau mae cofebion i’w deulu ac i Henry Valentine Trump o Rhymney House, rheolwr Gwaith Haearn Rhymni.[[cite:g09-cadw-rhymneychurch]]",
    "## Gwneud bardd",
    "Bu Idris Davies yn gweithio ym mhyllau Abertyswg a Mardy Rhymni nes iddo golli bys ar y talcen glo, a chymerodd ran weithgar yn Streic Gyffredinol 1926. Wedyn daeth pedair blynedd o’r hyn a alwai’n “gêm hir ac unig hunanaddysg”, ac ar eu hôl Goleg Hyfforddi Loughborough a Phrifysgol Nottingham. Bu’n dysgu yn Llundain o 1932 hyd 1947, ac yn 1947 daeth adref i ddysgu yn yr ysgol iau yng Nghwmsyfiog yn ei gwm ei hun.[[cite:pm-idav-dwb]]",
    "## Adref i Rymni",
    "Bu’n darllen, darlledu, darlithio ac ysgrifennu yn y cwm nes iddo farw yn 7 Victoria Road, Rhymni, ddydd Llun y Pasg, 6 Ebrill 1953, a gorwedd ym mynwent gyhoeddus y dref. Mae ei waith, yn Saesneg ac yn Gymraeg, yn cario delfrydiaeth a phrotest pobl y cymoedd yn ei ddydd. Mae’r gofeb ar ei fedd wedi’i hadnewyddu ers hynny, a daeth côr Ysgol Gyfun Rhymni i’r gwasanaeth ailgysegru a gynhaliodd Cyngor Cymuned Rhymni.[[cite:pm-idav-dwb,g54-walesonline-idav]]",
])

# ---------------------------------------------------------------- Treherbert
ADD["town-treherbert"] = dict(en=[
    "## Before the pits",
    "Before the coal, Treherbert, Tynewydd, Blaenrhondda and Blaencwm were a scatter of farms at the head of a quiet valley that, in the words of the parish’s historian, the Revd Lewis, “had preserved all the characteristics of rural charm”. The river was crossed at two fords, Rhyd-y-Cwm above Blaenrhondda and Rhyd Tonllwyd at Treherbert, and every piece of equipment for the first pit had to be dragged by horse eight miles up rough tracks from the railway at Dinas.[[cite:g09-rct-treherbert]]",
    "## The railway comes up the valley",
    "The Taff Vale Railway offered £500 to anyone who would sink a pit deeper than 120 yards in the upper Rhondda Fawr, and when the Bute pit proved steam coal at 125 yards the line was carried on to Treherbert in 1856. The first passengers came into Treherbert station in January 1863. The first houses went up in Bute Street, Dumfries Street and Baglan Street, and pits followed at Abergorki, Lady Margaret, Fernhill and Tydraw; by 1913 the Fernhill pits alone gave work to more than 1,700 men.[[cite:g09-rct-treherbert]]",
    "## Trams, buses and the sea",
    "The Rhondda and Swansea Bay Railway, formed in 1882, drove its tunnel from Blaenrhondda to Blaengwynfi, and at the height of the work more than 1,100 men were digging it. It opened the way west, and in summer trainloads of day-trippers went from the upper Rhondda to the beaches of Aberavon and Swansea. The first electric tram reached Treherbert in 1908, and in 1931 the first bus ran from Treherbert to Cardiff.[[cite:g09-rct-treherbert]]",
    "## A poet in wartime",
    "In the Second World War a London school was moved to Treherbert, and with it came its teacher, the Rhymney poet Idris Davies. Here he wrote his book Tonypandy and other poems, printed in 1945.[[cite:pm-idav-dwb]]",
], cy=[
    "## Cyn y pyllau",
    "Cyn y glo, clwstwr o ffermydd oedd Treherbert, Tynewydd, Blaenrhondda a Blaencwm ym mhen uchaf cwm tawel a oedd, yng ngeiriau hanesydd y plwyf, y Parch. Lewis, “wedi cadw holl nodweddion swyn y wlad”. Croesid yr afon mewn dwy ryd, Rhyd-y-Cwm uwchben Blaenrhondda a Rhyd Tonllwyd yn Nhreherbert, a bu’n rhaid llusgo pob darn o offer i’r pwll cyntaf gyda cheffylau wyth milltir i fyny llwybrau garw o’r rheilffordd yn Ninas.[[cite:g09-rct-treherbert]]",
    "## Y rheilffordd yn dringo’r cwm",
    "Cynigiodd Rheilffordd Cwm Taf £500 i unrhyw un a suddai bwll dyfnach na 120 llath yn rhan uchaf y Rhondda Fawr, a phan brofodd pwll Bute lo ager ar 125 llath estynnwyd y lein i Dreherbert yn 1856. Daeth y teithwyr cyntaf i orsaf Treherbert ym mis Ionawr 1863. Codwyd y tai cyntaf yn Bute Street, Dumfries Street a Baglan Street, a dilynodd pyllau yn Abergorci, Lady Margaret, Fernhill a Thydraw; erbyn 1913 roedd pyllau Fernhill yn unig yn cyflogi dros 1,700 o ddynion.[[cite:g09-rct-treherbert]]",
    "## Tramiau, bysiau a’r môr",
    "Torrodd Rheilffordd y Rhondda a Bae Abertawe, a ffurfiwyd yn 1882, ei thwnnel o Flaenrhondda i Flaengwynfi, ac ar anterth y gwaith roedd dros 1,100 o ddynion yn ei gloddio. Agorodd y ffordd tua’r gorllewin, ac yn yr haf âi llond trenau o bobl ar wibdaith o’r Rhondda uchaf i draethau Aberafan ac Abertawe. Cyrhaeddodd y tram trydan cyntaf Dreherbert yn 1908, ac yn 1931 rhedodd y bws cyntaf o Dreherbert i Gaerdydd.[[cite:g09-rct-treherbert]]",
    "## Bardd adeg rhyfel",
    "Yn yr Ail Ryfel Byd symudwyd ysgol o Lundain i Dreherbert, a daeth ei hathro gyda hi, y bardd o Rymni, Idris Davies. Yma yr ysgrifennodd ei lyfr Tonypandy and other poems, a gyhoeddwyd yn 1945.[[cite:pm-idav-dwb]]",
])

# ---------------------------------------------------------------- Abercynon
ADD["town-abercynon"] = dict(en=[
    "## A village of the canal",
    "Before the pits, the place lived on its traffic. Inns grew up for the boatmen and railwaymen, among them the Junction Hotel, the Swan, the Boatman, the Navigation Hotel and the Traveller’s Rest, and houses for the workmen were built alongside the canal. On the first locomotive’s run the engine’s chimney struck a low bridge soon after the start; Trevithick rebuilt it and still reached the Basin at nearly five miles an hour, winning Homfray his wager.[[cite:g09-rct-abercynon]]",
    "## The deep pits",
    "The coal lay deeper here than further up the Cynon: the Gellideg seam was 146 yards down at Aberdare but 170 yards at Abercynon. The Dowlais Iron Company began sinking in 1889, fought back the water with pumps, and finished in 1906, when its pits were the deepest in the South Wales coalfield. The National Coal Board joined it underground to Lady Windsor Colliery at Ynysybwl in 1971.[[cite:g09-rct-abercynon]]",
    "## Chapels, school and hall",
    "With the miners came new streets up the valley sides, among the first Martin’s Terrace and Station Terrace, and the buildings of a town: the Navigation School in 1896 and the Workmen’s Hall in 1905. The Baptists opened Calfaria in 1894, the Welsh Independents Bethania in 1896, and the Church of England St Donat’s in 1908.[[cite:g09-rct-abercynon]]",
    "## A boyhood at Calfaria",
    "George Ewart Evans was one of eleven children of a mostly Welsh-speaking family, and his father, the grocer next door to Calfaria, was its deacon and ran its Sunday school. He told of his crowded, happy boyhood in the novel The Voices of the Children (1947). He captained the rugby team of University College Cardiff, ran in professional races in the valleys to help pay his way, and in 1939 won first prize at the National Eisteddfod at Denbigh for a radio play about a mining disaster.[[cite:g09-dwb-gee]]",
], cy=[
    "## Pentref y gamlas",
    "Cyn y pyllau, ar ei drafnidiaeth y bu’r lle’n byw. Codwyd tafarnau i’r cychwyr a’r rheilffyrdd, yn eu plith y Junction Hotel, y Swan, y Boatman, y Navigation Hotel a’r Traveller’s Rest, ac adeiladwyd tai i’r gweithwyr ar lan y gamlas. Ar daith yr injan gyntaf trawodd ei simnai bont isel yn fuan wedi cychwyn; ailadeiladodd Trevithick hi a chyrraedd y Basn ar bron i bum milltir yr awr, gan ennill y bet i Homfray.[[cite:g09-rct-abercynon]]",
    "## Y pyllau dwfn",
    "Roedd y glo’n gorwedd yn ddyfnach yma nag yn uwch i fyny Cwm Cynon: roedd gwythïen Gellideg 146 llath i lawr yn Aberdâr ond 170 llath yn Abercynon. Dechreuodd Cwmni Haearn Dowlais suddo yn 1889, ymladd y dŵr â phympiau, a gorffen yn 1906, pan oedd ei byllau’r dyfnaf ym maes glo De Cymru. Cysylltodd y Bwrdd Glo Cenedlaethol hi dan ddaear â Glofa Lady Windsor yn Ynys-y-bŵl yn 1971.[[cite:g09-rct-abercynon]]",
    "## Capeli, ysgol a neuadd",
    "Gyda’r glowyr daeth strydoedd newydd i fyny ochrau’r cwm, ymhlith y cyntaf Martin’s Terrace a Station Terrace, ac adeiladau tref: Ysgol Navigation yn 1896 a Neuadd y Gweithwyr yn 1905. Agorodd y Bedyddwyr Calfaria yn 1894, yr Annibynwyr Cymraeg Bethania yn 1896, ac Eglwys Loegr Eglwys Sant Dunwyd yn 1908.[[cite:g09-rct-abercynon]]",
    "## Plentyndod yng Nghalfaria",
    "Roedd George Ewart Evans yn un o un ar ddeg o blant teulu Cymraeg ei iaith gan mwyaf, a’i dad, y groser drws nesaf i Galfaria, yn ddiacon ac yn arolygwr yr ysgol Sul. Adroddodd am ei blentyndod llawn a hapus yn y nofel The Voices of the Children (1947). Bu’n gapten tîm rygbi Coleg Prifysgol Caerdydd, rhedodd mewn rasys proffesiynol yn y cymoedd i helpu talu ei ffordd, ac yn 1939 enillodd y wobr gyntaf yn yr Eisteddfod Genedlaethol yn Ninbych am ddrama radio am drychineb glofaol.[[cite:g09-dwb-gee]]",
])

# ---------------------------------------------------------------- Cwmbran
CITES["t3c-herald-torfaen"] = dict(short=("Herald.Wales", "Herald.Wales"), t="Torfaen confirms 54 official place names in Welsh and English",
    by=("Twm Owen, Herald.Wales", "Twm Owen, Herald.Wales"),
    note=("Torfaen council and the Welsh Language Commissioner agreed a list of 54 official place names in Welsh and English, thirteen years after a first list in 2013; Fairwater keeps its name in both languages, Sebastopol, between Cwmbran and Pontypool, named for the siege in the Crimean War, keeps the same spelling in both, and Two Locks in Cwmbran is Dwy-loc in Welsh.",
          "Cytunodd cyngor Torfaen a Chomisiynydd y Gymraeg ar restr o 54 o enwau lleoedd swyddogol yn Gymraeg a Saesneg, dair blynedd ar ddeg wedi rhestr gyntaf yn 2013; mae Fairwater yn cadw’i enw yn y ddwy iaith, mae Sebastopol, rhwng Cwmbrân a Phont-y-pŵl, a enwyd ar ôl y gwarchae yn Rhyfel y Crimea, yn cadw’r un sillafiad yn y ddwy, a Dwy-loc yw Two Locks yng Nghwmbrân yn Gymraeg."),
    url="https://herald.wales/south-wales/torfaen/torfaen-confirms-54-official-place-names-in-welsh-and-english/", lang="en")
ADD["town-cwmbran"] = dict(en=[
    "## Llantarnam’s granges",
    "The abbey farmed far beyond its walls. From 1179 it held Pendar Grange in Glamorgan, and it acquired the grange of Penrhys in the Rhondda, which seems to have had a hostelry and a chapel for travellers. About 1273 the Cistercian General Chapter ruled that its name in official writing should be Lanterna. Some time before 1398 fire badly damaged its books, buildings and church ornaments, and the Pope granted an indulgence to all who helped to repair it.[[cite:g09-monwales-llantarnam]]",
    "## Gifts and books",
    "In 1504 David Matthew left the monks £10 to glaze the west window of their church, and in 1532 Morgan Jones left ten marks for a vestment for the Lady Chapel and £10 towards new arches. Books from Llantarnam still survive, among them St Gregory’s Homilies and a late copy of a set of Chester annals.[[cite:g09-monwales-llantarnam]]",
    "## Planning the new town",
    "The new town covered 3,160 acres around Cwmbran, Pontnewydd and Croes-y-ceiliog, and was planned for 35,000 people. Its planners, Minoprio and Spencely with P. W. Macfarlane, appointed in March 1950, laid out seven neighbourhoods, each with its own centre, joined by a road around the hill of St Dials and new bridges over the canal, the railways and the river. The chairman of the Development Corporation, T. H. Huxley Turner, hoped for a “happy, friendly and pleasing place which would set a standard of what an industrial town should be.”[[cite:mb-cwmbran-council]]",
    "## Names in two languages",
    "Torfaen council and the Welsh Language Commissioner have agreed the official Welsh and English names of the borough’s places: Two Locks in Cwmbran is Dwy-loc, while Sebastopol, between Cwmbran and Pontypool, named after the siege in the Crimean War, keeps one spelling in both languages.[[cite:t3c-herald-torfaen]]",
], cy=[
    "## Maenorau Llantarnam",
    "Roedd yr abaty’n ffermio ymhell y tu hwnt i’w furiau. O 1179 daliai Faenor Pendar ym Morgannwg, a chafodd faenor Penrhys yn y Rhondda, a oedd, mae’n debyg, â llety a chapel i deithwyr. Tua 1273 dyfarnodd Cabidwl Cyffredinol y Sistersiaid mai Lanterna oedd ei enw i fod mewn ysgrifau swyddogol. Beth amser cyn 1398 difrodwyd ei lyfrau, ei adeiladau ac addurniadau’r eglwys yn ddrwg gan dân, a rhoddodd y Pab faddeueb i bawb a helpai i’w atgyweirio.[[cite:g09-monwales-llantarnam]]",
    "## Rhoddion a llyfrau",
    "Yn 1504 gadawodd David Matthew £10 i’r mynachod i wydro ffenestr orllewinol eu heglwys, ac yn 1532 gadawodd Morgan Jones ddeg marc am wisg i Gapel Mair a £10 tuag at fwâu newydd. Mae llyfrau o Lantarnam wedi goroesi o hyd, yn eu plith Homilïau Sant Gregori a chopi diweddar o gyfres o gronicl Caer.[[cite:g09-monwales-llantarnam]]",
    "## Cynllunio’r dref newydd",
    "Roedd y dref newydd yn cwmpasu 3,160 erw o gwmpas Cwmbrân, Pontnewydd a Chroes-y-ceiliog, a chynlluniwyd hi i 35,000 o bobl. Gosododd ei chynllunwyr, Minoprio a Spencely gyda P. W. Macfarlane, a benodwyd ym mis Mawrth 1950, saith cymdogaeth, pob un â’i chanolfan ei hun, wedi’u cysylltu gan ffordd o gwmpas bryn St Dials a phontydd newydd dros y gamlas, y rheilffyrdd a’r afon. Gobeithiai cadeirydd y Gorfforaeth Ddatblygu, T. H. Huxley Turner, am “le hapus, cyfeillgar a dymunol a fyddai’n gosod safon i’r hyn y dylai tref ddiwydiannol fod.”[[cite:mb-cwmbran-council]]",
    "## Enwau mewn dwy iaith",
    "Mae cyngor Torfaen a Chomisiynydd y Gymraeg wedi cytuno ar enwau swyddogol Cymraeg a Saesneg lleoedd y fwrdeistref: Dwy-loc yw Two Locks yng Nghwmbrân, tra bo Sebastopol, rhwng Cwmbrân a Phont-y-pŵl, a enwyd ar ôl y gwarchae yn Rhyfel y Crimea, yn cadw un sillafiad yn y ddwy iaith.[[cite:t3c-herald-torfaen]]",
])

# ---------------------------------------------------------------- Ferndale
ADD["town-ferndale"] = dict(en=[
    "## Fields before the pits",
    "The tithe map of 1847 shows woods, meadows and fields, with only two farms, Rhondda Fechan and Dyffryn Sarfwch, and across the valley at Blaenllechau the lonely farmsteads of Blaenllechau, Pendyrys Isaf and Pen-yr-Heol. Everything the first sinkers needed came over the mountain from the Aberdare valley on horseback, for the track was too narrow for carts. It was David Davis’s son Lewis who urged them to go deeper, and so the Four Feet seam was found.[[cite:g09-rct-ferndale]]",
    "## Huts and chapels",
    "The forty or so sinkers lodged together in one house, Y Lluest, and the first families lived in wooden huts known as the barracks; a reporter from The Times in 1867 found almost all of the 800 people in houses “rudely built of wood, like American log huts”. Trerhondda chapel was built in 1867, and the Wesleyan chapel of 1880 was rebuilt after a fire in 1893 by the family, friends and colleagues of Lewis Davis, in his memory.[[cite:g09-rct-ferndale]]",
    "## Remembering the miners",
    "Ferndale gave much for its coal. On 8 November 1867 an explosion at No. 1 pit killed 178 men and boys; Thomas Thomas died with his four sons. On 10 June 1869 a second explosion killed 53 more. A fund for the widows and orphans was set up under Richard Fothergill MP. In 1988 a memorial was raised beside the site of the No. 1 and No. 5 pits to all who worked, or were killed or hurt, in the four Ferndale pits, among them the 231 who died in those two explosions.[[cite:g09-rct-ferndale]]",
], cy=[
    "## Caeau cyn y pyllau",
    "Mae map degwm 1847 yn dangos coed, dolydd a chaeau, gyda dim ond dwy fferm, Rhondda Fechan a Dyffryn Sarfwch, a thros y cwm ym Mlaenllechau ffermydd unig Blaenllechau, Pendyrys Isaf a Phen-yr-Heol. Daeth popeth yr oedd ei angen ar y suddwyr cyntaf dros y mynydd o Gwm Aberdâr ar gefn ceffylau, gan fod y llwybr yn rhy gul i gertiau. Lewis, mab David Davis, a’u hanogodd i fynd yn ddyfnach, ac felly y cafwyd y wythïen Pedair Troedfedd.[[cite:g09-rct-ferndale]]",
    "## Cytiau a chapeli",
    "Lletyai’r deugain neu fwy o suddwyr gyda’i gilydd mewn un tŷ, Y Lluest, a bu’r teuluoedd cyntaf yn byw mewn cytiau pren a elwid y barics; cafodd gohebydd o’r Times yn 1867 bron y cyfan o’r 800 o bobl mewn tai “wedi’u codi’n arw o bren, fel cabanau boncyffion America”. Codwyd capel Trerhondda yn 1867, ac ailadeiladwyd capel y Wesleaid o 1880 wedi tân yn 1893 gan deulu, cyfeillion a chydweithwyr Lewis Davis, er cof amdano.[[cite:g09-rct-ferndale]]",
    "## Cofio’r glowyr",
    "Rhoddodd Glynrhedynog lawer am ei glo. Ar 8 Tachwedd 1867 lladdodd ffrwydrad ym mhwll Rhif 1 178 o ddynion a bechgyn; bu farw Thomas Thomas gyda’i bedwar mab. Ar 10 Mehefin 1869 lladdodd ail ffrwydrad 53 yn rhagor. Sefydlwyd cronfa i’r gweddwon a’r plant amddifad dan Richard Fothergill AS. Yn 1988 codwyd cofeb ger safle pyllau Rhif 1 a Rhif 5 i bawb a weithiodd, neu a laddwyd neu a anafwyd, ym mhedwar pwll Glynrhedynog, yn eu plith y 231 a fu farw yn y ddau ffrwydrad hynny.[[cite:g09-rct-ferndale]]",
])

# ---------------------------------------------------------------- Brynmawr
ADD["town-brynmawr"] = dict(en=[
    "## A town that planned its own future",
    "At a public meeting in December 1929, backed by the council and the town’s Member of Parliament, Brynmawr chose to form an executive committee to set up crafts and industries. Committees of local people reported on seven subjects: commerce, education, health and housing, industry, local services, population and transport. The ventures became known as the Brynmawr and Clydach Valley Industries, run from Alma Street, and clubs for men, women and boys grew up beside them, giving hundreds of boys from Brynmawr and the valleys around their sport for a decade.[[cite:g09-bhs-experiment]]",
    "## Welsh furniture",
    "Paul Matt designed pieces simple enough for men who had never been trained, mostly in imported oak finished with clear wax. They were sold as Welsh furniture, named after Welsh places, such as the Cwmbran chest, the Llanelli table and the Cwm-du chair, and they were shown at the National Eisteddfod. The chair for the Cardiff National Eisteddfod of 1938 was made in the Brynmawr workshop, by then under its second designer, Arthur Reynolds.[[cite:g09-mw-brynmawr]]",
    "## Hands from many nations",
    "The volunteers who built the swimming pool came from Belgium, Bulgaria, France, Germany, Norway, Switzerland, Czechoslovakia and the United States, working beside the unemployed men of the town, and the cement to finish it was paid for by the people of Lagarde in France. The Swiss Quaker Jean Inebnit helped bring them together, and from their work grew the International Voluntary Service for Peace.[[cite:g09-coflein-brynpool]]",
], cy=[
    "## Tref a gynlluniodd ei dyfodol ei hun",
    "Mewn cyfarfod cyhoeddus ym mis Rhagfyr 1929, gyda chefnogaeth y cyngor ac Aelod Seneddol y dref, dewisodd Bryn-mawr ffurfio pwyllgor gwaith i sefydlu crefftau a diwydiannau. Adroddodd pwyllgorau o bobl leol ar saith pwnc: masnach, addysg, iechyd a thai, diwydiant, gwasanaethau lleol, poblogaeth a thrafnidiaeth. Daeth y mentrau i’w hadnabod fel Diwydiannau Bryn-mawr a Chwm Clydach, a redid o Alma Street, a thyfodd clybiau i ddynion, menywod a bechgyn wrth eu hochr, gan roi chwaraeon i gannoedd o fechgyn o Fryn-mawr a’r cymoedd o’i chwmpas am ddegawd.[[cite:g09-bhs-experiment]]",
    "## Dodrefn Cymreig",
    "Cynlluniodd Paul Matt ddodrefn digon syml i ddynion nad oeddent erioed wedi’u hyfforddi, o dderw wedi’i fewnforio gan mwyaf, wedi’i orffen â chŵyr clir. Fe’u gwerthwyd fel dodrefn Cymreig, wedi’u henwi ar ôl lleoedd yng Nghymru, megis cist Cwmbrân, bwrdd Llanelli a chadair Cwm-du, a chawsant eu dangos yn yr Eisteddfod Genedlaethol. Gwnaed cadair Eisteddfod Genedlaethol Caerdydd 1938 yng ngweithdy Bryn-mawr, a oedd erbyn hynny dan ei ail gynllunydd, Arthur Reynolds.[[cite:g09-mw-brynmawr]]",
    "## Dwylo o lawer cenedl",
    "Daeth y gwirfoddolwyr a gododd y pwll nofio o Wlad Belg, Bwlgaria, Ffrainc, yr Almaen, Norwy, y Swistir, Tsiecoslofacia a’r Unol Daleithiau, gan weithio ochr yn ochr â dynion di-waith y dref, a thalwyd am y sment i’w orffen gan bobl Lagarde yn Ffrainc. Helpodd y Crynwr o’r Swistir, Jean Inebnit, i’w dwyn ynghyd, ac o’u gwaith tyfodd y Gwasanaeth Gwirfoddol Rhyngwladol dros Heddwch.[[cite:g09-coflein-brynpool]]",
])

# ---------------------------------------------------------------- Treorchy
CITES["t3c-mw-gorseddau"] = dict(short=("Museum Wales", "Amgueddfa Cymru"), t="Gorseddau outside Wales",
    by=("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru – Museum Wales"),
    note=("At the Treorchy Eisteddfod in 1928 eight Cornishmen were accepted as members of the Gorsedd of the Bards; the Cornish language revival owed much to Henry Jenner, Keeper of Manuscripts at the British Museum; in September 1928 the first ceremony of the Cornish Gorsedd, Gorseth Kernow, was held at Boscawen Un, and Henry Jenner was invested as the first Grand Bard of Cornwall.",
          "Yn Eisteddfod Treorci yn 1928 derbyniwyd wyth o Gernywiaid yn aelodau o Orsedd y Beirdd; ym mis Medi 1928 cynhaliwyd seremoni gyntaf Gorsedd Cernyw, Gorseth Kernow, yn Boscawen Un, ac urddwyd Henry Jenner yn Fardd Mawr cyntaf Cernyw."),
    url="https://museum.wales/blog/1137/Gorseddau-outside-Wales/", lang="en")
CITES["t3c-swansea-gwenallt"] = dict(short=("Swansea University", "Prifysgol Abertawe"), t="New biography of Gwenallt by Professor Alan Llwyd launched",
    by=("Swansea University press office, 2016", "Swyddfa’r wasg Prifysgol Abertawe, 2016"),
    note=("In 1928 Gwenallt entered the chair competition at the National Eisteddfod at Treorchy on the subject ‘The Saint’; his poem was by far the best, but its frank images troubled the adjudicators, who did not award him the chair, and it caused a sensation in Wales; he published ‘Y Mynach’ and ‘Y Sant’ in a booklet that year.",
          "Yn 1928 cystadlodd Gwenallt am y gadair yn yr Eisteddfod Genedlaethol yn Nhreorci ar y testun ‘Y Sant’; ei awdl oedd y orau o bell ffordd, ond peri trafferth i’r beirniaid a wnaeth ei delweddau plaen, ac ni roddwyd y gadair iddo, a pharodd gyffro drwy Gymru; cyhoeddodd ‘Y Mynach’ ac ‘Y Sant’ mewn llyfryn y flwyddyn honno."),
    url="https://www-2018.swansea.ac.uk/press-office/news-archive/2016/newbiographyofgwenalltbyprofessoralanllwydlaunched.php", lang="en")
CITES["t3c-dwb-isaacthomas"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="THOMAS, ISAAC (1911-2004), biblical scholar",
    by=("John Tudno Williams, Dictionary of Welsh Biography, National Library of Wales", "John Tudno Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Ordained in 1938 as minister at Bethania, Treorchy; he married Sibyl Jones of Treorchy; from 1943 he lectured at the Memorial College, Brecon, and later at Bangor, and became the leading authority on the history of the translation of the Scriptures into Welsh.",
          "Ordeiniwyd yn 1938 yn weinidog Bethania, Treorci; priododd Sibyl Jones o Dreorci; o 1943 bu’n darlithio yng Ngholeg Coffa Aberhonddu, ac yn ddiweddarach ym Mangor, a daeth yn brif awdurdod ar hanes cyfieithu’r Ysgrythurau i’r Gymraeg."),
    url="https://biography.wales/article/s8-THOM-ISA-1911", lang="en")
CITES["t3c-wo-50greatest"] = dict(short=("WalesOnline", "WalesOnline"), t="The 50 greatest Welsh men and women of all time",
    by=("WalesOnline", "WalesOnline"),
    note=("Number 35 on the list is Donald Davies (1924–2000), the Treorchy-born computer pioneer who developed packet-switched networking, which paved the way for the internet.",
          "Rhif 35 ar y rhestr yw Donald Davies (1924–2000), arloeswr cyfrifiadurol a aned yn Nhreorci ac a ddatblygodd rwydweithio switsio pecynnau, a baratôdd y ffordd i’r rhyngrwyd."),
    url="https://www.walesonline.co.uk/news/wales-news/50-greatest-welsh-men-women-11431779", lang="en")
ADD["town-treorchy"] = dict(en=[
    "## The Eisteddfod of 1928",
    "The National Eisteddfod at Treorchy in 1928 is remembered in Cornwall as well as in Wales. The Cornish language was being revived, above all through the work of Henry Jenner, Keeper of Manuscripts at the British Museum, and at Treorchy eight Cornishmen were taken into the Gorsedd of the Bards there, and that September the first Cornish Gorsedd, Gorseth Kernow, met at Boscawen Un, with Henry Jenner as the first Grand Bard of Cornwall.[[cite:t3c-mw-gorseddau]]",
    "## Gwenallt’s Saint",
    "At the same Eisteddfod the young Gwenallt entered the chair competition on the subject Y Sant, The Saint. His poem was by far the best, but its frank images troubled the adjudicators, who did not award the chair, and the decision caused a stir across Wales. He printed Y Sant that same year, and went on to become one of the great religious poets of the Welsh language.[[cite:t3c-swansea-gwenallt]]",
    "## A minister and scholar",
    "Isaac Thomas was ordained minister of Bethania, Treorchy, in 1938, and married Sibyl Jones of the town. From Treorchy he went on to the Memorial College at Brecon and then to Bangor, and became the leading authority on how the Bible was put into Welsh.[[cite:t3c-dwb-isaacthomas]]",
    "## One of the greatest",
    "When WalesOnline drew up its list of the fifty greatest Welsh men and women of all time, the Treorchy-born Donald Davies stood at number 35, for the packet-switched networking that paved the way for the internet.[[cite:t3c-wo-50greatest]]",
], cy=[
    "## Eisteddfod 1928",
    "Cofir Eisteddfod Genedlaethol Treorci yn 1928 yng Nghernyw yn ogystal ag yng Nghymru. Roedd y Gernyweg yn cael ei hadfywio, yn bennaf trwy waith Henry Jenner, Ceidwad Llawysgrifau’r Amgueddfa Brydeinig, ac yn Nhreorci derbyniwyd wyth o Gernywiaid i Orsedd y Beirdd yno, ac ym mis Medi’r flwyddyn honno cyfarfu Gorsedd gyntaf Cernyw, Gorseth Kernow, yn Boscawen Un, gyda Henry Jenner yn Fardd Mawr cyntaf Cernyw.[[cite:t3c-mw-gorseddau]]",
    "## Sant Gwenallt",
    "Yn yr un Eisteddfod cystadlodd y Gwenallt ifanc am y gadair ar y testun Y Sant. Ei awdl oedd y orau o bell ffordd, ond peri trafferth i’r beirniaid a wnaeth ei delweddau plaen, ac ni roddwyd y gadair, a pharodd y penderfyniad gyffro drwy Gymru. Cyhoeddodd Y Sant yr un flwyddyn, ac aeth yn ei flaen i fod yn un o feirdd crefyddol mawr yr iaith Gymraeg.[[cite:t3c-swansea-gwenallt]]",
    "## Gweinidog ac ysgolhaig",
    "Ordeiniwyd Isaac Thomas yn weinidog Bethania, Treorci, yn 1938, a phriododd Sibyl Jones o’r dref. O Dreorci aeth yn ei flaen i’r Coleg Coffa yn Aberhonddu ac yna i Fangor, a daeth yn brif awdurdod ar sut y troswyd y Beibl i’r Gymraeg.[[cite:t3c-dwb-isaacthomas]]",
    "## Un o’r mwyaf",
    "Pan luniodd WalesOnline ei rhestr o hanner cant o Gymry mwyaf erioed, roedd Donald Davies, a aned yn Nhreorci, yn rhif 35, am y rhwydweithio switsio pecynnau a baratôdd y ffordd i’r rhyngrwyd.[[cite:t3c-wo-50greatest]]",
])

# ---------------------------------------------------------------- Abergavenny
GERALD = ("Giraldus Cambrensis, The Itinerary through Wales, trans. Sir Richard Colt Hoare (Everyman, 1908), Internet Archive",
          "Gerallt Gymro, The Itinerary through Wales, cyf. Syr Richard Colt Hoare (Everyman, 1908), Internet Archive")
GERALD_URL = "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt"
CITES["t3c-gerald-abergavenny"] = dict(short=("Gerald of Wales, 1188", "Gerallt Gymro, 1188"), t="Itinerary, Book I, chapter 4 (Abergavenny)", by=GERALD,
    note=("A sermon was preached at Abergavenny in 1188 and many took the cross, and a nobleman of those parts, Arthen, took it from the archbishop on the road to Usk; seven years after the killing of Welshmen in the castle, the sons and grandsons of the dead, among them Seisyll son of Eudaf, who had pointed out the lowest angle of the wall to the constable the day before, scaled it at dawn, took the castle and burned all but the main tower; the people of Gwent are more expert in archery than any other part of Wales, and in the last capture of the castle their arrows pierced the oak gate of the tower, four fingers thick, and were kept in the gate in memory; their bows were of wild elm. Hoare’s note: Hamelin de Ballon built the castle where, by ancient tradition, a giant called Agros had raised a fortress.",
          "Pregethwyd yn y Fenni yn 1188 a chymerodd llawer y groes, a chymerodd uchelwr o’r cyffiniau, Arthen, hi gan yr archesgob ar y ffordd i Frynbuga; saith mlynedd wedi lladd Cymry yn y castell, dringodd meibion ac wyrion y meirw, yn eu plith Seisyll ab Eudaf, a ddangosodd gornel isaf y mur i’r cwnstabl y diwrnod cynt, drosto ar doriad gwawr, cipio’r castell a llosgi popeth ond y prif dŵr; mae gwŷr Gwent yn fwy medrus â’r bwa nag unrhyw ran arall o Gymru, ac wrth gipio’r castell y tro olaf aeth eu saethau trwy borth derw’r tŵr, pedwar bys o drwch, a chadwyd hwy yn y porth er cof; o lwyfen wyllt y gwnaed eu bwâu. Nodyn Hoare: cododd Hamelin de Ballon y castell lle, yn ôl hen draddodiad, y codasai cawr o’r enw Agros gaer."),
    url=GERALD_URL, lang="en")
ADD["town-abergavenny"] = dict(en=[
    "## The castle and the giant",
    "Hamelin de Ballon, the first Norman lord of Upper Gwent, built Abergavenny Castle, and an old tradition held that a giant called Agros had raised a fortress on the very same spot. When Archbishop Baldwin and Gerald of Wales came in 1188 to preach the Crusade, many at Abergavenny took the cross, among them a nobleman of the district named Arthen.[[cite:t3c-gerald-abergavenny]]",
    "## The men of Gwent take the castle",
    "Gerald tells how, seven years after Welshmen had been put to death in the castle, the sons and grandsons of the dead came back. The day before, one of them, Seisyll ab Eudaf, pointed out to the constable, as if in jest, the lowest corner of the wall and said they would come in that way that night. The garrison watched until dawn and then went to rest, and the men of Gwent climbed in at that very corner with scaling-ladders, took the castle and burned all but its main tower.[[cite:t3c-gerald-abergavenny]]",
    "## The longbowmen of Gwent",
    "The men of Gwent, Gerald wrote, were more famous for valour and more expert with the bow than any other people of Wales. When the castle was taken, their arrows went right through the oak gate of its tower, four fingers thick, and the arrows were left in the gate in memory. Their bows were made not of horn or yew but of wild elm, rough but strong.[[cite:t3c-gerald-abergavenny]]",
    "## The priory church through time",
    "Little of the Norman church survives; most of St Mary’s, tower included, dates from the late 1200s and 1300s, and it may have needed repair after the fighting of Owain Glyndŵr’s war in 1404. It was restored several times in the 1800s, after advice from George Gilbert Scott in 1874, and its monuments were carefully restored in 1994–8. The National Eisteddfod came to Abergavenny in 1913 and again in 2016.[[cite:g09-cadw-stmary-abg,t3c-eisteddfod-places]]",
], cy=[
    "## Y castell a’r cawr",
    "Hamelin de Ballon, arglwydd Normanaidd cyntaf Gwent Uwch Coed, a gododd Gastell y Fenni, ac yn ôl hen draddodiad roedd cawr o’r enw Agros wedi codi caer ar yr union fan. Pan ddaeth yr Archesgob Baldwin a Gerallt Gymro yn 1188 i bregethu’r Groesgad, cymerodd llawer yn y Fenni y groes, yn eu plith uchelwr o’r ardal o’r enw Arthen.[[cite:t3c-gerald-abergavenny]]",
    "## Gwŷr Gwent yn cipio’r castell",
    "Mae Gerallt yn adrodd sut, saith mlynedd wedi rhoi Cymry i farwolaeth yn y castell, y daeth meibion ac wyrion y meirw yn ôl. Y diwrnod cynt, dangosodd un ohonynt, Seisyll ab Eudaf, i’r cwnstabl, fel petai’n cellwair, gornel isaf y mur, a dweud mai ffordd honno y deuent i mewn y noson honno. Gwyliodd y gwarchodlu hyd y wawr ac yna mynd i orffwys, a dringodd gwŷr Gwent i mewn yn yr union gornel ag ysgolion, cipio’r castell a llosgi’r cyfan ond ei brif dŵr.[[cite:t3c-gerald-abergavenny]]",
    "## Saethwyr bwa hir Gwent",
    "Roedd gwŷr Gwent, ysgrifennodd Gerallt, yn fwy enwog am eu gwroldeb ac yn fwy medrus â’r bwa nag unrhyw bobl eraill yng Nghymru. Pan gipiwyd y castell, aeth eu saethau yn syth trwy borth derw ei dŵr, pedwar bys o drwch, a gadawyd y saethau yn y porth er cof. Nid o gorn nac ywen y gwnaed eu bwâu ond o lwyfen wyllt, yn arw ond yn gryf.[[cite:t3c-gerald-abergavenny]]",
    "## Eglwys y priordy ar hyd yr oesoedd",
    "Ychydig o’r eglwys Normanaidd sydd ar ôl; perthyn y rhan fwyaf o Eglwys y Santes Fair, a’r tŵr hefyd, i ddiwedd y 1200au a’r 1300au, ac efallai fod angen ei hatgyweirio wedi ymladd rhyfel Owain Glyndŵr yn 1404. Fe’i hadferwyd sawl gwaith yn y 1800au, wedi cyngor George Gilbert Scott yn 1874, ac adferwyd ei chofebion yn ofalus yn 1994–8. Daeth yr Eisteddfod Genedlaethol i’r Fenni yn 1913 ac eto yn 2016.[[cite:g09-cadw-stmary-abg,t3c-eisteddfod-places]]",
])

# ---------------------------------------------------------------- Usk
CITES["t3c-gerald-usk"] = dict(short=("Gerald of Wales, 1188", "Gerallt Gymro, 1188"), t="Itinerary, Book I, chapter 5 (Usk and Caerleon)", by=GERALD,
    note=("At the castle of Usk a multitude, moved by the archbishop’s sermon and by William, bishop of Llandaff, were signed with the cross, Alexander, archdeacon of Bangor, interpreting to the Welsh; the party then passed through Caerleon to Newport, crossing the Usk three times.",
          "Yng nghastell Brynbuga arwyddwyd tyrfa â’r groes, wedi’u cymell gan bregeth yr archesgob a chan William, esgob Llandaf, gydag Alexander, archddiacon Bangor, yn cyfieithu i’r Cymry; aeth y fintai wedyn trwy Gaerllion i Gasnewydd, gan groesi’r Wysg deirgwaith."),
    url=GERALD_URL, lang="en")
CITES["t3c-adam-usk"] = dict(short=("Adam of Usk, Chronicle", "Adam o Frynbuga, Cronicl"), t="Chronicon Adae de Usk, A.D. 1377-1421, ed. and trans. E. Maunde Thompson (1904)",
    by=("Adam of Usk, ed. E. Maunde Thompson, Royal Society of Literature, 1904, Internet Archive", "Adam o Frynbuga, gol. E. Maunde Thompson, 1904, Internet Archive"),
    note=("Adam leaves to “my native church, that is, of Usk” a missal, a grail, a tropar, a sequence-book and an antiphonal, with a full suit of vestments and three copes embroidered with his arms, “on a field sable, a naked man delving”; he writes that Edmund Mortimer’s father, the lord of Usk, paid for his schooling; he heard in Rome that Owain Glyndŵr’s host had overthrown castles in Wales and the March, among them Usk, Caerleon and Newport.",
          "Mae Adam yn gadael i’w “eglwys enedigol, sef eglwys Brynbuga” lyfr offeren, graddol, tropar, llyfr dilyniannau ac antiffonal, gyda gwisg lawn a thair cōb wedi’u brodio â’i arfau, “ar faes du, dyn noeth yn palu”; dywed mai tad Edmund Mortimer, arglwydd Brynbuga, a dalodd am ei addysg; clywodd yn Rhufain fod llu Owain Glyndŵr wedi dymchwel cestyll yng Nghymru a’r Mers, yn eu plith Brynbuga, Caerllion a Chasnewydd."),
    url="https://archive.org/stream/chroniconadaedeu00adamuoft/chroniconadaedeu00adamuoft_djvu.txt", lang="en")
ADD["town-usk"] = dict(en=[
    "## The castle",
    "Usk Castle is first heard of in 1138, when the Welsh took it for a time from the de Clares. Its first stone keep was probably built about 1174 by Richard ‘Strongbow’ de Clare, and William Marshal added the towers and the walled inner ward. In 1431 William ap Thomas of Raglan was steward of the lordship, and his son Sir William Herbert made the keep into the steward’s lodging. Over the centuries it has been a farmhouse, a dame school and the home of a fern collector, and since 1908 it has been a family home, whose owners have made a garden around the ruins and kept a careful record of its making.[[cite:g43-cadw-uskcastle,t3c-uskcastle]]",
    "## The cross at Usk",
    "In 1188 Archbishop Baldwin preached the Crusade at the castle of Usk, helped by William, bishop of Llandaff, and a great crowd took the cross. Alexander, archdeacon of Bangor, put the sermon into Welsh for the people.[[cite:t3c-gerald-usk]]",
    "## Adam’s gifts to his church",
    "Adam of Usk never forgot his home. Edmund Mortimer’s father, lord of Usk, had paid for his schooling, and late in life he left to “my native church, that is, of Usk” service books newly written for it and a full set of vestments, with three copes embroidered with his own arms: on a black field, a naked man digging. In his chronicle he set down how the castles of Usk, Caerleon and Newport fell to Owain Glyndŵr’s host.[[cite:t3c-adam-usk]]",
], cy=[
    "## Y castell",
    "Clywir am Gastell Brynbuga gyntaf yn 1138, pan gipiodd y Cymry ef dros dro oddi ar y de Clare. Mae’n debyg mai Richard ‘Strongbow’ de Clare a gododd ei orthwr carreg cyntaf tua 1174, ac ychwanegodd William Marshal y tyrau a’r ward fewnol gaerog. Yn 1431 William ap Thomas o Raglan oedd stiward yr arglwyddiaeth, a gwnaeth ei fab Syr William Herbert y gorthwr yn llety i’r stiward. Dros y canrifoedd bu’n ffermdy, yn ysgol fach ac yn gartref i gasglwr rhedyn, ac ers 1908 bu’n gartref teulu, a’i berchnogion wedi creu gardd o gwmpas yr adfeilion a chadw cofnod gofalus o’i chreu.[[cite:g43-cadw-uskcastle,t3c-uskcastle]]",
    "## Y groes ym Mrynbuga",
    "Yn 1188 pregethodd yr Archesgob Baldwin y Groesgad yng nghastell Brynbuga, gyda chymorth William, esgob Llandaf, a chymerodd tyrfa fawr y groes. Alexander, archddiacon Bangor, a drodd y bregeth i’r Gymraeg i’r bobl.[[cite:t3c-gerald-usk]]",
    "## Rhoddion Adam i’w eglwys",
    "Nid anghofiodd Adam o Frynbuga ei gartref. Tad Edmund Mortimer, arglwydd Brynbuga, a dalodd am ei addysg, ac yn hwyr yn ei oes gadawodd i’w “eglwys enedigol, sef eglwys Brynbuga” lyfrau gwasanaeth wedi’u hysgrifennu o’r newydd iddi a gwisg lawn, gyda thair cōb wedi’u brodio â’i arfau ei hun: ar faes du, dyn noeth yn palu. Yn ei gronicl cofnododd sut y syrthiodd cestyll Brynbuga, Caerllion a Chasnewydd i lu Owain Glyndŵr.[[cite:t3c-adam-usk]]",
])
CITES["t3c-uskcastle"] = dict(short=("Usk Castle", "Castell Brynbuga"), t="About Usk Castle",
    by=("Usk Castle (the owners’ own site)", "Castell Brynbuga (gwefan y perchnogion)"),
    note=("Usk Castle has been a private family home since 1908; before that it was a farmhouse, a dame school and home to a fern collector; Richard ‘Strongbow’ de Clare was allowed to build a castle here after the Norman conquest; after William Herbert, Earl of Pembroke, died at Edgecote in 1469 the castle went to the Crown and was later leased to Roger Williams of Llangybi.",
          "Bu Castell Brynbuga yn gartref teulu preifat ers 1908; cyn hynny bu’n ffermdy, yn ysgol fach ac yn gartref i gasglwr rhedyn; cafodd Richard ‘Strongbow’ de Clare ganiatâd i godi castell yma wedi’r goresgyniad Normanaidd; wedi i William Herbert, Iarll Penfro, farw yn Edgecote yn 1469 aeth y castell i’r Goron ac fe’i prydleswyd wedyn i Roger Williams o Langybi."),
    url="https://uskcastle.com/?p=57", lang="en")

# ---------------------------------------------------------------- Mountain Ash
CITES["t3c-rct-mountainash"] = dict(short=("RCT Heritage Trail", "Llwybr Treftadaeth RhCT"), t="Mountain Ash", by=RCT,
    note=("Mountain Ash grew from 1,614 people in 1841 to 11,463 in 1871; the Aberdare Canal, finished in 1812, was later filled in to make New Cardiff Road, opened in 1933; Duffryn House, home of Henry Austin Bruce, first Lord Aberdare, whose family bought the Duffryn estate in 1747, became the County Grammar School in 1926; Deep Duffryn Colliery was sunk by David Williams from 1850, reaching the four-foot seam at 849 ft after five years, and was sold to John Nixon in 1856; Nixon’s Navigation Colliery, begun in 1855, was said to be the deepest in Wales at 1,350 ft; Sir Walford Davies brought the choirs of the Merthyr, Cynon and Rhondda valleys together in the Three Valleys Festival at the Pavilion from 1930, with Sir Henry Wood and Malcolm Sargent among its conductors; in the Nos Galan races a mystery runner lays a wreath on Guto Nyth Brân’s grave at Llanwynno and carries a torch to Mountain Ash; Tom Richards was the first in 1958 and Ann Packer the first woman in 1965.",
          "Tyfodd Aberpennar o 1,614 o bobl yn 1841 i 11,463 yn 1871; llanwyd Camlas Aberdâr, a orffennwyd yn 1812, yn ddiweddarach i wneud New Cardiff Road, a agorwyd yn 1933; daeth Tŷ Dyffryn, cartref Henry Austin Bruce, Arglwydd Aberdâr cyntaf, y prynodd ei deulu stad Dyffryn yn 1747, yn Ysgol Ramadeg y Sir yn 1926; suddwyd Glofa Deep Duffryn gan David Williams o 1850, gan gyrraedd y wythïen pedair troedfedd ar 849 troedfedd wedi pum mlynedd, a’i gwerthu i John Nixon yn 1856; dywedid mai Glofa Navigation Nixon, a ddechreuwyd yn 1855, oedd y ddyfnaf yng Nghymru, 1,350 troedfedd; dygodd Syr Walford Davies gorau cymoedd Merthyr, Cynon a Rhondda ynghyd yng Ngŵyl y Tri Chwm yn y Pafiliwn o 1930, gyda Syr Henry Wood a Malcolm Sargent ymhlith ei harweinyddion; yn rasys Nos Galan mae rhedwr dirgel yn gosod torch ar fedd Guto Nyth Brân yn Llanwynno ac yn cario ffagl i Aberpennar; Tom Richards oedd y cyntaf yn 1958 ac Ann Packer y fenyw gyntaf yn 1965."),
    url="https://web.archive.org/web/20110718143934/http://webapps.rhondda-cynon-taff.gov.uk/heritagetrail/cynon/mountain_ash/mountainash.htm", lang="en")
ADD["town-mountain-ash"] = dict(en=[
    "## From farms to a town",
    "Until about 1850 Mountain Ash was a quiet country place, touched only by the canal. Then came the deep pits: David Williams began sinking Deep Duffryn in 1850 and took five years to reach the Four Feet seam through soft, sandy ground, and John Nixon, who bought it in 1856, went on to sink the Navigation Colliery, said to be the deepest in Wales at 1,350 feet. The town grew from 1,614 people in 1841 to 11,463 in 1871, and the old canal was later filled in to make New Cardiff Road, opened in 1933.[[cite:t3c-rct-mountainash]]",
    "## Duffryn House",
    "Duffryn House was the home of Henry Austin Bruce, the first Lord Aberdare, whose family had bought the Duffryn estate in 1747. In 1926 it became the County Grammar School, and lessons were taught there until 1983.[[cite:t3c-rct-mountainash]]",
    "## The Three Valleys Festival",
    "Sir Walford Davies wanted to give the unemployed of the valleys a people’s festival, and from May 1930 the choirs of the Merthyr, Cynon and Rhondda valleys came together in the Pavilion at Mountain Ash, with cheap tickets and late trains. The first festival had three guest conductors, Sir Henry Wood, Malcolm Sargent and W. Gillies Whittaker, and Sargent came back again and again.[[cite:t3c-rct-mountainash]]",
    "## The mystery runner",
    "Each New Year’s Eve a famous sports star, the mystery runner, lays a wreath on Guto Nyth Brân’s grave at Llanwynno and carries a flaming torch down to Mountain Ash to light the beacon that starts the races. Tom Richards, the Olympic silver medallist, was the first in 1958, and Ann Packer the first woman, in 1965.[[cite:t3c-rct-mountainash]]",
], cy=[
    "## O ffermydd i dref",
    "Hyd tua 1850 lle tawel gwledig oedd Aberpennar, a dim ond y gamlas wedi cyffwrdd ag ef. Yna daeth y pyllau dwfn: dechreuodd David Williams suddo Deep Duffryn yn 1850 a chymerodd bum mlynedd i gyrraedd y wythïen Pedair Troedfedd trwy dir meddal, tywodlyd, ac aeth John Nixon, a’i prynodd yn 1856, ymlaen i suddo Glofa Navigation, y dywedid mai hi oedd y ddyfnaf yng Nghymru, 1,350 troedfedd. Tyfodd y dref o 1,614 o bobl yn 1841 i 11,463 yn 1871, a llanwyd yr hen gamlas yn ddiweddarach i wneud New Cardiff Road, a agorwyd yn 1933.[[cite:t3c-rct-mountainash]]",
    "## Tŷ Dyffryn",
    "Tŷ Dyffryn oedd cartref Henry Austin Bruce, Arglwydd Aberdâr cyntaf, y prynodd ei deulu stad Dyffryn yn 1747. Yn 1926 daeth yn Ysgol Ramadeg y Sir, a bu gwersi yno hyd 1983.[[cite:t3c-rct-mountainash]]",
    "## Gŵyl y Tri Chwm",
    "Roedd Syr Walford Davies am roi gŵyl y bobl i ddi-waith y cymoedd, ac o fis Mai 1930 daeth corau cymoedd Merthyr, Cynon a Rhondda ynghyd ym Mhafiliwn Aberpennar, gyda thocynnau rhad a threnau hwyr. Roedd tri arweinydd gwadd yn yr ŵyl gyntaf, Syr Henry Wood, Malcolm Sargent a W. Gillies Whittaker, a daeth Sargent yn ôl dro ar ôl tro.[[cite:t3c-rct-mountainash]]",
    "## Y rhedwr dirgel",
    "Bob Nos Galan mae seren chwaraeon enwog, y rhedwr dirgel, yn gosod torch ar fedd Guto Nyth Brân yn Llanwynno ac yn cario ffagl ynghyn i lawr i Aberpennar i gynnau’r goelcerth sy’n cychwyn y rasys. Tom Richards, enillydd medal arian yn y Gemau Olympaidd, oedd y cyntaf yn 1958, ac Ann Packer y fenyw gyntaf, yn 1965.[[cite:t3c-rct-mountainash]]",
])

# ---------------------------------------------------------------- Blaenavon
ADD["town-blaenavon"] = dict(en=[
    "## A town at the head of the valley",
    "Blaenavon lies high at the head of the Afon Lwyd, its lowest streets 300 metres above the sea and the moorland ridges of Cefn Coch, Coity Mountain and the Blorenge rising to almost 600 metres around it. For centuries the hills were sheep pasture; iron ore was dug here on a small scale from the 1670s, and the great age began with the ironworks of 1789.[[cite:g09-ggat-blaenavon]]",
    "## Iron moved by water",
    "The furnace bank and its two casting houses still stand, with Stack Square, a group of the first workers’ cottages, beside them. After 1839 a water balance lift was built to raise trams of iron from one level to the next, so that they could go by tramroad to the forge at Garnddyrys and on to the Brecknock and Abergavenny Canal. In 1815 a tunnel was opened at Pwll Du to bring limestone from the quarries to the north.[[cite:g09-ggat-blaenavon]]",
    "## Church, school and hall",
    "Beside St Peter’s stands the school built and endowed in 1816 in memory of Samuel Hopkins for the children of his workers, and in its churchyard are five stone chest tombs with cast-iron lids, one of them his. The town that grew around them keeps Horeb Chapel of 1862, the police station of 1867 and the Workmen’s Hall and Institute of 1894.[[cite:g09-ggat-blaenavon,t3c-coflein-stpeter]]",
    "## Big Pit",
    "Big Pit was sunk to its present depth in 1880, but its workings take in far older ones, such as the Forge Level, driven in 1812 to feed the ironworks. It closed as a working mine in 1980, and visitors now go 90 metres underground, past engine houses and stables, below the steel headgear of 1921.[[cite:g09-ggat-blaenavon]]",
], cy=[
    "## Tref ym mhen y cwm",
    "Saif Blaenafon yn uchel ym mhen yr Afon Lwyd, ei strydoedd isaf 300 metr uwchlaw’r môr a chribau rhostir Cefn Coch, Mynydd y Coity a’r Blorens yn codi i bron 600 metr o’i chwmpas. Am ganrifoedd porfa defaid oedd y bryniau; cloddiwyd mwyn haearn yma ar raddfa fach o’r 1670au, a dechreuodd yr oes fawr gyda gwaith haearn 1789.[[cite:g09-ggat-blaenavon]]",
    "## Haearn a symudwyd â dŵr",
    "Mae rhes y ffwrneisi a’i dau dŷ castio yn sefyll o hyd, gyda Stack Square, grŵp o fythynnod cyntaf y gweithwyr, wrth eu hymyl. Wedi 1839 codwyd lifft cydbwysedd dŵr i godi tramiau o haearn o un lefel i’r nesaf, er mwyn iddynt fynd ar dramffordd i’r efail yn Garnddyrys ac ymlaen i Gamlas Brycheiniog a’r Fenni. Yn 1815 agorwyd twnnel ym Mhwll Du i ddod â chalchfaen o’r chwareli i’r gogledd.[[cite:g09-ggat-blaenavon]]",
    "## Eglwys, ysgol a neuadd",
    "Wrth ymyl Eglwys San Pedr saif yr ysgol a godwyd ac a waddolwyd yn 1816 er cof am Samuel Hopkins i blant ei weithwyr, ac yn y fynwent mae pum cist-feddrod carreg â chaeadau haearn bwrw, un ohonynt yn eiddo iddo ef. Mae’r dref a dyfodd o’u cwmpas yn cadw Capel Horeb o 1862, swyddfa’r heddlu o 1867 a Neuadd a Sefydliad y Gweithwyr o 1894.[[cite:g09-ggat-blaenavon,t3c-coflein-stpeter]]",
    "## Y Pwll Mawr",
    "Suddwyd y Pwll Mawr i’w ddyfnder presennol yn 1880, ond mae ei weithfeydd yn cynnwys rhai llawer hŷn, megis Lefel yr Efail, a dorrwyd yn 1812 i fwydo’r gwaith haearn. Caeodd fel pwll gweithio yn 1980, ac mae ymwelwyr bellach yn mynd 90 metr dan ddaear, heibio i dai injan a stablau, islaw ffrâm ddur pen pwll 1921.[[cite:g09-ggat-blaenavon]]",
])
CITES["t3c-coflein-stpeter"] = dict(short=("Coflein", "Coflein"), t="St Peter’s Church, Church Road, Blaenavon (NPRN 96484)", by=COFLEIN,
    note=("Built in 1804 for the ironmasters Tom Hill and Sam Hopkins and given to the parish; its cast-iron features made it an advertisement for the works; the churchyard has a fine group of five stone chest tombs with cast-iron slabs, one belonging to Sam Hopkins.",
          "Codwyd yn 1804 i’r meistri haearn Tom Hill a Sam Hopkins a’i rhoi i’r plwyf; roedd ei nodweddion haearn bwrw yn hysbyseb i’r gwaith; yn y fynwent mae grŵp gwych o bum cist-feddrod carreg â slabiau haearn bwrw, un yn eiddo i Sam Hopkins."),
    url="https://coflein.gov.uk/en/site/96484", lang="en")

# ---------------------------------------------------------------- Bargoed
ADD["town-bargoed"] = dict(en=[
    "## The little Austins",
    "The pedal car began as an idea of Leonard Lord, chairman of Austin, and every J40 was built like a full-sized Austin, with working headlights and horn, detachable wheels on Dunlop tyres, vinyl seats and a bonnet and boot that opened. At the opening in 1949 a five-year-old boy, Paul Matthews, drove a Pathfinder pedal car to the factory door and handed the scissors to the chairman of Gelligaer Urban Council. The factory also trained many Austin workers before they went on to build full-sized cars.[[cite:g09-co-austin]]",
    "## Remembering the factory",
    "The last J40 was pedalled off the line in 1971, and the factory was pulled down in the early 2000s. A blue plaque now stands at Tir y Berth Primary School nearby, unveiled by Mike Sheehan, the first trainee manager, and David Hook, the longest-serving and last employee, with the last J40 and an early Pathfinder on show beside them.[[cite:g09-co-austin]]",
    "## How Hanbury Road began",
    "The Baptists of Hanbury Road first met in halls across the street under John Llewellen of the Rhymney Railway Company, and held their first baptisms near the Bargoed viaduct in 1896. Their schoolrooms were ready by 1899, and the chapel itself, built by R. T. Burns of Bargoed in red brick with grey Forest of Dean stone, followed in 1906. Inside, a deep gallery rests on columns cast by Macfarlane of Glasgow, and the pulpit rises high above the great seat.[[cite:g09-cadw-hanbury]]",
    "## From the pit to the party",
    "Morgan Phillips started work at twelve on the surface of a colliery, and by his early twenties was secretary of the Labour Party in Bargoed and chairman of the Bargoed Steam Coal Lodge. After two years at the Labour College in London he rose to lead the party’s organisation, and he was called virtually the architect of the rise in its fortunes that brought six years of Labour government.[[cite:g09-dwb-phillips]]",
], cy=[
    "## Yr Austins bach",
    "Syniad Leonard Lord, cadeirydd Austin, oedd y car pedalau, ac adeiladwyd pob J40 fel Austin maint llawn, gyda goleuadau blaen a chorn a weithiai, olwynion datodadwy ar deiars Dunlop, seddau finyl a bonet a bŵt a agorai. Yn yr agoriad yn 1949 gyrrodd bachgen pump oed, Paul Matthews, gar pedalau Pathfinder at ddrws y ffatri a rhoi’r siswrn i gadeirydd Cyngor Dosbarth Trefol Gelli-gaer. Hyfforddodd y ffatri hefyd lawer o weithwyr Austin cyn iddynt fynd ymlaen i adeiladu ceir maint llawn.[[cite:g09-co-austin]]",
    "## Cofio’r ffatri",
    "Pedlwyd y J40 olaf oddi ar y lein yn 1971, a thynnwyd y ffatri i lawr ddechrau’r 2000au. Mae plac glas bellach yn Ysgol Gynradd Tir y Berth gerllaw, a ddadorchuddiwyd gan Mike Sheehan, y rheolwr dan hyfforddiant cyntaf, a David Hook, y gweithiwr hwyaf ei wasanaeth a’r olaf, gyda’r J40 olaf a Pathfinder cynnar i’w gweld wrth eu hochr.[[cite:g09-co-austin]]",
    "## Sut y dechreuodd Hanbury Road",
    "Cyfarfu Bedyddwyr Hanbury Road gyntaf mewn neuaddau dros y stryd dan arweiniad John Llewellen o Gwmni Rheilffordd Rhymni, a chynnal eu bedyddiadau cyntaf ger traphont Bargod yn 1896. Roedd eu hysgoldai’n barod erbyn 1899, a dilynodd y capel ei hun yn 1906, a godwyd gan R. T. Burns o Fargod o frics coch gyda charreg lwyd o Fforest y Ddena. Y tu mewn mae oriel ddofn ar golofnau a fwriwyd gan Macfarlane o Glasgow, a’r pulpud yn codi’n uchel uwchben y sedd fawr.[[cite:g09-cadw-hanbury]]",
    "## O’r pwll i’r blaid",
    "Dechreuodd Morgan Phillips weithio yn ddeuddeg oed ar wyneb glofa, ac erbyn ei ugeiniau cynnar roedd yn ysgrifennydd y Blaid Lafur ym Margod ac yn gadeirydd Cyfrinfa Bargoed Steam Coal. Wedi dwy flynedd yng Ngholeg Llafur Llundain cododd i arwain trefniadaeth y blaid, a galwyd ef bron yn bensaer y cynnydd yn ei ffawd a ddaeth â chwe blynedd o lywodraeth Lafur.[[cite:g09-dwb-phillips]]",
])

# ---------------------------------------------------------------- Briton Ferry
CITES["t3c-morgan-britonferry"] = dict(short=("Morgan, Place-Names", "Morgan, Enwau Lleoedd"), t="Briton Ferry; Burton", by=MORGAN,
    note=("In the sixteenth century the Welsh name was Llan-is-awel, the sheltered church, but the most popular form is Llansawel, from the church being dedicated to Sawyl Benuchel; old manuscripts call the place Berton Ferry and Brittone Ferry, and it was once called Burton Ferry; some say Morgan ab Caradog ab Iestyn raised a wooden tower by the river to stop the Normans crossing the ferry on their way from Ogmore to Kidwelly.",
          "Yn yr unfed ganrif ar bymtheg yr enw Cymraeg oedd Llan-is-awel, yr eglwys gysgodol, ond y ffurf fwyaf poblogaidd yw Llansawel, am fod yr eglwys wedi’i chysegru i Sawyl Benuchel; geilw hen lawysgrifau’r lle yn Berton Ferry a Brittone Ferry, ac fe’i gelwid unwaith yn Burton Ferry; dywed rhai i Forgan ab Caradog ab Iestyn godi tŵr pren ar lan yr afon i atal y Normaniaid rhag croesi’r fferi ar eu ffordd o Aberogwr i Gydweli."),
    url=MORGAN_URL, lang="en")
ADD["town-briton-ferry"] = dict(en=[
    "## Llansawel",
    "The Welsh name is Llansawel, from the church of Sawyl Benuchel; in the 1500s it was also written Llan-is-awel, the sheltered church. Old manuscripts call the English town Berton Ferry or Brittone Ferry, for this was the crossing of the River Neath. It is said that Morgan, son of Caradog ab Iestyn, raised a wooden tower beside the river to stop the Normans crossing the ferry on their way west from Ogmore to Kidwelly.[[cite:t3c-morgan-britonferry]]",
    "## Inside Brunel’s dock",
    "A plan of 1882 shows the floating dock 512 metres long and 131 metres wide, its sides banked with slag from the ironworks, and railway sidings running along both sides to cranes, staithes and coal stages. Brunel’s buoyant gate, 9.6 metres high, was opened at high tide and swung back into a recess made for it, worked by power from the square stone hydraulic tower that still stands, roofless now, beside the entrance. A stone jetty ending in a round bastion guarded the way in from the river.[[cite:g08-cadw-btdock]]",
    "## The engine house",
    "In 1910 the ironworks put in a new vertical blowing engine, made by Richardson, Westgarth and Company of Middlesbrough, to drive air into its blast furnaces, and the tall engine house built for it still stands by the docks. It is listed as one of the few buildings left of the iron and steel works that grew up along the coast of Wales in the 1800s and early 1900s.[[cite:g08-blb-btiron]]",
], cy=[
    "## Llansawel",
    "Llansawel yw’r enw Cymraeg, o eglwys Sawyl Benuchel; yn y 1500au fe’i hysgrifennwyd hefyd yn Llan-is-awel, yr eglwys gysgodol. Mae hen lawysgrifau’n galw’r dref yn Berton Ferry neu Brittone Ferry yn Saesneg, gan mai dyma fan croesi afon Nedd. Dywedir i Forgan, mab Caradog ab Iestyn, godi tŵr pren ar lan yr afon i atal y Normaniaid rhag croesi’r fferi ar eu ffordd tua’r gorllewin o Aberogwr i Gydweli.[[cite:t3c-morgan-britonferry]]",
    "## Y tu mewn i ddoc Brunel",
    "Mae cynllun o 1882 yn dangos y doc arnofio yn 512 metr o hyd a 131 metr o led, ei ochrau wedi’u codi â slag o’r gwaith haearn, a seidins rheilffordd yn rhedeg ar hyd y ddwy ochr at graeniau, stathau a llwyfannau glo. Agorid giât arnofiol Brunel, 9.6 metr o uchder, ar benllanw a’i throi’n ôl i gilfach a wnaed iddi, wedi’i gweithio gan bŵer o’r tŵr hydrolig carreg sgwâr sy’n sefyll o hyd, heb do bellach, wrth y fynedfa. Gwarchodai glanfa garreg yn gorffen mewn bastiwn crwn y ffordd i mewn o’r afon.[[cite:g08-cadw-btdock]]",
    "## Y tŷ injan",
    "Yn 1910 gosododd y gwaith haearn injan chwythu fertigol newydd, o waith Richardson, Westgarth a’u Cwmni o Middlesbrough, i yrru aer i’w ffwrneisi chwyth, ac mae’r tŷ injan tal a godwyd iddi yn sefyll o hyd ger y dociau. Mae’n rhestredig fel un o’r ychydig adeiladau sydd ar ôl o’r gweithfeydd haearn a dur a dyfodd ar hyd arfordir Cymru yn y 1800au a dechrau’r 1900au.[[cite:g08-blb-btiron]]",
])

# ---------------------------------------------------------------- Chepstow
ADD["town-chepstow"] = dict(en=[
    "## The Civil War",
    "In the Civil War Chepstow Castle was held for the king, and Sir Nicholas Kemeys of Cefn Mabli, made a baronet in 1642, was killed defending it. Afterwards the castle became a prison: the regicide Harry Marten was kept there for twenty years. William Coxe, touring Monmouthshire in 1801, heard that Marten’s guards sometimes let him visit St Pierre, where Thomas Lewis, a loyal royalist, made him welcome all the same, and that Marten gave him his portrait in thanks.[[cite:g72-coxe-chepstow]]",
    "## Where the long walks begin",
    "Two of the great walking routes of Wales start here. The Wye Valley Walk follows the river for 136 miles from the uplands of mid Wales and ends in the shadow of Chepstow’s clifftop castle. Offa’s Dyke Path, opened in the summer of 1971, runs 177 miles along the border from Sedbury Cliffs near Chepstow, on the Severn, to Prestatyn on the north coast.[[cite:g11-wvw,g11-nt-offa]]",
    "## Chepstow races",
    "Racing at the present course began in 1926, in the grounds of the Piercefield Park estate, and a huge crowd came to the first meeting on 9 August. In 1933 Gordon Richards rode eleven winners in a row here. Since 1949 Chepstow has been the home of the Welsh Grand National, first run in 1895, now the great race of the day after Christmas.[[cite:g11-chepstow-racecourse]]",
    "## Eddie Parris",
    "John ‘Eddie’ Parris was born in 1911 and grew up at Pwllmeyric, by Chepstow, and played for Chepstow Town as a teenager before joining Bradford Park Avenue. In December 1931, against Ireland in Belfast, the winger became the first black footballer to play for Wales.[[cite:g11-faw-parris]]",
], cy=[
    "## Y Rhyfel Cartref",
    "Yn y Rhyfel Cartref daliwyd Castell Cas-gwent dros y brenin, a lladdwyd Syr Nicholas Kemeys o Gefn Mabli, a wnaed yn farwnig yn 1642, wrth ei amddiffyn. Wedyn daeth y castell yn garchar: cadwyd y brenin-laddwr Harry Marten yno am ugain mlynedd. Clywodd William Coxe, ar ei daith trwy Sir Fynwy yn 1801, fod gwarchodwyr Marten weithiau’n gadael iddo ymweld â St Pierre, lle croesawyd ef serch hynny gan Thomas Lewis, brenhinwr ffyddlon, ac i Marten roi ei bortread iddo yn ddiolch.[[cite:g72-coxe-chepstow]]",
    "## Lle mae’r teithiau hir yn cychwyn",
    "Mae dau o lwybrau cerdded mawr Cymru yn cychwyn yma. Mae Llwybr Dyffryn Gwy yn dilyn yr afon am 136 milltir o ucheldir canolbarth Cymru ac yn gorffen yng nghysgod castell Cas-gwent ar ben y clogwyn. Mae Llwybr Clawdd Offa, a agorwyd yn haf 1971, yn rhedeg 177 milltir ar hyd y ffin o Glogwyni Sedbury ger Cas-gwent, ar Hafren, i Brestatyn ar arfordir y gogledd.[[cite:g11-wvw,g11-nt-offa]]",
    "## Rasys Cas-gwent",
    "Dechreuodd rasio ar y cwrs presennol yn 1926, ar dir stad Piercefield, a daeth tyrfa enfawr i’r cyfarfod cyntaf ar 9 Awst. Yn 1933 marchogodd Gordon Richards un ar ddeg o enillwyr yn olynol yma. Ers 1949 Cas-gwent yw cartref Grand National Cymru, a redwyd gyntaf yn 1895, sydd bellach yn ras fawr y diwrnod wedi’r Nadolig.[[cite:g11-chepstow-racecourse]]",
    "## Eddie Parris",
    "Ganed John ‘Eddie’ Parris yn 1911 a’i fagu ym Mhwllmeurig, ger Cas-gwent, a chwaraeodd i Chepstow Town yn ei arddegau cyn ymuno â Bradford Park Avenue. Ym mis Rhagfyr 1931, yn erbyn Iwerddon ym Melffast, daeth yr asgellwr y pêl-droediwr du cyntaf i chwarae dros Gymru.[[cite:g11-faw-parris]]",
])

# ---------------------------------------------------------------- Clydach
CITES["t3c-pcw-llangiwg"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Time Line, Llangiwg and neighbouring parishes",
    by=("People’s Collection Wales (from the Cwmgors local history pages)", "Casgliad y Werin Cymru (o dudalennau hanes lleol Cwm-gors)"),
    note=("A timeline of the upper Swansea valley: Cefn Celfi farm, Pontardawe, first mentioned in 1493; the first wooden bridge recorded at Pontardawe in 1583; £200 voted by the county for a stone bridge there in 1767; Richard Parsons leased a forge at Clydach-on-Tawe for 65 years from Sir H. Mackworth in 1787; Holly Street bridge built over the new canal in 1796; Carpenter’s Row, Pontardawe, 1830; Adulam Baptist and Horeb Welsh Wesleyan chapels, Pontardawe, 1845; Cae’r Doc boat-building yard 1850; the railway from Swansea to Pontardawe 1860; William Parsons sold the Pontardawe tinplate works to William Gilbertson in 1861; St Peter’s church founded by William Parsons in 1862, and the British and first National schools built at Clydach that year; Soar chapel 1866; William Gilbertson’s reading room of 1869, later the Palace cinema.",
          "Llinell amser o gwm Tawe uchaf: sôn gyntaf am fferm Cefn Celfi, Pontardawe, yn 1493; y bont bren gyntaf a gofnodwyd ym Mhontardawe yn 1583; £200 gan y sir am bont garreg yno yn 1767; prydlesodd Richard Parsons efail yng Nghlydach ar Dawe am 65 mlynedd gan Syr H. Mackworth yn 1787; codwyd pont Holly Street dros y gamlas newydd yn 1796; Carpenter’s Row, Pontardawe, 1830; capeli Adulam y Bedyddwyr a Horeb y Wesleaid Cymraeg, Pontardawe, 1845; iard adeiladu cychod Cae’r Doc 1850; y rheilffordd o Abertawe i Bontardawe 1860; gwerthodd William Parsons waith tunplat Pontardawe i William Gilbertson yn 1861; sefydlwyd Eglwys San Pedr gan William Parsons yn 1862, a chodwyd yr ysgol Frutanaidd a’r ysgol Genedlaethol gyntaf yng Nghlydach y flwyddyn honno; capel Soar 1866; ystafell ddarllen William Gilbertson o 1869, sinema’r Palace yn ddiweddarach."),
    url="https://www.peoplescollection.wales/story/887041", lang="en")
CITES["t3c-morgan-clydach"] = dict(short=("Morgan, Place-Names", "Morgan, Enwau Lleoedd"), t="Clyd; ach (introduction)", by=MORGAN,
    note=("Clyd means sheltering, warm, comfortable, found in Clydach, Clydlyn, Clyde and other names; ach is an old word for water, and many brooks and rivers are called Clydach, sheltering water.",
          "Ystyr clyd yw cysgodol, cynnes, cysurus, ac mae i’w gael yn Clydach, Clydlyn, Clyde ac enwau eraill; hen air am ddŵr yw ach, a gelwir llawer o nentydd ac afonydd yn Clydach, y dŵr cysgodol."),
    url=MORGAN_URL, lang="en")
CITES["t3c-scs-water"] = dict(short=("Swansea Canal Society", "Cymdeithas Camlas Abertawe"), t="Swansea Canal History (Clive Reed, 2016)",
    by=("Clive Reed, Swansea Canal Society", "Clive Reed, Cymdeithas Camlas Abertawe"),
    note=("The canal had 36 locks, raising it 372 feet; its aqueducts and locks were built with hydraulic mortar instead of puddled clay; forty-two water-powered installations used its water, more per mile than any other canal in Britain; over sixty companies with over 450 barges used it between 1794 and 1875, among them the Morriston Pottery and the Rose Copper Works; the society’s volunteers hold regular work parties at Clydach Lock.",
          "Roedd gan y gamlas 36 o lifddorau, yn ei chodi 372 troedfedd; adeiladwyd ei thraphontydd dŵr a’i llifddorau â morter hydrolig yn lle clai pwdl; defnyddiai dau a deugain o osodiadau a yrrid gan ddŵr ei dŵr, mwy y filltir nag unrhyw gamlas arall ym Mhrydain; defnyddiodd dros drigain o gwmnïau gyda dros 450 o fadau hi rhwng 1794 ac 1875, yn eu plith Crochendy Treforys a Gwaith Copr y Rose; cynhelir partïon gwaith rheolaidd gan wirfoddolwyr y gymdeithas wrth Loc Clydach."),
    url="https://www.swanseacanalsociety.com/swansea-canal-history/", lang="en")
ADD["town-clydach"] = dict(en=[
    "## A sheltered water",
    "Clydach takes its name from its river. Thomas Morgan read it as clyd, sheltering or warm, with ach, an old word for water: the sheltered water. There are many brooks and rivers called Clydach in Wales, and the same clyd is heard in names such as Clydlyn and the Clyde.[[cite:t3c-morgan-clydach]]",
    "## Forge, school and chapel",
    "Iron was worked here long before the nickel. In 1787 Richard Parsons took a lease of a forge at Clydach-on-Tawe for sixty-five years from Sir H. Mackworth. As the village grew, a British school and the first National school were both built at Clydach in 1862.[[cite:t3c-pcw-llangiwg]]",
    "## A canal driven by water",
    "The canal that crosses the river at Clydach was a marvel of its time. Its 36 locks raised it 372 feet, and its locks and aqueducts were sealed with hydraulic mortar instead of tons of clay. Forty-two mills, forges, furnaces and works drew their power from its water, more for every mile than on any other canal in Britain. Today volunteers of the Swansea Canal Society meet for work parties at Clydach Lock.[[cite:t3c-scs-water]]",
    "## Inside the Mond",
    "Mond’s process refined the nickel with the help of carbon monoxide, and the gases it needs are kept in tall dry gasholders, the first built in 1958 and the last in 1970. It is the last non-ferrous works left in the Swansea valley, and a statue of Sir Ludwig Mond stands opposite its main entrance.[[cite:g08-coflein-mond]]",
], cy=[
    "## Dŵr cysgodol",
    "O’i hafon y caiff Clydach ei henw. Darllenai Thomas Morgan ef fel clyd, cysgodol neu gynnes, gydag ach, hen air am ddŵr: y dŵr cysgodol. Mae llawer o nentydd ac afonydd o’r enw Clydach yng Nghymru, a chlywir yr un clyd mewn enwau megis Clydlyn a Clyde.[[cite:t3c-morgan-clydach]]",
    "## Gefail, ysgol a chapel",
    "Gweithid haearn yma ymhell cyn y nicel. Yn 1787 cymerodd Richard Parsons brydles ar efail yng Nghlydach ar Dawe am bum mlynedd a thrigain gan Syr H. Mackworth. Wrth i’r pentref dyfu, codwyd ysgol Frutanaidd a’r ysgol Genedlaethol gyntaf yng Nghlydach yn 1862.[[cite:t3c-pcw-llangiwg]]",
    "## Camlas a yrrwyd gan ddŵr",
    "Roedd y gamlas sy’n croesi’r afon yng Nghlydach yn rhyfeddod yn ei dydd. Codai ei 36 o lifddorau hi 372 troedfedd, a seliwyd ei llifddorau a’i thraphontydd dŵr â morter hydrolig yn lle tunelli o glai. Câi dau a deugain o felinau, gefeiliau, ffwrneisi a gweithfeydd eu pŵer o’i dŵr, mwy am bob milltir nag ar unrhyw gamlas arall ym Mhrydain. Heddiw mae gwirfoddolwyr Cymdeithas Camlas Abertawe yn cyfarfod i weithio wrth Loc Clydach.[[cite:t3c-scs-water]]",
    "## Y tu mewn i’r Mond",
    "Roedd proses Mond yn puro’r nicel â chymorth carbon monocsid, a chedwir y nwyon sydd eu hangen mewn daliedyddion nwy sych tal, y cyntaf a godwyd yn 1958 a’r olaf yn 1970. Dyma’r gwaith metel anfferrus olaf yng nghwm Tawe, a saif cerflun o Syr Ludwig Mond gyferbyn â’i brif fynedfa.[[cite:g08-coflein-mond]]",
])

# ---------------------------------------------------------------- Raglan
CITES["t3c-evans-raglan"] = dict(short=("Evans, Wales and the Wars of the Roses", "Evans, Wales and the Wars of the Roses"), t="Wales and the Wars of the Roses (1915), chapters on the French wars and the Yorkists",
    by=("H. T. Evans, Cambridge University Press, 1915, Internet Archive", "H. T. Evans, Gwasg Prifysgol Caergrawnt, 1915, Internet Archive"),
    note=("Gwladys, daughter of Dafydd Gam, became the mother of the Herberts of Raglan; Sir William ap Thomas held one knight’s fee in Raglan in 1425 from Edmund, earl of March, and sat on the Duke of York’s military council in France; Lewis Glyn Cothi was intimate with the Herberts of Raglan; at Edward IV’s coronation in 1461 Sir William Herbert was made Lord Herbert of Raglan, Chepstow and Gower; Stowe states that Jasper Tudor found Henry of Richmond at Raglan.",
          "Daeth Gwladys, merch Dafydd Gam, yn fam i Herbertiaid Rhaglan; daliai Syr William ap Thomas un ffi marchog yn Rhaglan yn 1425 gan Edmwnd, iarll y Mers, ac eisteddai ar gyngor milwrol Dug Iorc yn Ffrainc; roedd Lewys Glyn Cothi yn gyfarwydd â Herbertiaid Rhaglan; yng nghoroni Edward IV yn 1461 gwnaed Syr William Herbert yn Arglwydd Herbert o Raglan, Cas-gwent a Gŵyr; dywed Stowe i Siasbar Tudur gael Harri o Richmond yn Rhaglan."),
    url="https://archive.org/stream/cu31924028052441/cu31924028052441_djvu.txt", lang="en")
CITES["t3c-guto-wars"] = dict(short=("Guto’r Glyn’s Wales", "Cymru Guto’r Glyn"), t="Wales and the wars",
    by=("Guto’r Glyn project, Swansea University", "Prosiect Guto’r Glyn, Prifysgol Abertawe"),
    note=("Among the foremost uchelwyr who supported the house of York in Wales were the Herberts of Raglan; Guto’r Glyn’s patrons included Sir William Herbert, earl of Pembroke, his father Sir William ap Thomas of Raglan, his brother Sir Richard Herbert of Coldbrook and his sons.",
          "Ymhlith yr uchelwyr amlycaf a gefnogai dŷ Iorc yng Nghymru roedd Herbertiaid Rhaglan; ymhlith noddwyr Guto’r Glyn roedd Syr William Herbert, iarll Penfro, ei dad Syr William ap Thomas o Raglan, ei frawd Syr Richard Herbert o Goldbrook a’i feibion."),
    url="https://gutoswales.swansea.ac.uk/gutoswales/ygad-rhyfelrhos-cymru.php", lang="en")
ADD["town-raglan"] = dict(en=[
    "## The family of Raglan",
    "The Herberts of Raglan were Welsh to the bone. Their mother was Gwladys, daughter of Dafydd Gam, and their father, Sir William ap Thomas, already held land at Raglan in 1425 and sat on the Duke of York’s council of war in France. When Edward IV was crowned in 1461 their son William was made Lord Herbert of Raglan, Chepstow and Gower.[[cite:t3c-evans-raglan]]",
    "## A house of poets",
    "Raglan was a home of Welsh poetry. Guto’r Glyn sang to Sir William ap Thomas, to William Herbert, to his brother Sir Richard Herbert of Coldbrook and to his sons, and Lewis Glyn Cothi, who knew every Welshman of note in his day, was a friend of the Herberts of Raglan.[[cite:t3c-guto-wars,t3c-evans-raglan]]",
    "## Harri and Jasper",
    "Harri Tudur spent his boyhood at Raglan, and the chronicler Stowe tells that it was at Raglan that his uncle Jasper Tudor found him when the wheel of war turned in 1470.[[cite:t3c-evans-raglan]]",
    "## Church and crosses",
    "St Cadoc’s church stands by the main crossroads of the village, entered through a lychgate of the 1800s, and a medieval cross stands in its churchyard beneath a great yew. Castle Street runs north from Beaufort Square up towards the castle. Out on Broom Lane, in a cottage garden at Croes Lwyd, stands a stone cross carved from a single piece of stone, one of the few medieval crosses in south-east Wales (Gwent and Morgannwg) to have come through the Reformation.[[cite:g74-blb-raglan,g74-cadw-croeslwyd]]",
], cy=[
    "## Teulu Rhaglan",
    "Roedd Herbertiaid Rhaglan yn Gymry i’r carn. Eu mam oedd Gwladys, merch Dafydd Gam, ac roedd eu tad, Syr William ap Thomas, eisoes yn dal tir yn Rhaglan yn 1425 ac yn eistedd ar gyngor rhyfel Dug Iorc yn Ffrainc. Pan goronwyd Edward IV yn 1461 gwnaed eu mab William yn Arglwydd Herbert o Raglan, Cas-gwent a Gŵyr.[[cite:t3c-evans-raglan]]",
    "## Tŷ’r beirdd",
    "Roedd Rhaglan yn gartref i farddoniaeth Gymraeg. Canodd Guto’r Glyn i Syr William ap Thomas, i William Herbert, i’w frawd Syr Richard Herbert o Goldbrook ac i’w feibion, ac roedd Lewys Glyn Cothi, a adwaenai bob Cymro o bwys yn ei ddydd, yn gyfaill i Herbertiaid Rhaglan.[[cite:t3c-guto-wars,t3c-evans-raglan]]",
    "## Harri a Siasbar",
    "Treuliodd Harri Tudur ei blentyndod yn Rhaglan, a dywed y croniclwr Stowe mai yn Rhaglan y cafodd ei ewythr Siasbar Tudur ef pan drodd olwyn y rhyfel yn 1470.[[cite:t3c-evans-raglan]]",
    "## Eglwys a chroesau",
    "Saif Eglwys Sant Cadog wrth brif groesffordd y pentref, a cheir mynediad iddi trwy borth mynwent o’r 1800au, ac mae croes ganoloesol yn sefyll yn ei mynwent dan ywen fawr. Mae Castle Street yn rhedeg tua’r gogledd o Sgwâr Beaufort i fyny at y castell. Allan ar Broom Lane, mewn gardd bwthyn yn Croes Lwyd, saif croes garreg wedi’i cherfio o un darn o garreg, un o’r ychydig groesau canoloesol yn ne-ddwyrain Cymru (Gwent a Morgannwg) i oroesi’r Diwygiad.[[cite:g74-blb-raglan,g74-cadw-croeslwyd]]",
])

# ---------------------------------------------------------------- Pontypool
CITES["t3c-morgan-pontypool"] = dict(short=("Morgan, Place-Names", "Morgan, Enwau Lleoedd"), t="Pontypool (p. 178)", by=MORGAN,
    note=("Some derive the name from Pont-y-pwll, a bridge over a pool in the river Llwyd; Morgan holds the correct form to be Pont-ap-Howell, the bridge of the son of Howell, from its builder; some say this was Dafydd ap Howel, a parson of Trevethin, and a Lord Howell is said to have lived in the neighbourhood in Queen Elizabeth’s reign.",
          "Mae rhai’n tarddu’r enw o Bont-y-pwll, pont dros bwll yn afon Llwyd; cred Morgan mai’r ffurf gywir yw Pont-ap-Hywel, pont mab Hywel, ar ôl ei hadeiladydd; dywed rhai mai Dafydd ap Hywel, person Trefddyn, oedd hwnnw, a dywedir fod Arglwydd Hywel yn byw yn y gymdogaeth yn nheyrnasiad y Frenhines Elisabeth."),
    url=MORGAN_URL, lang="en")
CITES["t3c-vw-nonconf"] = dict(short=("Victorian Web", "Victorian Web"), t="The Methodist secession of 1811 and the rise of Welsh Nonconformity",
    by=("Prys Morgan, The Victorian Web", "Prys Morgan, The Victorian Web"),
    note=("Popular Nonconformity, led by the Independents David Rees and Gwilym Hiraethog, by Baptists such as Thomas Thomas (1805–81) of Pontypool and Thomas Price (1820–88) of Aberdare, and increasingly by the Calvinistic Methodists, taught Welsh Nonconformists to think for themselves and by mid-century had become a potent political force.",
          "Dysgodd Anghydffurfiaeth y werin, dan arweiniad yr Annibynwyr David Rees a Gwilym Hiraethog, Bedyddwyr megis Thomas Thomas (1805–81) o Bont-y-pŵl a Thomas Price (1820–88) o Aberdâr, ac yn gynyddol y Methodistiaid Calfinaidd, Anghydffurfwyr Cymru i feddwl drostynt eu hunain, ac erbyn canol y ganrif roedd yn rym gwleidyddol nerthol."),
    url="https://victorianweb.org/religion/morgan2.html", lang="en")
CITES["t3c-wru-about"] = dict(short=("Welsh Rugby Union", "Undeb Rygbi Cymru"), t="About the WRU",
    by=("Welsh Rugby Union", "Undeb Rygbi Cymru"),
    note=("Eleven clubs, Swansea, Lampeter, Llandeilo, Cardiff, Newport, Llanelli, Merthyr, Llandovery, Brecon, Pontypool and Bangor, met at the Castle Hotel, Neath, on 12 March 1881 to form the Welsh Rugby Football Union; among the Welsh greats of the 1970s was the Pontypool front row, Charlie Faulkner, Bobby Windsor and Graham Price.",
          "Cyfarfu un clwb ar ddeg, Abertawe, Llanbedr Pont Steffan, Llandeilo, Caerdydd, Casnewydd, Llanelli, Merthyr, Llanymddyfri, Aberhonddu, Pont-y-pŵl a Bangor, yng Ngwesty’r Castell, Castell-nedd, ar 12 Mawrth 1881 i ffurfio Undeb Rygbi Pêl-droed Cymru; ymhlith mawrion Cymru yn y 1970au roedd rheng flaen Pont-y-pŵl, Charlie Faulkner, Bobby Windsor a Graham Price."),
    url="https://wru.wales/about-the-wru/", lang="en")
ADD["town-pontypool"] = dict(en=[
    "## The name",
    "Many take Pontypool to be the bridge over the pool in the Afon Lwyd. Thomas Morgan thought otherwise: he read it as Pont-ap-Howell, the bridge of the son of Hywel, after the man who built it, perhaps Dafydd ap Hywel, a parson of Trevethin.[[cite:t3c-morgan-pontypool]]",
    "## A town of Chartists",
    "Pontypool played its part in the Chartist rising of 1839. Among the men shot before the Westgate Hotel in Newport on 4 November was George Shell, a cabinet-maker of Pontypool, a lad of about nineteen, who was the first to bring Chartism to his town. He lies with the others in St Woolos churchyard.[[cite:g13-morden-woolos]]",
    "## Preachers and Eisteddfod",
    "Pontypool was a strong place of Welsh Nonconformity. Its Baptist minister Thomas Thomas (1805–81) was one of the leaders who taught the chapels to think for themselves and to take a part in the politics of Wales. In 1924 the National Eisteddfod came to the town.[[cite:t3c-vw-nonconf,t3c-eisteddfod-places]]",
    "## A rugby town",
    "Pontypool was one of the eleven clubs that met at the Castle Hotel in Neath on 12 March 1881 to found the Welsh Rugby Union. Among the Welsh greats of the 1970s were three men of the club, Charlie Faulkner, Bobby Windsor and Graham Price, remembered together as the Pontypool front row.[[cite:t3c-wru-about]]",
], cy=[
    "## Yr enw",
    "Mae llawer yn cymryd mai’r bont dros y pwll yn yr Afon Lwyd yw Pont-y-pŵl. Credai Thomas Morgan yn wahanol: darllenai ef fel Pont-ap-Hywel, pont mab Hywel, ar ôl y gŵr a’i cododd, efallai Dafydd ap Hywel, person Trefddyn.[[cite:t3c-morgan-pontypool]]",
    "## Tref y Siartwyr",
    "Chwaraeodd Pont-y-pŵl ei rhan yng ngwrthryfel y Siartwyr yn 1839. Ymhlith y dynion a saethwyd o flaen Gwesty’r Westgate yng Nghasnewydd ar 4 Tachwedd roedd George Shell, saer celfi o Bont-y-pŵl, llanc tua phedair ar bymtheg oed, y cyntaf i ddod â Siartiaeth i’w dref. Gorwedd gyda’r lleill ym mynwent Gwynllyw.[[cite:g13-morden-woolos]]",
    "## Pregethwyr ac Eisteddfod",
    "Roedd Pont-y-pŵl yn gadarnle Anghydffurfiaeth Gymreig. Roedd ei gweinidog gyda’r Bedyddwyr, Thomas Thomas (1805–81), yn un o’r arweinwyr a ddysgodd y capeli i feddwl drostynt eu hunain ac i gymryd rhan yng ngwleidyddiaeth Cymru. Yn 1924 daeth yr Eisteddfod Genedlaethol i’r dref.[[cite:t3c-vw-nonconf,t3c-eisteddfod-places]]",
    "## Tref rygbi",
    "Roedd Pont-y-pŵl yn un o’r un clwb ar ddeg a gyfarfu yng Ngwesty’r Castell yng Nghastell-nedd ar 12 Mawrth 1881 i sefydlu Undeb Rygbi Cymru. Ymhlith mawrion Cymru yn y 1970au roedd tri dyn o’r clwb, Charlie Faulkner, Bobby Windsor a Graham Price, a gofir gyda’i gilydd fel rheng flaen Pont-y-pŵl.[[cite:t3c-wru-about]]",
])

# ---------------------------------------------------------------- Tonypandy
ADD["town-tonypandy"] = dict(en=[
    "## The meeting place of the valley",
    "Tonypandy’s pits, such as Gellifaelog, sunk by Walter Coffin in 1845, and Nantgwyn of 1892, mattered less than its shops, chapels and halls. The Empire Theatre of Varieties and the Theatre Royal thrived here, a secondary school opened in 1915, and in 1909 a fountain and trough known as the Lady with the Lamp was raised in the square.[[cite:g08-rct-tonypandy]]",
    "## The miners stand together",
    "In September 1910 a conference at the Cory Hall in Cardiff, of 248 delegates speaking for more than 147,000 men, voted to support the Cambrian men with a weekly levy from the whole coalfield. On picket duty the miners’ wives and children stood beside them. When thirteen men were tried at Pontypridd that December, up to 10,000 marched there each day with drum and fife bands, and held their meetings at the Rocking Stone on the Common. Keir Hardie told Parliament that the windows broken in Tonypandy were the work of fewer than a hundred among thousands of strikers. The strike ended in August 1911.[[cite:g08-rct-tonypandy]]",
    "## The Central Hall",
    "The Methodist Central Hall, opened in June 1923 and hailed as “the most beautiful hall in Wales”, had seats for a thousand and room for a choir of a hundred, a library and a games room. Joseph Rank of Hull gave £10,000 towards it. In the depression that soon followed it “stood as a light in the dark”, a centre of mutual help for the unemployed.[[cite:g08-rct-tonypandy]]",
    "## De Winton Field",
    "On 11 June 1936 about 6,000 people gathered on De Winton Field to stop a rally of Mosley’s British Union of Fascists, and after half an hour of heckling the rally was abandoned. It was the last serious attempt by the fascists to meet in public in Wales. Thirty-seven of the protesters were charged, and four of them later went to fight in Spain, among them Harry Dobson of Blaenclydach. A blue plaque now marks the field.[[cite:g72-nation-dewinton]]",
], cy=[
    "## Man cyfarfod y cwm",
    "Roedd pyllau Tonypandy, megis Gellifaelog, a suddwyd gan Walter Coffin yn 1845, a Nantgwyn o 1892, yn llai pwysig na’i siopau, ei chapeli a’i neuaddau. Ffynnodd yr Empire Theatre of Varieties a’r Theatre Royal yma, agorodd ysgol uwchradd yn 1915, ac yn 1909 codwyd ffynnon a chafn a elwid y Lady with the Lamp yn y sgwâr.[[cite:g08-rct-tonypandy]]",
    "## Y glowyr yn sefyll gyda’i gilydd",
    "Ym mis Medi 1910 pleidleisiodd cynhadledd yn Neuadd Cory yng Nghaerdydd, o 248 o gynrychiolwyr yn siarad dros fwy na 147,000 o ddynion, i gefnogi dynion y Cambrian â thâl wythnosol o’r maes glo cyfan. Ar y llinell biced safai gwragedd a phlant y glowyr wrth eu hochr. Pan brofwyd tri ar ddeg o ddynion ym Mhontypridd y mis Rhagfyr hwnnw, gorymdeithiodd hyd at 10,000 yno bob dydd gyda bandiau drwm a ffliwt, a chynnal eu cyfarfodydd wrth y Maen Chwŷf ar y Comin. Dywedodd Keir Hardie wrth y Senedd mai gwaith llai na chant ymhlith miloedd o streicwyr oedd y ffenestri a dorrwyd yn Nhonypandy. Daeth y streic i ben ym mis Awst 1911.[[cite:g08-rct-tonypandy]]",
    "## Y Neuadd Ganolog",
    "Roedd gan Neuadd Ganolog y Methodistiaid, a agorwyd ym mis Mehefin 1923 ac a alwyd yn “y neuadd harddaf yng Nghymru”, seddau i fil a lle i gôr o gant, llyfrgell ac ystafell gemau. Rhoddodd Joseph Rank o Hull £10,000 tuag ati. Yn y dirwasgiad a ddilynodd yn fuan “safodd fel goleuni yn y tywyllwch”, canolfan cyd-gymorth i’r di-waith.[[cite:g08-rct-tonypandy]]",
    "## Cae De Winton",
    "Ar 11 Mehefin 1936 ymgasglodd tua 6,000 o bobl ar Gae De Winton i atal rali Undeb Ffasgwyr Prydain Mosley, ac wedi hanner awr o heclo rhoddwyd y gorau i’r rali. Hon oedd ymgais ddifrifol olaf y ffasgwyr i gyfarfod yn gyhoeddus yng Nghymru. Cyhuddwyd tri ar ddeg ar hugain o’r protestwyr, ac aeth pedwar ohonynt wedyn i ymladd yn Sbaen, yn eu plith Harry Dobson o Flaenclydach. Mae plac glas yn nodi’r cae bellach.[[cite:g72-nation-dewinton]]",
])

# ---------------------------------------------------------------- Cowbridge
CITES["t3c-cow-appraisal"] = dict(short=("Cowbridge conservation area appraisal", "Arfarniad ardal gadwraeth y Bont-faen"),
    t="Cowbridge Conservation Area Appraisal", by=("Vale of Glamorgan Council, via People’s Collection Wales", "Cyngor Bro Morgannwg, drwy Gasgliad y Werin Cymru"),
    note=("The round cairn at Breach Farm dates from 1400–1200 BC and held bronze axe-heads and flint arrowheads; Caer Dynnaf, an early Iron Age hillfort, stands on Llanblethian Hill; an early Latin form of the name is Pontoubice; Llanblethian Castle was begun by Gilbert de Clare the younger and was being built in 1314, when he was killed aged 24 at Bannockburn; the town was well established by 1289 and Welsh burgesses are recorded by 1315; Llanblethian was the mother church with chapelries in Cowbridge, Llangan and Welsh St Donats; at the end of the 13th century the borough was second only to Cardiff in Glamorgan; courts of the Hundred of Cowbridge were held in the Guildhall, with a weigh-house; the town laws were inscribed in 1610; the North Gate was disused by 1622, the West Gate pulled down in 1754 and the East Gate gone by 1770; the school was governed by Jesus College, Oxford, from 1685 to 1919.",
          "Mae’r garnedd gron yn Fferm Breach yn dyddio o 1400–1200 CC ac ynddi fwyeill efydd a phennau saethau callestr; saif Caer Dynnaf, bryngaer o ddechrau Oes yr Haearn, ar Fryn Llanfleiddan; ffurf Ladin gynnar ar yr enw yw Pontoubice; dechreuwyd Castell Llanfleiddan gan Gilbert de Clare yr ieuengaf ac roedd wrthi’n cael ei godi yn 1314, pan laddwyd ef yn 24 oed yn Bannockburn; roedd y dref wedi hen sefydlu erbyn 1289 a chofnodir bwrdeiswyr Cymreig erbyn 1315; Llanfleiddan oedd y fam-eglwys a chanddi gapeli yn y Bont-faen, Llangan a Llanddunwyd; ar ddiwedd y 13eg ganrif roedd y fwrdeistref yn ail yn unig i Gaerdydd ym Morgannwg; cynhelid llysoedd Cantref y Bont-faen yn Neuadd y Dref, gyda thŷ pwyso; ysgrifennwyd cyfreithiau’r dref yn 1610; roedd Porth y Gogledd wedi mynd yn segur erbyn 1622, tynnwyd Porth y Gorllewin i lawr yn 1754 ac roedd Porth y Dwyrain wedi mynd erbyn 1770; o 1685 hyd 1919 llywodraethwyd yr ysgol gan Goleg Iesu, Rhydychen."),
    url="https://www.casgliadywerin.cymru/sites/default/files/chs06771Cowbridgeconservationareaappraisalbooklet_0.pdf", lang="en")

ADD["town-cowbridge"] = dict(en=[
    "## Before the town",
    "People lived beside the Thaw long before Cowbridge was built. The round cairn at Breach Farm, from 1400 to 1200 BC, had a kerb of well-built dry stone walling, and in the pit at its centre lay bronze axe-heads and flint arrowheads. In the early Iron Age a great hillfort, Caer Dynnaf, was raised on the promontory of Llanblethian Hill, looking down over the river. An early Latin form of the town’s name is Pontoubice.[[cite:t3c-cow-appraisal]]",
    "## Llanblethian",
    "Cowbridge grew inside the parish of Llanblethian, and the church of St Blethian, on an early Christian site, was the mother church of a wide area, with chapels at Cowbridge, Llangan and Welsh St Donats. Across the Thaw from the hillfort, Gilbert de Clare the younger began Llanblethian Castle early in the 1300s. It was still being built in 1314, when he was killed at the battle of Bannockburn at the age of 24.[[cite:t3c-cow-appraisal]]",
    "## A thriving borough",
    "The town was well established by 1289, and Welsh burgesses are recorded there by 1315. At the end of the 1200s Cowbridge paid more in yearly rents than any borough in Glamorgan except Cardiff. Courts for the Hundred of Cowbridge sat in the Guildhall, which had a weigh-house for traders without scales of their own, and the town laws were written down in 1610. In the 1300s the borough grew to take in East Village and West Village.[[cite:t3c-cow-appraisal]]",
    "## The gates open up",
    "As traffic grew, the walls gave way. The North Gate was out of use by 1622, the owner of Old Hall pulled down the West Gate in 1754, and the East Gate was gone by 1770, leaving the South Gate standing. From 1685 to 1919 the grammar school was governed by Jesus College, Oxford.[[cite:t3c-cow-appraisal]]",
], cy=[
    "## Cyn y dref",
    "Bu pobl yn byw ar lan Ddawan ymhell cyn codi’r Bont-faen. Roedd gan y garnedd gron yn Fferm Breach, o 1400 i 1200 CC, ymyl o waliau cerrig sychion wedi’u codi’n gelfydd, ac yn y pydew yn ei chanol gorweddai bwyeill efydd a phennau saethau callestr. Yn gynnar yn Oes yr Haearn codwyd bryngaer fawr, Caer Dynnaf, ar bentir Bryn Llanfleiddan, yn edrych i lawr dros yr afon. Ffurf Ladin gynnar ar enw’r dref yw Pontoubice.[[cite:t3c-cow-appraisal]]",
    "## Llanfleiddan",
    "Tyfodd y Bont-faen o fewn plwyf Llanfleiddan, ac eglwys Sant Bleiddan, ar safle Cristnogol cynnar, oedd mam-eglwys ardal eang, gyda chapeli yn y Bont-faen, Llangan a Llanddunwyd. Dros Ddawan o’r fryngaer, dechreuodd Gilbert de Clare yr ieuengaf godi Castell Llanfleiddan yn gynnar yn y 1300au. Roedd wrthi’n cael ei adeiladu o hyd yn 1314, pan laddwyd ef ym mrwydr Bannockburn yn 24 oed.[[cite:t3c-cow-appraisal]]",
    "## Bwrdeistref lewyrchus",
    "Roedd y dref wedi hen sefydlu erbyn 1289, a chofnodir bwrdeiswyr Cymreig yno erbyn 1315. Ar ddiwedd y 1200au talai’r Bont-faen fwy o rent blynyddol nag unrhyw fwrdeistref ym Morgannwg ond Caerdydd. Eisteddai llysoedd Cantref y Bont-faen yn Neuadd y Dref, a oedd â thŷ pwyso i fasnachwyr heb glorian eu hunain, ac ysgrifennwyd cyfreithiau’r dref yn 1610. Yn y 1300au tyfodd y fwrdeistref i gynnwys y Pentref Dwyreiniol a’r Pentref Gorllewinol.[[cite:t3c-cow-appraisal]]",
    "## Agor y pyrth",
    "Wrth i’r drafnidiaeth gynyddu, ildiodd y muriau. Roedd Porth y Gogledd allan o ddefnydd erbyn 1622, tynnodd perchennog yr Hen Neuadd Borth y Gorllewin i lawr yn 1754, ac roedd Porth y Dwyrain wedi mynd erbyn 1770, gan adael Porth y De yn sefyll. O 1685 hyd 1919 llywodraethwyd yr ysgol ramadeg gan Goleg Iesu, Rhydychen.[[cite:t3c-cow-appraisal]]",
])

# ---------------------------------------------------------------- Llanfihangel Crucorney
CITES["t3c-cadw-crucorney"] = dict(short=CADW_LB, t="Church of St Michael, Llanvihangel Crucorney", by=CADW_LB,
    note=("The tower was probably heightened in the 16th century, when the porch was built; the Victorian restoration dates from 1884–7; the nave roof was removed in 1974 and only partly rebuilt; inside are a wall memorial of 1667 to Richard Sidnee and a weathered relief tomb slab, seemingly Elizabethan; the church passed from the diocese of St Davids to Llandaff in 1844 and to Monmouth in 1921; in 1969 Cwmyoy, Llanthony and Oldcastle were added to the parish.",
          "Mae’n debyg i’r tŵr gael ei godi’n uwch yn yr 16eg ganrif, pan adeiladwyd y porth; mae’r adferiad Fictoraidd o 1884–7; tynnwyd to corff yr eglwys yn 1974 a’i ailgodi’n rhannol yn unig; y tu mewn mae cofeb wal o 1667 i Richard Sidnee a charreg fedd gerfiedig hindreuliedig, Elisabethaidd mae’n debyg; trosglwyddwyd yr eglwys o esgobaeth Tyddewi i Landaf yn 1844 ac i Fynwy yn 1921; yn 1969 ychwanegwyd Cwm-iou, Llanddewi Nant Hodni a’r Hengastell at y plwyf."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1943", lang="en")
CITES["t3c-ignatius-monastery"] = dict(short=("Father Ignatius Memorial Trust", "Ymddiriedolaeth Goffa’r Tad Ignatius"), t="The Monastery",
    by=("Father Ignatius Memorial Trust", "Ymddiriedolaeth Goffa’r Tad Ignatius"),
    note=("Father Ignatius brought his community to Capel-y-ffin in 1870; the architect Charles Buckeridge designed a copy of the 212-foot priory church of old Llanthony, of which only the choir was built; the name Llanthony comes from Llanddewi Nant Hodni, the church of St David by the Honddu; Ignatius died on 16 October 1908 and was buried beneath the floor of his abbey church; from 1924 to 1928 the monastery was home to Eric Gill and to the poet and painter David Jones, many of whose best-known pictures date from that time.",
          "Daeth y Tad Ignatius â’i gymuned i Gapel-y-ffin yn 1870; cynlluniodd y pensaer Charles Buckeridge gopi o eglwys 212 troedfedd hen briordy Llanddewi Nant Hodni, ond dim ond y côr a godwyd; daw’r enw Llanthony o Landdewi Nant Hodni, eglwys Dewi ger yr Honddu; bu farw Ignatius ar 16 Hydref 1908 a’i gladdu dan lawr eglwys ei abaty; o 1924 hyd 1928 bu’r fynachlog yn gartref i Eric Gill ac i’r bardd a’r arlunydd David Jones, a pheintiodd lawer o’i luniau enwocaf bryd hynny."),
    url="https://fatherignatius.org.uk/the-monastery", lang="en")
CITES["t3c-ignatius-kindly"] = dict(short=("Project Canterbury", "Project Canterbury"), t="Father Ignatius of Llanthony (1837–1908)",
    by=("Project Canterbury, anglicanhistory.org", "Project Canterbury, anglicanhistory.org"),
    note=("Joseph Leycester Lyne was born on 23 November 1837 at Trinity Square, London, son of Francis Lyne, whose father had been Welsh; the monks dragged huge stones up in waggons, for transport could not get within four miles; from 22 July 1870 Ignatius lived in a cold wet shed and his monks in a draughty barn while the west cloister was unfinished.",
          "Ganed Joseph Leycester Lyne ar 23 Tachwedd 1837 yn Trinity Square, Llundain, yn fab i Francis Lyne, a’i dad yntau’n Gymro; llusgwyd cerrig enfawr i fyny mewn wagenni, gan na allai cludiant ddod o fewn pedair milltir; o 22 Gorffennaf 1870 bu Ignatius yn byw mewn sied oer, wleb a’i fynachod mewn ysgubor ddrafftiog tra oedd y clwystr gorllewinol heb ei orffen."),
    url="https://anglicanhistory.org/bios/kindly/ignatius.html", lang="en")
CITES["t3c-guild-capel"] = dict(short=("Guild of St Joseph and St Dominic", "Urdd Sant Joseff a Sant Dominic"), t="Capel-y-ffin Monastery",
    by=("Guild of St Joseph and St Dominic", "Urdd Sant Joseff a Sant Dominic"),
    note=("On 30 August 1880 the monastery boys saw a figure they took to be the Virgin Mary in the meadow; 30 August became the festival of the apparitions, when pilgrims came from far and wide, many walking the eleven miles from Llanfihangel Crucorney station; a wooden Calvary near the site was dedicated before fifteen hundred people on 30 August 1936, and the apparitions are still remembered by an annual ecumenical pilgrimage.",
          "Ar 30 Awst 1880 gwelodd bechgyn y fynachlog ffigwr a gredent oedd y Forwyn Fair yn y ddôl; daeth 30 Awst yn ŵyl y gweledigaethau, pan ddeuai pererinion o bell ac agos, llawer yn cerdded yr un filltir ar ddeg o orsaf Llanfihangel Crucornau; cysegrwyd Calfaria bren ger y fan gerbron mil a hanner o bobl ar 30 Awst 1936, a chofir y gweledigaethau o hyd mewn pererindod eciwmenaidd flynyddol."),
    url="https://guildjosephdominic.org.uk/gills-later-homes/", lang="en")

ADD["town-llanfihangel-crucorney"] = dict(en=[
    "## St Michael’s through the centuries",
    "The tower of St Michael’s was probably raised higher in the 1500s, when the porch was built, and the church was restored in 1884–7. Inside are a wall memorial of 1667 to Richard Sidnee and a carved tomb slab that seems to be Elizabethan. The church moved from the diocese of St Davids to Llandaff in 1844 and to Monmouth in 1921, and in 1969 Cwmyoy, Llanthony and Oldcastle were joined to the parish.[[cite:t3c-cadw-crucorney]]",
    "## Building New Llanthony",
    "Joseph Leycester Lyne, Father Ignatius, was born in London on 23 November 1837, the grandson of a Welshman. From July 1870 he lived in a cold, wet shed while his monks slept in a draughty barn, and huge stones were dragged up in waggons, for no transport could get within four miles. The architect Charles Buckeridge drew a copy of the 212-foot priory church of old Llanthony, whose name comes from Llanddewi Nant Hodni, the church of St David by the Honddu, but only the choir was ever built.[[cite:t3c-ignatius-kindly,t3c-ignatius-monastery]]",
    "## The pilgrims’ road",
    "After the boys of the monastery saw a vision of the Virgin Mary on 30 August 1880, that day became a festival, and pilgrims came from far and wide, many walking the eleven miles from Llanfihangel Crucorney station. A wooden Calvary near the place was dedicated before fifteen hundred people on 30 August 1936. Father Ignatius died on 16 October 1908 and lies beneath the floor of his abbey church.[[cite:t3c-guild-capel,t3c-ignatius-monastery]]",
    "## David Jones",
    "From 1924 to 1928 the poet and painter David Jones lived at the monastery with Eric Gill’s household, and many of his best-known pictures date from those years.[[cite:t3c-ignatius-monastery]]",
], cy=[
    "## Eglwys Sant Mihangel ar hyd y canrifoedd",
    "Mae’n debyg i dŵr Sant Mihangel gael ei godi’n uwch yn y 1500au, pan adeiladwyd y porth, ac adferwyd yr eglwys yn 1884–7. Y tu mewn mae cofeb wal o 1667 i Richard Sidnee a charreg fedd gerfiedig sy’n ymddangos yn Elisabethaidd. Symudodd yr eglwys o esgobaeth Tyddewi i Landaf yn 1844 ac i Fynwy yn 1921, ac yn 1969 unwyd Cwm-iou, Llanddewi Nant Hodni a’r Hengastell â’r plwyf.[[cite:t3c-cadw-crucorney]]",
    "## Codi Llanddewi Nant Hodni Newydd",
    "Ganed Joseph Leycester Lyne, y Tad Ignatius, yn Llundain ar 23 Tachwedd 1837, yn ŵyr i Gymro. O fis Gorffennaf 1870 bu’n byw mewn sied oer, wleb tra cysgai ei fynachod mewn ysgubor ddrafftiog, a llusgwyd cerrig enfawr i fyny mewn wagenni, gan na allai unrhyw gludiant ddod o fewn pedair milltir. Lluniodd y pensaer Charles Buckeridge gopi o eglwys 212 troedfedd yr hen briordy, a daw’r enw Llanthony o Landdewi Nant Hodni, eglwys Dewi ger yr Honddu, ond dim ond y côr a godwyd erioed.[[cite:t3c-ignatius-kindly,t3c-ignatius-monastery]]",
    "## Ffordd y pererinion",
    "Wedi i fechgyn y fynachlog weld gweledigaeth o’r Forwyn Fair ar 30 Awst 1880, daeth y dydd hwnnw’n ŵyl, a deuai pererinion o bell ac agos, llawer yn cerdded yr un filltir ar ddeg o orsaf Llanfihangel Crucornau. Cysegrwyd Calfaria bren ger y fan gerbron mil a hanner o bobl ar 30 Awst 1936. Bu farw’r Tad Ignatius ar 16 Hydref 1908 ac fe’i claddwyd dan lawr eglwys ei abaty.[[cite:t3c-guild-capel,t3c-ignatius-monastery]]",
    "## David Jones",
    "O 1924 hyd 1928 bu’r bardd a’r arlunydd David Jones yn byw yn y fynachlog gyda theulu Eric Gill, a daw llawer o’i luniau enwocaf o’r blynyddoedd hynny.[[cite:t3c-ignatius-monastery]]",
])

# ---------------------------------------------------------------- Porth
CITES["t3c-rct-porth"] = dict(short=RCT, t="Porth & Cymmer", by=RCT,
    note=("On the morning of Tuesday 15 July 1856, at the Old Pit in Cymmer, an explosion took place as 160 men and boys were on their way to their work; by that evening 112 bodies had been brought up, another on the Wednesday, and one burns victim died on the Thursday; one household lost a father and his three sons aged 10, 13 and 16; thirty graves were opened at Cymmer Independent Chapel and a mass burial took place on 17 July. The Welsh Congregational church at Cymmer was founded in 1738, had 63 members in 1740 and was enlarged in 1855 to hold a thousand; nine branches grew from it. In 1853 twenty-two Baptists formed a church at Porth that met in a house at ‘America Fach’. William Evans, born near Fishguard in 1864, one of fourteen children, became manager of Peglar’s Stores at Porth in 1883, opened Thomas and Evans in Hannah Street two years later, made pop as Welsh Hill Mineral Waters and from the early 1920s as Corona, with eighty-seven factories and depots in the end; he died in 1934, the Porth factory closed in September 1987, and he gave Bronwydd Park and the public library to the people of Porth.",
          "Ar fore dydd Mawrth 15 Gorffennaf 1856, yn yr Hen Bwll yn y Cymer, bu ffrwydrad wrth i 160 o ddynion a bechgyn fynd at eu gwaith; erbyn yr hwyr roedd 112 o gyrff wedi’u codi, un arall ddydd Mercher, a bu farw un a losgwyd ddydd Iau; collodd un aelwyd dad a’i dri mab 10, 13 ac 16 oed; agorwyd deg ar hugain o feddau ym mynwent Capel Annibynnol y Cymer a chladdwyd llawer gyda’i gilydd ar 17 Gorffennaf. Sefydlwyd eglwys yr Annibynwyr Cymraeg yn y Cymer yn 1738, roedd ganddi 63 o aelodau yn 1740 ac fe’i helaethwyd yn 1855 i ddal mil; tyfodd naw cangen ohoni. Yn 1853 ffurfiodd dau ar hugain o Fedyddwyr eglwys ym Mhorth a gyfarfu mewn tŷ yn ‘America Fach’. Daeth William Evans, a aned ger Abergwaun yn 1864, yn un o bedwar ar ddeg o blant, yn rheolwr Siopau Peglar ym Mhorth yn 1883, agorodd Thomas and Evans yn Stryd Hannah ddwy flynedd wedyn, gwnaeth bop fel Welsh Hill Mineral Waters ac o ddechrau’r 1920au fel Corona, gydag wyth deg saith o ffatrïoedd a storfeydd yn y diwedd; bu farw yn 1934, caeodd ffatri Porth ym mis Medi 1987, a rhoddodd Barc Bronwydd a’r llyfrgell gyhoeddus i bobl Porth."),
    url="https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/porth.html", lang="en")

ADD["town-porth"] = dict(en=[
    "## The Cymmer explosion",
    "On the morning of Tuesday 15 July 1856, 160 men and boys had gone down the Old Pit at Cymmer and were on their way to their places when the pit exploded. By that evening 112 of them had been brought to the surface, another was found the next day, and one more died of his burns on the Thursday. One household lost a father and his three sons, aged 10, 13 and 16. Thirty graves were opened at Cymmer Independent Chapel, and on 17 July many were laid to rest together.[[cite:t3c-rct-porth]]",
    "## The mother of the chapels",
    "The Welsh Congregational church at Cymmer, founded in 1738, is the parent church of Nonconformity in the Rhondda. It had 63 members by 1740, was enlarged in 1855 to hold a thousand, and sent out nine branches across the district. In 1853 twenty-two Baptists formed their own church at Porth, first meeting in a house at ‘America Fach’.[[cite:t3c-rct-porth]]",
    "## Corona pop",
    "William Evans, born near Fishguard in 1864, one of fourteen children, came to manage Peglar’s Stores in Porth at nineteen and in 1885 opened his own shop, Thomas and Evans, in Hannah Street. His hop bitters, ginger beer and lemonade, first sold as Welsh Hill Mineral Waters and from the early 1920s as Corona, were so popular that eighty-seven factories and depots were opened in the end. He died in 1934, and the Porth factory closed in September 1987, but Bronwydd Park and the public library, both his gifts, are still enjoyed by the people of Porth.[[cite:t3c-rct-porth]]",
], cy=[
    "## Ffrwydrad y Cymer",
    "Ar fore dydd Mawrth 15 Gorffennaf 1856, roedd 160 o ddynion a bechgyn wedi mynd i lawr yr Hen Bwll yn y Cymer ac ar eu ffordd at eu gwaith pan ffrwydrodd y pwll. Erbyn yr hwyr roedd 112 ohonynt wedi’u codi i’r wyneb, cafwyd un arall drannoeth, a bu farw un arall o’i losgiadau ddydd Iau. Collodd un aelwyd dad a’i dri mab, 10, 13 ac 16 oed. Agorwyd deg ar hugain o feddau yng Nghapel Annibynnol y Cymer, ac ar 17 Gorffennaf rhoddwyd llawer i orffwys gyda’i gilydd.[[cite:t3c-rct-porth]]",
    "## Mam y capeli",
    "Eglwys yr Annibynwyr Cymraeg yn y Cymer, a sefydlwyd yn 1738, yw mam-eglwys Anghydffurfiaeth yn y Rhondda. Roedd ganddi 63 o aelodau erbyn 1740, fe’i helaethwyd yn 1855 i ddal mil, ac anfonodd naw cangen ar draws yr ardal. Yn 1853 ffurfiodd dau ar hugain o Fedyddwyr eu heglwys eu hunain ym Mhorth, gan gyfarfod gyntaf mewn tŷ yn ‘America Fach’.[[cite:t3c-rct-porth]]",
    "## Pop Corona",
    "Daeth William Evans, a aned ger Abergwaun yn 1864, yn un o bedwar ar ddeg o blant, i reoli Siopau Peglar ym Mhorth yn bedair ar bymtheg oed, ac yn 1885 agorodd ei siop ei hun, Thomas and Evans, yn Stryd Hannah. Roedd ei chwerw hopys, ei gwrw sinsir a’i lemonêd, a werthwyd gyntaf fel Welsh Hill Mineral Waters ac o ddechrau’r 1920au fel Corona, mor boblogaidd nes agor wyth deg saith o ffatrïoedd a storfeydd yn y diwedd. Bu farw yn 1934, a chaeodd ffatri Porth ym mis Medi 1987, ond mae pobl Porth yn dal i fwynhau Parc Bronwydd a’r llyfrgell gyhoeddus, ei roddion ef.[[cite:t3c-rct-porth]]",
])

# ---------------------------------------------------------------- Tintern
GGAT = ("Glamorgan-Gwent Archaeological Trust, Historic Landscape Characterisation", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, Nodweddu’r Dirwedd Hanesyddol")
CITES["t3c-ggat-wye013"] = dict(short=GGAT, t="Lower Wye Valley HLCA013: Tintern", by=GGAT,
    note=("By 1291 Tintern Abbey was farming more than 3,000 acres and was the fifth richest house in Wales; in 1302 Roger Bigod gave it rich lands in Norfolk; its precinct wall enclosed 27 acres, and of eighty-six Cistercian abbeys founded in Britain only seven, Tintern among them, keep lengths of precinct wall and gateways; William Coxe in 1800 described tourists making moonlit visits by burning torchlight; the Wye Valley turnpike, opened in 1829, runs through the abbey precinct, and before it Tintern could be reached by road only from Devauden; after the Crown bought Tintern in 1901 the abbey was restored until 1928, with all the ivy removed and the south nave arcade rebuilt.",
          "Erbyn 1291 roedd Abaty Tyndyrn yn ffermio dros 3,000 erw a hi oedd y bumed gyfoethocaf o dai crefydd Cymru; yn 1302 rhoddodd Roger Bigod diroedd cyfoethog yn Norfolk iddi; amgaeai mur ei chlos 27 erw, ac o’r wyth deg chwech o abatai Sistersaidd a sefydlwyd ym Mhrydain dim ond saith, Tyndyrn yn eu plith, sy’n cadw darnau o fur y clos a’r pyrth; disgrifiodd William Coxe yn 1800 ymwelwyr yn dod liw nos dan olau ffaglau; mae ffordd dyrpeg Dyffryn Gwy, a agorwyd yn 1829, yn rhedeg trwy glos yr abaty, a chyn hynny dim ond o Ddyfawden y gellid cyrraedd Tyndyrn ar y ffordd; wedi i’r Goron brynu Tyndyrn yn 1901 adferwyd yr abaty hyd 1928, gan dynnu’r holl eiddew ac ailgodi arcêd ddeheuol corff yr eglwys."),
    url="https://www.ggat.org.uk/cadw/historic_landscape/wye_valley/english/wyevalley_013.htm", lang="en")
CITES["t3c-ggat-wye014"] = dict(short=GGAT, t="Lower Wye Valley HLCA014: Angidy Valley", by=GGAT,
    note=("An Iron Age gold stater of Anterdig, king of the Dobunni, is the earliest sign of people in the Angidy valley; the monks of Tintern built weirs along the stream to power two grain mills and a fulling mill, and used the pools above them as fish ponds; the Old Furnace, a charcoal blast furnace working from 1669, was one of the larger furnaces of its day, and was excavated in 1979–80; the Upper Wireworks dates from 1803; the Royal George Hotel began as a 16th-century house, was enlarged in 1704 by Richard White, owner of the Old Wireworks, and became a hotel in 1835.",
          "Darn arian aur o Oes yr Haearn, stater Anterdig, brenin y Dobunni, yw’r arwydd cynharaf o bobl yng nghwm Angidy; cododd mynachod Tyndyrn gored ar hyd y nant i yrru dwy felin ŷd a phandy, a defnyddio’r pyllau uwch eu pennau fel pysgodlynnoedd; roedd yr Hen Ffwrnais, ffwrnais chwyth golosg a weithiai o 1669, yn un o ffwrneisi mwyaf ei dydd, a chloddiwyd hi yn 1979–80; mae’r Gwaith Gwifrau Uchaf o 1803; dechreuodd Gwesty’r Royal George fel tŷ o’r 16eg ganrif, fe’i helaethwyd yn 1704 gan Richard White, perchennog yr Hen Waith Gwifrau, a daeth yn westy yn 1835."),
    url="https://www.ggat.org.uk/cadw/historic_landscape/wye_valley/english/wyevalley_014.htm", lang="en")
CITES["t3c-cadw-tinternstmichael"] = dict(short=CADW_LB, t="Church of St Michael, Tintern", by=CADW_LB,
    note=("The church is first mentioned about 1348; it was heavily rebuilt in 1846 but much medieval fabric survives, and the south porch seems to be late 15th century; it has been the only Tintern church since St Mary’s closed in 1972.",
          "Sonnir am yr eglwys gyntaf tua 1348; fe’i hailadeiladwyd yn helaeth yn 1846 ond erys llawer o’r gwaith canoloesol, ac ymddengys fod y porth deheuol o ddiwedd y 15fed ganrif; hi fu unig eglwys Tyndyrn ers cau eglwys y Santes Fair yn 1972."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=24035", lang="en")

ADD["town-tintern"] = dict(en=[
    "## The abbey’s wide lands",
    "Gifts of land came quickly, and by 1291 the monks were farming more than 3,000 acres, making Tintern the fifth richest religious house in Wales. In 1302 Roger Bigod gave it rich lands in Norfolk. Its precinct wall enclosed 27 acres, and of the eighty-six Cistercian abbeys founded in Britain, Tintern is one of only seven that still keep lengths of their precinct wall and gateways.[[cite:t3c-ggat-wye013]]",
    "## The Angidy valley",
    "The oldest find in the valley is a gold coin of Anterdig, an Iron Age king of the Dobunni. The monks built weirs along the Angidy to drive two corn mills and a fulling mill, and kept fish in the pools above them. The charcoal-fired Old Furnace, at work from 1669, was one of the larger furnaces of its day, and the Royal George, a house of the 1500s enlarged in 1704 by Richard White, owner of the Old Wireworks, became a hotel in 1835.[[cite:t3c-ggat-wye014]]",
    "## Visitors by torchlight",
    "By 1800 William Coxe found the abbey a busy attraction, with visitors coming by moonlight and burning torches. Until the Wye Valley turnpike opened in 1829, running right through the abbey precinct, Tintern could only be reached by road from Devauden. After the Crown bought Tintern in 1901 the abbey was restored until 1928, when all the ivy was taken off and the south arcade of the nave rebuilt.[[cite:t3c-ggat-wye013]]",
    "## St Michael’s",
    "The village church of St Michael is first mentioned about 1348. It was largely rebuilt in 1846, but much medieval work survives, and its south porch seems to date from the late 1400s.[[cite:t3c-cadw-tinternstmichael]]",
], cy=[
    "## Tiroedd eang yr abaty",
    "Daeth rhoddion o dir yn gyflym, ac erbyn 1291 roedd y mynachod yn ffermio dros 3,000 erw, gan wneud Tyndyrn y bumed gyfoethocaf o dai crefydd Cymru. Yn 1302 rhoddodd Roger Bigod diroedd cyfoethog yn Norfolk iddi. Amgaeai mur ei chlos 27 erw, ac o’r wyth deg chwech o abatai Sistersaidd a sefydlwyd ym Mhrydain, Tyndyrn yw un o ddim ond saith sy’n dal i gadw darnau o fur y clos a’i byrth.[[cite:t3c-ggat-wye013]]",
    "## Cwm Angidy",
    "Y darganfyddiad hynaf yn y cwm yw darn arian aur Anterdig, un o frenhinoedd y Dobunni yn Oes yr Haearn. Cododd y mynachod goredau ar hyd yr Angidy i yrru dwy felin ŷd a phandy, a chadw pysgod yn y pyllau uwch eu pennau. Roedd yr Hen Ffwrnais, a losgai olosg ac a weithiai o 1669, yn un o ffwrneisi mwyaf ei dydd, a daeth y Royal George, tŷ o’r 1500au a helaethwyd yn 1704 gan Richard White, perchennog yr Hen Waith Gwifrau, yn westy yn 1835.[[cite:t3c-ggat-wye014]]",
    "## Ymwelwyr dan olau ffaglau",
    "Erbyn 1800 gwelai William Coxe yr abaty’n atyniad prysur, gydag ymwelwyr yn dod liw nos dan olau ffaglau. Hyd nes agor ffordd dyrpeg Dyffryn Gwy yn 1829, a redai drwy ganol clos yr abaty, dim ond o Ddyfawden y gellid cyrraedd Tyndyrn ar y ffordd. Wedi i’r Goron brynu Tyndyrn yn 1901 adferwyd yr abaty hyd 1928, pan dynnwyd yr holl eiddew ac ailgodi arcêd ddeheuol corff yr eglwys.[[cite:t3c-ggat-wye013]]",
    "## Eglwys Sant Mihangel",
    "Sonnir am eglwys Sant Mihangel yn y pentref gyntaf tua 1348. Fe’i hailadeiladwyd i raddau helaeth yn 1846, ond erys llawer o’r gwaith canoloesol, ac ymddengys fod ei phorth deheuol o ddiwedd y 1400au.[[cite:t3c-cadw-tinternstmichael]]",
])

# ---------------------------------------------------------------- Blackwood
MORGAN_URL2 = "https://archive.org/stream/handbookoriginp00morggoog/handbookoriginp00morggoog_djvu.txt"
CITES["t3c-morgan-blackwood"] = dict(short=MORGAN, t="Handbook of the Origin of Place-Names in Wales and Monmouthshire", by=MORGAN,
    note=("Coed-duon: coed, wood, and duon, plural of du, black; the English put the adjective first, hence Blackwood. A local gentleman once tried to give the place his own name, Moggridgeton, but the inhabitants clung to the old name and have done so ever since.",
          "Coed-duon: coed, a duon, lluosog du; mae’r Saeson yn rhoi’r ansoddair yn gyntaf, felly Blackwood. Ceisiodd gŵr bonheddig lleol unwaith roi ei enw ei hun ar y lle, Moggridgeton, ond glynodd y trigolion wrth yr hen enw ac maent wedi gwneud hynny byth wedyn."),
    url=MORGAN_URL2, lang="en")
CITES["t3c-guardian-mprice"] = dict(short=("The Guardian", "The Guardian"), t="Dame Margaret Price obituary",
    by=("The Guardian, 30 January 2011", "The Guardian, 30 Ionawr 2011"),
    note=("Born to a musical family in Blackwood, she meant at Pontllanfraith grammar school to become a biology teacher; she won a scholarship to study singing at Trinity College of Music in London; her father, won over, wrote to opera companies for her, and she made her stage debut as Cherubino in The Marriage of Figaro with Welsh National Opera in 1962; a landmark of her career was her Isolde in Carlos Kleiber’s recording of Tristan und Isolde.",
          "Fe’i ganed i deulu cerddorol yn y Coed-duon, a’i bwriad yn ysgol ramadeg Pontllan-fraith oedd bod yn athrawes bioleg; enillodd ysgoloriaeth i astudio canu yng Ngholeg Cerdd y Drindod yn Llundain; ysgrifennodd ei thad, wedi’i ennill drosodd, at gwmnïau opera ar ei rhan, a chanodd ar lwyfan am y tro cyntaf fel Cherubino yn Priodas Figaro gydag Opera Cenedlaethol Cymru yn 1962; un o uchafbwyntiau ei gyrfa oedd ei Isolde yn recordiad Carlos Kleiber o Tristan und Isolde."),
    url="https://www.theguardian.com/music/2011/jan/30/dame-margaret-price-obituary", lang="en")
CITES["t3c-jp-hedwards"] = dict(short=("Joseph Parry: Pencerdd America", "Joseph Parry: Pencerdd America"), t="Books, articles and talks",
    by=("josephparry.org", "josephparry.org"),
    note=("Henry M. Edwards (1844?–1925), originally from Blackwood in Monmouthshire, settled in Scranton in 1864, flourished as a journalist and writer, was nominated Lackawanna County Judge in 1892 and served unopposed until 1923, and was the undisputed leader of the Welsh community in Scranton.",
          "Roedd Henry M. Edwards (1844?–1925) yn hanu o’r Coed-duon yn sir Fynwy; ymsefydlodd yn Scranton yn 1864, ffynnodd fel newyddiadurwr ac awdur, fe’i henwebwyd yn Farnwr Sir Lackawanna yn 1892 a gwasanaethodd heb wrthwynebiad hyd 1923, a ef oedd arweinydd diamheuol y gymuned Gymreig yn Scranton."),
    url="https://josephparry.org/booksarticlestalks.htm", lang="en")
CITES["t3c-bbc-manicsbio"] = dict(short=("BBC Wales Music", "BBC Cymru Cerddoriaeth"), t="Manic Street Preachers: biography",
    by=("BBC Wales", "BBC Cymru"),
    note=("From Blackwood, by way of Swansea University, the band, inspired by the Clash and moved by the miners’ defeat, put out a self-financed first single, Suicide Alley, then moved to London; their debut album Generation Terrorists came out in February 1992 and sold 250,000 copies worldwide.",
          "O’r Coed-duon, drwy Brifysgol Abertawe, rhyddhaodd y band, wedi’u hysbrydoli gan y Clash a’u cynhyrfu gan drechu’r glowyr, eu sengl gyntaf, Suicide Alley, ar eu cost eu hunain, ac yna symud i Lundain; daeth eu halbwm cyntaf Generation Terrorists allan ym mis Chwefror 1992 a gwerthu 250,000 o gopïau ledled y byd."),
    url="https://www.bbc.co.uk/wales/music/sites/manic-street-preachers/pages/biography.shtml", lang="en")
CITES["t3c-lw-pjones"] = dict(short=("Literature Wales", "Llenyddiaeth Cymru"), t="Patrick Jones", by=("Literature Wales", "Llenyddiaeth Cymru"),
    note=("In April 1999 Patrick Jones staged a Kosovo benefit at Blackwood Miners’ Institute with Max Boyce, James Dean Bradfield and other artists.",
          "Ym mis Ebrill 1999 trefnodd Patrick Jones gyngerdd budd i Kosovo yn Sefydliad y Glowyr y Coed-duon gyda Max Boyce, James Dean Bradfield ac artistiaid eraill."),
    url="https://www.literaturewales.org/?p=61908", lang="en")

ADD["town-blackwood"] = dict(en=[
    "## The black wood",
    "The Welsh name, Coed-duon, means the black woods, and the English simply put the adjective first. A local gentleman once tried to give the place his own name and call it Moggridgeton, but the people held fast to the old name, and they have kept it ever since.[[cite:t3c-morgan-blackwood]]",
    "## A judge in Pennsylvania",
    "Henry M. Edwards left Blackwood for Scranton in 1864. There he made his name as a journalist and writer, became an expert in the law, and in 1892 was nominated judge of Lackawanna County, serving unopposed until 1923. He was the undisputed leader of the Welsh of Scranton.[[cite:t3c-jp-hedwards]]",
    "## Margaret Price’s first steps",
    "Margaret Price grew up in a musical family, and at Pontllanfraith grammar school she planned to teach biology. A scholarship took her to study singing at Trinity College of Music in London, and her father, once won over, wrote to opera companies for her. She first sang on stage as Cherubino in The Marriage of Figaro with Welsh National Opera in 1962, and her Isolde, recorded with Carlos Kleiber, became a landmark of her career.[[cite:t3c-guardian-mprice]]",
    "## From Blackwood to the world",
    "Inspired by the Clash and stirred by the defeat of the miners, the Manic Street Preachers paid for their first single, Suicide Alley, themselves, then moved to London. Their first album, Generation Terrorists, came out in February 1992 and sold 250,000 copies around the world. In April 1999 the band’s James Dean Bradfield and Max Boyce played a concert for Kosovo at Blackwood Miners’ Institute.[[cite:t3c-bbc-manicsbio,t3c-lw-pjones]]",
], cy=[
    "## Y coed duon",
    "Ystyr yr enw Cymraeg, Coed-duon, yw’r coed duon, a’r cyfan a wnaeth y Saeson oedd rhoi’r ansoddair yn gyntaf. Ceisiodd gŵr bonheddig lleol unwaith roi ei enw ei hun ar y lle a’i alw’n Moggridgeton, ond glynodd y bobl wrth yr hen enw, ac maent wedi’i gadw byth ers hynny.[[cite:t3c-morgan-blackwood]]",
    "## Barnwr ym Mhensylfania",
    "Gadawodd Henry M. Edwards y Coed-duon am Scranton yn 1864. Yno gwnaeth ei enw fel newyddiadurwr ac awdur, daeth yn arbenigwr yn y gyfraith, ac yn 1892 fe’i henwebwyd yn farnwr Sir Lackawanna, gan wasanaethu heb wrthwynebiad hyd 1923. Ef oedd arweinydd diamheuol Cymry Scranton.[[cite:t3c-jp-hedwards]]",
    "## Camau cyntaf Margaret Price",
    "Magwyd Margaret Price mewn teulu cerddorol, ac yn ysgol ramadeg Pontllan-fraith bwriadai ddysgu bioleg. Aeth ysgoloriaeth â hi i astudio canu yng Ngholeg Cerdd y Drindod yn Llundain, ac ysgrifennodd ei thad, wedi’i ennill drosodd, at gwmnïau opera ar ei rhan. Canodd ar lwyfan gyntaf fel Cherubino yn Priodas Figaro gydag Opera Cenedlaethol Cymru yn 1962, a daeth ei Isolde, a recordiwyd gyda Carlos Kleiber, yn un o uchafbwyntiau ei gyrfa.[[cite:t3c-guardian-mprice]]",
    "## O’r Coed-duon i’r byd",
    "Wedi’u hysbrydoli gan y Clash a’u cynhyrfu gan drechu’r glowyr, talodd y Manic Street Preachers am eu sengl gyntaf, Suicide Alley, eu hunain, ac yna symud i Lundain. Daeth eu halbwm cyntaf, Generation Terrorists, allan ym mis Chwefror 1992 a gwerthu 250,000 o gopïau ledled y byd. Ym mis Ebrill 1999 canodd James Dean Bradfield o’r band a Max Boyce mewn cyngerdd i Kosovo yn Sefydliad y Glowyr y Coed-duon.[[cite:t3c-bbc-manicsbio,t3c-lw-pjones]]",
])

# ---------------------------------------------------------------- Maesteg
CITES["t3c-morgan-maesteg"] = dict(short=MORGAN, t="Handbook of the Origin of Place-Names in Wales and Monmouthshire", by=MORGAN,
    note=("Maesteg: the popular Welsh name was Llwyni, bushes, from a farmstead of that name, but it was changed to Llyfnwy by Nathan Dyfed at an eisteddfod held here in 1839; the present name is from maes, field, and teg, fair, after a farmstead.",
          "Maesteg: yr enw Cymraeg poblogaidd oedd Llwyni, o ffermdy o’r enw hwnnw, ond newidiwyd ef i Llyfnwy gan Nathan Dyfed mewn eisteddfod a gynhaliwyd yma yn 1839; daw’r enw presennol o maes a teg, ar ôl ffermdy."),
    url=MORGAN_URL2, lang="en")
CITES["t3c-maesteg200-history"] = dict(short=("Maesteg 200", "Maesteg 200"), t="History", by=("Maesteg 200", "Maesteg 200"),
    note=("In 1825 a company was formed to build the Dyffryn Llynvi and Porthcawl Railway, a horse tramway from the valley to a new harbour; Thomas Jones and his brothers Charles and William of Abergavenny bought mineral leases cheaply from Llynfi farms and took them to the City of London to find investors, so that most of the capital came from the London wool trade; after Thomas died Charles carried the work on; the best coal and iron outcrops lay on Maesteg Uchaf, one of three Maesteg farms, near today’s Maesteg School; the name Maesteg was not fully adopted until the 1870s, and census returns used the name Cwmdu up to the 1860s.",
          "Yn 1825 ffurfiwyd cwmni i adeiladu Rheilffordd Dyffryn Llynfi a Phorthcawl, tramffordd geffylau o’r cwm i harbwr newydd; prynodd Thomas Jones a’i frodyr Charles a William o’r Fenni brydlesi mwynau’n rhad gan ffermydd Llynfi a mynd â hwy i Ddinas Llundain i chwilio am fuddsoddwyr, fel y daeth y rhan fwyaf o’r cyfalaf o fasnach wlân Llundain; wedi i Thomas farw parhaodd Charles â’r gwaith; roedd y brigiadau glo a haearn gorau ar Faesteg Uchaf, un o dair fferm Maesteg, ger Ysgol Maesteg heddiw; ni fabwysiadwyd yr enw Maesteg yn llwyr tan y 1870au, a defnyddiai’r cyfrifiad yr enw Cwm-du hyd y 1860au."),
    url="https://www.maesteg200.co.uk/history/", lang="en")
CITES["t3c-rct-anthem"] = dict(short=RCT, t="The Big Anthem Fawr", by=RCT,
    note=("Elizabeth John, a sixteen-year-old girl from Pontypridd, first sang the song in public in the vestry of Tabor Methodist Chapel, Maesteg, now a workingmen’s club; it became more widely known after the 1858 Llangollen Eisteddfod.",
          "Elizabeth John, merch un ar bymtheg oed o Bontypridd, a ganodd y gân yn gyhoeddus gyntaf yn festri Capel Methodist Tabor, Maesteg, sydd bellach yn glwb gweithwyr; daeth yn fwy adnabyddus wedi Eisteddfod Llangollen 1858."),
    url="https://web.archive.org/web/20110928063648/http://webapps.rhondda-cynon-taf.gov.uk/heritagetrail/big_anthem_fawr/anthem_baf.htm", lang="en")
CITES["t3c-wa-jjwilliams"] = dict(short=("Welsh Athletics", "Athletau Cymru"), t="Athletics memories of John James (JJ) Williams MBE",
    by=("Welsh Athletics", "Athletau Cymru"),
    note=("JJ Williams, while still at Maesteg Grammar School, became the youngest ever winner of the Taff Street Dash in Pontypridd in 1966; he made seven appearances for the British Lions, scoring five test tries, and twelve tries in thirty consecutive games for Wales.",
          "Daeth JJ Williams, tra oedd yn dal yn Ysgol Ramadeg Maesteg, yr enillydd ieuengaf erioed o Ras Stryd Taf ym Mhontypridd yn 1966; chwaraeodd saith gwaith i’r Llewod, gan sgorio pum cais mewn gemau prawf, a sgoriodd ddeuddeg cais mewn deg ar hugain o gemau olynol i Gymru."),
    url="https://www.welshathletics.org/en/blog/post/athletics-memories-of-john-james-jj-williams-mbe", lang="en")
CITES["t3c-wo-vwatkins"] = dict(short=("WalesOnline", "WalesOnline"), t="Dylan Thomas’s pal, the codebreaker poet",
    by=("WalesOnline", "WalesOnline"),
    note=("Maesteg-born Vernon Watkins moved to Swansea aged seven, read modern languages at Cambridge, was one of the Kardomah Boys with Dylan Thomas, worked at Bletchley Park in the Second World War, and spent 38 years at Lloyds Bank in Swansea; Dylan Thomas called him “the most profound and greatly accomplished Welshman writing poems in English”.",
          "Symudodd Vernon Watkins, a aned ym Maesteg, i Abertawe yn saith oed, astudiodd ieithoedd modern yng Nghaergrawnt, roedd yn un o Fechgyn y Kardomah gyda Dylan Thomas, gweithiodd yn Bletchley Park yn yr Ail Ryfel Byd, a bu 38 mlynedd ym Manc Lloyds yn Abertawe; galwodd Dylan Thomas ef yn “y Cymro dwysaf a mwyaf medrus sy’n ysgrifennu cerddi yn Saesneg”."),
    url="https://www.walesonline.co.uk/news/wales-news/dylan-thomas-pal-codebreaker-poet-8018052", lang="en")

ADD["town-maesteg"] = dict(en=[
    "## Llwyni, Llyfnwy, Maesteg",
    "The old Welsh name of the place was Llwyni, the bushes, from a farm of that name, and at an eisteddfod held here in 1839 Nathan Dyfed changed it to Llyfnwy. The name Maesteg came from one of three farms of that name on the valley floor, and it was only fully settled in the 1870s: until the 1860s the census still called the district Cwmdu.[[cite:t3c-morgan-maesteg,t3c-maesteg200-history]]",
    "## The brothers from Abergavenny",
    "In 1825 a company was formed to build the Dyffryn Llynvi and Porthcawl Railway, a horse tramway down to a new harbour on the coast. Thomas Jones and his brothers Charles and William of Abergavenny bought up mineral leases cheaply from the Llynfi farms and took them to the City of London, where they found investors in the wool trade. Thomas died before the agreements were made, and Charles carried the work through. The best coal and iron lay on Maesteg Uchaf farm, near today’s Maesteg School.[[cite:t3c-maesteg200-history]]",
    "## Tabor",
    "Elizabeth John, who sang the new song in the vestry of Tabor, was sixteen years old. The chapel where the anthem was first heard in public is now a workingmen’s club.[[cite:t3c-rct-anthem]]",
    "## Poet and wing",
    "Vernon Watkins moved to Swansea at the age of seven, joined Dylan Thomas among the Kardomah Boys and worked at Bletchley Park in the war; Dylan called him “the most profound and greatly accomplished Welshman writing poems in English”. JJ Williams, while still at Maesteg Grammar School, became the youngest ever winner of the Taff Street Dash in 1966, and went on to score twelve tries in thirty games in a row for Wales and five test tries for the British Lions.[[cite:t3c-wo-vwatkins,t3c-wa-jjwilliams]]",
], cy=[
    "## Llwyni, Llyfnwy, Maesteg",
    "Hen enw Cymraeg y lle oedd Llwyni, o fferm o’r enw hwnnw, ac mewn eisteddfod a gynhaliwyd yma yn 1839 newidiodd Nathan Dyfed ef i Llyfnwy. Daeth yr enw Maesteg o un o dair fferm o’r enw hwnnw ar lawr y cwm, ac ni setlwyd ef yn llwyr tan y 1870au: hyd y 1860au roedd y cyfrifiad yn dal i alw’r ardal yn Gwm-du.[[cite:t3c-morgan-maesteg,t3c-maesteg200-history]]",
    "## Y brodyr o’r Fenni",
    "Yn 1825 ffurfiwyd cwmni i adeiladu Rheilffordd Dyffryn Llynfi a Phorthcawl, tramffordd geffylau i lawr i harbwr newydd ar yr arfordir. Prynodd Thomas Jones a’i frodyr Charles a William o’r Fenni brydlesi mwynau’n rhad gan ffermydd Llynfi a mynd â hwy i Ddinas Llundain, lle cawsant fuddsoddwyr yn y fasnach wlân. Bu farw Thomas cyn gwneud y cytundebau, a Charles a ddaeth â’r gwaith i ben. Roedd y glo a’r haearn gorau ar fferm Maesteg Uchaf, ger Ysgol Maesteg heddiw.[[cite:t3c-maesteg200-history]]",
    "## Tabor",
    "Un ar bymtheg oed oedd Elizabeth John, a ganodd y gân newydd yn festri Tabor. Mae’r capel lle clywyd yr anthem yn gyhoeddus gyntaf bellach yn glwb gweithwyr.[[cite:t3c-rct-anthem]]",
    "## Bardd ac asgellwr",
    "Symudodd Vernon Watkins i Abertawe yn saith oed, ymunodd â Dylan Thomas ymhlith Bechgyn y Kardomah a gweithiodd yn Bletchley Park yn y rhyfel; galwodd Dylan ef yn “y Cymro dwysaf a mwyaf medrus sy’n ysgrifennu cerddi yn Saesneg”. Daeth JJ Williams, tra oedd yn dal yn Ysgol Ramadeg Maesteg, yr enillydd ieuengaf erioed o Ras Stryd Taf yn 1966, ac aeth ymlaen i sgorio deuddeg cais mewn deg ar hugain o gemau olynol i Gymru a phum cais prawf i’r Llewod.[[cite:t3c-wo-vwatkins,t3c-wa-jjwilliams]]",
])

# ---------------------------------------------------------------- Llanfaches
CITES["t3c-coflein-tabernacle"] = dict(short=COFLEIN, t="Tabernacle Independent Chapel, Llanvaches", by=COFLEIN,
    note=("The cause was founded under William Wroth with the support of Henry Jessey of Southwark; it met in members’ houses and barns and was nicknamed the ‘Antioch of the Independents’; during the Civil War Walter Cradock and the men of fighting age went to Bristol, and on their return found that some 800 new members had been added; the land for Tabernacle was given by Thomas Lewis of Llanfaches on a 999-year lease for one peppercorn a year.",
          "Sefydlwyd yr achos dan William Wroth gyda chefnogaeth Henry Jessey o Southwark; cyfarfu yn nhai ac ysguboriau’r aelodau a chafodd y llysenw ‘Antiochia’r Annibynwyr’; yn ystod y Rhyfel Cartref aeth Walter Cradock a’r dynion o oed ymladd i Fryste, ac ar eu dychweliad gwelsant fod tua 800 o aelodau newydd wedi’u hychwanegu; rhoddwyd y tir i’r Tabernacl gan Thomas Lewis o Lanfaches ar brydles 999 mlynedd am un gronyn pupur y flwyddyn."),
    url="https://coflein.gov.uk/en/site/10704", lang="en")
CITES["t3c-urc-llanvaches"] = dict(short=("United Reformed Church Wales", "Eglwys Ddiwygiedig Unedig Cymru"), t="Tabernacle Llanvaches",
    by=("United Reformed Church Wales", "Eglwys Ddiwygiedig Unedig Cymru"),
    note=("The first formal meeting place was probably set up in 1689 on land in and near Carrow Hill, near Wroth Cottage, which still stands; in the late 1790s Thomas Lewis gave land for the present Tabernacle, because the church wanted its own burial ground, and it was built in 1802; Llanfaches was still acknowledged as the ‘Mother Church’ and annual pilgrimages were made to it; in June 1989 a great congregation from Glamorgan, Breconshire, Gwent and the Welsh church in Bristol marked 350 years; the last service, of carols and lessons, was held on 7 December 2025 with standing room only, after 386 years.",
          "Mae’n debyg i’r man cyfarfod ffurfiol cyntaf gael ei sefydlu yn 1689 ar dir yn Carrow Hill ac yn ei ymyl, ger Bwthyn Wroth, sy’n dal i sefyll; ar ddiwedd y 1790au rhoddodd Thomas Lewis dir i’r Tabernacl presennol, gan fod yr eglwys am gael ei mynwent ei hun, ac fe’i hadeiladwyd yn 1802; cydnabyddid Llanfaches o hyd yn ‘Fam Eglwys’ a gwneid pererindodau blynyddol iddi; ym mis Mehefin 1989 daeth cynulleidfa fawr o Forgannwg, Brycheiniog, Gwent a’r eglwys Gymraeg ym Mryste i nodi 350 mlynedd; cynhaliwyd y gwasanaeth olaf, o garolau a llithiau, ar 7 Rhagfyr 2025 a’r capel dan ei sang, wedi 386 o flynyddoedd."),
    url="https://www.urcwales.org.uk/?p=13719", lang="en")

ADD["town-llanfaches"] = dict(en=[
    "## The Antioch of the Independents",
    "Wroth founded the church with the support of Henry Jessey of Southwark, and at first it had no chapel: its members met in their own houses and barns, and it grew so fast that it was also called the Antioch of the Independents. In the Civil War Walter Cradock took the men of fighting age to Bristol, and when they came home they found that those left behind had brought some 800 new members into the church.[[cite:t3c-coflein-tabernacle]]",
    "## From Carrow Hill to the Tabernacle",
    "The first meeting house was probably set up in 1689 on land at Carrow Hill, near Wroth Cottage, which still stands. In the late 1790s Thomas Lewis of Llanfaches gave land for a new chapel on a 999-year lease, for one peppercorn a year, so that the church could have its own burial ground. As chapels rose across Wales, Llanfaches was still honoured as the Mother Church, and pilgrims came to it every year.[[cite:t3c-urc-llanvaches,t3c-coflein-tabernacle]]",
    "## The last service",
    "In June 1989 people came from Glamorgan, Breconshire, Gwent and the Welsh church in Bristol to mark 350 years of Nonconformity in Wales, saying “our roots are here, and this is where it all began”. After the Covid years the congregation dwindled, and the last service, of carols and lessons, was held on 7 December 2025, with standing room only, 386 years after the church was founded.[[cite:t3c-urc-llanvaches]]",
], cy=[
    "## Antiochia’r Annibynwyr",
    "Sefydlodd Wroth yr eglwys gyda chefnogaeth Henry Jessey o Southwark, ac ar y dechrau nid oedd ganddi gapel: cyfarfu’r aelodau yn eu tai a’u hysguboriau eu hunain, a thyfodd mor gyflym nes ei galw hefyd yn Antiochia’r Annibynwyr. Yn y Rhyfel Cartref aeth Walter Cradock â’r dynion o oed ymladd i Fryste, a phan ddaethant adref gwelsant fod y rhai a arhosodd wedi dod â thua 800 o aelodau newydd i’r eglwys.[[cite:t3c-coflein-tabernacle]]",
    "## O Carrow Hill i’r Tabernacl",
    "Mae’n debyg i’r tŷ cwrdd cyntaf gael ei godi yn 1689 ar dir yn Carrow Hill, ger Bwthyn Wroth, sy’n dal i sefyll. Ar ddiwedd y 1790au rhoddodd Thomas Lewis o Lanfaches dir i gapel newydd ar brydles 999 mlynedd, am un gronyn pupur y flwyddyn, er mwyn i’r eglwys gael ei mynwent ei hun. Wrth i gapeli godi ledled Cymru, parhawyd i anrhydeddu Llanfaches fel y Fam Eglwys, a deuai pererinion iddi bob blwyddyn.[[cite:t3c-urc-llanvaches,t3c-coflein-tabernacle]]",
    "## Y gwasanaeth olaf",
    "Ym mis Mehefin 1989 daeth pobl o Forgannwg, Brycheiniog, Gwent a’r eglwys Gymraeg ym Mryste i nodi 350 mlynedd o Anghydffurfiaeth yng Nghymru, gan ddweud “mae ein gwreiddiau yma, a dyma lle dechreuodd y cyfan”. Wedi blynyddoedd Covid lleihaodd y gynulleidfa, a chynhaliwyd y gwasanaeth olaf, o garolau a llithiau, ar 7 Rhagfyr 2025, a’r capel dan ei sang, 386 o flynyddoedd wedi sefydlu’r eglwys.[[cite:t3c-urc-llanvaches]]",
])

# ---------------------------------------------------------------- Ogmore-by-Sea
CITES["t3c-coflein-ogmore"] = dict(short=COFLEIN, t="Ogmore Castle", by=COFLEIN,
    note=("The keep was first of two storeys, and a third was added later with a stair turret and garderobe; the gatehouse, part of the curtain wall, keeps the stone abutments of its drawbridge; to the north-east is a late 12th-century cellar.",
          "Dau lawr oedd i’r gorthwr ar y dechrau, ac ychwanegwyd trydydd yn ddiweddarach gyda thŵr grisiau a geudy; mae’r porthdy, rhan o’r llenfur, yn cadw ategion carreg ei bont godi; i’r gogledd-ddwyrain mae seler o ddiwedd y 12fed ganrif."),
    url="https://www.coflein.gov.uk/en/site/93019/details/OGMORE+CASTLE/", lang="en")
CITES["t3c-ggat-merthyrmawr"] = dict(short=GGAT, t="Kenfig and Merthyr Mawr HLCA012: Merthyr Mawr", by=GGAT,
    note=("Merthyr Mawr House was built in 1806–09 by Sir John Nicholl, to designs by Henry Wood of Bristol, faced in white local limestone, with a veranda of 1819; it replaced the 16th/17th-century hall of the Stradling family, part of whose Tudor courtyard survives as a farm building; a painting of 1867 by Mary de la Beche Nicholl shows a view framed by trees to Ogmore Castle; in the village, Church Cottage is a 17th-century lobby-entry house, Diana Cottage dates from about 1700, and Oak Cottage keeps its 16th-century four-centred stone doorway; the village had a mill, later replaced by a sawmill.",
          "Codwyd Tŷ Merthyr Mawr yn 1806–09 gan Syr John Nicholl, i gynlluniau Henry Wood o Fryste, ag wyneb o galchfaen gwyn lleol a feranda o 1819; disodlodd neuadd teulu Stradling o’r 16eg/17eg ganrif, ac erys rhan o’i chwrt Tuduraidd fel adeilad fferm; mae paentiad o 1867 gan Mary de la Beche Nicholl yn dangos golygfa drwy’r coed at Gastell Ogwr; yn y pentref, tŷ mynediad-lobi o’r 17eg ganrif yw Church Cottage, mae Diana Cottage o tua 1700, ac mae Oak Cottage yn cadw ei drws carreg pedwar-canol o’r 16eg ganrif; roedd melin yn y pentref, a melin lifio yn ei lle wedyn."),
    url="https://www.ggat.org.uk/cadw/historic_landscape/kenfig/english/merthyr_mawr_012.html", lang="en")
CITES["t3c-cadw-merthyrmawrpark"] = dict(short=("Cadw, Register of Parks and Gardens", "Cadw, Cofrestr Parciau a Gerddi"), t="Merthyr Mawr House",
    by=("Cadw, Register of Parks and Gardens", "Cadw, Cofrestr Parciau a Gerddi"),
    note=("Sir John Nicholl laid out the park between 1806 and 1838 and took a very active part, drawing designs for walls and fences and plans for tree planting; in the 1850s a cricket pitch with pavilion and bandstand was made south of the road, with a tunnel beneath the road giving private access from the house; a long glasshouse of 1900, by Skinner Board & Co. of Bristol, stands against the kitchen garden wall.",
          "Gosododd Syr John Nicholl y parc rhwng 1806 a 1838 gan gymryd rhan weithgar iawn, gan lunio cynlluniau ar gyfer waliau a ffensys a phlannu coed; yn y 1850au gwnaed cae criced gyda phafiliwn a llwyfan band i’r de o’r ffordd, a thwnnel dan y ffordd yn rhoi mynediad preifat o’r tŷ; saif tŷ gwydr hir o 1900, gan Skinner Board & Co. o Fryste, yn erbyn wal yr ardd lysiau."),
    url="https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=204", lang="en")

ADD["town-ogmore-by-sea"] = dict(en=[
    "## Inside the castle",
    "Ogmore’s keep was first built two storeys high, and a third storey was added later, with a stair turret and a garderobe. The small gatehouse in the curtain wall still keeps the stone abutments of its drawbridge, and to the north-east lies a cellar of the late 1100s.[[cite:t3c-coflein-ogmore]]",
    "## Merthyr Mawr House",
    "Henry Wood of Bristol designed the new house for Sir John Nicholl, faced in white local limestone, with a long veranda added in 1819. It replaced the old hall of the Stradling family, and part of its Tudor courtyard still stands as a farm building. Sir John drew his own designs for the walls and fences and planned the planting of the trees, and a painting of 1867 by Mary de la Beche Nicholl shows the view from the garden, framed by trees, to Ogmore Castle.[[cite:t3c-ggat-merthyrmawr,t3c-cadw-merthyrmawrpark]]",
    "## Cricket and glass",
    "In the 1850s a cricket pitch was laid out south of the road, with a pavilion and a bandstand, and a tunnel under the road let the family walk to it in private. Against the kitchen garden wall stands a long glasshouse of 1900, built by Skinner Board and Company of Bristol.[[cite:t3c-cadw-merthyrmawrpark]]",
    "## The thatched cottages",
    "Among the thatched cottages of Merthyr Mawr, Church Cottage is a lobby-entry house of the 1600s, Diana Cottage dates from about 1700, and Oak Cottage still has its stone doorway of the 1500s. The village once had its own mill, later replaced by a sawmill.[[cite:t3c-ggat-merthyrmawr]]",
], cy=[
    "## Y tu mewn i’r castell",
    "Dau lawr o uchder oedd gorthwr Ogwr ar y dechrau, ac ychwanegwyd trydydd llawr yn ddiweddarach, gyda thŵr grisiau a geudy. Mae’r porthdy bach yn y llenfur yn dal i gadw ategion carreg ei bont godi, ac i’r gogledd-ddwyrain mae seler o ddiwedd y 1100au.[[cite:t3c-coflein-ogmore]]",
    "## Tŷ Merthyr Mawr",
    "Cynlluniodd Henry Wood o Fryste y tŷ newydd i Syr John Nicholl, ag wyneb o galchfaen gwyn lleol, ac ychwanegwyd feranda hir yn 1819. Disodlodd hen neuadd teulu Stradling, ac mae rhan o’i chwrt Tuduraidd yn dal i sefyll fel adeilad fferm. Lluniodd Syr John ei gynlluniau ei hun ar gyfer y waliau a’r ffensys a chynllunio plannu’r coed, ac mae paentiad o 1867 gan Mary de la Beche Nicholl yn dangos yr olygfa o’r ardd, rhwng y coed, at Gastell Ogwr.[[cite:t3c-ggat-merthyrmawr,t3c-cadw-merthyrmawrpark]]",
    "## Criced a gwydr",
    "Yn y 1850au gosodwyd cae criced i’r de o’r ffordd, gyda phafiliwn a llwyfan band, a gadawai twnnel dan y ffordd i’r teulu gerdded ato’n breifat. Yn erbyn wal yr ardd lysiau saif tŷ gwydr hir o 1900, a adeiladwyd gan Skinner Board and Company o Fryste.[[cite:t3c-cadw-merthyrmawrpark]]",
    "## Y bythynnod to gwellt",
    "Ymhlith bythynnod to gwellt Merthyr Mawr, tŷ mynediad-lobi o’r 1600au yw Church Cottage, mae Diana Cottage o tua 1700, ac mae gan Oak Cottage ei drws carreg o’r 1500au o hyd. Bu gan y pentref ei felin ei hun ar un adeg, a melin lifio yn ei lle wedyn.[[cite:t3c-ggat-merthyrmawr]]",
])

# ---------------------------------------------------------------- Hirwaun
CITES["t3c-rct-hirwaun"] = dict(short=RCT, t="Hirwaun", by=RCT,
    note=("The ironworks stood on the north bank of the Cynon in Penderyn parish, Breconshire, and the village grew on the south bank in Aberdare parish, the river marking the county boundary; in 1813 there were 64 houses near the works, 5 at Penhow and 38 at Coedcae’rfelin; during the Merthyr Rising of 1831 a red flag was raised at Hirwaun, apparently the first time in Britain; Francis Crawshay, respected by his workers, is said to have learnt Welsh and lived in a small cottage at Tir Gwyn Bach instead of Ty Mawr, built by Anthony Bacon in 1784; Crawshay’s Tower, built about 1848, was 30 feet high with three floors and six round windows; the Vale of Neath Railway opened in September 1851, a brickworks opened in 1852 and closed in 1973, and a Royal Ordnance Factory was built in the Second World War on the site of today’s industrial estate; Tyrone O’Sullivan, NUM branch secretary, led the Tower buyout, and the miners marched back to their colliery on 23 December 1994; he was appointed OBE in 1996.",
          "Safai’r gwaith haearn ar lan ogleddol Cynon ym mhlwyf Penderyn, sir Frycheiniog, a thyfodd y pentref ar y lan ddeheuol ym mhlwyf Aberdâr, a’r afon yn ffin rhwng y siroedd; yn 1813 roedd 64 o dai ger y gwaith, 5 ym Mhenhow a 38 yng Nghoedcae’r-felin; yn ystod Gwrthryfel Merthyr 1831 codwyd baner goch yn Hirwaun, y tro cyntaf ym Mhrydain mae’n debyg; dywedir i Francis Crawshay, a oedd yn uchel ei barch gan ei weithwyr, ddysgu Cymraeg a byw mewn bwthyn bach yn Nhir Gwyn Bach yn lle Tŷ Mawr, a godwyd gan Anthony Bacon yn 1784; roedd Tŵr Crawshay, a godwyd tua 1848, yn 30 troedfedd o uchder gyda thri llawr a chwe ffenestr gron; agorodd Rheilffordd Cwm Nedd ym mis Medi 1851, agorodd gwaith brics yn 1852 a chau yn 1973, a chodwyd Ffatri Arfau Brenhinol yn yr Ail Ryfel Byd ar safle’r ystad ddiwydiannol heddiw; arweiniodd Tyrone O’Sullivan, ysgrifennydd cangen yr NUM, y pryniant yn y Tŵr, a gorymdeithiodd y glowyr yn ôl i’w glofa ar 23 Rhagfyr 1994; fe’i gwnaed yn OBE yn 1996."),
    url="https://webapps.rctcbc.gov.uk/heritagetrail/english/cynon/hirwaun.html", lang="en")
CITES["t3c-coflein-hirwaun"] = dict(short=COFLEIN, t="Hirwaun Ironworks", by=COFLEIN,
    note=("The ruins include four blast furnaces, the site of the manager’s house, two limekilns and a vast curved drystone tramroad causeway across the Cynon, with its sleeper blocks.",
          "Ymhlith yr adfeilion mae pedair ffwrnais chwyth, safle tŷ’r rheolwr, dwy odyn galch a sarn dramffordd fawr grom o gerrig sychion ar draws Cynon, gyda’i blociau cysgu."),
    url="https://coflein.gov.uk/en/site/40381", lang="en")

ADD["town-hirwaun"] = dict(en=[
    "## A village on the border",
    "The ironworks were built on the north bank of the Cynon, in the parish of Penderyn in Breconshire, while the village grew on the south bank, in the parish of Aberdare, so that the river divided the two counties. In 1813 there were still only 64 houses near the works, with 5 at Penhow and 38 at Coedcae’rfelin. During the Merthyr Rising of 1831 a red flag was raised at Hirwaun, apparently the first time that banner was raised in Britain.[[cite:t3c-rct-hirwaun]]",
    "## Francis Crawshay",
    "Francis Crawshay, who ran the works in the 1830s and 1840s, was well respected by his workers. He is said to have learnt Welsh, and rather than live in Ty Mawr, the large house Anthony Bacon had built in 1784, he lived in a small cottage of his own at Tir Gwyn Bach. About 1848 he built Crawshay’s Tower on the hillside above the village, 30 feet high, with three floors and six round windows.[[cite:t3c-rct-hirwaun]]",
    "## Railway, bricks and war",
    "The Vale of Neath Railway arrived in September 1851, and a brickworks opened beside the station in 1852 that gave work for over a century, until 1973. In the Second World War a Royal Ordnance Factory was built west of the village, where the industrial estate is now. A great curved causeway of dry stone that once carried the tramroad across the Cynon still survives beside the ruined furnaces.[[cite:t3c-rct-hirwaun,t3c-coflein-hirwaun]]",
    "## Marching home",
    "The Tower buyout was led by Tyrone O’Sullivan, secretary of the miners’ union branch, and on 23 December 1994 the miners marched back to the colliery that was now their own. He was appointed OBE in 1996.[[cite:t3c-rct-hirwaun]]",
], cy=[
    "## Pentref ar y ffin",
    "Codwyd y gwaith haearn ar lan ogleddol Cynon, ym mhlwyf Penderyn yn sir Frycheiniog, tra tyfodd y pentref ar y lan ddeheuol, ym mhlwyf Aberdâr, fel bod yr afon yn rhannu’r ddwy sir. Yn 1813 dim ond 64 o dai oedd ger y gwaith o hyd, gyda 5 ym Mhenhow a 38 yng Nghoedcae’r-felin. Yn ystod Gwrthryfel Merthyr 1831 codwyd baner goch yn Hirwaun, y tro cyntaf i’r faner honno gael ei chodi ym Mhrydain, mae’n debyg.[[cite:t3c-rct-hirwaun]]",
    "## Francis Crawshay",
    "Roedd Francis Crawshay, a fu’n rheoli’r gwaith yn y 1830au a’r 1840au, yn uchel ei barch gan ei weithwyr. Dywedir iddo ddysgu Cymraeg, ac yn lle byw yn Nhŷ Mawr, y tŷ mawr a gododd Anthony Bacon yn 1784, bu’n byw mewn bwthyn bach ei hun yn Nhir Gwyn Bach. Tua 1848 cododd Dŵr Crawshay ar y llethr uwchben y pentref, 30 troedfedd o uchder, gyda thri llawr a chwe ffenestr gron.[[cite:t3c-rct-hirwaun]]",
    "## Rheilffordd, brics a rhyfel",
    "Cyrhaeddodd Rheilffordd Cwm Nedd ym mis Medi 1851, ac agorodd gwaith brics wrth yr orsaf yn 1852 a roddodd waith am dros ganrif, hyd 1973. Yn yr Ail Ryfel Byd codwyd Ffatri Arfau Brenhinol i’r gorllewin o’r pentref, lle mae’r ystad ddiwydiannol heddiw. Mae sarn fawr grom o gerrig sychion a gludai’r dramffordd dros Gynon yn dal i sefyll ger y ffwrneisi adfeiliedig.[[cite:t3c-rct-hirwaun,t3c-coflein-hirwaun]]",
    "## Gorymdeithio adref",
    "Tyrone O’Sullivan, ysgrifennydd cangen undeb y glowyr, a arweiniodd y pryniant yn y Tŵr, ac ar 23 Rhagfyr 1994 gorymdeithiodd y glowyr yn ôl i’r lofa a oedd bellach yn eiddo iddynt hwy. Fe’i gwnaed yn OBE yn 1996.[[cite:t3c-rct-hirwaun]]",
])

# ---------------------------------------------------------------- Flemingston
CITES["t3c-vale-stathan"] = dict(short=("Vale of Glamorgan Council, County Treasures: St Athan", "Cyngor Bro Morgannwg, Trysorau’r Sir: Sain Tathan"),
    t="County Treasures: St Athan", by=("Vale of Glamorgan Council", "Cyngor Bro Morgannwg"),
    note=("Flemingston Court is of the 16th century, two storeys, with two-light windows with moulded stone mullions and four-centred lights, and a moulded pointed-arch stone doorframe; its detached kitchen, of the early 16th century, was probably given up when the kitchen moved into the house with the new north wing in the later 17th century, and perhaps became a bakehouse; beside it are the ruins of a house of the first half of the 16th century which may have been a pre-Reformation rectory, later perhaps a steward’s or farm manager’s house; the mid-19th-century planned farmyard, with an earlier barn, is like other model farms of the Vale; the Rectory, of the late 19th century, stands in a wooded garden with a walled garden and coach house; the telephone kiosk is of the 1936 design of Giles Gilbert Scott, probably put up after the Second World War.",
          "Mae Cwrt Trefflemin o’r 16eg ganrif, yn ddau lawr, gyda ffenestri dau olau â chorfeini carreg mowldiedig a goleuadau pedwar-canol, a ffrâm drws carreg bwaog fowldiedig; mae’n debyg i’w gegin ar wahân, o ddechrau’r 16eg ganrif, fynd yn segur pan symudodd y gegin i’r tŷ gyda’r asgell ogleddol newydd yn ddiweddarach yn yr 17eg ganrif, a dod efallai’n bobty; yn ei hymyl mae adfeilion tŷ o hanner cyntaf yr 16eg ganrif a allai fod yn rheithordy cyn y Diwygiad, ac yn dŷ stiward neu reolwr fferm wedyn efallai; mae’r buarth cynlluniedig o ganol y 19eg ganrif, gydag ysgubor gynharach, yn debyg i ffermydd model eraill y Fro; saif y Rheithordy, o ddiwedd y 19eg ganrif, mewn gardd goediog gyda gardd furiog a thŷ coets; mae’r ciosg ffôn o gynllun 1936 Giles Gilbert Scott, a’i godi wedi’r Ail Ryfel Byd mae’n debyg."),
    url="https://www.valeofglamorgan.gov.uk/files/Living/Planning/Policy/County_Treasures/St_Athan.pdf", lang="en")

ADD["town-flemingston"] = dict(en=[
    "## Flemingston Court",
    "Flemingston Court, a house of two storeys, keeps its stone-mullioned windows with four-centred lights and a moulded pointed doorway of the 1500s. Its kitchen first stood apart from the house, as was the custom then, and was probably given up when a new north wing brought the kitchen indoors in the later 1600s; the old kitchen may then have become a bakehouse.[[cite:t3c-vale-stathan]]",
    "## The old rectory",
    "Beside the Court are the ruins of another house of the early 1500s. Its setting and its look suggest that it was built as the rectory before the Reformation, and it may later have housed the steward or the farm manager.[[cite:t3c-vale-stathan]]",
    "## The model farm",
    "In the middle of the 1800s the farmyard of the Court was rebuilt to a plan, keeping an older barn, in the same way as other model farms of the Vale of Glamorgan.[[cite:t3c-vale-stathan]]",
    "## Rectory and red box",
    "The later Rectory, of the late 1800s, stands deep in a wooded garden north of the village, with its walled garden and coach house, and it adds to the quiet of the hillside. By the church stands a red telephone box of the 1936 design by Giles Gilbert Scott, probably put up after the Second World War.[[cite:t3c-vale-stathan]]",
], cy=[
    "## Cwrt Trefflemin",
    "Mae Cwrt Trefflemin, tŷ deulawr, yn cadw ei ffenestri â chorfeini carreg a goleuadau pedwar-canol a drws bwaog mowldiedig o’r 1500au. Safai ei gegin ar wahân i’r tŷ ar y dechrau, fel oedd yr arfer bryd hynny, ac mae’n debyg iddi fynd yn segur pan ddaeth asgell ogleddol newydd â’r gegin i mewn i’r tŷ yn ddiweddarach yn y 1600au; efallai i’r hen gegin ddod yn bobty wedyn.[[cite:t3c-vale-stathan]]",
    "## Yr hen reithordy",
    "Yn ymyl y Cwrt mae adfeilion tŷ arall o ddechrau’r 1500au. Mae ei safle a’i olwg yn awgrymu iddo gael ei godi’n rheithordy cyn y Diwygiad, ac efallai iddo fod yn gartref i’r stiward neu reolwr y fferm wedyn.[[cite:t3c-vale-stathan]]",
    "## Y fferm fodel",
    "Yng nghanol y 1800au ailadeiladwyd buarth y Cwrt yn ôl cynllun, gan gadw ysgubor hŷn, yn yr un modd â ffermydd model eraill Bro Morgannwg.[[cite:t3c-vale-stathan]]",
    "## Rheithordy a blwch coch",
    "Saif y Rheithordy diweddarach, o ddiwedd y 1800au, yn ddwfn mewn gardd goediog i’r gogledd o’r pentref, gyda’i ardd furiog a’i dŷ coets, ac mae’n ychwanegu at dawelwch y llethr. Wrth yr eglwys saif blwch ffôn coch o gynllun 1936 Giles Gilbert Scott, a godwyd wedi’r Ail Ryfel Byd mae’n debyg.[[cite:t3c-vale-stathan]]",
])

# ---------------------------------------------------------------- Gorseinon
CITES["t3c-dwb-grenfell"] = dict(short=DWB, t="GRENFELL, DAVID RHYS (‘DAI’) (1881–1968), Labour politician", by=DWB,
    note=("He left Penyrheol Elementary School at twelve to become a miner and studied mining, geology and mathematics at night school; he worked in Nova Scotia in 1903–05, where he gained his manager’s certificate in 1904 and laid the foundation of his knowledge of languages; he was Secretary for Mines from May 1940 to June 1942 and argued for the nationalisation of coal, again in his book Coal (1947); he spoke English, Welsh, French and German, was a member of the Gorsedd, was made a freeman of Swansea, and a bust of him stands in Swansea Guildhall; he died on 21 November 1968 and was buried at Brynteg Cemetery, Gorseinon.",
          "Gadawodd Ysgol Elfennol Penyrheol yn ddeuddeg oed i fynd yn löwr ac astudiodd fwyngloddio, daeareg a mathemateg mewn ysgol nos; bu’n gweithio yn Nova Scotia yn 1903–05, lle cafodd ei dystysgrif rheolwr yn 1904 a gosod sylfaen ei wybodaeth o ieithoedd; bu’n Ysgrifennydd y Mwyngloddiau o fis Mai 1940 hyd fis Mehefin 1942 a dadleuodd dros wladoli’r diwydiant glo, eto yn ei lyfr Coal (1947); siaradai Saesneg, Cymraeg, Ffrangeg ac Almaeneg, roedd yn aelod o’r Orsedd, fe’i gwnaed yn rhyddfreiniwr Abertawe, ac mae penddelw ohono yn Neuadd y Ddinas Abertawe; bu farw ar 21 Tachwedd 1968 a’i gladdu ym Mynwent Brynteg, Gorseinon."),
    url="https://biography.wales/article/s8-GREN-RHY-1881", lang="en")
CITES["t3c-nmrs-garngoch"] = dict(short=NMRS, t="Garngoch Colliery", by=NMRS,
    note=("John Glasbrook’s interests included timber merchants in Swansea, a brick and tile works at Forestfach and steam saw mills at South Dock; he bought Brynmor House in Swansea in 1850; in May 1950 David Thomas, aged 82, retired from Garngoch No. 3 after seventy years underground, having started at twelve at the Worcester pit, Fforestfach; he had been undermanager there since it was sunk 43 years before, and his son was an overman at the same pit; for the week ending 24 January 1959 the No. 3 Pit broke its own record with 4,646 tons; it closed on 11 February 1966, because men were needed for the refurbished Brynlliw Colliery; the headgear of No. 1 was reused at Brynlliw No. 2.",
          "Roedd diddordebau John Glasbrook yn cynnwys masnachwyr coed yn Abertawe, gwaith brics a theils yn Fforest-fach a melinau llifio stêm yn y Doc Deheuol; prynodd Dŷ Brynmor yn Abertawe yn 1850; ym mis Mai 1950 ymddeolodd David Thomas, 82 oed, o Garngoch Rhif 3 wedi saith deg mlynedd dan ddaear, wedi dechrau’n ddeuddeg oed ym mhwll Worcester, Fforest-fach; bu’n is-reolwr yno ers ei suddo 43 mlynedd ynghynt, ac roedd ei fab yn oruchwyliwr yn yr un pwll; yn yr wythnos yn diweddu 24 Ionawr 1959 torrodd Pwll Rhif 3 ei record ei hun gyda 4,646 tunnell; caeodd ar 11 Chwefror 1966, gan fod angen dynion ar gyfer Glofa Brynlliw a adnewyddwyd; ailddefnyddiwyd ffrâm weindio Rhif 1 ym Mrynlliw Rhif 2."),
    url="https://nmrs.org.uk/mines-map/coal-mining-in-the-british-isles/swales/gorseinon/garngoch-colliery/", lang="en")

ADD["town-gorseinon"] = dict(en=[
    "## Dai Grenfell, miner and minister",
    "Dai Grenfell taught himself mining, geology and mathematics at night school, and in 1903–05 he worked in Nova Scotia, where he gained his manager’s certificate and laid the foundation of his wide knowledge of languages: he came to speak Welsh, English, French and German. As Secretary for Mines from May 1940 to June 1942, at a most critical time of the war, he argued for bringing the coal industry into public hands, and pressed the case again in his book Coal in 1947. He died on 21 November 1968 and was laid to rest at Brynteg Cemetery in Gorseinon, and his bust stands in Swansea Guildhall.[[cite:t3c-dwb-grenfell]]",
    "## Seventy years underground",
    "In May 1950 David Thomas retired from Garngoch No. 3 Pit at the age of 82, after seventy years underground. He had started at twelve at the Worcester pit in Fforestfach, had been undermanager at No. 3 ever since it was sunk 43 years before, and his son worked beside him there as an overman.[[cite:t3c-nmrs-garngoch]]",
    "## The last of Garngoch",
    "In the week ending 24 January 1959 No. 3 Pit broke its own record, raising 4,646 tons of coal. It closed on 11 February 1966, when its men were needed at the rebuilt Brynlliw Colliery nearby, where the old headgear of No. 1 Pit already stood over a new shaft.[[cite:t3c-nmrs-garngoch]]",
], cy=[
    "## Dai Grenfell, glöwr a gweinidog",
    "Dysgodd Dai Grenfell fwyngloddio, daeareg a mathemateg iddo’i hun mewn ysgol nos, ac yn 1903–05 bu’n gweithio yn Nova Scotia, lle cafodd ei dystysgrif rheolwr a gosod sylfaen ei wybodaeth eang o ieithoedd: daeth i siarad Cymraeg, Saesneg, Ffrangeg ac Almaeneg. Fel Ysgrifennydd y Mwyngloddiau o fis Mai 1940 hyd fis Mehefin 1942, ar adeg dyngedfennol iawn yn y rhyfel, dadleuodd dros roi’r diwydiant glo yn nwylo’r cyhoedd, a phwysodd yr achos eto yn ei lyfr Coal yn 1947. Bu farw ar 21 Tachwedd 1968 a’i roi i orffwys ym Mynwent Brynteg yng Ngorseinon, ac mae ei benddelw yn Neuadd y Ddinas Abertawe.[[cite:t3c-dwb-grenfell]]",
    "## Saith deg mlynedd dan ddaear",
    "Ym mis Mai 1950 ymddeolodd David Thomas o Bwll Rhif 3 Garngoch yn 82 oed, wedi saith deg mlynedd dan ddaear. Roedd wedi dechrau’n ddeuddeg oed ym mhwll Worcester yn Fforest-fach, bu’n is-reolwr yn Rhif 3 byth ers ei suddo 43 mlynedd ynghynt, a gweithiai ei fab wrth ei ochr yno fel goruchwyliwr.[[cite:t3c-nmrs-garngoch]]",
    "## Diwedd Garngoch",
    "Yn yr wythnos yn diweddu 24 Ionawr 1959 torrodd Pwll Rhif 3 ei record ei hun, gan godi 4,646 tunnell o lo. Caeodd ar 11 Chwefror 1966, pan oedd angen ei ddynion yng Nglofa Brynlliw gerllaw, a ailadeiladwyd, lle safai hen ffrâm weindio Pwll Rhif 1 eisoes uwchben siafft newydd.[[cite:t3c-nmrs-garngoch]]",
])

# ---------------------------------------------------------------- Pontardawe
CITES["t3c-morgan-pontardawe"] = dict(short=MORGAN, t="Handbook of the Origin of Place-Names in Wales and Monmouthshire", by=MORGAN,
    note=("Pontardawe: pont, bridge; ar, on; Tawy, the river, which means the still or silent water; the bridge, built by William Edwards, connects the parishes of Llangiwg and Cilybebyll.",
          "Pontardawe: pont; ar; Tawy, yr afon, sy’n golygu’r dŵr llonydd neu dawel; mae’r bont, a godwyd gan William Edwards, yn cysylltu plwyfi Llangiwg a Chilybebyll."),
    url=MORGAN_URL2, lang="en")
CITES["t3c-pcw-hopkin"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Time Line, Llangiwg and neighbouring parishes",
    by=("People’s Collection Wales (from the Cwmgors local history pages)", "Casgliad y Werin Cymru (o dudalennau hanes lleol Cwm-gors)"),
    note=("In 1832 Roger Hopkin of Gwaun-Cae-Gurwen sank a pit near Caeglas Terrace and made a tramway from it through Cwmgors towards Pontardawe, to take the coal in horse-drawn drams to the Swansea Canal there; its cuttings and embankments can still be traced, but water in the pit ended the scheme before any coal was raised.",
          "Yn 1832 suddodd Roger Hopkin o Waun-Cae-Gurwen bwll ger Teras Caeglas a gwneud tramffordd ohono drwy Gwm-gors tua Phontardawe, i gludo’r glo mewn dramiau ceffyl at Gamlas Abertawe yno; gellir olrhain ei hafnau a’i harglawddiau o hyd, ond rhoddodd dŵr yn y pwll ben ar y cynllun cyn codi dim glo."),
    url="https://www.peoplescollection.wales/story/887041", lang="en")
CITES["t3c-swansea-gwenallt2"] = dict(short=("Swansea University", "Prifysgol Abertawe"), t="New biography of Gwenallt by Professor Alan Llwyd launched",
    by=("Swansea University press office, 2016", "Swyddfa’r wasg Prifysgol Abertawe, 2016"),
    note=("In 1894 Thomas Jones moved from Rhydcymerau to the Pontardawe area with Mary; he was first a gardener to the Gilbertson family, the great steel and tinplate makers of Pontardawe, and soon became a pitman at one of their works, where the wages were a little higher.",
          "Yn 1894 symudodd Thomas Jones o Rydcymerau i ardal Pontardawe gyda Mary; bu gyntaf yn arddwr i deulu Gilbertson, meistri dur a thunplat mawr Pontardawe, ac yn fuan aeth yn bitman yn un o’u gweithfeydd, lle roedd y cyflog ychydig yn uwch."),
    url="https://www-2018.swansea.ac.uk/press-office/news-archive/2016/newbiographyofgwenalltbyprofessoralanllwydlaunched.php", lang="en")
CITES["t3c-su-boyce"] = dict(short=("Swansea University", "Prifysgol Abertawe"), t="Max Boyce MBE, Honorary Fellow",
    by=("Swansea University", "Prifysgol Abertawe"),
    note=("Max Boyce had already recorded some of his early songs at the Valley Folk Club in Pontardawe, and when EMI heard the album and saw him perform live he was invited to record two live albums of his songs and stories.",
          "Roedd Max Boyce eisoes wedi recordio rhai o’i ganeuon cynnar yng Nghlwb Gwerin y Cwm ym Mhontardawe, a phan glywodd EMI yr albwm a’i weld yn perfformio’n fyw fe’i gwahoddwyd i recordio dau albwm byw o’i ganeuon a’i straeon."),
    url="https://www.swansea.ac.uk/alumni/honorary-awards/honorary-fellows/max-boyce-mbe/", lang="en")

ADD["town-pontardawe"] = dict(en=[
    "## Bridges over the silent river",
    "Tawe, or Tawy, is said to mean the still or silent water, and the bridge that gave the town its name joins the parishes of Llangiwg and Cilybebyll. Cefn Celfi farm is named here as early as 1493, a wooden bridge is recorded in 1583, and in 1767 the county voted £200 for a bridge of stone. When the canal came, Holly Street bridge was built over it in 1796.[[cite:t3c-morgan-pontardawe,t3c-pcw-llangiwg]]",
    "## A canal town grows",
    "In 1832 Roger Hopkin of Gwaun-Cae-Gurwen made a tramway from his new pit through Cwmgors towards Pontardawe, meant to carry coal in horse-drawn drams to the canal; water flooded the pit before any coal came up, but its cuttings can still be traced. Carpenter’s Row was built in 1830, the chapels of Adulam and Horeb opened in 1845, boats were built at the Cae’r Doc yard from 1850, and the railway from Swansea arrived in 1860.[[cite:t3c-pcw-hopkin,t3c-pcw-llangiwg]]",
    "## The Gilbertsons",
    "In 1861 William Gilbertson bought the Pontardawe tinplate works, and the Gilbertsons became the great steel and tinplate makers of the town. In 1869 William Gilbertson opened a reading room, which later became the Palace cinema. Gwenallt’s father, Thomas Jones, came here from Rhydcymerau in 1894 and worked first as the Gilbertsons’ gardener, then as a pitman at one of their works.[[cite:t3c-pcw-llangiwg,t3c-swansea-gwenallt2]]",
    "## The Valley Folk Club",
    "Max Boyce recorded some of his first songs at the Valley Folk Club in Pontardawe, and when EMI heard them and saw him on stage he was asked to record two live albums of songs and stories.[[cite:t3c-su-boyce]]",
], cy=[
    "## Pontydd dros yr afon dawel",
    "Dywedir mai ystyr Tawe, neu Tawy, yw’r dŵr llonydd neu dawel, ac mae’r bont a roddodd ei henw i’r dref yn uno plwyfi Llangiwg a Chilybebyll. Enwir fferm Cefn Celfi yma mor gynnar â 1493, cofnodir pont bren yn 1583, ac yn 1767 pleidleisiodd y sir £200 am bont o garreg. Pan ddaeth y gamlas, codwyd pont Holly Street drosti yn 1796.[[cite:t3c-morgan-pontardawe,t3c-pcw-llangiwg]]",
    "## Tref y gamlas yn tyfu",
    "Yn 1832 gwnaeth Roger Hopkin o Waun-Cae-Gurwen dramffordd o’i bwll newydd drwy Gwm-gors tua Phontardawe, i gludo glo mewn dramiau ceffyl at y gamlas; boddodd dŵr y pwll cyn codi dim glo, ond gellir olrhain ei hafnau o hyd. Codwyd Carpenter’s Row yn 1830, agorodd capeli Adulam a Horeb yn 1845, adeiladwyd cychod yn iard Cae’r Doc o 1850, a chyrhaeddodd y rheilffordd o Abertawe yn 1860.[[cite:t3c-pcw-hopkin,t3c-pcw-llangiwg]]",
    "## Teulu Gilbertson",
    "Yn 1861 prynodd William Gilbertson waith tunplat Pontardawe, a daeth teulu Gilbertson yn feistri dur a thunplat mawr y dref. Yn 1869 agorodd William Gilbertson ystafell ddarllen, a ddaeth yn sinema’r Palace yn ddiweddarach. Daeth tad Gwenallt, Thomas Jones, yma o Rydcymerau yn 1894 a gweithio gyntaf yn arddwr i deulu Gilbertson, ac yna’n bitman yn un o’u gweithfeydd.[[cite:t3c-pcw-llangiwg,t3c-swansea-gwenallt2]]",
    "## Clwb Gwerin y Cwm",
    "Recordiodd Max Boyce rai o’i ganeuon cyntaf yng Nghlwb Gwerin y Cwm ym Mhontardawe, a phan glywodd EMI hwy a’i weld ar lwyfan gofynnwyd iddo recordio dau albwm byw o ganeuon a straeon.[[cite:t3c-su-boyce]]",
])

# ---------------------------------------------------------------- Nelson
CITES["t3c-cadw-llancaiach"] = dict(short=CADW_LB, t="Llancaiach Fawr", by=CADW_LB,
    note=("David ap Richard was the first lord of the manor and under-sheriff in 1549; the staircases, apart from the later timber one, are built within the walls, giving a network of escape routes; the number of staircases was traditionally said to equal the number of rooms, fourteen, and nine remain; most doorways have heavy double-thickness doors, some with their massive iron bolts, and barricade holes in the walls behind; the Tudor fireplace of the Great Hall is painted blue with woad; the rear wing has dove nesting holes; on the top floor are a cheese room and a counting house with a pigeon loft over the stairs.",
          "David ap Richard oedd arglwydd cyntaf y faenor ac is-siryf yn 1549; mae’r grisiau, ar wahân i’r un pren diweddarach, wedi’u codi o fewn y waliau, gan roi rhwydwaith o lwybrau dianc; dywedid yn draddodiadol fod nifer y grisiau’n hafal i nifer yr ystafelloedd, pedair ar ddeg, ac erys naw; mae gan y rhan fwyaf o’r drysau ddrysau trwm dwbl, rhai â’u bolltau haearn anferth, a thyllau bario yn y waliau y tu ôl; mae lle tân Tuduraidd y Neuadd Fawr wedi’i baentio’n las â glaslys; mae tyllau nythu colomennod yn yr asgell gefn; ar y llawr uchaf mae ystafell gaws a thŷ cyfrif gyda llofft golomennod uwchben y grisiau."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13562", lang="en")
CITES["t3c-coflein-ballcourt"] = dict(short=COFLEIN, t="Old Ball Court, The Square, Nelson", by=COFLEIN,
    note=("The court, about 21 feet high and 80 feet long, was built by the Royal Oak to draw customers from the Nelson Inn, where the game had been played in the yard; it made Nelson a major centre of the game, like Llantrisant, Cowbridge, Aberdare, Porth and Jersey Marine, and all the great Welsh players of the day played there before large crowds; through most of the 20th century the Welsh championship was contested only by Nelson players; a one-wall court was marked in 1995, bringing international fixtures; the court was shortened to 60 feet in the 1990s and seating was built in 2010; it is the only reminder in Wales of this once popular folk sport.",
          "Codwyd y cwrt, tua 21 troedfedd o uchder ac 80 troedfedd o hyd, gan y Royal Oak i ddenu cwsmeriaid o’r Nelson Inn, lle chwaraeid y gêm yn yr iard; gwnaeth Nelson yn ganolfan bwysig i’r gêm, fel Llantrisant, y Bont-faen, Aberdâr, Porth a Jersey Marine, a chwaraeodd holl chwaraewyr mawr Cymru’r dydd yno o flaen torfeydd mawr; drwy’r rhan fwyaf o’r 20fed ganrif dim ond chwaraewyr Nelson a gystadlai am bencampwriaeth Cymru; marciwyd cwrt un wal yn 1995, gan ddod â gemau rhyngwladol; byrhawyd y cwrt i 60 troedfedd yn y 1990au a chodwyd seddau yn 2010; dyma’r unig atgof yng Nghymru o’r gamp werin hon a fu unwaith mor boblogaidd."),
    url="https://coflein.gov.uk/en/site/32811", lang="en")
CITES["t3c-cadw-ballcourt"] = dict(short=CADW_LB, t="Handball court, Nelson", by=CADW_LB,
    note=("The game was first played against a wall of the Nelson Inn, now the Village Inn; wire netting was first put up in 1913, after the police station was built nearby in 1910.",
          "Chwaraeid y gêm gyntaf yn erbyn wal y Nelson Inn, y Village Inn bellach; codwyd rhwyd wifren gyntaf yn 1913, wedi codi gorsaf yr heddlu gerllaw yn 1910."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13574", lang="en")

ADD["town-nelson"] = dict(en=[
    "## A house of hidden stairs",
    "David ap Richard, the first lord of the manor, was under-sheriff in 1549. Inside his house the stairs are built within the thick walls, a network of escape routes in a house that looks undefended from outside; it was said there were as many staircases as rooms, fourteen, and nine remain. The heavy doors are of double thickness, some still with their massive iron bolts, and holes in the walls behind them held bars to brace them.[[cite:t3c-cadw-llancaiach]]",
    "## Woad and pigeons",
    "The Tudor fireplace of the Great Hall is painted blue with woad. Doves nested in holes built into the back wing, and at the top of the house are a cheese room and a counting house, with a pigeon loft over its stairs.[[cite:t3c-cadw-llancaiach]]",
    "## The Old Ball Court",
    "The game was first played against a wall of the Nelson Inn, until the Royal Oak built a court of its own, 21 feet high and 80 feet long, to draw the customers away. It made Nelson one of the great centres of handball, alongside Llantrisant, Cowbridge, Aberdare and Porth, and all the best Welsh players of the day came to play before large, excited crowds. Wire netting went up in 1913, after a police station was built nearby.[[cite:t3c-coflein-ballcourt,t3c-cadw-ballcourt]]",
    "## Still played",
    "For most of the 1900s the Welsh championship was played out among Nelson’s own players. A one-wall court was marked out in 1995, and it brought games against players from other countries. It is now the only reminder in Wales of this once much-loved folk sport.[[cite:t3c-coflein-ballcourt]]",
], cy=[
    "## Tŷ’r grisiau cudd",
    "Roedd David ap Richard, arglwydd cyntaf y faenor, yn is-siryf yn 1549. Y tu mewn i’w dŷ mae’r grisiau wedi’u codi o fewn y waliau trwchus, rhwydwaith o lwybrau dianc mewn tŷ sy’n edrych yn ddiamddiffyn o’r tu allan; dywedid bod cymaint o risiau ag o ystafelloedd, pedair ar ddeg, ac erys naw. Mae’r drysau trwm yn ddwbl eu trwch, rhai â’u bolltau haearn anferth o hyd, a daliai tyllau yn y waliau y tu ôl iddynt farrau i’w cryfhau.[[cite:t3c-cadw-llancaiach]]",
    "## Glaslys a cholomennod",
    "Mae lle tân Tuduraidd y Neuadd Fawr wedi’i baentio’n las â glaslys. Nythai colomennod mewn tyllau yn wal yr asgell gefn, ac ar ben y tŷ mae ystafell gaws a thŷ cyfrif, gyda llofft golomennod uwchben ei risiau.[[cite:t3c-cadw-llancaiach]]",
    "## Yr Hen Gwrt Pêl",
    "Chwaraeid y gêm gyntaf yn erbyn wal y Nelson Inn, nes i’r Royal Oak godi cwrt ei hun, 21 troedfedd o uchder ac 80 troedfedd o hyd, i ddenu’r cwsmeriaid oddi yno. Gwnaeth hynny Nelson yn un o ganolfannau mawr pêl-law, ochr yn ochr â Llantrisant, y Bont-faen, Aberdâr a Phorth, a deuai holl chwaraewyr gorau Cymru’r dydd i chwarae o flaen torfeydd mawr, cyffrous. Codwyd rhwyd wifren yn 1913, wedi codi gorsaf heddlu gerllaw.[[cite:t3c-coflein-ballcourt,t3c-cadw-ballcourt]]",
    "## Yn dal i chwarae",
    "Drwy’r rhan fwyaf o’r 1900au ymladdwyd pencampwriaeth Cymru rhwng chwaraewyr Nelson ei hun. Marciwyd cwrt un wal yn 1995, a daeth hynny â gemau yn erbyn chwaraewyr o wledydd eraill. Dyma bellach yr unig atgof yng Nghymru o’r gamp werin hon a fu unwaith mor annwyl.[[cite:t3c-coflein-ballcourt]]",
])

# ---------------------------------------------------------------- Caerwent
CITES["t3c-britannia-caerwent"] = dict(short=("Peter Guest, Britannia", "Peter Guest, Britannia"),
    t="The Forum-Basilica at Caerwent (Venta Silurum): A History of the Roman Silures", by=("Britannia, Cambridge University Press", "Britannia, Gwasg Prifysgol Caergrawnt"),
    note=("The forum-basilica, where the administrative, judicial, commercial and religious business of the city was done, was planned and built about 115–20 and rebuilt about 350, when the civitas of the Silures adapted a civic building that had stood for 230 years; nearby, the last shops and workshops were demolished about 330 and replaced by a temple in a sacred precinct used through the 4th century; late in its life smiths worked forges in the nave; no earlier than 395 the hall was systematically taken down and most of its fabric removed for reuse.",
          "Cynlluniwyd ac adeiladwyd y fforwm-basilica, lle cynhelid busnes gweinyddol, barnwrol, masnachol a chrefyddol y ddinas, tua 115–20 a’i ailadeiladu tua 350, pan addasodd civitas y Silwriaid adeilad dinesig a safai ers 230 mlynedd; gerllaw, dymchwelwyd y siopau a’r gweithdai olaf tua 330 a chodi teml mewn cysegr a ddefnyddiwyd drwy’r 4edd ganrif; yn hwyr yn ei oes gweithiai gofaint efeiliau yng nghorff y neuadd; heb fod yn gynharach na 395 tynnwyd y neuadd i lawr yn drefnus a symud y rhan fwyaf o’i defnydd i’w ailddefnyddio."),
    url="https://www.cambridge.org/core/journals/britannia/article/forumbasilica-at-caerwent-venta-silurum-a-history-of-the-roman-silures/26FCA11C3EB9A2377ED809DD6F45ADF1", lang="en")
CITES["t3c-cadw-caerwentchurch"] = dict(short=CADW_LB, t="Church of St Stephen and St Tathan, Caerwent", by=CADW_LB,
    note=("The church appears to be 13th century in origin, its chancel Early English; the main body was rebuilt probably in the late 15th or early 16th century, with the porch and tower; it was restored in 1851, and again in 1910–12 by G. E. Halliday of Cardiff, when the long-demolished south aisle was rebuilt; the organ and north nave glass are memorials to the First World War and the west tower window of 1947 to the Second; the tower and south aisle were repaired after a lightning strike in 1974.",
          "Ymddengys fod yr eglwys yn tarddu o’r 13eg ganrif, a’i changell yn Seisnig Gynnar; ailadeiladwyd y prif gorff yn niwedd y 15fed neu ddechrau’r 16eg ganrif mae’n debyg, gyda’r porth a’r tŵr; adferwyd hi yn 1851, ac eto yn 1910–12 gan G. E. Halliday o Gaerdydd, pan ailgodwyd yr eil ddeheuol a ddymchwelwyd ers tro; mae’r organ a gwydr gogleddol corff yr eglwys yn gofebion i’r Rhyfel Byd Cyntaf a ffenestr orllewinol y tŵr o 1947 i’r Ail; trwsiwyd y tŵr a’r eil ddeheuol wedi i fellten ei tharo yn 1974."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2014", lang="en")

ADD["town-caerwent"] = dict(en=[
    "## The forum-basilica",
    "At the heart of the town stood the forum-basilica, where the business of the Silures was done: government, justice, trade and worship. It was planned and built about 115–20, and about 350 the people of Venta rebuilt it, renewing a hall that had already stood for 230 years. Nearby, shops and workshops were cleared about 330 to make way for a temple in its own sacred precinct, which stayed in use through the 300s.[[cite:t3c-britannia-caerwent]]",
    "## The end of the great hall",
    "In its last years blacksmiths worked forges inside the hall. Then, no earlier than 395, it was taken down with care and most of its stone carried away to be used again, while some of the rooms beside it stayed in use, perhaps into the 400s.[[cite:t3c-britannia-caerwent]]",
    "## St Stephen and St Tathan",
    "The parish church, dedicated to St Stephen and St Tathan, goes back to the 1200s, and its nave, porch and tower were rebuilt around 1500. It was restored in 1851, and in 1910–12 G. E. Halliday of Cardiff rebuilt its long-lost south aisle. The organ and the north windows remember the First World War, the west window of 1947 the Second, and the tower was repaired after it was struck by lightning in 1974.[[cite:t3c-cadw-caerwentchurch]]",
], cy=[
    "## Y fforwm-basilica",
    "Yng nghanol y dref safai’r fforwm-basilica, lle cynhelid busnes y Silwriaid: llywodraeth, cyfiawnder, masnach ac addoliad. Fe’i cynlluniwyd a’i hadeiladu tua 115–20, a thua 350 ailadeiladodd pobl Venta hi, gan adnewyddu neuadd a safai eisoes ers 230 mlynedd. Gerllaw, cliriwyd siopau a gweithdai tua 330 i wneud lle i deml yn ei chysegr ei hun, a fu’n cael ei defnyddio drwy’r 300au.[[cite:t3c-britannia-caerwent]]",
    "## Diwedd y neuadd fawr",
    "Yn ei blynyddoedd olaf gweithiai gofaint efeiliau y tu mewn i’r neuadd. Yna, heb fod yn gynharach na 395, fe’i tynnwyd i lawr yn ofalus a chludo’r rhan fwyaf o’i cherrig ymaith i’w defnyddio eto, tra parhaodd rhai o’r ystafelloedd wrth ei hochr i gael eu defnyddio, efallai i mewn i’r 400au.[[cite:t3c-britannia-caerwent]]",
    "## Sant Steffan a Sant Tathan",
    "Mae eglwys y plwyf, a gysegrwyd i Sant Steffan a Sant Tathan, yn mynd yn ôl i’r 1200au, ac ailadeiladwyd corff yr eglwys, y porth a’r tŵr tua 1500. Fe’i hadferwyd yn 1851, ac yn 1910–12 ailgododd G. E. Halliday o Gaerdydd ei heil ddeheuol a gollwyd ers tro. Mae’r organ a’r ffenestri gogleddol yn cofio’r Rhyfel Byd Cyntaf, ffenestr orllewinol 1947 yr Ail, a thrwsiwyd y tŵr wedi i fellten ei daro yn 1974.[[cite:t3c-cadw-caerwentchurch]]",
])

# ---------------------------------------------------------------- Loughor
CITES["t3c-morgan-loughor"] = dict(short=MORGAN, t="Handbook of the Origin of Place-Names in Wales and Monmouthshire", by=MORGAN,
    note=("Loughor is a corruption of Llychwr, part of the Welsh name Castell Llychwr; the castle was built on a height above the estuary; the name is from llwch, an inlet of water, a lake, and dwr, water; the ancient name was Treafanc, from the many beavers in the waters near by, afanc being the old Welsh name of the beaver; some suppose the place to be the Leucarum of the Antonine Itinerary.",
          "Llygriad o Llychwr yw Loughor, rhan o’r enw Cymraeg Castell Llychwr; codwyd y castell ar fryncyn uwchben yr aber; daw’r enw o llwch, cilfach o ddŵr, llyn, a dwr; yr hen enw oedd Treafanc, o’r afancod lawer yn y dyfroedd gerllaw, afanc yn hen enw Cymraeg ar yr anifail; tybia rhai mai dyma Leucarum Taith Antoninus."),
    url=MORGAN_URL2, lang="en")
CITES["t3c-coflein-loughorviaduct"] = dict(short=COFLEIN, t="Loughor Viaduct", by=COFLEIN,
    note=("The viaduct, built in 1852 entirely of timber, has since been re-decked first with wrought-iron and then with steel plate girders; an opening span of swing-bridge type at the western end was replaced by a fixed span in the 19th century; parts of the substructure are original.",
          "Mae’r draphont, a godwyd yn 1852 yn gyfan gwbl o bren, wedi cael dec newydd o drawstiau haearn gyr ac yna o ddur; disodlwyd rhychwant agor ar ffurf pont droi yn y pen gorllewinol gan rychwant sefydlog yn y 19eg ganrif; mae rhannau o’r is-strwythur yn wreiddiol."),
    url="https://coflein.gov.uk/en/site/34728", lang="en")
CITES["t3c-coflein-yspytty"] = dict(short=COFLEIN, t="Yspytty Tin Works", by=COFLEIN,
    note=("The Yspytty works, later St David’s Tin Works, was the first works in the Llanelli area not to have its own forge and puddling furnace; a gasometer on the 1880 map shows it had a private gasworks for lighting; when it was for sale in 1893 it had a twelve-room manager’s house with a walled garden in which stood a corrugated iron church; the works reopened in 1894.",
          "Gwaith Yspytty, Gwaith Tun Dewi Sant yn ddiweddarach, oedd y gwaith cyntaf yn ardal Llanelli heb ei efail a’i ffwrnais bwdlo ei hun; mae gasomedr ar fap 1880 yn dangos bod ganddo waith nwy preifat i’w oleuo; pan oedd ar werth yn 1893 roedd ganddo dŷ rheolwr deuddeg ystafell gyda gardd furiog lle safai eglwys o haearn rhychiog; ailagorodd y gwaith yn 1894."),
    url="https://coflein.gov.uk/en/site/40511", lang="en")
CITES["t3c-uwtsd-amazinggrace"] = dict(short=("University of Wales Trinity Saint David", "Prifysgol Cymru y Drindod Dewi Sant"),
    t="Amazing Grace: WAVDA students rekindle the fire of the 1904 Revival on the Sherman stage", by=("University of Wales Trinity Saint David", "Prifysgol Cymru y Drindod Dewi Sant"),
    note=("Students of the Welsh Academy of Voice and Dramatic Arts presented Mal Pope’s musical Amazing Grace at the Sherman Theatre, Cardiff, on 27 and 28 June 2025; set in Loughor, it follows Evan Roberts’s spiritual call and his journey from rejection to glory, as his message inspired over half a million people around the world.",
          "Cyflwynodd myfyrwyr Academi Llais a Chelfyddydau Dramatig Cymru sioe gerdd Mal Pope, Amazing Grace, yn Theatr y Sherman, Caerdydd, ar 27 a 28 Mehefin 2025; wedi’i lleoli yng Nghasllwchwr, mae’n dilyn galwad ysbrydol Evan Roberts a’i daith o wrthodiad i ogoniant, wrth i’w neges ysbrydoli dros hanner miliwn o bobl ledled y byd."),
    url="https://www.uwtsd.ac.uk/news/amazing-grace-wavda-students-rekindle-fire-1904-revival-sherman-stage", lang="en")

ADD["town-loughor"] = dict(en=[
    "## The beavers’ water",
    "Loughor is the English form of Llwchwr, from llwch, an inlet or lake, and dwr, water, and the full Welsh name, Castell Llwchwr, comes from the castle on its height above the estuary. Thomas Morgan gave an older name still, Treafanc, from the beavers, afancod in Welsh, that once abounded in the waters nearby.[[cite:t3c-morgan-loughor]]",
    "## Brunel’s timber viaduct",
    "Brunel’s viaduct was built wholly of timber in 1852, with a swing span at its western end that opened to let ships through. The swing span was fixed in place during the 1800s, and the deck has since been renewed, first with wrought iron and then with steel, but parts of the timber below are still the originals.[[cite:t3c-coflein-loughorviaduct]]",
    "## The Yspytty works",
    "The Yspytty tinplate works, later called St David’s, was the first in the Llanelli district to work without its own forge and puddling furnace, and by 1880 it had its own gasworks to light it. When it was offered for sale in 1893 its manager’s house had twelve rooms and a walled garden, with a church of corrugated iron standing in it, and the works opened again in 1894.[[cite:t3c-coflein-yspytty]]",
    "## Amazing Grace",
    "Evan Roberts’s story lives on the stage. Mal Pope’s musical Amazing Grace, set in Loughor, follows his call and his journey from rejection to glory, as his message reached over half a million people around the world, and students of the Welsh Academy of Voice and Dramatic Arts performed it at the Sherman Theatre in Cardiff in June 2025.[[cite:t3c-uwtsd-amazinggrace]]",
], cy=[
    "## Dŵr yr afancod",
    "Ffurf Saesneg ar Llwchwr yw Loughor, o llwch, cilfach neu lyn, a dwr, ac mae’r enw Cymraeg llawn, Castell Llwchwr, yn dod o’r castell ar ei fryncyn uwchben yr aber. Rhoddodd Thomas Morgan enw hŷn eto, Treafanc, o’r afancod a fu unwaith yn heidio yn y dyfroedd gerllaw.[[cite:t3c-morgan-loughor]]",
    "## Traphont bren Brunel",
    "Codwyd traphont Brunel yn gyfan gwbl o bren yn 1852, gyda rhychwant troi yn ei phen gorllewinol a agorai i adael llongau drwodd. Gosodwyd y rhychwant troi yn ei le yn ystod y 1800au, ac adnewyddwyd y dec ers hynny, gyntaf â haearn gyr ac yna â dur, ond mae rhannau o’r pren oddi tano yn dal yn wreiddiol.[[cite:t3c-coflein-loughorviaduct]]",
    "## Gwaith Yspytty",
    "Gwaith tunplat Yspytty, a elwid yn ddiweddarach yn Dewi Sant, oedd y cyntaf yn ardal Llanelli i weithio heb ei efail a’i ffwrnais bwdlo ei hun, ac erbyn 1880 roedd ganddo ei waith nwy ei hun i’w oleuo. Pan gynigiwyd ef ar werth yn 1893 roedd gan dŷ’r rheolwr ddeuddeg ystafell a gardd furiog, gydag eglwys o haearn rhychiog yn sefyll ynddi, ac ailagorodd y gwaith yn 1894.[[cite:t3c-coflein-yspytty]]",
    "## Amazing Grace",
    "Mae stori Evan Roberts yn fyw ar y llwyfan. Mae sioe gerdd Mal Pope, Amazing Grace, wedi’i lleoli yng Nghasllwchwr, yn dilyn ei alwad a’i daith o wrthodiad i ogoniant, wrth i’w neges gyrraedd dros hanner miliwn o bobl ledled y byd, a pherfformiodd myfyrwyr Academi Llais a Chelfyddydau Dramatig Cymru hi yn Theatr y Sherman yng Nghaerdydd ym mis Mehefin 2025.[[cite:t3c-uwtsd-amazinggrace]]",
])

# ---------------------------------------------------------------- Caerphilly
CITES["t3c-cadw-van"] = dict(short=CADW_LB, t="Gatehouse at Van House, Caerphilly", by=CADW_LB,
    note=("Van House was built in the early 16th century and substantially rebuilt after 1583 by Thomas Lewis, who added the gatehouse and courtyard; his initials are carved on the gatehouse fireplace, which dates it before his death in 1594; in 1616 Sir Edward Lewis moved his seat to St Fagans Castle.",
          "Codwyd y Fan yn gynnar yn yr 16eg ganrif a’i hailadeiladu’n helaeth wedi 1583 gan Thomas Lewis, a ychwanegodd y porthdy a’r cwrt; mae ei lythrennau ar le tân y porthdy, sy’n ei ddyddio cyn ei farw yn 1594; yn 1616 symudodd Syr Edward Lewis ei brif gartref i Gastell Sain Ffagan."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=21063", lang="en")
CITES["t3c-coflein-van"] = dict(short=COFLEIN, t="Van Mansion, Caerphilly", by=COFLEIN,
    note=("Van Mansion was built by Edward Lewis and is surrounded by a walled park of 850 acres; it is said to have been built with stone from the ruins of Caerphilly Castle; it was lived in until the 1960s, then fell into ruin until it was restored in the 1990s.",
          "Codwyd Plas y Fan gan Edward Lewis ac mae parc muriog o 850 erw o’i amgylch; dywedir iddo gael ei godi â cherrig o adfeilion Castell Caerffili; bu pobl yn byw ynddo hyd y 1960au, yna aeth yn adfail nes ei adfer yn y 1990au."),
    url="https://coflein.gov.uk/en/site/18638/", lang="en")
CITES["t3c-bbc-cooper"] = dict(short=("BBC News", "BBC News"), t="Tommy Cooper statue is unveiled", by=("BBC News, 23 February 2008", "BBC News, 23 Chwefror 2008"),
    note=("Tommy Cooper was born in 1921 in Llwyn Onn Street, Caerphilly, and left with his family as a small boy for Exeter; the 9ft bronze statue by James Done, on a 4ft plinth opposite the castle and showing him in his fez, was unveiled by Sir Anthony Hopkins, patron of the Tommy Cooper Society, with Cooper’s first cousin Bet; his daughter Vicky wrote that he looked on himself as a Welshman “from the top of his black curly hair to the bottom of his size 13 boots”.",
          "Ganed Tommy Cooper yn 1921 yn Stryd Llwyn Onn, Caerffili, a gadawodd gyda’i deulu yn fachgen bach am Gaerwysg; dadorchuddiwyd y cerflun efydd 9 troedfedd gan James Done, ar blinth 4 troedfedd gyferbyn â’r castell ac yn ei ddangos yn ei ffes, gan Syr Anthony Hopkins, noddwr Cymdeithas Tommy Cooper, gyda Bet, cyfnither gyntaf Cooper; ysgrifennodd ei ferch Vicky ei fod yn ei ystyried ei hun yn Gymro “o gorun ei wallt du cyrliog i waelod ei esgidiau maint 13”."),
    url="https://news.bbc.co.uk/2/hi/uk_news/wales/7260219.stm", lang="en")
CITES["t3c-cadw-caerphilly-reopen"] = dict(short=("Cadw", "Cadw"), t="Caerphilly Castle", by=("Cadw", "Cadw"),
    note=("After the death of Llywelyn the frontline fortress was turned into a palatial home with a hunting park and a northern lake, and Hugh Despenser remodelled the great hall in ornate style; after two years of conservation and refurbishment the castle has reopened, bringing back to life the Great Hall and inner ward, with new digital exhibits.",
          "Wedi marw Llywelyn trowyd y gaer ar y rheng flaen yn gartref moethus gyda pharc hela a llyn gogleddol, ac ailwampiodd Hugh Despenser y neuadd fawr mewn arddull addurnedig; wedi dwy flynedd o waith cadwraeth ac adnewyddu mae’r castell wedi ailagor, gan ddod â’r Neuadd Fawr a’r ward fewnol yn fyw eto, gydag arddangosfeydd digidol newydd."),
    url="https://cadw.gov.wales/visit/places-to-visit/caerphilly-castle", lang="en")

ADD["town-caerphilly"] = dict(en=[
    "## From fortress to palace",
    "Once Llywelyn was dead, the castle built against him was turned into a palatial home, with a hunting park and a northern lake, and Hugh Despenser remodelled its great hall in an ornate style. After two years of careful conservation, the castle has reopened with its Great Hall and inner ward brought back to life, and new digital displays tell its story.[[cite:t3c-cadw-caerphilly-reopen]]",
    "## The Van",
    "Just outside the town stands the Van, the house of the Lewis family. Edward Lewis built it and enclosed its walled park of 850 acres, and it is said that stone from the ruined castle went into its walls. After 1583 his son Thomas rebuilt it with a gatehouse and a courtyard, and Thomas’s initials are still carved on the gatehouse fireplace. In 1616 Sir Edward Lewis moved the family seat to St Fagans Castle. The Van was lived in until the 1960s, fell into ruin, and was restored in the 1990s.[[cite:t3c-coflein-van,t3c-cadw-van]]",
    "## Tommy Cooper",
    "The comedian Tommy Cooper was born in Llwyn Onn Street, Caerphilly, in 1921, though his family took him to Exeter while he was still a small boy. In February 2008 Sir Anthony Hopkins unveiled a bronze statue of him, nine feet tall and wearing his famous fez, opposite the castle. His daughter Vicky wrote that her father looked on himself as a Welshman “from the top of his black curly hair to the bottom of his size 13 boots”.[[cite:t3c-bbc-cooper]]",
], cy=[
    "## O gaer i blas",
    "Wedi marw Llywelyn, trowyd y castell a godwyd yn ei erbyn yn gartref moethus, gyda pharc hela a llyn gogleddol, ac ailwampiodd Hugh Despenser ei neuadd fawr mewn arddull addurnedig. Wedi dwy flynedd o waith cadwraeth gofalus, mae’r castell wedi ailagor gyda’i Neuadd Fawr a’i ward fewnol yn fyw eto, ac arddangosfeydd digidol newydd yn adrodd ei hanes.[[cite:t3c-cadw-caerphilly-reopen]]",
    "## Y Fan",
    "Ychydig y tu allan i’r dref saif y Fan, cartref teulu Lewis. Edward Lewis a’i cododd ac a amgaeodd ei barc muriog o 850 erw, a dywedir i gerrig o’r castell adfeiliedig fynd i’w waliau. Wedi 1583 ailadeiladodd ei fab Thomas ef gyda phorthdy a chwrt, ac mae llythrennau Thomas wedi’u cerfio o hyd ar le tân y porthdy. Yn 1616 symudodd Syr Edward Lewis gartref y teulu i Gastell Sain Ffagan. Bu pobl yn byw yn y Fan hyd y 1960au, aeth yn adfail, ac fe’i hadferwyd yn y 1990au.[[cite:t3c-coflein-van,t3c-cadw-van]]",
    "## Tommy Cooper",
    "Ganed y digrifwr Tommy Cooper yn Stryd Llwyn Onn, Caerffili, yn 1921, er i’w deulu fynd ag ef i Gaerwysg pan oedd yn dal yn fachgen bach. Ym mis Chwefror 2008 dadorchuddiodd Syr Anthony Hopkins gerflun efydd ohono, naw troedfedd o daldra ac yn gwisgo’i ffes enwog, gyferbyn â’r castell. Ysgrifennodd ei ferch Vicky fod ei thad yn ei ystyried ei hun yn Gymro “o gorun ei wallt du cyrliog i waelod ei esgidiau maint 13”.[[cite:t3c-bbc-cooper]]",
])

# ---------------------------------------------------------------- Rhossili
CITES["t3c-morgan-rhossili"] = dict(short=MORGAN, t="Handbook of the Origin of Place-Names in Wales and Monmouthshire", by=MORGAN,
    note=("Rhossili means a moorland near the sea: rhos, moor, and heli, brine.",
          "Ystyr Rhosili yw rhostir ger y môr: rhos, a heli."),
    url=MORGAN_URL, lang="en")
CITES["t3c-nt-rhosili"] = dict(short=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), t="History of Rhosili and South Gower Coast",
    by=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"),
    note=("Worm’s Head was once grazed by sheep, whose meat was said to be tender from the salty grass; an Iron Age fort stands by the cliff edge, and a blowhole can often be seen from the village in stormy weather; surveys of the Vile have found prehistoric flint flakes, medieval lead mends for pots and a silver love token; the Helvetia, a Norwegian ship from Horten carrying timber to Swansea, was driven into Rhosili Bay by storms in 1887; the captain and crew survived, the cargo was spread across the sands, and her remains can still be seen at low tide.",
          "Bu defaid yn pori Pen Pyrod ar un adeg, a dywedid bod eu cig yn dyner o’r glaswellt hallt; saif caer o Oes yr Haearn ar ymyl y clogwyn, a gellir gweld twll chwythu o’r pentref yn aml mewn tywydd stormus; mae arolygon o’r Vile wedi canfod fflawiau callestr cynhanesyddol, clytiau plwm canoloesol i botiau a thocyn serch arian; gyrrwyd yr Helvetia, llong o Horten yn Norwy yn cludo coed i Abertawe, i Fae Rhosili gan stormydd yn 1887; goroesodd y capten a’r criw, gwasgarwyd y llwyth ar draws y tywod, a gellir gweld ei gweddillion o hyd ar drai."),
    url="https://www.nationaltrust.org.uk/visit/wales/rhosili-and-south-gower-coast/history-of-rhosili-and-south-gower-coast", lang="en")
CITES["t3c-heneb-rhossilidown"] = dict(short=("Heneb, Historic Landscape Characterisation", "Heneb, Nodweddu’r Dirwedd Hanesyddol"), t="Gower: Rhossili Down",
    by=("Heneb: the Trust for Welsh Archaeology", "Heneb: Ymddiriedolaeth Archaeoleg Cymru"),
    note=("The Bronze Age cairns belong to a wider ritual landscape with Llanmadoc Hill and other high ground on Gower, which may have been held as ‘sacred mountains’; a hut circle on the eastern flank shows Iron Age occupation; in the Middle Ages the open common gave the villagers grazing alongside the arable sharelands below, well preserved on the Vile; in the Second World War a Chain Home Low radar station stood on the western slope overlooking Rhossili Bay.",
          "Mae carneddau’r Oes Efydd yn rhan o dirwedd ddefodol ehangach gyda Bryn Llanmadog a thir uchel arall ar Benrhyn Gŵyr, a allai fod wedi’u hystyried yn ‘fynyddoedd cysegredig’; mae cylch cwt ar yr ochr ddwyreiniol yn dangos pobl yn byw yno yn Oes yr Haearn; yn yr Oesoedd Canol rhoddai’r tir comin agored borfa i’r pentrefwyr ochr yn ochr â’r lleiniau âr islaw, sydd wedi’u cadw’n dda ar y Vile; yn yr Ail Ryfel Byd safai gorsaf radar Chain Home Low ar y llethr gorllewinol uwchben Bae Rhosili."),
    url="https://heneb.org.uk/hcla/gower/rhossili-down/", lang="en")

ADD["town-rhossili"] = dict(en=[
    "## Moorland by the brine",
    "The name Rhossili joins rhos, moorland, and heli, brine: the moor beside the sea. In the Middle Ages the villagers grazed their animals on the open common of the Down, while they farmed the strips of the Vile below. The cairns along its ridge belong with those on Llanmadoc Hill and other high ground of Gower, and these heights may once have been held as sacred mountains.[[cite:t3c-morgan-rhossili,t3c-heneb-rhossilidown]]",
    "## Sheep on the Worm",
    "Sheep were once grazed on Worm’s Head, and their meat was said to be tender from the salty grass. An Iron Age fort stands by the cliff edge, and in stormy weather the blowhole at the end of the Head can often be seen from the village. On the Vile, walkers and surveyors have found flint flakes from prehistory, medieval lead mends for pots and a silver love token.[[cite:t3c-nt-rhosili]]",
    "## The Helvetia",
    "In 1887 storms drove the Helvetia, a Norwegian ship from Horten carrying timber to Swansea, on to Rhossili beach. Her captain and crew survived, but her cargo was strewn across the sands, and her ribs can still be seen at low tide.[[cite:t3c-nt-rhosili]]",
    "## A radar on the Down",
    "In the Second World War a Chain Home Low radar station was built on the western slope of the Down, one of a line of stations along the coast watching over the sea.[[cite:t3c-heneb-rhossilidown]]",
], cy=[
    "## Rhos wrth yr heli",
    "Mae’r enw Rhosili yn uno rhos a heli: y rhostir wrth y môr. Yn yr Oesoedd Canol porai’r pentrefwyr eu hanifeiliaid ar dir comin agored y Mynydd, tra ffermient leiniau’r Vile islaw. Mae’r carneddau ar hyd ei grib yn perthyn i’r rhai ar Fryn Llanmadog a thir uchel arall ar Benrhyn Gŵyr, ac efallai i’r uchelfannau hyn gael eu hystyried unwaith yn fynyddoedd cysegredig.[[cite:t3c-morgan-rhossili,t3c-heneb-rhossilidown]]",
    "## Defaid ar Ben Pyrod",
    "Bu defaid yn pori ar Ben Pyrod ar un adeg, a dywedid bod eu cig yn dyner o’r glaswellt hallt. Saif caer o Oes yr Haearn ar ymyl y clogwyn, ac mewn tywydd stormus gellir gweld y twll chwythu ym mhen draw’r Pen o’r pentref yn aml. Ar y Vile, mae cerddwyr ac arolygwyr wedi canfod fflawiau callestr o’r cyfnod cynhanesyddol, clytiau plwm canoloesol i botiau a thocyn serch arian.[[cite:t3c-nt-rhosili]]",
    "## Yr Helvetia",
    "Yn 1887 gyrrodd stormydd yr Helvetia, llong o Horten yn Norwy yn cludo coed i Abertawe, i draeth Rhosili. Goroesodd ei chapten a’i chriw, ond gwasgarwyd ei llwyth ar draws y tywod, a gellir gweld ei hasennau o hyd ar drai.[[cite:t3c-nt-rhosili]]",
    "## Radar ar y Mynydd",
    "Yn yr Ail Ryfel Byd codwyd gorsaf radar Chain Home Low ar lethr gorllewinol y Mynydd, un o res o orsafoedd ar hyd yr arfordir yn gwylio dros y môr.[[cite:t3c-heneb-rhossilidown]]",
])

# ---------------------------------------------------------------- Morriston
CITES["t3c-morgan-morriston"] = dict(short=MORGAN, t="Handbook of the Origin of Place-Names in Wales and Monmouthshire", by=MORGAN,
    note=("Morriston is so called in honour of Sir John Morris of Clasemont, who built a large copper works here in 1768 and so did most for the growth of the place.",
          "Gelwir Treforys felly er anrhydedd i Syr John Morris o Clasemont, a gododd waith copr mawr yma yn 1768 ac felly a wnaeth fwyaf dros dwf y lle."),
    url=MORGAN_URL2, lang="en")
CITES["t3c-dwb-morris"] = dict(short=DWB, t="MORRIS family, of Clasemont and Morriston", by=DWB,
    note=("Robert Morris lived at Clasemont, between Llangyfelach and the Tawe; he or his son built a ‘castellated mansion of collegiate appearance’ near the Clase to house forty families of their workpeople, with a shoemaker and a tailor to serve them.",
          "Roedd Robert Morris yn byw yn Clasemont, rhwng Llangyfelach a’r Tawe; ef neu ei fab a gododd ‘blasty castellog o olwg golegol’ ger y Clase i gartrefu deugain o deuluoedd eu gweithwyr, gyda chrydd a theiliwr i’w gwasanaethu."),
    url="https://biography.wales/article/s-MORR-ROB-1768", lang="en")
CITES["t3c-coflein-morriscastle"] = dict(short=COFLEIN, t="Morris Castle", by=COFLEIN,
    note=("Morris Castle is built of local sandstone, embellished with string courses of copper slag and some brickwork; each of its four corner towers had a basement and two storeys.",
          "Codwyd Castell Morris o dywodfaen lleol, wedi’i addurno â chyrsiau llinyn o slag copr a pheth gwaith brics; roedd gan bob un o’i bedwar tŵr cornel islawr a dau lawr."),
    url="https://coflein.gov.uk/en/site/19363", lang="en")
CITES["t3c-cadw-tabernacle"] = dict(short=CADW_LB, t="Tabernacle Chapel, Morriston", by=CADW_LB,
    note=("The front has a temple portico with four pairs of giant Corinthian columns; inside are a shallow elliptical ribbed ceiling, a gallery on iron columns that sweeps down behind the pulpit, an organ in a Gothic case with further banks of pipes in the corners, and pitch pine benches set in curves around the pulpit; the interior and fittings are virtually unaltered.",
          "Mae gan y ffrynt bortico teml gyda phedwar pâr o golofnau Corinthaidd anferth; y tu mewn mae nenfwd eliptig bas ag asennau, oriel ar golofnau haearn sy’n ysgubo i lawr y tu ôl i’r pulpud, organ mewn cas Gothig gyda rhagor o bibau yn y corneli, a meinciau pîn pyg wedi’u gosod yn grwm o amgylch y pulpud; prin y newidiwyd dim ar y tu mewn a’r dodrefn."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11744", lang="en")
CITES["t3c-tabernacl-history"] = dict(short=("Tabernacle Chapel, Morriston", "Capel y Tabernacl, Treforys"), t="History", by=("Tabernacle Chapel, Morriston", "Capel y Tabernacl, Treforys"),
    note=("Tabernacle has been at the heart of Morriston for generations, known for its heritage and music; while building work continues to deal with dry rot, the chapel is open only for limited events.",
          "Bu’r Tabernacl yng nghanol Treforys ers cenedlaethau, yn adnabyddus am ei etifeddiaeth a’i gerddoriaeth; tra pery gwaith adeiladu i fynd i’r afael â phydredd sych, dim ond ar gyfer digwyddiadau cyfyngedig y mae’r capel ar agor."),
    url="https://www.morristontabernacl.org/history.php", lang="en")
CITES["t3c-jp-myfanwy"] = dict(short=("Joseph Parry: Pencerdd America", "Joseph Parry: Pencerdd America"), t="Books, articles and talks", by=("josephparry.org", "josephparry.org"),
    note=("It was perhaps the Morriston Orpheus Choir under the baton of Ivor E. Sims that brought Myfanwy to the pinnacle of its popularity in the twentieth century.",
          "Côr Orffews Treforys dan arweiniad Ivor E. Sims, efallai, a ddaeth â Myfanwy i binacl ei phoblogrwydd yn yr ugeinfed ganrif."),
    url="https://josephparry.org/booksarticlestalks.htm", lang="en")

ADD["town-morriston"] = dict(en=[
    "## Clasemont",
    "Sir John Morris built a large copper works here in 1768, and so did more than anyone for the growth of the place that bears his name. His father, Robert Morris, lived at Clasemont, between Llangyfelach and the Tawe, and one of the two built a ‘castellated mansion of collegiate appearance’ near the Clase for forty families of their workpeople, with a shoemaker and a tailor to serve them.[[cite:t3c-morgan-morriston,t3c-dwb-morris]]",
    "## Copper in the walls",
    "Morris Castle was built of the local sandstone and trimmed with bands of copper slag from the works, and each of its four corner towers had a basement and two storeys.[[cite:t3c-coflein-morriscastle]]",
    "## Inside the Tabernacle",
    "Four pairs of giant Corinthian columns stand across the front of the Tabernacle. Inside, a shallow ribbed ceiling arches over a gallery on iron columns that sweeps down behind the pulpit, the organ stands in a Gothic case with more pipes in the corners, and the pitch pine pews curve around the pulpit, almost unchanged since they were made. Work to cure dry rot continues, and for now the chapel opens only for special events.[[cite:t3c-cadw-tabernacle,t3c-tabernacl-history]]",
    "## The Orpheus",
    "Morriston’s voices carried far. The Morriston Orpheus Choir under Ivor E. Sims did perhaps more than anyone to make Joseph Parry’s Myfanwy loved across the twentieth century.[[cite:t3c-jp-myfanwy]]",
], cy=[
    "## Clasemont",
    "Cododd Syr John Morris waith copr mawr yma yn 1768, ac felly gwnaeth fwy na neb dros dwf y lle sy’n dwyn ei enw. Roedd ei dad, Robert Morris, yn byw yn Clasemont, rhwng Llangyfelach a’r Tawe, a chododd un o’r ddau ‘blasty castellog o olwg golegol’ ger y Clase i ddeugain o deuluoedd eu gweithwyr, gyda chrydd a theiliwr i’w gwasanaethu.[[cite:t3c-morgan-morriston,t3c-dwb-morris]]",
    "## Copr yn y muriau",
    "Codwyd Castell Morris o’r tywodfaen lleol a’i addurno â bandiau o slag copr o’r gwaith, ac roedd gan bob un o’i bedwar tŵr cornel islawr a dau lawr.[[cite:t3c-coflein-morriscastle]]",
    "## Y tu mewn i’r Tabernacl",
    "Saif pedwar pâr o golofnau Corinthaidd anferth ar draws ffrynt y Tabernacl. Y tu mewn, mae nenfwd bas ag asennau yn bwa dros oriel ar golofnau haearn sy’n ysgubo i lawr y tu ôl i’r pulpud, saif yr organ mewn cas Gothig gyda rhagor o bibau yn y corneli, ac mae’r seddau pîn pyg yn crymu o amgylch y pulpud, bron heb newid ers eu gwneud. Mae’r gwaith i drin pydredd sych yn parhau, ac am y tro dim ond ar gyfer achlysuron arbennig y mae’r capel yn agor.[[cite:t3c-cadw-tabernacle,t3c-tabernacl-history]]",
    "## Yr Orffews",
    "Cariodd lleisiau Treforys ymhell. Gwnaeth Côr Orffews Treforys dan Ivor E. Sims fwy na neb, efallai, i wneud Myfanwy Joseph Parry yn annwyl drwy’r ugeinfed ganrif.[[cite:t3c-jp-myfanwy]]",
])

# ---------------------------------------------------------------- Tredegar
CITES["t3c-cadw-tredegarclock"] = dict(short=CADW_LB, t="Town Clock, The Circle, Tredegar", by=CADW_LB,
    note=("The cast-iron clock was cast by Charles Jordan of Newport, and the clock itself made by J. Joyce of Whitchurch, Shropshire; it cost £1,000, of which R. P. Davies gave £400, a bazaar set up by his wife raised £500 and the rest came by public subscription; it was finished in June 1859, two years after Mrs Davies died; the iron steps facing the four streets were removed in 1933; the clock stands on a giant Tuscan column 70 feet high, with a figure of the Duke of Wellington on its west side.",
          "Bwriwyd y cloc haearn gan Charles Jordan o Gasnewydd, a gwnaed y cloc ei hun gan J. Joyce o Whitchurch, swydd Amwythig; costiodd £1,000, a rhoddodd R. P. Davies £400, cododd basâr a drefnwyd gan ei wraig £500 a daeth y gweddill drwy danysgrifiad cyhoeddus; fe’i gorffennwyd ym mis Mehefin 1859, ddwy flynedd wedi marw Mrs Davies; tynnwyd y grisiau haearn a wynebai’r pedair stryd yn 1933; saif y cloc ar golofn Dysganaidd anferth 70 troedfedd o uchder, gyda ffigwr Dug Wellington ar ei ochr orllewinol."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1861", lang="en")
CITES["t3c-cadw-bedwellty"] = dict(short=CADW_LB, t="Bedwellty House, Tredegar", by=CADW_LB,
    note=("Plas Bedwellty, a small house of the Morgans of Tredegar Park, was bought in 1800 by Samuel Homfray and rebuilt in 1825; in 1901 the Morgans gave the house and grounds to the people of Tredegar for public recreation, and it became offices for the Urban District Council; a red granite plaque of 1918 remembers Alderman Henry Bowen, who was instrumental in obtaining the house and park for public use.",
          "Prynwyd Plas Bedwellty, tŷ bychan i Forganiaid Parc Tredegar, gan Samuel Homfray yn 1800 a’i ailgodi yn 1825; yn 1901 rhoddodd y Morganiaid y tŷ a’r tiroedd i bobl Tredegar ar gyfer hamdden gyhoeddus, a daeth yn swyddfeydd i’r Cyngor Dosbarth Trefol; mae llechen o wenithfaen coch o 1918 yn cofio’r Henadur Henry Bowen, a fu’n allweddol wrth sicrhau’r tŷ a’r parc i’r cyhoedd."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1862", lang="en")
CITES["t3c-bg-homfray"] = dict(short=("Blaenau Gwent County Borough Council", "Cyngor Bwrdeistref Sirol Blaenau Gwent"), t="In the Footsteps of the Iron-makers: the Homfray trail",
    by=("Blaenau Gwent County Borough Council", "Cyngor Bwrdeistref Sirol Blaenau Gwent"),
    note=("Sirhowy Ironworks was established in 1778; the Dukestown Road follows a leat that fed the waterwheel of the 1797 blast furnace, from a weir built in 1796; the village of Scwrfa takes its name, ‘the scouring’, from early water-powered opencast mining; Pont y Widw is ‘the Widow’s Bridge’; the Central Surgery was built in 1911 by the Tredegar Medical Aid Society, with consulting and treatment rooms, a pharmacy and a waiting room.",
          "Sefydlwyd Gwaith Haearn Sirhywi yn 1778; mae Heol Dukestown yn dilyn ffrwd a fwydai olwyn ddŵr ffwrnais chwyth 1797, o gored a godwyd yn 1796; daw enw pentref Scwrfa o’r gloddio brig cynnar a yrrwyd gan ddŵr; Pont y Widw yw pont y weddw; codwyd y Feddygfa Ganolog yn 1911 gan Gymdeithas Cymorth Meddygol Tredegar, gydag ystafelloedd ymgynghori a thriniaeth, fferyllfa ac ystafell aros."),
    url="https://blaenau-gwent.gov.uk/media/n4wjgbmd/homfrey.pdf", lang="en")

ADD["town-tredegar"] = dict(en=[
    "## Paying for the clock",
    "The clock cost £1,000. R. P. Davies, the ironworks manager, gave £400, a bazaar set up by his wife raised £500, and the townspeople gave the rest. Charles Jordan of Newport cast the iron, J. Joyce of Whitchurch made the clock, and it stands on a giant column 70 feet high, with a figure of the Duke of Wellington on its west side. Mrs Davies did not live to see it: it was finished two years after her death.[[cite:t3c-cadw-tredegarclock]]",
    "## A house for the people",
    "Samuel Homfray bought Bedwellty House, then a small house of the Morgans of Tredegar Park, in 1800, and rebuilt it in 1825. In 1901 the Morgans gave the house and its grounds to the people of Tredegar, and a red granite plaque of 1918 remembers Alderman Henry Bowen, who did much to win the house and park for the town.[[cite:t3c-cadw-bedwellty]]",
    "## Sirhowy and Scwrfa",
    "Iron was made at Sirhowy from 1778, and a weir built in 1796 sent water along a leat to drive the wheel of the blast furnace of 1797; the Dukestown Road still follows its course. The village of Scwrfa takes its name, ‘the scouring’, from the early mining done here with rushing water, and nearby is Pont y Widw, the Widow’s Bridge.[[cite:t3c-bg-homfray]]",
    "## The Central Surgery",
    "In 1911 the Medical Aid Society built its Central Surgery, with rooms for consulting and treatment, a pharmacy and a waiting room, the model Aneurin Bevan carried to the whole country.[[cite:t3c-bg-homfray]]",
], cy=[
    "## Talu am y cloc",
    "Costiodd y cloc £1,000. Rhoddodd R. P. Davies, rheolwr y gwaith haearn, £400, cododd basâr a drefnwyd gan ei wraig £500, a rhoddodd pobl y dref y gweddill. Bwriodd Charles Jordan o Gasnewydd yr haearn, gwnaeth J. Joyce o Whitchurch y cloc, ac mae’n sefyll ar golofn anferth 70 troedfedd o uchder, gyda ffigwr Dug Wellington ar ei ochr orllewinol. Ni chafodd Mrs Davies fyw i’w weld: fe’i gorffennwyd ddwy flynedd wedi ei marw.[[cite:t3c-cadw-tredegarclock]]",
    "## Tŷ i’r bobl",
    "Prynodd Samuel Homfray Dŷ Bedwellty, tŷ bychan i Forganiaid Parc Tredegar bryd hynny, yn 1800, a’i ailgodi yn 1825. Yn 1901 rhoddodd y Morganiaid y tŷ a’i diroedd i bobl Tredegar, ac mae llechen o wenithfaen coch o 1918 yn cofio’r Henadur Henry Bowen, a wnaeth lawer i ennill y tŷ a’r parc i’r dref.[[cite:t3c-cadw-bedwellty]]",
    "## Sirhywi a Scwrfa",
    "Gwnaed haearn yn Sirhywi o 1778, ac anfonai cored a godwyd yn 1796 ddŵr ar hyd ffrwd i yrru olwyn ffwrnais chwyth 1797; mae Heol Dukestown yn dal i ddilyn ei chwrs. Daw enw pentref Scwrfa o’r sgwrio, y cloddio cynnar a wnaed yma â dŵr yn rhuthro, a gerllaw mae Pont y Widw, pont y weddw.[[cite:t3c-bg-homfray]]",
    "## Y Feddygfa Ganolog",
    "Yn 1911 cododd y Gymdeithas Cymorth Meddygol ei Meddygfa Ganolog, gydag ystafelloedd ymgynghori a thriniaeth, fferyllfa ac ystafell aros, y patrwm a gariodd Aneurin Bevan i’r wlad gyfan.[[cite:t3c-bg-homfray]]",
])

# ---------------------------------------------------------------- Mumbles
CITES["t3c-pcw-mumblesrly"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Mumbles Railway", by=("People’s Collection Wales", "Casgliad y Werin Cymru"),
    note=("In 1807 Benjamin French paid £20 to the Tramroad Company to carry passengers for a year; there was no road between Mumbles and Swansea, and the fare was 2 shillings in 1813 and a shilling by 1823; a road was built in 1826 and the railway declined; steam trains came in August 1877; after the pier opened in 1898 up to 1,800 passengers were carried at a time; the railway closed on 5 January 1960.",
          "Yn 1807 talodd Benjamin French £20 i Gwmni’r Dramffordd i gludo teithwyr am flwyddyn; nid oedd ffordd rhwng y Mwmbwls ac Abertawe, a’r tocyn yn 2 swllt yn 1813 ac yn swllt erbyn 1823; codwyd ffordd yn 1826 ac edwinodd y rheilffordd; daeth trenau stêm ym mis Awst 1877; wedi agor y pier yn 1898 cludid hyd at 1,800 o deithwyr ar y tro; caeodd y rheilffordd ar 5 Ionawr 1960."),
    url="https://www.peoplescollection.wales/content/mumbles-railway", lang="en")
CITES["t3c-vsb-mumblestrain"] = dict(short=("Visit Swansea Bay", "Croeso Bae Abertawe"), t="Looking back at the Mumbles Train", by=("Visit Swansea Bay", "Croeso Bae Abertawe"),
    note=("The line was electrified in 1929, and bright red tramcars ran along the bay; in January 1960 the last tram left the Rutland Street depot for Mumbles in a mock funeral, with hundreds of people lining the route to say farewell.",
          "Trydaneiddiwyd y lein yn 1929, a rhedai tramiau coch llachar ar hyd y bae; ym mis Ionawr 1960 gadawodd y tram olaf ddepo Stryd Rutland am y Mwmbwls mewn angladd smalio, a channoedd o bobl ar hyd y ffordd yn ffarwelio."),
    url="https://www.visitswanseabay.com/blog/post/looking-back-at-the-mumbles-train/", lang="en")
CITES["t3c-coflein-mumblespier"] = dict(short=COFLEIN, t="Mumbles Pier", by=COFLEIN,
    note=("Designed by W. Sutcliffe Marsh and built by Mayoh and Haley from 1892 at a cost of £10,000, the pier opened on 10 May 1898; it was 254 metres long, of cast-iron piles and a steel lattice with a pitch pine deck, and paddle steamers left it for resorts in Devon and Somerset; in the Second World War it was cut in half to hinder any enemy landing.",
          "Cynlluniwyd y pier gan W. Sutcliffe Marsh a’i adeiladu gan Mayoh and Haley o 1892 am £10,000, ac agorodd ar 10 Mai 1898; roedd yn 254 metr o hyd, o bileri haearn bwrw a dellt dur gyda dec pîn pyg, a gadawai stemars olwyn ohono am drefi glan môr Dyfnaint a Gwlad yr Haf; yn yr Ail Ryfel Byd torrwyd ef yn ei hanner i rwystro unrhyw laniad gan y gelyn."),
    url="https://coflein.gov.uk/en/site/34268", lang="en")
CITES["t3c-rnli-1875"] = dict(short=("The Life-Boat, journal of the RNLI", "The Life-Boat, cylchgrawn yr RNLI"), t="The Life-Boat Stations of the United Kingdom: Swansea",
    by=("The Life-Boat, 1875, RNLI archive", "The Life-Boat, 1875, archif yr RNLI"),
    note=("The Swansea life-boat house stood at the foot of the cliffs under Mumbles Head; the village was home to about 400 of the finest fishermen in South Wales; the fort on the island had guns commanding the anchorage of Mumbles Road; the station passed to the RNLI in 1866, and its boat the Wolverhampton had been launched 18 times and saved 57 lives.",
          "Safai cwt bad achub Abertawe wrth droed y clogwyni dan Ben y Mwmbwls; roedd y pentref yn gartref i tua 400 o bysgotwyr gorau De Cymru; roedd gan y gaer ar yr ynys ynnau a reolai angorfa Mumbles Road; trosglwyddwyd yr orsaf i’r RNLI yn 1866, ac roedd ei chwch, y Wolverhampton, wedi’i lansio 18 gwaith ac wedi achub 57 o fywydau."),
    url="https://lifeboatmagazinearchive.rnli.org/volume/09/95/the-life-boat-stations-of-the-united-kingdom", lang="en")

ADD["town-mumbles"] = dict(en=[
    "## Riding the Mumbles train",
    "In 1807 Benjamin French paid £20 for the right to carry passengers on the line for a year. There was no road between Mumbles and Swansea, and the fare of two shillings in 1813 had fallen to one by 1823; but when a road was built in 1826 the horse buses took the trade. Steam came in August 1877, and in 1929 the line was electrified, with bright red tramcars running along the bay. At its height it carried up to 1,800 people at a time, and when the last tram left Rutland Street for Mumbles in January 1960, hundreds lined the route to say goodbye.[[cite:t3c-pcw-mumblesrly,t3c-vsb-mumblestrain]]",
    "## The pier",
    "W. Sutcliffe Marsh designed the pier, and it opened on 10 May 1898, 254 metres long, built at a cost of £10,000. Paddle steamers left it for the resorts of Devon and Somerset, and in the Second World War it was cut in half to stop any enemy from landing there.[[cite:t3c-coflein-mumblespier]]",
    "## The lifeboat men",
    "In 1875 the village was home to some 400 fishermen, said to be the finest in South Wales, and the lifeboat house stood at the foot of the cliffs under Mumbles Head. By then the lifeboat Wolverhampton had been launched 18 times and had saved 57 lives.[[cite:t3c-rnli-1875]]",
], cy=[
    "## Ar drên y Mwmbwls",
    "Yn 1807 talodd Benjamin French £20 am yr hawl i gludo teithwyr ar y lein am flwyddyn. Nid oedd ffordd rhwng y Mwmbwls ac Abertawe, ac roedd y tocyn o ddau swllt yn 1813 wedi gostwng i un erbyn 1823; ond pan godwyd ffordd yn 1826 aeth y bysiau ceffyl â’r fasnach. Daeth stêm ym mis Awst 1877, ac yn 1929 trydaneiddiwyd y lein, a thramiau coch llachar yn rhedeg ar hyd y bae. Yn ei hanterth cludai hyd at 1,800 o bobl ar y tro, a phan adawodd y tram olaf Stryd Rutland am y Mwmbwls ym mis Ionawr 1960, safai cannoedd ar hyd y ffordd i ffarwelio.[[cite:t3c-pcw-mumblesrly,t3c-vsb-mumblestrain]]",
    "## Y pier",
    "W. Sutcliffe Marsh a gynlluniodd y pier, ac agorodd ar 10 Mai 1898, yn 254 metr o hyd, wedi’i godi am £10,000. Gadawai stemars olwyn ohono am drefi glan môr Dyfnaint a Gwlad yr Haf, ac yn yr Ail Ryfel Byd torrwyd ef yn ei hanner i rwystro unrhyw elyn rhag glanio yno.[[cite:t3c-coflein-mumblespier]]",
    "## Dynion y bad achub",
    "Yn 1875 roedd y pentref yn gartref i ryw 400 o bysgotwyr, y gorau yn Ne Cymru meddid, a safai cwt y bad achub wrth droed y clogwyni dan Ben y Mwmbwls. Erbyn hynny roedd y bad achub Wolverhampton wedi’i lansio 18 gwaith ac wedi achub 57 o fywydau.[[cite:t3c-rnli-1875]]",
])

# ---------------------------------------------------------------- Monmouth
CITES["t3c-cadw-monnowbridge"] = dict(short=CADW_LB, t="Monnow Bridge and Gateway", by=CADW_LB,
    note=("The only surviving bridge gateway of its type in Britain; the tower has served as toll-house, guard room, gaol and house of correction, and was last occupied by troops during the Chartist troubles of 1839; in 1705 it was made a two-storey dwelling; in 1819 the bridge was widened; in 2004 it was closed to all traffic.",
          "Yr unig borth ar bont o’i fath sydd wedi goroesi ym Mhrydain; bu’r tŵr yn dollborth, yn ystafell warchod, yn garchar ac yn dŷ cywiro, a thrigai milwyr ynddo am y tro olaf adeg helyntion y Siartwyr yn 1839; yn 1705 fe’i gwnaed yn annedd deulawr; yn 1819 lledwyd y bont; yn 2004 caewyd hi i bob traffig."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2218", lang="en")
CITES["t3c-cadw-monshirehall"] = dict(short=CADW_LB, t="The Shire Hall, Monmouth", by=CADW_LB,
    note=("Built in 1724 on the site of a hall of 1571, probably to the design of Philip Fisher of Bristol, who lived in Monmouth and was only twenty-two; the statue of Henry V by Charles Peart was added in 1792; the court room was the scene of the trial of the Chartists who had marched on Newport in 1839 led by John Frost.",
          "Codwyd yn 1724 ar safle neuadd o 1571, i gynllun Philip Fisher o Fryste mae’n debyg, a oedd yn byw yn Nhrefynwy ac nad oedd ond dwy ar hugain oed; ychwanegwyd cerflun Harri V gan Charles Peart yn 1792; yn ystafell y llys y bu achos y Siartwyr a orymdeithiodd ar Gasnewydd yn 1839 dan arweiniad John Frost."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2228", lang="en")
CITES["t3c-ggat-monmouth"] = dict(short=GGAT, t="Lower Wye Valley HLCA011: Monmouth", by=GGAT,
    note=("St Mary’s Church stands on the site of the 8th-century church of St Cadoc; in 1673 Henry Somerset, later first Duke of Beaufort, built Great Castle House on the castle site; in 1875 it became the headquarters of the Royal Monmouthshire Royal Engineers (Militia), whose origins go back to 1539; Henry VI formally made Monmouth a borough in 1447; in 1616 William Jones endowed almshouses and a grammar school, bringing the influence of the Haberdashers’ Company.",
          "Saif Eglwys y Santes Fair ar safle eglwys Sant Cadog o’r 8fed ganrif; yn 1673 cododd Henry Somerset, Dug cyntaf Beaufort yn ddiweddarach, Dŷ Mawr y Castell ar safle’r castell; yn 1875 daeth yn bencadlys Peirianwyr Brenhinol Mynwy Brenhinol (Milisia), sy’n olrhain eu tarddiad i 1539; rhoddodd Harri VI statws bwrdeistref yn ffurfiol i Drefynwy yn 1447; yn 1616 gwaddolodd William Jones elusendai ac ysgol ramadeg, gan ddod â dylanwad Cwmni’r Haberdashers."),
    url="https://www.ggat.org.uk/cadw/historic_landscape/wye_valley/english/wyevalley_011.htm", lang="en")

ADD["town-monmouth"] = dict(en=[
    "## The gate on the Monnow",
    "The Monnow Bridge gate is the only one of its kind left in Britain. Over the centuries its tower has been a toll-house, a guard room, a gaol and a house of correction, and in 1705 it was made into a two-storey home. Soldiers last kept watch in it in 1839, the year of the Chartist rising. The bridge was widened in 1819, and since 2004 it has been closed to traffic.[[cite:t3c-cadw-monnowbridge]]",
    "## The Shire Hall",
    "The Shire Hall of 1724 stands on the site of an older hall of 1571, and it was probably designed by Philip Fisher, who lived in the town and was only twenty-two. Charles Peart carved the statue of Henry V on its front. In its court room John Frost and the Chartists who had marched on Newport in 1839 were tried.[[cite:t3c-cadw-monshirehall]]",
    "## Great Castle House",
    "In 1673 Henry Somerset, later the first Duke of Beaufort, built Great Castle House on the castle site. Since 1875 it has been the home of the Royal Monmouthshire Royal Engineers, a regiment whose roots go back to 1539, and it holds a museum of their history.[[cite:t3c-ggat-monmouth]]",
    "## Borough and school",
    "St Mary’s Church stands where the church of St Cadog stood in the 700s. Henry VI formally made Monmouth a borough in 1447, and in 1616 William Jones endowed almshouses and a grammar school, beginning the long link between the town and the Haberdashers’ Company.[[cite:t3c-ggat-monmouth]]",
], cy=[
    "## Y porth ar Fynwy",
    "Porth Pont Mynwy yw’r unig un o’i fath sydd ar ôl ym Mhrydain. Dros y canrifoedd bu ei dŵr yn dollborth, yn ystafell warchod, yn garchar ac yn dŷ cywiro, ac yn 1705 fe’i gwnaed yn gartref deulawr. Bu milwyr yn gwylio ynddo am y tro olaf yn 1839, blwyddyn gwrthryfel y Siartwyr. Lledwyd y bont yn 1819, ac ers 2004 mae ar gau i draffig.[[cite:t3c-cadw-monnowbridge]]",
    "## Neuadd y Sir",
    "Saif Neuadd y Sir, o 1724, ar safle neuadd hŷn o 1571, ac mae’n debyg mai Philip Fisher, a oedd yn byw yn y dref ac nad oedd ond dwy ar hugain oed, a’i cynlluniodd. Charles Peart a gerfiodd y cerflun o Harri V ar ei blaen. Yn ystafell ei llys y bu achos John Frost a’r Siartwyr a orymdeithiodd ar Gasnewydd yn 1839.[[cite:t3c-cadw-monshirehall]]",
    "## Tŷ Mawr y Castell",
    "Yn 1673 cododd Henry Somerset, Dug cyntaf Beaufort yn ddiweddarach, Dŷ Mawr y Castell ar safle’r castell. Er 1875 bu’n gartref i Beirianwyr Brenhinol Mynwy Brenhinol, catrawd sy’n olrhain ei gwreiddiau i 1539, ac mae ynddo amgueddfa o’u hanes.[[cite:t3c-ggat-monmouth]]",
    "## Bwrdeistref ac ysgol",
    "Saif Eglwys y Santes Fair lle safai eglwys Sant Cadog yn y 700au. Rhoddodd Harri VI statws bwrdeistref yn ffurfiol i Drefynwy yn 1447, ac yn 1616 gwaddolodd William Jones elusendai ac ysgol ramadeg, gan ddechrau’r cysylltiad hir rhwng y dref a Chwmni’r Haberdashers.[[cite:t3c-ggat-monmouth]]",
])

# ---------------------------------------------------------------- Aberfan
CITES["t3c-cadw-aberfan"] = dict(short=("Cadw, Register of Parks and Gardens", "Cadw, Cofrestr Parciau a Gerddi"), t="Aberfan Cemetery and Garden of Remembrance",
    by=("Cadw, Register of Parks and Gardens", "Cadw, Cofrestr Parciau a Gerddi"),
    note=("At 9.15am on 21 October 1966 one of five coal tips on the Mynydd Merthyr ridge slid down the hillside, destroying a farmhouse, 20 houses and Pantglas School on Moy Road; 144 people lost their lives, including 116 children, half the children of the school, five teachers, among them the headmistress, and 23 other adults; the landscaping of the tips and slide above Aberfan was a pioneering work of earth-moving, draining and landscaping on a huge scale, and now blends into the hillside.",
          "Am 9.15 y bore ar 21 Hydref 1966 llithrodd un o bum tomen lo ar grib Mynydd Merthyr i lawr y llethr, gan ddinistrio ffermdy, 20 o dai ac Ysgol Pantglas ar Heol Moy; collodd 144 o bobl eu bywydau, yn eu plith 116 o blant, hanner plant yr ysgol, pump o athrawon, gan gynnwys y brifathrawes, a 23 o oedolion eraill; roedd tirlunio’r tomenni a’r llithriad uwchben Aberfan yn waith arloesol o symud pridd, draenio a thirlunio ar raddfa enfawr, ac mae bellach yn ymdoddi i’r llethr."),
    url="https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?id=256", lang="en")
CITES["t3c-dailypost-aberfanqueen"] = dict(short=("Daily Post", "Daily Post"), t="Queen touches hearts with Aberfan promise", by=("Daily Post", "Daily Post"),
    note=("After the disaster the Queen promised a bereaved parent, Elaine Richards, whose daughter Cynthia died aged nine, that she would come back to open the school when it was rebuilt, and on her Diamond Jubilee tour she opened Ynysowen Community Primary School, her fourth visit since 21 October 1966; the school choir sang ‘Hand in Hand’; a teacher who survived, then 23, remembered marking the register when “there was a dreadful noise. I thought an aeroplane was coming down on top of the school”; Jeff Edwards, one of the last to be pulled from the wreckage and later leader of Merthyr Tydfil Council, spoke of a community regenerating itself and looking forward.",
          "Wedi’r trychineb addawodd y Frenhines i riant mewn galar, Elaine Richards, y bu farw ei merch Cynthia yn naw oed, y deuai’n ôl i agor yr ysgol pan fyddai wedi’i hailgodi, ac ar ei thaith Jiwbilî Ddiemwnt agorodd Ysgol Gynradd Gymunedol Ynysowen, ei phedwerydd ymweliad ers 21 Hydref 1966; canodd côr yr ysgol ‘Hand in Hand’; cofiai athrawes a oroesodd, 23 oed bryd hynny, ei bod yn galw’r gofrestr pan “ddaeth sŵn ofnadwy. Meddyliais fod awyren yn dod i lawr ar ben yr ysgol”; soniodd Jeff Edwards, un o’r olaf i’w dynnu o’r rwbel ac arweinydd Cyngor Merthyr Tudful yn ddiweddarach, am gymuned yn adfywio ac yn edrych ymlaen."),
    url="https://www.dailypost.co.uk/news/local-news/queen-touches-hearts-aberfan-promise-2660286", lang="en")
CITES["t3c-hansard-aberfan1997"] = dict(short=("Hansard", "Hansard"), t="Aberfan: written answer, 31 July 1997", by=("UK Parliament, Hansard", "Senedd y DU, Hansard"),
    note=("The Secretary of State for Wales said there should never have been any requirement for the disaster fund to contribute to the cost of clearing the tips, and announced a grant of £150,000 to repay the sum taken in 1968 and to add to the disaster fund and the memorial charity.",
          "Dywedodd Ysgrifennydd Gwladol Cymru na ddylai fod wedi bod unrhyw ofyniad i’r gronfa trychineb gyfrannu at gost clirio’r tomenni, a chyhoeddodd grant o £150,000 i ad-dalu’r swm a gymerwyd yn 1968 ac i ychwanegu at y gronfa a’r elusen goffa."),
    url="https://api.parliament.uk/historic-hansard/written-answers/1997/jul/31/aberfan", lang="en")

ADD["town-aberfan"] = dict(en=[
    "## Friday morning",
    "At a quarter past nine on the morning of Friday 21 October 1966, one of five coal tips on the ridge of Mynydd Merthyr slid down the hillside. It buried a farmhouse, twenty houses and Pantglas School on Moy Road. Among the 144 who died were 116 children, half the children of the school, and five of their teachers, with the headmistress among them. A young teacher who survived remembered marking the register when “there was a dreadful noise. I thought an aeroplane was coming down on top of the school”.[[cite:t3c-cadw-aberfan,t3c-dailypost-aberfanqueen]]",
    "## A promise kept",
    "After the disaster the Queen promised Elaine Richards, whose daughter Cynthia died at nine years old, that she would come back to open the school when it was rebuilt. She kept her word on her Diamond Jubilee tour, opening Ynysowen Community Primary School on her fourth visit to the village, and the children sang ‘Hand in Hand’. Jeff Edwards, one of the last to be pulled alive from the school and later leader of Merthyr Tydfil Council, spoke for many when he said the day was about a community renewing itself and looking forward.[[cite:t3c-dailypost-aberfanqueen]]",
    "## Putting right",
    "In 1968 money was taken from the disaster fund towards clearing the tips. On 31 July 1997 the Secretary of State for Wales said it should never have been asked for, and a grant of £150,000 repaid it to the fund and the memorial charity. The hillside where the tips stood was reshaped and drained in pioneering work, and today it blends back into the mountain.[[cite:t3c-hansard-aberfan1997,t3c-cadw-aberfan]]",
], cy=[
    "## Bore dydd Gwener",
    "Am chwarter wedi naw ar fore dydd Gwener 21 Hydref 1966, llithrodd un o bum tomen lo ar grib Mynydd Merthyr i lawr y llethr. Claddodd ffermdy, ugain o dai ac Ysgol Pantglas ar Heol Moy. Ymhlith y 144 a fu farw roedd 116 o blant, hanner plant yr ysgol, a phump o’u hathrawon, a’r brifathrawes yn eu plith. Cofiai athrawes ifanc a oroesodd ei bod yn galw’r gofrestr pan “ddaeth sŵn ofnadwy. Meddyliais fod awyren yn dod i lawr ar ben yr ysgol”.[[cite:t3c-cadw-aberfan,t3c-dailypost-aberfanqueen]]",
    "## Addewid a gadwyd",
    "Wedi’r trychineb addawodd y Frenhines i Elaine Richards, y bu farw ei merch Cynthia yn naw oed, y deuai’n ôl i agor yr ysgol pan fyddai wedi’i hailgodi. Cadwodd ei gair ar ei thaith Jiwbilî Ddiemwnt, gan agor Ysgol Gynradd Gymunedol Ynysowen ar ei phedwerydd ymweliad â’r pentref, a chanodd y plant ‘Hand in Hand’. Siaradodd Jeff Edwards, un o’r olaf i’w dynnu’n fyw o’r ysgol ac arweinydd Cyngor Merthyr Tudful yn ddiweddarach, dros lawer pan ddywedodd fod y dydd yn ymwneud â chymuned yn adnewyddu ei hun ac yn edrych ymlaen.[[cite:t3c-dailypost-aberfanqueen]]",
    "## Gwneud yn iawn",
    "Yn 1968 cymerwyd arian o’r gronfa trychineb tuag at glirio’r tomenni. Ar 31 Gorffennaf 1997 dywedodd Ysgrifennydd Gwladol Cymru na ddylid erioed fod wedi gofyn amdano, ac ad-dalwyd ef i’r gronfa a’r elusen goffa drwy grant o £150,000. Ail-luniwyd a draeniwyd y llethr lle safai’r tomenni mewn gwaith arloesol, a heddiw mae’n ymdoddi’n ôl i’r mynydd.[[cite:t3c-hansard-aberfan1997,t3c-cadw-aberfan]]",
])

# ---------------------------------------------------------------- Senghenydd
CITES["t3c-nmrs-senghenydd"] = dict(short=NMRS, t="Universal Colliery Explosion, Senghenydd, 1913", by=NMRS,
    note=("Rescuers found the shackler Ernest Moss alive behind some empty trams near the Lancaster Pit; by the early hours of Wednesday 18 men had been rescued alive; on 16 October the rescue worker William John, aged 31, was killed by a falling stone while handing timber forward; eleven bodies were left in the mine under falls, bringing the toll to 440.",
          "Cafodd yr achubwyr y siaclwr Ernest Moss yn fyw y tu ôl i dramiau gwag ger Pwll Lancaster; erbyn oriau mân bore Mercher roedd 18 o ddynion wedi’u hachub yn fyw; ar 16 Hydref lladdwyd yr achubwr William John, 31 oed, gan garreg a syrthiodd wrth iddo estyn coed ymlaen; gadawyd un ar ddeg o gyrff yn y pwll dan gwympiadau, gan ddod â’r cyfanswm i 440."),
    url="https://nmrs.org.uk/mines-map/accidents-disasters/glamorganshire/universal-colliery-explosion-senghenydd-1913/", lang="en")
CITES["t3c-wo-senghenydd"] = dict(short=("WalesOnline", "WalesOnline"), t="Senghenydd centenary: Dan O’Neill", by=("Dan O’Neill, WalesOnline", "Dan O’Neill, WalesOnline"),
    note=("William Hyatt lay dead with his son Brinley beside him, while his two other sons climbed to safety from the east side; Charles Baker and his 14-year-old son Charlie were found together, never to see Charlie’s little sister, born the Saturday before; a nurse tending the bodies found that one was her own son, aged 14, who had started work that day; Edith Lillian Humphries, 19 and married a year, lay in bed with her baby when she heard, and was buried beside her husband 81 years later, in 1994; the explosion left 205 widows, 542 children and 62 dependent parents; the chapels lost most of their deacons, and when the rugby team played again three years later it fielded 13 players under 16; funerals went on until mid-November, when the last bodies were brought up.",
          "Gorweddai William Hyatt yn farw a’i fab Brinley wrth ei ochr, tra dringodd ei ddau fab arall i ddiogelwch o’r ochr ddwyreiniol; cafwyd Charles Baker a’i fab 14 oed Charlie gyda’i gilydd, heb weld byth chwaer fach Charlie, a aned y dydd Sadwrn cynt; canfu nyrs a ofalai am y cyrff mai ei mab ei hun, 14 oed, a ddechreuodd weithio’r diwrnod hwnnw, oedd un ohonynt; roedd Edith Lillian Humphries, 19 oed ac yn briod ers blwyddyn, yn ei gwely gyda’i baban pan glywodd, a chladdwyd hi wrth ochr ei gŵr 81 mlynedd yn ddiweddarach, yn 1994; gadawodd y ffrwydrad 205 o weddwon, 542 o blant a 62 o rieni dibynnol; collodd y capeli’r rhan fwyaf o’u diaconiaid, a phan chwaraeodd y tîm rygbi eto dair blynedd wedyn roedd ganddo 13 chwaraewr dan 16; parhaodd yr angladdau tan ganol Tachwedd, pan godwyd y cyrff olaf."),
    url="https://www.walesonline.co.uk/news/wales-news/senghenydd-centenary-dan-oneill-nations-6183097", lang="en")

ADD["town-senghenydd"] = dict(en=[
    "## The rescuers",
    "Rescuers went down into the burning west side again and again. Near the Lancaster Pit they found Ernest Moss, a shackler, alive behind some empty trams, and by the early hours of Wednesday eighteen men had been brought out alive. On 16 October one of the rescuers, William John, aged 31, was killed by a falling stone as he handed timber forward to the men fighting the fire.[[cite:t3c-nmrs-senghenydd]]",
    "## Fathers and sons",
    "William Hyatt was found with his son Brinley beside him, while his two other sons climbed to safety from the east side. Charles Baker and his son Charlie, fourteen years old, were found together; Charlie’s baby sister had been born the Saturday before. A nurse caring for the dead found among them her own son, fourteen, who had started work that day. Edith Lillian Humphries, nineteen and married a year, was in bed with her baby when the news came; eighty-one years later, in 1994, she was laid to rest beside her husband.[[cite:t3c-wo-senghenydd]]",
    "## A village bereaved",
    "The explosion left 205 widows, 542 children without fathers and 62 parents without the sons who kept them. The chapels lost most of their deacons, and when the rugby team took the field again three years later, thirteen of its players were under sixteen. Funerals went on week after week until the middle of November, as the bodies were brought to the surface.[[cite:t3c-wo-senghenydd]]",
], cy=[
    "## Yr achubwyr",
    "Aeth achubwyr i lawr i’r ochr orllewinol a oedd ar dân dro ar ôl tro. Ger Pwll Lancaster cawsant Ernest Moss, siaclwr, yn fyw y tu ôl i dramiau gwag, ac erbyn oriau mân bore Mercher roedd deunaw o ddynion wedi’u dwyn allan yn fyw. Ar 16 Hydref lladdwyd un o’r achubwyr, William John, 31 oed, gan garreg a syrthiodd wrth iddo estyn coed ymlaen i’r dynion a oedd yn ymladd y tân.[[cite:t3c-nmrs-senghenydd]]",
    "## Tadau a meibion",
    "Cafwyd William Hyatt a’i fab Brinley wrth ei ochr, tra dringodd ei ddau fab arall i ddiogelwch o’r ochr ddwyreiniol. Cafwyd Charles Baker a’i fab Charlie, pedair ar ddeg oed, gyda’i gilydd; roedd chwaer fach Charlie wedi’i geni y dydd Sadwrn cynt. Canfu nyrs a ofalai am y meirw ei mab ei hun yn eu plith, pedair ar ddeg oed, a oedd wedi dechrau gweithio’r diwrnod hwnnw. Roedd Edith Lillian Humphries, pedair ar bymtheg oed ac yn briod ers blwyddyn, yn ei gwely gyda’i baban pan ddaeth y newydd; wyth deg un o flynyddoedd yn ddiweddarach, yn 1994, fe’i rhoddwyd i orffwys wrth ochr ei gŵr.[[cite:t3c-wo-senghenydd]]",
    "## Pentref mewn galar",
    "Gadawodd y ffrwydrad 205 o weddwon, 542 o blant heb dad a 62 o rieni heb y meibion a’u cynhaliai. Collodd y capeli’r rhan fwyaf o’u diaconiaid, a phan aeth y tîm rygbi i’r cae eto dair blynedd yn ddiweddarach, roedd tri ar ddeg o’i chwaraewyr dan un ar bymtheg. Aeth yr angladdau ymlaen wythnos ar ôl wythnos hyd ganol mis Tachwedd, wrth i’r cyrff gael eu codi i’r wyneb.[[cite:t3c-wo-senghenydd]]",
])

# ---------------------------------------------------------------- Margam
CITES["t3c-cadw-margambanquet"] = dict(short=CADW_LB, t="Ivy Cottage including Facade of Former Banqueting House, Margam", by=CADW_LB,
    note=("A Jacobean facade imitating a triumphal arch, attributed, unconfirmed, to Inigo Jones; it was the front of a banqueting house high at the east end of the gardens of Margam House, sketched by Thomas Dineley in 1684 when he went there with the first Duke of Beaufort, entertained by Sir Edward Mansel; it was re-erected in a new position in 1837, facing C. R. M. Talbot’s gardens.",
          "Ffasâd Jacobeaidd yn dynwared bwa buddugoliaeth, a briodolir, heb sicrwydd, i Inigo Jones; hwn oedd blaen tŷ gwledd yn uchel ym mhen dwyreiniol gerddi Tŷ Margam, a frasluniwyd gan Thomas Dineley yn 1684 pan aeth yno gyda Dug cyntaf Beaufort, a groesawyd gan Syr Edward Mansel; fe’i hailgodwyd mewn safle newydd yn 1837, yn wynebu gerddi C. R. M. Talbot."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=14153", lang="en")
CITES["t3c-cadw-margampark"] = dict(short=("Cadw, Register of Parks and Gardens", "Cadw, Cofrestr Parciau a Gerddi"), t="Margam Park",
    by=("Cadw, Register of Parks and Gardens", "Cadw, Cofrestr Parciau a Gerddi"),
    note=("Registered grade I; C. R. M. Talbot made the main drive in 1840, routed to give glimpses of the castle on the approach; West Lodge was designed by Edward Haycock in the early 1840s; in the wooded valley are the ruins of the monastic Cryke mill, Hen Eglwys, a 15th-century chapel on a knoll, and a stone bath house of the abbey monks; the late 1940s garden by Ralph Hancock at Twyn-yr-hydd is a well-preserved period piece; a herd of deer is still kept in the park.",
          "Cofrestrwyd yn radd I; gwnaeth C. R. M. Talbot y brif dramwyfa yn 1840, wedi’i llwybro i roi cipolwg ar y castell wrth nesáu; cynlluniwyd y Porthdy Gorllewinol gan Edward Haycock ar ddechrau’r 1840au; yn y cwm coediog mae adfeilion melin Cryke y mynachod, Hen Eglwys, capel o’r 15fed ganrif ar fryncyn, a baddondy carreg mynachod yr abaty; mae gardd diwedd y 1940au gan Ralph Hancock yn Nhwyn-yr-hydd yn enghraifft o’i chyfnod sydd wedi’i chadw’n dda; cedwir gyr o geirw yn y parc o hyd."),
    url="https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=239", lang="en")
CITES["t3c-margamcp-timeline"] = dict(short=("Margam Country Park", "Parc Gwledig Margam"), t="History timeline", by=("Neath Port Talbot Council, Margam Country Park", "Cyngor Castell-nedd Port Talbot, Parc Gwledig Margam"),
    note=("Between the 1850s and 1900 came early experiments in photography, royal visits and the installing of electricity; in the 1970s and 1980s there was a fire at the castle in 1977 and the Welsh Sculpture Park was established; in 2013 the Citrus House was restored and the Chapter House conserved.",
          "Rhwng y 1850au a 1900 daeth arbrofion cynnar mewn ffotograffiaeth, ymweliadau brenhinol a gosod trydan; yn y 1970au a’r 1980au bu tân yn y castell yn 1977 a sefydlwyd Parc Cerfluniau Cymru; yn 2013 adferwyd y Tŷ Sitrws a diogelwyd y Cabidyldy."),
    url="https://www.margamcountrypark.co.uk/1243", lang="en")

ADD["town-margam"] = dict(en=[
    "## The banqueting house",
    "In the gardens stands the richly carved front of a Jacobean banqueting house, made to look like a triumphal arch and said, though it is not proved, to be the work of Inigo Jones. It once stood high at the east end of the gardens of the old Margam House, and in 1684 Thomas Dineley sketched it when Sir Edward Mansel entertained the first Duke of Beaufort there. In 1837 it was taken down and raised again facing Talbot’s new gardens.[[cite:t3c-cadw-margambanquet]]",
    "## Monks in the valley",
    "Behind the castle, in a wooded valley, lie the ruins of the monks’ Cryke mill and the stone bath house of the abbey, and on a knoll stands Hen Eglwys, a chapel of the 1400s. Christopher Rice Mansel Talbot laid out the main drive in 1840 so that visitors caught glimpses of the castle as they came, and a herd of deer still roams the park.[[cite:t3c-cadw-margampark]]",
    "## Camera, fire and sculpture",
    "In the later 1800s Margam saw early experiments in photography, royal visits and the coming of electric light. The castle was damaged by fire in 1977, the Welsh Sculpture Park was set up in the grounds, and in 2013 the Citrus House was restored and the abbey’s Chapter House made safe. Ralph Hancock’s garden of the late 1940s at Twyn-yr-hydd survives as a fine piece of its time.[[cite:t3c-margamcp-timeline,t3c-cadw-margampark]]",
], cy=[
    "## Y tŷ gwledd",
    "Yn y gerddi saif ffrynt cerfiedig cyfoethog tŷ gwledd Jacobeaidd, wedi’i wneud i edrych fel bwa buddugoliaeth, a dywedir, er nas profwyd, mai gwaith Inigo Jones ydyw. Safai unwaith yn uchel ym mhen dwyreiniol gerddi’r hen Dŷ Margam, ac yn 1684 brasluniodd Thomas Dineley ef pan groesawodd Syr Edward Mansel Ddug cyntaf Beaufort yno. Yn 1837 tynnwyd ef i lawr a’i godi eto yn wynebu gerddi newydd Talbot.[[cite:t3c-cadw-margambanquet]]",
    "## Mynachod yn y cwm",
    "Y tu ôl i’r castell, mewn cwm coediog, mae adfeilion melin Cryke y mynachod a baddondy carreg yr abaty, ac ar fryncyn saif Hen Eglwys, capel o’r 1400au. Gosododd Christopher Rice Mansel Talbot y brif dramwyfa yn 1840 fel y câi ymwelwyr gipolwg ar y castell wrth ddod, ac mae gyr o geirw yn crwydro’r parc o hyd.[[cite:t3c-cadw-margampark]]",
    "## Camera, tân a cherfluniau",
    "Ar ddiwedd y 1800au gwelodd Margam arbrofion cynnar mewn ffotograffiaeth, ymweliadau brenhinol a dyfodiad golau trydan. Difrodwyd y castell gan dân yn 1977, sefydlwyd Parc Cerfluniau Cymru yn y tiroedd, ac yn 2013 adferwyd y Tŷ Sitrws a diogelu Cabidyldy’r abaty. Mae gardd Ralph Hancock o ddiwedd y 1940au yn Nhwyn-yr-hydd wedi goroesi fel enghraifft wych o’i chyfnod.[[cite:t3c-margamcp-timeline,t3c-cadw-margampark]]",
])

# ---------------------------------------------------------------- Penarth
CITES["t3c-bbc-pierfire"] = dict(short=("BBC Wales History", "BBC Cymru Hanes"), t="Penarth Pier fire, 1931", by=("Phil Carradice, BBC Wales History blog", "Phil Carradice, blog BBC Cymru Hanes"),
    note=("In the Great War the pier was requisitioned as a searchlight base; the fire probably began when a cigarette fell through the boards of the Old Pavilion on to rubbish that had lain there for over 30 years; the Old Pavilion collapsed just after 10pm and the central part of the pier just after 11pm; afterwards children searched the beach for coppers fallen from the melted slot machines; the Old Bijou Pavilion was not rebuilt; the pier survived being hit by a cargo ship in 1947 and by the paddle steamer Bristol Queen in 1966.",
          "Yn y Rhyfel Mawr cymerwyd y pier gan y fyddin yn safle golau chwilio; mae’n debyg i’r tân ddechrau pan syrthiodd sigarét drwy estyll yr Hen Bafiliwn ar sbwriel a orweddai yno ers dros 30 mlynedd; cwympodd yr Hen Bafiliwn ychydig wedi 10 y nos a rhan ganol y pier ychydig wedi 11; wedyn chwiliai plant y traeth am geiniogau a syrthiodd o’r peiriannau ceiniog toddedig; nid ailgodwyd yr Hen Bafiliwn Bijou; goroesodd y pier gael ei daro gan long gargo yn 1947 a chan y stemar olwyn Bristol Queen yn 1966."),
    url="https://www.bbc.co.uk/blogs/waleshistory/2011/09/penarth_pier_fire_1931.html", lang="en")
CITES["t3c-blb-staugustine"] = dict(short=("British Listed Buildings", "British Listed Buildings"), t="St Augustine’s Parish Church, Church Place, Penarth",
    by=("British Listed Buildings (from the Cadw list)", "British Listed Buildings (o restr Cadw)"),
    note=("Built by Webb and Co. of Birmingham at a cost of £10,000; faced in Leckwith limestone with Bath stone bands, and inside in red brick with polychrome patterns and fully diapered arcades on alternating octagonal and round piers; the organ of 1898 is by William Hill; a medieval carved stone churchyard cross, a scheduled monument, stands on the south-west side.",
          "Adeiladwyd gan Webb and Co. o Birmingham am £10,000; ag wyneb o galchfaen Lecwydd gyda bandiau o garreg Caerfaddon, a thu mewn o frics coch mewn patrymau amryliw ac arcedau â phatrwm diemwnt ar bileri wythochrog a chrwn bob yn ail; mae’r organ o 1898 gan William Hill; saif croes fynwent ganoloesol gerfiedig, heneb gofrestredig, ar yr ochr dde-orllewinol."),
    url="https://www.britishlistedbuildings.co.uk/wa-13347-st-augustine-s-parish-church-church-place", lang="en")
CITES["t3c-metropolis-lovegrove"] = dict(short=("Metropolis", "Metropolis"), t="Objects of Affection", by=("Metropolis magazine", "cylchgrawn Metropolis"),
    note=("The designer Ross Lovegrove grew up in Wales; he still reads the local paper each week, and talking about his village, Penarth, he says he is convinced that King Arthur once lived there.",
          "Magwyd y dylunydd Ross Lovegrove yng Nghymru; mae’n dal i ddarllen y papur lleol bob wythnos, ac wrth sôn am ei bentref, Penarth, dywed ei fod yn argyhoeddedig i’r Brenin Arthur fyw yno unwaith."),
    url="https://metropolismag.com/programs/objects-of-affection/", lang="en")

ADD["town-penarth"] = dict(en=[
    "## A pier that would not die",
    "In the First World War the army took over the pier as a searchlight base. The fire of 1931 probably began when a cigarette fell through the boards of the old pavilion on to rubbish that had lain there for over thirty years; the pavilion fell just after ten that night and the middle of the pier an hour later. In the days that followed, the town’s children searched the beach for coppers from the melted slot machines. The old pavilion was never rebuilt, and the pier went on to survive being struck by a cargo ship in 1947 and by the paddle steamer Bristol Queen in 1966.[[cite:t3c-bbc-pierfire]]",
    "## Inside St Augustine’s",
    "Webb and Company of Birmingham built St Augustine’s for £10,000, faced in Leckwith limestone banded with Bath stone. Inside, Butterfield’s red brick walls are laid in patterns of colour, the arches rest on round and eight-sided pillars in turn, and the organ of 1898 is by William Hill. A carved medieval cross from the old churchyard still stands outside.[[cite:t3c-blb-staugustine]]",
    "## Arthur’s Penarth",
    "The designer Ross Lovegrove grew up here and still reads the local paper every week, and he is convinced that King Arthur once lived in Penarth.[[cite:t3c-metropolis-lovegrove]]",
], cy=[
    "## Pier na fynnai farw",
    "Yn y Rhyfel Byd Cyntaf cymerodd y fyddin y pier yn safle golau chwilio. Mae’n debyg i dân 1931 ddechrau pan syrthiodd sigarét drwy estyll yr hen bafiliwn ar sbwriel a orweddai yno ers dros ddeng mlynedd ar hugain; cwympodd y pafiliwn ychydig wedi deg y noson honno a chanol y pier awr yn ddiweddarach. Yn y dyddiau wedyn, chwiliai plant y dref y traeth am geiniogau o’r peiriannau ceiniog toddedig. Ni chodwyd yr hen bafiliwn byth eto, ac aeth y pier ymlaen i oroesi cael ei daro gan long gargo yn 1947 a chan y stemar olwyn Bristol Queen yn 1966.[[cite:t3c-bbc-pierfire]]",
    "## Y tu mewn i Eglwys Awstin Sant",
    "Adeiladodd Webb and Company o Birmingham Eglwys Awstin Sant am £10,000, ag wyneb o galchfaen Lecwydd a bandiau o garreg Caerfaddon. Y tu mewn, mae waliau brics coch Butterfield wedi’u gosod mewn patrymau o liw, mae’r bwâu’n gorffwys ar bileri crwn ac wythochrog bob yn ail, ac mae’r organ o 1898 gan William Hill. Mae croes ganoloesol gerfiedig o’r hen fynwent yn dal i sefyll y tu allan.[[cite:t3c-blb-staugustine]]",
    "## Penarth Arthur",
    "Magwyd y dylunydd Ross Lovegrove yma ac mae’n dal i ddarllen y papur lleol bob wythnos, ac mae’n argyhoeddedig i’r Brenin Arthur fyw ym Mhenarth unwaith.[[cite:t3c-metropolis-lovegrove]]",
])

# ---------------------------------------------------------------- Dowlais
CITES["t3c-pcw-dowlais1912"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Royal visit to Dowlais Steelworks, 1912", by=("People’s Collection Wales", "Casgliad y Werin Cymru"),
    note=("On 27 June 1912 King George V and Queen Mary entered the Dowlais Steelworks on foot through a ‘Coal Arch’ built by the works’ craftsmen; the Penywern Male Voice Choir sang during their luncheon in Dowlais House; they saw pig iron tapped and parts made for the Uganda Railway, and left by the Goat Mill gate, decorated as a triumphal arch of steel rails and sleepers twisted into shapes.",
          "Ar 27 Mehefin 1912 aeth y Brenin Siôr V a’r Frenhines Mary i Waith Dur Dowlais ar droed drwy ‘Fwa Glo’ a godwyd gan grefftwyr y gwaith; canodd Côr Meibion Pen-y-wern yn ystod eu cinio yn Nhŷ Dowlais; gwelsant dapio haearn crai a gwneud darnau i Reilffordd Uganda, a gadael drwy borth y Goat Mill, a addurnwyd yn fwa buddugoliaeth o reiliau a thrawstiau dur wedi’u plygu’n siapiau."),
    url="https://www.peoplescollection.wales/items/32516", lang="en")
CITES["t3c-winterbourne-gkn"] = dict(short=("Winterbourne House and Garden, GKN archive", "Tŷ a Gardd Winterbourne, archif GKN"), t="Mink stoles, feathers and coal dust: 100 years of royal visits to GKN",
    by=("Winterbourne House and Garden, University of Birmingham", "Tŷ a Gardd Winterbourne, Prifysgol Birmingham"),
    note=("In 1936 Edward VIII entered the Dowlais works through the same arch built for his parents in 1912; the site was now derelict, and his wish to meet ordinary people, especially the unemployed, made a powerful impression.",
          "Yn 1936 aeth Edward VIII i waith Dowlais drwy’r un bwa a godwyd i’w rieni yn 1912; roedd y safle bellach yn segur, a gwnaeth ei ddymuniad i gwrdd â phobl gyffredin, yn enwedig y di-waith, argraff ddofn."),
    url="https://www.winterbourne.org.uk/blog/2023/04/10/mink-stoles-feathers-and-coal-dust-100-years-of-royal-visits-to-gkn/", lang="en")
CITES["t3c-ggat-dowlais"] = dict(short=GGAT, t="Merthyr Tydfil HLCA008: Dowlais Iron Works Area", by=GGAT,
    note=("Dowlais was the first works in Merthyr Tydfil to install steam blowing engines; the site is now an industrial park with standing remains such as the Blast Engine House and buried remains including the bases of the blast furnaces.",
          "Dowlais oedd y gwaith cyntaf ym Merthyr Tudful i osod peiriannau chwythu stêm; mae’r safle bellach yn barc diwydiannol gydag olion yn sefyll fel Tŷ’r Peiriant Chwythu ac olion claddedig gan gynnwys seiliau’r ffwrneisi chwyth."),
    url="https://www.ggat.org.uk/cadw/historic_landscape/Merthyr_Tydfil/English/Merthyr_008.htm", lang="en")

ADD["town-dowlais"] = dict(en=[
    "## Through the arch of coal",
    "On 27 June 1912 King George V and Queen Mary walked into the Dowlais works through an arch of coal built by the works’ own craftsmen. The Penywern Male Voice Choir sang to them at lunch in Dowlais House, and they watched iron tapped from the furnace and parts made for the Uganda Railway, then left through the Goat Mill gate, dressed as a triumphal arch of steel rails and sleepers twisted into shapes. In 1936 Edward VIII came in through the same arch, to find the works silent, and his wish to meet the people, above all the men out of work, left a deep impression.[[cite:t3c-pcw-dowlais1912,t3c-winterbourne-gkn]]",
    "## What remains",
    "Dowlais was the first works in Merthyr to blow its furnaces with steam engines, and the great Blast Engine House still stands, while the bases of the furnaces lie buried beneath the industrial park that covers the site today.[[cite:t3c-ggat-dowlais]]",
], cy=[
    "## Drwy’r bwa glo",
    "Ar 27 Mehefin 1912 cerddodd y Brenin Siôr V a’r Frenhines Mary i mewn i waith Dowlais drwy fwa o lo a godwyd gan grefftwyr y gwaith ei hun. Canodd Côr Meibion Pen-y-wern iddynt amser cinio yn Nhŷ Dowlais, a gwyliasant dapio haearn o’r ffwrnais a gwneud darnau i Reilffordd Uganda, cyn gadael drwy borth y Goat Mill, wedi’i wisgo’n fwa buddugoliaeth o reiliau a thrawstiau dur wedi’u plygu’n siapiau. Yn 1936 daeth Edward VIII i mewn drwy’r un bwa, a chael y gwaith yn ddistaw, a gadawodd ei ddymuniad i gwrdd â’r bobl, yn anad dim y dynion di-waith, argraff ddofn.[[cite:t3c-pcw-dowlais1912,t3c-winterbourne-gkn]]",
    "## Yr hyn sy’n aros",
    "Dowlais oedd y gwaith cyntaf ym Merthyr i chwythu ei ffwrneisi â pheiriannau stêm, ac mae Tŷ mawr y Peiriant Chwythu yn dal i sefyll, tra bo seiliau’r ffwrneisi wedi’u claddu dan y parc diwydiannol sy’n gorchuddio’r safle heddiw.[[cite:t3c-ggat-dowlais]]",
])

# ---------------------------------------------------------------- St Fagans
LEWIS_TD = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online", "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
CITES["t3c-lewis-stfagans"] = dict(short=LEWIS_TD, t="Fagan’s, St.", by=LEWIS_TD,
    note=("The parish takes its name from the saint to whom its church is dedicated, who by tradition came to Britain about the year 180 to preach and founded the church here, held to be one of the earliest Christian foundations in the island; on 8 May 1648 Major-Generals Stradling and Laugharne, who had taken up the King’s cause with some 8,000 men, met Colonel Horton’s army here; sixty-five men of this parish alone were among the Welsh dead, and in the following harvest so few labourers were left that the crops were cut and gathered mostly by women.",
          "Daw enw’r plwyf o’r sant y cysegrwyd ei eglwys iddo, a ddaeth yn ôl traddodiad i Brydain tua’r flwyddyn 180 i bregethu a sefydlu’r eglwys yma, a ystyrir yn un o’r sefydliadau Cristnogol cynharaf yn yr ynys; ar 8 Mai 1648 cyfarfu’r Uwchfrigadwyr Stradling a Laugharne, a oedd wedi cymryd plaid y Brenin gyda thua 8,000 o wŷr, â byddin y Cyrnol Horton yma; roedd chwe deg a phump o ddynion y plwyf hwn yn unig ymhlith y meirw Cymreig, ac yn y cynhaeaf wedyn cyn lleied o weithwyr oedd ar ôl nes mai merched yn bennaf a dorrodd ac a gasglodd y cnydau."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp332-338", lang="en")
CITES["t3c-cinw-teilo"] = dict(short=("Church in Wales, Diocese of Swansea and Brecon", "Yr Eglwys yng Nghymru, Esgobaeth Abertawe ac Aberhonddu"), t="Pontarddulais pilgrims return to St Teilo’s",
    by=("Diocese of Swansea and Brecon", "Esgobaeth Abertawe ac Aberhonddu"),
    note=("More than 30 people from Pontarddulais travelled to St Fagans National Museum of History to worship on St Teilo’s Day in St Teilo’s Church, the medieval building that once stood in their town, part of a growing tradition linking Pontarddulais with its relocated church.",
          "Teithiodd dros 30 o bobl o Bontarddulais i Amgueddfa Werin Sain Ffagan i addoli ar Ddydd Sant Teilo yn Eglwys Sant Teilo, yr adeilad canoloesol a safai unwaith yn eu tref, yn rhan o draddodiad cynyddol sy’n cysylltu Pontarddulais â’i heglwys a symudwyd."),
    url="https://www.swanseaandbrecon.churchinwales.org.uk/pontarddulais-pilgrims-return-to-st-teilos", lang="en")

ADD["town-st-fagans"] = dict(en=[
    "## The saint and the battle",
    "The village takes its name from St Fagan, who by tradition came to Britain about the year 180 to preach, and founded a church here, held to be one of the earliest in the island. On 8 May 1648 a Welsh army of some 8,000 men, raised for the King by Major-Generals Stradling and Laugharne, met Colonel Horton’s troops at St Fagans. Sixty-five men of this one parish were among the Welsh dead, and so few were left that the next harvest was cut and gathered mostly by the women.[[cite:t3c-lewis-stfagans]]",
    "## Pilgrims from Pontarddulais",
    "St Teilo’s Church has not lost its first parish. On St Teilo’s Day more than thirty people from Pontarddulais travel to the museum to worship in the medieval church that once stood in their own town, a tradition that grows each year.[[cite:t3c-cinw-teilo]]",
], cy=[
    "## Y sant a’r frwydr",
    "Daw enw’r pentref o Sant Ffagan, a ddaeth yn ôl traddodiad i Brydain tua’r flwyddyn 180 i bregethu, a sefydlu eglwys yma, a ystyrir yn un o’r cynharaf yn yr ynys. Ar 8 Mai 1648 cyfarfu byddin Gymreig o tua 8,000 o wŷr, a godwyd dros y Brenin gan yr Uwchfrigadwyr Stradling a Laugharne, â milwyr y Cyrnol Horton yn Sain Ffagan. Roedd chwe deg a phump o ddynion y plwyf hwn yn unig ymhlith y meirw Cymreig, a chyn lleied oedd ar ôl nes mai’r merched yn bennaf a dorrodd ac a gasglodd y cynhaeaf nesaf.[[cite:t3c-lewis-stfagans]]",
    "## Pererinion o Bontarddulais",
    "Nid yw Eglwys Sant Teilo wedi colli ei phlwyf cyntaf. Ar Ddydd Sant Teilo mae dros dri deg o bobl o Bontarddulais yn teithio i’r amgueddfa i addoli yn yr eglwys ganoloesol a safai unwaith yn eu tref eu hunain, traddodiad sy’n tyfu bob blwyddyn.[[cite:t3c-cinw-teilo]]",
])

# ---------------------------------------------------------------- Llantrisant
CITES["t3c-bbc-bounds2010"] = dict(short=("BBC News", "BBC News"), t="Beating the Bounds in Llantrisant", by=("BBC News, South East Wales", "BBC News, De-ddwyrain Cymru"),
    note=("The walk was created so that no one who was not a freeman traded within the boundary; the old rural boundary is now crossed by the Royal Mint, the Royal Glamorgan Hospital, factories and houses, and the Master of the Mint lets the walkers march alongside the Mint; at Cross Inn a resident welcomes hundreds into the garden where sons and grandsons of freemen are bounced on the boundary stone, the Maen Llwyd; the farmer Dewi John recalled that the farmhouse at Talyfedw stood on the boundary line, so that every seven years the Master of the Mace and the freemen walked through the living room.",
          "Crëwyd y daith fel na fyddai neb nad oedd yn rhyddfreiniwr yn masnachu o fewn y ffin; erbyn hyn croesir yr hen ffin wledig gan y Bathdy Brenhinol, Ysbyty Brenhinol Morgannwg, ffatrïoedd a thai, ac mae Meistr y Bathdy yn gadael i’r cerddwyr orymdeithio ar hyd y Bathdy; yn Cross Inn mae un o’r trigolion yn croesawu cannoedd i’r ardd lle caiff meibion ac wyrion rhyddfreinwyr eu bownsio ar garreg y ffin, y Maen Llwyd; cofiai’r ffermwr Dewi John fod ffermdy Talyfedw ar linell y ffin, fel bod Meistr y Byrllysg a’r rhyddfreinwyr bob saith mlynedd yn cerdded drwy’r ystafell fyw."),
    url="https://news.bbc.co.uk/local/southeastwales/hi/people_and_places/history/newsid_8708000/8708333.stm", lang="en")
CITES["t3c-bbc-freemen2024"] = dict(short=("BBC News", "BBC News"), t="Women take part in Llantrisant’s Beating the Bounds for the first time", by=("BBC News", "BBC News"),
    note=("The freemen’s title passed from father to son and son-in-law, but the town trust now admits women; Jen Thomas, whose grandfather Stanley was a freeman, marched and can be a freeman herself; over half of those accepted at that year’s court leet were women.",
          "Âi teitl y rhyddfreinwyr o dad i fab a mab-yng-nghyfraith, ond mae ymddiriedolaeth y dref bellach yn derbyn merched; gorymdeithiodd Jen Thomas, yr oedd ei thaid Stanley yn rhyddfreiniwr, a gall fod yn rhyddfreiniwr ei hun; roedd dros hanner y rhai a dderbyniwyd yn y llys lît y flwyddyn honno yn ferched."),
    url="https://www.bbc.com/news/articles/cjmmy29l8evo", lang="en")

ADD["town-llantrisant"] = dict(en=[
    "## Through the living room",
    "The bounds were walked so that no one but a freeman traded inside the borough. Today the old line runs past the Royal Mint and the Royal Glamorgan Hospital, and the Master of the Mint lets the walkers march alongside. At Cross Inn the sons and grandsons of freemen are bounced on the boundary stone, the Maen Llwyd, so that they will remember the way. The farmer Dewi John remembered that his family’s farmhouse at Talyfedw stood right on the line, so every seven years the Master of the Mace and the freemen walked through their living room.[[cite:t3c-bbc-bounds2010]]",
    "## Freewomen",
    "For centuries the title passed from father to son. Now it is open to women too: Jen Thomas, whose grandfather Stanley was a freeman, marched in her own right, and more than half of those admitted at that year’s court leet were women.[[cite:t3c-bbc-freemen2024]]",
], cy=[
    "## Drwy’r ystafell fyw",
    "Cerddid y ffiniau fel na fyddai neb ond rhyddfreiniwr yn masnachu o fewn y fwrdeistref. Heddiw mae’r hen linell yn rhedeg heibio i’r Bathdy Brenhinol ac Ysbyty Brenhinol Morgannwg, ac mae Meistr y Bathdy yn gadael i’r cerddwyr orymdeithio ar ei hyd. Yn Cross Inn caiff meibion ac wyrion rhyddfreinwyr eu bownsio ar garreg y ffin, y Maen Llwyd, er mwyn iddynt gofio’r ffordd. Cofiai’r ffermwr Dewi John fod ffermdy ei deulu yn Nhalyfedw ar y llinell ei hun, felly bob saith mlynedd cerddai Meistr y Byrllysg a’r rhyddfreinwyr drwy eu hystafell fyw.[[cite:t3c-bbc-bounds2010]]",
    "## Rhyddfreinwragedd",
    "Am ganrifoedd âi’r teitl o dad i fab. Bellach mae’n agored i ferched hefyd: gorymdeithiodd Jen Thomas, yr oedd ei thaid Stanley yn rhyddfreiniwr, yn ei hawl ei hun, ac roedd dros hanner y rhai a dderbyniwyd yn llys lît y flwyddyn honno yn ferched.[[cite:t3c-bbc-freemen2024]]",
])

# ---------------------------------------------------------------- Bridgend
CITES["t3c-coflein-newcastle"] = dict(short=COFLEIN, t="Newcastle Castle, Bridgend", by=COFLEIN,
    note=("The site is a roughly circular enclosure about 42.5 by 38 metres, walled in stone with projecting square towers and a finely finished late Romanesque gate, built entirely of ashlar, its round outer arch with roll moulding and capitals framing an inner arch decorated with panels of pellets; its last occupation seems to have been late in the 16th century, and in 1718 it was bought by Samuel Edwin of Llanmihangel Place.",
          "Mae’r safle’n lloc tua chrwn tua 42.5 wrth 38 metr, â mur carreg a thyrau sgwâr yn ymwthio ohono a phorth Romanésg hwyr wedi’i orffen yn gain, yn gyfan gwbl o gerrig nadd, a’i fwa allanol crwn â mowldin rholyn a chapanau yn fframio bwa mewnol wedi’i addurno â phaneli o belenni; ymddengys mai ar ddiwedd yr 16eg ganrif y trigwyd ynddo ddiwethaf, ac yn 1718 fe’i prynwyd gan Samuel Edwin o Lanfihangel Place."),
    url="https://coflein.gov.uk/en/site/93036/", lang="en")
CITES["t3c-brackla-rof"] = dict(short=("Brackla Ordnance (local history website)", "Brackla Ordnance (gwefan hanes lleol)"), t="Bridgend Royal Ordnance Factory, ROF 53",
    by=("bracklaordnance.co.uk, archived 2014", "bracklaordnance.co.uk, archifwyd 2014"),
    note=("Bridgend was a significant town in the Second World War, home to the Royal Ordnance Factory ROF 53, on the land now covered by Bridgend Industrial Estate, Brackla Industrial Estate and Brackla Hill; after the war, as the Cold War began, Brackla Hill was chosen as the site from which Wales would be governed in the event of nuclear devastation, and the tunnels under the hill kept that role for 30 years.",
          "Roedd Pen-y-bont yn dref bwysig yn yr Ail Ryfel Byd, yn gartref i Ffatri Arfau Brenhinol ROF 53, ar y tir a orchuddir bellach gan Ystad Ddiwydiannol Pen-y-bont, Ystad Ddiwydiannol Bracla a Bryn Bracla; wedi’r rhyfel, wrth i’r Rhyfel Oer ddechrau, dewiswyd Bryn Bracla yn fan y llywodraethid Cymru ohono pe deuai dinistr niwclear, a chadwodd y twneli dan y bryn y rôl honno am 30 mlynedd."),
    url="https://web.archive.org/web/20141218140824/http://www.bracklaordnance.co.uk/", lang="en")

ADD["town-bridgend"] = dict(en=[
    "## Newcastle’s gate",
    "The finest thing at Newcastle is its gate, a late Romanesque arch built wholly of dressed stone, its round outer arch carved with roll mouldings and framing an inner arch decorated with rows of small pellets. Square towers jut from the curtain wall around the enclosure. The castle seems to have been lived in until late in the 1500s, and in 1718 Samuel Edwin of Llanmihangel Place bought it.[[cite:t3c-coflein-newcastle]]",
    "## ROF 53 and Brackla Hill",
    "In the Second World War Bridgend was home to the Royal Ordnance Factory ROF 53, spread across the land where the Bridgend and Brackla industrial estates stand now. When the Cold War began, the tunnels under Brackla Hill were chosen as the place from which Wales would be governed after a nuclear attack, a role they kept for thirty years.[[cite:t3c-brackla-rof]]",
], cy=[
    "## Porth y Castell Newydd",
    "Y peth gorau yn y Castell Newydd yw ei borth, bwa Romanésg hwyr wedi’i godi’n gyfan gwbl o gerrig nadd, ei fwa allanol crwn wedi’i gerfio â mowldinau rholyn ac yn fframio bwa mewnol wedi’i addurno â rhesi o belenni bach. Mae tyrau sgwâr yn ymwthio o’r llenfur o amgylch y lloc. Ymddengys i bobl fyw yn y castell hyd ddiwedd y 1500au, ac yn 1718 fe’i prynwyd gan Samuel Edwin o Lanfihangel Place.[[cite:t3c-coflein-newcastle]]",
    "## ROF 53 a Bryn Bracla",
    "Yn yr Ail Ryfel Byd roedd Pen-y-bont yn gartref i Ffatri Arfau Brenhinol ROF 53, a ymestynnai dros y tir lle saif ystadau diwydiannol Pen-y-bont a Bracla heddiw. Pan ddechreuodd y Rhyfel Oer, dewiswyd y twneli dan Fryn Bracla yn fan y llywodraethid Cymru ohono wedi ymosodiad niwclear, rôl a gadwasant am ddeng mlynedd ar hugain.[[cite:t3c-brackla-rof]]",
])

# ---------------------------------------------------------------- Llandaff
LLC = ("Llandaff Cathedral", "Eglwys Gadeiriol Llandaf")
CITES["t3c-llandaff-history"] = dict(short=LLC, t="History of the Cathedral", by=LLC,
    note=("There has been a Christian presence on the site since at least the 6th century, and a cross of the late 10th or early 11th century stands in the south aisle; Bishop Urban, a Welshman, brought the remains of St Dyfrig from Bardsey about 1120; Bishop Henry of Abergavenny built the early Gothic west front; the Lady Chapel was built by Bishop William de Braose (d. 1287); in the early 18th century John Wood the elder of Bath built a new church in the style of an Italianate temple inside the roofless nave, demolished when the Victorian restoration began in the 1840s under John Prichard and John Pollard Seddon, crowned by the Prichard Tower of 1867–69.",
          "Bu presenoldeb Cristnogol ar y safle ers o leiaf y 6ed ganrif, a saif croes o ddiwedd y 10fed neu ddechrau’r 11eg ganrif yn yr eil ddeheuol; daeth yr Esgob Urban, Cymro, â gweddillion Dyfrig o Enlli tua 1120; adeiladodd yr Esgob Henry o’r Fenni y ffrynt gorllewinol Gothig cynnar; codwyd Capel Mair gan yr Esgob William de Braose (m. 1287); ar ddechrau’r 18fed ganrif cododd John Wood yr hynaf o Gaerfaddon eglwys newydd ar ffurf teml Eidalaidd o fewn corff yr eglwys a oedd heb do, a ddymchwelwyd pan ddechreuodd yr adferiad Fictoraidd yn y 1840au dan John Prichard a John Pollard Seddon, a goronwyd gan Dŵr Prichard o 1867–69."),
    url="https://www.llandaffcathedral.org.uk/discover-the-cathedral/history-of-the-cathedral/", lang="en")
CITES["t3c-llandaff-majestas"] = dict(short=LLC, t="The Majestas", by=LLC,
    note=("George Pace’s double wishbone concrete arch carries a drum housing part of the organ, with Epstein’s figure of Christ on its west face; money for lost stained glass was used towards casting the figure in aluminium; it is 16 feet high, weighs 7 cwt and was cast by the Morris-Singer works in Lambeth; after Epstein’s death in 1959 the original plaster was gilded and moved to Riverside Church in New York; the nave was rehallowed on 10 April 1957; Llandaff’s Christ looks through the clear glass of the west window to the wider world beyond.",
          "Mae bwa concrid asgwrn-dymuniad dwbl George Pace yn cario drwm yn dal rhan o’r organ, a ffigwr Crist Epstein ar ei wyneb gorllewinol; defnyddiwyd arian am wydr lliw a gollwyd tuag at fwrw’r ffigwr mewn alwminiwm; mae’n 16 troedfedd o uchder, yn pwyso 7 cant ac fe’i bwriwyd gan waith Morris-Singer yn Lambeth; wedi marw Epstein yn 1959 goreurwyd y plastr gwreiddiol a’i symud i Eglwys Riverside yn Efrog Newydd; ailgysegrwyd corff yr eglwys ar 10 Ebrill 1957; mae Crist Llandaf yn edrych drwy wydr clir y ffenestr orllewinol i’r byd ehangach y tu hwnt."),
    url="https://www.llandaffcathedral.org.uk/history/the-majestas/", lang="en")

ADD["town-llandaff"] = dict(en=[
    "## Christ looking outward",
    "George Pace set Epstein’s Christ on a drum above a double concrete arch that also holds part of the organ. The figure, sixteen feet high, was cast in aluminium at the Morris-Singer works in Lambeth, partly with money meant to replace the glass lost in the bombing, and the nave was hallowed again on 10 April 1957. Llandaff’s Christ does not look down at the people at his feet but out through the clear west window, to the wider world beyond.[[cite:t3c-llandaff-majestas]]",
    "## Many rebuildings",
    "A carved cross of around the year 1000 still stands in the south aisle. Henry of Abergavenny built the early Gothic west front, and Bishop William de Braose the Lady Chapel. In the early 1700s John Wood of Bath raised an Italian-style temple inside the roofless nave; it was swept away when John Prichard and John Pollard Seddon began their restoration in the 1840s, which they crowned with the Prichard Tower of 1867–69.[[cite:t3c-llandaff-history]]",
], cy=[
    "## Crist yn edrych allan",
    "Gosododd George Pace Grist Epstein ar ddrwm uwchben bwa concrid dwbl sydd hefyd yn dal rhan o’r organ. Bwriwyd y ffigwr, un troedfedd ar bymtheg o uchder, mewn alwminiwm yng ngwaith Morris-Singer yn Lambeth, yn rhannol ag arian a fwriadwyd i adfer y gwydr a gollwyd yn y bomio, ac ailgysegrwyd corff yr eglwys ar 10 Ebrill 1957. Nid i lawr at y bobl wrth ei draed yr edrych Crist Llandaf, ond allan drwy’r ffenestr orllewinol glir, i’r byd ehangach y tu hwnt.[[cite:t3c-llandaff-majestas]]",
    "## Llawer ailadeiladu",
    "Mae croes gerfiedig o tua’r flwyddyn 1000 yn dal i sefyll yn yr eil ddeheuol. Henry o’r Fenni a gododd y ffrynt gorllewinol Gothig cynnar, a’r Esgob William de Braose Gapel Mair. Ar ddechrau’r 1700au cododd John Wood o Gaerfaddon deml ar ddull Eidalaidd o fewn corff yr eglwys a oedd heb do; fe’i sgubwyd ymaith pan ddechreuodd John Prichard a John Pollard Seddon eu hadferiad yn y 1840au, a goronwyd ganddynt â Thŵr Prichard o 1867–69.[[cite:t3c-llandaff-history]]",
])

# ---------------------------------------------------------------- Porthcawl
CITES["t3c-blb-newtonchurch"] = dict(short=("British Listed Buildings", "British Listed Buildings"), t="Church of St John the Baptist, Newton, Porthcawl",
    by=("British Listed Buildings (from the Cadw list)", "British Listed Buildings (o restr Cadw)"),
    note=("Substantial refurbishment 1485–1495 by Jasper Tudor, Duke of Bedford and uncle of King Henry VII, who held the lordship of Glamorgan; Newton was a small seaport particularly active by the turn of the 16th century, trading mostly with ports across the Bristol Channel, and the church stood at the entrance to the village from the sea; the churchyard holds the Brogdens, founders of 19th-century Porthcawl, and many sailors and rescuers drowned in the Bristol Channel, including James John and his two sons, sea rescuers, drowned 1839.",
          "Adnewyddiad mawr 1485–1495 gan Siasbar Tudur, Dug Bedford ac ewythr y Brenin Harri VII, a ddaliai arglwyddiaeth Morgannwg; roedd Drenewydd yn borthladd bach prysur tua throad yr 16eg ganrif, yn masnachu’n bennaf â phorthladdoedd dros Fôr Hafren, a safai’r eglwys wrth y fynedfa i’r pentref o’r môr; yn y fynwent gorwedd y Brogdeniaid, sylfaenwyr Porthcawl y 19eg ganrif, a llawer o forwyr ac achubwyr a foddwyd ym Môr Hafren, gan gynnwys James John a’i ddau fab, achubwyr môr, a foddwyd yn 1839."),
    url="https://britishlistedbuildings.co.uk/300011214-church-of-st-john-the-baptist-porthcawl", lang="en")
CITES["t3c-blb-pavilion"] = dict(short=("British Listed Buildings", "British Listed Buildings"), t="Grand Pavilion, Porthcawl",
    by=("British Listed Buildings (from the Cadw list)", "British Listed Buildings (o restr Cadw)"),
    note=("Built 1931–2 by E. J. E. Moore with L. G. Mouchel as engineers for the concrete dome, an important example of ferro-concrete work; the lower promenade, an addition to Brogden’s Esplanade of 1877, opened in 1935; listed as reflecting Porthcawl’s development as a major South Wales seaside resort after the closure of the docks in 1906.",
          "Codwyd 1931–2 gan E. J. E. Moore gydag L. G. Mouchel yn beirianwyr i’r gromen goncrid, enghraifft bwysig o waith concrid-haearn; agorodd y bromenâd isaf, ychwanegiad at Esplanâd Brogden 1877, yn 1935; rhestrwyd am ei fod yn adlewyrchu twf Porthcawl yn un o brif drefi glan môr y De wedi cau’r dociau yn 1906."),
    url="https://britishlistedbuildings.co.uk/300019364-grand-pavilion-porthcawl", lang="en")
CITES["t3c-cadw-robeson"] = dict(short=("Cadw", "Cadw"), t="Paul Robeson’s Wales", by=("Cadw", "Cadw"),
    note=("At the Porthcawl concert of 1957 Robeson was introduced by Will Paynter, President of the South Wales Miners’ Federation; the Welsh communities he had helped took a leading part in the ‘Let Paul Robeson Sing!’ campaign; the listed theatre now has a ‘Paul Robeson Room’ in his honour.",
          "Yng nghyngerdd Porthcawl yn 1957 cyflwynwyd Robeson gan Will Paynter, Llywydd Ffederasiwn Glowyr De Cymru; cymerodd y cymunedau Cymreig a gynorthwyodd ran flaenllaw yn yr ymgyrch ‘Let Paul Robeson Sing!’; mae gan y theatr restredig bellach ‘Ystafell Paul Robeson’ er anrhydedd iddo."),
    url="https://cadw.gov.wales/paul-robesons-wales", lang="en")

ADD["town-porthcawl"] = dict(en=[
    "## Newton by the sea",
    "Between 1485 and 1495 Newton church was handsomely renewed by Jasper Tudor, uncle of King Henry VII and lord of Glamorgan. Newton was then a small, busy seaport, trading mostly with the ports across the Bristol Channel, and its church stood at the entrance to the village from the sea. In the churchyard lie the Brogdens, who founded the Victorian town, and many sailors and rescuers lost in the Channel, among them James John and his two sons, who drowned trying to save others in 1839.[[cite:t3c-blb-newtonchurch]]",
    "## From docks to seaside",
    "The docks closed in 1906, and Porthcawl became one of the great seaside resorts of South Wales. Brogden’s Esplanade of 1877 was given a lower promenade in 1935, and the Pavilion’s silver dome was an early triumph of ferro-concrete. At Robeson’s concert in 1957 he was introduced by Will Paynter, President of the South Wales Miners’ Federation, and the theatre now keeps a Paul Robeson Room in his honour.[[cite:t3c-blb-pavilion,t3c-cadw-robeson]]",
], cy=[
    "## Drenewydd ger y môr",
    "Rhwng 1485 a 1495 adnewyddwyd eglwys Drenewydd yn hael gan Siasbar Tudur, ewythr y Brenin Harri VII ac arglwydd Morgannwg. Porthladd bach prysur oedd Drenewydd bryd hynny, yn masnachu’n bennaf â’r porthladdoedd dros Fôr Hafren, a safai ei heglwys wrth y fynedfa i’r pentref o’r môr. Yn y fynwent gorwedd y Brogdeniaid, a sefydlodd y dref Fictoraidd, a llawer o forwyr ac achubwyr a gollwyd yn y Môr, yn eu plith James John a’i ddau fab, a foddwyd wrth geisio achub eraill yn 1839.[[cite:t3c-blb-newtonchurch]]",
    "## O’r dociau i lan y môr",
    "Caeodd y dociau yn 1906, a daeth Porthcawl yn un o drefi glan môr mawr De Cymru. Rhoddwyd promenâd isaf i Esplanâd Brogden 1877 yn 1935, ac roedd cromen arian y Pafiliwn yn gamp gynnar mewn concrid-haearn. Yng nghyngerdd Robeson yn 1957 fe’i cyflwynwyd gan Will Paynter, Llywydd Ffederasiwn Glowyr De Cymru, ac mae gan y theatr heddiw Ystafell Paul Robeson er anrhydedd iddo.[[cite:t3c-blb-pavilion,t3c-cadw-robeson]]",
])

# ---------------------------------------------------------------- Barry
CITES["t3c-bbc-birthofbarry"] = dict(short=("BBC Legacies", "BBC Legacies"), t="The Birth of Barry – When Coal was King",
    by=("Richard Watson, BBC Legacies", "Richard Watson, BBC Legacies"),
    note=("The coal owners examined both Barry and the Ogmore estuary before choosing Barry; the Bill was defeated in 1883 but passed the next session, receiving the Royal Assent in August 1884, at a cost to the promoters of £70,000; a second dock opened in 1898; in 1899 the dock was used by 3,000 ships and handled 7 million tons of coal, and by 1913 by 4,000 ships and 11 million tons; the company built lines to the Rhymney Valley and into Cardiff and worked the Vale of Glamorgan Railway to Bridgend.",
          "Ystyriodd perchnogion y glo y Barri ac aber Ogwr cyn dewis y Barri; trechwyd y Mesur yn 1883 ond fe’i pasiwyd y sesiwn ganlynol, gan dderbyn Cydsyniad Brenhinol ym mis Awst 1884, ar gost o £70,000 i’r hyrwyddwyr; agorodd ail ddoc yn 1898; yn 1899 defnyddiwyd y doc gan 3,000 o longau ac aeth 7 miliwn tunnell o lo drwyddo, ac erbyn 1913 4,000 o longau ac 11 miliwn tunnell; adeiladodd y cwmni reilffyrdd i Gwm Rhymni ac i Gaerdydd a gweithiodd Reilffordd Bro Morgannwg i Ben-y-bont."),
    url="https://www.bbc.co.uk/legacies/work/wales/w_se/article_4.shtml", lang="en")
CITES["t3c-cadw-barrydockoffices"] = dict(short=CADW_LB, t="Former Barry Docks Offices", by=CADW_LB,
    note=("Built 1898 to the design of Arthur E. Bell, whose father James Bell was resident engineer of the Barry Railway Company, as the company’s general offices; neo-Baroque with a central clock tower; a bronze bust of Edward Davies, son of David Davies and managing director of the company, stands on the stair; graded II* as one of the most monumental commercial buildings in South Wales.",
          "Codwyd 1898 i gynllun Arthur E. Bell, yr oedd ei dad James Bell yn beiriannydd preswyl Cwmni Rheilffordd y Barri, yn brif swyddfeydd y cwmni; neo-Baróc gyda thŵr cloc canolog; saif penddelw efydd o Edward Davies, mab David Davies a rheolwr-gyfarwyddwr y cwmni, ar y grisiau; gradd II* fel un o adeiladau masnachol mwyaf urddasol De Cymru."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13443", lang="en")
CITES["t3c-bbc-woodham"] = dict(short=("BBC Wales blogs", "Blogiau BBC Cymru"), t="The Barry railway scrapyard", by=("BBC Wales", "BBC Cymru"),
    note=("Woodham Brothers began in 1892 buying old rope and wood from ships in Barry Dock; Dai Woodham, the founder’s son, bought steam engines from British Rail, 297 of them by 1968; from the late 1960s preservation societies came to buy them; the last left in January 1990 for the West Somerset Railway, and in all 213 engines from the yard were saved from scrapping.",
          "Dechreuodd Woodham Brothers yn 1892 yn prynu hen raffau a phren o longau yn Noc y Barri; prynodd Dai Woodham, mab y sylfaenydd, injans stêm gan British Rail, 297 ohonynt erbyn 1968; o ddiwedd y 1960au daeth cymdeithasau cadwraeth i’w prynu; gadawodd yr olaf ym mis Ionawr 1990 am Reilffordd Gorllewin Gwlad yr Haf, ac achubwyd 213 o injans o’r iard i gyd."),
    url="https://www.bbc.co.uk/webarchive/https%3A%2F%2Fwww.bbc.co.uk%2Fblogs%2Fwales%2Fentries%2F56f7f2e6-8a81-3acb-a3d3-0a9a6fd3caa6", lang="en")

ADD["town-barry"] = dict(en=[
    "## A second dock",
    "The success was immediate. A second dock opened in 1898, and the next year 3,000 ships came in and 7 million tons of coal went out. The company also built lines of its own to the Rhymney Valley and into Cardiff, and worked the Vale of Glamorgan Railway to Bridgend.[[cite:t3c-bbc-birthofbarry]]",
    "## The Dock Offices",
    "In 1898 the Barry Railway Company raised its grand general offices above the docks, designed by Arthur E. Bell, whose father had been the railway’s resident engineer. On the stair stands a bronze bust of Edward Davies, David Davies’s son and the company’s managing director, and the building is counted among the most monumental commercial buildings in South Wales.[[cite:t3c-cadw-barrydockoffices]]",
    "## Woodham’s engines",
    "When British Rail gave up steam, the Barry scrap merchant Dai Woodham bought 297 engines by 1968, and for years they stood in long lines by the road to Barry Island. Preservation societies came from all over to buy them, and by the time the last one left in January 1990, 213 engines had been saved.[[cite:t3c-bbc-woodham]]",
], cy=[
    "## Ail ddoc",
    "Bu’r llwyddiant yn syth. Agorodd ail ddoc yn 1898, a’r flwyddyn wedyn daeth 3,000 o longau i mewn ac aeth 7 miliwn tunnell o lo allan. Adeiladodd y cwmni hefyd ei reilffyrdd ei hun i Gwm Rhymni ac i Gaerdydd, a gweithiodd Reilffordd Bro Morgannwg i Ben-y-bont.[[cite:t3c-bbc-birthofbarry]]",
    "## Swyddfeydd y Doc",
    "Yn 1898 cododd Cwmni Rheilffordd y Barri ei brif swyddfeydd mawreddog uwchben y dociau, i gynllun Arthur E. Bell, yr oedd ei dad wedi bod yn beiriannydd preswyl y rheilffordd. Ar y grisiau saif penddelw efydd o Edward Davies, mab David Davies a rheolwr-gyfarwyddwr y cwmni, ac fe’i cyfrifir ymhlith adeiladau masnachol mwyaf urddasol De Cymru.[[cite:t3c-cadw-barrydockoffices]]",
    "## Injans Woodham",
    "Pan roddodd British Rail y gorau i stêm, prynodd Dai Woodham, masnachwr sgrap yn y Barri, 297 o injans erbyn 1968, a bu’r rhain am flynyddoedd yn sefyll yn rhesi hir ger y ffordd i Ynys y Barri. Daeth cymdeithasau cadwraeth o bob man i’w prynu, ac erbyn i’r olaf adael ym mis Ionawr 1990, roedd 213 o injans wedi’u hachub.[[cite:t3c-bbc-woodham]]",
])

# ---------------------------------------------------------------- Neath
CITES["t3c-cadw-neathabbey"] = dict(short=("Cadw", "Cadw"), t="Neath Abbey", by=("Cadw", "Cadw"),
    note=("With Llanthony Priory and Tintern Abbey, the ruins of Neath Abbey are the most important and impressive monastic remains in south Wales; around 50 monks lived here, alongside an even larger number of lay brothers who worked the abbey’s estates, on tasks probably including mining coal for domestic use; virtually the entire layout can still be seen.",
          "Gyda Phriordy Llanddewi Nant Hodni ac Abaty Tyndyrn, adfeilion Abaty Nedd yw’r olion mynachaidd pwysicaf a mwyaf trawiadol yn y de; roedd tua 50 o fynachod yn byw yma, ynghyd â nifer fwy fyth o frodyr lleyg a weithiai ystadau’r abaty, gan gynnwys, mae’n debyg, cloddio glo at ddefnydd y tŷ; gellir gweld bron holl gynllun yr abaty o hyd."),
    url="https://cadw.gov.wales/visit/places-to-visit/neath-abbey", lang="en")
CITES["t3c-cadw-mechanics"] = dict(short=CADW_LB, t="Mechanics Institution, Church Place, Neath", by=CADW_LB,
    note=("Built 1847 to the design of Alfred Russel Wallace, two storeys and cellar, the eaves band lettered ‘MECHANICS INSTITUTION. ERECTED AD 1847’; the plaque records that Wallace lived in Neath 1841–1848, working as a surveyor and studying natural history, and that he worked with Charles Darwin on the law of natural selection and with him presented the first paper on it in 1858.",
          "Codwyd 1847 i gynllun Alfred Russel Wallace, dau lawr a seler, a’r band bondo’n dwyn y geiriau ‘MECHANICS INSTITUTION. ERECTED AD 1847’; mae’r plac yn cofnodi i Wallace fyw yng Nghastell-nedd 1841–1848, yn gweithio fel tirfesurydd ac yn astudio byd natur, ac iddo gydweithio â Charles Darwin ar ddeddf detholiad naturiol a chyflwyno gydag ef y papur cyntaf arni yn 1858."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11779", lang="en")

ADD["town-neath"] = dict(en=[
    "## Monks and lay brothers",
    "With Llanthony and Tintern, Neath Abbey is one of the three most important monastic ruins in south Wales. About fifty monks lived here, with an even larger number of lay brothers who worked the abbey’s estates, probably mining coal for the house among their tasks. Almost the whole plan of the abbey can still be traced today.[[cite:t3c-cadw-neathabbey]]",
    "## Wallace’s own building",
    "Wallace did more than lecture at the Mechanics’ Institution: he designed its building himself, and it went up in Church Place in 1847, with its name carved along the eaves. He lived in Neath from 1841 to 1848, working as a surveyor and studying nature, and ten years later he and Charles Darwin presented the first paper on natural selection.[[cite:t3c-cadw-mechanics]]",
], cy=[
    "## Mynachod a brodyr lleyg",
    "Gyda Llanddewi Nant Hodni a Thyndyrn, mae Abaty Nedd yn un o dri adfail mynachaidd pwysicaf y de. Roedd tua hanner cant o fynachod yn byw yma, gyda nifer fwy fyth o frodyr lleyg a weithiai ystadau’r abaty, gan gloddio glo i’r tŷ, mae’n debyg, ymhlith eu gorchwylion. Gellir olrhain bron holl gynllun yr abaty heddiw.[[cite:t3c-cadw-neathabbey]]",
    "## Adeilad Wallace ei hun",
    "Gwnaeth Wallace fwy na darlithio yn Sefydliad y Mecanyddion: ef ei hun a gynlluniodd yr adeilad, a godwyd yn Church Place yn 1847, a’i enw wedi’i gerfio ar hyd y bondo. Bu’n byw yng Nghastell-nedd o 1841 hyd 1848, yn gweithio fel tirfesurydd ac yn astudio byd natur, a deng mlynedd yn ddiweddarach cyflwynodd ef a Charles Darwin y papur cyntaf ar ddetholiad naturiol.[[cite:t3c-cadw-mechanics]]",
])

# ---------------------------------------------------------------- Aberdare
CVHS = ("Cynon Valley History Society", "Cymdeithas Hanes Cwm Cynon")
CITES["t3c-cvhs-chapels"] = dict(short=CVHS, t="A Chronology of the History of the Cynon Valley to c.2013", by=CVHS,
    note=("1751: the first nonconformist chapel in the Cynon Valley founded at Hen Dŷ Cwrdd, Trecynon, its roots going back to Cwm-y-glo (1689) and to about 1650; 1859: the cymanfa ganu as a continuous Welsh religious and cultural tradition began at Aberdare with singing festivals at Bethania chapel and the Temperance Hall; 1904: Evan Roberts preached at Bryn Seion Methodist chapel, Trecynon, as the revival gathered Wales-wide momentum.",
          "1751: sefydlu’r capel anghydffurfiol cyntaf yng Nghwm Cynon yn Hen Dŷ Cwrdd, Trecynon, a’i wreiddiau’n mynd yn ôl i Gwm-y-glo (1689) a thua 1650; 1859: dechreuodd y gymanfa ganu fel traddodiad crefyddol a diwylliannol Cymreig di-dor yn Aberdâr, gyda gwyliau canu yng nghapel Bethania a Neuadd y Dirwest; 1904: pregethodd Evan Roberts yng nghapel Methodistaidd Bryn Seion, Trecynon, wrth i’r diwygiad ymledu drwy Gymru."),
    url="https://www.cvhs.org.uk/timeline/chron.html", lang="en")
CITES["t3c-cvhs-firsts"] = dict(short=CVHS, t="A Chronology of the History of the Cynon Valley to c.2013", by=CVHS,
    note=("1860: the first Co-operative society and shop in Wales opened at Cwmbach on 8 March; 1869: Aberdare Public Park opened over about 50 acres of what had been part of Hirwaun common; 1910: William Haggar, pioneer of the cinema in Wales, opened his Coliseum Bioscope Theatre on Aberdare Market yard, and in 1912 built the Kosy Cinema in Market Street.",
          "1860: agorodd y gymdeithas a’r siop Gydweithredol gyntaf yng Nghymru yng Nghwm-bach ar 8 Mawrth; 1869: agorodd Parc Aberdâr ar tua 50 erw o’r hyn a fu’n rhan o gomin Hirwaun; 1910: agorodd William Haggar, arloeswr y sinema yng Nghymru, ei Coliseum Bioscope Theatre ar iard Marchnad Aberdâr, ac yn 1912 cododd y Kosy Cinema yn Stryd y Farchnad."),
    url="https://www.cvhs.org.uk/timeline/chron.html", lang="en")
CITES["t3c-rcto-hardie"] = dict(short=("Rhondda Cynon Taff Online", "Rhondda Cynon Taff Online"), t="Keir Hardie Memorial unveiled in Aberdare",
    by=("Rhondda Cynon Taff Online, 3 December 2006 (archived)", "Rhondda Cynon Taff Online, 3 Rhagfyr 2006 (archifwyd)"),
    note=("A bronze bust of Keir Hardie was unveiled at Rock Grounds, Aberdare, in the centenary year of the Labour Party; the Indian Government gave the granite on which it stands, in recognition that Hardie was an early champion of the cause of Indian independence.",
          "Dadorchuddiwyd penddelw efydd o Keir Hardie yn Rock Grounds, Aberdâr, ym mlwyddyn canmlwyddiant y Blaid Lafur; rhoddodd Llywodraeth India y gwenithfaen y saif arno, i gydnabod fod Hardie yn un o hyrwyddwyr cynnar annibyniaeth India."),
    url="https://web.archive.org/web/20071202131837/http://www.rhonddacynontaffonline.co.uk/2006/12/03/keir-hardie-memorial-unveiled-in-aberdare/", lang="en")

ADD["town-aberdare"] = dict(en=[
    "## Chapels and song",
    "The first chapel of the dissenters in the Cynon Valley was founded in 1751 at Hen Dŷ Cwrdd, the Old Meeting House, in Trecynon, and its roots reach back to about 1650. After the revival of 1859 the singing festivals at Bethania chapel and the Temperance Hall began the cymanfa ganu as an unbroken Welsh tradition, and in 1904 Evan Roberts preached at Bryn Seion, Trecynon, as his revival spread across Wales.[[cite:t3c-cvhs-chapels]]",
    "## Co-op, park and cinema",
    "The first Co-operative society and shop in Wales opened at Cwmbach on 8 March 1860. Aberdare Park was laid out in 1869 over about fifty acres of the old Hirwaun common, and William Haggar, the pioneer of cinema in Wales, opened his Coliseum Bioscope on the market yard in 1910.[[cite:t3c-cvhs-firsts]]",
    "## Hardie remembered",
    "In 2006 a bronze bust of Keir Hardie was unveiled at Rock Grounds. It stands on granite given by the Government of India, in honour of his early stand for Indian independence.[[cite:t3c-rcto-hardie]]",
], cy=[
    "## Capeli a chân",
    "Sefydlwyd capel cyntaf yr anghydffurfwyr yng Nghwm Cynon yn 1751 yn Hen Dŷ Cwrdd, Trecynon, ac mae ei wreiddiau’n ymestyn yn ôl i tua 1650. Wedi diwygiad 1859 dechreuodd y gwyliau canu yng nghapel Bethania a Neuadd y Dirwest y gymanfa ganu yn draddodiad Cymreig di-dor, ac yn 1904 pregethodd Evan Roberts ym Mryn Seion, Trecynon, wrth i’w ddiwygiad ymledu drwy Gymru.[[cite:t3c-cvhs-chapels]]",
    "## Co-op, parc a sinema",
    "Agorodd y gymdeithas a’r siop Gydweithredol gyntaf yng Nghymru yng Nghwm-bach ar 8 Mawrth 1860. Gosodwyd Parc Aberdâr yn 1869 ar tua hanner can erw o hen gomin Hirwaun, ac agorodd William Haggar, arloeswr y sinema yng Nghymru, ei Coliseum Bioscope ar iard y farchnad yn 1910.[[cite:t3c-cvhs-firsts]]",
    "## Cofio Hardie",
    "Yn 2006 dadorchuddiwyd penddelw efydd o Keir Hardie yn Rock Grounds. Saif ar wenithfaen a roddwyd gan Lywodraeth India, er anrhydedd i’w safiad cynnar dros annibyniaeth India.[[cite:t3c-rcto-hardie]]",
])

# ---------------------------------------------------------------- Caerleon
CITES["t3c-dailypost-caerleonport"] = dict(short=("Daily Post", "Daily Post"), t="Romans who conquered Wales may have landed at Caerleon",
    by=("Daily Post (North Wales Live), 16 April 2013", "Daily Post (North Wales Live), 16 Ebrill 2013"),
    note=("Cardiff University archaeologists found the well-preserved remains of a port on the banks of the Usk at Caerleon, with a quay wall, landing stages and wharves where ships docked and unloaded; Dr Peter Guest said it could have provided a direct link from Caerleon to the rest of the Roman Empire; it is only the second Roman port known in Britain, the other being in London.",
          "Daeth archaeolegwyr Prifysgol Caerdydd o hyd i olion porthladd mewn cyflwr da ar lannau Wysg yng Nghaerllion, gyda wal cei, glanfeydd a cheiau lle docid a dadlwythid llongau; dywedodd Dr Peter Guest y gallai fod wedi rhoi cyswllt uniongyrchol rhwng Caerllion a gweddill yr Ymerodraeth Rufeinig; dim ond yr ail borthladd Rhufeinig hysbys ym Mhrydain ydyw, a’r llall yn Llundain."),
    url="https://www.dailypost.co.uk/news/local-news/romans-who-conquered-wales-landed-2689505", lang="en")
CITES["t3c-cadw-stcadoc"] = dict(short=CADW_LB, t="Church of St Cadoc, Caerleon", by=CADW_LB,
    note=("Apparently a Norman foundation, with two arches of a 12th-century arcade (largely rebuilt in the 19th century) in the south aisle; rebuilt in the 15th century with a west tower, which survives; restored and rebuilt by J. P. Seddon in 1867; listed as a mostly Victorian church with a fine medieval tower, the centrepiece of Caerleon.",
          "Sefydliad Normanaidd, mae’n ymddangos, gyda dau fwa o arcêd o’r 12fed ganrif (wedi’u hailgodi i raddau helaeth yn y 19eg ganrif) yn yr eil ddeheuol; ailgodwyd yn y 15fed ganrif gyda thŵr gorllewinol, sy’n goroesi; adferwyd ac ailgodwyd gan J. P. Seddon yn 1867; rhestrwyd fel eglwys Fictoraidd yn bennaf gyda thŵr canoloesol gwych, canolbwynt Caerllion."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2948", lang="en")
CITES["t3c-cadw-hanbury"] = dict(short=CADW_LB, t="Hanbury Arms, Caerleon", by=CADW_LB,
    note=("The main range is of the 16th century, probably 1565; it began as a house, Ty Glyndwr, built by the Morgan family, its large cellars suggesting trade from the first; in the 17th century it became an inn on Caerleon Quay, and for a time one room was a magistrates’ court with a lock-up in the tower next door; Alfred, Lord Tennyson is recorded as staying there in 1856 when he wrote part of the Idylls of the King.",
          "Mae’r brif res o’r 16eg ganrif, 1565 mae’n debyg; dechreuodd fel tŷ, Tŷ Glyndŵr, a godwyd gan deulu Morgan, a’i selerydd mawr yn awgrymu masnach o’r dechrau; yn yr 17eg ganrif daeth yn dafarn ar Gei Caerllion, ac am gyfnod roedd un ystafell yn llys ynadon gyda chell yn y tŵr drws nesaf; cofnodir i Alfred, Arglwydd Tennyson aros yno yn 1856 pan ysgrifennodd ran o Idylls of the King."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2995", lang="en")

ADD["town-caerleon"] = dict(en=[
    "## The Roman port",
    "Archaeologists from Cardiff University found the well-kept remains of a Roman port on the banks of the Usk at Caerleon, with a quay wall, landing stages and wharves where ships tied up to unload. It is only the second Roman port known in Britain, after London, and it may have linked the fortress by water to the rest of the Roman world.[[cite:t3c-dailypost-caerleonport]]",
    "## St Cadoc’s church",
    "The church of St Cadoc, in the heart of the village, seems to have been founded in Norman times, and two arches of its twelfth-century arcade remain. It was rebuilt in the 1400s with the fine west tower that still stands, and J. P. Seddon restored it in 1867.[[cite:t3c-cadw-stcadoc]]",
    "## The Hanbury Arms",
    "By the river stands the Hanbury Arms, built about 1565 by the Morgan family as a house called Tŷ Glyndŵr. In the 1600s it became an inn on Caerleon quay, with one room used for a time as a magistrates’ court. Alfred Tennyson stayed here in 1856 while writing part of his Idylls of the King.[[cite:t3c-cadw-hanbury]]",
], cy=[
    "## Y porthladd Rhufeinig",
    "Daeth archaeolegwyr o Brifysgol Caerdydd o hyd i olion porthladd Rhufeinig mewn cyflwr da ar lannau Wysg yng Nghaerllion, gyda wal cei, glanfeydd a cheiau lle clymid llongau i ddadlwytho. Dim ond yr ail borthladd Rhufeinig hysbys ym Mhrydain ydyw, ar ôl Llundain, ac efallai y cysylltai’r gaer dros y dŵr â gweddill y byd Rhufeinig.[[cite:t3c-dailypost-caerleonport]]",
    "## Eglwys Sant Cadog",
    "Ymddengys i eglwys Sant Cadog, yng nghanol y pentref, gael ei sefydlu yn oes y Normaniaid, ac erys dau fwa o’i harcêd o’r ddeuddegfed ganrif. Fe’i hailgodwyd yn y 1400au gyda’r tŵr gorllewinol gwych sy’n sefyll o hyd, a’i hadfer gan J. P. Seddon yn 1867.[[cite:t3c-cadw-stcadoc]]",
    "## Yr Hanbury Arms",
    "Ger yr afon saif yr Hanbury Arms, a godwyd tua 1565 gan deulu Morgan yn dŷ o’r enw Tŷ Glyndŵr. Yn y 1600au daeth yn dafarn ar gei Caerllion, gydag un ystafell yn llys ynadon am gyfnod. Arhosodd Alfred Tennyson yma yn 1856 wrth ysgrifennu rhan o’i Idylls of the King.[[cite:t3c-cadw-hanbury]]",
])

# ---------------------------------------------------------------- Port Talbot
CITES["t3c-coflein-ptdocks"] = dict(short=COFLEIN, t="Port Talbot Docks", by=COFLEIN,
    note=("The Port Talbot Railway & Dock Company was formed in 1894 and by 1898 had built three new railways and begun improving the docks; a reservoir was built at Brombil to supply water for the hydraulic working of the dock machinery; the company was an early user of reinforced concrete for wharf building; by 1962 the import of iron ore for the steelworks had become the main trade.",
          "Ffurfiwyd Cwmni Rheilffordd a Dociau Port Talbot yn 1894 ac erbyn 1898 roedd wedi adeiladu tair rheilffordd newydd a dechrau gwella’r dociau; codwyd cronfa ddŵr ym Mrombil i gyflenwi dŵr i weithio peiriannau hydrolig y doc; roedd y cwmni ymhlith y cyntaf i ddefnyddio concrid cyfnerth i godi ceiau; erbyn 1962 mewnforio mwyn haearn i’r gwaith dur oedd y brif fasnach."),
    url="https://coflein.gov.uk/en/site/409888", lang="en")
CITES["t3c-nation-passion"] = dict(short=("Nation.Cymru", "Nation.Cymru"), t="Revisiting Michael Sheen’s groundbreaking Passion of Port Talbot", by=("Nation.Cymru", "Nation.Cymru"),
    note=("A collaboration between National Theatre Wales and Wildworks, written by Owen Sheers and co-directed by Michael Sheen and Bill Mitchell; over 1,000 people of Port Talbot took part as cast and crew and over 25,000 watched; it began on Aberavon beach on Good Friday and ended on Aberavon seafront on Easter Sunday; Sheen played the Teacher; the Last Supper took place in the Seaside Social Club.",
          "Cydweithrediad rhwng Theatr Genedlaethol Cymru a Wildworks, a ysgrifennwyd gan Owen Sheers ac a gyd-gyfarwyddwyd gan Michael Sheen a Bill Mitchell; cymerodd dros 1,000 o bobl Port Talbot ran fel cast a chriw a gwyliodd dros 25,000; dechreuodd ar draeth Aberafan ar Ddydd Gwener y Groglith a daeth i ben ar lan môr Aberafan ar Sul y Pasg; chwaraeodd Sheen yr Athro; cynhaliwyd y Swper Olaf yn y Seaside Social Club."),
    url="https://nation.cymru/feature/revisiting-michael-sheens-groundbreaking-passion-of-port-talbot/", lang="en")

ADD["town-port-talbot"] = dict(en=[
    "## Hydraulics and concrete",
    "The new Port Talbot Railway and Docks Company of 1894 had built three new railways by 1898 and set to work improving the docks. A reservoir at Brombil was made to supply water to drive the hydraulic dock machinery, and the company was one of the first to build its wharves of reinforced concrete.[[cite:t3c-coflein-ptdocks]]",
    "## A town on stage",
    "The Passion, written by Owen Sheers for National Theatre Wales and Wildworks, began on Aberavon beach on Good Friday and ended on the seafront on Easter Sunday. More than a thousand people of the town took part as cast and crew, more than 25,000 came to watch, Sheen played the Teacher, and the Last Supper was held in the Seaside Social Club.[[cite:t3c-nation-passion]]",
], cy=[
    "## Hydroleg a choncrid",
    "Erbyn 1898 roedd Cwmni newydd Rheilffordd a Dociau Port Talbot, a ffurfiwyd yn 1894, wedi adeiladu tair rheilffordd newydd ac wedi mynd ati i wella’r dociau. Codwyd cronfa ddŵr ym Mrombil i gyflenwi dŵr i yrru peiriannau hydrolig y doc, ac roedd y cwmni ymhlith y cyntaf i godi ei geiau o goncrid cyfnerth.[[cite:t3c-coflein-ptdocks]]",
    "## Tref ar lwyfan",
    "Dechreuodd The Passion, a ysgrifennwyd gan Owen Sheers i Theatr Genedlaethol Cymru a Wildworks, ar draeth Aberafan ar Ddydd Gwener y Groglith a daeth i ben ar y glan môr ar Sul y Pasg. Cymerodd mwy na mil o bobl y dref ran fel cast a chriw, daeth mwy na 25,000 i wylio, chwaraeodd Sheen yr Athro, a chynhaliwyd y Swper Olaf yn y Seaside Social Club.[[cite:t3c-nation-passion]]",
])
