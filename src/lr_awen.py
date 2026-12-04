"""The Awen /|\\: the Three Rays of Light, a ten-minute symbol page
(story-the-awen.html, /en/long-reads/the-awen, /cy/erthyglau/yr-awen).
Asked for by Ifan on 4 December 2026 ("the arwen symbol, the 3 lines ... a page on it? Add it to Welsh symbols?"):
a full page that sits in the Welsh symbols hub (SYMBOLS in src/features.py, SYMBOL_PAGES in build.py).

Read for this page: Geiriadur Prifysgol Cymru on the word awen; the Historia Brittonum, ch. 62 (Talhaearn Tad Awen);
the Book of Taliesin (National Library of Wales; texts on maryjones.us); Gerald of Wales, Description of Wales,
book 1, ch. 16 (the awenyddion), Colt Hoare's translation; Dictionary of Welsh Biography on Iolo Morganwg
(Primrose Hill, Carmarthen 1819); Barddas, ed. J. Williams ab Ithel (1862) (Einigan, Menw, the three rays);
Amgueddfa Cymru on the Gorsedd at Carmarthen in 1819 and on the gorseddau of Cornwall and Brittany.
House rules (EDITORIAL.md): proud; voice "I"; Iolo told proudly; tradition told as tradition; no "Celts".
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_GPC = "https://geiriadur.ac.uk/gpc/gpc.html?awen"
_HB = "https://sourcebooks.fordham.edu/basis/nennius-full.asp"
_NLW = "https://www.library.wales/discover/digital-gallery/manuscripts/the-middle-ages/book-of-taliesin"
_MJ = "https://www.maryjones.us/ctexts/llyfrtaliesin.html"
_GER = "https://archive.org/details/itinerarythroug00girauoft"
_DWB = "https://biography.wales/article/s-WILL-EDW-1747"
_BAR = "https://archive.org/details/barddasoracolle00willgoog"
_MUS = "https://museum.wales/articles/1141/Eisteddfod-and-Gorsedd-join-forces"
_MUS2 = "https://museum.wales/blog/1137/Gorseddau-outside-Wales/"

_K = "lr-awen-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("gpc", "GPC, awen", "GPC, awen", "Geiriadur Prifysgol Cymru: awen", "University of Wales Dictionary", "Geiriadur Prifysgol Cymru",
         "Awen: poetic inspiration, the muse, the poet’s gift; found in the earliest Welsh poetry; the dictionary links it with the old root of awel, ‘breeze’, the idea of breath.",
         "Awen: ysbrydoliaeth farddol, y gallu i farddoni; i’w chael yn y farddoniaeth Gymraeg gynharaf; cysyllta’r geiriadur hi â hen wreiddyn awel, y syniad o anadl.",
         _GPC, "cy"),
    _src("hb", "Historia Brittonum, ch. 62", "Historia Brittonum, pen. 62", "Historia Brittonum", "Fordham University, Medieval Sourcebook (translation)", "Prifysgol Fordham, Medieval Sourcebook (cyfieithiad)",
         "Chapter 62, written about 829: Talhaearn Tad Awen was famed in poetry at that time, with Neirin (Aneirin), Taliesin, Bluchbard and Cian.",
         "Pennod 62, a ysgrifennwyd tua 829: roedd Talhaearn Tad Awen yn enwog mewn barddoniaeth yr adeg honno, gyda Neirin (Aneirin), Taliesin, Bluchbard a Chian.",
         _HB),
    _src("nlw", "NLW, the Book of Taliesin", "LlGC, Llyfr Taliesin", "The Book of Taliesin (Peniarth MS 2)", "National Library of Wales", "Llyfrgell Genedlaethol Cymru",
         "The Book of Taliesin, written in the first half of the fourteenth century, holds the poems sung in the name of Taliesin, among them poems of the poet’s gift and the cauldron of inspiration.",
         "Ysgrifennwyd Llyfr Taliesin yn hanner cyntaf y bedwaredd ganrif ar ddeg, ac mae’n cadw’r cerddi a ganwyd yn enw Taliesin, yn eu plith gerddi am ddawn y bardd a phair yr awen.",
         _NLW),
    _src("mj", "Llyfr Taliesin (texts)", "Llyfr Taliesin (testunau)", "Llyfr Taliesin", "Mary Jones, Celtic Literature Collective", "Mary Jones, Celtic Literature Collective",
         "The Welsh texts of the poems of the Book of Taliesin, including Kadeir Kerrituen and Angar Kyfyndawt, in which the poet speaks of the awen.",
         "Testunau Cymraeg cerddi Llyfr Taliesin, gan gynnwys Kadeir Kerrituen ac Angar Kyfyndawt, lle mae’r bardd yn sôn am yr awen.",
         _MJ),
    _src("ger", "Gerald of Wales, Description of Wales, 1.16", "Gerallt Gymro, Disgrifiad o Gymru, 1.16", "The Itinerary through Wales and the Description of Wales",
         "Giraldus Cambrensis, translated by Sir Richard Colt Hoare (Everyman edition)", "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare (argraffiad Everyman)",
         "Book 1, chapter 16: the awenyddion, ‘people inspired’, found only in Wales; asked about a doubtful matter, they are carried out of themselves and speak in riddles, and the answer is found by one who listens with skill; they are woken as from sleep; some say the gift came in dreams, as if sweet milk or honey were poured on their lips; they call on the true and living God and the Holy Trinity; Gerald compares them with the prophets of Scripture.",
         "Llyfr 1, pennod 16: yr awenyddion, ‘pobl ysbrydoledig’, na cheir mohonynt ond yng Nghymru; o’u holi am fater ansicr, cânt eu cludo allan ohonynt eu hunain a llefaru mewn dirgelion, a chaiff yr ateb gan un a wrendy’n fedrus; deffroir hwy fel o gwsg; dywed rhai y daeth y ddawn mewn breuddwydion, fel pe tywelltid llaeth melys neu fêl ar eu gwefusau; galwant ar y gwir a’r bywiol Dduw a’r Drindod Sanctaidd; cymhara Gerallt hwy â phroffwydi’r Ysgrythur.",
         _GER),
    _src("dwb", "DWB, Iolo Morganwg", "Y Bywgraffiadur, Iolo Morganwg", "WILLIAMS, EDWARD (Iolo Morganwg; 1747–1826)", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Iolo Morganwg, poet, antiquary and stonemason of Glamorgan, explained the teachings of the bards and held gorseddau on Primrose Hill in London; when the Dyfed society held an eisteddfod at Carmarthen in 1819 he made the Gorsedd an essential part of it.",
         "Iolo Morganwg, bardd, hynafiaethydd a saer maen o Forgannwg, a eglurodd ddysgeidiaeth y beirdd ac a gynhaliodd orseddau ar Fryn y Briallu yn Llundain; pan gynhaliodd Cymdeithas Dyfed eisteddfod yng Nghaerfyrddin yn 1819 gwnaeth yr Orsedd yn rhan hanfodol ohoni.",
         _DWB),
    _src("bar", "Barddas (1862)", "Barddas (1862)", "Barddas; or, a Collection of Original Documents, Illustrative of the Theology, Wisdom, and Usages of the Bardo-Druidic System of the Isle of Britain",
         "J. Williams ab Ithel, ed., Welsh MSS Society, Llandovery, 1862", "J. Williams ab Ithel, gol., Cymdeithas Llawysgrifau Cymreig, Llanymddyfri, 1862",
         "From Iolo Morganwg’s papers: God spoke His name and the worlds sprang into being; the name was shown as three rays of light, /|\\; Einigan the Giant saw the three rays and all knowledge in them and cut them on rods of rowan; Menw son of the Three Shouts found the rods again and the knowledge was recovered.",
         "O bapurau Iolo Morganwg: lleisiodd Duw ei enw a neidiodd y bydoedd i fod; dangoswyd yr enw fel tri phelydryn o oleuni, /|\\; gwelodd Einigan Gawr y tri phelydryn a phob gwybodaeth ynddynt a’u torri ar wiail criafol; cafodd Menw fab y Teirgwaedd y gwiail eto ac adferwyd y wybodaeth.",
         _BAR),
    _src("mus", "Amgueddfa Cymru, Eisteddfod and Gorsedd join forces", "Amgueddfa Cymru, Yr Eisteddfod a’r Orsedd yn uno", "Eisteddfod and Gorsedd join forces",
         "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "The Gorsedd ceremony in the garden of the Ivy Bush at Carmarthen in 1819, when Iolo Morganwg joined his Gorsedd to the eisteddfod; his sword from that day is kept by the museum.",
         "Seremoni’r Orsedd yng ngardd yr Ivy Bush yng Nghaerfyrddin yn 1819, pan unodd Iolo Morganwg ei Orsedd â’r eisteddfod; cedwir ei gleddyf o’r dydd hwnnw gan yr amgueddfa.",
         _MUS),
    _src("mus2", "Amgueddfa Cymru, Gorseddau outside Wales", "Amgueddfa Cymru, Gorseddau y tu allan i Gymru", "Gorseddau outside Wales",
         "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "The Gorsedd of Wales gave rise to sister gorseddau in Brittany and Cornwall in the twentieth century, which keep its ceremonies and its sign.",
         "Rhoddodd Gorsedd Cymru fod i chwaer-orseddau yn Llydaw a Chernyw yn yr ugeinfed ganrif, sy’n cadw ei seremonïau a’i harwydd.",
         _MUS2),
])

TITLE = "The Awen: the Three Rays of Light"
TITLE_CY = "Yr Awen: y Tri Phelydryn o Oleuni"

P_EN = [
    "Three short lines, the outer two leaning in to meet above the one in the middle: /|\\. Anyone who has watched the Gorsedd process at the National Eisteddfod has seen it, on banners and badges, on the robes of the bards and on the prizes of the week. In Cymraeg (Welsh) it is called the Nod Cyfrin, the mystic mark, and more simply the Awen. It is the sign of the gift that the Cymry (the Welsh) have prized above almost any other: the gift of the poet.",
    "The sign is two hundred years old; the word behind it is far older, as old as Welsh poetry itself. This is the story of both: the awen of Taliesin and Aneirin and the poets of the princes, the inspired awenyddion whom Gerald of Wales met in the 1190s, the three rays of light that Iolo Morganwg gave the Gorsedd of the Bards, and the place the Awen holds at the Eisteddfod today.",
    "|| What | The Awen, /|\\, the Nod Cyfrin (‘mystic mark’) of the Gorsedd of the Bards",
    "|| The word | Awen: poetic inspiration, the poet’s gift; from the old root of awel, ‘breeze’, the idea of breath",
    "|| Earliest record | ‘Talhaearn Tad Awen’, Talhaearn Father of the Awen, in the Historia Brittonum, about 829",
    "|| The awenyddion | Inspired seers described by Gerald of Wales in his Description of Wales, 1194",
    "|| The sign | Given to the Gorsedd by Iolo Morganwg, first held on Primrose Hill, London, 21 June 1792",
    "|| Today | On the banner, regalia and ceremonies of Gorsedd Cymru at the National Eisteddfod, and of the gorseddau of Cornwall and Brittany",
    "|| How we know | Early chronicle and recorded: the old poetry, Gerald’s book, Iolo’s papers and the Gorsedd’s own record",
    "## A Word as Old as Welsh Poetry",
    "Awen is one of the great words of Cymraeg. It means poetic inspiration, the gift that comes to a poet and makes the poem, and it has meant that for as long as the language has been written down. Geiriadur Prifysgol Cymru, the great dictionary of the language, links it with the same old root as awel, a breeze: the awen is a breath, something that blows into the poet from outside and fills him.[[cite:" + _K + "gpc]] To this day the Cymry say of a poet that the awen is on him, or that his awen has run dry, and a man or woman of real gift is awenydd, one who has the awen.",
    "The first time the word is written down, it is part of a poet’s name. The Historia Brittonum, the history of the Britons gathered in Gwynedd about the year 829, stops in its account of the wars of the North to name the poets who were famous in that age. First comes Talhaearn Tad Awen, Talhaearn the Father of the Awen; then Neirin, that is Aneirin, and Taliesin, Bluchbard and Cian, all famed at the same time in British poetry.[[cite:" + _K + "hb]] Nothing of Talhaearn’s verse survives, but his title says how his own people saw him: not merely a good poet, but the source from which the gift ran down to those who came after.",
    "> At that time, Talhaearn Tad Awen was famed in poetry, and Neirin, and Taliesin and Bluchbard, and Cian, who is called Gwenith Gwawd, were all famous at the same time in British poetry. | Historia Brittonum, chapter 62, about 829",
    "## Taliesin and Aneirin",
    "Of the poets in that list, two speak to us still. Aneirin’s Y Gododdin, the elegy for the three hundred men of the Gododdin who rode to Catraeth, is the oldest long poem in Cymraeg, kept in the Book of Aneirin of the thirteenth century. Taliesin’s praise of Urien of Rheged and his son Owain stands beside it. These are the Cynfeirdd, the first poets, and every Welsh poet since has looked back to them as the founders of the craft, the first to carry the awen.",
    "!! trea-book-aneirin",
    "The Book of Taliesin, written in the first half of the fourteenth century and now in the National Library of Wales at Aberystwyth, holds the poems sung in Taliesin’s name.[[cite:" + _K + "nlw]] In many of them the voice of the poet is the voice of the awen itself. In Kadeir Kerrituen, the Chair of Ceridwen, and in Angar Kyfyndawt, the poet tells where his gift comes from: he sings the awen, he says, and brings it up from the deep; it is the knowledge of the world’s making and of all that has been, and it was given to him by God.[[cite:" + _K + "mj]] In these poems the awen is not a passing mood. It is a gift of knowledge, poured into the poet, that lets him see what other men cannot.",
    "!! trea-book-taliesin",
    "Out of those poems grew the best-loved story of the awen, the story of Taliesin’s birth. Ceridwen, the wise woman of Llyn Tegid, boiled a cauldron for a year and a day to brew for her son the gift of awen and knowledge. The boy Gwion Bach, set to stir it, caught on his thumb the three drops that held all its virtue, put his thumb to his mouth, and knew all things. Ceridwen chased him through every shape of beast and bird and fish, swallowed him as a grain of wheat, and bore him again; set adrift in a coracle, he was found in a salmon weir and named Taliesin, ‘radiant brow’. So the pair Ceridwen, Ceridwen’s cauldron, became for the poets of Wales the very cauldron of the awen, and I think it no accident that the gift comes in three drops.",
    "## The Gift of God in the Courts of the Princes",
    "The poets of the princes, the Gogynfeirdd of the twelfth and thirteenth centuries, kept the word at the heart of their craft. Cynddelw Brydydd Mawr, Meilyr Brydydd, Gwalchmai and the rest were trained men, masters of strict metres and of a learned, ringing language, and they held the highest place at court beside the king. Yet none of them thought his skill was his own. When they began their great poems, in praise of a living prince or in mourning for a dead one, they would turn first to God and ask Him for the awen, for the gift to sing worthily. The awen was God’s, lent to the poet, and the poet gave it back in praise.",
    "That is the thread that runs through the whole long story of Welsh poetry. The awen is given, not made. A poet may train for twenty years in the metres and the lore, and the craft is his to learn; but the gift that turns craft into poetry comes from beyond him. The old Welsh poets would have understood exactly what the hymn-writers of the eighteenth century meant when they asked for fire from above.",
    "## Gerald of Wales and the Awenyddion",
    "In the spring of 1188 Gerald of Wales rode round the country with Archbishop Baldwin, and a few years later, about 1194, he wrote his Description of Wales, the first book ever written to describe the Cymry as a people. Gerald was half Welsh, a grandson of Nest, daughter of Rhys ap Tewdwr, and he wrote of his mother’s people with an eye that missed nothing. Among the wonders of the land he set down one that he said could be found nowhere else.",
    "> There are certain persons in Cambria, whom you will find nowhere else, called Awenyddion, or people inspired. | Gerald of Wales, Description of Wales, book 1, chapter 16, translated by Sir Richard Colt Hoare",
    "When someone came to the awenyddion with a doubtful matter, Gerald says, they were carried out of themselves as if a spirit had taken hold of them. They did not answer plainly, but poured out a stream of words, some of them seeming empty, and somewhere in the stream lay the answer, which a listener with skill would find. When it was over they had to be shaken, as from a deep sleep, and they could not remember what they had said. Some told Gerald that the gift had come to them in their dreams: it seemed to them that sweet milk or honey was poured on their lips, or that a written page was laid on their mouths, and when they woke they had the gift. And before they spoke, they called on the true and living God and on the Holy Trinity, and prayed that their sins would not keep them from finding the truth.[[cite:" + _K + "ger]]",
    "!! person-gerallt-gymro",
    "Gerald, a churchman and a careful one, did not mock them. He set them beside the prophets of the Bible, and beside Myrddin, the prophet of the Britons, and he concluded that their gift was a real one. It is one of the most remarkable things in all the old books about Wales: eight hundred years ago, in the hills of Wales, there were men and women whose very name was taken from the awen, people through whom the breath of inspiration spoke, as it spoke through the poets.",
    "## Iolo Morganwg and the Three Rays",
    "The man who gave the awen its sign was Edward Williams, Iolo Morganwg, the stonemason poet of Flemingston in the Vale of Glamorgan. Iolo spent his life gathering and copying the old manuscripts of Wales, walking the length of the country to find them, and he set out to show the world that the bards of Wales were the heirs of the ancient druids of Britain, keepers of a wisdom handed down unbroken from the days before Rome.",
    "!! person-iolo-morganwg",
    "On 21 June 1792, the day of the summer solstice, which the bards called Alban Hefin, Iolo held the first Gorsedd of the Bards of the Island of Britain on Primrose Hill in London, in a circle of small stones that he carried in his pockets.[[cite:" + _K + "dwb]] He gave the Gorsedd three orders, the Druids, the Bards and the Ovates; he gave it its motto, Y Gwir yn erbyn y Byd, the Truth against the World; and he gave it its sign, the three rays of light falling from a single point, /|\\. He called it the Nod Cyfrin, the mystic mark, the sign of the awen.",
    "The meaning of the sign is told in the writings Iolo left, which were gathered after his death and printed at Llandovery in 1862 as Barddas. When God first spoke His name, Barddas says, all the worlds sprang into being at the word, and the name was seen as three rays of light. Long afterwards Einigan the Giant, the first man, saw the three rays, and in them all the knowledge that ever was or will be; he cut them on three rods of rowan so that the knowledge would not be lost. When the people began to worship the rods instead of the God who gave them, Einigan broke them, and he died of grief. A year and a day later, Menw son of the Three Shouts found three rods of rowan growing from Einigan’s mouth, with all the knowledge written on them, and so it was recovered and taught.[[cite:" + _K + "bar]]",
    "So for Iolo the three rays were the light of God’s own name, the first word of creation, and the source of all knowledge and all poetry. The awen of the poet was a ray of that same light. That is why the Nod Cyfrin is drawn as rays spreading down from a point above: the gift comes down from God to the one who receives it.",
    "## What the Three Rays Mean",
    "A sign as simple as /|\\ gathers meanings, and the Awen has gathered many. The three points of light above the rays stand for the light of God, and the three rays for the gift that comes down from them. Many members of the Gorsedd have read the three rays as love, truth and justice, the three things a poet must serve. Others see the three orders of the Gorsedd itself, Druid, Bard and Ovate, united in one sign. Iolo, who loved the old triads of Wales, those sayings that gather wisdom in threes, would have smiled at every one of these readings, for in his teaching nearly everything worth knowing came in threes.",
    "Iolo also tied the Gorsedd to the turning of the sun. Its gatherings were to be held in the open air, in the eye of the sun and the face of the light, at the solstices and equinoxes, and some see in the three rays the sun rising at midwinter, at the equinox and at midsummer. However it is read, the meaning at its heart has not changed: the Awen is the light of inspiration, given from above.",
    "Iolo also gave the Gorsedd its prayer, Gweddi’r Orsedd, which is still spoken at every ceremony, and it reads like a commentary on the sign. It climbs, step by step, from God’s protection to the love of God: give, O God, thy protection; and in protection, strength; and in strength, understanding; and in understanding, knowledge; and in knowledge, the knowledge of justice; and in the knowledge of justice, the love of it; and in that love, the love of all existences; and in the love of all existences, the love of God. God and all goodness.",
    "## Carmarthen, 1819: the Gorsedd Joins the Eisteddfod",
    "For more than twenty years Iolo’s Gorsedd met where it could. Then in July 1819 the Dyfed society held an eisteddfod at Carmarthen, and Iolo, now over seventy, made sure the Gorsedd was part of it. In the garden of the Ivy Bush inn he laid out a circle of small stones and held a Gorsedd within it, admitting new bards with the white, blue and green ribbons of the three orders.[[cite:" + _K + "dwb," + _K + "mus]] Amgueddfa Cymru still keeps the sword he used that day. From Carmarthen onward the Gorsedd and the eisteddfod went together, and when the National Eisteddfod took its modern form in the second half of the nineteenth century, the Gorsedd and its sign went with it.",
    "!! druid-cynan-1952",
    "In the 1890s the Gorsedd was given the regalia it still uses, the Archdruid’s crown and breastplate and the great banner, and on them the Awen took its place as the badge of the whole order. When the Gorsedd processes to its circle of stones, the banner goes before it, and the Nod Cyfrin goes with it.",
    "## The Awen at the Eisteddfod Today",
    "Every August, when the National Eisteddfod comes to a new field, north and south in turn, the Gorsedd gathers in its robes: white for the Druids, blue for the Bards, green for the Ovates. Its members are poets and writers, musicians and teachers, sportsmen and scientists, men and women honoured for their service to Wales and to Cymraeg. The Archdruid, chosen from among those who have won the highest prizes of the Eisteddfod, leads them.",
    "The greatest moments of the week are the Crowning and the Chairing. A winning poet, known until then only by a pen name, is asked to stand when the trumpets sound; the Gorsedd forms round the stage; the Grand Sword is drawn part of the way from its sheath, three times, as the Archdruid asks, ‘A oes heddwch?’, Is there peace?, and each time the whole pavilion answers ‘Heddwch!’; it is never drawn out in full, because ever since Iolo’s first Gorsedd in 1792 the bards have shown that they meet in peace.[[cite:g12-mw-gorsedd]] Then the new poet is crowned or chaired, and the Awen hangs above the stage on the banner of the Gorsedd. It is the old word given a home: the awen of Taliesin, honoured before thousands of the Cymry and before the cameras of the nation.",
    "The sign has spread beyond Wales too. The Cymry gave the Gorsedd to their cousins: the Breton Gorsedd was founded at the start of the twentieth century, and Gorsedh Kernow, the Gorsedd of Cornwall, was set up at the stone circle of Boscawen-Un in 1928 with the help of the Archdruid of Wales. Both keep the Awen as their sign.[[cite:" + _K + "mus2]] Today the three rays are worn as jewellery, cut into stones, printed on books and painted on walls across Wales and far beyond, and many who wear it have never seen a Gorsedd at all. But every one of them is wearing a sign that began in Wales, with a stonemason poet of Glamorgan and a word as old as the Welsh language.",
    "## Why the Awen Matters",
    "It says something about a nation that the sign it gives its highest honour is not a sword or a crown but a ray of inspiration. The Cymry have always honoured their poets above their soldiers and their lawyers; under the laws of Hywel Dda the chief poet had his own seat in the hall, and every Welsh prince kept a poet who could raise his name or bring it down. That honour has never left us. A farmer, a quarryman or a minister could, and still can, stand up in the pavilion as the winner of the Chair, and the whole of Wales will rise for them.",
    "When I see the three rays on the Gorsedd banner, I see the whole story in one mark: Talhaearn, Father of the Awen; Taliesin with Ceridwen’s three drops; the awenyddion praying to the Trinity before they spoke; Iolo in his circle of pocket stones on Primrose Hill; and a young poet rising in the pavilion to the sound of the trumpets. The awen is the breath of Wales, and the Nod Cyfrin is its sign.",
    "## Reading More",
    "The Book of Taliesin can be seen online through the National Library of Wales, and the Welsh texts of its poems are on the Celtic Literature Collective. Gerald of Wales’s Description of Wales, in Colt Hoare’s translation, is free to read, and its chapter on the awenyddion is short and well worth reading in full. The Dictionary of Welsh Biography tells Iolo Morganwg’s life, and Barddas, the book made from his papers, is free on the Internet Archive. On this site, the long reads on Iolo Morganwg, the druids and the Eisteddfod carry the story further.",
]

P_CY = [
    "Tair llinell fer, a’r ddwy allanol yn gwyro i mewn i gwrdd uwchben yr un yn y canol: /|\\. Mae pawb a wyliodd orymdaith yr Orsedd yn yr Eisteddfod Genedlaethol wedi’i gweld, ar faneri a bathodynnau, ar wisgoedd y beirdd ac ar wobrau’r wythnos. Y Nod Cyfrin yw ei henw, ac yn symlach yr Awen. Hi yw arwydd y ddawn a brisiodd y Cymry uwchlaw bron pob dawn arall: dawn y bardd.",
    "Dau gan mlwydd oed yw’r arwydd; mae’r gair y tu ôl iddo’n llawer hŷn, mor hen â barddoniaeth Gymraeg ei hun. Dyma hanes y ddau: awen Taliesin ac Aneirin a beirdd y tywysogion, yr awenyddion y cyfarfu Gerallt Gymro â hwy yn y 1190au, y tri phelydryn o oleuni a roddodd Iolo Morganwg i Orsedd y Beirdd, a lle’r Awen yn yr Eisteddfod heddiw.",
    "|| Beth | Yr Awen, /|\\, Nod Cyfrin Gorsedd y Beirdd",
    "|| Y gair | Awen: ysbrydoliaeth farddol, dawn y bardd; o hen wreiddyn awel, y syniad o anadl",
    "|| Y cofnod cynharaf | ‘Talhaearn Tad Awen’ yn yr Historia Brittonum, tua 829",
    "|| Yr awenyddion | Gweledyddion ysbrydoledig a ddisgrifiodd Gerallt Gymro yn ei Ddisgrifiad o Gymru, 1194",
    "|| Yr arwydd | Rhodd Iolo Morganwg i’r Orsedd, a gynhaliwyd gyntaf ar Fryn y Briallu, Llundain, 21 Mehefin 1792",
    "|| Heddiw | Ar faner, gwisgoedd a seremonïau Gorsedd Cymru yn yr Eisteddfod Genedlaethol, ac ar orseddau Cernyw a Llydaw",
    "|| Sut y gwyddom | Cronicl cynnar a chofnodedig: yr hen farddoniaeth, llyfr Gerallt, papurau Iolo a chofnod yr Orsedd ei hun",
    "## Gair Mor Hen â Barddoniaeth Gymraeg",
    "Awen yw un o eiriau mawr y Gymraeg. Ysbrydoliaeth farddol yw ei hystyr, y ddawn sy’n dod i fardd ac yn gwneud y gerdd, ac felly y bu cyhyd ag yr ysgrifennwyd yr iaith. Cysyllta Geiriadur Prifysgol Cymru hi â’r un hen wreiddyn ag awel: anadl yw’r awen, rhywbeth sy’n chwythu i’r bardd o’r tu allan ac yn ei lenwi.[[cite:" + _K + "gpc]] Hyd heddiw dywed y Cymry fod yr awen ar fardd, neu fod ei awen wedi sychu, a gelwir gŵr neu wraig o wir ddawn yn awenydd.",
    "Y tro cyntaf yr ysgrifennwyd y gair, roedd yn rhan o enw bardd. Mae’r Historia Brittonum, hanes y Brythoniaid a gasglwyd yng Ngwynedd tua’r flwyddyn 829, yn oedi yn ei hanes am ryfeloedd y Gogledd i enwi’r beirdd a oedd yn enwog yn yr oes honno. Yn gyntaf daw Talhaearn Tad Awen; yna Neirin, sef Aneirin, a Thaliesin, Bluchbard a Chian, i gyd yn enwog yr un pryd ym marddoniaeth y Brythoniaid.[[cite:" + _K + "hb]] Nid oes dim o waith Talhaearn wedi goroesi, ond mae ei deitl yn dweud sut y gwelai ei bobl ef: nid bardd da yn unig, ond y ffynnon y llifodd y ddawn ohoni at y rhai a ddaeth ar ei ôl.",
    "> Yr adeg honno roedd Talhaearn Tad Awen yn enwog mewn barddoniaeth, a Neirin, a Thaliesin a Bluchbard, a Chian, a elwir Gwenith Gwawd, i gyd yn enwog yr un pryd ym marddoniaeth y Brythoniaid. | Historia Brittonum, pennod 62, tua 829",
    "## Taliesin ac Aneirin",
    "O’r beirdd yn y rhestr honno, mae dau yn siarad â ni o hyd. Y Gododdin Aneirin, y farwnad i dri chant o wŷr y Gododdin a aeth i Gatraeth, yw’r gerdd hir hynaf yn y Gymraeg, a gedwir yn Llyfr Aneirin o’r drydedd ganrif ar ddeg. Saif mawl Taliesin i Urien Rheged a’i fab Owain wrth ei hochr. Dyma’r Cynfeirdd, y beirdd cyntaf, ac mae pob bardd Cymraeg ers hynny wedi edrych yn ôl atynt fel sylfaenwyr y grefft, y cyntaf i gario’r awen.",
    "!! trea-book-aneirin",
    "Mae Llyfr Taliesin, a ysgrifennwyd yn hanner cyntaf y bedwaredd ganrif ar ddeg ac sydd bellach yn Llyfrgell Genedlaethol Cymru yn Aberystwyth, yn cadw’r cerddi a ganwyd yn enw Taliesin.[[cite:" + _K + "nlw]] Mewn llawer ohonynt llais yr awen ei hun yw llais y bardd. Yn Kadeir Kerrituen, Cadair Ceridwen, ac yn Angar Kyfyndawt, dywed y bardd o ble y daw ei ddawn: canu’r awen y mae, meddai, a’i dwyn o’r dwfn; gwybodaeth creu’r byd a’r cyfan a fu yw hi, a Duw a’i rhoddodd iddo.[[cite:" + _K + "mj]] Yn y cerddi hyn nid hwyl dros dro yw’r awen. Rhodd o wybodaeth ydyw, wedi’i thywallt i’r bardd, sy’n gadael iddo weld yr hyn na wêl eraill.",
    "!! trea-book-taliesin",
    "O’r cerddi hynny y tyfodd hoff stori’r awen, hanes geni Taliesin. Berwodd Ceridwen, gwraig ddoeth Llyn Tegid, bair am flwyddyn a diwrnod i ddarparu i’w mab ddawn awen a gwybodaeth. Daliodd y bachgen Gwion Bach, a osodwyd i’w droi, y tri diferyn a oedd yn dal ei holl rinwedd ar ei fawd, rhoddodd ei fawd yn ei geg, a gwyddai bob peth. Ymlidiodd Ceridwen ef drwy bob ffurf ar fwystfil ac aderyn a physgodyn, ei lyncu fel gronyn o wenith, a’i eni eto; wedi’i fwrw i’r môr mewn cwrwgl, fe’i cafwyd mewn cored eog a’i enwi’n Daliesin, ‘tal disglair’. Felly daeth pair Ceridwen yn bair yr awen ei hun i feirdd Cymru, ac nid damwain, dybiaf i, yw bod y ddawn yn dod mewn tri diferyn.",
    "## Rhodd Duw yn Llysoedd y Tywysogion",
    "Cadwodd beirdd y tywysogion, Gogynfeirdd y ddeuddegfed a’r drydedd ganrif ar ddeg, y gair wrth galon eu crefft. Gwŷr hyfforddedig oedd Cynddelw Brydydd Mawr, Meilyr Brydydd, Gwalchmai a’r lleill, meistri’r mesurau caeth ac iaith ddysgedig, soniarus, a hwy a gâi’r lle uchaf yn y llys wrth ochr y brenin. Eto nid oedd yr un ohonynt yn credu mai ei eiddo ef ei hun oedd ei fedr. Wrth ddechrau eu cerddi mawr, i foli tywysog byw neu i alaru am un marw, troent yn gyntaf at Dduw a gofyn iddo am awen, am y ddawn i ganu’n deilwng. Duw biau’r awen, wedi’i benthyg i’r bardd, a rhoddai’r bardd hi’n ôl mewn mawl.",
    "Dyna’r edau sy’n rhedeg drwy holl hanes hir barddoniaeth Gymraeg. Rhodd yw’r awen, nid peth a wneir. Gall bardd ddysgu am ugain mlynedd yn y mesurau a’r llên, a’i eiddo ef yw’r grefft i’w dysgu; ond daw’r ddawn sy’n troi crefft yn farddoniaeth o’r tu hwnt iddo. Byddai’r hen feirdd wedi deall yn union beth a olygai emynwyr y ddeunawfed ganrif wrth ofyn am dân oddi uchod.",
    "## Gerallt Gymro a’r Awenyddion",
    "Yng ngwanwyn 1188 marchogodd Gerallt Gymro o gwmpas y wlad gyda’r Archesgob Baldwin, ac ychydig flynyddoedd wedyn, tua 1194, ysgrifennodd ei Ddisgrifiad o Gymru, y llyfr cyntaf erioed i ddisgrifio’r Cymry fel pobl. Hanner Cymro oedd Gerallt, ŵyr i Nest ferch Rhys ap Tewdwr, ac ysgrifennodd am bobl ei fam â llygad na chollai ddim. Ymhlith rhyfeddodau’r wlad cofnododd un na ellid, meddai, ei chael yn unman arall.",
    "> There are certain persons in Cambria, whom you will find nowhere else, called Awenyddion, or people inspired. | Gerallt Gymro, Disgrifiad o Gymru, llyfr 1, pennod 16, cyfieithiad Syr Richard Colt Hoare",
    "Pan ddeuai rhywun at yr awenyddion â mater ansicr, medd Gerallt, fe’u cludid allan ohonynt eu hunain fel pe bai ysbryd wedi gafael ynddynt. Nid atebent yn blaen, ond tywallt ffrwd o eiriau, rhai’n ymddangos yn wag, ac yn rhywle yn y ffrwd gorweddai’r ateb, a gâi gwrandawr medrus. Wedi gorffen rhaid oedd eu hysgwyd, fel o gwsg trwm, ac ni chofient beth a ddywedasant. Dywedodd rhai wrth Gerallt mai mewn breuddwydion y daeth y ddawn iddynt: tybient fod llaeth melys neu fêl yn cael ei dywallt ar eu gwefusau, neu fod tudalen ysgrifenedig yn cael ei gosod ar eu genau, a phan ddeffroent roedd y ddawn ganddynt. A chyn llefaru, galwent ar y gwir a’r bywiol Dduw a’r Drindod Sanctaidd, a gweddïo na fyddai eu pechodau’n eu rhwystro rhag canfod y gwir.[[cite:" + _K + "ger]]",
    "!! person-gerallt-gymro",
    "Ni wawdiodd Gerallt, gŵr eglwysig gofalus, mohonynt. Fe’u gosododd wrth ochr proffwydi’r Beibl, ac wrth ochr Myrddin, proffwyd y Brythoniaid, a daeth i’r casgliad fod eu dawn yn un wir. Mae’n un o’r pethau mwyaf rhyfeddol yn holl hen lyfrau Cymru: wyth can mlynedd yn ôl, ym mryniau Cymru, roedd gwŷr a gwragedd y cymerwyd eu henw o’r awen ei hun, pobl y llefarai anadl yr ysbrydoliaeth drwyddynt, fel y llefarai drwy’r beirdd.",
    "## Iolo Morganwg a’r Tri Phelydryn",
    "Y gŵr a roddodd ei harwydd i’r awen oedd Edward Williams, Iolo Morganwg, y bardd o saer maen o Drefflemin ym Mro Morgannwg. Treuliodd Iolo ei oes yn casglu a chopïo hen lawysgrifau Cymru, gan gerdded hyd a lled y wlad i’w cael, a’i nod oedd dangos i’r byd mai beirdd Cymru oedd etifeddion hen dderwyddon Prydain, ceidwaid doethineb a drosglwyddwyd yn ddi-dor o’r dyddiau cyn Rhufain.",
    "!! person-iolo-morganwg",
    "Ar 21 Mehefin 1792, dydd hirddydd haf, a alwai’r beirdd yn Alban Hefin, cynhaliodd Iolo Orsedd gyntaf Beirdd Ynys Prydain ar Fryn y Briallu yn Llundain, mewn cylch o gerrig mân a gariodd yn ei bocedi.[[cite:" + _K + "dwb]] Rhoddodd i’r Orsedd dair urdd, y Derwyddon, y Beirdd a’r Ofyddion; rhoddodd iddi ei harwyddair, Y Gwir yn erbyn y Byd; a rhoddodd iddi ei harwydd, tri phelydryn o oleuni yn disgyn o un pwynt, /|\\. Galwodd ef y Nod Cyfrin, arwydd yr awen.",
    "Adroddir ystyr yr arwydd yn yr ysgrifau a adawodd Iolo, a gasglwyd wedi ei farw a’u hargraffu yn Llanymddyfri yn 1862 fel Barddas. Pan leisiodd Duw ei enw gyntaf, medd Barddas, neidiodd yr holl fydoedd i fod wrth y gair, a gwelwyd yr enw fel tri phelydryn o oleuni. Ymhell wedyn gwelodd Einigan Gawr, y dyn cyntaf, y tri phelydryn, ac ynddynt yr holl wybodaeth a fu ac a fydd; torrodd hwy ar dair gwialen griafol rhag i’r wybodaeth fynd ar goll. Pan ddechreuodd y bobl addoli’r gwiail yn lle’r Duw a’u rhoddodd, torrodd Einigan hwy, a bu farw o alar. Flwyddyn a diwrnod wedyn cafodd Menw fab y Teirgwaedd dair gwialen griafol yn tyfu o enau Einigan, a’r holl wybodaeth wedi’i hysgrifennu arnynt, ac felly yr adferwyd hi a’i dysgu.[[cite:" + _K + "bar]]",
    "Felly i Iolo goleuni enw Duw ei hun oedd y tri phelydryn, gair cyntaf y creu, a ffynhonnell pob gwybodaeth a phob barddoniaeth. Pelydryn o’r un goleuni oedd awen y bardd. Dyna pam y tynnir y Nod Cyfrin fel pelydrau’n lledu i lawr o bwynt uwchben: daw’r ddawn i lawr oddi wrth Dduw at yr un sy’n ei derbyn.",
    "## Ystyr y Tri Phelydryn",
    "Mae arwydd mor syml â /|\\ yn casglu ystyron, ac mae’r Awen wedi casglu llawer. Saif y tri phwynt o oleuni uwchben y pelydrau dros oleuni Duw, a’r tri phelydryn dros y ddawn a ddaw i lawr ohonynt. Darllenodd llawer o aelodau’r Orsedd y tri phelydryn fel cariad, gwirionedd a chyfiawnder, y tri pheth y mae’n rhaid i fardd eu gwasanaethu. Gwêl eraill dair urdd yr Orsedd ei hun, Derwydd, Bardd ac Ofydd, yn unedig mewn un arwydd. Byddai Iolo, a garai hen drioedd Cymru, y dywediadau sy’n casglu doethineb fesul tri, wedi gwenu ar bob un o’r darlleniadau hyn, oherwydd yn ei ddysgeidiaeth ef deuai bron popeth gwerth ei wybod yn drioedd.",
    "Clymodd Iolo’r Orsedd hefyd wrth droad yr haul. Roedd ei chynulliadau i’w cynnal yn yr awyr agored, yn wyneb haul a llygad goleuni, ar yr heuldroeon a’r cyhydnosau, a gwêl rhai yn y tri phelydryn yr haul yn codi ganol gaeaf, ar y cyhydnos a ganol haf. Sut bynnag y’i darllenir, nid yw’r ystyr wrth ei chalon wedi newid: goleuni ysbrydoliaeth yw’r Awen, wedi’i roi oddi uchod.",
    "Rhoddodd Iolo i’r Orsedd ei gweddi hefyd, Gweddi’r Orsedd, a adroddir o hyd ym mhob seremoni, ac mae’n darllen fel esboniad ar yr arwydd. Mae’n dringo, gam wrth gam, o nawdd Duw at gariad Duw: Dyro, Dduw, dy nawdd; ac yn nawdd, nerth; ac yn nerth, deall; ac yn neall, gwybod; ac yng ngwybod, gwybod y cyfiawn; ac yng ngwybod y cyfiawn, ei garu; ac o garu, caru pob hanfod; ac ym mhob hanfod, caru Duw. Duw a phob daioni.",
    "## Caerfyrddin, 1819: yr Orsedd yn Ymuno â’r Eisteddfod",
    "Am dros ugain mlynedd cyfarfu Gorsedd Iolo lle gallai. Yna ym mis Gorffennaf 1819 cynhaliodd Cymdeithas Dyfed eisteddfod yng Nghaerfyrddin, a gofalodd Iolo, dros ei ddeg a thrigain bellach, fod yr Orsedd yn rhan ohoni. Yng ngardd tafarn yr Ivy Bush gosododd gylch o gerrig mân a chynnal Gorsedd ynddo, gan dderbyn beirdd newydd â rhubanau gwyn, glas a gwyrdd y tair urdd.[[cite:" + _K + "dwb," + _K + "mus]] Mae Amgueddfa Cymru yn dal i gadw’r cleddyf a ddefnyddiodd y dydd hwnnw. O Gaerfyrddin ymlaen aeth yr Orsedd a’r eisteddfod gyda’i gilydd, a phan gymerodd yr Eisteddfod Genedlaethol ei ffurf fodern yn ail hanner y bedwaredd ganrif ar bymtheg, aeth yr Orsedd a’i harwydd gyda hi.",
    "!! druid-cynan-1952",
    "Yn y 1890au cafodd yr Orsedd yr urddwisgoedd a ddefnyddia o hyd, coron a dwyfronneg yr Archdderwydd a’r faner fawr, ac arnynt cymerodd yr Awen ei lle fel bathodyn yr holl urdd. Pan orymdeithia’r Orsedd at ei chylch cerrig, â’r faner o’i blaen, ac â’r Nod Cyfrin gyda hi.",
    "## Yr Awen yn yr Eisteddfod Heddiw",
    "Bob mis Awst, pan ddaw’r Eisteddfod Genedlaethol i faes newydd, yn y gogledd a’r de bob yn ail, ymgynnull yr Orsedd yn ei gwisgoedd: gwyn i’r Derwyddon, glas i’r Beirdd, gwyrdd i’r Ofyddion. Beirdd a llenorion yw ei haelodau, cerddorion ac athrawon, chwaraewyr a gwyddonwyr, gwŷr a gwragedd a anrhydeddwyd am eu gwasanaeth i Gymru ac i’r Gymraeg. Yr Archdderwydd, a ddewisir o blith y rhai a enillodd brif wobrau’r Eisteddfod, sy’n eu harwain.",
    "Prif eiliadau’r wythnos yw’r Coroni a’r Cadeirio. Gelwir ar y bardd buddugol, nad adwaenir ond wrth ffugenw hyd hynny, i sefyll pan gân yr utgyrn; ffurfia’r Orsedd o gwmpas y llwyfan; tynnir y Cleddyf Mawr ran o’r ffordd o’i wain, dair gwaith, wrth i’r Archdderwydd ofyn, ‘A oes heddwch?’, ac etyb yr holl bafiliwn ‘Heddwch!’ bob tro; ni thynnir mohono byth yn llawn, oherwydd er Gorsedd gyntaf Iolo yn 1792 mae’r beirdd wedi dangos eu bod yn cyfarfod mewn heddwch.[[cite:g12-mw-gorsedd]] Yna coronir neu cadeirir y bardd newydd, ac mae’r Awen yn crogi uwchben y llwyfan ar faner yr Orsedd. Yr hen air wedi cael cartref ydyw: awen Taliesin, wedi’i hanrhydeddu gerbron miloedd o’r Cymry a chamerâu’r genedl.",
    "Mae’r arwydd wedi lledu y tu hwnt i Gymru hefyd. Rhoddodd y Cymry’r Orsedd i’w cefndryd: sefydlwyd Gorsedd Llydaw ar ddechrau’r ugeinfed ganrif, a sefydlwyd Gorsedh Kernow, Gorsedd Cernyw, yng nghylch cerrig Boscawen-Un yn 1928 gyda chymorth Archdderwydd Cymru. Ceidw’r ddwy yr Awen yn arwydd.[[cite:" + _K + "mus2]] Heddiw gwisgir y tri phelydryn fel tlysau, fe’u torrir mewn cerrig, eu hargraffu ar lyfrau a’u peintio ar furiau ledled Cymru a thu hwnt, ac ni welodd llawer sy’n ei wisgo Orsedd erioed. Ond mae pob un ohonynt yn gwisgo arwydd a ddechreuodd yng Nghymru, gyda bardd o saer maen o Forgannwg a gair mor hen â’r Gymraeg.",
    "## Pam y Mae’r Awen yn Bwysig",
    "Mae’n dweud rhywbeth am genedl mai’r arwydd a rydd i’w hanrhydedd uchaf yw nid cleddyf na choron ond pelydryn o ysbrydoliaeth. Bu’r Cymry erioed yn anrhydeddu eu beirdd uwchlaw eu milwyr a’u cyfreithwyr; dan gyfreithiau Hywel Dda roedd gan y pencerdd ei sedd ei hun yn y neuadd, a chadwai pob tywysog Cymreig fardd a allai godi ei enw neu ei dynnu i lawr. Ni adawodd yr anrhydedd honno mohonom. Gallai ffermwr, chwarelwr neu weinidog, ac fe all o hyd, sefyll yn y pafiliwn fel enillydd y Gadair, a bydd Cymru gyfan yn codi iddynt.",
    "Pan welaf y tri phelydryn ar faner yr Orsedd, gwelaf yr holl hanes mewn un nod: Talhaearn Tad Awen; Taliesin â thri diferyn Ceridwen; yr awenyddion yn gweddïo ar y Drindod cyn llefaru; Iolo yn ei gylch o gerrig poced ar Fryn y Briallu; a bardd ifanc yn codi yn y pafiliwn i sain yr utgyrn. Anadl Cymru yw’r awen, a’r Nod Cyfrin yw ei harwydd.",
    "## Darllen Rhagor",
    "Gellir gweld Llyfr Taliesin ar-lein drwy Lyfrgell Genedlaethol Cymru, ac mae testunau Cymraeg ei gerddi ar y Celtic Literature Collective. Mae Disgrifiad o Gymru Gerallt Gymro, yng nghyfieithiad Colt Hoare, i’w ddarllen am ddim, ac mae ei bennod ar yr awenyddion yn fer ac yn werth ei darllen yn llawn. Adrodda’r Bywgraffiadur Cymreig hanes bywyd Iolo Morganwg, ac mae Barddas, y llyfr a wnaed o’i bapurau, am ddim ar yr Internet Archive. Ar y wefan hon, mae’r erthyglau ar Iolo Morganwg, y derwyddon a’r Eisteddfod yn mynd â’r hanes ymhellach.",
]

STORY = dict(id="the-awen", era="industrial", art="gorsedd", mins=11, figs={},
  people=["iolo-morganwg", "taliesin", "aneirin", "gerallt-gymro", "cynddelw"],
  places=[],
  links=[("story-iolo.html", "Iolo Morganwg and the Gorsedd", "Iolo Morganwg a’r Orsedd"),
         ("story-eisteddfod.html", "The Eisteddfod", "Yr Eisteddfod"),
         ("person-taliesin.html", "Taliesin", "Taliesin"),
         ("legend-taliesin.html", "The tale of Taliesin", "Hanes Taliesin"),
         ("person-gerallt-gymro.html", "Gerald of Wales", "Gerallt Gymro"),
         ("story-druids.html", "The druids", "Y derwyddon"),
         ("symbols.html", "The symbols of Wales", "Symbolau Cymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The three rays of light, /|\\, the Nod Cyfrin of the Gorsedd: awen, the poet’s gift, from Talhaearn Tad Awen, Taliesin and Ceridwen’s cauldron to the awenyddion of Gerald of Wales, Iolo Morganwg’s Gorsedd on Primrose Hill in 1792, and the Crowning and Chairing at the National Eisteddfod today.",
  sumCy="Y tri phelydryn o oleuni, /|\\, Nod Cyfrin yr Orsedd: yr awen, dawn y bardd, o Dalhaearn Tad Awen, Taliesin a phair Ceridwen i awenyddion Gerallt Gymro, Gorsedd Iolo Morganwg ar Fryn y Briallu yn 1792, a’r Coroni a’r Cadeirio yn yr Eisteddfod Genedlaethol heddiw.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "the-awen": dict(cy_slug="yr-awen", picture="g:druid-cynan-1952",
        related=["iolo", "eisteddfod", "druids"],
        subjects=[], dwb=[],
        refs=[(_B, "Giraldus Cambrensis", "The Itinerary through Wales and the Description of Wales", "translated by Sir Richard Colt Hoare",
               "Book 1, chapter 16: the awenyddion, the inspired people of Wales. Free to read.",
               "Llyfr 1, pennod 16: yr awenyddion, pobl ysbrydoledig Cymru. I’w ddarllen am ddim.", _GER),
              (_B, "J. Williams ab Ithel (ed.)", "Barddas", "Welsh MSS Society, Llandovery, 1862",
               "Iolo Morganwg’s papers on the bards, the three rays and the name of God. Free to read.",
               "Papurau Iolo Morganwg ar y beirdd, y tri phelydryn ac enw Duw. I’w ddarllen am ddim.", _BAR),
              (_W, "National Library of Wales", "The Book of Taliesin", "online",
               "The fourteenth-century manuscript of the poems of Taliesin.", "Llawysgrif y bedwaredd ganrif ar ddeg o gerddi Taliesin.", _NLW),
              (_W, "Dictionary of Welsh Biography", "Williams, Edward (Iolo Morganwg; 1747–1826)", "online",
               "The life of Iolo Morganwg, founder of the Gorsedd.", "Bywyd Iolo Morganwg, sylfaenydd yr Orsedd.", _DWB),
              (_W, "Amgueddfa Cymru", "Eisteddfod and Gorsedd join forces", "online",
               "Carmarthen, 1819, and Iolo’s Gorsedd sword.", "Caerfyrddin, 1819, a chleddyf Gorsedd Iolo.", _MUS),
              (_W, "Geiriadur Prifysgol Cymru", "awen", "online",
               "The meaning and history of the word.", "Ystyr a hanes y gair.", _GPC)]),
}
