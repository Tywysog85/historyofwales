"""Calennig: The Welsh New Year's Gift, a ten-minute long read
(story-calennig.html, /en/long-reads/calennig, /cy/erthyglau/calennig).
One of the new long reads for the symbols and customs whose cards had no page (src/kings_before_rome.py reads lr_*.py),
3 December 2026.

Read for this page: Trefor M. Owen, Welsh Folk Customs (1959; facts in my own words, with the old folk verses and the
1819 account he prints, quoted): the first visitor, New Year's water, calennig and the decorated apple, Hen Galan
after 1752, the Llandysul football and Gŵyl Ysgolion Calan Hen, the wren on Twelfth Night (Edward Lhuyd's
Parochialia); Amgueddfa Cymru's calennig blogs (2009 and New Year Traditions: Collecting Calennig); Eryn White,
Aberystwyth University (2023), on Hen Galan in Cwm Gwaun; People's Collection Wales on Old Calan in the Gwaun Valley
and on the Marloes wren house; Nation.Cymru (2026) on calennig today.
House rules (EDITORIAL.md): proud; voice "I"; customs are tradition; English place names; nothing unkind.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_OWEN = "https://archive.org/details/welshfolkcustoms00owen"
_MUS1 = "https://museum.wales/blog/1188/New-Year-Traditions-Collecting-Calennig/"
_MUS2 = "https://museum.wales/blog/233/Calennig/"
_ABER = "https://www.aber.ac.uk/en/news/archive/2023/01/title-261292-en.html"
_PCW = "https://www.peoplescollection.wales/content/old-calan-gwaun-valley"
_WREN = "https://www.peoplescollection.wales/items/1248"
_NAT = "https://nation.cymru/feature/calennig-the-welsh-new-year-tradition-few-still-celebrate"

_K = "lr-cal-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("owen", "Owen, Welsh Folk Customs: New Year", "Owen, Welsh Folk Customs: y Calan",
         "Welsh Folk Customs, chapter 1, The Christmas Season", "Trefor M. Owen, National Museum of Wales, Cardiff, 1959 (in my own words)",
         "Trefor M. Owen, Amgueddfa Genedlaethol Cymru, Caerdydd, 1959 (yn fy ngeiriau fy hun)",
         "New Year was once a greater feast than Christmas Day; the first visitor of the year brought good or bad luck, by sex, hair or name (Dafydd, Ifan, Siôn and Siencyn lucky in south Cardiganshire and north Pembrokeshire; Siân, Sioned, Mair and Margred for women; at Pendine the letters H, J and K); debts were paid and nothing lent; to rise early on New Year’s Day meant rising early all year.",
         "Bu’r Calan unwaith yn ŵyl fwy na Dydd Nadolig; deuai’r ymwelydd cyntaf â lwc dda neu ddrwg, yn ôl ei ryw, ei wallt neu ei enw (Dafydd, Ifan, Siôn a Siencyn yn lwcus yn ne Ceredigion a gogledd Sir Benfro; Siân, Sioned, Mair a Margred i ferched; ym Mhentywyn y llythrennau H, J a K); telid dyledion ac ni fenthycid dim; roedd codi’n gynnar ar Ddydd Calan yn golygu codi’n gynnar drwy’r flwyddyn.",
         _OWEN),
    _src("water", "Owen, Welsh Folk Customs: New Year’s water", "Owen, Welsh Folk Customs: dŵr y Calan",
         "Welsh Folk Customs, chapter 1, The Christmas Season", "Trefor M. Owen, National Museum of Wales, Cardiff, 1959 (in my own words)",
         "Trefor M. Owen, Amgueddfa Genedlaethol Cymru, Caerdydd, 1959 (yn fy ngeiriau fy hun)",
         "New Year’s water, kept mostly in south Wales and above all Pembrokeshire: about three or four in the morning boys carried fresh spring water with a sprig of box, holly or other evergreen, sprinkled the faces of those they met and every room of the houses, for a copper or two, singing ‘Here we bring new water from the well so clear’; at Pendine it was done on Old New Year’s Day; at Kidwelly in 1913 mothers still sprinkled their sleeping children; at Llanfyrnach and Eglwys Fair a Churig it was called dŵr newydd.",
         "Dŵr y Calan, a gedwid yn bennaf yn ne Cymru ac yn anad dim yn Sir Benfro: tua thri neu bedwar o’r gloch y bore cariai bechgyn ddŵr ffres o’r ffynnon gyda sbrigyn o focs, celyn neu fytholwyrdd arall, ac ysgeintio wynebau’r rhai a gyfarfyddent a phob ystafell yn y tai, am geiniog neu ddwy, gan ganu ‘Here we bring new water from the well so clear’; ym Mhentywyn fe’i gwneid ar yr Hen Galan; yng Nghydweli yn 1913 ysgeintiai mamau eu plant cwsg o hyd; yn Llanfyrnach ac Eglwys Fair a Churig fe’i gelwid yn ddŵr newydd.",
         _OWEN),
    _src("cal", "Owen, Welsh Folk Customs: calennig", "Owen, Welsh Folk Customs: calennig",
         "Welsh Folk Customs, chapter 1, The Christmas Season", "Trefor M. Owen, National Museum of Wales, Cardiff, 1959 (in my own words; the folk verses and the 1819 account quoted)",
         "Trefor M. Owen, Amgueddfa Genedlaethol Cymru, Caerdydd, 1959 (yn fy ngeiriau fy hun; dyfynnir yr hen benillion a hanes 1819)",
         "Calennig, the New Year’s gift, was collected from early morning until noon; an account of 1819 tells of children carrying an apple stuck with corn and an evergreen sprig, on three short skewers, with a fourth to hold it by; later apples were studded with oats and raisins, powdered with flour, touched with gold leaf, topped with box and rosemary and hung with hazel nuts, and in some districts an orange was used; the decorated apple is recorded in Monmouthshire, Glamorgan and Carmarthenshire; children sang verses at the door and were given food or money; later only verses and new pennies remained.",
         "Cesglid calennig, rhodd y Calan, o doriad gwawr hyd hanner dydd; mae hanes o 1819 yn sôn am blant yn cario afal yn llawn o ŷd a sbrigyn bytholwyrdd, ar dair sgiwer fer, gyda phedwaredd i’w ddal; yn ddiweddarach britho’r afalau â cheirch a rhesins, eu powdro â blawd, cyffwrdd â deilen aur, gosod bocs a rhosmari ar eu pen a hongian cnau cyll arnynt, ac mewn rhai ardaloedd defnyddid oren; cofnodir yr afal addurnedig yn Sir Fynwy, Morgannwg a Sir Gaerfyrddin; canai plant benillion wrth y drws a chael bwyd neu arian; yn ddiweddarach dim ond y penillion a’r ceiniogau newydd a arhosodd.",
         _OWEN),
    _src("hen", "Owen, Welsh Folk Customs: Old New Year", "Owen, Welsh Folk Customs: yr Hen Galan",
         "Welsh Folk Customs, chapter 1, The Christmas Season", "Trefor M. Owen, National Museum of Wales, Cardiff, 1959 (in my own words)",
         "Trefor M. Owen, Amgueddfa Genedlaethol Cymru, Caerdydd, 1959 (yn fy ngeiriau fy hun)",
         "After the calendar change of 1752 some festivities moved to Old New Year’s Day, Dydd Calan Hen: Carmarthenshire farmers gave their harvest helpers a feast with goose and pudding, harp or pipe; feasting on Old New Year’s Day in the Gwaun Valley was still kept in 1951; at Llandysul a great football match between the parish churches of Llandysul and Llanwenog, eight miles apart, gave way to the Sunday School festival, Gŵyl Ysgolion Calan Hen, founded by the Rev. Enoch James in 1833, which celebrated its 125th year in 1958.",
         "Wedi newid y calendr yn 1752 symudodd rhai dathliadau i Ddydd Calan Hen: rhoddai ffermwyr Sir Gaerfyrddin wledd i’w cymorthwyr cynhaeaf gyda gŵydd a phwdin, telyn neu bib; cadwyd y gwledda ar yr Hen Galan yng Nghwm Gwaun hyd 1951; yn Llandysul ildiodd gêm bêl-droed fawr rhwng eglwysi plwyf Llandysul a Llanwenog, wyth milltir ar wahân, i Ŵyl Ysgolion Calan Hen, a sefydlwyd gan y Parch. Enoch James yn 1833, ac a ddathlodd ei 125 mlynedd yn 1958.",
         _OWEN),
    _src("wren", "Owen, Welsh Folk Customs: the wren", "Owen, Welsh Folk Customs: y dryw",
         "Welsh Folk Customs, chapter 1, The Christmas Season", "Trefor M. Owen, National Museum of Wales, Cardiff, 1959 (in my own words; Lhuyd and the wren song quoted)",
         "Trefor M. Owen, Amgueddfa Genedlaethol Cymru, Caerdydd, 1959 (yn fy ngeiriau fy hun; dyfynnir Lhuyd a chân y dryw)",
         "Edward Lhuyd (1660–1709) wrote that in Pembrokeshire a wren was carried in a bier decked with ribbons on Twelfth Night, with carols sung; songs of the wren procession were recorded at Llanrhaeadr-ym-Mochnant, Amlwch, Denbigh, Llwyngwril, Llŷn and across Pembrokeshire; the Folk Museum keeps a wren house from Marloes made in 1869; the Marloes song begins ‘Joy, health, love and peace; we’re here in this place’.",
         "Ysgrifennodd Edward Lhuyd (1660–1709) y cerid dryw mewn elor wedi’i haddurno â rhubanau yn Sir Benfro ar Nos Ystwyll, gan ganu carolau; cofnodwyd caneuon gorymdaith y dryw yn Llanrhaeadr-ym-Mochnant, Amlwch, Dinbych, Llwyngwril, Llŷn a ledled Sir Benfro; ceidw’r Amgueddfa Werin dŷ dryw o Farloes a wnaed yn 1869; mae cân Marloes yn dechrau ‘Joy, health, love and peace; we’re here in this place’.",
         _OWEN),
    _src("mus1", "Amgueddfa Cymru, Collecting Calennig", "Amgueddfa Cymru, Hel Calennig",
         "New Year Traditions: Collecting Calennig", "Amgueddfa Cymru – Museum Wales, blog", "Amgueddfa Cymru, blog",
         "Children rose early and carried from door to door, as bearers of good luck, a decorated apple pierced with three sticks and adorned with a sprig of box and hazelnuts; Selina Griffiths of Dinas Cross, near Fishguard, sang a calennig verse she had learned in the 1880s; the museum keeps photographs of two boys collecting calennig at Llangynwyd about 1904–1910 and of girls at Tenby keeping the New Year’s water custom in 1928.",
         "Codai plant yn gynnar a chario o ddrws i ddrws, yn gludwyr lwc dda, afal addurnedig â thair ffon drwyddo ac wedi’i harddu â sbrigyn o focs a chnau cyll; canodd Selina Griffiths o Ddinas, ger Abergwaun, bennill calennig a ddysgasai yn y 1880au; ceidw’r amgueddfa ffotograffau o ddau fachgen yn hel calennig yn Llangynwyd tua 1904–1910 ac o ferched yn Ninbych-y-pysgod yn cadw arfer dŵr y Calan yn 1928.",
         _MUS1),
    _src("mus2", "Amgueddfa Cymru, Calennig (2009)", "Amgueddfa Cymru, Calennig (2009)",
         "Calennig", "Chris Owen, Amgueddfa Cymru – Museum Wales, 22 December 2009", "Chris Owen, Amgueddfa Cymru, 22 Rhagfyr 2009",
         "Children went from house to house on New Year’s Day, beginning early and carrying on until noon; the museum held calennig-making sessions at the turn of the year, with singing using the gifts.",
         "Âi plant o dŷ i dŷ ar Ddydd Calan, gan ddechrau’n gynnar a pharhau hyd hanner dydd; cynhaliodd yr amgueddfa sesiynau gwneud calennig ar droad y flwyddyn, gyda chanu â’r rhoddion.",
         _MUS2),
    _src("aber", "Eryn White, Hen Galan", "Eryn White, Yr Hen Galan",
         "Hen Galan: why one Welsh community celebrates the new year on January 14", "Dr Eryn White, Aberystwyth University (from The Conversation), January 2023",
         "Dr Eryn White, Prifysgol Aberystwyth (o The Conversation), Ionawr 2023",
         "Cwm Gwaun near Fishguard kept the eleven days lost in 1752, when 2 September was followed by 14 September and the year’s start moved from 25 March to 1 January; children go from house to house collecting calennig with songs and verses, given food in the past and money or sweets more recently; a verse warns that a house that turns them away will be left ‘llond y tŷ o fwg’; anyone who calls after midday can be refused.",
         "Cadwodd Cwm Gwaun ger Abergwaun yr un diwrnod ar ddeg a gollwyd yn 1752, pan ddilynwyd 2 Medi gan 14 Medi a symud dechrau’r flwyddyn o 25 Mawrth i 1 Ionawr; mae plant yn mynd o dŷ i dŷ yn hel calennig gyda chaneuon a phenillion, a gaent fwyd gynt ac arian neu losin yn fwy diweddar; mae pennill yn rhybuddio y gadewir tŷ sy’n eu troi ymaith yn ‘llond y tŷ o fwg’; gellir gwrthod unrhyw un a ddaw ar ôl hanner dydd.",
         _ABER),
    _src("pcw", "People’s Collection Wales, Old Calan", "Casgliad y Werin, yr Hen Galan",
         "Old Calan, Gwaun Valley", "People’s Collection Wales", "Casgliad y Werin Cymru",
         "The Gwaun Valley keeps New Year on 13 January; the people of Pont-faen and Llanychâr treat it as the true new year, the children go round singing calennig and have the day off school, and in January 2010 they kept the custom through snowdrifts.",
         "Mae Cwm Gwaun yn cadw’r Calan ar 13 Ionawr; mae pobl Pont-faen a Llanychâr yn ei gyfrif yn wir flwyddyn newydd, mae’r plant yn mynd o gwmpas yn canu calennig ac yn cael diwrnod o’r ysgol, ac ym mis Ionawr 2010 cadwasant yr arfer drwy luwchfeydd eira.",
         _PCW),
    _src("wh", "People’s Collection Wales, wren house", "Casgliad y Werin, tŷ dryw",
         "Wren house, Marloes, 1869", "Amgueddfa Cymru – Museum Wales, on People’s Collection Wales", "Amgueddfa Cymru, ar Gasgliad y Werin Cymru",
         "Richard Cobb, sexton of Marloes church, Pembrokeshire, made this wren house in 1869, sixty years after he made the first; T. H. Thomas gave it to the museum in 1898; the wren was laid in the decorated box, which rested on four poles and was carried by four men pretending to groan under a great weight, from house to house, with verses sung as question and answer.",
         "Gwnaeth Richard Cobb, clochydd eglwys Marloes, Sir Benfro, y tŷ dryw hwn yn 1869, drigain mlynedd wedi iddo wneud y cyntaf; rhoddodd T. H. Thomas ef i’r amgueddfa yn 1898; gosodid y dryw yn y blwch addurnedig, a orffwysai ar bedwar polyn ac a gerid gan bedwar dyn yn cymryd arnynt duchan dan bwysau mawr, o dŷ i dŷ, gan ganu penillion fel holi ac ateb.",
         _WREN),
    _src("nat", "Nation.Cymru, Calennig", "Nation.Cymru, Calennig",
         "Calennig: the Welsh New Year tradition few still celebrate", "Amelia Jones, Nation.Cymru, 1 January 2026", "Amelia Jones, Nation.Cymru, 1 Ionawr 2026",
         "Children carried apples decorated with cloves and ribbons on sticks from door to door, singing verses in Cymraeg for sweets, pennies or food; the decorated apples had mostly gone by the 1930s; the custom lives on above all in the Gwaun Valley on Hen Galan, 13 January, with the Dyffryn Arms as the gathering place.",
         "Cariai plant afalau wedi’u haddurno â chlofs a rhubanau ar ffyn o ddrws i ddrws, gan ganu penillion Cymraeg am losin, ceiniogau neu fwyd; roedd yr afalau addurnedig wedi diflannu fwy neu lai erbyn y 1930au; mae’r arfer yn fyw yn anad dim yng Nghwm Gwaun ar yr Hen Galan, 13 Ionawr, gyda’r Dyffryn Arms yn fan cyfarfod.",
         _NAT),
])

TITLE = "Calennig: The Welsh New Year’s Gift"
TITLE_CY = "Calennig: Rhodd y Calan"

P_EN = [
    "On the first morning of the year, long before the grown-ups were up, the children of Wales were out in the dark lanes. They went from door to door with a decorated apple in their hands and a song on their lips, wishing every household a happy new year, and at every door they were given a gift: a penny, a piece of bread and cheese, a cake. The gift was called calennig, and the custom of hel calennig, gathering the New Year’s gift, is one of the oldest and happiest in Wales.",
    "This is the story of the Welsh New Year: the first visitor and the luck he brought, the New Year’s water sprinkled at dawn, the calennig apple on its three sticks with its cloves and evergreen, the old songs sung at the door, Hen Galan in the Gwaun Valley, where the year still begins on 13 January, and the wren carried from house to house. I tell it from Trefor M. Owen’s Welsh Folk Customs, from Amgueddfa Cymru at St Fagans, and from the people who keep it still.",
    "|| What | Calennig, the New Year’s gift, gathered by children from door to door",
    "|| When | New Year’s Day, from first light until noon",
    "|| The apple | Stuck with cloves, corn or oats, a sprig of evergreen on top, standing on three sticks",
    "|| The greeting | ‘Blwyddyn newydd dda’, a happy new year",
    "|| Hen Galan | 13 January, the Old New Year, still kept in Cwm Gwaun, Pembrokeshire",
    "|| With it | New Year’s water at dawn; the wren carried in its house on Twelfth Night",
    "|| How we know | Recorded: Owen’s Welsh Folk Customs (1959), Amgueddfa Cymru, People’s Collection Wales",
    "## The Turn of the Year",
    "For the Cymry (the Welsh) of the past, the New Year was a greater feast than Christmas Day. Trefor M. Owen, who wrote the standard book on Welsh folk customs for the Welsh Folk Museum at St Fagans, explains why. The turning of the year was a solemn moment. The old year was finished and could not be had back, and no one knew what the new one would bring. Debts were paid before the year ended, so that no one would spend the whole new year in debt, and on New Year’s Day nothing was lent, not even a light for a candle. It was believed that what you did on that first day you would do all year, so you rose early, to rise early for twelve months.[[cite:" + _K + "owen]]",
    "The first visitor of the year mattered a great deal, for he or she brought the year’s luck into the house. Every district had its own rules. In parts of Cardiganshire it was lucky for a woman to see a man first. In south Cardiganshire and north Pembrokeshire it was the name that counted: a Dafydd, an Ifan, a Siôn or a Siencyn at the door was a blessing, and so, if it had to be a woman, was a Siân, a Sioned, a Mair or a Margred. At Pendine in Carmarthenshire the first letter of the visitor’s name foretold the year: H for happiness, J for joy and K for riches.[[cite:" + _K + "owen]]",
    "Yet the day was not only solemn. Owen saw that the people met the uncertainty of the new year with warmth, by wishing one another well and giving gifts.[[cite:" + _K + "owen]] Out of that wish came the two loveliest customs of the Welsh New Year: the water and the calennig.",
    "## New Year’s Water",
    "In the small hours of New Year’s morning, about three or four o’clock, crowds of boys would set out with a vessel of cold water drawn fresh from the well and a sprig of box, holly, myrtle or some other evergreen. They went from house to house, and with the sprig they sprinkled the hands and faces of everyone they met. In every house they were let into they sprinkled each room, wishing the household, often still in bed, a happy new year, and where they could not get in they sprinkled the door. For this they were given a copper or two.[[cite:" + _K + "water]]",
    "The custom was kept above all in Pembrokeshire. At Pendine in Carmarthenshire it was done on the Old New Year, and the best families of the place would ask for it by name: ‘Bring us New Year’s water.’ They gave the bringer five shillings or half a crown. As they sprinkled, the young people sang an old song in English:",
    "> Here we bring new water from the well so clear, / For to worship God with, this Happy New Year; … / Open you the east door, and let the new year in. | The New Year’s water song, Pembrokeshire",
    "The custom had faded by about 1900, but not everywhere: as late as 1913 the mothers of Kidwelly still sprinkled fresh water with a spray of box on the faces of their sleeping children. On the border of Carmarthenshire and Pembrokeshire, at Llanfyrnach and Eglwys Fair a Churig, it was known in Cymraeg as dŵr newydd, new water.[[cite:" + _K + "water]] Amgueddfa Cymru keeps a photograph of girls in Tenby keeping the New Year’s water custom in 1928.[[cite:" + _K + "mus1]]",
    "!! buil-tenby",
    "## Hel Calennig",
    "When the sun was up, it was the turn of the children. Calennig means the New Year’s gift; the word comes from Calan, the first day of the month, and Dydd Calan is New Year’s Day. Collecting it began early and went on until noon, and not a minute longer.[[cite:" + _K + "cal," + _K + "mus2]] A child who came knocking in the afternoon could be turned away with a clear conscience, for the calennig was over for the year.[[cite:" + _K + "aber]]",
    "The children went in little groups through the neighbourhood, from farm to farm and house to house, and they carried with them the sign of the day: the calennig apple. An account published in 1819 describes it well:",
    "> New Year is marked by all the children in the neighbourhood forming themselves in little groups and carrying from house to house their congratulations and good wishes for the health and prosperity during the ensuing year, which are symbolized by each bearing in his hand an apple stuck full of corn, variously coloured and decorated with a sprig of some evergreen, three short skewers serve as supports to the apple when not held in the hand, and a fourth serves to hold it by. | An account from Glamorgan, 1819",
    "Later descriptions make the apple grander still. It was studded with oats and raisins and powdered with wheaten flour, the highest points touched with gold leaf, sprigs of box and rosemary stuck in the top, and half-cracked hazel nuts clipped to the ends of the leaves. In some districts an orange was used instead.[[cite:" + _K + "cal]] Amgueddfa Cymru describes the apple pierced with three sticks and adorned with a sprig of box and hazelnuts, carried by the children as bearers of good luck, and in many homes it was stuck all over with cloves, with a ribbon or two besides.[[cite:" + _K + "mus1," + _K + "nat]]",
    "Every part of the apple carried a wish for the year ahead. The fruit spoke of plenty, the corn and oats of a good harvest, the evergreen of life that lasts through winter, the gold of wealth to come. Owen found the decorated apple recorded in Monmouthshire, Glamorgan and Carmarthenshire, the old south-east and south-west of Wales.[[cite:" + _K + "cal]]",
    "!! place-stfagans",
    "## The Songs at the Door",
    "At each door the children sang. The verses were short and cheerful, and they did not hide what the singers had come for. Children in Cardiganshire and Pembrokeshire, carrying a bag for the gifts, sang this one:",
    "> Mi godais heddiw maes o’m tŷ / A’m cwd a’m pastwn gyda mi, / A dyma’m neges ar eich traws, / Sef llanw’m cwd â bara a chaws. | Calennig verse, Cardiganshire and Pembrokeshire",
    "That is, ‘I came out of my house today with my bag and my stick, and here is my errand to you: to fill my bag with bread and cheese.’ In north Cardiganshire about 1900 the children asked for money instead:",
    "> Mi godais yn fore, mi gerddais yn ffyrnig / At dŷ Mr. … i ’mofyn am g’lennig. / Os clywch ar eich calon roi swllt neu chwecheiniog, / Blwyddyn newydd dda am ddimai neu geiniog. | Calennig verse, north Cardiganshire",
    "‘I rose early and walked as fast as I could to Mr So-and-so’s house to ask for calennig. If you feel it in your heart to give a shilling or sixpence; a happy new year for a halfpenny or a penny.’[[cite:" + _K + "cal]] The name of the house’s owner was put into the gap, and a cheeky child might sing it louder at a house known to be generous.",
    "Every village had its own words. Amgueddfa Cymru recorded Selina Griffiths of Dinas Cross, near Fishguard, singing the verse she had learned as a child in the 1880s, and it keeps a photograph of two boys out collecting calennig at Llangynwyd in Glamorgan in the first years of the twentieth century.[[cite:" + _K + "mus1]] In the Gwaun Valley one verse warns that a house which will not open its door will be left llond y tŷ o fwg, a house full of smoke, for the year.[[cite:" + _K + "aber]] And at every door the song ended with the greeting that is still heard all over Wales on the first of January: blwyddyn newydd dda, a happy new year.",
    "## Hen Galan in Cwm Gwaun",
    "In 1752 Britain changed its calendar to match the rest of Europe. To catch up, eleven days were dropped from the year: the second of September was followed at once by the fourteenth. At the same time the official start of the year moved from 25 March to 1 January.[[cite:" + _K + "aber]] Many people in Wales did not take kindly to losing eleven days, and for generations they went on keeping the great days of the year by the old calendar. The old New Year’s Day, Hen Galan, Dydd Calan Hen, fell in January, some days after the new one.",
    "Owen found that much of the New Year feasting moved to the Old New Year. In Carmarthenshire, farmers held a feast on Hen Galan for all who had helped them at harvest. ‘Bread and drink’ was ready by eleven in the morning, the geese and the pudding by one or two, and by nightfall everyone sat round the fire telling stories and singing verses, sometimes to the harp.[[cite:" + _K + "hen]] At Llandysul on the Teifi, a wild football match was played on Hen Galan between the parish churches of Llandysul and Llanwenog, eight miles apart, until in 1833 the vicar, Enoch James, founded a Sunday School festival on the same day, Gŵyl Ysgolion Calan Hen, which won the people over and was still held, with thirteen Sunday schools taking part, in 1958.[[cite:" + _K + "hen]]",
    "One valley never let the Old New Year go. Cwm Gwaun, the deep wooded valley of the River Gwaun running down to Fishguard in Pembrokeshire, still keeps Hen Galan on 13 January. The people of Pont-faen and Llanychâr count it as the true New Year, and on that day the children have a day off school and go from house to house singing calennig.[[cite:" + _K + "pcw]] Owen noted that the feasting of Hen Galan was still kept in the valley in 1951, and it is kept there still.[[cite:" + _K + "hen," + _K + "pcw]]",
    "!! anci-carn-ingli",
    "The children of the valley go round the farms and houses singing in Cymraeg, and they are given money and sweets where once they were given food.[[cite:" + _K + "aber]] In January 2010 they kept the custom through snowdrifts.[[cite:" + _K + "pcw]] The Dyffryn Arms, the old inn of the valley, has long been the place where the community gathers on the day.[[cite:" + _K + "nat]] Here, at least, the year still turns in the old Welsh way.",
    "## The Wren on Twelfth Night",
    "The season of the New Year ended on Twelfth Night, and in Pembrokeshire and many other parts of Wales it ended with the strangest and most beautiful custom of all, the wren in its house. Edward Lhuyd, the great scholar of Wales, wrote in the years around 1700 that in Pembrokeshire it was the custom to carry a wren in a bier on Twelfth Night, borne by two or three young men, decked with ribbons, singing carols as they went.[[cite:" + _K + "wren]]",
    "The wren, the smallest of birds, was honoured in the songs as the king of all birds, and its little house was made with great care. Amgueddfa Cymru keeps one from Marloes in Pembrokeshire, made in 1869 by Richard Cobb, sexton of Marloes church, sixty years after he had made his first. The bird was laid in the decorated box, which rested on four poles, and four men carried it from house to house, pretending to groan under its enormous weight. At each door they sang verses as questions and answers, and they were invited in for refreshment.[[cite:" + _K + "wh]]",
    "The Marloes song began with a blessing on the house:",
    "> Joy, health, love and peace; we’re here in this place; / By your leave here we sing concerning our King. … / Now Christmas is past, Twelfth Day is the last. / To the old year adieu, great joy to the new. | The wren song, Marloes",
    "Songs of the wren procession were collected by the Welsh Folk Song Society at Llanrhaeadr-ym-Mochnant, Amlwch, Denbigh, Llwyngwril and in Llŷn, as well as across Pembrokeshire, so the custom was once kept far more widely in Wales than many realise.[[cite:" + _K + "wren]]",
    "## Calennig Today",
    "The calennig apple has mostly gone; it had become rare by the 1930s.[[cite:" + _K + "nat]] But the greeting and the gift have never gone. All over Wales on the first of January people still wish each other blwyddyn newydd dda, and in many places the children still knock on the doors of their grandparents and neighbours, sing their verse, and are given a coin or a sweet. Amgueddfa Cymru at St Fagans holds calennig workshops at the turn of the year, where children make the apples on their three sticks and learn the old songs.[[cite:" + _K + "mus2]]",
    "In the Gwaun Valley the whole custom lives on, on its own old day, and the children there still sing in Cymraeg at every door, as their great-grandparents did.",
    "Calennig is the kindest of all the Welsh customs. It turns the cold first morning of the year into a morning of visits, songs and small gifts. It teaches children that every door in the neighbourhood is a friendly door, and that a good wish is worth carrying through the dark. Next first of January, before noon, listen for a knock on the door and a song. Blwyddyn newydd dda i chi.",
    "## Reading More",
    "Trefor M. Owen’s Welsh Folk Customs (National Museum of Wales, 1959) is the standard account of the Welsh New Year, with the water, the calennig, Hen Galan and the wren. Amgueddfa Cymru’s blogs on calennig, Eryn White’s article on Hen Galan for Aberystwyth University, and the pages of People’s Collection Wales on Old Calan in the Gwaun Valley and on the Marloes wren house are free to read online.",
]

P_CY = [
    "Ar fore cyntaf y flwyddyn, ymhell cyn i’r oedolion godi, roedd plant Cymru allan yn y lonydd tywyll. Aent o ddrws i ddrws gydag afal addurnedig yn eu dwylo a chân ar eu gwefusau, gan ddymuno blwyddyn newydd dda i bob aelwyd, ac wrth bob drws caent rodd: ceiniog, tamaid o fara a chaws, teisen. Calennig oedd enw’r rhodd, ac mae’r arfer o hel calennig yn un o’r hynaf a’r hapusaf yng Nghymru.",
    "Dyma hanes Calan y Cymry: yr ymwelydd cyntaf a’r lwc a ddôi gydag ef, dŵr y Calan a ysgeintid ar doriad gwawr, afal y calennig ar ei dair ffon gyda’i glofs a’i fytholwyrdd, yr hen ganeuon a genid wrth y drws, yr Hen Galan yng Nghwm Gwaun, lle mae’r flwyddyn yn dal i ddechrau ar 13 Ionawr, a’r dryw a gerid o dŷ i dŷ. Rwy’n ei adrodd o Welsh Folk Customs Trefor M. Owen, o Amgueddfa Cymru yn Sain Ffagan, ac o’r bobl sy’n ei gadw o hyd.",
    "|| Beth | Calennig, rhodd y Calan, a gesglir gan blant o ddrws i ddrws",
    "|| Pryd | Dydd Calan, o doriad gwawr hyd hanner dydd",
    "|| Yr afal | Yn llawn clofs, ŷd neu geirch, sbrigyn bytholwyrdd ar ei ben, yn sefyll ar dair ffon",
    "|| Y cyfarchiad | ‘Blwyddyn newydd dda’",
    "|| Yr Hen Galan | 13 Ionawr, a gedwir o hyd yng Nghwm Gwaun, Sir Benfro",
    "|| Gydag ef | Dŵr y Calan ar doriad gwawr; y dryw a gerid yn ei dŷ ar Nos Ystwyll",
    "|| Sut y gwyddom | Wedi’i gofnodi: Welsh Folk Customs Owen (1959), Amgueddfa Cymru, Casgliad y Werin Cymru",
    "## Troad y Flwyddyn",
    "I’r Cymry gynt, roedd y Calan yn ŵyl fwy na Dydd Nadolig. Eglura Trefor M. Owen, a ysgrifennodd y llyfr safonol ar arferion gwerin Cymru i Amgueddfa Werin Cymru yn Sain Ffagan, pam. Roedd troad y flwyddyn yn adeg ddifrifol. Roedd yr hen flwyddyn ar ben ac ni ellid ei chael yn ôl, ac ni wyddai neb beth a ddygai’r newydd. Telid dyledion cyn diwedd y flwyddyn, fel na fyddai neb yn treulio’r flwyddyn newydd gyfan mewn dyled, ac ar Ddydd Calan ni fenthycid dim, dim hyd yn oed tân i gannwyll. Credid y byddech yn gwneud drwy’r flwyddyn yr hyn a wnaech ar y dydd cyntaf hwnnw, felly codech yn gynnar, er mwyn codi’n gynnar am ddeuddeng mis.[[cite:" + _K + "owen]]",
    "Roedd yr ymwelydd cyntaf yn y flwyddyn yn bwysig iawn, oherwydd ef neu hi a ddôi â lwc y flwyddyn i’r tŷ. Roedd gan bob ardal ei rheolau ei hun. Mewn rhannau o Geredigion roedd yn lwcus i fenyw weld dyn yn gyntaf. Yn ne Ceredigion a gogledd Sir Benfro yr enw oedd yn cyfrif: roedd Dafydd, Ifan, Siôn neu Siencyn wrth y drws yn fendith, ac felly, os rhaid oedd iddi fod yn fenyw, Siân, Sioned, Mair neu Margred. Ym Mhentywyn yn Sir Gaerfyrddin roedd llythyren gyntaf enw’r ymwelydd yn rhagfynegi’r flwyddyn: H am hapusrwydd, J am ‘joy’, llawenydd, a K am gyfoeth.[[cite:" + _K + "owen]]",
    "Eto nid difrifol yn unig oedd y dydd. Gwelodd Owen fod y bobl yn wynebu ansicrwydd y flwyddyn newydd yn gynnes, drwy ddymuno’n dda i’w gilydd a rhoi rhoddion.[[cite:" + _K + "owen]] O’r dymuniad hwnnw y tarddodd dau arfer hyfrytaf Calan y Cymry: y dŵr a’r calennig.",
    "## Dŵr y Calan",
    "Yn oriau mân bore Calan, tua thri neu bedwar o’r gloch, cychwynnai tyrfaoedd o fechgyn gyda llestr o ddŵr oer wedi’i godi’n ffres o’r ffynnon a sbrigyn o focs, celyn, myrtwydd neu ryw fytholwyrdd arall. Aent o dŷ i dŷ, ac â’r sbrigyn ysgeintient ddwylo ac wynebau pawb a gyfarfyddent. Ym mhob tŷ y caent fynd i mewn iddo ysgeintient bob ystafell, gan ddymuno blwyddyn newydd dda i’r teulu, a oedd yn aml yn dal yn eu gwelyau, a lle na allent fynd i mewn ysgeintient y drws. Am hyn caent geiniog neu ddwy.[[cite:" + _K + "water]]",
    "Cedwid yr arfer yn anad dim yn Sir Benfro. Ym Mhentywyn yn Sir Gaerfyrddin fe’i gwneid ar yr Hen Galan, a gofynnai teuluoedd gorau’r lle amdano wrth ei enw: ‘Bring us New Year’s water.’ Rhoddent i’r cludwr bum swllt neu hanner coron. Wrth ysgeintio canai’r bobl ifanc hen gân Saesneg:",
    "> Here we bring new water from the well so clear, / For to worship God with, this Happy New Year; … / Open you the east door, and let the new year in. | Cân dŵr y Calan, Sir Benfro",
    "Roedd yr arfer wedi pylu erbyn tua 1900, ond nid ym mhobman: mor ddiweddar ag 1913 roedd mamau Cydweli yn dal i ysgeintio dŵr ffres â sbrigyn o focs ar wynebau eu plant cwsg. Ar ffin Sir Gaerfyrddin a Sir Benfro, yn Llanfyrnach ac Eglwys Fair a Churig, fe’i gelwid yn ddŵr newydd.[[cite:" + _K + "water]] Ceidw Amgueddfa Cymru ffotograff o ferched yn Ninbych-y-pysgod yn cadw arfer dŵr y Calan yn 1928.[[cite:" + _K + "mus1]]",
    "!! buil-tenby",
    "## Hel Calennig",
    "Pan godai’r haul, tro’r plant oedd hi. Ystyr calennig yw rhodd y Calan; daw’r gair o Calan, dydd cyntaf y mis, a Dydd Calan yw dydd cyntaf y flwyddyn. Dechreuai’r casglu’n gynnar a pharhau hyd hanner dydd, a dim munud yn hwy.[[cite:" + _K + "cal," + _K + "mus2]] Gellid troi ymaith â chydwybod glir blentyn a ddôi i guro yn y prynhawn, oherwydd roedd y calennig ar ben am y flwyddyn.[[cite:" + _K + "aber]]",
    "Âi’r plant yn grwpiau bach drwy’r gymdogaeth, o fferm i fferm ac o dŷ i dŷ, a chariaent arwydd y dydd gyda hwy: afal y calennig. Mae hanes a gyhoeddwyd yn 1819 yn ei ddisgrifio’n dda:",
    "> New Year is marked by all the children in the neighbourhood forming themselves in little groups and carrying from house to house their congratulations and good wishes for the health and prosperity during the ensuing year, which are symbolized by each bearing in his hand an apple stuck full of corn, variously coloured and decorated with a sprig of some evergreen, three short skewers serve as supports to the apple when not held in the hand, and a fourth serves to hold it by. | Hanes o Forgannwg, 1819",
    "Mae disgrifiadau diweddarach yn gwneud yr afal yn fwy crand eto. Fe’i brithid â cheirch a rhesins a’i bowdro â blawd gwenith, cyffwrdd â’i fannau uchaf â deilen aur, gosod sbrigau o focs a rhosmari yn ei ben, a chlipio cnau cyll hanner-hollt wrth flaenau’r dail. Mewn rhai ardaloedd defnyddid oren yn ei le.[[cite:" + _K + "cal]] Disgrifia Amgueddfa Cymru’r afal â thair ffon drwyddo wedi’i harddu â sbrigyn o focs a chnau cyll, a gariai’r plant yn gludwyr lwc dda, ac mewn llawer cartref fe’i brithid drosto â chlofs, gyda rhuban neu ddau hefyd.[[cite:" + _K + "mus1," + _K + "nat]]",
    "Roedd pob rhan o’r afal yn cario dymuniad am y flwyddyn i ddod. Soniai’r ffrwyth am ddigonedd, yr ŷd a’r ceirch am gynhaeaf da, y bytholwyrdd am fywyd sy’n para drwy’r gaeaf, yr aur am gyfoeth i ddod. Cafodd Owen yr afal addurnedig wedi’i gofnodi yn Sir Fynwy, Morgannwg a Sir Gaerfyrddin, hen dde-ddwyrain a de-orllewin Cymru.[[cite:" + _K + "cal]]",
    "!! place-stfagans",
    "## Y Caneuon wrth y Drws",
    "Wrth bob drws canai’r plant. Roedd y penillion yn fyr ac yn llon, ac nid oeddent yn cuddio pam y daethai’r cantorion. Canai plant yng Ngheredigion a Sir Benfro, yn cario cwd i’r rhoddion, hwn:",
    "> Mi godais heddiw maes o’m tŷ / A’m cwd a’m pastwn gyda mi, / A dyma’m neges ar eich traws, / Sef llanw’m cwd â bara a chaws. | Pennill calennig, Ceredigion a Sir Benfro",
    "Yng ngogledd Ceredigion tua 1900 gofynnai’r plant am arian yn hytrach:",
    "> Mi godais yn fore, mi gerddais yn ffyrnig / At dŷ Mr. … i ’mofyn am g’lennig. / Os clywch ar eich calon roi swllt neu chwecheiniog, / Blwyddyn newydd dda am ddimai neu geiniog. | Pennill calennig, gogledd Ceredigion",
    "Gofynnent am swllt neu chwecheiniog, a chynnig blwyddyn newydd dda am ddimai neu geiniog.[[cite:" + _K + "cal]] Rhoddid enw perchennog y tŷ yn y bwlch, a gallai plentyn digywilydd ei ganu’n uwch wrth dŷ y gwyddid ei fod yn hael.",
    "Roedd gan bob pentref ei eiriau ei hun. Recordiodd Amgueddfa Cymru Selina Griffiths o Ddinas, ger Abergwaun, yn canu’r pennill a ddysgasai’n blentyn yn y 1880au, ac mae’n cadw ffotograff o ddau fachgen allan yn hel calennig yn Llangynwyd ym Morgannwg ym mlynyddoedd cyntaf yr ugeinfed ganrif.[[cite:" + _K + "mus1]] Yng Nghwm Gwaun mae un pennill yn rhybuddio y gadewir tŷ na fyn agor ei ddrws yn llond y tŷ o fwg am y flwyddyn.[[cite:" + _K + "aber]] Ac wrth bob drws gorffennai’r gân â’r cyfarchiad a glywir o hyd ledled Cymru ar y cyntaf o Ionawr: blwyddyn newydd dda.",
    "## Yr Hen Galan yng Nghwm Gwaun",
    "Yn 1752 newidiodd Prydain ei chalendr i gyd-fynd â gweddill Ewrop. I ddal i fyny, gollyngwyd un diwrnod ar ddeg o’r flwyddyn: dilynwyd yr ail o Fedi ar unwaith gan y pedwerydd ar ddeg. Ar yr un pryd symudodd dechrau swyddogol y flwyddyn o 25 Mawrth i 1 Ionawr.[[cite:" + _K + "aber]] Ni fu llawer yng Nghymru’n fodlon colli un diwrnod ar ddeg, ac am genedlaethau daliasant i gadw dyddiau mawr y flwyddyn yn ôl yr hen galendr. Syrthiai’r hen Ddydd Calan, yr Hen Galan, Dydd Calan Hen, ym mis Ionawr, rai dyddiau ar ôl y newydd.",
    "Canfu Owen i lawer o wledda’r Calan symud i’r Hen Galan. Yn Sir Gaerfyrddin cynhaliai ffermwyr wledd ar yr Hen Galan i bawb a’u helpasai adeg y cynhaeaf. Byddai ‘bara a diod’ yn barod erbyn un ar ddeg y bore, y gwyddau a’r pwdin erbyn un neu ddau, ac erbyn yr hwyr eisteddai pawb o gwmpas y tân yn adrodd straeon a chanu penillion, weithiau i’r delyn.[[cite:" + _K + "hen]] Yn Llandysul ar lan Teifi, chwaraeid gêm bêl-droed wyllt ar yr Hen Galan rhwng eglwysi plwyf Llandysul a Llanwenog, wyth milltir ar wahân, nes i’r ficer, Enoch James, sefydlu gŵyl Ysgolion Sul ar yr un dydd yn 1833, Gŵyl Ysgolion Calan Hen, a enillodd y bobl ac a gynhelid o hyd, gyda thair ar ddeg o Ysgolion Sul yn cymryd rhan, yn 1958.[[cite:" + _K + "hen]]",
    "Ni ollyngodd un cwm yr Hen Galan erioed. Mae Cwm Gwaun, dyffryn coediog dwfn Afon Gwaun sy’n rhedeg i lawr i Abergwaun yn Sir Benfro, yn dal i gadw’r Hen Galan ar 13 Ionawr. Mae pobl Pont-faen a Llanychâr yn ei chyfrif yn wir Galan, ac ar y dydd hwnnw caiff y plant ddiwrnod o’r ysgol ac ânt o dŷ i dŷ yn canu calennig.[[cite:" + _K + "pcw]] Nododd Owen fod gwledda’r Hen Galan yn dal i gael ei gadw yn y cwm yn 1951, ac fe’i cedwir yno o hyd.[[cite:" + _K + "hen," + _K + "pcw]]",
    "!! anci-carn-ingli",
    "Â plant y cwm o gwmpas y ffermydd a’r tai yn canu yn Gymraeg, a chânt arian a losin lle caent fwyd gynt.[[cite:" + _K + "aber]] Ym mis Ionawr 2010 cadwasant yr arfer drwy luwchfeydd eira.[[cite:" + _K + "pcw]] Bu’r Dyffryn Arms, hen dafarn y cwm, ers tro yn fan lle mae’r gymuned yn ymgynnull ar y dydd.[[cite:" + _K + "nat]] Yma, o leiaf, mae’r flwyddyn yn dal i droi yn yr hen ffordd Gymreig.",
    "## Y Dryw ar Nos Ystwyll",
    "Daeth tymor y Calan i ben ar Nos Ystwyll, ac yn Sir Benfro a llawer rhan arall o Gymru daeth i ben gyda’r arfer rhyfeddaf a harddaf oll, y dryw yn ei dŷ. Ysgrifennodd Edward Lhuyd, ysgolhaig mawr Cymru, yn y blynyddoedd tua 1700 mai’r arfer yn Sir Benfro oedd cario dryw mewn elor ar Nos Ystwyll, a gludid gan ddau neu dri o wŷr ifanc, wedi’i haddurno â rhubanau, gan ganu carolau wrth fynd.[[cite:" + _K + "wren]]",
    "Anrhydeddid y dryw, y lleiaf o’r adar, yn y caneuon fel brenin yr holl adar, a gwneid ei dŷ bach yn ofalus iawn. Ceidw Amgueddfa Cymru un o Farloes yn Sir Benfro, a wnaed yn 1869 gan Richard Cobb, clochydd eglwys Marloes, drigain mlynedd wedi iddo wneud ei un cyntaf. Gosodid yr aderyn yn y blwch addurnedig, a orffwysai ar bedwar polyn, a chariai pedwar dyn ef o dŷ i dŷ, gan gymryd arnynt duchan dan ei bwysau anferth. Wrth bob drws canent benillion fel holi ac ateb, a chaent wahoddiad i mewn am luniaeth.[[cite:" + _K + "wh]]",
    "Dechreuai cân Marloes â bendith ar y tŷ:",
    "> Joy, health, love and peace; we’re here in this place; / By your leave here we sing concerning our King. … / Now Christmas is past, Twelfth Day is the last. / To the old year adieu, great joy to the new. | Cân y dryw, Marloes",
    "Casglwyd caneuon gorymdaith y dryw gan Gymdeithas Alawon Gwerin Cymru yn Llanrhaeadr-ym-Mochnant, Amlwch, Dinbych, Llwyngwril ac yn Llŷn, yn ogystal â ledled Sir Benfro, felly cedwid yr arfer unwaith yn llawer ehangach yng Nghymru nag a sylweddola llawer.[[cite:" + _K + "wren]]",
    "## Calennig Heddiw",
    "Mae afal y calennig wedi mynd fwy neu lai; roedd wedi mynd yn brin erbyn y 1930au.[[cite:" + _K + "nat]] Ond nid aeth y cyfarchiad na’r rhodd erioed. Ledled Cymru ar y cyntaf o Ionawr mae pobl yn dal i ddymuno blwyddyn newydd dda i’w gilydd, ac mewn llawer lle mae’r plant yn dal i guro ar ddrysau eu neiniau a’u teidiau a’u cymdogion, canu eu pennill, a chael darn arian neu losin. Cynhalia Amgueddfa Cymru yn Sain Ffagan weithdai calennig ar droad y flwyddyn, lle mae plant yn gwneud yr afalau ar eu tair ffon ac yn dysgu’r hen ganeuon.[[cite:" + _K + "mus2]]",
    "Yng Nghwm Gwaun mae’r arfer cyfan yn fyw, ar ei hen ddydd ei hun, ac mae’r plant yno’n dal i ganu yn Gymraeg wrth bob drws, fel y gwnâi eu hen deidiau a’u hen neiniau.",
    "Calennig yw’r caredicaf o holl arferion Cymru. Mae’n troi bore cyntaf oer y flwyddyn yn fore o ymweliadau, caneuon a rhoddion bach. Mae’n dysgu i blant fod pob drws yn y gymdogaeth yn ddrws cyfeillgar, a bod dymuniad da yn werth ei gario drwy’r tywyllwch. Y cyntaf o Ionawr nesaf, cyn hanner dydd, gwrandewch am gnoc ar y drws a chân. Blwyddyn newydd dda i chi.",
    "## Darllen Rhagor",
    "Welsh Folk Customs Trefor M. Owen (Amgueddfa Genedlaethol Cymru, 1959) yw’r hanes safonol am Galan y Cymry, gyda’r dŵr, y calennig, yr Hen Galan a’r dryw. Mae blogiau Amgueddfa Cymru am galennig, erthygl Eryn White am yr Hen Galan i Brifysgol Aberystwyth, a thudalennau Casgliad y Werin Cymru am yr Hen Galan yng Nghwm Gwaun ac am dŷ dryw Marloes i’w darllen am ddim ar-lein.",
]

STORY = dict(id="calennig", era="revival", art="book", mins=10, figs={},
  people=[],
  places=["stfagans"],
  links=[("story-mothering-sunday-wales.html", "Mothering Sunday in Wales", "Sul y Mamau yng Nghymru"),
         ("story-deck-the-halls-nos-galan.html", "Deck the Halls and the tune Nos Galan", "Deck the Halls a’r alaw Nos Galan"),
         ("story-nos-galan-races.html", "The Nos Galan races", "Rasys Nos Galan"),
         ("place-stfagans.html", "St Fagans", "Sain Ffagan"),
         ("story-cottages.html", "Welsh cottages", "Bythynnod Cymru"),
         ("story-welsh-longhouse.html", "The Welsh longhouse", "Y tŷ hir Cymreig"),
         ("story-chapels.html", "The chapels", "Y capeli"),
         ("place-fishguard.html", "Fishguard", "Abergwaun")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The Welsh New Year: the first visitor, New Year’s water at dawn, children gathering calennig before noon with the decorated apple and the old songs, Hen Galan still kept on 13 January in Cwm Gwaun, and the wren carried in its house on Twelfth Night.",
  sumCy="Calan y Cymry: yr ymwelydd cyntaf, dŵr y Calan ar doriad gwawr, plant yn hel calennig cyn hanner dydd gyda’r afal addurnedig a’r hen ganeuon, yr Hen Galan a gedwir o hyd ar 13 Ionawr yng Nghwm Gwaun, a’r dryw a gerid yn ei dŷ ar Nos Ystwyll.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "calennig": dict(cy_slug="calennig", picture="c:Cwm Gwaun, from above Cwm Bach - geograph.org.uk - 2979964.jpg",
        related=["cottages", "welsh-longhouse", "the-welsh-harp"],
        subjects=[], dwb=[],
        refs=[(_B, "Trefor M. Owen", "Welsh Folk Customs", "National Museum of Wales, Cardiff, 1959",
               "The standard account of the Welsh year: New Year’s water, calennig, Hen Galan and the wren.",
               "Yr hanes safonol am flwyddyn y Cymry: dŵr y Calan, calennig, yr Hen Galan a’r dryw.", _OWEN),
              (_W, "Amgueddfa Cymru", "New Year Traditions: Collecting Calennig", "blog",
               "The calennig apple, the verses and the old photographs.", "Afal y calennig, y penillion a’r hen ffotograffau.", _MUS1),
              (_W, "Eryn White", "Hen Galan: why one Welsh community celebrates the new year on January 14", "Aberystwyth University, 2023",
               "Why Cwm Gwaun keeps the old calendar, and how calennig is gathered there.",
               "Pam y ceidw Cwm Gwaun yr hen galendr, a sut yr helir calennig yno.", _ABER),
              (_W, "People’s Collection Wales", "Old Calan, Gwaun Valley", "online",
               "Hen Galan on 13 January in Pont-faen and Llanychâr.", "Yr Hen Galan ar 13 Ionawr ym Mhont-faen a Llanychâr.", _PCW),
              (_W, "People’s Collection Wales", "Wren house, Marloes, 1869", "online",
               "The wren house made by Richard Cobb and the custom it served.", "Y tŷ dryw a wnaed gan Richard Cobb a’r arfer y’i defnyddid ar ei gyfer.", _WREN)]),
}
