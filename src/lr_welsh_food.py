"""Traditional Welsh Food: a long read (story-traditional-welsh-food.html, /en/long-reads/traditional-welsh-food,
/cy/erthyglau/bwyd-traddodiadol-cymru). Ifan's request of 24 December 2026; the recipes themselves are on the sister page, src/lr_welsh_recipes.py.

Read for this page (no Wikipedia): S. Minwel Tibbott, Welsh Fare (1976), put online recipe by recipe by Amgueddfa Cymru on People's Collection
Wales; Gerald of Wales, Description of Wales I.8 and I.10 (Hoare's translation); the Laws, Harleian MS 4353; Andrew Boorde's Fyrst Boke and the
Hundred Mery Talys tale printed with it (Furnivall, 1870); Gibson's Camden (1722); Hannah Glasse (1751); Lady Llanover, Good Cookery (1867);
George Borrow, Wild Wales; Carwyn Graves on laver; RCAHMW on bara brith; Business Wales on the protected names.
Left out: the joke about Welshmen and real rabbits, the 12th-century date for laver (no passage of Gerald's found that says it), miners and salt in Caerphilly.
"""
from lrkit import SA2, SA3, SA4, fig, sources

BY4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")
_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-wfd-")
_P = "https://www.peoplescollection.wales/items/"
_WF = "https://www.peoplescollection.wales/story/513776"
_GER = "https://www.gutenberg.org/ebooks/1092"
_LAW = "https://maryjones.us/ctexts/laws_hywel_dda.html"
_BOO = "https://archive.org/details/fyrstbokeofintro00boor"
_CAM = "https://archive.org/details/gri_britanniaora02camd"
_GLA = "https://archive.org/details/artofcookerymade00glas_0"
_LLA = "https://archive.org/details/goodcookeryillus00llan"
_BOR = "https://www.gutenberg.org/ebooks/648"
_GRA = "https://nation.cymru/culture/the-story-of-laverbread-the-most-divisive-of-welsh-foods"
_HAB = "https://nation.cymru/culture/the-welsh-food-habits-that-die-hard"
_PDO = "https://businesswales.gov.wales/foodanddrink/node/871"
_PGI = "https://businesswales.gov.wales/foodanddrink/node/876"
_RC = "https://rcahmw.gov.uk/bara-brith-a-recipe-for-lock-down/"

FIGS = {
    "wfd-kitchen": fig("SFHNM - Kennixton Farm 4 Küche Tisch.jpg", "Wolfgang Sauber", SA3,
        "The kitchen table at Kennixton, the Gower farmhouse now at St Fagans National Museum of History",
        "Bwrdd y gegin yn Kennixton, y ffermdy o Benrhyn Gŵyr sydd bellach yn Amgueddfa Werin Cymru, Sain Ffagan", 2560, 1712),
    "wfd-newquay": fig("New Quay beach (Ceredigion) on a sunny summer day - geograph.org.uk - 6931827.jpg", "Ruth Sharville", SA2,
        "New Quay beach, where the great August cawl was boiled for the sailors",
        "Traeth Ceinewydd, lle berwid cawl mawr mis Awst i’r morwyr", 4000, 3000),
    "wfd-laver": fig("Laverbread for sale in the Swansea market.jpg", "Sleepytimecat", BY4,
        "Laverbread for sale in Swansea Market", "Bara lawr ar werth ym Marchnad Abertawe", 2268, 4032),
    "wfd-cockles": fig("Women collecting cockles in Pen-clawdd, Glamorgan (1496996).jpg", "Geoff Charles", SA4,
        "Women gathering cockles at Penclawdd, photographed by Geoff Charles",
        "Menywod yn casglu cocos ym Mhen-clawdd, llun gan Geoff Charles", 1743, 1250),
}


def _fare(key, item, en, cy, t, n_en, n_cy):
    return _src(key, "Welsh Fare: " + en, "Welsh Fare: " + cy, t, "S. Minwel Tibbott, Amgueddfa Cymru, on People’s Collection Wales",
                "S. Minwel Tibbott, Amgueddfa Cymru, ar Gasgliad y Werin Cymru", n_en, n_cy, _P + item)


CITES = dict([
    _src("wcc", "Wales.com, Welsh cawl", "Wales.com, cawl", "How to make Welsh cawl", "Alex Vines, Wales.com, Welsh Government", "Alex Vines, Wales.com, Llywodraeth Cymru",
         "Cawl as a regular dish on St David’s Day menus.", "Cawl yn saig gyson ar fwydlenni Dydd Gŵyl Dewi.", "https://www.wales.com/visit/food-and-drink/welsh-recipes/cawl"),
    _src("wcg", "Wales.com, Glamorgan sausages", "Wales.com, selsig Morgannwg", "How to make Glamorgan sausages", "Alex Vines, Wales.com, Welsh Government", "Alex Vines, Wales.com, Llywodraeth Cymru",
         "The meatless sausage, a staple of menus around Wales.", "Y selsigen ddi-gig, sy’n gyffredin ar fwydlenni ledled Cymru.", "https://www.wales.com/visit/food-and-drink/welsh-recipes/glamorgan-sausages"),
    _fare("cre", "513052", "pancakes", "crempogau", "Pancakes 3.",
          "Pancakes as part of the welcome to visitors in Caernarfonshire and Anglesey.", "Crempogau’n rhan o’r croeso i ymwelwyr yn Sir Gaernarfon a Môn."),
    _src("wf", "Tibbott, Welsh Fare", "Tibbott, Welsh Fare", "Welsh Fare", "S. Minwel Tibbott, Welsh Folk Museum, 1976, on People’s Collection Wales",
         "S. Minwel Tibbott, Amgueddfa Werin Cymru, 1976, ar Gasgliad y Werin Cymru",
         "The foreword and introduction: recipes gathered on tape from the oldest people in Wales, and oats and bacon at the heart of the country diet.",
         "Y rhagair a’r cyflwyniad: ryseitiau a gasglwyd ar dâp gan bobl hynaf Cymru, a cheirch a chig moch wrth wraidd bwyd cefn gwlad.", _WF),
    _src("mt", "People’s Collection Wales, Minwel Tibbott", "Casgliad y Werin, Minwel Tibbott", "Minwel Tibbott conducting oral history field work, 1970",
         "Amgueddfa Cymru, People’s Collection Wales", "Amgueddfa Cymru, Casgliad y Werin Cymru",
         "She began at the museum in 1969 and recorded women mostly in their eighties, all over Wales.",
         "Dechreuodd yn yr amgueddfa yn 1969 a recordio menywod, y rhan fwyaf yn eu hwythdegau, ledled Cymru.", _P + "514000"),
    _fare("cawl", "512350", "bacon and beef broth", "cawl cig moch ac eidion", "Bacon and Beef Broth",
          "Cawl at Pren-gwyn in Cardiganshire, its two courses and wooden spoons, Cawl Awst at New Quay, and the names cawl ffwt a berw, cawl pen lletwad and cawl twymo.",
          "Cawl Pren-gwyn, Ceredigion, y ddau gwrs a’r llwyau pren, Cawl Awst Ceinewydd, a’r enwau cawl ffwt a berw, cawl pen lletwad a chawl twymo."),
    _fare("leek", "512353", "leek and parsley broth", "cawl cennin a phersli", "Leek and Parsley Broth",
          "The Dowlais broth of beef and lamb, one of the miners’ evening meals.", "Cawl Dowlais o gig eidion ac oen, un o brydau nos y glowyr."),
    _fare("brwes", "512359", "meat broth", "potes cig", "Meat Broth",
          "At Parc near Bala the broth was kept for breakfast and poured over bread or crushed oatcake, as brwes.",
          "Yn y Parc ger y Bala cedwid y potes at frecwast a’i dywallt dros fara neu fara ceirch wedi’i falu, yn frwes."),
    _fare("lob", "512355", "lobscouse", "lobsgows", "Lobscouse",
          "The dinner of the northern farms and the swper chwarel of the slate villages.", "Cinio ffermydd y gogledd a swper chwarel y pentrefi llechi."),
    _fare("caws", "512462", "Welsh rarebit", "caws pobi", "Welsh Rarebit",
          "Slices of home-made cheese baked before the open fire at Banwy Uchaf, on a toasting fork or a plate.",
          "Tafelli o gaws cartref wedi’u pobi o flaen y tân ym Manwy Uchaf, ar fforc dostio neu blât."),
    _fare("lav", "513488", "laverbread", "bara lawr", "Laverbread",
          "Laver simmered for hours, chopped, salted and rolled in oatmeal; fried in bacon fat for breakfast across south Wales.",
          "Lawr wedi’i ferwi am oriau, ei falu, ei halltu a’i rolio mewn blawd ceirch; ei ffrio mewn saim cig moch i frecwast ledled y de."),
    _fare("coc", "513493", "cockles", "cocos", "Cockles",
          "The sellers who went from door to door, cocs rhython in a pail on the head and cocs cregin in a basket on the arm, and their prices.",
          "Y gwerthwyr a âi o ddrws i ddrws, cocs rhython mewn bwced ar y pen a chocs cregin mewn basged ar y fraich, a’u prisiau."),
    _fare("pen", "513494", "cockles and eggs", "cocos ac wyau", "Cockles and Eggs",
          "The Penrhyndeudraeth cockle women at the doors of Porthmadog, and their rhyme.", "Merched cocos Penrhyndeudraeth wrth ddrysau Porthmadog, a’u rhigwm."),
    _fare("oat", "513056", "oatcakes", "bara ceirch", "Oatcakes",
          "The thin round cakes of north and south, ten inches across, and the sandwiches made with them.",
          "Torthau tenau crwn y gogledd a’r de, ddeg modfedd ar draws, a’r brechdanau a wneid â nhw."),
    _fare("lly", "513126", "flummery", "llymru", "Flummery",
          "Llymru and sucan, Lewis Morris’s letter of 1760 and the rhymes about them.", "Llymru a sucan, llythyr Lewis Morris yn 1760 a’r rhigymau amdanynt."),
    _fare("pic", "513005", "round cakes", "pice bach", "Round Cakes",
          "Welsh cakes in Glamorgan since the last decades of the nineteenth century, their many names and the two ways of baking them.",
          "Pice ar y maen ym Morgannwg ers degawdau olaf y bedwaredd ganrif ar bymtheg, eu henwau niferus a’r ddwy ffordd o’u pobi."),
    _fare("lap", "512964", "lap cake", "teisen lap", "Lap Cake (Pen-prysg, Glamorgan)",
          "The moist cake that did not crumble in the miner’s box, and what llap means.", "Y deisen laith na friwsionai ym mocs y glöwr, ac ystyr llap."),
    _fare("loaf", "512962", "loaf cake", "teisen dorth", "Loaf Cake (Dowlais, Glamorgan)",
          "The Christmas dough carried to the bakehouse, and the thirteen cakes.", "Toes y Nadolig yn cael ei gario i’r popty, a’r tair teisen ar ddeg."),
    _fare("sno", "513014", "pancakes", "ffroes", "Pancakes 2.",
          "Ffroes eira, the snow pancakes of Dowlais, and pancakes for birthday teas.", "Ffroes eira Dowlais, a chrempogau at de pen-blwydd."),
    _fare("bid", "512409", "bidding pie", "pastai neithior", "Bidding Pie",
          "The cold mutton pie of the Gower wedding feast, and what the guests paid for a slice.", "Pastai gig dafad oer neithior Gŵyr, a’r hyn a dalai’r gwesteion am ddarn."),
    _src("ger", "Gerald of Wales, Description of Wales, I.8, I.10", "Gerallt Gymro, Disgrifiad o Gymru, I.8, I.10", "The Description of Wales, book I, chapters 8 and 10",
         "Gerald of Wales, translated by Sir Richard Colt Hoare, Project Gutenberg", "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare, Project Gutenberg",
         "Oats, milk, cheese and butter; the supper on rushes, the thin fresh bread and the chopped meat with broth.",
         "Ceirch, llaeth, caws a menyn; y swper ar frwyn, y bara tenau ffres a’r cig mân gyda photes.", _GER),
    _src("law", "The Laws of Hywel Dda, Harleian MS 4353", "Cyfraith Hywel, Llsgr. Harleian 4353", "The Laws of Hywel Dda, the winter and summer dawnbwyd",
         "Harleian MS 4353, thirteenth century, in translation", "Llsgr. Harleian 4353, y drydedd ganrif ar ddeg, mewn cyfieithiad",
         "Sixty loaves, a salted flitch, a sow and a tub of ale in winter; butter and cheese in summer.",
         "Trigain torth, hanerob hallt, hwch a thwb o gwrw yn y gaeaf; menyn a chaws yn yr haf.", _LAW),
    _src("boo", "Boorde, Fyrst Boke, ed. Furnivall (1870), pp. 126, 330–331", "Boorde, Fyrst Boke, gol. Furnivall (1870), tt. 126, 330–331", "The Fyrst Boke of the Introduction of Knowledge",
         "Andrew Boorde, written by 1542, ed. F. J. Furnivall, 1870", "Andrew Boorde, a ysgrifennwyd erbyn 1542, gol. F. J. Furnivall, 1870",
         "‘I do loue cawse boby, good rosted chese’, and in the notes the story of Saint Peter from A Hundred Mery Talys, 1526.",
         "‘I do loue cawse boby, good rosted chese’, ac yn y nodiadau stori Sant Pedr o A Hundred Mery Talys, 1526.", _BOO),
    _src("gla", "Glasse, The Art of Cookery (1751)", "Glasse, The Art of Cookery (1751)", "To make a Welch Rabbit", "Hannah Glasse, The Art of Cookery Made Plain and Easy, 1751 edition",
         "Hannah Glasse, The Art of Cookery Made Plain and Easy, argraffiad 1751", "Bread toasted on both sides, cheese on one, browned with a hot iron.",
         "Bara wedi’i dostio ar y ddwy ochr, caws ar un, a’i frownio â haearn poeth.", _GLA),
    _src("lla", "Lady Llanover, Good Cookery (1867), pp. 480–482", "Arglwyddes Llanofer, Good Cookery (1867), tt. 480–482", "Welsh Toasted Cheese / Caws Wedi ei Bobi",
         "Augusta Hall, Lady Llanover, Good Cookery Illustrated, London, 1867", "Augusta Hall, Arglwyddes Llanofer, Good Cookery Illustrated, Llundain, 1867",
         "‘This celebrated national dish of Wales’, printed in English and in Cymraeg.", "‘This celebrated national dish of Wales’, wedi’i argraffu yn Saesneg ac yn Gymraeg.", _LLA),
    _src("cam", "Camden’s Britannia, ed. Gibson (1722)", "Britannia Camden, gol. Gibson (1722)", "Britannia, volume 2, Pembrokeshire", "William Camden, English edition with additions, ed. Edmund Gibson, London, 1722",
         "William Camden, argraffiad Saesneg gydag ychwanegiadau, gol. Edmund Gibson, Llundain, 1722",
         "Lhavan, black butter: the laver washed, sweated between tile stones, kneaded like dough and made into balls.",
         "Lhavan, menyn du: y lawr wedi’i olchi, ei chwysu rhwng cerrig teils, ei dylino fel toes a’i wneud yn beli.", _CAM),
    _src("gra", "Carwyn Graves, The story of laverbread", "Carwyn Graves, The story of laverbread", "The story of Laverbread", "Carwyn Graves, from Welsh Food Stories, Nation.Cymru, 2023",
         "Carwyn Graves, o Welsh Food Stories, Nation.Cymru, 2023", "The women of Freshwater West and their huts, the laver trade between Gower and Llanelli, and the Saturday breakfast of the coalfield.",
         "Menywod Freshwater West a’u cytiau, y fasnach lawr rhwng Gŵyr a Llanelli, a brecwast Sadwrn y maes glo.", _GRA),
    _src("hab", "Carwyn Graves, Welsh food habits", "Carwyn Graves, Welsh food habits", "The Welsh food habits that die hard", "Carwyn Graves, Nation.Cymru, 2023", "Carwyn Graves, Nation.Cymru, 2023",
         "Siencyn, siot and brwes, still eaten in the 2020s.", "Siencyn, siot a brwes, yn dal i gael eu bwyta yn y 2020au.", _HAB),
    _src("pdo", "Business Wales, Welsh Laverbread (PDO)", "Busnes Cymru, Bara Lawr Cymru (PDO)", "Welsh Laverbread (PDO)", "Business Wales, Welsh Government", "Busnes Cymru, Llywodraeth Cymru",
         "Protected since 2017; ‘Welshman’s caviar’, in Richard Burton’s words.", "Wedi’i warchod ers 2017; ‘Welshman’s caviar’, yng ngeiriau Richard Burton.", _PDO),
    _src("pgi", "Business Wales, Traditional Welsh Caerphilly (PGI)", "Busnes Cymru, Caerffili Traddodiadol Cymreig (PGI)", "Traditional Welsh Caerphilly / Traditional Welsh Caerffili (PGI)", "Business Wales, Welsh Government", "Busnes Cymru, Llywodraeth Cymru",
         "Annie Evans’s recipe of 1907 and the protected name of 2017.", "Rysáit Annie Evans o 1907 a’r enw gwarchodedig yn 2017.", _PGI),
    _src("rc", "Royal Commission, Bara Brith", "Y Comisiwn Brenhinol, Bara Brith", "Bara Brith: a recipe for ‘lock-down’", "Christopher Catling, RCAHMW, 2020", "Christopher Catling, CBHC, 2020",
         "Surplus dough and dried fruit, the kitchen range, and the first record in the University of Wales Dictionary, 1888.",
         "Toes dros ben a ffrwythau sych, y ffwrn yn y gegin, a’r cofnod cyntaf yng Ngeiriadur Prifysgol Cymru, 1888.", _RC),
    _src("bor", "Borrow, Wild Wales", "Borrow, Wild Wales", "Wild Wales, the tour of 1854", "George Borrow, 1862, Project Gutenberg", "George Borrow, 1862, Project Gutenberg",
         "The leg of mutton at Llangollen, the breakfast at Bala and the Glamorgan sausages at Gutter Fawr.",
         "Y goes o gig dafad yn Llangollen, y brecwast yn y Bala a’r selsig Morgannwg yng Ngwter Fawr.", _BOR),
])

TITLE = "Traditional Welsh Food: Cawl, Laverbread, Bara Brith and the Bakestone"
TITLE_CY = "Bwyd Traddodiadol Cymru: Cawl, Bara Lawr, Bara Brith a’r Maen"

_T = [
 ("On the first day of August the people of New Quay, on the Cardiganshire coast, made soup on the beach. They called it Cawl Awst, August cawl. A great cauldron was set over a fire, one woman was put in charge of it, and most of the families near by sent something for the pot: a piece of meat, and whatever was ready in the garden. It was made above all for the sailors. August was the best month of the year for it, because the gardens were full of fresh vegetables.[[cawl]]",
  "Ar y dydd cyntaf o Awst byddai pobl Ceinewydd, ar arfordir Ceredigion, yn gwneud cawl ar y traeth. Cawl Awst oedd yr enw arno. Gosodid crochan mawr uwchben tân, rhoddid un wraig yng ngofal y cyfan, ac anfonai’r rhan fwyaf o deuluoedd yr ardal rywbeth at y crochan: darn o gig, a beth bynnag oedd yn barod yn yr ardd. I’r morwyr yn anad neb y gwneid ef. Awst oedd mis gorau’r flwyddyn at y gwaith, am fod y gerddi’n llawn llysiau ffres.[[cawl]]"),
 ("We know about it because somebody asked. In 1969 Minwel Tibbott went to work at the Welsh Folk Museum in St Fagans, and set out to discover what the Cymry (the Welsh) used to eat. She soon saw that the answer was not in books. She took a tape recorder round Wales and sat down with women who were mostly in their eighties, whose memories went back to the end of the 1800s, and she let them talk.[[mt]] What they told her is the reason so much of this food can still be cooked today.",
  "Gwyddom am hyn am fod rhywun wedi gofyn. Yn 1969 aeth Minwel Tibbott i weithio i’r Amgueddfa Werin yn Sain Ffagan, a mynd ati i ddarganfod beth oedd y Cymry’n arfer ei fwyta. Gwelodd yn fuan nad mewn llyfrau yr oedd yr ateb. Aeth â pheiriant recordio o gwmpas Cymru ac eistedd gyda menywod a oedd gan mwyaf yn eu hwythdegau, a’u hatgofion yn mynd yn ôl i ddiwedd y 1800au, a gadael iddynt siarad.[[mt]] Yr hyn a ddywedasant wrthi yw’r rheswm y gellir coginio cymaint o’r bwyd hwn o hyd."),
 ("|| The everyday dish | Cawl, a broth of meat, roots and leeks", "|| Y bwyd bob dydd | Cawl o gig, gwreiddlysiau a chennin"),
 ("|| The grain | Oats, as oatcakes, porridge and llymru", "|| Y grawn | Ceirch, yn fara ceirch, uwd a llymru"),
 ("|| The tools | A cauldron and a bakestone", "|| Yr offer | Crochan a maen neu radell"),
 ("|| From the shore | Laverbread and cockles", "|| O’r traeth | Bara lawr a chocos"),
 ("|| At tea | Welsh cakes, bara brith, pancakes", "|| Amser te | Pice ar y maen, bara brith, crempogau"),
 ("|| Oldest recipe in Cymraeg on this page | Caws Wedi ei Bobi, Lady Llanover, 1867", "|| Rysáit Gymraeg gynharaf yr erthygl | Caws Wedi ei Bobi, Arglwyddes Llanofer, 1867"),
 ("|| Protected by name | Welsh Laverbread and Traditional Welsh Caerphilly, 2017", "|| Enwau gwarchodedig | Bara Lawr Cymru a Chaerffili Traddodiadol Cymreig, 2017"),
 ("## Supper on the Rushes", "## Swper ar y Brwyn"),
 ("Gerald of Wales wrote the first good account of a Welsh meal at the end of the twelfth century. Almost everyone, he said, lived on what their herds gave them, with oats, milk, cheese and butter, and they ate more meat than bread. In the evening, when it was certain that no more guests would come, the food was brought in. There was no table and no cloth. People sat in threes, and the dishes were put in front of them on rushes and fresh grass. There was thin, broad bread, baked every day, and sometimes chopped meat with broth. The host and hostess stayed on their feet and ate nothing until everyone else had finished.[[ger]]",
  "Gerallt Gymro a ysgrifennodd y disgrifiad da cyntaf o bryd bwyd Cymreig, ar ddiwedd y ddeuddegfed ganrif. Ar gynnyrch eu gyrroedd, meddai, yr oedd bron pawb yn byw, gyda cheirch, llaeth, caws a menyn, a bwytaent fwy o gig nag o fara. Gyda’r nos, pan oedd yn sicr na ddeuai rhagor o westeion, deuid â’r bwyd i mewn. Nid oedd bwrdd na lliain. Eisteddai pobl fesul tri, a gosodid y dysglau o’u blaen ar frwyn a glaswellt ffres. Roedd yno fara tenau, llydan, a bobid bob dydd, ac weithiau gig mân gyda photes. Arhosai gŵr a gwraig y tŷ ar eu traed heb fwyta dim nes bod pawb arall wedi gorffen.[[ger]]"),
 ("Broth with meat in it, and flat bread off a hot plate: a Cardiganshire farmer’s wife of 1890 would have known that supper. The later editors of Gerald thought the same, and noted that his thin bread must be the bread the Cymry baked on the gradell, the griddle.[[ger]]",
  "Potes a chig ynddo, a bara gwastad oddi ar blât poeth: byddai gwraig fferm yng Ngheredigion yn 1890 wedi adnabod y swper hwnnw. Barnai golygyddion diweddarach Gerallt yr un peth, a nodi mai’r bara a bobai’r Cymry ar y radell oedd ei fara tenau ef, mae’n rhaid.[[ger]]"),
 ("The Laws of Hywel Dda show what a king could expect. Twice a year his bondsmen brought him a dawnbwyd, a gift of food. In winter it was a sow, a salted side of bacon, a tub of ale and sixty loaves. The loaves were to be of wheat where wheat would grow, each as wide as the distance from elbow to wrist, and if they were made of oats they had to be thick enough not to bend when held by the edge. The summer gift was butter and cheese, and the law sets out how the cheese was to be got. The milk of one meal from every one of the bondsmen was gathered in a single day to make it.[[law]]",
  "Dengys Cyfraith Hywel beth a ddisgwyliai brenin. Ddwywaith y flwyddyn deuai ei daeogion â dawnbwyd iddo, rhodd o fwyd. Yn y gaeaf hwch oedd hi, hanerob hallt, twb o gwrw a thrigain torth. Torthau gwenith oeddent i fod lle tyfai gwenith, pob un cyn lleted â’r pellter o’r penelin i’r arddwrn, ac os o geirch y gwneid hwy, roedd yn rhaid iddynt fod yn ddigon trwchus i beidio â phlygu o’u dal gerfydd yr ymyl. Menyn a chaws oedd rhodd yr haf, a dywed y gyfraith sut i gael y caws. Cesglid llaeth un pryd gan bob un o’r taeogion, mewn un diwrnod, i’w wneud.[[law]]"),
 ("!! wfd-kitchen", "!! wfd-kitchen"),
 ("-> person-gerallt-gymro.html | Gerald of Wales", "-> person-gerallt-gymro.html | Gerallt Gymro"),
 ("-> laws.html | The Laws of Hywel Dda", "-> laws.html | Cyfraith Hywel Dda"),
 ("## Cawl", "## Cawl"),
 ("Cawl is only the Cymraeg word for broth or soup, but say it in Wales and everyone sees the same bowl: meat on the bone, potatoes, carrots, swede, and leeks put in near the end so that they stay green. On the farms of Cardiganshire it was the usual winter dinner. The bacon and beef were salted, so they stood in cold water overnight before going into the pot. In spring, before the garden had come on, people put in young nettle leaves and savory.[[cawl]]",
  "Dim ond y gair am botes neu sŵp yw cawl, ond dywedwch ef yng Nghymru a bydd pawb yn gweld yr un fowlen: cig ar yr asgwrn, tatws, moron, rwden, a chennin wedi’u rhoi i mewn at y diwedd er mwyn iddynt gadw’n wyrdd. Ar ffermydd Ceredigion dyna ginio arferol y gaeaf. Roedd y cig moch a’r cig eidion wedi’u halltu, felly rhoddid hwy mewn dŵr oer dros nos cyn eu rhoi yn y crochan. Yn y gwanwyn, cyn i’r ardd ddod yn ei blaen, rhoddid dail danadl ifanc a safri i mewn.[[cawl]]"),
 ("It was one pot and two courses. First came the clear broth, in a wooden bowl, with bread broken into it and a wooden spoon to eat it with. Then came the meat, sliced, with the vegetables. If there was any left at midday it was warmed for supper, or for the next day, and that was cawl twymo. Cawl ffwt a berw was made in a hurry, with everything cut small. When there was no meat to be had it was cawl pen lletwad, ladle-end cawl.[[cawl]]",
  "Un crochan ydoedd, a dau gwrs. Yn gyntaf deuai’r cawl clir, mewn bowlen bren, a bara wedi’i dorri iddo a llwy bren i’w fwyta. Yna deuai’r cig, wedi’i sleisio, gyda’r llysiau. Os oedd peth ar ôl ganol dydd fe’i cynhesid at swper, neu at drannoeth, a chawl twymo oedd hwnnw. Ar frys y gwneid cawl ffwt a berw, a phopeth wedi’i dorri’n fân. Pan nad oedd cig i’w gael, cawl pen lletwad oedd y cawl.[[cawl]]"),
 ("!! wfd-newquay", "!! wfd-newquay"),
 ("The same pot fed the industrial towns. In Dowlais a broth of shin beef and neck of lamb, with leeks and a good deal of parsley, was a supper for men coming home from the pit.[[leek]] In the north the word was lobsgows, and it was thicker, with the salt beef sometimes cut into dice so that it cooked quicker. On the farms of the north it was a midday meal. In the slate villages it was one of the dishes of swper chwarel, the quarry supper, the evening meal of the quarrymen’s homes.[[lob]] And on the farms round Bala nobody wasted the liquid. They kept it until morning and poured it hot over crushed oatcake, and that was brwes, a breakfast.[[brwes]]",
  "Yr un crochan a fwydai’r trefi diwydiannol. Yn Nowlais roedd cawl o goes eidion a gwddf oen, gyda chennin a chryn dipyn o bersli, yn swper i ddynion yn dod adref o’r pwll.[[leek]] Lobsgows oedd y gair yn y gogledd, ac roedd yn fwy trwchus, a’r cig eidion hallt weithiau wedi’i dorri’n giwbiau er mwyn iddo goginio’n gynt. Pryd canol dydd ydoedd ar ffermydd y gogledd. Yn y pentrefi llechi roedd yn un o seigiau swper chwarel, pryd min nos cartrefi’r chwarelwyr.[[lob]] Ac ar ffermydd ardal y Bala nid oedd neb yn gwastraffu’r gwlych. Fe’i cedwid tan y bore a’i dywallt yn boeth dros fara ceirch wedi’i falu, a brwes oedd hwnnw, brecwast.[[brwes]]"),
 ("-> story-welsh-recipes.html | Cook them: cawl, rarebit, Welsh cakes and more, with the recipes", "-> story-welsh-recipes.html | Coginiwch nhw: cawl, caws pobi, pice ar y maen a rhagor, gyda’r ryseitiau"),
 ("-> story-the-leek.html | The leek, the emblem in the pot", "-> story-the-leek.html | Y genhinen, yr arwydd yn y crochan"),
 ("## Oats", "## Ceirch"),
 ("Wheat is hard to ripen on wet hills. Oats are not, and they were the main grain of Wales.[[wf]] They went into porridge and gruel, and above all into bara ceirch, oatcakes, which look simple and take years to learn. The dough is nothing but oatmeal and warm water, sometimes with half a spoonful of bacon dripping. The skill was in rolling it out into a round ten inches wide and as thin as a wafer, without the edge cracking. Then it was baked on the bakestone and left to harden. In the north people laid a piece of oatcake between two slices of ordinary bread and ate it as a sandwich. One of their names for it was pioden, a magpie.[[oat]]",
  "Anodd yw aeddfedu gwenith ar fryniau gwlyb. Nid felly’r ceirch, a dyna brif rawn Cymru.[[wf]] Âi i uwd a griwel, ac yn anad dim i fara ceirch, sy’n edrych yn syml ac yn cymryd blynyddoedd i’w ddysgu. Nid yw’r toes yn ddim ond blawd ceirch a dŵr cynnes, a hanner llwyaid o doddion cig moch weithiau. Y grefft oedd ei rolio’n gylch deg modfedd ar draws ac mor denau ag afrlladen, heb i’r ymyl gracio. Yna fe’i cresid ar y maen a’i adael i galedu. Yn y gogledd rhoddai pobl ddarn o fara ceirch rhwng dwy dafell o fara cyffredin a’i fwyta’n frechdan. Un o’u henwau arni oedd pioden.[[oat]]"),
 ("Then there was llymru. Oatmeal was left to stand in water and buttermilk for three or four days until it turned sour. It was strained, and the liquid was boiled hard and stirred all the time until it ran off the stick in a ribbon. It set as it cooled, and was eaten in cold milk or with treacle. The English borrowed both the dish and the word, as flummery. In the south it was sucan, and Lewis Morris of Anglesey noticed the difference in a letter to his brother Richard in 1760. Those who had it too often made rhymes about it. ‘Llymru llwyd,’ they said at Parc near Bala, was good for nothing but filling the belly.[[lly]]",
  "Yna dyna’r llymru. Gadewid blawd ceirch i sefyll mewn dŵr a llaeth enwyn am dri neu bedwar diwrnod nes iddo suro. Fe’i hidlid, a berwid yr hylif yn galed gan ei droi o hyd nes iddo redeg oddi ar y pren yn rhuban. Caledai wrth oeri, ac fe’i bwyteid mewn llaeth oer neu gyda thriagl. Benthyciodd y Saeson y bwyd a’r gair, sef flummery. Sucan oedd yr enw yn y de, a sylwodd Lewis Morris o Fôn ar y gwahaniaeth mewn llythyr at ei frawd Richard yn 1760. Gwnâi’r rhai a’i câi’n rhy aml rigymau amdano. ‘Llymru llwyd’, meddent yn y Parc ger y Bala, ‘da i ddim ond i lenwi bol’.[[lly]]"),
 ("## Caws Pobi", "## Caws Pobi"),
 ("In 1526 a London printer, John Rastell, put a story about the Cymry into a book of jokes. Heaven had grown noisy with Welshmen, so Saint Peter went outside the gates and shouted ‘Cause bobe!’, which the book explains is ‘rostyd chese’. They all ran out to look for it, and he went back in and locked the door.[[boo]] The joke only works if everybody in London already knew what the Cymry liked. Some years later Andrew Boorde, a doctor who wrote verses for the nations of Europe to speak, gave the Welshman this line: ‘I do loue cawse boby, good rosted chese.’ He also taught his readers to ask for it in Cymraeg.[[boo]]",
  "Yn 1526 rhoddodd argraffydd o Lundain, John Rastell, stori am y Cymry mewn llyfr o jôcs. Roedd y nefoedd wedi mynd yn swnllyd o Gymry, felly aeth Sant Pedr y tu allan i’r pyrth a gweiddi ‘Cause bobe!’, sef, yn ôl y llyfr, ‘rostyd chese’. Rhedodd pawb allan i chwilio amdano, ac aeth yntau’n ôl i mewn a chloi’r drws.[[boo]] Nid yw’r jôc yn gweithio oni bai fod pawb yn Llundain eisoes yn gwybod beth oedd at ddant y Cymry. Rai blynyddoedd wedyn rhoddodd Andrew Boorde, meddyg a ysgrifennodd benillion i genhedloedd Ewrop eu llefaru, y llinell hon i’r Cymro: ‘I do loue cawse boby, good rosted chese.’ Dysgodd hefyd i’w ddarllenwyr ofyn amdano yn Gymraeg.[[boo]]"),
 ("English cookery books took the dish up under the name of Welsh rabbit, later rarebit. Hannah Glasse has it in her Art of Cookery: toast the bread on both sides and the cheese on one, and brown the other side with a hot iron. She allowed a little mustard.[[gla]] Beer and a sauce of flour and butter came into it as time went on.",
  "Mabwysiadodd llyfrau coginio Lloegr y saig dan yr enw Welsh rabbit, ac wedyn rarebit. Mae gan Hannah Glasse hi yn ei llyfr The Art of Cookery: tostio’r bara ar y ddwy ochr a’r caws ar un, a brownio’r ochr arall â haearn poeth. Caniatâi ychydig fwstard.[[gla]] Daeth cwrw a saws o flawd a menyn iddi gydag amser."),
 ("Augusta Hall, Lady Llanover, wanted the real thing remembered. She ended her cookery book of 1867 with what she called ‘this celebrated national dish of Wales’, and she printed the recipe twice, in English and in Cymraeg. A slice of Welsh cheese, made from the milk of sheep and cows together, was toasted at the fire on both sides, though not so long that it dripped. It went on very thin crisp toast, with butter or without, and straight to the table on a hot plate. She said that it was so light that invalids could eat it.[[lla]] At Banwy Uchaf in Montgomeryshire they were still doing it that way within living memory in the 1970s, with a slice of home-made cheese on the end of a toasting fork.[[caws]]",
  "Roedd Augusta Hall, Arglwyddes Llanofer, am i’r peth go iawn gael ei gofio. Gorffennodd ei llyfr coginio yn 1867 â’r hyn a alwai’n ‘celebrated national dish of Wales’, ac argraffodd y rysáit ddwywaith, yn Saesneg ac yn Gymraeg. Pobid tafell o gaws Cymreig, o laeth defaid a gwartheg ynghyd, wrth y tân ar y ddwy ochr, ond nid cyhyd nes iddo ddiferu. Âi ar dost tenau, cras, gyda menyn neu hebddo, ac yn syth i’r bwrdd ar blât poeth. Dywedodd ei fod mor ysgafn nes y gallai cleifion ei fwyta.[[lla]] Ym Manwy Uchaf yn Sir Drefaldwyn roedd pobl yn y 1970au’n dal i gofio’i wneud felly, â thafell o gaws cartref ar flaen fforc dostio.[[caws]]"),
 ("Caerphilly, the white cheese that crumbles, came in with the nineteenth century. Annie Evans wrote its recipe down in her notebook in 1907, and Traditional Welsh Caerphilly is made to it now, from the milk of Welsh farms. The name has been protected since 2017.[[pgi]]",
  "Gyda’r bedwaredd ganrif ar bymtheg y daeth Caerffili, y caws gwyn sy’n briwsioni. Ysgrifennodd Annie Evans y rysáit yn ei llyfr nodiadau yn 1907, ac wrth honno y gwneir Caerffili Traddodiadol Cymreig heddiw, o laeth ffermydd Cymru. Mae’r enw wedi’i warchod ers 2017.[[pgi]]"),
 ("-> person-lady-llanover.html | Lady Llanover, who kept the harp, the costume and the cooking", "-> person-lady-llanover.html | Arglwyddes Llanofer, a gadwodd y delyn, y wisg a’r coginio"),
 ("## Black Butter and Cockles", "## Menyn Du a Chocos"),
 ("Laver is a thin, dark seaweed that clings to the rocks between the tides. The English Camden of 1722 describes how the people of the Pembrokeshire coast dealt with it. They washed out the sand, sweated the weed between two tile stones, shredded it and kneaded it like dough, and made it into great balls or rolls. Some ate it raw. Others fried it ‘with oatmeal and butter’. The book gives the name as Lhavan, ‘in English Black butter’.[[cam]] At Freshwater West the women who gathered it had huts on the shore where they hung it up.[[gra]]",
  "Gwymon tenau, tywyll sy’n glynu wrth y creigiau rhwng llanw a thrai yw lawr. Mae argraffiad Saesneg 1722 o waith Camden yn disgrifio sut y byddai pobl arfordir Sir Benfro’n ei drin. Golchent y tywod ohono, chwysu’r gwymon rhwng dwy garreg deils, ei falu a’i dylino fel toes, a’i wneud yn beli neu’n rholiau mawr. Bwytâi rhai ef yn amrwd. Ffriai eraill ef ‘with oatmeal and butter’. Lhavan yw’r enw yn y llyfr, ‘in English Black butter’.[[cam]] Yn Freshwater West roedd gan y menywod a’i casglai gytiau ar y lan i’w grogi ynddynt.[[gra]]"),
 ("Today it is boiled for hours, until it falls into a dark green purée, and Swansea Market is the place to buy it. Across the south it was rolled in oatmeal, fried in the fat the bacon had left, and eaten with the bacon for breakfast.[[lav]] In the coalfield that was the breakfast to look forward to on a Saturday.[[gra]] Richard Burton called it ‘Welshman’s caviar’. Welsh Laverbread was given its protected name in 2017.[[pdo]]",
  "Heddiw fe’i berwir am oriau, nes iddo fynd yn stwnsh gwyrdd tywyll, a Marchnad Abertawe yw’r lle i’w brynu. Ledled y de fe’i rholid mewn blawd ceirch, ei ffrio yn y saim a adawai’r cig moch, a’i fwyta gyda’r cig moch i frecwast.[[lav]] Yn y maes glo dyna’r brecwast i edrych ymlaen ato ar fore Sadwrn.[[gra]] ‘Welshman’s caviar’ oedd enw Richard Burton arno. Cafodd Bara Lawr Cymru ei enw gwarchodedig yn 2017.[[pdo]]"),
 ("!! wfd-laver", "!! wfd-laver"),
 ("Cockles came to the door. The women who sold them in the villages of the south carried them two ways. The ones already boiled and shelled, cocs rhython, were in a wooden pail balanced on the head, at about ninepence a pint. The ones still in their shells, cocs cregin, were in a big basket on the arm and cost about sixpence.[[coc]] The north had its cockle women too. They walked over from Penrhyndeudraeth to Porthmadog, knocked, and danced on the doorstep while they sang:",
  "Deuai’r cocos at y drws. Mewn dwy ffordd y cariai’r menywod a’u gwerthai ym mhentrefi’r de hwy. Roedd y rhai wedi’u berwi a’u tynnu o’u cregyn, cocs rhython, mewn bwced bren ar y pen, am ryw naw ceiniog y peint. Roedd y rhai yn eu cregyn o hyd, cocs cregin, mewn basged fawr ar y fraich ac yn costio tua chwecheiniog.[[coc]] Roedd gan y gogledd ei ferched cocos hefyd. Cerddent o Benrhyndeudraeth i Borthmadog, curo, a dawnsio ar garreg y drws wrth ganu:"),
 ("> Cocos a wya, bara ceirch tena, merched y Penrhyn yn ysgwyd ’u tina! | The cockle women of Penrhyndeudraeth", "> Cocos a wya, bara ceirch tena, merched y Penrhyn yn ysgwyd ’u tina! | Merched cocos Penrhyndeudraeth"),
 ("Cockles and eggs, thin oatcakes, and the girls of Penrhyn shaking their behinds. It was also a recipe. In that district cockles were fried with beaten egg and eaten between slices of barley bread or oatcake, and that was a treat.[[pen]]",
  "Roedd yn rysáit hefyd. Yn yr ardal honno ffrid cocos gydag wyau wedi’u curo a’u bwyta rhwng tafelli o fara haidd neu fara ceirch, a danteithfwyd oedd hynny.[[pen]]"),
 ("!! wfd-cockles", "!! wfd-cockles"),
 ("-> town-penclawdd.html | Penclawdd and its cockle women", "-> town-penclawdd.html | Pen-clawdd a’i menywod cocos"),
 ("-> town-swansea.html | Swansea, the city and its market", "-> town-swansea.html | Abertawe, y ddinas a’i marchnad"),
 ("## The Bakestone and the Tea Table", "## Y Maen a’r Bwrdd Te"),
 ("Most cottages had a fire long before they had an oven, so cakes were made on a flat iron plate over the flame. Every district had its own word for the plate, and the cakes took their names from it: pice ar y maen, tishan lechwan and many more. In the Vale of Glamorgan they baked them differently, in a Dutch oven stood in front of the red coals, and called them pice bach or tishan gron. They have been the great tea-time cake of Glamorgan since the last decades of the nineteenth century, and a miner expected to find some in his box.[[pic]]",
  "Roedd tân yn y rhan fwyaf o fythynnod ymhell cyn bod ffwrn, felly gwneid teisennau ar blât haearn gwastad uwchben y fflam. Roedd gan bob ardal ei gair ei hun am y plât, ac oddi wrtho y câi’r teisennau eu henwau: pice ar y maen, tishan lechwan a llawer mwy. Ym Mro Morgannwg fe’u pobid yn wahanol, mewn ffwrn Dutch o flaen y marwor coch, a’u galw’n bice bach neu’n dishan gron. Dyma deisen de fawr Morgannwg ers degawdau olaf y bedwaredd ganrif ar bymtheg, a disgwyliai glöwr gael rhai yn ei focs.[[pic]]"),
 ("Something else in that box was teisen lap. Llap is an old word for moist, and the cake was made wet on purpose, so that it would not turn to crumbs underground.[[lap]] Pancakes were for visitors[[cre]] and birthdays, and in Dowlais there was a winter kind, ffroes eira. If snow was lying, you folded a cupful of clean snow into the batter in place of the water, and they came out lighter.[[sno]]",
  "Peth arall yn y bocs hwnnw oedd teisen lap. Hen air am laith yw llap, a gwneid y deisen yn wlyb o fwriad, rhag iddi droi’n friwsion dan ddaear.[[lap]] At ymwelwyr[[cre]] a phen-blwyddi yr oedd crempogau, ac yn Nowlais roedd math arbennig at y gaeaf, ffroes eira. Os oedd eira ar lawr, plygech gwpanaid o eira glân i’r cytew yn lle’r dŵr, a byddent yn ysgafnach.[[sno]]"),
 ("Bara brith, speckled bread, belongs to baking day. The story told of it is a sensible one: when the week’s bread was made there was some dough over, and the woman of the house worked currants into it for tea. The dictionary’s first record of the name in our sense is from 1888, when dried fruit had become cheap and there was an oven in the kitchen range. In the century before, bara brith meant a loaf of mixed grain.[[rc]] It was raised with yeast. The kind with fruit soaked overnight in tea, which most of us make now, came later, and it is very good.",
  "I’r diwrnod pobi y perthyn bara brith. Stori synhwyrol sydd amdano: pan wneid bara’r wythnos byddai peth toes dros ben, a gweithiai gwraig y tŷ gyrens iddo at de. O 1888 y daw cofnod cyntaf y geiriadur o’r enw yn ein hystyr ni, pan oedd ffrwythau sych wedi mynd yn rhad a ffwrn yn rhan o’r grât yn y gegin. Yn y ganrif flaenorol torth o rawn cymysg oedd bara brith.[[rc]] Â burum y codid ef. Yn ddiweddarach y daeth y math â’r ffrwythau wedi’u mwydo dros nos mewn te, yr un y mae’r rhan fwyaf ohonom yn ei wneud heddiw, ac mae’n dda iawn."),
 ("The south had teisen dorth, loaf cake, and at Christmas everybody in the valleys made it at once. The dough was too much for a cottage oven. It was carried through the streets to the bakehouse, where the baker did it for a penny or two a loaf. Then you went round the neighbours tasting theirs. At Margam they said that a girl who managed to taste thirteen different cakes in one season would be married before the next Christmas.[[loaf]]",
  "Roedd gan y de ei deisen dorth, ac adeg y Nadolig gwnâi pawb yn y cymoedd hi ar yr un pryd. Roedd y toes yn ormod i ffwrn bwthyn. Fe’i cerid drwy’r strydoedd i’r popty, lle byddai’r pobydd yn ei grasu am geiniog neu ddwy y dorth. Yna âi pawb o gwmpas y cymdogion i flasu eu rhai nhw. Ym Margam dywedid y byddai merch a lwyddai i flasu tair teisen ar ddeg wahanol mewn un tymor yn briod cyn y Nadolig nesaf.[[loaf]]"),
 ("-> story-goose-blood-tart.html | Goose blood tart, the Christmas tart of Montgomeryshire", "-> story-goose-blood-tart.html | Cacen waed gwyddau, cacen Nadolig Sir Drefaldwyn"),
 ("-> story-welsh-christmas-customs.html | Noson Gyflaith, the toffee evening", "-> story-welsh-christmas-customs.html | Noson Gyflaith"),
 ("-> place-stfagans.html | St Fagans, where the kitchens still stand", "-> place-stfagans.html | Sain Ffagan, lle mae’r ceginau’n dal i sefyll"),
 ("## A Hungry Visitor", "## Ymwelydd Llwglyd"),
 ("George Borrow walked through Wales in 1854 and wrote down what he was given to eat. At Llangollen it was mutton off the Berwyn. ‘The leg of mutton of Wales beats the leg of mutton of any other country,’ he said, and he advised anybody who wanted one in perfection to go to Wales for it. At Bala he came down on a wet Sunday to a table with hare, trout, two sorts of shrimps, sardines, a beefsteak, eggs, a muffin, a large loaf and butter. ‘There’s a breakfast for you!’[[bor]]",
  "Cerddodd George Borrow drwy Gymru yn 1854 a chofnodi’r hyn a gafodd i’w fwyta. Yn Llangollen cig dafad o’r Berwyn oedd hwnnw. Mae coes dafad Cymru’n curo coes dafad unrhyw wlad arall, meddai, a chynghorodd bawb a fynnai un berffaith i fynd i Gymru amdani. Yn y Bala daeth i lawr ar fore Sul gwlyb at fwrdd ac arno ysgyfarnog, brithyll, dau fath o gorgimychiaid, sardîns, stêc, wyau, myffin, torth fawr a menyn. Dyna i chi frecwast, meddai.[[bor]]"),
 ("Then he came south, through the rain, to the inn at Gutter Fawr, the place we now call Brynamman. He dried his clothes and sat down in the morning to tea, buttered toast and Glamorgan sausages, ‘which I really think are not a whit inferior to those of Epping’.[[bor]] He did not say what was in them. The Glamorgan sausage we know has no meat at all. It is made with cheese, breadcrumbs and leek, and it is on menus all over Wales.[[wcg]]",
  "Yna daeth i’r de, drwy’r glaw, i’r dafarn yng Ngwter Fawr, y lle a alwn ni bellach yn Frynaman. Sychodd ei ddillad ac eistedd yn y bore at de, tost a menyn a selsig Morgannwg, nad oeddent, meddai, fymryn gwaeth na rhai Epping.[[bor]] Ni ddywedodd beth oedd ynddynt. Nid oes cig o gwbl yn y selsig Morgannwg a adwaenwn ni. O gaws, briwsion bara a chennin y gwneir hwy, ac maent ar fwydlenni ledled Cymru.[[wcg]]"),
 ("-> library-borrow-wild-wales.html | Borrow’s Wild Wales in the Library", "-> library-borrow-wild-wales.html | Wild Wales gan Borrow yn y Llyfrgell"),
 ("## A Slice of the Wedding Pie", "## Darn o Bastai’r Neithior"),
 ("Food was also how a neighbourhood looked after its own. On the Gower peninsula, before a wedding, the bride’s family sent out a gwahoddwr, a bidder, to call people to the feast. A farmer killed a sheep, and the women of the place got together and made mutton pies. They were eaten cold, with beer, at the bride’s home. Each guest paid for a small piece, between five and ten shillings, a great deal of money, and the bidder wrote it down. That money helped the couple to set up house. When those guests, or their children, came to marry, the couple were asked to their feasts and paid it back.[[bid]]",
  "Drwy fwyd hefyd y gofalai cymdogaeth am ei phobl. Ar Benrhyn Gŵyr, cyn priodas, byddai teulu’r briodferch yn anfon gwahoddwr i alw pobl i’r neithior. Lladdai ffermwr ddafad, a deuai menywod y lle ynghyd i wneud pasteiod cig dafad. Fe’u bwyteid yn oer, gyda chwrw, yng nghartref y briodferch. Talai pob gwestai am ddarn bach, rhwng pum swllt a deg swllt, sef llawer iawn o arian, ac ysgrifennai’r gwahoddwr y swm. Roedd yr arian hwnnw’n help i’r pâr ddechrau eu byd. Pan ddeuai tro’r gwesteion hynny, neu eu plant, i briodi, gwahoddid y pâr i’w neithior hwythau, a thalent yn ôl.[[bid]]"),
 ("The bidding pie has gone. A surprising amount has not. When Carwyn Graves went round Wales a few years ago to talk about his book Welsh Food Stories, members of Merched y Wawr and the chapel societies told him that what he had written about was still a natural part of their lives. A man in his sixties from Bala and his wife still had siencyn, bread soaked in hot tea, before going to bed.[[hab]] Laverbread is still sold in Swansea Market, and cawl is still on the menu for St David’s Day, the first of March.[[wcc]]",
  "Mae pastai’r neithior wedi mynd. Mae cryn dipyn heb fynd. Pan aeth Carwyn Graves o gwmpas Cymru ychydig flynyddoedd yn ôl i sôn am ei lyfr Welsh Food Stories, dywedodd aelodau Merched y Wawr a chymdeithasau’r capeli wrtho fod yr hyn yr oedd wedi ysgrifennu amdano yn dal yn rhan naturiol o’u bywydau. Câi gŵr yn ei chwedegau o’r Bala a’i wraig siencyn o hyd, bara wedi’i fwydo mewn te poeth, cyn mynd i’r gwely.[[hab]] Mae bara lawr ar werth o hyd ym Marchnad Abertawe, ac mae cawl ar y fwydlen o hyd at Ddydd Gŵyl Dewi, y cyntaf o Fawrth.[[wcc]]"),
 ("Minwel Tibbott’s book came out in English as Welsh Fare, with nearly two hundred recipes, nearly every one marked with the place it came from.[[wf]] Pren-gwyn, Mynytho, Dowlais, Rhydlewis, Bala. Those women were telling a visitor how to make the dinner, and their recipes are on the next page.",
  "Cyhoeddwyd llyfr Minwel Tibbott yn Saesneg dan y teitl Welsh Fare, gyda bron ddau gant o ryseitiau, a bron pob un wedi’i nodi ag enw’r lle y daeth ohono.[[wf]] Pren-gwyn, Mynytho, Dowlais, Rhydlewis, y Bala. Dweud wrth ymwelydd sut i wneud y cinio yr oedd y menywod hynny, ac mae eu ryseitiau ar y dudalen nesaf."),
]
P_EN = _own([a for a, _ in _T])
P_CY = _own([b for _, b in _T])

STORY = dict(id="traditional-welsh-food", era="industrial", art="book", mins=12, figs=FIGS, people=["lady-llanover", "gerallt-gymro"], places=["stfagans"],
  links=[("story-welsh-recipes.html", "Traditional Welsh Recipes", "Ryseitiau Traddodiadol Cymru"),
         ("story-the-leek.html", "The leek", "Y genhinen"),
         ("story-welsh-christmas-customs.html", "Noson Gyflaith and the old Welsh Christmas", "Noson Gyflaith a hen Nadolig y Cymry"),
         ("story-welsh-longhouse.html", "The Welsh longhouse", "Y tŷ hir Cymreig")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Cawl boiled on New Quay beach for the sailors, cheese toasted at the fire, seaweed fried with bacon, and cakes off the bakestone for the miner’s box. The history of Welsh food, from the king’s sixty loaves in the Laws of Hywel Dda to the women who told their recipes to a tape recorder.",
  sumCy="Cawl wedi’i ferwi ar draeth Ceinewydd i’r morwyr, caws wedi’i bobi wrth y tân, gwymon wedi’i ffrio gyda chig moch, a phice oddi ar y maen i focs y glöwr. Hanes bwyd Cymru, o drigain torth y brenin yng Nghyfraith Hywel hyd y menywod a adroddodd eu ryseitiau wrth beiriant recordio.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"traditional-welsh-food": dict(cy_slug="bwyd-traddodiadol-cymru", picture="c:Welsh cakes on a bake stone.jpg",
    related=["welsh-recipes", "the-leek", "welsh-christmas-customs"], subjects=[], dwb=["s2-HALL-AUG-1802"],
    refs=[
      (_B, "S. Minwel Tibbott", "Welsh Fare", "Welsh Folk Museum, 1976 (People’s Collection Wales)", "Traditional recipes from the whole of Wales, with the memories that go with them.", "Ryseitiau traddodiadol o Gymru gyfan, a’r atgofion sy’n mynd gyda nhw.", _WF),
      (_O, "Gerald of Wales", "The Description of Wales", "translated by Sir Richard Colt Hoare (Project Gutenberg)", "Book I, chapters 8 and 10: what the Cymry ate, and how they treated a guest.", "Llyfr I, penodau 8 a 10: bwyd y Cymry, a’u croeso i westai.", _GER),
      (_O, "The Laws of Hywel Dda", "Harleian MS 4353", "in translation, maryjones.us", "The food gifts of winter and summer.", "Dawnbwyd y gaeaf a’r haf.", _LAW),
      (_O, "Andrew Boorde", "The Fyrst Boke of the Introduction of Knowledge", "ed. F. J. Furnivall, 1870 (archive.org)", "The Welshman’s verse and the story of Saint Peter.", "Pennill y Cymro a stori Sant Pedr.", _BOO),
      (_O, "William Camden, ed. Edmund Gibson", "Britannia, volume 2", "London, 1722 (archive.org)", "Laver in Pembrokeshire.", "Lawr yn Sir Benfro.", _CAM),
      (_O, "Hannah Glasse", "The Art of Cookery Made Plain and Easy", "1751 edition (archive.org)", "Welch rabbit.", "Welch rabbit.", _GLA),
      (_O, "Augusta Hall, Lady Llanover", "Good Cookery Illustrated", "London, 1867 (archive.org)", "Caws Wedi ei Bobi, in English and Cymraeg.", "Caws Wedi ei Bobi, yn Saesneg ac yn Gymraeg.", _LLA),
      (_O, "George Borrow", "Wild Wales", "1862 (Project Gutenberg)", "What a traveller was given to eat in 1854.", "Yr hyn a gafodd teithiwr i’w fwyta yn 1854.", _BOR),
      (_B, "Carwyn Graves", "Welsh Food Stories", "Calon, University of Wales Press, 2022", "Bread, cheese, laver, salt, cider and leeks, and the people who make them now.", "Bara, caws, lawr, halen, seidr a chennin, a’r bobl sy’n eu cynhyrchu heddiw.", "https://uwp.co.uk/book/welsh-food-stories"),
      (_O, "Royal Commission on the Ancient and Historical Monuments of Wales", "Bara Brith", "Christopher Catling, 2020", "Where the loaf came from, and a recipe.", "O ble y daeth y dorth, a rysáit.", _RC),
    ])}
