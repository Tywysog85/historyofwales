"""The Welsh Costume: a ten-minute long read (story-welsh-costume.html, /en/long-reads/welsh-costume,
/cy/erthyglau/gwisg-gymreig). One of the new 10-minute long reads, 3 December 2026 (src/kings_before_rome.py reads lr_*.py).

Read for this page: the Dictionary of Welsh Biography on Augusta Hall, Lady Llanover (Marion Löffler, 2016: the 1834
Cardiff eisteddfod essay and its title, the costume worn on St David's Day, the flannel prizes, the triple harp, the
Cymreigyddion of Abergavenny); Amgueddfa Cymru's Collections Online (a Maesycrugiau bedgown and its note on rural women,
regional styles and the red cloak and tall hat; the petticoat of Susanna Berrington Gruffydd Richards, harpist to Lady
Llanover; the late 19th-century tall hat from Trawsgoed; the 1930s bedgown of a Pontypridd ladies' choir); the National
Wool Museum (Dre-fach Felindre, "the Huddersfield of Wales"); People's Collection Wales on the "Cambrian Costumes"
prints (13 prints from the Llanover album, NLW DV299, watercolours signed A. Cadwalader, paper watermarked 1834 and 1835)
and on the Salem sketch (Siân Owen of Ty'n-y-fawnog, Sunlight Soap, Lever); National Museums Liverpool on Salem (1908,
Llanbedr, Royal Academy 1909, bought by Lever, the shawl borrowed in Harlech, the half-size version in Cardiff).
Left out for lack of a firm source: the exact years the tall hat came into fashion; the "face in the shawl".
House rules (EDITORIAL.md): proud; voice "I"; English place names on English pages; nothing unkind about Lady Llanover.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_DWB = "https://biography.wales/article/s10-HALL-AUG-1802"
_BED = "https://museum.wales/collections/online/object/e7d70850-02e5-371d-94da-d50b46e50d76"
_PET = "https://museum.wales/collections/online/object/a6ae6d54-dcc9-32d0-b1b7-8d222a05d0a0"
_HAT = "https://museum.wales/collections/online/object/10034262-2438-3520-9c74-dde1c5d1ffa8"
_CHOIR = "https://museum.wales/collections/online/object/6f12b25c-8761-3941-b381-7c9749475a95"
_WOOL = "https://museum.wales/wool/about/"
_PRINTS = "https://peoplescollection.wales/node/840266"
_SKETCH = "https://peoplescollection.wales/items/9646"
_SALEM = "https://www.liverpoolmuseums.org.uk/artifact/salem"

_K = "lr-cost-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("dwb", "Dictionary of Welsh Biography, Lady Llanover", "Y Bywgraffiadur, Arglwyddes Llanofer",
         "HALL, AUGUSTA (Gwenynen Gwent), Lady Llanover (1802–1896)", "Marion Löffler, Dictionary of Welsh Biography, 2016",
         "Marion Löffler, Y Bywgraffiadur Cymreig, 2016",
         "Born 21 March 1802, died at Llanover 17 January 1896; bardic name Gwenynen Gwent, the Bee of Gwent; married Benjamin Hall in 1823; won the essay prize at the Gwent and Dyfed Royal Eisteddfod in Cardiff, August 1834, with ‘The Advantages resulting from the Preservation of the Welsh Language and National Costumes of Wales’, which became the basis of the Welsh national costume for girls and women, worn at national celebrations such as St David’s Day; she wore it on Sundays and public occasions and her servants wore it; she gave eisteddfod prizes for the best Welsh flannels and woollens in traditional checks and stripes; she championed the triple harp and kept harpists at Llanover; she joined the Cymreigyddion of Abergavenny in 1834 and helped run ten eisteddfodau between 1834 and 1853; Llys Llanover became a centre of Welsh culture.",
         "Ganed 21 Mawrth 1802, bu farw yn Llanofer 17 Ionawr 1896; ei henw barddol Gwenynen Gwent; priododd Benjamin Hall yn 1823; enillodd wobr y traethawd yn Eisteddfod Frenhinol Gwent a Dyfed yng Nghaerdydd, Awst 1834, â ‘The Advantages resulting from the Preservation of the Welsh Language and National Costumes of Wales’, a ddaeth yn sail i’r wisg Gymreig genedlaethol i ferched a gwragedd, a wisgir mewn dathliadau cenedlaethol fel Gŵyl Ddewi; gwisgai hi’r wisg ar y Sul ac ar achlysuron cyhoeddus, a gwisgai ei gweision hi; rhoddodd wobrau eisteddfodol am y gwlanenni a’r brethynnau Cymreig gorau mewn sieciau a streipiau traddodiadol; hyrwyddodd y delyn deires a chadw telynorion yn Llanofer; ymunodd â Chymreigyddion y Fenni yn 1834 a helpu i gynnal deg eisteddfod rhwng 1834 a 1853; daeth Llys Llanofer yn ganolfan i ddiwylliant Cymreig.",
         _DWB),
    _src("bed", "Amgueddfa Cymru, bedgown from Maesycrugiau", "Amgueddfa Cymru, betgwn o Faesycrugiau",
         "Bedgown, Collections Online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Women in rural Wales wore costumes like this one every day, not only for special occasions; different areas had their own styles and patterns; the image of the traditional Welsh lady in a red cloak and tall black hat grew out of the clothing worn by these rural women.",
         "Gwisgai gwragedd cefn gwlad Cymru wisgoedd fel hon bob dydd, nid ar achlysuron arbennig yn unig; roedd gan wahanol ardaloedd eu dulliau a’u patrymau eu hunain; tyfodd delwedd y Gymraes draddodiadol mewn clogyn coch a het ddu dal o’r dillad a wisgai’r gwragedd gwledig hyn.",
         _BED),
    _src("pet", "Amgueddfa Cymru, petticoat of a Llanover harpist", "Amgueddfa Cymru, pais telynores Llanofer",
         "Welsh costume petticoat, Collections Online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "A full-length black woollen skirt with red stripes and a red silk ribbon at the hem, with a pocket, part of the Welsh costume worn by Susanna Berrington Gruffydd Richards, harpist to Lady Llanover, of Ty’r Eglwys, Llanover; given to the museum in 1953.",
         "Sgert wlân ddu hyd y llawr â streipiau coch a rhuban sidan coch wrth yr hem, â phoced, rhan o’r wisg Gymreig a wisgai Susanna Berrington Gruffydd Richards, telynores Arglwyddes Llanofer, o Dŷ’r Eglwys, Llanofer; rhoddwyd i’r amgueddfa yn 1953.",
         _PET),
    _src("hat", "Amgueddfa Cymru, Welsh costume hat from Trawsgoed", "Amgueddfa Cymru, het Gymreig o Drawsgoed",
         "Welsh costume hat, Collections Online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "A tall hat of the late 19th century, part of a complete costume, with a thick black beaver silk covering and a slightly tapering crown, lined with silk stamped in gold with the Prince of Wales feathers, with a black velvet hat band; 20 cm high; from Trawsgoed, once owned by the Earl of Lisburne.",
         "Het dal o ddiwedd y 19eg ganrif, rhan o wisg gyflawn, â gorchudd trwchus o sidan afanc du a choryn sy’n meinhau ychydig, wedi’i leinio â sidan ac arno blu Tywysog Cymru mewn aur, â band het melfed du; 20 cm o uchder; o Drawsgoed, ac ym meddiant Iarll Lisburne gynt.",
         _HAT),
    _src("choir", "Amgueddfa Cymru, bedgown of a Pontypridd choir", "Amgueddfa Cymru, betgwn côr o Bontypridd",
         "Bedgown, Collections Online", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Part of a Welsh costume worn by Gwen Jones, a member of Madame Muriel Davies’ Welsh Ladies Choir, Pontypridd, in the 1930s: a red and black striped flannel bedgown bound with black wool tape.",
         "Rhan o wisg Gymreig a wisgai Gwen Jones, aelod o Gôr Merched Cymreig Madame Muriel Davies, Pontypridd, yn y 1930au: betgwn gwlanen streipiog coch a du wedi’i rwymo â thâp gwlân du.",
         _CHOIR),
    _src("wool", "Amgueddfa Cymru, National Wool Museum", "Amgueddfa Cymru, Amgueddfa Wlân Cymru",
         "About the National Wool Museum", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Wool was the most important historic industry of Wales; the museum stands in the old Cambrian Mills at Dre-fach Felindre in the Teifi valley, once called ‘the Huddersfield of Wales’, whose mills made shirts, shawls, blankets, bedcovers, stockings and socks for sale at home and abroad.",
         "Gwlân oedd diwydiant hanesyddol pwysicaf Cymru; saif yr amgueddfa yn hen Felin Cambrian yn Nre-fach Felindre yn nyffryn Teifi, a elwid gynt yn ‘Huddersfield Cymru’, a’i melinau’n gwneud crysau, siolau, blancedi, cwrlidau, sanau a hosanau i’w gwerthu gartref a thramor.",
         _WOOL),
    _src("prints", "People’s Collection Wales, Cambrian Costumes prints", "Casgliad y Werin, printiau Cambrian Costumes",
         "Welsh Costume: Cambrian Costumes, prints", "People’s Collection Wales (Doliau)", "Casgliad y Werin Cymru (Doliau)",
         "Thirteen hand-coloured soft-ground etchings, attributed to Lady Llanover and dedicated in Cymraeg and English to the nobility and gentry of Wales, made from watercolours in an album given by the Llanover family to the National Library of Wales in 1942 (DV299), four of them signed A. Cadwallader or Cadwalader; ten of the surviving prints are on paper watermarked 1834 and 1835; the National Library sold sets of twelve as postcards from about 1947.",
         "Tair ar ddeg o ysgythriadau a liwiwyd â llaw, a briodolir i Arglwyddes Llanofer ac a gyflwynwyd yn Gymraeg a Saesneg i fonedd Cymru, wedi’u gwneud o ddyfrlliwiau mewn albwm a roddodd teulu Llanofer i’r Llyfrgell Genedlaethol yn 1942 (DV299), pedwar ohonynt wedi’u llofnodi A. Cadwallader neu Cadwalader; mae deg o’r printiau sydd wedi goroesi ar bapur â dyfrnod 1834 a 1835; gwerthodd y Llyfrgell Genedlaethol setiau o ddeuddeg yn gardiau post o tua 1947.",
         _PRINTS),
    _src("free", "Freeman, Lady Llanover and the Welsh Costume Prints", "Freeman, Lady Llanover and the Welsh Costume Prints",
         "Lady Llanover and the Welsh Costume Prints", "Michael Freeman, National Library of Wales Journal 34, no. 2 (2007), 235–251",
         "Michael Freeman, Cylchgrawn Llyfrgell Genedlaethol Cymru 34, rhif 2 (2007), 235–251",
         "The full study of the Llanover costume watercolours and the prints made from them.",
         "Yr astudiaeth lawn o ddyfrlliwiau gwisgoedd Llanofer a’r printiau a wnaed ohonynt.", ""),
    _src("sketch", "People’s Collection Wales, Salem sketch", "Casgliad y Werin, braslun Salem",
         "Salem (sketch), 1909", "People’s Collection Wales; Cyfarthfa Castle Museum and Art Gallery",
         "Casgliad y Werin Cymru; Amgueddfa ac Oriel Gelf Castell Cyfarthfa",
         "A sketch for Vosper’s Salem, the portrait of Siân Owen of Ty’n-y-fawnog; William Hesketh Lever bought the finished painting, and it was reproduced in publicity for Sunlight Soap.",
         "Braslun ar gyfer Salem Vosper, portread o Siân Owen, Tyn-y-fawnog; prynodd William Hesketh Lever y llun gorffenedig, ac fe’i hatgynhyrchwyd mewn hysbysebion i Sebon Sunlight.",
         _SKETCH),
    _src("salem", "National Museums Liverpool, Salem", "Amgueddfeydd Cenedlaethol Lerpwl, Salem",
         "Salem, Sydney Curnow Vosper, 1908", "National Museums Liverpool, Lady Lever Art Gallery",
         "Amgueddfeydd Cenedlaethol Lerpwl, Oriel Gelf y Fonesig Lever",
         "A watercolour painted in 1908 while Vosper was staying at Llanbedr, near Harlech; shown at the Royal Academy in 1909, where William Hesketh Lever bought it; the shawl was borrowed from Mrs Williams of the Vicarage, Harlech; a second, half-size version is on loan to the National Museum of Wales; one of the best-known images of Wales.",
         "Dyfrlliw a beintiwyd yn 1908 pan oedd Vosper yn aros yn Llanbedr, ger Harlech; fe’i dangoswyd yn yr Academi Frenhinol yn 1909, lle’i prynwyd gan William Hesketh Lever; benthycwyd y siôl gan Mrs Williams o’r Ficerdy, Harlech; mae ail fersiwn, hanner y maint, ar fenthyg i Amgueddfa Genedlaethol Cymru; un o ddelweddau mwyaf adnabyddus Cymru.",
         _SALEM),
])

TITLE = "The Welsh Costume: How the Women of Wales Dressed a Nation"
TITLE_CY = "Y Wisg Gymreig: Sut y Gwisgodd Gwragedd Cymru Genedl"

P_EN = [
    "Every year on the first of March, in schools all over Wales, little girls set off in a shawl, a striped flannel petticoat, a white apron and a tall black hat. They are wearing the Welsh costume, the national dress of Wales, and they wear it on St David’s Day because their mothers did, and their grandmothers before them. It is one of the best-loved sights in the country, and one of the most Welsh.",
    "This is the story of that costume: the working clothes of the farm women of the late 1700s and 1800s, woven from Welsh wool; the great lady of Gwent, Augusta Hall, Lady Llanover, who in 1834 won an eisteddfod prize for an essay on keeping the language and the costume of the Cymry (the Welsh); the prints that carried the costume across the land; the painting Salem, which put Siân Owen and her shawl on the walls of a thousand Welsh homes; and the proud day each spring when Wales dresses up in its own clothes.",
    "|| What | The traditional dress of the women of Wales, worn today as the national costume",
    "|| The pieces | Bedgown (betgwn), flannel petticoat, apron, shawl, and the tall black hat",
    "|| Cloth | Welsh wool and flannel, in checks and stripes, often red and black",
    "|| Champion | Augusta Hall, Lady Llanover, Gwenynen Gwent (1802–1896)",
    "|| The essay | Prize essay at the Cardiff eisteddfod, August 1834",
    "|| The painting | Salem, by Sydney Curnow Vosper, 1908, with Siân Owen of Ty’n-y-fawnog",
    "|| Worn today | On St David’s Day, 1 March, and by choirs, harpists and dancers",
    "## What the Women of Wales Wore",
    "Before the costume was a national dress, it was simply what Welsh women wore. Amgueddfa Cymru, which keeps a great collection of these clothes at St Fagans, says it plainly: women in rural Wales wore costumes like these every day, not only for special occasions, and different areas had their own styles and patterns.[[cite:" + _K + "bed]] A farmer’s wife in Cardiganshire, a market woman in Carmarthen and a knitter in Merioneth each dressed in her own district’s way, and a sharp eye could tell where a woman came from by what she wore.",
    "The heart of the costume was the bedgown, the betgwn, a long, loose jacket or short gown of wool, cut wide at the hips and worn over the bodice, with sleeves that could be rolled back for work. Under it came a petticoat of heavy flannel, often striped, which reached to the ankle and kept out the cold and wet of a Welsh farmyard. Over the petticoat went an apron, of linen for best or of coarse cloth for work, and around the shoulders a shawl, of plain wool for every day or a fine woven one for chapel and market. On the head a cap of white linen was worn indoors, and over it, when going out, a hat.[[cite:" + _K + "bed," + _K + "pet]]",
    "The museum’s own pieces show how fine these clothes could be. One petticoat in the collection is a full-length black woollen skirt with red stripes, trimmed at the hem with red silk ribbon and with a pocket sewn on the side. It belonged to Susanna Berrington Gruffydd Richards of Llanover, harpist to Lady Llanover herself.[[cite:" + _K + "pet]] Red and black, in stripes and checks, are the colours that everyone now thinks of as Welsh, and they came straight from the looms of Wales.",
    "And then there was the hat. The tall black hat, with its broad brim and its high crown, became the crown of the whole costume in the 19th century. One in the museum, from Trawsgoed in Cardiganshire, is of the late 19th century: a thick black beaver silk on a slightly tapering crown, lined with silk stamped in gold with the Prince of Wales’s feathers, with a black velvet band, and standing 20 centimetres high, about eight inches.[[cite:" + _K + "hat]] It was part of a complete costume, and it shows that a good Welsh hat was a thing of quality, made to last and to be worn with pride. The museum notes that the image of the Welsh lady in a red cloak and tall black hat grew straight out of the everyday clothes of these country women.[[cite:" + _K + "bed]]",
    "## Wool From the Hills of Wales",
    "Every piece of that costume, except the linen, came from the sheep of Wales. The museum calls wool the most important historic industry of the country.[[cite:" + _K + "wool]] For centuries Welsh farm families carded and spun their own wool by the fire, and the local weaver turned it into flannel and cloth. By the 19th century there were woollen mills on almost every fast stream in the country, worked by water wheels, and whole valleys lived by them.",
    "The greatest of these centres was in the Teifi valley, where the village of Dre-fach Felindre and its neighbours were so busy with mills that people called the place the Huddersfield of Wales. The old Cambrian Mills there are now the National Wool Museum, and in their day they made shirts, shawls, blankets, bedcovers, stockings and socks that were sold all over Wales and abroad.[[cite:" + _K + "wool]] The flannel that went into a Welsh woman’s petticoat and bedgown was the same flannel that clothed miners, quarrymen and sailors, and the shawl around her shoulders might have been woven a few miles from her home.",
    "So the costume was not only a dress. It was a whole Welsh economy worn on the body: the sheep on the hills, the spinning wheel by the hearth, the mill by the river, the weaver’s pattern of checks and stripes. When people later chose it as the national dress, they were choosing something made in Wales, by the Cymry, from the very land of Wales.",
    "## The Bee of Gwent",
    "The woman who did most to make that choice was Augusta Hall, later Lady Llanover. She was born on 21 March 1802, the daughter of Benjamin Waddington and his wife Georgina, and in 1823 she married the politician Benjamin Hall, the Hall after whom Big Ben in London is said to be named.[[cite:" + _K + "dwb]] Their home at Llanover, near Abergavenny, became under her hand one of the great centres of Welsh culture in Gwent and far beyond.[[cite:" + _K + "dwb]]",
    "Augusta Hall threw herself into everything Welsh. She took the bardic name Gwenynen Gwent, the Bee of Gwent, and she lived up to it with tireless work. In 1834, within three months of its founding, she joined the Cymreigyddion of Abergavenny, the society that held a famous series of ten eisteddfodau between 1834 and 1853, and she helped to organise and pay for them.[[cite:" + _K + "dwb]] She championed the triple harp as the national instrument of Wales, made it the official instrument of the Abergavenny eisteddfodau, and kept Welsh harpists at Llanover, among them John Wood Jones and Thomas Gruffydd.[[cite:" + _K + "dwb]]",
    "!! person-lady-llanover",
    "Llanover was a Welsh world in itself. The harp was played in the hall, the old Welsh customs were kept, and the people of the household dressed in Welsh costume. Lady Llanover wore it herself on Sundays and on public occasions, and her servants wore it too.[[cite:" + _K + "dwb]] Her portrait in Welsh dress, kept at the National Library of Wales, shows her as she wished to be seen: a great lady of Gwent in the dress of the women of Wales.",
    "## The Essay of 1834",
    "In August 1834 a great eisteddfod was held in Cardiff, the Gwent and Dyfed Royal Eisteddfod and Musical Festival. Among its prizes was one for an essay, and it was won by Augusta Hall. Her essay had a long and proud title: The Advantages resulting from the Preservation of the Welsh Language and National Costumes of Wales.[[cite:" + _K + "dwb]]",
    "It is worth noticing what she put side by side: the language and the costume. For Augusta Hall the two belonged together. Each was a sign that Wales was a nation with its own ways, and each was in danger of being swept away as English fashions and English speech spread along the new roads and railways. As she saw it, if Welsh women gave up their own flannel and their own looms for cheap cotton prints from England, the Welsh woollen trade would suffer and something of Wales itself would be lost.",
    "She did not leave it at words. At the Abergavenny eisteddfodau she gave prizes for the best Welsh flannels and woollens, woven or dyed in the traditional checks and stripes, and so brought the home weavers of Wales right into the eisteddfod alongside the poets and harpists.[[cite:" + _K + "dwb]] The Dictionary of Welsh Biography says that her essay became the basis of the Welsh national costume for girls and women, the costume still worn at national celebrations such as St David’s Day.[[cite:" + _K + "dwb]] Few prize essays have ever been so well rewarded.",
    "## The Costume Prints",
    "At about the same time a set of pictures carried the costume much further. In the Llanover family there was an album of watercolours of Welsh women in the dress of their districts, given at last to the National Library of Wales in 1942. Four of them are signed by an artist named A. Cadwallader or Cadwalader, and they have long been linked with Lady Llanover.[[cite:" + _K + "prints]]",
    "Thirteen of those watercolours were made into prints, hand-coloured soft-ground etchings, dedicated in Cymraeg and in English to the nobility and gentry of Wales. Ten of the surviving copies are on paper with the watermarks 1834 and 1835, so the prints were being made in the very years of the Cardiff essay.[[cite:" + _K + "prints]] Michael Freeman has told their whole story in the National Library of Wales Journal.[[cite:" + _K + "free]]",
    "Those prints, and the many others they inspired in the 1830s and 1840s, did a great deal to fix the picture of the Welsh woman in her shawl, apron and tall hat in the minds of people in Wales and beyond. Long afterwards, the National Library itself issued sets of twelve of the Llanover prints as postcards, from about 1947, and they sold for decades.[[cite:" + _K + "prints]] Many a Welsh child knew the costume first from one of those little cards.",
    "## A National Dress",
    "Over the 19th century the costume changed from the everyday wear of country women into the proud dress of a nation. As fashions changed and cotton and factory cloth reached the remotest farms, fewer women wore the bedgown to milk the cows. But the costume did not vanish. It moved to the places where Wales showed itself to the world: the eisteddfod, the concert platform, the chapel anniversary, the royal visit.",
    "Harpists wore it, as Susanna Richards did at Llanover.[[cite:" + _K + "pet]] Choirs wore it too. The museum keeps a striped red and black flannel bedgown worn in the 1930s by Gwen Jones, a singer in Madame Muriel Davies’ Welsh Ladies Choir of Pontypridd.[[cite:" + _K + "choir]] Welsh ladies’ choirs went out across Britain and the world in their tall hats and shawls, and wherever they sang, people knew at once that they came from Wales.",
    "So the costume became, in the museum’s words, the image of the traditional Welsh lady in her red cloak and tall black hat.[[cite:" + _K + "bed]] It was never a uniform imposed from above. It grew from the clothes of Welsh women, it was cherished by a great Welsh patron, and it was taken up by the people of Wales as their own.",
    "## Salem and Siân Owen",
    "No picture did more for the Welsh costume than a painting of a small chapel in Merioneth. In 1908 the artist Sydney Curnow Vosper was staying at Llanbedr, near Harlech, and there he painted a watercolour of the congregation of Capel Salem.[[cite:" + _K + "salem]] He called it simply Salem.",
    "!! holy-soar-y-mynydd",
    "At the centre of the painting, walking up the aisle to her pew, is an old woman in a tall black hat and a richly patterned shawl. She was Siân Owen of Ty’n-y-fawnog, and the painting is, above all, her portrait.[[cite:" + _K + "sketch]] Around her sit the men and women of the chapel at prayer, in their Sunday best, under the clock on the wall. The shawl, which Vosper found hard to paint, was borrowed for the purpose from Mrs Williams of the Vicarage in Harlech.[[cite:" + _K + "salem]]",
    "Vosper showed Salem at the Royal Academy in London in 1909, and there it was bought by William Hesketh Lever, the soap maker, for his collection; it hangs today in the Lady Lever Art Gallery at Port Sunlight, and a second, half-size version is on loan to the National Museum of Wales in Cardiff.[[cite:" + _K + "salem]] Lever used the picture to promote Sunlight Soap, and prints of it were given in return for the tokens on the soap.[[cite:" + _K + "sketch]] So Salem went into homes all over Wales, and Siân Owen in her tall hat and shawl looked down on generations of Welsh families from the parlour wall.",
    "Salem became, and remains, one of the best-known images of Wales.[[cite:" + _K + "salem]] What it shows is worth remembering: not a costume for a pageant, but an old woman of Merioneth on her way to worship in the clothes of her people, among her neighbours, in her own chapel. That is the Welsh costume at its truest.",
    "## St David’s Day Today",
    "Today the costume comes out every year on the first of March, St David’s Day, the feast of the patron saint of Wales. The Dictionary of Welsh Biography makes the link plain: the costume that grew from Lady Llanover’s essay is the one worn at national celebrations such as St David’s Day.[[cite:" + _K + "dwb]] In schools across Wales girls come in shawls, aprons and tall hats, often with a daffodil or a leek pinned on, and boys in flat caps and Welsh flannel shirts or rugby jerseys. There are parades in towns and cities, concerts and eisteddfodau in the schools, and Welsh cakes and cawl at home.",
    "!! person-dewi-sant",
    "The costume is worn with pride by dancers in the folk dance societies, by harpists and singers at the eisteddfod, and by Welsh societies all over the world, from London to Patagonia, on their own St David’s Day. And the museums of Wales keep the real thing safe: the bedgowns, petticoats, shawls and hats of the women who first wore them, in the national collection at St Fagans and at the National Wool Museum, where the looms still turn.[[cite:" + _K + "bed," + _K + "wool]]",
    "## Reading More",
    "The best places to see the costume are St Fagans National Museum of History and the National Wool Museum at Dre-fach Felindre, and Amgueddfa Cymru’s Collections Online, where the bedgowns, petticoats and hats can be studied in detail. The Dictionary of Welsh Biography tells the life of Lady Llanover, and Michael Freeman’s article in the National Library of Wales Journal tells the story of the costume prints. People’s Collection Wales has the Cambrian Costumes prints and the Salem sketch.",
    "For me, the Welsh costume is one of the proudest things in the country. It was made from Welsh wool by Welsh hands; it was worn to market, to chapel and to the hay field by the women who held Welsh homes together; it was championed by the Bee of Gwent alongside the language itself; and it is still worn, every first of March, by little girls who may not know all of its history but know very well that it is theirs. Long may Wales keep dressing in its own colours.",
]

P_CY = [
    "Bob blwyddyn ar y cyntaf o Fawrth, mewn ysgolion ledled Cymru, mae merched bach yn mynd allan mewn siôl, pais wlanen streipiog, ffedog wen a het ddu dal. Maent yn gwisgo’r wisg Gymreig, gwisg genedlaethol Cymru, a’i gwisgo a wnânt ar Ddydd Gŵyl Dewi am i’w mamau wneud, a’u neiniau o’u blaen. Mae’n un o’r golygfeydd mwyaf annwyl yn y wlad, ac yn un o’r rhai mwyaf Cymreig.",
    "Dyma hanes y wisg honno: dillad gwaith gwragedd y ffermydd ar ddiwedd y 1700au a thrwy’r 1800au, wedi’u gwehyddu o wlân Cymru; boneddiges fawr Gwent, Augusta Hall, Arglwyddes Llanofer, a enillodd wobr eisteddfodol yn 1834 am draethawd ar gadw iaith a gwisg y Cymry; y printiau a gariodd y wisg ar draws y wlad; y llun Salem, a roddodd Siân Owen a’i siôl ar furiau mil o gartrefi Cymreig; a’r diwrnod balch bob gwanwyn pan fo Cymru’n gwisgo’i dillad ei hun.",
    "|| Beth | Gwisg draddodiadol gwragedd Cymru, a wisgir heddiw fel y wisg genedlaethol",
    "|| Y darnau | Betgwn, pais wlanen, ffedog, siôl, a’r het ddu dal",
    "|| Brethyn | Gwlân a gwlanen Cymru, mewn sieciau a streipiau, yn aml yn goch a du",
    "|| Pencampwraig | Augusta Hall, Arglwyddes Llanofer, Gwenynen Gwent (1802–1896)",
    "|| Y traethawd | Traethawd buddugol yn eisteddfod Caerdydd, Awst 1834",
    "|| Y llun | Salem, gan Sydney Curnow Vosper, 1908, gyda Siân Owen, Tyn-y-fawnog",
    "|| Ei gwisgo heddiw | Ar Ddydd Gŵyl Dewi, 1 Mawrth, a chan gorau, telynorion a dawnswyr",
    "## Beth a Wisgai Gwragedd Cymru",
    "Cyn bod y wisg yn wisg genedlaethol, dyna’n syml a wisgai gwragedd Cymru. Dywed Amgueddfa Cymru, sy’n cadw casgliad mawr o’r dillad hyn yn Sain Ffagan, yn blaen: gwisgai gwragedd cefn gwlad Cymru wisgoedd fel y rhain bob dydd, nid ar achlysuron arbennig yn unig, ac roedd gan wahanol ardaloedd eu dulliau a’u patrymau eu hunain.[[cite:" + _K + "bed]] Gwisgai gwraig fferm yng Ngheredigion, gwraig y farchnad yng Nghaerfyrddin a gwewraig ym Meirionnydd bob un yn null ei hardal ei hun, a gallai llygad craff ddweud o ble y deuai gwraig wrth yr hyn a wisgai.",
    "Calon y wisg oedd y betgwn, siaced neu ŵn byr llac o wlân, wedi’i dorri’n llydan wrth y cluniau a’i wisgo dros y bodis, â llewys y gellid eu torchi i weithio. Oddi tano deuai pais o wlanen drom, streipiog yn aml, a gyrhaeddai’r migwrn ac a gadwai oerni a gwlybaniaeth buarth Cymreig draw. Dros y bais âi ffedog, o liain at y gorau neu o frethyn bras at waith, ac am yr ysgwyddau siôl, o wlân plaen bob dydd neu un gain wedi’i gwehyddu at y capel a’r farchnad. Ar y pen gwisgid cap o liain gwyn yn y tŷ, a throsto, wrth fynd allan, het.[[cite:" + _K + "bed," + _K + "pet]]",
    "Dengys darnau’r amgueddfa ei hun mor gain y gallai’r dillad hyn fod. Mae un bais yn y casgliad yn sgert wlân ddu hyd y llawr â streipiau coch, â rhuban sidan coch wrth yr hem a phoced wedi’i gwnïo ar yr ochr. Perthynai i Susanna Berrington Gruffydd Richards o Lanofer, telynores Arglwyddes Llanofer ei hun.[[cite:" + _K + "pet]] Coch a du, mewn streipiau a sieciau, yw’r lliwiau y mae pawb bellach yn eu hystyried yn Gymreig, a daethant yn syth o wyddiau Cymru.",
    "Ac yna roedd yr het. Daeth yr het ddu dal, â’i chantel llydan a’i choryn uchel, yn goron y wisg gyfan yn y bedwaredd ganrif ar bymtheg. Mae un yn yr amgueddfa, o Drawsgoed yng Ngheredigion, o ddiwedd y bedwaredd ganrif ar bymtheg: sidan afanc du trwchus ar goryn sy’n meinhau ychydig, wedi’i leinio â sidan ac arno blu Tywysog Cymru mewn aur, â band melfed du, ac yn sefyll 20 centimetr o uchder, tua wyth modfedd.[[cite:" + _K + "hat]] Roedd yn rhan o wisg gyflawn, ac mae’n dangos fod het Gymreig dda yn beth o safon, wedi’i gwneud i bara ac i’w gwisgo’n falch. Noda’r amgueddfa i ddelwedd y Gymraes mewn clogyn coch a het ddu dal dyfu’n syth o ddillad bob dydd y gwragedd gwlad hyn.[[cite:" + _K + "bed]]",
    "## Gwlân o Fryniau Cymru",
    "Daeth pob darn o’r wisg honno, ar wahân i’r lliain, o ddefaid Cymru. Geilw’r amgueddfa wlân yn ddiwydiant hanesyddol pwysicaf y wlad.[[cite:" + _K + "wool]] Am ganrifoedd bu teuluoedd ffermydd Cymru yn cribo ac yn nyddu eu gwlân eu hunain wrth y tân, a throai’r gwehydd lleol ef yn wlanen a brethyn. Erbyn y bedwaredd ganrif ar bymtheg roedd melinau gwlân ar bron bob nant gyflym yn y wlad, yn cael eu gyrru gan olwynion dŵr, a chymoedd cyfan yn byw arnynt.",
    "Roedd y fwyaf o’r canolfannau hyn yn nyffryn Teifi, lle roedd pentref Dre-fach Felindre a’i gymdogion mor brysur â melinau nes i bobl alw’r lle yn Huddersfield Cymru. Hen Felin Cambrian yno yw Amgueddfa Wlân Cymru heddiw, ac yn eu dydd gwnaent grysau, siolau, blancedi, cwrlidau, sanau a hosanau a werthid drwy Gymru gyfan a thramor.[[cite:" + _K + "wool]] Yr un wlanen a âi i bais a betgwn gwraig o Gymru ag a ddilladai lowyr, chwarelwyr a morwyr, a gallai’r siôl am ei hysgwyddau fod wedi’i gwehyddu ychydig filltiroedd o’i chartref.",
    "Felly nid gwisg yn unig oedd y wisg. Roedd yn economi Gymreig gyfan wedi’i gwisgo ar y corff: y defaid ar y bryniau, y droell wrth yr aelwyd, y felin wrth yr afon, patrwm sieciau a streipiau’r gwehydd. Pan ddewisodd pobl hi’n ddiweddarach yn wisg genedlaethol, roeddent yn dewis rhywbeth a wnaed yng Nghymru, gan y Cymry, o dir Cymru ei hun.",
    "## Gwenynen Gwent",
    "Y wraig a wnaeth fwyaf i sicrhau’r dewis hwnnw oedd Augusta Hall, Arglwyddes Llanofer yn ddiweddarach. Fe’i ganed ar 21 Mawrth 1802, yn ferch i Benjamin Waddington a’i wraig Georgina, ac yn 1823 priododd y gwleidydd Benjamin Hall, y Hall yr enwyd Big Ben yn Llundain ar ei ôl, yn ôl y sôn.[[cite:" + _K + "dwb]] Daeth eu cartref yn Llanofer, ger y Fenni, dan ei llaw hi yn un o ganolfannau mawr diwylliant Cymreig yng Ngwent a thu hwnt.[[cite:" + _K + "dwb]]",
    "Taflodd Augusta Hall ei hun i bopeth Cymreig. Cymerodd yr enw barddol Gwenynen Gwent, a bu’n deilwng ohono drwy waith diflino. Yn 1834, o fewn tri mis i’w sefydlu, ymunodd â Chymreigyddion y Fenni, y gymdeithas a gynhaliodd gyfres enwog o ddeg eisteddfod rhwng 1834 a 1853, a helpodd i’w trefnu a thalu amdanynt.[[cite:" + _K + "dwb]] Hyrwyddodd y delyn deires fel offeryn cenedlaethol Cymru, ei gwneud yn offeryn swyddogol eisteddfodau’r Fenni, a chadw telynorion Cymreig yn Llanofer, yn eu plith John Wood Jones a Thomas Gruffydd.[[cite:" + _K + "dwb]]",
    "!! person-lady-llanover",
    "Roedd Llanofer yn fyd Cymreig ynddo’i hun. Cenid y delyn yn y neuadd, cedwid yr hen arferion Cymreig, a gwisgai pobl y tŷ y wisg Gymreig. Gwisgai Arglwyddes Llanofer hi ei hun ar y Sul ac ar achlysuron cyhoeddus, a gwisgai ei gweision hi hefyd.[[cite:" + _K + "dwb]] Dengys ei phortread yn y wisg Gymreig, a gedwir yn y Llyfrgell Genedlaethol, hi fel y mynnai gael ei gweld: boneddiges fawr o Went yng ngwisg gwragedd Cymru.",
    "## Traethawd 1834",
    "Ym mis Awst 1834 cynhaliwyd eisteddfod fawr yng Nghaerdydd, Eisteddfod Frenhinol a Gŵyl Gerdd Gwent a Dyfed. Ymhlith ei gwobrau roedd un am draethawd, ac Augusta Hall a’i henillodd. Roedd i’w thraethawd deitl hir a balch: The Advantages resulting from the Preservation of the Welsh Language and National Costumes of Wales.[[cite:" + _K + "dwb]]",
    "Mae’n werth sylwi beth a osododd ochr yn ochr: yr iaith a’r wisg. I Augusta Hall perthynai’r ddwy i’w gilydd. Roedd y naill a’r llall yn arwydd fod Cymru’n genedl â’i ffyrdd ei hun, ac roedd y naill a’r llall mewn perygl o gael eu hysgubo ymaith wrth i ffasiynau Seisnig a lleferydd Seisnig ledu ar hyd y ffyrdd a’r rheilffyrdd newydd. Fel y gwelai hi bethau, pe rhoddai gwragedd Cymru heibio’u gwlanen a’u gwyddiau eu hunain am brintiau cotwm rhad o Loegr, byddai masnach wlân Cymru’n dioddef a byddai rhywbeth o Gymru ei hun yn cael ei golli.",
    "Ni adawodd hi’r peth mewn geiriau. Yn eisteddfodau’r Fenni rhoddodd wobrau am y gwlanenni a’r brethynnau Cymreig gorau, wedi’u gwehyddu neu eu lliwio yn y sieciau a’r streipiau traddodiadol, ac felly daeth â gwehyddion cartref Cymru i mewn i’r eisteddfod ochr yn ochr â’r beirdd a’r telynorion.[[cite:" + _K + "dwb]] Dywed y Bywgraffiadur Cymreig i’w thraethawd ddod yn sail i’r wisg Gymreig genedlaethol i ferched a gwragedd, y wisg a wisgir o hyd mewn dathliadau cenedlaethol fel Gŵyl Ddewi.[[cite:" + _K + "dwb]] Ychydig o draethodau buddugol a gafodd erioed y fath wobr.",
    "## Printiau’r Wisg",
    "Tua’r un adeg cariodd set o luniau y wisg ymhellach o lawer. Yn nheulu Llanofer roedd albwm o ddyfrlliwiau o wragedd Cymru yng ngwisg eu hardaloedd, a roddwyd o’r diwedd i’r Llyfrgell Genedlaethol yn 1942. Mae pedwar ohonynt wedi’u llofnodi gan arlunydd o’r enw A. Cadwallader neu Cadwalader, ac fe’u cysylltwyd ers tro ag Arglwyddes Llanofer.[[cite:" + _K + "prints]]",
    "Gwnaed tri ar ddeg o’r dyfrlliwiau hynny’n brintiau, ysgythriadau meddal a liwiwyd â llaw, wedi’u cyflwyno yn Gymraeg ac yn Saesneg i fonedd Cymru. Mae deg o’r copïau sydd wedi goroesi ar bapur â’r dyfrnodau 1834 a 1835, felly roedd y printiau’n cael eu gwneud yn union flynyddoedd traethawd Caerdydd.[[cite:" + _K + "prints]] Adroddodd Michael Freeman eu hanes llawn yng Nghylchgrawn Llyfrgell Genedlaethol Cymru.[[cite:" + _K + "free]]",
    "Gwnaeth y printiau hynny, a’r llu o rai eraill a ysbrydolwyd ganddynt yn y 1830au a’r 1840au, lawer i sefydlu delwedd y Gymraes yn ei siôl, ei ffedog a’i het dal ym meddyliau pobl yng Nghymru a thu hwnt. Ymhell wedyn, cyhoeddodd y Llyfrgell Genedlaethol ei hun setiau o ddeuddeg o brintiau Llanofer yn gardiau post, o tua 1947, a buont ar werth am ddegawdau.[[cite:" + _K + "prints]] Adwaenai llawer plentyn yng Nghymru y wisg gyntaf o un o’r cardiau bach hynny.",
    "## Gwisg Genedlaethol",
    "Dros y bedwaredd ganrif ar bymtheg newidiodd y wisg o fod yn ddillad bob dydd gwragedd y wlad i fod yn wisg falch cenedl. Wrth i ffasiynau newid ac i gotwm a brethyn ffatri gyrraedd y ffermydd mwyaf anghysbell, llai o wragedd a wisgai’r betgwn i odro’r gwartheg. Ond ni ddiflannodd y wisg. Symudodd i’r mannau lle dangosai Cymru ei hun i’r byd: yr eisteddfod, llwyfan y cyngerdd, cyrddau blynyddol y capel, yr ymweliad brenhinol.",
    "Gwisgai telynorion hi, fel y gwnâi Susanna Richards yn Llanofer.[[cite:" + _K + "pet]] Gwisgai corau hi hefyd. Ceidw’r amgueddfa fetgwn gwlanen streipiog coch a du a wisgwyd yn y 1930au gan Gwen Jones, cantores yng Nghôr Merched Cymreig Madame Muriel Davies o Bontypridd.[[cite:" + _K + "choir]] Âi corau merched Cymru allan ar draws Prydain a’r byd yn eu hetiau tal a’u siolau, a lle bynnag y canent, gwyddai pobl ar unwaith mai o Gymru y deuent.",
    "Felly daeth y wisg, yng ngeiriau’r amgueddfa, yn ddelwedd y Gymraes draddodiadol yn ei chlogyn coch a’i het ddu dal.[[cite:" + _K + "bed]] Nid lifrai a osodwyd oddi uchod mohoni erioed. Tyfodd o ddillad gwragedd Cymru, fe’i trysorwyd gan noddwraig Gymreig fawr, a chymerodd pobl Cymru hi’n eiddo iddynt eu hunain.",
    "## Salem a Siân Owen",
    "Ni wnaeth yr un llun fwy dros y wisg Gymreig na llun o gapel bach ym Meirionnydd. Yn 1908 roedd yr arlunydd Sydney Curnow Vosper yn aros yn Llanbedr, ger Harlech, ac yno peintiodd ddyfrlliw o gynulleidfa Capel Salem.[[cite:" + _K + "salem]] Galwodd ef yn syml yn Salem.",
    "!! holy-soar-y-mynydd",
    "Yng nghanol y llun, yn cerdded i fyny’r eil at ei sedd, mae hen wraig mewn het ddu dal a siôl batrymog gyfoethog. Siân Owen, Tyn-y-fawnog, oedd hi, a’r llun, yn anad dim, yw ei phortread hi.[[cite:" + _K + "sketch]] O’i chwmpas eistedd gwŷr a gwragedd y capel mewn gweddi, yn eu dillad gorau, dan y cloc ar y mur. Benthycwyd y siôl, a gafodd Vosper yn anodd ei pheintio, i’r diben gan Mrs Williams o’r Ficerdy yn Harlech.[[cite:" + _K + "salem]]",
    "Dangosodd Vosper Salem yn yr Academi Frenhinol yn Llundain yn 1909, ac yno fe’i prynwyd gan William Hesketh Lever, y gwneuthurwr sebon, i’w gasgliad; mae’n hongian heddiw yn Oriel Gelf y Fonesig Lever yn Port Sunlight, ac mae ail fersiwn, hanner y maint, ar fenthyg i Amgueddfa Genedlaethol Cymru yng Nghaerdydd.[[cite:" + _K + "salem]] Defnyddiodd Lever y llun i hyrwyddo Sebon Sunlight, a rhoddid printiau ohono yn gyfnewid am y tocynnau ar y sebon.[[cite:" + _K + "sketch]] Felly aeth Salem i gartrefi ledled Cymru, a bu Siân Owen yn ei het dal a’i siôl yn edrych i lawr ar genedlaethau o deuluoedd Cymreig o fur y parlwr.",
    "Daeth Salem, ac mae’n parhau, yn un o ddelweddau mwyaf adnabyddus Cymru.[[cite:" + _K + "salem]] Mae’r hyn a ddengys yn werth ei gofio: nid gwisg ar gyfer pasiant, ond hen wraig o Feirionnydd ar ei ffordd i addoli yn nillad ei phobl, ymhlith ei chymdogion, yn ei chapel ei hun. Dyna’r wisg Gymreig ar ei gwiraf.",
    "## Gŵyl Ddewi Heddiw",
    "Heddiw daw’r wisg allan bob blwyddyn ar y cyntaf o Fawrth, Dydd Gŵyl Dewi, gŵyl nawddsant Cymru. Gwna’r Bywgraffiadur Cymreig y cysylltiad yn blaen: y wisg a dyfodd o draethawd Arglwyddes Llanofer yw’r un a wisgir mewn dathliadau cenedlaethol fel Gŵyl Ddewi.[[cite:" + _K + "dwb]] Mewn ysgolion ledled Cymru daw merched mewn siolau, ffedogau a hetiau tal, yn aml â chenhinen Bedr neu genhinen wedi’i phinio arnynt, a bechgyn mewn capiau stabal a chrysau gwlanen Cymreig neu grysau rygbi. Ceir gorymdeithiau mewn trefi a dinasoedd, cyngherddau ac eisteddfodau yn yr ysgolion, a phice ar y maen a chawl gartref.",
    "!! person-dewi-sant",
    "Gwisgir y wisg yn falch gan ddawnswyr y cymdeithasau dawns werin, gan delynorion a chantorion yn yr eisteddfod, a chan gymdeithasau Cymreig ledled y byd, o Lundain i Batagonia, ar eu Gŵyl Ddewi eu hunain. Ac mae amgueddfeydd Cymru’n cadw’r peth go iawn yn ddiogel: betgynau, peisiau, siolau a hetiau’r gwragedd a’u gwisgodd gyntaf, yn y casgliad cenedlaethol yn Sain Ffagan ac yn Amgueddfa Wlân Cymru, lle mae’r gwyddiau’n dal i droi.[[cite:" + _K + "bed," + _K + "wool]]",
    "## Darllen Rhagor",
    "Y lleoedd gorau i weld y wisg yw Amgueddfa Werin Cymru, Sain Ffagan, ac Amgueddfa Wlân Cymru yn Nre-fach Felindre, a Chasgliadau Ar-lein Amgueddfa Cymru, lle gellir astudio’r betgynau, y peisiau a’r hetiau’n fanwl. Adrodda’r Bywgraffiadur Cymreig hanes bywyd Arglwyddes Llanofer, ac adrodda erthygl Michael Freeman yng Nghylchgrawn Llyfrgell Genedlaethol Cymru hanes printiau’r wisg. Mae gan Gasgliad y Werin brintiau Cambrian Costumes a braslun Salem.",
    "I mi, y wisg Gymreig yw un o’r pethau mwyaf balch yn y wlad. Fe’i gwnaed o wlân Cymru gan ddwylo Cymreig; fe’i gwisgwyd i’r farchnad, i’r capel ac i’r cae gwair gan y gwragedd a ddaliai gartrefi Cymru ynghyd; fe’i hyrwyddwyd gan Wenynen Gwent ochr yn ochr â’r iaith ei hun; ac fe’i gwisgir o hyd, bob cyntaf o Fawrth, gan ferched bach nad ydynt efallai’n gwybod ei holl hanes ond sy’n gwybod yn iawn mai eiddo iddynt hwy yw hi. Hir y parhao Cymru i wisgo’i lliwiau ei hun.",
]

STORY = dict(id="welsh-costume", era="revival", art="book", mins=11, figs={},
  people=["lady-llanover"], places=["stfagans"],
  links=[("person-lady-llanover.html", "Lady Llanover", "Arglwyddes Llanofer"),
         ("story-wool-and-the-looms.html", "Wool, flannel and the looms of Wales", "Gwlân, gwlanen a gwyddiau Cymru"),
         ("story-eisteddfod.html", "The Eisteddfod", "Yr Eisteddfod"),
         ("story-chapels.html", "Chapels of Wales", "Capeli Cymru"),
         ("place-stfagans.html", "St Fagans National Museum of History", "Amgueddfa Werin Cymru, Sain Ffagan"),
         ("symbols.html", "Symbols of Wales", "Symbolau Cymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The Welsh costume, from the bedgowns, flannel petticoats, shawls and tall hats of the country women of the 1700s and 1800s, woven from Welsh wool, to Lady Llanover’s prize essay of 1834, the costume prints, Vosper’s Salem with Siân Owen, and the national dress worn every St David’s Day.",
  sumCy="Y wisg Gymreig, o fetgynau, peisiau gwlanen, siolau a hetiau tal gwragedd gwlad y 1700au a’r 1800au, wedi’u gwehyddu o wlân Cymru, hyd at draethawd buddugol Arglwyddes Llanofer yn 1834, printiau’r wisg, Salem Vosper gyda Siân Owen, a’r wisg genedlaethol a wisgir bob Gŵyl Ddewi.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "welsh-costume": dict(cy_slug="gwisg-gymreig", picture="c:Salem (5141231).jpg",
        related=["wool-and-the-looms", "eisteddfod", "chapels"],
        subjects=[], dwb=[],
        refs=[(_W, "Marion Löffler", "HALL, AUGUSTA (Gwenynen Gwent), Lady Llanover", "Dictionary of Welsh Biography, 2016",
               "Her life, the 1834 essay, the flannel prizes and the triple harp.",
               "Ei bywyd, traethawd 1834, y gwobrau gwlanen a’r delyn deires.", _DWB),
              (_B, "Michael Freeman", "Lady Llanover and the Welsh Costume Prints", "National Library of Wales Journal 34, no. 2 (2007)",
               "The story of the Llanover watercolours and the costume prints made from them.",
               "Hanes dyfrlliwiau Llanofer a’r printiau gwisg a wnaed ohonynt.", ""),
              (_W, "Amgueddfa Cymru – Museum Wales", "Collections Online: Welsh costume", "online",
               "Bedgowns, petticoats, shawls and tall hats in the national collection.",
               "Betgynau, peisiau, siolau a hetiau tal yn y casgliad cenedlaethol.", _BED),
              (_W, "People’s Collection Wales", "Welsh Costume: Cambrian Costumes, prints", "online",
               "The thirteen Llanover costume prints of about 1835.",
               "Tri phrint ar ddeg gwisg Llanofer o tua 1835.", _PRINTS),
              (_W, "National Museums Liverpool", "Salem, by Sydney Curnow Vosper", "Lady Lever Art Gallery, online",
               "The painting of Siân Owen at Capel Salem, 1908.",
               "Y llun o Siân Owen yng Nghapel Salem, 1908.", _SALEM)]),
}
