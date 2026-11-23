"""Rebuild src/library_texts/iolo-manuscripts.json from the djvu text of the Iolo Manuscripts (Llandovery, 1848).

    python3 tools/library/make_iolomss.py <iolomanuscriptss00will_djvu.txt> [--stats]

Taliesin Williams (ab Iolo) printed all the Welsh first (pp. 3-328), then his English translation (pp. 331-708), in the
same order and under the same titles, in seven sections: History, Ecclesiastical Antiquities, Fables, Tales,
Miscellanies, Poetry (and the short notices in History). Each piece is found by the scan line of its title in both halves
(`PIECES`); it runs to the next piece's title. Its own title lines (capitals) are dropped and the site's "## " heading is
put in their place, so the two columns line up piece by piece; pieces are put on pages by the book's sections (`PARTS`).

On each printed page the running head ("4 GWEHELYTH IESTYN AB GWRGAN,", "THE KINGS OF GLAMORGAN. 359") and the
signature letters are dropped, and so are the footnotes: a block that opens with a note mark ("*", "1", "2", "f" for the
dagger) and everything under it on that page; and where a note on the page before was cut off mid-sentence, the first
block on the next page that opens in small letters, and all under it (the note goes on at the foot of that page). A
number without a full stop that follows the paragraph numbers ("10  Tewged") is a paragraph, not a note. Note figures in
the English text ("Cambria.1", "Prydain3") are taken out. Blocks of short lines are verse and keep their lines.
The scan's slips are mended by rule (tli for th, ii, rn ...), by a vote against the book's own words (make_greal's
`mend_rare`), by en_spell for the English, and by the tables `CY_FIX` and `EN_FIX`.
"""
import collections, difflib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_greal as G      # noqa: E402
import en_spell as SP       # noqa: E402

OUTDIR = os.path.join(HERE, "..", "..", "src", "library_texts")
OUT = os.path.join(OUTDIR, "iolo-manuscripts.json")
CY_END, EN_END = 19884, 40576          # "ENGLISH TRANSLATION", "SUBSCRIBERS" (scan lines, counted from 1)

# (section, English title, Welsh title, Welsh title line, English title line). English line None: no English in the book
# (a note says so); "-": its English is with the piece before. Lines are those of the djvu text, counted from 1.
H, S, E, F, T, M, P = "history", "notices", "church", "fables", "tales", "misc", "poetry"
PIECES = [
    (H, "The Genealogy of Iestyn ap Gwrgan", "Gwehelyth Iestyn ab Gwrgan", 1515, 19891),
    (H, "The Genealogy of the Kings of Glamorgan", "Enwau a Hiliogaeth Brenhinoedd Morganwg", 1941, 21301),
    (H, "The Kings of Glywysyg", "Brenhinoedd Glywysyg", 2236, 22906),
    (H, "Iestyn ap Gwrgan", "Iestyn ab Gwrgan", 2315, 23069),
    (H, "The Principality of Iestyn ap Gwrgan", "Tywysogaeth Iestin ab Gwrgan", 2455, 23260),
    (H, "The Children of Iestyn ap Gwrgan", "Plant Iestin ab Gwrgan", 2511, 23362),
    (H, "The Lineage of Caerlleon upon Usk", "Gwehelyth Caerllion ar Wysg", 2597, 23534),
    (H, "The Four Principal Courts of Glamorgan", "Pedwar Pencyfeistedd Morganwg", 2638, 23622),
    (H, "The Royal Lineage of Coetty", "Gwehelyth Rial y Coetty", 2652, 23638),
    (H, "Chronological Stanzas", "Englynion Cofiadur", 2777, 23853),
    (H, "Rhodri the Great’s Constitution of Sovereignty", "Dosparth Teyrnedd Rhodri Mawr", 2808, 23900),
    (H, "The Five Royal Tribes of Wales", "Pump Brenhinllwyth Cymru", 2911, 24091),
    (H, "The Constituent Estates of Sovereignty", "Dosparth Teyrnedd ymhob un o’r Pump Tywysogaeth", 2929, 24119),
    (H, "The Arms of the Chieftains of Glamorgan", "Arfau y Pendefigion", 3003, 24219),
    (H, "Periods of Oral Tradition and Chronology", "Amseroedd Cof a Chyfrif", 3116, 24378),
    (H, "Chronology of Remarkable Occurrences", "Cof Cyfarwyddyd", 3326, 24646),
    (H, "The Roll of Tradition and Chronology", "Rhol Cof a Chyfrif", 3589, 24995),
    (H, "The Voice Conventional of the Bards of the Island of Britain", "Llafar Gorsedd Beirdd Ynys Prydain", 3773, 25266),
    (H, "The Mottos of the Bardic Chairs", "Geiriau Cysswyn Gwahanol Gadeiriau", 4420, 26151),
    (H, "The Chair of Neath", "Cadair Castell Nedd", 4452, 26183),
    (H, "Tributes", "Teyrngedau", 4477, 26218),
    (H, "Historical Notices, mostly of Glamorgan", "Hanesyddiaeth Morganwg", 4527, 26274),
    (H, "Historical Notices, from the papers of Evan Evans", "Hanesyddiaeth, o fan-bapurau Evan Evans", 4662, 26426),
    (S, "Saint Patrick", "Padric Sant", 4725, 26514),
    (S, "Cunedda Wledig", "Cunedda Wledig", 4750, 26558),
    (S, "Urien Rheged", "Urien Rheged", 4786, 26596),
    (S, "Urien Rheged, again", "Urien Rheged etto", 4805, 26618),
    (S, "Taliesin", "Hanes Taliesin", 4842, 26660),
    (S, "The Pedigree of Taliesin", "Ach Taliesin Ben Beirdd", 4881, 26705),
    (S, "The Pedigree of Taliesin: another", "Ach Taliesin Ben Beirdd: arall", 4898, 26738),
    (S, "Maelgwn Gwynedd", "Maelgwn Gwynedd", 4936, 26788),
    (S, "Benwyll", "Benwyll", 4972, 26817),
    (S, "Benwyll: another", "Benwyll etto", 5045, 26914),
    (S, "Benwyll: also", "Benwyll, o Lyfr Du Pantlliwydd", 5085, 26965),
    (S, "Maelgyn Hir", "Maelgyn Hir", 5112, 26991),
    (S, "Talhaiarn", "Talhaiarn", 5132, 27045),
    (S, "Taliesin", "Taliesin", 5141, 27054),
    (S, "The Three Irish Invasions", "Tair Gormes Gwyddyl", 5169, 27100),
    (S, "The Nine Stocks of the Baptismal Bards", "Naw Cyff Cyffro Beirdd Bedydd Ynys Prydain", 5206, 27149),
    (S, "Talhaiarn’s Prayer, or the Gorsedd Prayer", "Gweddi Talhaearn, neu Weddi’r Orsedd", 5226, 27176),
    (S, "The Gorsedd Prayer: another form", "Gweddi’r Orsedd, o lyfr arall", 5250, 27197),
    (S, "The Gorsedd Prayer: another", "Gweddi’r Orsedd, o lyfr Trahaearn Brydydd", 5271, 27218),
    (S, "The Gorsedd Prayer: the Prayer of the Gwyddoniaid", "Gweddi’r Orsedd, a elwir Gweddi’r Gwyddoniaid", 5294, 27244),
    (S, "The Prediction of Peredur", "Darogan Peredur Bardd Prydain", 5305, 27256),
    (S, "The same Prediction, by Myrddin Emrys", "Pennill Cadair Gorsedd Alban Arthan", 5318, 27270),
    (S, "Don, King of Lochlyn", "Don Brenin Llychlyn", 5327, 27289),
    (S, "Serigi", "Serigi", 5351, 27316),
    (S, "Gwynedd", "Gwynedd", 5372, 27345),
    (S, "Saint David", "Dewi Sant", 5392, 27366),
    (S, "Maen Cetti", "Maen Cetti", 5413, 27387),
    (S, "Dwynwen", "Dwynwen", 5428, 27402),
    (S, "Brynach Wyddel", "Brynach Wyddel", 5488, 27458),
    (S, "The Milk-White Milch Cow", "Y Fuwch Laethwen Lefrith", 5513, 27484),
    (S, "Illusion and Phantasm", "Hud a Lledrith", 5530, 27505),
    (S, "The Principal Territories of Britain", "Prif Gyfoethau Gwlad Gymry", 5558, 27537),
    (S, "The Fifteen Tribes of North Wales", "Pymtheg Llwyth Gwynedd", 5608, 27603),
    (S, "Blegywryd", "Blegywryd", 5637, 27660),
    (S, "Ieuan Vawr, the son of the Dewless", "Ieuan Fawr ap y Diwlith", 5656, 27691),
    (S, "The Triads of Embellishments", "Trioedd yr Addurnau", 5683, 27735),
    (S, "Llewelyn Bren", "Llywelyn Bren", 5753, 27812),
    (S, "Gwaethvoed", "Gwaethfoed", 5773, 27829),
    (S, "Gentility and Ungentility", "Bonedd ac Anfonedd", 5799, 27867),
    (S, "The Pedigree of Davydd Ddu Gynllwynwr", "Ach Dafydd Ddu Gynllwynwr", 5861, 27915),
    (S, "Davydd ap Gwilym", "Dafydd ap Gwilym", 5882, 27948),
    (S, "A Memoir of Davydd ap Gwilym", "Hanes Dafydd ap Gwilym", 5898, 27966),
    (S, "Elegiac Stanzas on Davydd ap Gwilym", "Englynion Marwnad Dafydd ap Gwilym", 6002, 28151),
    (S, "Gruffydd Grug", "Gruffydd Grug", 6040, 28220),
    (S, "The Lineage of Marchwiail, in Maelor", "Gwehelyth Marchwiail ym Maelor", 6057, 28266),
    (S, "The Eisteddfod of Gwern y Cleppa", "Eisteddfod Gwern y Cleppa", 6104, 28334),
    (S, "Cadogan of the Battle-Axe", "Cadwgan y Fwyall", 6154, 28399),
    (S, "Owain Glyndŵr", "Owain Glyn Dŵr", 6171, 28425),
    (S, "Sir Lawrence Berkrolles and Owain Glyndŵr", "Syr Lawrens Berclos ac Owain Glyndŵr", 6193, 28448),
    (E, "Genealogies of the British Saints", "Achau Saint Ynys Prydain", 6234, 28506),
    (E, "The Three Holy Families of the Island of Britain", "Tair Gwelygordd Saint Ynys Prydain", 6837, 29295),
    (E, "Genealogies and Families of the Saints", "Achau a Gwelygorddau Saint Ynys Prydain", 7215, 29794),
    (E, "The same, from another manuscript (Iolo Morganwg’s copy)", "Achau Saint Ynys Prydain (dadysgrif Iolo Morganwg)", 8461, 31298),
    (E, "Memoranda of the Saints", "Man-gofion am rai o Saint Ynys Prydain", 9342, 32251),
    (E, "The Festivals of the Saints of Wales", "Gwyliau Saint Cymru", 9632, 32564),
    (F, "I. The Mole and the Lark", "I. Dammeg y Wadd a’r Hedydd", 9764, 32651),
    (F, "II. The Man who killed his Greyhound", "II. Dammeg y Gwr a laddwys ei Filgi", 9794, 32691),
    (F, "III. The Two Fish", "III. Dammeg y Ddau Bysgodyn", 9830, 32737),
    (F, "IV. The Grasshopper and the Ant", "IV. Dammeg y Ceiliog Rhedyn a’r Fyrionen", 9855, 32762),
    (F, "V. The Fowler and the Cooper", "V. Dammeg yr Adarwr a’r Cylchwr", 9882, 32804),
    (F, "VI. The Smith who had a Good Name", "VI. Dammeg y Gof a’i Air Da", 9908, 32838),
    (F, "VII. The Hog and the Cuckoo", "VII. Dammeg y Twrch a’r Gog", 9927, 32869),
    (F, "VIII. The Old Woman and the Yarn", "VIII. Dammeg yr Hen Wraig a’i Hedafedd", 9969, 32923),
    (F, "IX. The Woodpigeon and the Magpie", "IX. Dammeg yr Ysguthan a’r Bioden", 9999, 32963),
    (F, "X. The Man and the Mouse", "X. Dammeg y Gwr a’r Lygoden", 10025, 32995),
    (F, "XI. The Man with the Carrion in his Sleeve", "XI. Dammeg y Gwr a’r Abwy yn ei Lawes", 10107, 33102),
    (F, "XII. Ceinan, the Daughter of Ceinwawr", "XII. Dammeg Ceinan ferch Ceinwawr", 10180, 33181),
    (F, "King Arthur and the Hanner Dyn", "Dammeg Arthur a’r Hanner Dyn", 10245, 33263),
    (F, "The Mouse and the Cat", "Dammeg y Lygoden a’r Gath", 10291, 33321),
    (F, "Ancient Fables. I. Envy burning itself", "Hen Ddammegion. I. Dammeg Cenfigen yn llosgi ei hun", 10337, 33374),
    (F, "II. Envy burning itself: another version", "II. Dammeg Cenfigen yn llosgi ei hun", 10465, 33527),
    (F, "III. Revenge", "III. Dammeg y Dial", 10525, 33593),
    (F, "IV. The Owl, the Dove and the Bat", "IV. Dammeg y Dylluan, y Golomen a’r Ystlym", 10593, 33674),
    (F, "V. The Goats, the Sheep and the Wolves", "V. Dammeg y Geifr, y Defaid a’r Bleiddiaid", 10634, 33718),
    (F, "VI. The Wild Horse", "VI. Dammeg y March Gwyllt", 10665, 33754),
    (F, "VII. The Nightingale and the Hawk", "VII. Dammeg yr Eos a’r Hebog", 10713, 33811),
    (F, "VIII. Einion ap Gwalchmai and the Lady of the Green Wood", "VIII. Dammeg Einion ap Gwalchmai a Mun y Glasgoed", 10754, 33863),
    (F, "IX. The Rich Man", "IX. Dammeg y Gwr Goludog", 10926, 34083),
    (F, "X. The Blind Beggar", "X. Dammeg y Cardottyn Dall", 10980, 34140),
    (F, "XI. The Man and the Colt", "XI. Dammeg y Gwr a’r Ebol", 11029, 34199),
    (F, "XII. Meredydd ap Rhosser and Trewarin Castle", "XII. Dammeg Meredydd ap Rhoser o Lanbedr ar Fro", 11056, 34227),
    (T, "Caradog, and the Prison of Oeth and Anoeth", "Cyfarwyddyd am Garadawc ap Bran, a Charchar Oeth ac Anoeth", 11121, 34296),
    (T, "The Three Birds of Llwch Gwyn", "Hanes y Tri Aderyn Llwch Gwin", 11258, 34443),
    (T, "The Ancients of the World", "Henaifion Byd", 11283, 34473),
    (T, "The Dream of the Apostle Paul", "Breuddwyd Paul Abostol", 11378, 34581),
    (T, "The Tale of Rhitta Gawr, the Giant", "Chwedl Rhitta Gawr", 11487, 34688),
    (T, "Cynfig", "Cynffig", 11546, 34747),
    (M, "The Principles of Prediction of Gildas the Prophet", "Gwyddor Dewiniaeth Gildas Broffwyd", 11573, 34784),
    (M, "Tybiawn", "Tybiawn", 11644, 34860),
    (M, "The Custom of the Princes of Wales", "Arfer Tywysogion Cymru", 11679, 34903),
    (M, "Madoc Min", "Madawc Min", 11715, 34945),
    (M, "Gruffydd, the son of Meredydd", "Gruffudd ap Meredydd", 11736, 34971),
    (M, "Ieuan Gethin", "Ieuan Gethin", 11772, 35005),
    (M, "Rhys Brydydd, the Poet", "Rhys Brydydd", 11800, 35039),
    (M, "Gruffydd ap Ieuan ap Rhys Brydydd", "Gruffudd ap Ieuan ab Rhys Brydydd", 11836, 35065),
    (M, "Rhys Brydydd", "Rhys Brydydd", 11848, 35077),
    (M, "Coelbren y Beirdd, the Bardic Alphabet: Ancient Symbols", "Coelbren y Beirdd: Yr Hen Awgrymau", 11999, 35224),
    (M, "Cuttings", "Ystorrynau", 12028, 35256),
    (M, "The Ten Original Letters", "Y Deg Llythyr Cyssefinion", 12072, 35293),
    (M, "The Bardic Wooden Frame", "Peithynen", 12094, 35321),
    (M, "The Coelbren, as Llywelyn Siôn gave it", "Coelbren y Beirdd", 12134, 35363),
    (M, "The Poetical Metres of Geraint Vardd Glâs", "Dosparth Mesurau Cerdd Dafod Ceraint Fardd", 12278, 35515),
    (M, "The Chair of Tir Iarll", "Cadair Tir Iarll", 12336, 35584),
    (M, "The Rules and Customs of the Chair of Tir Iarll", "Trefnau a Defodau Cadair Tir Iarll", 12355, 35604),
    (M, "The Institutes of Poetry", "Dosparthau Cerdd Dafod", 12482, 35765),
    (M, "The Armlets of the Bards", "Breichrwy Bardd", 12637, 35938),
    (M, "The Insignia", "Am y Creiriau", 12655, 35964),
    (M, "Fables", "Chwedleu", 12704, 36023),
    (M, "Coats of Arms", "Pais Arfau", 12733, 36060),
    (M, "The Founders of Churches in Glamorgan", "Enwau y rhai a wnaethant Eglwysydd a Chorau ym Morganwg", 12756, 36086),
    (M, "The Cwtta Cyvarwydd", "Y Cwtta Cyfarwydd", 12924, 36273),
    (M, "Extracts from the Cwtta Cyvarwydd", "O’r Cwtta Cyfarwydd", 12938, 36287),
    (M, "A Fragment", "Dernyn", 12950, 36306),
    (M, "The Charter of Llanilltud Fawr", "Braint Llanilltut Vawr", 12978, 36332),
    (M, "The Charter of Swydd y Waun (Chirk)", "Siartr Swydd y Waun", 13016, 36370),
    (M, "Agricultural Proverbs", "Diarhebion Ammaethyddol", 13034, 36399),
    (M, "Rhyming Proverbs", "Diarhebion Odledigion", 13149, 36503),
    (P, "Rhys Goch ap Rhiccert: I. A Love Song", "Rhys Goch ap Rhiccert: I. Can Serch", 13310, 36651),
    (P, "II. A Song to Gwenn’s Hair", "II. Can i Wallt Merch", 13396, 36667),
    (P, "III. A Love Song", "III. Can Serch", 13489, 36677),
    (P, "IV and V. Songs to Gwenn", "IV. Can y Cusanau", 13550, 36706),
    (P, "V", "V. Can i Ddanfon yr Adar yn Latteion at Ferch", 13617, "-"),
    (P, "VI. To the Maid who would marry none but a Farmer", "VI. Can i Ferch ni fynnai namyn Hafodwr", 13704, 36721),
    (P, "VII. What the Bard would do for Gwenn", "VII. Can yn dangos a wnelai o chai’r Ferch a garai", 13758, 36739),
    (P, "VIII. The Song of the Sleepless", "VIII. Can yr Anhun", 13836, 36749),
    (P, "IX. A Love Song", "IX. Can Hiraeth am a Garai", 13884, 36759),
    (P, "X. The Song of the Thrush", "X. Can y Fronfraith", 13948, 36769),
    (P, "XI. A Love Song", "XI. Can Hiraeth y Bardd", 14028, 36857),
    (P, "XII. Sending the Sea-Mew with a Message", "XII. Can i Yrru’r Wylan yn Llattai", 14066, 36867),
    (P, "XIII. The Bard sends Gwenn to Rome", "XIII. Can i Ddanfon Merch i Rufain", 14100, 36888),
    (P, "XIV. A Song to the Summer", "XIV. Can yr Haf", 14153, 36905),
    (P, "XV. The Song of the Bower", "XV. Can y Deildy", 14269, 36916),
    (P, "XVI. A Song in Praise of Gwenn", "XVI. Can Mawl Merch", 14326, 36923),
    (P, "XVII. A Song to the Wind", "XVII. Can y Gwynt", 14449, 36942),
    (P, "XVIII. A Song of the Jealous", "XVIII. Can Eiddig", 14581, 36953),
    (P, "XIX. The Song of the Matchless", "XIX. Can y Digymar", 14699, 36958),
    (P, "XX. A Song of Dying of Love", "XX. Canu’r Marw o’i Serch", 14821, 36966),
    (P, "The Sayings of the Wise", "Chwedlau’r Doethion", 14913, 37013),
    (P, "Other Sayings of the Wise", "Chwedlau Doethion Eraill", 15721, 37807),
    (P, "The Stanzas of the Excellences", "Englynion", 15934, 37982),
    (P, "The Stanzas of the Achievements", "Englynion y Goreugiau", 15978, 38015),
    (P, "Other Achievements", "Goreugiau etto", 16182, 38245),
    (P, "The Crowned Babe", "Proffwydoliaeth y Coronog Fab", 16218, 38290),
    (P, "The Crowned Babe, by Ionas Athraw of Menevia", "Englynion eraill i’r Coronog Faban, gan Ionas Athraw Mynyw", 16328, 38416),
    (P, "The Crowned Babe, by Rhys Goch of Snowdon", "Englynion etto i’r Coronog Faban, gan Rhys Goch o’r Eryri", 16418, 38435),
    (P, "The Ode of the Crowned Babe", "Awdl y Coronog Faban", 16544, 38460),
    (P, "The Ode of the Crowned Babe, another version", "Awdl y Coronog Faban mewn modd arall", 16676, 38466),
    (P, "Another Ode to the Crowned Babe", "Awdl arall i’r Coronog Faban", 16812, 38469),
    (P, "The Ode of the Crowned Babe, again", "Awdl y Coronog Faban", 16967, 38474),
    (P, "The Crowned Babe, attributed to Myrddin", "Myrddin Wyllt", 17112, 38483),
    (P, "Verses on the Names of God, by Siôn Cent", "Englynion ar Enwau Duw, gwaith Siôn y Cent", 17239, 38488),
    (P, "The Age and Duration of Things, by Siôn Cent", "Oedran a Pharhad Pethau", 17279, 38518),
    (P, "An Ode by Gruffudd Llwyd (about 1390)", "Cywydd Gruffydd Llwyd", 17441, 38706),
    (P, "Verses by Siôn Cent on his Death-bed", "Englynion a gant Siôn Cent ar ei Wely Angau", 17601, 38843),
    (P, "A Poem on Saint Illtud, by Lewys Morgannwg", "Cywydd Illtud Sant", 17694, 38934),
    (P, "A Poem on Saint Teilo, by Ieuan Llwyd ap Gwilym", "Cywydd Teilo Sant", 17851, 39067),
    (P, "A Poem on Saint David, by Ieuan ap Rhydderch", "Cywydd Dewi Sant", 18084, 39082),
    (P, "A Poem on Saint Cadog, by Richard ap Rhys", "Cywydd Sant Cattwg", 18303, 39106),
    (P, "A Poem on Saint Cynog, by Hywel ap Dafydd", "Cywydd Cynog Sant", 18405, 39116),
    (P, "A Poem to Another’s Book, by Siôn Cent", "Cywydd i Lyfr Arall", 18532, 39135),
    (P, "The Secret, by Rhys Goch Eryri", "Cywydd Cyfrinach", 18656, 39194),
    (P, "A Poem to the Virgin Mary, by Ieuan ap Rhydderch", "Cywydd i Fair", 18861, 39515),
    (P, "An Ode to King Henry the Seventh", "Awdl i’r Brenin Harri’r Seithfed", 18992, 39555),
    (P, "An Ode to Dafydd Llwyd, by Guto’r Glyn", "Cywydd Mawl", 19120, 39600),
    (P, "Elegy on Llawdden, by Iorwerth Fynglwyd", "Cywydd Marwnad Llawdden Fardd", 19247, 39783),
    (P, "A Poem to ask for a Fishing Net, by Meredydd ap Rhys", "Cywydd i ofyn Rhwyd Bysgotta", 19453, 39993),
    (P, "A Poem of Thanks for the Net", "Cywydd i Ddiolch am y Rhwyd", 19564, 40151),
    (P, "A Poem to ask the Greal for the Abbot of Valle Crucis, by Guto’r Glyn", "Cywydd i ofyn benthyg y Greal dros Abad Llanegwestl", 19641, 40292),
    (P, "A Poem to ask the Greal of the Abbot of Neath, by Ieuan Du’r Bilwg", "Cywydd i ofyn y Greal i Abad Glyn Nedd", 19776, 40459),
]

# the pages (parts): (id, English title, Welsh title, first piece, last piece), by the titles of PIECES
PARTS = [
    ("1", "History: the genealogy of Iestyn ap Gwrgan and the kings of Glamorgan",
     "Hanes: gwehelyth Iestyn ap Gwrgan a brenhinoedd Morganwg", 0, 1),
    ("2", "History: Glywysyg, Iestyn’s lands, Coety and the princes of Wales",
     "Hanes: Glywysyg, tiroedd Iestyn, y Coety a thywysogion Cymru", 2, 13),
    ("3", "History: the rolls of tradition and chronology", "Hanes: rholiau cof a chyfrif", 14, 16),
    ("4", "History: the Voice of the Gorsedd, the bardic chairs and historical notices",
     "Hanes: Llafar Gorsedd y Beirdd, y cadeiriau a hanesion", 17, 22),
    ("5", "Short notices: from Saint Patrick to Owain Glyndŵr", "Man-gofion: o Badrig Sant hyd Owain Glyndŵr", 23, 71),
    ("6", "The saints: genealogies of the British saints", "Y saint: achau saint Ynys Prydain", 72, 73),
    ("7", "The saints: the genealogies and families of the saints", "Y saint: achau a gwelygorddau’r saint", 74, 74),
    ("8", "The saints: another copy, memoranda and festivals", "Y saint: copi arall, man-gofion a gwyliau", 75, 77),
    ("9", "Fables: the fables of Cadog the Wise", "Damhegion: damhegion Catwg Ddoeth", 78, 91),
    ("10", "Fables: the ancient fables", "Damhegion: yr hen ddamhegion", 92, 103),
    ("11", "Tales, the prediction of Gildas, and the princes and poets", "Chwedlau, dewiniaeth Gildas, a’r tywysogion a’r beirdd", 104, 118),
    ("12", "The Coelbren, the chairs of song, charters and proverbs", "Y Coelbren, cadeiriau cerdd, siarteri a diarhebion", 119, 139),
    ("13", "Poetry: the songs of Rhys Goch ap Rhiccert and the sayings of the wise",
     "Barddoniaeth: caneuon Rhys Goch ap Rhiccert a chwedlau’r doethion", 140, 164),
    ("14", "Poetry: the Crowned Babe and Siôn Cent", "Barddoniaeth: y Coronog Faban a Siôn Cent", 165, 176),
    ("15", "Poetry: the saints, the Virgin, King Henry, the fishing net and the Greal",
     "Barddoniaeth: y saint, Mair, y Brenin Harri, y rhwyd a’r Greal", 177, 191),
]

# pages of the site that tell of a piece on a part, which then get a "Read it in full" button (src/library.py FOR_PAGE)
ALSO = {"5": ["legend-dwynwen.html"], "9": ["text-cattwg.html"], "14": ["text-coronog.html"]}

NO_EN = "[Taliesin Williams printed no English for this piece.]"

# titles of the book's sections, dropped wherever they stand
SECTION_HEADS = {"HANESYDDIAETH", "HISTORY", "MANGOFION", "SHORTNOTICES", "HYNAFIAETHEGLWYSIG", "ECCLESIASTICALANTIQUITIES",
                 "DAMMEGION", "FABLES", "CHWEDLAU", "TALES", "AMRYWIAETHAU", "MISCELLANIES", "PRYDYDDIAETH", "POETRY",
                 "ENGLISHTRANSLATION", "NOTES", "HENDDAMMEGION", "ANCIENTFABLES"}


def letters(s):
    return re.sub(r"[^A-Za-zÀ-ÿŵŷŴŶ]", "", s)


def is_caps(s):
    a = letters(s)
    return len(a) >= 3 and sum(ch.isupper() for ch in a) >= 0.8 * len(a)


def head_key(s):
    return re.sub(r"[^A-Z]", "", s.upper().replace("0", "O"))


def running_heads(raw):
    """Lines that are running heads: in capitals, with a page number at one end, or a text the book repeats as a head
    (the scan misreads some: MAN-CÍOFION, TRYDYDDIAETH). The titles of the sections (MAN-GOFION., POETRY.) are the
    same words and also begin a page, so they count as heads too."""
    def bare(s):
        return head_key(re.sub(r"^\S*\d\S*\s+|\s+\S*\d\S*\s*$", "", s.strip()))
    caps = [i for i, l in enumerate(raw) if is_caps(l) and len(l.strip()) < 75]
    count = collections.Counter(bare(raw[i]) for i in caps)
    common = [k for k, n in count.items() if n >= 3 and len(k) >= 5]
    heads = set()
    for i in caps:
        s = raw[i].strip()
        numbered = re.match(r"^[\dGOÖC][\d \.]{0,4}\s+\S", s) and re.search(r"\d", s.split()[0]) or re.search(r"\s[\dGO][\d\)Ii]{1,3}\s*\.?$", s)
        key = bare(s)
        if numbered or count[key] >= 3 or (len(key) >= 6 and any(difflib.SequenceMatcher(None, key, c).ratio() >= 0.85 for c in common)):
            heads.add(i)
    return heads


NOTE = re.compile(r"^\s*(?:[v\|l'‘]\s+)?([1-9]|i(?=\s+[A-Z])|[\*†‡§¶f]|\(\w\))\s+(?!\d\s*[\.,]\s)[\"“'‘(\[]?\s*[A-ZÀ-Ý0-9a-z]")
PARA_NUM = re.compile(r"^\s*(\d{1,3})[\.,]?\s")


def junk(s):
    s = s.strip()
    if not s or re.search(r"Society", s) and re.search(r"Iolo|S\.\s?S\.", s) and len(s) < 45:
        return True
    if re.fullmatch(r"[\divxlIVXL]{1,4}\s*[A-Za-z]{0,2}|[A-Z]{1,2}\s*\d?|[a-z]\s+[a-zA-Z]|[^\w]{1,4}|\d+\s+[A-Z]\s*\d*|[A-Z]\s+[A-Z]|\w{1,2}\s*[\.,\*'’]?", s):
        return True
    a = letters(s)
    return len(a) < 0.5 * len(s.replace(" ", "")) and len(s) < 30


class Blk(list):
    """A block of lines that knows the scan line where it begins."""
    at = 0


class Page(list):
    """The blocks of a page, or of the part of a page above a piece's title (split: True)."""
    split = False


def pages(raw, a, b, heads, starts=()):
    """Lines a..b (0-based, b not included) as pages: each a list of blocks, a block a list of lines. A block that
    follows two or more blank lines (where the scan began a new region of the page) starts with an empty-string mark.
    A page is also parted where a piece's title stands (`starts`), since the first page of a section has no head."""
    out, cur, blk, gap = [], Page(), Blk(), 0
    for i in range(a, b):
        s = raw[i]
        if i in starts and i not in heads:
            if blk:
                cur.append(blk)
            cur.split = True
            out.append(cur)
            cur, blk, gap = Page(), Blk(), 2
        if i in heads:
            if blk:
                cur.append(blk)
            out.append(cur)
            cur, blk, gap = Page(), Blk(), 0
            continue
        if not s.strip():
            if blk:
                cur.append(blk)
                blk = Blk()
            gap += 1
            continue
        if not blk:
            blk = Blk([""] if gap >= 2 else [])
            blk.at = i
            gap = 0
        blk.append(s)
    if blk:
        cur.append(blk)
    out.append(cur)
    return out


def body_blocks(pgs):
    """Drop signatures and footnotes; return the body blocks in order, with a mark where a page begins."""
    out, last_num, open_note = [], 0, False
    for pg in pgs:
        region = []
        blocks = []
        for bl in pg:
            new = bool(bl) and bl[0] == ""
            at = bl.at
            bl = Blk(l for l in bl if l and not junk(l))
            bl.at = at
            if bl:
                blocks.append(bl)
                region.append(new)
        cut = len(blocks)
        if open_note:          # a note from the page before goes on at the foot of this one
            for k in range(1, len(blocks)):
                if all(is_caps(l) for l in blocks[k]) or all(is_caps(l) for l in blocks[k - 1]) or re.match(r"\s*\d+\.", blocks[k][0]):
                    continue
                if re.match(r"\s*[a-z]", blocks[k][0]) or region[k]:
                    cut = k
                    break
        for k, bl in enumerate(blocks[:cut]):
            m = NOTE.match(bl[0])
            if m and not re.match(r"\s*\d+\.", bl[0]):
                n = m.group(1)
                if n.isdigit() and last_num >= 1 and int(n) in (last_num + 1, last_num + 2):
                    pass      # a numbered paragraph or stanza whose stop the scan lost
                elif k == 0 and len(blocks) > 1:
                    pass      # notes are never at the top of a page
                elif n == "1" and k > 0 and all(is_caps(l) for l in blocks[k - 1]):
                    pass      # the first stanza under a title
                else:
                    cut = k
                    break
            pm = PARA_NUM.match(bl[0])
            if pm:
                last_num = int(pm.group(1))
        notes = blocks[cut:]
        if notes or not pg.split or cut < len(blocks):
            open_note = bool(notes) and not re.search(r"[\.\)\]\"”’;]\s*$", notes[-1][-1].strip())
            if open_note and len(notes[-1][-1].strip()) < 45:
                open_note = False
        mark = Blk()
        mark.at = blocks[0].at if blocks else -1
        out.append(mark)       # an empty block: a page begins
        out.extend(blocks[:cut])
    return out


def is_verse(bl):
    """Verse: lines that are not justified to the measure, most of them opening with a capital, none broken by a hyphen."""
    lines = [re.sub(r"\s+", " ", l.strip()) for l in bl]
    if len(lines) < 2 or any(re.search(r"\w-$", l) for l in lines[:-1]):
        return False
    body = lines[:-1]
    if min(len(l) for l in body) >= 54 and max(len(l) for l in body) - min(len(l) for l in body) <= 10:
        return False          # justified to the measure: prose
    caps = sum(1 for l in lines[1:] if re.match(r"[A-ZÀ-Ý0-9\"'‘“(\[]", l))
    return caps >= 0.7 * (len(lines) - 1) and max(len(l) for l in lines) < 72


def join_prose(lines, vocab):
    text = ""
    for ln in lines:
        s = G.close_gaps(ln, vocab)
        if not s:
            continue
        if text.endswith("-") and not text.endswith("--") and not text.endswith(" -"):
            m1, m2 = re.search(r"([\w’']+)-$", text), re.match(r"([\w’']+)", s)
            if m1 and m2 and (vocab[(m1.group(1) + m2.group(1)).lower()] or not vocab[(m1.group(1) + "-" + m2.group(1)).lower()]):
                text = text[:-1] + s
            else:
                text += s
        else:
            text = (text + " " + s) if text else s
    return text


def title_case(s):
    s = re.sub(r"\s+", " ", s.strip()).rstrip("*").strip()
    small = {"a", "ac", "ag", "ab", "ap", "ar", "o", "y", "yr", "yn", "i", "am", "and", "of", "the", "in", "to", "or", "ei", "eu"}
    ws = s.lower().split(" ")
    return " ".join(w if (k and w in small) else w[:1].upper() + w[1:] for k, w in enumerate(ws))


def piece_paras(raw, a, b, clean, vocab, title=""):
    """The paragraphs of one piece: its title lines dropped, notes and heads gone (`clean`: the half's body blocks),
    verse kept in lines."""
    # drop the title: the capital lines (and section titles) at the top
    i = a
    while i < b and (not raw[i].strip() or is_caps(raw[i]) or junk(raw[i]) or re.match(r"^\s*\(?[A-Z]\.\s*[A-Z]\.\s*\w+\.\]\)?\s*$", raw[i])):
        i += 1
    blocks = [bl for bl in clean if i <= bl.at < b]
    paras, page_start = [], False
    for bl in blocks:
        if not bl:
            page_start = True
            continue
        if all(is_caps(l) for l in bl):
            key = head_key(" ".join(bl))
            if key in SECTION_HEADS or len(key) < 3 or (not paras or len(paras) < 3) and re.sub(r"^[IVXL]+", "", key) in head_key(title):
                page_start = False
                continue
            paras.append(("head", title_case(" ".join(bl))))
            page_start = False
            continue
        if is_verse(bl):
            item = ("verse", [re.sub(r"\s+", " ", l.strip()) for l in bl])
        else:
            item = ("prose", join_prose(bl, vocab))
        prev = paras[-1] if paras else None
        open_end = prev and prev[0] == item[0] == "prose" and (prev[1].endswith("-") or not re.search(r"[\.\!\?:;\"”’\)\]]$", prev[1]))
        if open_end and (page_start and not re.match(r"\d+\.? |[IVXL]+\. ", item[1]) or re.match(r"[a-z]", item[1])):
            t = prev[1]
            if t.endswith("-") and not t.endswith("--"):
                paras[-1] = ("prose", t[:-1] + item[1])
            else:
                paras[-1] = ("prose", t + " " + item[1])
        elif prev and prev[0] == "verse" and (
                item[0] == "verse" and not re.match(r"\d+\.?\s", item[1][0]) and not re.search(r"[\.\!\?]['’\"”]?$", prev[1][-1])
                or item[0] == "prose" and len(bl) == 1 and len(item[1]) < 60 and not re.search(r"\bcant\b|\bkant\b|^\(|^\[", item[1])):
            paras[-1] = ("verse", prev[1] + (item[1] if item[0] == "verse" else [item[1]]))
        else:
            paras.append(item)
        page_start = False
    return paras


# --- mending ---------------------------------------------------------------------------------------------------------

def sure_both(t):
    t = re.sub(r"^(\d) (\d)\. ", r"\1\2. ", t)            # "1 0. Tewged"
    t = re.sub(r"\\{1,2}v|\\{2}", "w", t)
    t = re.sub(r"(?<=[a-z])\^(?=[a-z])", "", t).replace("^", "")
    t = t.replace("•", "").replace("■", "").replace("„", ",").replace("*", "")
    t = re.sub(r"(?<=[a-z])0(?=[a-z])", "o", t)
    t = re.sub(r"(?<=[a-zA-Z])tli(?=[a-z]|\b)", "th", t)
    t = re.sub(r"\bTli(?=[a-z])", "Th", t)
    t = re.sub(r"\s+([\.,;:!?])", r"\1", t)
    t = re.sub(r" {2,}", " ", t)
    return t.strip()


def sure_cy(t):
    t = sure_both(t)
    t = re.sub(r"(?<=[a-z])[fi]F|(?<=[a-z])F(?=[a-z])", "ff", t)
    t = re.sub(r"(?<=[a-z])I(?=[a-z])", "l", t)
    t = re.sub(r"(?<=[a-z])U(?=[a-z])|\bU(?=[aeiouwy][a-z])", "ll", t)
    t = re.sub(r"\b0(?=[a-z])", "O", t)
    t = re.sub(r"\b0\b", "O", t)
    t = re.sub(r"\blie\b", "lle", t)
    t = re.sub(r"\bLie\b", "Lle", t)
    t = re.sub(r"\bG-(?=[a-z])", "G", t)
    t = re.sub(r"(?<=[cCtTpPg])b(?=[a-zŵŷâêîôûw])", "h", t)      # cb, tb, pb, gb are never Welsh: ch, th, ph, gh
    return t


def sure_en(t):
    t = sure_both(t)
    t = re.sub(r"(?<=[a-z\.,;:\)])[1-9](?=[\s\.,;:\)]|$)", "", t)     # note figures: Cambria.1, Prydain3
    t = re.sub(r"(?<=[a-z])[1-9](?=[a-z])", "", t)
    t = re.sub(r"(?<=[a-z])V(?=\s)", "'s", t)                         # DeulwynV for Deulwyn's
    t = re.sub(r"\btlie\b", "the", t)
    t = re.sub(r"\blorwerth", "Iorwerth", t)
    t = re.sub(r"\bTJ(?=[a-z])", "U", t)
    t = re.sub(r"\b([Ll])ie (?=(?:is|was|had|has|would|will|shall|said|went|did|could|should|must|then|also|became)\b)",
               lambda m: ("H" if m.group(1) == "L" else "h") + "e ", t)
    t = re.sub(r"\b0 (?=[A-Za-z])", "O ", t)
    t = re.sub(r"(?<=[a-z])F\b|(?<=[a-z])F(?=[a-z])", "f", t)
    t = re.sub(r"(?<=[a-z]) 1 (?=[a-z])", " I ", t)
    t = re.sub(r"(?<=[\.;,?] )1 (?=[a-z])|^1 (?=[a-z])", "I ", t)
    t = re.sub(r"\s+([\.,;:!?])", r"\1", t)
    return t


CY_FIX = {"Oymry": "Cymry", "Oymru": "Cymru", "Oalchfynydd": "Calchfynydd", "Oynfarch": "Cynfarch", "Olâs": "Clâs",
          "Oaid": "Caid", "aniser": "amser", "Grweirydd": "Gweirydd", "Oyn": "Cyn", "Oaer": "Caer", "lien": "hen",
          "oil": "oll", "Oris": "Crist", "Oed Oris": "Oed Crist", "Dyw": "Duw"}
EN_FIX = {"Oalchwynydd": "Calchwynydd", "Oeri": "Ceri", "Grorsedd": "Gorsedd", "lano*uao-e": "language", "choisest": "choicest",
          "iEneas": "Æneas", "iEneas,": "Æneas,", "translatedj": "translated", "Cassar": "Cæsar", "Grweirydd": "Gweirydd", "Sea-gifts": "Sea-girt", "Caradoe": "Caradoc", "as Iodo- as": "as long as"}


def mend_initials(texts, extra=None):
    """A capital the scan misread at the head of a word: O for C (Oymry, Oadvan), Eh for Rh (Ehydderch), when the book
    has the mended word at least twice and twice as often."""
    C = collections.Counter(w for t in texts for w in re.findall(r"[\w’']+", t))
    if extra:
        C.update(extra)

    def fix(m):
        w = m.group(0)
        for a, b in (("O", "C"), ("Eh", "Rh"), ("G-", "G")):
            if w.startswith(a) and len(w) > len(a) + 1 and w[len(a)].islower():
                v = b + w[len(a):]
                if C[v] >= 2 and C[v] >= 2 * C[w] and w.lower() not in {"on", "or", "of", "off", "oes", "ond", "ol", "os", "oedd", "oll", "ochr", "oen", "oer", "ofn"}:
                    return v
        return w
    return [re.sub(r"\b(?:G-)?[\w’']+", fix, t) for t in texts]


def mend_cy_all(texts):
    vals = mend_initials(G.mend_splits(texts))
    vals, done = G.mend_rare(vals, G.PAIRS_CY + [("O", "C"), ("tli", "th")], G.KEEP_CY | {"gwerin", "garn", "cenan", "oes", "ond", "ol", "on", "or", "os"})
    return [G.table(v, CY_FIX) for v in vals], done


def main(path, stats=False):
    raw = open(path, encoding="utf-8", errors="replace").read().split("\n")
    heads = running_heads(raw)
    cy_starts = [p[3] - 1 for p in PIECES]
    en_starts = [(p[4] - 1) if isinstance(p[4], int) else None for p in PIECES]
    assert cy_starts == sorted(cy_starts), "Welsh starts out of order"
    ens = [x for x in en_starts if x is not None]
    assert ens == sorted(ens), "English starts out of order"
    vocab_cy = collections.Counter(w.lower() for l in raw[1500:CY_END] for w in re.findall(r"[\w’'-]+", l))
    vocab_en = collections.Counter(w.lower() for l in raw[CY_END:EN_END] for w in re.findall(r"[\w’'-]+", l))
    starts = {p[3] - 1 for p in PIECES} | {p[4] - 1 for p in PIECES if isinstance(p[4], int)}
    clean_cy = body_blocks(pages(raw, 1500, CY_END - 1, heads, starts))
    clean_en = body_blocks(pages(raw, CY_END - 1, EN_END - 1, heads, starts))
    cy, en = [], []
    for k, p in enumerate(PIECES):
        a = cy_starts[k]
        b = cy_starts[k + 1] if k + 1 < len(PIECES) else CY_END - 1
        cy.append(piece_paras(raw, a, b, clean_cy, vocab_cy, p[2]))
        if en_starts[k] is None:
            en.append(None)
            continue
        a = en_starts[k]
        nxt = [x for x in en_starts[k + 1:] if x is not None]
        b = nxt[0] if nxt else EN_END - 1
        en.append(piece_paras(raw, a, b, clean_en, vocab_en, p[1]))

    # mend: all the Welsh prose and verse together, then the English
    def flat(lst):
        idx, txt = [], []
        for k, ps in enumerate(lst):
            for j, (kind, v) in enumerate(ps or []):
                if kind == "verse":
                    for m, line in enumerate(v):
                        idx.append((k, j, m))
                        txt.append(line)
                else:
                    idx.append((k, j, None))
                    txt.append(v)
        return idx, txt

    def unflat(lst, idx, txt):
        for (k, j, m), v in zip(idx, txt):
            kind, old = lst[k][j]
            if m is None:
                lst[k][j] = (kind, v)
            else:
                old[m] = v

    idx, txt = flat(cy)
    txt = [sure_cy(t) for t in txt]
    txt, d1 = mend_cy_all(txt)
    unflat(cy, idx, txt)
    cy_txt = txt

    idx, txt = flat(en)
    txt = [sure_en(t) for t in txt]
    txt = mend_initials(txt, collections.Counter(w for t in cy_txt for w in re.findall(r"[\w’']+", t)))
    vals, d2 = G.mend_rare(txt, G.PAIRS_EN, G.KEEP_EN | {"garn", "cenan", "girts"})
    lib = collections.Counter()
    for f in os.listdir(OUTDIR):
        if f.endswith(".json") and f != os.path.basename(OUT) and f != "brut-tysilio.json":
            for ch in json.load(open(os.path.join(OUTDIR, f), encoding="utf-8"))["chapters"]:
                for p in ch.get("english", []):
                    lib.update(w.lower() for w in re.findall(r"[A-Za-z]+", p))
    own = collections.Counter(w.lower() for t in vals for w in re.findall(r"[A-Za-z]+", t))
    vocab = lib.copy()
    for w, n in own.items():
        if n >= 3:
            vocab[w] += n
    for w, n in vocab_cy.items():          # Welsh names and words in the English are not slips
        vocab[w.lower()] += n
    fix = SP.speller(vocab, own)
    vals = [G.table(SP.apply(v, fix), EN_FIX) for v in vals]
    unflat(en, idx, vals)

    def render(ps, size):
        out = []
        for kind, v in ps:
            if kind == "verse":
                out.append("\n".join(x for x in v if x))
            elif kind == "head":
                out.append(v)
            else:
                v = v.strip()
                if v:
                    out.extend(G.split_long(v, size))
        return [x for x in out if x.strip()]

    out, words = [], []
    for pid, t_en, t_cy, first, last in PARTS:
        w, e = [], []
        for k in range(first, last + 1):
            _, ti_en, ti_cy, _, en_line = PIECES[k]
            w.append("## " + ti_cy)
            w.extend(render(cy[k], 220))
            if en_line == "-":
                continue
            e.append("## " + ti_en)
            e.extend(render(en[k], 240) if en[k] is not None else [NO_EN])
        out.append(dict(id=pid, en=t_en, cy=t_cy, welsh=w, english=e, **({"also": ALSO[pid]} if pid in ALSO else {})))
        words.append((pid, sum(len(x.split()) for x in w), sum(len(x.split()) for x in e)))
    assert [p[3] for p in PARTS] == [0] + [p[4] + 1 for p in PARTS[:-1]] and PARTS[-1][4] == len(PIECES) - 1, "PARTS must cover PIECES"
    json.dump({"chapters": out}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(out)} parts, {len(PIECES)} pieces; running heads found: {len(heads)}")
    print("words (part, Welsh, English):", words)
    if stats:
        for k, p in enumerate(PIECES):
            print(k, p[1][:40], sum(len(x[1]) if x[0] != "verse" else 0 for x in cy[k]) // 6,
                  sum(len(x[1]) if x[0] != "verse" else 0 for x in (en[k] or [])) // 6)
        print("mended (cy):", sum(d1.values()), d1.most_common(30))
        print("mended (en):", sum(d2.values()), d2.most_common(30))


if __name__ == "__main__":
    main(sys.argv[1], "--stats" in sys.argv)
