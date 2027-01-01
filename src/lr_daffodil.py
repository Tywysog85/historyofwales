"""The Daffodil: Peter's Leek, the Golden Flower of Wales, a ten-minute long read
(story-the-daffodil.html, /en/long-reads/the-daffodil, /cy/erthyglau/y-genhinen-bedr).
One of the new long reads for the symbols whose cards had no page (src/kings_before_rome.py reads lr_*.py), 3 December 2026.

Read for this page: Amgueddfa Cymru, National emblems (FAQ) (the daffodil's rise in the 19th century, Lloyd George
and the 1911 investiture); Marie Trevelyan, Folk-Lore and Folk-Stories of Wales (1909) (the leek of St Peter,
Croeso'r Gwanwyn, St Non, babies' bells, the first daffodil), quoted; Trefor M. Owen, Welsh Folk Customs (1959)
(Sul y Blodau; Charles Redwood's account of 1839, quoted); Dictionary of Welsh Biography on Nansi Richards and
royal.uk on the Royal Harpist (1911); the National Botanic Garden of Wales and the RHS on the Tenby daffodil;
gov.uk (2019) and Aberystwyth University on galantamine from Welsh upland daffodils.
House rules (EDITORIAL.md): proud; voice "I"; tradition told as tradition; nothing unkind.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_MUS = "https://museum.wales/articles/1182/National-emblems-FAQ"
_TREV = "https://archive.org/details/afl2317.0001.001.umich.edu"
_OWEN = "https://archive.org/details/welshfolkcustoms00owen"
_NANSI = "https://biography.wales/article/s10-RICH-NAN-1888"
_ROY = "https://www.royal.uk/news-and-activity/2019-07-02/alis-huws-becomes-the-new-official-harpist-to-hrh-the-prince-of-wales"
_BOT = "https://botanicgarden.wales/living-attractions/cenhinen-bedr-dinbych/"
_RHS = "https://www.rhs.org.uk/plants/98650/narcissus-obvallaris-(13)/details"
_GOV = "https://www.gov.uk/government/news/welsh-grown-daffodils-help-tackle-alzheimers"
_FC = "https://businesswales.gov.wales/farmingconnect/sites/farmingconnect/files/documents/yellow_gold_-_pwllpeiran_factsheets.pdf"
_ABER = "https://www.aber.ac.uk/en/rbi/research/150-research-innovation-stories/case-studies/prof-mariecia-fraser.html"

_K = "lr-daff-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("mus", "Amgueddfa Cymru, National emblems", "Amgueddfa Cymru, Arwyddluniau cenedlaethol",
         "National emblems (FAQ)", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Beside the ancient leek, the daffodil rose to national standing more recently: it became more and more popular in the 19th century, especially among women; David Lloyd George wore it on St David’s Day and in 1911 used it in the ceremonies for the investiture of the Prince of Wales at Caernarfon.",
         "Wrth ochr yr hen genhinen, cododd y genhinen Bedr i statws cenedlaethol yn fwy diweddar: daeth yn fwyfwy poblogaidd yn y 19eg ganrif, yn enwedig ymhlith merched; gwisgai David Lloyd George hi ar Ddydd Gŵyl Dewi ac yn 1911 defnyddiodd hi yn seremonïau arwisgo Tywysog Cymru yng Nghaernarfon.",
         _MUS),
    _src("trev", "Trevelyan, Folk-Lore and Folk-Stories of Wales", "Trevelyan, Folk-Lore and Folk-Stories of Wales",
         "Folk-Lore and Folk-Stories of Wales", "Marie Trevelyan, London, Elliot Stock, 1909", "Marie Trevelyan, Llundain, Elliot Stock, 1909",
         "The daffodil is called in some places the leek of St Peter, the leek of the goslings and the leek of the spring, and ‘Croeso’r Gwanwyn’, the welcome of spring; St Non, mother of St David, was linked with the daffodil, the most prominent flower at the season of his birth on 1 March; in some parts of Wales daffodils are ‘babies’ bells’, heard only by infants; to find the first daffodil is lucky, for you will have more gold than silver that year.",
         "Gelwir y genhinen Bedr mewn rhai mannau yn genhinen Pedr, yn genhinen y cywion gwyddau ac yn genhinen y gwanwyn, ac yn ‘Croeso’r Gwanwyn’; cysylltid Non, mam Dewi Sant, â’r genhinen Bedr, y blodyn amlycaf yn nhymor ei eni ar 1 Mawrth; mewn rhai rhannau o Gymru ‘clychau babanod’ yw’r cennin Pedr, na chlyw neb ond babanod; mae cael hyd i’r genhinen Bedr gyntaf yn lwcus, gan y cewch fwy o aur nag o arian y flwyddyn honno.",
         _TREV),
    _src("owen", "Owen, Welsh Folk Customs", "Owen, Welsh Folk Customs",
         "Welsh Folk Customs", "Trefor M. Owen, National Museum of Wales, Cardiff, 1959 (in my own words)",
         "Trefor M. Owen, Amgueddfa Genedlaethol Cymru, Caerdydd, 1959 (yn fy ngeiriau fy hun)",
         "Sul y Blodau, Flowering Sunday, the Welsh name for Palm Sunday, found in Welsh literature as early as the fifteenth century, comes from the custom of decking graves with flowers; Charles Redwood (1839) saw the girls of a Vale of Glamorgan village bring baskets of crocuses, daffodils and primroses to the graves; by the late nineteenth century thousands visited the cemeteries of south Wales on that day.",
         "Daw Sul y Blodau, yr enw Cymraeg ar Sul y Palmwydd, a geir mewn llenyddiaeth Gymraeg mor gynnar â’r bymthegfed ganrif, o’r arfer o addurno beddau â blodau; gwelodd Charles Redwood (1839) ferched pentref ym Mro Morgannwg yn dod â basgedi o saffrwm, cennin Pedr a briallu at y beddau; erbyn diwedd y bedwaredd ganrif ar bymtheg ymwelai miloedd â mynwentydd de Cymru ar y dydd hwnnw.",
         _OWEN),
    _src("nansi", "DWB, Nansi Richards", "Y Bywgraffiadur, Nansi Richards",
         "JONES, NANSI RICHARDS (‘Telynores Maldwyn’) (1888–1979), harpist", "Nia Gwyn Evans, Dictionary of Welsh Biography",
         "Nia Gwyn Evans, Y Bywgraffiadur Cymreig",
         "In 1911 Nansi Richards played for the royal family at Plas Machynlleth during the investiture of the Prince of Wales, and so could call herself the Royal Harpist.",
         "Yn 1911 canodd Nansi Richards y delyn i’r teulu brenhinol ym Mhlas Machynlleth adeg arwisgo Tywysog Cymru, ac felly gallai ei galw ei hun yn Delynores Frenhinol.",
         _NANSI),
    _src("roy", "royal.uk, the Official Harpist", "royal.uk, y Telynor Swyddogol",
         "Alis Huws becomes the new Official Harpist to HRH The Prince of Wales", "The Royal Household, 2019", "Yr Aelwyd Frenhinol, 2019",
         "Nansi Richards was appointed Royal Harpist to the Prince of Wales at his investiture in 1911.",
         "Penodwyd Nansi Richards yn Delynores Frenhinol i Dywysog Cymru adeg ei arwisgo yn 1911.",
         _ROY),
    _src("bot", "National Botanic Garden of Wales, Tenby daffodil", "Gardd Fotaneg Genedlaethol Cymru, Cenhinen Bedr Dinbych-y-pysgod",
         "Tenby Daffodil (Narcissus obvallaris)", "National Botanic Garden of Wales", "Gardd Fotaneg Genedlaethol Cymru",
         "The Tenby daffodil has pale yellow petals and a darker trumpet, with long, narrow, greyish leaves; Victorian demand for garden plants in the late nineteenth century saw the wild bulbs dug up across Wales until it was nearly lost; it grows today in the garden’s Springwoods.",
         "Mae gan Genhinen Bedr Dinbych-y-pysgod betalau melyn golau ac utgorn tywyllach, a dail hir, cul, llwydaidd; arweiniodd galw Fictoraidd am blanhigion gardd ar ddiwedd y bedwaredd ganrif ar bymtheg at godi’r bylbiau gwyllt ledled Cymru nes iddi bron â diflannu; mae’n tyfu heddiw yng Nghoedydd y Gwanwyn yn yr ardd.",
         _BOT),
    _src("rhs", "RHS, Narcissus obvallaris", "RHS, Narcissus obvallaris",
         "Narcissus obvallaris, Tenby daffodil", "Royal Horticultural Society", "y Gymdeithas Arddwriaethol Frenhinol",
         "A daffodil up to 30 cm tall with solitary bright yellow flowers opening in early spring and blue-green, strap-shaped leaves; its range is given as Wales, in Pembrokeshire, Carmarthenshire and Cardiganshire.",
         "Cenhinen Bedr hyd at 30 cm o daldra gyda blodau melyn llachar unigol sy’n agor yn gynnar yn y gwanwyn a dail glaswyrdd fel strapiau; rhoddir ei thiriogaeth fel Cymru, yn Sir Benfro, Sir Gaerfyrddin a Cheredigion.",
         _RHS),
    _src("gov", "gov.uk, Welsh-grown daffodils", "gov.uk, cennin Pedr o Gymru",
         "Welsh-grown daffodils help tackle Alzheimer’s", "UK Government press release, 15 April 2019", "Datganiad i’r wasg Llywodraeth y DU, 15 Ebrill 2019",
         "Agroceutical Products, a Powys company owned by the former sheep farmer Kevin Stephens and set up in 2012, grows daffodils about 1,000 feet up in the Black Mountains, where they yield more galantamine; a team of five produces 20 kilos a year, helping over 9,000 Alzheimer’s patients, sold to drug makers in the United States and Canada.",
         "Mae Agroceutical Products, cwmni o Bowys a sefydlwyd yn 2012 ac sy’n eiddo i’r cyn-ffermwr defaid Kevin Stephens, yn tyfu cennin Pedr tua 1,000 o droedfeddi i fyny yn y Mynyddoedd Duon, lle maent yn rhoi mwy o galantamin; mae tîm o bump yn cynhyrchu 20 cilo’r flwyddyn, gan helpu dros 9,000 o gleifion Alzheimer, a’i werthu i wneuthurwyr cyffuriau yn yr Unol Daleithiau a Chanada.",
         _GOV),
    _src("aber", "Aberystwyth University, Yellow Gold", "Prifysgol Aberystwyth, Aur Melyn",
         "Yellow Gold: daffodil-derived galanthamine production in the uplands", "Aberystwyth University, Prof. Mariecia Fraser", "Prifysgol Aberystwyth, yr Athro Mariecia Fraser",
         "Galantamine has been an approved treatment for Alzheimer’s disease since 1998, and daffodils are the only economically viable source of it in the world; at Pwllpeiran, Aberystwyth University tested sowing daffodils into upland pasture and harvesting them in spring, with Harper Adams University and Agroceutical Products, funded by Innovate UK.",
         "Mae galantamin wedi bod yn driniaeth gymeradwy at glefyd Alzheimer er 1998, a chennin Pedr yw’r unig ffynhonnell economaidd ohono yn y byd; ym Mhwllpeiran profodd Prifysgol Aberystwyth hau cennin Pedr i borfa’r ucheldir a’u cynaeafu yn y gwanwyn, gyda Phrifysgol Harper Adams ac Agroceutical Products, wedi’i ariannu gan Innovate UK.",
         _ABER),
    _src("fc", "Farming Connect, Yellow Gold project sheet", "Cyswllt Ffermio, taflen prosiect Aur Melyn",
         "Yellow Gold: daffodil-derived galanthamine production in the uplands, project information sheet", "Pwllpeiran, Aberystwyth University, for Farming Connect", "Pwllpeiran, Prifysgol Aberystwyth, i Cyswllt Ffermio",
         "The hard conditions of the uplands seem to give daffodils a higher yield of galanthamine than in the lowlands; the project tested machines for planting bulbs under grass and harvesting the green daffodil, and early results showed that daffodils in grazed pasture do not affect the growth of the lambs.",
         "Ymddengys fod amodau caled yr ucheldir yn rhoi mwy o galanthamin i gennin Pedr nag yn yr iseldir; profodd y prosiect beiriannau i blannu bylbiau dan borfa a chynaeafu’r genhinen Bedr werdd, a dangosodd y canlyniadau cyntaf nad yw cennin Pedr mewn porfa bori yn effeithio ar dyfiant yr ŵyn.",
         _FC),
])

TITLE = "The Daffodil: Peter’s Leek, the Golden Flower of Wales"
TITLE_CY = "Y Genhinen Bedr: Blodyn Aur Cymru"

P_EN = [
    "Every spring, as the long Welsh winter loosens its hold, the banks and verges, churchyards and gardens of Wales turn gold. The daffodil opens just in time for the first of March, and on St David’s Day it is worn on coats and carried in baskets beside the old green leek. Today it is as much the flower of Wales as the leek is its emblem, and in Cymraeg (Welsh) the two share a name.",
    "This is the story of the cenhinen Bedr, Peter’s leek: how the Cymry (the Welsh) named it, the old beliefs that gathered round it, the wild Tenby daffodil of the west, the day in 1911 when David Lloyd George set it before the world at Caernarfon, and the golden fields high in the Black Mountains where Welsh daffodils are grown today to help the sick.",
    "|| What | The daffodil, cenhinen Bedr in Cymraeg, the national flower of Wales",
    "|| The name | Cenhinen Bedr, ‘Peter’s leek’; also Croeso’r Gwanwyn, ‘the welcome of spring’",
    "|| When it is worn | 1 March, Dydd Gŵyl Dewi, St David’s Day",
    "|| Wild Welsh kind | The Tenby daffodil, Narcissus obvallaris, of Pembrokeshire, Carmarthenshire and Cardiganshire",
    "|| Rose to national standing | In the nineteenth century, and above all with Lloyd George",
    "|| On the world stage | The investiture of the Prince of Wales at Caernarfon, 1911",
    "|| Today | Grown in the Black Mountains for galantamine, a medicine for Alzheimer’s disease",
    "|| How we know | Recorded: folk collections, museum and botanic records, government reports",
    "## Peter’s Leek",
    "The Cymry have always named the plants of their country with care, and the daffodil has more Welsh names than almost any other flower. The best known is cenhinen Bedr, Peter’s leek, in the plural cennin Pedr. It is easy to see why the old people called it a leek. Before it flowers, the daffodil sends up long, flat, blue-green leaves from a white bulb, and in the early weeks of the year a bed of young daffodils and a bed of leeks look very much alike.",
    "Marie Trevelyan, who gathered the folk beliefs of Wales and printed them in 1909, found many more names. In some places the daffodil was the leek of St Peter, in others the leek of the goslings, and in others again the leek of the spring. It was also called Croeso’r Gwanwyn, ‘the welcome of spring’.[[cite:" + _K + "trev]] Each name is a small poem. The plant was the green leek’s golden cousin, and the herald of the warm days to come.",
    "The old names do not say why the leek was given to Peter, and I leave the saint his flower. What is certain is that in Cymraeg the daffodil and the leek were joined by their names long before they were joined as emblems, and that when the Cymry looked for a flower to wear on the day of their saint, they found it already called a leek.",
    "## The Flower of St David’s Day",
    "The daffodil’s season is the season of St David. In most years the first flowers open in February and the hills and hedges are full of them by the first of March. Trevelyan was told that St Non, the mother of St David, was linked with the daffodil, which grew in great numbers in the Vale of Aeron, and that at the season of David’s birth on the first of March the daffodil would be the most prominent flower of all.[[cite:" + _K + "trev]] It is a lovely thought: the saint’s mother walking among the daffodils in the spring of the year her son was born.",
    "!! person-dewi-sant",
    "So the flower and the leek came to stand side by side on David’s day. Trevelyan set out the case for each. The leek, she wrote, had the support of the old warriors who wore it into battle; but at that time of year it was the daffodil that every eye would see first.[[cite:" + _K + "trev]] The Cymry have never had to choose. The leek is the emblem of courage, and the daffodil is the flower of welcome, and on the first of March the nation wears both.",
    "The old people of Wales had their own beliefs about the daffodil, gentle ones fitting a spring flower. In some parts of Wales, Trevelyan heard, daffodils were known as babies’ bells, and it was said that only infants and very young children could hear them ringing. To find the first daffodil of the year was very lucky, for it meant that you would have more gold than silver in the year ahead.[[cite:" + _K + "trev]] Many a child in Wales must have searched the hedges in February for that first golden bell.",
    "## Sul y Blodau",
    "Long before it became a national emblem, the daffodil had a place in the worship and the remembering of the Welsh people. The Welsh name for Palm Sunday is Sul y Blodau, Flowering Sunday, and Trefor M. Owen, the historian of Welsh folk customs, showed that the name is found in Welsh literature as early as the fifteenth century. It comes from the custom of decking the graves of the family with flowers, as Easter came near.[[cite:" + _K + "owen]] The custom was older and wider than one Sunday. Iolo Morganwg, in his list of the customs of Glamorgan, wrote that graves were dressed with flowers a month after a burial and again every Christmas, Easter and Whitsun, and as late as 1870 the people of Llansanffraid-ym-Mechain in Montgomeryshire still dressed the graves with flowers and evergreens on Easter Sunday.[[cite:" + _K + "owen]] In a land that honours its dead, the spring flowers were a gift of love, carried to the churchyard by every family.",
    "Charles Redwood, writing of a village in the Vale of Glamorgan in 1839, came upon the whole village in the churchyard on the eve of Easter, trimming the graves of their families with fresh turf and whitewashing the stones. The women planted rosemary and rue, and",
    "> the girls brought baskets of spring flowers, crocuses, daffodils, and primroses, which were placed in somewhat fantastic figures upon all the graves. | Charles Redwood, The Vale of Glamorgan, 1839",
    "By the end of the nineteenth century, Flowering Sunday had become one of the great days of the year in south Wales, when thousands of people came to the cemeteries of the towns and valleys with their flowers.[[cite:" + _K + "owen]] The daffodil, the brightest of the flowers that open in time for Palm Sunday, became a flower of love and memory as well as of welcome.",
    "## The Tenby Daffodil",
    "Wales has its own wild daffodil. The Tenby daffodil, which botanists call Narcissus obvallaris, is a small, upright plant up to about a foot tall, with a single bright flower on each stem, opening in early spring above blue-green, strap-shaped leaves.[[cite:" + _K + "rhs]] Its petals are pale yellow and its trumpet a deeper gold.[[cite:" + _K + "bot]] The Royal Horticultural Society gives its home as Wales: Pembrokeshire, Carmarthenshire and Cardiganshire.[[cite:" + _K + "rhs]]",
    "!! buil-tenby",
    "In the nineteenth century the Tenby daffodil grew so thickly in the fields around the old walled town in Pembrokeshire that it took the town’s name. But its beauty nearly cost it its life. The National Botanic Garden of Wales tells how the Victorian love of garden plants, late in the century, led to the wild bulbs being dug up across Wales, until the flower was nearly wiped out.[[cite:" + _K + "bot]]",
    "It was not lost. The Tenby daffodil came through, kept in gardens and on the banks of its own country, and today it grows again in the Springwoods of the National Botanic Garden of Wales in Carmarthenshire, where visitors can see it flowering in March.[[cite:" + _K + "bot]] Of all the daffodils in the world, it is the one that grew wild in Wales, and it is fitting that the national garden of Wales should keep it safe.",
    "## Lloyd George and Caernarfon, 1911",
    "The daffodil came into its own as a national emblem in the nineteenth century. Amgueddfa Cymru notes that it grew steadily more popular in that century, especially among the women of Wales, who wore it on the first of March.[[cite:" + _K + "mus]] The leek was the badge of soldiers and the tradition of battle; the daffodil was a flower that could be pinned to a dress or carried to chapel, and it spread from home to home.",
    "The man who set it before the whole world was David Lloyd George. Brought up at Llanystumdwy in Caernarfonshire, speaking Cymraeg as his first language, Member of Parliament for Caernarfon Boroughs and later Prime Minister, he wore the daffodil on St David’s Day.[[cite:" + _K + "mus]] He was the first Welshman to lead the government of the United Kingdom, and wherever he went, in London or abroad, he carried the speech, the hymns and the emblems of Wales with him. In 1911 he had his chance to make it the flower of a great national occasion.",
    "That year Prince Edward, the young son of King George V, was invested as Prince of Wales in a great ceremony at Caernarfon Castle. Lloyd George was Constable of the castle and the Member for the town, and he made sure that the day spoke of Wales. Amgueddfa Cymru records that he used the daffodil in the ceremonies of the investiture.[[cite:" + _K + "mus]] The golden flower of the Welsh spring was seen at the heart of a royal pageant, before the press of the world.",
    "!! place-caernarfon",
    "Wales put its music into the day as well as its flower. Lloyd George already knew the young harpist who would play for the royal party: while she studied in London she had played for him and his family at 10 Downing Street.[[cite:" + _K + "nansi]] Nansi Richards of Pen-y-bont-fawr in Montgomeryshire, the young triple harpist who had won the National Eisteddfod’s triple-harp competition three years running, played for the royal family at Plas Machynlleth after the investiture, and from that day she could call herself the Royal Harpist; the royal household still names her as harpist to the Prince of Wales from his investiture in 1911.[[cite:" + _K + "nansi," + _K + "roy]] From that summer on, the daffodil stood beside the leek as a sign of Wales in the eyes of the world.",
    "## Gold on the Mountain",
    "The newest chapter in the daffodil’s story has been written high in the hills of Powys. Daffodils hold a natural compound called galantamine, which has been an approved treatment for Alzheimer’s disease since 1998, and daffodils are the only source of it in the world that can be grown at a price that makes sense.[[cite:" + _K + "aber]]",
    "In the Black Mountains, about a thousand feet above the sea, a former sheep farmer named Kevin Stephens founded a company in 2012, Agroceutical Products, to grow daffodils for galantamine. The daffodils grown there, in the cold and the wind of the Welsh uplands, yield more galantamine than daffodils grown elsewhere. By 2019 his team of five was producing twenty kilos of galantamine a year, enough to help more than nine thousand people with Alzheimer’s disease, and selling it to the makers of medicines in the United States and Canada.[[cite:" + _K + "gov]]",
    "Scientists at Aberystwyth University joined the work at their upland farm at Pwllpeiran, testing how daffodils could be sown into the hill pastures of Wales and harvested in spring, with Harper Adams University and Agroceutical Products, in a project they called Yellow Gold.[[cite:" + _K + "aber]] The hard weather of the hills, it seems, is what makes the Welsh mountain daffodil so rich in galanthamine, the natural form of the medicine. The scientists tried out machines that could plant bulbs beneath the grass and cut the green daffodil in spring, and they kept sheep grazing on the same fields, to see whether a farm could raise both flowers and lambs. The first results showed that the daffodils did the lambs no harm at all.[[cite:" + _K + "fc]] So the hill farms of Wales, which have raised sheep for a thousand years, may yet raise a golden crop beside them. It is a story the old people who called the first daffodil a promise of gold would have understood. The flower of the Welsh spring, grown on Welsh hills, now brings help to families across the world.",
    "## The Daffodil Today",
    "On the first of March the daffodil is everywhere in Wales. It is pinned to school jumpers and coats, carried in baskets by children in Welsh costume, worn in buttonholes in offices and on the terraces at the rugby, and sold in great yellow bunches in every market. Florists and supermarkets fill with it in the week of St David, and gardens and roadsides blaze with it, from Anglesey to Gwent.",
    "It has a quieter life too, away from the parades. Daffodils grow in the old churchyards of Wales, where families planted them on the graves on Flowering Sunday generation after generation, and in spring they still come up round stones whose names the rain has worn away. They grow along the hedges of farms where a grandmother once planted a few bulbs by the gate, and on the banks of lanes where no one now remembers who set them. Each spring they mark the same places, like a memory that will not fade. A walk through any Welsh village in March will show you how deeply the flower has rooted itself in the land and in the people.",
    "The leek and the daffodil now stand together, and I think that is as it should be. The leek is older, and it carries the memory of battle and of the Tudor court and of the Welsh Guards on the Somme. The daffodil is the flower of spring, of welcome, of the graves of the family on Flowering Sunday, of the wild gold of the Tenby fields and of the investiture at Caernarfon. One is the badge of courage, the other of hope.",
    "When I see the first daffodils on the bank by the road each February, I think of Trevelyan’s babies’ bells, ringing for those too young to know what they mean, and of the old promise that whoever finds the first will have more gold than silver in the year to come. Peter’s leek has been golden for the Cymry for a very long time, and every spring it opens again for St David’s Day.",
    "## Reading More",
    "Marie Trevelyan’s Folk-Lore and Folk-Stories of Wales (1909) gathers the old Welsh names and beliefs about the daffodil, and is free to read online. Trefor M. Owen’s Welsh Folk Customs (1959) tells the story of Sul y Blodau. Amgueddfa Cymru’s page on the national emblems gives the daffodil’s rise beside the leek and Lloyd George’s part, the Dictionary of Welsh Biography tells the life of Nansi Richards, and the National Botanic Garden of Wales and the Royal Horticultural Society describe the Tenby daffodil.",
]

P_CY = [
    "Bob gwanwyn, wrth i’r gaeaf hir Cymreig lacio’i afael, try cloddiau a gorymylon, mynwentydd a gerddi Cymru yn aur. Mae’r genhinen Bedr yn agor mewn pryd ar gyfer y cyntaf o Fawrth, ac ar Ddydd Gŵyl Dewi fe’i gwisgir ar gotiau a’i chario mewn basgedi wrth ochr yr hen genhinen werdd. Heddiw mae hi’n gymaint o flodyn Cymru ag yw’r genhinen yn arwyddlun iddi, ac yn Gymraeg mae’r ddwy yn rhannu enw.",
    "Dyma hanes y genhinen Bedr: sut y’i henwyd gan y Cymry, yr hen goelion a gasglodd o’i chwmpas, cenhinen Bedr wyllt Dinbych-y-pysgod yn y gorllewin, y dydd yn 1911 pan osododd David Lloyd George hi gerbron y byd yng Nghaernarfon, a’r caeau euraid yn uchel yn y Mynyddoedd Duon lle tyfir cennin Pedr Cymreig heddiw i helpu’r cleifion.",
    "|| Beth | Y genhinen Bedr, blodyn cenedlaethol Cymru",
    "|| Yr enw | Cenhinen Bedr; hefyd Croeso’r Gwanwyn",
    "|| Pryd y’i gwisgir | 1 Mawrth, Dydd Gŵyl Dewi",
    "|| Y math gwyllt Cymreig | Cenhinen Bedr Dinbych-y-pysgod, Narcissus obvallaris, o Sir Benfro, Sir Gaerfyrddin a Cheredigion",
    "|| Codi’n arwydd cenedlaethol | Yn y bedwaredd ganrif ar bymtheg, ac yn anad dim gyda Lloyd George",
    "|| Ar lwyfan y byd | Arwisgo Tywysog Cymru yng Nghaernarfon, 1911",
    "|| Heddiw | Fe’i tyfir yn y Mynyddoedd Duon am galantamin, meddyginiaeth at glefyd Alzheimer",
    "|| Sut y gwyddom | Wedi’i gofnodi: casgliadau gwerin, cofnodion amgueddfa a gardd fotaneg, adroddiadau llywodraeth",
    "## Cenhinen Pedr",
    "Bu’r Cymry erioed yn enwi planhigion eu gwlad yn ofalus, ac mae gan y genhinen Bedr fwy o enwau Cymraeg na bron unrhyw flodyn arall. Yr enwocaf yw cenhinen Bedr, a cennin Pedr yn y lluosog. Hawdd gweld pam y galwai’r hen bobl hi’n genhinen. Cyn blodeuo mae’r genhinen Bedr yn gyrru dail hir, gwastad, glaswyrdd i fyny o fwlb gwyn, ac yn wythnosau cynnar y flwyddyn mae gwely o gennin Pedr ifanc a gwely o gennin yn edrych yn debyg iawn i’w gilydd.",
    "Canfu Marie Trevelyan, a gasglodd goelion gwerin Cymru a’u hargraffu yn 1909, lawer rhagor o enwau. Mewn rhai mannau cenhinen Pedr oedd hi, mewn eraill cenhinen y cywion gwyddau, ac mewn eraill eto cenhinen y gwanwyn. Fe’i gelwid hefyd yn Groeso’r Gwanwyn.[[cite:" + _K + "trev]] Mae pob enw’n gerdd fach. Roedd y planhigyn yn gefnder euraid i’r genhinen werdd, ac yn gennad y dyddiau cynnes i ddod.",
    "Nid yw’r hen enwau’n dweud pam y rhoddwyd y genhinen i Bedr, a gadawaf i’r sant ei flodyn. Yr hyn sy’n sicr yw bod y genhinen Bedr a’r genhinen wedi’u huno yn Gymraeg gan eu henwau ymhell cyn eu huno fel arwyddluniau, a phan chwiliodd y Cymry am flodyn i’w wisgo ar ddydd eu sant, iddynt ei gael wedi’i alw’n genhinen eisoes.",
    "## Blodyn Dydd Gŵyl Dewi",
    "Tymor y genhinen Bedr yw tymor Dewi Sant. Yn y rhan fwyaf o flynyddoedd mae’r blodau cyntaf yn agor ym mis Chwefror, ac mae’r bryniau a’r cloddiau’n llawn ohonynt erbyn y cyntaf o Fawrth. Dywedwyd wrth Trevelyan fod Non, mam Dewi Sant, yn gysylltiedig â’r genhinen Bedr, a dyfai’n niferus yn Nyffryn Aeron, ac mai’r genhinen Bedr fyddai’r blodyn amlycaf oll yn nhymor geni Dewi ar y cyntaf o Fawrth.[[cite:" + _K + "trev]] Mae’n syniad hyfryd: mam y sant yn cerdded ymhlith y cennin Pedr yng ngwanwyn y flwyddyn y ganed ei mab.",
    "!! person-dewi-sant",
    "Felly daeth y blodyn a’r genhinen i sefyll ochr yn ochr ar ddydd Dewi. Gosododd Trevelyan yr achos dros bob un. Roedd gan y genhinen, meddai, gefnogaeth yr hen ryfelwyr a’i gwisgai i frwydr; ond yr adeg honno o’r flwyddyn y genhinen Bedr a welai pob llygad gyntaf.[[cite:" + _K + "trev]] Ni fu raid i’r Cymry erioed ddewis. Y genhinen yw arwyddlun dewrder, a’r genhinen Bedr yw blodyn y croeso, ac ar y cyntaf o Fawrth mae’r genedl yn gwisgo’r ddwy.",
    "Roedd gan hen bobl Cymru eu coelion eu hunain am y genhinen Bedr, rhai tyner yn gweddu i flodyn y gwanwyn. Mewn rhai rhannau o Gymru, clywodd Trevelyan, gelwid cennin Pedr yn glychau babanod, a dywedid mai dim ond babanod a phlant bach iawn a allai eu clywed yn canu. Roedd cael hyd i genhinen Bedr gyntaf y flwyddyn yn lwcus iawn, oherwydd golygai y caech fwy o aur nag o arian yn y flwyddyn i ddod.[[cite:" + _K + "trev]] Rhaid bod llawer plentyn yng Nghymru wedi chwilio’r cloddiau ym mis Chwefror am y gloch euraid gyntaf honno.",
    "## Sul y Blodau",
    "Ymhell cyn iddi ddod yn arwyddlun cenedlaethol, roedd gan y genhinen Bedr le yn addoliad a choffadwriaeth pobl Cymru. Sul y Blodau yw’r enw Cymraeg ar Sul y Palmwydd, a dangosodd Trefor M. Owen, hanesydd arferion gwerin Cymru, fod yr enw i’w gael mewn llenyddiaeth Gymraeg mor gynnar â’r bymthegfed ganrif. Daw o’r arfer o addurno beddau’r teulu â blodau wrth i’r Pasg nesáu.[[cite:" + _K + "owen]] Roedd yr arfer yn hŷn ac yn ehangach nag un Sul. Ysgrifennodd Iolo Morganwg, yn ei restr o arferion Morgannwg, yr addurnid beddau â blodau fis wedi claddu ac eto bob Nadolig, Pasg a Sulgwyn, a mor ddiweddar ag 1870 roedd pobl Llansanffraid-ym-Mechain yn Sir Drefaldwyn yn dal i addurno’r beddau â blodau a bytholwyrdd ar Sul y Pasg.[[cite:" + _K + "owen]] Mewn gwlad sy’n parchu ei meirw, roedd blodau’r gwanwyn yn rhodd o gariad, a gludid i’r fynwent gan bob teulu.",
    "Wrth ysgrifennu am bentref ym Mro Morgannwg yn 1839, daeth Charles Redwood ar draws yr holl bentref yn y fynwent ar noswyl y Pasg, yn trwsio beddau eu teuluoedd â thywyrch ffres ac yn gwyngalchu’r cerrig. Plannai’r gwragedd rosmari a rhyw, a",
    "> the girls brought baskets of spring flowers, crocuses, daffodils, and primroses, which were placed in somewhat fantastic figures upon all the graves. | Charles Redwood, The Vale of Glamorgan, 1839",
    "Erbyn diwedd y bedwaredd ganrif ar bymtheg roedd Sul y Blodau wedi dod yn un o ddyddiau mawr y flwyddyn yn ne Cymru, pan ddeuai miloedd o bobl i fynwentydd y trefi a’r cymoedd gyda’u blodau.[[cite:" + _K + "owen]] Daeth y genhinen Bedr, y ddisgleiriaf o’r blodau sy’n agor mewn pryd i Sul y Blodau, yn flodyn cariad a choffa yn ogystal ag yn flodyn croeso.",
    "## Cenhinen Bedr Dinbych-y-pysgod",
    "Mae gan Gymru ei chenhinen Bedr wyllt ei hun. Planhigyn bach, syth hyd at tua throedfedd o daldra yw Cenhinen Bedr Dinbych-y-pysgod, a eilw’r botanegwyr yn Narcissus obvallaris, gydag un blodyn llachar ar bob coes, yn agor yn gynnar yn y gwanwyn uwchben dail glaswyrdd fel strapiau.[[cite:" + _K + "rhs]] Melyn golau yw ei phetalau a’i hutgorn yn aur dyfnach.[[cite:" + _K + "bot]] Rhydd y Gymdeithas Arddwriaethol Frenhinol ei chartref fel Cymru: Sir Benfro, Sir Gaerfyrddin a Cheredigion.[[cite:" + _K + "rhs]]",
    "!! buil-tenby",
    "Yn y bedwaredd ganrif ar bymtheg tyfai Cenhinen Bedr Dinbych-y-pysgod mor drwchus yn y caeau o gwmpas yr hen dref gaerog yn Sir Benfro nes iddi gymryd enw’r dref. Ond bu bron i’w harddwch gostio’i bywyd iddi. Adrodda Gardd Fotaneg Genedlaethol Cymru sut yr arweiniodd cariad y Fictoriaid at blanhigion gardd, yn hwyr yn y ganrif, at godi’r bylbiau gwyllt ledled Cymru, nes i’r blodyn bron â diflannu.[[cite:" + _K + "bot]]",
    "Ni chollwyd hi. Daeth Cenhinen Bedr Dinbych-y-pysgod drwyddi, wedi’i chadw mewn gerddi ac ar gloddiau ei gwlad ei hun, a heddiw mae’n tyfu eto yng Nghoedydd y Gwanwyn yng Ngardd Fotaneg Genedlaethol Cymru yn Sir Gaerfyrddin, lle gall ymwelwyr ei gweld yn blodeuo ym mis Mawrth.[[cite:" + _K + "bot]] O holl gennin Pedr y byd, dyma’r un a dyfai’n wyllt yng Nghymru, ac mae’n addas mai gardd genedlaethol Cymru sy’n ei chadw’n ddiogel.",
    "## Lloyd George a Chaernarfon, 1911",
    "Daeth y genhinen Bedr i’w theyrnas fel arwyddlun cenedlaethol yn y bedwaredd ganrif ar bymtheg. Noda Amgueddfa Cymru iddi dyfu’n fwyfwy poblogaidd yn y ganrif honno, yn enwedig ymhlith merched Cymru, a’i gwisgai ar y cyntaf o Fawrth.[[cite:" + _K + "mus]] Bathodyn milwyr a thraddodiad brwydr oedd y genhinen; roedd y genhinen Bedr yn flodyn y gellid ei binio ar ffrog neu ei gario i’r capel, ac fe ymledodd o gartref i gartref.",
    "Y gŵr a’i gosododd gerbron yr holl fyd oedd David Lloyd George. Wedi’i fagu yn Llanystumdwy yn Sir Gaernarfon, yn siarad Cymraeg fel ei iaith gyntaf, yn Aelod Seneddol dros Fwrdeistrefi Caernarfon ac yn Brif Weinidog yn ddiweddarach, gwisgai’r genhinen Bedr ar Ddydd Gŵyl Dewi.[[cite:" + _K + "mus]] Ef oedd y Cymro cyntaf i arwain llywodraeth y Deyrnas Unedig, a lle bynnag yr âi, yn Llundain neu dramor, cariai iaith, emynau ac arwyddluniau Cymru gydag ef. Yn 1911 cafodd ei gyfle i’w gwneud yn flodyn achlysur cenedlaethol mawr.",
    "Y flwyddyn honno arwisgwyd y Tywysog Edward, mab ifanc y Brenin Siôr V, yn Dywysog Cymru mewn seremoni fawr yng Nghastell Caernarfon. Lloyd George oedd Cwnstabl y castell ac Aelod y dref, a gofalodd fod y dydd yn llefaru am Gymru. Cofnoda Amgueddfa Cymru iddo ddefnyddio’r genhinen Bedr yn seremonïau’r arwisgiad.[[cite:" + _K + "mus]] Gwelwyd blodyn euraid gwanwyn Cymru yng nghanol pasiant brenhinol, gerbron gwasg y byd.",
    "!! place-caernarfon",
    "Rhoddodd Cymru ei cherddoriaeth i’r dydd yn ogystal â’i blodyn. Roedd Lloyd George eisoes yn adnabod y delynores ifanc a fyddai’n canu i’r osgordd frenhinol: tra bu’n astudio yn Llundain roedd hi wedi canu’r delyn iddo ef a’i deulu yn 10 Downing Street.[[cite:" + _K + "nansi]] Canodd Nansi Richards o Ben-y-bont-fawr yn Sir Drefaldwyn, y delynores deires ifanc a enillasai gystadleuaeth y delyn deires yn yr Eisteddfod Genedlaethol dair blynedd yn olynol, i’r teulu brenhinol ym Mhlas Machynlleth wedi’r arwisgiad, ac o’r dydd hwnnw gallai ei galw ei hun yn Delynores Frenhinol; mae’r aelwyd frenhinol yn dal i’w henwi’n delynores i Dywysog Cymru o’i arwisgiad yn 1911.[[cite:" + _K + "nansi," + _K + "roy]] O’r haf hwnnw ymlaen safodd y genhinen Bedr wrth ochr y genhinen fel arwydd o Gymru yng ngolwg y byd.",
    "## Aur ar y Mynydd",
    "Ysgrifennwyd pennod ddiweddaraf hanes y genhinen Bedr yn uchel ym mryniau Powys. Mae cennin Pedr yn cynnwys cyfansoddyn naturiol o’r enw galantamin, sydd wedi bod yn driniaeth gymeradwy at glefyd Alzheimer er 1998, a chennin Pedr yw’r unig ffynhonnell ohono yn y byd y gellir ei thyfu am bris sy’n gwneud synnwyr.[[cite:" + _K + "aber]]",
    "Yn y Mynyddoedd Duon, tua mil o droedfeddi uwchlaw’r môr, sefydlodd cyn-ffermwr defaid o’r enw Kevin Stephens gwmni yn 2012, Agroceutical Products, i dyfu cennin Pedr am galantamin. Mae’r cennin Pedr a dyfir yno, yn oerni a gwynt ucheldir Cymru, yn rhoi mwy o galantamin na chennin Pedr a dyfir mewn mannau eraill. Erbyn 2019 roedd ei dîm o bump yn cynhyrchu ugain cilo o galantamin y flwyddyn, digon i helpu mwy na naw mil o bobl â chlefyd Alzheimer, ac yn ei werthu i wneuthurwyr meddyginiaethau yn yr Unol Daleithiau a Chanada.[[cite:" + _K + "gov]]",
    "Ymunodd gwyddonwyr Prifysgol Aberystwyth â’r gwaith ar eu fferm ucheldir ym Mhwllpeiran, gan brofi sut y gellid hau cennin Pedr i borfeydd mynydd Cymru a’u cynaeafu yn y gwanwyn, gyda Phrifysgol Harper Adams ac Agroceutical Products, mewn prosiect a alwasant yn Aur Melyn.[[cite:" + _K + "aber]] Tywydd caled y bryniau, mae’n debyg, sy’n gwneud cenhinen Bedr mynydd Cymru mor gyfoethog o galanthamin, ffurf naturiol y feddyginiaeth. Profodd y gwyddonwyr beiriannau a allai blannu bylbiau dan y glaswellt a thorri’r genhinen Bedr werdd yn y gwanwyn, a chadwasant ddefaid yn pori ar yr un caeau, i weld a allai fferm godi blodau ac ŵyn ill dau. Dangosodd y canlyniadau cyntaf na wnaeth y cennin Pedr ddim niwed o gwbl i’r ŵyn.[[cite:" + _K + "fc]] Felly efallai y bydd ffermydd mynydd Cymru, a fagodd ddefaid ers mil o flynyddoedd, eto’n codi cnwd euraid wrth eu hochr. Mae’n stori y byddai’r hen bobl a alwai’r genhinen Bedr gyntaf yn addewid o aur wedi’i deall. Mae blodyn gwanwyn Cymru, wedi’i dyfu ar fryniau Cymru, bellach yn dod â help i deuluoedd ar draws y byd.",
    "## Y Genhinen Bedr Heddiw",
    "Ar y cyntaf o Fawrth mae’r genhinen Bedr ym mhobman yng Nghymru. Fe’i pinir ar siwmperi ysgol a chotiau, fe’i cerir mewn basgedi gan blant mewn gwisg Gymreig, fe’i gwisgir yn nhwll y botwm mewn swyddfeydd ac ar y terasau yn y rygbi, ac fe’i gwerthir yn sypiau mawr melyn ym mhob marchnad. Mae siopau blodau ac archfarchnadoedd yn llenwi â hi yn wythnos Dewi, ac mae gerddi a min y ffyrdd yn tanio â hi, o Fôn i Went.",
    "Mae ganddi fywyd tawelach hefyd, ymhell o’r gorymdeithiau. Tyf cennin Pedr yn hen fynwentydd Cymru, lle plannodd teuluoedd hwy ar y beddau ar Sul y Blodau o genhedlaeth i genhedlaeth, ac yn y gwanwyn maent yn dal i godi o gwmpas cerrig y mae’r glaw wedi treulio’u henwau. Tyfant ar hyd cloddiau ffermydd lle plannodd mam-gu ychydig fylbiau wrth y glwyd unwaith, ac ar gloddiau lonydd lle nad oes neb bellach yn cofio pwy a’u gosododd. Bob gwanwyn maent yn nodi’r un mannau, fel cof na phyla. Bydd tro drwy unrhyw bentref yng Nghymru ym mis Mawrth yn dangos i chi mor ddwfn y gwreiddiodd y blodyn yn y tir ac yn y bobl.",
    "Mae’r genhinen a’r genhinen Bedr bellach yn sefyll gyda’i gilydd, a chredaf mai felly y dylai fod. Y genhinen yw’r hynaf, ac mae’n cario cof brwydr a llys y Tuduriaid a’r Gwarchodlu Cymreig ar y Somme. Y genhinen Bedr yw blodyn y gwanwyn, y croeso, beddau’r teulu ar Sul y Blodau, aur gwyllt caeau Dinbych-y-pysgod ac arwisgiad Caernarfon. Un yw bathodyn dewrder, a’r llall bathodyn gobaith.",
    "Pan welaf y cennin Pedr cyntaf ar y clawdd wrth y ffordd bob mis Chwefror, meddyliaf am glychau babanod Trevelyan, yn canu i’r rhai sy’n rhy ifanc i wybod beth a olygant, ac am yr hen addewid y caiff pwy bynnag a ganfyddo’r gyntaf fwy o aur nag o arian yn y flwyddyn i ddod. Bu cenhinen Pedr yn euraid i’r Cymry ers amser maith iawn, a phob gwanwyn mae’n agor eto ar gyfer Dydd Gŵyl Dewi.",
    "## Darllen Rhagor",
    "Casgla Folk-Lore and Folk-Stories of Wales Marie Trevelyan (1909) yr hen enwau a choelion Cymreig am y genhinen Bedr, ac mae i’w ddarllen am ddim ar-lein. Adrodda Welsh Folk Customs Trefor M. Owen (1959) hanes Sul y Blodau. Rhydd tudalen Amgueddfa Cymru ar yr arwyddluniau cenedlaethol hanes codiad y genhinen Bedr wrth ochr y genhinen a rhan Lloyd George, adrodda’r Bywgraffiadur Cymreig fywyd Nansi Richards, ac mae Gardd Fotaneg Genedlaethol Cymru a’r Gymdeithas Arddwriaethol Frenhinol yn disgrifio Cenhinen Bedr Dinbych-y-pysgod.",
]

STORY = dict(id="the-daffodil", era="modern", art="book", mins=10, figs={},
  people=["lloyd-george", "dewi-sant"],
  places=["caernarfon"],
  links=[("story-mothering-sunday-wales.html", "Mothering Sunday in Wales", "Sul y Mamau yng Nghymru"),
         ("story-flag-of-st-david.html", "The flag of St David", "Baner Dewi Sant"),
         ("person-lloyd-george.html", "David Lloyd George", "David Lloyd George"),
         ("place-caernarfon.html", "Caernarfon", "Caernarfon"),
         ("person-dewi-sant.html", "St David", "Dewi Sant"),
         ("symbols.html", "The symbols of Wales", "Symbolau Cymru"),
         ("legend-dragons.html", "The red dragon", "Y ddraig goch")],
  en=TITLE, cy=TITLE_CY,
  sumEn="How the cenhinen Bedr, Peter’s leek, came to stand beside the leek as the flower of Wales: its old Welsh names and beliefs, Flowering Sunday, the wild Tenby daffodil, Lloyd George at Caernarfon in 1911 and the upland daffodils grown for medicine today.",
  sumCy="Sut y daeth y genhinen Bedr i sefyll wrth ochr y genhinen fel blodyn Cymru: ei hen enwau a’i choelion Cymreig, Sul y Blodau, Cenhinen Bedr wyllt Dinbych-y-pysgod, Lloyd George yng Nghaernarfon yn 1911 a’r cennin Pedr a dyfir heddiw ar yr ucheldir yn feddyginiaeth.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "the-daffodil": dict(cy_slug="y-genhinen-bedr", picture="c:Narcissus pseudonarcissus Aberystwyth 26 Landscape.jpg",
        related=["the-leek", "the-welsh-harp"],
        subjects=[], dwb=[],
        refs=[(_B, "Marie Trevelyan", "Folk-Lore and Folk-Stories of Wales", "Elliot Stock, 1909",
               "The leek of St Peter, Croeso’r Gwanwyn, babies’ bells and the first daffodil. Free to read.",
               "Cenhinen Pedr, Croeso’r Gwanwyn, clychau babanod a’r genhinen Bedr gyntaf. I’w ddarllen am ddim.", _TREV),
              (_B, "Trefor M. Owen", "Welsh Folk Customs", "National Museum of Wales, 1959",
               "Sul y Blodau and the customs of the Welsh year.", "Sul y Blodau ac arferion blwyddyn y Cymry.", _OWEN),
              (_W, "Amgueddfa Cymru", "National emblems (FAQ)", "online",
               "The leek, the daffodil and Lloyd George at Caernarfon in 1911.",
               "Y genhinen, y genhinen Bedr a Lloyd George yng Nghaernarfon yn 1911.", _MUS),
              (_W, "Nia Gwyn Evans", "Jones, Nansi Richards (‘Telynores Maldwyn’)", "Dictionary of Welsh Biography",
               "The harpist who played at the investiture of 1911.", "Y delynores a ganodd adeg arwisgiad 1911.", _NANSI),
              (_W, "National Botanic Garden of Wales", "Tenby Daffodil", "online",
               "The wild daffodil of west Wales and how it was nearly lost.",
               "Cenhinen Bedr wyllt gorllewin Cymru a sut y bu bron iddi ddiflannu.", _BOT),
              (_W, "Aberystwyth University", "Yellow Gold: daffodil-derived galanthamine production in the uplands", "online",
               "Welsh upland daffodils grown for galantamine.", "Cennin Pedr ucheldir Cymru a dyfir am galantamin.", _ABER)]),
}
